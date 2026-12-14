import copy, sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

SRC, MEDIA, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
prs = Presentation(SRC)
# drop every existing slide: draft file holds only the two new slides
sldIdLst = prs.slides._sldIdLst
for sid in list(sldIdLst):
    prs.part.drop_rel(sid.get(qn('r:id')))
    sldIdLst.remove(sid)
BLANK = [l for l in prs.slide_layouts if l.name == '빈 화면'][0]

KR, MONO = '맑은 고딕', 'Consolas'
INK, MUTED = '1F2937', '6B7280'
# phase colors: (strong, tint-on-white, tint-text)
PH = {
    1: dict(c='64748B', tint='E2E8F0', name='SP 초기화', rng='0x00'),
    2: dict(c='DC2626', tint='FEE2E2', name='Frame 생성', rng='0x04 – 0x10'),
    3: dict(c='2563EB', tint='DBEAFE', name='지역변수 0 초기화', rng='0x14 – 0x28'),
    4: dict(c='D97706', tint='FEF3C7', name='값 저장', rng='0x2c – 0x54'),
}
CIRC = {1: '①', 2: '②', 3: '③', 4: '④'}


def rgb(h):
    return RGBColor.from_string(h)


def set_alpha(fill_el_parent, alpha):
    """alpha: 0-100 opacity percent on the first srgbClr under spPr solidFill."""
    clr = fill_el_parent.find('.//' + qn('a:solidFill')).find(qn('a:srgbClr'))
    a = etree.SubElement(clr, qn('a:alpha'))
    a.set('val', str(int(alpha * 1000)))


def box(sl, x, y, w, h, text='', *, fill=None, line=None, lw=0.75, size=12, bold=False,
        color=INK, font=KR, align='l', anchor='m', shape=MSO_SHAPE.RECTANGLE, alpha=None,
        margin=0.04, dash=None, radius=None, name=None):
    sp = sl.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sp.adjustments[0] = radius
    if fill:
        sp.fill.solid(); sp.fill.fore_color.rgb = rgb(fill)
        if alpha is not None:
            set_alpha(sp._element.spPr, alpha)
    else:
        sp.fill.background()
    if line:
        sp.line.color.rgb = rgb(line); sp.line.width = Pt(lw)
        if dash:
            ln = sp._element.spPr.find(qn('a:ln'))
            d = etree.SubElement(ln, qn('a:prstDash')); d.set('val', dash)
    else:
        sp.line.fill.background()
    sp.shadow.inherit = False
    tf = sp.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    for side in ('left', 'right', 'top', 'bottom'):
        setattr(tf, 'margin_' + side, Inches(margin))
    tf.vertical_anchor = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE, 'b': MSO_ANCHOR.BOTTOM}[anchor]
    runs_lines = text if isinstance(text, list) else [text]
    for i, ln_ in enumerate(runs_lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[align]
        segs = ln_ if isinstance(ln_, list) else [(ln_, {})]
        for seg, o in segs:
            r = p.add_run(); r.text = seg
            f = r.font
            f.size = Pt(o.get('size', size)); f.bold = o.get('bold', bold)
            f.color.rgb = rgb(o.get('color', color))
            fn = o.get('font', font)
            f.name = fn
            rPr = r._r.get_or_add_rPr()
            ea = rPr.find(qn('a:ea'))
            if ea is None:
                ea = etree.SubElement(rPr, qn('a:ea'))
            ea.set('typeface', KR if fn == MONO else fn)
    if name:
        sp.name = name
    return sp


def text(sl, x, y, w, h, t, **kw):
    kw.setdefault('margin', 0)
    return box(sl, x, y, w, h, t, **kw)


def arrow(sl, x1, y1, x2, y2, color, w=1.5, dash=None, head=True):
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color); c.line.width = Pt(w)
    ln = c.line._get_or_add_ln()
    if dash:
        d = etree.SubElement(ln, qn('a:prstDash')); d.set('val', dash)
    if head:
        t = etree.SubElement(ln, qn('a:tailEnd')); t.set('type', 'triangle'); t.set('w', 'med'); t.set('len', 'med')
    return c


