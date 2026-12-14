# v12(사용자 LUI, AUIPC 캡처 추가본) -> v14 : 타입별 simulation 을 경계값 기준으로 재구성 + 경계값 선정 기준 1장   python3 v9.py user8.pptx media out.pptx
import os, uuid
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
s = open(HERE + 'type_slides.py', encoding='utf8').read()
exec(s[:s.index('old = list(sldIdLst)')])
KW |= {'extern', 'goto', 'do', 'else', 'signed', 'unsigned', 'char', 'short'}
FNS = {'last', 'first', 'next', 'leaf', 'even', 'odd', 'AUIPC'}
CASEC = ['blue', 'red', 'green', 'purple', 'amber']

# (코드 줄, 경계값, 근거, asm 2줄, 결과 2줄)   asm[1] 이 'PC' 로 시작하면 작은 글씨
B = dict(
    R=dict(concl='부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', ns=(255, 315),
           sig='pc · alu_config · alu_src · alu_0 · alu_1 · alu_result · write_en · x15(a5)',
           code=['int max = 0x7FFFFFFF, one = 1;', 'int min = 0x80000000, n = 31;', '', 'r = max + one;', 'r = min - one;',
                 'r = min >> n;', 'r = min < max;', 'r = (unsigned)min < (unsigned)max;'],
           cases=[(3, '양수 최댓값 + 1', '1만 더해도 부호 bit가 0 → 1', ('add  a5, a3, a2', 'x15 = x13 + x12'), ('a5 = 0x80000000', '음수 최솟값으로 넘어감')),
                  (4, '음수 최솟값 - 1', '1만 빼도 부호 bit가 1 → 0', ('sub  a5, a4, a2', 'x15 = x14 - x12'), ('a5 = 0x7FFFFFFF', '양수 최댓값으로 넘어감')),
                  (5, 'shift 최댓값 31', 'shamt 5 bit의 끝 = 0x1F', ('sra  a5, a4, a1', 'x15 = x14 >>> x11'), ('a5 = 0xFFFFFFFF', '부호 bit만 32개 남음')),
                  ((6, 7), '0x80000000의 두 해석', 'signed는 최솟값, unsigned는 큰 값', ('slt  a5, a4, a3', 'sltu a5, a4, a3'),
                   ('slt  → 0x1', 'sltu → 0x0'))]),
    I=dict(concl='imm 12 bit의 양 끝 0x7FF와 0x800에서 부호 확장이 갈린다', ns=(315, 365),
           sig='pc · alu_config · alu_src · alu_0 · imm_extend · alu_result · write_en · x15(a5)',
           code=['int zero = 0;', 'int min  = 0x80000000;', '', 'r = zero + 0x7FF;', 'r = zero - 0x800;', 'r = min >> 31;',
                 'r = (unsigned)min >> 31;'],
           cases=[(3, 'imm 최댓값 0x7FF', 'imm[11] = 0인 마지막 값', ('addi a5, a0, 2047', 'x15 = x10 + imm'), ('a5 = 0x000007FF', '위쪽 20 bit = 0')),
                  (4, 'imm 최솟값 0x800', 'imm[11] = 1이 되는 첫 값', ('addi a5, a0, -2048', 'x15 = x10 + imm'), ('a5 = 0xFFFFF800', '부호 확장 : 위쪽 20 bit = 1')),
                  ((5, 6), 'shift 31, 산술 / 논리', 'imm[10]만 다름 : 0x41F / 0x01F', ('srai a5, a4, 31', 'srli a5, a4, 31'),
                   ('srai → 0xFFFFFFFF', 'srli → 0x00000001'))]),
    IL=dict(concl='부호 bit가 1이 되는 0x80과 0x8000에서 부호 확장과 0 확장이 갈린다', ns=(405, 475),
            sig='pc · mem_control · daddr · drdata · wb_src · write_en · x15(a5)',
            code=['char *ram = 0x00;', '// M[16]=7F  M[17]=80  M[18~19]=00 80', 'r = *(signed char *)(ram + 0x10);',
                  'r = *(signed char *)(ram + 0x11);', 'r = *(unsigned char *)(ram + 0x11);', 'r = *(short *)(ram + 0x12);',
                  'r = *(unsigned short *)(ram + 0x12);', 'r = *(int *)(ram + 0xFC);'],
            cases=[(2, 'byte 0x7F', 'bit 7 = 0인 마지막 값', ('lb   a5, 16(s0)', 'x15 = M[16]'), ('a5 = 0x0000007F', '위쪽 24 bit = 0')),
                   ((3, 4), 'byte 0x80', 'bit 7 = 1이 되는 첫 값', ('lb   a5, 17(s0)', 'lbu  a5, 17(s0)'), ('lb  → 0xFFFFFF80', 'lbu → 0x00000080')),
                   ((5, 6), 'half 0x8000', 'bit 15 = 1이 되는 첫 값', ('lh   a5, 18(s0)', 'lhu  a5, 18(s0)'), ('lh  → 0xFFFF8000', 'lhu → 0x00008000')),
                   (7, 'RAM 마지막 word 252', '256 byte의 끝 = 252 ~ 255 (0xFC ~)', ('lw   a5, 252(s0)', 'x15 = M[252~255]'), ('a5 = 0xFFFFFFFF', '4 byte 모두 읽음'))]),
    S=dict(concl='저장 크기를 1 넘긴 값은 윗 bit가 버려지고, RAM 양 끝 주소에도 정확히 저장된다', ns=(365, 405),
           sig='pc · mem_control · daddr · dwdata · dwe · data_mem[0]~[3], [252]~[255]',
           code=['char *ram = 0x00;', 'int w = 0xFFFFFFFF;', 'int h = 0x10000;', 'int b = 0x100;', '', '*(int   *)(ram + 0xFC) = w;',
                 '*(short *)(ram + 0x02) = h;', '*(char  *)(ram + 0x00) = b;'],
           cases=[(5, 'RAM 마지막 word 252', '256 byte의 끝 = 252 ~ 255 (0xFC ~)', ('sw   s4, 252(s0)', 'M[252~255] = x20'), ('FF FF FF FF', 'M[252] ~ M[255]')),
                  (6, 'half 최댓값 + 1 = 0x10000', '16 bit에 못 담는 첫 값', ('sh   s5, 2(s0)', 'M[2~3] = x21[15:0]'), ('00 00', 'M[2] ~ M[3], bit 16 버림')),
                  (7, 'byte 최댓값 + 1 = 0x100', '8 bit에 못 담는 첫 값, 첫 주소 0', ('sb   s6, 0(s0)', 'M[0] = x22[7:0]'), ('00', 'M[0]만 바뀜, M[1] = AA 그대로'))]),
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
             cases=[(5, 'ROM 마지막 word 0x320', '201 word의 끝, 앞으로 점프', ('jal  ra, +592', 'PC 208'), ('PC = 800 (0x320)', 'ra = 212 (복귀 주소)')),
                    (1, 'ROM 끝 → 앞쪽 0x008', 'imm 부호 bit = 1, 가장 먼 뒤로 점프', ('jal  x0, -792', 'PC 800'), ('PC = 8 (0x008)', 'imm = -792')),
                    (3, 'rd = x0', '값이 바뀌면 안 되는 0번 레지스터', ('jal  x0, +232', 'PC 8'), ('PC = 240 (0x0F0)', 'ra = 212 그대로'))]),
    JALR=dict(concl='홀수 주소 0x00D를 넣어도 bit 0을 지워 0x00C로 점프한다', ns=(625, 665),
              sig='pc · opcode · alu_0(rs1) · alu_result · jalr_src · pc_branch(다음 PC) · wb_src · WD · x1(ra)',
              code=['void leaf(void) { }   // 0x00C', '', '// 0x00C, 0x00D', 'void (*even)(void) = leaf;', 'void (*odd)(void)  = leaf + 1;',
                    '', 'even();', 'odd();'],
              cases=[(6, '짝수 주소 0x00C', 'x9 = 12, bit 0 = 0', ('jalr ra, 0(s1)', 'PC 272'), ('PC = 12 (0x00C)', 'ra = 276')),
                     (7, '홀수 주소 0x00D', 'x18 = 13, bit 0 = 1 (쓸 수 없는 주소)', ('jalr ra, 0(s2)', 'PC 276'), ('PC = 12 (0x00C)', '13 & ~1 = 12')),
                     (0, 'rd = x0  (ret)', '값이 바뀌면 안 되는 0번 레지스터', ('jalr x0, 0(ra)', 'PC 12  (2회)'), ('PC = 276, 280', 'PC + 4는 저장하지 않음'))]),
    LUI=dict(concl='LUI는 imm을 상위 20 bit에 넣고, 하위 12 bit는 ADDI로 더해 32 bit 상수를 만든다', ns=(665, 725),
             sig='opcode · imm_extend · wb_src · write_en · rd · x15(a5)',
             code=['int r;', '', 'r = 0x00001000;', 'r = 0x7FFFF000;', 'r = 0x80000000;', 'r = 0xFFFFF000;', 'r = 0x6FFFF123;'],
             cases=[(2, 'imm 0x00001', '0이 아닌 최솟값', ('lui  a5, 0x00001', 'x15 = imm'), ('a5 = 0x00001000', '하위 12 bit = 0')),
                    (3, 'imm 0x7FFFF', '부호 bit = 0인 마지막 값', ('lui  a5, 0x7FFFF', 'x15 = imm'), ('a5 = 0x7FFFF000', 'bit 31 = 0')),
                    (4, 'imm 0x80000', '부호 bit = 1이 되는 첫 값', ('lui  a5, 0x80000', 'x15 = imm'), ('a5 = 0x80000000', 'bit 31 = 1')),
                    (5, 'imm 0xFFFFF', '20 bit 최댓값', ('lui  a5, 0xFFFFF', 'x15 = imm'), ('a5 = 0xFFFFF000', '하위 12 bit = 0')),
                    (6, '32 bit 상수 0x6FFFF123', '하위 12 bit가 0이 아니면 명령 2개', ('lui  a5, 0x6FFFF', 'addi a5, a5, 0x123'), ('lui  → 0x6FFFF000', 'addi → 0x6FFFF123'))]),
    AUIPC=dict(concl='imm 20 bit의 양 끝과 부호 경계에서 PC + imm이 모두 맞게 계산된다', ns=(725, 775),
               sig='pc · opcode · imm_extend · pc + imm · wb_src · write_en · rd · x15(a5)',
               code=['// C로는 auipc만 만들 수 없어', '// inline asm 매크로 사용', '', 'AUIPC(r, 0x00000);', 'AUIPC(r, 0x7FFFF);',
                     'AUIPC(r, 0x80000);', 'AUIPC(r, 0xFFFFF);'],
               cases=[(3, 'imm 0x00000', '더하는 값이 없는 최솟값', ('auipc a5, 0x00000', 'PC 0x130'), ('a5 = 0x00000130', 'PC 그대로')),
                      (4, 'imm 0x7FFFF', '가장 큰 양수 (부호 bit = 0)', ('auipc a5, 0x7FFFF', 'PC 0x134'), ('a5 = 0x7FFFF134', '0x134 + 0x7FFFF000')),
                      (5, 'imm 0x80000', '가장 작은 음수 (부호 bit = 1)', ('auipc a5, 0x80000', 'PC 0x138'), ('a5 = 0x80000138', '0x138 + 0x80000000')),
                      (6, 'imm 0xFFFFF', '모든 bit = 1, -1과 같은 값', ('auipc a5, 0xFFFFF', 'PC 0x13C'), ('a5 = 0xFFFFF13C', '0x13C - 0x1000'))]))


