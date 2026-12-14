# v8(사용자 저장본) -> v10 : 타입별 simulation 을 경계값 기준으로 재구성 + 경계값 선정 기준 1장   python3 v9.py user8.pptx media out.pptx
import os, uuid
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
s = open(HERE + 'type_slides.py', encoding='utf8').read()
exec(s[:s.index('old = list(sldIdLst)')])
KW |= {'extern', 'goto', 'do', 'else', 'signed', 'unsigned', 'char', 'short'}
FNS = {'last', 'first', 'next', 'leaf', 'even', 'odd', 'AUIPC'}
CASEC = ['blue', 'red', 'green', 'purple']

# (코드 줄, 경계값, 근거, asm 2줄, 결과 2줄)   asm[1] 이 'PC' 로 시작하면 작은 글씨
B = dict(
    R=dict(concl='부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', ns=(255, 315),
           sig='pc · alu_config · alu_src · alu_0 · alu_1 · alu_result · write_en · x15(a5)',
           code=['int max = 0x7FFFFFFF, one = 1;', 'int min = 0x80000000, n = 31;', '', 'r = max + one;', 'r = min - one;',
                 'r = min >> n;', 'r = min < max;', 'r = (unsigned)min < (unsigned)max;'],
           cases=[(3, '양수 최댓값 + 1', '1만 더해도 부호 bit가 0 → 1', ('add  a5, a3, a2', 'PC 0x68'), ('a5 = 0x80000000', '음수 최솟값으로 넘어감')),
                  (4, '음수 최솟값 - 1', '1만 빼도 부호 bit가 1 → 0', ('sub  a5, a4, a2', 'PC 0x6C'), ('a5 = 0x7FFFFFFF', '양수 최댓값으로 넘어감')),
                  (5, 'shift 최댓값 31', 'shamt 5 bit의 끝 = 0x1F', ('sra  a5, a4, a1', 'PC 0x70'), ('a5 = 0xFFFFFFFF', '부호 bit만 32개 남음')),
                  ((6, 7), '0x80000000의 두 해석', 'signed는 최솟값, unsigned는 큰 값', ('slt  a5, a4, a3', 'sltu a5, a4, a3'),
                   ('slt  → 0x1', 'sltu → 0x0'))]),
    I=dict(concl='imm 12 bit의 양 끝 0x7FF와 0x800에서 부호 확장이 갈린다', ns=(315, 365),
           sig='pc · alu_config · alu_src · alu_0 · imm_extend · alu_result · write_en · x15(a5)',
           code=['int zero = 0;', 'int min  = 0x80000000;', '', 'r = zero + 0x7FF;', 'r = zero - 0x800;', 'r = min >> 31;',
                 'r = (unsigned)min >> 31;'],
           cases=[(3, 'imm 최댓값 0x7FF', 'imm[11] = 0인 마지막 값', ('addi a5, a0, 0x7FF', 'PC 0x80'), ('a5 = 0x000007FF', '위쪽 20 bit = 0')),
                  (4, 'imm 최솟값 0x800', 'imm[11] = 1이 되는 첫 값', ('addi a5, a0, -0x800', 'PC 0x84'), ('a5 = 0xFFFFF800', '부호 확장 : 위쪽 20 bit = 1')),
                  ((5, 6), 'shift 31, 산술 / 논리', 'imm[10]만 다름 : 0x41F / 0x01F', ('srai a5, a4, 31', 'srli a5, a4, 31'),
                   ('srai → 0xFFFFFFFF', 'srli → 0x00000001'))]),
    IL=dict(concl='부호 bit가 1이 되는 0x80과 0x8000에서 부호 확장과 0 확장이 갈린다', ns=(405, 475),
            sig='pc · mem_control · daddr · drdata · wb_src · write_en · x15(a5)',
            code=['char *ram = 0x00;', '// M[10]=7F  M[11]=80  M[12~13]=00 80', 'r = *(signed char *)(ram + 0x10);',
                  'r = *(signed char *)(ram + 0x11);', 'r = *(unsigned char *)(ram + 0x11);', 'r = *(short *)(ram + 0x12);',
                  'r = *(unsigned short *)(ram + 0x12);', 'r = *(int *)(ram + 0xFC);'],
            cases=[(2, 'byte 0x7F', 'bit 7 = 0인 마지막 값', ('lb   a5, 0x10(s0)', 'PC 0xA4'), ('a5 = 0x0000007F', '위쪽 24 bit = 0')),
                   ((3, 4), 'byte 0x80', 'bit 7 = 1이 되는 첫 값', ('lb   a5, 0x11(s0)', 'lbu  a5, 0x11(s0)'), ('lb  → 0xFFFFFF80', 'lbu → 0x00000080')),
                   ((5, 6), 'half 0x8000', 'bit 15 = 1이 되는 첫 값', ('lh   a5, 0x12(s0)', 'lhu  a5, 0x12(s0)'), ('lh  → 0xFFFF8000', 'lhu → 0x00008000')),
                   (7, 'RAM 마지막 word 0xFC', '256 byte의 끝 = 0xFC ~ 0xFF', ('lw   a5, 0xFC(s0)', 'PC 0xB8'), ('a5 = 0xFFFFFFFF', '4 byte 모두 읽음'))]),
    S=dict(concl='저장 크기를 1 넘긴 값은 윗 bit가 버려지고, RAM 양 끝 주소에도 정확히 저장된다', ns=(365, 405),
           sig='pc · mem_control · daddr · dwdata · dwe · data_mem[0]~[3], [252]~[255]',
           code=['char *ram = 0x00;', 'int w = 0xFFFFFFFF;', 'int h = 0x10000;', 'int b = 0x100;', '', '*(int   *)(ram + 0xFC) = w;',
                 '*(short *)(ram + 0x02) = h;', '*(char  *)(ram + 0x00) = b;'],
           cases=[(5, 'RAM 마지막 word 0xFC', '256 byte의 끝 = 0xFC ~ 0xFF', ('sw   s4, 0xFC(s0)', 'PC 0x94'), ('FF FF FF FF', 'M[FC] ~ M[FF]')),
                  (6, 'half 최댓값 + 1 = 0x10000', '16 bit에 못 담는 첫 값', ('sh   s5, 0x02(s0)', 'PC 0x98'), ('00 00', 'M[02] ~ M[03], bit 16 버림')),
                  (7, 'byte 최댓값 + 1 = 0x100', '8 bit에 못 담는 첫 값, 첫 주소 0x00', ('sb   s6, 0x00(s0)', 'PC 0x9C'), ('00', 'M[00]만 바뀜, M[01] = AA 그대로'))]),
    B=dict(concl='같은 두 값이라도 signed와 unsigned 비교에서 분기 방향이 반대로 나온다', ns=(475, 515),
           sig='pc · alu_config · alu_0 · alu_1 · branch · b_taken · imm_extend · pc_branch(다음 PC)',
           code=['int min = 0x80000000, zero = 0;', 'int max = 0x7FFFFFFF, w = 0xFFFFFFFF;', '   if (min >= max) goto END;',
                 '   if ((unsigned)min >= (unsigned)max)', '      goto C;', 'B: if (zero == 0) goto END;', 'C: if (w != 0) goto B;', 'END:'],
           cases=[(2, 'signed 양 끝값 비교', '0x80000000 = 가장 작은 값', ('bge  a4, a3, +0x10', 'PC 0xC0'), ('PC = 0xC4', 'not taken → PC + 4')),
                  ((3, 4), 'unsigned로 같은 값 비교', '0x80000000 > 0x7FFFFFFF', ('bgeu a4, a3, +0x8', 'PC 0xC4'), ('PC = 0xCC', 'taken → 앞으로')),
                  (6, '모든 bit가 다른 값', '0xFFFFFFFF ≠ 0, 음수 offset', ('bne  s4, zero, -0x4', 'PC 0xCC'), ('PC = 0xC8', 'taken → 뒤로')),
                  (5, '모든 bit가 같은 값', '0 = 0, 32 bit가 모두 같아야 성립', ('beq  a0, zero, +0x8', 'PC 0xC8'), ('PC = 0xD0', 'taken → END'))]),
    JAL=dict(concl='ROM 끝 0x320까지 앞으로, 다시 0x008까지 뒤로 점프해도 목적지가 맞다', ns=(515, 545),
             sig='pc · opcode · imm_extend · jal_src · pc_branch(다음 PC) · write_en · wb_src · WD · x1(ra)',
             code=['// ROM 0x320 (마지막 word)', 'void last(void)  { first(); }', '// ROM 0x008', 'void first(void) { next(); }', '', 'last();'],
             cases=[(5, 'ROM 마지막 word 0x320', '201 word의 끝, 앞으로 점프', ('jal  ra, +0x250', 'PC 0xD0'), ('PC = 0x320', 'ra = 0xD4 (복귀 주소)')),
                    (1, 'ROM 끝 → 앞쪽 0x008', 'imm 부호 bit = 1, 가장 먼 뒤로 점프', ('jal  x0, -0x318', 'PC 0x320'), ('PC = 0x008', 'imm = 0xFFFFFCE8')),
                    (3, 'rd = x0', '값이 바뀌면 안 되는 0번 레지스터', ('jal  x0, +0xE8', 'PC 0x008'), ('PC = 0x0F0', 'ra = 0xD4 그대로'))]),
    JALR=dict(concl='홀수 주소 0x00D를 넣어도 bit 0을 지워 0x00C로 점프한다', ns=(625, 665),
              sig='pc · opcode · alu_0(rs1) · alu_result · jalr_src · pc_branch(다음 PC) · wb_src · WD · x1(ra)',
              code=['void leaf(void) { }   // 0x00C', '', '// 0x00C, 0x00D', 'void (*even)(void) = leaf;', 'void (*odd)(void)  = leaf + 1;',
                    '', 'even();', 'odd();'],
              cases=[(6, '짝수 주소 0x00C', 'bit 0 = 0, 비교 기준', ('jalr ra, 0(s1)', 'PC 0x110'), ('PC = 0x00C', 'ra = 0x114')),
                     (7, '홀수 주소 0x00D', 'bit 0만 1, 명령 주소로 쓸 수 없는 값', ('jalr ra, 0(s2)', 'PC 0x114'), ('PC = 0x00C', 'alu_result 0x00D & ~1')),
                     (0, 'rd = x0  (ret)', '값이 바뀌면 안 되는 0번 레지스터', ('jalr x0, 0(ra)', 'PC 0x00C  (2회)'), ('PC = 0x114, 0x118', 'PC + 4는 저장하지 않음'))]),
    LUI=dict(concl='imm 20 bit의 양 끝과 부호 경계가 모두 상위 20 bit에 그대로 들어간다', ns=(665, 715),
             sig='pc · opcode · imm_extend · wb_src · WD · write_en · x15(a5)',
             code=['int r;', '', 'r = 0x00001000;', 'r = 0x7FFFF000;', 'r = 0x80000000;', 'r = 0xFFFFF000;'],
             cases=[(2, 'imm 0x00001', '0이 아닌 최솟값', ('lui  a5, 0x00001', 'PC 0x118'), ('a5 = 0x00001000', '하위 12 bit = 0')),
                    (3, 'imm 0x7FFFF', '부호 bit = 0인 마지막 값', ('lui  a5, 0x7FFFF', 'PC 0x11C'), ('a5 = 0x7FFFF000', 'bit 31 = 0')),
                    (4, 'imm 0x80000', '부호 bit = 1이 되는 첫 값', ('lui  a5, 0x80000', 'PC 0x120'), ('a5 = 0x80000000', 'bit 31 = 1')),
                    (5, 'imm 0xFFFFF', '20 bit 최댓값', ('lui  a5, 0xFFFFF', 'PC 0x124'), ('a5 = 0xFFFFF000', '하위 12 bit = 0'))]),
    AUIPC=dict(concl='imm 20 bit의 양 끝과 부호 경계에서 PC + imm이 모두 맞게 계산된다', ns=(715, 765),
               sig='pc · opcode · imm_extend · pc + imm · wb_src · WD · write_en · x15(a5)',
               code=['// C로는 auipc만 만들 수 없어', '// inline asm 매크로 사용', '', 'AUIPC(r, 0x00000);', 'AUIPC(r, 0x7FFFF);',
                     'AUIPC(r, 0x80000);', 'AUIPC(r, 0xFFFFF);'],
               cases=[(3, 'imm 0x00000', '더하는 값이 없는 최솟값', ('auipc a5, 0x00000', 'PC 0x12C'), ('a5 = 0x0000012C', 'PC 그대로')),
                      (4, 'imm 0x7FFFF', '가장 큰 양수 (부호 bit = 0)', ('auipc a5, 0x7FFFF', 'PC 0x130'), ('a5 = 0x7FFFF130', '0x130 + 0x7FFFF000')),
                      (5, 'imm 0x80000', '가장 작은 음수 (부호 bit = 1)', ('auipc a5, 0x80000', 'PC 0x134'), ('a5 = 0x80000134', '0x134 + 0x80000000')),
                      (6, 'imm 0xFFFFF', '모든 bit = 1, -1과 같은 값', ('auipc a5, 0xFFFFF', 'PC 0x138'), ('a5 = 0xFFFFF138', '0x138 - 0x1000'))]))


