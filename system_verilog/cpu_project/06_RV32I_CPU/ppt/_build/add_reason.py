# v7 : v5 노트의 의문사항 답 반영 (33번 근거 표시, 4·33번 노트 정리 추가)
import copy, sys
from pptx import Presentation
from pptx.util import Pt
from pptx.oxml.ns import qn
P = Presentation(sys.argv[1]); S = list(P.slides); s = S[32]; X = {x.shape_id: x for x in s.shapes}
assert 'frame 생성' in X[2].text_frame.text
col = lambda i: X[i]._element.find('.//' + qn('a:rPr')).find('.//' + qn('a:srgbClr')).get('val')
def box(i, sid, name, l, t, w, h, text, c, sz, kr, bold):
    e = copy.deepcopy(X[i]._element); cn = e.find('.//' + qn('p:cNvPr')); cn.set('id', str(sid)); cn.set('name', name)
    b = e.find(qn('p:txBody')); ps = b.findall(qn('a:p'))
    for p in ps[1:]: b.remove(p)
    rs = ps[0].findall(qn('a:r'))
    for r in rs[1:]: ps[0].remove(r)
    r = rs[0]; r.find(qn('a:t')).text = text; rp = r.find(qn('a:rPr')); rp.set('sz', str(sz)); rp.set('b', str(bold)); rp.find('.//' + qn('a:srgbClr')).set('val', c)
    if kr:
        for f in ('a:latin', 'a:ea'):
            q = rp.find(qn(f))
            if q is not None: q.set('typeface', 'Noto Sans KR')
    s.shapes._spTree.append(e)
    q = [z for z in s.shapes if z.shape_id == sid][0]; q.left, q.top, q.width, q.height = map(Pt, (l, t, w, h))
m = max(X) + 1
box(40, m, '근거 제목', 346, 384, 200, 18, '명령별 근거', 'FFFFFF', 1200, 1, 1)
s.shapes[-1].text_frame.paragraphs[0]._p.get_or_add_pPr().set('algn', 'l')
rows = [(45, 'mv a0, a5', '1번째 인자는 a0로 전달 (ABI 규약), -O0는 a5 계산 후 복사'),
        (58, 'sw s0, 40(sp)', 's0는 1개, 덮어쓰기 전에 main의 기준 주소 256 보관'),
        (58, 'addi s0, sp, 48', 'bubble_sort 지역 변수의 기준 주소 설정')]
y = 405
for k, (ci, a, b) in enumerate(rows):
    box(44, m + 1 + 2 * k, f'근거 명령 {k+1}', 346, y, 312, 16, a, col(ci), 1100, 0, 1)
    box(44, m + 2 + 2 * k, f'근거 설명 {k+1}', 346, y + 15, 312, 16, b, 'E5E5E5', 1050, 1, 0); y += 35
def note(i, lines):
    tf = S[i - 1].notes_slide.notes_text_frame
    for t in ['', '[정리]'] + lines: tf.add_paragraph().text = t
note(4, ['LUTRAM은 쓰기 port가 1개. 현재 Data memory는 8 bit 배열 1개라 SW 1회에 주소 4곳을 동시에 써야 하므로 LUTRAM으로 매핑 불가, FF로 합성됨.',
         '해결 : 8 bit bank 4개로 분리하면 SW 1회에 bank마다 1곳만 쓰므로 LUTRAM 사용 가능. 같은 조건 비교에서 전체 LUT 92% 감소.',
         '조건 : word는 4의 배수, half는 2의 배수 주소로 정렬된 접근만 지원.'])
note(33, ['mv a0, a5의 이유 : 1번째 인자는 a0에 있어야 한다는 ABI 규약 때문. -O0에서는 data 주소를 a5에서 먼저 계산하므로 a0로 옮기는 명령이 필요. -O2에서는 a0에서 바로 계산하여 mv가 없음.',
          'a0 : 1번째 인자와 return 값,  a1 : 2번째 인자. 여기서는 a0 = data 주소 212, a1 = 5.',
          '정정 : x8(s0)에 있는 값은 현재 함수의 기준 주소 208. 호출한 함수(main)의 기준 주소 256은 x8이 아니라 stack의 M[200], 즉 40(sp)에 저장됨.',
          '저장하는 이유 : s0는 하나뿐이라 bubble_sort가 새 값으로 덮어씀. 복귀할 때 256을 복원해야 main이 -44(s0)로 data를 다시 찾을 수 있음.'])
P.save(sys.argv[2])
