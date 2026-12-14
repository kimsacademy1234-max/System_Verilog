#!/usr/bin/env python3
"""
Export RV32I_CPU_datapath_flow.html animations (1.8x speed) as clean,
white-background animated GIFs per instruction type for PowerPoint.
"""

import argparse
import copy
import json
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import pymupdf
from lxml import etree
from PIL import Image

SVG_NS = "http://www.w3.org/2000/svg"
NSMAP = {None: SVG_NS}

VIEWBOX_W = 1540.0
VIEWBOX_H = 1290.0

DEFAULT_SPEED = 1.8
DEFAULT_FPS = 25          # 40ms/frame -> 24 frames = 960ms/stage (~1.82x, vs 972ms exact)
DEFAULT_WIDTH = 1200      # 1200 x 1005 px (crisp on 16:9 1080p PPT slides)

FILENAME_MAP = {
    "R":     "01_R_type.gif",
    "I":     "02_I_type_ALU.gif",
    "IL":    "03_IL_type_Load.gif",
    "S":     "04_S_type_Store.gif",
    "B_T":   "05_B_type_Taken.gif",
    "B_NT":  "06_B_type_NotTaken.gif",
    "LUI":   "07_U_type_LUI.gif",
    "AUIPC": "08_U_type_AUIPC.gif",
    "JAL":   "09_J_type_JAL.gif",
    "JALR":  "10_JL_type_JALR.gif",
}


