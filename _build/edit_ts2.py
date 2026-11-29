# Troubleshooting (명령 판정 FAIL : TERM_MISS 다음 정상 명령) 2 장 : 사용자 초안 23 · 24 장을 스타일 맞춰 재구성
exec(open("/home/yns2027/System_Verilog/_build/v3_base.py", encoding="utf-8").read()
     .replace("v3_cur.pptx", "v3_cur4.pptx"))

MONO = "Consolas"
SEC = "07  Troubleshooting"


def draft(key):
    for s in prs.slides:
        if header_shape(s, 56, 19) is None and any(sh.has_text_frame and sh.text_frame.text.startswith(key) for sh in s.shapes):
            return s
    raise ValueError(key)


def steps(s, active):
    names = ["1 현상", "2 원인", "3 해결", "4 적용 결과"]
    cols = [RED, ORANGE, TEAL2, GREEN]
    for k, nm in enumerate(names):
        on = k in active
        RR(s, 40 + k * 300, 160, 286, 30, fill=cols[k] if on else WHITE, line=cols[k], lw=1.25, radius=0.25,
           content=nm, size=13, bold=True, color=WHITE if on else cols[k])


def chip(s, x, y, w, text, col, fill, h=34, size=12, line=None):
    RR(s, x, y, w, h, fill=fill, line=line, lw=1.25, radius=0.2, content=text, size=size, bold=True, color=col,
       name="Arial", margin=1)


def badge_n(s, x, y, n, col):
    R(s, x, y, 24, 24, fill=col, line=None, shape=MSO_SHAPE.OVAL, content=n, size=11, bold=True, color=WHITE,
      name="Arial", margin=0)


def pulse(s, x0, x1, xp, y, col, w=16):
    L(s, x0, y, xp, y, color=col, lw=1.75, arrow=False)
    L(s, xp, y, xp, y - 16, color=col, lw=1.75, arrow=False)
    L(s, xp, y - 16, xp + w, y - 16, color=col, lw=1.75, arrow=False)
    L(s, xp + w, y - 16, xp + w, y, color=col, lw=1.75, arrow=False)
    L(s, xp + w, y, x1, y, color=col, lw=1.75, arrow=False)


def cap(s, x, y, w, h, cmd, hint="캡처 붙여넣기"):
    R(s, x, y, w, 30, fill=TERM_BG, line=None,
      content=[[("$ ", {"c": GOLD, "f": MONO}), (cmd, {"c": GOLD, "f": MONO})]], size=11, align=PP_ALIGN.LEFT, margin=10)
    R(s, x, y + 30, w, h - 30, fill=C("F4F5F5"), line=LGRAY, lw=1.25, dash=True,
      content=[[(hint, {"b": True, "c": LGRAY, "s": 16})]], size=16, color=LGRAY)


# 바이트 칩 좌표 (두 장 공통)
BX, BW = 190, 50
cmd78 = ["/", "a", "u", "t", "o", "SP"]
cmd79 = ["/", "s", "e", "t", "SP", "CR"]
X78 = [BX + i * BW for i in range(6)]
X79 = [BX + 6 * BW + 24 + i * BW for i in range(6)]
END = X79[-1] + 70


def bytes_lane(s, y):
    T(s, 40, y + 8, 140, 20, "보낸 바이트", size=12, bold=True, color=INK)
    for x, b_ in zip(X78, cmd78):
        chip(s, x, y, 46, b_, ORANGE, ORANGE_L)
    for x, b_ in zip(X79, cmd79):
        chip(s, x, y, 46, b_, TEAL2, TEAL_L)
    T(s, X78[0], y - 22, 300, 18, "CMD 78  ERR_TERM_MISS  (CR/LF 없음)", size=10, bold=True, color=ORANGE)
    T(s, X79[0], y - 22, 300, 18, "CMD 79  ERR_NONE  (정상)", size=10, bold=True, color=TEAL2)


def dut_lane(s, y):
    T(s, 40, y - 14, 140, 20, "DUT 출력", size=12, bold=True, color=INK)
    T(s, 150, y - 34, 40, 14, "error", size=8, color=RED, name="Arial")
    T(s, 150, y + 2, 40, 14, "hs", size=8, color=TEAL2, name="Arial")
    pulse(s, BX, END, X79[0] + 50, y - 20, RED)
    pulse(s, BX, END, X79[5] + 50, y + 16, TEAL2)
    T(s, X79[0] + 70, y - 46, 220, 16, "error  ← CMD 78 의 결과 (늦게 도착)", size=9, bold=True, color=RED)
    T(s, X79[5] - 40, y + 20, 150, 16, "handshake + /set", size=9, bold=True, color=TEAL2)


