# v19 -> v20 : 표지 · 목차 · 목차별 구분 장 · 상단 번호 띠 · 결론 · 고찰, 5번 장 색을 이름표(MAIN 파랑·BUBBLE 보라·SWAP 분홍)에 맞춤
# python3 toc.py ../draft_slide11_v19.pptx out.pptx
import sys, re, copy
SRC, OUT = sys.argv[1], sys.argv[2]
_b = open('build.py', encoding='utf8').read()
exec(_b[:_b.index('SRC, MEDIA, OUT')] + _b[_b.index('KR, MONO ='):_b.index('# ---------------- animation')])
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.oxml import parse_xml
prs = Presentation(SRC)
IN = 914400
RR, OV = MSO_SHAPE.ROUNDED_RECTANGLE, MSO_SHAPE.OVAL
S = list(prs.slides)
BLANK = S[2].slide_layout
DARK = '111827'
A = lambda t, z=14, c=None, b=False, **k: (t, dict(size=z, bold=b, **({'color': c} if c else {}), **k))

# 번호, 이름, 띠에 쓰는 짧은 이름, 색, 연한 색(어두운 바탕용), 설명, [(소목차, v19 장 번호 첫 장)]
SEC = [
    (1, 'RV32I CPU 스펙', '스펙', '0891B2', '67E8F9', '무엇을 만들었나', []),
    (2, '메모리 할당', '메모리 할당', '7C3AED', 'C4B5FD', '변수는 메모리 어디에 저장되나', [('저장 영역', 4), ('Stack frame', 5)]),
    (3, '명령어 타입별 동작', '타입별 동작', '2563EB', '93C5FD', '타입마다 신호가 어떻게 흐르나',
     [('경계값 기준', 6), ('R', 7), ('I', 9), ('IL', 11), ('S', 13), ('B', 15), ('JAL', 17), ('JALR', 19), ('LUI', 21), ('AUIPC', 23)]),
    (4, 'func.c 전체 동작', 'func.c 동작', 'DC2626', 'FCA5A5', 'C code가 CPU에서 어떻게 실행되나',
     [('main 진입', 25), ('bubble_sort 호출', 30), ('안쪽 루프', 40), ('swap', 45), ('바깥 루프 · 종료', 57)]),
    (5, '결론과 고찰', '결론 · 고찰', '059669', '6EE7B7', '무엇을 확인했고 무엇이 남았나', [('결론', 'C'), ('고찰', 'D')]),
]


def where(i):
    """v19 장 번호 -> (목차 번호, 소목차 번호 또는 None, 덧붙일 말)"""
    if i == 3:
        return 1, None, ''
    for n, *_x, subs in SEC[1:4]:
        st = [p for _, p in subs]
        hi = {2: 5, 3: 24, 4: 64}[n]
        if st[0] <= i <= hi:
            k = max(j for j, p in enumerate(st) if p <= i)
            if n == 2 or i == 6:
                return n, k + 1, ''
            if n == 3:
                return n, k + 1, 'Data path' if (i - 7) % 2 == 0 else '경계값 simulation'
            t = ' '.join(q.text_frame.text for q in S[i - 1].shapes if q.has_text_frame)
            return n, k + 1, '정렬 과정 전체' if i == 44 else '회전 요약' if i == 43 else '파형' if 'PHASE' in t else '코드 해석'


def name(sp, n):
    sp.name = n
    return sp


TABX, PGW, TH, TW = 0.0, 0.73, 0.28, 1.45
links = []                                                          # (도형, 대상) : 장을 모두 만든 뒤 연결


def nav(sl, n, k, extra):
    """맨 위 띠 : 지금 목차는 색칠하고 소목차까지, 나머지는 회색. 이름이 '!!' 로 같아서 Morph 때 움직이지 않는다"""
    x = TABX
    act = 13.333 - PGW - TW * 4
    for m, full, short, c, *_x, subs in SEC:
        on = m == n
        w = act if on else TW
        if on:
            t = [A(f'{m}   {full}', 12, 'FFFFFF', True)]
            if k:
                t.append(A(f'    ›    {m}-{k}  {subs[k - 1][0]}', 12, 'FFFFFF', True))
            if extra:
                t.append(A(f'    ›    {extra}', 12, 'FFFFFF'))
        else:
            t = [A(f'{m}  {short}', 10, '6B7280')]
        q = name(box(sl, x, 0, w, TH, [t], fill=c if on else 'F1F5F9', line='FFFFFF', lw=1, align='c', margin=0), f'!!nav{m}')
        links.append((q, ('div', m)))
        x += w
    pg = name(box(sl, x, 0, PGW, TH, [[A('0', 11, '374151', True)]], fill='E2E8F0', align='c', margin=0), '!!navpage')
    r = pg._element.txBody.find('.//' + qn('a:r'))
    f = parse_xml('<a:fld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}" type="slidenum"/>')
    f.extend([copy.deepcopy(r.find(qn('a:rPr'))), copy.deepcopy(r.find(qn('a:t')))])
    r.getparent().replace(r, f)


