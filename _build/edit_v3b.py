# 현재 v3 (사용자 수정본) 에 2 차 피드백 반영 → v3 덮어쓰기
exec(open("/home/yns2027/System_Verilog/_build/v3_base.py", encoding="utf-8").read())


def crumb_of(s):
    sh = header_shape(s, 56, 19)
    return sh.text_frame.text if sh is not None else ""


def by_crumb(key, title=None):
    for i, s in enumerate(prs.slides):
        if key in crumb_of(s):
            t = header_shape(s, 40, 42)
            if title is None or (t is not None and title in t.text_frame.text):
                return i, s
    raise ValueError(key)


def drop_slide(s):
    lst = prs.slides._sldIdLst
    for el in list(lst):
        if prs.slides.part.related_part(el.get(qn("r:id"))) is s.part:
            lst.remove(el)
            return


def kill_text(s, *keys):
    for sh in list(s.shapes):
        if sh.has_text_frame and any(k in sh.text_frame.text for k in keys):
            sh._element.getparent().remove(sh._element)


def kill_user_arrows(s):
    for sh in list(s.shapes):
        if sh._element.tag.endswith("cxnSp"):
            ln = sh._element.find(".//" + qn("a:ln"))
            if ln is None or ln.find(qn("a:solidFill")) is None:
                sh._element.getparent().remove(sh._element)


def frame_bits(s, x, y, w_bit, h, col, label=None, fills=None, size=9):
    bits = ["S", "0", "1", "2", "3", "4", "5", "6", "7", "P"]
    for k, b_ in enumerate(bits):
        f = fills[k] if fills else (C("F2F2F2") if b_ in ("S", "P") else WHITE)
        R(s, x + k * w_bit, y, w_bit, h, fill=f, line=col, lw=0.75, content=b_, size=size, name="Arial", margin=0)
    if label:
        T(s, x - 134, y + 2, 130, h, label, size=10, bold=True, color=col, align=PP_ALIGN.RIGHT, name="Arial")


# ======================================================== 1. Verification Purpose : 표 → 번호 목록
i, s = by_crumb("03  Verification Purpose")
kill_text(s, "이거는 장표 말고")
for sh in list(s.shapes):
    if sh.has_table:
        sh._element.getparent().remove(sh._element)
items = [("Echo 무손실 · 무변형", "보낸 byte 와 Echo byte 가 순서 · 값 모두 같은지", "uart_rx · FIFO · uart_tx", TEAL2),
         ("정상 명령 → handshake + 명령 신호", "명령 6 종마다 handshake 와 해당 신호 하나만 같은 clk 에 1", "UART_ASCII_DECODER", TEAL2),
         ("오류 명령 → error", "형식이 틀리면 error 만 1, handshake · 명령 신호는 0", "UART_ASCII_DECODER", TEAL2),
         ("frame 간격 0 ~ 6.5 µs · 연속 수신", "간격이 짧아도 글자 누락 없이 받는지", "uart_rx · FIFO", ORANGE),
         ("baud 오차 0 ~ 10 %", "PC 클럭이 빠르거나 느릴 때 몇 % 까지 받는지 측정", "uart_rx (16x 샘플)", ORANGE)]
for k, (h, d, blk, col) in enumerate(items):
    yy = 178 + k * 94
    T(s, 48, yy, 60, 60, f"{k + 1}.", size=30, bold=True, color=col, name="Arial")
    T(s, 112, yy + 2, 800, 32, h, size=19, bold=True, color=INK)
    T(s, 114, yy + 38, 820, 26, d, size=14, color=GRAY)
    RR(s, 960, yy + 10, 280, 34, fill=TEAL_L if col == TEAL2 else ORANGE_L, line=None, radius=0.3, content=blk, size=12,
       color=col, bold=True, name="Arial")
    if k < len(items) - 1:
        L(s, 48, yy + 82, 1240, yy + 82, color=C("E3E3E3"), lw=1, arrow=False)