# ========================================================================== 1. 현상 · 원인
for sl in prs.slides:
    if header_shape(sl, 56, 19) is None and any(sh.has_text_frame and "문제 :" in sh.text_frame.text for sh in sl.shapes):
        s = sl
pic = [sh for sh in s.shapes if sh.shape_type == MSO_SHAPE_TYPE.PICTURE][0]
box = [sh for sh in s.shapes if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE][0]
ox, ow = pic.left, pic.width
bx_rel = (box.left - ox) / ow
bw_rel = box.width / ow
for sh in list(s.shapes):
    if sh.shape_type not in (MSO_SHAPE_TYPE.PICTURE, MSO_SHAPE_TYPE.AUTO_SHAPE):
        sh._element.getparent().remove(sh._element)
add_header(s, f"{SEC} – 정안성", "Troubleshooting — 명령 판정 FAIL")
core(s, [[B("현상", RED), N(" : uart_normal_test  command_fail 4  ·  DUT 는 handshake + 정답 명령 → "), B("기대값 (scb) 쪽 문제", RED)],
         [B("원인", ORANGE), N(" : 이전 명령의 error 가 다음 명령의 '/' 보다 늦게 도착 → scb 가 새 명령의 '/' 를 지움")]],
     label="원인", fill=RED)
steps(s, {0, 1})
# 캡처 그림 위치 · 크기 조정 (빨간 박스도 같이)
W = 1200
H = pic.height * W / pic.width
pic.left, pic.top, pic.width, pic.height = px(40), px(204), px(W), int(px(H))
box.left, box.top = px(40 + bx_rel * W), px(204)
box.width, box.height = px(bw_rel * W), int(px(H))
y0 = 204 + H + 14
T(s, 40, y0, 900, 20, "4 건 모두 맨 앞 '/' 없음  ·  모두 ERR_TERM_MISS 바로 다음 정상 명령 (CMD 78→79 · 152→153 · 167→168 · 190→191)", size=11, bold=True, color=RED)

# 타임라인 (수정 전)
YB = 366
bytes_lane(s, YB)
dut_lane(s, YB + 92)
YQ = YB + 128
T(s, 40, YQ + 6, 140, 20, "scb 큐 (수정 전)", size=12, bold=True, color=INK)
chip(s, X78[0], YQ, 296, "\"/auto<sp>\"", INK, C("F2F2F2"), h=30, size=11)
chip(s, X79[0], YQ, 46, "\"/\"", INK, C("F2F2F2"), h=30, size=11)
chip(s, X79[1], YQ, 40, "✕", WHITE, RED, h=30, size=13)
chip(s, X79[1] + 48, YQ, X79[5] + 46 - X79[1] - 48, "\"set<sp>\\r\"", RED, RED_L, h=30, size=11, line=RED)
T(s, X79[1] - 20, YQ - 18, 80, 14, "'/' 삭제", size=9, bold=True, color=RED, align=PP_ALIGN.CENTER)
for n, x in (("1", X79[0] + 11), ("2", X79[1] + 8), ("3", X79[5] + 11)):
    badge_n(s, x, YQ + 36, n, ORANGE)
# 오른쪽 설명
RX = END + 20
RR(s, RX, 340, 1240 - RX, 250, fill=BG, line=None, radius=0.05)
for k, (n, t1, t2) in enumerate([
        ("1", "'/' 수신 → 큐를 새로 시작", "큐 = \"/\"  (CMD 78 은 결과 없이 버려짐)"),
        ("2", "CMD 78 의 error 가 이제 도착", "큐 \"/\" 로 판정 (ERROR_PASS) 후 삭제 → '/' 사라짐"),
        ("3", "CR 에서 handshake", "큐 \"set<sp>CR\" ('/' 없음) → 기대 error ≠ 실제 hs → FAIL")]):
    yy = 354 + k * 76
    badge_n(s, RX + 12, yy, n, ORANGE)
    T(s, RX + 44, yy, 1240 - RX - 56, 20, t1, size=12, bold=True, color=INK)
    T(s, RX + 44, yy + 24, 1240 - RX - 56, 40, t2, size=10, color=GRAY)
RR(s, 40, 606, 1200, 46, fill=ORANGE_L, line=None, radius=0.2,
   content=[[("DUT 는 SPACE 상태에서 '/' 를 받으면 error 후 바로 새 명령 시작", {"b": True}),
             ("  →  'CMD 78 결과' 가 'CMD 79 시작' 보다 늦게 오는 순서를 scb 가 처리 못 함", {})]], size=12)

# ========================================================================== 2. 해결 · 적용 결과
for sl in prs.slides:
    if header_shape(sl, 56, 19) is None and any(sh.has_text_frame and sh.text_frame.text.startswith("해결") for sh in sl.shapes):
        s = sl
