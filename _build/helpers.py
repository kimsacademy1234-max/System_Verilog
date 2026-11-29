from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR, MSO_SHAPE_TYPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.oxml.ns import qn
from lxml import etree
KO, MONO = "Malgun Gothic", "Consolas"


def C(h):
    return RGBColor.from_string(h)


INK, GRAY, LGRAY, LINE = C("262626"), C("595959"), C("8C8C8C"), C("BFBFBF")
WHITE, BG = C("FFFFFF"), C("F7F7F7")
TEAL, TEAL2, TEAL_L = C("1F5F5B"), C("1C7C74"), C("E4F1EF")
ORANGE, ORANGE_L = C("C55A11"), C("FBE5D6")
PURPLE, PURPLE_L = C("7030A0"), C("EFE6F6")
RED, RED_L = C("C00000"), C("FDECEA")
GREEN, GREEN_L = C("2E7D32"), C("E8F5E9")
GOLD = C("F2B705")
TERM_BG, TERM_FG = C("1E1E1E"), C("E6E6E6")

TAG = "UART LOOPBACK · UVM"


def px(v):
    return Emu(int(round(v * 9525)))


prs = Presentation()
prs.slide_width, prs.slide_height = px(1280), px(720)
BLANK = prs.slide_layouts[6]
PAGE = [0]


# ------------------------------------------------------------------ primitives
def font(run, size=13, bold=False, color=INK, name=KO, italic=False):
    f = run.font
    f.size, f.bold, f.italic = Pt(size), bold, italic
    f.color.rgb = color
    rpr = run._r.get_or_add_rPr()
    for tag in ("a:latin", "a:ea", "a:cs"):
        el = rpr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rpr, qn(tag))
        el.set("typeface", name)


def fill_tf(tf, content, size, color, bold, name, align, anchor, margin, spacing):
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for s in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{s}", px(margin))
    paras = content if isinstance(content, list) else [content]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if spacing:
            p.line_spacing = spacing
        runs = para if isinstance(para, list) else [(para, {})]
        for t, o in runs:
            r = p.add_run()
            r.text = t
            font(r, o.get("s", size), o.get("b", bold), o.get("c", color), o.get("f", name), o.get("i", False))


def T(sl, x, y, w, h, content, size=13, color=INK, bold=False, name=KO, align=PP_ALIGN.LEFT,
      anchor=MSO_ANCHOR.TOP, margin=0, spacing=None):
    tb = sl.shapes.add_textbox(px(x), px(y), px(w), px(h))
    fill_tf(tb.text_frame, content, size, color, bold, name, align, anchor, margin, spacing)
    return tb


def R(sl, x, y, w, h, fill=WHITE, line=LINE, lw=1.0, shape=MSO_SHAPE.RECTANGLE, radius=0.12, dash=False,
      content=None, size=13, color=INK, bold=False, name=KO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
      margin=6, spacing=None):
    s = sl.shapes.add_shape(shape, px(x), px(y), px(w), px(h))
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(lw)
        if dash:
            s.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    if shape in (MSO_SHAPE.ROUNDED_RECTANGLE,):
        s.adjustments[0] = radius
    etree.SubElement(s._element.spPr, qn("a:effectLst"))
    s.text_frame.text = ""
    if content is not None:
        fill_tf(s.text_frame, content, size, color, bold, name, align, anchor, margin, spacing)
    return s


def RR(sl, *a, **k):
    k.setdefault("shape", MSO_SHAPE.ROUNDED_RECTANGLE)
    return R(sl, *a, **k)


def L(sl, x1, y1, x2, y2, color=LGRAY, lw=1.25, arrow=True, dash=False, head=False):
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, px(x1), px(y1), px(x2), px(y2))
    c.line.color.rgb = color
    c.line.width = Pt(lw)
    ln = c.line._get_or_add_ln()
    if dash:
        etree.SubElement(ln, qn("a:prstDash")).set("val", "dash")
    if head:
        he = etree.SubElement(ln, qn("a:headEnd"))
        he.set("type", "triangle")
    if arrow:
        te = etree.SubElement(ln, qn("a:tailEnd"))
        te.set("type", "triangle")
        te.set("w", "med")
        te.set("len", "med")
    return c


def badge(sl, x, y, n, fill=TEAL, color=WHITE, d=24, size=11):
    return R(sl, x, y, d, d, fill=fill, line=None, shape=MSO_SHAPE.OVAL, content=str(n), size=size,
             color=color, bold=True, name="Arial", margin=0)


