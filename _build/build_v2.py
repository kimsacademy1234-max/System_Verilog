# UART Loopback UVM 검증 발표 v2 (Team4_Final.pdf 스타일)
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.oxml.ns import qn
from lxml import etree

OUT = "/home/yns2027/System_Verilog/homework/uvm/UART_Loopback_UVM_검증_정안성_v2.pptx"
exec(open("/home/yns2027/System_Verilog/_build/extra_slides.py", encoding="utf-8").read())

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


# ======================================================================== 1. 표지
s = prs.slides.add_slide(BLANK)
PAGE[0] += 1
T(s, 960, 12, 280, 18, TAG, size=9, color=LGRAY, align=PP_ALIGN.RIGHT)
R(s, 60, 250, 6, 150, fill=TEAL, line=None)
T(s, 90, 240, 1100, 60, "UART Loopback + ASCII Command Decoder", size=36, color=INK)
T(s, 90, 300, 1100, 60, [[("UVM 검증", {"c": TEAL, "b": True})]], size=36)
T(s, 92, 372, 1100, 30, "SystemVerilog · UVM 1.2 · VCS — 명령 200개 랜덤 · 형식 오류 9종 · baud 오차 0 ~ 10 %",
  size=15, color=GRAY)
T(s, 92, 600, 600, 26, "2026. 11. 30", size=14, color=GRAY)
T(s, 92, 630, 600, 26, "정안성", size=16, color=INK, bold=True)

# ======================================================================== 2. Contents
s = prs.slides.add_slide(BLANK)
PAGE[0] += 1
T(s, 960, 12, 280, 18, TAG, size=9, color=LGRAY, align=PP_ALIGN.RIGHT)
T(s, 1180, 688, 60, 18, f"{PAGE[0]:02d}", size=9, color=LGRAY, align=PP_ALIGN.RIGHT)
T(s, 60, 70, 400, 60, "Contents", size=36, color=INK)
T(s, 62, 140, 430, 80, ["UART Echo + ASCII 명령 해석 DUT 를", "UVM 랜덤 자극으로 자동 판정,", "log 로 흐름 추적"],
  size=13, color=GRAY, spacing=1.2)
legend = [("DUT", "9600 bps 8N1 · FIFO 4 · 명령 6종", TEAL), ("TB", "agent 3 · scoreboard · coverage 6종", ORANGE),
          ("STIMULUS", "명령 200 · 오류 9종 · baud ± 0 ~ 10 %", PURPLE), ("RESULT", "Echo 996 / 996 · 허용 오차 F 4.5 % · S 6.0 %", GREEN)]
for i, (k, v, c) in enumerate(legend):
    yy = 300 + i * 62
    R(s, 62, yy + 6, 12, 12, fill=c, line=None, shape=MSO_SHAPE.OVAL)
    T(s, 84, yy, 300, 22, k, size=13, bold=True, color=c)
    T(s, 84, yy + 24, 330, 22, v, size=11, color=INK)
toc = [("01", "DUT SPEC", "Operation spec · Block diagram · 수신 · 명령 하나의 길 · 디코더 · 경계 동작"),
       ("02", "검증 요약", "핵심 수치 4개"),
       ("03", "Verification Purpose", "무엇을 잡으려는 검증인가"),
       ("04", "Verification Plan", "입력 자극 · Coverage"),
       ("05", "UVM Structure", "구조 · 연결 · seq_item · sequence · driver · monitor · scb · coverage"),
       ("06", "Simulation Result", "실행 조건 · log ID · 명령 추적 · interval · DUT 출력 · coverage · 허용 오차"),
       ("07", "Troubleshooting", "monitor 동기 · 판정 순서 · 무한 루프"),
       ("08", "결론 · 고찰", "목표 달성 · 개선 방향")]
for i, (n, t, sub) in enumerate(toc):
    yy = 60 + i * 76
    T(s, 520, yy + 4, 70, 40, n, size=26, color=C("A6A6A6"))
    T(s, 600, yy, 560, 30, t, size=19, color=INK)
    T(s, 600, yy + 33, 600, 22, sub, size=11, color=GRAY)
    L(s, 520, yy + 64, 1220, yy + 64, color=C("D9D9D9"), lw=1, arrow=False)

# ======================================================================== 3. Operation spec
s = slide("01  DUT SPEC · Operation spec – 정안성", "Operation spec — 100 MHz · 9600 bps 8N1 · FIFO 4, 1 frame = 1.04 ms",
          [[B("b_tick_gen"), N(" : 651 clk 마다 tick 1 개 → "), B("16 tick = 1 bit (104,160 ns)"), N(" → 10 bit = 1 frame (1,041,600 ns)")],
           [N("같은 바이트가 디코더 · FIFO_TX 로 동시에 → "), B("handshake = rx_done + 2 clk"), N(" · "), B("Echo tx 시작 = rx_done + 3 clk", PURPLE)]])
T(s, 40, 166, 400, 22, "기본 정보 · 파라미터 (RTL)", size=13, bold=True, color=TEAL)
rows = [["항목", "값", "근거"],
        ["Top module", "uart_loopback_top", "uart_loopback_top.sv"],
        ["UART 형식", "8N1 · LSB first · parity 없음", "uart_rx / uart_tx"],
        ["Reset", "i_rst 비동기 · active high", "always @(posedge rst)"],
        ["clk", "100 MHz", "b_tick_gen.sv:12 고정값"],
        ["Baud rate", "9,600 bps", "top:9 TICK_FRQ"],
        ["Oversampling", "16 tick / bit", "top:9 9600*16"],
        ["Data bit", "8 bit", "top:6 BIT_WIDTH"],
        ["FIFO depth", "RX 4 · TX 4 byte", "top:7, 8"]]
table(s, 40, 192, [130, 230, 180], rows, row_h=33, size=11, bold_first=True)
T(s, 620, 166, 400, 22, "계산값", size=13, bold=True, color=TEAL)
rows = [["항목", "값", "식"],
        ["FCOUNT", "651 clk", "INT(100 M / 153,600)"],
        ["tick 주기", "6,510 ns", "FCOUNT × 10 ns"],
        ["1 bit", "104,160 ns", "16 tick"],
        ["1 frame", "1,041,600 ns", "10 bit"],
        ["실제 baud", "9,600.61 bps", "정수 나눗셈 오차 0.0064 %"]]
table(s, 620, 192, [130, 150, 340], rows, row_h=30, size=11, bold_first=True,
      cell_style={(3, 1): {"c": TEAL2, "b": True}, (4, 1): {"c": TEAL2, "b": True}})
T(s, 620, 382, 400, 22, "Timing (RTL 레지스터 단계 기준)", size=13, bold=True, color=TEAL)
rows = [["이벤트", "기준", "지연"],
        ["start bit 검출", "i_rx 하강", "최대 1 tick (6.51 µs)"],
        ["rx_done (1 clk)", "start 하강", "약 9.5 bit (stop 중앙)"],
        ["디코더 1 byte 소비", "rx_done", "+1 clk"],
        ["o_handshake / o_error", "rx_done", [("+2 clk", {"b": True, "c": TEAL2})]],
        ["o_tx start bit", "rx_done", [("+3 clk", {"b": True, "c": PURPLE})]],
        ["Echo frame 끝", "o_tx start", "10 bit (1.04 ms)"]]
table(s, 620, 408, [200, 150, 270], rows, row_h=30, size=11, bold_first=True)

# ======================================================================== 4. Block diagram
s = slide("01  DUT SPEC · Block diagram – 정안성",
          "Block diagram — 받은 바이트 하나가 디코더와 Echo 두 갈래로 동시에",
          [[B("w_rx_valid = ~rx_empty & ~tx_full", ORANGE), N(" 인 clk 에 FIFO_RX 에서 1 byte 꺼냄 → "), B("디코더 해석"),
            N(" 과 "), B("FIFO_TX push", PURPLE), N(" 가 같은 clk")],
           [N("TX 가 쉬고 있으면 ( "), B("w_tx_start = ~tx_empty & ~tx_busy", PURPLE), N(" ) 바로 송신 · FIFO_TX 가 차면 수신 쪽 소비도 멈춤 (back-pressure)")]],
          label="요약")
# regions
RR(s, 150, 250, 400, 190, fill=C("FDF3EC"), line=ORANGE, lw=1.0, dash=True, radius=0.04)
T(s, 330, 254, 210, 18, "수신  9600 bps · 8N1", size=10, bold=True, color=ORANGE, align=PP_ALIGN.RIGHT)
RR(s, 640, 172, 420, 132, fill=C("EEF6F5"), line=TEAL2, lw=1.0, dash=True, radius=0.05)
T(s, 650, 176, 300, 18, "명령 해석", size=10, bold=True, color=TEAL2)
RR(s, 640, 330, 560, 130, fill=C("F6F0FA"), line=PURPLE, lw=1.0, dash=True, radius=0.05)
T(s, 650, 334, 300, 18, "Echo 송신", size=10, bold=True, color=PURPLE)
# ports
for i, (pn, yy) in enumerate([("i_clk", 186), ("i_rst", 216), ("i_rx", 322)]):
    RR(s, 40, yy, 70, 24, fill=ORANGE if pn == "i_rx" else C("595959"), line=None, radius=0.2, content=pn, size=10,
       color=WHITE, bold=True, name="Arial")
# b_tick_gen
RR(s, 170, 180, 140, 52, fill=WHITE, line=INK, lw=1.25, radius=0.1,
   content=[[("b_tick_gen", {"b": True, "f": "Arial"})], [("651 clk → b_tick", {"s": 9, "c": GRAY})]], size=11)
L(s, 110, 198, 170, 198, color=INK)
L(s, 240, 232, 240, 300, color=GRAY, dash=True)
L(s, 310, 206, 940, 206, color=GRAY, dash=True, arrow=False)
L(s, 940, 206, 940, 220, color=GRAY, dash=True, arrow=False)
T(s, 330, 186, 250, 18, "16x tick → uart_rx · uart_tx", size=9, color=GRAY)
# uart_rx
RR(s, 170, 300, 140, 70, fill=WHITE, line=ORANGE, lw=1.75, radius=0.1,
   content=[[("uart_rx", {"b": True, "f": "Arial"})], [("bit 중앙 샘플", {"s": 9, "c": GRAY})]], size=12)
L(s, 110, 334, 170, 334, color=ORANGE, lw=2)
# FIFO_RX
RR(s, 380, 300, 140, 70, fill=WHITE, line=ORANGE, lw=1.75, radius=0.1,
   content=[[("FIFO_RX", {"b": True, "f": "Arial"})], [("depth 4", {"s": 9, "c": GRAY})]], size=12)
