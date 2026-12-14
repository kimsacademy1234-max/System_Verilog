import copy
import json
import os
from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = "RV32I_발표_정안성.pptx"
DST = "RV32I_발표_정안성_v4.pptx"
WAVE_DIR = os.path.join(HERE, "wave4_reg")

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
P14_NS = "http://schemas.microsoft.com/office/powerpoint/2010/main"

ABI_NAMES = {
    "x8": "x8 (s0)",
    "x10": "x10 (a0)",
    "x11": "x11 (a1)",
    "x12": "x12 (a2)",
    "x13": "x13 (a3)",
    "x14": "x14 (a4)",
    "x15": "x15 (a5)",
    "x20": "x20 (s4)",
    "x21": "x21 (s5)",
    "x22": "x22 (s6)",
}


def find_shape(slide, name):
    for sh in slide.shapes:
        if sh.name == name:
            return sh
    return None


def set_rect(sh, x, y, w, h):
    sh.left = Inches(x)
    sh.top = Inches(y)
    sh.width = Inches(w)
    sh.height = Inches(h)


def set_single_run_text(shape, new_text):
    tf = shape.text_frame
    p = tf.paragraphs[0]
    if p.runs:
        p.runs[0].text = new_text
        for r in list(p.runs)[1:]:
            r._r.getparent().remove(r._r)
    else:
        p.text = new_text
    for extra_p in list(tf.paragraphs)[1:]:
        extra_p._p.getparent().remove(extra_p._p)


def set_multiline_text(shape, lines):
    tf = shape.text_frame
    paras = tf.paragraphs
    for i, line in enumerate(lines):
        if i < len(paras):
            p = paras[i]
            if p.runs:
                p.runs[0].text = line
                for r in list(p.runs)[1:]:
                    r._r.getparent().remove(r._r)
            else:
                p.text = line
        else:
            p = tf.add_paragraph()
            p.text = line


def add_comment_run(shape, comment_text, color=RGBColor(0x5B, 0x6B, 0x7A), size_pt=10.5):
    p = shape.text_frame.paragraphs[0]
    r = p.add_run()
    r.text = comment_text
    r.font.name = "Consolas"
    r.font.size = Pt(size_pt)
    r.font.bold = False
    r.font.color.rgb = color


def set_comment_line(shape, comment_text, color=RGBColor(0x5B, 0x6B, 0x7A), size_pt=10.5):
    tf = shape.text_frame
    p = tf.paragraphs[0]
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    r = p.add_run()
    r.text = comment_text
    r.font.name = "Consolas"
    r.font.size = Pt(size_pt)
    r.font.bold = False
    r.font.color.rgb = color


def insert_shape_after(slide, shape, after_name):
    spTree = slide.shapes._spTree
    target = None
    for el in spTree:
        for nv_tag in ("nvSpPr", "nvPicPr"):
            nv = el.find(f"{{{P_NS}}}{nv_tag}/{{{P_NS}}}cNvPr")
            if nv is not None and nv.get("name") == after_name:
                target = el
                break
        if target is not None:
            break
    if target is not None:
        spTree.remove(shape._element)
        spTree.insert(list(spTree).index(target) + 1, shape._element)


def insert_shape_before(slide, shape, before_name):
    spTree = slide.shapes._spTree
    target = None
    for el in spTree:
        nv = el.find(f"{{{P_NS}}}nvSpPr/{{{P_NS}}}cNvPr")
        if nv is not None and nv.get("name") == before_name:
            target = el
            break
    if target is not None:
        spTree.remove(shape._element)
        spTree.insert(list(spTree).index(target), shape._element)


def replace_picture_blob(slide, pic_shape, png_path, x, y, w, h):
    """Replace an existing picture's image in-place (keeps spid & z-order!)."""
    with open(png_path, "rb") as f:
        blob = f.read()
    img_part, new_rId = slide.part.get_or_add_image_part(png_path)
    # Ensure exact bytes (in case cache had older bytes)
    img_part._blob = blob
    blip = pic_shape._element.find(f".//{{{A_NS}}}blip")
    blip.set(f"{{{R_NS}}}embed", new_rId)
    set_rect(pic_shape, x, y, w, h)


