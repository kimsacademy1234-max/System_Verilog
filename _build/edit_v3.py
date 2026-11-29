# 사용자가 고친 v2 를 그대로 열어서 피드백 반영 → v3 저장
import copy
exec(open("/home/yns2027/System_Verilog/_build/helpers.py", encoding="utf-8").read())

SRC = "/home/yns2027/System_Verilog/_build/user_v2.pptx"
OUT = "/home/yns2027/System_Verilog/homework/uvm/UART_Loopback_UVM_검증_정안성_v3.pptx"
prs = Presentation(SRC)
PAGE = [0]


def at(sh, x, y, tol=4):
    return abs(sh.left - px(x)) <= px(tol) and abs(sh.top - px(y)) <= px(tol)


def is_header(sh):
    return at(sh, 40, 26) or at(sh, 56, 19) or at(sh, 960, 12) or at(sh, 40, 42) or at(sh, 1180, 688)


def header_shape(s, x, y):
    for sh in s.shapes:
        if at(sh, x, y):
            return sh
    return None


def set_text(sh, text):
    """첫 run 서식 유지하며 텍스트 교체"""
    tf = sh.text_frame
    p0 = tf.paragraphs[0]
    runs = p0.runs
    if runs:
        runs[0].text = text
        for r in runs[1:]:
            r._r.getparent().remove(r._r)
    else:
        p0.text = text
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)


def set_title(s, text):
    sh = header_shape(s, 40, 42)
    if sh is not None:
        set_text(sh, text)
    else:
        T(s, 40, 42, 1200, 46, text, size=24, color=INK, anchor=MSO_ANCHOR.MIDDLE)


def set_crumb(s, text):
    sh = header_shape(s, 56, 19)
    if sh is not None:
        set_text(sh, text)


def clear(s, keep_pictures=True):
    for sh in list(s.shapes):
        if is_header(sh):
            continue
        if keep_pictures and sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
            continue
        sh._element.getparent().remove(sh._element)


def add_header(s, section, title):
    R(s, 40, 26, 9, 9, fill=TEAL, line=None, shape=MSO_SHAPE.OVAL)
    T(s, 56, 19, 600, 22, section, size=11, bold=True, color=INK)
    T(s, 960, 12, 280, 18, TAG, size=9, color=LGRAY, align=PP_ALIGN.RIGHT)
    T(s, 40, 42, 1200, 46, title, size=24, color=INK, anchor=MSO_ANCHOR.MIDDLE)
    T(s, 1180, 688, 60, 18, "00", size=9, color=LGRAY, align=PP_ALIGN.RIGHT)


def core(s, content, label="핵심", fill=TEAL):
    RR(s, 40, 104, 78, 34, fill=fill, line=None, radius=0.3, content=label, size=13, color=WHITE, bold=True)
    RR(s, 128, 92, 1112, 58, fill=TEAL_L, line=None, radius=0.25, content=content, size=13,
       align=PP_ALIGN.LEFT, margin=14, spacing=1.05)


def new_slide_at(index0):
    """빈 슬라이드를 만들어 index0 (0 부터) 위치로 이동"""
    s = prs.slides.add_slide(prs.slide_layouts[6])
    lst = prs.slides._sldIdLst
    el = lst[-1]
    lst.remove(el)
    lst.insert(index0, el)
    return s


def slide_list():
    return list(prs.slides)


def find(pred):
    for i, s in enumerate(prs.slides):
        txt = " ".join(sh.text_frame.text for sh in s.shapes if sh.has_text_frame)
        if pred(txt):
            return i, s
    raise ValueError("slide not found")


def has(t, *keys):
    return all(k in t for k in keys)


def port(s, x, y, kind, color):
    """kind : ap (analysis port ◆), imp (○), sip (■ seq_item_port), exp (● export)"""
    d = 14
    if kind == "ap":
        R(s, x - d / 2, y - d / 2, d, d, fill=color, line=None, shape=MSO_SHAPE.DIAMOND)
    elif kind == "imp":
        R(s, x - d / 2, y - d / 2, d, d, fill=WHITE, line=color, lw=2, shape=MSO_SHAPE.OVAL)
    elif kind == "sip":
        R(s, x - d / 2, y - d / 2, d, d, fill=color, line=None, shape=MSO_SHAPE.RECTANGLE)
    else:
        R(s, x - d / 2, y - d / 2, d, d, fill=color, line=None, shape=MSO_SHAPE.OVAL)


# ============================================================ 0. 사용자 메모 / 제목 정리
NOTE_KEYS = ["부차적인 설명", "신호 다 표현", "입력자극이랑", "이것도 지금 port", "화살표로 포트", "기댓값 산출 방식이 없어",
             "뒤페이지에"]

