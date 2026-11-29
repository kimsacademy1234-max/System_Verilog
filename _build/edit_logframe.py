# 시뮬 결과 앞 log 장 3 개 틀 (캡처 자리 + 설명 그림)
exec(open("/home/yns2027/System_Verilog/_build/v3_base.py", encoding="utf-8").read()
     .replace("v3_cur.pptx", "v3_cur3.pptx"))

MONO = "Consolas"
SEC = "06  Simulation Result"


def idx_of(key, title=None):
    for i, s in enumerate(prs.slides):
        c = header_shape(s, 56, 19)
        t = header_shape(s, 40, 42)
        if c is not None and key in c.text_frame.text and (title is None or (t is not None and title in t.text_frame.text)):
            return i
    raise ValueError(key)


def cap(s, x, y, w, h, cmd, hint="캡처 붙여넣기"):
    """터미널 바 (명령) + 점선 캡처 자리"""
    R(s, x, y, w, 30, fill=TERM_BG, line=None,
      content=[[("$ ", {"c": GOLD, "f": MONO}), (cmd, {"c": C("F2B705"), "f": MONO})]], size=11,
      align=PP_ALIGN.LEFT, margin=10)
    R(s, x, y + 30, w, h - 30, fill=C("F4F5F5"), line=LGRAY, lw=1.25, dash=True,
      content=[[(hint, {"b": True, "c": LGRAY, "s": 16})]], size=16, color=LGRAY)


def chip(s, x, y, w, text, col, fill, h=30, size=12, dash=False):
    RR(s, x, y, w, h, fill=fill, line=col if dash else None, lw=1.5, dash=dash, radius=0.25, content=text,
       size=size, bold=True, color=col, name="Arial", margin=2)
    return x + w + 6


def kpi(s, x, y, w, h, label, value, sub, col, fill):
    RR(s, x, y, w, h, fill=fill, line=None, radius=0.08)
    T(s, x + 14, y + 8, w - 20, 18, label, size=11, bold=True, color=col)
    T(s, x + 14, y + 26, w - 20, 40, value, size=26, bold=True, color=col, name="Arial")
    T(s, x + 14, y + h - 24, w - 20, 18, sub, size=10, color=GRAY)


def arrow_r(s, x, y, w=26, col=GRAY):
    L(s, x, y, x + w, y, color=col, lw=2)


# ====================================================================== A. 결과 요약
ia = idx_of("06  Simulation Result · log")
s = new_slide_at(ia)
add_header(s, f"{SEC} · 결과 요약 – 정안성", "결과 요약")
core(s, [[B("run ①"), N(" NORMAL 전용 → "), B("명령 판정", TEAL2), N("   ·   "), B("run ②", ORANGE), N(" 오차 frame 혼합 → "),
          B("Echo · 허용 오차", ORANGE)],
         [N("오차 frame 이 섞이면 명령 판정은 건너뛰므로 (mon_rx 바이트 불신) 두 run 으로 나눠 확인")]])
for c_, (tag, ttl, col, fill, cmd, tiles) in enumerate([
    ("run ①", "NORMAL 전용 · 명령 200", TEAL2, TEAL_L, 'grep -A 22 "UART SCOREBOARD" sim.log',
     [("command_pass", "142", "정상 → handshake"), ("error_pass", "44", "오류 → error"), ("command_fail", "0", "")]),
    ("run ②", "오차 frame 혼합 (base_uart_test)", ORANGE, ORANGE_L, 'grep -A 22 "UART SCOREBOARD" sim.log',
     [("Echo", "996 / 996", "driver 값 = tx 값"), ("loopback fail", "0", ""), ("UVM_ERROR", "0", "")]),
]):
    x0 = 40 + c_ * 610
    RR(s, x0, 166, 84, 30, fill=col, line=None, radius=0.3, content=tag, size=13, bold=True, color=WHITE, name="Arial")
    T(s, x0 + 94, 170, 480, 24, ttl, size=14, bold=True, color=col)
    cap(s, x0, 206, 590, 300, cmd)
    tw = (590 - 2 * 10) / 3
    for k, (lb, v, sub) in enumerate(tiles):
        good = (v == "0")
        kpi(s, x0 + k * (tw + 10), 518, tw, 96, lb, v, sub, GREEN if good else col, GREEN_L if good else fill)
