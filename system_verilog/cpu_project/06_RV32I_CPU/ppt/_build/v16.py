# v15 -> v16 : func.c 파형을 구간당 1장으로 합치고, 명령어마다 CTRL -> MEM -> REG (load) / CTRL -> MEM (store) 로 지그재그 진행
# python3 v16.py user15.pptx media out.pptx      명령어 순서·값은 in16/func_sim.log 에서 읽는다
import sys, os, re as _r
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
R = lambda f: open(HERE + f, encoding='utf8').read()
src = R('build.py')
i, j = src.index('sldIdLst = prs.slides._sldIdLst'), src.index("BLANK = [")
src = src[:i] + 'sldIdLst = prs.slides._sldIdLst\n' + src[j:]
exec(src[:src.index("exec(open(__file__.replace('build.py', 'engine.py')")])
exec(R('engine.py'))
P_NS = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'

# ---------------------------------------------------------------- 실행 로그
AB = ['zero', 'ra', 'sp', 'gp', 'tp', 't0', 't1', 't2', 's0', 's1'] + [f'a{k}' for k in range(8)] + [f's{k}' for k in range(2, 12)] + \
     ['t3', 't4', 't5', 't6']
LOG = []
for ln in open(HERE + 'in16/func_sim.log', encoding='utf8'):
    m = _r.match(r' ([0-9a-f]{8})  [0-9a-f]{8}  (\w+)\s+(.+?)\s{2,}(\w{8})  (\w{8})  (?:(\S+)\s+(\w{8})|\(rd=x0)', ln)
    if m:
        LOG.append(m.groups())
assert len(LOG) == 460
hx = lambda s: None if 'x' in s else int(s, 16)
sg = lambda v: v - (1 << 32) if v >> 31 else v


def trace():
    reg, mem, out = {0: 0}, {}, []
    for n, (pc, op, arg, a, b, dst, val) in enumerate(LOG):
        pc = int(pc, 16)
        nxt = int(LOG[n + 1][0], 16) if n + 1 < len(LOG) else pc
        xs = [int(q) for q in _r.findall(r'\bx(\d+)', arg)]
        ab = lambda s: _r.sub(r'\bx(\d+)', lambda q: AB[int(q.group(1))], s)
        e = dict(pc=pc, op=op, asm=f'{op.lower()} {ab(arg)}', nxt=nxt)
        if op == 'LW':
            e.update(kind='load', rd=xs[0], addr=(reg[xs[1]] + int(_r.search(r'(-?\d+)\(', arg).group(1))) & 0xffffffff, val=hx(val))
            assert mem.get(e['addr']) == e['val'], (n, e)
        elif op == 'SW':
            e.update(kind='store', rs=xs[0], addr=int(dst[2:-1]), val=hx(val))
            mem[e['addr']] = e['val']
        elif op in ('BLT', 'BGE'):
            l, r = reg[xs[0]], reg[xs[1]]
            t = nxt != pc + 4
            assert t == ((l < r) if op == 'BLT' else (l >= r))
            e.update(kind='jump', txt=f"{l} {'<' if op == 'BLT' else '≥'} {r} {'참' if t else '거짓'} → PC {nxt:#x}")
            e['asm'] = f'{op.lower()} {AB[xs[0]]}, {AB[xs[1]]}, {pc + int(arg.split(",")[-1]):#x}'
        elif op in ('JAL', 'JALR'):
            e.update(kind='jump', txt=f'PC → {nxt:#x}')
            if xs[0]:
                e.update(rd=xs[0], val=pc + 4)
                e['asm'] = f'jal ra, {nxt:#x}'
            else:
                e['asm'] = 'ret' if op == 'JALR' else f'j {nxt:#x}'
        elif not xs[0]:
            e.update(kind='nop', asm='nop')
        else:
            e.update(kind='alu', rd=xs[0], val=hx(val))
            im = arg.split(', ')[-1]
            if op == 'ADDI' and xs[1] == 0:
                e['asm'] = f'li {AB[xs[0]]}, {im}'
            elif op == 'ADDI' and im == '0':
                e['asm'] = f'mv {AB[xs[0]]}, {AB[xs[1]]}'
        if e.get('rd'):
            reg[e['rd']] = e['val']
        out.append(e)
    return out


TR = trace()


def vs(e, r=None):
    v = e['val']
    if v is None:
        return 'X'
    return f'{v:#x}' if v > 0xffff or r == 1 else str(v)


