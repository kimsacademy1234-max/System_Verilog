# v20 사용자 저장본(66장) + 2026-12-14 피드백 -> 새 v20
# python3 final.py v20_before_feedback.pptx out.pptx     (디자인 부분은 simple.py 를 그대로 가져다 씀)
import sys, uuid
_s = open('simple.py', encoding='utf8').read()
M = '# ---------------------------------------------------------------- '
p1, rest = _s.split(M + '2. 머리말\n')
p2, rest = rest.split('def head(i):\n')
p3 = rest[rest.index('def wipe(sl):'):rest.index(M + '4. 목차')]
p1 = p1.replace("tb = next(x for x in S[2].shapes", "tb = next(x for x in S[2].shapes")
exec(p1 + p2 + p3)

RED, BLU, GRN, ORG, PUR, PNK, TEAL = 'DC2626', '2563EB', '059669', 'D97706', '7C3AED', 'DB2777', '0891B2'
TR, TB_, TG, TO, TP = 'FEE2E2', 'DBEAFE', 'D1FAE5', 'FEF3C7', 'EDE9FE'
INK2 = '222222'
new = {}


def N(key):
    new[key] = prs.slides.add_slide(BLANK)
    return new[key]


# 소목차 이름, 첫 장 (숫자 = v20 에서의 장 번호, 글자 = 새로 만든 장)
SEC = [(1, 'RV32I CPU 스펙', '스펙', 3, []),
       (2, '메모리 할당', '메모리 할당', 'seg', [('영역과 배치 이유', 'seg'), ('예시', 'ex')]),
       (3, '명령어 타입별 동작', '타입별 동작', 'imm',
        [('imm 범위 · 쓰임', 'imm'), ('경계값 기준', 6), ('R', 7), ('I', 9), ('IL', 11), ('S', 13), ('B', 15), ('JAL', 17), ('JALR', 19), ('LUI', 21),
         ('AUIPC', 23), ('LUI · AUIPC 조합', 'combo')]),
       (4, 'func.c 전체 동작', 'func.c 동작', 25,
        [('main 진입', 25), ('bubble_sort 호출', 30), ('안쪽 루프', 40), ('swap', 45), ('바깥 루프 · 종료', 57)]),
       (5, '결론과 고찰', '결론 · 고찰', 65, [('결론', 65), ('합성 문제와 해결', 'syn'), ('고찰', 66)]),
       ('A', '부록', '부록', 'a1', [('타입별 imm 배치', 'a1'), ('B · J 배치 유도', 'a2'), ('MUX 입력과 합성', 'a3')])]
CS = 17                                                             # 결론 글자 크기


def concl(sl, lab, body):
    return [A(lab + '   ', CS, b=True), A(body, CS, INK2)]


def strip(sl, n, extra, q=None):
    """맨 위 작은 목차 줄. q = 기존 도형 (있으면 id 를 살려 다시 씀)"""
    q = q or {}
    for m, _full, short, p, _ in SEC:
        key = f'!!nav{m}'
        x = 0.4 + (len(SEC) if m == 'A' else m) * 1.25 - 1.25
        runs = [A(short if m == 'A' else f'{m}  {short}', 10, K if m == n else G2, m == n)]
        if key in q:
            clear(sl, q[key])
            o = retext(sl, q[key], x, 0.06, 1.23, 0.2, runs)
        else:
            o = box(sl, x, 0.06, 1.23, 0.2, [runs], margin=0)
            o.name = key
        links.append((o, p))
    if '!!navpage' in q:
        o = q['!!navpage']
        fld = copy.deepcopy(next(o._element.iter(qn('a:fld'))))
        retext(sl, o, 12.33, 0.06, 0.6, 0.2, [A('0', 10, K, True)], 'r')
    else:
        fld = etree.fromstring('<a:fld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}" type="slidenum"><a:rPr/><a:t>0</a:t></a:fld>')
        o = box(sl, 12.33, 0.06, 0.6, 0.2, [[A('0', 10, K, True)]], align='r', margin=0)
        o.name = '!!navpage'
    r = next(o._element.iter(qn('a:r')))
    fld.replace(fld.find(qn('a:rPr')), copy.deepcopy(r.find(qn('a:rPr'))))
    r.getparent().replace(r, fld)
    if extra:
        box(sl, 8.2, 0.06, 4.1, 0.2, [[A(extra, 10, G2)]], align='r', margin=0).name = '!!navsub'


def nw(no):
    return 0.42 if '-' not in no else 0.78 if len(no) == 3 else 0.95


def where(i):
    n, _f, _s, _p, subs = next(z for z in SEC if z[0] == (3 if i < 25 else 4))
    k = max(j for j, (_, p) in enumerate(subs) if isinstance(p, int) and p <= i)
    return n, k + 1, subs[k][0]


def head_old(i, c_new):
    """기존 장 : 도형 id 와 이름을 그대로 두고 글자·모양만 바꾼다 (애니메이션·Morph 보존)"""
    sl = S[i - 1]
    q = {x.name: x for x in sl.shapes if x.name.startswith('!!nav')}
    n, k, nm_ = where(i)
    old = next(q[f'!!nav{m}'].text_frame.text for m in range(1, 6) if '›' in q[f'!!nav{m}'].text_frame.text).split('›')
    kind = old[2].strip() if len(old) > 2 else ''
    strip(sl, n, nm_ + (f'  ·  {kind}' if kind else ''), q)
    at = {(round(x.top / IN, 2), round(x.width / IN, 2)): x for x in sl.shapes if x.has_text_frame and round(x.left / IN, 2) in (0.4, 1.24)}
    t, c = at[(0.31, 11.7)], at[(0.78, 12.5)]
    no = f'{n}-{k}'
    w = nw(no)
    retext(sl, q['!!navno'], 0.4, 0.29, w, 0.48, [A(no, 24, G2, font=BLK)])
    big, small = split(t.text_frame.text)
    retext(sl, t, 0.4 + w, 0.29, 12.53 - w, 0.48, [A(big, 24, font=BLK)] + ([A('     ' + small, 14, G1)] if small else []))
    rule(sl, 0.4, 0.8, 12.53).name = '!!navrule'
    retext(sl, c, 0.4, 0.83, 12.53, 0.36, concl(sl, '결론', c_new))


def head(sl, n, k, big, small, c, lab='결론', extra=None):
    """새 장"""
    subs = next(z for z in SEC if z[0] == n)[4]
    strip(sl, n, extra if extra is not None else subs[k - 1][0] if k else '')
    no = f'{n}-{k}' if k else f'{n}'
    w = nw(no)
    box(sl, 0.4, 0.29, w, 0.48, [[A(no, 24, G2, font=BLK)]], margin=0).name = '!!navno'
    text(sl, 0.4 + w, 0.29, 12.53 - w, 0.48, [[A(big, 24, font=BLK)] + ([A('     ' + small, 14, G1)] if small else [])])
    rule(sl, 0.4, 0.8, 12.53).name = '!!navrule'
    text(sl, 0.4, 0.83, 12.53, 0.36, [concl(sl, lab, c)])


def H(sl, x, y, w, t, sub='', z=15):
    """소제목 + 선"""
    text(sl, x, y, w, 0.34, [[A(t, z, b=True)] + ([A('    ' + sub, 11, '6B6B6B')] if sub else [])])
    rule(sl, x, y + 0.37, w, K, 0.75)


def table(sl, x, y, ws, rows, hs, z=12, head_=True, align=None, fills=None):
    """rows 의 칸 = 글자 또는 [[(글자, 속성)...] 줄...]"""
    hs = hs if isinstance(hs, list) else [hs] * len(rows)
    gf = sl.shapes.add_table(len(rows), len(ws), int(x * IN), int(y * IN), int(sum(ws) * IN), int(sum(hs) * IN))
    t = gf.table
    pr = gf._element.graphic.graphicData.tbl.tblPr
    for a in list(pr.attrib):
        del pr.attrib[a]
    sid = pr.find(qn('a:tableStyleId'))
    if sid is not None:
        sid.text = '{2D5ABB26-0587-4C30-8999-92F81FD0307C}'          # 스타일 없음
    for j, w in enumerate(ws):
        t.columns[j].width = int(w * IN)
    for i, r in enumerate(rows):
        t.rows[i].height = int(hs[i] * IN)
        hd = head_ and i == 0
        for j, v in enumerate(r):
            c = t.cell(i, j)
            c.margin_left = c.margin_right = int(0.08 * IN)
            c.margin_top = c.margin_bottom = int(0.02 * IN)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            lines = v if isinstance(v, list) else [[A(v, z, 'FFFFFF' if hd else INK2, hd)]]
            f = 'FFFFFF' if not hd else '111111'
            if not hd and fills and fills.get((i, j), fills.get((i, None))):
                f = fills.get((i, j), fills.get((i, None)))
            c.fill.solid()
            c.fill.fore_color.rgb = rgb(f)
            for m, ln in enumerate(lines):
                p = c.text_frame.paragraphs[0] if m == 0 else c.text_frame.add_paragraph()
                al = 'c' if hd else (align or 'c' * len(ws))[j]
                p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[al]
                for s, o in (ln if isinstance(ln, list) else [A(ln, z, INK2)]):
                    ru = p.add_run()
                    ru.text = s
                    ru.font.size, ru.font.bold, ru.font.name = Pt(o['size']), o['bold'], o['font']
                    ru.font.color.rgb = rgb(o['color'])
                    e = etree.SubElement(ru._r.get_or_add_rPr(), qn('a:ea'))
                    e.set('typeface', KR if o['font'] == MONO else o['font'])
            tc = c._tc.get_or_add_tcPr()
            for k, side in enumerate(('a:lnL', 'a:lnR', 'a:lnT', 'a:lnB')):
                ln = etree.fromstring(f'<{side} xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" w="{0 if k < 2 else 6350}">'
                                      + ('<a:noFill/>' if k < 2 else '<a:solidFill><a:srgbClr val="D9D9D9"/></a:solidFill>') + f'</{side}>')
                tc.insert(k, ln)
    return gf