import compose
A = 'FBBF24'
# key : 케이스별 [(cycle 시작, 끝)], 케이스별 결과 셀 [(행, 셀 시작 cycle)], hex 표기 {(행, 셀 시작 cycle): 글자}
one = lambda row, c: (row, row, c)
MARK = dict(
    R=([[(0, 1)], [(1, 2)], [(2, 3)], [(3, 5)]], [[one('x15', 1)], [one('x15', 2)], [one('x15', 3)], [one('x15', 4), one('x15', 5)]],
       {('alu_1', 2): '31', ('x15', 3): '-1'}),
    I=([[(0, 1)], [(1, 2)], [(2, 4)]], [[one('x15', 1)], [one('x15', 2)], [one('x15', 3), one('x15', 4)]],
       {('imm_extend', 0): '2047', ('imm_extend', 1): '-2048', ('imm_extend', 2): '1055', ('imm_extend', 3): '31', ('imm_extend', 4): '31',
        ('x15', 1): '2047', ('x15', 2): '-2048', ('x15', 3): '-1'}),
    IL=([[(0, 1)], [(1, 3)], [(3, 5)], [(5, 6)]],
        [[one('x15', 1)], [one('x15', 2), one('x15', 3)], [one('x15', 4), one('x15', 5)], [one('x15', 6)]], {}),
    S=([[(0, 1)], [(1, 2)], [(2, 3)]], [[('m252', 'm255', 1)], [('m2', 'm3', 2)], [one('m0', 3)]], {}),
    B=([[(k, k + 1)] for k in range(4)], [[one('pc', k + 1)] for k in range(4)],
       {('imm_extend', 0): '0x10', ('alu_0', 2): '0xFFFFFFFF', **{('b_taken', k): '1' if k else '0' for k in range(4)}}),
    JAL=([[(0, 1)], [(1, 2)], [(2, 3)]], [[one('pc', 1), one('x1', 1)], [one('pc', 2)], [one('pc', 3)]], {}),
    JALR=([[(0, 1)], [(2, 3)], [(1, 2), (3, 4)]], [[one('pc', 1), one('x1', 1)], [one('pc', 3), one('x1', 3)], [one('pc', 2), one('pc', 4)]], {}),
    LUI=([[(0, 1)], [(1, 2)], [(2, 3)], [(3, 4)], [(4, 6)]], [[one('x15', 1)], [one('x15', 2)], [one('x15', 3)], [one('x15', 4)], [one('x15', 5), one('x15', 6)]], {}),
    AUIPC=([[(k, k + 1)] for k in range(4)], [[one('x15', k + 1)] for k in range(4)], {}))