def slide_edge(t):
    e = B[t['key']]
    sl = prs.slides.add_slide(BLANK)
    header(sl, t['title2'].replace('C code simulation', '경계값 simulation'), e['concl'])
    chip(sl, '타입별 동작  ·  경계값 simulation')
    cx, cy, cw, ch = 0.35, 1.3, 4.1, 2.65
    box(sl, cx, cy, cw, ch, '', fill='262B36', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03)
    code, pt = e['code'], 12
    lh = min(0.29, (ch - 0.2) / len(code))
    y0 = cy + (ch - lh * len(code)) / 2
    cwid = 0.5498 * pt / 72
    for k, ln in enumerate(code):
        segs, cm = [], False
        for w in _re.split(r'(//.*|\b\w+\b)', ln):
            if w:
                segs.append((w.replace(' ', ' '), dict(size=pt, font=MONO, color='8B95A7' if w.startswith('//') else 'C678DD' if w in KW else
                                                            '61AFEF' if w in FNS else 'E5E7EB')))
        text(sl, cx + 0.5, y0 + lh * k, cw - 0.55, lh, [segs or [(' ', {})]]).text_frame.word_wrap = False
    X, Wd = [4.65, 5.07, 8.02, 10.3], [0.42, 2.95, 2.28, 2.68]
    for x, w, h in zip(X, Wd, ['', '경계값과 근거', 'asm', '결과 (simulation)']):
        box(sl, x, cy, w, 0.34, h, fill='1F2937', size=12, bold=True, color='FFFFFF', align='c')
    rh = (ch - 0.34) / len(e['cases'])
    an = Anim()
    for k, (lno, b1, b2, asm, res) in enumerate(e['cases']):
        c, tint, lite = PAL[CASEC[k]]
        y = cy + 0.34 + rh * k
        a, b = lno if isinstance(lno, tuple) else (lno, lno)
        m = max(len(s) for s in code[a:b + 1])
        assert cx + 0.45 + cwid * m + 0.14 < cx + cw, (t['key'], code[a])
        pc = asm[1].startswith('PC')
        pair = not pc and '→' in res[0]
        ins = [box(sl, cx + 0.45, y0 + lh * a + 0.01, cwid * m + 0.14, lh * (b - a + 1) - 0.02, '', line=lite, lw=2),
               box(sl, cx + 0.12, y0 + lh * a + (lh * (b - a + 1) - 0.26) / 2, 0.26, 0.26, str(k + 1), fill=c, shape=MSO_SHAPE.OVAL,
                   size=11, bold=True, color='FFFFFF', align='c', margin=0),
               box(sl, X[0], y, Wd[0], rh, CNUM[k], fill=c, line='FFFFFF', size=16, bold=True, color='FFFFFF', align='c'),
               box(sl, X[1], y, Wd[1], rh, [[(b1, dict(size=13, bold=True))], [(b2, dict(size=11, color='374151'))]], fill=tint,
                   line='FFFFFF', margin=0.08),
               box(sl, X[2], y, Wd[2], rh, [[(asm[0].replace(' ', ' '), dict(size=12, bold=True, font=MONO))],
                                            [(asm[1].replace(' ', ' '), dict(size=10 if pc else 12, bold=not pc, font=MONO, color=MUTED if pc else INK))]],
                   fill=tint, line='FFFFFF', margin=0.08),
               box(sl, X[3], y, Wd[3], rh, [[(res[0].replace(' ', ' '), dict(size=12 if pair else 13, bold=True, font=MONO, color=c))],
                                            [(res[1].replace(' ', ' ') if pair else res[1],
                                              dict(size=12, bold=True, font=MONO, color=c) if pair else dict(size=11, color='374151'))]],
                   fill=tint, line='FFFFFF', margin=0.08)]
        an.click(ins=ins)
    box(sl, 0.35, 4.1, 12.63, 3.15, [
        [('파형 캡처 자리', dict(size=18, bold=True, color='6B7280'))],
        [(f"{e['ns'][0]} ~ {e['ns'][1]} ns", dict(size=16, bold=True, color=PAL[t['c']][0], font=MONO)),
         (f"   ·   rc/{t['key']}.rc", dict(size=13, color='6B7280'))],
        [(e['sig'], dict(size=11, color='9CA3AF', font=MONO))]],
        fill='F9FAFB', line='9CA3AF', lw=1.5, dash='dash', align='c', name=f"파형자리 {t['key']}")
    build_timing(sl, an)