# ============================================================ 1. Block diagram (신호 전부 표시)
i, s = find(lambda t: has(t, "DUT SPEC · Block diagram"))
clear(s, keep_pictures=False)
set_title(s, "Block diagram")
core(s, [[B("받은 바이트 1 개"), N(" 가 같은 clk 에 "), B("디코더 (명령 해석)"), N(" 와 "), B("FIFO_TX (Echo)", PURPLE), N(" 로 동시에")],
         [N("출력 : "), B("o_handshake · o_error"), N(" + 명령 6 종 ("), B("o_get · o_set · o_btn · o_mode · o_auto · o_off_set"), N(") 1 clk 펄스")]],
     label="요약")
# 입력 포트
for pn, yy, col in [("i_clk", 176, C("595959")), ("i_rst", 206, C("595959")), ("i_rx", 330, ORANGE)]:
    RR(s, 40, yy, 64, 24, fill=col, line=None, radius=0.2, content=pn, size=10, color=WHITE, bold=True, name="Arial")
T(s, 40, 236, 120, 30, ["→ 모든 블록", "clk · rst"], size=8, color=GRAY, name="Arial", spacing=0.9)
# b_tick_gen
RR(s, 150, 168, 150, 56, fill=WHITE, line=INK, lw=1.25, radius=0.1,
   content=[[("b_tick_gen", {"b": True, "f": "Arial"})], [("TICK_FRQ 9600×16", {"s": 9, "c": GRAY})]], size=12)
L(s, 104, 188, 150, 188, color=INK)
L(s, 225, 224, 225, 312, color=GRAY, dash=True)
T(s, 230, 262, 60, 16, "b_tick", size=9, color=GRAY, name="Arial")
L(s, 300, 196, 1010, 196, color=GRAY, dash=True, arrow=False)
L(s, 1010, 196, 1010, 452, color=GRAY, dash=True)
T(s, 840, 180, 160, 16, "b_tick → uart_tx", size=9, color=GRAY, name="Arial")
# uart_rx
RR(s, 150, 312, 150, 70, fill=WHITE, line=ORANGE, lw=1.75, radius=0.1,
   content=[[("uart_rx", {"b": True, "f": "Arial"})]], size=13)
L(s, 104, 342, 150, 342, color=ORANGE, lw=2)
T(s, 114, 324, 40, 14, "rx", size=8, color=ORANGE, name="Arial")
# FIFO_RX
RR(s, 380, 312, 140, 70, fill=WHITE, line=ORANGE, lw=1.75, radius=0.1,
   content=[[("FIFO_RX", {"b": True, "f": "Arial"})], [("depth 4", {"s": 9, "c": GRAY})]], size=13)
L(s, 300, 330, 380, 330, color=ORANGE, lw=1.75)
L(s, 300, 364, 380, 364, color=ORANGE, lw=1.75)
T(s, 303, 314, 76, 16, "rx_done(push)", size=8, color=ORANGE, name="Arial")
T(s, 304, 366, 80, 16, "rx_data[7:0]", size=8, color=ORANGE, name="Arial")
# pop_data bus
L(s, 520, 330, 600, 330, color=INK, lw=2.25, arrow=False)
T(s, 522, 296, 110, 16, "w_rx_pop_data[7:0]", size=8, color=INK, name="Arial")
L(s, 600, 262, 600, 470, color=INK, lw=2.25, arrow=False)
L(s, 600, 262, 680, 262, color=TEAL2, lw=2)
T(s, 606, 246, 70, 14, "i_ascii", size=8, color=TEAL2, name="Arial")
L(s, 600, 470, 680, 470, color=PURPLE, lw=2)
T(s, 606, 454, 80, 14, "push_data", size=8, color=PURPLE, name="Arial")
# empty / full → w_rx_valid
L(s, 450, 382, 450, 420, color=ORANGE, lw=1.25, arrow=False)
T(s, 372, 390, 74, 14, "w_rx_empty", size=8, color=ORANGE, name="Arial", align=PP_ALIGN.RIGHT)
RR(s, 400, 420, 150, 46, fill=ORANGE_L, line=ORANGE, lw=1.25, radius=0.2,
   content=[[("w_rx_valid", {"b": True, "c": ORANGE, "f": "Arial"})], [("~rx_empty & ~tx_full", {"s": 8, "f": "Arial"})]], size=10, margin=2)
L(s, 550, 443, 690, 300, color=ORANGE, lw=1.25)
T(s, 640, 296, 60, 14, "i_enable", size=8, color=ORANGE, name="Arial")
L(s, 740, 505, 740, 520, color=PURPLE, lw=1.0, arrow=False)
L(s, 740, 520, 475, 520, color=PURPLE, lw=1.0, arrow=False)
L(s, 475, 520, 475, 466, color=PURPLE, lw=1.0)
T(s, 480, 522, 120, 14, "w_tx_full", size=8, color=PURPLE, name="Arial")
# decoder
RR(s, 680, 232, 220, 112, fill=WHITE, line=TEAL2, lw=1.75, radius=0.06,
   content=[[("UART_ASCII_DECODER", {"b": True, "f": "Arial"})], [("16 state FSM", {"s": 9, "c": GRAY})]], size=12)
