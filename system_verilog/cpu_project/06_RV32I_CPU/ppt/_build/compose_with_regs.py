"""Re-compose R, I, IL, S, B Verdi waveforms with missing rs1/rs2 register rows
using original Verdi border/name pixels from `14_45.png` and exact Verdi hex
value glyphs copied from `alu_0`/`alu_1` (`8_46.png`) and `dwdata` (`14_42.png`).
"""
import os
import sys
import json
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import compose as base

OUT_DIR = os.path.join(HERE, "wave4_reg")
os.makedirs(OUT_DIR, exist_ok=True)

R_EXT = {
    "R": [
        ("clk", "8_46", 46, 46),
        ("alu_config", "8_46", 196, 196),
        ("rs1", "8_46", 526, 526),
        ("rs2", "8_46", 556, 556),
        ("x13", "14_45", 463, 463),
        ("x14", "14_45", 493, 493),
        ("x12", "14_45", 433, 433),
        ("x11", "14_45", 403, 403),
        ("alu_src", "8_46", 406, 406),
        ("alu_0", "8_46", 646, 646),
        ("alu_1", "8_46", 676, 676),
        ("alu_result", "8_46", 706, 706),
        ("write_en", "8_46", 256, 256),
        ("rd", "8_46", 496, 496),
        ("x15", "x_R", 405, 405),
    ],
    "I": [
        ("clk", "10_41", 62, 62),
        ("alu_config", "10_41", 572, 572),
        ("rs1", "10_41", 720, 720),
        ("x10", "14_45", 373, 373),
        ("x14", "14_45", 493, 493),
        ("alu_src", "10_41", 452, 452),
        ("alu_0", "10_41", 840, 840),
        ("imm_extend", "10_41", 242, 242),
        ("wb_src", "10_41", 482, 482),
        ("write_en", "10_41", 332, 332),
        ("rd", "10_41", 690, 690),
        ("x15", "x_I", 405, 405),
    ],
    "IL": [
        ("clk", "12_52", 77, 78),
        ("mem_control", "12_52", 617, 630),
        ("x8", "14_45", 313, 313),
        ("daddr", "12_52", 675, 688),
    ]
    + [(f"m{16 + k}", "12_54", 15 + 30 * k, 15 + 30 * k) for k in range(4)]
    + [(f"m{252 + k}", "12_56", 18 + 30 * k, 18 + 30 * k) for k in range(4)]
    + [
        ("drdata", "12_52", 735, 748),
        ("write_en", "12_52", 347, 357),
        ("rd", "12_52", 795, 808),
        ("x15", "x_IL", 375, 375),
    ],
    "S": [
        ("clk", "14_42", 96, 96),
        ("mem_control", "14_42", 636, 636),
        ("x8", "14_45", 313, 313),
        ("x20", "14_45", 643, 643),
        ("x21", "14_45", 673, 673),
        ("x22", "14_45", 703, 703),
        ("daddr", "14_42", 694, 694),
        ("dwdata", "14_42", 724, 724),
        ("dwe", "14_42", 336, 336),
    ]
    + [(f"m{k}", "14g_49", 45 + 30 * k, 45 + 30 * k) for k in range(4)]
    + [(f"m{252 + k}", "14g_47", 12 + 30 * k, 12 + 30 * k) for k in range(4)],
    "B": [
        ("clk", "16_46", 89, 89),
        ("pc", "16_46", 209, 209),
        ("alu_config", "16_46", 599, 599),
        ("rs1", "16_46", 837, 837),
        ("rs2", "16_46", 867, 867),
        ("x14", "14_45", 493, 493),
        ("x13", "14_45", 463, 463),
        ("x20", "14_45", 643, 643),
        ("x10", "14_45", 373, 373),
        ("alu_0", "16_46", 957, 957),
        ("alu_1", "16_46", 987, 987),
        ("branch", "16_46", 389, 389),
        ("b_taken", "16_46", 1047, 1047),
        ("imm_extend", "16_46", 269, 269),
    ],
}

