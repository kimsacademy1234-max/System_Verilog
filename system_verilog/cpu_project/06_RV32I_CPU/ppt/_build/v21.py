# 사용자가 저장한 v20 -> v21 : 요청한 글자 · 번호 · 링크만 수정 (나머지 모양 · 애니메이션은 그대로)
import copy, re, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
P = Presentation(sys.argv[1]); S = list(P.slides)
E = lambda v: int(Inches(v))
sh = lambda i: {x.shape_id: x for x in S[i - 1].shapes}
nm = lambda i: {x.name: x for x in S[i - 1].shapes}


def put(x, left=None, top=None, w=None, h=None):
    if left is not None: x.left = E(left)
    if top is not None: x.top = E(top)
    if w is not None: x.width = E(w)
    if h is not None: x.height = E(h)


def lines(x, rows, size=None, tab=None):
    """rows : [[(글자, 굵게, 색 or None), ...], ...]  첫 run 의 서식을 이어 받음"""
    tx = x._element.txBody; ps = tx.findall(qn('a:p')); r0 = copy.deepcopy(ps[0].find(qn('a:r'))); pp = copy.deepcopy(ps[0].find(qn('a:pPr')))
    for p in ps: tx.remove(p)
    for row in rows:
        p = tx.makeelement(qn('a:p'), {}); tx.append(p); q = copy.deepcopy(pp); p.append(q)
        if tab:
            t = q.makeelement(qn('a:tabLst'), {}); q.append(t); t.append(t.makeelement(qn('a:tab'), {'pos': str(E(tab)), 'algn': 'l'}))
        for s, b, c in row:
            r = copy.deepcopy(r0); p.append(r); r.find(qn('a:t')).text = s; rp = r.find(qn('a:rPr')); rp.set('b', '1' if b else '0')
            if size: rp.set('sz', str(int(size * 100)))
            if c: rp.find(qn('a:solidFill')).find(qn('a:srgbClr')).set('val', c)


def swap(i, a, b, count):
    n = 0
    for t in S[i - 1]._element.iter(qn('a:t')):
        if a in (t.text or ''): t.text = t.text.replace(a, b); n += 1
    assert n == count, (i, a, n)


# 1. 영어 용어
swap(3, '최장 경로', 'Critical path', 1)
swap(3, '조합 읽기', 'Combinational read', 3)
swap(3, '동기 읽기', 'Synchronous read', 1)
swap(65, '최장 경로', 'Critical path', 1)
swap(66, '가 가장 긴 경로', '가 critical path', 1)

# 2. 4번 : 배치 기준 근거
x = sh(4); G, R, B = None, 'DC2626', '2563EB'
put(x[59], top=1.82, h=1.2); put(x[60], top=1.92); put(x[61], top=1.89); put(x[62], top=2.25, h=0.72)
lines(x[62], [[('reset PC가 0x0 → 첫 명령이 맨 아래', 0, G)], [('변수 주소는 link 때 상수로 확정', 0, G)], [('→ 크기가 변하는 영역 위에는 배치 불가', 1, G)]])
put(x[64], top=3.1, h=1.93); put(x[65], top=3.2); put(x[66], top=3.17); put(x[67], top=3.52, h=0.48)
lines(x[67], [[('pointer가 가리키는 영역은 옮길 수 없음', 0, G)], [('→ 경계를 고정하면 한쪽이 먼저 부족', 1, G)]])
for a in (68, 73): put(x[a], top=4.03, h=0.22)
put(x[69], top=4.27, h=0.26); put(x[70], top=4.27, h=0.16); put(x[71], top=4.53, h=0.22); put(x[72], top=4.76, h=0.22)
put(x[74], top=4.27, h=0.48); put(x[75], top=4.27, h=0.16); put(x[76], top=4.47, h=0.28); put(x[77], top=4.76, h=0.22)
put(x[79], top=5.11, h=1.88); put(x[80], top=5.2); put(x[81], top=5.17); put(x[82], left=9.36, top=5.56, w=3.5, h=1.4)
lines(x[82], [[('왜 아래로\t', 1, '000000'), ('Heap은 시작 주소를 지키며 위로 확장', 0, G)], [('\t', 0, G), ('→ Stack은 마주 보는 아래 방향', 1, G)],
              [('왜 맨 위\t', 1, '000000'), ('아래로만 자라 시작점 위는 쓸 수 없음', 0, G)], [('\t', 0, G), ('→ RAM 끝에서 시작해야 낭비 0', 1, G)],
              [('func.c\t', 1, '000000'), ('144 byte 사용, 128에서 시작하면 부족', 0, R)],
              [('ABI\t', 1, '000000'), ('RISC-V는 아래로 성장, 16 byte 정렬', 0, G)]], tab=0.86)
x[13].text_frame.paragraphs[0].runs[1].text = '주소가 먼저 정해져야 하는 영역은 맨 아래, 자라는 Stack · Heap은 양 끝에서 시작해 빈 공간 공유'

# 3. 번호 : 본문 3-3 ~ 3-12 -> 3-1 ~ 3-10, 부록으로 옮긴 3장 -> A-4 ~ A-6
def no(i, t):
    r = nm(i)['!!navno'].text_frame.paragraphs[0].runs; r[0].text = t
    for q in r[1:]: q.text = ''
for i in range(5, 24):
    a, b = nm(i)['!!navno'].text_frame.text.split('-'); assert a == '3'; no(i, f'3-{int(b) - 2}')
no(4, '2')
for i, t, s in ((71, 'A-4', 'imm 범위'), (72, 'A-5', '타입별 쓰임'), (73, 'A-6', '경계값 기준')):
    no(i, t); n = nm(i); n['!!navsub'].text_frame.paragraphs[0].runs[0].text = s
    a, b = (n[k].text_frame.paragraphs[0].runs[0]._r for k in ('!!nav3', '!!navA'))       # 켜진 목차를 부록으로
    p, q = a.find(qn('a:rPr')), b.find(qn('a:rPr')); c, d = copy.deepcopy(p), copy.deepcopy(q)
    a.replace(p, d); b.replace(q, c)

# 4. 링크 : 3 타입별 동작 -> 5쪽
for i in range(3, 74):
    n = nm(i)
    if '!!nav3' in n: n['!!nav3'].click_action.target_slide = S[4]

# 5. 목차
x = sh(2); tx = lambda q, a, b: [setattr(r, 'text', v) for r, v in zip(x[q].text_frame.paragraphs[0].runs, (a, b))]
for k in (14, 15, 16): x[k].click_action.target_slide = S[4]
assert len(x[12].text_frame.paragraphs[0].runs) == 2
tx(12, '', '영역과 배치 이유')
x[13]._element.getparent().remove(x[13]._element)
for k, q in enumerate(range(19, 29)):
    r = x[q].text_frame.paragraphs[0].runs; r[0].text = f'3-{k + 1}   '; x[q].top = E(3.6 + k * 0.29)
new = copy.deepcopy(x[48]._element); x[48]._element.addnext(new); new.nvSpPr.cNvPr.set('id', '60'); new.nvSpPr.cNvPr.set('name', 'Rectangle 59')
x = sh(2)
for k, (q, t, g) in enumerate(((17, 'imm 범위', 71), (60, '타입별 쓰임', 72), (18, '경계값 기준', 73))):
    x[q].left = x[48].left; x[q].top = E(3.6 + (k + 3) * 0.29); tx(q, f'A-{k + 4}   ', t); x[q].click_action.target_slide = S[g - 1]
x[45].text_frame.paragraphs[0].runs[0].text = 'imm · 경계값 기준'
P.save(sys.argv[2])
