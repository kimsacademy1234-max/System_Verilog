# Section 2 : bubble_sort 호출 (PC 0x58 – 0x13c)  — exec'd from build.py (helpers in scope)

P2 = {
    1: dict(c='0891B2', tint='CFFAFE', lite='67E8F9', name='인자 준비', rng='0x58 – 0x60'),
    2: dict(c='7C3AED', tint='EDE9FE', lite='C4B5FD', name='함수 호출 (jal)', rng='0x64'),
    3: dict(c='DC2626', tint='FEE2E2', lite='FCA5A5', name='bubble frame 생성', rng='0x78 – 0x84'),
    4: dict(c='059669', tint='D1FAE5', lite='6EE7B7', name='인자 저장', rng='0x88 – 0x8c'),
    5: dict(c='2563EB', tint='DBEAFE', lite='93C5FD', name='j = 0', rng='0x90 – 0x94'),
    6: dict(c='D97706', tint='FEF3C7', lite='FCD34D', name='j < num-1 검사', rng='0x130 – 0x13c'),
    7: dict(c='64748B', tint='E2E8F0', lite='CBD5E1', name='i = 0', rng='0x98 – 0x9c'),
}
CIRC2 = {i: c for i, c in enumerate('①②③④⑤⑥⑦', 1)}


def badge2(sl, x, y, n, d=0.3, size=12):
    return box(sl, x, y, d, d, str(n), fill=P2[n]['c'], shape=MSO_SHAPE.OVAL, size=size,
               bold=True, color='FFFFFF', align='c', margin=0)


C_SRC = ['main :  bubble_sort(data, 5);',
         'int bubble_sort(int *arr, int num) {',
         '    for (int j = 0; j < num-1; j++)',
         '        for (int i = 0; i < num-1-j; i++)',
         '            if (arr[i] < arr[i+1]) swap(..);']


S13()
S14()

# ================================ WAVEFORM 0x58 – 0x13c (scroll) ================================
def wave_scroll(imgs, bands, short, views, specs, tag):
    total = sum(h for _, _, h in imgs)
    gofs, g = {}, 0
    for fn, sw_, h in imgs:
        gofs[fn] = g
        g += h
    VX0_, VW_ = 0.35, 12.1
    f_ = VW_ / 2527
    VTOP_, VBOT_ = 1.58, 7.5
    vpx = (VBOT_ - VTOP_) / f_
    Xf = lambda px: VX0_ + px * f_
    for vi, (vname, off, concl) in enumerate(views):
        off = min(off, total - vpx)
        sl = prs.slides.add_slide(BLANK)
        Yf = lambda gpx, off=off: VTOP_ + (gpx - off) * f_
        for fn, sw_, h in imgs:
            nm(sl.shapes.add_picture(f'{MEDIA}/{fn}', Inches(VX0_), Inches(Yf(gofs[fn])), width=Inches(sw_ * f_)),
               tag + fn)
        steps = {}
        for key, v, c, fn, hide in specs:
            if (v is not None and v > vi) or vi in hide:
                continue
            s = nm(fn(sl, Xf, Yf, f_), tag + key)
            if v == vi:
                steps.setdefault(c, []).append(s)
        nm(box(sl, 0, 0, 13.333, VTOP_, '', fill='FFFFFF'), tag + 'mask')
        header(sl, title_w2, concl)
        nm(text(sl, VX0_, 1.2, 450 * f_ - 0.08, 0.3, [[('PHASE', dict(size=10, bold=True, color=MUTED))]],
                align='r'), tag + 'phlab')
        for ph, (a, b) in bands.items():
            nm(box(sl, Xf(a) + 0.02, 1.2, (b - a) * f_ - 0.04, 0.3,
                   [[(CIRC2[ph] + ' ', dict(size=12, bold=True, color='FFFFFF')),
                     (short[ph], dict(size=10, bold=True, color='FFFFFF'))]],
                   fill=P2[ph]['c'], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3, align='c', margin=0.01),
               tag + f'ph{ph}')
        mx, mw = 12.62, 0.46
        m = (VBOT_ - VTOP_) / total
        mm = [('CTRL', 0), ('REG', 1), ('MEM', 2), ('MEM', 3)]
        for (fn, sw_, h), (lab, k) in zip(imgs, mm):
            on = (vi == 0 and k == 0) or (vi == 1 and k == 1) or (vi == 2 and k >= 2)
            nm(box(sl, mx, VTOP_ + gofs[fn] * m, mw, h * m - 0.03,
                   [[(lab, dict(size=9, bold=True, color='FFFFFF' if on else MUTED))]],
                   fill='1F2937' if on else 'E5E7EB', align='c', margin=0), tag + 'mm' + fn)
        nm(box(sl, mx - 0.05, VTOP_ + off * m, mw + 0.1, vpx * m, '', line='DC2626', lw=2.25), tag + 'vp')
        nm(text(sl, mx - 0.2, 1.22, mw + 0.4, 0.28, [[(vname, dict(size=9, bold=True, color='DC2626'))]],
                align='c'), tag + 'vname')
        if vi:
            add_morph(sl)
        an = Anim()
        for c in sorted(steps):
            an.click(ins=steps[c])
        build_timing(sl, an)