SRCM = dict(IL=[[('m16', 'm16', 0)], [('m17', 'm17', 1), ('m17', 'm17', 2)], [('m18', 'm19', 3), ('m18', 'm19', 4)], [('m252', 'm255', 5)]],
            JALR=[[one('x9', 0)], [one('x18', 2)], []])
# 위쪽(코드·표)을 줄이고 파형을 키우는 타입 : (코드·표 y, 높이, 파형 y, 높이)
TALL = dict(IL=(1.2, 2.2, 3.5, 3.9), S=(1.2, 2.2, 3.5, 3.9))
NORM = (1.3, 2.65, 4.1, 3.2)


# 결과 칸에 다시 적는 값 (캡처에 찍힌 값 그대로)
VAL = dict(R={('x15', 1): '8000_0000', ('x15', 2): '7fff_ffff', ('x15', 3): 'ffff_ffff', ('x15', 4): '1', ('x15', 5): '0'},
           I={('x15', 1): '7ff', ('x15', 2): 'ffff_f800', ('x15', 3): 'ffff_ffff', ('x15', 4): '1'},
           IL={('x15', k + 1): v for k, v in enumerate(['7f', 'ffff_ff80', '80', 'ffff_8000', '8000', 'ffff_ffff'])},
           S={**{(f'm{252 + k}', 1): 'ff' for k in range(4)}, ('m2', 2): '0', ('m3', 2): '0', ('m0', 3): '0'},
           B={('pc', 1): 'c4', ('pc', 2): 'cc', ('pc', 3): 'c8', ('pc', 4): 'd0'},
           JAL={('pc', 1): '800', ('pc', 2): '8', ('pc', 3): '240', ('x1', 1): '212'},
           JALR={('pc', 1): '12', ('pc', 2): '276', ('pc', 3): '12', ('pc', 4): '280', ('x1', 1): '276', ('x1', 3): '280'},
           LUI={('x15', k + 1): v for k, v in enumerate(['1000', '7fff_f000', '8000_0000', 'ffff_f000', '6fff_f000', '6fff_f123'])},
           AUIPC={('x15', k + 1): v for k, v in enumerate(['130', '7fff_f134', '8000_0138', 'ffff_f13c'])})
