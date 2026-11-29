# coverage 장 : "무엇을 커버하나" 가 보이게 (질문 + bin 그림)
exec(open("/home/yns2027/System_Verilog/_build/v3_base.py", encoding="utf-8").read()
     .replace("v3_cur.pptx", "v3_cur2.pptx"))


def by_crumb(key):
    for s in prs.slides:
        c = header_shape(s, 56, 19)
        if c is not None and key in c.text_frame.text:
            return s
    raise ValueError(key)


def chip(s, x, y, w, text, col, fill, h=26, size=10):
    RR(s, x, y, w, h, fill=fill, line=None, radius=0.3, content=text, size=size, bold=True, color=col, name="Arial", margin=2)
    return x + w + 6


# ================================================================ uart_cov 장
s = by_crumb("05  UVM Structure · coverage")
clear(s, keep_pictures=False)
core(s, [[B("coverage"), N(" = 위험한 경우를 "), B("빠짐없이 만들어 봤나", ORANGE), N(" 체크리스트   ·   맞고 틀림은 scb 가 판정")],
         [N("입력 쪽 3 개 (간격 · 바이트 · baud 오차)  +  DUT 반응 쪽 3 개 (출력 · 명령 · 오류)")]])

rows = [
    ("cg_interval", "mon_rx", "frame 간격 0 ~ 6.5 µs 를\n전부 줘 봤나?", "66"),
    ("cg_byte", "mon_rx · mon_tx", "명령에 쓰는 바이트 종류가\n모두 지나갔나?", "7"),
    ("cg_baud", "driver", "빠름 / 느림 × 0 ~ 10 %\n전부 줘 봤나?", "42"),
    ("cg_out", "mon_cmd", "DUT 출력 7 개가\n모두 한 번씩 1 이 됐나?", "7"),
    ("cg_cmd", "mon_cmd + rx", "정상 / 오류 명령 · 명령 × 종단\n조합을 다 봤나?", "2 + 12"),
    ("cg_err", "rx 분류 + mon_cmd", "정상 + 오류 8 종에 DUT 가\n기대대로 반응했나?", "9"),
]
Y0, RH = 162, 76
for k, (nm, src, q, nb) in enumerate(rows):
    y = Y0 + k * RH
    inp = k < 3
    col = TEAL2 if inp else ORANGE
    lfill = TEAL_L if inp else ORANGE_L
    R(s, 40, y, 1200, RH - 6, fill=WHITE if k % 2 == 0 else C("FAFAFA"), line=C("E3E3E3"), lw=0.75)
    R(s, 40, y, 6, RH - 6, fill=col, line=None)
    T(s, 56, y + 10, 160, 24, nm, size=15, bold=True, color=col, name="Arial")
    T(s, 56, y + 38, 170, 18, "← " + src, size=10, color=GRAY)
    T(s, 226, y + 10, 300, 50, q.split("\n"), size=13, bold=False, color=INK, spacing=1.05)
    RR(s, 1170, y + 20, 60, 28, fill=col, line=None, radius=0.3, content=f"{nb}" if "+" in nb else f"{nb} bin", size=10, bold=True,
       color=WHITE, name="Arial", margin=0)
    bx, by = 540, y + 22
    if nm == "cg_interval":
        for i in range(66):
            R(s, bx + i * 9, by + 4, 8, 20, fill=col, line=None)
        T(s, bx - 2, by + 26, 60, 14, "0", size=8, color=GRAY, name="Arial")
        T(s, bx + 65 * 9 - 80, by + 26, 100, 14, "65  (× 100 ns)", size=8, color=GRAY, name="Arial")
    elif nm == "cg_byte":
        x = bx
        for t_, w_ in [("/", 36), ("CR", 40), ("LF", 40), ("SP", 40), ("a ~ z", 64), ("A ~ Z", 64), ("0 ~ 9", 64)]:
            x = chip(s, x, by, w_, t_, col, lfill)
        T(s, x + 6, by + 4, 120, 18, "rx · tx 양쪽", size=10, color=GRAY)
    elif nm == "cg_baud":
        for r_, (d, dc) in enumerate([("FASTER", RED), ("SLOWER", PURPLE)]):
            T(s, bx, by - 6 + r_ * 18, 56, 16, d, size=8, bold=True, color=dc, name="Arial")
            for i in range(21):
                R(s, bx + 58 + i * 24, by - 6 + r_ * 18, 22, 15, fill=dc, line=None)
        T(s, bx + 58, by + 30, 300, 14, "0 %   →   0.5 % 씩   →   10 %", size=8, color=GRAY, name="Arial")
    elif nm == "cg_out":
        x = bx
        for t_ in ["get", "set", "btn", "mod", "auto", "off"]:
            x = chip(s, x, by, 52, t_, WHITE, TEAL2)
        x = chip(s, x + 4, by, 60, "error", WHITE, RED)
        T(s, x + 6, by + 4, 150, 18, "(명령은 handshake 와 함께)", size=9, color=GRAY)
    elif nm == "cg_cmd":
        x = chip(s, bx, by - 8, 96, "정상 → hs", WHITE, GREEN, h=22, size=9)
        x = chip(s, x, by - 8, 96, "오류 → error", WHITE, RED, h=22, size=9)
        T(s, bx, by + 18, 200, 16, "명령 6 × CR / LF = 12", size=9, bold=True, color=INK)
        gx = bx + 210
        for c_, t_ in enumerate(["get", "set", "btn", "mod", "auto", "off"]):
            T(s, gx + 26 + c_ * 34, by - 12, 34, 12, t_, size=7, color=GRAY, name="Arial", align=PP_ALIGN.CENTER)
            for r_ in range(2):
                R(s, gx + 28 + c_ * 34, by + 2 + r_ * 16, 30, 14, fill=col, line=None)
        T(s, gx - 2, by, 28, 14, "CR", size=7, color=GRAY, name="Arial")
        T(s, gx - 2, by + 16, 28, 14, "LF", size=7, color=GRAY, name="Arial")
        x = gx + 250
        T(s, x, by - 8, 140, 16, "공백 개수", size=9, bold=True, color=INK)
        for t_ in ["0", "1", "2+"]:
            x = chip(s, x, by + 10, 30, t_, col, lfill, h=20, size=9)
    elif nm == "cg_err":
        x = chip(s, bx, by - 10, 120, "정상 → hs", WHITE, GREEN, h=20, size=9)
        x = chip(s, x, by - 10, 130, "'/' 누락 → 출력 없음", WHITE, GRAY, h=20, size=9)
        x = bx
        for t_ in ["글자 누락", "글자 추가", "글자 교체", "대문자", "공백 없음", "공백 2", "종단 누락"]:
            x = chip(s, x, by + 14, 62, t_, RED, RED_L, h=20, size=8)
        T(s, x, by + 16, 70, 16, "→ error", size=9, bold=True, color=RED)

