# v20(사용자 저장본 66장) -> v21 : 흰 바탕 · 검정 위주 디자인 (굵은 제목 + 작은 부제 + 얇은 선, 연회색 카드, 타임라인 목차)
# python3 simple.py ../draft_slide11_v20.pptx out.pptx
import sys, re, copy
SRC, OUT = sys.argv[1], sys.argv[2]
_b = open('build.py', encoding='utf8').read()
exec(_b[:_b.index('SRC, MEDIA, OUT')] + _b[_b.index('KR, MONO ='):_b.index('# ---------------- animation')])
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
KR = 'Noto Sans KR'
BLK = 'Noto Sans KR Black'
LGT = 'Noto Sans KR Light'
K, G1, G2, CARD, RULE = '000000', '444444', '8A8A8A', 'F4F4F4', 'BFBFBF'
prs = Presentation(SRC)
IN = 914400
S = list(prs.slides)
assert len(S) == 66
BLANK = S[2].slide_layout
OV = MSO_SHAPE.OVAL


def A(t, z=14, c=K, b=False, **k):
    return (t, dict(size=z, bold=b, color=c, **{'font': KR, **k}))


def rule(sl, x, y, w, c=K, lw=1.0):
    return box(sl, x, y, w, lw / 72, '', fill=c)


SEC = [(1, 'RV32I CPU 스펙', '스펙', 3, []),
       (2, '메모리 할당', '메모리 할당', 4, [('저장 영역', 4), ('Stack frame', 5)]),
       (3, '명령어 타입별 동작', '타입별 동작', 6,
        [('경계값 기준', 6), ('R', 7), ('I', 9), ('IL', 11), ('S', 13), ('B', 15), ('JAL', 17), ('JALR', 19), ('LUI', 21), ('AUIPC', 23)]),
       (4, 'func.c 전체 동작', 'func.c 동작', 25,
        [('main 진입', 25), ('bubble_sort 호출', 30), ('안쪽 루프', 40), ('swap', 45), ('바깥 루프 · 종료', 57)]),
       (5, '결론과 고찰', '결론 · 고찰', 65, [('결론', 65), ('고찰', 66)])]

# ---------------------------------------------------------------- 1. 회색 계열을 무채색으로, 글꼴, 각진 모서리
NEU = {'111827': '000000', '1F2937': '111111', '374151': '333333', '4B5563': '444444', '6B7280': '6B6B6B', '64748B': '6B6B6B', '9CA3AF': '9A9A9A',
       '94A3B8': '9A9A9A', '8B95A7': '9A9A9A', 'CBD5E1': 'CFCFCF', 'E2E8F0': 'E0E0E0', 'E5E7EB': 'E5E5E5', 'F1F5F9': 'F4F4F4', 'F3F4F6': 'F4F4F4',
       'F8FAFC': 'F4F4F4', 'F9FAFB': 'F4F4F4', '262B36': '161616', '0B1220': '0A0A0A', '0B101A': '0A0A0A', '3F3F46': '3A3A3A'}
for s in S:
    for e in s._element.iter(qn('a:srgbClr')):
        e.set('val', NEU.get(e.get('val'), e.get('val')))
    for t in ('a:latin', 'a:ea', 'a:cs'):
        for e in s._element.iter(qn(t)):
            if e.get('typeface') == '맑은 고딕':
                e.set('typeface', KR)
    for e in s._element.iter(qn('a:prstGeom')):
        if e.get('prst') == 'roundRect':
            e.set('prst', 'rect')
            for g in e.iter(qn('a:gd')):
                g.getparent().remove(g)


def recolor(i, m):
    for e in S[i - 1]._element.iter(qn('a:srgbClr')):
        e.set('val', m.get(e.get('val'), e.get('val')))


HUE = ['DC2626', '2563EB', '0891B2', 'D97706', '7C3AED', 'DB2777', '059669']
TINT = ['FEE2E2', 'DBEAFE', 'CFFAFE', 'FEF3C7', 'EDE9FE', 'FCE7F3', 'D1FAE5', 'FEF2F2']
recolor(3, {**{c: K for c in HUE}, **{c: CARD for c in TINT}})
recolor(6, {**{c: K for c in HUE}, **{c: CARD for c in TINT}, 'FCA5A5': CARD})