# ---------------------------------------------------------------- 파형 합성
C3 = [(-60, 'clk'), (60, 'PC'), (240, 'ALU op'), (300, 'ADDR'), (330, 'WDATA'), (360, 'RDATA'), (420, 'rd')]
PXL, PXR = 450, 2522
WX0, WF = 2.0, (12.98 - 2.0) / (PXR - PXL)          # 파형 왼쪽 x, in / px
WY, WB = 2.06, 7.42
KC = dict(load=('059669', '6EE7B7', 'LOAD'), store=('D97706', 'FCD34D', 'STORE'), alu=('2563EB', '93C5FD', '연산'),
          jump=('7C3AED', 'C4B5FD', '분기 · 점프'), nop=('64748B', 'CBD5E1', 'NOP'))
IMC = {}


def img(fn):
    if fn not in IMC:
        IMC[fn] = np.array(Image.open(HERE + fn).convert('RGB'))
    return IMC[fn]


def strip(fn, y, sc=1.0, dx=0):
    """행 1개(높이 30px)를 PXL~PXR 구간만 잘라 시간축에 맞춘다"""
    a = img(fn)
    y = int(round(y))
    o = np.zeros((30, a.shape[1], 3), np.uint8)
    for k in range(30):
        if 0 <= y - 15 + k < a.shape[0]:
            o[k] = a[y - 15 + k]
    im = Image.fromarray(o)
    if sc != 1:
        im = im.resize((int(round(a.shape[1] * sc)), 30), Image.LANCZOS)
    out = Image.new('RGB', (PXR - PXL, 30))
    out.paste(im, (dx - PXL, 0))
    return np.array(out)


def repeat(a, E):
    """여러 cycle 이 이어지는 칸의 글자를 cycle 마다 가운데에 반복 (캡처 픽셀 그대로, 값이 바뀌는 경계는 원본)"""
    a = a.copy()
    W = a.shape[1]
    E = [int(round(e)) for e in E if 6 < e < W - 6]
    b = a.max(axis=2) > 90
    ln = np.flatnonzero((a.max(axis=2) > 60).mean(axis=1) > 0.5)        # 버스 위·아래 선
    up, dn = [k for k in ln if k < 13], [k for k in ln if k > 17]
    if not up or not dn:
        return a
    t0, t1 = max(up) + 1, min(dn)
    tr = [e for e in E if b[t0 + 1:t0 + 3, e - 4:e + 5].any() and b[t1 - 3:t1 - 1, e - 4:e + 5].any()]
    cy_ = (a[:, :, 1] > 95) & (a[:, :, 2] > 95) & (a[:, :, 0] < 90)       # 값 글자(하늘색)만, 마커 선 제외
    mk = b[t0 + 1:t0 + 3].any(axis=0) & b[t1 - 3:t1 - 1].any(axis=0)       # 위아래로 관통 = 마커 선·경계
    cy_[:, mk] = False
    red = lambda x0, x1: (lambda m: m[0] > 2 * m[1] + 20)(a[ln, x0:x1].reshape(-1, 3).mean(axis=0))   # X 구간은 빨간 선
    has = lambda p, q: cy_[t0 + 3:t1 - 3, p + 5:q - 4].any()
    k = 1
    while k < len(tr) - 1:                                             # 마커 선을 경계로 잘못 본 곳 : 한쪽 칸에 글자가 없음
        if has(tr[k - 1], tr[k]) and has(tr[k], tr[k + 1]) or red(tr[k] - 22, tr[k] - 7) != red(tr[k] + 7, tr[k] + 22):
            k += 1
        else:
            del tr[k]
    for p, q in zip(tr, tr[1:]):
        cy = [e for e in E if p <= e <= q]
        if len(cy) < 3:
            continue
        xs = np.flatnonzero(cy_[t0 + 3:t1 - 3, p + 7:q - 6].any(axis=0)) + p + 7
        if not len(xs) or xs[-1] - xs[0] > min(v - u for u, v in zip(cy, cy[1:])) - 8:
            continue
        x0, x1 = xs[0] - 1, xs[-1] + 2
        if mk[x0:x1].any():                                            # 글자에 마커가 겹침 : 원본 유지
            continue
        g = a[t0 + 1:t1, x0:x1].copy()
        a[t0 + 1:t1, x0:x1] = 0
        for u, v in zip(cy, cy[1:]):
            m = (u + v) // 2 - (x1 - x0) // 2
            a[t0 + 1:t1, m:m + x1 - x0] = g
    return a