def BASIS():
    sl = prs.slides.add_slide(BLANK)
    header(sl, '경계값 선정 기준', '1만 달라져도 결과의 성질이 바뀌는 지점을 골라, 적은 케이스로 틀리기 쉬운 곳을 확인한다')
    chip(sl, '타입별 동작  ·  경계값 simulation')
    rows = [['기준', '경계값 (hex)', '왜 경계인가', '잘못 구현하면 드러나는 곳', '타입'],
            ['signed 부호', '7FFFFFFF ↔ 80000000', '양수 끝에서 1 더하면 음수 끝', 'SLT · BGE의 $signed 비교', 'R · B'],
            ['같음 판정', 'FFFFFFFF,  0', '0과 모든 bit가 다른 값, 모두 같은 값', 'BNE · BEQ의 조건', 'B'],
            ['shift 크기', '1F  (31)', 'shamt는 5 bit라 31이 끝', 'SRA · SRL의 빈 자리 채우기', 'R · I'],
            ['imm 12 bit', '7FF ↔ 800', 'imm[11]이 부호 bit', 'imm 부호 확장', 'I'],
            ['imm 20 bit', '7FFFF ↔ 80000,  FFFFF', '상위 20 bit의 양 끝과 부호 bit', '하위 12 bit 0 채우기, PC + imm 덧셈', 'LUI · AUIPC'],
            ['읽기 크기', '7F ↔ 80,  8000', 'byte는 bit 7, half는 bit 15가 부호', 'LB · LH 부호 확장, LBU · LHU 0 확장', 'IL'],
            ['쓰기 크기', '100,  10000', '8 bit, 16 bit에 못 담는 첫 값', '넘친 bit를 버리는지, 옆 byte를 건드리는지', 'S'],
            ['메모리 양 끝', 'RAM 00 · FC,  ROM 008 · 320', '시작 쪽 주소와 마지막 word', '주소 계산, 앞뒤 점프', 'IL · S · JAL'],
            ['주소 bit 0', '00C ↔ 00D', '명령 주소는 홀수가 될 수 없음', 'JALR의 & ~1 처리', 'JALR']]
    table(sl, 0.4, 1.35, [1.6, 2.95, 3.2, 3.35, 1.43], rows, 0.48, 'slate', size=12, mono=(1,), left=(2, 3))
    box(sl, 0.4, 6.35, 12.53, 0.62, [[('확인하지 못한 경계   ', dict(size=12, bold=True, color='DC2626')),
                                      ('B ±4 KiB, JAL ±1 MiB 최대 거리 : ROM이 804 byte라 그만큼 점프할 수 없어 ROM 양 끝과 음수 offset으로 대신했다', dict(size=12))]],
        fill='FEF2F2', line='FCA5A5', margin=0.12)


