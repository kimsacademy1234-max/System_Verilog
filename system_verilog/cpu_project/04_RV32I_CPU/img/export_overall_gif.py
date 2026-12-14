#!/usr/bin/env python3
"""전체 블록도 GIF : 데이터 패스별 신호선 색 구분.
export_datapath_gifs.py 의 도형·배선을 그대로 쓰고 색과 강조 순서만 다르게 그린다.
 0 단계 : 전체 경로 동시 표시,  1~6 단계 : 경로 하나씩 강조
"""
import copy, sys
from pathlib import Path
import numpy as np
from lxml import etree
from PIL import Image
import export_datapath_gifs as g

HERE = Path(__file__).resolve().parent
OUT = HERE / "gif_1.8x" / "00_Overall_datapath.gif"
NS = f"{{{g.SVG_NS}}}"
COL = {1: "#2563eb", 2: "#dc2626", 3: "#0891b2", 4: "#9333ea", 5: "#15803d", 6: "#e08600"}

PATHS = {
    1: ["w_pc_to_rom", "w_rom_to_bus", "w_bus_to_cu_f7", "w_bus_to_cu_f3", "w_bus_to_cu_op",
        "w_bus_to_ra1", "w_bus_to_ra2", "w_bus_to_wa", "w_bus_to_imm"],
    2: ["w_rd1_to_alu", "w_rd2_to_mx1", "w_imm_to_mx1", "w_mx1_to_alu", "x_alu_out"],
    3: ["w_alu_to_daddr", "w_rd2_to_ram", "w_ram_to_wb1"],
    4: ["w_alu_to_wb0", "w_imm_to_wb2", "w_add1_to_wb3", "w_add0_to_wb4", "w_wb_to_wd"],
    5: ["w_pc_to_add1", "w_pc_to_add0", "w_const4_to_add0", "w_imm_to_add1", "w_add1_to_mx4",
        "w_jalr_target_to_mx4", "w_mx4_to_mx3", "w_add0_to_mx3", "w_mx3_to_pc"],
}
BLOCKS = {
    1: ["pc", "rom", "cu", "rf", "imm"], 2: ["rf", "imm", "mx1", "alu"], 3: ["alu", "rf", "ram", "mx2"],
    4: ["mx2", "rf"], 5: ["pc", "imm", "add0", "add1", "mx4", "mx3"], 6: ["cu", "cmp", "and", "or"],
}
EXTRA = {4: ["w_ram_to_wb1"]}          # 강조할 때 함께 보이는 다른 경로의 선 (색은 원래 경로 색)
MARK = {1: (275, 860), 2: (780, 330), 3: (1172, 420), 4: (750, 705), 5: (760, 1240), 6: (1095, 560)}
ORDER = [4, 3, 5, 2, 1, 6]             # 겹치는 구간은 뒤에 그린 색이 보인다


def sub(p, tag, **kw):
    return etree.SubElement(p, NS + tag, **{k.replace("_", "-"): str(v) for k, v in kw.items()})


def draw_wire(layer, w, col, ctrl, frac):
    pts, arrow = w["pts"], w["cfg"].get("arrow")
    sw, al, aw = (3.1, 11.5, 8.2) if ctrl else (4.2, 13.0, 9.6)
    tp = g.trim_polyline_end(pts, al * 0.65) if arrow else pts
    segs, total = g.polyline_metrics(tp)
    d = g.dashed_polyline_d(segs, total, 8.0, 4.0, 24.0 * frac) if ctrl else g.points_to_d(tp)
    sub(layer, "path", d=d, fill="none", stroke=col, stroke_width=sw, stroke_linejoin="miter")
    if arrow:
        sub(layer, "polygon", points=g.arrowhead_polygon(pts, al, aw), fill=col)
    if not ctrl:
        ov = g.dashed_polyline_d(segs, total, 5.0, 18.0, 23.0 * frac)
        if ov:
            sub(layer, "path", d=ov, fill="none", stroke="#ffffff", stroke_width=2.4,
                stroke_linecap="round", opacity="0.9")


def frame(base, wires, junc, owner, phase, frac):
    F, B, L = base
    svg = etree.Element(NS + "svg", nsmap=g.NSMAP, width="1540", height="1290", viewBox="0 0 1540 1290")
    sub(svg, "rect", x=0, y=0, width=1540, height=1290, fill="#ffffff")
    svg.append(copy.deepcopy(F))
    bl = copy.deepcopy(B)
    on = {"blk-" + b for b in BLOCKS.get(phase, [])}
    for blk in bl.xpath('.//*[@class="hw-block"]'):
        act = blk.get("id") in on
        for sh in blk.xpath('.//*[@class="block-shape"]'):
            sh.set("fill", g.hex_to_tint(COL[phase], 0.10) if act else "#ffffff")
            sh.set("stroke", COL[phase] if act else "#0f172a")
            sh.set("stroke-width", "3" if act else "2")
        if phase and not act:
            blk.set("opacity", "0.45")
    svg.append(bl)
    lw = sub(svg, "g")
    show = set(wires) if phase == 0 else set(PATHS[phase]) | set(EXTRA.get(phase, []))
    for wid, w in wires.items():
        if wid not in show and wid != "x_alu_out":
            sub(lw, "path", d=g.points_to_d(w["pts"]), fill="none", stroke="#cbd5e1", stroke_width=1.4, opacity="0.7")
    for p in ORDER:
        for wid in PATHS[p]:
            if wid in show:
                draw_wire(lw, wires[wid], COL[p], p == 6, frac)
    for cx, cy in junc:
        sub(lw, "circle", cx=cx, cy=cy, r=3.2, fill="#334155")
    svg.append(copy.deepcopy(L))
    lm = sub(svg, "g")
    for p, (x, y) in MARK.items():
        dim = phase and phase != p
        big = phase == p
        sub(lm, "circle", cx=x, cy=y, r=24 if big else 19, fill="#cbd5e1" if dim else COL[p],
            stroke="#ffffff", stroke_width=3)
        t = sub(lm, "text", x=x, y=y + (10 if big else 8), fill="#ffffff", font_size=28 if big else 23,
                font_weight=700, text_anchor="middle")
        t.text = str(p)
    for t in svg.xpath(".//*[local-name()='text']"):
        if not t.get("font-family"):
            t.set("font-family", "DejaVu Sans, sans-serif")
    return etree.tostring(svg, xml_declaration=True, encoding="utf-8")


