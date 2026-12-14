# Section 3~5 파형 스크롤 (사용자가 추가한 캡처)  — exec'd from build.py
W3 = __file__.replace('build.py', 'wave3/') if '/' in __file__ else 'wave3/'
F3 = 12.1 / 2527                                 # in / px
VT, VB = 1.58, 7.5
VPX = (VB - VT) / F3
X3 = lambda px: 0.35 + px * F3
ABI32 = ['zero', 'ra', 'sp', 'gp', 'tp', 't0', 't1', 't2', 's0', 's1'] + [f'a{i}' for i in range(8)] + \
        [f's{i}' for i in range(2, 12)] + ['t3', 't4', 't5', 't6']
CTRL3 = [(0, 'INSTR'), (60, 'PC'), (120, 'IMM'), (210, 'TYPE'), (240, 'ALU op'), (270, 'MEM op'), (300, 'ADDR'),
         (330, 'WDATA'), (360, 'RDATA'), (420, 'rd'), (450, 'rs1'), (480, 'rs2'), (510, 'WD')]


class Wave:
    """세로로 이어 붙인 캡처 + 시간축 공유.  k = 구간 첫 명령부터 센 cycle 번호"""

    def __init__(self, tag, title, chip_t, imgs, x0, cyc, phases, views, adj=None):
        self.adj = adj or {}
        imgs = [(fn, w, h * self.sc(fn), kind, r0) for fn, w, h, kind, r0 in imgs]
        self.tag, self.title, self.chip_t, self.imgs, self.views = tag, title, chip_t, imgs, views
        self.x = lambda k: x0 + cyc * k
        self.phases = phases                     # {n: (k0, k1, color, label)}
        self.S, self.g, t = [], [], 0
        for fn, w, h, kind, r0 in imgs:
            self.g.append(t)
            t += h
        self.total = t
        self.col = lambda n: PAL[phases[n][2]]

    def sc(self, fn):
        return self.adj.get(fn, (1, 0))[0]

    def add(self, key, fn, view=None, click=None):
        self.S.append((key, view, click, fn))

    # ---- row centres (global px)
    def ctrl(self, d):
        return self.g[0] + (self.imgs[0][4] + d) * self.sc(self.imgs[0][0])

    def reg(self, n):
        return self.g[1] + self.imgs[1][4] + 30 * n

    def mem(self, a):
        kind, g, r0 = max((kind, g, r0) for (fn, w, h, kind, r0), g in zip(self.imgs, self.g)
                          if kind not in ('reg', 'ctrl') and kind <= a)
        return g + r0 + 30 * (a - kind)

    # ---- overlays
    def labels(self, keyregs, words):
        for d, lab in CTRL3:
            self.add(f'ct{d}', lambda sl, Y, d=d, lab=lab: box(
                sl, X3(30), Y(self.ctrl(d) - 14), 268 * F3, 28 * F3,
                [[(lab, dict(size=10, bold=True, color='F9FAFB'))]], fill='111827', align='r', margin=0.03))
        for n, ab in enumerate(ABI32):
            k = n in keyregs
            self.add(f'abi{n}', lambda sl, Y, n=n, ab=ab, k=k: box(
                sl, X3(30), Y(self.reg(n) - 14), 268 * F3, 28 * F3,
                [[(f'x{n}  ', dict(size=10, color='9CA3AF', font=MONO)),
                  (ab, dict(size=10, bold=True, color='FBBF24' if k else 'E5E7EB', font=MONO))]],
                fill='3F3F46' if k else '111827', align='r', margin=0.03))
            if k:
                self.add(f'kr{n}', lambda sl, Y, n=n: box(sl, X3(450), Y(self.reg(n) - 14), (2522 - 450) * F3,
                                                          28 * F3, '', line='FBBF24', lw=1, dash='sysDash'))
        self.words(words)

    def words(self, words):
        for a, (lab, ck) in words.items():
            self.add(f'w{a}', lambda sl, Y, a=a, lab=lab, ck=ck: box(
                sl, X3(30), Y(self.mem(a) - 14), 268 * F3, 118 * F3,
                ([[(lab, dict(size=13, bold=True, color='FFFFFF'))]] if lab else []) +
                [[(f'M[{a}]', dict(size=10, color='E5E7EB' if lab else '9CA3AF', font=MONO))]],
                fill=PAL[ck][0] if lab else '1F2937', align='c', margin=0.01))
            self.add(f'wl{a}', lambda sl, Y, a=a: arrow(sl, X3(30), Y(self.mem(a) - 15), X3(2522),
                                                        Y(self.mem(a) - 15), '94A3B8', w=0.75, head=False))

    def bands(self, notes):
        for n, (k0, k1, ck, lab) in self.phases.items():
            a, b = self.x(k0), self.x(k1)
            c = PAL[ck][0]
            self.add(f'band{n}', lambda sl, Y, a=a, b=b, c=c: box(
                sl, X3(a), Y(30), (b - a) * F3, Y(self.total) - Y(30), '', fill=c, alpha=7, line=c, lw=2), 0, n)
            t, sz = notes[n]
            self.add(f'c0_{n}', lambda sl, Y, a=a, b=b, c=c, t=t, sz=sz: co2(
                sl, X3(a) + 0.03, Y(self.ctrl(136)), (b - a) * F3 - 0.06, 0.29, t, c, size=sz), 0, n)

    def seg(self, key, row, k0, k1, n, view, click, h=28, val=''):
        """row 위 k0~k1 cycle 강조"""
        self.add(key, lambda sl, Y: box(sl, X3(self.x(k0)), Y(row - 14), (min(self.x(k1), 2522) - self.x(k0)) * F3,
                                        h * F3, val, line=self.col(n)[2], lw=2.5, fill='0B1220' if val else None, size=10, bold=True,
                                        color='FFFFFF', font=MONO, align='c', margin=0), view, click)

    def note(self, key, px, gy, w, lines, n, view, click, h=0.38, size=13):
        self.add(key, lambda sl, Y: co2(sl, X3(px), Y(gy), w, h, lines, self.col(n)[0], size=size), view, click)

    def arr(self, key, x1, y1, x2, y2, n, view, click):
        self.add(key, lambda sl, Y: arrow(sl, X3(x1), Y(y1), X3(x2), Y(y2), self.col(n)[2], w=2.25), view, click)

    # ---- slides
    def build(self):
        T = self.tag
        for vi, (vname, off, concl, hot) in enumerate(self.views):
            off = min(off, self.total - VPX)
            sl = prs.slides.add_slide(BLANK)
            Y = lambda gpx, off=off: VT + (gpx - off) * F3
            for (fn, w, h, kind, r0), g in zip(self.imgs, self.g):
                nm(sl.shapes.add_picture(W3 + fn, Inches(X3(self.adj.get(fn, (1, 0))[1])), Inches(Y(g)),
                                        width=Inches(w * self.sc(fn) * F3)), T + fn)
            steps = {}
            for key, v, c, fn in self.S:
                if v is not None and v != vi and not (v < vi and key.startswith('band')):
                    continue
                s = nm(fn(sl, Y), T + key)
                if key.startswith('band') and v < vi:
                    s.line.width = Pt(0.75)
                if v == vi:
                    steps.setdefault(c, []).append(s)
            nm(box(sl, 0, 0, 13.333, VT, '', fill='FFFFFF'), T + 'mask')
            header(sl, self.title, concl)
            chip(sl, self.chip_t)
            nm(text(sl, 0.35, 1.2, 450 * F3 - 0.08, 0.3, [[('PHASE', dict(size=10, bold=True, color=MUTED))]],
                    align='r'), T + 'phlab')
            for n, (k0, k1, ck, lab) in self.phases.items():
                a, b = self.x(k0), self.x(k1)
                nm(box(sl, X3(a) + 0.02, 1.2, (b - a) * F3 - 0.04, 0.3,
                       [[(CNUM[n - 1] + ' ', dict(size=12, bold=True, color='FFFFFF')),
                         (lab, dict(size=10, bold=True, color='FFFFFF'))]], fill=PAL[ck][0],
                       shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3, align='c', margin=0.01), T + f'ph{n}')
            mx, mw, m = 12.62, 0.46, (VB - VT) / self.total
            for i, ((fn, w, h, kind, r0), g) in enumerate(zip(self.imgs, self.g)):
                on = i in hot
                lab = {'ctrl': 'CTRL', 'reg': 'REG'}.get(kind, 'MEM')
                nm(box(sl, mx, VT + g * m, mw, h * m - 0.03,
                       [[(lab, dict(size=9, bold=True, color='FFFFFF' if on else MUTED))]],
                       fill='1F2937' if on else 'E5E7EB', align='c', margin=0), T + 'mm' + fn)
            nm(box(sl, mx - 0.05, VT + off * m, mw + 0.1, VPX * m, '', line='DC2626', lw=2.25), T + 'vp')
            nm(text(sl, mx - 0.2, 1.22, mw + 0.4, 0.28, [[(vname, dict(size=9, bold=True, color='DC2626'))]],
                    align='c'), T + 'vname')
            if vi:
                add_morph(sl)
            an = Anim()
            for c in sorted(steps):
                an.click(ins=steps[c])
            build_timing(sl, an)


