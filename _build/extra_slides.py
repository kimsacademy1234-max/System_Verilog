# build_v2.py 에 끼워 넣을 추가 슬라이드 (exec 로 각 위치에서 실행)
# ---------------------------------------------------------------- RX : uart_rx 16x
SLIDE_RX = r'''
s = slide("01  DUT SPEC · DUT 동작 – 정안성", "수신 — uart_rx 는 1 bit 를 16 tick 으로 쪼개 bit 가운데에서 읽음",
          [[B("b_tick"), N(" (651 clk) 16 개 = 1 bit · IDLE 은 tick 마다 rx 확인 → "), B("START 에서 8 tick 동안 0 유지"), N(" = start 가운데 (glitch 제거)")],
           [N("DATA : 그 뒤 16 tick 마다 1 bit (LSB 먼저) → STOP : 16 tick 뒤 stop 가운데에서 "), B("rx_done 1 clk"), N(" · stop 값은 검사 안 함")]])
pipeline(s, 162, ["uart_rx"])
BW, X0 = 95, 160
T(s, 40, 214, 110, 20, [[("i_rx", {"b": True, "c": ORANGE, "f": "Arial"})]], size=12)
bits = ["S", "d0", "d1", "d2", "d3", "d4", "d5", "d6", "d7", "P"]
for i, b_ in enumerate(bits):
    R(s, X0 + i * BW, 206, BW, 36, fill=C("F2F2F2") if b_ in ("S", "P") else WHITE, line=INK, lw=0.75,
      content=b_, size=11, name="Arial", margin=0)
for i in range(10):
    xm = X0 + (i + 0.5) * BW
    L(s, xm, 244, xm, 266, color=RED if i in (0, 9) else TEAL2, lw=1.5)
T(s, 40, 268, 110, 20, "샘플 시점", size=10, color=GRAY)
for i, t_ in enumerate(["0.5"] + [f"{k}.5" for k in range(1, 9)] + ["9.5"]):
    T(s, X0 + i * BW, 268, BW, 18, t_ + " bit", size=9, color=RED if i in (0, 9) else TEAL2, align=PP_ALIGN.CENTER, name="Arial")
T(s, 40, 300, 110, 20, "c_state", size=10, color=GRAY, name="Arial")
for nm, a0, a1, fc in [("ST", 0, 0.5, ORANGE_L), ("DATA  (16 tick × 8)", 0.5, 8.5, TEAL_L), ("STOP (16 tick)", 8.5, 9.5, ORANGE_L)]:
    R(s, X0 + a0 * BW, 296, (a1 - a0) * BW, 30, fill=fc, line=INK, lw=0.75, content=nm, size=10, name="Arial", margin=0)
R(s, X0 + 9.5 * BW, 296, 0.5 * BW, 30, fill=WHITE, line=INK, lw=0.75, content="IDLE", size=9, name="Arial", margin=0)
T(s, 40, 340, 110, 20, "rx_done", size=10, color=GRAY, name="Arial")
L(s, X0, 356, X0 + 9.5 * BW, 356, color=ORANGE, lw=1.75, arrow=False)
L(s, X0 + 9.5 * BW, 356, X0 + 9.5 * BW, 338, color=ORANGE, lw=1.75, arrow=False)
L(s, X0 + 9.5 * BW, 338, X0 + 9.6 * BW, 338, color=ORANGE, lw=1.75, arrow=False)
L(s, X0 + 9.6 * BW, 338, X0 + 9.6 * BW, 356, color=ORANGE, lw=1.75, arrow=False)
L(s, X0 + 9.6 * BW, 356, X0 + 10 * BW, 356, color=ORANGE, lw=1.75, arrow=False)
T(s, X0 + 7.2 * BW, 334, 200, 18, "1 clk → FIFO_RX push", size=9, color=ORANGE)
# tick zoom
RR(s, 40, 382, 560, 150, fill=BG, line=None, radius=0.05)
T(s, 56, 390, 520, 22, "1 bit = 16 tick  (tick = 651 clk = 6.51 µs)", size=12, bold=True, color=TEAL2)
for k in range(17):
    xk = 70 + k * 31
    L(s, xk, 430, xk, 444 if k % 4 else 450, color=INK, lw=1.0, arrow=False)
L(s, 70, 444, 70 + 16 * 31, 444, color=INK, lw=1.0, arrow=False)
L(s, 70 + 16 * 31, 420, 70 + 16 * 31, 460, color=TEAL2, lw=2, arrow=False)
T(s, 70 + 16 * 31 - 140, 462, 150, 18, "16 번째 tick : 샘플", size=10, color=TEAL2, align=PP_ALIGN.RIGHT)
T(s, 66, 462, 200, 18, "이전 bit 가운데", size=10, color=GRAY)
T(s, 56, 490, 530, 40, "가운데에서 읽으므로 bit 경계가 ± 0.5 bit 안에서만 어긋나야 맞게 읽음 → baud 오차 허용 범위의 근거", size=11, color=INK)
rows = [["상태", "하는 일", "다음"],
        ["IDLE", "tick 마다 rx 확인 · rx_done = 0", "rx = 0 → START"],
        ["START", "rx = 0 인 동안 tick 8 개 · 도중 rx = 1 → IDLE", "cnt 7 → DATA"],
        ["DATA", "tick 16 개마다 rx 를 MSB 로 밀어 넣음 (LSB first)", "8 bit → STOP"],
        ["STOP", "tick 16 개 · rx 값 확인 없음", "rx_done = 1 → IDLE"]]
table(s, 620, 382, [80, 380, 140], rows, row_h=36, size=11, bold_first=True)
RR(s, 620, 572, 620, 78, fill=TEAL_L, line=None, radius=0.1,
   content=[[("근거  ", {"b": True, "c": TEAL2}), ("uart_rx.sv : START b_tick_cnt == 7 · DATA / STOP b_tick_cnt == 15 · STOP 에서 rx_done_next = 1", {"s": 11})]],
   size=12, align=PP_ALIGN.LEFT, margin=14)
RR(s, 40, 548, 560, 102, fill=WHITE, line=LINE, radius=0.08,
   content=[[("송신 uart_tx", {"b": True, "c": PURPLE})],
            [("tx_start 받은 clk 에 바로 tx = 0 → START · DATA · STOP 각 16 tick", {"s": 11})],
            [("tx_busy 는 tx_start 받은 clk 부터 1 → FIFO_TX 두 번 pop 방지", {"s": 11})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.1)
'''