def numbered(sl, n, k, extra):
    """제목 앞 번호 칸 + 상단 띠. 오른쪽 위 회색 글자는 띠로 옮겼으니 지운다"""
    hdr = {}
    for q in list(sl.shapes):
        if not q.has_text_frame:
            continue
        a = (round(q.left / IN, 2), round(q.top / IN, 2), round(q.width / IN, 2))
        if a == (0.4, 0.22, 12.5):
            hdr['t'] = q
        elif a == (0.4, 0.74, 12.5):
            hdr['c'] = q
        elif a == (9.0, 0.3, 3.95):
            q._element.getparent().remove(q._element)
    t, c = hdr['t'], hdr['c']
    t.left, t.top, t.width = int(1.24 * IN), int(0.31 * IN), int(11.7 * IN)
    c.top = int(0.78 * IN)
    name(box(sl, 0.4, 0.335, 0.72, 0.36, [[A(f'{n}-{k}' if k else f'{n}', 15, 'FFFFFF', True)]], fill=SEC[n - 1][3], align='c', margin=0, shape=RR, radius=0.18), '!!navno')
    nav(sl, n, k, extra)


def dark(sl):
    sl.background.fill.solid()
    sl.background.fill.fore_color.rgb = rgb(DARK)


for i in range(3, 65):
    numbered(S[i - 1], *where(i))

# ---------------------------------------------------------------- 5번 장 색
for e in S[4]._element.iter(qn('a:srgbClr')):
    e.set('val', {'059669': '7C3AED', 'D1FAE5': 'EDE9FE', 'D97706': 'DB2777', 'FEF3C7': 'FCE7F3'}.get(e.get('val'), e.get('val')))


# ---------------------------------------------------------------- 표지
def COVER():
    sl = prs.slides.add_slide(BLANK)
    dark(sl)
    text(sl, 0.8, 1.75, 6.6, 1.1, [[A('RV32I CPU', 60, 'FFFFFF', True)]])
    text(sl, 0.8, 2.9, 6.6, 0.65, [[A('Single-cycle 설계와 동작 검증', 28, 'E5E7EB', True)]])
    text(sl, 0.8, 3.85, 6.3, 0.8, [[A('C로 짠 bubble sort가 명령 449개로 실행되어', 16, '9CA3AF')], [A('배열을 정렬하는 과정을 파형으로 확인한다', 16, '9CA3AF')]])
    text(sl, 0.8, 5.7, 6, 0.4, [[A('정안성', 18, 'FFFFFF', True), A('      2026. 12', 16, '9CA3AF')]])

    def bars(x, y, vals, hot):
        for k, v in enumerate(vals):
            h = 0.3 * v
            on = k in hot
            box(sl, x + k * 0.78, y - h, 0.66, h, [[A(str(v), 18, 'FFFFFF', True, font=MONO)]], fill='DB2777' if on else '2563EB', align='c', margin=0)
        box(sl, x - 0.06, y + 0.05, 5 * 0.78, 0.03, '', fill='4B5563')
        return
    text(sl, 8.2, 1.1, 4, 0.35, [[A('data[0~4]', 14, '9CA3AF', font=MONO)]])
    bars(8.2, 3.1, [5, 3, 1, 2, 4], ())
    text(sl, 8.2, 3.38, 3.84, 0.62, [[A('↓  swap 4번', 18, 'F9A8D4', True)]], align='c')
    bars(8.2, 5.95, [5, 4, 3, 2, 1], (1, 2, 4))                      # 정렬 전과 값이 달라진 칸
    return sl