tb = next(x for x in S[2].shapes if x.has_table).table               # 'Instruction memory' 가 한 줄에 들어가게
tb.columns[0].width += int(0.25 * IN)
tb.columns[1].width -= int(0.25 * IN)

for s in S:                                                            # 설명 장 stack 이름표 : 새 글꼴이 조금 넓어 12 pt 로
    for q in s.shapes:
        if q.name.startswith('stack_'):
            for p in q.text_frame.paragraphs:
                for r in p.runs:
                    if r.font.size == Pt(13):
                        r.font.size = Pt(12)

# ---------------------------------------------------------------- 2. 머리말
links = []


def clear(sl, q):
    """도형의 링크를 지운다"""
    for e in list(q._element.iter(qn('a:hlinkClick'))):
        rid = e.get(qn('r:id'))
        e.getparent().remove(e)
        if rid and rid in sl.part.rels and rid.encode() not in etree.tostring(sl._element):
            sl.part.drop_rel(rid)


def setbox(q, x, y, w, h):
    q.left, q.top, q.width, q.height = (int(v * IN) for v in (x, y, w, h))


def retext(sl, q, x, y, w, h, runs, align='l', anchor='m'):
    """글자를 바꾸되 도형 id·이름은 그대로 둔다 (Morph·애니메이션 대상 보존)"""
    n = box(sl, x, y, w, h, [runs], align=align, anchor=anchor, margin=0)
    q._element.txBody.getparent().replace(q._element.txBody, n._element.txBody)
    sp, np = q._element.spPr, n._element.spPr
    sp.getparent().replace(sp, np)
    n._element.getparent().remove(n._element)
    return q


def split(t):
    p = [x.strip() for x in re.split(r'\s+·\s+', t, maxsplit=1)]
    if len(p) == 1:
        return t, ''
    return (p[1], p[0]) if p[0].startswith('instruction') or p[0] == 'bubble_sort' else (p[0], p[1])


def head(i):
    sl = S[i - 1]
    q = {x.name: x for x in sl.shapes if x.name.startswith('!!nav')}
    n, _f, _s, _p, subs = next(z for z in reversed(SEC) if i >= z[3])
    txt = q[f'!!nav{n}'].text_frame.text.split('›')
    extra = '  ·  '.join(re.sub(r'^\d+-\d+\s+', r'', v.strip()) for v in txt[1:])
    for m, _full, short, p, _ in SEC:
        o = q[f'!!nav{m}']
        clear(sl, o)
        on = m == n
        retext(sl, o, 0.4 + (m - 1) * 1.42, 0.06, 1.4, 0.2, [A(f'{m}  {short}', 10, K if on else G2, on)])
        links.append((o, p))
    o = q['!!navpage']
    fld = copy.deepcopy(next(o._element.iter(qn('a:fld'))))
    retext(sl, o, 12.33, 0.06, 0.6, 0.2, [A('0', 10, K, True)], 'r')
    r = next(o._element.iter(qn('a:r')))
    fld.replace(fld.find(qn('a:rPr')), copy.deepcopy(r.find(qn('a:rPr'))))
    fld.find(qn('a:t')).text = str(i)
    r.getparent().replace(r, fld)
    if extra and n != 5:
        box(sl, 8.0, 0.06, 4.3, 0.2, [[A(extra, 10, G2)]], align='r', margin=0).name = '!!navsub'
    at = {(round(x.top / IN, 2), round(x.width / IN, 2)): x for x in sl.shapes if x.has_text_frame and round(x.left / IN, 2) in (0.4, 1.24)}
    t, c = at[(0.31, 11.7)], at[(0.78, 12.5)]
    no = q['!!navno'].text_frame.text
    w = 0.42 if '-' not in no else 0.78 if len(no) == 3 else 0.95
    retext(sl, q['!!navno'], 0.4, 0.29, w, 0.48, [A(no, 24, G2, font=BLK)])
    big, small = split(t.text_frame.text)
    retext(sl, t, 0.4 + w, 0.29, 12.53 - w, 0.48, [A(big, 24, font=BLK)] + ([A('     ' + small, 14, G1)] if small else []))
    rule(sl, 0.4, 0.8, 12.53).name = '!!navrule'
    body = ''.join(r.text for p in c.text_frame.paragraphs for r in p.runs)
    lab, body = re.match(r'(결론|요약)\s*(.*)', body, re.S).groups()
    retext(sl, c, 0.4, 0.85, 12.53, 0.32, [A(lab + '   ', 14, b=True), A(body, 14, '222222')])


