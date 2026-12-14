# v5(현재 열려 있는 상태의 복사본) -> v6 : 3-0 전체 블록도 장 추가
import copy, re, sys, uuid
from pptx import Presentation
from pptx.oxml.ns import qn
from pptx.opc.package import Part
P = Presentation(sys.argv[1]); S = list(P.slides); E = lambda v: int(v * 914400)
GIF = '../../../04_RV32I_CPU/img/gif_1.8x/00_Overall_datapath.gif'
RID = qn('r:id')
src = S[6]; assert src.shapes[0].text_frame.text.startswith('R –')
new = P.slides.add_slide(src.slide_layout)
for x in list(new.shapes): x._element.getparent().remove(x._element)
m = {}
for r in src.part.rels.values():
    if r.reltype.endswith('/slide'): m[r.rId] = new.part.relate_to(r._target, r.reltype)
keep = {2, 3, 5, 6, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32}
for x in src.shapes:
    if x.shape_id not in keep: continue
    e = copy.deepcopy(x._element)
    for h in e.iter(qn('a:hlinkClick')): h.set(RID, m[h.get(RID)])
    if x.shape_id == 5:
        _, rid = new.part.get_or_add_image_part(GIF); e.find('.//' + qn('a:blip')).set(qn('r:embed'), rid)
        c = e.find('.//' + qn('p:cNvPr')); c.set('name', '전체 datapath'); c.set('descr', '전체 블록도, 데이터 패스별 신호선 색 구분')
    new.shapes._spTree.append(e)
X = {x.shape_id: x for x in new.shapes}

def txt(i, *t):
    p = X[i]._element.find('.//' + qn('a:p')); rs = p.findall(qn('a:r'))
    for r, s in zip(rs, t): r.find(qn('a:t')).text = s
    for r in rs[len(t):]: p.remove(r)

txt(2, '전체 블록도', re.match(r'\s*', src.shapes[0].text_frame.paragraphs[0].runs[1].text).group() + '데이터 패스별 신호선 구분')
txt(3, X[3].text_frame.paragraphs[0].runs[0].text, '모든 명령이 하나의 datapath를 공유, Control unit이 MUX 선택으로 경로를 결정')
txt(23, '3-0'); txt(31, '전체  ·  Data path')
K, G, W = '111111', '777777', 'FFFFFF'
COL = ['2563EB', 'DC2626', '0891B2', '9333EA', '15803D', 'E08600']

def cell(tc0, runs, fill=None, al='l'):
    tc = copy.deepcopy(tc0); b = tc.find(qn('a:txBody'))
    for p in b.findall(qn('a:p'))[1:]: b.remove(p)
    p0 = b.find(qn('a:p'))
    for r in p0.findall(qn('a:r'))[1:]: p0.remove(r)
    base = copy.deepcopy(p0); b.remove(p0)
    for line in runs:
        p = copy.deepcopy(base); p.find(qn('a:pPr')).set('algn', al); r0 = p.find(qn('a:r')); at = r0
        for k, (t, sz, bold, col) in enumerate(line):
            r = copy.deepcopy(r0); rp = r.find(qn('a:rPr')); rp.set('sz', str(sz)); rp.set('b', str(int(bold)))
            rp.find('.//' + qn('a:srgbClr')).set('val', col); r.find(qn('a:t')).text = t
            for f in ('a:latin', 'a:ea'): rp.find(qn(f)).set('typeface', 'Noto Sans KR')
            at.addnext(r); at = r
        p.remove(r0); b.append(p)
    pr = tc.find(qn('a:tcPr')); pr.set('marL', '64008')
    f = pr.find(qn('a:solidFill')); n = pr.find(qn('a:noFill'))
    if n is not None: pr.remove(n)
    if f is not None: pr.remove(f)
    if fill:
        f = pr.makeelement(qn('a:solidFill'), {}); c = f.makeelement(qn('a:srgbClr'), {'val': fill}); f.append(c)
        pr.find(qn('a:lnB')).addnext(f)
    return tc

def table(i, ws, head, rows, y, hh, hr):
    g = X[i]._element; tb = g.find('.//' + qn('a:tbl')); gr = tb.find(qn('a:tblGrid')); gc = gr.findall(qn('a:gridCol'))
    for c in gc[len(ws):]: gr.remove(c)
    for c, w in zip(gc, ws): c.set('w', str(E(w)))
    tr = tb.findall(qn('a:tr')); tc0 = tr[0].find(qn('a:tc')); ext = [t.find(qn('a:extLst')) for t in tr]
    for t in tr[len(rows) + 1:]: tb.remove(t)
    for k, row in enumerate([[([[(h, 1000, 1, W)]], K, 'ctr') for h in head]] + rows):
        for c in tr[k].findall(qn('a:tc')): tr[k].remove(c)
        for j, c in enumerate(row): tr[k].insert(j, cell(tc0, *c))
        tr[k].set('h', str(E(hr if k else hh)))
    X[i].left, X[i].top = E(7.55), E(y); X[i].width = E(sum(ws)); X[i].height = E(hh + hr * len(rows))

