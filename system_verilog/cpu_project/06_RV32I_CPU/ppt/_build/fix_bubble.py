# 캡처 속 Verdi 그룹 이름 BUBLLE STACK -> BUBBLE STACK (4번째 글자만 B 로)   python3 fix_bubble.py in.pptx out.pptx
import sys, zipfile, io
import numpy as np
from PIL import Image
G = np.array([0, 255, 0])
zi = zipfile.ZipFile(sys.argv[1]); zo = zipfile.ZipFile(sys.argv[2], 'w', zipfile.ZIP_DEFLATED)
for it in zi.infolist():
    d = zi.read(it.filename)
    if it.filename.startswith('ppt/media/') and it.filename.endswith('.png'):
        im = Image.open(io.BytesIO(d)); a = np.array(im.convert('RGB')); top = a[:40]
        isg = lambda z: (z[..., 1] > 200) & (z[..., 0] < 60) & (z[..., 2] < 60)
        gr = isg(top[:, 200:280]).mean(axis=1) > 0.95
        ys = np.flatnonzero(gr)
        if len(ys) >= 15:
            y0, y1 = ys[0], ys[-1] + 1
            ink = (~isg(a[y0 + 1:y1 - 1, 36:280])).any(axis=0)
            xs = np.flatnonzero(ink) + 36
            g = np.split(xs, np.flatnonzero(np.diff(xs) > 1) + 1)
            g = [(q[0], q[-1] + 1) for q in g]
            if len(g) == 11 and g[6][0] - g[5][1] > 9:                                            # BUBLLE STACK 만 11글자 (MAIN·SWAP STACK 은 9)
                (b0, b1), (l0, l1) = g[2], g[3]
                cell = a[y0:y1, b0:b1].copy()
                a[y0:y1, l0:l1] = a[y0:y1, 270:271]
                a[y0:y1, l0 - 1:l0 - 1 + b1 - b0] = cell
                assert l0 + b1 - b0 < g[4][0], g
                f = io.BytesIO(); Image.fromarray(a).save(f, 'PNG'); d = f.getvalue(); print(it.filename, '수정')
    zo.writestr(it, d)
zo.close()