MAINW = {208: ('', None), **{212 + 4 * k: (f'data[{k}]', 'blue') for k in range(6)}, 236: ('lui', 'amber')}
BUBW = {a: ('', None) for a in range(160, 192, 4)}
BUBW.update({168: ('num', 'green'), 172: ('arr', 'green'), 184: ('i', 'slate'), 188: ('j', 'blue')})


# ---------------- ③ 안쪽 루프  i = 0 ----------------
def WAVE_I0():
    W = Wave('c_', 'instruction 0x10c → 0xa0 → 0x100  ·  안쪽 루프 파형 (j = 0, i = 0)', '③ 안쪽 루프',
             [('i0_1.png', 2522, 691, 'ctrl', 154), ('i0_2.png', 2526, 992, 'reg', 45),
              ('i0_3.png', 2527, 1021, 160, 43)], 547, 90.19,
             {1: (0, 6, 'amber', 'i < num-1-j ?'), 2: (6, 11, 'teal', 'arr[i] 읽기'),
              3: (11, 17, 'purple', 'arr[i+1] 읽기'), 4: (17, 21, 'green', '비교 · i++')},
             [('Control', 0, '한 회전 = 21 cycle : 조건 검사 → arr[0] load → arr[1] load → bge 비교 후 i++', (0,)),
              ('Register', 560, 'a4 = arr[0] = 5, a5 = arr[1] = 3 → 5 ≥ 3 이라 bge가 성립해 swap을 건너뛴다', (1,)),
              ('Memory', 99999, 'num·j·arr는 읽기만 하고, 한 회전에서 메모리에 쓰는 것은 i 하나뿐이다 : M[184] 0 → 1', (2,))])
    x = W.x
    W.labels((8, 13, 14, 15), BUBW)
    W.bands({1: ('0 < 4 참 → 0xa0', 12), 2: ('M[212] → a4 = 5', 12), 3: ('M[216] → a5 = 3', 12),
             4: ('5≥3 → 0x100', 11)})
    W.seg('o1', W.ctrl(60), 5, 7, 1, 0, 1)
    W.seg('o2', W.ctrl(300), 10, 11, 2, 0, 2, 88)
    W.seg('o3', W.ctrl(300), 16, 17, 3, 0, 3, 88)
    W.seg('o4', W.ctrl(60), 17, 19, 4, 0, 4)
    W.seg('o5', W.ctrl(300), 20, 21, 4, 0, 4, 58)
    R = W.reg
    W.seg('r1', R(14), 5, 6, 1, 1, 1, val='0')
    W.seg('r1b', R(15), 5, 6, 1, 1, 1, val='4')
    W.note('r1n', x(1.2), R(17), 2.0, 'i = 0 < 4 참', 1, 1, 1, size=14)
    W.seg('r2', R(14), 11, 14, 2, 1, 2, val='5')
    W.note('r2n', x(7.2), R(17), 2.0, 'a4 = arr[0] = 5', 2, 1, 2, size=14)
    W.seg('r3', R(15), 17, 19, 3, 1, 3, val='3')
    W.note('r3n', x(12.2), R(17), 2.0, 'a5 = arr[1] = 3', 3, 1, 3, size=14)
    W.seg('r4', R(15), 20, 21.8, 4, 1, 4, val='1')
    W.note('r4n', x(17.2), R(17), 1.95, [[('5 ≥ 3 → skip', dict(size=13))], [('a5 = i+1 = 1', dict(size=12))]], 4, 1, 4,
           h=0.56)
    M = W.mem
    W.seg('m1a', M(168), 0, 1, 1, 2, 1, val='5')
    W.seg('m1b', M(188), 2, 3, 1, 2, 1, val='0')
    W.seg('m1c', M(184), 4, 5, 1, 2, 1, val='0')
    W.note('m1n', x(0.3), M(177), 2.35, 'num·j·i → 0 < 4', 1, 2, 1, size=13)
    W.seg('m2', M(172), 8, 9, 2, 2, 2, val='212')
    W.note('m2n', x(6.2), M(177), 2.1, [[('arr = 212 (0xd4)', dict(size=12))], [('+ i×4 → data[0]', dict(size=12))]], 2, 2,
           2, h=0.52)
    W.arr('m2a', x(8.5), M(177), x(8.5), M(172) + 14, 2, 2, 2)
    W.seg('m3', M(172), 14, 15, 3, 2, 3, val='212')
    W.note('m3n', x(12.2), M(177), 2.1, [[('arr = 212 (0xd4)', dict(size=12))], [('+ (i+1)×4 → data[1]', dict(size=11))]],
           3, 2, 3, h=0.52)
    W.arr('m3a', x(14.5), M(177), x(14.5), M(172) + 14, 3, 2, 3)
    W.note('m4n', x(15.6), M(188) - 10, 1.6, 'i : 0 → 1', 4, 2, 4, size=16)
    W.arr('m4a', x(15.6) + 1.6 / F3, M(188), x(21), M(184) + 8, 4, 2, 4)
    W.build()