# ======================================================== 2. 기대값 산출 ① : 그림
i1, s = by_crumb("기대값 산출", "①")
clear(s, keep_pictures=False)
core(s, [[B("Echo"), N(" : 기대값 = "), B("driver 가 보낸 값", PURPLE), N("   ·   "), B("명령"), N(" : 기대값 = "), B("rx 바이트 → 정답표", ORANGE)],
         [N("둘 다 DUT 출력은 기대값 계산에 안 씀 → DUT 가 틀리면 그대로 FAIL")]])
# --- Echo
T(s, 40, 166, 300, 24, "Echo", size=16, bold=True, color=PURPLE)
RR(s, 60, 214, 130, 56, fill=WHITE, line=PURPLE, lw=1.75, radius=0.15, content="driver", size=14, bold=True, name="Arial")
RR(s, 330, 214, 130, 56, fill=C("F2F2F2"), line=INK, lw=1.75, radius=0.15, content="DUT", size=14, bold=True, name="Arial")
RR(s, 600, 214, 130, 56, fill=WHITE, line=PURPLE, lw=1.75, radius=0.15, content="mon_tx", size=14, bold=True, name="Arial")
RR(s, 880, 190, 330, 130, fill=WHITE, line=INK, lw=2, radius=0.06)
T(s, 896, 196, 200, 22, "scb", size=14, bold=True, name="Arial")
L(s, 190, 242, 330, 242, color=ORANGE, lw=2)
T(s, 222, 220, 100, 18, "i_rx  0x2F", size=11, color=ORANGE, name="Arial")
L(s, 460, 242, 600, 242, color=PURPLE, lw=2)
T(s, 490, 220, 100, 18, "o_tx  0x2F", size=11, color=PURPLE, name="Arial")
L(s, 125, 270, 125, 300, color=PURPLE, lw=2, arrow=False)
L(s, 125, 300, 880, 300, color=PURPLE, lw=2, dash=True)
RR(s, 300, 284, 290, 30, fill=PURPLE, line=None, radius=0.3, content="drv_port : 보낸 값 0x2F (기대값)", size=11, color=WHITE, bold=True)
L(s, 730, 242, 880, 242, color=INK, lw=2)
T(s, 750, 220, 120, 18, "tx_data 0x2F", size=11, color=INK, name="Arial")
for k, (t_, c_) in enumerate([("기대  0x2F", PURPLE), ("실제  0x2F", INK)]):
    RR(s, 900, 228 + k * 40, 130, 32, fill=PURPLE_L if k == 0 else C("F2F2F2"), line=None, radius=0.2, content=t_, size=12,
       bold=True, color=c_, name="Arial")
T(s, 1036, 244, 30, 30, "=", size=22, bold=True, align=PP_ALIGN.CENTER)
RR(s, 1070, 240, 120, 40, fill=GREEN, line=None, radius=0.25, content="PASS", size=15, color=WHITE, bold=True, name="Arial")
# --- 명령
T(s, 40, 350, 300, 24, "명령", size=16, bold=True, color=ORANGE)
RR(s, 60, 402, 130, 56, fill=WHITE, line=TEAL2, lw=1.75, radius=0.15, content="mon_rx", size=14, bold=True, name="Arial")
x = 214
for b_ in ["/", "g", "e", "t", "SP", "CR"]:
    RR(s, x, 410, 40, 40, fill=WHITE, line=ORANGE, lw=1.25, radius=0.15, content=b_, size=11, bold=True, name="Arial", margin=0)
    x += 44
L(s, 480, 430, 520, 430, color=ORANGE, lw=2)
RR(s, 520, 380, 210, 112, fill=WHITE, line=ORANGE, lw=1.5, radius=0.06)
T(s, 530, 384, 190, 18, "정답표", size=11, bold=True, color=ORANGE)
for k, (cmd, out) in enumerate([("/get SP", "o_get"), ("/set SP", "o_set"), ("… 6 종", "")]):
    hl = (k == 0)
    RR(s, 532, 406 + k * 27, 186, 24, fill=ORANGE if hl else C("F7F7F7"), line=None, radius=0.2,
       content=[[(cmd, {"b": True}), ("  →  " + out if out else "", {})]], size=10, color=WHITE if hl else INK, name="Arial")