def badge(sl, x, y, n, d=0.3, size=12):
    return box(sl, x, y, d, d, str(n), fill=PH[n]['c'], shape=MSO_SHAPE.OVAL, size=size,
               bold=True, color='FFFFFF', align='c', margin=0)


def header(sl, title, concl):
    text(sl, 0.4, 0.22, 12.5, 0.48, [[(title, dict(size=24, bold=True))]], anchor='t')
    text(sl, 0.4, 0.74, 12.5, 0.38,
         [[('결론  ', dict(size=15, bold=True, color='DC2626')), (concl, dict(size=15))]], anchor='t')


# ---------------- animation ----------------
class Anim:
    def __init__(self):
        self.clicks = []

    def click(self, ins=(), outs=()):
        self.clicks.append(([s.shape_id for s in ins], [s.shape_id for s in outs]))


def build_timing(sl, anim):
    ids = iter(range(3, 100000))
    P = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'

    def eff(spid, kind, node):
        i0, i1, i2 = next(ids), next(ids), next(ids)
        tgt = f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
        vis = 'visible' if kind == 'in' else 'hidden'
        sdelay = 0 if kind == 'in' else 299
        setv = (f'<p:set><p:cBhvr><p:cTn id="{i1}" dur="1" fill="hold"><p:stCondLst><p:cond delay="{sdelay}"/>'
                f'</p:stCondLst></p:cTn>{tgt}<p:attrNameLst><p:attrName>style.visibility</p:attrName>'
                f'</p:attrNameLst></p:cBhvr><p:to><p:strVal val="{vis}"/></p:to></p:set>')
        fade = (f'<p:animEffect transition="{kind}" filter="fade"><p:cBhvr><p:cTn id="{i2}" dur="300"/>'
                f'{tgt}</p:cBhvr></p:animEffect>')
        body = setv + fade if kind == 'in' else fade + setv
        cls = 'entr' if kind == 'in' else 'exit'
        return (f'<p:par><p:cTn id="{i0}" presetID="10" presetClass="{cls}" presetSubtype="0" fill="hold" '
                f'nodeType="{node}"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{body}'
                f'</p:childTnLst></p:cTn></p:par>')

    seq = []
    for ins, outs in anim.clicks:
        a, b = next(ids), next(ids)
        effs = []
        for k, (spid, kind) in enumerate([(s, 'out') for s in outs] + [(s, 'in') for s in ins]):
            effs.append(eff(spid, kind, 'clickEffect' if k == 0 else 'withEffect'))
        seq.append(f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>'
                   f'<p:childTnLst><p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/>'
                   f'</p:stCondLst><p:childTnLst>{"".join(effs)}</p:childTnLst></p:cTn></p:par>'
                   f'</p:childTnLst></p:cTn></p:par>')
    xml = (f'<p:timing {P}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
           f'<p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq">'
           f'<p:childTnLst>{"".join(seq)}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0">'
           f'<p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0">'
           f'<p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par>'
           f'</p:tnLst></p:timing>')
    el = etree.fromstring(xml)
    sld = sl._element
    ext = sld.find(qn('p:extLst'))
    if ext is not None:
        ext.addprevious(el)
    else:
        sld.append(el)


# ---------------- shared: register strip + stack map ----------------
SLOTS = [252, 248, 244, 240, 236, 232, 228, 224, 220, 216, 212, 208]