RR(s, 40, 626, 1200, 34, fill=GREEN, line=None, radius=0.3,
   content=[[("RESULT : *** TEST PASSED ***", {"b": True, "f": MONO})]], size=14, color=WHITE)

# ====================================================================== B. 판정 log
ib = idx_of("06  Simulation Result · log") + 1
s = new_slide_at(ib)
add_header(s, f"{SEC} · 판정 – 정안성", "명령 판정 log")
core(s, [[B("기대값"), N(" = rx 바이트 → 정답표 / 오류 분류   ·   "), B("실제"), N(" = mon_cmd 가 본 DUT 출력   ·   같으면 "),
          B("PASS", GREEN), N(" · 다르면 "), B("CMD FAIL (UVM_ERROR)", RED)]])
cols = [
    ("정상 명령", TEAL2, TEAL_L, ["/", "g", "e", "t", "SP", "CR"], None,
     'clog SEQ MON_CMD SCB_CMD | grep -A2 "ERR_NONE" | head -3',
     ("정답표 일치", "/get SP"), ("기대", "hs + o_get"), ("실제", "hs=1 get=1"), ("PASS", GREEN)),
    ("오류 명령", ORANGE, ORANGE_L, ["/", "g", "e", "t", "SP", "CR"], 2,
     'clog SEQ MON_CMD SCB_CMD | grep -A2 "ERR_CHAR_MISS" | head -3',
     ("분류", "글자 누락"), ("기대", "error"), ("실제", "err=1 hs=0"), ("ERROR_PASS", GREEN)),
]
for c_, (ttl, col, fill, bytes_, miss, cmd, f1, f2, f3, res) in enumerate(cols):
    x0 = 40 + c_ * 610
    R(s, x0, 166, 590, 494, fill=WHITE, line=col, lw=1.5)
    R(s, x0, 166, 590, 34, fill=col, line=None, content=ttl, size=14, bold=True, color=WHITE)
    # 보낸 바이트
    T(s, x0 + 16, 214, 80, 20, "보낸 바이트", size=11, bold=True, color=GRAY)
    x = x0 + 110
    for k, b_ in enumerate(bytes_):
        if miss is not None and k == miss:
            x = chip(s, x, 208, 40, "", RED, WHITE, dash=True)
            T(s, x - 46, 240, 40, 16, "누락", size=9, bold=True, color=RED, align=PP_ALIGN.CENTER)
        else:
            x = chip(s, x, 208, 40 if len(b_) == 1 else 46, b_, col, fill)
    # 캡처
    cap(s, x0 + 16, 262, 558, 220, cmd)
    # 판정 흐름
    y = 500
    T(s, x0 + 16, y, 200, 18, "판정", size=11, bold=True, color=GRAY)
    x = x0 + 16
    for k, (lb, v) in enumerate([f1, f2, f3]):
        RR(s, x, y + 24, 118, 58, fill=fill if k < 2 else C("F2F2F2"), line=None, radius=0.12,
           content=[[(lb, {"s": 10, "c": GRAY})], [(v, {"b": True, "s": 12, "c": col if k < 2 else INK, "f": "Arial"})]], size=12)
        x += 118
        if k == 1:
            T(s, x, y + 38, 24, 30, "=", size=20, bold=True, color=INK, align=PP_ALIGN.CENTER)
            x += 24
        else:
            arrow_r(s, x + 2, y + 53, 20)
            x += 24
    RR(s, x + 2, y + 34, 116, 38, fill=res[1], line=None, radius=0.3, content=res[0], size=11, bold=True, color=WHITE,
       name="Arial", margin=2)
    T(s, x0 + 16, 616, 560, 36,
      ["정답표 6 개 중 같은 것이 있으면 handshake + 그 명령 신호 하나만 1" if c_ == 0 else
       "classify_cmd() 가 오류 종류를 판정 → 기대는 error 1 · handshake 0 · 명령 신호 0"],
      size=10, color=GRAY)