t1 = [('명령어 인출 · 분배', 'PC → Instruction memory → instr', 'Control unit, Register file, imm_Extend로 전달'),
      ('연산', 'RD1, (RD2 / imm) → ALU → alu_result', '산술 · 논리 · shift · 비교, 주소 계산'),
      ('메모리 접근', 'alu_result → daddr,  RD2 → dwdata', 'Load는 drdata 읽기, Store는 dwdata 쓰기'),
      ('Write-back', '5개 값 중 1개 → WD → rd', 'alu_result · drdata · imm · PC+imm · PC+4'),
      ('다음 PC 결정', 'PC+4 / 목적지 주소 → PC', '목적지 주소 : 분기 · JAL · JALR'),
      ('제어 신호', 'opcode · funct3 · funct7 → 제어 신호', 'MUX 선택, 쓰기 enable, ALU 연산 선택')]
table(20, (.32, 1.33, 3.78), ('', '경로', '신호 흐름'),
      [[([[(str(k + 1), 1200, 1, W)]], COL[k], 'ctr'), ([[(a, 1100, 1, COL[k] if k < 5 else 'B86E00')]],),
        ([[(b, 1050, 1, K)], [(c, 900, 0, G)]],)] for k, (a, b, c) in enumerate(t1)], 1.56, .235, .425)
for r in X[20]._element.iter(qn('a:tc')):
    if r.find('.//' + qn('a:srgbClr')).get('val') == W: r.find(qn('a:tcPr')).set('marL', '9144'); r.find(qn('a:tcPr')).set('marR', '9144')
t2 = [('ALU 입력 b', 'alu_src', '0 RD2 · 1 imm'),
      ('Write-back', 'wb_src', '0 ALU · 1 drdata · 2 imm · 3 PC+imm · 4 PC+4'),
      ('목적지 주소', 'jalr_src', '0 PC+imm · 1 (rs1+imm) & ~1'),
      ('다음 PC', 'jal_src | pc_src', '0 PC+4 · 1 목적지 주소')]
table(22, (1.1, 1.2, 3.13), ('MUX', '선택 신호', '선택 값'),
      [[([[(a, 1000, 1, K)]],), ([[(b, 1000, 1, 'B86E00')]], None, 'ctr'), ([[(t, 1000, k % 2, 'B86E00' if k % 2 else '222222') for k, t in enumerate(re.split(r'(?:(?<=· )|^)(\d)(?= )', c)) if t]],)] for a, b, c in t2], 4.98, .235, .262)
txt(6, '색상별 데이터 패스'); txt(21, 'MUX별 경로 선택'); X[21].top = E(4.72)
# clk 저장 위치
e = copy.deepcopy(X[6]._element); e.find('.//' + qn('p:cNvPr')).set('id', '40'); e.find('.//' + qn('p:cNvPr')).set('name', 'clk note')
new.shapes._spTree.append(e); X = {x.shape_id: x for x in new.shapes}; X[40].top = E(6.38); X[40].height = E(.46)
p = e.find('.//' + qn('a:p')); r = p.find(qn('a:r')); q = copy.deepcopy(p)
for pp, parts in ((p, [('clk 상승 에지 저장', 1), ('    PC, Register file, Data memory', 0)]), (q, [('Combinational', 1), ('    나머지 전체 → 명령 1개를 1 cycle에 완료', 0)])):
    r0 = pp.find(qn('a:r'))
    for t, b in parts:
        n = copy.deepcopy(r0); n.find(qn('a:rPr')).set('sz', '1050'); n.find(qn('a:rPr')).set('b', str(b)); n.find(qn('a:t')).text = t; pp.append(n)
    pp.remove(r0)
p.addnext(q)
# --- 위치 : 7번째, 구역 등록, nav '3 타입별 동작' 링크를 새 장으로
L = P.part._element.find(qn('p:sldIdLst')); ids = L.findall(qn('p:sldId')); n = ids[-1]; L.remove(n); L.insert(6, n)
old = ids[6].get('id'); sec = [z for z in P.part._element.iter('{http://schemas.microsoft.com/office/powerpoint/2010/main}sldId')]
for z in sec:
    if z.get('id') == n.get('id'): z.getparent().remove(z)
z = [z for z in sec if z.get('id') == old][0]; w = copy.deepcopy(z); w.set('id', n.get('id')); z.addprevious(w)
for s in P.slides:
    for x in s.shapes:
        if x.name == '!!nav3':
            h = x._element.find('.//' + qn('a:hlinkClick'))
            if h is not None: h.set(RID, s.part.relate_to(new.part, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide'))
# --- 목차 : 3-0 추가, 3-1~3-10 한 줄씩 이동
c = S[1]; C = {x.shape_id: x for x in c.shapes}; st = C[20].top - C[19].top
e = copy.deepcopy(C[19]._element); mx = max(C) + 1
for i in range(19, 29):
    assert C[i].text_frame.text.startswith('3-'), i
    C[i].top += st
e.find('.//' + qn('p:cNvPr')).set('id', str(mx)); e.find('.//' + qn('p:cNvPr')).set('name', 'toc 3-0')
rs = e.findall('.//' + qn('a:r')); rs[0].find(qn('a:t')).text = '3-0   '; rs[1].find(qn('a:t')).text = '전체 블록도'
e.find('.//' + qn('a:hlinkClick')).set(RID, c.part.relate_to(new.part, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide'))
C[19]._element.addprevious(e)
P.save(sys.argv[2])