def stack_map(sl, x, y, slot_h, slot_w, steps, addr_w=0.72, title=True):
    """steps: dict phase -> list of shapes to append into"""
    if title:
        text(sl, x, y - 0.42, 3.5, 0.32, [[('Stack', dict(size=14, bold=True)),
                                          ('  main frame', dict(size=12, color=MUTED))]])
    sx = x + addr_w
    top = {}
    for i, a in enumerate(SLOTS):
        yy = y + i * slot_h
        top[a] = yy
        text(sl, x, yy, addr_w - 0.08, slot_h, f'M[{a}]', size=10, font=MONO, color=MUTED, align='r')
        box(sl, sx, yy, slot_w, slot_h, '', fill='FFFFFF', line='CBD5E1', lw=0.75)
    bot = y + len(SLOTS) * slot_h

    def fill(a, label, ph, n):
        s = box(sl, sx, top[a], slot_w, slot_h, label, fill=PH[ph]['tint'], line=PH[ph]['c'], lw=1,
                size=11, bold=True, color=INK, align='c', font=MONO)
        steps[n].append(s)

    px = sx + slot_w

    def pointer(yy, lab, col, n, out_n=None):
        a = arrow(sl, px + 0.5, yy, px + 0.04, yy, col, w=2)
        t = text(sl, px + 0.54, yy - 0.15, 0.9, 0.3, [[(lab, dict(size=12, bold=True, color=col, font=MONO))]])
        steps[n] += [a, t]
        if out_n:
            outs[out_n] += [a, t]

    outs = {k: [] for k in range(1, 6)}
    # ① sp = 256 at top edge
    pointer(y, 'sp', PH[1]['c'], 1, out_n=2)
    # ② frame: sp -> 208 (bottom edge), s0 -> 256 (top edge)
    pointer(bot, 'sp', PH[2]['c'], 2)
    pointer(y, 's0', PH[2]['c'], 2)
    br = box(sl, sx - 0.02, y - 0.02, slot_w + 0.04, bot - y + 0.04, '', line=PH[2]['c'], lw=2.25,
             dash='dash')
    steps[2].append(br)
    steps[2].append(text(sl, sx, bot + 0.06, slot_w + 1.2, 0.26,
                         [[('main frame = 48 B', dict(size=11, bold=True, color=PH[2]['c']))]]))
    fill(252, 'ra = X', 2, 2)
    fill(248, 's0 = X', 2, 2)
    for k in range(6):
        fill(212 + 4 * k, f'data[{k}] = 0', 3, 3)
    for k, v in enumerate([5, 3, 1, 2, 4]):
        fill(212 + 4 * k, f'data[{k}] = {v}', 4, 4)
    fill(236, 'lui = 0', 4, 4)
    return outs


REGS = [('x1', 'ra'), ('x2', 'sp'), ('x8', 's0'), ('x15', 'a5')]
REGVAL = {  # phase -> [(reg index, value)]
    1: [(1, '256')], 2: [(1, '208'), (2, '256')], 4: [(3, '5→3→1→2→4')]}


exec(open(__file__.replace('build.py', 'engine.py'), encoding='utf8').read())
S11()

# =============================== SLIDE 12 : scroll views (Morph) ===============================
MC = ('<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
      'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
      'xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main"><mc:Choice Requires="p159">'
      '<p:transition spd="slow" xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" p14:dur="900">'
      '<p159:morph option="byObject"/></p:transition></mc:Choice><mc:Fallback xmlns="">'
      '<p:transition spd="med"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>')


def add_morph(sl):
    el = etree.fromstring(MC)
    sld = sl._element
    sld.find(qn('p:clrMapOvr')).addnext(el)


BANDS = {1: (450, 662), 2: (662, 999), 3: (999, 1508), 4: (1508, 2438)}
SHORT = {1: 'SP 설정', 2: 'Frame 생성', 3: '0 초기화', 4: '값 저장'}
CTRL = [(219, 'PC'), (279, 'IMM'), (429, 'TYPE'), (459, 'ALU op'), (489, 'MEM op'), (519, 'ADDR'),
        (549, 'WDATA'), (574, 'RDATA'), (639, 'rd'), (669, 'rs1'), (699, 'rs2'), (729, 'WD')]