def C(t, z=12, c=INK2, b=False):
    return A(t, z, c, b, font=MONO)


exec(_b[_b.index('# ---------------- animation'):_b.index('# ---------------- shared')])

# ================================================================ 결론 문장 (명사형)
R = lambda a, b, t: {i: t for i in range(a, b + 1)}
CON = {6: '값이 1만 달라져도 결과의 성질이 바뀌는 지점을 선정, 적은 케이스로 오류가 잦은 곳 확인',
       7: 'rs1과 rs2를 ALU로 연산해 rd에 저장, 연산 종류는 funct7[5]와 funct3가 결정',
       8: '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 일치',
       9: 'R-Type과 같은 ALU 연산, rs2 대신 부호 확장한 imm 사용 (alu_src = 1)',
       10: 'imm 12 bit의 양 끝 0x7FF와 0x800에서 부호 확장 결과가 반대',
       11: 'ALU가 주소 rs1 + imm을 계산, 메모리에서 읽은 drdata를 rd에 저장 (wb_src = 1)',
       12: '부호 bit가 1이 되는 0x80과 0x8000에서 부호 확장과 0 확장의 결과가 다름',
       13: '주소 rs1 + imm에 rs2 값을 저장, rd가 없으므로 register 쓰기 없음 (write_en = 0)',
       14: '저장 크기를 1 넘긴 값은 윗 bit를 버림, RAM 양 끝 주소에도 정확히 저장',
       15: 'ALU가 rs1과 rs2를 비교, 참이면 PC + imm, 거짓이면 PC + 4로 이동',
       16: '같은 두 값이라도 signed와 unsigned 비교에서 분기 방향이 반대',
       17: '조건 없이 PC + imm으로 점프, 돌아올 주소 PC + 4를 rd에 저장 (wb_src = 4)',
       18: 'ROM 끝 0x320까지 앞으로, 다시 0x008까지 뒤로 점프해도 목적지 일치',
       19: '점프 주소를 register에서 가져옴 : PC = (rs1 + imm) & ~1, 함수 복귀(ret)에 사용',
       20: '홀수 주소 0x00D를 넣어도 bit 0을 지워 0x00C로 점프',
       21: 'imm을 왼쪽으로 12 bit 옮겨 그대로 rd에 저장, ALU와 메모리는 거치지 않음 (wb_src = 2)',
       22: 'LUI는 imm을 상위 20 bit에 저장, 하위 12 bit는 ADDI로 더해 32 bit 상수 완성',
       23: '현재 PC + (imm << 12)를 rd에 저장만 하고, 점프나 메모리 접근은 다음 명령이 담당 (wb_src = 3)',
       24: 'imm 20 bit의 양 끝과 부호 경계에서 PC + (imm << 12) 계산 결과가 모두 일치',
       25: 'sp를 48 byte 내려 main frame 생성, s0 기준 음수 offset으로 data[6] · lui를 0 초기화 후 값 저장',
       **R(26, 29, 'sp를 48 byte 내려 frame 생성, data[0~5]를 0으로 지운 뒤 5 · 3 · 1 · 2 · 4를 메모리에 저장'),
       30: 'a0 · a1에 인자를 싣고 jal로 점프, sp를 48 byte 더 내려 main frame 아래에 bubble frame 생성',
       31: 'j = 0을 M[188]에 저장하고 조건 검사(0x130)로 점프, j < num-1이 참이라 i = 0을 M[184]에 저장',
       **R(32, 39, 'ra · s0와 인자 212 · 5를 bubble frame에 저장, j = 0 · i = 0 저장 후 안쪽 루프 진입'),
       40: 'i < num-1-j 검사 후 arr[i] · arr[i+1]을 읽어 비교, 5 ≥ 3이라 swap 없이 i++',
       **R(41, 42, 'arr[0] = 5와 arr[1] = 3을 비교, 5 ≥ 3이라 swap을 건너뛰고 i = 1만 저장'),
       43: 'arr[i] < arr[i+1]인 i = 2, 3에서만 swap 호출, 가장 작은 1이 맨 뒤로 이동',
       44: 'swap 4번으로 {5,3,1,2,4} → {5,4,3,2,1} 내림차순 정렬 완료, main 복귀 후 lui 저장',
       45: '&arr[2] · &arr[3]을 a0 · a1로 전달, swap frame에서 그 주소로 main의 data[2] · data[3]을 직접 교환',
       **R(46, 53, '값이 아닌 주소 220 · 224를 전달했기 때문에, swap이 main의 data[2] · data[3]을 직접 1 ↔ 2로 교환'),
       54: '백업한 ra · s0 복원, sp를 48 byte 올려 swap frame 해제, ret으로 0x100(i++)에 복귀',
       **R(55, 56, 'swap frame에서 ra · s0 복원, sp를 올려 0x100으로 복귀한 뒤 i = 3 저장'),
       57: 'i = 4에서 안쪽 루프 종료, j++ (j = 1) 후 j < num-1이 참이라 i = 0으로 다시 안쪽 루프',
       **R(58, 61, 'i = 4에서 안쪽 루프 종료 후 j = 1 저장, 1 < 4가 참이라 i = 0부터 반복'),
       62: 'j = 4에서 루프 종료, ra · s0 복원 후 main(0x68)으로 복귀, lui = 0x12345678 저장 후 while(1)',
       **R(63, 64, 'ra · s0를 복원해 main(0x68)으로 복귀, 정렬이 끝난 배열 옆에 lui = 0x12345678 저장')}
assert set(CON) == set(range(6, 65))
for i, t in CON.items():
    head_old(i, t)


def swaptext(sl, a, b):
    """한 run 안의 글자만 바꾼다"""
    r = [r for x in sl.shapes if x.has_text_frame for p in x.text_frame.paragraphs for r in p.runs if a in r.text]
    assert len(r) == 1, (a, len(r))
    r[0].text = r[0].text.replace(a, b)


swaptext(S[5], '그만큼 점프할 수 없어 ROM 양 끝과 음수 offset으로 대신했다', '그만큼 점프 불가, ROM 양 끝과 음수 offset으로 대체')