L(s, 700, 344, 700, 396, color=TEAL2, lw=1.0, arrow=False, dash=True)
L(s, 700, 396, 505, 396, color=TEAL2, lw=1.0, dash=True, arrow=False)
L(s, 505, 396, 505, 382, color=TEAL2, lw=1.0, dash=True)
T(s, 608, 398, 230, 14, "o_pop → FIFO_RX pop · FIFO_TX push", size=8, color=TEAL2, name="Arial")
outs = [("o_handshake", TEAL2), ("o_error", RED), ("o_get", TEAL2), ("o_set", TEAL2), ("o_btn", TEAL2), ("o_mode", TEAL2),
        ("o_auto", TEAL2), ("o_off_set", TEAL2)]
for k, (o, col) in enumerate(outs):
    yy = 226 + k * 16
    L(s, 900, 240 + k * 12, 1060, yy + 8, color=col, lw=1.25)
    RR(s, 1062, yy, 110, 15, fill=col, line=None, radius=0.3, content=o, size=8, color=WHITE, bold=True, name="Arial", margin=0)
T(s, 1176, 226, 70, 128, ["1 clk", "펄스"], size=9, color=GRAY, spacing=1.0)
# FIFO_TX / uart_tx
RR(s, 680, 435, 120, 70, fill=WHITE, line=PURPLE, lw=1.75, radius=0.1,
   content=[[("FIFO_TX", {"b": True, "f": "Arial"})], [("depth 4", {"s": 9, "c": GRAY})]], size=13)
RR(s, 900, 452, 130, 70, fill=WHITE, line=PURPLE, lw=1.75, radius=0.1,
   content=[[("uart_tx", {"b": True, "f": "Arial"})]], size=13)
L(s, 800, 470, 900, 470, color=PURPLE, lw=1.75)
T(s, 806, 454, 110, 14, "w_tx_pop_data", size=8, color=PURPLE, name="Arial")
RR(s, 800, 540, 150, 46, fill=PURPLE_L, line=PURPLE, lw=1.25, radius=0.2,
   content=[[("w_tx_start", {"b": True, "c": PURPLE, "f": "Arial"})], [("~tx_empty & ~tx_busy", {"s": 8, "f": "Arial"})]], size=10, margin=2)
L(s, 760, 505, 800, 555, color=PURPLE, lw=1.0)
T(s, 712, 540, 80, 14, "w_tx_empty", size=8, color=PURPLE, name="Arial")
L(s, 950, 556, 965, 522, color=PURPLE, lw=1.25)
T(s, 958, 542, 60, 14, "tx_start", size=8, color=PURPLE, name="Arial")
L(s, 875, 586, 875, 600, color=PURPLE, lw=1.0, arrow=False)
L(s, 875, 600, 740, 600, color=PURPLE, lw=1.0, arrow=False)
L(s, 740, 600, 740, 505, color=PURPLE, lw=1.0)
T(s, 750, 602, 120, 14, "pop", size=8, color=PURPLE, name="Arial")
L(s, 1000, 522, 1000, 580, color=PURPLE, lw=1.0, arrow=False)
L(s, 1000, 580, 950, 580, color=PURPLE, lw=1.0)
T(s, 1004, 562, 70, 14, "tx_busy", size=8, color=PURPLE, name="Arial")
L(s, 1030, 487, 1110, 487, color=PURPLE, lw=2)
RR(s, 1112, 476, 64, 24, fill=PURPLE, line=None, radius=0.2, content="o_tx", size=10, color=WHITE, bold=True, name="Arial")
# 경로 범례
legend = [("수신", ORANGE), ("명령 해석", TEAL2), ("Echo 송신", PURPLE), ("제어 신호 (AND)", ORANGE)]
x = 40
for nm, col in legend:
    L(s, x, 652, x + 30, 652, color=col, lw=2.5, arrow=False)
    T(s, x + 36, 643, 140, 18, nm, size=10, color=INK)
    x += 170

# ============================================================ 2. Verification Plan 표 (메모 슬라이드 교체)
i, s = find(lambda t: "입력자극이랑" in t)
clear(s, keep_pictures=False)
add_header(s, "04  Verification Plan – 정안성", "Verification Plan")
core(s, [[N("무엇을 · 어떤 자극으로 · 무엇과 비교해서 · 어떤 coverage 로 닫는지 "), B("한 장으로")],
         [N("기대값은 모두 "), B("입력 쪽 (driver · rx 바이트)"), N(" 에서 만들고 DUT 출력과 비교")]])