L(s, 310, 322, 380, 322, color=ORANGE, lw=2)
T(s, 314, 300, 70, 18, "rx_done", size=9, color=ORANGE, name="Arial")
T(s, 314, 328, 70, 18, "rx_data", size=9, color=ORANGE, name="Arial")
# split
L(s, 520, 335, 580, 335, color=INK, lw=2, arrow=False)
L(s, 580, 240, 580, 395, color=INK, lw=2, arrow=False)
L(s, 580, 240, 680, 240, color=TEAL2, lw=2)
L(s, 580, 395, 680, 395, color=PURPLE, lw=2)
RR(s, 480, 392, 150, 40, fill=ORANGE_L, line=ORANGE, lw=1.0, radius=0.2,
   content=[[("w_rx_valid", {"b": True, "f": "Arial", "c": ORANGE})], [("~rx_empty & ~tx_full", {"s": 9, "f": "Arial"})]],
   size=10, margin=2)
# decoder
RR(s, 680, 205, 230, 75, fill=WHITE, line=TEAL2, lw=1.75, radius=0.1,
   content=[[("UART_ASCII_DECODER", {"b": True, "f": "Arial"})], [("글자마다 상태 이동 (16 state)", {"s": 9, "c": GRAY})]], size=12)
L(s, 910, 230, 960, 230, color=TEAL2, lw=2)
L(s, 910, 260, 960, 260, color=RED, lw=2)
T(s, 966, 214, 280, 36, [[("o_handshake", {"b": True, "c": TEAL2})], [("o_get ~ o_off_set (명령 6)", {"s": 9})]],
  size=11, name="Arial", spacing=0.95)
T(s, 966, 252, 200, 20, [[("o_error", {"b": True, "c": RED})]], size=11, name="Arial")
L(s, 700, 280, 700, 290, color=GRAY, arrow=False, dash=True)
T(s, 706, 282, 230, 18, "o_pop (= i_enable) → FIFO_RX pop", size=9, color=GRAY, name="Arial")
# FIFO_TX / uart_tx
RR(s, 680, 365, 140, 70, fill=WHITE, line=PURPLE, lw=1.75, radius=0.1,
   content=[[("FIFO_TX", {"b": True, "f": "Arial"})], [("depth 4", {"s": 9, "c": GRAY})]], size=12)
RR(s, 900, 365, 140, 70, fill=WHITE, line=PURPLE, lw=1.75, radius=0.1,
   content=[[("uart_tx", {"b": True, "f": "Arial"})], [("LSB first 송신", {"s": 9, "c": GRAY})]], size=12)
L(s, 820, 400, 900, 400, color=PURPLE, lw=2)
T(s, 826, 380, 80, 18, "w_tx_start", size=9, color=PURPLE, name="Arial")
L(s, 940, 365, 940, 220, color=GRAY, dash=True, arrow=False)
L(s, 1040, 400, 1110, 400, color=PURPLE, lw=2)
RR(s, 1112, 388, 70, 24, fill=PURPLE, line=None, radius=0.2, content="o_tx", size=10, color=WHITE, bold=True, name="Arial")
L(s, 970, 435, 970, 448, color=GRAY, arrow=False, dash=True)
T(s, 976, 438, 200, 18, "tx_busy → w_tx_start 차단", size=9, color=GRAY, name="Arial")
# badges
for n, (bx, by) in enumerate([(160, 170), (160, 290), (370, 290), (470, 382), (670, 195), (670, 355)], 1):
    badge(s, bx, by, n)
# legend
leg = [("b_tick_gen", "651 clk 마다 tick, 16 tick = 1 bit"),
       ("uart_rx", "start 하강 → 8 tick 재확인 → bit 중앙 샘플 → stop 중앙 rx_done"),
       ("FIFO_RX", "depth 4 · full 이면 새 바이트 버림"),
       ("w_rx_valid", "RX 데이터 있고 TX 자리 있을 때 1 byte → 디코더 · FIFO_TX 동시"),
       ("UART_ASCII_DECODER", "형식 일치 → handshake + 명령 1 clk · 틀린 글자 → error 1 clk"),
       ("FIFO_TX → uart_tx", "tx_busy 0 일 때 꺼내 송신 · 10 bit = 1.04 ms")]
for i, (k, v) in enumerate(leg):
    col, row = i % 2, i // 2
    xx, yy = 40 + col * 600, 486 + row * 64
    RR(s, xx, yy, 585, 54, fill=WHITE, line=LINE, radius=0.12)
    badge(s, xx + 10, yy + 15, i + 1)
    T(s, xx + 44, yy + 4, 530, 46, [[(k, {"b": True, "f": "Arial"})], [(v, {"s": 11})]], size=12,
      anchor=MSO_ANCHOR.MIDDLE, spacing=1.0)

exec(SLIDE_RX)

# ======================================================================== 5. DUT 동작 : 명령 하나의 길
s = slide("01  DUT SPEC · DUT 동작 – 정안성", "DUT 동작 — /get CR 마지막 글자 rx_done 에서 handshake +2 clk, Echo +3 clk",
          [[B("ms 단위"), N(" : 글자 1 개 = 10 bit ≈ 1.04 ms → "), B("clk 단위"), N(" 로 보면 블록마다 레지스터 1 단 (RTL 기준, TX idle)")],
           [N("rx_done → "), B("+1"), N(" 디코더 소비 · FIFO_TX push → "), B("+2 handshake · o_get"), N(" → "), B("+3 o_tx start bit", PURPLE)]])
# byte strips
T(s, 40, 170, 120, 22, [[("PC → rx", {"b": True, "c": ORANGE})]], size=12, name="Arial")
x = 170
for i, b in enumerate(["/", "g", "e", "t", "SP", "CR"]):
    RR(s, x, 166, 70, 28, fill=ORANGE if b == "CR" else WHITE, line=ORANGE, lw=1.25, radius=0.15, content=b, size=12,
       bold=True, color=WHITE if b == "CR" else INK, name="Arial")
    x += 76
T(s, 170, 196, 450, 18, "글자마다 10 bit ≈ 1.04 ms (6 글자 ≈ 6.25 ms)", size=9, color=GRAY)
T(s, 660, 170, 120, 22, [[("tx → PC", {"b": True, "c": PURPLE})]], size=12, name="Arial")
x = 760
for i, b in enumerate(["/", "g", "e", "t", "SP", "CR"]):
    RR(s, x, 166, 70, 28, fill=PURPLE if b == "CR" else WHITE, line=PURPLE, lw=1.25, radius=0.15, content=b, size=12,
       bold=True, color=WHITE if b == "CR" else INK, name="Arial")
    x += 76
T(s, 760, 196, 460, 18, "같은 바이트를 그대로 Echo (각 글자 rx_done + 3 clk 에 송신 시작)", size=9, color=GRAY)
# zoom box
RR(s, 40, 222, 1200, 456, fill=None, line=TEAL2, lw=1.0, dash=True, radius=0.03)
T(s, 50, 226, 600, 18, "CR 의 STOP 중앙 = T0 → clk 단위 확대 (1 clk = 10 ns)", size=10, bold=True, color=TEAL2)
X0, CW = 300, 130
cols = ["T0", "T1", "T2", "T3", "T4", "T5", "T6"]
for i, c_ in enumerate(cols):
    T(s, X0 + i * CW, 246, CW, 18, c_, size=11, bold=True, color=GRAY, align=PP_ALIGN.CENTER, name="Arial")
    L(s, X0 + i * CW, 264, X0 + i * CW, 660, color=C("E3E3E3"), lw=0.75, arrow=False, dash=True)
rows_sig = [
    ("uart_rx", "rx_done", [1, 0, 0, 0, 0, 0, 0], ORANGE),
    ("FIFO RX", "empty", [1, 0, 1, 1, 1, 1, 1], ORANGE),
    ("DECODER", "o_pop (= i_enable)", [0, 1, 0, 0, 0, 0, 0], TEAL2),
    ("", "c_state", ["SPACE", "SPACE", "IDLE", "IDLE", "IDLE", "IDLE", "IDLE"], TEAL2),
    ("", "o_handshake · o_get", [0, 0, 1, 0, 0, 0, 0], TEAL2),
    ("FIFO TX", "empty", [1, 1, 0, 1, 1, 1, 1], PURPLE),
    ("uart_tx", "w_tx_start", [0, 0, 1, 0, 0, 0, 0], PURPLE),
    ("", "tx_busy", [0, 0, 0, 1, 1, 1, 1], PURPLE),
    ("", "o_tx", [1, 1, 1, 0, 0, 0, 0], PURPLE),
]
RH, Y0 = 43, 272
edges = {}
for r_, (grp, sig, vals, col) in enumerate(rows_sig):
    yy = Y0 + r_ * RH
    if grp:
        T(s, 50, yy + 6, 110, 20, grp, size=10, bold=True, color=col, name="Arial")
    T(s, 140, yy + 6, 155, 20, sig, size=10, color=INK, name="Arial", align=PP_ALIGN.RIGHT)
    hi, lo = yy + 6, yy + 26
    if isinstance(vals[0], str):
        start = 0
        for i in range(1, len(vals) + 1):
            if i == len(vals) or vals[i] != vals[start]:
                R(s, X0 + start * CW + 2, hi, (i - start) * CW - 4, 20, fill=WHITE, line=INK, lw=1.0,
                  shape=MSO_SHAPE.RECTANGLE, content=vals[start], size=9, name="Arial")
                start = i
        continue
    prev = None
    for i, v in enumerate(vals):
        yv = hi if v else lo
        if prev is not None and prev != yv:
            L(s, X0 + i * CW, prev, X0 + i * CW, yv, color=col, lw=1.75, arrow=False)
        L(s, X0 + i * CW, yv, X0 + (i + 1) * CW, yv, color=col, lw=1.75, arrow=False)
        prev = yv
    edges[sig] = (hi, lo)
# cause arrows (red) : 다음 단계가 그 값을 본 clk
arrows = [(0, 1, X0 + 0.5 * CW, X0 + 1.1 * CW), (1, 2, X0 + 1.5 * CW, X0 + 2.1 * CW),
          (2, 4, X0 + 1.5 * CW, X0 + 2.1 * CW), (2, 5, X0 + 1.6 * CW, X0 + 2.15 * CW), (5, 6, X0 + 2.3 * CW, X0 + 2.5 * CW),
          (6, 8, X0 + 2.6 * CW, X0 + 3.1 * CW)]