# ================================================================ 1 스펙 + 합성하면 생기는 메모리
def SPEC(sl):
    wipe(sl)
    head(sl, 1, None, 'RV32I CPU 스펙', '', '명령 37개를 1 cycle에 하나씩 실행, 지금 메모리는 BRAM이 아닌 LUT와 flip-flop으로 합성', extra='')
    H(sl, 0.4, 1.32, 4.75, '하드웨어 사양')
    L = lambda t: [[A(t, 12.5, K, True)]]
    table(sl, 0.4, 1.78, [1.35, 3.4], [
        [L('ISA'), [[A('RV32I 37 / 40개', 12.5, INK2)], [A('R 10 · I 9 · IL 5 · S 3 · B 6 · J 2 · U 2', 10.5, '6B6B6B')]]],
        [L('구조'), 'Single-cycle, CPI = 1'],
        [L('데이터 폭'), '32 bit, little-endian'],
        [L('Register file'), '32 bit × 32개, 읽기 2 · 쓰기 1 port'],
        [L('PC'), '비동기 reset → 0x0'],
        [L('미구현'), [[A('FENCE · ECALL · EBREAK', 12, '6B6B6B')], [A('CSR, interrupt, misalign 검사', 10.5, '6B6B6B')]]]],
        [0.56, 0.42, 0.42, 0.42, 0.42, 0.56], z=12.5, head_=False, align='ll')
    H(sl, 0.4, 4.86, 4.75, '합성 후 LUT 사용량', '11,492개 중')
    w = 4.75 * 10669 / 11492
    box(sl, 0.4, 5.42, w, 0.62, [[A('Data memory  10,669', 14, 'FFFFFF', True), A('    93%', 14, 'FFFFFF', True)]], fill=K, align='c')
    box(sl, 0.4 + w, 5.42, 4.75 - w, 0.62, '', fill='BFBFBF')
    text(sl, 0.4, 6.1, 4.75, 0.3, [[A('나머지 : CPU 765 · Instruction memory 58', 11, '6B6B6B')]], align='r')
    text(sl, 0.4, 6.5, 4.75, 0.5, [[A('최장 경로 14.8 ns (lw)', 12.5, K, True), A('   합성 직후 추정값', 11, '6B6B6B')]])

    X = 5.55
    H(sl, X, 1.32, 7.38, '합성하면 생기는 메모리', 'Basys3 (XC7A35T) · Vivado 2020.2 · func.c ROM')
    B = lambda t, c=K: [[A(t, 12.5, c, True)]]
    two = lambda a, b, c=K: [[A(a, 12.5, c, True)], [A(b, 10.5, '6B6B6B')]]
    table(sl, X, 1.78, [1.3, 3.04, 3.04], [
        ['', 'Instruction memory', 'Data memory'],
        [B('RTL'), two('32 bit × 201 = 804 byte', '읽기 전용'), two('8 bit × 256 = 256 byte', '쓰기 : clk 상승 에지, 최대 4 byte')],
        [B('읽기 방식'), two('조합 읽기', '같은 cycle에 명령 출력'), two('조합 읽기', '같은 cycle에 load 완료')],
        [B('FPGA 결과'), two('LUT ROM', 'LUT 58개', RED), two('Flip-flop', 'FF 2,048개 + LUT 10,669개', RED)],
        [B('BRAM'), two('0개', 'BRAM은 clock에 맞춘 읽기만 지원'), two('0개', '조합 읽기 + 한 번에 주소 4곳 쓰기')],
        [B('BRAM 전환'), two('읽기 register 추가', 'RTL 수정 → RAMB18 1개', BLU), two('32 bit × 64 + byte enable', '읽기 register 추가 → RAMB18 1개', BLU)],
        [B('ASIC SoC'), two('Mask ROM · Flash', '또는 boot 때 SRAM으로 복사'), two('SRAM macro', 'Memory compiler로 생성')]],
        [0.38] + [0.585] * 6, align='lcc', fills={(3, None): 'FEF2F2', (5, None): 'EFF6FF'})
    box(sl, X, 5.86, 7.38, 1.12, '', fill=CARD)
    text(sl, X + 0.2, 5.86, 7.0, 1.12, [[A('BRAM', 13, K, True), A('   FPGA 안에 미리 만들어진 SRAM block', 12.5, INK2)],
                                       [A('SRAM macro', 13, K, True), A('   ASIC에서 필요한 크기로 만들어 넣는 SRAM', 12.5, INK2)],
                                       [A('동기 읽기는 값이 1 cycle 늦음 → single-cycle 대신 pipeline 구조 필요', 12.5, BLU, True)]])


# ================================================================ 2-1 표준 배치와 이유
SEGC = {'Stack': (RED, TR), 'Heap': (BLU, TB_), '.bss': (GRN, TG), '.data': (ORG, TO), '.rodata': (PUR, TP), '.text': ('6B6B6B', 'E5E5E5')}


def SEGMENT():
    sl = N('seg')
    head(sl, 2, 1, '메모리 영역과 배치 이유', 'C 프로그램의 표준 배치', '크기가 고정된 영역은 낮은 주소, 실행 중 변하는 Stack · Heap은 빈 공간의 양 끝에 배치')
    H(sl, 0.4, 1.32, 8.45, '영역별 저장 내용')
    for x, w, t in ((2.95, 4.0, '저장하는 것'), (6.95, 1.0, '수명'), (7.95, 0.9, '크기')):
        text(sl, x, 1.72, w, 0.26, [[A(t, 11, '6B6B6B', True)]])
    rows = [('Stack', 0.86, '자동 할당', '지역 변수, 복귀 주소(ra), 저장한 register', '함수를 호출할 때마다 frame 하나씩 쌓임', '호출 ~ return', '변함'),
            (None, 0.72, '', '', '', '', ''),
            ('Heap', 0.86, '동적 할당', '실행 중에 크기나 수명이 정해지는 데이터', '크기가 입력에 따라 다른 배열, linked list, tree', '할당 ~ 해제', '변함'),
            ('.bss', 0.64, '정적 할당', '초기값이 없거나 0인 전역 · static 변수', '실행 파일에는 크기만 기록, 시작할 때 0으로 채움', '시작 ~ 종료', '고정'),
            ('.data', 0.64, '정적 할당', '0이 아닌 초기값이 있는 전역 · static 변수', '초기값은 ROM에 보관, 시작할 때 RAM으로 복사', '시작 ~ 종료', '고정'),
            ('.rodata', 0.64, '읽기 전용', 'const 전역 상수, 문자열 literal', '값이 바뀌지 않아 ROM에 둘 수 있음', '시작 ~ 종료', '고정'),
            ('.text', 0.64, '읽기 · 실행', '기계어 명령', 'PC가 가리키는 영역', '시작 ~ 종료', '고정')]
    y = 1.99
    pos = {}
    for nme, h, kind, a, b, life, size in rows:
        pos[nme or 'free'] = (y, h)
        if nme is None:
            box(sl, 1.0, y, 1.75, h, '', line='9A9A9A', dash='dash')
            text(sl, 1.5, y, 1.25, h, [[A('빈 공간', 12, '6B6B6B')]])
            arrow(sl, 1.24, y + 0.02, 1.24, y + h * 0.46, RED, 2.25)
            arrow(sl, 1.4, y + h - 0.02, 1.4, y + h * 0.54, BLU, 2.25)
            text(sl, 2.95, y, 5.9, h, [[A('Stack은 아래로, Heap은 위로', 12.5, K, True), A('  →  남은 공간을 함께 사용', 12.5, INK2)]])
        else:
            c, t = SEGC[nme]
            box(sl, 1.0, y, 1.75, h, [[A(nme, 16, c, True)], [A(kind, 10, '6B6B6B')]], fill=t, line=c, lw=1.25, align='c', margin=0)
            text(sl, 2.95, y, 4.0, h, [[A(a, 12.5, K, True)], [A(b, 10.5, '6B6B6B')]])
            text(sl, 6.95, y, 1.0, h, [[A(life, 11, INK2)]])
            text(sl, 7.95, y, 0.9, h, [[A('실행 중 ' + size if size == '변함' else size, 11, RED if size == '변함' else INK2, size == '변함')]])
        rule(sl, 2.95, y + h, 5.9, 'D9D9D9', 0.5)
        y += h
    text(sl, 0.4, 1.97, 0.56, 0.4, [[A('높은', 10, '6B6B6B')], [A('주소', 10, '6B6B6B')]])
    text(sl, 0.4, y - 0.4, 0.56, 0.4, [[A('낮은', 10, '6B6B6B')], [A('주소', 10, '6B6B6B')]])

    X, W = 9.2, 3.73
    H(sl, X, 1.32, W, '왜 이렇게 배치하나')
    an = Anim()

    def card(y, h, n, t, lines, extra=()):
        q = [box(sl, X, y, W, h, '', fill=CARD), box(sl, X + 0.12, y + 0.12, 0.3, 0.3, [[A(str(n), 12, 'FFFFFF', True)]], fill=K, align='c', margin=0, shape=OV),
             text(sl, X + 0.52, y + 0.09, W - 0.6, 0.36, [[A(t, 13.5, b=True)]]),
             text(sl, X + 0.52, y + 0.46, W - 0.62, 0.25 * len(lines), [[A(v, 11.5, INK2)] for v in lines], anchor='t')]
        return q + list(extra)

    def ring(a, b, col):
        (y0, _), (y1, h1) = pos[a], pos[b]
        return box(sl, 0.94, y0 - 0.02, 1.87, y1 + h1 - y0 + 0.04, '', line=col, lw=3)
    q1 = card(1.82, 1.06, 1, '크기가 고정된 영역은 아래에 차례로', ['link 때 크기가 정해져 빈틈없이 배치 가능', '남은 공간 전체를 Stack · Heap이 사용']) + [ring('.bss', '.text', K)]
    an.click(q1)
    # 고정 경계와 공유 비교
    y = 2.98
    q2 = card(y, 2.5, 2, 'Stack과 Heap은 서로 마주 보게', ['실행 전에는 어느 쪽이 커질지 알 수 없음'])
    bx, bw, hh, by = X + 0.52, 1.3, 1.1, y + 1.02
    q2 += [text(sl, bx, by - 0.26, bw, 0.24, [[A('경계를 고정', 10.5, '6B6B6B', True)]], align='c'),
           box(sl, bx, by, bw, hh / 2, '', line='6B6B6B'), box(sl, bx, by, bw, 0.18, [[A('Stack', 9, 'FFFFFF', True)]], fill=RED, align='c', margin=0),
           box(sl, bx, by + hh / 2, bw, hh / 2, [[A('Heap 부족', 10, 'FFFFFF', True)]], fill=BLU, line='6B6B6B', align='c', margin=0),
           text(sl, bx - 0.2, by + hh + 0.03, bw + 0.4, 0.24, [[A('Stack이 남아도 실패', 9.5, RED, True)]], align='c')]
    b2 = bx + 1.75
    q2 += [text(sl, b2, by - 0.26, bw, 0.24, [[A('빈 공간을 공유', 10.5, '6B6B6B', True)]], align='c'),
           box(sl, b2, by, bw, hh, '', line='6B6B6B'), box(sl, b2, by, bw, 0.18, [[A('Stack', 9, 'FFFFFF', True)]], fill=RED, align='c', margin=0),
           box(sl, b2, by + 0.4, bw, hh - 0.4, [[A('Heap', 10, 'FFFFFF', True)]], fill=BLU, align='c', margin=0),
           text(sl, b2, by + hh + 0.03, bw, 0.24, [[A('만나기 전까지 사용', 9.5, BLU, True)]], align='c')]
    r2 = ring('Stack', 'Heap', K)
    an.click(q2 + [r2], [q1[-1]])
    y0 = pos['Stack'][0]
    q3 = card(5.58, 1.4, 3, 'Stack은 가장 높은 주소에서 시작', ['sp 시작값이 RAM 끝 하나로 고정', '프로그램 크기가 바뀌어도 그대로 사용', 'RISC-V ABI : 아래로 성장, 16 byte 정렬'])
    q3.append(ring('Stack', 'Stack', RED))
    an.click(q3, [r2])
    build_timing(sl, an)