rows = [["#", "검증 항목", "자극", "기대값 · 판정", "coverage", "결과"],
        ["1", "Echo 무손실 · 무변형", "모든 frame (1,243)", "driver 가 보낸 값 = tx 값 (순서대로)", "cg_byte", [("996 / 996", {"c": GREEN, "b": True})]],
        ["2", "정상 명령 6 종", "명령 70 % · CR / LF / CRLF", "handshake + 해당 명령 신호만 1", "cg_out · cg_cmd", [("142 PASS *", {"c": GREEN, "b": True})]],
        ["3", "오류 명령 9 종", "명령 30 % · 글자 누락 / 추가 / 교체 · 대문자 · 공백 0 · 2 · CR/LF 누락 · '/' 누락 · 무작위",
         "error 1 · handshake 0 ('/' 누락은 출력 없음)", "cg_err", [("44 PASS *", {"c": GREEN, "b": True})]],
        ["4", "frame 간격 · 연속", "interval 0 ~ 65 (× 100 ns) · burst 0", "Echo 일치 + 측정 간격 = 설정 간격", "cg_interval 66", [("100 %", {"c": GREEN, "b": True})]],
        ["5", "baud 오차", "FASTER / SLOWER 0 ~ 10 % (0.5 % 단위)", "오차 단계별 Echo pass / fail 표", "cg_baud 42",
         [("F 4.5 % · S 6.0 %", {"c": ORANGE, "b": True})]],
        ["6", "경계 동작", "CR + LF · CR/LF 없이 다음 '/' · '/' 이전 글자", "2 · 3 과 같은 판정", "cg_err", [("포함", {"c": GREEN, "b": True})]]]
table(s, 40, 168, [36, 170, 330, 300, 150, 214], rows, row_h=66, size=12, bold_first=False,
      cell_style={(r, 1): {"b": True} for r in range(1, 7)}, hsize=13,
      aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT])
T(s, 40, 640, 1200, 20, "* 명령 판정 결과는 NORMAL 전용 run (명령 200) · 나머지는 sim.log (base_uart_test, 오차 frame 혼합)", size=10, color=GRAY)

# ============================================================ 3. UVM 구조 (포트 화살표)
i, s = find(lambda t: "이것도 지금 port" in t)
for sh in list(s.shapes):
    if sh.has_text_frame and ("이것도 지금 port" in sh.text_frame.text or "화살표로 포트" in sh.text_frame.text):
        sh._element.getparent().remove(sh._element)
clear(s, keep_pictures=True)
set_title(s, "UVM 구조")
set_crumb(s, "05  UVM Structure – 정안성")
core(s, [[B("◆ analysis port"), N(" → "), B("○ imp", ORANGE), N(" 1 : N 연결 · driver · mon_rx · mon_tx · mon_cmd 가 scb 와 cov 에 같은 값 전달")],
         [B("■ seq_item_port", PURPLE), N(" ↔ "), B("● seq_item_export", PURPLE), N(" 로 sequencer → driver · vif 는 config_db 로 4 곳에 전달")]])
RR(s, 40, 160, 690, 520, fill=None, line=LINE, lw=1.0, dash=True, radius=0.02)
T(s, 50, 163, 400, 16, "uvm_test_top : base_uart_test", size=9, color=GRAY, name="Arial")
RR(s, 52, 182, 666, 486, fill=None, line=C("A6A6A6"), lw=1.0, radius=0.02)
T(s, 62, 185, 300, 16, "env : uart_env", size=9, color=GRAY, name="Arial")
# agt_rx
RR(s, 66, 206, 270, 274, fill=C("EEF6F5"), line=TEAL2, lw=1.25, radius=0.04)
T(s, 76, 210, 200, 16, "agt_rx : uart_agent_rx", size=10, bold=True, color=TEAL2, name="Arial")
RR(s, 82, 232, 220, 50, fill=WHITE, line=TEAL2, lw=1.0, radius=0.12, content=[[("sqr", {"b": True}), ("  uvm_sequencer", {"s": 9})]], size=11, name="Arial")
RR(s, 82, 322, 220, 58, fill=WHITE, line=TEAL2, lw=1.0, radius=0.12, content=[[("drv", {"b": True}), ("  uart_driver", {"s": 9})]], size=11, name="Arial")
RR(s, 82, 408, 220, 50, fill=WHITE, line=TEAL2, lw=1.0, radius=0.12, content=[[("mon_rx", {"b": True}), ("  uart_rx_monitor", {"s": 9})]], size=11, name="Arial")
port(s, 192, 282, "exp", PURPLE)
port(s, 192, 322, "sip", PURPLE)
L(s, 192, 290, 192, 314, color=PURPLE, lw=1.5, head=True)
T(s, 200, 292, 130, 22, ["seq_item_export", "seq_item_port"], size=7, color=PURPLE, name="Arial", spacing=0.85)
# agt_tx / agt_cmd
RR(s, 66, 494, 270, 78, fill=C("F6F0FA"), line=PURPLE, lw=1.25, radius=0.08)
T(s, 76, 497, 230, 16, "agt_tx : uart_agent_tx", size=10, bold=True, color=PURPLE, name="Arial")
RR(s, 82, 516, 220, 44, fill=WHITE, line=PURPLE, lw=1.0, radius=0.15, content=[[("mon_tx", {"b": True}), ("  uart_tx_monitor", {"s": 9})]], size=11, name="Arial")
RR(s, 66, 582, 270, 78, fill=C("FDF3EC"), line=ORANGE, lw=1.25, radius=0.08)
T(s, 76, 585, 230, 16, "agt_cmd : uart_agent_cmd", size=10, bold=True, color=ORANGE, name="Arial")
RR(s, 82, 604, 220, 44, fill=WHITE, line=ORANGE, lw=1.0, radius=0.15, content=[[("mon_cmd", {"b": True}), ("  uart_cmd_monitor", {"s": 9})]], size=11, name="Arial")
# scb / cov with imps
for bx_, by_, nm in [(470, 206, "scb : uart_scb"), (470, 446, "cov : uart_cov")]:
    RR(s, bx_, by_, 230, 214, fill=WHITE, line=INK, lw=1.75, radius=0.04)
    T(s, bx_ + 12, by_ + 6, 210, 18, nm, size=11, bold=True, name="Arial")