title_w2 = 'instruction 0x58 – 0x13c  ·  파형 해석'
IMG2 = [('image25.png', 2522, 677), ('image26.png', 2527, 540), ('image27.png', 2527, 837),
        ('image28.png', 2527, 660)]
G25, G26, G27, G28 = 0, 677, 1217, 2054
BANDS2 = {1: (458, 843), 2: (843, 971), 3: (971, 1485), 4: (1485, 1742), 5: (1742, 1999), 6: (1999, 2512)}
SHORT2 = {1: '인자 준비', 2: 'jal', 3: 'frame 생성', 4: '인자 저장', 5: 'j = 0', 6: 'j < num-1 ?'}


def mrow(a):  # global px of a data_mem byte row center
    return G27 + 45 + 30 * (a - 160) if a <= 186 else G28 + 12 + 30 * (a - 187)


S2 = []


def sp2(key, view=None, click=None, hide=()):
    def deco(fn):
        S2.append((key, view, click, fn, set(hide)))
        return fn
    return deco


def co2(sl, x, y, w, h, lines, col, size=13):
    return box(sl, x, y, w, h, lines, fill='0B1220', alpha=90, line=col, lw=1.75, size=size, bold=True,
               color='FFFFFF', align='c', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25, margin=0.03, font=MONO)


CTRL2 = [(151, 'INSTR'), (211, 'PC'), (271, 'IMM'), (361, 'TYPE'), (391, 'ALU op'), (421, 'MEM op'),
         (451, 'ADDR'), (481, 'WDATA'), (511, 'RDATA'), (571, 'rd'), (601, 'rs1'), (631, 'rs2'), (661, 'WD')]
for py, lab in CTRL2:
    sp2(f'ct{py}')(lambda sl, X, Y, f, py=py, lab=lab: box(
        sl, X(30), Y(G25 + py - 14), 268 * f, 28 * f, [[(lab, dict(size=10, bold=True, color='F9FAFB'))]],
        fill='111827', align='r', margin=0.03))
KEY2 = {1: 'FBBF24', 2: 'FBBF24', 8: 'FBBF24', 10: 'FBBF24', 11: 'FBBF24', 14: 'FBBF24', 15: 'FBBF24'}
for n, ab in enumerate(ABI):
    sp2(f'abi{n}')(lambda sl, X, Y, f, n=n, ab=ab: box(
        sl, X(30), Y(G26 + 43 + 30 * n - 14), 268 * f, 28 * f,
        [[(f'x{n}  ', dict(size=10, color='9CA3AF', font=MONO)),
          (ab, dict(size=10, bold=True, color=KEY2.get(n, 'E5E7EB'), font=MONO))]],
        fill='3F3F46' if n in KEY2 else '111827', align='r', margin=0.03))