# ================================================================ 2-2 예시
def EXAMPLE():
    sl = N('ex')
    head(sl, 2, 2, '메모리 할당 예시', 'C code의 변수와 이 CPU의 func.c', '선언 위치와 초기값이 저장 영역을 결정, func.c는 .text와 Stack만 사용')
    H(sl, 0.4, 1.32, 3.75, 'C code')
    box(sl, 0.4, 1.82, 3.75, 5.16, '', fill='161616')
    code = ['const int  k = 7;', 'int        g = 3;', 'int        cnt;', '', 'int main(void) {', '    static int s;', '    int  a = 5;', '    int *p = malloc(40);', '',
            '    p[0] = a + g + k', '           + cnt + s++;', '    return p[0];', '}']
    LY = lambda i: 1.98 + i * 0.372
    CW = 0.1022                                                        # MONO 13.5 pt 한 글자 폭
    for i, ln in enumerate(code):
        if ln:
            text(sl, 0.62, LY(i), 3.5, 0.36, [[C(ln.replace(' ', ' '), 13.5, 'E5E5E5')]])

    def mark(i, a, b, col):
        return box(sl, 0.62 + a * CW - 0.04, LY(i) + 0.03, (b - a) * CW + 0.08, 0.31, '', fill=col, alpha=35, line=col, lw=1.5)
    X, W = 4.5, 4.55
    H(sl, X, 1.32, W, '저장되는 영역')
    rows = [('Stack', 1.02, ['ra', 'a = 5', 'p'], '함수 안에서 선언한 지역 변수'), ('Heap', 0.86, ['p[0] ~ p[9]'], 'malloc이 돌려준 40 byte'), ('.bss', 0.8, ['cnt', 's'], '초기값 없음, 함수 안 static도 포함'),
            ('.data', 0.8, ['g = 3'], '초기값이 3'), ('.rodata', 0.8, ['k = 7'], 'const, 바뀌지 않음'), ('.text', 0.74, ['main( )'], '기계어 명령')]
    y = 1.82
    chips = {}
    for nme, h, vs, why in rows:
        c, t = SEGC[nme]
        box(sl, X, y, W, h, '', fill=t, line=c, lw=1.25)
        text(sl, X + 0.12, y, 1.1, h, [[A(nme, 15, c, True)]])
        x = X + 1.22
        g = []
        for v in vs:
            w = 0.2 + 0.115 * len(v)
            g.append(box(sl, x, y + 0.1, w, 0.32, [[C(v, 12.5, K, True)]], fill='FFFFFF', line=c, lw=1, align='c', margin=0))
            x += w + 0.08
        g.append(text(sl, X + 1.22, y + 0.43, 3.3, 0.3, [[A(why, 11, INK2)]]))
        chips[nme] = (g, y, h)
        y += h + (0.028 if nme != '.text' else 0)
    p = chips['Stack'][0][2]
    px = (p.left + p.width) / IN
    ptr = [arrow(sl, px, 2.08, 8.55, 2.08, BLU, 1.75, head=False), arrow(sl, 8.55, 2.08, 8.55, 2.97, BLU, 1.75, head=False),
           arrow(sl, 8.55, 2.97, (chips['Heap'][0][0].left + chips['Heap'][0][0].width) / IN + 0.03, 2.97, BLU, 1.75)]
    X2, W2 = 9.4, 3.53
    H(sl, X2, 1.32, W2, '이 CPU에서 func.c')
    n2 = []
    U = lambda q: (n2.append(q), q)[1]
    U(text(sl, X2, 1.8, W2, 0.3, [[A('Data memory (RAM)  256 byte', 12, b=True)]]))
    bx, bw = X2 + 0.5, 2.0
    fr = [('main', BLU, TB_, 208), ('bubble_sort', PUR, TP, 160), ('swap', PNK, 'FCE7F3', 112)]
    y = 2.13
    U(text(sl, X2, y - 0.13, 0.44, 0.26, [[C('256', 10.5, RED, True)]], align='r'))
    for nm_, c, t, ad in fr:
        U(box(sl, bx, y, bw, 0.56, [[A(nm_, 12.5, c, True), A('   48 byte', 10.5, INK2)]], fill=t, line=c, lw=1.25, align='c', margin=0))
        y += 0.56
        U(text(sl, X2, y - 0.13, 0.44, 0.26, [[C(str(ad), 10.5, '6B6B6B')]], align='r'))
    U(text(sl, bx + bw + 0.1, 2.0, 0.95, 0.28, [[A('← sp 시작', 11, RED, True)]]))
    U(text(sl, bx + bw + 0.1, 2.45, 0.95, 1.05, [[A('Stack', 12, RED, True)], [A('최대', 10.5, INK2)], [A('144 byte', 12, RED, True)]]))
    U(box(sl, bx, y, bw, 0.72, [[A('빈 공간  112 byte', 11, '6B6B6B')]], line='9A9A9A', dash='dash', align='c'))
    y += 0.72
    U(text(sl, X2, y - 0.13, 0.44, 0.26, [[C('0', 10.5, '6B6B6B')]], align='r'))
    y += 0.2
    U(text(sl, X2, y, W2, 0.3, [[A('Instruction memory (ROM)  804 byte', 12, b=True)]]))
    y += 0.33
    U(box(sl, bx, y, bw, 0.4, [[A('빈 공간  376 byte', 11, '6B6B6B')]], line='9A9A9A', dash='dash', align='c'))
    U(box(sl, bx, y + 0.4, bw, 0.46, [[A('.text', 12.5, '6B6B6B', True), A('   428 byte', 10.5, INK2)]], fill='E5E5E5', line='6B6B6B', lw=1.25, align='c', margin=0))
    U(text(sl, X2, y + 0.73, 0.44, 0.26, [[C('0', 10.5, '6B6B6B')]], align='r'))
    y += 1.02
    U(box(sl, X2, y, W2, 6.98 - y, '', fill=CARD))
    U(text(sl, X2 + 0.14, y, W2 - 0.2, 6.98 - y, [[A('.data · .bss · Heap  0 byte', 12, K, True)], [A('전역 변수와 malloc이 없음', 11, INK2)], [A('ROM과 RAM이 분리되어 주소가 각각 0부터', 11, INK2)]]))
    an = Anim()
    an.click([mark(0, 0, 17, PUR)] + chips['.rodata'][0])
    an.click([mark(1, 0, 17, ORG)] + chips['.data'][0])
    an.click([mark(2, 0, 15, GRN), mark(5, 4, 17, GRN)] + chips['.bss'][0])
    an.click([mark(6, 4, 15, RED), mark(7, 4, 10, RED)] + chips['Stack'][0])
    an.click([mark(7, 13, 23, BLU)] + chips['Heap'][0] + ptr)
    an.click(n2)
    build_timing(sl, an)