# ---------------- 전체 정렬 과정 (MAIN STACK, 0 ~ 4620 ns) ----------------
def WAVE_ALL():
    W = Wave('f_', '', '', [('all.png', 2522, 986, 208, 43)], 0, 1,
             {1: (457, 626, 'slate', '초기화'), 2: (626, 1359, 'red', 'j = 0'), 3: (1359, 1852, 'green', 'j = 1'),
              4: (1852, 2252, 'blue', 'j = 2'), 5: (2252, 2412, 'purple', 'j = 3'), 6: (2412, 2522, 'amber', 'lui')}, [])
    sl = prs.slides.add_slide(BLANK)
    sl.shapes.add_picture(W3 + 'all.png', Inches(0.35), Inches(VT), width=Inches(2522 * F3))
    Y = lambda g: VT + g * F3
    M = W.mem
    W.words(MAINW)
    for n, (a, b, ck, lab) in W.phases.items():
        c = PAL[ck][0]
        W.add(f'band{n}', lambda sl, Y, a=a, b=b, c=c: box(sl, X3(a), Y(0), (b - a) * F3, 986 * F3, '', fill=c, alpha=9,
                                                          line=c, lw=1.75), 0, n)
    # swap : (phase, 전환 px 2개, 행 2개, 새 값 2개, 말풍선)
    for k, (n, p1, p2, a1, v1, v2, t, nx) in enumerate([
            (2, 1013, 1026, 220, 2, 1, 'i=2 : 1 ↔ 2', 790), (2, 1252, 1266, 224, 4, 1, 'i=3 : 1 ↔ 4', 1120),
            (3, 1746, 1759, 220, 4, 2, 'i=2 : 2 ↔ 4', 1550), (4, 2145, 2159, 216, 4, 3, 'i=1 : 3 ↔ 4', 1945)]):
        W.seg(f's{k}a', M(a1), p1, p1 + 100, n, 0, n, val=str(v1))
        W.seg(f's{k}b', M(a1 + 4), p2, p2 + 100, n, 0, n, val=str(v2))
        W.note(f's{k}n', nx, 36, 1.42, t, n, 0, n, h=0.34, size=13)
        W.arr(f's{k}x', p1 - 30, 36 + 0.34 / F3, p1, M(a1) - 14, n, 0, n)
    W.note('ln', 1800, M(232) + 40, 2.5, [[('lui = 0x12345678', dict(size=14))], [('little-endian : 78 56 34 12', dict(size=9))]],
           6, 0, 6, h=0.52)
    W.arr('la', 1800 + 2.5 / F3, M(235), 2450, M(237), 6, 0, 6)
    W.seg('lb', M(236), 2452, 2522, 6, 0, 6, 118)
    steps = {}
    for key, v, c, fn in W.S:
        s = fn(sl, Y)
        if v == 0:
            steps.setdefault(c, []).append(s)
    header(sl, 'data[ ] 전체 변화  ·  MAIN STACK 파형 (0 ~ 4620 ns)',
           'swap 4번으로 {5,3,1,2,4} → {5,4,3,2,1} 내림차순 정렬이 끝나고, main 복귀 후 lui가 저장된다')
    chip(sl, '정렬 과정 전체')
    text(sl, 0.35, 1.2, 450 * F3 - 0.08, 0.3, [[('PHASE', dict(size=10, bold=True, color=MUTED))]], align='r')
    ry = Y(986) + 0.16
    text(sl, 0.35, ry, 450 * F3 - 0.12, 0.62, [[('data[0~4]', dict(size=13, bold=True))],
                                              [('구간이 끝났을 때', dict(size=9, color=MUTED))]], align='r')
    res = {1: ('53124', '', ''), 2: ('53241', '241', 'swap 2회'), 3: ('53421', '42', 'swap 1회'),
           4: ('54321', '43', 'swap 1회'), 5: ('54321', '', '0회')}
    chg = {2: (2, 3, 4), 3: (2, 3), 4: (1, 2)}
    for n, (a, b, ck, lab) in W.phases.items():
        c, tint, lite = PAL[ck]
        nar = (b - a) * F3 < 1.2
        box(sl, X3(a) + 0.02, 1.2, (b - a) * F3 - 0.04, 0.3, [[(CNUM[n - 1] + ' ', dict(size=11, bold=True, color='FFFFFF')),
            (lab, dict(size=10, bold=True, color='FFFFFF'))]], fill=c, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3,
            align='c', margin=0)
        if n not in res:
            continue
        ds, _, cap = res[n]
        runs = []
        for q, d in enumerate(ds):
            hot = q in chg.get(n, ())
            runs.append((d + (' ' if q < 4 else ''), dict(size=9.5 if nar else 18, bold=True, font=MONO, color=c if hot else INK)))
        steps[n].append(box(sl, X3(a) + 0.02, ry, (b - a) * F3 - 0.04, 0.62, [runs] + ([[(cap, dict(size=10, color=MUTED))]] if cap else []),
                            fill=tint, line=c, lw=1.25, align='c', margin=0))
    an = Anim()
    for c in sorted(steps):
        an.click(ins=steps[c])
    build_timing(sl, an)


