# 사용자 캡처(in10/*.png) -> 타입별 파형 1장 (wave4/<key>.png)
# 필요한 행만 모으고, 구간 밖(다른 타입) cycle 을 자르고, 글자가 없는 빈 구간만 줄인다. 글자·선 픽셀은 원본 그대로.
import numpy as np
from PIL import Image
D = __file__.rsplit('/', 1)[0] + '/' if '/' in __file__ else ''
RH, TOP, GAP = 30, 26, 14                    # 행 높이, 위쪽 번호 자리, 이름-파형 간격
# src : 파일 -> (상승 edge x 목록(마지막 = 구간 끝), 이름 오른쪽 끝 x, 그림 오른쪽 끝)
SRC = {'8_46': ([512, 847, 1181, 1515, 1849, 2182, 2516], 314, 2517), '10_41': ([506, 903, 1301, 1698, 2096, 2493], 290, 2497),
       '12_52': ([516, 797, 1079, 1361, 1643, 1923, 2205, 2487], 290, 2516), '14_42': ([545, 1010, 1476, 1942, 2406], 290, 2522),
       '14g_47': ([545, 1010, 1476, 1942, 2406], 290, 2525), '14g_49': ([547, 1012, 1478, 1944, 2408], 292, 2521),
       '16_46': ([583, 997, 1412, 1826, 2241], 292, 2521), '18_36': ([604, 1207, 1808, 2410], 292, 2521),
       '18_38': ([604, 1208, 1809, 2411], 292, 2526), '20_40': ([528, 1008, 1487, 1965, 2445], 293, 2502),
       '12_54': ([516, 797, 1079, 1361, 1643, 1923, 2205, 2487], 291, 2525), '12_56': ([516, 797, 1079, 1361, 1643, 1923, 2205, 2487], 291, 2525),
       'x_R': ([450, 803, 1154, 1506, 1859, 2210, 2545], 313, 2546), 'x_I': ([450, 873, 1295, 1718, 2139, 2545], 313, 2546),
       'x_IL': ([450, 752, 1053, 1355, 1658, 1959, 2261, 2545], 313, 2546),
       '22_lui': ([476, 770, 1062, 1355, 1649, 1941, 2234], 292, 2519), '24_43': ([485, 882, 1280, 1677, 2075, 2472], 293, 2525),
       'x_AUIPC': ([450, 873, 1295, 1718, 2139, 2545], 313, 2546),
       '20_42': ([528, 1008, 1487, 1965, 2445], 292, 2522)}