# ---------------------------------------------------------------- UVM 연결 흐름 + 컴포넌트 6 장
SLIDE_UVM = r'''
s = slide("05  UVM Structure · 연결 – 정안성", "UVM 연결 — build 생성 · connect 포트 9 개 · run 시퀀스 시작",
          [[B("config_db"), N(" : top 이 interface 하나를 "), B("set(null, \"*\", \"uart_vif\")"), N(" → 모든 컴포넌트가 build_phase 에서 get")],
           [N("analysis port 4 개 × (scb · cov) = 8 연결 + driver ↔ sequencer 1 · "), B("test run_phase"), N(" : raise → seq.start → 2 frame drain → drop")]])
ph = [("build", "컴포넌트 create\nconfig_db get · port new"), ("connect", "port.connect 9 개"),
      ("end_of_elab", "topology · factory print"), ("run", "raise_objection\nseq.start(agt_rx.sqr)\n2 frame 대기 → drop"),
      ("extract", "cov : 남은 명령 확정"), ("check", "scb : tx 로 안 나온 frame"), ("report", "SCOREBOARD · COVERAGE 표")]
for i, (k, v) in enumerate(ph):
    yy = 170 + i * 68
    RR(s, 40, yy, 130, 54, fill=TEAL if k in ("build", "connect", "run") else WHITE, line=TEAL, lw=1.25, radius=0.15,
       content=(k if k == "end_of_elab" else k + "_phase"), size=11, bold=True, color=WHITE if k in ("build", "connect", "run") else TEAL, name="Arial", margin=2)
    T(s, 182, yy + 2, 330, 52, v.split("\n"), size=11, anchor=MSO_ANCHOR.MIDDLE, spacing=1.0)
    if i < len(ph) - 1:
        L(s, 105, yy + 54, 105, yy + 68, color=TEAL, lw=1.25)
rows = [["보내는 쪽 (port)", "받는 쪽 (imp / export)", "함수"],
        ["agt_rx.mon_rx.port", "scb.imp_rx · cov.imp_rx", "write_rx"],
        ["agt_tx.mon_tx.port", "scb.imp_tx · cov.imp_tx", "write_tx"],
        ["agt_cmd.mon_cmd.port", "scb.imp_cmd · cov.imp_cmd", "write_cmd"],
        ["agt_rx.drv.drv_port", "scb.imp_drv · cov.imp_drv", "write_drv"],
        ["drv.seq_item_port", "sqr.seq_item_export", "get_next_item"]]
st = {(i, j): {"f": "Arial"} for i in range(1, 6) for j in range(3)}
table(s, 540, 170, [230, 270, 200], rows, row_h=40, size=11, cell_style=st)
RR(s, 540, 424, 700, 108, fill=BG, line=None, radius=0.06,
   content=[[("imp 가 4 개인데 함수 이름이 다른 이유", {"b": True, "c": TEAL2, "s": 13})],
            [("uvm_analysis_imp_decl(_rx / _tx / _cmd / _drv) 매크로 → imp 마다 write_rx · write_tx · write_cmd · write_drv 로 이름이 갈림", {"s": 11})],
            [("한 컴포넌트가 여러 모니터를 받아도 어느 포트에서 온 값인지 구분", {"s": 11})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.1)
RR(s, 540, 548, 700, 102, fill=TEAL_L, line=None, radius=0.06,
   content=[[("objection · drain", {"b": True, "c": TEAL2, "s": 13})],
            [("seq.start 가 끝나도 마지막 byte 의 Echo 는 약 1 frame 뒤 → BAUD_TIME × 10 × 2 (2 frame) 기다린 뒤 drop", {"s": 11})],
            [("이게 없으면 마지막 1 byte 가 tx 로 나오기 전에 시뮬 종료 (rx 1000 / tx 999 로 확인)", {"s": 11, "c": GRAY})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.1)

# ---------------- seq_item
s = slide("05  UVM Structure · seq_item – 정안성", "uart_seq_item — byte 1 개 = UART frame 1 개, 보낼 값과 관측한 값을 같이 담음",
          [[B("rand 4 개"), N(" 는 시퀀스가 정함 (보낼 byte · 간격 · 오차 방향 · 오차 크기) · 나머지는 "), B("모니터가 채움", PURPLE), N(" (Echo · 측정 간격 · decoder 출력)")],
           [N("명령 정보 (명령 종류 · 오류 종류) 는 item 에 없음 → "), B("driver · monitor 는 명령 형식을 몰라도 됨"), N(" · 명령은 시퀀스가 가짐")]])
rows = [["필드", "타입", "채우는 쪽", "의미"],
        ["rx_data", "rand bit [7:0]", "sequence", "보낼 byte"],
        ["interval", "rand bit [7:0]", "sequence", "frame 앞 idle, 0 ~ 65 × 100 ns (10 clk)"],
        ["kind", "rand kind_e", "sequence", "NORMAL · FASTER (bit 짧게) · SLOWER (bit 길게)"],
        ["baud_x10", "rand int unsigned", "sequence", "오차 % × 10 → 0 ~ 100, 5 간격 = 0.5 % 단위"],
        ["tx_data", "logic [7:0]", "mon_tx", "Echo 로 나온 byte"],
        ["check_interval", "longint", "mon_rx", "측정한 frame 간격 (첫 frame −1)"],
        ["handshake · error · get ~ off_set", "logic × 8", "mon_cmd", "decoder 출력"]]
st = {(i, 0): {"f": "Arial", "b": True} for i in range(1, 8)}
for i in range(1, 8):
    st[(i, 1)] = {"f": "Arial"}
    st[(i, 2)] = {"c": TEAL2 if i <= 4 else PURPLE, "b": True}
table(s, 40, 170, [250, 150, 110, 400], rows, row_h=44, size=12, cell_style=st)
RR(s, 960, 170, 280, 352, fill=WHITE, line=TEAL2, lw=1.25, radius=0.05,
   content=[[("constraint", {"b": True, "c": TEAL2, "s": 14})],
            [("c_interval", {"b": True, "f": "Arial"})], [("interval 0 ~ 65", {"s": 11})],
            [("c_kind_baud", {"b": True, "f": "Arial"})], [("NORMAL 8 : FASTER 1 : SLOWER 1", {"s": 11})],
            [("c_baud_x10", {"b": True, "f": "Arial"})], [("0 ~ 100 · 5 의 배수", {"s": 11})],
            [("NORMAL → 0 · kind 먼저 결정", {"s": 11})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=16, spacing=1.15)
RR(s, 40, 540, 1200, 110, fill=BG, line=None, radius=0.06,
   content=[[("왜 baud_x10 (% × 10) 인가", {"b": True, "c": ORANGE, "s": 13})],
            [("rand 는 정수만 → 0.5 % 를 표현하려고 10 배 값으로 저장 · driver 에서 1 ∓ baud_x10 / 1000 으로 bit 폭 계산", {"s": 12})],
            [("21 단계 (0.0 ~ 10.0 %) 가 고르게 나오도록 '5 의 배수' 조건 → cg_baud 42 칸 (2 방향 × 21)", {"s": 12})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=16, spacing=1.15)

# ---------------- sequence
s = slide("05  UVM Structure · sequence – 정안성", "base_uart_seq — 명령을 byte 로 쪼개 보냄, 자식은 item_random() 만 바꿈",
          [[B("body()"), N(" : 명령마다 "), B("this.randomize()"), N(" → "), B("build_bytes()"), N(" 로 byte 큐 → byte 마다 새 item → "),
            B("item_random()", ORANGE), N(" → finish_item")],
           [N("명령 생성 코드는 한 곳 · burst · fast · slow 는 item 랜덤 조건 (kind · interval) 만 오버라이드")]])
steps = [("1", "this.randomize()", "명령 1 개 : cmd · 공백 · CR/LF · 오류 종류"), ("2", "build_bytes()", "명령 → byte 큐 (오류 종류대로 한 군데 수정)"),
         ("3", "create · start_item", "byte 마다 새 item (핸들 재사용 X)"), ("4", "item_random(item, byte)", "rx_data = byte · kind · 간격 랜덤"),
         ("5", "finish_item", "driver 가 frame 을 다 보내면 다음 byte")]
for i, (n, h, d) in enumerate(steps):
    yy = 170 + i * 72
    RR(s, 40, yy, 520, 60, fill=WHITE, line=LINE, radius=0.12)
    badge(s, 52, yy + 18, n)
    T(s, 88, yy + 4, 460, 54, [[(h, {"b": True, "f": "Arial"})], [(d, {"s": 11, "c": GRAY})]], size=13, anchor=MSO_ANCHOR.MIDDLE, spacing=1.0)
T(s, 40, 534, 520, 20, "자식 시퀀스 (item_random 만 다름)", size=12, bold=True, color=TEAL)
rows = [["시퀀스", "kind", "interval"], ["base_uart_seq", "seq_item 기본 분포 (8 : 1 : 1)", "0 ~ 65"],
        ["uart_burst_seq", "NORMAL", "0"], ["uart_fast_seq", "FASTER", "0 ~ 65"], ["uart_slow_seq", "SLOWER", "0 ~ 65"]]
table(s, 40, 558, [170, 250, 100], rows, row_h=19, size=10, bold_first=True)
T(s, 600, 168, 640, 22, "build_bytes() 예 : 글자 교체", size=13, bold=True, color=ORANGE)
ex = [("cmd = CMD_GET", "→ word = g e t"), ("err_kind = ERR_TYPO · err_pos = 1 · err_char = 'x'", "→ word = g x t"),
      ("'/' + word + (space_en ? ' ') + term (CR)", "→ / g x t SP CR"), ("byte 큐", "→ 2F 67 78 74 20 0D")]
for i, (a, b_) in enumerate(ex):
    yy = 196 + i * 34
    T(s, 600, yy, 400, 28, a, size=11, name="Arial")
    T(s, 1000, yy, 240, 28, b_, size=11, bold=True, color=ORANGE, name="Arial")
rows = [["constraint", "내용"],
        ["c_err_kind", "정상 70 · 나머지 9 종 합쳐서 30"],
        ["c_last", "마지막 명령 : CR/LF 누락 · 무작위 금지"],
        ["c_space", "공백 누락 ↔ space_en = 0"],
        ["c_term", "CR/LF 누락 → 없음, 그 외 CR 40 · LF 40 · CRLF 20"],
        ["c_err_pos", "명령어 글자 수 안 (추가는 맨 뒤 +1)"],
        ["c_err_char", "명령어에 없는 소문자 14 개 (c h i j k l p q r v w x y z)"],
        ["c_garbage", "무작위 1 ~ 7 byte"]]
st = {(i, 0): {"f": "Arial", "b": True} for i in range(1, 8)}
table(s, 600, 340, [140, 500], rows, row_h=38, size=11, cell_style=st, hdr=ORANGE)

# ---------------- driver
s = slide("05  UVM Structure · driver – 정안성", "uart_driver — interval 쉬고 10 bit frame, bit 폭은 kind · 오차로 결정",
          [[N("bit 폭 = "), B("BAUD_TIME × (1 ∓ baud_x10 / 1000)"), N(" (FASTER 는 −, SLOWER 는 +, NORMAL 은 × 1) · frame 시작은 "), B("negedge clk"), N(" 에 맞춤")],
           [B("drv_port.write", PURPLE), N(" 를 frame 시작 전에 → scb 가 DUT 출력보다 먼저 '이번 frame 이 오차 frame 인지' 앎 · 오차 frame 뒤 2 bit idle 로 재동기")]])
flow = [("preset", "i_rx = 1 · rst 2 clk"), ("get_next_item", "시퀀스에서 item"), ("idle", "interval × 10 clk 동안 i_rx = 1"),
        ("drv_port.write", "frame 정보 → scb · cov"), ("sender", "start · 8 bit (LSB) · stop"), ("guard", "오차 frame 이면 2 bit idle"),
        ("item_done", "DRV log 후 다음 item")]
for i, (h, d) in enumerate(flow):
    yy = 168 + i * 66
    RR(s, 40, yy, 420, 54, fill=PURPLE if h == "drv_port.write" else WHITE, line=PURPLE, lw=1.25, radius=0.15)
    T(s, 56, yy + 2, 400, 50, [[(h, {"b": True, "f": "Arial", "c": WHITE if h == "drv_port.write" else PURPLE})],
                               [(d, {"s": 11, "c": WHITE if h == "drv_port.write" else GRAY})]], size=13, anchor=MSO_ANCHOR.MIDDLE, spacing=1.0)
    if i < len(flow) - 1:
        L(s, 250, yy + 54, 250, yy + 66, color=PURPLE, lw=1.25)
T(s, 490, 168, 400, 22, "frame (예 : 0x2F '/')", size=13, bold=True, color=PURPLE)
seq = [("idle", None), ("S", 0), ("1", 1), ("1", 1), ("1", 1), ("1", 1), ("0", 0), ("1", 1), ("0", 0), ("0", 0), ("P", 1)]
x = 490
for nm, v in seq:
    w = 80 if nm == "idle" else 62
    R(s, x, 198, w, 34, fill=C("F2F2F2") if nm in ("idle", "S", "P") else WHITE, line=INK, lw=0.75, content=nm, size=11, name="Arial", margin=0)
    x += w
T(s, 490, 236, 750, 18, "LSB 먼저 : 0x2F = 0010 1111 → 1 1 1 1 0 1 0 0", size=10, color=GRAY, name="Arial")
rows = [["kind", "bit 폭 배율", "1 bit 예", "비고"],
        ["NORMAL", "1", "104,160 ns", "base 의 80 %"],
        ["FASTER", "1 − baud_x10 / 1000", "5.0 % → 98,952 ns", "bit 짧게 (빠른 PC)"],
        ["SLOWER", "1 + baud_x10 / 1000", "6.5 % → 110,930 ns", "bit 길게 (느린 PC)"]]
table(s, 490, 270, [130, 200, 200, 220], rows, row_h=40, size=12, bold_first=True)
RR(s, 490, 446, 750, 204, fill=BG, line=None, radius=0.05,
   content=[[("만들면서 정한 것", {"b": True, "c": PURPLE, "s": 13})],
            [("· frame 시작을 negedge 에 맞춤 → DUT 가 posedge 에서 읽을 때 race 없음", {})],
            [("· 1 단위 = 10 clk (100 ns) : interval 0 ~ 65 = 0 ~ 6.5 µs, 1 bit (104 µs) 보다 훨씬 짧은 간격 위주", {})],
            [("· 정수 나눗셈 함정 : BAUD_PERCENT / 100 → 0 이라 오차가 안 걸렸던 것을 /100.0 으로 수정", {})],
            [("· 오차 frame 뒤 2 bit idle : 앞 frame 어긋남이 다음 frame 으로 누적되지 않게 (frame 단위 측정)", {})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=16, spacing=1.15)

# ---------------- monitor
s = slide("05  UVM Structure · monitor – 정안성", "monitor 3 개 — rx · tx 는 bit 가운데에서, cmd 는 clk 마다 확인",
          [[B("mon_rx"), N(" : i_rx 하강 → 0.5 bit → 1 bit 간격 8 번 샘플 → 9.5 bit 에 write · "), B("mon_tx", PURPLE), N(" 는 mon_rx 상속 (o_tx 로 collector · run_phase 만 교체)")],
           [B("mon_cmd", ORANGE), N(" : negedge clk 마다 handshake | error 확인 → 1 clk 펄스 = write 1 번 · interval = start 간격 − 10 bit")]])
X0, BW = 60, 86
for i, b_ in enumerate(["S", "d0", "d1", "d2", "d3", "d4", "d5", "d6", "d7", "P"]):
    R(s, X0 + i * BW, 176, BW, 32, fill=C("F2F2F2") if b_ in ("S", "P") else WHITE, line=INK, lw=0.75, content=b_, size=11, name="Arial", margin=0)
    L(s, X0 + (i + 0.5) * BW, 210, X0 + (i + 0.5) * BW, 228, color=TEAL2, lw=1.5)
L(s, X0, 172, X0, 240, color=RED, lw=2, arrow=False)
T(s, X0 - 20, 240, 120, 18, "wait(!rx) 시작", size=9, color=RED)
T(s, X0 + 9.1 * BW, 240, 160, 18, "9.5 bit : write", size=9, color=TEAL2, bold=True)
T(s, X0 + 1.2 * BW, 232, 500, 18, "#(BAUD_TIME/2) 후 #(BAUD_TIME) 마다 샘플", size=9, color=GRAY)
cards = [("mon_rx  (uart_rx_monitor)", TEAL2, ["wait(!i_rx) → start 시각 저장", "check_interval = (지금 start − 이전 start − 10 bit) / 100 ns",
                                              "uart_collector : 0.5 bit 후 8 bit 샘플", "MON_RX log → port.write"]),
         ("mon_tx  (uart_tx_monitor)", PURPLE, ["extends uart_rx_monitor", "uart_collector · run_phase 오버라이드 → o_tx 를 봄",
                                               "tx_data 에 저장", "MON_TX log → port.write"]),
         ("mon_cmd  (uart_cmd_monitor)", ORANGE, ["@(negedge clk) 마다", "handshake | error 이면 item 생성",
                                                 "출력 8 개 (hs · err · 명령 6) 복사", "MON_CMD log → port.write"])]
for i, (h, col, items) in enumerate(cards):
    x = 40 + i * 406
    RR(s, x, 272, 390, 250, fill=WHITE, line=col, lw=1.5, radius=0.05)
    R(s, x, 272, 390, 38, fill=col, line=None, content=h, size=13, bold=True, color=WHITE, name="Arial")
    T(s, x + 16, 320, 360, 196, [[("· " + it, {})] for it in items], size=12, spacing=1.25)
RR(s, 40, 540, 1200, 110, fill=RED_L, line=RED, lw=1.0, radius=0.06,
   content=[[("한계 (트러블슈팅 ①)", {"b": True, "c": RED, "s": 13})],
            [("mon_rx 는 정상 속도 기준으로 샘플하고 9.5 bit 에서 바로 다음 start 를 기다림 → SLOWER frame 의 bit 7 (0) 을 start 로 착각", {"s": 12})],
            [("DUT 는 START 에서 0.5 bit 재확인으로 걸러냄 → TB 모니터에도 같은 재확인이 필요", {"s": 12})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=16, spacing=1.15)

# ---------------- scoreboard
s = slide("05  UVM Structure · scoreboard – 정안성", "uart_scb — imp 4 개로 받아 Echo · 오차 frame · 명령을 따로 판정",
          [[B("Echo"), N(" : drv_q (driver 가 보낸 값) 를 tx 순서대로 꺼내 비교 → NORMAL 은 pass / fail, 오차 frame 은 "), B("% 별 표", ORANGE)],
           [B("명령"), N(" : rx 바이트를 '/' 부터 모아 정답표와 비교 → pass / error_pass / fail · 오차 frame 이 섞인 run 은 명령 판정 생략")]])
for i, (nm, col, d) in enumerate([("imp_drv ← driver", PURPLE, "write_drv : drv_q 에 push (값 · kind · 오차)"),
                                  ("imp_tx ← mon_tx", PURPLE, "write_tx : drv_q pop ↔ tx_data 비교"),
                                  ("imp_rx ← mon_rx", TEAL2, "write_rx : '/' 부터 명령 큐 수집"),
                                  ("imp_cmd ← mon_cmd", ORANGE, "write_cmd : 명령 큐 판정 → 큐 비움")]):
    yy = 172 + i * 76
    RR(s, 40, yy, 220, 60, fill=col, line=None, radius=0.15, content=nm, size=12, bold=True, color=WHITE, name="Arial")
    L(s, 260, yy + 30, 300, yy + 30, color=col, lw=1.5)
    T(s, 306, yy + 14, 330, 34, d, size=12)
RR(s, 660, 172, 580, 140, fill=WHITE, line=PURPLE, lw=1.25, radius=0.06,
   content=[[("Echo 판정 (write_tx)", {"b": True, "c": PURPLE, "s": 13})],
            [("NORMAL frame → ", {}), ("SCB_LOOP", {"b": True, "f": "Arial"}), (" pass / fail (fail 은 uvm_error)", {})],
            [("오차 frame → ", {}), ("SCB_TOL", {"b": True, "f": "Arial"}), (" · tol_pass / tol_fail [방향][0 ~ 20]", {})],
            [("drv_q 가 비었는데 tx → unexpected fail", {"c": GRAY})]], size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.15)
RR(s, 660, 326, 580, 140, fill=WHITE, line=ORANGE, lw=1.25, radius=0.06,
   content=[[("명령 판정 (write_cmd)", {"b": True, "c": ORANGE, "s": 13})],
            [("큐 = '/' + 명령어 + ' ' + CR/LF → 정답표 6 종 중 찾기", {})],
            [("정상 + handshake + 같은 명령 → pass · 오류 + error → error_pass", {})],
            [("그 외 → command_fail + uvm_error (기대 · 실제 출력)", {"c": RED})]], size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.15)
rows = [["phase", "하는 일"], ["check_phase", "drv_q 에 남은 frame = tx 로 안 나옴 → NORMAL 은 error, 오차는 tol_fail"],
        ["report_phase", "LOOPBACK · COMMAND · DUT OUTPUT · TOLERANCE 표 출력"]]
table(s, 40, 490, [160, 440], rows, row_h=38, size=11, bold_first=True)
RR(s, 660, 480, 580, 170, fill=BG, line=None, radius=0.05,
   content=[[("기대값은 입력 쪽에서만", {"b": True, "c": TEAL2, "s": 13})],
            [("· Echo 기대값 = driver 값 (mon_rx 는 오차 frame 을 잘못 읽을 수 있음)", {})],
            [("· 명령 기대값 = rx 바이트 열 (DUT 출력으로 정답을 찾으면 DUT 오류가 정답에 섞임)", {})],
            [("· 초기 구현은 DUT 출력으로 찾아서, 정상 명령에 error 가 나도 pass 로 셌음", {"c": GRAY})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.15)

# ---------------- coverage
s = slide("05  UVM Structure · coverage – 정안성", "uart_cov — 6 그룹 sample, cg_err 는 명령이 끝난 뒤 확정",
          [[N("write_rx · write_tx · write_cmd · write_drv 안에서 바로 "), B("sample()"), N(" · covergroup 은 "), B("new() 안에서 생성"), N(" (build_phase 에서는 늦음)")],
           [B("cg_err", ORANGE), N(" : 끝난 명령을 대기 (pend) → DUT 결과는 몇 clk 뒤 도착 → "), B("다음 rx 바이트", ORANGE), N(" 가 올 때 결과와 같이 sample")]])
rows = [["covergroup", "sample 위치", "인자", "조건"],
        ["cg_interval", "write_rx", "check_interval", "첫 frame (−1) 제외"],
        ["cg_byte", "write_rx · write_tx", "rx_data · tx_data", "-"],
        ["cg_out", "write_cmd", "hs · err · 명령 6 bit", "-"],
        ["cg_cmd", "write_cmd", "valid · hs · 명령 · 공백 수 · 끝 byte", "-"],
        ["cg_err", "다음 rx 바이트 / extract_phase", "오류 종류 · 결과", "classify_cmd()"],
        ["cg_baud", "write_drv", "kind · baud_x10", "NORMAL 제외"]]
st = {(i, 0): {"f": "Arial", "b": True} for i in range(1, 7)}
st[(5, 0)] = {"f": "Arial", "b": True, "c": ORANGE}
table(s, 40, 170, [140, 270, 300, 190], rows, row_h=40, size=11, cell_style=st)
T(s, 40, 470, 600, 22, "cg_err 확정 시점 — /get SP CR 다음에 /mod …", size=13, bold=True, color=ORANGE)
seq = [("/", 0), ("g", 0), ("e", 0), ("t", 0), ("SP", 0), ("CR", 1), ("/", 2), ("m", 0)]
x = 40
for nm, k in seq:
    RR(s, x, 500, 52, 36, fill=ORANGE if k == 1 else (TEAL if k == 2 else WHITE), line=INK, lw=1.0, radius=0.12, content=nm,
       size=12, bold=True, color=WHITE if k else INK, name="Arial", margin=0)
    x += 58
T(s, 40, 544, 600, 100, [[("① CR", {"b": True, "c": ORANGE}), (" : 명령 끝 → pend 로 옮김 (아직 결과 없음)", {})],
                         [("② handshake", {"b": True, "c": TEAL2}), (" : 몇 clk 뒤 도착 → pend 결과 = handshake", {})],
                         [("③ 다음 '/'", {"b": True, "c": TEAL}), (" : 다음 바이트 도착 → classify 후 sample", {})]], size=12, spacing=1.2)
RR(s, 960, 170, 280, 320, fill=WHITE, line=LINE, radius=0.05,
   content=[[("x_kind_res 목표", {"b": True, "c": TEAL2, "s": 13})],
            [("정상 → handshake", {})], [("'/' 누락 → 출력 없음", {})], [("나머지 7 종 → error", {})],
            [("", {})], [("반대 조합 = DUT 버그", {"c": GRAY, "s": 11})], [("→ ignore_bins", {"c": GRAY, "s": 11})],
            [("(scb 가 fail 로 잡음)", {"c": GRAY, "s": 11})]], size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=16, spacing=1.15)
RR(s, 660, 504, 580, 146, fill=BG, line=None, radius=0.05,
   content=[[("만들면서 정한 것", {"b": True, "c": ORANGE, "s": 13})],
            [("· imp_decl 매크로는 scb 와 공유 (다시 선언하면 중복 정의)", {})],
            [("· 값은 write 안에서 바로 sample (모니터가 item 핸들 재사용)", {})],
            [("· digit bin 은 무작위 바이트에서만 맞음", {})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.15)
'''