# ---------------- ④ swap A·B·C ----------------
def WAVE_SWAP():
    W = Wave('d_', 'instruction 0xcc – 0x194  ·  swap 파형 (j = 0, i = 2)', '④ swap',
             [('sw_ctrl.png', 2552, 686, 'ctrl', 154), ('sw_reg.png', 2527, 987, 'reg', 45),
              ('sw_stk1.png', 2522, 1017, 112, 40), ('sw_stk2.png', 2522, 452, 145, 15),
              ('sw_main.png', 2522, 1012, 208, 39)], 524, 67.31,
             {1: (0, 10, 'teal', '&arr[2] · &arr[3] 계산'), 2: (10, 13, 'red', '인자·jal'),
              3: (13, 19, 'green', 'swap frame 생성'), 4: (19, 22, 'pink', 'temp=*a'),
              5: (22, 26, 'indigo', '*a = *b'), 6: (26, 29, 'amber', '*b=temp')},
             [('Control', 0, '29 cycle 동안 주소 계산 → jal → frame 생성(sw ×4) → sw 3번으로 temp·*a·*b를 쓴다', (0,)),
              ('Register', 560, 'a0·a1 = 220·224로 주소를 넘기고, sp·s0가 48 B씩 내려가 swap frame 기준이 된다', (1,)),
              ('Swap frame', 1928, 'bubble frame 아래 M[112~159]에 ra·s0 백업 → 인자 a·b → temp 순서로 쌓인다', (2, 3)),
              ('Main data', 99999, '값이 아니라 주소를 넘겼기 때문에 main의 data[2]·data[3]이 직접 1 ↔ 2로 바뀐다', (4,))],
             adj={'sw_ctrl.png': (2527 / 2552, 5), 'sw_stk1.png': (1, 3), 'sw_stk2.png': (1, 1), 'sw_main.png': (1, 3)})
    x = W.x
    swapw = {a: ('', None) for a in range(112, 160, 4)}
    swapw.update({120: ('b', 'green'), 124: ('a', 'green'), 140: ('temp', 'pink'), 152: ('s0', 'green'),
                  156: ('ra', 'green')})
    W.labels((1, 2, 8, 10, 11, 13, 14, 15), {**swapw, **MAINW})
    W.bands({1: ('a3 = 220 · a5 = 224', 13), 2: ('PC→0x158', 10), 3: ('sp-48 · sw ×4', 12),
             4: ('M[140]=1', 10), 5: ('M[220] = 2', 11), 6: ('M[224]=1', 10)})
    W.seg('o2', W.ctrl(60), 12, 14, 2, 0, 2)
    W.seg('o3a', W.ctrl(300), 14, 16, 3, 0, 3, 58)
    W.seg('o3b', W.ctrl(300), 17, 19, 3, 0, 3, 58)
    W.seg('o4', W.ctrl(300), 21, 22, 4, 0, 4, 58)
    W.seg('o5', W.ctrl(300), 25, 26, 5, 0, 5, 58)
    W.seg('o6', W.ctrl(300), 28, 29, 6, 0, 6, 58)
    R = W.reg
    W.seg('r1a', R(13), 5, 10, 1, 1, 1, val='220')
    W.seg('r1b', R(15), 10, 13, 1, 1, 1, val='224')
    W.note('r1n', x(2), R(17), 2.3, ['a3 = &arr[2] = 220', 'a5 = &arr[3] = 224'], 1, 1, 1, h=0.56, size=12)
    W.seg('r2a', R(11), 11, 14, 2, 1, 2, val='224')
    W.seg('r2b', R(10), 12, 14, 2, 1, 2, val='220')
    W.seg('r2c', R(1), 13, 16, 2, 1, 2, val='256')
    W.note('r2n', x(6.5), R(22), 2.3, ['a0 = 220 · a1 = 224', 'ra = 0x100 (256)'], 2, 1, 2, h=0.56, size=12)
    W.seg('r3a', R(2), 14, 19, 3, 1, 3, val='112')
    W.seg('r3b', R(8), 17, 22, 3, 1, 3, val='160')
    W.note('r3n', x(13.2), R(17), 1.9, ['sp 160 → 112', 's0 208 → 160'], 3, 1, 3, h=0.56, size=13)
    W.seg('r4', R(15), 21, 23, 4, 1, 4, val='1')
    W.note('r4n', x(17.9), R(22), 1.4, 'a5 = *a = 1', 4, 1, 4, size=12)
    W.seg('r5', R(14), 24, 28, 5, 1, 5, val='2')
    W.note('r5n', x(21.2), R(17), 1.4, 'a4 = *b = 2', 5, 1, 5, size=12)
    W.seg('r6', R(14), 28, 29, 6, 1, 6, val='1')
    W.note('r6n', x(24.4), R(22), 1.5, 'a4 = temp = 1', 6, 1, 6, size=12)
    M = W.mem
    # swap frame
    for kk, (a, kc, val, t, w, n, c) in enumerate([
            (156, 15, '0x100', 'ra = 0x100  (복귀 주소)', 2.6, 3, 1), (152, 16, '208', 's0 = 208  (bubble 기준)', 2.6, 3, 1),
            (124, 18, '220', 'a = &data[2] = 220', 2.4, 3, 2), (120, 19, '224', 'b = &data[3] = 224', 2.4, 3, 2),
            (140, 22, '1', 'temp = *a = 1', 1.9, 4, 3)]):
        nx = x(kc) - 180 - w / F3
        W.seg(f'f{kk}', M(a), kc, kc + 3.5, n, 2, c, val=val)
        W.note(f'f{kk}n', nx, M(a + 1) - 25, w, t, n, 2, c, size=13)
        W.arr(f'f{kk}a', nx + w / F3, M(a + 1) + 10, x(kc), M(a) + 8, n, 2, c)
    # main data
    W.seg('m4', M(220), 20, 21, 4, 3, 1, val='1')
    W.note('m4n', x(9.5), M(220) - 25, 2.5, '*a 읽기 → temp = 1', 4, 3, 1, size=14)
    W.arr('m4a', x(9.5) + 2.5 / F3, M(220), x(20), M(220), 4, 3, 1)
    W.seg('m5r', M(224), 23, 24, 5, 3, 2, val='2')
    W.seg('m5', M(220), 26, 29, 5, 3, 2, val='2')
    W.note('m5n', x(19.5), M(213), 2.0, 'data[2] : 1 → 2', 5, 3, 2, size=14)
    W.arr('m5a', x(25), M(213) + 80, x(26), M(220) - 14, 5, 3, 2)
    W.seg('m6', M(224), 29, 29.7, 6, 3, 3, val='1')
    W.note('m6n', x(20), M(229), 2.0, 'data[3] : 2 → 1', 6, 3, 3, size=14)
    W.arr('m6a', x(20) + 2.0 / F3, M(230), x(29.2), M(224) + 16, 6, 3, 3)
    W.build()


