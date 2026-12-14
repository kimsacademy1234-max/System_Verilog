# 파형 앞 설명 장의 Stack 그림 : 회색 글자 'main → bubble → swap' 대신 파형 장과 같은 색 이름표를 왼쪽에 붙인다 (v19)
# python3 stacktag.py ../draft_slide11_v18.pptx out.pptx
import sys, re, copy
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
IN = 914400
STK = [('SWAP', 112, 160, 'DB2777'), ('BUBBLE', 160, 208, '7C3AED'), ('MAIN', 208, 256, '2563EB')]
GRAY = '94A3B8'
SUB = {57: 'j = 0 회전 후', 62: '정렬 완료'}                      # 이름표로 대신할 수 없는 설명만 남긴다
TX, TW, AX, AW, CX, CW = 9.42, 0.78, 10.2, 0.52, 10.78, 1.33      # 이름표 · 주소 · 칸
prs = Presentation(sys.argv[1])
S = list(prs.slides)


def eff(sl, spid, cls):
    """spid 의 등장/사라짐 효과 par"""
    for c in sl._element.iter(qn('p:cTn')):
        if c.get('presetClass') == cls and any(e.get('spid') == str(spid) for e in c.iter(qn('p:spTgt'))):
            return c.getparent()


def clone(sl, par, spid):
    """같은 클릭에 같은 효과를 새 도형에도"""
    n = copy.deepcopy(par)
    top = max(int(c.get('id')) for c in sl._element.iter(qn('p:cTn')))
    for k, c in enumerate(n.iter(qn('p:cTn')), 1):
        c.set('id', str(top + k))
        if c.get('nodeType'):
            c.set('nodeType', 'withEffect')
    for e in n.iter(qn('p:spTgt')):
        e.set('spid', str(spid))
    par.addnext(n)


def tag(sl, nm, x, y, w, h, color, size=13, rng=None, name='stack_'):
    sp = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, int(x * IN), int(y * IN), int(w * IN), int(h * IN))
    sp.name = name + nm
    st = sp._element.find(qn('p:style'))
    if st is not None:
        sp._element.remove(st)
    sp.fill.solid()
    sp.fill.fore_color.rgb = RGBColor.from_string(color)
    sp.line.color.rgb = RGBColor(255, 255, 255)
    sp.line.width = Pt(1.5)
    tf = sp.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor, tf.word_wrap = MSO_ANCHOR.MIDDLE, False
    for k, (t, z, f) in enumerate([(nm, size, '맑은 고딕')] + ([('STACK', size, '맑은 고딕')] if h > 0.6 else []) + ([(rng, 9, 'Consolas')] if rng else [])):
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = t
        r.font.size, r.font.bold = Pt(z), f != 'Consolas'
        r.font.color.rgb = RGBColor(255, 255, 255)
        rp = r._r.get_or_add_rPr()
        for q, ff in (('a:latin', f), ('a:ea', '맑은 고딕')):
            e = rp.makeelement(qn(q), {'typeface': ff})
            rp.append(e)
    return sp


def relabel(sp, t, size=11, color='1F2937'):
    """마지막 문단을 지우고 첫 문단 하나로"""
    ps = sp.text_frame.paragraphs
    for p in ps[1:]:
        p._p.getparent().remove(p._p)
    r = ps[0].runs
    r[0].text = t
    for q in r[1:]:
        q._r.getparent().remove(q._r)
    r[0].font.size, r[0].font.bold, r[0].font.color.rgb = Pt(size), True, RGBColor.from_string(color)
    rp = r[0]._r.rPr
    rp.find(qn('a:latin')).set('typeface', 'Consolas')


def near(v, x):
    return abs(v / IN - x) < 0.015