# ---------------------------------------------------------------- 목차
def AGENDA(sl):
    for q in list(sl.shapes):
        if q._element.tag.endswith('}sp'):
            for e in q._element.iter(qn('a:hlinkClick')):
                rid = e.get(qn('r:id'))
                if rid in sl.part.rels:
                    sl.part.drop_rel(rid)
        q._element.getparent().remove(q._element)
    text(sl, 0.4, 0.3, 12.5, 0.55, [[A('발표 목차', 28, b=True)]])
    y = 1.1
    tint = {1: 'CFFAFE', 2: 'EDE9FE', 3: 'DBEAFE', 4: 'FEE2E2', 5: 'D1FAE5'}
    for n, full, _s, c, _l, sub, subs in SEC:
        two = n in (3, 4)
        h = 1.42 if two else 0.92
        card = box(sl, 0.6, y, 12.13, h, '', fill='F8FAFC', line='E2E8F0', shape=RR, radius=0.07 if two else 0.1)
        o = box(sl, 0.83, y + 0.17, 0.58, 0.58, [[A(str(n), 20, 'FFFFFF', True)]], fill=c, align='c', margin=0, shape=OV)
        t = text(sl, 1.7, y + 0.16, 4.0, 0.6, [[A(full, 20, b=True)]])
        u = text(sl, 5.5 if two else 4.6, y + 0.16, 4.0, 0.6, [[A(sub, 14, '4B5563')]])
        for q in (card, o, t):
            links.append((q, ('div', n)))
        if subs:
            x0, x1, yy = (1.7, 12.5, y + 0.86) if two else (8.7, 12.5, y + 0.25)
            ws = [1.0] * len(subs)
            if n == 3:
                ws = [1.75] + [1.0] * 8 + [1.3]
            w1 = (x1 - x0 - 0.08 * (len(subs) - 1)) / sum(ws)
            x = x0
            for k, (s, p) in enumerate(subs, 1):
                z = 12 if n != 3 else 11
                q = box(sl, x, yy, w1 * ws[k - 1], 0.4, [[A(f'{n}-{k}  ', z, c, False), A(s, z, c, True)]], fill=tint[n], align='c', margin=0, shape=RR, radius=0.22)
                links.append((q, p))
                x += w1 * ws[k - 1] + 0.08
        y += h + 0.13