# ---------------- ⑤ 바깥 루프 j++ ----------------
def WAVE_J():
    W = Wave('e_', 'instruction 0x10c – 0x13c → 0x98  ·  바깥 루프 j++ 파형 (j = 0 → 1)', '⑤ 바깥 루프',
             [('s19_1.png', 2525, 682, 'ctrl', 154), ('s19_2.png', 2522, 992, 'reg', 46),
              ('s19_3.png', 2522, 1017, 160, 44)], 463, 136.67,
             {1: (0, 6, 'slate', 'i < num-1-j ?'), 2: (6, 9, 'blue', 'j++'),
              3: (9, 13, 'amber', 'j < num-1 ?'), 4: (13, 15, 'teal', 'i = 0')},
             [('Control', 0, 'i = 4에서 blt가 불성립(0x124로 진행) → j++ → 두 번째 blt가 성립해 0x98로 분기한다', (0,)),
              ('Register', 552, '4 < 4 거짓으로 안쪽 루프가 끝나고, a4 = j = 1 < a5 = 4 참이라 바깥 루프가 이어진다', (1,)),
              ('Memory', 99999, '바깥 루프가 한 번 돌면 j는 0 → 1로 오르고 i는 4 → 0으로 초기화된다', (2,))])
    x = W.x
    W.labels((8, 14, 15), BUBW)
    W.bands({1: ('i = 4 : 4 < 4 거짓 → 루프 종료', 13), 2: ('M[188] ← 1', 13), 3: ('1 < 4 참 → 0x98', 13),
             4: ('M[184] ← 0', 11)})
    W.seg('o1', W.ctrl(60), 5, 7, 1, 0, 1)
    W.seg('o2', W.ctrl(300), 8, 9, 2, 0, 2, 58)
    W.seg('o3', W.ctrl(60), 12, 14, 3, 0, 3)
    W.seg('o4', W.ctrl(300), 13, 14, 4, 0, 4, 58)
    R = W.reg
    W.seg('r1', R(14), 5, 6, 1, 1, 1, val='4')
    W.seg('r1b', R(15), 5, 6, 1, 1, 1, val='4')
    W.note('r1n', x(2.6), R(17), 2.5, 'a4 = i = 4, a5 = 4', 1, 1, 1, size=14)
    W.seg('r2z', R(15), 7, 8, 2, 1, 2, val='0')
    W.seg('r2', R(15), 8, 10, 2, 1, 2, val='1')
    W.note('r2n', x(6.7), R(17), 1.9, 'a5 : 0 → 1 (j++)', 2, 1, 2, size=12)
    W.seg('r3', R(14), 12, 13, 3, 1, 3, val='1')
    W.seg('r3b', R(15), 12, 13, 3, 1, 3, val='4')
    W.note('r3n', x(10.1), R(17), 2.6, 'a4 = j = 1 < a5 = 4', 3, 1, 3, size=14)
    M = W.mem
    W.seg('m1a', M(168), 0, 1, 1, 2, 1, val='5')
    W.seg('m1b', M(188), 2, 3, 1, 2, 1, val='0')
    W.seg('m1c', M(184), 4, 5, 1, 2, 1, val='4')
    W.note('m1n', x(1.4), M(176), 2.9, 'num = 5 · j = 0 · i = 4 읽기', 1, 2, 1, size=12)
    W.note('m2n', x(5.6), M(189) - 4, 1.7, 'j : 0 → 1', 2, 2, 2, size=16)
    W.arr('m2a', x(5.6) + 1.7 / F3, M(190), x(9), M(188), 2, 2, 2)
    W.seg('m2', M(188), 9, 12, 2, 2, 2, val='1')
    W.note('m3n', x(10.4), M(179), 1.7, 'i : 4 → 0', 4, 2, 3, size=16)
    W.arr('m3a', x(10.4) + 1.7 / F3, M(180) + 10, x(14), M(184) - 6, 4, 2, 3)
    W.seg('m3', M(184), 14, 15, 4, 2, 3, val='0')
    W.build()


