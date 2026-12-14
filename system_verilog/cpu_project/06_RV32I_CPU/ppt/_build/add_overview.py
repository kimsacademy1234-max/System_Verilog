# RV32I_발표_정안성_v2 -> v3 : 목적·개요 장 추가, 3번 BRAM 제거 + LUT 근거, 문장 종결/의문문 정리, 쪽 번호 필드 복구
import copy, re, sys, uuid
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
P = Presentation(sys.argv[1]); S = list(P.slides); E = lambda v: int(Inches(v))
by = lambda s: {x.shape_id: x for x in s.shapes}
nm = lambda s: {x.name: x for x in s.shapes}


def paras(body, rows):
    """서식은 기존 단락별 run 에서 이어받고 글자만 교체. rows : [[글자, ...run], ...]"""
    ps = body.findall(qn('a:p'))
    for k, row in enumerate(rows):
        if k >= len(ps):
            q = copy.deepcopy(ps[-1]); ps[-1].addnext(q); ps.append(q)
        rs = ps[k].findall(qn('a:r'))
        for j, t in enumerate(row):
            if j >= len(rs): q = copy.deepcopy(rs[-1]); rs[-1].addnext(q); rs.append(q)
            rs[j].find(qn('a:t')).text = t
        for r in rs[len(row):]: ps[k].remove(r)
    for p in ps[len(rows):]: body.remove(p)


def walk(shapes):
    for x in shapes:
        if x.shape_type == 6: yield from walk(x.shapes)
        elif x.has_text_frame: yield x._element.txBody
        elif getattr(x, 'has_table', False) and x.has_table:
            for r in x.table.rows:
                for c in r.cells: yield c._tc.txBody


def rep(i, a, b, n=None):
    k = 0
    for body in walk(S[i - 1].shapes):
        for t in body.iter(qn('a:t')):
            if a in (t.text or ''): t.text = t.text.replace(a, b); k += 1
    assert k and (n is None or k == n), (i, a, k)


# ---------------------------------------------------------------- 4 메모리 배치
x = by(S[3]); T = lambda q, *rows: paras(x[q]._element.txBody, rows)
T(61, ['고정 영역의 하위 주소 배치 근거'])
T(62, ['reset PC 0x0 → 첫 명령은 최하위 주소'], ['변수 주소는 link 단계에서 상수로 확정'], ['→ 가변 영역보다 낮은 주소에 배치'])
T(66, ['Stack · Heap 대향 배치 근거'])
T(67, ['pointer 참조 영역은 실행 중 이동 불가'], ['→ 경계 고정 시 한쪽 공간이 먼저 부족'])
T(68, ['경계 고정']); T(73, ['빈 공간 공유']); T(72, ['여유 공간 사용 불가']); T(77, ['전체 공간 사용'])
T(81, ['Stack의 상위 주소 시작 근거'])
T(82, ['하향 구조\t', 'Heap은 시작 주소 고정, 상향 확장'], ['\t', '→ Stack은 반대인 하향 확장'],
  ['상위 시작\t', '시작점보다 높은 주소는 사용 불가'], ['\t', '→ RAM 최상위 주소에서 시작'])
rep(4, 'Stack은 아래로, Heap은 위로', 'Stack 하향 확장, Heap 상향 확장', 1); rep(4, '남은 공간을 함께 사용', '빈 공간 공유', 1)
rep(4, '함수를 호출할 때마다 frame 하나씩 쌓임', '함수 호출마다 frame 1개 추가', 1)
rep(4, '값이 바뀌지 않아 ROM에 둘 수 있음', '변경되지 않는 값, ROM 배치 가능', 1)