L(s, 730, 430, 880, 430, color=ORANGE, lw=2)
T(s, 738, 404, 142, 18, "기대 : hs + o_get", size=11, bold=True, color=ORANGE)
RR(s, 60, 520, 130, 56, fill=WHITE, line=ORANGE, lw=1.75, radius=0.15, content="mon_cmd", size=14, bold=True, name="Arial")
for k, nm in enumerate(["o_handshake", "o_get"]):
    yy = 520 + k * 30
    T(s, 214, yy + 4, 110, 18, nm, size=10, name="Arial", bold=True)
    pulse_y = yy + 6
    L(s, 330, pulse_y + 14, 400, pulse_y + 14, color=TEAL2, lw=1.75, arrow=False)
    L(s, 400, pulse_y + 14, 400, pulse_y, color=TEAL2, lw=1.75, arrow=False)
    L(s, 400, pulse_y, 430, pulse_y, color=TEAL2, lw=1.75, arrow=False)
    L(s, 430, pulse_y, 430, pulse_y + 14, color=TEAL2, lw=1.75, arrow=False)
    L(s, 430, pulse_y + 14, 500, pulse_y + 14, color=TEAL2, lw=1.75, arrow=False)
L(s, 500, 548, 880, 470, color=INK, lw=2)
T(s, 660, 520, 160, 18, "실제 출력", size=10, color=INK)
RR(s, 880, 380, 330, 210, fill=WHITE, line=INK, lw=2, radius=0.05)
T(s, 896, 386, 200, 22, "scb", size=14, bold=True, name="Arial")
for k, (t_, c_, f_) in enumerate([("정상 명령 + 같은 명령", GREEN, "command_pass"), ("오류 명령 + error", GREEN, "error_pass"),
                                   ("그 외", RED, "command_fail")]):
    yy = 420 + k * 52
    T(s, 900, yy + 6, 170, 22, t_, size=12, color=INK)
    RR(s, 1070, yy, 125, 36, fill=c_, line=None, radius=0.25, content=f_, size=11, color=WHITE, bold=True, name="Arial", margin=2)
RR(s, 40, 608, 1200, 44, fill=TEAL_L, line=None, radius=0.3,
   content=[[("drv_port 는 frame 시작 전에 write → DUT 출력보다 먼저 scb 에 기대값이 있음", {})]], size=13)

# ======================================================== 3. 기대값 산출 ② : 그림
i2, s = by_crumb("기대값 산출", "②")
clear(s, keep_pictures=False)
core(s, [[B("interval"), N(" : 측정 = 시작 간격 − 10 bit   ·   "), B("baud 오차", RED), N(" : 모니터는 오차를 모름 → "),
          B("driver 가 kind · % 를 drv_port 로", PURPLE), N(" 알려줌")],
         [N("오차 frame 결과는 방향 × 0.5 % 칸에 따로 모음 (PASS 판정 제외)")]])
T(s, 40, 166, 300, 24, "interval", size=16, bold=True, color=TEAL2)
X0, WB = 100, 30
frame_bits(s, X0, 214, WB, 32, TEAL2)
gx = X0 + 10 * WB
R(s, gx, 214, 120, 32, fill=C("FFF4CC"), line=None, content="idle = interval", size=10, name="Arial")
frame_bits(s, gx + 120, 214, WB, 32, TEAL2)
for xx in (X0, gx + 120):
    L(s, xx, 200, xx, 214, color=RED, lw=2, arrow=False)
L(s, X0, 196, gx + 120, 196, color=RED, lw=1.5, head=True)
T(s, X0 + 250, 172, 300, 20, "start 간격 (mon_rx 가 잼)", size=11, bold=True, color=RED)
L(s, X0, 262, gx, 262, color=GRAY, lw=1.5, head=True)
T(s, X0 + 110, 266, 120, 18, "− 10 bit", size=11, bold=True, color=GRAY)
L(s, gx, 262, gx + 120, 262, color=C("B8860B"), lw=1.5, head=True)
T(s, gx + 4, 266, 140, 18, "= interval", size=11, bold=True, color=C("B8860B"))
RR(s, 1000, 196, 240, 90, fill=TEAL_L, line=None, radius=0.1,
   content=[[("DRV iv = MON_RX iv", {"b": True})], [("예 'm' : 1.61 µs → 16 ✓", {"s": 11})]], size=13)