# ====================================================================== C. FAIL 검출
ic = idx_of("06  Simulation Result · baud 허용 오차", "baud 허용 오차")
s = new_slide_at(ic)
add_header(s, f"{SEC} · FAIL 검출 – 정안성", "FAIL 을 잡는가")
core(s, [[N("다 PASS 면 checker 가 동작하는지 알 수 없음 → "), B("오차 frame 에서 실제로 FAIL 검출", RED), N(" · "),
          B("허용 오차 표", ORANGE), N(" 에만 집계 (TEST PASS/FAIL 과 분리)")]])
cap(s, 40, 166, 640, 210, 'clog SCB_TOL | grep FAIL | head -5')
cap(s, 40, 392, 640, 268, 'grep -A 26 "TOLERANCE" sim.log')
# 오른쪽 : 비트 비교
RR(s, 700, 166, 540, 494, fill=WHITE, line=LINE, lw=1, radius=0.03)
T(s, 720, 180, 500, 24, "FAIL 한 줄 읽기  —  FASTER 6.0 %", size=15, bold=True, color=RED)
T(s, 720, 210, 500, 20, "exp = 0d , act = 8d", size=13, bold=True, color=INK, name=MONO)
BW = 50
for k in range(8):
    T(s, 800 + k * BW, 244, BW, 16, f"b{7 - k}", size=9, color=GRAY, name="Arial", align=PP_ALIGN.CENTER)
for r_, (lb, val, col) in enumerate([("exp 0d", 0x0D, TEAL2), ("act 8d", 0x8D, RED)]):
    yy = 264 + r_ * 50
    T(s, 712, yy + 8, 84, 20, lb, size=12, bold=True, color=col, name=MONO, align=PP_ALIGN.RIGHT)
    for k in range(8):
        bit = (val >> (7 - k)) & 1
        hl = (k == 0)
        R(s, 800 + k * BW, yy, BW - 4, 40, fill=(RED if r_ == 1 else TEAL_L) if hl else C("F7F7F7"),
          line=RED if hl else LINE, lw=1.5 if hl else 0.75, content=str(bit), size=16, bold=True,
          color=WHITE if (hl and r_ == 1) else INK, name="Arial")
L(s, 823, 362, 823, 392, color=RED, lw=2)
RR(s, 720, 396, 500, 64, fill=RED_L, line=None, radius=0.12,
   content=[[("bit 7 만 0 → 1", {"b": True, "c": RED})],
            [("bit 7 자리에서 이미 stop bit (1) 를 읽음 = 송신이 빨라서 밀림", {"s": 11})]], size=13)
for k, (t_, c_) in enumerate([("Echo 값으로 driver 값과 비교 → 1 bit 오류도 FAIL", INK),
                              ("ASCII 는 bit 7 = 0 → FASTER 로 깨지면 bit 7 이 1 이 됨", INK),
                              ("→ 몇 % 부터 깨지나 : 다음 장 그래프", ORANGE)]):
    T(s, 724, 484 + k * 30, 500, 24, ("· " if k < 2 else "") + t_, size=12, bold=(k == 2), color=c_)
RR(s, 720, 588, 500, 54, fill=BG, line=None, radius=0.12,
   content=[[("SCB_TOL", {"b": True, "f": MONO, "c": TEAL2}),
             ("  : FAIL 이어도 uvm_info (UVM_ERROR 아님) → 측정 목적", {"s": 11})]], size=12)

# 쪽 번호
for n, sl in enumerate(prs.slides, 1):
    sh = header_shape(sl, 1180, 688)
    if sh is not None:
        set_text(sh, f"{n:02d}")
prs.save(OUT)
print("saved", OUT, len(prs.slides))
