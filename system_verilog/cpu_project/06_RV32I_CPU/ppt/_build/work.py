# v15 의 구간(①②③…)과 표시를 그대로 쓰고, 메모리에 저장하는 구간에서만 MEM 으로 내려갔다 올라오게 한 파형 장
# python3 work.py user15.pptx media out.pptx         파형 장만
# python3 work.py user15.pptx media out.pptx full    v15 전체에서 func.c 파형 장을 교체 (v18)
# v17(세로 이름표)·v18(가로 이름표) 은 이 결과에 fix_bubble.py (캡처 속 BUBLLE 오타 수정) 를 한 번 더 돌린 것
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
_s = open(HERE + 'v16.py', encoding='utf8').read()
exec(_s[:_s.index('# ---------------------------------------------------------------- 실행 로그')])          # box 등 공통 함수
from pptx.oxml.ns import qn
_b = R('build.py')
exec(_b[_b.index('MC = ('):_b.index('BANDS = {')])                                                  # add_morph
V15 = list(prs.slides)
IN = 914400
XR = 12.42
IMGR = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image'
isline = lambda el: el.tag.endswith('cxnSp')
CNT = 1000

# pre : 이름 앞글자, ctrl/reg : v15 장 번호, regmap : {구간: REG 장 클릭 번호}, trip : {구간: (MEM 장, [클릭 번호], 같이 보여 줄 이전 값)}
SETS = [
    dict(pre='!!', ctrl=26, reg=27, n=4, t0=-0.3, trip={3: (28, [1], []), 4: (28, [2], [])},
         concl='sp를 48 B 내려 frame을 열고, data[0~5]를 0으로 지운 뒤 5·3·1·2·4를 메모리에 저장한다'),
    dict(pre='!!bs_', ctrl=31, reg=32, n=7, regmap={1: 1, 2: 2, 3: 3, 6: 4}, trip={3: (33, [1], []), 4: (33, [2], []), 5: (33, [3], []), 7: (33, [4], [])},
         concl='ra·s0와 인자 212·5를 bubble frame에 저장하고, j = 0, i = 0을 저장한 뒤 안쪽 루프로 들어간다'),
    dict(pre='!!c_', ctrl=36, reg=37, n=4, trip={4: (38, [4], ['m1a', 'm1b', 'm1c', 'm2', 'm3'])},
         concl='arr[0] = 5와 arr[1] = 3을 비교해 5 ≥ 3이라 swap을 건너뛰고, i = 1만 저장한다'),
    dict(pre='!!d_', ctrl=42, reg=43, n=6, trip={3: (44, [1, 2], []), 4: (44, [3], []), 5: (45, [2], ['m4']), 6: (45, [3], [])},
         concl='값이 아니라 주소 220·224를 넘겼기 때문에, swap이 main의 data[2]·data[3]을 직접 1 ↔ 2로 바꾼다'),
    dict(pre='!!sr_', ctrl=47, reg=48, n=3, trip={3: (49, [2], [])},
         concl='swap frame에서 ra·s0를 되찾고 sp를 올려 0x100으로 복귀한 뒤, i = 3을 저장한다'),
    dict(pre='!!e_', ctrl=51, reg=52, n=4, trip={2: (53, [2], ['m1b']), 4: (53, [3], ['m1c'])},
         concl='i = 4에서 안쪽 루프가 끝나 j = 1을 저장하고, 1 < 4가 참이라 i = 0부터 다시 돈다'),
    dict(pre='!!g_', ctrl=55, reg=56, n=4, trip={4: (57, [2], [])}, last=(57, 1),
         concl='ra·s0를 되찾아 main(0x68)으로 돌아오고, 정렬이 끝난 배열 옆에 lui = 0x12345678을 저장한다'),
]
# 화살표를 뺀 설명 칸의 새 자리 : 이름 -> (오른쪽 끝 x, y)   없으면 값 칸 바로 왼쪽
MOVE = {'!!d_m5n': (XR, 18.0), '!!d_m6n': (XR, 19.2), '!!sr_m3n': (XR, 12.79), '!!e_m3n': (XR, 12.77), '!!c_m4n': (XR, 12.81), '!!c3_4c': (11.95, None)}