# ---------------------------------------------------------------- 결과 : 실행 조건
SLIDE_RUN = r'''
s = slide("06  Simulation Result · 실행 조건 – 정안성", "실행 조건 — base_uart_test 1 회 : 명령 200 · frame 1,243 · 시뮬 1.354 s",
          [[B("sim -n base_uart_test"), N(" · 명령 200 · frame 1,243 = "), B("NORMAL 996", GREEN), N(" + "), B("FASTER 114", RED), N(" + "), B("SLOWER 133", PURPLE)],
           [N("오차 frame 이 섞인 run 이라 Echo · 허용 오차 · coverage 를 한 번에 확인 · 명령 판정은 NORMAL 전용 run (명령 200) 결과 사용")]])
rows = [["항목", "값"], ["test", "base_uart_test"], ["CMD_NUM", "200 명령"], ["frame", "1,243 (DRV)"],
        ["kind", "NORMAL 996 · FASTER 114 · SLOWER 133"], ["interval", "0 ~ 65 (× 100 ns) 랜덤"], ["baud_x10", "0 ~ 100 (0.5 % 단위)"],
        ["TOL_GUARD_BITS", "2 bit"], ["시뮬 시간", "1,353,902 µs (1.354 s)"], ["CPU 시간", "950.8 s"]]
table(s, 40, 170, [190, 400], rows, row_h=40, size=12, bold_first=True)
term(s, 650, 170, 590, 300, [
    [("$ sim -n base_uart_test", {"c": GOLD})],
    [("UVM_INFO @ 0.000 us: reporter [RNTST] Running test base_uart_test...", {})],
    "",
    [("$ grep -c \"kind=NORMAL\" sim.log", {"c": GOLD})], "996",
    [("$ grep -c \"kind=FASTER\" sim.log", {"c": GOLD})], "114",
    [("$ grep -c \"kind=SLOWER\" sim.log", {"c": GOLD})], "133",
    "",
    [("$ grep \"Time:\\|CPU Time\" sim.log", {"c": GOLD})],
    "Time: 1353902130000 ps",
    "CPU Time:    950.780 seconds"], size=11, title="terminal")
RR(s, 650, 486, 590, 164, fill=BG, line=None, radius=0.05,
   content=[[("테스트 목록", {"b": True, "c": TEAL2, "s": 13})],
            [("base_uart_test", {"b": True, "f": "Arial"}), ("  : 이번 run (NORMAL · FASTER · SLOWER 혼합)", {})],
            [("uart_burst_test", {"b": True, "f": "Arial"}), ("  : interval 0 연속 수신", {})],
            [("uart_fast_test · uart_slow_test", {"b": True, "f": "Arial"}), ("  : 한 방향 오차만", {})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.2)
'''