def add_abi_box(slide, name, x, y, w, h, label, pt, after_pic_name):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.name = name
    sh.fill.solid()
    sh.fill.fore_color.rgb = RGBColor(0x00, 0x00, 0x00)
    sh.line.fill.background()
    tf = sh.text_frame
    tf.word_wrap = False
    tf.margin_left = Inches(0.03)
    tf.margin_right = Inches(0.03)
    tf.margin_top = Inches(0.0)
    tf.margin_bottom = Inches(0.0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    r = p.add_run()
    r.text = label
    r.font.name = "Consolas"
    r.font.size = Pt(pt)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x22, 0xD3, 0xEE)
    insert_shape_after(slide, sh, after_pic_name)
    return sh


def add_hex_hint(slide, name, x, y, w, h, text, pt, after_pic_name):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tb.name = name
    tf = tb.text_frame
    tf.word_wrap = False
    tf.margin_left = Inches(0.0)
    tf.margin_right = Inches(0.0)
    tf.margin_top = Inches(0.0)
    tf.margin_bottom = Inches(0.0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = text
    r.font.name = "Consolas"
    r.font.size = Pt(pt)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0xFB, 0xBF, 0x24)
    insert_shape_after(slide, tb, after_pic_name)
    return tb


def update_waveform_slide(slide, key, meta, sy, sh_box, cfg):
    """Replace waveform PNG with register-enriched version & realign ALL existing
    animated highlight shapes, result boxes, ovals, ABI boxes, and =hex labels.
    """
    sx = 0.35
    W, H, X0, cw, ncy = meta["W"], meta["H"], meta["X0"], meta["cw"], meta["ncy"]
    f = min(12.63 / W, sh_box / H)
    X = lambda p: sx + p * f
    Y = lambda p: sy + p * f

    pic_name = f"파형 {key}"
    pic = find_shape(slide, pic_name)
    replace_picture_blob(slide, pic, os.path.join(WAVE_DIR, f"{key}.png"), sx, sy, W * f, H * f)

    def cell(r0, r1, c0):
        _, _, A0, Z0 = meta["cells"][f"{r0}|{c0}"]
        y0, y1 = meta["y"][r0], meta["y"][r1] + 28
        return X(A0 + 4), Y(y0 - 1), (Z0 - A0 - 8) * f, (y1 - y0 + 2) * f

    # 1. Cycle highlight columns + top case ovals
    bot = H - 3
    for (a, b), rect_name, oval_name in cfg["cycles"]:
        xa, xb = X0 + cw * a, X0 + cw * b
        set_rect(find_shape(slide, rect_name), X(xa + 2), Y(14), (xb - xa - 4) * f, (bot - 14) * f)
        set_rect(find_shape(slide, oval_name), X((xa + xb) / 2) - 0.13, Y(14) - 0.13, 0.26, 0.26)

    # 2. SRCM dashed memory read boxes (IL)
    for (r0, r1, c0), rect_name in cfg.get("srcm", []):
        set_rect(find_shape(slide, rect_name), *cell(r0, r1, c0))

    # 3. Result cell boxes + left-edge number ovals
    d = 0.22
    for (r0, r1, c0), rect_name, oval_name in cfg["results"]:
        rx, ry, rw, rh = cell(r0, r1, c0)
        set_rect(find_shape(slide, rect_name), rx, ry, rw, rh)
        set_rect(find_shape(slide, oval_name), rx - d / 2, ry + (rh - d) / 2, d, d)

    # 4. Existing =hex labels & b_taken 0/1 labels
    cwp = 8.4
    pt_hex = round(cwp / 0.5498 * f * 72, 1)
    for (row, c0), shape_name in cfg.get("existing_hx", []):
        sh = find_shape(slide, shape_name)
        if row == "b_taken":
            A0 = X0 + cw * c0
            set_rect(sh, X(A0), Y(meta["y"][row]), cw * f, 28 * f)
        else:
            _, b_px, _, _ = meta["cells"][f"{row}|{c0}"]
            w_px = len(sh.text.strip()) * cwp + 4
            set_rect(sh, X(b_px + 4), Y(meta["y"][row]), w_px * f, 28 * f)
            for r in sh.text_frame.paragraphs[0].runs:
                r.font.size = Pt(pt_hex)

    # 5. Existing "마지막 명령 반복" label
    if "repeat_label" in cfg:
        q = X0 + cw * (ncy - 1)
        set_rect(find_shape(slide, cfg["repeat_label"]), X(q), Y(1), cw * f, 22 * f)

    # 6. Existing x15 (a5) ABI box
    abi_pt = round(max(7.8, pt_hex * 1.12), 1)
    if "existing_x15" in cfg:
        sh15 = find_shape(slide, cfg["existing_x15"])
        set_rect(sh15, X(2), Y(meta["y"]["x15"]), (X0 - 8) * f, 28 * f)
        for r in sh15.text_frame.paragraphs[0].runs:
            r.font.size = Pt(abi_pt)

    # 7. Add new ABI labels for added rs1/rs2 register rows
    for reg_key in cfg["new_regs"]:
        add_abi_box(
            slide,
            f"!!abi_{key}_{reg_key}",
            X(2),
            Y(meta["y"][reg_key]),
            (X0 - 8) * f,
            28 * f,
            ABI_NAMES[reg_key],
            abi_pt,
            pic_name,
        )

    # 8. Add crisp amber =0x... hex hints on decimal register rows where room fits
    for reg_key, c0, hex_str in cfg.get("new_reg_hx", []):
        _, b_px, _, Z0 = meta["cells"][f"{reg_key}|{c0}"]
        avail_px = Z0 - (b_px + 3) - 2
        hint_cwp = min(cwp, avail_px / (len(hex_str) + 0.3))
        hint_pt = round(max(6.2, hint_cwp / 0.5498 * f * 72), 1)
        w_in = max((avail_px) * f, 0.35)
        add_hex_hint(
            slide,
            f"!!hx_{key}_{reg_key}_{c0}",
            X(b_px + 3),
            Y(meta["y"][reg_key]),
            w_in,
            28 * f,
            hex_str,
            hint_pt,
            pic_name,
        )