# ---------------- ⑤ 복귀 · main 종료 ----------------
def WAVE_RET():
    W = Wave('g_', 'instruction 0x13c → 0x154 → 0x68  ·  복귀와 main 종료 파형', '⑤ 바깥 루프 · 복귀',
             [('rt_ctrl.png', 2522, 686, 'ctrl', 154), ('rt_reg.png', 2521, 992, 'reg', 45),
              ('rt_main.png', 2527, 1016, 208, 43)], 620, 167.75,
             {1: (0, 1, 'slate', 'j<4 ?'), 2: (1, 3, 'teal', 'return 0'), 3: (3, 7, 'red', 'ra·s0·sp 복원 → ret'),
              4: (7, 11, 'amber', 'main : lui 저장 · while(1)')},
             [('Control', 0, 'j = 4에서 blt 불성립 → ra·s0를 다시 읽고 ret으로 main(0x68) 복귀 → sw로 lui를 저장한다', (0,)),
              ('Register', 560, '진입 때와 반대로 sp 160 → 208, s0 208 → 256으로 돌아와 main frame이 복구된다', (1,)),
              ('Memory', 99999, '정렬 결과 {5,4,3,2,1}이 main frame에 남아 있고, 마지막에 lui = 0x12345678이 저장된다', (2,))],
             adj={'rt_main.png': (1, -3)})
    x = W.x
    W.labels((1, 2, 8, 10, 14, 15), MAINW)
    W.bands({1: ('4<4 거짓', 10), 2: ('a0 = 0', 13), 3: ('M[204]→ra · M[200]→s0', 13), 4: ('M[236] ← 0x12345678', 13)})
    W.seg('o1', W.ctrl(60), 0, 2, 1, 0, 1)
    W.seg('o3', W.ctrl(300), 3, 5, 3, 0, 3, 88)
    W.seg('o3b', W.ctrl(60), 6, 8, 3, 0, 3)
    W.seg('o4', W.ctrl(300), 9, 10, 4, 0, 4, 58)
    R = W.reg
    W.seg('r1', R(14), 0, 1, 1, 1, 1, val='4')
    W.seg('r1b', R(15), 0, 1, 1, 1, 1, val='4')
    W.note('r1n', x(-0.4), R(22), 2.0, 'j = 4 → 4 < 4 거짓', 1, 1, 1, size=12)
    W.seg('r2', R(10), 3, 5, 2, 1, 2, val='0')
    W.note('r2n', x(1.2), R(17), 1.9, 'a0 = 0 (return 0)', 2, 1, 2, size=12)
    W.seg('r3a', R(1), 4, 6, 3, 1, 3, val='104')
    W.seg('r3b', R(8), 5, 7, 3, 1, 3, val='256')
    W.seg('r3c', R(2), 6, 8, 3, 1, 3, val='208')
    W.note('r3n', x(3.9), R(17), 2.4, ['ra = 0x68 (104)', 's0 = 256 · sp = 208'], 3, 1, 3, h=0.56, size=13)
    W.seg('r4a', R(15), 8, 9, 4, 1, 4, val='1234_5000')
    W.seg('r4b', R(15), 9, 11.2, 4, 1, 4, val='1234_5678')
    W.note('r4n', x(7.3), R(17), 3.0, ['lui  a5 = 0x12345000', 'addi a5 = 0x12345678'], 4, 1, 4, h=0.56, size=13)
    M = W.mem
    for k, v in enumerate([5, 4, 3, 2, 1]):
        W.seg(f'd{k}', M(212 + 4 * k), 3, 4.5, 2, 2, 1, val=str(v))
    W.note('dn', x(0), M(221) - 10, 2.2, [[('정렬 완료', dict(size=14))], [('5 · 4 · 3 · 2 · 1', dict(size=13))]], 2, 2, 1, h=0.6)
    W.note('ln', x(5.4), M(232), 2.6, [[('lui = 0x12345678', dict(size=15))], [('little-endian : 78 56 34 12', dict(size=10))]],
           4, 2, 2, h=0.56)
    W.arr('la', x(5.4) + 2.6 / F3, M(234), x(10), M(237), 4, 2, 2)
    W.seg('lb', M(236), 10, 11.3, 4, 2, 2, 118)
    W.build()