def extract_js_data(html_path: Path):
    """Use Node to evaluate WIRES, TYPES, JUNCTIONS directly from the HTML."""
    node_code = r"""
const fs = require('fs');
const html = fs.readFileSync(process.argv[1], 'utf8');
const m1 = html.match(/const WIRES = (\{[\s\S]*?\n\});/);
const m2 = html.match(/const TYPES = (\[[\s\S]*?\n\]);/);
const m3 = html.match(/const JUNCTIONS = (\[[\s\S]*?\n\]);/);
if (!m1 || !m2 || !m3) {
  console.error('Failed to extract JS definitions');
  process.exit(1);
}
const WIRES = eval('(' + m1[1] + ')');
const TYPES = eval('(' + m2[1] + ')');
const JUNCTIONS = eval('(' + m3[1] + ')');
process.stdout.write(JSON.stringify({ WIRES, TYPES, JUNCTIONS }));
"""
    res = subprocess.run(
        ["node", "-e", node_code, str(html_path)],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(res.stdout)


def extract_svg_layers(html_path: Path):
    """Extract #layer-frames, #layer-blocks, #layer-labels from #diagram-svg."""
    html_text = html_path.read_text(encoding="utf-8")
    m = re.search(r'(<svg id="diagram-svg"[\s\S]*?</svg>)', html_text)
    if not m:
        raise RuntimeError("Could not find #diagram-svg in HTML")
    svg_str = m.group(1)
    parser = etree.XMLParser(remove_comments=True)
    svg_root = etree.fromstring(svg_str.encode("utf-8"), parser=parser)

    def find_by_id(el_id: str):
        found = svg_root.xpath(f'.//*[@id="{el_id}"]')
        if not found:
            raise RuntimeError(f"Could not find SVG element #{el_id}")
        return found[0]

    return (
        find_by_id("layer-frames"),
        find_by_id("layer-blocks"),
        find_by_id("layer-labels"),
    )


def parse_ortho_path(d: str):
    """Parse orthogonal SVG path (M, H, V commands) into list of (x, y) points."""
    tokens = re.findall(r"[MHVmhv]|-?\d+(?:\.\d+)?", d)
    pts = []
    i = 0
    cx = cy = 0.0
    cmd = None
    while i < len(tokens):
        t = tokens[i]
        if t in ("M", "H", "V", "m", "h", "v"):
            cmd = t
            i += 1
            continue
        if cmd == "M":
            cx = float(tokens[i])
            cy = float(tokens[i + 1])
            pts.append((cx, cy))
            i += 2
        elif cmd == "H":
            cx = float(tokens[i])
            pts.append((cx, cy))
            i += 1
        elif cmd == "V":
            cy = float(tokens[i])
            pts.append((cx, cy))
            i += 1
        else:
            raise ValueError(f"Unsupported SVG path command {cmd} in {d}")
    return pts


def polyline_metrics(pts):
    """Compute segment lengths and total length for a polyline."""
    segs = []
    total = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        L = math.hypot(x2 - x1, y2 - y1)
        segs.append((x1, y1, x2, y2, L))
        total += L
    return segs, total


def point_along_polyline(segs, total, frac: float):
    """Return (x, y) at fraction [0, 1] along polyline."""
    if total <= 0:
        return segs[0][0], segs[0][1]
    target = (frac % 1.0) * total
    acc = 0.0
    for x1, y1, x2, y2, L in segs:
        if acc + L >= target or L == 0:
            r = (target - acc) / L if L > 0 else 0.0
            return (x1 + (x2 - x1) * r, y1 + (y2 - y1) * r)
        acc += L
    return segs[-1][2], segs[-1][3]


def polyline_slice_d(segs, s_start: float, s_end: float) -> str:
    """Return SVG path `d` for the sub-polyline covering arc-length [s_start, s_end]."""
    pts = []
    acc = 0.0
    for x1, y1, x2, y2, L in segs:
        seg_a = acc
        seg_b = acc + L
        acc = seg_b
        if L <= 0 or seg_b <= s_start or seg_a >= s_end:
            continue
        t0 = max(0.0, (s_start - seg_a) / L)
        t1 = min(1.0, (s_end - seg_a) / L)
        p0 = (x1 + (x2 - x1) * t0, y1 + (y2 - y1) * t0)
        p1 = (x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1)
        if not pts:
            pts.append(p0)
        elif math.hypot(pts[-1][0] - p0[0], pts[-1][1] - p0[1]) > 0.01:
            pts.append(p0)
        pts.append(p1)
    if len(pts) < 2:
        return ""
    return points_to_d(pts)


def dashed_polyline_d(segs, total: float, dash_len: float, gap_len: float, phase: float) -> str:
    """
    Generate an explicit multi-subpath SVG `d` string for a dashed stroke moving
    forward along the polyline. `phase` increases with time so dashes flow from
    start -> end (matching CSS stroke-dashoffset animating from period -> 0).
    """
    if total <= 0:
        return ""
    period = dash_len + gap_len
    offset = phase % period
    parts = []
    pos = offset - period
    while pos < total:
        a = max(0.0, pos)
        b = min(total, pos + dash_len)
        if b - a > 0.25:
            sub = polyline_slice_d(segs, a, b)
            if sub:
                parts.append(sub)
        pos += period
    return " ".join(parts)


def trim_polyline_end(pts, trim: float):
    """Return new points list with the last segment shortened by `trim` pixels."""
    if len(pts) < 2 or trim <= 0:
        return list(pts)
    x1, y1 = pts[-2]
    x2, y2 = pts[-1]
    L = math.hypot(x2 - x1, y2 - y1)
    if L <= trim + 1.0:
        return list(pts)
    ux = (x2 - x1) / L
    uy = (y2 - y1) / L
    return list(pts[:-1]) + [(x2 - ux * trim, y2 - uy * trim)]


def shortened_path_d(pts, trim: float):
    """Shorten the last segment by `trim` pixels so thick strokes don't poke past arrowheads."""
    return points_to_d(trim_polyline_end(pts, trim))


def points_to_d(pts):
    parts = [f"M {pts[0][0]:.2f} {pts[0][1]:.2f}"]
    for x, y in pts[1:]:
        parts.append(f"L {x:.2f} {y:.2f}")
    return " ".join(parts)


def arrowhead_polygon(pts, length: float, width: float):
    """Return SVG polygon points string for an arrowhead at the end of `pts`."""
    x1, y1 = pts[-2]
    x2, y2 = pts[-1]
    L = math.hypot(x2 - x1, y2 - y1)
    if L == 0:
        return ""
    ux = (x2 - x1) / L
    uy = (y2 - y1) / L
    px = -uy
    py = ux
    bx = x2 - ux * length
    by = y2 - uy * length
    hw = width / 2.0
    p1 = (x2, y2)
    p2 = (bx + px * hw, by + py * hw)
    p3 = (bx - px * hw, by - py * hw)
    return f"{p1[0]:.2f},{p1[1]:.2f} {p2[0]:.2f},{p2[1]:.2f} {p3[0]:.2f},{p3[1]:.2f}"


def hex_to_tint(hex_color: str, alpha: float) -> str:
    """Blend hex color over white (#ffffff) with opacity `alpha`."""
    h = hex_color.lstrip("#")
    r = int(h[0:2], 16)
    g = int(h[2:4], 16)
    b = int(h[4:6], 16)
    nr = round(255 * (1.0 - alpha) + r * alpha)
    ng = round(255 * (1.0 - alpha) + g * alpha)
    nb = round(255 * (1.0 - alpha) + b * alpha)
    return f"#{nr:02x}{ng:02x}{nb:02x}"


def apply_presentation_typography(frames_el, blocks_el, labels_el):
    """
    Scale up all text elements, white wire-mask rects, and framed tag boxes
    for crisp readability on presentation slides (16:9 PPT / projector),
    with carefully tuned positions to prevent any label overlaps.
    """
    # 1. Frame titles ("RV32I CPU", "Datapath")
    for t in frames_el.xpath(".//*[local-name()='text']"):
        txt = (t.text or "").strip()
        if txt == "RV32I CPU":
            t.set("font-size", "22")
            t.set("y", "50")
        elif txt == "Datapath":
            t.set("font-size", "21")
            t.set("y", "1248")

    # 2. Hardware block titles, ports, and CU tag boxes
    # Enlarge CU tags (branch, jal, jalr) & comp box first
    cu_tag_map = {
        "673": ("662", "156", "76", "28"),   # branch (center 700)
        "865": ("858", "156", "44", "28"),   # jal    (center 880)
        "1012": ("1004", "156", "52", "28"), # jalr   (center 1030)
    }
    for rect in blocks_el.xpath(".//*[local-name()='rect']"):
        rx = rect.get("x", "")
        ry = rect.get("y", "")
        if ry == "161" and rx in cu_tag_map:
            nx, ny, nw, nh = cu_tag_map[rx]
            rect.set("x", nx)
            rect.set("y", ny)
            rect.set("width", nw)
            rect.set("height", nh)
            rect.set("stroke-width", "1.8")
        elif rx == "944" and ry == "452":
            # comp block inside ALU
            rect.set("x", "934")
            rect.set("y", "447")
            rect.set("width", "58")
            rect.set("height", "30")

    for t in blocks_el.xpath(".//*[local-name()='text']"):
        txt = (t.text or "").strip()
        tid = t.get("id", "")
        tx = float(t.get("x", "0"))
        ty = float(t.get("y", "0"))

        # MUX port numbers (handled dynamically later for selected port)
        if tid.startswith(("mx1-", "mx2-", "mx3-", "mx4-")):
            t.set("font-size", "17")
            t.set("font-weight", "700")
            continue

        # Major block headers
        if txt == "Control Unit":
            t.set("font-size", "24")
            t.set("y", "93")
        elif txt in ("ROM", "Instruction", "Memory") and tx < 200:
            t.set("font-size", "21")
            if txt == "ROM":
                t.set("y", "186")
            elif txt == "Instruction":
                t.set("y", "213")
            else:
                t.set("y", "240")
        elif txt in ("RAM", "Data", "Memory") and tx > 1300:
            t.set("font-size", "21")
            if txt == "RAM":
                t.set("y", "176")
            elif txt == "Data":
                t.set("y", "203")
            else:
                t.set("y", "230")
        elif txt == "Register file":
            t.set("font-size", "21")
            t.set("y", "491")
        elif txt == "imm_Extend":
            t.set("font-size", "20")
            t.set("y", "587")
        elif txt == "PC":
            t.set("font-size", "26")
            t.set("y", "1125")
        elif txt == "comp":
            t.set("font-size", "15")
            t.set("x", "963")
            t.set("y", "467")
        elif txt in ("a", "b") and 925 <= tx <= 950:
            t.set("font-size", "20")
        elif txt == "+":
            t.set("font-size", "22")
            t.set("x", "703")
        elif txt in ("imm", "pc", "4") and 665 <= tx <= 690 and ty > 1000:
            t.set("font-size", "14")
            t.set("font-weight", "700")
            t.set("x", "682")
        # Control Unit ports & tags
        elif txt in ("[31:25]", "[14:12]", "[6:0]"):
            t.set("font-size", "17")
            t.set("font-weight", "700")
        elif txt in ("write_en", "alu_src", "wb_src"):
            t.set("font-size", "16.5")
            t.set("font-weight", "700")
            t.set("y", "176")
        elif txt == "alu_control":
            t.set("font-size", "15.5")
            t.set("font-weight", "700")
            t.set("y", "176")
        elif txt in ("branch", "jal", "jalr"):
            t.set("font-size", "15.5")
            t.set("font-weight", "700")
            t.set("y", "175")
        elif txt in ("dwe", "mem_control") and ty < 150:
            t.set("font-size", "17")
            t.set("font-weight", "700")
        # ROM / RAM ports
        elif txt in ("instr", "instr_addr"):
            t.set("font-size", "19")
            t.set("font-weight", "700")
            t.set("x", "52")
        elif txt in ("dwe", "mem_control", "daddr", "dwdata", "drdata"):
            t.set("font-size", "18")
            t.set("font-weight", "700")
            t.set("x", "1348")
        # Register file ports
        elif txt in ("we", "RA1", "RA2", "WA", "RD1", "RD2"):
            t.set("font-size", "17.5")
            t.set("font-weight", "700")
            if txt == "we":
                t.set("y", "304")
        elif txt == "WD":
            t.set("font-size", "16.5")
            t.set("font-weight", "700")
            t.set("y", "455")
        elif txt == "(wdata)":
            t.set("font-size", "13.5")
            t.set("font-weight", "600")
            t.set("y", "472")

    # 3. Static wire labels, masks, and framed net tags in #layer-labels
    # Pair every <rect> directly preceding a <text> so we can resize masks & tags accurately.
    children = list(labels_el)
    for idx, el in enumerate(children):
        tag = etree.QName(el).localname
        if tag != "text":
            continue
        txt = (el.text or "").strip()
        tx = float(el.get("x", "0"))
        ty = float(el.get("y", "0"))
        prev = children[idx - 1] if idx > 0 and etree.QName(children[idx - 1]).localname == "rect" else None
        is_framed = prev is not None and prev.get("stroke") is not None

        if is_framed:
            # Framed tags: ALU, IL(Load), LUI, AUIPC, JAL/JALR, jalr, jal, branch
            fsize = 15.0
            el.set("font-size", f"{fsize:.1f}")
            el.set("font-weight", "700")
            cx = float(prev.get("x")) + float(prev.get("width")) / 2.0
            cy = float(prev.get("y")) + float(prev.get("height")) / 2.0
            # Slight nudges so larger boxes never touch nearby wires
            if txt == "ALU":
                cx = 1172.0
            elif txt == "IL(Load)":
                cx = 1205.0
            elif txt == "LUI":
                cx = 1152.0
            elif txt == "AUIPC":
                cx = 1158.0
            elif txt == "JAL/JALR":
                cx = 1180.0
                cy = 860.0
            elif txt == "branch":
                cx = 1072.0
            elif txt == "jal":
                cx = 975.0
            nw = max(46.0, len(txt) * 10.2 + 16.0)
            nh = 26.0
            prev.set("x", f"{cx - nw / 2.0:.1f}")
            prev.set("y", f"{cy - nh / 2.0:.1f}")
            prev.set("width", f"{nw:.1f}")
            prev.set("height", f"{nh:.1f}")
            prev.set("stroke-width", "1.8")
            el.set("x", f"{cx:.1f}")
            el.set("y", f"{cy + 5.2:.1f}")
            continue

        # Wire / bus labels (with or without white background mask rect)
        fsize = 15.5
        nx, ny = tx, ty

        if txt == "5bit":
            fsize = 14.0
            nx = 325.0
        elif txt in ("[19:15]", "[24:20]", "[11:7]"):
            fsize = 14.5
            nx = 392.0
            ny = ty - 3.0
        elif txt in ("RS1", "RS2", "RD"):
            fsize = 15.0
            nx = 462.0
        elif txt in ("funct7", "funct3", "opcode"):
            fsize = 15.5
            nx = 362.0
        elif txt == "alu_result & ~1":
            fsize = 13.5
            nx = 755.0
            ny = 1134.0
        elif txt == "alu_result":
            fsize = 15.5
            nx = 1046.0
            ny = 407.0
        elif txt == "b_taken":
            fsize = 15.0
            nx = 1029.0
        elif txt == "WD":
            fsize = 17.0
            ny = 693.0
        elif txt == "4" and tx < 650:
            fsize = 17.5
            nx = 618.0
            ny = 1196.0
        elif txt == "pc_src":
            fsize = 15.0
            ny = 1052.0
        elif txt == "pc+imm":
            fsize = 15.0
            ny = 931.0
        elif txt == "pc+4" and ty < 1200:
            fsize = 15.0
            ny = 1189.0
        elif txt == "imm" and ty < 600:
            fsize = 16.0
            ny = 553.0
        elif txt == "32bit" and 730 <= tx <= 780 and 430 <= ty <= 460:
            # Tight spot between RD2 (700) and MX1 (790)
            fsize = 14.0
            nx = 754.0
        elif txt == "32bit" and 840 <= tx <= 900 and 465 <= ty <= 495:
            # Tight spot between MX1 (840) and ALU (920)
            fsize = 14.0
            nx = 878.0
        elif txt == "32bit" and 230 <= tx <= 270 and 430 <= ty <= 455:
            fsize = 15.0
            nx = 248.0
        elif txt == "32bit" and 220 <= tx <= 260 and 690 <= ty <= 715:
            fsize = 15.0
            nx = 236.0
        elif txt == "32bit" and 1280 <= tx <= 1320 and 720 <= ty <= 745:
            fsize = 14.5
            nx = 1296.0
        elif txt == "32bit" and 1260 <= tx <= 1300 and 630 <= ty <= 655:
            fsize = 14.5
            nx = 1278.0

        el.set("font-size", f"{fsize:.1f}")
        el.set("font-weight", "700")
        el.set("fill", "#0f172a")
        el.set("x", f"{nx:.1f}")
        el.set("y", f"{ny:.1f}")

        if prev is not None:
            # Resize white background mask rect around the new text
            nw = max(34.0, len(txt) * (fsize * 0.62) + 10.0)
            nh = fsize + 6.0
            prev.set("x", f"{nx - nw / 2.0:.1f}")
            prev.set("y", f"{ny - fsize * 0.86:.1f}")
            prev.set("width", f"{nw:.1f}")
            prev.set("height", f"{nh:.1f}")


def build_frame_svg(
    base_frames,
    base_blocks,
    base_labels,
    wires_geom,
    junctions,
    type_cfg,
    stage: int,
    t_global: float,
    t_stage: float,
    speed: float,
    show_dots: bool = True,
    ctrl_phase_override: float | None = None,
    data_phase_override: float | None = None,
) -> bytes:
    """Construct complete standalone SVG bytes for a single animation frame."""
    svg = etree.Element(
        f"{{{SVG_NS}}}svg",
        nsmap=NSMAP,
        width=f"{int(VIEWBOX_W)}",
        height=f"{int(VIEWBOX_H)}",
        viewBox=f"0 0 {int(VIEWBOX_W)} {int(VIEWBOX_H)}",
    )

    # Pure white background
    etree.SubElement(
        svg,
        f"{{{SVG_NS}}}rect",
        x="0",
        y="0",
        width=f"{int(VIEWBOX_W)}",
        height=f"{int(VIEWBOX_H)}",
        fill="#ffffff",
    )

    # 1. Static frames
    frames_el = copy.deepcopy(base_frames)
    svg.append(frames_el)

    # Collect active wires/blocks up to current stage (cumulative, matching HTML)
    active_wires = set()
    current_stage_wires = set()
    active_blocks = set()
    for s in range(1, stage + 1):
        st = type_cfg["stages"].get(str(s))
        if not st:
            continue
        for w in st["wires"]:
            active_wires.add(w)
        for b in st["blocks"]:
            active_blocks.add(b)
        if s == stage:
            for w in st["wires"]:
                current_stage_wires.add(w)

    type_color = type_cfg["color"]

    # 2. Blocks with active/dimmed styling & MUX port highlighting
    blocks_el = copy.deepcopy(base_blocks)
    for blk in blocks_el.xpath('.//*[@class="hw-block"]'):
        blk_id = blk.get("id", "")
        shapes = blk.xpath('.//*[@class="block-shape"]')
        is_active = blk_id in active_blocks
        if is_active:
            for sh in shapes:
                sh.set("fill", hex_to_tint(type_color, 0.08))
                sh.set("stroke", type_color)
                sh.set("stroke-width", "2.6")
        else:
            blk.set("opacity", "0.45")
            for sh in shapes:
                sh.set("fill", "#ffffff")
                sh.set("stroke", "#0f172a")
                sh.set("stroke-width", "1.3")

    # Highlight selected MUX port numbers
    mux_sel = type_cfg.get("muxSel", {})
    for mx, port in mux_sel.items():
        pid = f"{mx}-p{port}"
        found = blocks_el.xpath(f'.//*[@id="{pid}"]')
        if found:
            el = found[0]
            el.set("fill", "#059669" if mx in ("mx3", "mx4") else type_color)
            el.set("font-size", "22")

    svg.append(blocks_el)

    # 3. Wires, overlays, and moving pulses
    layer_wires = etree.SubElement(svg, f"{{{SVG_NS}}}g", id="layer-wires")
    layer_overlays = etree.SubElement(svg, f"{{{SVG_NS}}}g", id="layer-overlays")
    layer_pulses = etree.SubElement(svg, f"{{{SVG_NS}}}g", id="layer-pulses")

    # Animation timing matching HTML speed=1.8:
    # --anim-dur = (1.0 / speed).toFixed(2) -> 0.56s for flowDash (23px per 0.56s)
    # dot dur    = (1.35 / speed).toFixed(2) -> 0.75s for animateMotion (0 -> 1)
    flow_dur = round(1.0 / speed, 2)
    dot_dur = round(1.35 / speed, 2)
    data_phase = data_phase_override if data_phase_override is not None else 23.0 * (t_global / flow_dur)
    ctrl_phase = ctrl_phase_override if ctrl_phase_override is not None else 23.0 * (t_global / flow_dur)

    # Draw dimmed wires first, then active wires on top so active wires are crisp
    ordered_wire_ids = [
        wid for wid in wires_geom if wid not in active_wires
    ] + [
        wid for wid in wires_geom if wid in active_wires
    ]

    for wid in ordered_wire_ids:
        w = wires_geom[wid]
        cfg = w["cfg"]
        pts = w["pts"]
        is_active = wid in active_wires

        if not is_active:
            if cfg.get("onlyWhenActive"):
                continue
            p_d = shortened_path_d(pts, 4.0) if cfg.get("arrow") else w["d"]
            etree.SubElement(
                layer_wires,
                f"{{{SVG_NS}}}path",
                d=p_d,
                fill="none",
                stroke="#cbd5e1",
                **{"stroke-width": "1.15", "stroke-linejoin": "miter"},
                opacity="0.48",
            )
            if cfg.get("arrow"):
                poly = arrowhead_polygon(pts, length=7.0, width=5.0)
                if poly:
                    etree.SubElement(
                        layer_wires,
                        f"{{{SVG_NS}}}polygon",
                        points=poly,
                        fill="#cbd5e1",
                        opacity="0.48",
                    )
            continue

        # Active wire (slightly bolder for projector visibility)
        cat = cfg["cat"]
        if cat == "pc":
            stroke_col = "#059669"
            stroke_w = 3.8
            arr_len, arr_w = 12.5, 9.0
        elif cat == "ctrl":
            stroke_col = cfg.get("ctrlColor") or "#f59e0b"
            stroke_w = 3.1
            arr_len, arr_w = 11.5, 8.2
        else:
            stroke_col = type_color
            stroke_w = 4.0
            arr_len, arr_w = 13.0, 9.4

        trim_pts = trim_polyline_end(pts, arr_len * 0.65) if cfg.get("arrow") else pts
        trim_segs, trim_total = polyline_metrics(trim_pts)
        p_d = points_to_d(trim_pts)

        if cat == "ctrl":
            dash_d = dashed_polyline_d(trim_segs, trim_total, dash_len=8.0, gap_len=4.0, phase=ctrl_phase)
            if dash_d:
                etree.SubElement(
                    layer_wires,
                    f"{{{SVG_NS}}}path",
                    d=dash_d,
                    fill="none",
                    stroke=stroke_col,
                    **{
                        "stroke-width": f"{stroke_w:.2f}",
                        "stroke-linejoin": "miter",
                        "stroke-linecap": "butt",
                    },
                )
        else:
            etree.SubElement(
                layer_wires,
                f"{{{SVG_NS}}}path",
                d=p_d,
                fill="none",
                stroke=stroke_col,
                **{
                    "stroke-width": f"{stroke_w:.2f}",
                    "stroke-linejoin": "miter",
                },
            )

        if cfg.get("arrow"):
            poly = arrowhead_polygon(pts, length=arr_len, width=arr_w)
            if poly:
                etree.SubElement(
                    layer_wires,
                    f"{{{SVG_NS}}}polygon",
                    points=poly,
                    fill=stroke_col,
                )

        # Flowing white pulse overlay on active non-ctrl wires (explicit geometric dashes)
        if cat != "ctrl":
            ov_d = dashed_polyline_d(trim_segs, trim_total, dash_len=5.0, gap_len=18.0, phase=data_phase)
            if ov_d:
                etree.SubElement(
                    layer_overlays,
                    f"{{{SVG_NS}}}path",
                    d=ov_d,
                    fill="none",
                    stroke="#ffffff",
                    **{
                        "stroke-width": "2.4",
                        "stroke-linecap": "round",
                        "stroke-linejoin": "round",
                    },
                    opacity="0.9",
                )

        # Moving glowing dot along newly activated stage wires
        if show_dots and wid in current_stage_wires and cat != "ctrl":
            dot_col = "#10b981" if cat == "pc" else type_color
            frac = (t_stage % dot_dur) / dot_dur
            dx, dy = point_along_polyline(w["segs"], w["total"], frac)
            # Soft glow halo (layered translucent circles for crisp vector rendering)
            etree.SubElement(
                layer_pulses,
                f"{{{SVG_NS}}}circle",
                cx=f"{dx:.2f}",
                cy=f"{dy:.2f}",
                r="10.0",
                fill=dot_col,
                opacity="0.18",
            )
            etree.SubElement(
                layer_pulses,
                f"{{{SVG_NS}}}circle",
                cx=f"{dx:.2f}",
                cy=f"{dy:.2f}",
                r="7.4",
                fill=dot_col,
                opacity="0.32",
            )
            etree.SubElement(
                layer_pulses,
                f"{{{SVG_NS}}}circle",
                cx=f"{dx:.2f}",
                cy=f"{dy:.2f}",
                r="5.2",
                fill=dot_col,
                stroke="#ffffff",
                **{"stroke-width": "1.6"},
            )

    # Junction dots (matching HTML)
    for cx, cy in junctions:
        etree.SubElement(
            layer_wires,
            f"{{{SVG_NS}}}circle",
            cx=str(cx),
            cy=str(cy),
            r="2.6",
            fill="#334155",
        )

    # 4. Static labels
    labels_el = copy.deepcopy(base_labels)
    svg.append(labels_el)

    # 5. Live Control Value Badges (enlarged for presentation readability)
    layer_badges = etree.SubElement(svg, f"{{{SVG_NS}}}g", id="layer-badges")
    if stage >= 2:
        for b in type_cfg.get("badges", []):
            bx, by = float(b["x"]), float(b["y"])
            text = b["text"]
            bg = b["bg"]
            # Slight position nudges for dense badge zones (e.g., B_T / B_NT / JALR)
            if text.startswith("pc_src="):
                bx, by = 948.0, 1072.0
            elif text.startswith("sel="):
                bx, by = 852.0, 1002.0
            elif text == "→ & ~1":
                bx, by = 1058.0, 442.0
            bw = max(62.0, len(text) * 10.0 + 18.0)
            bh = 28.0
            etree.SubElement(
                layer_badges,
                f"{{{SVG_NS}}}rect",
                x=f"{bx - bw / 2.0:.2f}",
                y=f"{by - bh / 2.0:.2f}",
                width=f"{bw:.2f}",
                height=f"{bh:.1f}",
                rx="6",
                ry="6",
                fill=bg,
                stroke="#ffffff",
                **{"stroke-width": "1.6"},
            )
            t_el = etree.SubElement(
                layer_badges,
                f"{{{SVG_NS}}}text",
                x=f"{bx:.2f}",
                y=f"{by + 5.3:.2f}",
                fill="#ffffff",
                **{
                    "font-family": "DejaVu Sans, sans-serif",
                    "font-size": "15.0",
                    "font-weight": "700",
                    "text-anchor": "middle",
                },
            )
            t_el.text = text

    # Normalize font families so MuPDF renders crisp sans-serif text everywhere
    for t_node in svg.xpath(".//*[local-name()='text']"):
        if not t_node.get("font-family"):
            t_node.set("font-family", "DejaVu Sans, sans-serif")

    return etree.tostring(svg, xml_declaration=True, encoding="utf-8")


def svg_bytes_to_pil(svg_bytes: bytes, out_width: int) -> Image.Image:
    """Rasterize SVG bytes to an RGB PIL Image of exact width `out_width`."""
    scale = out_width / VIEWBOX_W
    doc = pymupdf.open(stream=svg_bytes, filetype="svg")
    try:
        page = doc[0]
        pix = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), alpha=False)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    finally:
        doc.close()
    return img