txt = lambda s: ' '.join(x.text_frame.text for x in s.shapes if x.has_text_frame)
slides = list(prs.slides)
N = len(sldIdLst)
at = [i for i, s in enumerate(slides) if i > 1 and 'C code simulation' in txt(s) and '파형' in txt(s)]
assert len(at) == 9 and all(t['title2'] in txt(slides[i]) for t, i in zip(T, at)), at
assert '누락 자료 리포트' in txt(slides[-1])
renum = lambda: prs.part.rename_slide_parts([s.get(qn('r:id')) for s in sldIdLst])
old = list(sldIdLst)

FIRST = 8
for t in T:
    t['ns'] = B[t['key']]['ns']
for t in T:
    slide_edge(t)
_rep = s[s.index('def REPORT5'):s.index('old = list(sldIdLst)')]
for a, b in (("R='ADD · SUB · SRA'", "R='부호 경계, shift 31'"), ("I='ADDI · ANDI · SRAI'", "I='imm 7FF · 800, shift 31'"),
             ("IL='LB · LBU · LW'", "IL='7F · 80 · 8000, RAM 끝'"), ("S='SW · SH · SB'", "S='크기 초과 값, RAM 양 끝'"),
             ("B='taken · not taken · 뒤로 분기'", "B='signed · unsigned, 같음 판정'"), ("JAL='j · 함수 호출'", "JAL='ROM 끝, 음수 offset'"),
             ("JALR='함수 포인터 호출 · ret'", "JALR='짝수 · 홀수 주소'"), ("LUI='lui + addi · 보정 · lui 단독'", "LUI='imm 20 bit 양 끝 · 부호'"),
             ("AUIPC='가까운 변수 · 먼 변수'", "AUIPC='imm 20 bit 양 끝 · 부호'"), ('06_type_cap_v2', '06_type_cap_v4'),
             ('구간 앞뒤 1 cycle은 nop', '구간 안에는 그 타입 명령만 있음'),
             ('load·store가 섞이지 않게 다시 시뮬레이션한 구간', '경계값으로 다시 시뮬레이션한 구간')):
    assert _rep.count(a) == 1, a
    _rep = _rep.replace(a, b)