class Zig:
    """ctrl=(파일, INSTR 행 y, sc, dx, 행 offset 보정), reg=(파일, x0 y, sc, dx), mem={addr byte: (파일, y, sc, dx)}"""

    def __init__(self, key, title, chip_t, concl, n0, n, x0, cyc, phases, ctrl, regs, words, mem, groups=None, static=()):
        self.__dict__.update(locals())
        self.x = lambda k: min(max(WX0 + (x0 + cyc * k - PXL) * WF, WX0), 12.98)
        self.T = TR[n0:n0 + n]

    def compose(self):
        fn, y0, sc, dx, off = self.ctrl
        E = [self.x0 + self.cyc * k - PXL for k in range(-2, self.n + 2)]
        rows = [('c', lab, strip(fn, y0 + (off or {}).get(lab, d) * sc, sc, dx)) for d, lab in C3]
        rows = [(a, lab, v if lab == 'clk' else repeat(v, E)) for a, lab, v in rows]
        rows.append(('gap', 'REGISTER', None))
        fr, ry, rs, rdx = self.ctrl_reg
        rows += [('r', r, strip(fr, ry + 30 * r * rs, rs, rdx)) for r in self.regs]
        rows.append(('gap', 'MEMORY', None))
        for a, (lab, ck, nb) in self.words.items():
            for b in range(nb):
                f_, y_, s_, d_ = self.mem(a + b)
                rows.append(('m', (a, b), strip(f_, y_, s_, d_)))
        self.rows = rows
        ng = sum(r[0] == 'gap' for r in rows)
        self.p = min(0.33, (WB - WY) / (len(rows) - ng + 0.95 * ng))
        ph = int(round(self.p / WF))                       # 행 간격 px
        gh = int(round(ph * 0.95))
        H = sum(gh if r[0] == 'gap' else ph for r in rows)
        out = np.zeros((H, PXR - PXL, 3), np.uint8)
        self.y, t = {}, 0
        for kd, k, a in rows:
            h = gh if kd == 'gap' else ph
            if a is not None:
                c = t + h // 2
                hh = min(15, h // 2)
                out[c - hh:c + hh] = a[15 - hh:15 + hh]
            self.y[(kd, k)] = (WY + t * WF, h * WF)
            t += h
        self.H = H * WF
        Image.fromarray(out).save(HERE + f'wave16/{self.key}.png')

    def steps(self):
        ph = lambda k: next(p for p, (a, b, _, _) in self.phases.items() if a <= k < b)
        if self.groups:
            return self.groups
        g = []
        for k, e in enumerate(self.T):
            if g:
                q = self.T[g[-1][-1]]
                flat = ('alu', 'jump', 'nop')
                if ph(k) == ph(g[-1][-1]) and len(g[-1]) < 3 and (
                        (e['kind'] in flat and q['kind'] in flat) or (e['kind'] == 'store' == q['kind'])):
                    g[-1].append(k)
                    continue
            g.append([k])
        return g

    def flow(self, e):
        r = AB[e['rd']] if e.get('rd') else ''
        if e['kind'] == 'load':
            return f"M[{e['addr']}]{self.nm(e)} = {vs(e, e['rd'])} → {r}"
        if e['kind'] == 'store':
            return f"{AB[e['rs']] if e['rs'] else '0'}{'' if not e['rs'] else ' = ' + vs(e, e['rs'])} → M[{e['addr']}]{self.nm(e)}"
        if e['kind'] == 'alu':
            return f"{r} = {vs(e)}"
        if e['kind'] == 'jump':
            return (f"{r} = {vs(e, 1)}, " if r else '') + e['txt']
        return ''

    def nm(self, e):
        lab = self.words.get(e['addr'], ('',))[0]
        return f' {lab}' if lab else ''

    def build(self):
        self.compose()
        sl = prs.slides.add_slide(BLANK)
        header(sl, self.title, self.concl)
        chip(sl, self.chip_t)
        x, p = self.x, self.p
        box(sl, 0.35, WY, 12.63, self.H, '', fill='000000')
        pic = sl.shapes.add_picture(HERE + f'wave16/{self.key}.png', Inches(WX0), Inches(WY), width=Inches((PXR - PXL) * WF))
        pic.name = f'파형 {self.key}'
        f10 = 12 if p > 0.25 else 11 if p > 0.215 else 10
        # ---- 왼쪽 이름
        for (kd, k), (y, h) in self.y.items():
            if kd == 'gap':
                box(sl, 0.35, y, 12.63, h, [[(k, dict(size=8, bold=True, color='9CA3AF'))]], fill='1F2937', margin=0.06)
            elif kd == 'c':
                box(sl, 0.35, y, WX0 - 0.4, h, [[(k, dict(size=f10, bold=True, color='F9FAFB'))]], align='r', margin=0.04)
            elif kd == 'r':
                box(sl, 0.35, y, WX0 - 0.4, h, [[(f'x{k} ', dict(size=f10 - 1, color='9CA3AF', font=MONO)),
                                                 (AB[k], dict(size=f10, bold=True, color='FBBF24', font=MONO))]], align='r', margin=0.04)
        for a, (lab, ck, nb) in self.words.items():
            y, h = self.y[('m', (a, 0))]
            box(sl, 0.37, y + 0.008, WX0 - 0.42, p * nb - 0.016, [[(lab + ' ' if lab else '', dict(size=f10, bold=True, color='FFFFFF')),
                (f'M[{a}]', dict(size=f10 - 1, color='E5E7EB', font=MONO))]], fill=PAL[ck][0], align='r', margin=0.05)
        # ---- 구간
        text(sl, 0.35, 1.17, WX0 - 0.45, 0.28, [[('PHASE', dict(size=10, bold=True, color=MUTED))]], align='r')
        for n, (a, b, ck, lab) in self.phases.items():
            box(sl, x(a) + 0.015, 1.17, x(b) - x(a) - 0.03, 0.28, [[(CNUM[n - 1] + ' ', dict(size=11, bold=True, color='FFFFFF')),
                (lab, dict(size=10, bold=True, color='FFFFFF'))]], fill=PAL[ck][0], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3, align='c', margin=0.0)
            for q in {a, b}:
                arrow(sl, x(q), WY, x(q), WY + self.H, PAL[ck][0], w=1, head=False)
        # ---- 현재 명령 줄 : 시작 화면은 범례
        BY, BH = 1.53, 0.45
        leg = [('클릭마다 명령어 순서대로     ', dict(size=12, bold=True, color='E5E7EB'))]
        for kd, t in (('load', 'load : 명령 → MEM → REG'), ('store', 'store : 명령 → MEM'), ('alu', '연산 : 명령 → REG'), ('jump', '분기 · 점프 : 명령 → PC')):
            leg += [('●  ', dict(size=12, color=KC[kd][1])), (t + '     ', dict(size=12, color=KC[kd][1]))]
        box(sl, 0.35, BY, 12.63, BH, [leg], fill='111827', margin=0.15)
        # ---- 고정 표시(바뀌지 않는 값)
        for a, v, k0, k1 in self.static:
            y, h = self.y[('m', (a, 0))]
            box(sl, x(k0), y + 0.01, x(k1) - x(k0), h - 0.02, v, fill='1F2937', line='9CA3AF', lw=1, size=f10, bold=True, color='FFFFFF', font=MONO,
                align='c', margin=0)
        # ---- 클릭별
        ctop, cbot = self.y[('c', 'PC')][0], sum(self.y[('c', 'rd')])
        clicks, prev = [], []

        def vbox(y, h, k0, k1, v, col):
            a, b = x(k0), x(k1)
            return box(sl, a + 0.01, y + 0.008, b - a - 0.02, h - 0.016, v, fill='0B1220', line=col, lw=2, size=f10, bold=True, color='FFFFFF', font=MONO,
                       align='c', margin=0)

        def life(k, same):                               # 값이 유지되는 cycle (최대 3)
            q = next((m for m in range(k + 1, len(self.T)) if same(self.T[m])), k + 9)
            return min(q + 1, k + 4)
        wr = lambda r: (lambda e: e.get('rd') == r)
        st = lambda a: (lambda e: e['kind'] == 'store' and e['addr'] == a)
        for g in self.steps():
            fx, t, keep = [], 0, []
            E = [self.T[k] for k in g]
            main = next((e['kind'] for e in E if e['kind'] in ('load', 'store')), next((e['kind'] for e in E if e['kind'] == 'jump'), E[0]['kind']))
            segs = []
            if len(g) > 3:                                # 같은 store 반복
                assert all(e['kind'] == 'store' and e['rs'] == 0 for e in E)
                segs = [(f'sw zero ×{len(g)}', dict(size=14, bold=True, font=MONO, color='FFFFFF')),
                        (f"    0 → M[{E[0]['addr']} ~ {E[-1]['addr']}]", dict(size=14, bold=True, font=MONO, color=KC['store'][1]))]
            else:
                sz = 14 if len(g) < 3 else 12
                for q, e in enumerate(E):
                    segs += [(('     ' if q else '') + f"{e['pc']:02x}  ", dict(size=sz - 2, font=MONO, color='9CA3AF')),
                             (e['asm'], dict(size=sz, bold=True, font=MONO, color='FFFFFF')),
                             ('  ' + self.flow(e), dict(size=sz, bold=True, font=MONO, color=KC[e['kind']][1]))]
            bar = box(sl, 0.35, BY, 12.63, BH, [segs], fill='111827', margin=0.15)
            bar._element.txBody.find(qn('a:bodyPr')).set('lIns', str(int(1.25 * 914400)))
            tag = box(sl, 0.43, BY + 0.07, 1.02, BH - 0.14, KC[main][2] if len({e['kind'] for e in E}) == 1 or main != 'store' else '연산 · STORE',
                      fill=KC[main][0], size=10, bold=True, color='FFFFFF', align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3)
            fx += [(bar, 0, 'fade'), (tag, 0, 'fade')]
            for k, e in zip(g, E):
                c, lite, _ = KC[e['kind']]
                col = box(sl, x(k) + 0.01, ctop, x(k + 1) - x(k) - 0.02, cbot - ctop, '', fill=c, alpha=22, line=lite, lw=2.25)
                fx.append((col, t, 'fade')); keep.append(col)
                w = x(k + 1) - x(k)
                u = t
                if e['kind'] == 'load':
                    n_ = self.words[e['addr']][2]
                    y, h = self.y[('m', (e['addr'], 0))]
                    ry, rh = self.y[('r', e['rd'])]
                    a1 = arrow(sl, x(k) + w * 0.3, cbot, x(k) + w * 0.3, y, lite, w=2.5)
                    b1 = vbox(y, p * n_, k, k + 1, vs(e, e['rd']), lite)
                    a2 = arrow(sl, x(k) + w * 0.72, y, x(k + 1) + min(w * 0.3, 0.2), ry + rh, lite, w=2.5)
                    b2 = vbox(ry, rh, k + 1, life(k, wr(e['rd'])), vs(e, e['rd']), lite)
                    fx += [(a1, u + 300, 'down'), (b1, u + 650, 'fade'), (a2, u + 1000, 'up'), (b2, u + 1350, 'fade')]
                    keep += [a1, a2]
                    t += 1600
                elif e['kind'] == 'store':
                    n_ = self.words[e['addr']][2]
                    y, h = self.y[('m', (e['addr'], 0))]
                    a1 = arrow(sl, x(k) + w * 0.5, cbot, x(k + 1) + min(w * 0.3, 0.2), y, lite, w=2.5)
                    b1 = vbox(y, p * n_, k + 1, life(k, st(e['addr'])), vs(e, e['rs']), lite)
                    fx += [(a1, u + 300, 'down'), (b1, u + 650, 'fade')]
                    keep.append(a1)
                    t += 250 if len(g) > 3 else 900
                else:
                    if e.get('rd'):
                        ry, rh = self.y[('r', e['rd'])]
                        a1 = arrow(sl, x(k) + w * 0.5, cbot, x(k + 1) + min(w * 0.3, 0.2), ry, lite, w=2.5)
                        b1 = vbox(ry, rh, k + 1, life(k, wr(e['rd'])), vs(e, e['rd']), lite)
                        fx += [(a1, u + 300, 'down'), (b1, u + 650, 'fade')]
                        keep.append(a1)
                    if e['kind'] == 'jump' and k + 1 < len(self.T) + 1 and x(k + 2) - x(k + 1) > 0.1:
                        y, h = self.y[('c', 'PC')]
                        b1 = vbox(y, h, k + 1, k + 2, f"{e['nxt']:x}", lite)
                        fx.append((b1, u + 500, 'fade'))
                        keep.append(b1)
                    t += 900 if e['kind'] != 'nop' else 300
            clicks.append((prev, fx))
            prev = keep
        timing(sl, clicks)
        print(self.key, '행', len(self.y), 'pitch %.3f' % p, '클릭', len(clicks))


def timing(sl, clicks):
    ids = iter(range(3, 10 ** 6))

    def eff(sp, delay, how, node, out=False):
        i0, i1, i2 = next(ids), next(ids), next(ids)
        tgt = f'<p:tgtEl><p:spTgt spid="{sp.shape_id}"/></p:tgtEl>'
        pid, sub, flt = {'fade': (10, 0, 'fade'), 'down': (22, 1, 'wipe(up)'), 'up': (22, 4, 'wipe(down)')}[how]
        d = 200 if out else 300
        setv = (f'<p:set><p:cBhvr><p:cTn id="{i1}" dur="1" fill="hold"><p:stCondLst><p:cond delay="{d - 1 if out else 0}"/></p:stCondLst></p:cTn>{tgt}'
                f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="{"hidden" if out else "visible"}"/>'
                f'</p:to></p:set>')
        an = (f'<p:animEffect transition="{"out" if out else "in"}" filter="{flt}"><p:cBhvr><p:cTn id="{i2}" dur="{d}"/>{tgt}</p:cBhvr></p:animEffect>')
        return (f'<p:par><p:cTn id="{i0}" presetID="{pid}" presetClass="{"exit" if out else "entr"}" presetSubtype="{sub}" fill="hold" nodeType="{node}">'
                f'<p:stCondLst><p:cond delay="{delay}"/></p:stCondLst><p:childTnLst>{an + setv if out else setv + an}</p:childTnLst></p:cTn></p:par>')
    seq = []
    for outs, fx in clicks:
        a, b = next(ids), next(ids)
        L = [(s, 0, 'fade', True) for s in outs] + [(s, d, h, False) for s, d, h in fx]
        body = ''.join(eff(s, d, h, 'clickEffect' if q == 0 else 'withEffect', o) for q, (s, d, h, o) in enumerate(L))
        seq.append(f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{b}" '
                   f'fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{body}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    xml = (f'<p:timing {P_NS}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" '
           f'nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{"".join(seq)}</p:childTnLst></p:cTn><p:prevCondLst><p:cond '
           f'evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl>'
           f'<p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>')
    sl._element.append(etree.fromstring(xml))


def bytes_map(*src):
    """(파일, 시작 addr, 끝 addr, 시작 addr 의 y, sc, dx) 목록 -> addr byte 의 (파일, y, sc, dx)"""
    def f(a):
        for fn, a0, a1, y0, sc, dx in src:
            if a0 <= a <= a1:
                return fn, (y0 + 30 * (a - a0)) * 1.0, sc, dx
        raise KeyError(a)
    return f


own = lambda key, *ad: [(f'in16/{key}.png', a, a, 195 + 30 * q, 1, 0) for q, a in enumerate(ad)]
DW = {212 + 4 * k: (f'data[{k}]', 'blue', 1) for k in range(6)}
Z = {}

Z['A'] = Zig('main', 'instruction 0x00 – 0x54  ·  main 진입 파형', '① main 진입',
             'sp를 48 B 내려 frame을 열고 data[0~5]를 0으로 지운 뒤, a5에 실은 값을 하나씩 메모리에 저장한다', 0, 22, 577.4, 84.6,
             {1: (-1.5, 1, 'slate', 'SP 설정'), 2: (1, 5, 'red', 'Frame 생성'), 3: (5, 11, 'blue', '0 초기화'), 4: (11, 22, 'amber', '값 저장')},
             ('media/image15.png', 159, 1, 0, {'clk': -60, 'PC': 60, 'ALU op': 300, 'ADDR': 360, 'WDATA': 390, 'RDATA': 415, 'rd': 480}), (2, 8, 15),
             {**DW, 236: ('lui', 'amber', 1), 248: ('s0', 'red', 1), 252: ('ra', 'red', 1)},
             bytes_map(('media/image17.png', 212, 239, 45, 1, 0), *own('A', 248, 252)),
             groups=[[0], [1], [2, 3], [4], list(range(5, 11))] + [[k, k + 1] for k in range(11, 21, 2)] + [[21]])
Z['A'].ctrl_reg = ('media/image16.png', 49, 1, 0)

Z['bs'] = Zig('bs', 'instruction 0x58 – 0x9c  ·  bubble_sort 호출과 for 루프 진입 파형', '② bubble_sort 호출',
              'ra·s0와 인자 212·5를 bubble frame에 저장하고, j = 0, i = 0을 저장한 뒤 안쪽 루프로 들어간다', 22, 18, 563.5, 102.86,
              {1: (0, 3, 'teal', '인자 준비'), 2: (3, 4, 'purple', 'jal'), 3: (4, 8, 'red', 'frame 생성'), 4: (8, 10, 'green', '인자 저장'),
               5: (10, 12, 'blue', 'j = 0'), 6: (12, 16, 'amber', 'j < num-1 ?'), 7: (16, 18, 'slate', 'i = 0')},
              ('wave3/bs_ctrl.png', 151, 1, 0, None), (1, 2, 8, 10, 11, 14, 15),
              {168: ('num', 'green', 1), 172: ('arr', 'green', 1), 184: ('i', 'slate', 1), 188: ('j', 'blue', 1), 200: ('s0', 'red', 2), 204: ('ra', 'red', 1)},
              bytes_map(('wave3/bs_stk1.png', 160, 191, 47, 1, -1), ('wave3/bs_stk2.png', 192, 207, 12, 1, 2)))
Z['bs'].ctrl_reg = ('wave3/bs_reg.png', 44, 1, -1)

Z['i0'] = Zig('i0', 'instruction 0x10c → 0xa0 → 0x100  ·  안쪽 루프 파형 (j = 0, i = 0)', '③ 안쪽 루프',
              'arr[0] = 5와 arr[1] = 3을 메모리에서 읽어 비교하고, 5 ≥ 3이라 swap 없이 i = 1만 저장한다', 40, 21, 547, 90.19,
              {1: (0, 6, 'amber', 'i < num-1-j ?'), 2: (6, 11, 'teal', 'arr[i] 읽기'), 3: (11, 17, 'purple', 'arr[i+1] 읽기'), 4: (17, 21, 'green', '비교 · i++')},
              ('wave3/i0_1.png', 154, 1, 0, None), (13, 14, 15),
              {168: ('num', 'green', 1), 172: ('arr', 'green', 1), 184: ('i', 'slate', 1), 188: ('j', 'blue', 1), 212: DW[212], 216: DW[216]},
              bytes_map(('wave3/i0_3.png', 160, 191, 43, 1, 0), *own('i0', 212, 216)))
Z['i0'].ctrl_reg = ('wave3/i0_2.png', 45, 1, 0)

S_ = 2527 / 2552
Z['sw'] = Zig('swap', 'instruction 0xcc – 0x194  ·  swap 파형 (j = 0, i = 2)', '④ swap',
              '값이 아니라 주소 220·224를 넘겼기 때문에, swap이 main의 data[2]·data[3]을 직접 1 ↔ 2로 바꾼다', 99, 29, 524, 67.31,
              {1: (0, 10, 'teal', '&arr[2] · &arr[3] 계산'), 2: (10, 13, 'red', '인자·jal'), 3: (13, 19, 'green', 'swap frame 생성'),
               4: (19, 22, 'pink', 'temp=*a'), 5: (22, 26, 'indigo', '*a = *b'), 6: (26, 29, 'amber', '*b=temp')},
              ('wave3/sw_ctrl.png', 154, S_, 5, None), (1, 2, 8, 10, 11, 13, 14, 15),
              {120: ('b', 'green', 1), 124: ('a', 'green', 1), 140: ('temp', 'pink', 1), 152: ('s0', 'green', 1), 156: ('ra', 'green', 2),
               172: ('arr', 'slate', 1), 184: ('i', 'slate', 1), 220: DW[220], 224: DW[224]},
              bytes_map(('wave3/sw_stk1.png', 112, 143, 40, 1, 3), ('wave3/sw_stk2.png', 145, 159, 15, 1, 1), *own('sw', 172, 184),
                        ('wave3/sw_main.png', 208, 239, 39, 1, 3)))
Z['sw'].ctrl_reg = ('wave3/sw_reg.png', 45, 1, 0)

Z['sr'] = Zig('swap_ret', 'instruction 0x198 – 0x1a8 → 0x100  ·  swap 복귀 파형 (i = 2 → 3)', '④ swap 복귀',
              'swap frame에서 ra·s0를 되찾고 sp를 올려 0x100으로 복귀한 뒤, i = 3을 저장한다', 128, 8, 650, 215.06,
              {1: (0, 3, 'teal', 'ra·s0 복원'), 2: (3, 5, 'red', 'sp 복귀 · ret'), 3: (5, 8, 'green', 'i++')},
              ('wave3/sr_ctrl.png', 154, 1, 0, None), (1, 2, 8, 15),
              {152: ('s0', 'green', 1), 156: ('ra', 'green', 2), 184: ('i', 'slate', 1)},
              bytes_map(('wave3/sr_stk.png', 160, 191, 44, 1, 0), *own('sr', 152, 153, 156, 157)))
Z['sr'].ctrl_reg = ('wave3/sr_reg.png', 45, 1, 0)

Z['j'] = Zig('outer', 'instruction 0x10c – 0x13c → 0x98  ·  바깥 루프 j++ 파형 (j = 0 → 1)', '⑤ 바깥 루프',
             'i = 4에서 안쪽 루프가 끝나 j = 1을 저장하고, 1 < 4가 참이라 i = 0부터 다시 돈다', 190, 15, 463, 136.67,
             {1: (0, 6, 'slate', 'i < num-1-j ?'), 2: (6, 9, 'blue', 'j++'), 3: (9, 13, 'amber', 'j < num-1 ?'), 4: (13, 15, 'teal', 'i = 0')},
             ('wave3/s19_1.png', 154, 1, 0, None), (14, 15),
             {168: ('num', 'green', 1), 184: ('i', 'slate', 1), 188: ('j', 'blue', 1)}, bytes_map(('wave3/s19_3.png', 160, 191, 44, 1, 0)))
Z['j'].ctrl_reg = ('wave3/s19_2.png', 46, 1, 0)

Z['rt'] = Zig('ret', 'instruction 0x13c → 0x154 → 0x68  ·  복귀와 main 종료 파형', '⑤ 바깥 루프 · 복귀',
              'ra·s0를 메모리에서 되찾아 main(0x68)으로 돌아오고, 정렬이 끝난 배열 옆에 lui = 0x12345678을 저장한다', 439, 11, 620, 167.75,
              {1: (0, 1, 'slate', 'j<4 ?'), 2: (1, 3, 'teal', 'return 0'), 3: (3, 7, 'red', 'ra·s0·sp 복원 → ret'), 4: (7, 11, 'amber', 'main : lui 저장 · while(1)')},
              ('wave3/rt_ctrl.png', 154, 1, 0, None), (1, 2, 8, 10, 15),
              {200: ('s0', 'red', 2), 204: ('ra', 'red', 1), **{212 + 4 * k: DW[212 + 4 * k] for k in range(5)}, 236: ('lui', 'amber', 4)},
              bytes_map(*own('rt', 200, 201, 204, 205), ('wave3/rt_main.png', 208, 239, 43, 1, -3)))
Z['rt'].ctrl_reg = ('wave3/rt_reg.png', 45, 1, 0)

# ---------------------------------------------------------------- 교체 (1-based : 첫 장 자리에 넣고 나머지 삭제)
OLD = dict(A=(26, 28), bs=(31, 34), i0=(36, 38), sw=(42, 45), sr=(47, 49), j=(51, 53), rt=(55, 57))
txt = lambda s: ' '.join(q.text_frame.text for q in s.shapes if q.has_text_frame)
slides, old = list(prs.slides), list(sldIdLst)
N = len(old)
for a, b in OLD.values():
    assert all('파형' in txt(slides[k - 1]) for k in range(a, b + 1)), (a, b)
for k in OLD:
    Z[k].build()
new = list(sldIdLst)[N:]
P14 = 'http://schemas.microsoft.com/office/powerpoint/2010/main'
secs = list(prs.part._element.iter(f'{{{P14}}}sldId'))
for (a, b), n in zip(OLD.values(), new):
    sldIdLst.remove(n)
    for q, o in enumerate(old[a - 1:b]):
        for e in secs:
            if e.get('id') == o.get('id'):
                if q == 0:
                    e.set('id', n.get('id'))
                else:
                    e.getparent().remove(e)
        if q == 0:
            sldIdLst.replace(o, n)
        else:
            sldIdLst.remove(o)
        prs.part.drop_rel(o.get(qn('r:id')))
prs.part.rename_slide_parts([e.get(qn('r:id')) for e in sldIdLst])
prs.save(OUT)
print('saved', OUT, len(sldIdLst))