def build_delta_gif_frames(rgb_frames: list[Image.Image]) -> tuple[list[Image.Image], int]:
    """
    Quantize all frames with a single shared 255-color FASTOCTREE palette
    (index 255 reserved for GIF delta transparency) built from full-resolution
    frames across all 5 stages so thin dark text and colored tags keep exact
    crisp hues, then mark unchanged pixels between consecutive frames as
    transparent.
    """
    n = len(rgb_frames)
    # Pick up to 5 full-resolution frames spread evenly across the animation
    k = min(5, n)
    sample_indices = sorted(set(int(round(i * (n - 1) / max(1, k - 1))) for i in range(k)))
    w, h = rgb_frames[0].size
    stack = Image.new("RGB", (w, h * len(sample_indices)), (255, 255, 255))
    for i, fi in enumerate(sample_indices):
        stack.paste(rgb_frames[fi], (0, i * h))

    pal_img = stack.quantize(colors=255, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    raw_pal = pal_img.getpalette()
    if len(raw_pal) < 256 * 3:
        raw_pal = raw_pal + [0] * (256 * 3 - len(raw_pal))
    trans_idx = 255

    q_arrays = []
    for fr in rgb_frames:
        q = fr.quantize(palette=pal_img, dither=Image.Dither.NONE)
        q_arrays.append(np.asarray(q, dtype=np.uint8))

    out_frames = []
    f0 = Image.fromarray(q_arrays[0], mode="P")
    f0.putpalette(raw_pal)
    out_frames.append(f0)

    for i in range(1, n):
        cur = q_arrays[i]
        prev = q_arrays[i - 1]
        delta = np.where(cur == prev, trans_idx, cur).astype(np.uint8)
        fi = Image.fromarray(delta, mode="P")
        fi.putpalette(raw_pal)
        out_frames.append(fi)

    return out_frames, trans_idx


def export_type_gif(
    type_cfg,
    base_frames,
    base_blocks,
    base_labels,
    wires_geom,
    junctions,
    out_path: Path,
    speed: float,
    fps: int,
    out_width: int,
    mode: str = "steady",
    save_sample_png: Path | None = None,
):
    """Render and save an infinitely looping optimized GIF."""
    frame_ms = int(round(1000.0 / fps))   # 40ms at 25fps
    dt = frame_ms / 1000.0
    rgb_frames = []

    if mode == "steady":
        # Final stage (all 5 stages active), wires-only seamless loop at exact 1.8x speed:
        # flow_dur = round(1.0 / 1.8, 2) = 0.56s -> 14 frames * 40ms = 0.56s exact!
        # Data/PC white overlay shifts 23px (1 exact period) and ctrl dashes shift 24px (2 exact periods)
        # so the loop wraps around with zero visual seam.
        flow_dur = round(1.0 / speed, 2)
        n_frames = max(6, int(round(flow_dur / dt)))
        for f_idx in range(n_frames):
            frac = f_idx / n_frames
            svg_bytes = build_frame_svg(
                base_frames=base_frames,
                base_blocks=base_blocks,
                base_labels=base_labels,
                wires_geom=wires_geom,
                junctions=junctions,
                type_cfg=type_cfg,
                stage=5,
                t_global=f_idx * dt,
                t_stage=0.0,
                speed=speed,
                show_dots=False,
                data_phase_override=23.0 * frac,
                ctrl_phase_override=24.0 * frac,
            )
            img = svg_bytes_to_pil(svg_bytes, out_width)
            rgb_frames.append(img)
            if save_sample_png and f_idx == n_frames // 2:
                img.save(save_sample_png)
    else:
        # Progressive 5-stage animation matching HTML intervalMs = round(1750 / speed)
        stage_sec_exact = round(1750.0 / speed) / 1000.0
        frames_per_stage = max(1, int(round(stage_sec_exact / dt)))
        t_global = 0.0
        for stage in range(1, 6):
            for f_idx in range(frames_per_stage):
                t_stage = f_idx * dt
                svg_bytes = build_frame_svg(
                    base_frames=base_frames,
                    base_blocks=base_blocks,
                    base_labels=base_labels,
                    wires_geom=wires_geom,
                    junctions=junctions,
                    type_cfg=type_cfg,
                    stage=stage,
                    t_global=t_global,
                    t_stage=t_stage,
                    speed=speed,
                    show_dots=True,
                )
                img = svg_bytes_to_pil(svg_bytes, out_width)
                rgb_frames.append(img)
                if save_sample_png and stage == 3 and f_idx == frames_per_stage // 2:
                    img.save(save_sample_png)
                t_global += dt

    p_frames, trans_idx = build_delta_gif_frames(rgb_frames)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    p_frames[0].save(
        out_path,
        save_all=True,
        append_images=p_frames[1:],
        duration=frame_ms,
        loop=0,
        optimize=True,
        transparency=trans_idx,
        disposal=1,
    )
    size_kb = out_path.stat().st_size / 1024.0
    total_sec = len(p_frames) * dt
    return len(p_frames), total_sec, size_kb


def main():
    ap = argparse.ArgumentParser(description="Export RV32I datapath 1.8x animations as GIFs.")
    ap.add_argument("--html", default="RV32I_CPU_datapath_flow.html", help="Path to HTML file")
    ap.add_argument("--out-dir", default="gif_1.8x", help="Output directory for GIFs")
    ap.add_argument("--speed", type=float, default=DEFAULT_SPEED, help="Animation speed multiplier")
    ap.add_argument("--fps", type=int, default=DEFAULT_FPS, help="Frames per second (25 => 40ms/frame)")
    ap.add_argument("--width", type=int, default=DEFAULT_WIDTH, help="Output width in pixels")
    ap.add_argument("--mode", choices=["steady", "stages"], default="steady",
                    help="steady = final stage wire-only seamless flow (default); stages = 5-stage progression")
    ap.add_argument("--types", nargs="*", help="Optional subset of type IDs (e.g. R I IL)")
    ap.add_argument("--sample-png", default=None, help="Optional path to save a sample stage-3 PNG")
    args = ap.parse_args()

    html_path = Path(args.html).resolve()
    out_dir = Path(args.out_dir).resolve()

    data = extract_js_data(html_path)
    base_frames, base_blocks, base_labels = extract_svg_layers(html_path)
    apply_presentation_typography(base_frames, base_blocks, base_labels)

    wires_geom = {}
    for wid, cfg in data["WIRES"].items():
        pts = parse_ortho_path(cfg["d"])
        segs, total = polyline_metrics(pts)
        wires_geom[wid] = {
            "cfg": cfg,
            "d": cfg["d"],
            "pts": pts,
            "segs": segs,
            "total": total,
        }

    target_types = [t for t in data["TYPES"] if t["id"] != "ALL"]
    if args.types:
        wanted = set(args.types)
        target_types = [t for t in target_types if t["id"] in wanted]

    t0 = time.time()
    print(f"Exporting {len(target_types)} types at {args.speed}x speed ({args.mode} mode, {args.fps} fps, width={args.width}px)...")
    for tp in target_types:
        tid = tp["id"]
        fname = FILENAME_MAP.get(tid, f"{tid}.gif")
        out_path = out_dir / fname
        st0 = time.time()
        n_frames, total_sec, size_kb = export_type_gif(
            type_cfg=tp,
            base_frames=base_frames,
            base_blocks=base_blocks,
            base_labels=base_labels,
            wires_geom=wires_geom,
            junctions=data["JUNCTIONS"],
            out_path=out_path,
            speed=args.speed,
            fps=args.fps,
            out_width=args.width,
            mode=args.mode,
            save_sample_png=Path(args.sample_png) if args.sample_png else None,
        )
        elapsed = time.time() - st0
        print(
            f"  [OK] {tid:5s} ({tp['label']:18s}) -> {out_path.name:24s} | "
            f"{n_frames} frames, {total_sec:.2f}s loop, {size_kb:6.1f} KB ({elapsed:.1f}s)"
        )
    print(f"Done in {time.time() - t0:.1f}s -> {out_dir}")


if __name__ == "__main__":
    main()