def add_footnote_bar(slide, y_in, h_in, segments, font_pt=8.2):
    tb = slide.shapes.add_textbox(Inches(0.35), Inches(y_in), Inches(12.63), Inches(h_in))
    tb.name = "!!reg_init_note"
    tf = tb.text_frame
    tf.word_wrap = False
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.0)
    tf.margin_bottom = Inches(0.0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE

    tb.fill.solid()
    tb.fill.fore_color.rgb = RGBColor(0xF4, 0xF6, 0xF9)
    tb.line.color.rgb = RGBColor(0xDF, 0xE5, 0xEC)
    tb.line.width = Pt(0.5)

    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    for txt, fname, is_bold, rgb in segments:
        r = p.add_run()
        r.text = txt
        r.font.name = fname
        r.font.size = Pt(font_pt)
        r.font.bold = is_bold
        r.font.color.rgb = RGBColor(*rgb)
    return tb


def add_ra_overlay(slide, name, x_in, y_in, w_in, h_in, text, font_pt=10.0, text_rgb=(0xFF, 0xFF, 0xFF), insert_before_name=None):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x_in), Inches(y_in), Inches(w_in), Inches(h_in))
    sh.name = name
    sh.fill.solid()
    sh.fill.fore_color.rgb = RGBColor(0x0A, 0x0A, 0x0A)
    sh.line.fill.background()
    tf = sh.text_frame
    tf.word_wrap = False
    tf.margin_left = Inches(0.0)
    tf.margin_right = Inches(0.0)
    tf.margin_top = Inches(0.0)
    tf.margin_bottom = Inches(0.0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = "Consolas"
    r.font.size = Pt(font_pt)
    r.font.bold = True
    r.font.color.rgb = RGBColor(*text_rgb)

    if insert_before_name:
        insert_shape_before(slide, sh, insert_before_name)
    return sh


def clone_slide_at_end(prs, src_slide_idx):
    src = prs.slides[src_slide_idx]
    dst = prs.slides.add_slide(src.slide_layout)

    spTree_dst = dst.shapes._spTree
    for el in list(spTree_dst):
        tag = etree.QName(el.tag).localname
        if tag in ("sp", "grpSp", "graphicFrame", "cxnSp", "pic"):
            spTree_dst.remove(el)

    for el in src.shapes._spTree:
        tag = etree.QName(el.tag).localname
        if tag in ("sp", "grpSp", "graphicFrame", "cxnSp", "pic"):
            spTree_dst.append(copy.deepcopy(el))

    rId_map = {}
    for rel in src.part.rels.values():
        if "slide" in rel.reltype and not rel.is_external:
            new_rId = dst.part.relate_to(rel.target_part, rel.reltype)
            rId_map[rel.rId] = new_rId

    if rId_map:
        for el in spTree_dst.iter():
            for attr in (f"{{{R_NS}}}id", f"{{{R_NS}}}embed"):
                val = el.get(attr)
                if val in rId_map:
                    el.set(attr, rId_map[val])

    prs_el = prs.part._element
    sldIdLst = prs_el.find(f"{{{P_NS}}}sldIdLst")
    new_sld_id = sldIdLst[-1].get("id")
    sections = prs_el.findall(f".//{{{P14_NS}}}section")
    if sections:
        last_sec = sections[-1]
        sec_sldIdLst = last_sec.find(f"{{{P14_NS}}}sldIdLst")
        if sec_sldIdLst is not None:
            new_el = etree.SubElement(sec_sldIdLst, f"{{{P14_NS}}}sldId")
            new_el.set("id", new_sld_id)

    return dst


def main():
    with open(os.path.join(WAVE_DIR, "meta.json"), encoding="utf-8") as f:
        META = json.load(f)

    prs = Presentation(SRC)

    DARK = (0x1E, 0x29, 0x3B)
    MUTED = (0x47, 0x55, 0x69)
    BLUE = (0x1D, 0x4E, 0xD8)

    # =========================================================================
    # 1. Section 3: Replace waveforms with real register-row Verdi captures
    #    + realign ALL animated shapes + inline reg comments + bottom 별첨
    # =========================================================================

    # --- S06: R-Type ---
    s06 = prs.slides[5]
    set_comment_line(find_shape(s06, "Rectangle 7"), "// a3:max  a2:one  a4:min  a1:n  a5:r", size_pt=10.0)
    update_waveform_slide(
        s06, "R", META["R"], sy=4.04, sh_box=3.20,
        cfg=dict(
            cycles=[
                ((0, 1), "Rectangle 28", "Oval 29"),
                ((1, 2), "Rectangle 38", "Oval 39"),
                ((2, 3), "Rectangle 48", "Oval 49"),
                ((3, 5), "Rectangle 58", "Oval 59"),
            ],
            results=[
                (("x15", "x15", 1), "Rectangle 30", "Oval 31"),
                (("x15", "x15", 2), "Rectangle 40", "Oval 41"),
                (("x15", "x15", 3), "Rectangle 50", "Oval 51"),
                (("x15", "x15", 4), "Rectangle 60", "Oval 61"),
                (("x15", "x15", 5), "Rectangle 62", "Oval 63"),
            ],
            existing_hx=[
                (("alu_1", 2), "Rectangle 18"),
                (("x15", 3), "Rectangle 19"),
            ],
            existing_x15="Rectangle 20",
            repeat_label="Rectangle 21",
            new_regs=["x13", "x14", "x12", "x11"],
        ),
    )
    add_footnote_bar(s06, 7.26, 0.21, [
        ("※ 초기값 적재(XX → main 초반 PC 0x28~0x34)  ", "Noto Sans KR", True, DARK),
        ("lui a4,0x80000(x14) · addi a3,a4,-1(x13) · li a2,1(x12) · li a1,31(x11)", "Consolas", True, BLUE),
        ("  |  상세: 부록 A-7", "Noto Sans KR", False, MUTED),
    ])

    # --- S08: I-Type ---
    s08 = prs.slides[7]
    add_comment_run(find_shape(s08, "Rectangle 5"), "             // a0 (x10)")
    add_comment_run(find_shape(s08, "Rectangle 6"), "    // a4 (x14)")
    update_waveform_slide(
        s08, "I", META["I"], sy=4.04, sh_box=3.20,
        cfg=dict(
            cycles=[
                ((0, 1), "Rectangle 33", "Oval 34"),
                ((1, 2), "Rectangle 43", "Oval 44"),
                ((2, 4), "Rectangle 53", "Oval 54"),
            ],
            results=[
                (("x15", "x15", 1), "Rectangle 35", "Oval 36"),
                (("x15", "x15", 2), "Rectangle 45", "Oval 46"),
                (("x15", "x15", 3), "Rectangle 55", "Oval 56"),
                (("x15", "x15", 4), "Rectangle 57", "Oval 58"),
            ],
            existing_hx=[
                (("imm_extend", 0), "Rectangle 17"),
                (("imm_extend", 1), "Rectangle 18"),
                (("imm_extend", 2), "Rectangle 19"),
                (("imm_extend", 3), "Rectangle 20"),
                (("imm_extend", 4), "Rectangle 21"),
                (("x15", 1), "Rectangle 22"),
                (("x15", 2), "Rectangle 23"),
                (("x15", 3), "Rectangle 24"),
            ],
            existing_x15="Rectangle 25",
            repeat_label="Rectangle 26",
            new_regs=["x10", "x14"],
        ),
    )
    add_footnote_bar(s08, 7.26, 0.21, [
        ("※ 초기값 적재(XX → main 초반 PC 0x28 · 0x38)  ", "Noto Sans KR", True, DARK),
        ("addi a0,x0,0 (x10=0) · lui a4,0x80000 (x14=0x80000000)", "Consolas", True, BLUE),
        ("  |  상세: 부록 A-7", "Noto Sans KR", False, MUTED),
    ])

    # --- S10: IL-Type ---
    s10 = prs.slides[9]
    add_comment_run(find_shape(s10, "Rectangle 5"), "         // s0 (x8)")
    update_waveform_slide(
        s10, "IL", META["IL"], sy=3.45, sh_box=3.82,
        cfg=dict(
            cycles=[
                ((0, 1), "Rectangle 26", "Oval 27"),
                ((1, 3), "Rectangle 37", "Oval 38"),
                ((3, 5), "Rectangle 51", "Oval 52"),
                ((5, 6), "Rectangle 65", "Oval 66"),
            ],
            srcm=[
                (("m16", "m16", 0), "Rectangle 28"),
                (("m17", "m17", 1), "Rectangle 39"),
                (("m17", "m17", 2), "Rectangle 40"),
                (("m18", "m19", 3), "Rectangle 53"),
                (("m18", "m19", 4), "Rectangle 54"),
                (("m252", "m255", 5), "Rectangle 67"),
            ],
            results=[
                (("x15", "x15", 1), "Rectangle 29", "Oval 30"),
                (("x15", "x15", 2), "Rectangle 41", "Oval 42"),
                (("x15", "x15", 3), "Rectangle 43", "Oval 44"),
                (("x15", "x15", 4), "Rectangle 55", "Oval 56"),
                (("x15", "x15", 5), "Rectangle 57", "Oval 58"),
                (("x15", "x15", 6), "Rectangle 68", "Oval 69"),
            ],
            existing_x15="Rectangle 18",
            repeat_label="Rectangle 19",
            new_regs=["x8"],
        ),
    )
    add_footnote_bar(s10, 7.29, 0.19, [
        ("※ 초기값 적재(main 0x3C · 0x58~0x64)  ", "Noto Sans KR", True, DARK),
        ("addi s0,x0,0 (x8=0) · lui+addi+sw로 M[16..19]=7F 80 00 80 적재 · M[252..255]=FF×4", "Consolas", True, BLUE),
        (" (직전 S-Type)  |  상세: 부록 A-7", "Noto Sans KR", False, MUTED),
    ], font_pt=8.0)

    # --- S12: S-Type ---
    s12 = prs.slides[11]
    add_comment_run(find_shape(s12, "Rectangle 5"), "         // s0 (x8)")
    add_comment_run(find_shape(s12, "Rectangle 6"), "       // s4 (x20)")
    add_comment_run(find_shape(s12, "Rectangle 7"), "          // s5 (x21)")
    add_comment_run(find_shape(s12, "Rectangle 8"), "            // s6 (x22)")
    update_waveform_slide(
        s12, "S", META["S"], sy=3.45, sh_box=3.82,
        cfg=dict(
            cycles=[
                ((0, 1), "Rectangle 25", "Oval 26"),
                ((1, 2), "Rectangle 35", "Oval 36"),
                ((2, 3), "Rectangle 45", "Oval 46"),
            ],
            results=[
                (("m252", "m255", 1), "Rectangle 27", "Oval 28"),
                (("m2", "m3", 2), "Rectangle 37", "Oval 38"),
                (("m0", "m0", 3), "Rectangle 47", "Oval 48"),
            ],
            repeat_label="Rectangle 18",
            new_regs=["x8", "x20", "x21", "x22"],
        ),
    )
    add_footnote_bar(s12, 7.29, 0.19, [
        ("※ 초기값 적재(XX → main 초반 PC 0x3C~0x48)  ", "Noto Sans KR", True, DARK),
        ("addi s0,x0,0 · addi s4,x0,-1 · lui s5,0x10 · addi s6,x0,256 · M[0..3]=AA×4", "Consolas", True, BLUE),
        ("  |  상세: 부록 A-7", "Noto Sans KR", False, MUTED),
    ], font_pt=8.0)

    # --- S14: B-Type ---
    s14 = prs.slides[13]
    update_waveform_slide(
        s14, "B", META["B"], sy=4.04, sh_box=3.20,
        cfg=dict(
            cycles=[
                ((0, 1), "Rectangle 30", "Oval 31"),
                ((1, 2), "Rectangle 40", "Oval 41"),
                ((2, 3), "Rectangle 50", "Oval 51"),
                ((3, 4), "Rectangle 60", "Oval 61"),
            ],
            results=[
                (("pc", "pc", 1), "Rectangle 32", "Oval 33"),
                (("pc", "pc", 2), "Rectangle 42", "Oval 43"),
                (("pc", "pc", 3), "Rectangle 52", "Oval 53"),
                (("pc", "pc", 4), "Rectangle 62", "Oval 63"),
            ],
            existing_hx=[
                (("imm_extend", 0), "Rectangle 18"),
                (("alu_0", 2), "Rectangle 19"),
                (("b_taken", 0), "Rectangle 20"),
                (("b_taken", 1), "Rectangle 21"),
                (("b_taken", 2), "Rectangle 22"),
                (("b_taken", 3), "Rectangle 23"),
            ],
            new_regs=["x14", "x13", "x20", "x10"],
        ),
    )
    add_footnote_bar(s14, 7.26, 0.21, [
        ("※ 초기값 적재(XX → main 초반 PC 0x28~0x40)  ", "Noto Sans KR", True, DARK),
        ("lui a4,0x80000(x14) · addi a3,a4,-1(x13) · addi s4,x0,-1(x20) · addi a0,x0,0(x10)", "Consolas", True, BLUE),
        ("  |  상세: 부록 A-7", "Noto Sans KR", False, MUTED),
    ])

    # --- S16: JAL (ra hex overlays + table + footnote) ---
    s16 = prs.slides[15]
    set_multiline_text(find_shape(s16, "Rectangle 22"), ["PC = 800 (0x320)", "ra = 0xD4 (main 복귀)"])
    set_multiline_text(find_shape(s16, "Rectangle 44"), ["PC = 240 (0x0F0)", "ra = 0xD4 그대로"])
    add_ra_overlay(s16, "!!jal_ra1", 5.98, 6.95, 1.50, 0.21, "0xD4 (main)", font_pt=10.5, insert_before_name="Rectangle 27")
    add_ra_overlay(s16, "!!jal_ra2", 9.05, 6.95, 1.10, 0.21, "0xD4", font_pt=10.5, insert_before_name="Rectangle 27")
    add_footnote_bar(s16, 7.28, 0.20, [
        ("※ ra(x1) 초기값 XX → ", "Noto Sans KR", True, DARK),
        ("PC 0xD0(208) jal 실행으로 복귀 주소 PC+4 = 0xD4 (212, main 에필로그) 저장", "Consolas", True, BLUE),
        ("  |  rd = x0 점프 시 ra 유지  (상세: 부록 A-7)", "Noto Sans KR", False, MUTED),
    ])

    # --- S18: JALR (C comment + ra hex overlays + table + footnote) ---
    s18 = prs.slides[17]
    set_comment_line(find_shape(s18, "Rectangle 7"), "// s1(x9)=0x00C, s2(x18)=0x00D", size_pt=11.0)
    set_multiline_text(find_shape(s18, "Rectangle 26"), ["PC = 12 (0x00C)", "ra = 0x114 (odd)"])
    set_multiline_text(find_shape(s18, "Rectangle 39"), ["PC = 12 (0x00C)", "13 & ~1 = 12 · ra = 0x118"])
    set_multiline_text(find_shape(s18, "Rectangle 52"), ["PC = 0x114, 0x118", "PC + 4는 저장하지 않음"])
    add_ra_overlay(s18, "!!jalr_ra0", 2.93, 6.96, 1.00, 0.20, "0xD4", font_pt=10.0, insert_before_name="Rectangle 32")
    add_ra_overlay(s18, "!!jalr_ra1", 4.93, 6.96, 1.40, 0.20, "0x114 (odd)", font_pt=10.0, insert_before_name="Rectangle 32")
    add_ra_overlay(s18, "!!jalr_ra2", 7.13, 6.96, 1.40, 0.20, "0x114 (odd)", font_pt=10.0, insert_before_name="Rectangle 32")
    add_ra_overlay(s18, "!!jalr_ra3", 9.32, 6.96, 1.40, 0.20, "0x118 (lui)", font_pt=10.0, insert_before_name="Rectangle 32")
    add_footnote_bar(s18, 7.27, 0.21, [
        ("※ 초기값 적재(XX → next 초반 PC 0x100~0x10C)  ", "Noto Sans KR", True, DARK),
        ("auipc+addi로 s1(x9)=0x00C(12) · s2(x18)=0x00D(13) 적재", "Consolas", True, BLUE),
        ("  |  ra: 0xD4 → 0x114(odd) → 0x118(lui)  (상세: 부록 A-7)", "Noto Sans KR", False, MUTED),
    ])

    # =========================================================================
    # 2. Section 4: Unify ALL ra waveform badges & callouts to 0xHEX(target)
    # =========================================================================

    # --- S32 ~ S39 (bubble_sort call & frame Morph group) ---
    for idx in range(32, 40):
        s = prs.slides[idx - 1]
        sh_r2 = find_shape(s, "!!bs_r2")
        if sh_r2 is not None:
            set_single_run_text(sh_r2, "0x68(lui)")
            sh_r2.width = Inches(1.06)
        sh_f0 = find_shape(s, "!!bs_f0")
        if sh_f0 is not None:
            set_single_run_text(sh_f0, "0x68(lui)")
    set_single_run_text(find_shape(prs.slides[31], "!!bs_r2n"), "ra = 0x68 (lui)")
    set_single_run_text(find_shape(prs.slides[32], "!!bs_f0n"), "ra = 0x68 (lui 복귀)")

    # --- S44 ~ S51 (swap call & frame Morph group) ---
    for idx in range(44, 52):
        s = prs.slides[idx - 1]
        sh_r2c = find_shape(s, "!!d_r2c")
        if sh_r2c is not None:
            set_single_run_text(sh_r2c, "0x100(i++)")
            sh_r2c.width = Inches(1.06)
        sh_f0 = find_shape(s, "!!d_f0")
        if sh_f0 is not None:
            set_single_run_text(sh_f0, "0x100(i++)")
    set_multiline_text(find_shape(prs.slides[43], "!!d_r2n"), ["a0 = 220 · a1 = 224", "ra = 0x100 (i++)"])
    set_single_run_text(find_shape(prs.slides[44], "!!d_f0n"), "ra = 0x100 (i++ 복귀)")

    # --- S53 ~ S54 (swap return Morph group) ---
    for idx in (53, 54):
        s = prs.slides[idx - 1]
        sh_r1a = find_shape(s, "!!sr_r1a")
        if sh_r1a is not None:
            set_single_run_text(sh_r1a, "0x100(i++)")
    set_multiline_text(find_shape(prs.slides[52], "!!sr_r1n"), ["ra = 0x100 (i++)", "s0 160 → 208"])

    # --- S61 ~ S62 (bubble_sort return & main end Morph group) ---
    for idx in (61, 62):
        s = prs.slides[idx - 1]
        sh_r3a = find_shape(s, "!!g_r3a")
        if sh_r3a is not None:
            set_single_run_text(sh_r3a, "0x68(lui)")
    set_multiline_text(find_shape(prs.slides[60], "!!g_r3n"), ["ra = 0x68 (lui)", "s0 = 256 · sp = 208"])

    # --- S63 (Full 0~4620ns REG_strip_ra_sp_s0: ra row decimal -> hex) ---
    s63 = prs.slides[62]
    add_ra_overlay(s63, "!!s63_ra1", 3.55, 1.545, 0.92, 0.14, "0x68(lui)", font_pt=8.5)
    add_ra_overlay(s63, "!!s63_ra2", 7.92, 1.545, 1.04, 0.14, "0x100(i++)", font_pt=8.5)
    add_ra_overlay(s63, "!!s63_ra3", 11.94, 1.545, 0.47, 0.14, "0x68", font_pt=8.0)

    # =========================================================================
    # 3. Appendix A-7 (S74): Initial register (XX -> value) & memory setup proof
    # =========================================================================
    s74 = clone_slide_at_end(prs, 72)

    set_single_run_text(find_shape(s74, "!!navno"), "A-7")
    set_single_run_text(find_shape(s74, "!!navsub"), "초기값 적재")
    set_single_run_text(find_shape(s74, "!!navpage"), "74")
    set_single_run_text(find_shape(s74, "Rectangle 1"), "경계값 초기값 적재     레지스터(XX) · 메모리 사전 초기화")

    conc = find_shape(s74, "Rectangle 2")
    p = conc.text_frame.paragraphs[0]
    if len(p.runs) >= 2:
        p.runs[0].text = "결론"
        p.runs[1].text = "   리셋 직후 레지스터는 XX 상태, main(0x28~0x64) · next(0x100~0x10C) 초반에서 lui · addi · sw로 선적재"
        for r in list(p.runs)[2:]:
            r._r.getparent().remove(r._r)
    else:
        set_single_run_text(conc, "결론   리셋 직후 레지스터는 XX 상태, main(0x28~0x64) · next(0x100~0x10C) 초반에서 lui · addi · sw로 선적재")

    tbl = find_shape(s74, "Table 4").table
    col_widths = [2.10, 1.45, 3.85, 3.45, 1.68]
    for ci, w in enumerate(col_widths):
        tbl.columns[ci].width = Inches(w)

    rows_data = [
        ["대상 레지스터 · 메모리", "PC (hex)", "초기 적재 명령어 (type_test.dump)", "적재 결과 (XX → 값)", "사용 타입"],
        ["a4 (x14) · min", "0x28", "lui   a4, 0x80000", "0x80000000 (signed 최솟값)", "R · I · B"],
        ["a3 (x13) · max", "0x2C", "addi  a3, a4, -1", "0x7FFFFFFF (signed 최댓값)", "R · B"],
        ["a2 (x12) · one", "0x30", "addi  a2, x0, 1   (li)", "0x00000001 (1)", "R"],
        ["a1 (x11) · n", "0x34", "addi  a1, x0, 31  (li)", "0x0000001F (31, shamt 끝)", "R"],
        ["a0 (x10) · s0 (x8)", "0x38 – 0x3C", "addi  a0, x0, 0  /  addi s0, x0, 0", "0x00000000 (zero · ram 시작)", "I · IL · S · B"],
        ["s4 (x20) · w", "0x40", "addi  s4, x0, -1  (li)", "0xFFFFFFFF (-1)", "S · B"],
        ["s5 (x21) · s6 (x22)", "0x44 – 0x48", "lui   s5, 0x10  /  addi s6, x0, 256", "0x00010000 (h) · 0x100 (b)", "S"],
        ["M[0] · M[16] · M[252]", "0x4C – 0x64", "lui+addi+sw (a5 → 0 / 16 / 252)", "AA×4 · 7F 80 00 80 · 00×4", "S · IL"],
        ["s1 (x9) · s2 (x18)", "0x100 – 0x10C", "auipc+addi (-244 / -251) [next]", "0x00C (even) · 0x00D (odd)", "JALR"],
    ]

    for ri, row_vals in enumerate(rows_data):
        for ci, val in enumerate(row_vals):
            cell = tbl.cell(ri, ci)
            p = cell.text_frame.paragraphs[0]
            if p.runs:
                p.runs[0].text = val
                for r in list(p.runs)[1:]:
                    r._r.getparent().remove(r._r)
            else:
                p.text = val
            for extra_p in list(cell.text_frame.paragraphs)[1:]:
                extra_p._p.getparent().remove(extra_p._p)

    note5 = find_shape(s74, "Rectangle 5")
    p5 = note5.text_frame.paragraphs[0]
    if len(p5.runs) >= 2:
        p5.runs[0].text = "초기값 XX 근거"
        p5.runs[1].text = (
            "   register_file은 별도 reset이 없어 시뮬레이션 시작 시 x1~x31이 XX 상태(x0만 0 고정).\n"
            "main(PC 0x28~0x64) · next(PC 0x100~0x10C) 초반에서 x0 기준 명령으로 모든 rs1·rs2와 메모리를 먼저 적재한 뒤 경계값 테스트를 실행(sim.log PASS = 453, FAIL = 0)."
        )
        for r in list(p5.runs)[2:]:
            r._r.getparent().remove(r._r)

    prs.save(DST)
    print(f"Saved {DST} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