for i in range(3, 65):
    head(i)


def wipe(sl):
    for q in list(sl.shapes):
        if q.has_text_frame:
            clear(sl, q)
        if getattr(q, 'has_chart', False) and q.has_chart:
            sl.part.drop_rel(q._element.chart_rId)
        q._element.getparent().remove(q._element)
    bg = sl._element.cSld.find(qn('p:bg'))
    if bg is not None:
        bg.getparent().remove(bg)


def bars(sl, x, y, vals, hot=None, u=0.3, w=0.62, g=0.12):
    """막대로 그린 배열. hot=None 이면 전부 검정, 아니면 hot 만 검정"""
    for k, v in enumerate(vals):
        on = hot is None or k in hot
        box(sl, x + k * (w + g), y - u * v, w, u * v, [[A(str(v), 16, 'FFFFFF' if on else K, font=BLK)]], fill=K if on else 'FFFFFF', line=K, lw=1.25, align='c', anchor='b', margin=0)


# ---------------------------------------------------------------- 3. 표지
def COVER(sl):
    wipe(sl)
    text(sl, 0.4, 0.35, 3, 0.3, [[A('RV32I CPU', 12)]])
    text(sl, 3.2, 0.35, 4, 0.3, [[A('SystemVerilog 설계 · 검증', 12)]])
    text(sl, 9.93, 0.35, 3, 0.3, [[A('2026.12', 12)]], align='r')
    text(sl, 1.2, 1.75, 6.2, 1.3, [[A('RV32I', 76, font=BLK)]])
    text(sl, 1.2, 2.98, 6.2, 0.85, [[A('SINGLE-CYCLE CPU', 40, font=LGT)]])
    rule(sl, 1.2, 4.2, 5.4, RULE)
    text(sl, 1.2, 4.28, 6.2, 0.7, [[A('C로 짠 bubble sort가 실행되는 과정을 파형으로 확인', 15)]])
    rule(sl, 1.2, 5.06, 5.4, RULE)
    text(sl, 0.4, 6.85, 4, 0.3, [[A('정안성', 12)]])
    X = 8.35
    bars(sl, X, 3.25, [5, 3, 1, 2, 4], ())
    text(sl, X, 3.32, 3.58, 0.6, [[A('↓   swap 4번', 14, G1)]], align='c')
    bars(sl, X, 5.5, [5, 4, 3, 2, 1])
    rule(sl, X - 0.15, 5.5, 3.88)


# ---------------------------------------------------------------- 4. 목차 (타임라인)
def AGENDA(sl):
    wipe(sl)
    text(sl, 0.4, 0.55, 12, 0.65, [[A('Contents', 32, font=BLK), A('      발표 목차', 15)]])
    rule(sl, 0.4, 1.24, 12.53)
    rule(sl, 0, 2.62, 13.333, G1)
    CW = 2.5
    for n, full, _s, p, subs in SEC:
        cx = 1.42 + (n - 1) * 2.62
        x = cx - CW / 2
        a = text(sl, x, 1.85, CW, 0.45, [[A(f'0{n}', 20, font=BLK)]], align='c')
        d = box(sl, cx - 0.09, 2.63 - 0.09, 0.18, 0.18, '', fill=K, shape=OV)
        t = text(sl, x, 3.0, CW, 0.45, [[A(full, 17, b=True)]], align='c')
        links.extend([(a, p), (d, p), (t, p)])
        for k, (s, pp) in enumerate(subs):
            links.append((text(sl, x, 3.62 + k * 0.31, CW, 0.3, [[A(f'{n}-{k + 1}   ', 12, G2), A(s, 13, G1)]], align='c'), pp))
        if not subs:
            text(sl, x, 3.62, CW, 0.3, [[A('사양 · 지원 명령 37개', 13, G1)]], align='c')