for a, b_, xa, xb in arrows:
    L(s, xa, Y0 + a * RH + 18, xb, Y0 + b_ * RH + 14, color=RED, lw=1.25)
T(s, 50, 656, 1100, 18, [[("빨간 화살표", {"b": True, "c": RED}), ("  = 다음 단계가 그 값을 보는 clk    ·    T2 : handshake 와 명령 신호 같은 clk  ·  T3 : o_tx start bit", {})]],
  size=10, color=GRAY)

# ======================================================================== 6. DUT 동작 : 디코더
s = slide("01  DUT SPEC · DUT 동작 – 정안성", "디코더 — 글자 하나에 상태 하나, '/' 부터 CR/LF 까지 따라가며 명령 판별",
          [[N("'/' → 명령 첫 글자 (g · m · b · a · s · o) 에서 "), B("깃발 1 개"), N(" 를 세움 → "), B("e · t · o", ORANGE),
            N(" 는 상태 하나를 같이 쓰고 깃발로 다음 갈래 결정")],
           [N("SPACE 에서 CR / LF → "), B("handshake 1 clk"), N(" (명령 신호 같은 clk) · 허용되지 않은 글자 → "), B("error 1 clk", RED),
            N(" 후 IDLE (그 글자가 '/' 면 SLASH)")]])
pipeline(s, 162, ["DECODER"])
RR(s, 40, 200, 1200, 400, fill=None, line=TEAL2, lw=1.0, dash=True, radius=0.03)
T(s, 52, 206, 500, 18, "UART_ASCII_DECODER 상태도 (c_state, 4 bit · 16 state)", size=11, bold=True, color=TEAL2)
R(s, 70, 370, 110, 56, fill=WHITE, line=TEAL, lw=2, shape=MSO_SHAPE.OVAL, content="IDLE", size=13, bold=True, name="Arial")
R(s, 230, 370, 110, 56, fill=WHITE, line=TEAL, lw=2, shape=MSO_SHAPE.OVAL, content="SLASH", size=13, bold=True, name="Arial")
L(s, 180, 398, 230, 398, color=TEAL, lw=2)
T(s, 192, 376, 30, 18, "'/'", size=11, bold=True, color=TEAL, align=PP_ALIGN.CENTER)
paths = [("get", ["g", "e", "t"]), ("mod", ["m", "o", "d"]), ("btn", ["b", "t", "n"]), ("auto", ["a", "u", "t", "o"]),
         ("set", ["s", "e", "t"]), ("off", ["o", "f", "f"])]
shared = {"e", "t", "o"}
for i, (cmd, chars) in enumerate(paths):
    yy = 236 + i * 56
    L(s, 340, 398, 400, yy + 18, color=TEAL2, lw=1.25)
    x = 400
    for j, ch in enumerate(chars):
        is_sh = (ch in shared and j > 0) or (cmd == "off" and j == 0)
        nm = ch if not (cmd == "off" and j == 2) else "ff"
        R(s, x, yy, 38, 38, fill=C("FBE9D7") if is_sh else C("EEF1F1"), line=ORANGE if is_sh else TEAL2, lw=1.5,
          shape=MSO_SHAPE.OVAL, content=nm, size=12, bold=True, name="Arial", margin=0)
        if j < len(chars) - 1:
            L(s, x + 38, yy + 19, x + 54, yy + 19, color=TEAL2, lw=1.25)
        x += 54
    L(s, x - 16, yy + 19, 690, yy + 19, color=TEAL2, lw=1.25)
    T(s, x - 12, yy - 2, 50, 16, "' '", size=9, color=GRAY)
    T(s, 820, yy + 6, 220, 24, [[("/" + cmd, {"b": True, "f": "Arial"}), ("  →  ", {"c": GRAY}),
                                  ({"get": "o_get", "mod": "o_mode", "btn": "o_btn", "auto": "o_auto", "set": "o_set", "off": "o_off_set"}[cmd], {"f": "Arial", "c": TEAL2, "b": True})]],
      size=12)
R(s, 690, 236, 110, 320, fill=WHITE, line=TEAL, lw=2, shape=MSO_SHAPE.OVAL,
  content=[[("SPACE", {"b": True, "f": "Arial"})], [("CR/LF", {"s": 9, "c": GRAY, "f": "Arial"})], [("대기", {"s": 9, "c": GRAY})]], size=13)
L(s, 745, 556, 745, 582, color=TEAL, lw=2, arrow=False)
L(s, 745, 582, 125, 582, color=TEAL, lw=2, arrow=False)
L(s, 125, 582, 125, 426, color=TEAL, lw=2)
T(s, 200, 560, 520, 20, [[("CR / LF → IDLE  +  handshake = 1 (1 clk)", {"b": True, "c": TEAL})]], size=11)
R(s, 1060, 236, 20, 20, fill=C("FBE9D7"), line=ORANGE, lw=1.5, shape=MSO_SHAPE.OVAL)
T(s, 1086, 236, 150, 40, "= 여러 명령이 같이 쓰는 상태", size=10, color=GRAY)
RR(s, 1060, 300, 170, 120, fill=RED_L, line=RED, lw=1.0, radius=0.08,
   content=[[("틀린 글자", {"b": True, "c": RED})], [("error 1 clk · 깃발 지움", {"s": 10})], [("→ IDLE", {"s": 10})],
            [("'/' 면 → SLASH", {"s": 10, "b": True})]], size=12, align=PP_ALIGN.LEFT, margin=10)
RR(s, 1060, 432, 170, 100, fill=WHITE, line=LINE, radius=0.08,
   content=[[("IDLE 에서", {"b": True})], [("'/' 아닌 글자 무시", {"s": 10})], [("(error 없음)", {"s": 10, "c": GRAY})]],
   size=12, align=PP_ALIGN.LEFT, margin=10)


def chips(sl, x, y, label, seq, label_col):
    T(sl, x, y + 4, 110, 22, label, size=11, bold=True, color=label_col)
    xx = x + 110
    for t_, sty in seq:
        if sty == "box":
            RR(sl, xx, y, 30, 28, fill=WHITE, line=INK, lw=1.0, radius=0.12, content=t_, size=11, bold=True, name="Arial", margin=0)
            xx += 34
        elif sty == "bad":
            RR(sl, xx, y, 30, 28, fill=RED, line=None, radius=0.12, content=t_, size=11, bold=True, color=WHITE, name="Arial", margin=0)
            xx += 34
        elif sty == "dim":
            RR(sl, xx, y, 30, 28, fill=C("F2F2F2"), line=LINE, radius=0.12, content=t_, size=11, color=LGRAY, name="Arial", margin=0)
            xx += 34
        else:
            w = 9 * len(t_) + 14
            T(sl, xx, y + 5, w, 22, t_, size=10, color=RED if sty == "rtxt" else GRAY)
            xx += w


chips(s, 40, 612, "예  /get CR", [("/", "box"), ("→ SLASH", "t"), ("g", "box"), ("→ g", "t"), ("e", "box"), ("→ e", "t"), ("t", "box"),
                                   ("→ t", "t"), ("SP", "box"), ("→ SPACE", "t"), ("CR", "box"), ("→ handshake + o_get", "t")], TEAL2)
chips(s, 40, 648, "예  /gxt SP CR", [("/", "box"), ("→ SLASH", "t"), ("g", "box"), ("→ g", "t"), ("x", "bad"),
                                      ("→ error 1 clk · IDLE", "rtxt"), ("t", "dim"), ("SP", "dim"), ("CR", "dim"), ("→ IDLE 이라 무시", "t")], RED)

# ======================================================================== 7. 경계 동작
s = slide("01  DUT SPEC · 경계 동작 – 정안성", "경계 동작 — 7가지 중 4가지는 TB 로 검증, 3가지는 검증 범위 밖",
          [[N("디코더 경계 ( "), B("CR+LF · 중간 '/' · '/' 이전 글자 · 대소문자"), N(" ) 는 오류 주입으로 "), B("검증", GREEN)],
           [N("FIFO full · stop bit 0 · start glitch 는 "), B("RTL 에 처리 있음", INK), N(" , 현재 자극으로는 안 만들어짐 → "), B("검증 범위 밖", RED)]])
rows = [["#", "상황", "입력 예", "DUT 동작 (RTL)", "TB 검증"],
        ["1", "CR + LF 둘 다", "/get SP CR LF", "CR 에서 handshake, LF 는 IDLE 에서 무시 → 1 번", "✓  term CRLF 20 %"],
        ["2", "CR/LF 없이 다음 '/'", "/get SP → /mod …", "SPACE 에서 '/' = error 1 clk → 바로 SLASH, 다음 명령 정상", "✓  ERR_TERM_MISS"],
        ["3", "IDLE 에서 '/' 아닌 글자", "get SP CR", "무시 (error 없음)", "✓  ERR_NO_SLASH"],
        ["4", "대문자", "/gEt SP CR", "error 1 clk (소문자만 인식)", "✓  ERR_UPPER"],
        ["5", "FIFO_RX full 에 새 바이트", "4 byte 쌓인 상태", "push 무시 → 바이트 손실 (overflow 표시 없음)", "✗  FIFO 가 차지 않음"],
        ["6", "stop bit = 0", "framing error", "검사 없음 → 정상 바이트로 처리", "✗  자극 없음"],
        ["7", "start bit 중 짧은 1", "0.5 bit 미만 low", "START 에서 IDLE 복귀 → 바이트 안 만듦", "△  오차 프레임에서 간접"]]
st = {}
for i in range(1, 5):
    st[(i, 4)] = {"c": GREEN, "b": True}
for i in (5, 6):
    st[(i, 4)] = {"c": RED, "b": True}
st[(7, 4)] = {"c": ORANGE, "b": True}
table(s, 40, 172, [40, 210, 190, 520, 240], rows, row_h=56, size=12, cell_style=st,
      aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT], hsize=12)

# ======================================================================== 8. 검증 요약
s = slide("02  검증 요약 – 정안성", "검증 요약", None)
RR(s, 40, 100, 100, 40, fill=RED, line=None, radius=0.2, content="목적", size=14, color=WHITE, bold=True)
R(s, 150, 100, 1090, 40, fill=WHITE, line=C("808080"), lw=1.0,
  content=[[("UART Echo + ASCII 명령 디코더를 UVM 랜덤 자극으로 자동 판정 / DUT 가 견디는 baud 오차 범위 측정", {"b": True})]],
  size=15, align=PP_ALIGN.LEFT, margin=14)