ABI = {'x15': 'x15 (a5)', 'x1': 'x1 (ra)', 'x9': 'x9 (s1)', 'x18': 'x18 (s2)'}


def wave(sl, key):
    """파형 그림을 깔고, 케이스 번호 -> 강조 도형 목록을 만드는 함수를 돌려준다"""
    _, _, sy, sh = TALL.get(key, NORM)
    m = compose.compose(key, 12.63 / (sh - 0.05))
    cyc, res, hx = MARK[key]
    sx = 0.35
    f = min(12.63 / m['W'], sh / m['H'])
    X, Y = (lambda p: sx + p * f), (lambda p: sy + p * f)
    nm = sl.shapes.add_picture(HERE + f'wave4/{key}.png', Inches(sx), Inches(sy), width=Inches(m['W'] * f))
    nm.name = f'파형 {key}'
    cwp = 8.4                                             # hex 표기 글자 폭 (px)
    pt = cwp / 0.5498 * f * 72
    for (row, c0), v in hx.items():                      # 10진수·부호 표시 값 옆에 hex 표기
        if row == 'b_taken':
            A0 = m['X0'] + m['cw'] * c0
            text(sl, X(A0), Y(m['y'][row]), m['cw'] * f, 28 * f, [[(v, dict(size=round(pt, 1), bold=True, color=A, font=MONO))]], align='c')
            continue
        a, b, A0, Z0 = m['cells'][(row, c0)]
        w = (len(v) + 1) * cwp + 4
        assert b + 4 + w <= Z0 + 1, (key, row, c0, v, b, w, Z0)
        text(sl, X(b + 4), Y(m['y'][row]), w * f, 28 * f, [[('=' + v, dict(size=round(pt, 1), bold=True, color=A, font=MONO))]]
             ).text_frame.word_wrap = False

    for row, lab in ABI.items():                          # 레지스터 이름은 asm 과 맞춤
        if row in m['y']:
            box(sl, X(2), Y(m['y'][row]), (m['X0'] - 8) * f, 28 * f, [[(lab, dict(size=round(pt * 1.12, 1), bold=True, color='22D3EE', font=MONO))]],
                fill='000000', align='r', margin=0.03)
    if key in ('R', 'I', 'IL', 'S', 'AUIPC'):
        q = m['X0'] + m['cw'] * (m['ncy'] - 1)
        text(sl, X(q), Y(1), m['cw'] * f, 22 * f, [[('마지막 명령 반복', dict(size=10, color='9CA3AF'))]], align='c')

    def mark(k):
        c, tint, lite = PAL[CASEC[k]]
        o = []
        bot = m['H'] - 3
        for a, b in cyc[k]:
            xa, xb = m['X0'] + m['cw'] * a, m['X0'] + m['cw'] * b
            o.append(box(sl, X(xa + 2), Y(14), (xb - xa - 4) * f, (bot - 14) * f, '', fill=c, alpha=10, line=lite, lw=1.5))
            o.append(box(sl, X((xa + xb) / 2) - 0.13, Y(14) - 0.13, 0.26, 0.26, str(k + 1), fill=c, shape=MSO_SHAPE.OVAL, size=11, bold=True,
                         color='FFFFFF', align='c', margin=0))
        def cell(r0, r1, c0):
            _, _, A0, Z0 = m['cells'][(r0, c0)]
            y0, y1 = m['y'][r0], m['y'][r1] + 28
            return X(A0 + 4), Y(y0 - 1), (Z0 - A0 - 8) * f, (y1 - y0 + 2) * f
        for q in SRCM.get(key, [[]] * 9)[k]:               # 읽는 값 : 점선
            o.append(box(sl, *cell(*q), '', line=lite, lw=2, dash='dash'))
        for q in res[k]:                                   # 다음 clk 에 저장되는 결과 : 색을 채운 칸 + 케이스 번호
            x, y, w, h = cell(*q)
            o.append(box(sl, x, y, w, h, '', fill=c, line='FFFFFF', lw=2.25))
            ys = list(m['y'])
            for rw in ys[ys.index(q[0]):ys.index(q[1]) + 1]:
                g = [(VAL[key][(rw, q[2])], dict(size=round(pt * 1.12, 1), bold=True, color='FFFFFF', font=MONO))]
                if (rw, q[2]) in hx:
                    g.append((' =' + hx[(rw, q[2])], dict(size=round(pt, 1), bold=True, color='FDE68A', font=MONO)))
                tb = text(sl, x + 0.26, Y(m['y'][rw]), w - 0.3, 28 * f, [g], align='c')
                tb.text_frame.word_wrap = False
                o.append(tb)
            d = 0.22
            o.append(box(sl, x + 0.06, y + (h - d) / 2, d, d, str(k + 1), fill='FFFFFF', shape=MSO_SHAPE.OVAL, size=10, bold=True, color=c,
                         align='c', margin=0))
        return o
    return mark


