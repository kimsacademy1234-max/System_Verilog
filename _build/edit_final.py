# 최종 손질 : TB 수정 후 숫자 반영 · 목차/섹션 표시 글자 키우기 · 쪽 번호
exec(open("/home/yns2027/System_Verilog/_build/v3_base.py", encoding="utf-8").read()
     .replace("v3_cur.pptx", "v3_cur5.pptx"))


def title_of(s):
    t = header_shape(s, 40, 42)
    return t.text_frame.text if t is not None else ""


def runs_replace(tf, old, new):
    hit = 0
    for p in tf.paragraphs:
        for r in p.runs:
            if old in r.text:
                r.text = r.text.replace(old, new)
                hit += 1
    return hit


def cell_replace(s, old, new):
    n = 0
    for sh in s.shapes:
        if sh.has_table:
            for row in sh.table.rows:
                for c in row.cells:
                    n += runs_replace(c.text_frame, old, new)
    return n


slides = list(prs.slides)

# ---------------------------------------------------------------- 1. Contents : 작은 설명 글자 키우기 + 내용 갱신
s = slides[1]
for sh in s.shapes:
    if not sh.has_text_frame:
        continue
    x, y = round(sh.left / 9525), round(sh.top / 9525)
    rs = [r for p in sh.text_frame.paragraphs for r in p.runs]
    if not rs or rs[0].font.size is None:
        continue
    if x == 600 and rs[0].font.size.pt == 11:          # 섹션 설명
        for r in rs:
            r.font.size = Pt(14)
        sh.top = px(y + 2)
        sh.height = px(26)
    elif x == 84 and rs[0].font.size.pt == 11:         # 왼쪽 DUT / TB / STIMULUS / RESULT 설명
        for r in rs:
            r.font.size = Pt(13)
        sh.width = px(400)
    elif x == 84 and rs[0].font.size.pt == 13:         # 왼쪽 항목 이름
        for r in rs:
            r.font.size = Pt(14)
for sh in s.shapes:
    if sh.has_text_frame:
        runs_replace(sh.text_frame, "실행 조건 · log ID · 명령 추적 · interval · DUT 출력 · coverage · 허용 오차",
                     "명령 판정 log · coverage · DUT 출력 · baud 허용 오차")
        runs_replace(sh.text_frame, "mon_rx 동기 이탈", "명령 판정 FAIL (TB 판독 순서) → 수정")

# ---------------------------------------------------------------- 2. 모든 장 섹션 표시 (왼쪽 위) 11 → 14
for s in slides:
    c = header_shape(s, 56, 19)
    if c is not None:
        for p in c.text_frame.paragraphs:
            for r in p.runs:
                r.font.size = Pt(14)
        c.top = px(16)
        c.height = px(24)
        c.width = px(900)
    for sh in s.shapes:                                  # 섹션 점 위치 맞춤
        if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE and at(sh, 40, 26, 2) and round(sh.width / 9525) == 9:
            sh.top = px(24)

# ---------------------------------------------------------------- 3. Verification Plan 숫자
s = [x for x in slides if title_of(x).strip() == "Verification Plan"][0]
assert cell_replace(s, "44 PASS", "40 PASS") == 1

# ---------------------------------------------------------------- 4. 결론 숫자
s = [x for x in slides if title_of(x).startswith("결론")][0]
assert cell_replace(s, "44 PASS", "40 PASS") == 1
assert cell_replace(s, "NORMAL run · fail 3 = TB", "TB 수정 후 fail 0") == 1
for sh in s.shapes:
    if sh.has_text_frame:
        runs_replace(sh.text_frame, "출력 누락 · '/' 누락까지 판정", "'/' 누락처럼 출력 없는 오류까지 판정")

# ---------------------------------------------------------------- 5. TS 적용 결과 타일
s = [x for x in slides if "해결 · 적용 결과" in title_of(x)][0]
for sh in list(s.shapes):
    if sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
        continue
    if sh.left >= px(655) and sh.top >= px(510) and sh.top < px(680):
        sh._element.getparent().remove(sh._element)
tiles = [("command_fail", "4", "0", RED), ("command_pass", "138", "142", TEAL2), ("UVM_ERROR", "4", "0", RED)]
RX, tw = 660, (580 - 20) / 3
for k, (lb, bf, af, col) in enumerate(tiles):
    x = RX + k * (tw + 10)
    RR(s, x, 514, tw, 138, fill=WHITE, line=LINE, lw=1, radius=0.06)
    T(s, x + 14, 522, tw - 24, 20, lb, size=12, bold=True, color=GRAY, name="Arial")
    T(s, x + 14, 552, 70, 16, "수정 전", size=10, color=GRAY)
    T(s, x + tw - 84, 552, 70, 16, "수정 후", size=10, color=GREEN, align=PP_ALIGN.RIGHT)
    T(s, x + 14, 572, 80, 44, bf, size=28 if len(bf) < 3 else 24, bold=True, color=col, name="Arial")
    T(s, x + tw / 2 - 14, 578, 28, 34, "→", size=22, bold=True, color=GRAY, align=PP_ALIGN.CENTER)
    T(s, x + tw - 94, 572, 80, 44, af, size=28 if len(af) < 3 else 24, bold=True, color=GREEN, name="Arial", align=PP_ALIGN.RIGHT)
    T(s, x + 14, 622, tw - 24, 18, "FAIL 4 건 → PASS" if k == 1 else ("TERM_MISS 다음 명령" if k == 0 else "TEST PASSED"),
      size=10, color=GRAY)

# ---------------------------------------------------------------- 6. 쪽 번호
for n, sl in enumerate(prs.slides, 1):
    sh = header_shape(sl, 1180, 688)
    if sh is not None:
        set_text(sh, f"{n:02d}")
prs.save(OUT)
print("saved", OUT, len(prs.slides))