imps = [("imp_drv", 0, PURPLE), ("imp_rx", 1, TEAL2), ("imp_tx", 2, C("8E44AD")), ("imp_cmd", 3, ORANGE)]
srcs = {"imp_drv": (302, 351), "imp_rx": (302, 433), "imp_tx": (302, 538), "imp_cmd": (302, 626)}
for by_ in (206, 446):
    for nm, k, col in imps:
        yy = by_ + 46 + k * 42
        port(s, 470, yy, "imp", col)
        T(s, 482, yy - 9, 120, 18, nm, size=10, color=col, bold=True, name="Arial")
        sx, sy = srcs[nm]
        L(s, sx + 8, sy, 462, yy, color=col, lw=1.5)
for nm, (sx, sy) in srcs.items():
    port(s, sx, sy, "ap", dict((a, c) for a, _, c in imps)[nm])
T(s, 300, 340, 70, 14, "drv_port", size=8, color=PURPLE, name="Arial")
T(s, 312, 420, 40, 14, "port", size=8, color=TEAL2, name="Arial")
T(s, 312, 524, 40, 14, "port", size=8, color=C("8E44AD"), name="Arial")
T(s, 312, 612, 40, 14, "port", size=8, color=ORANGE, name="Arial")
# legend
lx = 470
for k, (kind, nm) in enumerate([("ap", "analysis_port"), ("imp", "analysis_imp"), ("sip", "seq_item_port"), ("exp", "seq_item_export")]):
    xx = 66 + k * 160
    port(s, xx + 7, 672, kind, INK)
    T(s, xx + 18, 664, 140, 16, nm, size=9, color=INK, name="Arial")

# ============================================================ 4. 기대값 산출 (메모 슬라이드 → 2 장)
i, s = find(lambda t: "기댓값 산출 방식이 없어" in t)
clear(s, keep_pictures=False)
add_header(s, "05  UVM Structure · 기대값 산출 – 정안성", "기대값 산출 ① Echo · 명령")
core(s, [[B("Echo"), N(" : 기대값 = "), B("driver 가 보낸 값", PURPLE), N(" (drv_port 로 scb 에 미리 전달) → tx 가 나오면 순서대로 꺼내 비교")],
         [B("명령"), N(" : 기대값 = "), B("rx 바이트 열 → 정답표", ORANGE), N(" → DUT 출력 (handshake · error · 명령 6) 과 비교")]])


def lane(s, y, title_, col, boxes, out_):
    T(s, 40, y, 300, 22, title_, size=14, bold=True, color=col)
    x = 40
    for k, (h, d, hl) in enumerate(boxes):
        w = 168
        RR(s, x, y + 30, w, 84, fill=col if hl else WHITE, line=col, lw=1.5, radius=0.1,
           content=[[(h, {"b": True, "c": WHITE if hl else col, "f": "Arial"})]] + [[(ln, {"s": 10, "c": WHITE if hl else INK})] for ln in d.split("\n")],
           size=12, spacing=1.0)
        if k < len(boxes) - 1:
            L(s, x + w, y + 72, x + w + 18, y + 72, color=col, lw=1.5)
        x += w + 18
    RR(s, x, y + 30, 1240 - x, 84, fill=BG, line=None, radius=0.1, content=out_, size=11, align=PP_ALIGN.LEFT, margin=10, spacing=1.0)