T(s, 40, 298, 1200, 20, "※ 앞 frame 이 오차 frame 이면 길이가 10 bit 가 아님 (+ 2 bit idle) → 그 다음 간격은 측정 대상 아님", size=11, color=RED)
T(s, 40, 336, 400, 24, "baud 오차", size=16, bold=True, color=RED)
for k, (nm, fct, col) in enumerate([("NORMAL", 1.0, INK), ("FASTER 5 %", 0.95, RED), ("SLOWER 6.5 %", 1.065, PURPLE)]):
    frame_bits(s, 140, 376 + k * 44, 30 * fct, 32, col, label=nm, size=8)
T(s, 140, 510, 360, 18, "bit 폭 = BAUD_TIME × (1 ∓ % )  (driver)", size=11, color=GRAY)
L(s, 480, 436, 560, 436, color=PURPLE, lw=2)
RR(s, 560, 410, 170, 52, fill=PURPLE, line=None, radius=0.2,
   content=[[("drv_port", {"b": True})], [("kind · baud_x10", {"s": 10})]], size=13, color=WHITE, name="Arial")
L(s, 730, 436, 780, 436, color=PURPLE, lw=2)
# 2 x 21 결과 grid (sim.log base run)
fp = [4, 5, 5, 7, 10, 11, 10, 3, 4, 3, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
ff = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 6, 6, 4, 2, 7, 3, 2, 5, 8]
sp = [3, 5, 4, 8, 4, 6, 5, 13, 8, 5, 6, 4, 10, 12, 2, 1, 1, 3, 0, 0, 1]
sf = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 4, 2, 5, 7, 7, 1]
T(s, 790, 344, 440, 20, "scb tolerance 표 (방향 × 0.5 %)", size=12, bold=True, color=INK)
GX, CW = 860, 17
for r_, (nm, p_, f_) in enumerate([("FASTER", fp, ff), ("SLOWER", sp, sf)]):
    T(s, 784, 384 + r_ * 40, 74, 18, nm, size=10, bold=True, color=RED if r_ == 0 else PURPLE, name="Arial")
    for k in range(21):
        if f_[k] == 0:
            col = C("81C784")
        elif p_[k] == 0:
            col = C("E57373")
        else:
            col = C("FFB74D")
        R(s, GX + k * CW, 378 + r_ * 40, CW - 2, 30, fill=col, line=None)
for k in (0, 10, 20):
    T(s, GX + k * CW - 12, 452, 40, 14, f"{k * 0.5:.0f}%", size=8, color=GRAY, name="Arial", align=PP_ALIGN.CENTER)
for k, (nm, col) in enumerate([("모두 pass", C("81C784")), ("섞임", C("FFB74D")), ("모두 fail", C("E57373"))]):
    R(s, 860 + k * 120, 480, 14, 14, fill=col, line=None)
    T(s, 878 + k * 120, 477, 100, 18, nm, size=10)
RR(s, 40, 560, 1200, 92, fill=BG, line=None, radius=0.08,
   content=[[("오차 frame 뒤 2 bit idle", {"b": True}), (" → frame 마다 재동기 · ", {}), ("오차 frame 결과", {"b": True}),
             (" 는 측정용 (PASS 판정 제외) · ", {}), ("오차 frame 이 섞이면", {"b": True}), (" 명령 판정은 건너뜀 (mon_rx 바이트 불신)", {})]],
   size=13, align=PP_ALIGN.LEFT, margin=18)

# 메모만 있던 슬라이드 삭제
for s in list(prs.slides):
    if any(sh.has_text_frame and "기댓값 산출방식 너무 텍스트" in sh.text_frame.text for sh in s.shapes):
        drop_slide(s)

# ======================================================== 4. monitor : 그림
i, s = by_crumb("05  UVM Structure · monitor")
clear(s, keep_pictures=False)
core(s, [[B("mon_rx · mon_tx"), N(" : 하강 감지 → bit 가운데에서 8 번 샘플 → 9.5 bit 에 write   ·   "), B("mon_cmd", ORANGE), N(" : clk 마다 출력 확인")]],
     label="핵심")