def table(sl, x, y, col_w, rows, row_h=28, size=11, hdr=TEAL, zebra=True, aligns=None, cell_style=None,
          bold_first=False, hsize=None):
    nr, nc = len(rows), len(rows[0])
    gt = sl.shapes.add_table(nr, nc, px(x), px(y), px(sum(col_w)), px(row_h * nr))
    tbl = gt.table
    tbl._tbl.tblPr.set("firstRow", "0")
    tbl._tbl.tblPr.set("bandRow", "0")
    for j, w in enumerate(col_w):
        tbl.columns[j].width = px(w)
    for i in range(nr):
        tbl.rows[i].height = px(row_h)
        for j in range(nc):
            cell = tbl.cell(i, j)
            cell.margin_left, cell.margin_right = px(7), px(5)
            cell.margin_top = cell.margin_bottom = px(1)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            fill = hdr if i == 0 else (C("F4F8F8") if zebra and i % 2 == 0 else WHITE)
            fc, b = (WHITE, True) if i == 0 else (INK, bold_first and j == 0)
            st = {}
            if cell_style and (i, j) in cell_style:
                st = cell_style[(i, j)]
                fill = st.get("fill", fill)
                fc = st.get("c", fc)
                b = st.get("b", b)
            cell.fill.solid()
            cell.fill.fore_color.rgb = fill
            p = cell.text_frame.paragraphs[0]
            cell.text_frame.word_wrap = True
            p.alignment = PP_ALIGN.CENTER if i == 0 else (aligns[j] if aligns else PP_ALIGN.LEFT)
            val = rows[i][j]
            runs = val if isinstance(val, list) else [(str(val), {})]
            for t, o in runs:
                r = p.add_run()
                r.text = t
                font(r, o.get("s", hsize if (i == 0 and hsize) else size), o.get("b", b), o.get("c", fc),
                     o.get("f", st.get("f", KO)))
            tcpr = cell._tc.get_or_add_tcPr()
            for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
                ln = etree.SubElement(tcpr, qn(tag))
                ln.set("w", str(int(Pt(0.5))))
                sf = etree.SubElement(ln, qn("a:solidFill"))
                etree.SubElement(sf, qn("a:srgbClr")).set("val", "D0D7D7")
            for e in [e for e in tcpr if e.tag in (qn("a:solidFill"), qn("a:noFill"))]:
                tcpr.remove(e)
                tcpr.append(e)
    return gt


def term(sl, x, y, w, h, lines, size=10, title=None):
    """dark terminal box : lines = list of str or list of (text, opts) runs"""
    box = R(sl, x, y, w, h, fill=TERM_BG, line=None)
    if title:
        R(sl, x, y, w, 22, fill=C("3A3A3A"), line=None, content=[[(title, {"c": C("CFCFCF")})]], size=10,
          name=MONO, align=PP_ALIGN.LEFT, margin=8)
        y0 = y + 26
    else:
        y0 = y + 6
    paras = []
    for ln in lines:
        paras.append(ln if isinstance(ln, list) else [(ln, {})])
    T(sl, x + 10, y0, w - 20, h - (y0 - y) - 4, paras, size=size, color=TERM_FG, name=MONO, spacing=1.0)
    return box


# ------------------------------------------------------------------ slide frame
def slide(section, title, core=None, label="핵심", label_fill=TEAL):
    s = prs.slides.add_slide(BLANK)
    PAGE[0] += 1
    R(s, 40, 26, 9, 9, fill=TEAL, line=None, shape=MSO_SHAPE.OVAL)
    T(s, 56, 19, 600, 22, section, size=11, bold=True, color=INK)
    T(s, 960, 12, 280, 18, TAG, size=9, color=LGRAY, align=PP_ALIGN.RIGHT)
    T(s, 40, 42, 1200, 46, title, size=24, color=INK, anchor=MSO_ANCHOR.MIDDLE)
    T(s, 1180, 688, 60, 18, f"{PAGE[0]:02d}", size=9, color=LGRAY, align=PP_ALIGN.RIGHT)
    if core:
        RR(s, 40, 104, 78, 34, fill=label_fill, line=None, radius=0.3, content=label, size=13, color=WHITE,
           bold=True)
        RR(s, 128, 92, 1112, 58, fill=TEAL_L, line=None, radius=0.25, content=core, size=13,
           align=PP_ALIGN.LEFT, margin=14, spacing=1.05)
    return s


def B(t, c=TEAL2):
    return (t, {"b": True, "c": c})


def N(t):
    return (t, {})


def pipeline(sl, y, hi):
    names = ["PC rx", "uart_rx", "FIFO RX", "DECODER", "FIFO TX", "uart_tx", "PC tx"]
    x = 40
    for i, n in enumerate(names):
        w = 120 if i in (0, 6) else 150
        on = (n in hi)
        RR(sl, x, y, w, 26, fill=TEAL if on else WHITE, line=TEAL if on else LINE, lw=1.0, radius=0.2,
           content=n, size=10, color=WHITE if on else LGRAY, bold=on, name="Arial")
        if i < len(names) - 1:
            L(sl, x + w, y + 13, x + w + 16, y + 13, color=LINE, lw=1.0)
        x += w + 16