lane(s, 166, "Echo (loopback)", PURPLE,
     [("seq_item", "rx_data · kind · baud_x10", False), ("driver", "frame 시작 전\ndrv_port.write", False),
      ("scb.drv_q", "push {data, kind, 오차}\n= 기대값", True), ("mon_tx", "o_tx 9.5 bit 샘플\n→ tx_data", False),
      ("write_tx", "drv_q pop ↔ tx_data", False)],
     [[("NORMAL", {"b": True}), (" → SCB_LOOP pass / fail", {})], [("오차 frame", {"b": True}), (" → SCB_TOL 표", {})],
      [("남은 drv_q", {"b": True}), (" → check_phase", {})]])
lane(s, 330, "명령", ORANGE,
     [("mon_rx", "i_rx 샘플\n→ rx_data", False), ("write_rx", "'/' 오면 큐 새로 시작\n이후 byte push", False),
      ("정답표 비교", "큐 = '/' + 명령 + ' ' + CR/LF\n→ valid · exp_cmd", True), ("mon_cmd", "negedge 마다\nhs · err · 명령 6", False),
      ("write_cmd", "기대 vs 출력\n판정 후 큐 비움", False)],
     [[("valid + 같은 명령", {"b": True}), (" → pass", {})], [("invalid + error", {"b": True}), (" → error_pass", {})],
      [("그 외", {"b": True, "c": RED}), (" → fail", {"c": RED})]])