# ---------------------------------------------------------------- 목차별 구분 장
def DIVIDER(n):
    _n, full, _s, c, lt, sub, subs = SEC[n - 1]
    sl = prs.slides.add_slide(BLANK)
    dark(sl)
    x = 0.8
    for m, _f, short, cc, *_r in SEC:                                 # 전체 중 지금 위치
        on = m == n
        q = box(sl, x, 0.55, 2.2, 0.36, [[A(f'{m}  {short}', 13, 'FFFFFF' if on else '9CA3AF', on)]], fill=cc if on else '1F2937', align='c', margin=0, shape=RR, radius=0.2)
        links.append((q, ('div', m)))
        x += 2.38
    text(sl, 0.8, 1.65, 2.6, 2.2, [[A(str(n), 150, lt, True)]], anchor='m')
    text(sl, 3.1, 1.95, 9.6, 0.95, [[A(full, 44, 'FFFFFF', True)]])
    text(sl, 3.1, 2.95, 9.6, 0.5, [[A(sub, 20, 'D1D5DB')]])
    if subs:
        per = 5
        w, h, g = 2.2, 0.82, 0.18
        for k, (s, p) in enumerate(subs):
            q = box(sl, 0.8 + (k % per) * (w + g), 4.55 + (k // per) * (h + g), w, h,
                    [[A(f'{n}-{k + 1}', 12, lt, True)], [A(s, 16 if len(s) < 13 else 14, 'FFFFFF', True)]], fill='1F2937', line='374151', align='c', margin=0.02, shape=RR, radius=0.1)
            links.append((q, p))
    else:
        for k, (a, b) in enumerate([('37 / 40개', 'RV32I 명령'), ('1 cycle', '명령당 실행 시간'), ('32 bit × 32', 'Register'), ('804 byte', 'ROM'), ('256 byte', 'RAM')]):
            box(sl, 0.8 + k * 2.38, 4.55, 2.2, 1.0, [[A(a, 18, 'FFFFFF', True)], [A(b, 12, lt)]], fill='1F2937', line='374151', align='c', margin=0.02, shape=RR, radius=0.1)
    return sl


# ---------------------------------------------------------------- 결론 · 고찰
def relabel(sl):
    next(q for q in sl.shapes if q.text_frame.text.startswith('결론  ')).text_frame.paragraphs[0].runs[0].text = '요약  '


def CONCLUSION():
    sl = prs.slides.add_slide(BLANK)
    header(sl, '결론', 'C code를 컴파일한 명령 449개가 한 cycle에 하나씩 실행되어, 배열이 5 · 4 · 3 · 2 · 1로 정렬됐다')
    cards = [('37개', '구현한 RV32I 명령', '기본 명령 40개 중', '0891B2', 'CFFAFE'), ('449 cycle', 'func.c 실행', '시작부터 while(1) 전까지, CPI = 1', '2563EB', 'DBEAFE'),
             ('4 / 10번', 'swap / 비교', 'data[i] < data[i+1] 일 때만', 'DB2777', 'FCE7F3'), ('FAIL 0', 'TB 자동 비교', '매 명령 register · memory · PC', '059669', 'D1FAE5')]
    for k, (a, b, d, c, t) in enumerate(cards):
        x = 0.4 + k * 3.16
        box(sl, x, 1.45, 3.0, 1.75, '', fill=t)
        text(sl, x, 1.55, 3.0, 0.72, [[A(a, 32, c, True)]], align='c')
        text(sl, x, 2.27, 3.0, 0.36, [[A(b, 16, b=True)]], align='c')
        text(sl, x, 2.65, 3.0, 0.36, [[A(d, 12, '4B5563')]], align='c')
    text(sl, 0.4, 3.5, 8, 0.4, [[A('목차별로 확인한 것', 16, b=True)]])
    rows = [(2, '함수를 부를 때마다 sp가 48 byte 내려가 frame이 생기고, return하면 올라가 해제된다', ('div', 2)),
            (3, '타입마다 쓰는 길은 달라도, 제어 신호만 바꿔 하나의 data path로 모두 실행한다', ('div', 3)),
            (4, '값이 아니라 주소를 넘기기 때문에, swap이 main의 data[ ]를 직접 바꾼다', ('div', 4))]
    for k, (n, t, p) in enumerate(rows):
        y = 4.0 + k * 1.02
        c = SEC[n - 1][3]
        box(sl, 0.4, y, 12.48, 0.88, '', fill='F8FAFC', line='E2E8F0')
        box(sl, 0.62, y + 0.17, 0.54, 0.54, [[A(str(n), 18, 'FFFFFF', True)]], fill=c, align='c', margin=0, shape=OV)
        text(sl, 1.4, y, 2.6, 0.88, [[A(SEC[n - 1][1], 15, c, True)]])
        text(sl, 4.0, y, 8.75, 0.88, [[A(t, 15)]])
    relabel(sl)
    numbered(sl, 5, 1, '')
    return sl


def DISCUSS():
    sl = prs.slides.add_slide(BLANK)
    header(sl, '고찰', '명령의 55%가 메모리 접근이라, 다음 단계는 메모리 접근 줄이기와 pipeline이다')
    text(sl, 0.4, 1.35, 4.6, 0.35, [[A('func.c 실행 명령 비율', 15, b=True), A('   449개', 13, '6B7280')]])
    D = [('Load (IL)', 180), ('I', 116), ('Store (S)', 66), ('R', 42), ('B', 29), ('JAL · JALR', 15), ('LUI', 1)]
    assert sum(v for _, v in D) == 449
    cd = CategoryChartData()
    cd.categories = [a for a, _ in D]
    cd.add_series('명령 수', [v for _, v in D])
    gf = sl.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, int(0.3 * IN), int(1.75 * IN), int(4.7 * IN), int(4.2 * IN), cd)
    gf.name = '명령 비율'
    ch = gf.chart
    ch.has_legend = ch.has_title = False
    ch.font.size, ch.font.name = Pt(13), KR
    ch.font.color.rgb = rgb('1F2937')
    ca, va = ch.category_axis, ch.value_axis
    ca.reverse_order = True
    ca.format.line.color.rgb = rgb('CBD5E1')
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
    sr.format.fill.fore_color.rgb = rgb('94A3B8')
    for k in (0, 2):
        f = sr.points[k].format.fill
        f.solid()
        f.fore_color.rgb = rgb('DC2626')
    box(sl, 0.4, 6.1, 4.6, 0.82, [[A('메모리 접근  180 + 66 = 246개', 15, 'DC2626', True)], [A('246 / 449 = 55%', 13, '4B5563')]], fill='FEE2E2', align='c')
    X = [5.3, 8.95]
    W = [3.55, 3.93]
    for x, w, t in zip(X, W, ('관찰한 것', '다음 단계')):
        box(sl, x, 1.35, w, 0.4, [[A(t, 14, 'FFFFFF', True)]], fill='1F2937', align='c')
    rows = [('DC2626', '메모리 접근이 절반 이상', '변수를 매번 stack에서 읽고 쓴다', '최적화 옵션으로 컴파일', '변수를 register에 두어 load · store를 줄인다'),
            ('2563EB', '가장 긴 명령이 clock 결정', 'Load는 ROM · ALU · RAM을 거친다', 'Pipeline으로 나누기', 'clock은 빨라지고, hazard 처리가 필요하다'),
            ('7C3AED', '잘못된 주소를 막지 못한다', 'misalign · stack 넘침 신호가 없다', '주소 검사 flag 추가', 'RAM 256 byte 중 144 byte까지 사용했다'),
            ('059669', '실행해 보지 않은 명령 11개', '두 프로그램은 37개 중 26개만 쓴다', '남은 명령 test 추가', 'AND · OR · XOR · SLL · SRL · SLTI · BLTU 등')]
    for k, (c, a, b, d, e) in enumerate(rows):
        y = 1.83 + k * 1.28
        for x, w, t, u, f in ((X[0], W[0], a, b, 'F8FAFC'), (X[1], W[1], d, e, 'FFFFFF')):
            box(sl, x, y, w, 1.2, '', fill=f, line='E2E8F0')
            o = 0.62 if x == X[0] else 0.2
            text(sl, x + o, y, w - o - 0.1, 1.2, [[A(t, 14.5, c if x != X[0] else None, True)], [A(u, 11.5, '4B5563')]])
        box(sl, X[0] + 0.13, y + 0.4, 0.38, 0.38, [[A(str(k + 1), 14, 'FFFFFF', True)]], fill=c, align='c', margin=0, shape=OV)
    relabel(sl)
    numbered(sl, 5, 2, '')
    return sl