# 행 : (표시 이름, 파일, 이름 y, 파형 y)
R = {
 'R': [('clk', '8_46', 46, 46), ('alu_config', '8_46', 196, 196), ('rs1', '8_46', 526, 526), ('rs2', '8_46', 556, 556),
       ('alu_src', '8_46', 406, 406), ('alu_0', '8_46', 646, 646), ('alu_1', '8_46', 676, 676), ('alu_result', '8_46', 706, 706), ('write_en', '8_46', 256, 256),
       ('rd', '8_46', 496, 496), ('x15', 'x_R', 405, 405)],
 'I': [('clk', '10_41', 62, 62), ('alu_config', '10_41', 572, 572), ('rs1', '10_41', 720, 720), ('alu_src', '10_41', 452, 452),
       ('alu_0', '10_41', 840, 840), ('imm_extend', '10_41', 242, 242), ('wb_src', '10_41', 482, 482), ('write_en', '10_41', 332, 332),
       ('rd', '10_41', 690, 690), ('x15', 'x_I', 405, 405)],
 'IL': [('clk', '12_52', 77, 78), ('mem_control', '12_52', 617, 630), ('daddr', '12_52', 675, 688)]
       + [(f'm{16 + k}', '12_54', 15 + 30 * k, 15 + 30 * k) for k in range(4)] + [(f'm{252 + k}', '12_56', 18 + 30 * k, 18 + 30 * k) for k in range(4)]
       + [('drdata', '12_52', 735, 748), ('write_en', '12_52', 347, 357), ('rd', '12_52', 795, 808), ('x15', 'x_IL', 375, 375)],
 'S': [('clk', '14_42', 96, 96), ('mem_control', '14_42', 636, 636), ('daddr', '14_42', 694, 694), ('dwdata', '14_42', 724, 724), ('dwe', '14_42', 336, 336)]
      + [(f'm{k}', '14g_49', 45 + 30 * k, 45 + 30 * k) for k in range(4)] + [(f'm{252 + k}', '14g_47', 12 + 30 * k, 12 + 30 * k) for k in range(4)],
 'B': [('clk', '16_46', 89, 89), ('pc', '16_46', 209, 209), ('alu_config', '16_46', 599, 599), ('rs1', '16_46', 837, 837), ('rs2', '16_46', 867, 867), ('alu_0', '16_46', 957, 957), ('alu_1', '16_46', 987, 987),
       ('branch', '16_46', 389, 389), ('b_taken', '16_46', 1047, 1047), ('imm_extend', '16_46', 269, 269)],
 'JAL': [('clk', '18_36', 96, 96), ('pc', '18_36', 216, 216), ('opcode', '18_36', 576, 576), ('imm_extend', '18_36', 276, 276), ('jal_src', '18_36', 456, 456),
         ('wb_src', '18_36', 516, 516), ('rd', '18_36', 814, 814), ('WD', '18_36', 904, 904), ('x1', '18_38', 74, 90)],
 'JALR': [('clk', '20_40', 46, 47), ('pc', '20_40', 166, 171), ('opcode', '20_40', 526, 538), ('x9', '20_42', 314, 314), ('x18', '20_42', 584, 584),
          ('jalr_src', '20_40', 376, 388), ('wb_src', '20_40', 466, 478), ('rd', '20_40', 674, 686), ('WD', '20_40', 764, 776), ('x1', '20_42', 74, 74)],
 'LUI': [('clk', '22_lui', 47, 47), ('opcode', '22_lui', 527, 527), ('rs1', '22_lui', 707, 707), ('imm_extend', '22_lui', 227, 227), ('alu_src', '22_lui', 437, 437),
         ('wb_src', '22_lui', 467, 467), ('write_en', '22_lui', 317, 317), ('rd', '22_lui', 677, 677), ('x15', '22_lui', 857, 857)],
 'AUIPC': [('clk', '24_43', 46, 46), ('pc', '24_43', 166, 166), ('opcode', '24_43', 526, 526), ('imm_extend', '24_43', 226, 226), ('wb_src', '24_43', 466, 466),
           ('WD', '24_43', 766, 766), ('write_en', '24_43', 316, 316), ('rd', '24_43', 676, 676), ('x15', 'x_AUIPC', 405, 405)]}
BITS = {'clk', 'alu_src', 'write_en', 'dwe', 'branch', 'b_taken', 'jal_src', 'jalr_src'}
STUB = {'B': 110, 'JAL': 180, 'JALR': 190, 'LUI': 190}   # 다음 cycle 의 pc 만 덧붙임
IM = {}


def im(f):
    if f not in IM:
        IM[f] = np.array(Image.open(D + f'in10/{f}.png').convert('RGB')).astype(np.uint8)
    return IM[f]


def runs(mask, gap):
    xs = np.flatnonzero(mask)
    if not len(xs):
        return []
    sp = np.flatnonzero(np.diff(xs) > gap)
    return list(zip(xs[np.r_[0, sp + 1]], xs[np.r_[sp, len(xs) - 1]] + 1))


def name_px(f, y, gap=7):
    a = im(f)[max(0, y - 14):y + 14, :SRC[f][1]]
    if y < 14:
        a = np.vstack([np.zeros((14 - y, a.shape[1], 3), np.uint8), a])
    if f == '12_54':                                   # 선택(하늘색 배경) 상태로 캡처된 이름 -> 배경 반전
        a = np.stack([a[:, :, 0] * 0, 255 - a[:, :, 1], 255 - a[:, :, 2]], axis=2)
        a[:5] = 0
        a[24:] = 0
    r = runs(a[3:26].max(axis=(0, 2)) > 90, gap)
    x0, x1 = r[-1]
    if f == '12_54':
        x0 = 111
    return a[:, x0:x1]


def band(f, y):
    a = im(f)
    b = np.zeros((28, a.shape[1], 3), np.uint8)
    for k in range(28):
        if 0 <= y - 14 + k < a.shape[0]:
            b[k] = a[y - 14 + k]
    return b


