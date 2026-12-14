# asm-analysis slide engine : C code (left) · asm (middle) · Register + Stack (right)
# exec'd from build.py (helpers box/text/arrow/header/Anim/build_timing/MONO/INK/MUTED in scope)
import re as _re

PAL = {
    'slate': ('64748B', 'E2E8F0', 'CBD5E1'), 'red': ('DC2626', 'FEE2E2', 'FCA5A5'),
    'blue': ('2563EB', 'DBEAFE', '93C5FD'), 'amber': ('D97706', 'FEF3C7', 'FCD34D'),
    'teal': ('0891B2', 'CFFAFE', '67E8F9'), 'purple': ('7C3AED', 'EDE9FE', 'C4B5FD'),
    'green': ('059669', 'D1FAE5', '6EE7B7'), 'pink': ('DB2777', 'FCE7F3', 'F9A8D4'),
    'indigo': ('4F46E5', 'E0E7FF', 'A5B4FC'),
}
CNUM = '①②③④⑤⑥⑦⑧⑨⑩'

C_FULL = [
    'void main(void) {',
    '  int data[6] = {5,3,1,2,4};',
    '  int lui = 0;',
    '  bubble_sort(data, 5);',
    '  lui = 0x12345678;',
    '  while (1);',
    '}',
    'int bubble_sort(int *arr, int num) {',
    '  for (int j = 0; j < num-1; j++) {',
    '    for (int i = 0; i < num-1-j; i++) {',
    '      if (arr[i] < arr[i+1])',
    '        swap(&arr[i], &arr[i+1]);',
    '    }',
    '  }',
    '  return 0;',
    '}',
    'void swap(int *a, int *b) {',
    '  int temp;',
    '  temp = *a;',
    '  *a = *b;',
    '  *b = temp;',
    '}',
]
KW = {'void', 'int', 'for', 'if', 'while', 'return'}
FN = {'main', 'bubble_sort', 'swap'}

# geometry
CX, CY, CW_, CH = 0.35, 1.32, 4.0, 5.9          # C panel
AX, AW = 4.5, 4.8                                # asm panel
RX = 9.45                                        # right column
C_LH, C_PT = 0.25, 10
CHW = 0.5498 * C_PT / 72                         # Consolas advance width (in)
C_TX = CX + 0.42


def col(k):
    return PAL[k]


def chip(sl, t):
    text(sl, 9.0, 0.3, 3.95, 0.3, [[(t, dict(size=11, bold=True, color=MUTED))]], align='r')


def c_panel(sl, static_lines):
    box(sl, CX, CY, CW_, CH, '', fill='262B36', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.02)
    text(sl, CX + CW_ - 1.2, CY + 0.06, 1.1, 0.22, [[('func.c', dict(size=9, color='8B95A7', font=MONO))]],
         align='r')
    y0 = CY + 0.3
    for i in static_lines:
        box(sl, CX + 0.36, y0 + i * C_LH, CW_ - 0.46, C_LH, '', fill='FFFFFF', alpha=9)
    for i, ln in enumerate(C_FULL):
        runs = []
        for tok in _re.findall(r'\s+|[A-Za-z_]\w*|0x[0-9a-fA-F]+|\d+|.', ln):
            c = 'C084FC' if tok in KW else '7DD3FC' if tok in FN else 'FBBF24' if _re.fullmatch(r'0x\w+|\d+', tok) \
                else 'E5E7EB'
            runs.append((tok, dict(color=c)))
        text(sl, C_TX, y0 + i * C_LH, CW_ - 0.5, C_LH, [runs], font=MONO, size=C_PT)
    return y0


def c_mark(sl, y0, line, sub, ck, num, with_badge):
    ln = C_FULL[line]
    if sub is None:
        s = len(ln) - len(ln.lstrip())
        e = len(ln)
    else:
        s = ln.index(sub)
        e = s + len(sub)
    c, tint, lite = col(ck)
    shapes = [box(sl, C_TX + s * CHW - 0.04, y0 + line * C_LH + 0.01, (e - s) * CHW + 0.08, C_LH - 0.02, '',
                  fill=c, alpha=28, line=lite, lw=2, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)]
    if with_badge:
        shapes.append(box(sl, CX + 0.08, y0 + line * C_LH + 0.015, 0.22, 0.22, str(num), fill=c,
                          shape=MSO_SHAPE.OVAL, size=9, bold=True, color='FFFFFF', align='c', margin=0))
    return shapes


def asm_panel(sl, groups, phcol):
    box(sl, AX, CY, AW, CH, '', fill='262B36', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.02)
    text(sl, AX + AW - 1.6, CY + 0.06, 1.5, 0.22, [[('func.dump', dict(size=9, color='8B95A7', font=MONO))]],
         align='r')
    nrows = sum(len(g[2]) for g in groups)
    nsep = sum(1 for g in groups if g[1])
    LH = min(0.3, (CH - 0.45 - nsep * 0.27 - len(groups) * 0.08) / nrows)
    pt = 11 if LH >= 0.225 else 10
    yy = CY + 0.36
    cur = {}
    for num, sep, rows in groups:
        c, tint, lite = col(phcol[num])
        if sep:
            text(sl, AX + 0.45, yy - 0.02, AW - 0.6, 0.26, [[(sep, dict(color='8B95A7', size=10))]], font=MONO)
            yy += 0.27
        gh = LH * len(rows)
        box(sl, AX + 0.08, yy - 0.025, AW - 0.16, gh + 0.05, '', fill=c, alpha=24,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=min(0.3, 0.05 / max(gh, 0.1)))
        box(sl, AX + 0.13, yy + gh / 2 - 0.13, 0.26, 0.26, str(num), fill=c, shape=MSO_SHAPE.OVAL, size=10,
            bold=True, color='FFFFFF', align='c', margin=0)
        for cx, cw, ci, colr in [(0.45, 0.45, 0, '8B95A7'), (0.92, 2.1, 1, 'F3F4F6'), (3.0, 1.75, 2, lite)]:
            lines = [[(r[ci] + (':' if ci == 0 else ''), dict(color=colr, bold=(ci == 2)))] for r in rows]
            t = text(sl, AX + cx, yy, cw, gh, lines, font=MONO, size=pt, anchor='t')
            for p in t.text_frame.paragraphs:
                p.line_spacing = Pt(LH * 72)
        cur[num] = box(sl, AX + 0.04, yy - 0.06, AW - 0.08, gh + 0.12, '', line=lite, lw=2.5,
                       shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=min(0.3, 0.06 / max(gh, 0.1)))
        yy += gh + 0.08
    return cur