# ================================================================ 3-1 imm 범위
def IMM():
    sl = N('imm')
    head(sl, 3, 1, 'imm 범위', '명령 하나로 닿는 거리', 'imm은 12 bit로 ±2 KiB, JAL은 ±1 MiB, 그보다 멀면 LUI · AUIPC와 조합', extra='imm 범위 · 쓰임')
    B = lambda t, c=K: [[A(t, 13, c, True)]]
    D = lambda a, b: [[C(a, 12.5, K, True)], [C(b, 10, '6B6B6B')]]
    rows = [['타입', 'imm bit', '단위', '범위', '더하는 기준', '닿는 거리'],
            [B('I'), '12', '1', D('-2,048 ~ +2,047', '0x800 ~ 0x7FF'), 'rs1', '더할 수 있는 상수 (shift는 5 bit, 0 ~ 31)'],
            [B('IL · S', ORG), '12', '1 byte', D('-2,048 ~ +2,047', '0x800 ~ 0x7FF'), 'rs1 = 시작 주소', [[A('시작 주소 앞뒤 2 KiB, 모두 4 KiB', 12.5, ORG, True)]]],
            [B('B'), '12 (+ bit 0)', '2 byte', D('-4,096 ~ +4,094', '-0x1000 ~ +0xFFE'), 'PC', '±4 KiB = 명령 약 1,000개'],
            [B('JAL'), '20 (+ bit 0)', '2 byte', D('-1,048,576 ~ +1,048,574', '-0x100000 ~ +0xFFFFE'), 'PC', '±1 MiB = 명령 약 26만 개'],
            [B('JALR'), '12', '1 byte', D('-2,048 ~ +2,047', '0x800 ~ 0x7FF'), 'rs1', 'rs1에 든 주소가 어디든 그 앞뒤 2 KiB'],
            [B('LUI'), '20', '4 KiB', D('0x00000 ~ 0xFFFFF', '<< 12 → 0xFFFFF000까지'), '없음', '32 bit 상수의 상위 20 bit'],
            [B('AUIPC'), '20', '4 KiB', D('-2 GiB ~ +2 GiB - 4 KiB', '0x80000 ~ 0x7FFFF << 12'), 'PC', 'PC 기준 전체 주소 공간']]
    table(sl, 0.4, 1.34, [1.15, 1.5, 1.05, 3.05, 1.85, 3.93], rows, [0.36] + [0.452] * 7, z=12.5, align='ccccll', fills={(2, None): 'FFFBEB'})
    y = 5.0
    H(sl, 0.4, y, 7.1, 'S-Type이 저장할 수 있는 주소', 'sw rs2, imm(rs1)')
    x0, w = 0.6, 6.7
    by = y + 0.92
    P = lambda v: x0 + (v + 2048) / 4095 * w
    box(sl, x0, by, w, 0.34, '', fill=TO, line=ORG, lw=1.25)
    ram = box(sl, P(0), by, P(255) - P(0), 0.34, '', fill=ORG)
    for v, t in ((-2048, 'rs1 - 2,048'), (0, 'rs1'), (2047, 'rs1 + 2,047')):
        rule(sl, P(v) - 0.007, by - 0.08, 0.014, K, 0.5 * 72)
        text(sl, min(max(P(v) - 0.7, 0.4), 6.1), by + 0.42, 1.4, 0.24, [[C(t, 11, K, True)]], align='l' if v < 0 else 'r' if v > 0 else 'c')
    text(sl, P(0) + 0.0, by - 0.36, 3.4, 0.26, [[A('RAM 256 byte', 11.5, ORG, True), A('  rs1 = 0으로 전부 접근', 11, INK2)]])
    text(sl, 0.4, 6.68, 7.1, 0.3, [[A('이 CPU의 RAM은 imm 범위 안, ROM 804 byte도 B 하나로 어디든 이동 가능', 11.5, '6B6B6B')]])
    X = 7.85
    H(sl, X, y, 5.08, '범위를 넘으면', 'a[3000] = v')
    for k, (a, b) in enumerate([('lui  a5, 0x1', 'a5 = 4,096'), ('add  a0, a0, a5', '시작 주소 + 4,096'), ('sb   a1, -1096(a0)', '4,096 - 1,096 = 3,000')]):
        yy = y + 0.5 + k * 0.5
        box(sl, X, yy, 5.08, 0.45, '', fill=CARD)
        text(sl, X + 0.15, yy, 2.5, 0.45, [[C(a, 13, K, True)]])
        text(sl, X + 2.65, yy, 2.4, 0.45, [[A(b, 12, INK2)]])


def USE():
    sl = N('use')
    head(sl, 3, 1, '타입별 쓰임', 'C code에서 만들어지는 명령', '배열 · 조건문 · 함수 호출마다 정해진 타입을 사용, 큰 상수와 먼 주소는 명령 2개로 조합', extra='imm 범위 · 쓰임')
    T = lambda t, c: [[A(t, 14, c, True)]]
    c2 = lambda a: [[C(v, 12.5, K, True)] for v in a.split('\n')]
    c3 = lambda a: [[C(v, 12.5, INK2)] for v in a.split('\n')]
    n = lambda a, b: [[A(a, 12.5, K, True)], [A(b, 10.5, '6B6B6B')]]
    rows = [['타입', 'C code', 'asm', '주로 쓰는 곳', 'imm이 하는 일'],
            [T('R', K), c2('a + b'), c3('add  a0, a0, a1'), n('변수끼리 연산', '산술, 논리, 비교, shift'), '없음'],
            [T('I', K), c2('x + 100'), c3('addi a0, a0, 100'), n('작은 상수 연산', 'i++, stack frame 확보 (sp - 48)'), '더할 상수'],
            [T('IL', K), c2('x = a[3];'), c3('lw   a0, 12(a0)'), n('배열 · 구조체 · 지역 변수 읽기', '시작 주소 + 몇 번째'), '3 × 4 byte = 12'],
            [T('S', K), c2('a[3] = v;'), c3('sw   a1, 12(a0)'), n('배열 · 구조체 · 지역 변수 쓰기', 'ra · s0를 stack에 백업'), '3 × 4 byte = 12'],
            [T('B', K), c2('if (a < b)'), c3('blt  a0, a1, L'), n('if, for, while 조건', '같은 함수 안의 가까운 이동'), '건너뛸 거리'],
            [T('JAL', K), c2('bubble_sort(data, 5);'), c3('jal  ra, 0x78'), n('함수 호출', '1 MiB 안쪽, 반복문의 j'), '함수까지 거리'],
            [T('JALR', K), c2('return;\nf(3);'), c3('jalr x0, 0(ra)\njalr ra, 0(a5)'), n('함수 복귀, 함수 포인터', '주소가 실행 중에 정해지는 점프'), '대부분 0'],
            [T('LUI', K), c2('lui = 0x12345678;'), c3('lui  a5, 0x12345\naddi a5, a5, 0x678'), n('12 bit를 넘는 상수', 'ADDI와 조합'), '상위 20 bit'],
            [T('AUIPC', K), c2('p = &g;'), c3('auipc a0, hi\naddi  a0, a0, lo'), n('전역 변수 · 먼 함수의 주소', 'ADDI · LW · JALR과 조합'), 'PC와의 거리 상위 20 bit']]
    table(sl, 0.4, 1.36, [1.0, 2.75, 2.75, 3.5, 2.53], rows, [0.38] + [0.578] * 9, z=12.5, align='clll' + 'l')
    text(sl, 0.4, 7.0, 12.53, 0.26, [[A('riscv64-unknown-elf-gcc -march=rv32i 결과 (AUIPC 행은 -mcmodel=medany), hi · lo는 link 때 결정', 10.5, '8A8A8A')]], align='r')


def COMBO():
    sl = N('combo')
    head(sl, 3, 12, 'LUI · AUIPC 조합', '상위 20 bit + 하위 12 bit', 'AUIPC는 주소의 상위 부분만 준비, 뒤따르는 JALR · LW · SW · ADDI가 하위 12 bit를 더해 동작 완성')
    D = lambda a, b: [[C(a, 12.5, K, True)], [C(b, 12.5, K, True)]]
    n = lambda a, b, c=K: [[A(a, 13, c, True)], [A(b, 11, '6B6B6B')]]
    rows = [['조합', '명령 2개', '결과', 'C code'],
            [n('AUIPC + JALR', 'long jump', RED), D('auipc ra, hi', 'jalr  ra, lo(ra)'), n('PC ± 2 GiB 함수 호출', 'JAL의 ±1 MiB를 넘는 함수 (call)'), [[C('far(x);', 12.5)]]],
            [n('AUIPC + LW / SW', '먼 변수 접근'), D('auipc a0, hi', 'lw    a0, lo(a0)'), n('전역 변수 읽기 · 쓰기', '메모리 주소 = PC 기준 거리'), [[C('x = g;', 12.5)]]],
            [n('AUIPC + ADDI', '주소 만들기 (la)'), D('auipc a0, hi', 'addi  a0, a0, lo'), n('변수 · 함수의 주소', '나중에 JALR이나 LW가 사용'), [[C('p = &g;', 12.5)]]],
            [n('LUI + ADDI', '상수 만들기 (li)'), D('lui   a5, hi', 'addi  a5, a5, lo'), n('32 bit 상수', 'PC와 무관한 절대값'), [[C('lui = 0x12345678;', 12.5)]]]]
    table(sl, 0.4, 1.36, [2.5, 2.7, 3.2, 2.4], rows, [0.36] + [0.56] * 4, z=12.5, align='llll', fills={(1, None): 'FEF2F2'})
    X = 11.45
    box(sl, X, 1.36, 1.48, 2.6, '', fill=CARD)
    text(sl, X + 0.1, 1.42, 1.3, 2.48, [[A('왜 PC 기준?', 12.5, K, True)], [A('코드를 옮겨도', 11, INK2)], [A('거리는 같으므로', 11, INK2)], [A('그대로 실행 가능', 11, INK2)]])
    y = 4.16
    H(sl, 0.4, y, 7.9, '이 CPU에서 실행한 조합', 'type_test.c의 even( )  ·  같은 방식으로 먼 함수도 호출 가능')
    st = [('0x100', 'auipc s1, 0x0', 's1 = 0x100', 'PC를 register로', RED), ('0x104', 'addi  s1, s1, -244', 's1 = 0x00C', 'leaf 함수 주소 완성', ORG), ('0x110', 'jalr  ra, 0(s1)', 'PC = 0x00C', '점프, ra = 0x114', GRN)]
    an = Anim()
    for k, (pc, a, r, w, c) in enumerate(st):
        x = 0.4 + k * 2.7
        q = [box(sl, x, y + 0.56, 2.5, 2.2, '', fill='FFFFFF', line=c, lw=1.75), box(sl, x, y + 0.56, 2.5, 0.36, [[A(f'{k + 1}', 13, 'FFFFFF', True), C(f'   PC {pc}', 12, 'FFFFFF', True)]], fill=c, align='c', margin=0),
             text(sl, x + 0.05, y + 1.02, 2.4, 0.45, [[C(a, 13, K, True)]], align='c'),
             text(sl, x + 0.05, y + 1.52, 2.4, 0.5, [[C(r, 18, c, True)]], align='c'), text(sl, x + 0.05, y + 2.08, 2.4, 0.4, [[A(w, 12.5, INK2)]], align='c')]
        if k:
            q.append(arrow(sl, x - 0.2, y + 1.66, x - 0.01, y + 1.66, K, 2))
        an.click(q)
    X = 8.75
    H(sl, X, y, 4.18, '상위 20 bit를 1 올리는 경우')
    q = [text(sl, X, y + 0.46, 4.18, 0.52, [[A('하위 12 bit는 signed, bit 11이 1이면 음수로 계산', 12, INK2)], [A('→ 상위에 1을 더해 보정', 12, K, True)]]),
         box(sl, X, y + 1.1, 4.18, 1.66, '', fill=CARD)]
    for k, (a, b) in enumerate([('목표', '0x12345ABC'), ('lui', '0x12346  →  0x12346000'), ('addi', '-1348    →  0x12345ABC')]):
        q += [text(sl, X + 0.2, y + 1.2 + k * 0.48, 0.8, 0.46, [[C(a, 13, '6B6B6B', True)]]), text(sl, X + 1.0, y + 1.2 + k * 0.48, 3.1, 0.46, [[C(b, 13, RED if k == 2 else K, True)]])]
    an.click(q)
    build_timing(sl, an)