RR(s, 40, 500, 1200, 150, fill=TEAL_L, line=None, radius=0.05,
   content=[[("왜 입력 쪽인가", {"b": True, "c": TEAL2, "s": 13})],
            [("· Echo 를 mon_rx 값과 비교하면 오차 frame 에서 mon_rx 가 틀리게 읽은 값이 기대값이 됨 → driver 값 사용", {})],
            [("· 명령 정답을 DUT 출력 (어떤 명령 신호가 떴나) 으로 찾으면 DUT 가 틀려도 정답이 같이 틀림 → rx 바이트로만 계산", {})],
            [("· drv_port 를 frame 시작 전에 write → DUT 출력보다 먼저 scb 에 기대값이 들어가 있음", {})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=16, spacing=1.15)
idx2 = i + 1
s = new_slide_at(idx2)
add_header(s, "05  UVM Structure · 기대값 산출 – 정안성", "기대값 산출 ② interval · baud 오차")
core(s, [[B("interval"), N(" : 설정값 = item.interval · 측정값 = "), B("start 간격 − 10 bit"), N(" (100 ns 단위) → 두 값 비교 (log · cg_interval)")],
         [B("baud 오차", RED), N(" : 모니터는 오차를 모름 → driver 가 "), B("kind · baud_x10 을 drv_port 로", PURPLE), N(" 전달 → scb 가 오차 단계별로 집계")]])
lane(s, 166, "interval", TEAL2,
     [("seq_item", "interval 0 ~ 65\n(1 = 10 clk = 100 ns)", False), ("driver", "interval × 10 clk\ni_rx = 1 유지", False),
      ("mon_rx", "start 하강 시각\nt_now · t_prev", False), ("계산", "(t_now − t_prev − 10 bit\n+ 50) / 100 ns", True),
      ("check_interval", "첫 frame = −1", False)],
     [[("DRV iv = MON_RX iv", {"b": True}), (" (log 비교)", {})], [("cg_interval", {"b": True}), (" 66 bin", {})],
      [("예 'm' : 1.61 µs → 16", {"s": 10, "c": GRAY})]])
lane(s, 330, "baud 오차 (fast / slow)", RED,
     [("seq_item", "kind FASTER / SLOWER\nbaud_x10 0 ~ 100", False), ("driver", "bit 폭 = BAUD_TIME\n× (1 ∓ baud_x10 / 1000)", False),
      ("drv_port", "kind · baud_x10 포함\n→ scb · cov", True), ("write_tx", "drv_q pop 의 kind 로\n분기", False),
      ("tol 표", "tol_pass / fail\n[방향][baud_x10 / 5]", False)],
     [[("NORMAL", {"b": True}), (" → SCB_LOOP", {})], [("오차 frame", {"b": True}), (" → SCB_TOL (측정)", {})],
      [("cov", {"b": True}), (" : cg_baud", {})]])
RR(s, 40, 500, 1200, 150, fill=BG, line=None, radius=0.05,
   content=[[("오차 frame 이 섞일 때 정한 것", {"b": True, "c": RED, "s": 13})],
            [("· 오차 frame 뒤 2 bit idle → frame 마다 재동기 (어긋남이 다음 frame 으로 누적 안 됨 → % 별 측정 가능)", {})],
            [("· 오차 frame 결과는 테스트 PASS / FAIL 에 넣지 않음 (허용 범위를 재는 측정이므로)", {})],
            [("· 오차 frame 이 하나라도 있으면 명령 판정은 건너뜀 (mon_rx 바이트를 믿을 수 없음 → 트러블슈팅)", {})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=16, spacing=1.15)

# ============================================================ 5. baud 허용 오차 : 메모 → 설명 박스 축소 + 상세 장 추가
i, s = find(lambda t: has(t, "Simulation Result · baud 허용 오차"))
for sh in list(s.shapes):
    if sh.has_text_frame and ("뒤페이지에" in sh.text_frame.text or "경계가 5.0 %" in sh.text_frame.text or "FASTER : bit 7 끝" in sh.text_frame.text):
        sh._element.getparent().remove(sh._element)
for sh in list(s.shapes):   # 사용자가 그린 화살표 (색 지정 없는 연결선)
    if sh.shape_type == MSO_SHAPE_TYPE.LINE or sh._element.tag.endswith("cxnSp"):
        ln = sh._element.find(".//" + qn("a:ln"))
        if ln is None or ln.find(qn("a:solidFill")) is None:
            sh._element.getparent().remove(sh._element)
for sh in list(s.shapes):   # 빈 설명 박스 (660,480) 제거
    if at(sh, 660, 480):
        sh._element.getparent().remove(sh._element)
RR(s, 660, 480, 580, 170, fill=WHITE, line=LINE, radius=0.06,
   content=[[("경계", {"b": True, "c": INK, "s": 14})],
            [("FASTER", {"b": True, "c": RED}), ("  계산 4.9 % 초과 → 측정 첫 fail 5.0 %", {})],
            [("SLOWER", {"b": True, "c": PURPLE}), ("  계산 6.25 % 초과 → 측정 첫 fail 6.5 %", {})],
            [("→ 다음 장 : 왜 이 값인지", {"c": GRAY})]],
   size=13, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=16, spacing=1.25)
s = new_slide_at(i + 1)
add_header(s, "06  Simulation Result · baud 허용 오차 – 정안성", "baud 허용 오차 경계")
core(s, [[N("DUT 는 bit 7 을 "), B("8.5 bit + δ"), N(" 에서 읽음 (δ = start 검출 지연 0 ~ 1/16 bit) → 송신 bit 경계가 이 점을 넘으면 오수신")],
         [B("FASTER", RED), N(" : bit 7 이 일찍 끝나 stop 을 읽음  ·  "), B("SLOWER", PURPLE), N(" : bit 7 이 늦게 시작해 bit 6 을 읽음")]])


def bitrow(s, y, label, scale, col, x0=170, U=120, start=6, n=4, names=None):
    T(s, 40, y + 6, 125, 20, label, size=11, bold=True, color=col)
    for k in range(start, start + n):
        a0, a1 = k * scale, (k + 1) * scale
        nm = names[k - start] if names else f"{k}"
        R(s, x0 + (a0 - 6.5) * U, y, (a1 - a0) * U, 32, fill=C("F2F2F2") if "stop" in nm else WHITE, line=col, lw=1.0,
          content=nm, size=10, name="Arial", margin=0)


names = ["bit 5", "bit 6", "bit 7", "stop"]
U0, X0 = 120, 170
for blk, (ttl, p, col, y0) in enumerate([("FASTER 5.0 %", 0.95, RED, 176), ("SLOWER 6.5 %", 1.065, PURPLE, 400)]):
    T(s, 40, y0, 400, 22, ttl, size=14, bold=True, color=col)
    bitrow(s, y0 + 30, "DUT 기준", 1.0, INK, names=names)
    bitrow(s, y0 + 70, "송신", p, col, names=names)
    samp = X0 + (8.5 - 6.5) * U0          # bit 7 = index 8 → 중앙 8.5
    R(s, samp, y0 + 26, 0.0625 * U0 + 1, 112, fill=C("FFE9A8"), line=None)
    L(s, samp, y0 + 22, samp, y0 + 140, color=INK, lw=2, arrow=False)
    T(s, samp + 10, y0 + 2, 200, 18, "▼ bit 7 샘플 8.5 + δ", size=10, bold=True, color=INK)
    if p < 1:
        e7 = X0 + (9 * p - 6.5) * U0
        L(s, e7, y0 + 66, e7, y0 + 140, color=col, lw=1.5, arrow=False, dash=True)
        T(s, e7 + 8, y0 + 142, 220, 18, "송신 bit 7 끝 = 9 × 0.95 = 8.55 bit", size=10, color=col)
    else:
        s7 = X0 + (8 * p - 6.5) * U0
        L(s, s7, y0 + 66, s7, y0 + 140, color=col, lw=1.5, arrow=False, dash=True)
        T(s, s7 + 8, y0 + 142, 240, 18, "송신 bit 7 시작 = 8 × 1.065 = 8.52 bit", size=10, color=col)
rows = [["방향", "실패 조건", "계산 경계", "측정 (sim.log)", "일치"],
        ["FASTER", "bit 7 끝 9 (1 − p) < 8.5 + δ", "p > 4.86 % (δ = 1/16)", [("4.5 % 까지 0 fail · 5.0 % 1 / 6 fail", {})], [("✓", {"c": GREEN, "b": True})]],
        ["SLOWER", "bit 7 시작 8 (1 + p) > 8.5 + δ", "p > 6.25 % (δ = 0) ~ 7.0 %", [("6.0 % 까지 0 fail · 6.5 % 3 / 15 fail", {})], [("✓", {"c": GREEN, "b": True})]]]
table(s, 700, 176, [90, 260, 190], [[r[0], r[1], r[2]] for r in rows], row_h=56, size=11, bold_first=True)
table(s, 700, 354, [300, 240], [["측정 (sim.log)", "계산과 일치"],
                                 ["FASTER : 4.5 % 까지 0 · 5.0 % 1 / 6 fail", [("✓  4.86 % 사이", {"c": GREEN, "b": True})]],
                                 ["SLOWER : 6.0 % 까지 0 · 6.5 % 3 / 15 fail", [("✓  6.25 ~ 7.0 % 사이", {"c": GREEN, "b": True})]]],
      row_h=46, size=11)
RR(s, 700, 506, 540, 144, fill=TEAL_L, line=None, radius=0.06,
   content=[[("해석", {"b": True, "c": TEAL2, "s": 13})],
            [("· 샘플이 bit 중앙보다 δ 만큼 늦음 → 빠른 쪽 (FASTER) 여유가 더 작음", {})],
            [("· 같은 % 에서 pass / fail 이 섞이는 건 δ (0 ~ 1 tick) 가 frame 마다 달라서", {})],
            [("· DUT 허용 오차 : FASTER 4.5 % · SLOWER 6.0 % 까지", {"b": True})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.15)

# ============================================================ 6. 남은 사용자 메모 제거 (반영 완료)
for s in prs.slides:
    for sh in list(s.shapes):
        if sh.has_text_frame and any(k in sh.text_frame.text for k in NOTE_KEYS) and not is_header(sh):
            sh._element.getparent().remove(sh._element)

# ============================================================ 7. 제목 짧게 · breadcrumb 정리
SHORT = {"uart_driver —": "uart_driver", "monitor 3 개 —": "monitor", "uart_scb —": "uart_scb", "uart_cov —": "uart_cov",
         "실행 조건 —": "실행 조건", "log 를 ID 로 나눠 봄 —": "log ID 별 개수", "명령 하나 추적 —": "명령 하나 추적",
         "interval —": "interval", "DUT 출력 —": "DUT 출력", "Coverage —": "Coverage", "baud 허용 오차 —": "baud 허용 오차",
         "mon_rx 동기 이탈 —": "Troubleshooting — mon_rx 동기 이탈"}
for s in prs.slides:
    t = header_shape(s, 40, 42)
    if t is None or not t.has_text_frame:
        continue
    for k, v in SHORT.items():
        if t.text_frame.text.startswith(k):
            set_text(t, v)
for s in prs.slides:
    c_ = header_shape(s, 56, 19)
    t = header_shape(s, 40, 42)
    if c_ is not None and t is not None and t.text_frame.text == "base_uart_seq" and "입력 자극" in c_.text_frame.text:
        set_text(c_, "05  UVM Structure · sequence – 정안성")

# ============================================================ 8. 목차 갱신
_, s = find(lambda t: "Contents" in t)
REPL = {"Operation spec · Block diagram · 수신 · 명령 하나의 길 · 디코더 · 경계 동작": "Operation spec · Block diagram",
        "입력 자극 · Coverage": "검증 항목 · 자극 · 기대값 · coverage 한 장",
        "구조 · 연결 · seq_item · sequence · driver · monitor · scb · coverage": "구조 · 기대값 산출 · seq_item · sequence · driver · monitor · scb · cov",
        "실행 조건 · log ID · 명령 추적 · interval · DUT 출력 · coverage · 허용 오차": "실행 조건 · log ID · 명령 추적 · interval · DUT 출력 · coverage · 허용 오차",
        "monitor 동기 · 판정 순서 · 무한 루프": "mon_rx 동기 이탈"}
for sh in s.shapes:
    if sh.has_text_frame and sh.text_frame.text in REPL:
        set_text(sh, REPL[sh.text_frame.text])

# ============================================================ 9. 쪽 번호
for n, s in enumerate(prs.slides, 1):
    sh = header_shape(s, 1180, 688)
    if sh is not None:
        set_text(sh, f"{n:02d}")

prs.save(OUT)
print("saved", OUT, len(prs.slides))