def setup():
    html = HERE / "RV32I_CPU_datapath_flow.html"
    data = g.extract_js_data(html)
    F, B, L = g.extract_svg_layers(html)
    g.apply_presentation_typography(F, B, L)
    for t in B.xpath(".//*[local-name()='text']"):       # 주요 블록 이름 확대
        s = (t.text or "").strip(); x = float(t.get("x"))
        if s == "Control Unit": t.set("font-size", "31"); t.set("y", "100")
        elif s in ("ROM", "Instruction", "RAM", "Data") or (s == "Memory"): t.set("font-size", "26")
        elif s == "Register file": t.set("font-size", "21"); t.set("y", "494")
        elif s == "imm_Extend": t.set("font-size", "23")
        elif s == "PC": t.set("font-size", "32"); t.set("y", "1126")
        if s == "ROM": t.set("y", "184")
        elif s == "Instruction": t.set("y", "215")
        elif s == "Memory": t.set("y", "246" if x < 200 else "236")
        elif s == "RAM": t.set("y", "174")
        elif s == "Data": t.set("y", "205")
    ctrl_tag = {"branch", "jal", "jalr"}
    for layer in (B, L):                                 # 타입별 태그 색 → 경로 색 의미와 충돌하지 않게 통일
        for r in layer.xpath(".//*[local-name()='rect'][@stroke]"):
            n = r.getnext()
            r.set("stroke", COL[6] if n is not None and (n.text or "").strip() in ctrl_tag else "#64748b")
    wires = {}
    cfgs = {k: v for k, v in data["WIRES"].items() if k != "w_alu_to_jalr"}
    cfgs["x_alu_out"] = {"d": "M 1000 420 H 1130", "arrow": False, "cat": "data"}
    PATHS[6] = [k for k, v in cfgs.items() if v["cat"] == "ctrl"]
    for k, v in cfgs.items():
        pts = g.parse_ortho_path(v["d"]); wires[k] = {"cfg": v, "pts": pts}
    owner = {w: p for p, ws in PATHS.items() for w in ws}
    miss = set(wires) - set(owner)
    assert not miss and sum(map(len, PATHS.values())) == len(wires), miss
    return (F, B, L), wires, data["JUNCTIONS"], owner


def main(width=1200, n=14, rep0=6, rep=4):
    base, wires, junc, owner = setup()
    if len(sys.argv) > 1:                                # 미리보기 : phase 번호들
        for p in sys.argv[2:]:
            g.svg_bytes_to_pil(frame(base, wires, junc, owner, int(p), .5), width).save(f"{sys.argv[1]}/ov{p}.png")
        return
    im = [[g.svg_bytes_to_pil(frame(base, wires, junc, owner, p, i / n), width) for i in range(n)] for p in range(7)]
    w, h = im[0][0].size
    st = Image.new("RGB", (w, h * 7))
    for p in range(7): st.paste(im[p][0], (0, h * p))
    pal = st.quantize(colors=255, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    raw = (pal.getpalette() + [0] * 768)[:768]
    q = [[np.asarray(f.quantize(palette=pal, dither=Image.Dither.NONE), np.uint8) for f in ph] for ph in im]
    seq = [q[p][i] for p in range(7) for _ in range(rep0 if p == 0 else rep) for i in range(n)]
    out, prev = [], None
    for a in seq:
        d = a if prev is None else np.where(a == prev, 255, a).astype(np.uint8)
        f = Image.fromarray(d, "P"); f.putpalette(raw); out.append(f); prev = a
    out[0].save(OUT, save_all=True, append_images=out[1:], duration=40, loop=0, transparency=255, disposal=1, optimize=False)
    step = OUT.parent / "00_Overall_steps"; step.mkdir(exist_ok=True)   # 클릭용 : 단계별 반복 GIF 7개
    for p in range(7):
        fs, prev = [], None
        for x in q[p]:
            d = x if prev is None else np.where(x == prev, 255, x).astype(np.uint8)
            f = Image.fromarray(d, "P"); f.putpalette(raw); fs.append(f); prev = x
        fs[0].save(step / f"{p}.gif", save_all=True, append_images=fs[1:], duration=40, loop=0, transparency=255, disposal=1, optimize=False)
    print(OUT, len(out), "frames", len(out) * .04, "s", OUT.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
