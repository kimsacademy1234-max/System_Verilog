# v7 -> v8 : 타입별 C code simulation 9장 + 리포트를 새 type_test 결과로 교체   python3 v8.py user7.pptx media out.pptx
import os
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
s = open(HERE + 'type_slides.py', encoding='utf8').read()
exec(s[:s.index('old = list(sldIdLst)')])
txt = lambda k: ' '.join(x.text_frame.text for x in prs.slides[k].shapes if x.has_text_frame)
N = len(sldIdLst)
for k, t in enumerate(T):
    assert t['title2'] in txt(2 * k + 2), k
    assert not [x for x in prs.slides[2 * k + 2].shapes if x.shape_type == 13], ('사용자 그림 있음', 2 * k + 3)
assert '누락 자료 리포트' in txt(N - 1)
FIRST = 7                                            # 앞에 4장 추가
old = list(sldIdLst)
for t in T:
    slide_case(t)
REPORT5()
new = list(sldIdLst)[N:]
for o, n in zip([old[2 * k + 2] for k in range(len(T))] + [old[-1]], new):
    sldIdLst.remove(n)
    sldIdLst.replace(o, n)
    prs.part.drop_rel(o.get(qn('r:id')))
exec(open(HERE + 'front.py', encoding='utf8').read())
prs.save(OUT)
print('saved', OUT, len(sldIdLst))