ABI = ['zero', 'ra', 'sp', 'gp', 'tp', 't0', 't1', 't2', 's0', 's1', 'a0', 'a1', 'a2', 'a3', 'a4', 'a5', 'a6']
KEY = {2: 'FBBF24', 8: 'FBBF24', 15: 'FBBF24'}
IMG = [('image15.png', 2517, 742, 0), ('image16.png', 2522, 542, 742), ('image17.png', 2526, 900, 1284)]
G15, G16, G17 = 0, 742, 1284           # global px offset of each image
TOTAL = 2184
VX0, VW = 0.35, 12.1
f = VW / 2526
VTOP, VBOT = 1.58, 7.5
VIEW_PX = (VBOT - VTOP) / f
VIEWS = [  # (name, offset px, conclusion)
    ('Control', 0, '제어 신호만으로도 4단계가 보인다 : SP 설정 → frame 생성 → 0 초기화 → 값 저장'),
    ('Register', 560, 'sp 256→208로 frame을 열고, s0 = 256을 기준점으로 a5에 5·3·1·2·4를 차례로 싣는다'),
    ('Memory', TOTAL - VIEW_PX, 's0 아래로 M[212]→M[236]이 계단식으로 0 초기화된 뒤 5·3·1·2·4, lui = 0이 저장된다'),
]
X = lambda px: VX0 + px * f


def nm(s, key):
    s.name = '!!' + key
    return s


# overlay specs: (key, view_intro, click, builder(sl, Y) -> shape)
SPECS = []


def spec(key, view=None, click=None):
    def deco(fn):
        SPECS.append((key, view, click, fn))
        return fn
    return deco


def co(sl, x, y, w, h, lines, col, size=13):
    return box(sl, x, y, w, h, lines, fill='0B1220', alpha=90, line=col, lw=1.75, size=size, bold=True,
               color='FFFFFF', align='c', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25, margin=0.03, font=MONO)


def outline(sl, x, y, w, h, col, lw=2, dash=None):
    return box(sl, x, y, w, h, '', line=col, lw=lw, dash=dash)


# ---- static labels (every view)
for py, lab in CTRL:
    spec(f'ct{py}')(lambda sl, Y, py=py, lab=lab: box(
        sl, X(30), Y(G15 + py - 14), 268 * f, 28 * f, [[(lab, dict(size=10, bold=True, color='F9FAFB'))]],
        fill='111827', align='r', margin=0.03))
for n, ab in enumerate(ABI):
    spec(f'abi{n}')(lambda sl, Y, n=n, ab=ab: box(
        sl, X(30), Y(G16 + 49 + 30 * n - 14), 268 * f, 28 * f,
        [[(f'x{n}  ', dict(size=10, color='9CA3AF', font=MONO)),
          (ab, dict(size=10, bold=True, color=KEY.get(n, 'E5E7EB'), font=MONO))]],
        fill='3F3F46' if n in KEY else '111827', align='r', margin=0.03))
for k, lab in enumerate([f'data[{i}]' for i in range(6)] + ['lui']):
    spec(f'mem{k}')(lambda sl, Y, k=k, lab=lab: box(
        sl, X(30), Y(G17 + 31 + 120 * k), 268 * f, 118 * f,
        [[(lab, dict(size=13, bold=True, color='FFFFFF'))], [(f'M[{212 + 4 * k}]', dict(size=10, color='E5E7EB',
                                                                                          font=MONO))]],
        fill=PH[4]['c'] if lab == 'lui' else '1E3A8A', align='c', margin=0.01))
    if k:
        spec(f'memln{k}')(lambda sl, Y, k=k: arrow(sl, X(30), Y(G17 + 31 + 120 * k), X(2526),
                                                   Y(G17 + 31 + 120 * k), '94A3B8', w=0.75, head=False))