def compose(key, aspect=12.63 / 3.15):
    # aspect = 슬라이드 안 파형 자리의 가로 / 세로
    rows, stub = R[key], STUB.get(key, 0)
    ncy = len(SRC[rows[0][1]][0]) - 1
    names = [name_px(f, yn, 9 if lab[1:].isdigit() else 7) for lab, f, yn, _ in rows]
    nw = max(n.shape[1] for n in names) + 12
    H = TOP + RH * len(rows) + 4
    cw = int((H * aspect - nw - GAP - stub - 4) / ncy) // 2 * 2
    X0 = nw + GAP
    W = X0 + cw * ncy + stub + 4
    out = np.zeros((H, W, 3), np.uint8)
    cells = {}
    for i, ((lab, f, yn, yw), n) in enumerate(zip(rows, names)):
        y = TOP + RH * i
        out[y:y + n.shape[0], nw - n.shape[1]:nw] = np.maximum(out[y:y + n.shape[0], nw - n.shape[1]:nw], n)
        E, _, xr = SRC[f]
        b = band(f, yw)
        if lab in BITS:
            half = [(E[k] + (E[k + 1] - E[k]) * h / 2, X0 + cw * k + cw // 2 * h, h) for k in range(ncy) for h in (0, 1)]
            for j, (sx, tx, h) in enumerate(half):
                flat = b[:, int(sx) + 30]
                out[y:y + 28, tx:tx + cw // 2] = flat[:, None]
                if j:                                     # edge 픽셀 : 원본에서 경계 위치를 찾아 옮김
                    s = int(round(sx))
                    best = max(range(s - 3, s + 4), key=lambda q: int(b[5:23, q].max(axis=1).astype(int).sum()))
                    if b[5:23, best].max(axis=1).astype(int).mean() > 90:
                        out[y:y + 28, tx] = b[:, best]
            continue
        inner = b[8:20].max(axis=(0, 2)) > 90              # 글자가 놓이는 가운데 줄
        def is_tr(x):
            return bool((b[5:8, x - 4:x + 5].max(axis=2) > 90).any() and (b[21:24, x - 4:x + 5].max(axis=2) > 90).any())
        tr = [0] + [k for k in range(1, ncy) if is_tr(E[k])] + [ncy]
        C = [(a, c) for a, c in zip(tr, tr[1:])]
        if stub and lab == ('x15' if key == 'LUI' else 'pc'):
            C.append((ncy, None))
        for a, c in C:
            A = X0 + cw * a
            Z = X0 + cw * c if c is not None else A + stub
            s0, s1 = E[a], E[c] if c is not None else xr
            lo = s0 + 8 if a or is_tr(E[0]) else 452          # 창 밖에서 시작한 셀은 왼쪽 끝까지 글자를 찾음
            hi = s1 - 8 if c is not None and (c < ncy or is_tr(E[ncy] if E[ncy] < xr - 4 else xr - 5)) else xr - 2
            m = inner.copy(); m[:lo] = False; m[hi:] = False
            if a == 0:
                m[max(0, E[0] - 4):E[0] + 5] = False           # cursor 점선
            if key == 'I':
                m[2485:] = False
            r = runs(m, 24)
            assert len(r) == 1, (key, lab, a, c, r)
            t0, t1 = r[0][0] - 1, r[0][1] + 1
            fx = s0 + 12 if s0 + 12 < t0 - 2 else t1 + 6
            out[y:y + 28, A:Z] = b[:, fx][:, None]
            if a:
                e = max(range(E[a] - 3, E[a] + 4), key=lambda q: int(b[13:15, q].max(axis=1).astype(int).sum()))
                out[y:y + 28, A - 4:A + 5] = b[:, e - 4:e + 5]
            w = t1 - t0
            # 값은 cycle 마다 가운데에 표시 (여러 cycle 이 이어지는 셀은 같은 값을 반복, 경계 표시는 원본대로 바뀔 때만)
            parts = [(A + cw * q, A + cw * (q + 1), a + q) for q in range(c - a)] if c is not None else [(A, Z, a)]
            for pa, pz, q in parts:
                mid = (pa + pz) // 2
                assert w < pz - pa - 8, (key, lab, w, pz - pa)
                out[y + 4:y + 24, mid - w // 2:mid - w // 2 + w] = b[4:24, t0:t1]
                cells[(lab, q)] = (mid - w // 2, mid - w // 2 + w, pa, pz)
    Image.fromarray(out).save(D + f'wave4/{key}.png')
    return dict(W=W, H=H, X0=X0, cw=cw, ncy=ncy, cells=cells, y={r[0]: TOP + RH * i for i, r in enumerate(rows)}, stub=stub, nrow=len(rows))


if __name__ == '__main__':
    for k in R:
        m = compose(k)
        print(k, m['W'], m['H'], 'cw', m['cw'], {a: b for a, b in m['cells'].items() if 0})