# ================================================================ 부록
FLD = {'sg': (RED, 'FFFFFF'), 'mid': (BLU, 'FFFFFF'), 'lo': (GRN, 'FFFFFF'), 'mv': (ORG, 'FFFFFF'), 'up': (PUR, 'FFFFFF'), 'z': ('6EE7B7', K), 'r': ('D0D0D0', K), 'x': ('F0F0F0', '8A8A8A')}
FMT = {'R': [(31, 25, 'funct7', 'x'), (24, 20, 'rs2', 'r'), (19, 15, 'rs1', 'r'), (14, 12, 'funct3', 'x'), (11, 7, 'rd', 'r'), (6, 0, 'opcode', 'x')],
       'I': [(31, 31, '11', 'sg'), (30, 25, '10:5', 'mid'), (24, 21, '4:1', 'lo'), (20, 20, '0', 'z'), (19, 15, 'rs1', 'r'), (14, 12, 'funct3', 'x'), (11, 7, 'rd', 'r'), (6, 0, 'opcode', 'x')],
       'S': [(31, 31, '11', 'sg'), (30, 25, '10:5', 'mid'), (24, 20, 'rs2', 'r'), (19, 15, 'rs1', 'r'), (14, 12, 'funct3', 'x'), (11, 8, '4:1', 'lo'), (7, 7, '0', 'z'), (6, 0, 'opcode', 'x')],
       'B': [(31, 31, '12', 'sg'), (30, 25, '10:5', 'mid'), (24, 20, 'rs2', 'r'), (19, 15, 'rs1', 'r'), (14, 12, 'funct3', 'x'), (11, 8, '4:1', 'lo'), (7, 7, '11', 'mv'), (6, 0, 'opcode', 'x')],
       'U': [(31, 31, '31', 'sg'), (30, 20, '30:20', 'up'), (19, 12, '19:12', 'up'), (11, 7, 'rd', 'r'), (6, 0, 'opcode', 'x')],
       'J': [(31, 31, '20', 'sg'), (30, 25, '10:5', 'mid'), (24, 21, '4:1', 'lo'), (20, 20, '11', 'mv'), (19, 12, '19:12', 'up'), (11, 7, 'rd', 'r'), (6, 0, 'opcode', 'x')]}
BX, BW = 1.25, 11.68 / 32
PX = lambda hi: BX + (31 - hi) * BW


def fmt(sl, t, y, h, label=None):
    text(sl, 0.4, y, 0.85, h, [[A(label or t, 17, font=BLK)]])
    for hi, lo, nme, k in FMT[t]:
        f, c = FLD[k]
        im = k not in 'rx'
        box(sl, PX(hi), y, (hi - lo + 1) * BW, h, [[A(('imm ' if im and hi - lo > 2 else '') + (f'[{nme}]' if im else nme), 12.5 if hi - lo else 10.5, c, im or k == 'r')]], fill=f, line='FFFFFF', lw=1.5, align='c', margin=0)


def bits(sl, y, only=None):
    for b in only or (31, 25, 24, 20, 19, 15, 14, 12, 11, 7, 6, 0):
        text(sl, PX(b), y, BW, 0.22, [[C(str(b), 9.5, '6B6B6B')]], align='c')


def APP1():
    sl = N('a1')
    head(sl, 'A', 1, '타입별 imm 배치', '왜 순서대로 넣지 않았나', 'register 자리와 부호 bit를 고정하고 imm은 남은 자리에 배치, 조립 회로를 줄이기 위한 선택')
    bits(sl, 1.34)
    ys = {}
    for k, t in enumerate('RISBUJ'):
        ys[t] = 1.58 + k * 0.48
        fmt(sl, t, ys[t], 0.42)
    an = Anim()
    top_, bot = ys['R'] - 0.04, ys['J'] + 0.46
    W = 4.07
    cards = [('register 자리 고정', K, ['rs1 [19:15] · rs2 [24:20] · rd [11:7]', 'opcode를 해석하기 전에 register file 읽기 시작', 'B · S는 imm이 두 조각으로 나뉠 수밖에 없음'],
              [(19, 15, 'R', 'B'), (24, 20, 'R', 'R'), (24, 20, 'S', 'B'), (11, 7, 'R', 'I'), (11, 7, 'U', 'J')]),
             ('부호 bit는 항상 [31]', RED, ['상위 bit로 복사하는 부호 확장을 바로 시작', '한 선이 최대 21개 bit를 구동 (I · S)', '이 선 앞에 MUX가 없어 지연 감소'], [(31, 31, 'I', 'J')]),
             ('같은 imm bit는 같은 자리', BLU, ['imm[10:5]는 I · S · B · J 모두 [30:25]', 'imm[4:1]은 두 자리, imm[19:12]는 한 자리', 'bit마다 고를 후보가 줄어 MUX 크기 감소'], [(30, 25, 'I', 'B'), (30, 25, 'J', 'J')])]
    for k, (t, c, ls, rs) in enumerate(cards):
        x = 0.4 + k * (W + 0.16)
        y = 4.72
        q = [box(sl, x, y, W, 2.26, '', fill=CARD), box(sl, x + 0.16, y + 0.17, 0.34, 0.34, [[A(str(k + 1), 13, 'FFFFFF', True)]], fill=c, align='c', margin=0, shape=OV),
             text(sl, x + 0.62, y + 0.12, W - 0.7, 0.44, [[A(t, 16, c, True)]])]
        for m, v in enumerate(ls):
            q.append(text(sl, x + 0.2, y + 0.72 + m * 0.46, W - 0.3, 0.44, [[A(v, 12.5, K if m == 0 else INK2, m == 0)]]))
        for hi, lo, a, b in rs:
            q.append(box(sl, PX(hi), ys[a] - 0.04, (hi - lo + 1) * BW, ys[b] + 0.46 - ys[a], '', line=K, lw=3))
        an.click(q, prev if k else [])
        prev = q[-len(rs):]
    build_timing(sl, an)


def APP2():
    sl = N('a2')
    head(sl, 'A', 2, 'B · J 배치 유도', 'S에서 B로, I에서 J로', 'B는 S의 자리를, J는 I의 자리를 재사용, imm[10:1] 10개 bit는 위치가 그대로')
    an = Anim()

    def block(y, a, b, t, steps, low):
        H(sl, 0.4, y, 12.53, t)
        bits(sl, y + 0.42, (31, 25, 24, 20, 19, 15, 12, 11, 7, 6, 0) if a == 'S' else (31, 25, 24, 20, 19, 12, 11, 7, 6, 0))
        fmt(sl, a, y + 0.65, 0.42)
        fmt(sl, b, y + 1.3, 0.42)
        g = [box(sl, PX(30), y + 0.61, 6 * BW, 1.15, '', line=K, lw=2.5), box(sl, PX(low), y + 0.61, 4 * BW, 1.15, '', line=K, lw=2.5)]
        tx = [0.4, 4.63, 8.86]
        qs = []
        for k, (h, s, c) in enumerate(steps):
            qs.append([box(sl, tx[k], y + 1.88, 4.07, 0.82, '', fill=CARD), box(sl, tx[k] + 0.13, y + 2.14, 0.3, 0.3, [[A(str(k + 1), 12, 'FFFFFF', True)]], fill=c, align='c', margin=0, shape=OV),
                       text(sl, tx[k] + 0.55, y + 1.88, 3.45, 0.82, [[A(h, 13.5, c, True)], [A(s, 11.5, INK2)]])])
        src, dst = (PX(31) + BW / 2, y + 1.08), (PX(7 if a == 'S' else 20) + BW / 2, y + 1.29)
        an.click(qs[0] + g)
        an.click(qs[1] + [box(sl, PX(31), y + 1.26, BW, 0.5, '', line=K, lw=2.5)], g)
        an.click(qs[2] + [arrow(sl, *src, *dst, ORG, 2.25)])
    block(1.32, 'S', 'B', 'S → B', [('imm[10:1]은 그대로', 'rs1 · rs2를 쓰는 점이 같아 S의 자리를 재사용', K), ('[31]에는 새 부호 imm[12]', '범위를 2배로 늘리면서 부호 자리는 유지', RED),
                                  ('밀려난 imm[11]은 [7]로', 'B는 imm[0]이 항상 0이라 비어 있던 자리', ORG)], 11)
    block(4.22, 'I', 'J', 'I → J', [('imm[10:1]은 그대로', 'I의 자리를 재사용, imm[19:12]는 U와 같은 자리', K), ('[31]에는 새 부호 imm[20]', '±1 MiB까지 늘리면서 부호 자리는 유지', RED),
                                  ('밀려난 imm[11]은 [20]으로', 'J도 imm[0]이 항상 0이라 비어 있던 자리', ORG)], 24)
    build_timing(sl, an)