kpi = [("Echo (오차 없는 frame)", [("996", 48), (" / 996", 22)], "보낸 바이트 = tx 바이트",
        ["driver 1,243 frame · fail 0", "UVM_ERROR 0"], GREEN),
       ("Baud 허용 오차", [("4.5", 48), (" % · ", 22), ("6.0", 48), (" %", 22)], "FASTER · SLOWER fail 0 상한",
        ["0.5 % 단위 21 단계 × 2 방향", "first fail : 5.0 % · 6.5 %"], ORANGE),
       ("Coverage", [("6", 48), (" 종 ", 22), ("100", 48), (" %", 22)], "6 그룹 모두 목표 bin 달성",
        ["interval 66 단계 · 오류 10 종", "baud 42 칸 (2 × 21)"], TEAL2),
       ("명령 판정 (NORMAL run)", [("186", 48), (" / 189", 22)], "정상 142 · 오류 44 PASS",
        ["fail 3 = TB 판정 순서 문제", "DUT 는 정상 (07 장)"], RED)]
for i, (head, big, sub, notes, col) in enumerate(kpi):
    x = 40 + i * 302
    L(s, x, 190, x + 280, 190, color=INK, lw=2.5, arrow=False)
    T(s, x, 202, 280, 28, head, size=16, bold=True)
    T(s, x, 244, 290, 70, [[(t_, {"s": sz, "c": col if sz > 30 else INK}) for t_, sz in big]], size=22, anchor=MSO_ANCHOR.BOTTOM)
    T(s, x, 322, 280, 24, sub, size=12, bold=True)
    L(s, x, 356, x + 280, 356, color=LINE, lw=1, arrow=False)
    T(s, x, 366, 280, 60, notes, size=12, color=GRAY, spacing=1.15)
RR(s, 40, 470, 1200, 160, fill=BG, line=None, radius=0.05)
T(s, 60, 482, 700, 24, "한 번의 run (base_uart_test · 명령 200 · sim.log)", size=13, bold=True, color=TEAL2)
flow = [("자극", "명령 200 · 1,243 frame\nNORMAL 996 · 오차 247"), ("관측", "monitor 3 · driver 정보\nID 별 log"),
        ("판정", "loopback : driver 값 vs tx\n오차 frame : % 별 표"), ("집계", "coverage 6 종\n오류 종류 재분류")]
for i, (k, v) in enumerate(flow):
    x = 60 + i * 295
    RR(s, x, 516, 250, 96, fill=WHITE, line=TEAL2, lw=1.25, radius=0.1,
       content=[[(k, {"b": True, "c": TEAL2, "s": 14})]] + [[(ln, {"s": 12})] for ln in v.split("\n")], size=12)
    if i < 3:
        L(s, x + 250, 564, x + 295, 564, color=TEAL2, lw=1.5)

# ======================================================================== 9. Verification purpose
s = slide("03  Verification Purpose – 정안성", "Verification Purpose — 해야 할 일 3가지 + 깨지기 쉬운 조건 2가지",
          [[B("해야 할 일"), N(" : Echo 무손실 · 정상 명령 인식 · 오류 명령 거부   /   "), B("깨지기 쉬운 조건", ORANGE),
            N(" : frame 간격 · baud 오차")],
           [N("각 목표마다 "), B("무엇이 틀리면 잡히는지"), N(" 를 먼저 정하고 판정 기준을 TB 에 넣음")]])
rows = [["목표", "틀리면 생기는 현상", "판정 기준", "관련 블록"],
        ["① Echo 무손실 · 무변형", "글자 누락 · 순서 뒤바뀜 · bit 오류", "driver 가 보낸 값 = tx 값 (순서대로)", "uart_rx · FIFO · uart_tx"],
        ["② 정상 명령 → handshake + 명령 신호", "명령 무시 · 다른 명령 신호 · 2 개 동시", "handshake 1 + 정답 명령 신호만 1", "UART_ASCII_DECODER"],
        ["③ 오류 명령 → error", "틀린 명령 실행 · error 누락", "error 1 · handshake 0 · 명령 신호 0", "UART_ASCII_DECODER"],
        ["④ frame 간격 0 ~ 6.5 µs · 연속", "연속 수신에서 글자 누락 · FIFO 처리 오류", "interval 66 단계 모두 관측 + Echo 일치", "uart_rx · FIFO"],
        ["⑤ baud 오차 ± 0 ~ 10 %", "PC 클럭 차이에서 오수신", "오차 0.5 % 단위 pass / fail 표", "uart_rx (16x 샘플)"]]
st = {(i, 0): {"b": True} for i in range(1, 6)}
st[(5, 0)] = {"b": True, "c": ORANGE}
st[(4, 0)] = {"b": True, "c": ORANGE}
table(s, 40, 172, [320, 330, 330, 220], rows, row_h=60, size=12, cell_style=st, hsize=13)
RR(s, 40, 548, 1200, 70, fill=WHITE, line=LINE, radius=0.1,
   content=[[("검증 범위 밖  ", {"b": True, "c": RED}), ("FIFO overflow · framing error (stop bit 0) · reset 도중 동작 → 현재 자극으로 발생하지 않음 (01 경계 동작 5 · 6)", {})]],
   size=13, align=PP_ALIGN.LEFT, margin=16)

# ======================================================================== 10. Plan : stimulus
s = slide("04  Verification Plan · 입력 자극 – 정안성", "입력 자극 — 명령 1 개를 byte 로 쪼개 item 1 개 = UART frame 1 개",
          [[N("명령 결정 ( "), B("정상 70 % · 오류 9 종 30 %"), N(" ) → byte 큐 → item 마다 "),
            B("간격 0 ~ 65 (× 100 ns)", ORANGE), N(" · "), B("baud 오차 0 ~ 10 %", PURPLE)],
           [N("item 은 1 byte 라 driver · monitor 는 명령 형식을 몰라도 됨 · 명령 정보는 시퀀스가 가짐")]])
steps = [("① 명령 결정", "cmd 6 종 · 공백 · CR/LF/CRLF\nerr_kind 10 종 (정상 포함)"), ("② byte 큐", "build_bytes()\n오류 종류대로 한 군데 망가뜨림"),
         ("③ item 랜덤", "rx_data = 큐 값 · interval 0~65\nkind · baud_x10 (0~100, 5 간격)"), ("④ driver", "interval × 10 clk idle\n10 bit frame (bit 폭 × 1 ∓ 오차)")]
for i, (k, v) in enumerate(steps):
    x = 40 + i * 302
    RR(s, x, 168, 270, 88, fill=WHITE, line=TEAL2, lw=1.25, radius=0.1,
       content=[[(k, {"b": True, "c": TEAL2, "s": 13})]] + [[(ln, {"s": 11})] for ln in v.split("\n")], size=11)
    if i < 3:
        L(s, x + 270, 212, x + 302, 212, color=TEAL2, lw=1.5)
rows = [["오류 종류", "입력 예", "DUT 기대"],
        ["정상", "/get SP CR", "handshake + o_get"], ["'/' 누락", "get SP CR", "출력 없음"],
        ["글자 누락", "/gt SP CR", "error"], ["글자 추가", "/gext SP CR", "error"],
        ["글자 교체", "/gxt SP CR", "error"], ["대문자", "/gEt SP CR", "error"],
        ["공백 누락", "/get CR", "error"], ["공백 2 개", "/get SP SP CR", "error"],
        ["CR/LF 누락", "/get SP → 다음 '/'", "error"], ["무작위", "1 ~ 7 byte", "scb 판정"]]
st = {(1, 2): {"c": GREEN, "b": True}}
for i in range(3, 10):
    st[(i, 2)] = {"c": RED}
table(s, 40, 272, [130, 200, 170], rows, row_h=34, size=11, cell_style=st)
T(s, 560, 272, 400, 22, "시퀀스 4 종 — item_random() 만 바꿈", size=13, bold=True, color=TEAL)
rows = [["시퀀스", "kind", "간격", "용도"],
        ["base_uart_seq", "NORMAL 8 : FASTER 1 : SLOWER 1", "0 ~ 65", "전체 (이번 run)"],
        ["uart_burst_seq", "NORMAL", "0", "연속 수신"],
        ["uart_fast_seq", "FASTER 0 ~ 10 %", "0 ~ 65", "빠른 PC"],
        ["uart_slow_seq", "SLOWER 0 ~ 10 %", "0 ~ 65", "느린 PC"]]
table(s, 560, 298, [150, 250, 80, 200], rows, row_h=34, size=11, bold_first=True)
RR(s, 560, 482, 680, 168, fill=BG, line=None, radius=0.06,
   content=[[("제약 설계", {"b": True, "c": TEAL2, "s": 13})],
            [("· 교체 · 추가 글자 = 명령어에 없는 소문자만 → 우연히 다른 유효 명령이 되지 않음", {})],
            [("· 마지막 명령엔 CR/LF 누락 · 무작위 금지 → 다음 명령 없이 결과 미확정 방지", {})],
            [("· 오차 frame 뒤 2 bit idle → frame 마다 재동기 (오차가 다음 frame 으로 누적 안 됨)", {})],
            [("· baud_x10 : 0 ~ 100 중 5 배수 → 0.5 % 단위 21 단계 균등", {})]], size=12, align=PP_ALIGN.LEFT,
   anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.15)

# ======================================================================== 11. Plan : coverage
s = slide("04  Verification Plan · Coverage – 정안성", "Coverage — 6 그룹, 오류 종류는 받은 바이트로 다시 분류",
          [[N("시퀀스가 '만든 것' 이 아니라 DUT 가 "), B("'받은 것'"), N(" 을 셈 → monitor · driver 의 analysis port 를 scb 와 같이 받음 (1 : N)")],
           [B("cg_err", ORANGE), N(" : 명령이 끝날 때까지 모은 뒤 분류 · DUT 결과는 몇 clk 늦게 오므로 "), B("다음 바이트에서 확정", ORANGE)]])
rows = [["covergroup", "소스", "bin", "목표"],
        ["cg_interval", "mon_rx", "frame 간격 0 ~ 65 (66)", "100 %"],
        ["cg_byte", "mon_rx · mon_tx", "/ · CR · LF · 공백 · 소문자 · 대문자 · 숫자", "100 %"],
        ["cg_out", "mon_cmd", "handshake 명령 6 · error", "100 %"],
        ["cg_cmd", "rx 큐 + mon_cmd", "정상/오류 × 결과 · 명령 6 × CR/LF", "100 %"],
        ["cg_err", "rx 바이트 열 + mon_cmd", "오류 10 종 × 결과 (없음 / hs / error)", "100 %"],
        ["cg_baud", "driver", "FASTER/SLOWER × 0.0 ~ 10.0 % (42)", "100 %"]]