for n in (2, 8, 15):
    spec(f'keyrow{n}')(lambda sl, Y, n=n: outline(sl, X(450), Y(G16 + 49 + 30 * n - 14), (2522 - 450) * f,
                                                  28 * f, 'FBBF24', lw=1, dash='sysDash'))

# ---- view 1 : Control  (click = phase)
for ph, (a, b) in BANDS.items():
    spec(f'band{ph}', 0, ph)(lambda sl, Y, ph=ph, a=a, b=b: box(
        sl, X(a), Y(30), (b - a) * f, Y(TOTAL) - Y(30), '', fill=PH[ph]['c'], alpha=7, line=PH[ph]['c'], lw=2))
    spec(f'addr{ph}', 0, ph)(lambda sl, Y, ph=ph, a=a, b=b: outline(
        sl, X(a) + 0.03, Y(505), (b - a) * f - 0.06, 58 * f, PH[ph]['c'] if ph > 1 else '94A3B8', lw=2.25))
CO1 = {1: ('SP = 256', 1.0, 12), 2: ('ra·s0 백업', 1.5, 12),
       3: ('sw zero ×6 → M[212~232]', 2.35, 11), 4: ('li a5 ↔ sw a5 ×5  →  WDATA 5·3·1·2·4', 4.3, 13)}
for ph, (t, w, sz) in CO1.items():
    a, b = BANDS[ph]
    spec(f'c1_{ph}', 0, ph)(lambda sl, Y, ph=ph, t=t, w=w, sz=sz, a=a, b=b: co(
        sl, X((a + b) / 2) - w / 2, Y(310), w, 0.36, t, PH[ph]['c'], size=sz))

# ---- view 2 : Register
spec('c2_1', 1, 1)(lambda sl, Y: co(sl, X(456), Y(G16 + 128), 0.98, 0.4, '256', PH[1]['c'], size=15))
spec('c2_2a', 1, 2)(lambda sl, Y: co(sl, X(672), Y(G16 + 128), 1.55, 0.4, 'sp → 208', PH[2]['c'], size=15))
spec('c2_2b', 1, 2)(lambda sl, Y: co(sl, X(1012), Y(G16 + 318), 1.6, 0.4, 's0 = 256', PH[2]['c'], size=15))
spec('c2_2c', 1, 2)(lambda sl, Y: arrow(sl, X(1012), Y(G16 + 318) + 0.2, X(1003), Y(G16 + 300), 'F87171', w=2.25))
spec('c2_3', 1, 3)(lambda sl, Y: co(sl, X(1030), Y(G16 + 128), 2.3, 0.62,
                                    ['reg 변화 없음', [('s0 기준 store', dict(size=12))]], PH[3]['c'], size=14))
spec('c2_4a', 1, 4)(lambda sl, Y: outline(sl, X(1592), Y(G16 + 486), (2522 - 1592) * f, 28 * f, 'FBBF24', lw=3))
spec('c2_4b', 1, 4)(lambda sl, Y: co(sl, X(1620), Y(G16 + 318), 3.7, 0.42, 'a5 = 5 → 3 → 1 → 2 → 4',
                                     PH[4]['c'], size=16))
spec('c2_4c', 1, 4)(lambda sl, Y: arrow(sl, X(1620) + 1.85, Y(G16 + 318) + 0.42, X(1620) + 1.85,
                                        Y(G16 + 472), 'FBBF24', w=2.25))

# ---- view 3 : Data Memory
spec('c3_3a', 2, 1)(lambda sl, Y: arrow(sl, X(1087), Y(G17 + 45), X(1509), Y(G17 + 645), '60A5FA', w=3,
                                        dash='sysDash'))
spec('c3_3b', 2, 1)(lambda sl, Y: co(sl, X(1010), Y(G17 + 785), 2.0, 0.42, 'data[0~5] = 0', PH[3]['c'], size=15))
for k, px in enumerate([1677, 1847, 2016, 2185, 2354]):
    spec(f'c3_4a{k}', 2, 2)(lambda sl, Y, k=k, px=px: arrow(sl, X(px - 30), Y(G16 + 512), X(px),
                                                            Y(G17 + 45 + 120 * k), 'FBBF24', w=2.25, dash='sysDot'))