# Exact Verdi hex glyph sources (file, row_y, x_search_lo, x_search_hi)
HEX_GLYPH_SRC = {
    "x13": ("8_46", 646, 520, 840),     # 7fff_ffff (alu_0 cycle 0)
    "x14": ("8_46", 646, 860, 2500),    # 8000_0000 (alu_0 cycles 1..5)
    "x12": ("8_46", 676, 520, 1170),    # 1         (alu_1 cycles 0..1)
    "x11": ("8_46", 676, 1190, 1505),   # 1f        (alu_1 cycle 2)
    "x20": ("14_42", 724, 555, 1000),   # ffff_ffff (dwdata cycle 0)
    "x21": ("14_42", 724, 1020, 1465),  # 1_0000    (dwdata cycle 1)
    "x22": ("14_42", 724, 1485, 2395),  # 100       (dwdata cycles 2..3)
}

base.SRC["14_45"] = ([600, 2400], 292, 2520)


def extract_hex_glyph(lab, y_14_45):
    """Return (name_crop, flat_col_28, val_crop_trimmed) using real Verdi hex glyphs
    trimmed tightly to cyan text pixels so top/bottom border lines stay 100% intact.
    """
    name = base.name_px("14_45", y_14_45, gap=9)
    b_reg = base.band("14_45", y_14_45)
    flat_col = b_reg[:, 700]  # cream top/bottom border + black interior

    if lab in HEX_GLYPH_SRC:
        fsrc, ysrc, xlo, xhi = HEX_GLYPH_SRC[lab]
        b = base.band(fsrc, ysrc)
        sub = b[4:24, xlo:xhi]
    else:
        sub = b_reg[4:24, 600:2400]

    # Mask strictly cyan Verdi value pixels (excludes cream/pink/yellow border lines)
    mask = (sub[:, :, 0] < 80) & (sub[:, :, 1] > 100) & (sub[:, :, 2] > 100)
    ys = np.flatnonzero(mask.any(axis=1))
    xs = np.flatnonzero(mask.any(axis=0))
    assert len(xs) > 0 and len(ys) > 0, f"No cyan hex glyph found for {lab}"
    y0, y1 = int(ys[0]), int(ys[-1]) + 1
    x0, x1 = int(xs[0]), int(xs[-1]) + 1
    # Pure black background + cyan glyph pixels only
    val_crop = np.zeros((y1 - y0, x1 - x0, 3), np.uint8)
    m_crop = mask[y0:y1, x0:x1]
    val_crop[m_crop] = sub[y0:y1, x0:x1][m_crop]
    return name, flat_col, val_crop