# ---------------------------------------------------------------- 결과 : DUT 출력 · Coverage report
SLIDE_OUT = r'''
s = slide("06  Simulation Result · DUT 출력 – 정안성", "DUT 출력 — handshake 94 · error 89, 명령 6 종 모두 handshake 관측",
          [[B("MON_CMD 183 줄"), N(" = handshake 94 + error 89 · 명령별 handshake 11 ~ 20 회 · "), B("handshake 와 error 동시 0 회")],
           [N("오류 종류 분류의 '무작위' 46 은 실제 무작위보다 많음 → 오차 frame 뒤 mon_rx 가 어긋나 바이트가 깨진 영향 (트러블슈팅 ①)")]])
cd = CategoryChartData()
cd.categories = ["/get", "/set", "/btn", "/mod", "/auto", "/off", "error"]
cd.add_series("횟수", [18, 11, 20, 16, 12, 17, 89])
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, px(40), px(166), px(600), px(330), cd)
ch = gf.chart
ch.has_legend = False
ch.has_title = True
ch.chart_title.text_frame.text = "decoder 출력 횟수 (scb DUT OUTPUT)"
for p_ in ch.chart_title.text_frame.paragraphs:
    for r_ in p_.runs:
        font(r_, 13, True, INK)
pl = ch.plots[0]
pl.gap_width = 60
pl.has_data_labels = True
pl.data_labels.font.size = Pt(11)
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
ser = pl.series[0]
ser.format.fill.solid()
ser.format.fill.fore_color.rgb = TEAL2
pt = ser.points[6]
pt.format.fill.solid()
pt.format.fill.fore_color.rgb = RED
ch.value_axis.visible = False
ch.value_axis.has_major_gridlines = False
ch.category_axis.tick_labels.font.size = Pt(11)
cd = CategoryChartData()
cats = ["정상", "'/' 누락", "글자 누락", "글자 추가", "글자 교체", "대문자", "공백 누락", "공백 2 개", "CR/LF 누락", "무작위"]
vals = [59, 3, 2, 1, 9, 1, 2, 7, 4, 46]
cd.categories = list(reversed(cats))
cd.add_series("관측", list(reversed(vals)))
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, px(660), px(166), px(580), px(330), cd)
ch = gf.chart
ch.has_legend = False
ch.has_title = True
ch.chart_title.text_frame.text = "수신 바이트 기준 오류 분류 (cg_err)"
for p_ in ch.chart_title.text_frame.paragraphs:
    for r_ in p_.runs:
        font(r_, 13, True, INK)
pl = ch.plots[0]
pl.gap_width = 40
pl.has_data_labels = True
pl.data_labels.font.size = Pt(10)
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
ser = pl.series[0]
ser.format.fill.solid()
ser.format.fill.fore_color.rgb = ORANGE
ch.value_axis.visible = False
ch.value_axis.has_major_gridlines = False
ch.category_axis.tick_labels.font.size = Pt(10)
term(s, 40, 510, 600, 140, [
    [("$ grep -A 8 \"\\[DUT OUTPUT\\]\" sim.log", {"c": GOLD})],
    " /off : 17   /auto : 12   /mod : 16",
    " /btn : 20   /set  : 11   /get : 18",
    [(" error : 89", {"c": C("FF8A80")})]], size=12, title="terminal")
RR(s, 660, 510, 580, 140, fill=RED_L, line=RED, lw=1.0, radius=0.06,
   content=[[("읽을 때 주의", {"b": True, "c": RED, "s": 13})],
            [("· 오류 분류는 mon_rx 바이트 기준 → 오차 frame 뒤 어긋난 바이트가 '무작위' 로 분류됨", {"s": 12})],
            [("· NORMAL 전용 run 에서는 '무작위' 3 (실제 무작위 명령 수와 비슷)", {"s": 12})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.15)

s = slide("06  Simulation Result · Coverage – 정안성", "Coverage — 6 그룹 모두 100 %, 오차 42 칸 (2 방향 × 21 단계) 까지 채움",
          [[B("cg_interval 66"), N(" · "), B("cg_byte 7"), N(" · "), B("cg_out 7"), N(" · "), B("cg_cmd (정상/오류 × 결과 · 명령 × CR/LF)"), N(" · "),
            B("cg_err 오류 10 × 결과"), N(" · "), B("cg_baud 42", ORANGE)],
           [N("명령 200 · frame 1,243 한 번으로 모든 bin 달성 (명령 5 개 run 에서는 interval 39 % · 명령×종단 25 % 였음)")]])
term(s, 40, 168, 620, 482, [
    [("$ grep -A 22 \"UART COVERAGE\" sim.log", {"c": GOLD})],
    "==================================================",
    "                 UART COVERAGE",
    "==================================================",
    " cg_interval (rx frame gap 0~65) : 100.00 %",
    " cg_byte  (rx/tx byte kind)      : 100.00 %",
    " cg_out   (DUT handshake/error)  : 100.00 %",
    " cg_cmd   (command level)        : 100.00 %",
    "   x_valid_result                : 100.00 %",
    "   x_cmd_term                    : 100.00 %",
    [(" cg_baud  (baud error dir x 0.5%): 100.00 %", {"c": C("FFE082")})],
    " cg_err   (error kind x result)  : 100.00 %",
    "   cp_kind                       : 100.00 %",
    "   x_kind_res                    : 100.00 %"], size=12, title="terminal  (sim.log)")
rows = [["covergroup", "bin 수", "의미", "결과"],
        ["cg_interval", "66", "frame 간격 0 ~ 6.5 µs 전부", "100 %"],
        ["cg_byte", "7", "명령에 쓰는 바이트 종류", "100 %"],
        ["cg_out", "7", "명령 6 handshake + error", "100 %"],
        ["cg_cmd", "coverpoint 5 · cross 2", "정상/오류 × 결과 · 명령 × 종단", "100 %"],
        ["cg_err", "10 · cross 9", "오류 종류마다 기대 결과", "100 %"],
        ["cg_baud", "2 × 21 = 42", "오차 방향 × 0.5 % 단계", "100 %"]]
st = {(i, 3): {"c": GREEN, "b": True} for i in range(1, 7)}
for i in range(1, 7):
    st[(i, 0)] = {"f": "Arial", "b": True}
table(s, 680, 168, [130, 140, 230, 60], rows, row_h=44, size=11, cell_style=st,
      aligns=[PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER])
RR(s, 680, 494, 560, 156, fill=BG, line=None, radius=0.05,
   content=[[("100 % 의 의미와 한계", {"b": True, "c": TEAL2, "s": 13})],
            [("· 계획한 bin 은 모두 한 번 이상 나옴", {})],
            [("· FIFO full · framing error 는 bin 자체가 없음 (계획 밖)", {})],
            [("· cg_err 값은 mon_rx 동기 이탈 영향 → '무작위' 가 많음", {"c": GRAY})]],
   size=12, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, margin=14, spacing=1.15)
'''