def reg_panel(sl, regs, chg, phcol, steps):
    text(sl, RX, CY - 0.02, 3.5, 0.3, [[('Register', dict(size=14, bold=True))]])
    pos = {}
    for i, (ab, xn, init) in enumerate(regs):
        x = RX + (i % 2) * 1.8
        y = CY + 0.34 + (i // 2) * 0.44
        box(sl, x, y, 0.62, 0.4, [[(ab, dict(size=12, bold=True, font=MONO))], [(xn, dict(size=7, color=MUTED,
                                                                                         font=MONO))]],
            fill='F1F5F9', line='CBD5E1', align='c', margin=0)
        box(sl, x + 0.62, y, 1.1, 0.4, init, fill='FFFFFF', line='CBD5E1', size=12 if len(init) < 7 else 10,
            color='9CA3AF' if init == 'X' else INK, font=MONO, align='c', margin=0.02)
        pos[ab] = (x + 0.62, y)
    for num, lst in chg.items():
        c, tint, lite = col(phcol[num])
        for ab, v in lst:
            x, y = pos[ab]
            steps[num].append(box(sl, x, y, 1.1, 0.4, v, fill=tint, line=c, lw=1.25,
                                  size=12 if len(v) < 7 else 10 if len(v) < 11 else 9, bold=True, font=MONO,
                                  align='c', margin=0.02))
    return CY + 0.34 + ((len(regs) + 1) // 2) * 0.44


def stack_panel(sl, top, spec, phcol, steps, outs, title='Stack'):
    """spec: rows, fills{num:[(key,label)]}, ptrs[(label,('top'|'bot',key),num_in|None,num_out|None)],
       frames[(key_top,key_bot,label,num|None,ck)], reads{num:[(key,label)]}, static{key:(label,ck)}"""
    text(sl, RX, top, 3.6, 0.3, [[(title, dict(size=14, bold=True)), (spec.get('sub', ''), dict(size=11,
                                                                                               color=MUTED))]])
    rows = spec['rows']
    units = sum(1.4 if r[0] == 'block' else 0.55 if r[0] == 'gap' else 1 for r in rows)
    y = top + 0.38
    sh = min(0.34, (7.22 - y) / units)
    sx, sw = RX + 0.66, 2.0
    ypos = {}
    for r in rows:
        if r[0] == 'slot':
            a = r[1]
            text(sl, RX, y, 0.6, sh, f'M[{a}]', size=9, font=MONO, color=MUTED, align='r')
            st = spec.get('static', {}).get(a)
            if st:
                lab, ck = st
                c, tint, lite = col(ck)
                box(sl, sx, y, sw, sh, lab, fill=tint, line=c, lw=0.75, size=10, bold=True, font=MONO, align='c',
                    margin=0)
            else:
                box(sl, sx, y, sw, sh, '', fill='FFFFFF', line='CBD5E1', lw=0.75)
            ypos[a] = (y, y + sh)
            y += sh
        elif r[0] == 'block':
            h = sh * 1.4
            box(sl, sx, y, sw, h, [[(r[2], dict(size=10, bold=True, color='475569'))],
                                   [(r[3], dict(size=8, color=MUTED, font=MONO))]],
                fill='E2E8F0', line='94A3B8', align='c', margin=0)
            text(sl, RX, y, 0.6, h, r[4] if len(r) > 4 else '', size=8, font=MONO, color=MUTED, align='r')
            ypos[r[1]] = (y, y + h)
            y += h
        else:
            h = sh * 0.55
            text(sl, sx, y, sw, h, r[1] if len(r) > 1 else '⋮', size=8, color=MUTED, align='c')
            y += h
    px = sx + sw
    for num, lst in spec.get('fills', {}).items():
        c, tint, lite = col(phcol[num])
        for key, lab in lst:
            y0, y1 = ypos[key]
            steps[num].append(box(sl, sx, y0, sw, y1 - y0, lab, fill=tint, line=c, lw=1.25, size=10, bold=True,
                                  font=MONO, align='c', margin=0))
    for num, lst in spec.get('covers', {}).items():
        for key_t, key_b, lab in lst:
            y0, y1 = ypos[key_t][0], ypos[key_b][1]
            steps[num].append(box(sl, sx - 0.03, y0, sw + 0.06, y1 - y0, [[(lab, dict(size=12, bold=True,
                                  color='64748B'))]], fill='F1F5F9', line='94A3B8', lw=1.5, dash='dash', align='c'))
    for key_t, key_b, lab, num, ck in spec.get('frames', []):
        c, tint, lite = col(ck)
        y0, y1 = ypos[key_t][0], ypos[key_b][1]
        fr = [box(sl, sx - 0.03, y0 - 0.02, sw + 0.06, y1 - y0 + 0.04, '', line=c, lw=2, dash='dash'),
              text(sl, RX - 0.05, y1 + 0.01, 0.7, 0.2, [[(lab, dict(size=8, bold=True, color=c))]], align='r')]
        if num:
            steps[num] += fr
    for lab, (edge, key), n_in, n_out in spec.get('ptrs', []):
        y0, y1 = ypos[key]
        yy = y0 if edge == 'top' else y1
        ck = phcol[n_in] if n_in else 'slate'
        c = col(ck)[0]
        s = [arrow(sl, px + 0.42, yy, px + 0.04, yy, c, w=2),
             text(sl, px + 0.45, yy - 0.13, 0.75, 0.26, [[(lab, dict(size=10, bold=True, color=c, font=MONO))]])]
        if n_in:
            steps[n_in] += s
        if n_out:
            outs[n_out] += s
    reads = {}
    for num, lst in spec.get('reads', {}).items():
        c, tint, lite = col(phcol[num])
        for key, lab in lst:
            y0, y1 = ypos[key]
            s = [box(sl, sx - 0.03, y0, sw + 0.06, y1 - y0, '', line=c, lw=2.25),
                 box(sl, px + 0.06, (y0 + y1) / 2 - 0.12, 0.8, 0.24, lab, fill=c, size=9, bold=True,
                     color='FFFFFF', font=MONO, align='c', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.4, margin=0)]
            steps[num] += s
            reads.setdefault(num, []).extend(s)
    return reads


def asm_slide2(chip_t, title, concl, phases, groups, c_hl, regs, regchg, stack, stack_title='Stack'):
    sl = prs.slides.add_slide(BLANK)
    header(sl, title, concl)
    chip(sl, chip_t)
    phcol = {n: ck for n, ck in phases}
    order = [n for n, _ in phases]
    steps = {n: [] for n in order}
    outs = {n: [] for n in order}
    allines = sorted({ln for n in order for ln, _ in c_hl.get(n, [])})
    y0 = c_panel(sl, allines)
    cmarks = {}
    for n in order:
        cmarks[n] = []
        for k, (ln, sub) in enumerate(c_hl.get(n, [])):
            cmarks[n] += c_mark(sl, y0, ln, sub, phcol[n], n, k == 0)
    cur = asm_panel(sl, groups, phcol)
    rb = reg_panel(sl, regs, regchg, phcol, steps)
    reads = stack_panel(sl, rb + 0.1, stack, phcol, steps, outs, stack_title)
    an = Anim()
    prev = None
    for n in order:
        o = outs[n] + ([cur[prev]] + cmarks[prev] + reads.get(prev, []) if prev else [])
        an.click(ins=[cur[n]] + cmarks[n] + steps[n], outs=o)
        prev = n
    build_timing(sl, an)
    return sl


# =====================================================================================
MAIN_BLOCK = ('block', 'main', 'main frame', 'data[0~5] · lui', 'M[208~]')


def S11():
    ph = [(1, 'slate'), (2, 'red'), (3, 'blue'), (4, 'amber')]
    asm_slide2(
        '① main 진입', 'instruction 0x00 – 0x54  ·  main 진입과 stack frame 생성',
        'SP를 48 B 내려 main frame을 열고, s0 기준 음수 offset으로 data[6]·lui를 0 초기화 → 값 저장', ph,
        [(1, None, [('00', 'li   sp, 256', 'sp = 256')]),
         (2, None, [('04', 'addi sp, sp, -48', 'sp = 208'), ('08', 'sw   ra, 44(sp)', 'M[252] ← ra'),
                    ('0c', 'sw   s0, 40(sp)', 'M[248] ← s0'), ('10', 'addi s0, sp, 48', 's0 = 256')]),
         (3, None, [(f'{0x14 + 4 * k:02x}', f'sw   zero, {-44 + 4 * k}(s0)', f'M[{212 + 4 * k}] = 0')
                    for k in range(6)]),
         (4, None, sum([[(f'{0x2c + 8 * k:02x}', f'li   a5, {v}', f'a5 = {v}'),
                         (f'{0x30 + 8 * k:02x}', f'sw   a5, {-44 + 4 * k}(s0)', f'M[{212 + 4 * k}] = {v}')]
                        for k, v in enumerate([5, 3, 1, 2, 4])], []) +
          [('54', 'sw   zero, -20(s0)', 'M[236] = 0')])],
        {1: [(0, None)], 2: [(0, None)], 3: [(1, 'int data[6]')], 4: [(1, '{5,3,1,2,4}'), (2, None)]},
        [('ra', 'x1', 'X'), ('sp', 'x2', 'X'), ('s0', 'x8', 'X'), ('a5', 'x15', 'X')],
        {1: [('sp', '256')], 2: [('sp', '208'), ('s0', '256')], 4: [('a5', '5→3→1→2→4')]},
        dict(sub='  main frame', rows=[('slot', a) for a in range(252, 207, -4)],
             fills={2: [(252, 'ra = X'), (248, 's0 = X')], 3: [(212 + 4 * k, f'data[{k}] = 0') for k in range(6)],
                    4: [(212 + 4 * k, f'data[{k}] = {v}') for k, v in enumerate([5, 3, 1, 2, 4])] +
                       [(236, 'lui = 0')]},
             ptrs=[('sp', ('top', 252), 1, 2), ('sp', ('bot', 208), 2, None), ('s0', ('top', 252), 2, None)],
             frames=[(252, 208, '48 B', 2, 'red')]))


SEC2 = [(1, 'teal'), (2, 'purple'), (3, 'red'), (4, 'green'), (5, 'blue'), (6, 'amber'), (7, 'slate')]
BUB = [('slot', a) for a in range(204, 159, -4)]


def S13():
    asm_slide2(
        '② bubble_sort 진입', 'instruction 0x58 – 0x8c  ·  bubble_sort 호출과 frame 생성',
        'a0·a1에 인자를 싣고 jal로 점프 → sp를 48 B 더 내려 main frame 아래에 bubble frame을 쌓는다', SEC2[:4],
        [(1, None, [('58', 'addi a5, s0, -44', 'a5 = 212'), ('5c', 'li   a1, 5', 'a1 = 5'),
                    ('60', 'mv   a0, a5', 'a0 = 212')]),
         (2, None, [('64', 'jal  ra, 0x78', 'ra = 0x68')]),
         (3, '↓ PC → 0x78  <bubble_sort>', [('78', 'addi sp, sp, -48', 'sp = 160'), ('7c', 'sw   ra, 44(sp)', 'M[204] ← ra'),
                                            ('80', 'sw   s0, 40(sp)', 'M[200] ← s0'), ('84', 'addi s0, sp, 48', 's0 = 208')]),
         (4, None, [('88', 'sw   a0, -36(s0)', 'M[172] ← a0'), ('8c', 'sw   a1, -40(s0)', 'M[168] ← a1')])],
        {1: [(3, 'data, 5')], 2: [(3, 'bubble_sort')], 3: [(7, 'int bubble_sort')], 4: [(7, 'int *arr, int num')]},
        [('ra', 'x1', 'X'), ('sp', 'x2', '208'), ('s0', 'x8', '256'), ('a0', 'x10', 'X'), ('a1', 'x11', 'X'),
         ('a5', 'x15', '4')],
        {1: [('a5', '212'), ('a1', '5'), ('a0', '212')], 2: [('ra', '0x68')], 3: [('sp', '160'), ('s0', '208')]},
        dict(sub='  main → bubble_sort', rows=[MAIN_BLOCK] + BUB,
             fills={3: [(204, 'ra = 0x68'), (200, 's0 = 256')], 4: [(172, 'arr = 212'), (168, 'num = 5')]},
             ptrs=[('sp', ('top', 204), None, 3), ('s0', ('top', 'main'), None, 3),
                   ('sp', ('bot', 160), 3, None), ('s0', ('top', 204), 3, None)],
             frames=[(204, 160, '48 B', 3, 'red')]))


BUB_STATIC = {204: ('ra = 0x68', 'red'), 200: ('s0 = 256', 'red'), 172: ('arr = 212', 'green'),
              168: ('num = 5', 'green')}


def S14():
    asm_slide2(
        '② bubble_sort 진입', 'instruction 0x90 – 0x13c  ·  for 루프 진입',
        'j = 0을 M[188]에 두고 조건 검사(0x130)로 점프 → j < num-1 이 참이라 0x98로 와서 i = 0을 M[184]에 둔다',
        SEC2[4:],
        [(5, None, [('90', 'sw   zero, -20(s0)', 'M[188] = 0'), ('94', 'j    0x130', 'PC → 0x130')]),
         (6, '↓ 조건 검사  j < num-1 ?', [('130', 'lw   a5, -40(s0)', 'a5 = 5'), ('134', 'addi a5, a5, -1', 'a5 = 4'),
                                       ('138', 'lw   a4, -20(s0)', 'a4 = 0'), ('13c', 'blt  a4, a5, 0x98', '0<4 → 0x98')]),
         (7, '↓ taken : 안쪽 루프 진입', [('98', 'sw   zero, -24(s0)', 'M[184] = 0'), ('9c', 'j    0x10c', 'PC → 0x10c')])],
        {5: [(8, 'int j = 0')], 6: [(8, 'j < num-1')], 7: [(9, 'int i = 0')]},
        [('pc', '', '0x90'), ('sp', 'x2', '160'), ('s0', 'x8', '208'), ('a4', 'x14', 'X'), ('a5', 'x15', '212')],
        {5: [('pc', '0x130')], 6: [('a5', '5 → 4'), ('a4', '0'), ('pc', '0x98')], 7: [('pc', '0x10c')]},
        dict(sub='  main → bubble_sort', rows=[MAIN_BLOCK] + BUB, static=BUB_STATIC,
             fills={5: [(188, 'j = 0')], 7: [(184, 'i = 0')]},
             reads={6: [(168, 'num'), (188, 'j')]},
             ptrs=[('sp', ('bot', 160), None, None), ('s0', ('top', 204), None, None)],
             frames=[(204, 160, '48 B', None, 'red')]))


# ---------------- section 3 : inner loop ----------------
SEC3 = [(1, 'amber'), (2, 'teal'), (3, 'purple'), (4, 'green')]
DATA_ROWS = [('slot', a) for a in (228, 224, 220, 216, 212)]


def data_static(vals):
    return {212 + 4 * k: (f'data[{k}] = {v}', 'slate') for k, v in enumerate(vals)}


def S15():
    st = data_static([5, 3, 1, 2, 4])
    st.update({188: ('j = 0', 'blue'), 184: ('i = 0', 'slate'), 172: ('arr = 212', 'green'), 168: ('num = 5', 'green')})
    asm_slide2(
        '③ 안쪽 루프', 'instruction 0x10c → 0xa0 → 0x100  ·  안쪽 루프 1회전 (j = 0, i = 0)',
        'i < num-1-j 검사 → 주소 계산으로 arr[i]·arr[i+1]을 읽어 비교 → 5 ≥ 3 이라 swap 없이 i++', SEC3,
        [(1, None, [('10c', 'lw   a5, -40(s0)', 'a5 = 5'), ('110', 'addi a4, a5, -1', 'a4 = 4'),
                    ('114', 'lw   a5, -20(s0)', 'a5 = 0  (j)'), ('118', 'sub  a5, a4, a5', 'a5 = 4'),
                    ('11c', 'lw   a4, -24(s0)', 'a4 = 0  (i)'), ('120', 'blt  a4, a5, 0xa0', '0<4 → 0xa0')]),
         (2, None, [('a0', 'lw   a5, -24(s0)', 'a5 = 0  (i)'), ('a4', 'slli a5, a5, 2', 'a5 = 0'),
                    ('a8', 'lw   a4, -36(s0)', 'a4 = 212'), ('ac', 'add  a5, a4, a5', 'a5 = 212'),
                    ('b0', 'lw   a4, 0(a5)', 'a4 = 5')]),
         (3, None, [('b4', 'lw   a5, -24(s0)', 'a5 = 0'), ('b8', 'addi a5, a5, 1', 'a5 = 1'),
                    ('bc', 'slli a5, a5, 2', 'a5 = 4'), ('c0', 'lw   a3, -36(s0)', 'a3 = 212'),
                    ('c4', 'add  a5, a3, a5', 'a5 = 216'), ('c8', 'lw   a5, 0(a5)', 'a5 = 3')]),
         (4, None, [('cc', 'bge  a4, a5, 0x100', '5≥3 → 0x100'), ('100', 'lw   a5, -24(s0)', 'a5 = 0'),
                    ('104', 'addi a5, a5, 1', 'a5 = 1'), ('108', 'sw   a5, -24(s0)', 'M[184] = 1')])],
        {1: [(9, 'i < num-1-j')], 2: [(10, 'arr[i]')], 3: [(10, 'arr[i+1]')], 4: [(10, None), (9, 'i++')]},
        [('pc', '', '0x10c'), ('s0', 'x8', '208'), ('a3', 'x13', 'X'), ('a4', 'x14', '0'), ('a5', 'x15', '4')],
        {1: [('a4', '0'), ('a5', '4'), ('pc', '0xa0')], 2: [('a4', '5')], 3: [('a3', '212'), ('a5', '3')],
         4: [('a5', '1'), ('pc', '0x10c')]},
        dict(sub='  data[] · bubble frame', rows=[('gap', 'main frame : data[]')] + DATA_ROWS +
             [('gap', 'bubble frame')] + [('slot', a) for a in (188, 184, 172, 168)],
             static=st, fills={4: [(184, 'i = 1')]},
             reads={1: [(168, '→ num'), (188, '→ j'), (184, '→ i')], 2: [(212, '→ a4'), (172, '→ arr')],
                    3: [(216, '→ a5')]}))
    # initial i = 0 static (drawn under the fill)


def S16():
    """j = 0 회전 요약 : 반복 표 + data[] 변화"""
    sl = prs.slides.add_slide(BLANK)
    header(sl, 'bubble_sort  ·  안쪽 루프 j = 0 회전 요약',
           'arr[i] < arr[i+1] 인 i = 2, 3에서만 swap 호출 → 가장 작은 1이 맨 뒤로 밀려난다')
    chip(sl, '③ 안쪽 루프')
    y0 = c_panel(sl, [9, 10, 11])
    an = Anim()
    rows = [(0, 5, 3, False, [5, 3, 1, 2, 4]), (1, 3, 1, False, [5, 3, 1, 2, 4]),
            (2, 1, 2, True, [5, 3, 2, 1, 4]), (3, 1, 4, True, [5, 3, 2, 4, 1])]
    TX, TY = 4.6, 1.4
    cols = [('i', 0.6), ('arr[i]', 1.0), ('arr[i+1]', 1.1), ('arr[i] < arr[i+1]', 1.9), ('결과', 1.5),
            ('data[] (실행 후)', 2.3)]
    x = TX
    for h, w in cols:
        box(sl, x, TY, w, 0.42, h, fill='1F2937', size=12, bold=True, color='FFFFFF', align='c', margin=0)
        x += w
    RH = 0.62
    for k, (i, a, b, sw_, after) in enumerate(rows):
        y = TY + 0.42 + k * RH
        c = PAL['red'] if sw_ else PAL['slate']
        cells = [str(i), str(a), str(b), f'{a} < {b}  →  {"참" if sw_ else "거짓"}',
                 'swap 호출' if sw_ else 'skip', None]
        shp = []
        x = TX
        for (h, w), v in zip(cols, cells):
            if v is None:
                for d, dv in enumerate(after):
                    moved = sw_ and d in (i, i + 1)
                    shp.append(box(sl, x + 0.1 + d * 0.43, y + 0.12, 0.38, 0.38, str(dv),
                                   fill=c[1] if moved else 'FFFFFF', line=c[0] if moved else 'CBD5E1',
                                   lw=1.5 if moved else 0.75, size=13, bold=moved, font=MONO, align='c', margin=0))
            else:
                shp.append(box(sl, x, y, w, RH, v, fill=c[1] if sw_ else 'F8FAFC', line='E2E8F0', size=13,
                               bold=(sw_ and v in ('swap 호출',)) or h == 'i', color=c[0] if sw_ else INK,
                               font=MONO if h != '결과' else KR, align='c', margin=0))
            x += w
        mk = c_mark(sl, y0, 10, None, 'red' if sw_ else 'slate', k + 1, False)
        an.click(ins=shp + mk + (c_mark(sl, y0, 11, None, 'red', k + 1, False) if sw_ else []))
    y = TY + 0.42 + 4 * RH + 0.25
    end = box(sl, TX, y, 8.4, 0.5, [[('i = 4 :  ', dict(bold=True, font=MONO)),
                                     ('i < num-1-j (4 < 4) 거짓 → 안쪽 루프 종료 → j++ (0x124)',
                                      dict())]], fill='F1F5F9', line='94A3B8', size=13, align='c')
    an.click(ins=[end] + c_mark(sl, y0, 8, 'j++', 'blue', 5, False))
    build_timing(sl, an)


# ---------------- section 4 : swap ----------------
SEC4 = [(1, 'amber'), (2, 'teal'), (3, 'purple'), (4, 'red'), (5, 'green'), (6, 'blue'), (7, 'pink'),
        (8, 'indigo'), (9, 'slate')]
BUB_BLOCK = ('block', 'bub', 'bubble frame', 'ra·s0·j·i·arr·num', 'M[160~]')


def S17():
    st = data_static([5, 3, 1, 2, 4])
    st.update({184: ('i = 2', 'slate'), 172: ('arr = 212', 'green')})
    asm_slide2(
        '④ swap 호출', 'instruction 0xcc – 0xfc  ·  swap 호출 준비 (j = 0, i = 2)',
        '1 < 2 라 bge 불성립 → &arr[2] = 220, &arr[3] = 224를 a0·a1에 싣고 jal로 swap 호출 (ra = 0x100)', SEC4[:4],
        [(1, None, [('cc', 'bge  a4, a5, 0x100', '1≥2 ? 아님 → 0xd0')]),
         (2, None, [('d0', 'lw   a5, -24(s0)', 'a5 = 2  (i)'), ('d4', 'slli a5, a5, 2', 'a5 = 8'),
                    ('d8', 'lw   a4, -36(s0)', 'a4 = 212'), ('dc', 'add  a3, a4, a5', 'a3 = 220')]),
         (3, None, [('e0', 'lw   a5, -24(s0)', 'a5 = 2'), ('e4', 'addi a5, a5, 1', 'a5 = 3'),
                    ('e8', 'slli a5, a5, 2', 'a5 = 12'), ('ec', 'lw   a4, -36(s0)', 'a4 = 212'),
                    ('f0', 'add  a5, a4, a5', 'a5 = 224')]),
         (4, None, [('f4', 'mv   a1, a5', 'a1 = 224'), ('f8', 'mv   a0, a3', 'a0 = 220'),
                    ('fc', 'jal  ra, 0x158', 'ra = 0x100')])],
        {1: [(10, None)], 2: [(11, '&arr[i]')], 3: [(11, '&arr[i+1]')], 4: [(11, 'swap'), (16, 'void swap')]},
        [('pc', '', '0xcc'), ('ra', 'x1', '0x68'), ('a0', 'x10', '212'), ('a1', 'x11', '5'), ('a3', 'x13', '212'),
         ('a4', 'x14', '1'), ('a5', 'x15', '2')],
        {1: [('pc', '0xd0')], 2: [('a3', '220'), ('a4', '212')], 3: [('a5', '224')],
         4: [('a1', '224'), ('a0', '220'), ('ra', '0x100'), ('pc', '0x158')]},
        dict(sub='  data[] · bubble frame', rows=[('gap', 'main frame : data[]')] + DATA_ROWS +
             [('gap', 'bubble frame')] + [('slot', a) for a in (184, 172)],
             static=st, reads={2: [(184, '→ i'), (172, '→ arr')], 4: [(220, '← a0'), (224, '← a1')]}))


SWAP = [('slot', a) for a in range(156, 111, -4)]


def S18():
    asm_slide2(
        '④ swap 호출', 'instruction 0x158 – 0x16c  ·  swap frame 생성',
        'sp를 48 B 더 내려 bubble frame 아래에 swap frame을 쌓고, 인자 a = 220 · b = 224 를 저장', SEC4[4:6],
        [(5, '↓ PC → 0x158  <swap>', [('158', 'addi sp, sp, -48', 'sp = 112'), ('15c', 'sw   ra, 44(sp)', 'M[156] ← ra'),
                                      ('160', 'sw   s0, 40(sp)', 'M[152] ← s0'), ('164', 'addi s0, sp, 48', 's0 = 160')]),
         (6, None, [('168', 'sw   a0, -36(s0)', 'M[124] ← a0'), ('16c', 'sw   a1, -40(s0)', 'M[120] ← a1')])],
        {5: [(16, 'void swap')], 6: [(16, 'int *a, int *b')]},
        [('ra', 'x1', '0x100'), ('sp', 'x2', '160'), ('s0', 'x8', '208'), ('a0', 'x10', '220'), ('a1', 'x11', '224')],
        {5: [('sp', '112'), ('s0', '160')]},
        dict(sub='  main → bubble → swap', rows=[MAIN_BLOCK, BUB_BLOCK] + SWAP,
             fills={5: [(156, 'ra = 0x100'), (152, 's0 = 208')], 6: [(124, 'a = 220'), (120, 'b = 224')]},
             ptrs=[('sp', ('top', 156), None, 5), ('s0', ('top', 'bub'), None, 5),
                   ('sp', ('bot', 112), 5, None), ('s0', ('top', 156), 5, None)],
             frames=[(156, 112, '48 B', 5, 'green')]))


def S19():
    st = data_static([5, 3, 1, 2, 4])
    st.update({156: ('ra = 0x100', 'green'), 152: ('s0 = 208', 'green'), 124: ('a = 220', 'blue'),
               120: ('b = 224', 'blue')})
    asm_slide2(
        '④ swap 호출', 'instruction 0x170 – 0x194  ·  swap 본문 (call by pointer)',
        'a·b에 담긴 주소로 main의 data[2]·data[3]을 직접 읽고 써서 1 ↔ 2 교환', SEC4[6:8] + [(9, 'red')],
        [(7, None, [('170', 'lw   a5, -36(s0)', 'a5 = 220  (a)'), ('174', 'lw   a5, 0(a5)', 'a5 = 1  (*a)'),
                    ('178', 'sw   a5, -20(s0)', 'M[140] = 1')]),
         (8, None, [('17c', 'lw   a5, -40(s0)', 'a5 = 224  (b)'), ('180', 'lw   a4, 0(a5)', 'a4 = 2  (*b)'),
                    ('184', 'lw   a5, -36(s0)', 'a5 = 220  (a)'), ('188', 'sw   a4, 0(a5)', 'M[220] = 2')]),
         (9, None, [('18c', 'lw   a5, -40(s0)', 'a5 = 224  (b)'), ('190', 'lw   a4, -20(s0)', 'a4 = 1  (temp)'),
                    ('194', 'sw   a4, 0(a5)', 'M[224] = 1')])],
        {7: [(18, None)], 8: [(19, None)], 9: [(20, None)]},
        [('s0', 'x8', '160'), ('sp', 'x2', '112'), ('a4', 'x14', '212'), ('a5', 'x15', '224')],
        {7: [('a5', '1')], 8: [('a4', '2'), ('a5', '220')], 9: [('a5', '224'), ('a4', '1')]},
        dict(sub='  data[] · swap frame', rows=[('gap', 'main frame : data[]')] + DATA_ROWS +
             [('gap', 'swap frame')] + [('slot', a) for a in (156, 152, 140, 124, 120)],
             static=st, fills={7: [(140, 'temp = 1')], 8: [(220, 'data[2] = 2')], 9: [(224, 'data[3] = 1')]},
             reads={7: [(124, '→ a'), (220, '→ *a')], 8: [(120, '→ b'), (224, '→ *b')], 9: [(140, '→ temp')]}))


def S20():
    st = {156: ('ra = 0x100', 'green'), 152: ('s0 = 208', 'green'), 140: ('temp = 1', 'pink'),
          124: ('a = 220', 'blue'), 120: ('b = 224', 'blue')}
    ph = [(1, 'teal'), (2, 'red'), (3, 'green')]
    sl = asm_slide2(
        '④ swap 호출', 'instruction 0x198 – 0x1a8 → 0x100  ·  swap 복귀',
        '백업한 ra·s0를 복원하고 sp를 48 B 올려 swap frame 해제 → ret으로 0x100(i++)에 복귀', ph,
        [(1, None, [('198', 'nop', ''), ('19c', 'lw   ra, 44(sp)', 'ra = 0x100'), ('1a0', 'lw   s0, 40(sp)', 's0 = 208')]),
         (2, None, [('1a4', 'addi sp, sp, 48', 'sp = 160'), ('1a8', 'ret  (jalr x0, 0(ra))', 'PC → 0x100')]),
         (3, '↓ bubble_sort 로 복귀', [('100', 'lw   a5, -24(s0)', 'a5 = 2'), ('104', 'addi a5, a5, 1', 'a5 = 3'),
                                    ('108', 'sw   a5, -24(s0)', 'M[184] = 3')])],
        {1: [(21, None)], 2: [(21, None), (11, None)], 3: [(9, 'i++')]},
        [('pc', '', '0x198'), ('ra', 'x1', '0x100'), ('sp', 'x2', '112'), ('s0', 'x8', '160'), ('a5', 'x15', '224')],
        {1: [('ra', '0x100'), ('s0', '208')], 2: [('sp', '160'), ('pc', '0x100')], 3: [('a5', '3'), ('pc', '0x10c')]},
        dict(sub='  bubble ← swap', rows=[MAIN_BLOCK, ('block', 'bub', 'bubble frame', 'i = 2  (M[184])', 'M[160~]')] +
             [('slot', a) for a in (156, 152, 148, 144, 140, 136, 132, 128, 124, 120, 116, 112)],
             static=st,
             fills={3: [('bub', 'bubble frame :  i = 3')]},
             covers={2: [(156, 112, 'swap frame 해제')]},
             reads={1: [(156, '→ ra'), (152, '→ s0')]},
             ptrs=[('sp', ('bot', 112), None, 2), ('s0', ('top', 156), None, 1),
                   ('s0', ('top', 'bub'), 1, None), ('sp', ('top', 156), 2, None)]))
    return sl


# ---------------- section 5 : outer loop & return ----------------
def S21():
    st = data_static([5, 3, 2, 4, 1])
    st.update({172: ('arr = 212', 'green'), 168: ('num = 5', 'green')})
    ph = [(1, 'slate'), (2, 'blue'), (3, 'amber'), (4, 'teal')]
    asm_slide2(
        '⑤ 바깥 루프', 'instruction 0x10c – 0x13c → 0x98  ·  바깥 루프 j++',
        'i = 4에서 안쪽 루프 종료 → j++ (j = 1) → j < num-1 참 → i = 0으로 다시 안쪽 루프', ph,
        [(1, None, [('10c', 'lw   a5, -40(s0)', 'a5 = 5'), ('110', 'addi a4, a5, -1', 'a4 = 4'),
                    ('114', 'lw   a5, -20(s0)', 'a5 = 0  (j)'), ('118', 'sub  a5, a4, a5', 'a5 = 4'),
                    ('11c', 'lw   a4, -24(s0)', 'a4 = 4  (i)'), ('120', 'blt  a4, a5, 0xa0', '4<4 ? 아님 → 0x124')]),
         (2, None, [('124', 'lw   a5, -20(s0)', 'a5 = 0'), ('128', 'addi a5, a5, 1', 'a5 = 1'),
                    ('12c', 'sw   a5, -20(s0)', 'M[188] = 1')]),
         (3, None, [('130', 'lw   a5, -40(s0)', 'a5 = 5'), ('134', 'addi a5, a5, -1', 'a5 = 4'),
                    ('138', 'lw   a4, -20(s0)', 'a4 = 1  (j)'), ('13c', 'blt  a4, a5, 0x98', '1<4 → 0x98')]),
         (4, None, [('98', 'sw   zero, -24(s0)', 'M[184] = 0'), ('9c', 'j    0x10c', 'PC → 0x10c')])],
        {1: [(9, 'i < num-1-j')], 2: [(8, 'j++')], 3: [(8, 'j < num-1')], 4: [(9, 'int i = 0')]},
        [('pc', '', '0x10c'), ('s0', 'x8', '208'), ('a4', 'x14', '1'), ('a5', 'x15', '4')],
        {1: [('a4', '4'), ('a5', '4'), ('pc', '0x124')], 2: [('a5', '1')], 3: [('a4', '1'), ('a5', '4'), ('pc', '0x98')],
         4: [('pc', '0x10c')]},
        dict(sub='  data[] · bubble frame', rows=[('gap', 'main frame : data[]  (j = 0 회전 후)')] + DATA_ROWS +
             [('gap', 'bubble frame')] + [('slot', a) for a in (188, 184, 172, 168)],
             static={**st, 188: ('j = 0', 'blue'), 184: ('i = 4', 'slate')},
             fills={2: [(188, 'j = 1')], 4: [(184, 'i = 0')]},
             reads={1: [(184, '→ i'), (188, '→ j')], 3: [(168, '→ num')]}))


def S22():
    st = {252: ('ra = X', 'red'), 248: ('s0 = X', 'red'), 236: ('lui = 0', 'amber')}
    st.update({212 + 4 * k: (f'data[{k}] = {v}', 'slate') for k, v in enumerate([5, 4, 3, 2, 1, 0])})
    ph = [(1, 'slate'), (2, 'teal'), (3, 'red'), (4, 'amber')]
    sl = asm_slide2(
        '⑤ 바깥 루프 · 복귀', 'instruction 0x13c → 0x154 → 0x68  ·  bubble_sort 복귀와 main 종료',
        'j = 4에서 루프 종료 → return 0 · ra·s0 복원 후 main(0x68)으로 복귀 → lui = 0x12345678 저장 후 while(1)', ph,
        [(1, None, [('13c', 'blt  a4, a5, 0x98', '4<4 ? 아님 → 0x140')]),
         (2, None, [('140', 'li   a5, 0', 'a5 = 0'), ('144', 'mv   a0, a5', 'a0 = 0  (return)')]),
         (3, None, [('148', 'lw   ra, 44(sp)', 'ra = 0x68'), ('14c', 'lw   s0, 40(sp)', 's0 = 256'),
                    ('150', 'addi sp, sp, 48', 'sp = 208'), ('154', 'ret', 'PC → 0x68')]),
         (4, '↓ main 으로 복귀', [('68', 'lui  a5, 0x12345', 'a5 = 0x12345000'), ('6c', 'addi a5, a5, 1656', 'a5 = 0x12345678'),
                                ('70', 'sw   a5, -20(s0)', 'M[236] = lui'), ('74', 'j    0x74', 'while (1)')])],
        {1: [(8, 'j < num-1')], 2: [(14, None)], 3: [(15, None), (3, None)], 4: [(4, None), (5, None)]},
        [('pc', '', '0x13c'), ('ra', 'x1', '0x100'), ('sp', 'x2', '160'), ('s0', 'x8', '208'), ('a0', 'x10', '216'),
         ('a5', 'x15', '4')],
        {1: [('pc', '0x140')], 2: [('a5', '0'), ('a0', '0')], 3: [('ra', '0x68'), ('s0', '256'), ('sp', '208'),
                                                               ('pc', '0x68')],
         4: [('a5', '0x12345678'), ('pc', '0x74')]},
        dict(sub='  main frame (정렬 완료)', rows=[('slot', a) for a in (252, 248)] + [('gap',)] +
             [('slot', a) for a in (236, 232, 228, 224, 220, 216, 212, 208)] +
             [('block', 'bub', 'bubble frame', 'ra=0x68 · s0=256 · …', 'M[160~]')],
             static=st, fills={3: [('bub', '해제')], 4: [(236, 'lui = 0x12345678')]},
             reads={3: [('bub', '→ ra·s0')]},
             ptrs=[('sp', ('bot', 'bub'), None, 3), ('s0', ('top', 'bub'), None, 3),
                   ('sp', ('top', 'bub'), 3, None), ('s0', ('top', 252), 3, None)]))


SEC4U = [(1, 'teal'), (2, 'red'), (3, 'green'), (4, 'pink'), (5, 'indigo'), (6, 'amber')]


def SWAP_ABC():
    st = data_static([5, 3, 1, 2, 4])
    asm_slide2(
        '④ swap', 'instruction 0xcc – 0x194  ·  swap 호출 → frame → 교환 (j = 0, i = 2)',
        '&arr[2]·&arr[3]을 a0·a1로 넘기고, swap frame에서 그 주소로 main의 data[2]·data[3]을 직접 바꾼다', SEC4U,
        [(1, None, [('cc', 'bge  a4, a5, 0x100', '1≥2 ? 아님'),
                    ('d0', 'lw   a5, -24(s0)', 'a5 = 2  (i)'), ('d4', 'slli a5, a5, 2', 'a5 = 8'),
                    ('d8', 'lw   a4, -36(s0)', 'a4 = 212'), ('dc', 'add  a3, a4, a5', 'a3 = 220'),
                    ('e0', 'lw   a5, -24(s0)', 'a5 = 2'), ('e4', 'addi a5, a5, 1', 'a5 = 3'),
                    ('e8', 'slli a5, a5, 2', 'a5 = 12'), ('ec', 'lw   a4, -36(s0)', 'a4 = 212'),
                    ('f0', 'add  a5, a4, a5', 'a5 = 224')]),
         (2, None, [('f4', 'mv   a1, a5', 'a1 = 224'), ('f8', 'mv   a0, a3', 'a0 = 220'),
                    ('fc', 'jal  ra, 0x158', 'ra = 0x100')]),
         (3, None, [('158', 'addi sp, sp, -48', 'sp = 112'), ('15c', 'sw   ra, 44(sp)', 'M[156] ← ra'),
                    ('160', 'sw   s0, 40(sp)', 'M[152] ← s0'), ('164', 'addi s0, sp, 48', 's0 = 160'),
                    ('168', 'sw   a0, -36(s0)', 'M[124] ← a0'), ('16c', 'sw   a1, -40(s0)', 'M[120] ← a1')]),
         (4, None, [('170', 'lw   a5, -36(s0)', 'a5 = 220  (a)'), ('174', 'lw   a5, 0(a5)', 'a5 = 1  (*a)'),
                    ('178', 'sw   a5, -20(s0)', 'M[140] = 1')]),
         (5, None, [('17c', 'lw   a5, -40(s0)', 'a5 = 224  (b)'), ('180', 'lw   a4, 0(a5)', 'a4 = 2  (*b)'),
                    ('184', 'lw   a5, -36(s0)', 'a5 = 220  (a)'), ('188', 'sw   a4, 0(a5)', 'M[220] = 2')]),
         (6, None, [('18c', 'lw   a5, -40(s0)', 'a5 = 224  (b)'), ('190', 'lw   a4, -20(s0)', 'a4 = 1  (temp)'),
                    ('194', 'sw   a4, 0(a5)', 'M[224] = 1')])],
        {1: [(10, None), (11, '&arr[i]'), (11, '&arr[i+1]')], 2: [(11, 'swap'), (16, 'void swap')],
         3: [(16, None)], 4: [(18, None)], 5: [(19, None)], 6: [(20, None)]},
        [('ra', 'x1', '0x68'), ('sp', 'x2', '160'), ('s0', 'x8', '208'), ('a0', 'x10', '212'), ('a1', 'x11', '5'),
         ('a3', 'x13', '212'), ('a4', 'x14', '1'), ('a5', 'x15', '2')],
        {1: [('a3', '220'), ('a4', '212'), ('a5', '224')], 2: [('a1', '224'), ('a0', '220'), ('ra', '0x100')],
         3: [('sp', '112'), ('s0', '160')], 4: [('a5', '1')], 5: [('a4', '2'), ('a5', '220')],
         6: [('a5', '224'), ('a4', '1')]},
        dict(sub='  main → bubble → swap', rows=DATA_ROWS +
             [('block', 'bub', 'bubble frame', 'ra·s0·j·i·arr·num', 'M[160~]')] +
             [('slot', 156), ('slot', 152), ('gap',), ('slot', 140), ('gap',), ('slot', 124), ('slot', 120),
              ('gap',), ('slot', 112)],
             static=st,
             fills={1: [('bub', 'i = 2 · arr = 212')],
                    3: [(156, 'ra = 0x100'), (152, 's0 = 208'), (124, 'a = 220'), (120, 'b = 224')],
                    4: [(140, 'temp = 1')], 5: [(220, 'data[2] = 2')], 6: [(224, 'data[3] = 1')]},
             reads={2: [(220, '← a0'), (224, '← a1')], 4: [(124, '→ a'), (220, '→ *a')],
                    5: [(120, '→ b'), (224, '→ *b')], 6: [(140, '→ temp')]},
             ptrs=[('sp', ('top', 156), None, 3), ('s0', ('top', 'bub'), None, 3),
                   ('sp', ('bot', 112), 3, None), ('s0', ('top', 156), 3, None)],
             frames=[(156, 112, '48 B', 3, 'green')]))


def REST():
    S15(); WAVE_I0(); S16(); WAVE_ALL(); SWAP_ABC(); WAVE_SWAP(); S20(); S21(); WAVE_J(); S22(); WAVE_RET(); REPORT()