WORDS = {168: ('num', 4), 172: ('arr', 4), 184: ('i', 7), 188: ('j', 5), 200: ('s0', 3), 204: ('ra', 3)}
for w in range(160, 208, 4):
    lab = WORDS.get(w)
    sp2(f'w{w}')(lambda sl, X, Y, f, w=w, lab=lab: box(
        sl, X(30), Y(mrow(w) - 14), 268 * f, (mrow(w + 3) - mrow(w) + 28) * f,
        [[(lab[0], dict(size=13, bold=True, color='FFFFFF'))], [(f'M[{w}]', dict(size=10, color='E5E7EB',
                                                                                  font=MONO))]] if lab else
        [[(f'M[{w}]', dict(size=10, color='9CA3AF', font=MONO))]],
        fill=P2[lab[1]]['c'] if lab else '1F2937', align='c', margin=0.01))
    if w > 160:
        sp2(f'wl{w}')(lambda sl, X, Y, f, w=w: arrow(sl, X(30), Y(mrow(w) - 15), X(2527), Y(mrow(w) - 15),
                                                     '94A3B8', w=0.75, head=False))
for n in (1, 2, 8, 10, 11, 14, 15):
    sp2(f'kr{n}')(lambda sl, X, Y, f, n=n: box(sl, X(455), Y(G26 + 43 + 30 * n - 14), (2527 - 455) * f, 28 * f,
                                               '', line='FBBF24', lw=1, dash='sysDash'))

# ---- view 0 : Control
CO_V0 = {1: ('a5·a1·a0 준비', 12), 2: ('JAL', 12), 3: ('sp-48 · ra/s0 백업', 13),
         4: ('arr·num 저장', 12), 5: ('j=0 → j', 12), 6: ('LW·ADDI·LW → BLT', 13)}
for ph, (a, b) in BANDS2.items():
    sp2(f'band{ph}', 0, ph)(lambda sl, X, Y, f, ph=ph, a=a, b=b: box(
        sl, X(a), Y(30), (b - a) * f, Y(2714) - Y(30), '', fill=P2[ph]['c'], alpha=7, line=P2[ph]['c'], lw=2))
    t, sz = CO_V0[ph]
    sp2(f'c0_{ph}', 0, ph)(lambda sl, X, Y, f, ph=ph, a=a, b=b, t=t, sz=sz: co2(
        sl, X(a) + 0.04, Y(292), (b - a) * f - 0.08, 0.3, t, P2[ph]['c'], size=sz if (b - a) * f > 1.5 else 10))
# jumps on the PC row
sp2('j64', 0, 2)(lambda sl, X, Y, f: box(sl, X(843), Y(197), (1100 - 843) * f, 28 * f, '', line=P2[2]['lite'], lw=2.5))
sp2('j94', 0, 5)(lambda sl, X, Y, f: box(sl, X(1871), Y(197), (2128 - 1871) * f, 28 * f, '', line=P2[5]['lite'], lw=2.5))
sp2('j13c', 0, 6)(lambda sl, X, Y, f: box(sl, X(2385), Y(197), (2512 - 2385) * f, 28 * f, '', line=P2[6]['lite'],
                                          lw=2.5))
sp2('j13cb', 0, 6)(lambda sl, X, Y, f: box(sl, X(2385), Y(347), (2512 - 2385) * f, 28 * f, '', line=P2[6]['lite'],
                                           lw=2.5))
for ph, (a, b) in [(3, (1100, 1357)), (4, (1485, 1742)), (5, (1742, 1871))]:
    sp2(f'st{ph}', 0, ph)(lambda sl, X, Y, f, ph=ph, a=a, b=b: box(
        sl, X(a) + 0.02, Y(437), (b - a) * f - 0.04, 58 * f, '', line=P2[ph]['lite'], lw=2.25))