# ---------------------------------------------------------------- 5. 결론 · 고찰
def top(sl, i, title, con):
    """머리말 자리 도형을 만들어 두고 head() 로 같은 모양을 입힌다"""
    for m in range(1, 6):
        box(sl, 0, 0, 1, 0.2, [[A(f'5   결론과 고찰    ›    {title}' if m == 5 else '-', 10)]]).name = f'!!nav{m}'
    pg = box(sl, 12, 0, 1, 0.2, [[A('0', 10)]])
    pg.name = '!!navpage'
    r = next(pg._element.iter(qn('a:r')))
    f = etree.fromstring('<a:fld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}" type="slidenum"/>')
    f.extend([copy.deepcopy(r.find(qn('a:rPr'))), copy.deepcopy(r.find(qn('a:t')))])
    r.getparent().replace(r, f)
    box(sl, 0.4, 0.335, 0.72, 0.36, [[A(f'5-{i - 64}', 15)]]).name = '!!navno'
    text(sl, 1.24, 0.31, 11.7, 0.48, [[A(title, 24)]])
    text(sl, 0.4, 0.78, 12.5, 0.38, [[A('요약  ' + con, 14)]])
    head(i)


def CONCLUSION(sl):
    wipe(sl)
    top(sl, 65, '결론', 'C code를 컴파일한 명령 449개가 한 cycle에 하나씩 실행되어, 배열이 5 · 4 · 3 · 2 · 1로 정렬됐다')
    cards = [('37개', '구현한 명령', 'RV32I 기본 명령 40개 중'), ('449', 'func.c 실행 cycle', 'while(1) 전까지, CPI = 1'),
             ('4 / 10', 'swap / 비교 횟수', 'data[i] < data[i+1] 일 때만 swap'), ('0', 'TB 자동 비교 FAIL', '매 명령 register · memory · PC 비교')]
    for k, (a, b, d) in enumerate(cards):
        x, y = 0.4 + (k % 2) * 6.305, 1.5 + (k // 2) * 1.3
        box(sl, x, y, 6.225, 1.22, '', fill=CARD)
        text(sl, x + 0.1, y, 2.3, 1.22, [[A(a, 34, font=BLK)]], align='c')
        text(sl, x + 2.5, y, 3.7, 1.22, [[A(b, 17, b=True)], [A(d, 13, G1)]])
    text(sl, 0.4, 4.28, 8, 0.42, [[A('목차별로 확인한 것', 17, b=True)]])
    rule(sl, 0.4, 4.74, 12.53)
    for k, (n, t) in enumerate([(2, '함수를 부를 때마다 sp가 48 byte 내려가 frame이 생기고, return하면 올라가 해제된다'),
                                (3, '타입마다 쓰는 길은 달라도, 제어 신호만 바꿔 하나의 data path로 모두 실행한다'),
                                (4, '값이 아니라 주소를 넘기기 때문에, swap이 main의 data[ ]를 직접 바꾼다')]):
        y = 4.8 + k * 0.74
        text(sl, 0.4, y, 0.7, 0.68, [[A(f'0{n}', 16, font=BLK)]])
        text(sl, 1.05, y, 2.7, 0.68, [[A(SEC[n - 1][1], 15, b=True)]])
        text(sl, 3.7, y, 9.2, 0.68, [[A(t, 15, '222222')]])
        if k < 2:
            rule(sl, 0.4, y + 0.71, 12.53, 'D9D9D9', 0.75)


def DISCUSS(sl):
    wipe(sl)
    top(sl, 66, '고찰', '명령의 55%가 메모리 접근이라, 다음 단계는 메모리 접근 줄이기와 pipeline이다')
    text(sl, 0.4, 1.4, 4.6, 0.4, [[A('func.c 실행 명령 비율', 16, b=True), A('    449개', 13, G2)]])
    rule(sl, 0.4, 1.84, 4.5)
    D = [('Load (IL)', 180), ('I', 116), ('Store (S)', 66), ('R', 42), ('B', 29), ('JAL · JALR', 15), ('LUI', 1)]
    assert sum(v for _, v in D) == 449
    cd = CategoryChartData()
    cd.categories = [a for a, _ in D]
    cd.add_series('명령 수', [v for _, v in D])
    gf = sl.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, int(0.3 * IN), int(1.95 * IN), int(4.7 * IN), int(3.95 * IN), cd)
    gf.name = '명령 비율'
    ch = gf.chart
    ch.has_legend = ch.has_title = False
    ch.font.size, ch.font.name = Pt(13), KR
    ch.font.color.rgb = rgb('222222')
    ca, va = ch.category_axis, ch.value_axis
    ca.reverse_order = True
    ca.format.line.color.rgb = rgb(RULE)
    ca.has_major_gridlines = va.has_major_gridlines = False
    va.visible = False
    va.maximum_scale, va.minimum_scale = 215, 0
    pl = ch.plots[0]
    pl.gap_width = 45
    pl.has_data_labels = True
    dl = pl.data_labels
    dl.position, dl.show_value = XL_LABEL_POSITION.OUTSIDE_END, True
    dl.font.size, dl.font.bold = Pt(13), True
    sr = pl.series[0]
    sr.format.fill.solid()
    sr.format.fill.fore_color.rgb = rgb('BFBFBF')
    for k in (0, 2):
        f = sr.points[k].format.fill
        f.solid()
        f.fore_color.rgb = rgb(K)
    box(sl, 0.4, 6.05, 4.5, 0.95, '', fill=K)
    text(sl, 0.5, 6.05, 1.6, 0.95, [[A('55%', 28, 'FFFFFF', font=BLK)]], align='c')
    text(sl, 2.1, 6.05, 2.8, 0.95, [[A('메모리 접근', 15, 'FFFFFF', True)], [A('(180 + 66) / 449', 12, 'D9D9D9')]])
    X, W = [5.3, 9.155], [3.775, 3.775]
    for x, w, t in zip(X, W, ('관찰한 것', '다음 단계')):
        text(sl, x, 1.4, w, 0.4, [[A(t, 16, b=True)]])
        rule(sl, x, 1.84, w)
    rows = [('메모리 접근이 절반 이상', '변수를 매번 stack에서 읽고 쓴다', '최적화 옵션으로 컴파일', '변수를 register에 두어 load · store 감소'),
            ('가장 긴 명령이 clock 결정', 'Load는 ROM · ALU · RAM을 거친다', 'Pipeline으로 나누기', 'clock은 빨라지고, hazard 처리가 필요'),
            ('잘못된 주소를 막지 못한다', 'misalign · stack 넘침 신호가 없다', '주소 검사 flag 추가', 'RAM 256 byte 중 144 byte까지 사용했다'),
            ('실행해 보지 않은 명령 11개', '두 프로그램은 37개 중 26개만 쓴다', '남은 명령 test 추가', 'AND · OR · XOR · SLL · SRL · BLTU 등')]
    for k, (a, b, d, e) in enumerate(rows):
        y = 2.0 + k * 1.26
        box(sl, X[0], y, W[0], 1.18, '', fill=CARD)
        box(sl, X[1], y, W[1], 1.18, '', fill=CARD)
        text(sl, X[0] + 0.05, y, 0.65, 1.18, [[A(f'0{k + 1}', 16, font=BLK)]], align='c')
        text(sl, X[0] + 0.68, y, 3.1, 1.18, [[A(a, 14.5, b=True)], [A(b, 12, G1)]])
        text(sl, X[1] + 0.15, y, 3.6, 1.18, [[A(d, 14.5, b=True)], [A(e, 12, G1)]])