def slide_edge(t):
    e = B[t['key']]
    sl = prs.slides.add_slide(BLANK)
    header(sl, t['title2'].replace('C code simulation', '경계값 simulation'), e['concl'])
    chip(sl, '타입별 동작  ·  경계값 simulation')
    cx, cw = 0.35, 4.1
    cy, ch = TALL.get(t['key'], NORM)[:2]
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
    wv = wave(sl, t['key']) if t['key'] in MARK else None
    for k, (lno, b1, b2, asm, res) in enumerate(e['cases']):
        c, tint, lite = PAL[CASEC[k]]
        y = cy + 0.34 + rh * k
        a, b = lno if isinstance(lno, tuple) else (lno, lno)
        m = max(len(s) for s in code[a:b + 1])
        assert cx + 0.45 + cwid * m + 0.14 < cx + cw, (t['key'], code[a])
        pc = asm[1].startswith(('PC', 'x1', 'M['))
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
        if wv:
            ins += wv(k)
        an.click(ins=ins)
    if t['key'] not in MARK:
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
slides, old = list(prs.slides), list(sldIdLst)
N = len(old)
at = [7 + 2 * k for k in range(9)]                       # 0-based : 8, 10, ..., 24 번 슬라이드
for t, i in zip(T, at):
    t['ns'] = B[t['key']]['ns']
    assert t['title2'].replace('C code simulation', '경계값 simulation') in txt(slides[i]), i