def APP3():
    sl = N('a3')
    head(sl, 'A', 3, 'MUX 입력과 합성 결과', 'imm 생성기 비교', 'imm bit마다 골라야 할 후보가 98개에서 70개로 감소, 실제 합성에서도 LUT 43개 → 38개')
    H(sl, 0.4, 1.32, 7.75, 'imm bit 하나가 고르는 후보 수', '명령어의 어느 자리에서 오는가')
    real = [('[31]', 1, '[31]', 1, 1), ('[30:20]', 11, '[31], U는 [30:20]', 2, 2), ('[19:12]', 8, '[31], U · J는 [19:12]', 2, 3), ('[11]', 1, '[31], B [7], J [20], U는 0', 4, 4),
            ('[10:5]', 6, '[30:25], U는 0', 2, 4), ('[4:1]', 4, '[24:21], S · B [11:8], U는 0', 3, 5), ('[0]', 1, 'I [20], S [7], 나머지 0', 3, 3)]
    assert sum(r[1] for r in real) == 32 and sum(r[1] * r[3] for r in real) == 70 and sum(r[1] * r[4] for r in real) == 98
    rows = [['imm bit', '개수', '실제 배치에서 오는 자리', 'RISC-V', '순서대로']]
    fills = {}
    for i, (a, n, s, p, q) in enumerate(real, 1):
        d = q > p
        rows.append([[[C(a, 13, K, True)]], str(n), [[A(s, 12, INK2)]], [[A(str(p), 15, BLU if d else INK2, d)]], [[A(str(q), 15, RED if d else INK2, d)]]])
        if d:
            fills[(i, None)] = 'F4F4F4'
    rows.append([[[A('합계', 13, K, True)]], '32', [[A('후보 수 × bit 개수의 합', 12, '6B6B6B')]], [[A('70', 17, BLU, True)]], [[A('98', 17, RED, True)]]])
    table(sl, 0.4, 1.78, [1.2, 0.75, 3.4, 1.2, 1.2], rows, [0.38] + [0.46] * 8, align='cclcc', fills=fills)
    box(sl, 0.4, 6.06, 7.75, 0.92, '', fill=CARD)
    text(sl, 0.6, 6.06, 7.4, 0.92, [[A('줄어드는 것은 control 신호가 아니라 MUX 입력', 13.5, K, True)], [A('타입을 고르는 opcode 해석은 두 배치가 같고, bit마다 붙는 MUX가 작아짐', 12, INK2)]])
    X, W = 8.5, 4.43
    H(sl, X, 1.32, W, '합성 결과', 'imm 생성기만 합성')
    u = 3.3 / 43
    for k, (t, v, c) in enumerate([('RISC-V 배치', 38, K), ('순서대로 넣은 배치', 43, 'BFBFBF')]):
        y = 1.9 + k * 1.0
        text(sl, X, y, W, 0.3, [[A(t, 13, K, True)]])
        box(sl, X, y + 0.32, v * u, 0.5, '', fill=c)
        text(sl, X + v * u + 0.12, y + 0.32, 1.0, 0.5, [[A(f'{v} LUT', 15, font=BLK)]])
    text(sl, X, 3.92, W, 0.5, [[A('-12%', 24, BLU, font=BLK), A('    (43 - 38) / 43', 12, '6B6B6B')]])
    H(sl, X, 4.6, W, '비교 조건')
    for k, (a, b) in enumerate([('같은 점', 'rs1 · rs2 · rd · 부호 [31] 자리'), ('바꾼 점', 'B · J의 imm을 위에서부터 순서대로'), ('B', '[31:25] = imm[12:6], [11:7] = imm[5:1]'), ('J', '[31:12] = imm[20:1]'), ('도구', 'Vivado 2020.2, XC7A35T')]):
        y = 5.04 + k * 0.385
        text(sl, X, y, 0.85, 0.37, [[A(a, 12, K, True)]])
        text(sl, X + 0.85, y, W - 0.85, 0.37, [[A(b, 12, INK2)]])


# ================================================================ 목차
def AGENDA(sl):
    wipe(sl)
    text(sl, 0.4, 0.55, 12, 0.65, [[A('Contents', 32, font=BLK), A('      발표 목차', 15)]])
    rule(sl, 0.4, 1.24, 12.53)
    rule(sl, 0, 2.62, 13.333, G1)
    CW = 2.2
    for j, (n, full, _s, p, subs) in enumerate(SEC):
        cx = 1.3 + j * 2.147
        x = cx - CW / 2
        ap = n == 'A'
        a = text(sl, x, 1.85, CW, 0.45, [[A('부록' if ap else f'0{n}', 20, font=BLK)]], align='c')
        d = box(sl, cx - 0.09, 2.63 - 0.09, 0.18, 0.18, '', fill='FFFFFF' if ap else K, line=K, lw=1.5, shape=OV)
        t = text(sl, x, 3.0, CW, 0.45, [[A('imm 배치 이유' if ap else full, 15.5, b=True)]], align='c')
        links.extend([(a, p), (d, p), (t, p)])
        for k, (s, pp) in enumerate(subs):
            links.append((text(sl, x, 3.6 + k * 0.29, CW, 0.28, [[A(f'{n}-{k + 1}   ', 11, G2), A(s, 12, G1)]], align='c'), pp))
        if not subs:
            text(sl, x, 3.6, CW, 0.28, [[A('사양 · 합성된 메모리', 12, G1)]], align='c')


# ================================================================ 결론 · 고찰
exec(_s[_s.index('def DISCUSS(sl):'):_s.index("    X, W = [5.3, 9.155]")].replace("    top(sl, 66, '고찰', '명령의 55%가 메모리 접근이라, 다음 단계는 메모리 접근 줄이기와 pipeline이다')\n",
     "    head(sl, 5, 3, '고찰', '', '명령의 55%가 메모리 접근, 다음 단계는 stack 접근 줄이기와 pipeline 전환', '요약')\n").replace('def DISCUSS', 'def DISC_L'))