for no in (25, 30, 31, 40, 45, 54, 57, 62):
    sl = S[no - 1]
    sh = list(sl.shapes)
    title = next(q for q in sh if q.has_text_frame and q.text_frame.text.startswith('Stack  '))
    r = title.text_frame.paragraphs[0].runs
    r[1].text = '  ' + SUB[no] if no in SUB else ''
    if no not in SUB:
        r[1]._r.getparent().remove(r[1]._r)
    rows, frame, freed, mark = {}, None, None, None
    for q in sh:
        if q.top <= title.top or not q.has_text_frame:
            continue
        t = q.text_frame.text
        m = re.match(r'M\[(\d+)~?\]$', t)
        if m and near(q.left, 9.45):
            rows[int(m.group(1))] = (q.top / IN, (q.top + q.height) / IN)
            q.left, q.width = int(AX * IN), int(AW * IN)
        elif t.startswith('main frame : data') or (t == 'bubble frame' and q.height / IN < 0.25):
            q._element.getparent().remove(q._element)            # 작은 회색 소제목 → 이름표
        elif near(q.left, 10.11) and near(q.width, 2.0):
            q.left, q.width = int(CX * IN), int(CW * IN)
            if t.startswith('main frame'):
                relabel(q, 'data · lui')
            elif t.startswith('bubble frame'):
                relabel(q, {45: 'ra·s0·j·i·arr·num', 62: 'ra=0x68 s0=256'}.get(no) or re.search(r'i = \d', t).group(0), 9.5 if no == 45 else 11)
            elif t.startswith('i = 2 · arr'):
                relabel(q, 'i=2 · arr=212')
            elif t == '해제':
                freed = q
            elif re.match(r'[a-z]', t) and len(t) < 14:
                for p in q.text_frame.paragraphs:
                    for z in p.runs:
                        z.font.size = Pt(11)
        elif near(q.left, 10.08) and near(q.width, 2.06):
            q.left, q.width = int((CX - 0.03) * IN), int((CW + 0.06) * IN)
            if t == 'swap frame 해제':
                q.text_frame.paragraphs[0].runs[0].text = '해제'
                freed = q
            elif t == '' and q.height / IN > 1:
                frame = q                                        # 지금 만든 frame 의 점선
        elif t == '48 B':
            mark = q
            q.left = int((CX - 0.75) * IN)
    for nm, a, b, c in STK:
        ys = [v for k, v in rows.items() if a <= k < b]
        if not ys:
            continue
        y0, y1 = min(v[0] for v in ys), max(v[1] for v in ys)
        sp = tag(sl, nm, TX, y0, TW, y1 - y0, c)
        title._element.addnext(sp._element)                      # 점선·강조 상자보다 아래
        if frame is not None and y0 <= frame.top / IN + 0.1 and (frame.top + frame.height) / IN - 0.1 <= y1:
            e = eff(sl, frame.shape_id, 'entr')
            if e is not None:
                clone(sl, e, sp.shape_id)
                print(no, nm, 'frame 생성 클릭에 등장')
        if freed is not None and abs(freed.top / IN - y0) < 0.05:
            g = tag(sl, nm, TX, y0, TW, y1 - y0, GRAY, name='stack_free_')
            sp._element.addnext(g._element)
            clone(sl, eff(sl, freed.shape_id, 'entr'), g.shape_id)
            print(no, nm, '해제 클릭에 회색')
    print(no, sorted(rows)[0], sorted(rows)[-1])

# 전체 정렬 파형(44) 에도 파형 장과 같은 이름표
sl = S[43]
cells = [q for q in sl.shapes if q.has_text_frame and re.search(r'M\[\d+\]$', q.text_frame.text) and near(q.left, 0.49)]
assert len(cells) == 8
y0, y1 = min(q.top for q in cells) / IN, max(q.top + q.height for q in cells) / IN
for q in cells:
    right = q.left + q.width
    q.left = int(0.97 * IN)
    q.width = right - q.left
last = [q for q in sl.shapes if q.shape_type == 9 and near(q.left, 0.49)][-1]
sp = tag(sl, 'MAIN', 0.05, y0, 0.92, y1 - y0, '2563EB', 14, 'M[208~255]')
sp.line.color.rgb = RGBColor(0x0B, 0x10, 0x1A)
last._element.addnext(sp._element)
prs.save(sys.argv[2])