# ---------------------------------------------------------------- 3 스펙 : BRAM 제거, LUT 근거
s = S[2]; x = by(s)
tb = x[24]._element.find('.//' + qn('a:tbl')); base = copy.deepcopy(x[24]._element)
rows = tb.findall(qn('a:tr'))
for r in (rows[4], rows[5]): tb.remove(r)
x[24].height = sum(int(r.get('h')) for r in tb.findall(qn('a:tr')))
rep(3, '합성하면 생기는 메모리', '메모리 합성 결과', 1)
for q in (25, 26): x[q]._element.getparent().remove(x[q]._element)
Y = 4.32
def clone(src, sid, name, left, top, w=None, h=None):
    e = copy.deepcopy(src); e.find('.//' + qn('p:cNvPr')).set('id', str(sid)); e.find('.//' + qn('p:cNvPr')).set('name', name)
    s.shapes._spTree.append(e); q = by(s)[sid]; q.left, q.top = E(left), E(top)
    if w: q.width = E(w)
    if h: q.height = E(h)
    return q
paras(clone(x[22]._element, 40, 'LUT title', 5.55, Y)._element.txBody, [['Data memory LUT 증가 근거', '    FF 개수는 동일, FF를 선택하는 회로가 LUT 사용']])
clone(x[23]._element, 41, 'LUT rule', 5.55, Y + 0.37)
t = clone(base, 42, 'LUT table', 5.55, Y + 0.46); tbl = t._element.find('.//' + qn('a:tbl')); R = tbl.findall(qn('a:tr'))
for r in R[4:]: tbl.remove(r)
g = tbl.find(qn('a:tblGrid')); gc = g.findall(qn('a:gridCol')); n = copy.deepcopy(gc[-1]); gc[-1].addnext(n)
for c, w in zip(g.findall(qn('a:gridCol')), (1.25, 2.75, 1.55, 1.83)):
    c.set('w', str(E(w)))
    for e in c.findall(qn('a:extLst')): c.remove(e)
plain = copy.deepcopy(R[1]); hot = copy.deepcopy(R[3])
def mk(proto, cells, h):
    r = copy.deepcopy(proto); r.set('h', str(E(h)))
    for e in r.findall(qn('a:extLst')): r.remove(e)
    tc = r.findall(qn('a:tc')); q = copy.deepcopy(tc[1]); tc[1].addnext(q)
    for c, v in zip(r.findall(qn('a:tc')), cells):
        if v: paras(c.find(qn('a:txBody')), [[v]])
    return r
out = [mk(R[0], ['', '역할', '1 byte 접근', '4 byte 접근 (현재)'], 0.34),
       mk(plain, ['저장', 'FF에 2,048 bit 저장', 'FF 2,048개', 'FF 2,048개'], 0.4),
       mk(hot, ['읽기 MUX', '256 byte 중 1 byte 선택', 'LUT 544개', 'LUT 2,217개'], 0.4),
       mk(hot, ['쓰기 선택', 'byte마다 주소 비교 · data 선택', 'LUT 264개', 'LUT 5,761개'], 0.4)]
for r in R[:4]: tbl.remove(r)
for r in out: tbl.append(r)
for r in out[1:]:                                            # 역할 열은 일반 글자
    for j, tc in enumerate(r.findall(qn('a:tc'))):
        for rp in tc.iter(qn('a:rPr')):
            rp.set('sz', '1200')
            c = rp.find(qn('a:solidFill')).find(qn('a:srgbClr'))
            if j == 1: rp.set('b', '0')
            c.set('val', 'DC2626' if j == 3 and r is not out[1] else '222222' if j == 1 else '000000')
t.width, t.height = E(7.38), E(1.54)
q = clone(x[20]._element, 43, 'LUT note', 5.55, Y + 2.06, 7.38, 0.5)
paras(q._element.txBody, [['SW 1회에 주소 4곳 동시 쓰기 → RAM 합성 불가, FF로 분해 (Vivado : RAM has multiple writes)'], ['회로별 단독 합성 결과, 전체 합성에서는 10,669개']])
for p in q.text_frame.paragraphs: p.alignment = PP_ALIGN.LEFT

# ---------------------------------------------------------------- 문장 정리 : 의문문 · 서술형
for i in range(31, 63):
    for body in walk(S[i - 1].shapes):
        for u in body.iter(qn('a:t')):
            if u.text: u.text = re.sub(r' \? 아님', ' 거짓', u.text); u.text = re.sub(r' \?(?=\s*$)', '', u.text)