# ---- view 1 : Register
H1 = (2,)
sp2('r1', 1, 1, H1)(lambda sl, X, Y, f: co2(sl, X(470), Y(G26 + 160), 1.75, 0.58,
                                            ['a0 = 212', [('a1 = 5', dict(size=13))]], P2[1]['c'], size=13))
sp2('r2', 1, 2, H1)(lambda sl, X, Y, f: co2(sl, X(860), Y(G26 + 118), 2.3, 0.36, 'ra = 0x68 (104)', P2[2]['c'], size=14))
sp2('r2a', 1, 2, H1)(lambda sl, X, Y, f: arrow(sl, X(980), Y(G26 + 118), X(978), Y(G26 + 85), P2[2]['lite'], w=2))
sp2('r3', 1, 3, H1)(lambda sl, X, Y, f: co2(sl, X(1110), Y(G26 + 395), 2.1, 0.58,
                                           ['sp 208 → 160', [('s0 256 → 208', dict(size=13))]], P2[3]['c'], size=13))
for k, (rn, px, a) in enumerate([(10, 1614, 172), (11, 1742, 168)]):
    sp2(f'r4_{k}', 1, 4)(lambda sl, X, Y, f, rn=rn, px=px, a=a: arrow(
        sl, X(px - 40), Y(G26 + 43 + 30 * rn + 12), X(px), Y(mrow(a)), '6EE7B7', w=2.25, dash='sysDot'))
sp2('r6a', 1, 6)(lambda sl, X, Y, f: box(sl, X(1999), Y(G26 + 43 + 30 * 14 - 14), (2527 - 1999) * f, 58 * f, '',
                                         line=P2[6]['lite'], lw=3))
sp2('r6', 1, 6, H1)(lambda sl, X, Y, f: co2(sl, X(2000), Y(G26 + 160), 2.5, 0.58,
                                           ['a5 = num-1 = 4', [('a4 = j = 0 → taken', dict(size=12))]],
                                           P2[6]['c'], size=13))

# ---- view 2 : Memory
for key, ph, a, px, lab, xoff in [('m3a', 3, 204, 1235, 'ra = 0x68 (104)', 640), ('m3b', 3, 200, 1362, 's0 = 256', 760),
                                  ('m4a', 4, 172, 1620, 'arr = 212', 900), ('m4b', 4, 168, 1749, 'num = 5', 1000),
                                  ('m5', 5, 188, 1877, 'j = 0', 1100)]:
    cl = {3: 1, 4: 2, 5: 3}[ph]
    sp2(key, 2, cl)(lambda sl, X, Y, f, ph=ph, a=a, px=px, lab=lab, xoff=xoff: co2(
        sl, X(xoff), Y(mrow(a) + 45) - 0.2, 0.25 + 0.135 * len(lab), 0.4, lab, P2[ph]['c'], size=15))
    sp2(key + 'x', 2, cl)(lambda sl, X, Y, f, ph=ph, a=a, px=px, xoff=xoff, lab=lab: arrow(
        sl, X(xoff) + 0.25 + 0.135 * len(lab), Y(mrow(a) + 45), X(px), Y(mrow(a) + 45), P2[ph]['lite'], w=2.25))

wave_scroll(IMG2, BANDS2, SHORT2, [
    ('Control', 0, '제어 신호로 보는 6단계 : 인자 준비 → jal → frame 생성 → 인자 저장 → j = 0 → 조건 검사'),
    ('Register', 470, 'a0·a1로 212·5를 넘기고 ra = 0x68 저장, sp·s0가 각각 48 B씩 내려가 bubble frame 기준이 된다'),
    ('Memory', 99999, 'bubble frame(M[160~207])에 ra·s0 백업, arr·num 저장, j = 0이 차례로 쌓인다'),
], S2, 'b_')