spec('c3_4b', 2, 2)(lambda sl, Y: co(sl, X(1530), Y(G17 + 785), 3.75, 0.42, 'data[0~4] = 5, 3, 1, 2, 4',
                                     PH[4]['c'], size=15))
spec('c3_4c', 2, 2)(lambda sl, Y: co(sl, X(1960), Y(G17 + 660), 1.4, 0.42, 'lui = 0', PH[4]['c'], size=15))
spec('c3_4d', 2, 2)(lambda sl, Y: arrow(sl, X(1960) + 1.4, Y(G17 + 660) + 0.21, X(2440), Y(G17 + 765),
                                        'FBBF24', w=2.25))

for vi, (vname, off, concl) in enumerate(VIEWS):
    sl = prs.slides.add_slide(BLANK)
    Y = lambda gpx, off=off: VTOP + (gpx - off) * f
    for fn, sw, H, g in IMG:
        nm(sl.shapes.add_picture(f'{MEDIA}/{fn}', Inches(VX0), Inches(Y(g)), width=Inches(sw * f)), fn)
    steps = {}
    for key, v, c, fn in SPECS:
        if v is not None and v > vi:
            continue
        if vi == 2 and key in ('c2_1', 'c2_2a', 'c2_3'):
            continue
        s = nm(fn(sl, Y), key)
        if v == vi:
            steps.setdefault(c, []).append(s)
    # header mask (hides scrolled-up waveform) + header
    nm(box(sl, 0, 0, 13.333, VTOP, '', fill='FFFFFF'), 'mask')
    header(sl, f'instruction 0x00 – 0x54  ·  파형 해석', concl)
    # sticky phase strip, aligned with the time axis
    nm(text(sl, VX0, 1.2, 450 * f - 0.08, 0.3, [[('PHASE', dict(size=10, bold=True, color=MUTED))]],
            align='r'), 'phlab')
    for ph, (a, b) in BANDS.items():
        nm(box(sl, X(a) + 0.02, 1.2, (b - a) * f - 0.04, 0.3,
               [[(CIRC[ph] + ' ', dict(size=12, bold=True, color='FFFFFF')),
                 (SHORT[ph], dict(size=11, bold=True, color='FFFFFF'))]],
               fill=PH[ph]['c'], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3, align='c', margin=0.02),
           f'ph{ph}')
    # minimap (right): where are we in the waveform stack
    mx, mw = 12.62, 0.46
    m = (VBOT - VTOP) / TOTAL
    for (fn, sw, H, g), lab in zip(IMG, ['CTRL', 'REG', 'MEM']):
        on = {0: 'CTRL', 1: 'REG', 2: 'MEM'}[vi] == lab
        nm(box(sl, mx, VTOP + g * m, mw, H * m - 0.03, [[(lab, dict(size=9, bold=True,
                                                                     color='FFFFFF' if on else MUTED))]],
               fill='1F2937' if on else 'E5E7EB', align='c', margin=0), 'mm' + lab)
    nm(box(sl, mx - 0.05, VTOP + off * m, mw + 0.1, VIEW_PX * m, '', line='DC2626', lw=2.25), 'vp')
    nm(text(sl, mx - 0.2, 1.22, mw + 0.4, 0.28, [[(vname, dict(size=9, bold=True, color='DC2626'))]],
            align='c'), 'vname')
    if vi:
        add_morph(sl)
    an = Anim()
    for c in sorted(steps):
        an.click(ins=steps[c])
    build_timing(sl, an)


exec(open(__file__.replace('build.py', 'sec2.py'), encoding='utf8').read())
exec(open(__file__.replace('build.py', 'sec3.py'), encoding='utf8').read())
REST()
prs.save(OUT)
print('saved', OUT)