blocks = [("mon_rx", "i_rx", TEAL2, "rx_data · interval"), ("mon_tx", "o_tx", PURPLE, "tx_data")]
for r_, (nm, sig, col, out) in enumerate(blocks):
    y0 = 176 + r_ * 150
    RR(s, 40, y0, 1200, 134, fill=WHITE, line=col, lw=1.5, radius=0.05)
    RR(s, 40, y0, 150, 134, fill=col, line=None, radius=0.05,
       content=[[(nm, {"b": True, "s": 16})], [("관측 : " + sig, {"s": 11})]], size=14, color=WHITE, name="Arial")
    WB, X0 = 64, 230
    frame_bits(s, X0, y0 + 30, WB, 34, col, size=10)
    L(s, X0, y0 + 16, X0, y0 + 74, color=RED, lw=2, arrow=False)
    T(s, X0 - 30, y0 + 76, 120, 16, "① 하강 감지", size=10, bold=True, color=RED)
    for k in range(1, 9):
        xm = X0 + (k + 0.5) * WB
        L(s, xm, y0 + 66, xm, y0 + 88, color=col, lw=1.5)
    T(s, X0 + 1.5 * WB - 20, y0 + 92, 400, 16, "② 0.5 bit 기다린 뒤 1 bit 마다 8 번 샘플", size=10, bold=True, color=col)
    xw = X0 + 9.5 * WB
    L(s, xw, y0 + 66, xw, y0 + 88, color=RED, lw=1.5)
    RR(s, xw - 66, y0 + 92, 132, 26, fill=col, line=None, radius=0.3, content="③ 9.5 bit write", size=10, bold=True, color=WHITE, name="Arial")
    L(s, xw + 66, y0 + 105, 950, y0 + 105, color=col, lw=1.5)
    RR(s, 950, y0 + 88, 270, 34, fill=TEAL_L if r_ == 0 else PURPLE_L, line=None, radius=0.3, content="→ scb · cov : " + out,
       size=11, bold=True, color=col)
T(s, 960, 186, 260, 40, ["interval = start 간격 − 10 bit", "(100 ns 단위)"], size=10, color=TEAL2, spacing=1.0)
T(s, 960, 336, 260, 40, ["mon_rx 를 상속,", "o_tx 만 바꿔 봄"], size=10, color=PURPLE, spacing=1.0)
y0 = 476
RR(s, 40, y0, 1200, 134, fill=WHITE, line=ORANGE, lw=1.5, radius=0.05)
RR(s, 40, y0, 150, 134, fill=ORANGE, line=None, radius=0.05,
   content=[[("mon_cmd", {"b": True, "s": 16})], [("관측 : decoder 출력", {"s": 11})]], size=14, color=WHITE, name="Arial")
CK = 40
for k in range(14):
    xk = 300 + k * CK
    L(s, xk, y0 + 34, xk, y0 + 20, color=INK, lw=1, arrow=False)
    L(s, xk, y0 + 20, xk + CK / 2, y0 + 20, color=INK, lw=1, arrow=False)
    L(s, xk + CK / 2, y0 + 20, xk + CK / 2, y0 + 34, color=INK, lw=1, arrow=False)
    L(s, xk + CK / 2, y0 + 34, xk + CK, y0 + 34, color=INK, lw=1, arrow=False)
    L(s, xk + CK / 2, y0 + 38, xk + CK / 2, y0 + 110, color=C("E0E0E0"), lw=0.75, arrow=False, dash=True)
T(s, 260, y0 + 18, 30, 16, "clk", size=9, color=GRAY, name="Arial")
for r_, nm in enumerate(["handshake", "o_get"]):
    yy = y0 + 56 + r_ * 30
    T(s, 196, yy - 4, 96, 16, nm, size=9, bold=True, name="Arial", align=PP_ALIGN.RIGHT)
    hx0, hx1 = 300 + 7 * CK, 300 + 8 * CK
    L(s, 300, yy + 12, hx0, yy + 12, color=TEAL2, lw=1.75, arrow=False)
    L(s, hx0, yy + 12, hx0, yy, color=TEAL2, lw=1.75, arrow=False)
    L(s, hx0, yy, hx1, yy, color=TEAL2, lw=1.75, arrow=False)
    L(s, hx1, yy, hx1, yy + 12, color=TEAL2, lw=1.75, arrow=False)
    L(s, hx1, yy + 12, 300 + 14 * CK, yy + 12, color=TEAL2, lw=1.75, arrow=False)