def CONCLUSION(sl):
    wipe(sl)
    head(sl, 5, 1, '결론', '', 'C code를 컴파일한 명령 449개가 1 cycle에 하나씩 실행, 배열이 5 · 4 · 3 · 2 · 1로 정렬', '요약')
    cards = [('37개', '구현한 명령', 'RV32I 기본 명령 40개 중'), ('449', 'func.c 실행 cycle', 'while(1) 전까지, CPI = 1'),
             ('4 / 10', 'swap / 비교 횟수', 'data[i] < data[i+1] 일 때만 swap'), ('0', 'TB 자동 비교 FAIL', '매 명령 register · memory · PC 비교')]
    for k, (a, b, d) in enumerate(cards):
        x, y = 0.4 + (k % 2) * 6.305, 1.5 + (k // 2) * 1.3
        box(sl, x, y, 6.225, 1.22, '', fill=CARD)
        text(sl, x + 0.1, y, 2.3, 1.22, [[A(a, 34, font=BLK)]], align='c')
        text(sl, x + 2.5, y, 3.7, 1.22, [[A(b, 17, b=True)], [A(d, 13, G1)]])
    text(sl, 0.4, 4.28, 8, 0.42, [[A('목차별로 확인한 것', 17, b=True)]])
    rule(sl, 0.4, 4.74, 12.53)
    for k, (n, t) in enumerate([(1, '합성하면 Data memory가 LUT의 93% 차지, byte bank로 나누면 전체 LUT 11,492개 → 936개'),
                                (2, '함수 호출마다 sp가 48 byte 내려가 frame 생성, return할 때 올라가 해제'),
                                (3, '타입마다 쓰는 길은 달라도, 제어 신호만 바꿔 하나의 data path로 모두 실행'),
                                (4, '값이 아닌 주소를 전달하기 때문에, swap이 main의 data[ ]를 직접 변경')]):
        y = 4.78 + k * 0.56
        text(sl, 0.4, y, 0.65, 0.54, [[A(f'0{n}', 16, font=BLK)]])
        text(sl, 1.05, y, 2.7, 0.54, [[A('스펙 · 합성' if n == 1 else SEC[n - 1][1], 15, b=True)]])
        text(sl, 3.7, y, 9.2, 0.54, [[A(t, 15, INK2)]])
        if k < 3:
            rule(sl, 0.4, y + 0.55, 12.53, 'D9D9D9', 0.75)


def SYNTH():
    sl = N('syn')
    head(sl, 5, 2, '합성 문제와 해결', 'SoC로 올리기 전에 고칠 점', '문제 5가지 확인, Data memory를 byte bank 4개로 나누면 LUT 11,492개 → 936개', '요약')
    n = lambda a, b, c=K: [[A(a, 13, c, True)], [A(b, 11, '6B6B6B')]]
    num = lambda k: [[A(f'0{k}', 15, K, font=BLK)]]
    rows = [['', '문제', '원인', '해결', '고친 결과'],
            [num(1), n('합성이 중간에 멈춤', 'string type not supported', RED), n('시뮬레이션 전용 코드', 'string, $value$plusargs'), n('합성용 코드와 분리', '`ifndef SYNTHESIS로 감싸기'), n('합성 진행', '', BLU)[:1]],
            [num(2), n('ROM이 빈 채로 합성', '$readmemh 무시, CPU는 LUT 1개만 남음', RED), n('ROM 배열이 union 타입', 'Vivado는 $readmemh 적용 불가'), n('logic [31:0] 배열로 선언', '명령 해석은 읽은 뒤에'), n('LUT ROM 58개', '', BLU)[:1]],
            [num(3), n('Data memory가 flip-flop으로 합성', 'LUT 10,669개 + FF 2,048개', RED), n('한 번에 주소 4곳 쓰기', 'daddr ~ daddr + 3'), n('8 bit × 64 bank 4개로 분리', '정렬된 주소만 지원'), n('LUT 113개, FF 0개', 'Single-cycle 구조 그대로', BLU)],
            [num(4), n('TOP을 합성하면 회로가 사라짐', 'LUT 0개, FF 0개', RED), n('TOP에 출력 port 없음', '쓰이지 않는 회로로 판단해 삭제'), n('GPIO · UART 같은 출력 연결', 'SoC 단계에서 bus와 함께 추가'), n('SoC에서 진행', '', '6B6B6B')[:1]],
            [num(5), n('100 MHz로 동작 불가', '최장 경로 14.8 ns, 5.1 ns 초과', RED), n('lw가 한 cycle에 모두 처리', 'ROM → ALU → RAM → register'), n('clock을 50 MHz로 낮추기', '근본 해결은 pipeline'), n('bank로 나눠도 14.2 ns', 'pipeline 필요', '6B6B6B')]]
    table(sl, 0.4, 1.36, [0.6, 3.45, 2.95, 3.1, 2.43], rows, [0.38] + [0.6] * 5, align='cllll', fills={(3, None): 'EFF6FF'})
    y = 4.95
    H(sl, 0.4, y, 8.6, 'Data memory 수정 전후 LUT', 'Data memory + CPU + Instruction memory')
    u = 6.0 / 11492
    for k, (t, v, d) in enumerate([('지금 RTL', 11492, 10669), ('bank 4개', 936, 113)]):
        yy = y + 0.55 + k * 0.6
        text(sl, 0.4, yy, 1.1, 0.48, [[A(t, 13, K, True)]])
        box(sl, 1.5, yy, d * u, 0.48, [[A('Data memory 10,669', 12.5, 'FFFFFF', True)]] if d > 999 else '', fill=K, align='c', margin=0)
        box(sl, 1.5 + d * u, yy, (v - d) * u, 0.48, '', fill='BFBFBF')
        text(sl, 1.5 + v * u + 0.12, yy, 1.6, 0.48, [[A(f'{v:,}', 16, BLU if k else K, font=BLK)] + ([A('   -92%', 14, BLU, True)] if k else [])])
    text(sl, 0.4, 6.7, 8.6, 0.28, [[A('비교용 RTL로 확인, 정렬된 주소에 무작위 접근 20,000번 비교 → 차이 0', 11, '6B6B6B')]])
    X = 9.4
    box(sl, X, y, 3.53, 2.03, '', fill=CARD)
    text(sl, X + 0.2, y + 0.08, 3.2, 0.4, [[A('측정 조건', 13.5, K, True)]])
    for k, (a, b) in enumerate([('도구', 'Vivado 2020.2'), ('FPGA', 'XC7A35T (Basys3)'), ('프로그램', 'func.c ROM'), ('시간', '합성 직후 추정값')]):
        text(sl, X + 0.2, y + 0.5 + k * 0.36, 0.9, 0.34, [[A(a, 12, '6B6B6B', True)]])
        text(sl, X + 1.1, y + 0.5 + k * 0.36, 2.4, 0.34, [[A(b, 12, INK2)]])


def DISCUSS(sl):
    DISC_L(sl)
    X, W = [5.3, 9.155], [3.775, 3.775]
    for x, w, t in zip(X, W, ('관찰한 것', '다음 단계')):
        text(sl, x, 1.4, w, 0.4, [[A(t, 16, b=True)]])
        rule(sl, x, 1.84, w)
    rows = [('메모리 접근이 절반 이상', '변수를 매번 stack에서 읽고 쓰는 구조', '최적화 옵션으로 컴파일', '변수를 register에 두어 load · store 감소'),
            ('lw가 가장 긴 경로', '합성하면 14.8 ns, 100 MHz 불가', 'Pipeline으로 나누기', 'clock 속도 증가, hazard 처리 필요'),
            ('잘못된 주소를 막지 못함', 'misalign · stack 넘침 신호 없음', '주소 검사 flag 추가', 'RAM 256 byte 중 144 byte까지 사용'),
            ('실행해 보지 않은 명령 11개', '두 프로그램은 37개 중 26개만 사용', '남은 명령 test 추가', 'AND · OR · XOR · SLL · SRL · BLTU 등')]
    for k, (a, b, d, e) in enumerate(rows):
        y = 2.0 + k * 1.26
        box(sl, X[0], y, W[0], 1.18, '', fill=CARD)
        box(sl, X[1], y, W[1], 1.18, '', fill=CARD)
        text(sl, X[0] + 0.05, y, 0.65, 1.18, [[A(f'0{k + 1}', 16, font=BLK)]], align='c')
        text(sl, X[0] + 0.68, y, 3.08, 1.18, [[A(a, 14, b=True)], [A(b, 11, G1)]])
        text(sl, X[1] + 0.15, y, 3.6, 1.18, [[A(d, 14, b=True)], [A(e, 11.5, G1)]])


exec(_s[_s.index('def THANKS():'):_s.index('COVER(S[0])\n')])

COVER(S[0])
AGENDA(S[1])
SPEC(S[2])
SEGMENT(); EXAMPLE(); IMM(); USE(); COMBO(); APP1(); APP2(); APP3(); SYNTH()
CONCLUSION(S[64])
DISCUSS(S[65])
th = THANKS()

# ================================================================ 순서 · 구역 · 링크 · 쪽 번호
G = [('표지 · 목차', S[0:2]), ('1 스펙', [S[2]]), ('2 메모리 할당', [new['seg'], new['ex']]), ('3 타입별 동작', [new['imm'], new['use']] + S[5:24] + [new['combo']]),
     ('4 func.c 동작', S[24:64]), ('5 결론 · 고찰', [S[64], new['syn'], S[65], th]), ('부록', [new['a1'], new['a2'], new['a3']])]
order = [s for _, g in G for s in g]
L = prs.slides._sldIdLst
el = {s.slide_id: e for s, e in zip(prs.slides, list(L))}
for s in (S[3], S[4]):                                                # 지운 장 : 예전 4번(개념+예시), 5번(stack frame)
    e = el.pop(s.slide_id)
    prs.part.drop_rel(e.get(qn('r:id')))
    L.remove(e)
assert len(order) == len(el) == len({s.slide_id for s in order}), (len(order), len(el))
for s in order:
    L.append(el[s.slide_id])
P14 = 'http://schemas.microsoft.com/office/powerpoint/2010/main'
sec = next(prs.part._element.iter(f'{{{P14}}}sectionLst'))
for e in list(sec):
    sec.remove(e)
for nme, g in G:
    ids = ''.join(f'<p14:sldId id="{s.slide_id}"/>' for s in g)
    sec.append(etree.fromstring(f'<p14:section xmlns:p14="{P14}" name="{nme}" id="{{{str(uuid.uuid5(uuid.NAMESPACE_DNS, nme)).upper()}}}"><p14:sldIdLst>{ids}</p14:sldIdLst></p14:section>'))
for q, p in links:
    q.click_action.target_slide = new[p] if isinstance(p, str) else S[p - 1]
for i, s in enumerate(order, 1):
    for f in s._element.iter(qn('a:fld')):
        f.find(qn('a:t')).text = str(i)
prs.part.rename_slide_parts([e.get(qn('r:id')) for e in L])
prs.save(OUT)
print('저장', len(order), [(n, len(g)) for n, g in G])