T(s, 40, 622, 1200, 30,
  ["※ 기대 밖 조합 (정상 → error 등) 은 DUT 버그라 bin 에서 제외 (ignore_bins) → scb 가 FAIL 로 잡음 · "
   "cg_err 는 DUT 결과가 몇 clk 뒤 오므로 다음 rx 바이트에서 sample"], size=10, color=GRAY)

# ================================================================ Coverage 결과 장 : '의미' → '확인한 것'
s = by_crumb("06  Simulation Result · Coverage")
new = {"cg_interval": "간격 0 ~ 65 전부",
       "cg_byte": "/ · CR · LF · SP · 소/대문자 · 숫자",
       "cg_out": "명령 6 + error 모두 1 이 됨",
       "cg_cmd": "정상/오류 결과 · 명령×CR/LF",
       "cg_err": "정상 + 오류 8 종 기대 반응",
       "cg_baud": "빠름/느림 × 0.5 % 21 단계"}
for sh in s.shapes:
    if not sh.has_table:
        continue
    tb = sh.table
    for i in range(len(tb.rows)):
        key = tb.cell(i, 0).text_frame.text.strip()
        cell = tb.cell(i, 2)
        txt = "확인한 것" if i == 0 else new.get(key)
        if txt:
            r = cell.text_frame.paragraphs[0].runs
            r[0].text = txt
            for x in r[1:]:
                x._r.getparent().remove(x._r)

for n, sl in enumerate(prs.slides, 1):
    sh = header_shape(sl, 1180, 688)
    if sh is not None:
        set_text(sh, f"{n:02d}")
prs.save(OUT)
print("saved", OUT, len(prs.slides))