exec(_rep)
REPORT5()
BASIS()
new = list(sldIdLst)[N:]
for o, n in zip([old[i] for i in at] + [old[-1]], new):
    sldIdLst.remove(n)
    sldIdLst.replace(o, n)
    prs.part.drop_rel(o.get(qn('r:id')))
sldIdLst.remove(new[-1])
sldIdLst.insert(at[0] - 1, new[-1])                  # 타입별 동작 맨 앞
renum()
# 목차 문구
hit = 0
for x in prs.slides[1].shapes:
    if x.has_text_frame:
        for p in x.text_frame.paragraphs:
            for r in p.runs:
                if 'C code simulation' in r.text:
                    r.text = 'Data path와 제어 신호의 근거 → 경계값 simulation'; hit += 1
assert hit == 1
for x in prs.slides[1].shapes:                       # '3 타입별 동작' 카드는 선정 기준 장으로
    if x.shape_type == 1 and x.click_action.target_slide is not None and not x.text_frame.text and x.top > Inches(3) and x.top < Inches(4.5):
        x.click_action.target_slide = prs.slides[at[0] - 1]; hit += 1
assert hit == 2
# 구역
P14 = 'http://schemas.microsoft.com/office/powerpoint/2010/main'
ids = [x.get('id') for x in sldIdLst]
xl = prs.part._element.find(qn('p:extLst'))
for e in list(xl):
    if e.get('uri') == '{521415D9-36F7-43E2-AB2F-B90AF26B5E84}':
        xl.remove(e)
ext = etree.Element(qn('p:ext'), uri='{521415D9-36F7-43E2-AB2F-B90AF26B5E84}')
xl.insert(0, ext)
sec = etree.SubElement(ext, f'{{{P14}}}sectionLst', nsmap={'p14': P14})
fc = at[-1] + 2
for n, a, b in [('작업 메모', 0, 1), ('목차', 1, 2), ('1 스펙', 2, 3), ('2 메모리 할당', 3, 5), ('3 타입별 동작', 5, fc), ('4 func.c 전체 동작', fc, len(ids) - 1),
                ('작업용 리포트', len(ids) - 1, len(ids))]:
    q = etree.SubElement(sec, f'{{{P14}}}section', name=n, id='{' + str(uuid.uuid4()).upper() + '}')
    l = etree.SubElement(q, f'{{{P14}}}sldIdLst')
    for i in ids[a:b]:
        etree.SubElement(l, f'{{{P14}}}sldId', id=i)
prs.save(OUT)
print('saved', OUT, len(sldIdLst))