# ---------------- 누락 자료 리포트 ----------------
def REPORT():
    sl = prs.slides.add_slide(BLANK)
    header(sl, '누락 자료 리포트  ·  추가 캡처 목록', '남은 것은 1건 : swap 복귀(4D) 파형')
    chip(sl, '작업용 · 발표 전 삭제')
    cols = [('구분', 0.8), ('구간', 2.6), ('asm', 1.1), ('파형', 1.5), ('필요한 캡처 (Verdi 그룹)', 4.9), ('시간 (ns)', 1.6)]
    R = [('필요', '④ swap 복귀 (4D)', '21', '없음', ['DUT~DATA_PATH, REGISTER_FILE, BUBLLE STACK', '(ra·s0 복원, sp 112 → 160, i : 2 → 3)'],
          '1295 ~ 1385'),
         ('완료', '① main 진입', '1', '2 ~ 4', '-', '15 ~ 235'),
         ('완료', '② bubble_sort 진입', '5, 6', '7 ~ 9', '-', '235 ~ 415'),
         ('완료', '③ 안쪽 루프', '10, 14', '11 ~ 13, 15', '-', '415 ~ 625, 전체'),
         ('완료', '④ swap A·B·C', '16', '17 ~ 20', '-', '1005 ~ 1295'),
         ('완료', '⑤ 바깥 루프 j++', '22', '23 ~ 25', '-', '1915 ~ 2065'),
         ('완료', '⑤ 복귀 · main 종료', '26', '27 ~ 29', '-', '4405 ~ 4515')]
    ck = {'필요': 'red', '완료': 'green'}
    x = 0.4
    for h, w in cols:
        box(sl, x, 1.45, w, 0.45, h, fill='1F2937', size=13, bold=True, color='FFFFFF', align='c')
        x += w
    y = 1.9
    for i, r in enumerate(R):
        x, rh = 0.4, 0.75 if i == 0 else 0.58
        for j, ((h, w), v) in enumerate(zip(cols, r)):
            c, tint, lite = PAL[ck[r[0]]]
            box(sl, x, y, w, rh, v, fill=tint if j == 0 else 'FFFFFF', line='CBD5E1', size=12, margin=0.08,
                bold=j in (0, 1) or v == '없음', color=c if j == 0 or v == '없음' else INK,
                align='l' if j == 1 or (j == 4 and v != '-') else 'c')
            x += w
        y += rh
    text(sl, 0.4, y + 0.15, 12.5, 0.3, [[('참고  ', dict(bold=True, color='2563EB')),
         ('레지스터·메모리 값은 다음 클럭 엣지에서 바뀌므로 끝 시간은 10 ns 여유를 두었다.', {})]], size=12)