for i, a, b in [(64, '합성하면 Data memory가 LUT의 93% 차지, byte bank로 나누면', '합성 시 Data memory가 LUT의 93% 차지, byte bank 분리 후'),
                (65, '합성이 중간에 멈춤', '합성 중단'), (65, 'ROM이 빈 채로 합성', 'ROM 초기값 누락'), (65, 'TOP을 합성하면 회로가 사라짐', 'TOP 단독 합성 시 회로 삭제'),
                (65, '쓰이지 않는 회로로 판단해 삭제', '미사용 회로로 판단'), (65, '명령 해석은 읽은 뒤에', '명령 해석은 읽기 이후 수행'), (65, '`ifndef SYNTHESIS로 감싸기', '`ifndef SYNTHESIS 적용'),
                (65, 'clock을 50 MHz로 낮추기', 'clock 50 MHz로 변경'), (65, 'bank로 나눠도 14.2 ns', 'bank 분리 후 14.2 ns'), (65, 'Single-cycle 구조 그대로', 'Single-cycle 구조 유지'),
                (65, 'SoC로 올리기 전에 고칠 점', 'SoC 확장 전 수정 사항'), (65, '고친 결과', '수정 결과'), (65, 'byte bank 4개로 나누면', 'byte bank 4개로 분리해'),
                (66, '합성하면 14.8 ns', '합성 결과 14.8 ns'), (66, '잘못된 주소를 막지 못함', '잘못된 주소 검출 불가'), (66, 'stack 넘침 신호 없음', 'stack overflow 신호 없음'),
                (66, '실행해 보지 않은 명령 11개', '미실행 명령 11개'), (66, 'Pipeline으로 나누기', 'Pipeline 적용'),
                (71, '명령 하나로 닿는 거리', '명령 1개의 접근 범위'), (71, '닿는 거리', '접근 범위'), (71, '범위를 넘으면', '범위 초과 시'),
                (71, 'rs1에 든 주소가 어디든 그 앞뒤 2 KiB', 'rs1 주소 기준 앞뒤 2 KiB'), (71, 'B 하나로 어디든 이동 가능', 'B 명령 1개로 전체 이동 가능'), (71, '그보다 멀면', '범위 초과 시'),
                (73, '잘못 구현하면 드러나는 곳', '구현 오류 검출 위치'), (73, '양수 끝에서 1 더하면 음수 끝', '양수 최댓값 + 1 = 음수 최솟값')]:
    rep(i, a, b)

# ---------------------------------------------------------------- 새 장 : 1-1 목적과 개요
K, G1, INK = '000000', '6B6B6B', '222222'
src = S[2]; N = P.slides.add_slide(src.slide_layout)
for q in list(N.shapes): q._element.getparent().remove(q._element)
for q in src.shapes:
    if q.name.startswith('!!nav') or q.shape_id == 10:
        e = copy.deepcopy(q._element)
        for hl in list(e.iter(qn('a:hlinkClick'))): hl.getparent().remove(hl)
        N.shapes._spTree.append(e)
tr = [e for e in src._element if e.tag.endswith('AlternateContent') or e.tag.endswith('transition')]
for e in tr: N._element.append(copy.deepcopy(e))
def text(x0, y, w, h, rows, al='l', anc='ctr', fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, name=None):
    q = N.shapes.add_shape(shape, E(x0), E(y), E(w), E(h)); q.shadow.inherit = False
    if fill: q.fill.solid(); q.fill.fore_color.rgb = RGBColor.from_string(fill)
    else: q.fill.background()
    if line: q.line.color.rgb = RGBColor.from_string(line); q.line.width = Pt(1)
    else: q.line.fill.background()
    f = q.text_frame; f.word_wrap = True; f.margin_left = f.margin_right = f.margin_top = f.margin_bottom = 0
    f.vertical_anchor = {'ctr': MSO_ANCHOR.MIDDLE, 't': MSO_ANCHOR.TOP}[anc]
    for k, row in enumerate(rows):
        p = f.paragraphs[0] if k == 0 else f.add_paragraph(); p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER}[al]
        for s0, sz, c, b in row:
            r = p.add_run(); r.text = s0; r.font.size = Pt(sz); r.font.bold = b; r.font.color.rgb = RGBColor.from_string(c); r.font.name = 'Noto Sans KR'
            rp = r._r.get_or_add_rPr(); ea = rp.makeelement(qn('a:ea'), {'typeface': 'Noto Sans KR'}); rp.find(qn('a:latin')).addnext(ea)
    return q