xs = 300 + 7.5 * CK
L(s, xs, y0 + 40, xs, y0 + 112, color=RED, lw=2, arrow=False)
T(s, xs + 6, y0 + 112, 260, 16, "negedge 에서 1 이면 → write 1 번", size=10, bold=True, color=RED)
RR(s, 950, y0 + 50, 270, 34, fill=ORANGE_L, line=None, radius=0.3, content="→ scb · cov : hs · err · 명령 6", size=11,
   bold=True, color=ORANGE)
RR(s, 40, 622, 1200, 34, fill=RED_L, line=None, radius=0.3,
   content=[[("한계 ", {"b": True, "c": RED}), ("mon_rx 는 하강을 재확인하지 않음 → 오차 frame 뒤 가짜 start (Troubleshooting)", {})]], size=12)

# ======================================================== 5. interval 결과 : 주의 문구
i, s = by_crumb("06  Simulation Result · interval")
RR(s, 836, 404, 392, 56, fill=RED_L, line=None, radius=0.15,
   content=[[("※ 오차 frame 다음 간격은 측정 무효", {"b": True, "c": RED})], [("cg_interval 근거 = NORMAL 전용 run", {"s": 10})]],
   size=11, align=PP_ALIGN.LEFT, margin=10, spacing=1.0)

# ======================================================== 6. 허용 오차 경계 : δ 연속 · 확률
i, s = by_crumb("06  Simulation Result · baud 허용 오차", "경계")
for sh in list(s.shapes):
    if sh.has_text_frame and sh.text_frame.text.startswith("해석"):
        sh._element.getparent().remove(sh._element)
for sh in list(s.shapes):
    if at(sh, 700, 506):
        sh._element.getparent().remove(sh._element)
rows = [["δ (0 ~ 651 clk 연속값)", "실패 조건", "실패 확률", "측정"],
        ["FASTER 5.0 %", "δ > 0.8 tick", "≈ 20 %", [("1 / 6", {"b": True})]],
        ["SLOWER 6.5 %", "δ < 0.32 tick", "≈ 32 %", [("3 / 15", {"b": True})]]]
table(s, 700, 506, [210, 120, 90, 120], rows, row_h=34, size=11, hsize=10)
T(s, 700, 612, 540, 40, ["b_tick 은 reset 후 계속 도는 카운터 → start 하강과의 위상이 frame 마다 달라 같은 % 에서 pass / fail 섞임",
                         "DUT 허용 오차 : FASTER 4.5 % · SLOWER 6.0 % 까지"], size=10, color=GRAY, spacing=1.0)

# ======================================================== 7. Troubleshooting 근거 보강
i, s = by_crumb("07  Troubleshooting")
for sh in s.shapes:
    if sh.has_text_frame:
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                if "SLOWER CR 뒤 NORMAL frame 까지" in r.text:
                    r.text = "→ iv=-520 (= −0.5 bit) : 수집이 끝난 9.5 bit 에 바로 start 를 잡았다는 뜻"
                if r.text.startswith(" : 재확인 없이 바로 start"):
                    r.text = " : 재확인 없이 start 로 봄 · ASCII 는 bit 7 = 0 이라 SLOWER 5.6 % 초과면 매 frame 발생"

# ======================================================== 8. 남은 메모 제거 · 쪽 번호
for s in prs.slides:
    kill_text(s, "이거는 장표 말고", "글보단 그림이면")
for n, s in enumerate(prs.slides, 1):
    sh = header_shape(s, 1180, 688)
    if sh is not None:
        set_text(sh, f"{n:02d}")
prs.save(OUT)
print("saved", OUT, len(prs.slides))