st = {(i, 0): {"b": True, "f": "Arial"} for i in range(1, 7)}
table(s, 40, 170, [140, 190, 330, 80], rows, row_h=40, size=11, cell_style=st,
      aligns=[PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER])
T(s, 800, 168, 440, 22, "cg_err 분류 — 끝난 명령 전체로", size=13, bold=True, color=ORANGE)
cls = [["남은 글자 vs 정답", "분류"], ["일치 · 공백 1 · CR/LF", "정상"], ["일치 · 공백 0 / 2+", "공백 누락 / 2 개"],
       ["일치 · 종단 없이 다음 '/'", "CR/LF 누락"], ["일치 · '/' 없음", "'/' 누락"], ["1 글자 다름 (대소문자)", "대문자"],
       ["1 글자 다름", "글자 교체"], ["1 글자 많음 / 적음", "글자 추가 / 누락"], ["그 외", "무작위"]]
table(s, 800, 196, [250, 190], cls, row_h=31, size=11, hdr=ORANGE)
RR(s, 40, 470, 740, 180, fill=BG, line=None, radius=0.05)
T(s, 56, 480, 700, 22, "왜 끝까지 모아야 하나", size=13, bold=True, color=ORANGE)
for i, (src, seen) in enumerate([("/gxt SP CR", "/gx"), ("/gext SP CR", "/gex")]):
    yy = 516 + i * 46
    T(s, 60, yy + 4, 150, 22, src, size=12, name=MONO)
    T(s, 214, yy + 4, 40, 22, "→", size=12, color=GRAY)
    RR(s, 250, yy, 110, 30, fill=WHITE, line=RED, radius=0.2, content=seen, size=12, name=MONO, color=RED)
    T(s, 370, yy + 4, 400, 22, "error 시점 큐 (첫 틀린 글자까지)", size=11, color=GRAY)
T(s, 60, 612, 700, 30, [[("→ 둘 다 '예상 밖 글자' — 교체인지 추가인지 구분 불가 → CR/LF 또는 다음 '/' 까지 모아서 분류", {"b": True})]], size=12)

# ======================================================================== 12. UVM structure
s = slide("05  UVM Structure – 정안성", "UVM 구조 — agent 3 개가 관측, scoreboard · coverage 가 같은 값을 받음",
          [[B("agt_rx"), N(" : sequencer · driver · mon_rx  /  "), B("agt_tx", PURPLE), N(" : mon_tx  /  "), B("agt_cmd", ORANGE),
            N(" : mon_cmd (decoder 출력)")],
           [N("driver 도 보낸 frame 정보 (데이터 · kind · 오차) 를 "), B("drv_port"), N(" 로 내보냄 → 모니터가 못 보는 오차 % 를 scb · cov 가 앎")]])
# diagram (left)
RR(s, 40, 168, 640, 490, fill=None, line=LINE, lw=1.0, dash=True, radius=0.03)
T(s, 52, 172, 500, 18, "uvm_test_top : base_uart_test  →  env : uart_env", size=10, color=GRAY, name="Arial")
RR(s, 60, 200, 230, 250, fill=C("EEF6F5"), line=TEAL2, lw=1.25, radius=0.05)
T(s, 70, 204, 200, 18, "agt_rx", size=11, bold=True, color=TEAL2, name="Arial")
for i, n in enumerate(["sqr (uvm_sequencer)", "drv (uart_driver)", "mon_rx (uart_rx_monitor)"]):
    RR(s, 76, 232 + i * 70, 198, 50, fill=WHITE, line=TEAL2, lw=1.0, radius=0.12, content=n, size=11, name="Arial")
L(s, 175, 282, 175, 302, color=TEAL2)
RR(s, 330, 196, 120, 60, fill=C("F2F2F2"), line=INK, lw=1.75, radius=0.1,
   content=[[("DUT", {"b": True})], [("uart_loopback_top", {"s": 8})]], size=13, name="Arial")
L(s, 274, 327, 360, 256, color=ORANGE, lw=1.5)
T(s, 312, 280, 50, 16, "i_rx", size=9, color=ORANGE, name="Arial")
T(s, 80, 425, 200, 16, "관측 : i_rx", size=9, color=GRAY, name="Arial")
RR(s, 60, 470, 230, 70, fill=C("F6F0FA"), line=PURPLE, lw=1.25, radius=0.08)
T(s, 70, 474, 200, 18, "agt_tx", size=11, bold=True, color=PURPLE, name="Arial")
RR(s, 76, 494, 198, 38, fill=WHITE, line=PURPLE, lw=1.0, radius=0.15, content="mon_tx (uart_tx_monitor)", size=11, name="Arial")
T(s, 160, 474, 120, 16, "관측 : o_tx", size=9, color=GRAY, name="Arial", align=PP_ALIGN.RIGHT)
RR(s, 60, 560, 230, 80, fill=C("FDF3EC"), line=ORANGE, lw=1.25, radius=0.08)
T(s, 70, 564, 200, 18, "agt_cmd", size=11, bold=True, color=ORANGE, name="Arial")
RR(s, 76, 588, 198, 40, fill=WHITE, line=ORANGE, lw=1.0, radius=0.15, content="mon_cmd (uart_cmd_monitor)", size=11, name="Arial")
T(s, 130, 564, 150, 16, "관측 : decoder 출력", size=9, color=GRAY, name="Arial", align=PP_ALIGN.RIGHT)
RR(s, 520, 250, 140, 80, fill=WHITE, line=INK, lw=1.75, radius=0.1,
   content=[[("scb", {"b": True})], [("uart_scb · imp × 4", {"s": 9})]], size=14, name="Arial")
RR(s, 520, 480, 140, 80, fill=WHITE, line=INK, lw=1.75, radius=0.1,
   content=[[("cov", {"b": True})], [("uart_cov · imp × 4", {"s": 9})]], size=14, name="Arial")
BUS = 470
L(s, BUS, 290, BUS, 608, color=INK, lw=2.5, arrow=False)
for yy in (327, 397, 513, 608):
    L(s, 274, yy, BUS, yy, color=C("A6A6A6"), lw=1.25, arrow=False)
T(s, 300, 330, 160, 16, "drv_port", size=9, color=GRAY, name="Arial")
L(s, BUS, 290, 520, 290)
L(s, BUS, 520, 520, 520)
T(s, 486, 590, 190, 40, ["analysis port 1 : N", "(scb · cov 동시)"], size=9, color=GRAY, name="Arial")

# build phase topology (right)
topo = ["Name                     Type",
        "uvm_test_top             base_uart_test",
        "  env                    uart_env",
        "    agt_cmd              uart_agent_cmd",
        "      mon_cmd            uart_cmd_monitor",
        "    agt_rx               uart_agent_rx",
        "      drv                uart_driver",
        "        drv_port         uvm_analysis_port",
        "      mon_rx             uart_rx_monitor",
        "      sqr                uvm_sequencer",
        "    agt_tx               uart_agent_tx",
        "      mon_tx             uart_tx_monitor",
        "    cov                  uart_cov",
        "      imp_cmd · imp_drv · imp_rx · imp_tx",
        "    scb                  uart_scb",
        "      imp_cmd · imp_drv · imp_rx · imp_tx"]
term(s, 700, 168, 540, 400, topo, size=11, title="sim.log  [UVMTOP]  UVM testbench topology (build phase 후)")
RR(s, 700, 580, 540, 78, fill=TEAL_L, line=None, radius=0.1,
   content=[[("build 순서 (log)  ", {"b": True, "c": TEAL2}), ("TEST → ENV → AGENT[CMD] → mon_cmd → AGENT[RX] → DRIVER → mon_rx → AGENT[TX] → mon_tx → COVERAGE → SCOREBOARD", {"s": 11})]],
   size=12, align=PP_ALIGN.LEFT, margin=14)

exec(SLIDE_UVM)

exec(SLIDE_RUN)

# ======================================================================== 15. Result ① ID
s = slide("06  Simulation Result · log – 정안성", "log 를 ID 로 나눠 봄 — 보낸 1,243 byte 가 tx 에서 1,243 byte 로 돌아옴",
          [[B("grep -c"), N(" 로 ID 별 줄 수 → "), B("DRV 1,243 = MON_TX 1,243", PURPLE), N(" = SCB_LOOP 996 (NORMAL) + SCB_TOL 247 (오차 frame)")],
           [B("MON_RX 1,278", RED), N(" 만 다름 → 오차 frame 뒤 mon_rx 가 동기를 잃은 흔적 (07 트러블슈팅) · UVM_ERROR 0")]])
rows = [["ID", "찍는 곳", "내용", "개수"],
        ["SEQ", "sequence", "명령 1 개 생성", "200"],
        ["DRV", "uart_driver", "보낸 byte · interval · kind(%)", "1,243"],
        ["MON_RX", "uart_rx_monitor", "받은 byte · 측정 interval", [("1,278", {"c": RED, "b": True})]],
        ["MON_TX", "uart_tx_monitor", "Echo byte", "1,243"],
        ["MON_CMD", "uart_cmd_monitor", "decoder 출력 (hs · err · 명령)", "183"],
        ["SCB_LOOP", "uart_scb", "NORMAL frame 비교", "996"],
        ["SCB_TOL", "uart_scb", "오차 frame 결과", "247"],
        ["COV_ERR", "uart_cov", "명령별 오류 종류 분류", "134"]]
st = {(i, 0): {"b": True, "f": "Arial"} for i in range(1, 9)}
table(s, 40, 170, [110, 170, 250, 90], rows, row_h=40, size=12, cell_style=st,
      aligns=[PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.RIGHT])
term(s, 680, 170, 560, 360, [
    [("$ grep -A 22 \"Report counts by id\" sim.log", {"c": GOLD})],
    "** Report counts by id",
    "[COV_ERR]   134",
    [("[DRV]  1243", {"c": C("8FD19E")})],
    "[MON_CMD]   183",
    [("[MON_RX]  1278", {"c": C("FF8A80")})],
    [("[MON_TX]  1243", {"c": C("8FD19E")})],
    "[SCB_LOOP]   996",
    "[SCB_TOL]   247",
    "[SEQ]   200",
    "",
    [("$ grep \"UVM_ERROR :\" sim.log", {"c": GOLD})],
    "UVM_ERROR :    0"], size=12, title="terminal")