def H(x0, y, w, a, b=''):
    text(x0, y, w, 0.34, [[(a, 16, K, True)] + ([('    ' + b, 12, G1, False)] if b else [])]); text(x0, y + 0.37, w, 0.012, [], fill=K)
H(0.4, 1.0, 12.53, '설계 목적')
text(0.4, 1.5, 12.53, 0.5, [[('RV32I 명령을 1 cycle에 1개씩 실행하는 CPU 설계, C 프로그램 실행으로 동작 검증', 22, K, True)]])
text(0.4, 2.0, 12.53, 0.34, [[('이후 주변장치를 연결하는 SoC의 CPU core로 사용', 14, G1, False)]])
H(0.4, 2.62, 12.53, '프로젝트 개요', 'C code 작성부터 파형 검증까지의 과정')
flow = [('C code', 'type_test.c · func.c'), ('Compile', 'riscv64-unknown-elf-gcc'), ('Instruction memory', '기계어를 ROM에 저장'), ('RV32I CPU', 'SystemVerilog RTL'), ('검증', 'VCS 자동 비교 · Verdi 파형')]
w, gap = 2.17, 0.42
for k, (a, b) in enumerate(flow):
    X = 0.4 + k * (w + gap); on = k == 3
    text(X, 3.16, w, 1.05, [[(a, 14, 'FFFFFF' if on else K, True)], [(b, 11.5, 'D9D9D9' if on else G1, False)]], al='c', fill=K if on else 'F3F3F3')
    if k < 4:
        c = N.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(X + w + 0.06), E(3.685), E(X + w + gap - 0.06), E(3.685)); c.line.color.rgb = RGBColor.from_string(K); c.line.width = Pt(1.75)
        ln = c.line._get_or_add_ln(); ln.append(ln.makeelement(qn('a:tailEnd'), {'type': 'triangle'}))
W = 4.0
for k, (a, big, sub, l1, l2) in enumerate([('설계 범위', '37개', '구현 명령', 'Control unit · Datapath · Register file', 'Instruction memory와 Data memory 분리'),
                                          ('검증 범위', '2종', 'C 프로그램', 'type_test.c : 명령어 타입별 경계값', 'func.c : bubble sort 전체 실행, 449 cycle'),
                                          ('합성 평가', '11,492', 'LUT', 'Basys3 (XC7A35T) · Vivado 2020.2', 'Critical path 14.8 ns, 합성 직후 추정값')]):
    X = 0.4 + k * (W + 0.265); H(X, 4.5, W, a)
    text(X, 4.98, W, 0.72, [[(big, 30, K, True), ('   ' + sub, 14, INK, True)]])
    text(X, 5.74, W, 0.66, [[(l1, 13, INK, False)], [(l2, 13, INK, False)]], anc='t')
# 번호 : 새 장을 3쪽으로
L = P.slides._sldIdLst; ids = list(L); e = ids[-1]; L.remove(e); L.insert(2, e); S.insert(2, N)
used = set()
for k, q in enumerate(N.shapes): q._element.find('.//' + qn('p:cNvPr')).set('id', str(k + 2))
n = nm(N); a = {q.shape_id: q for q in N.shapes}
title = [q for q in N.shapes if q.name == 'Rectangle 9' and q.top < E(0.5)][0]
def number(s, t, wide):                                        # 4-2 식 번호 칸 폭은 다른 장과 같게
    d = nm(s); paras(d['!!navno']._element.txBody, [[t]]); d['!!navno'].width = E(0.78)