cover = COVER()
AGENDA(S[1])
div = {n: DIVIDER(n) for n in range(1, 6)}
con, dis = CONCLUSION(), DISCUSS()

# ---------------------------------------------------------------- 순서 · 구역 · 연결
G = [('표지 · 목차', [cover, S[1]]), ('1 스펙', [div[1], S[2]]), ('2 메모리 할당', [div[2]] + S[3:5]), ('3 타입별 동작', [div[3]] + S[5:24]),
     ('4 func.c 동작', [div[4]] + S[24:64]), ('5 결론 · 고찰', [div[5], con, dis]), ('작업 메모 (숨김)', [S[0]])]
S[0]._element.set('show', '0')
L = prs.slides._sldIdLst
el = {s.slide_id: e for s, e in zip(prs.slides, list(L))}
order = [s for _, g in G for s in g]
assert len(order) == len(el) == len(set(s.slide_id for s in order)), (len(order), len(el))
els = [el[s.slide_id] for s in order]
for e in els:
    L.append(e)                                                     # 이미 있는 요소는 자리만 옮겨진다
P14 = 'http://schemas.microsoft.com/office/powerpoint/2010/main'
sec = next(prs.part._element.iter(f'{{{P14}}}sectionLst'))
for e in list(sec):
    sec.remove(e)
import uuid
for k, (nme, g) in enumerate(G):
    ids = ''.join(f'<p14:sldId id="{s.slide_id}"/>' for s in g)
    sec.append(etree.fromstring(f'<p14:section xmlns:p14="{P14}" name="{nme}" id="{{{str(uuid.uuid5(uuid.NAMESPACE_DNS, nme)).upper()}}}"><p14:sldIdLst>{ids}</p14:sldIdLst></p14:section>'))
for q, p in links:
    q.click_action.target_slide = div[p[1]] if isinstance(p, tuple) else {'C': con, 'D': dis}.get(p) or S[p - 1]
prs.core_properties.title = 'RV32I CPU'
prs.part.rename_slide_parts([e.get(qn('r:id')) for e in L])
prs.save(OUT)
print('저장', len(order), [n for n, g in G], [len(g) for n, g in G])
