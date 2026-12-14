# v6(사용자 추가본) -> v7 : ④ swap 복귀(4D) 파형   python3 v7.py user6.pptx media out.pptx
import sys, os, re as _r
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
R = lambda f: open(HERE + f, encoding='utf8').read()
src = R('build.py')
i, j = src.index('sldIdLst = prs.slides._sldIdLst'), src.index("BLANK = [")
src = src[:i] + 'sldIdLst = prs.slides._sldIdLst\n' + src[j:]
exec(src[:src.index("exec(open(__file__.replace('build.py', 'engine.py')")])
exec(R('engine.py'))
exec(src[src.index("MC = ('<mc"):src.index("BANDS = {1:")])
exec(src[src.index("def nm("):src.index("# overlay specs")])
s2 = R('sec2.py'); k = s2.index('def co2('); exec(s2[k:s2.index('\n\n\n', k)])
exec(R('sec3.py').replace("__file__.replace('build.py', 'wave3/') if '/' in __file__ else 'wave3/'", "HERE + 'wave3/'"))


def WAVE_SR():
    W = Wave('sr_', 'instruction 0x198 – 0x1a8 → 0x100  ·  swap 복귀 파형 (i = 2 → 3)', '④ swap 복귀',
             [('sr_ctrl.png', 2525, 686, 'ctrl', 154), ('sr_reg.png', 2527, 992, 'reg', 45),
              ('sr_stk.png', 2526, 992, 160, 44)], 650, 215.06,
             {1: (0, 3, 'teal', 'ra·s0 복원'), 2: (3, 5, 'red', 'sp 복귀 · ret'), 3: (5, 8, 'green', 'i++')},
             [('Control', 0, 'lw 2번으로 ra·s0를 읽고 sp + 48 → ret이 PC를 0x100으로 보내 i++를 이어서 한다', (0,)),
              ('Register', 552, 's0 160 → 208, sp 112 → 160으로 돌아와 bubble_sort frame 기준이 복구된다', (1,)),
              ('Memory', 99999, 'bubble frame의 arr·num·j는 그대로이고, 복귀 후 i만 2 → 3으로 바뀐다', (2,))])
    x, R_, M, C = W.x, W.reg, W.mem, W.ctrl
    W.labels((1, 2, 8, 15), BUBW)
    W.bands({1: ('M[156]→ra · M[152]→s0', 13), 2: ('sp+48 · PC → 0x100', 13), 3: ('M[184] ← 3', 13)})
    W.seg('o1', C(300), 1, 3, 1, 0, 1, 88)                  # lw 주소·데이터
    W.seg('o2', C(60), 4, 6, 2, 0, 2)                       # ret : 1a8 -> 100
    W.seg('o3', C(300), 7, 8, 3, 0, 3, 58)                  # sw i
    W.seg('r1a', R_(1), 2, 4, 1, 1, 1, val='256')
    W.seg('r1b', R_(8), 3, 5, 1, 1, 1, val='208')
    W.note('r1n', x(0.5), R_(17), 2.4, ['ra = 0x100 (256)', 's0 160 → 208'], 1, 1, 1, h=0.56, size=13)
    W.seg('r2', R_(2), 4, 6, 2, 1, 2, val='160')
    W.note('r2n', x(3.1), R_(17), 1.8, ['sp 112 → 160', 'PC = ra = 0x100'], 2, 1, 2, h=0.56, size=12)
    W.seg('r3a', R_(15), 6, 7, 3, 1, 3, val='2')
    W.seg('r3b', R_(15), 7, 8.7, 3, 1, 3, val='3')
    W.note('r3n', x(5.6), R_(17), 2.2, 'a5 : 2 → 3 (i++)', 3, 1, 3, size=14)
    for k, (a, v) in enumerate([(168, '5'), (172, '212'), (188, '0')]):
        W.seg(f'm{k}', M(a), 5, 6, 2, 2, 1, val=v)
    W.note('mn', x(1.6), M(177), 2.9, 'num · arr · j 그대로', 2, 2, 1, size=15)
    W.seg('m3a', M(184), 5, 6, 3, 2, 2, val='2')
    W.seg('m3b', M(184), 8, 8.7, 3, 2, 2, val='3')
    W.note('m3n', x(5.7), M(179), 1.7, 'i : 2 → 3', 3, 2, 2, size=16)
    W.arr('m3a_', x(5.7) + 1.7 / F3, M(180) + 10, x(8), M(184) - 6, 3, 2, 2)
    W.build()


old = list(sldIdLst)
t41 = [s.text_frame.text for s in prs.slides[40].shapes if s.has_text_frame]
assert any('0x198' in t for t in t41) and len(prs.slides[41].shapes) == 3
WAVE_SR()
new = list(sldIdLst)[len(old):]
prs.part.drop_rel(old[41].get(qn('r:id')))                  # 사용자 원본 캡처 장
sldIdLst.remove(old[41])
for k, s in enumerate(new):
    sldIdLst.remove(s)
    sldIdLst.insert(41 + k, s)
# 리포트 : swap 복귀 완료 -> 행·각주 삭제
done = 0
for sh in prs.slides[len(sldIdLst) - 1].shapes:
    if sh.has_table:
        tr = sh.table.rows[len(sh.table.rows) - 1]
        assert 'swap 복귀' in tr.cells[0].text_frame.text
        sh.height -= tr.height
        tr._tr.getparent().remove(tr._tr); done += 1
    elif sh.has_text_frame:
        for p in list(sh.text_frame.paragraphs):
            if p.text.startswith('4D'):
                p._p.getparent().remove(p._p); done += 1
            for r in p.runs:
                if '타입별 파형 9건과' in r.text:
                    r.text = '남은 것은 타입별 파형 9건'; done += 1
assert done == 3, done
prs.save(OUT)
print('saved', OUT, len(sldIdLst))