for sh in list(s.shapes):
    sh._element.getparent().remove(sh._element)
add_header(s, f"{SEC} – 정안성", "Troubleshooting — 해결 · 적용 결과")
core(s, [[B("해결"), N(" : 종단 없이 끝난 명령은 "), B("prev_q 에 보관"), N(" → 늦게 온 error 는 prev_q 로 판정 · "),
          B("새 명령 큐는 지우지 않음")],
         [N("'/' 다음 바이트까지 error 가 없으면 → "), B("CMD FAIL (act = no output)", RED), N(" : DUT error 누락도 검출")]],
     label="해결", fill=TEAL)
steps(s, {2, 3})
# 왼쪽 : 수정 후 큐 흐름
LX = 40
RR(s, LX, 204, 600, 254, fill=WHITE, line=TEAL2, lw=1.25, radius=0.03)
T(s, LX + 14, 212, 400, 20, "수정 후  —  같은 CMD 78 → 79", size=13, bold=True, color=TEAL2)
for k, (n, ev, q1, q2, res, rc) in enumerate([
        ("1", "'/' 수신", "prev_q = \"/auto<sp>\"", "큐 = \"/\"", "보관", GRAY),
        ("2", "error 도착", "prev_q 로 판정", "큐 \"/\" 유지", "ERROR_PASS", GREEN),
        ("3", "CR · handshake", "", "큐 \"/set<sp>\\r\"", "PASS", GREEN)]):
    yy = 246 + k * 68
    badge_n(s, LX + 14, yy + 8, n, TEAL2)
    T(s, LX + 46, yy + 10, 120, 20, ev, size=11, bold=True, color=INK)
    if q1:
        chip(s, LX + 160, yy, 170, q1, ORANGE, ORANGE_L, h=40, size=10)
    chip(s, LX + 340, yy, 130, q2, TEAL2, TEAL_L, h=40, size=10)
    RR(s, LX + 480, yy + 5, 108, 30, fill=rc, line=None, radius=0.3, content=res, size=10, bold=True, color=WHITE,
       name="Arial", margin=0)
# 왼쪽 아래 : 코드
code = [("// write_rx : '/' 수신", GRAY),
        ("if (q[0] == \"/\" && !(q[$] inside {CR, LF}))", INK),
        ("    cmd_prev_q = cmd_expect_data;   // 결과 대기", TEAL2),
        ("// write_cmd : DUT 출력", GRAY),
        ("if (cmd_prev_q.size() != 0 && t.error) q = cmd_prev_q;", TEAL2),
        ("...", GRAY),
        ("if (!from_prev) cmd_expect_data.delete();", TEAL2)]
R(s, LX, 470, 600, 26, fill=TERM_BG, line=None, content=[[("tb_uart.sv  (uart_scb · uart_cov 같은 규칙)", {"c": C("BFBFBF")})]],
  size=10, align=PP_ALIGN.LEFT, margin=10, name=MONO)
R(s, LX, 496, 600, 156, fill=C("FAFAFA"), line=C("E0E0E0"), lw=0.75,
  content=[[(t_, {"c": c_, "f": MONO, "b": c_ == TEAL2})] for t_, c_ in code], size=11, align=PP_ALIGN.LEFT,
  anchor=MSO_ANCHOR.TOP, margin=12, spacing=1.05)
# 오른쪽 : 적용 결과
RX = 660
T(s, RX, 204, 400, 22, "적용 결과  (uart_normal_test · seed 1234)", size=13, bold=True, color=GREEN)
cap(s, RX, 232, 580, 270, 'grep -A 9 "UART SCOREBOARD" sim.log')
tiles = [("command_fail", "4", RED), ("error_pass", "40", ORANGE), ("judged", "182", INK)]
tw = (580 - 20) / 3
for k, (lb, bf, col) in enumerate(tiles):
    x = RX + k * (tw + 10)
    RR(s, x, 514, tw, 138, fill=WHITE, line=LINE, lw=1, radius=0.06)
    T(s, x + 12, 522, tw - 20, 18, lb, size=11, bold=True, color=GRAY, name="Arial")
    T(s, x + 12, 546, 60, 14, "수정 전", size=9, color=GRAY)
    T(s, x + 12, 560, tw - 20, 34, bf, size=22, bold=True, color=col, name="Arial")
    T(s, x + 12, 598, 60, 14, "수정 후", size=9, color=GRAY)
    T(s, x + 12, 610, tw - 20, 34, "?", size=22, bold=True, color=GREEN, name="Arial")

# 쪽 번호
for n, sl in enumerate(prs.slides, 1):
    sh = header_shape(sl, 1180, 688)
    if sh is not None:
        set_text(sh, f"{n:02d}")
prs.save(OUT)
print("saved", OUT, len(prs.slides))