RR(s, 680, 544, 560, 106, fill=BG, line=None, radius=0.06,
   content=[[("자주 쓴 grep", {"b": True, "c": TEAL2})],
            [("grep -E \"\\[(DRV|MON_RX)\\]\" sim.log", {"f": MONO, "s": 11}), ("   보낸 것 vs 받은 것", {"s": 11, "c": GRAY})],
            [("grep \"\\[SCB_TOL\\] FAIL\" sim.log", {"f": MONO, "s": 11}), ("   오차 frame 실패만", {"s": 11, "c": GRAY})],
            [("clog SEQ MON_CMD SCB_CMD", {"f": MONO, "s": 11}), ("   ID 별 색 구분", {"s": 11, "c": GRAY})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=12, spacing=1.1)

# ======================================================================== 16. Result ② 명령 하나 추적
s = slide("06  Simulation Result · log – 정안성", "명령 하나 추적 — /mod CR LF : CR 수신 9.5 bit 지점 직후 handshake",
          [[N("같은 byte 가 "), B("MON_RX (9.5 bit)"), N(" → "), B("DRV (10 bit, frame 끝)"), N(" → "), B("MON_TX (Echo 9.5 bit)", PURPLE),
            N(" 순서로 찍힘 · byte 사이 약 1.04 ms + interval")],
           [N("CR 은 "), B("SLOWER 6.5 %", ORANGE), N(" frame 이었지만 DUT 는 정상 수신 → "), B("handshake + o_mode"), N(" · Echo 도 일치 (SCB_TOL PASS)")]])
lines = [
    ("  0.000", "SEQ", "[CMD 1/200] CMD_MOD  ERR_NONE : \"/mod<sp>\\r\\n\"", 1),
    ("992.450", "MON_RX", "rx=2f \"/\" iv=-1", 2),
    ("1044.530", "DRV", "[FRAME_DONE] rx=2f \"/\" iv=29 kind=NORMAL(0.0%)", 0),
    ("1985.605", "MON_TX", "tx=2f \"/\"", 3),
    ("1985.605", "SCB_LOOP", "PASS : exp = 2f , act = 2f", 0),
    ("2035.660", "MON_RX", "rx=6d \"m\" iv=16", 0),
    ("2087.740", "DRV", "[FRAME_DONE] rx=6d \"m\" iv=16 kind=NORMAL(0.0%)", 0),
    ("  ...", "", "o · d · <sp> 같은 패턴", 0),
    ("6212.500", "MON_RX", "rx=0d \"\\r\" iv=55", 4),
    ("6217.100", "MON_CMD", "hs=1 err=0 | get=0 set=0 btn=0 mode=1 auto=0 off=0", 5),
    ("6540.604", "DRV", "[FRAME_DONE] rx=0d \"\\r\" iv=55 kind=SLOWER(6.5%)", 6),
    ("7206.625", "SCB_TOL", "PASS : SLOWER  6.5 % exp = 0d , act = 0d", 7),
]
idc = {"SEQ": C("C9A0FF"), "MON_RX": C("80CBC4"), "DRV": C("A5D6A7"), "MON_TX": C("CE93D8"), "SCB_LOOP": C("FFE082"),
       "MON_CMD": C("FFAB91"), "SCB_TOL": C("FFE082"), "": TERM_FG}
tl = []
for t_, id_, msg, n in lines:
    tl.append([(f"{n} " if n else "  ", {"c": GOLD, "b": True}), (f"@ {t_:>9} us  ", {"c": C("9E9E9E")}),
               (f"[{id_}] " if id_ else "", {"c": idc[id_], "b": True}), (msg, {})])
term(s, 40, 168, 800, 300, tl, size=11, title="$ clog SEQ DRV MON_RX MON_TX MON_CMD SCB_LOOP SCB_TOL   (sim.log, 0 ~ 7.3 ms)")
RR(s, 40, 484, 800, 166, fill=BG, line=None, radius=0.05,
   content=[[("읽는 순서", {"b": True, "c": TEAL2, "s": 13})],
            [("· 같은 byte : ", {"b": True}), ("MON_RX (9.5 bit) → DRV (frame 끝) → MON_TX · SCB (Echo 9.5 bit, 약 1 frame 뒤)", {})],
            [("· 명령 끝 : ", {"b": True}), ("마지막 글자 MON_RX 직후 MON_CMD (handshake) — 4.6 µs 뒤", {})],
            [("· 오차 frame : ", {"b": True}), ("loopback 결과가 SCB_LOOP 대신 SCB_TOL 로 찍힘", {})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.15)
marks = []
expl = {1: ("t = 0", "시퀀스가 명령 /mod CR LF 생성"), 2: ("+ 992 µs", "첫 글자 '/' — start 하강 + 9.5 bit"),
        3: ("+ 1,986 µs", "Echo '/' 수신 → driver 값과 비교 PASS"), 4: ("6,212.5 µs", "CR (SLOWER 6.5 %) mon_rx 9.5 bit"),
        5: ("6,217.1 µs", "handshake + o_mode (CR 의 stop 중앙)"), 6: ("6,540.6 µs", "driver 끝 = 10.65 bit frame + 2 bit idle"),
        7: ("7,206.6 µs", "CR Echo = 0d → 오차 frame 표 PASS")}
for n, yy in marks:
    badge(s, 812, yy - 2, n, fill=GOLD, color=INK, d=22, size=10)
for i, n in enumerate(range(1, 8)):
    yy = 176 + i * 66
    badge(s, 860, yy, n, fill=GOLD, color=INK, d=26, size=11)
    T(s, 896, yy - 2, 340, 24, expl[n][0], size=14, bold=True)
    T(s, 896, yy + 24, 340, 24, expl[n][1], size=11, color=GRAY)

# ======================================================================== 17. Result ③ interval
s = slide("06  Simulation Result · interval – 정안성", "interval — driver 가 정한 간격을 mon_rx 가 같은 값으로 측정",
          [[B("DRV iv"), N(" = frame 앞 idle (× 100 ns) · "), B("MON_RX iv"), N(" = start 간격 − 10 bit 를 100 ns 단위로 반올림 → 같은 byte 에서 같은 값")],
           [N("MON_RX 가 먼저 찍힘 ( 9.5 bit ) → DRV 는 frame 끝 ( 10 bit ) · 첫 frame 은 이전이 없어 "), B("−1"), N(" · DRV 쪽 0 ~ 65 66 단계 모두 등장")]])
term(s, 40, 168, 760, 300, [
    [("$ grep -E \"\\[(DRV|MON_RX)\\]\" sim.log | head", {"c": GOLD})],
    [("@ 992.450 us: [MON_RX] rx=2f \"/\" ", {}), ("iv=-1", {"c": C("FF8A80"), "b": True})],
    [("@ 1044.530 us: [DRV] [FRAME_DONE] rx=2f \"/\" ", {}), ("iv=29", {"c": C("FFE082"), "b": True}), (" kind=NORMAL(0.0%)", {})],
    [("@ 2035.660 us: [MON_RX] rx=6d \"m\" ", {}), ("iv=16", {"c": C("8FD19E"), "b": True})],
    [("@ 2087.740 us: [DRV] [FRAME_DONE] rx=6d \"m\" ", {}), ("iv=16", {"c": C("8FD19E"), "b": True}), (" kind=NORMAL(0.0%)", {})],
    [("@ 3077.870 us: [MON_RX] rx=6f \"o\" ", {}), ("iv=6", {"c": C("8FD19E"), "b": True})],
    [("@ 3129.950 us: [DRV] [FRAME_DONE] rx=6f \"o\" ", {}), ("iv=6", {"c": C("8FD19E"), "b": True}), (" kind=NORMAL(0.0%)", {})],
    "",
    [("$ grep \"\\[DRV\\]\" sim.log | grep -o \"iv=[0-9]*\" | sort -u | wc -l", {"c": GOLD})],
    "66"], size=11, title="terminal")
RR(s, 820, 168, 420, 300, fill=WHITE, line=TEAL2, lw=1.25, radius=0.05)
T(s, 838, 178, 390, 24, "검산 : 'm' 의 iv = 16", size=14, bold=True, color=TEAL2)
T(s, 838, 210, 390, 250, [
    [("start 간격", {"b": True}), ("  2035.660 − 992.450", {"f": MONO, "s": 11})],
    [("", {})], [("= 1,043.21 µs", {"f": MONO})],
    [("− 10 bit", {"b": True}), ("  1,041.60 µs", {"f": MONO, "s": 11})],
    [("= 1.61 µs", {"f": MONO})],
    [("÷ 100 ns", {"b": True}), ("  → 16.1 → 반올림", {"s": 11})],
    [("= 16  ✓", {"b": True, "c": GREEN, "s": 16})]], size=13, spacing=1.15)
RR(s, 40, 486, 1200, 164, fill=BG, line=None, radius=0.05)
T(s, 58, 496, 600, 24, "언제 · 무엇이 찍히나", size=13, bold=True, color=TEAL2)
when = [("SEQ", "명령 시작 (byte 보내기 전)"), ("MON_RX", "start 하강 + 9.5 bit"), ("DRV", "frame 끝 (오차 frame 은 + idle)"),
        ("MON_CMD", "rx_done + 2 clk (negedge 샘플)"), ("MON_TX", "Echo start + 9.5 bit"), ("COV_ERR", "명령 끝난 다음 바이트 수신 시")]
for i, (k, v) in enumerate(when):
    col, row = i % 3, i // 3
    xx, yy = 58 + col * 395, 530 + row * 56
    RR(s, xx, yy, 92, 30, fill=TEAL, line=None, radius=0.2, content=k, size=11, bold=True, color=WHITE, name="Arial")
    T(s, xx + 100, yy + 4, 290, 24, v, size=12)

exec(SLIDE_OUT)

# ======================================================================== 18. Result ④ 허용 오차
s = slide("06  Simulation Result · baud 허용 오차 – 정안성", "baud 허용 오차 — FASTER 4.5 %, SLOWER 6.0 % 까지 fail 0",
          [[B("FASTER", RED), N(" : 5.0 % 에서 첫 fail (6 개 중 1) → 5.5 % 부터 전부 fail  ·  "), B("SLOWER", PURPLE), N(" : 6.5 % 에서 첫 fail → 9.0 % 부터 대부분 fail")],
           [N("오차 frame 247 개 · 0.5 % 단위 21 단계 × 2 방향 = "), B("cg_baud 42 칸 100 %"), N(" · 이 결과는 PASS 판정에서 제외 (측정 목적)")]])
cats = [f"{i*0.5:.1f}" for i in range(21)]
fp = [4, 5, 5, 7, 10, 11, 10, 3, 4, 3, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
ff = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 6, 6, 4, 2, 7, 3, 2, 5, 8]
sp = [3, 5, 4, 8, 4, 6, 5, 13, 8, 5, 6, 4, 10, 12, 2, 1, 1, 3, 0, 0, 1]
sf = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 4, 2, 5, 7, 7, 1]


def bar(sl, x, y, w, h, title_, p, f):
    cd = CategoryChartData()
    cd.categories = cats
    cd.add_series("pass", p)
    cd.add_series("fail", f)
    gf = sl.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED, px(x), px(y), px(w), px(h), cd)
    ch = gf.chart
    ch.has_title = True
    ch.chart_title.text_frame.text = title_
    for p_ in ch.chart_title.text_frame.paragraphs:
        for r_ in p_.runs:
            font(r_, 13, True, INK)
    ch.has_legend = True
    ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(10)
    plot = ch.plots[0]
    plot.gap_width = 40
    plot.series[0].format.fill.solid()
    plot.series[0].format.fill.fore_color.rgb = C("81C784")
    plot.series[1].format.fill.solid()
    plot.series[1].format.fill.fore_color.rgb = C("E57373")
    ca = ch.category_axis
    ca.tick_labels.font.size = Pt(9)
    ca.has_title = True
    ca.axis_title.text_frame.text = "오차 (%)"
    for p_ in ca.axis_title.text_frame.paragraphs:
        for r_ in p_.runs:
            font(r_, 9, False, GRAY)
    va = ch.value_axis
    va.tick_labels.font.size = Pt(9)
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = C("E0E0E0")


bar(s, 40, 166, 600, 300, "FASTER (bit 짧게)", fp, ff)
bar(s, 640, 166, 600, 300, "SLOWER (bit 길게)", sp, sf)
term(s, 40, 480, 600, 170, [
    [("$ grep \"\\[SCB_TOL\\] FAIL\" sim.log | head -3", {"c": GOLD})],
    "[SCB_TOL] FAIL : FASTER 10.0 % exp = 20 , act = 90",
    "[SCB_TOL] FAIL : FASTER  6.0 % exp = 0d , act = 8d",
    "[SCB_TOL] FAIL : FASTER  8.0 % exp = 64 , act = b4",
    "",
    [("→ 0d → 8d : bit 7 자리에 stop bit (1) 를 읽음", {"c": C("FFE082")})]], size=11, title="terminal")
RR(s, 660, 480, 580, 170, fill=WHITE, line=LINE, radius=0.06)
T(s, 678, 490, 540, 24, "경계가 5.0 % · 6.5 % 인 이유 (DUT bit 7 샘플 = 8.5 bit + 최대 1/16 bit)", size=12, bold=True, color=INK)
T(s, 678, 520, 545, 130, [
    [("FASTER", {"b": True, "c": RED}), (" : bit 7 끝 = 9 × (1 − p) < 8.5625 → ", {}), ("p > 4.9 %", {"b": True})],
    [("    → 5 % 에서 bit 7 대신 stop (1) 을 읽음  (0d → 8d)", {"s": 11, "c": GRAY})],
    [("SLOWER", {"b": True, "c": PURPLE}), (" : bit 7 시작 = 8 × (1 + p) > 8.5 → ", {}), ("p > 6.25 %", {"b": True})],
    [("    → 6.5 % 에서 bit 7 대신 bit 6 을 읽음", {"s": 11, "c": GRAY})]], size=12, spacing=1.15)

# ======================================================================== 19. Troubleshooting ① mon_rx 동기
s = slide("07  Troubleshooting ① – 정안성", "mon_rx 동기 이탈 — 오차 frame 뒤 TB 모니터가 가짜 start 를 잡음 (DUT 는 정상)",
          [[B("현상", RED), N(" : DRV · MON_TX 1,243 인데 "), B("MON_RX 1,278", RED), N(" · iv = −520 같은 불가능한 값 · 오류 분류 '무작위' 46")],
           [B("원인"), N(" : mon_rx 가 9.5 bit 에서 SLOWER frame 의 bit 7 (0) 을 새 start 로 착각 · DUT 는 0.5 bit 재확인으로 걸러냄")]],
          label="원인", label_fill=RED)
for i, (k, col) in enumerate([("1 현상", RED), ("2 원인", ORANGE), ("3 해결", TEAL2), ("4 적용 결과", GRAY)]):
    RR(s, 40 + i * 300, 162, 286, 30, fill=col if i < 2 else WHITE, line=col, radius=0.3, content=k, size=12, bold=True,
       color=WHITE if i < 2 else col)
term(s, 40, 206, 640, 250, [
    [("$ clog DRV MON_RX | sed -n '22,30p'", {"c": GOLD})],
    [("@ 6212.500 us: [MON_RX] rx=0d \"\\r\" iv=55", {})],
    [("@ 6540.604 us: [DRV] rx=0d \"\\r\" iv=55 kind=SLOWER(6.5%)", {"c": C("FFE082")})],
    [("@ 7202.020 us: [MON_RX] rx=53 \"S\" ", {"c": C("FF8A80")}), ("iv=-520", {"c": C("FF8A80"), "b": True})],
    [("@ 7583.410 us: [DRV] rx=0a \"\\n\" iv=12 kind=NORMAL", {})],
    [("@ 8191.540 us: [MON_RX] rx=f4 \"<f4>\" ", {"c": C("FF8A80")}), ("iv=-520", {"c": C("FF8A80"), "b": True})],
    [("@ 8629.220 us: [DRV] rx=2f \"/\" iv=42 kind=NORMAL", {})],
    [("@ 9181.060 us: [MON_RX] rx=34 \"4\" ", {"c": C("FF8A80")}), ("iv=-520", {"c": C("FF8A80"), "b": True})],
    "",
    [("→ SLOWER CR 뒤 NORMAL frame 까지 mon_rx 값이 어긋남", {"c": C("FFE082")})]], size=11, title="terminal  (sim.log)")
# timing picture
RR(s, 700, 206, 540, 250, fill=WHITE, line=LINE, radius=0.04)
T(s, 716, 214, 500, 22, "SLOWER 6.5 % frame 끝부분 (bit 단위)", size=12, bold=True, color=ORANGE)
UB, XB = 125, 720            # px per nominal bit, x of 7.0 bit


def bx(b):
    return XB + (b - 7.0) * UB


T(s, 716, 242, 120, 18, "송신 bit 경계", size=10, color=GRAY)
for nm, a0, a1, v in [("bit 6", 7 * 1.065, 8 * 1.065, 1), ("bit 7 = 0", 8 * 1.065, 9 * 1.065, 0),
                      ("stop", 9 * 1.065, 10 * 1.065, 1)]:
    R(s, bx(a0), 262, bx(a1) - bx(a0), 30, fill=C("F2F2F2") if v else ORANGE_L, line=INK, lw=0.75,
      content=nm, size=9, name="Arial", margin=0)
for b_ in (8, 9, 10, 11):
    T(s, bx(b_) - 20, 296, 40, 14, f"{b_}", size=8, color=LGRAY, align=PP_ALIGN.CENTER, name="Arial")
L(s, bx(9.5), 252, bx(9.5), 350, color=RED, lw=2, arrow=False)
T(s, bx(9.5) - 150, 312, 145, 36, [[("9.5 bit", {"b": True, "c": RED, "f": "Arial"})], [("mon_rx 끝 · DUT rx_done", {"s": 9})]],
  size=11, spacing=1.0, align=PP_ALIGN.RIGHT)
R(s, bx(9.5), 330, bx(10.0) - bx(9.5), 10, fill=TEAL_L, line=TEAL2, lw=0.75)
T(s, bx(9.5), 342, 220, 16, "DUT 0.5 bit 재확인 → 이미 1", size=9, color=TEAL2)
T(s, 716, 360, 510, 90, [[("DUT uart_rx", {"b": True, "c": TEAL2}), (" : 9.5 bit 에 0 감지 → START 에서 0.5 bit 동안 0 유지 확인 → bit 7 이 9.59 bit 에 끝나 1 → IDLE 복귀", {"s": 11})],
                          [("TB mon_rx", {"b": True, "c": RED}), (" : 재확인 없이 바로 start 로 보고 8 bit 를 읽음 → 이후 frame 까지 어긋남", {"s": 11})]], size=12, spacing=1.1)
RR(s, 40, 472, 590, 178, fill=TEAL_L, line=None, radius=0.05,
   content=[[("3 해결 (적용 전 · 방향)", {"b": True, "c": TEAL2, "s": 13})],
            [("· mon_rx 에도 0.5 bit 지점에서 rx = 0 재확인 (DUT 와 같은 glitch 제거)", {})],
            [("· 또는 stop bit 끝 (10 bit) 까지 기다린 뒤 다음 start 대기", {})],
            [("· loopback 기대값은 이미 driver 값 사용 → Echo 판정에는 영향 없음", {"b": True})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.15)
RR(s, 650, 472, 590, 178, fill=WHITE, line=LINE, radius=0.05,
   content=[[("4 영향 범위", {"b": True, "c": GRAY, "s": 13})],
            [("· 영향 받음 : mon_rx 기반 명령 판정 · cg_err 분류 ('무작위' 46) · cg_interval 값", {})],
            [("· 영향 없음 : Echo 판정 (driver ↔ mon_tx) · 허용 오차 표 · DUT 출력 집계", {})],
            [("· 그래서 오차 frame 이 섞인 run 에서는 명령 판정을 건너뜀 (183 건)", {"c": GRAY})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.15)

# ======================================================================== 20. Troubleshooting ② 판정 순서
s = slide("07  Troubleshooting ② – 정안성", "명령 판정 fail 3 건 — DUT 가 아니라 scoreboard 판정 순서 문제",
          [[B("현상", RED), N(" : NORMAL 전용 run (명령 200) 에서 "), B("command_fail 3", RED), N(" — 3 건 모두 CR/LF 누락 명령 바로 다음의 정상 명령")],
           [B("원인"), N(" : 이전 명령의 error 가 다음 명령의 '/' 보다 "), B("늦게"), N(" 도착 → scb 가 새 큐 '/' 로 판정하고 지움 → 다음 명령이 '/' 없는 오류로 보임")]],
          label="원인", label_fill=RED)
T(s, 40, 166, 600, 20, "log : sim/simlog/01_base_test.log (NORMAL 전용, 명령 200)", size=10, color=GRAY)
x = 40
for b_ in ["/", "g", "e", "t", "SP"]:
    RR(s, x, 194, 46, 40, fill=WHITE, line=INK, radius=0.12, content=b_, size=13, bold=True, name="Arial", margin=0)
    x += 52
x += 30
for i, b_ in enumerate(["/", "m", "o", "d", "SP", "LF"]):
    RR(s, x, 194, 46, 40, fill=C("D9D9D9") if i == 0 else WHITE, line=INK, radius=0.12, content=b_, size=13, bold=True,
       name="Arial", margin=0)
    x += 52
T(s, 40, 238, 260, 18, "명령 9 : CR/LF 누락", size=11, color=GRAY)
T(s, 340, 238, 260, 18, "명령 10 : 정상", size=11, color=GRAY)
steps = [(1, "'/' 도착", "scb 큐 새로 시작 → 큐 = '/'"), (2, "DUT error 도착 (명령 9 결과)", "큐 '/' 로 판정 → ERROR_PASS → 큐 삭제"),
         (3, "'mod SP LF' 만 수집", "'/' 없는 오류 명령으로 판단"), (4, "DUT handshake + o_mode", "정상 동작인데 command_fail")]
for i, (n, h, b_) in enumerate(steps):
    yy = 270 + i * 64
    RR(s, 40, yy, 600, 54, fill=RED_L if n == 4 else WHITE, line=RED if n == 4 else LINE, radius=0.12)
    badge(s, 54, yy + 15, n, fill=RED if n == 4 else TEAL)
    T(s, 92, yy + 4, 540, 46, [[(h, {"b": True})], [(b_, {"s": 11, "c": GRAY})]], size=13, anchor=MSO_ANCHOR.MIDDLE, spacing=1.0)
term(s, 660, 166, 580, 196, [
    [("$ grep -B 3 \"CMD FAIL\" 01_base_test.log | grep -E \"SEQ|SCB\"", {"c": GOLD})],
    "[SEQ] [CMD 9/200]  CMD_GET ERR_TERM_MISS : \"/get<sp>\"",
    "[SEQ] [CMD 10/200] CMD_MOD ERR_NONE      : \"/mod<sp>\\n\"",
    [("[SCB_CMD] ERROR_PASS : rx = \"/\" -> error", {"c": C("FFE082")})],
    [("[SCB_CMD] CMD FAIL : rx = \"mod<sp>\\n\" | exp = error", {"c": C("FF8A80")})],
    [("          | act = handshake 1, error 0, cmd /mod", {"c": C("FF8A80")})]], size=11, title="terminal")
rows = [["CR/LF 누락 다음 명령", "결과"], ["정상 명령 (명령 9 · 89 · 131)", [("FAIL 3", {"c": RED, "b": True})]],
        ["오류 명령 (명령 50)", "우연히 PASS"], ["'/' 누락 (명령 20)", "정상 판정"]]
table(s, 660, 376, [370, 210], rows, row_h=34, size=12, hdr=RED)
RR(s, 660, 520, 580, 140, fill=TEAL_L, line=None, radius=0.05,
   content=[[("해결 방향 (적용 전)", {"b": True, "c": TEAL2, "s": 13})],
            [("· '/' 가 오면 이전 큐 보관 → 다음 error 는 보관 큐로 판정", {})],
            [("· 또는 cg_err 처럼 끝난 명령 단위로 다음 바이트에서 판정", {})],
            [("· 명령 5 개 run 에선 안 보이다 200 개에서 발견", {"c": GRAY})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.1)

# ======================================================================== 21. Troubleshooting ③ 무한 루프
s = slide("07  Troubleshooting ③ – 정안성", "mon_cmd 무한 루프 — wait() 레벨 대기 + 시간 진행 없는 forever",
          [[B("현상", RED), N(" : 시뮬 시간이 첫 handshake (6,217.1 µs) 에서 멈춤 · 같은 시각 로그 "), B("약 147 만 번", RED), N(" · sim.log 413 MB")],
           [B("원인"), N(" : wait(handshake | error) 는 이미 1 이면 바로 통과 → 1 clk 펄스 동안 루프가 시간 없이 반복  ·  "), B("해결"), N(" : negedge clk 마다 1 번 확인")]],
          label="원인", label_fill=RED)
term(s, 40, 168, 590, 210, [
    [("수정 전", {"c": C("FF8A80"), "b": True})],
    "forever begin",
    [("  wait(handshake || error);", {"c": C("FF8A80")}), ("   // 이미 1 이면 통과", {"c": C("9E9E9E")})],
    "  ... port.write(item);",
    [("end", {}), ("                            // 시간 진행 없음", {"c": C("9E9E9E")})]], size=12, title="uart_cmd_monitor::run_phase")
term(s, 650, 168, 590, 210, [
    [("수정 후", {"c": C("8FD19E"), "b": True})],
    "forever begin",
    [("  @(negedge clk);", {"c": C("8FD19E")}), ("              // clk 마다 1 번", {"c": C("9E9E9E")})],
    "  if (handshake || error)",
    "    ... port.write(item);",
    "end"], size=12, title="uart_cmd_monitor::run_phase")
term(s, 40, 392, 590, 150, [
    [("$ tail -c 300 sim.log    (수정 전)", {"c": GOLD})],
    "@ 6217095000: [DECODER-HAND - uart_cmd_monitor]",
    "@ 6217095000: CMD FAIL : rx = \"\" | exp = error | act = handshake 1",
    "@ 6217095000: [DECODER-HAND - uart_cmd_monitor]",
    "  ... 같은 시각 반복"], size=11, title="terminal")
rows = [["항목", "수정 전", "수정 후"], ["시뮬 시간", "6,217.1 µs 에서 멈춤", "1.354 s 끝까지"],
        ["MON_CMD 줄 수", "약 147 만", "183 (= DUT 출력 수)"], ["sim.log", "413 MB", "약 0.6 MB"]]
table(s, 650, 392, [170, 210, 210], rows, row_h=36, size=12,
      cell_style={(i, 1): {"c": RED, "b": True} for i in range(1, 4)} | {(i, 2): {"c": GREEN, "b": True} for i in range(1, 4)})
RR(s, 40, 560, 1200, 90, fill=TEAL_L, line=None, radius=0.08,
   content=[[("교훈  ", {"b": True, "c": TEAL2}), ("forever 안에는 반드시 시간 진행 (@ · #) · 펄스 신호는 wait(sig) 대신 clk 엣지에서 if 로 · 같은 시각 로그가 반복되면 zero-delay loop 의심", {})]],
   size=13, align=PP_ALIGN.LEFT, margin=16)

# ======================================================================== 22. 결론 · 고찰
s = slide("08  결론 · 고찰 – 정안성", "결론 · 고찰", None)
RR(s, 40, 100, 96, 36, fill=RED, line=None, radius=0.25, content="결론", size=14, color=WHITE, bold=True)
T(s, 150, 100, 1090, 36, [[("Echo · 명령 인식 · 오류 거부 모두 동작 — Echo 996 / 996 · baud 허용 오차 FASTER 4.5 % · SLOWER 6.0 %", {"b": True})]],
  size=16, anchor=MSO_ANCHOR.MIDDLE)
rows = [["목표", "결과", "근거"],
        ["① Echo 무손실", [("996 / 996 PASS", {"c": GREEN, "b": True})], "SCB_LOOP · UVM_ERROR 0"],
        ["② 정상 명령", [("142 PASS", {"c": GREEN, "b": True})], "NORMAL run · fail 3 = TB"],
        ["③ 오류 명령", [("44 PASS", {"c": GREEN, "b": True})], "error 1 · 명령 신호 0"],
        ["④ 간격 · 연속", [("interval 66 단계", {"c": GREEN, "b": True})], "cg_interval 100 %"],
        ["⑤ baud 오차", [("F 4.5 % · S 6.0 %", {"c": ORANGE, "b": True})], "first fail 5.0 · 6.5 %"]]
table(s, 40, 156, [180, 200, 220], rows, row_h=40, size=12, bold_first=True)
T(s, 40, 410, 600, 26, "결론 수치", size=16, bold=True, color=TEAL)
T(s, 40, 442, 600, 200, [
    [("· 자극 : ", {"b": True}), ("명령 200 · 1,243 frame (NORMAL 996 · 오차 247)", {})],
    [("· Coverage : ", {"b": True}), ("6 그룹 100 % (interval 66 · 오류 10 · baud 42)", {})],
    [("· 허용 오차 : ", {"b": True}), ("FASTER 4.5 % · SLOWER 6.0 % 까지 fail 0", {})],
    [("· TB 결함 : ", {"b": True}), ("3 건 발견 (mon_rx 동기 · 판정 순서 · 무한 루프)", {})],
    [("· 실행 : ", {"b": True}), ("sim 1.354 s · CPU 951 s", {})]], size=13, spacing=1.25)
RR(s, 670, 156, 570, 240, fill=C("FFF8F2"), line=ORANGE, lw=1.5, radius=0.06,
   content=[[("고찰", {"b": True, "c": ORANGE, "s": 16})],
            [("① 기대값은 입력 쪽 (driver · rx 바이트) 에서만 만들어야 DUT 오류가 정답에 섞이지 않음", {})],
            [("② TB 결함 3 건 모두 '이벤트 순서 · 시점' 문제 — 판정 기준은 맞아도 도착 순서를 따져야 함", {})],
            [("③ 오차 frame 은 DUT 보다 TB 모니터가 먼저 깨짐 → 모니터도 DUT 와 같은 수준의 수신 로직 필요", {})]],
   size=13, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=16, spacing=1.15)
RR(s, 670, 412, 570, 238, fill=C("F2F6FB"), line=C("1F3B63"), lw=1.5, radius=0.06,
   content=[[("개선 방향", {"b": True, "c": C("1F3B63"), "s": 16})],
            [("① scb 명령 판정을 '끝난 명령' 단위로 (classify_cmd 재사용) → 출력 누락 · '/' 누락까지 판정", {})],
            [("② mon_rx 에 0.5 bit 재확인 추가 → 오차 run 에서도 명령 판정 가능", {})],
            [("③ FIFO full · framing error 자극 추가 (현재 범위 밖)", {})]],
   size=13, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=16, spacing=1.15)

prs.save(OUT)
print("saved", OUT, "slides", len(prs.slides))