# ---------------------------------------------------------------- 6. 마지막 장
def THANKS():
    sl = prs.slides.add_slide(BLANK)
    text(sl, 0.4, 0.35, 3, 0.3, [[A('RV32I CPU', 12)]])
    text(sl, 9.93, 0.35, 3, 0.3, [[A('2026.12', 12)]], align='r')
    text(sl, 1.5, 1.75, 10.333, 0.45, [[A('RV32I Single-cycle CPU', 18)]], align='c')
    text(sl, 1.5, 2.2, 10.333, 1.45, [[A('THANK YOU', 80, font=BLK)]], align='c')
    text(sl, 1.5, 3.75, 10.333, 0.5, [[A('질문 부탁드립니다', 20)]], align='c')
    rule(sl, 0.4, 6.85, 12.53)
    bars(sl, 8.9, 6.85, [5, 4, 3, 2, 1], u=0.28)
    return sl


COVER(S[0])
AGENDA(S[1])
CONCLUSION(S[64])
DISCUSS(S[65])
th = THANKS()
P14 = 'http://schemas.microsoft.com/office/powerpoint/2010/main'
sec = list(prs.part._element.iter(f'{{{P14}}}sldIdLst'))
for e in list(prs.part._element.iter(f'{{{P14}}}sldId')):
    if int(e.get('id')) == th.slide_id:
        e.getparent().remove(e)
etree.SubElement(sec[-1], f'{{{P14}}}sldId').set('id', str(th.slide_id))
for q, p in links:
    q.click_action.target_slide = S[p - 1]
prs.save(OUT)
print('저장', len(prs.slides))
