# v5(사용자 추가본) -> v6 : ② bubble_sort 진입 파형을 재캡처본으로 교체   python3 v6.py user5.pptx media out.pptx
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


def WAVE_BS():
    W = Wave('bs_', 'instruction 0x58 – 0x9c  ·  bubble_sort 호출과 for 루프 진입 파형', '② bubble_sort 호출',
             [('bs_ctrl.png', 2525, 687, 'ctrl', 151), ('bs_reg.png', 2525, 992, 'reg', 44),
              ('bs_stk1.png', 2530, 992, 160, 47), ('bs_stk2.png', 2521, 477, 192, 12),
              ('bs_main.png', 2522, 992, 208, 44)], 563.5, 102.86,
             {1: (0, 3, 'teal', '인자 준비'), 2: (3, 4, 'purple', 'jal'), 3: (4, 8, 'red', 'frame 생성'),
              4: (8, 10, 'green', '인자 저장'), 5: (10, 12, 'blue', 'j = 0'), 6: (12, 16, 'amber', 'j < num-1 ?'),
              7: (16, 18, 'slate', 'i = 0')},
             [('Control', 0, '인자 준비 → jal → frame 생성 → 인자 저장 → j = 0 → 조건 검사 → i = 0까지 18 cycle', (0,)),
              ('Register', 480, 'a0·a1로 212·5를 넘기고 ra = 0x68 저장, sp·s0가 48 B씩 내려가 bubble frame 기준이 된다', (1,)),
              ('Bubble', 687 + 992 + 258, 'bubble frame에 ra·s0 → arr·num → j = 0 → i = 0 순서로 쌓이고 안쪽 루프로 들어간다', (2, 3)),
              ('Main', 99999, '배열의 주소(212)만 넘겼으므로 main의 data는 {5,3,1,2,4} 그대로다', (4,))],
             adj={'bs_reg.png': (1, -1), 'bs_stk1.png': (1, -1), 'bs_stk2.png': (1, 2)})
    x, R_, M, C = W.x, W.reg, W.mem, W.ctrl
    bw = {a: ('', None) for a in range(160, 208, 4)}
    bw.update({168: ('num', 'green'), 172: ('arr', 'green'), 184: ('i', 'slate'), 188: ('j', 'blue'),
               200: ('s0', 'red'), 204: ('ra', 'red')})
    W.labels((1, 2, 8, 10, 11, 14, 15), {**bw, **MAINW})
    W.bands({1: ('a0=212 · a1=5', 12), 2: ('JAL', 10), 3: ('sp-48 · ra/s0 백업', 13), 4: ('arr·num', 12),
             5: ('M[188]=0', 11), 6: ('0 < 4 → taken', 13), 7: ('M[184]=0', 11)})
    # ---- Control
    for n, a, b in ((2, 3, 5), (5, 11, 13), (6, 15, 17), (7, 17, 19)):          # PC 점프
        W.seg(f'j{n}', C(60), a, b, n, 0, n)
    for n, a, b in ((3, 5, 7), (4, 8, 10), (5, 10, 11), (7, 16, 17)):            # sw 주소·데이터
        W.seg(f's{n}', C(300), a, b, n, 0, n, 58)
    # ---- Register
    W.seg('r1a', R_(11), 2, 4, 1, 1, 1, val='5')
    W.seg('r1b', R_(10), 3, 5, 1, 1, 1, val='212')
    W.note('r1n', x(0.2), R_(17), 2.1, ['a0 = 212 (&data[0])', 'a1 = 5 (num)'], 1, 1, 1, h=0.56, size=12)
    W.seg('r2', R_(1), 4, 6, 2, 1, 2, val='104')
    W.note('r2n', x(2.2), R_(21), 2.0, 'ra = 0x68 (104)', 2, 1, 2, size=13)
    W.seg('r3a', R_(2), 5, 8, 3, 1, 3, val='160')
    W.seg('r3b', R_(8), 8, 11, 3, 1, 3, val='208')
    W.note('r3n', x(5.2), R_(17), 1.9, ['sp 208 → 160', 's0 256 → 208'], 3, 1, 3, h=0.56, size=13)
    W.seg('r6a', R_(15), 13, 14, 6, 1, 4, val='5')
    W.seg('r6b', R_(15), 14, 16, 6, 1, 4, val='4')
    W.seg('r6c', R_(14), 15, 16, 6, 1, 4, val='0')
    W.note('r6n', x(11.4), R_(17), 2.3, ['a5 = num-1 = 4', 'a4 = j = 0 → 0 < 4'], 6, 1, 4, h=0.56, size=12)
    # ---- Bubble frame
    for kk, (a, kc, val, t, w, n, c) in enumerate([
            (204, 6, '0x68', 'ra = 0x68 (복귀 주소)', 2.4, 3, 1), (200, 7, '256', 's0 = 256 (main 기준)', 2.4, 3, 1),
            (172, 9, '212', 'arr = &data[0] = 212', 2.4, 4, 2), (168, 10, '5', 'num = 5', 1.3, 4, 2),
            (188, 11, '0', 'j = 0', 1.1, 5, 3), (184, 17, '0', 'i = 0', 1.1, 7, 4)]):
        nx = x(kc) - 150 - w / F3
        W.seg(f'f{kk}', M(a), kc, kc + (1.9 if a == 184 else 3), n, 2, c, val=val)
        W.note(f'f{kk}n', nx, M(a + 1) - 25, w, t, n, 2, c, size=16 if w < 1.2 else 13)
        W.arr(f'f{kk}a', nx + w / F3, M(a + 1) + 10, x(kc), M(a) + 8, n, 2, c)
    # ---- Main frame
    for k, v in enumerate([5, 3, 1, 2, 4]):
        W.seg(f'd{k}', M(212 + 4 * k), 12, 14, 4, 3, 1, val=str(v))
    W.note('dn', x(3.2), M(221) - 10, 3.3, [[('data[ ] 변화 없음', dict(size=15))],
                                            [('아직 swap 전 · 5 3 1 2 4', dict(size=12))]], 4, 3, 1, h=0.6)
    W.note('pn', x(3.2), M(209), 3.3, 'arr = 212 → data[0]', 1, 3, 2, size=15)
    W.arr('pa', x(3.2) + 3.3 / F3, M(210) + 10, x(12), M(212), 1, 3, 2)
    W.build()


old = list(sldIdLst)
WAVE_BS()
new = list(sldIdLst)[len(old):]
for s in old[25:29]:                                 # 26 원본 캡처 + 27~29 기존 파형
    prs.part.drop_rel(s.get(qn('r:id')))
    sldIdLst.remove(s)
for k, s in enumerate(new):
    sldIdLst.remove(s)
    sldIdLst.insert(25 + k, s)
n = 0                                                # 리포트 : 파형이 1장 늘어 asm 번호 +1
for sh in prs.slides[len(sldIdLst) - 1].shapes:
    if sh.has_table:
        for row in sh.table.rows:
            for ce in row.cells:
                for p in ce.text_frame.paragraphs:
                    for r in p.runs:
                        if r.text == '40 (asm)':
                            r.text = '41 (asm)'; n += 1
assert n == 1
prs.save(OUT)
print('saved', OUT, len(sldIdLst))