def compose_with_regs(key, aspect):
    rows = R_EXT[key]
    stub = base.STUB.get(key, 0)
    ncy = len(base.SRC[rows[0][1]][0]) - 1

    names = []
    for lab, f, yn, _ in rows:
        if f == "14_45":
            n, _, _ = extract_hex_glyph(lab, yn)
            names.append(n)
        else:
            names.append(base.name_px(f, yn, 9 if lab[1:].isdigit() else 7))

    nw = max(n.shape[1] for n in names) + 12
    H = base.TOP + base.RH * len(rows) + 4
    cw = int((H * aspect - nw - base.GAP - stub - 4) / ncy) // 2 * 2
    X0 = nw + base.GAP
    W = X0 + cw * ncy + stub + 4
    out = np.zeros((H, W, 3), np.uint8)
    cells = {}

    for i, ((lab, f, yn, yw), n) in enumerate(zip(rows, names)):
        y = base.TOP + base.RH * i
        out[y:y + n.shape[0], nw - n.shape[1]:nw] = np.maximum(
            out[y:y + n.shape[0], nw - n.shape[1]:nw], n
        )

        if f == "14_45":
            _, flat_col, val_crop = extract_hex_glyph(lab, yw)
            A, Z = X0, X0 + cw * ncy
            out[y:y + 28, A:Z] = flat_col[:, None]
            vh, vw = val_crop.shape[:2]
            py0 = y + (28 - vh) // 2 + 1
            for q in range(ncy):
                pa, pz = X0 + cw * q, X0 + cw * (q + 1)
                mid = (pa + pz) // 2
                assert vw < pz - pa - 8, (key, lab, vw, pz - pa)
                out[py0:py0 + vh, mid - vw // 2:mid - vw // 2 + vw] = val_crop
                cells[(lab, q)] = (mid - vw // 2, mid - vw // 2 + vw, pa, pz)
            continue

        E, _, xr = base.SRC[f]
        b = base.band(f, yw)
        if lab in base.BITS:
            half = [
                (E[k] + (E[k + 1] - E[k]) * h / 2, X0 + cw * k + cw // 2 * h, h)
                for k in range(ncy)
                for h in (0, 1)
            ]
            for j, (sx, tx, h) in enumerate(half):
                flat = b[:, int(sx) + 30]
                out[y:y + 28, tx:tx + cw // 2] = flat[:, None]
                if j:
                    s = int(round(sx))
                    best = max(
                        range(s - 3, s + 4),
                        key=lambda q: int(b[5:23, q].max(axis=1).astype(int).sum()),
                    )
                    if b[5:23, best].max(axis=1).astype(int).mean() > 90:
                        out[y:y + 28, tx] = b[:, best]
            continue

        inner = b[8:20].max(axis=(0, 2)) > 90

        def is_tr(x):
            return bool(
                (b[5:8, x - 4:x + 5].max(axis=2) > 90).any()
                and (b[21:24, x - 4:x + 5].max(axis=2) > 90).any()
            )

        tr = [0] + [k for k in range(1, ncy) if is_tr(E[k])] + [ncy]
        C = [(a, c) for a, c in zip(tr, tr[1:])]
        if stub and lab == ("x15" if key == "LUI" else "pc"):
            C.append((ncy, None))
        for a, c in C:
            A = X0 + cw * a
            Z = X0 + cw * c if c is not None else A + stub
            s0, s1 = E[a], E[c] if c is not None else xr
            lo = s0 + 8 if a or is_tr(E[0]) else 452
            hi = (
                s1 - 8
                if c is not None and (c < ncy or is_tr(E[ncy] if E[ncy] < xr - 4 else xr - 5))
                else xr - 2
            )
            m = inner.copy()
            m[:lo] = False
            m[hi:] = False
            if a == 0:
                m[max(0, E[0] - 4):E[0] + 5] = False
            if key == "I":
                m[2485:] = False
            r = base.runs(m, 24)
            assert len(r) == 1, (key, lab, a, c, r)
            t0, t1 = r[0][0] - 1, r[0][1] + 1
            fx = s0 + 12 if s0 + 12 < t0 - 2 else t1 + 6
            out[y:y + 28, A:Z] = b[:, fx][:, None]
            if a:
                e = max(
                    range(E[a] - 3, E[a] + 4),
                    key=lambda q: int(b[13:15, q].max(axis=1).astype(int).sum()),
                )
                out[y:y + 28, A - 4:A + 5] = b[:, e - 4:e + 5]
            w = t1 - t0
            parts = (
                [(A + cw * q, A + cw * (q + 1), a + q) for q in range(c - a)]
                if c is not None
                else [(A, Z, a)]
            )
            for pa, pz, q in parts:
                mid = (pa + pz) // 2
                assert w < pz - pa - 8, (key, lab, w, pz - pa)
                out[y + 4:y + 24, mid - w // 2:mid - w // 2 + w] = b[4:24, t0:t1]
                cells[(lab, q)] = (mid - w // 2, mid - w // 2 + w, pa, pz)

    out_path = os.path.join(OUT_DIR, f"{key}.png")
    Image.fromarray(out).save(out_path)
    meta = dict(
        W=W,
        H=H,
        X0=X0,
        cw=cw,
        ncy=ncy,
        cells={f"{k[0]}|{k[1]}": [int(x) for x in v] for k, v in cells.items()},
        y={r[0]: base.TOP + base.RH * i for i, r in enumerate(rows)},
        stub=stub,
        nrow=len(rows),
    )
    return meta


ASPECTS = {
    "R":  12.63 / 3.16,
    "I":  12.63 / 3.15,
    "IL": 12.63 / 3.80,
    "S":  12.63 / 3.80,
    "B":  12.63 / 3.16,
}

if __name__ == "__main__":
    all_meta = {}
    for k, asp in ASPECTS.items():
        m = compose_with_regs(k, asp)
        all_meta[k] = m
        print(f"{k:3s}: W={m['W']} H={m['H']} nrow={m['nrow']} X0={m['X0']} cw={m['cw']}")
    with open(os.path.join(OUT_DIR, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(all_meta, f, indent=2)