number(N, '1-1', 1); paras(title._element.txBody, [['목적과 개요']]); title.left, title.width = E(1.18), E(11.75)
number(S[3], '1-2', 1); q = by(S[3])[10]; q.left, q.width = E(1.18), E(11.75)
for q, dst in ((n[f'!!nav{c}'], nm(src)[f'!!nav{c}'].click_action.target_slide) for c in '2345A'): q.click_action.target_slide = dst
# 모든 장 : 1번 목차 이름 · 링크, 쪽 번호 필드
for k, s in enumerate(S, 1):
    d = nm(s)
    if '!!nav1' in d:
        paras(d['!!nav1']._element.txBody, [['1  개요 · 스펙']]); d['!!nav1'].click_action.target_slide = N
    if '!!navpage' in d:
        p = d['!!navpage']._element.txBody.find(qn('a:p')); end = p.find(qn('a:endParaRPr'))
        old = p.find(qn('a:r')) if p.find(qn('a:r')) is not None else p.find(qn('a:fld')); rp0 = old.find(qn('a:rPr')); fmt = copy.deepcopy(rp0 if rp0 is not None and len(rp0) else end); fmt.tag = qn('a:rPr')
        f = p.makeelement(qn('a:fld'), {'id': '{' + str(uuid.uuid4()).upper() + '}', 'type': 'slidenum'}); f.append(fmt)
        u = f.makeelement(qn('a:t'), {}); u.text = str(k); f.append(u); old.addnext(f); p.remove(old)
# 구역
P14 = '{http://schemas.microsoft.com/office/powerpoint/2010/main}'
for c in P.part._element.iter(P14 + 'section'):
    l = c.find(P14 + 'sldIdLst')
    for z in list(l):
        if z.get('id') == str(N.slide_id): l.remove(z)
for c in P.part._element.iter(P14 + 'section'):
    if c.get('name').startswith('1 '):
        c.set('name', '1 개요 · 스펙'); z = c.makeelement(P14 + 'sldId', {'id': str(N.slide_id)}); c.find(P14 + 'sldIdLst').insert(0, z)
# 목차
s = S[1]; x = by(s); one = [q for q in s.shapes if q.has_text_frame and q.text_frame.text == '사양 · 합성된 메모리'][0]
ref = [q for q in s.shapes if q.has_text_frame and q.text_frame.text.startswith('5-1')][0]
hd = [q for q in s.shapes if q.has_text_frame and q.text_frame.text == 'RV32I CPU 스펙'][0]; paras(hd._element.txBody, [['개요와 스펙']])
def sub(a, b, left, top, dst):
    e = copy.deepcopy(ref._element); ref._element.addnext(e); i = max(q.shape_id for q in s.shapes) + 1
    e.nvSpPr.cNvPr.set('id', str(i)); e.nvSpPr.cNvPr.set('name', f'Rectangle {i - 1}'); q = by(s)[i]; paras(e.txBody, [[a + '   ', b]]); q.left, q.top = left, E(top); q.click_action.target_slide = dst
sub('1-1', '목적과 개요', one.left, 3.6, N); sub('1-2', 'CPU 스펙', one.left, 3.89, S[3]); one._element.getparent().remove(one._element)
last = [q for q in s.shapes if q.has_text_frame and q.text_frame.text.startswith('A-6')][0]
if not any(q.has_text_frame and q.text_frame.text.startswith('A-7') for q in s.shapes): sub('A-7', '초기값 적재', last.left, last.top / 914400 + 0.29, S[-1])
for q in s.shapes:
    if q.left is not None and abs(q.left + q.width / 2 - (one.left + one.width / 2)) < 9144 * 3 and E(1.8) < q.top < E(3.4): q.click_action.target_slide = N
P.save(sys.argv[2]); print(len(P.slides))