# ---------------------------------------------------------------- 애니메이션
def timing(sl, auto, clicks):
    ids = iter(range(3, 10 ** 6))

    def eff(sp, delay, how, node, out):
        i0, i1, i2 = next(ids), next(ids), next(ids)
        tg = f'<p:tgtEl><p:spTgt spid="{sp.shape_id}"/></p:tgtEl>'
        pid, sub, flt = {'fade': (10, 0, 'fade'), 'down': (22, 1, 'wipe(up)'), 'up': (22, 4, 'wipe(down)')}[how]
        d = 150 if out else 500 if how != 'fade' else 300
        sv = (f'<p:set><p:cBhvr><p:cTn id="{i1}" dur="1" fill="hold"><p:stCondLst><p:cond delay="{d - 1 if out else 0}"/></p:stCondLst></p:cTn>{tg}<p:attrNameLst>'
              f'<p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="{"hidden" if out else "visible"}"/></p:to></p:set>')
        an = f'<p:animEffect transition="{"out" if out else "in"}" filter="{flt}"><p:cBhvr><p:cTn id="{i2}" dur="{d}"/>{tg}</p:cBhvr></p:animEffect>'
        return (f'<p:par><p:cTn id="{i0}" presetID="{pid}" presetClass="{"exit" if out else "entr"}" presetSubtype="{sub}" fill="hold" nodeType="{node}"><p:stCondLst>'
                f'<p:cond delay="{delay}"/></p:stCondLst><p:childTnLst>{an + sv if out else sv + an}</p:childTnLst></p:cTn></p:par>')
    seq = []
    for first, outs, ins in ([(True, [], auto)] if auto else []) + [(False, o, n) for o, n in clicks]:
        a, b = next(ids), next(ids)
        L = [(s, 0, 'fade', True) for s in outs] + [(s, d, h, False) for s, h, d in ins]
        body = ''.join(eff(s, d, h, ('afterEffect' if first else 'clickEffect') if q == 0 else 'withEffect', o) for q, (s, d, h, o) in enumerate(L))
        cond = '<p:cond delay="indefinite"/>' + ('<p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>' if first else '')
        seq.append(f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst>{cond}</p:stCondLst><p:childTnLst><p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/>'
                   f'</p:stCondLst><p:childTnLst>{body}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    if not seq:
        return
    sl._element.append(etree.fromstring(
        f'<p:timing {P_NS}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" '
        f'dur="indefinite" nodeType="mainSeq"><p:childTnLst>{"".join(seq)}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl>'
        f'</p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par>'
        f'</p:tnLst></p:timing>'))


# ---------------------------------------------------------------- 장 만들기
def clicks_of(s):
    m = next(c for c in s._element.iter(qn('p:cTn')) if c.get('nodeType') == 'mainSeq')
    d = {x.shape_id: x.name for x in s.shapes}
    return [[d[int(next(c.iter(qn('p:spTgt'))).get('spid'))] for c in cl.iter(qn('p:cTn')) if c.get('presetClass') == 'entr']
            for cl in m.find(qn('p:childTnLst'))]


def extra(pre, k):
    """v15 에서 화살표로만 가리키던 값을 네모칸으로 : (이름, x0, x1, y, 값, 색)"""
    if pre == '!!':
        x = lambda q: 0.35 + (577.4 + 84.6 * q) * 12.1 / 2526
        my = lambda q: 7.88 + 0.576 * q
        if k == 3:
            return [(f'!!v3_{q}', x(6 + q), x(8 + q), my(q), '0', '93C5FD') for q in range(6)]
        return [(f'!!v4_{q}', x(13 + 2 * q), min(x(15 + 2 * q), XR), my(q), v, 'FCD34D') for q, v in enumerate('53124')] + [('!!v4_l', x(22), XR, my(6), '0', 'FCD34D')]
    if pre == '!!c_':
        return [('!!c_m4', 0.35 + (547 + 90.19 * 21) * 12.1 / 2526, XR, 13.23, '1', '6EE7B7')]
    return []


def put(sl, q, dy, before, src):
    """v15 도형 1개 복제"""
    global CNT
    el = copy.deepcopy(q._element)
    for b in el.iter(qn('a:blip')):
        b.set(qn('r:embed'), sl.part.relate_to(src.part.related_part(b.get(qn('r:embed'))), IMGR))
    for h in list(el.iter(qn('a:hlinkClick'))):
        h.getparent().remove(h)
    sl.shapes._spTree.append(el) if before is None else before.addprevious(el)
    CNT += 1
    el.xpath('.//p:cNvPr')[0].set('id', str(CNT))
    sp = sl.shapes._shape_factory(el)
    if dy:
        sp.top = int(sp.top + dy * IN)
    return sp


# 함수별 48 B stack frame : (이름, 시작, 끝, 색)
STK = [('SWAP', 112, 160, 'DB2777'), ('BUBBLE', 160, 208, '7C3AED'), ('MAIN', 208, 256, '2563EB')]


TAGX, TAGW, CELLX = 0.05, 0.92, 0.97          # 가로 이름표 자리와, 그만큼 좁힌 메모리 이름 칸의 왼쪽 끝


def rails(sl, S, d, o, mask):
    """메모리 행 왼쪽에 어느 함수의 stack 인지 가로 글자로 표시 (파형과 같이 움직인다)"""
    global CNT
    rows = {}
    for n, q in d.items():
        m = _r.match(_r.escape(S['pre']) + r'(w|mem)(\d+)$', n)
        if m:
            rows[int(m.group(2)) if m.group(1) == 'w' else 212 + 4 * int(m.group(2))] = (q.top / IN, (q.top + q.height) / IN)
    for nm, a, b, c in STK:
        ys = [v for k, v in rows.items() if a <= k < b]
        if not ys:
            continue
        y0, y1 = min(v[0] for v in ys) + o, max(v[1] for v in ys) + o
        band = box(sl, TAGX, y0, TAGW, y1 - y0, [[('', dict(size=8))]], fill=c, margin=0)
        band.line.color.rgb = RGBColor(0x0B, 0x10, 0x1A)
        band.line.width = Pt(1.5)
        h = 0.78                                                        # 글자는 화면에 보이는 구역의 가운데
        v0, v1 = max(y0, 1.58), min(y1, 7.5)
        y = (v0 + v1 - h) / 2 if v1 - v0 >= h else (y1 - h - 0.05 if y1 < 4 else y0 + 0.05)
        lab = box(sl, TAGX, y, TAGW, h, [[(nm, dict(size=14, bold=True, color='FFFFFF'))], [('STACK', dict(size=14, bold=True, color='FFFFFF'))],
                                         [(f'M[{a}~{b - 1}]', dict(size=9, color='FFFFFF', font=MONO))]], align='c', margin=0)
        for sp, k in ((band, 'stack_'), (lab, 'stacklab_')):
            CNT += 1
            sp._element.xpath('.//p:cNvPr')[0].set('id', str(CNT))
            sp.name = f"{S['pre']}{k}{nm}"
            mask.addprevious(sp._element)


def narrow(sl):
    """메모리 이름 칸을 좁혀 이름표 자리를 만들고, 이름표를 가로 구분선 위로 올린다"""
    mask = next(q._element for q in sl.shapes if q.name.endswith('mask'))
    for q in list(sl.shapes):
        if _r.search(r'(_w|!!mem)\d+$', q.name) and abs(q.width / IN - 1.28) < 0.03:
            right = q.left + q.width
            q.left = int(CELLX * IN)
            q.width = right - q.left
        if 'stack' in q.name and q.name.split('_')[-2].endswith(('stack', 'stacklab')):
            mask.addprevious(q._element)


def settext(sp, t, size=None):
    rr = sp.text_frame.paragraphs[0].runs
    rr[0].text = t
    for q in rr[1:]:
        q.text = ''
    if size:
        rr[0].font.size = Pt(size)


SNAME = lambda pre, n: 'MAIN' if pre in ('!!', '!!g_') or 'main' in n else 'SWAP' if pre == '!!d_' else 'BUBBLE'
VN = {26: 'Control', 28: 'Main stack', 33: 'Bubble stack', 38: 'Bubble stack', 44: 'Swap stack', 45: 'Main stack', 49: 'Bubble stack', 53: 'Bubble stack', 57: 'Main stack'}
MADE = []
G = lambda i: V15[i - 1]
for S in SETS:
    pre, C, RG = S['pre'], S['ctrl'], S['reg']
    memv = {t[0] for t in S['trip'].values()}
    sd = {i: {x.name: x for x in G(i).shapes} for i in {C, RG} | memv}
    pic0 = next(x.name for x in G(C).shapes if x.shape_type == 13)
    off = {i: (d[pic0].top - sd[C][pic0].top) / IN for i, d in sd.items()}
    t0 = S.get('t0', 0)
    cc, rc, mc = clicks_of(G(C)), clicks_of(G(RG)), {i: clicks_of(G(i)) for i in memv}
    anim = {n for g in cc + rc + [q for v in mc.values() for q in v] for n in g}
    a0 = next(iter(memv))
    moving = {n for n in sd[C] if n in sd[a0] and abs((sd[a0][n].top - sd[C][n].top) / IN - off[a0]) < 0.01}
    gp = sd[C][pre + 'abi3'].top / IN

    class Item:                                                     # v15 표시 1개. y 는 전체 파형 기준
        def __init__(self, i, name):
            self.i, self.name, self.x, self.y = i, name, None, None
            q = sd[i][name]
            named = name.endswith('n') and name != '!!c_m1n'
            self.note = (i == RG and named and pre != '!!') or name in ('!!c2_1', '!!c2_2a', '!!c2_3') or (i in memv and (named or name in ('!!c3_3b', '!!c3_4b', '!!c3_4c')))
            if i == RG and self.note and pre != '!!':                                # REG 설명 : 항상 X 인 x3~x7 행 위
                self.y = gp
            elif name in MOVE:
                self.x, self.y = MOVE[name][0] - q.width / IN, MOVE[name][1]
            elif i in memv and self.note:                            # MEM 설명 : 값 칸 바로 왼쪽
                b = {'!!g_ln': '!!g_lb'}.get(name, name[:-1])
                if b in sd[i] and sd[i][b].left > q.left:
                    self.x = (sd[i][b].left - q.width) / IN - 0.1
                    if b == '!!g_lb':
                        self.y = (sd[i][b].top + (sd[i][b].height - q.height) / 2) / IN - off[i]

        def draw(self, sl, o, mask):
            sp = put(sl, sd[self.i][self.name], o - off[self.i], mask, G(self.i))
            if self.x is not None:
                sp.left = int(self.x * IN)
            if self.y is not None:
                sp.top = int((self.y + o) * IN)
            return sp

    class Cell:
        note = False

        def __init__(self, a):
            self.a, self.name = a, a[0]

        def draw(self, sl, o, mask):
            global CNT
            _, x0, x1, y, v, c = self.a
            sp = box(sl, x0, y + o - 0.012, x1 - x0, 0.158, v, fill='0B1220', line=c, lw=2.5, size=10, bold=True, color='FFFFFF', font=MONO, align='c', margin=0)
            CNT += 1
            sp._element.xpath('.//p:cNvPr')[0].set('id', str(CNT))
            sp.name = self.name
            mask.addprevious(sp._element)
            return sp

    pick = lambda i, names: [Item(i, n) for n in names if not isline(sd[i][n]._element)]          # 화살표 제외
    plan, keep, cur, fresh = [], [], [], False
    t = dict(v=C, have=[], auto=[], clicks=[])
    plan.append(t)
    for k in range(1, S['n'] + 1):
        r = S['regmap'].get(k) if 'regmap' in S else (k if k <= len(rc) else None)
        new = [(q, 0) for q in pick(C, cc[k - 1])] + [(q, 350) for q in (pick(RG, rc[r - 1]) if r else [])]
        if fresh:                                                                  # 올라오면서 다음 구간이 바로 이어진다
            t['have'], t['auto'] = list(keep), new
        else:
            t['clicks'].append((list(cur), new))
        cur = [q for q, _ in new if q.note]
        keep += [q for q, _ in new if not q.note]
        fresh = False
        if k in S['trip']:
            i, cl, old = S['trip'][k]
            its = pick(i, [n for c in cl for n in mc[i][c - 1]]) + [Cell(c) for c in extra(pre, k)]
            keep += pick(i, [pre + n for n in old])
            m = dict(v=i, have=list(keep), auto=[(q, 250 if q.note else 0) for q in its], clicks=[])
            plan.append(m)
            keep = keep + [q for q in its if not q.note]
            cur = []
            if k < S['n']:
                t = dict(v=C, have=[], auto=[], clicks=[])
                plan.append(t)
                fresh = True
            elif 'last' in S:
                m['clicks'].append(([], [(q, 0) for q in pick(S['last'][0], mc[S['last'][0]][S['last'][1] - 1])]))

    for z, pg in enumerate(plan):
        i = pg['v']
        s, o = G(i), off[i] if i != C else t0
        sl = prs.slides.add_slide(s.slide_layout)
        for q in list(sl.shapes):
            q._element.getparent().remove(q._element)
        mask = None
        for q in s.shapes:
            if q.name in anim:
                continue
            sp = put(sl, q, (o - off[i]) if q.name in moving else 0, None, s)
            if q.name.endswith('mask'):
                mask = sp._element
            if sp.has_text_frame and sp.text_frame.text.startswith('결론'):
                rr = sp.text_frame.paragraphs[0].runs
                rr[-1].text = S['concl']
                for r in rr[1:-1]:
                    r.text = ''
            if q.name.endswith('vp') and i == C and t0:
                sp.top = int(sp.top + 0.15 * IN)
            if _r.search(r'_?mm', q.name) and sp.has_text_frame and sp.text_frame.text == 'MEM':
                nm = SNAME(pre, q.name)
                settext(sp, nm, 8 if nm == 'BUBBLE' else None)
            if q.name.endswith('vname') and i in VN and i != C:
                settext(sp, VN[i])
        rails(sl, S, sd[C], o, mask)
        made = {}
        allit = pg['have'] + [q for q, _ in pg['auto']] + [q for _, n in pg['clicks'] for q, _ in n]
        for q in sorted(allit, key=lambda q: 'band' not in q.name):                # 구간 띠가 맨 아래
            if q.name in made:
                continue
            if i != C and 'band' in q.name and q.name in sd[i]:
                made[q.name] = put(sl, sd[i][q.name], 0, mask, s)                   # MEM 장은 v15 의 얇은 구간선
            else:
                made[q.name] = q.draw(sl, o, mask)
        if z:
            add_morph(sl)
        timing(sl, [(made[q.name], 'fade', d) for q, d in pg['auto']],
               [([made[q.name] for q in outs], [(made[q.name], 'fade', d) for q, d in n]) for outs, n in pg['clicks']])
    MADE.append(len(plan))
    print(pre, len(plan), '장 · 클릭', sum(len(p['clicks']) for p in plan) + len(plan) - 1, [p['v'] for p in plan])

for sl in list(prs.slides)[len(V15):]:
    narrow(sl)
L = prs.slides._sldIdLst
old, new = list(L)[:len(V15)], list(L)[len(V15):]
if sys.argv[4:] == ['full']:
    secs = {e.get('id'): e for e in prs.part._element.iter('{http://schemas.microsoft.com/office/powerpoint/2010/main}sldId')}
    for (a, b), cnt in zip([(26, 28), (31, 34), (36, 38), (42, 45), (47, 49), (51, 53), (55, 57)], MADE):
        grp, new = new[:cnt], new[cnt:]
        o0, e0 = old[a - 1], secs[old[a - 1].get('id')]
        for g in grp:
            L.remove(g)
            o0.addprevious(g)
            e = copy.deepcopy(e0)
            e.set('id', g.get('id'))
            e0.addprevious(e)
        for o in old[a - 1:b]:
            e = secs[o.get('id')]
            e.getparent().remove(e)
            prs.part.drop_rel(o.get(qn('r:id')))
            L.remove(o)
    prs.part.rename_slide_parts([e.get(qn('r:id')) for e in L])
else:
    for o in old:
        prs.part.drop_rel(o.get(qn('r:id')))
        L.remove(o)
    for ext in list(prs.part._element.iter(qn('p:ext'))):
        if 'sectionLst' in etree.tostring(ext).decode():
            ext.getparent().remove(ext)
prs.save(OUT)
print('저장', OUT, len(prs.slides), '장')