assert '누락 자료 리포트' in txt(slides[-1])
renum = lambda: prs.part.rename_slide_parts([x.get(qn('r:id')) for x in sldIdLst])


def REPORT6():
    sl = prs.slides.add_slide(BLANK)
    header(sl, '누락 자료 리포트  ·  추가 캡처 목록', '남은 것은 LUI, AUIPC 파형 2건')
    chip(sl, '작업용 · 발표 전 삭제')
    rows = [['구간', '슬라이드', 'Verdi rc', '시간 (ns)', '보여줄 케이스']]
    for k, t in enumerate(T):
        if t['key'] not in MARK:
            rows.append([t['key'], str(at[k] + 1), f"rc/{t['key']}.rc", f"{t['ns'][0]} ~ {t['ns'][1]}", 'imm 20 bit 양 끝 · 부호'])
    table(sl, 0.4, 1.35, [2.2, 1.2, 4.4, 1.6, 3.1], rows, 0.5, 'red', size=13, left=())
    text(sl, 0.4, 3.1, 12.5, 0.5, [[('위치  ', dict(bold=True, color='2563EB')), ('서버 06_type_cap_v4 : novas.fsdb', {})]], size=13, anchor='t')


pairs = []
for t, i in zip(T, at):
    if t['key'] in ('LUI', 'AUIPC'):
        slide_edge(t)
        pairs.append(old[i])
new = list(sldIdLst)[N:]
P14 = 'http://schemas.microsoft.com/office/powerpoint/2010/main'
for o, n in zip(pairs, new):
    for e in prs.part._element.iter(f'{{{P14}}}sldId'):   # 구역 목록의 id 교체
        if e.get('id') == o.get('id'):
            e.set('id', n.get('id'))
    sldIdLst.remove(n)
    sldIdLst.replace(o, n)
    prs.part.drop_rel(o.get(qn('r:id')))
last = sldIdLst[-1]                                      # 빠진 캡처가 없으므로 누락 자료 리포트 삭제
for e in list(prs.part._element.iter(f'{{{P14}}}sldId')):
    if e.get('id') == last.get('id'):
        e.getparent().remove(e)
sldIdLst.remove(last)
for e in list(prs.part._element.iter(f'{{{P14}}}section')):
    if not len(list(e.iter(f'{{{P14}}}sldId'))):
        e.getparent().remove(e)
prs.part.drop_rel(last.get(qn('r:id')))
renum()
prs.save(OUT)
print('saved', OUT, len(sldIdLst))
