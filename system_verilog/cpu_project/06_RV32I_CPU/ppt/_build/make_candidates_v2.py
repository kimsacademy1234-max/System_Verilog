# 5 Canva / Behance Studio-Grade RV32I CPU Design Candidates (v2) -> ../source/
import os
from pptx.enum.shapes import MSO_SHAPE
from cand_v2_core import (
    SOURCE_DIR, ASSET_DATAPATH, ART_01, ART_02, ART_03, ART_04, ART_05,
    KR, MONO, SERIF, SANS, AGENDA, SPEC_ITEMS, ISA_GROUPS, R_FIELDS, R_CTRL, R_CASES,
    new_prs, add_blank, box, place_picture_fit, place_picture_cover,
    render_clean_code, render_clean_wave
)

os.makedirs(SOURCE_DIR, exist_ok=True)


# ==============================================================================
# 01. APPLE SILICON DARK (애플 실리콘 매크로 키노트)
# - Pure Pitch Black #050608 + Sleek Graphite #111318 + Ice Blue #38BDF8 (Single Accent)
# - Full-bleed macro 3D silicon microchip render, Apple Bento KPI tiles, zero border clutter
# ==============================================================================
def build_01_apple_silicon():
    BG, SURF, SURF2, HAIR = '050608', '111318', '181C24', '232833'
    TXT, MUTED, FAINT = 'FFFFFF', '9CA3AF', '6B7280'
    ACC, ACC_DIM = '38BDF8', '0C2B40'
    prs = new_prs('01 Apple Silicon Dark', dict(
        dk1=TXT, lt1=BG, dk2=MUTED, lt2=SURF,
        accent1=ACC, accent2='818CF8', accent3='94A3B8', accent4='34D399',
        accent5='64748B', accent6='334155', hlink=ACC, folHlink='818CF8'
    ))

    def hdr(sl, kicker, title, sub, pg):
        box(sl, 0.70, 0.42, 6.0, 0.24,
            [[(kicker, dict(size=9, bold=True, color=ACC, font=MONO, spc=100))]], margin=0)
        box(sl, 11.40, 0.42, 1.23, 0.24,
            [[(f'{pg:02d} / 05', dict(size=9, color=FAINT, font=MONO))]], align='r', margin=0)
        box(sl, 0.70, 0.68, 11.93, 0.48,
            [[(title, dict(size=24, bold=True, color=TXT))]], margin=0)
        if sub:
            box(sl, 0.70, 1.18, 11.93, 0.30,
                [[(sub, dict(size=12.5, color=MUTED))]], margin=0)

    # --- Slide 1: Full-Bleed Apple Silicon Macro Keynote Cover ---
    sl = add_blank(prs, '000000')
    place_picture_cover(sl, ART_01, 0, 0, 13.333, 7.50)

    box(sl, 0.85, 1.60, 5.80, 0.30,
        [[('SYSTEMVERILOG RTL  ·  32-BIT PROCESSOR', dict(size=9.5, bold=True, color=ACC, font=MONO, spc=120))]], margin=0)
    box(sl, 0.82, 2.02, 6.10, 1.10,
        [[('RV32I', dict(size=66, bold=True, color=TXT, font=SANS))]], margin=0)
    box(sl, 0.85, 3.16, 6.20, 0.72,
        [[('Single-Cycle CPU 설계 및 검증', dict(size=30, bold=True, color='E5E7EB'))]], margin=0)
    box(sl, 0.85, 4.02, 5.60, 0.72,
        [[('37개 명령어 데이터패스 구현부터 경계값 시뮬레이션,\nfunc.c 전 구간 파형 검증까지',
           dict(size=13, color=MUTED))]], margin=0)

    # Subtle Apple keynote bottom metadata bar
    box(sl, 0.85, 6.28, 5.20, 0.01, '', fill=HAIR)
    box(sl, 0.85, 6.46, 5.60, 0.36,
        [[('발표자 이름', dict(size=12, bold=True, color='E5E7EB')),
          ('   ·   소속 / 팀명   ·   2026. 12.', dict(size=11.5, color=FAINT))]], margin=0)

    # --- Slide 2: Keynote Big-Number Chapter Index + Cropped Macro Visual ---
    sl = add_blank(prs, BG)
    hdr(sl, 'OVERVIEW', '발표 목차', '아키텍처 사양부터 9종 명령어 경계값과 전체 프로그램 실행 파형까지', 2)
    # Right subtle cropped silicon strip for cohesive brand continuity
    place_picture_cover(sl, ART_01, 9.25, 1.65, 3.38, 5.20, crop_anchor='r')
    box(sl, 9.25, 1.65, 3.38, 5.20, '', line=HAIR, lw=0.75)

    y = 1.72
    for idx, (num, title, desc, chips) in enumerate(AGENDA):
        rh = 1.38 if chips else 1.12
        box(sl, 0.70, y + 0.06, 0.88, 0.56,
            [[(num, dict(size=28, bold=True, color=ACC if idx == 2 else '3B4252', font=SANS))]], margin=0)
        box(sl, 1.72, y + 0.08, 7.10, 0.42,
            [[(title, dict(size=18, bold=True, color=TXT))]], margin=0)
        box(sl, 1.72, y + 0.50, 7.10, 0.30,
            [[(desc, dict(size=11.5, color=MUTED))]], margin=0)
        if chips:
            cx = 1.72
            for ch in chips[:6]:
                pw = 0.62 if len(ch) <= 4 else 1.18
                box(sl, cx, y + 0.88, pw, 0.30,
                    [[(ch, dict(size=9, bold=True, color=ACC if idx == 2 else 'CBD5E1',
                                font=MONO if ch.isascii() else KR))]],
                    fill=SURF2, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.4)
                cx += pw + 0.08
            if len(chips) > 6:
                box(sl, cx, y + 0.88, 0.80, 0.30, [[('+3 more', dict(size=8.5, color=FAINT, font=MONO))]], margin=0)
        y += rh
        if idx < 3:
            box(sl, 0.70, y - 0.08, 8.15, 0.01, '', fill=HAIR)

    # --- Slide 3: Apple Bento KPI Row + Sleek Dark Spec Columns ---
    sl = add_blank(prs, BG)
    hdr(sl, '01  ·  ARCHITECTURE', 'RV32I CPU 스펙',
        'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32-bit Single-Cycle 코어', 3)

    # Top Apple-style 4 Hero KPI Bento Cards (borderless graphite with soft specular highlight)
    kpis = [('37 / 40', '구현 명령어 (RV32I)', ACC), ('CPI = 1', '모든 명령 1 cycle 실행', TXT),
            ('32-bit', '32 × 32b Register File', TXT), ('804 B / 256 B', 'ROM · RAM 메모리', TXT)]
    for i, (big, sub, col) in enumerate(kpis):
        kx = 0.70 + i * 3.04
        box(sl, kx, 1.64, 2.84, 1.14, '', fill=SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
        box(sl, kx + 0.24, 1.78, 2.36, 0.50, [[(big, dict(size=24, bold=True, color=col, font=SANS))]], margin=0)
        box(sl, kx + 0.24, 2.34, 2.36, 0.30, [[(sub, dict(size=10.5, color=MUTED))]], margin=0)

    # Bottom Left: Clean Borderless Hardware Spec Card
    box(sl, 0.70, 3.00, 5.82, 4.02, '', fill=SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    box(sl, 0.96, 3.16, 5.30, 0.28, [[('하드웨어 사양', dict(size=12, bold=True, color=ACC))]], margin=0)
    sy = 3.52
    for idx, (k, v) in enumerate(SPEC_ITEMS[:8]):
        box(sl, 0.96, sy, 1.56, 0.40, [[(k, dict(size=10.5, bold=True, color=MUTED))]], margin=0)
        box(sl, 2.58, sy, 3.74, 0.40, [[(v, dict(size=10.5, color='E5E7EB'))]], margin=0)
        if idx < 7:
            box(sl, 0.96, sy + 0.40, 5.30, 0.008, '', fill='1E222B')
        sy += 0.415

    # Bottom Right: Clean Restrained Monochrome + Ice Blue ISA List
    box(sl, 6.76, 3.00, 5.87, 4.02, '', fill=SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    box(sl, 7.02, 3.16, 5.35, 0.28, [[('지원 명령어 37종', dict(size=12, bold=True, color=ACC))]], margin=0)
    iy = 3.54
    for idx_g, (gname, cnt, ops_s) in enumerate(ISA_GROUPS):
        hi = (idx_g == 0)
        box(sl, 7.02, iy + 0.05, 0.62, 0.32,
            [[(gname, dict(size=9.5, bold=True, color=BG if hi else TXT, font=MONO))]],
            fill=ACC if hi else SURF2, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25)
        box(sl, 7.78, iy, 4.10, 0.42, [[(ops_s, dict(size=9.5, color='E5E7EB', font=MONO))]], margin=0)
        box(sl, 11.96, iy, 0.44, 0.42, [[(f'{cnt}', dict(size=10.5, bold=True, color=ACC if hi else FAINT, font=MONO))]], align='r', margin=0)
        iy += 0.44
    box(sl, 7.02, 6.66, 5.35, 0.24, [[('미구현  ·  FENCE · ECALL · EBREAK · CSR · Interrupt', dict(size=9, color=FAINT, font=MONO))]], margin=0)

    # --- Slide 4: R-Type Datapath (Sleek Light Frame on Pitch Black + Open Right Spec) ---
    sl = add_blank(prs, BG)
    hdr(sl, '03  ·  DATA PATH', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 결정한다', 4)

    # Left: Sleek White Hardware Schematic Window on Obsidian
    box(sl, 0.70, 1.64, 6.26, 5.36, '', fill='FFFFFF', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    place_picture_fit(sl, ASSET_DATAPATH, 0.84, 1.78, 5.98, 5.08)

    # Right: Clean Graphite Format + Control Rationale (generous spacing, zero crowding!)
    rx, rw = 7.26, 5.37
    box(sl, rx, 1.64, rw, 1.18, '', fill=SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    box(sl, rx + 0.24, 1.78, rw - 0.48, 0.24, [[('32-BIT INSTRUCTION FORMAT', dict(size=8.5, bold=True, color=MUTED, font=MONO, spc=80))]], margin=0)
    fx, ftot = rx + 0.24, rw - 0.48
    for flab, brng, bits, is_key in R_FIELDS:
        fw = ftot * (bits / 32.0)
        box(sl, fx, 2.08, fw - 0.03, 0.36,
            [[(flab, dict(size=9.5, bold=True, color=BG if is_key else TXT, font=MONO))]],
            fill=ACC if is_key else SURF2, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
        box(sl, fx, 2.48, fw - 0.03, 0.20, [[(brng, dict(size=7.5, color=FAINT, font=MONO))]], align='c', margin=0)
        fx += fw

    # Control Signal Card (airy, crisp typography)
    box(sl, rx, 3.04, rw, 3.96, '', fill=SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    box(sl, rx + 0.24, 3.22, rw - 0.48, 0.28, [[('CONTROL SIGNALS  &  RATIONALE', dict(size=8.5, bold=True, color=ACC, font=MONO, spc=80))]], margin=0)
    cy = 3.60
    for idx, (sig, val, why, hi) in enumerate(R_CTRL):
        box(sl, rx + 0.24, cy, 1.32, 0.46, [[(sig, dict(size=10.5, bold=True, color=TXT, font=MONO))]], margin=0)
        box(sl, rx + 1.60, cy + 0.08, 0.96, 0.30,
            [[(val, dict(size=9.5, bold=True, color=BG if hi else MUTED, font=MONO))]],
            fill=ACC if hi else SURF2, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.35)
        box(sl, rx + 2.70, cy, 2.46, 0.46, [[(why, dict(size=10, color='D1D5DB'))]], margin=0)
        if idx < len(R_CTRL) - 1:
            box(sl, rx + 0.24, cy + 0.50, rw - 0.48, 0.008, '', fill='1E222B')
        cy += 0.54

    # --- Slide 5: R-Type 경계값 Simulation (Seamless Obsidian Waveform) ---
    sl = add_blank(prs, BG)
    hdr(sl, '03  ·  VERIFICATION', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 모든 ALU 연산이 기대값과 일치한다', 5)

    render_clean_code(sl, 0.70, 1.62, 4.18, 2.46, bg=SURF, kw_c=ACC, num_c='FBBF24', txt_c='F3F4F6',
                      accent_c=ACC, accent_hi='4B5563', radius=0.06, label_c=FAINT, pt=10.5)

    # Clean Borderless Dark Case List
    tx, tw = 5.12, 7.51
    box(sl, tx, 1.62, tw, 2.46, '', fill=SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    ry = 1.76
    for idx, (num, _, b1, b2, asm, res) in enumerate(R_CASES):
        hi = idx in (0, 3)
        box(sl, tx + 0.20, ry + 0.14, 0.26, 0.26, str(idx + 1), fill=ACC if hi else '374151',
            shape=MSO_SHAPE.OVAL, size=9.5, bold=True, color=BG if hi else TXT, align='c', margin=0)
        box(sl, tx + 0.60, ry, 2.38, 0.52, [[(b1, dict(size=10.5, bold=True, color=TXT))], [(b2, dict(size=8.8, color=MUTED))]], margin=0)
        box(sl, tx + 3.04, ry, 2.25, 0.52, [[(asm, dict(size=9.5, color='CBD5E1', font=MONO))]], margin=0)
        box(sl, tx + 5.34, ry, 1.98, 0.52, [[(res, dict(size=10, bold=True, color=ACC if hi else TXT, font=MONO))]], align='r', margin=0)
        if idx < 3:
            box(sl, tx + 0.20, ry + 0.54, tw - 0.40, 0.008, '', fill='1E222B')
        ry += 0.56

    render_clean_wave(sl, 0.70, 4.24, 11.93, 2.86, accent_c=ACC, accent_hi='64748B',
                      frame_fill='000000', frame_line=HAIR, frame_lw=0.75, frame_radius=0.05,
                      caption='VERDI WAVEFORM   ·   255 – 315 ns   ·   R-TYPE BOUNDARY CHECK', caption_c=MUTED)

    out = os.path.join(SOURCE_DIR, '01_Apple_Silicon_Dark.pptx')
    prs.save(out)
    return out


# ==============================================================================
# 02. CANVA AURORA GLASS (캔바 프로 오로라 글래스 & 소프트 섀도우)
# - Luminous Pearl #F6F8FF + Pure White Floating Shadow Cards (NO borders!) + Cobalt-Indigo Gradient
# - Full-bleed translucent frosted glass prism cover, Canva 2×2 shadow cards, airy soft gradients
# ==============================================================================
def build_02_aurora_glass():
    BG, CARD, SOFT = 'F6F8FF', 'FFFFFF', 'EEF2FF'
    INK, MUTED, FAINT = '0F172A', '64748B', '94A3B8'
    G1, G2 = '3B5BFF', '6D28D9'
    SHD = dict(blur_pt=20, dist_pt=6, dir_deg=90, color='1E293B', alpha_pct=8)
    SHD_SM = dict(blur_pt=14, dist_pt=4, dir_deg=90, color='1E293B', alpha_pct=7)

    prs = new_prs('02 Canva Aurora Glass', dict(
        dk1=INK, lt1=BG, dk2=MUTED, lt2=CARD,
        accent1=G1, accent2=G2, accent3='0EA5E9', accent4='10B981',
        accent5='818CF8', accent6='94A3B8', hlink=G1, folHlink=G2
    ))

    def hdr(sl, pill, title, sub, pg):
        box(sl, 0.65, 0.36, 2.15, 0.30,
            [[(pill, dict(size=8.8, bold=True, color='FFFFFF', font=MONO, spc=60))]],
            grad=(G1, G2, 0), align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
        box(sl, 11.78, 0.36, 0.90, 0.30,
            [[(f'{pg:02d} / 05', dict(size=9, bold=True, color=MUTED, font=MONO))]],
            fill=CARD, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5, shadow=SHD_SM)
        box(sl, 0.65, 0.74, 12.03, 0.46, [[(title, dict(size=24, bold=True, color=INK))]], margin=0)
        if sub:
            box(sl, 0.65, 1.22, 12.03, 0.30, [[(sub, dict(size=12.5, color=MUTED))]], margin=0)

    # --- Slide 1: Full-Bleed Canva Aurora Frosted Glass Cover ---
    sl = add_blank(prs, BG)
    place_picture_cover(sl, ART_02, 0, 0, 13.333, 7.50)

    # Gradient Pill Kicker
    box(sl, 0.85, 1.48, 3.25, 0.36,
        [[('RV32I PROCESSOR ARCHITECTURE', dict(size=9, bold=True, color='FFFFFF', font=MONO, spc=70))]],
        grad=(G1, G2, 0), align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)

    box(sl, 0.82, 2.04, 6.40, 1.05,
        [[('RV32I', dict(size=64, bold=True, color=INK, font=SANS))]], margin=0)
    box(sl, 0.85, 3.10, 6.40, 0.76,
        [[('Single-Cycle CPU 설계 및 검증', dict(size=30, bold=True, color=G1))]], margin=0)
    box(sl, 0.85, 3.98, 5.80, 0.78,
        [[('37개 기본 명령어 데이터패스와 제어 신호 설계 근거,\n경계값 시뮬레이션 및 func.c 전 구간 파형 검증',
           dict(size=13.5, color=MUTED))]], margin=0)

    # Floating Frosted Metadata Pill at bottom-left
    box(sl, 0.85, 5.76, 5.85, 0.92, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.22, shadow=SHD)
    for i, (ml, mv) in enumerate([('PRESENTER', '발표자 이름'), ('TEAM', '소속 / 팀명'), ('DATE', '2026. 12.')]):
        mx = 1.12 + i * 1.86
        box(sl, mx, 5.90, 1.72, 0.22, [[(ml, dict(size=7.8, bold=True, color=FAINT, font=MONO, spc=70))]], margin=0)
        box(sl, mx, 6.14, 1.72, 0.36, [[(mv, dict(size=12.5, bold=True, color=INK))]], margin=0)

    # --- Slide 2: Canva 2×2 Floating Shadow Cards Agenda ---
    sl = add_blank(prs, BG)
    hdr(sl, '00  ·  AGENDA', '발표 목차', '프로세서 스펙부터 메모리 구조, 9종 타입 검증, C 프로그램 전체 실행까지', 2)

    coords = [(0.65, 1.72, 5.84, 2.52), (6.84, 1.72, 5.84, 2.52),
              (0.65, 4.54, 5.84, 2.52), (6.84, 4.54, 5.84, 2.52)]
    grads = [(G1, '6366F1', 135), ('6366F1', G2, 135), ('2563EB', '0EA5E9', 135), (G1, G2, 135)]
    for idx, ((num, title, desc, chips), (cx, cy, cw, ch), gr) in enumerate(zip(AGENDA, coords, grads)):
        box(sl, cx, cy, cw, ch, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.09, shadow=SHD)
        # Luminous gradient number badge
        box(sl, cx + 0.30, cy + 0.28, 0.60, 0.44,
            [[(num, dict(size=14, bold=True, color='FFFFFF', font=SANS))]],
            grad=gr, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.35)
        box(sl, cx + 0.30, cy + 0.86, cw - 0.60, 0.44, [[(title, dict(size=18.5, bold=True, color=INK))]], margin=0)
        box(sl, cx + 0.30, cy + 1.32, cw - 0.60, 0.38, [[(desc, dict(size=11.5, color=MUTED))]], margin=0)
        if chips:
            px = cx + 0.30
            for ch_t in chips[:5]:
                pw = 0.66 if len(ch_t) <= 4 else 1.24
                box(sl, px, cy + 1.88, pw, 0.34,
                    [[(ch_t, dict(size=9.5, bold=True, color=G1, font=MONO if ch_t.isascii() else KR))]],
                    fill=SOFT, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.45)
                px += pw + 0.08
            if len(chips) > 5:
                box(sl, px, cy + 1.88, 0.72, 0.34, [[('+4', dict(size=9.5, bold=True, color=MUTED, font=MONO))]],
                    fill='F1F5F9', align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.45)
        else:
            tags = ['37 / 40 ISA', 'CPI = 1', '32-bit Core'] if idx == 0 else ['Segment Map', '48B Stack Frame']
            px = cx + 0.30
            for tg in tags:
                pw = 1.38 if len(tg) < 12 else 1.65
                box(sl, px, cy + 1.88, pw, 0.34, [[(tg, dict(size=9.5, bold=True, color=G1, font=MONO))]],
                    fill=SOFT, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.45)
                px += pw + 0.10

    # --- Slide 3: Floating Soft-Shadow Spec & Gradient ISA Highlight ---
    sl = add_blank(prs, BG)
    hdr(sl, '01  ·  SPEC', 'RV32I CPU 스펙',
        'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32-bit Single-Cycle CPU', 3)

    # Left Floating Shadow Spec Card
    box(sl, 0.65, 1.68, 5.88, 5.36, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06, shadow=SHD)
    box(sl, 0.94, 1.88, 5.30, 0.30, [[('하드웨어 사양', dict(size=13, bold=True, color=INK))]], margin=0)
    sy = 2.30
    for idx, (k, v) in enumerate(SPEC_ITEMS):
        dim = (idx == len(SPEC_ITEMS) - 1)
        box(sl, 0.94, sy + 0.18, 0.09, 0.09, '', fill=FAINT if dim else G1, shape=MSO_SHAPE.OVAL)
        box(sl, 1.14, sy, 1.48, 0.44, [[(k, dict(size=10.5, bold=True, color=FAINT if dim else INK))]], margin=0)
        box(sl, 2.66, sy, 3.64, 0.44, [[(v, dict(size=10.5, color=FAINT if dim else MUTED))]], margin=0)
        if idx < len(SPEC_ITEMS) - 1:
            box(sl, 0.94, sy + 0.47, 5.30, 0.008, '', fill='EEF2F6')
        sy += 0.50

    # Right Top: Gradient Hero Metric Strip
    box(sl, 6.80, 1.68, 5.88, 1.24, '', grad=(G1, G2, 135), shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12, shadow=SHD)
    for i, (bv, bl) in enumerate([('37 / 40', '구현 명령어'), ('CPI = 1', 'Single-Cycle'), ('32-bit', 'Little-Endian')]):
        bx = 7.05 + i * 1.82
        box(sl, bx, 1.84, 1.68, 0.50, [[(bv, dict(size=22, bold=True, color='FFFFFF', font=SANS))]], align='c', margin=0)
        box(sl, bx, 2.38, 1.68, 0.30, [[(bl, dict(size=10, color='E0E7FF'))]], align='c', margin=0)

    # Right Bottom: Floating ISA Card (monochrome + soft lavender pills)
    box(sl, 6.80, 3.12, 5.88, 3.92, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06, shadow=SHD)
    box(sl, 7.08, 3.30, 5.32, 0.28, [[('지원 명령어 구성', dict(size=13, bold=True, color=INK))]], margin=0)
    iy = 3.70
    for idx_g, (gname, cnt, ops_s) in enumerate(ISA_GROUPS):
        hi = (idx_g == 0)
        box(sl, 7.08, iy + 0.04, 0.62, 0.32,
            [[(gname, dict(size=9.5, bold=True, color='FFFFFF' if hi else G1, font=MONO))]],
            fill=G1 if hi else SOFT, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.35)
        box(sl, 7.84, iy, 4.08, 0.40, [[(ops_s, dict(size=9.5, color=INK, font=MONO))]], margin=0)
        box(sl, 11.98, iy, 0.42, 0.40, [[(str(cnt), dict(size=10.5, bold=True, color=G1 if hi else FAINT, font=MONO))]], align='r', margin=0)
        iy += 0.45

    # --- Slide 4: R-Type Datapath (Floating Shadow Gallery) ---
    sl = add_blank(prs, BG)
    hdr(sl, '03  ·  DATA PATH', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정한다', 4)

    box(sl, 0.65, 1.66, 6.26, 5.38, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06, shadow=SHD)
    place_picture_fit(sl, ASSET_DATAPATH, 0.80, 1.82, 5.96, 5.06)

    rx, rw = 7.20, 5.48
    box(sl, rx, 1.66, rw, 1.18, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.10, shadow=SHD)
    box(sl, rx + 0.24, 1.80, rw - 0.48, 0.22, [[('명령어 비트 구성 (32-BIT)', dict(size=9, bold=True, color=MUTED, font=MONO))]], margin=0)
    fx, ftot = rx + 0.24, rw - 0.48
    for flab, brng, bits, is_key in R_FIELDS:
        fw = ftot * (bits / 32.0)
        box(sl, fx, 2.10, fw - 0.03, 0.36,
            [[(flab, dict(size=9.5, bold=True, color='FFFFFF' if is_key else G1, font=MONO))]],
            grad=(G1, G2, 0) if is_key else None, fill=None if is_key else SOFT,
            align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25)
        box(sl, fx, 2.50, fw - 0.03, 0.20, [[(brng, dict(size=7.5, color=FAINT, font=MONO))]], align='c', margin=0)
        fx += fw

    box(sl, rx, 3.06, rw, 3.98, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07, shadow=SHD)
    box(sl, rx + 0.24, 3.24, rw - 0.48, 0.28, [[('제어 신호 및 설계 근거', dict(size=12, bold=True, color=INK))]], margin=0)
    cy = 3.64
    for idx, (sig, val, why, hi) in enumerate(R_CTRL):
        box(sl, rx + 0.24, cy, 1.32, 0.46, [[(sig, dict(size=10.5, bold=True, color=INK, font=MONO))]], margin=0)
        box(sl, rx + 1.60, cy + 0.08, 0.96, 0.30,
            [[(val, dict(size=9.5, bold=True, color='FFFFFF' if hi else G1, font=MONO))]],
            grad=(G1, G2, 0) if hi else None, fill=None if hi else SOFT,
            align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.45)
        box(sl, rx + 2.70, cy, 2.54, 0.46, [[(why, dict(size=10, color=MUTED))]], margin=0)
        if idx < len(R_CTRL) - 1:
            box(sl, rx + 0.24, cy + 0.50, rw - 0.48, 0.008, '', fill='EEF2F6')
        cy += 0.54

    # --- Slide 5: R-Type 경계값 Simulation ---
    sl = add_blank(prs, BG)
    hdr(sl, '03  ·  SIMULATION', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', 5)

    render_clean_code(sl, 0.65, 1.64, 4.18, 2.46, bg='131933', kw_c='A5B4FC', num_c='FCD34D', txt_c='F8FAFC',
                      accent_c=G1, accent_hi='6366F1', radius=0.07, label_c='94A3B8', pt=10.5, shadow=SHD)

    tx, tw = 5.06, 7.62
    box(sl, tx, 1.64, tw, 2.46, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07, shadow=SHD)
    ry = 1.78
    for idx, (num, _, b1, b2, asm, res) in enumerate(R_CASES):
        hi = idx in (0, 3)
        box(sl, tx + 0.22, ry + 0.13, 0.26, 0.26, str(idx + 1),
            grad=(G1, G2, 135) if hi else None, fill=None if hi else SOFT,
            shape=MSO_SHAPE.OVAL, size=9.5, bold=True, color='FFFFFF' if hi else G1, align='c', margin=0)
        box(sl, tx + 0.62, ry, 2.42, 0.52, [[(b1, dict(size=10.5, bold=True, color=INK))], [(b2, dict(size=8.8, color=MUTED))]], margin=0)
        box(sl, tx + 3.10, ry, 2.25, 0.52, [[(asm, dict(size=9.5, color='334155', font=MONO))]], margin=0)
        box(sl, tx + 5.40, ry, 2.02, 0.52, [[(res, dict(size=10, bold=True, color=G1 if hi else INK, font=MONO))]], align='r', margin=0)
        if idx < 3:
            box(sl, tx + 0.22, ry + 0.54, tw - 0.44, 0.008, '', fill='EEF2F6')
        ry += 0.56

    render_clean_wave(sl, 0.65, 4.26, 12.03, 2.84, accent_c=G1, accent_hi='818CF8',
                      frame_fill='000000', frame_radius=0.06, shadow=SHD,
                      caption='VERDI WAVEFORM   ·   255 – 315 ns   ·   R-TYPE BOUNDARY', caption_c='A5B4FC')

    out = os.path.join(SOURCE_DIR, '02_Canva_Aurora_Glass.pptx')
    prs.save(out)
    return out


# ==============================================================================
# 03. TEENAGE INDUSTRIAL (틴에이지 엔지니어링 / 인더스트리얼 프로덕트)
# - Matte Putty #E7E8E2 + Pure White #FFFFFF + Carbon #18181B + Single International Orange #FF4D00
# - Tactile milled-aluminum hardware studio photo, precision dot markers, clean industrial modules
# ==============================================================================
def build_03_industrial():
    BG, CARD, HAIR = 'E7E8E2', 'FFFFFF', 'D4D5CE'
    INK, MUTED, FAINT = '18181B', '52525B', '71717A'
    ORG = 'FF4D00'
    prs = new_prs('03 Teenage Industrial', dict(
        dk1=INK, lt1=BG, dk2=MUTED, lt2=CARD,
        accent1=ORG, accent2=INK, accent3='71717A', accent4='A1A1AA',
        accent5='D4D5CE', accent6='27272A', hlink=ORG, folHlink=INK
    ))

    def hdr(sl, code, title, sub, pg):
        # Industrial micro-header bar with International Orange status dot
        box(sl, 0.60, 0.36, 0.14, 0.14, '', fill=ORG, shape=MSO_SHAPE.OVAL)
        box(sl, 0.84, 0.30, 5.50, 0.26, [[(code, dict(size=9, bold=True, color=INK, font=MONO, spc=80))]], margin=0)
        box(sl, 10.60, 0.30, 2.13, 0.26, [[(f'UNIT {pg:02d} / 05', dict(size=9, bold=True, color=MUTED, font=MONO))]], align='r', margin=0)
        box(sl, 0.60, 0.62, 12.13, 0.012, '', fill=HAIR)
        box(sl, 0.60, 0.72, 12.13, 0.44, [[(title, dict(size=23, bold=True, color=INK))]], margin=0)
        if sub:
            box(sl, 0.60, 1.18, 12.13, 0.28, [[(sub, dict(size=12, color=MUTED))]], margin=0)

    # --- Slide 1: Teenage Engineering Industrial Product Studio Cover ---
    sl = add_blank(prs, BG)
    place_picture_cover(sl, ART_03, 0, 0, 13.333, 7.50)

    # Top Industrial Status Tag
    box(sl, 0.78, 0.62, 0.16, 0.16, '', fill=ORG, shape=MSO_SHAPE.OVAL)
    box(sl, 1.04, 0.56, 5.00, 0.28,
        [[('MODEL RV32I-SC   //   REV 2026', dict(size=9.5, bold=True, color=INK, font=MONO, spc=100))]], margin=0)

    # Left Crisp Industrial Typography
    box(sl, 0.75, 1.66, 6.10, 1.10,
        [[('RV32I', dict(size=66, bold=True, color=INK, font=SANS)),
          ('.', dict(size=66, bold=True, color=ORG, font=SANS))]], margin=0)
    box(sl, 0.78, 2.82, 6.20, 0.72,
        [[('Single-Cycle CPU 설계 및 검증', dict(size=29, bold=True, color=INK))]], margin=0)
    box(sl, 0.78, 3.68, 5.50, 0.80,
        [[('37개 기본 명령어 데이터패스 & 제어 신호 아키텍처\n경계값 시뮬레이션 · func.c 전 구간 파형 검증',
           dict(size=13, color=MUTED))]], margin=0)

    # Tactile Matte-White Spec Strip at bottom-left
    box(sl, 0.78, 5.44, 5.50, 1.24, '', fill=CARD, line=HAIR, lw=0.8, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    for i, (k, v) in enumerate([('ISA', '37/40'), ('CYCLE', 'CPI 1'), ('MEM', '804B/256B')]):
        bx = 0.98 + i * 1.72
        box(sl, bx, 5.58, 1.60, 0.20, [[(k, dict(size=8, bold=True, color=FAINT, font=MONO, spc=70))]], margin=0)
        box(sl, bx, 5.78, 1.60, 0.34, [[(v, dict(size=14, bold=True, color=ORG if i == 0 else INK, font=MONO))]], margin=0)
    box(sl, 0.98, 6.22, 5.10, 0.01, '', fill=HAIR)
    box(sl, 0.98, 6.32, 5.10, 0.26,
        [[('발표자 이름   ·   소속 / 팀명   ·   2026. 12.', dict(size=10.5, bold=True, color=MUTED))]], margin=0)

    # --- Slide 2: Industrial 4-Column Precision Spec Sheet Agenda ---
    sl = add_blank(prs, BG)
    hdr(sl, 'INDEX  //  00', '발표 목차', '프로세서 스펙 정의 → 메모리 할당 → 9종 타입별 검증 → 전체 프로그램 실행', 2)

    cw, gap = 2.86, 0.23
    for idx, (num, title, desc, chips) in enumerate(AGENDA):
        cx = 0.60 + idx * (cw + gap)
        box(sl, cx, 1.68, cw, 5.34, '', fill=CARD, line=HAIR, lw=0.8, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
        # Top industrial dot + index
        box(sl, cx + 0.24, 1.94, 0.14, 0.14, '', fill=ORG if idx == 2 else INK, shape=MSO_SHAPE.OVAL)
        box(sl, cx + 0.46, 1.88, 1.20, 0.26, [[(f'CH.{num}', dict(size=9.5, bold=True, color=MUTED, font=MONO))]], margin=0)
        box(sl, cx + 0.24, 2.30, cw - 0.48, 0.56, [[(num, dict(size=36, bold=True, color=ORG if idx == 2 else INK, font=SANS))]], margin=0)
        box(sl, cx + 0.24, 2.96, cw - 0.48, 0.48, [[(title, dict(size=16, bold=True, color=INK))]], margin=0)
        box(sl, cx + 0.24, 3.48, cw - 0.48, 0.66, [[(desc, dict(size=10.5, color=MUTED))]], anchor='t', margin=0)
        box(sl, cx + 0.24, 4.24, cw - 0.48, 0.01, '', fill=HAIR)
        # Clean monochrome spec tags
        items = chips if chips else (['37 / 40 ISA', 'Single-Cycle', 'ROM 804B · RAM 256B'] if idx == 0 else ['Memory Segments', '48B Stack Frame', 'SP / FP Tracking'])
        for k, it in enumerate(items[:5]):
            box(sl, cx + 0.24, 4.44 + k * 0.44, cw - 0.48, 0.34,
                [[(f'—  {it}', dict(size=10, bold=True, color=INK, font=MONO if it.isascii() else KR))]],
                fill='F4F4F0', ml=0.10, margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)

    # --- Slide 3: Precision Hardware Datasheet ---
    sl = add_blank(prs, BG)
    hdr(sl, 'SPECIFICATION  //  01', 'RV32I CPU 스펙',
        'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32-bit Single-Cycle CPU', 3)

    # Left White Industrial Module
    box(sl, 0.60, 1.66, 5.95, 5.38, '', fill=CARD, line=HAIR, lw=0.8, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    box(sl, 0.88, 1.84, 5.40, 0.26, [[('HARDWARE PARAMETERS', dict(size=9, bold=True, color=ORG, font=MONO, spc=80))]], margin=0)
    sy = 2.24
    for idx, (k, v) in enumerate(SPEC_ITEMS):
        dim = (idx == len(SPEC_ITEMS) - 1)
        box(sl, 0.88, sy, 1.65, 0.46, [[(k, dict(size=10.5, bold=True, color=FAINT if dim else INK))]], margin=0)
        box(sl, 2.58, sy, 3.74, 0.46, [[(v, dict(size=10.5, color=FAINT if dim else MUTED))]], margin=0)
        if idx < len(SPEC_ITEMS) - 1:
            box(sl, 0.88, sy + 0.49, 5.40, 0.008, '', fill='EAEBE6')
        sy += 0.51

    # Right White Industrial Module (Monochrome + Single Orange Focal Accent!)
    box(sl, 6.78, 1.66, 5.95, 5.38, '', fill=CARD, line=HAIR, lw=0.8, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    box(sl, 7.06, 1.84, 5.40, 0.26, [[('INSTRUCTION SET  ·  37 / 40 IMPLEMENTED', dict(size=9, bold=True, color=ORG, font=MONO, spc=80))]], margin=0)
    iy = 2.28
    for idx_g, (gname, cnt, ops_s) in enumerate(ISA_GROUPS):
        hi = (idx_g == 0)
        box(sl, 7.06, iy + 0.06, 0.62, 0.36,
            [[(gname, dict(size=10, bold=True, color='FFFFFF' if hi else INK, font=MONO))]],
            fill=ORG if hi else 'EFEFE9', align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
        box(sl, 7.82, iy, 4.10, 0.48, [[(ops_s, dict(size=9.5, color=INK, font=MONO))]], margin=0)
        box(sl, 12.00, iy, 0.44, 0.48, [[(f'{cnt:02d}', dict(size=11, bold=True, color=ORG if hi else FAINT, font=MONO))]], align='r', margin=0)
        if idx_g < len(ISA_GROUPS) - 1:
            box(sl, 7.06, iy + 0.54, 5.38, 0.008, '', fill='EAEBE6')
        iy += 0.60
    box(sl, 7.06, 6.52, 5.38, 0.34,
        [[('EXCLUDED   //   FENCE · ECALL · EBREAK', dict(size=9, color=FAINT, font=MONO))]],
        fill='F4F4F0', align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)

    # --- Slide 4: R-Type Datapath (Industrial Schematic Plate) ---
    sl = add_blank(prs, BG)
    hdr(sl, 'DATAPATH  //  03', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정한다', 4)

    box(sl, 0.60, 1.66, 6.32, 5.38, '', fill=CARD, line=HAIR, lw=0.8, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    place_picture_fit(sl, ASSET_DATAPATH, 0.74, 1.80, 6.04, 5.10)

    rx, rw = 7.16, 5.57
    box(sl, rx, 1.66, rw, 1.18, '', fill=CARD, line=HAIR, lw=0.8, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    box(sl, rx + 0.24, 1.80, rw - 0.48, 0.22, [[('32-BIT ENCODING', dict(size=8.5, bold=True, color=MUTED, font=MONO, spc=80))]], margin=0)
    fx, ftot = rx + 0.24, rw - 0.48
    for flab, brng, bits, is_key in R_FIELDS:
        fw = ftot * (bits / 32.0)
        box(sl, fx, 2.08, fw - 0.03, 0.36,
            [[(flab, dict(size=9.5, bold=True, color='FFFFFF' if is_key else INK, font=MONO))]],
            fill=ORG if is_key else 'EFEFE9', align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
        box(sl, fx, 2.48, fw - 0.03, 0.20, [[(brng, dict(size=7.5, color=FAINT, font=MONO))]], align='c', margin=0)
        fx += fw

    box(sl, rx, 3.04, rw, 4.00, '', fill=CARD, line=HAIR, lw=0.8, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    box(sl, rx + 0.24, 3.22, rw - 0.48, 0.26, [[('CONTROL LOGIC  //  RATIONALE', dict(size=8.5, bold=True, color=ORG, font=MONO, spc=80))]], margin=0)
    cy = 3.60
    for idx, (sig, val, why, hi) in enumerate(R_CTRL):
        box(sl, rx + 0.24, cy, 1.32, 0.46, [[(sig, dict(size=10.5, bold=True, color=INK, font=MONO))]], margin=0)
        box(sl, rx + 1.60, cy + 0.08, 0.96, 0.30,
            [[(val, dict(size=9.5, bold=True, color='FFFFFF' if hi else INK, font=MONO))]],
            fill=ORG if hi else 'EFEFE9', align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
        box(sl, rx + 2.70, cy, 2.62, 0.46, [[(why, dict(size=10, color=MUTED))]], margin=0)
        if idx < len(R_CTRL) - 1:
            box(sl, rx + 0.24, cy + 0.50, rw - 0.48, 0.008, '', fill='EAEBE6')
        cy += 0.54

    # --- Slide 5: R-Type 경계값 Simulation ---
    sl = add_blank(prs, BG)
    hdr(sl, 'SIMULATION  //  03', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', 5)

    render_clean_code(sl, 0.60, 1.62, 4.20, 2.46, bg='1C1C1F', kw_c='FF8552', num_c='FACC15', txt_c='F4F4F5',
                      accent_c=ORG, accent_hi='52525B', radius=0.04, label_c='A1A1AA', pt=10.5,
                      badge_shape=MSO_SHAPE.ROUNDED_RECTANGLE)

    tx, tw = 5.02, 7.71
    box(sl, tx, 1.62, tw, 2.46, '', fill=CARD, line=HAIR, lw=0.8, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    ry = 1.76
    for idx, (num, _, b1, b2, asm, res) in enumerate(R_CASES):
        hi = idx in (0, 3)
        box(sl, tx + 0.20, ry + 0.13, 0.26, 0.26, str(idx + 1), fill=ORG if hi else INK,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2, size=9.5, bold=True, color='FFFFFF', align='c', margin=0)
        box(sl, tx + 0.60, ry, 2.46, 0.52, [[(b1, dict(size=10.5, bold=True, color=INK))], [(b2, dict(size=8.8, color=MUTED))]], margin=0)
        box(sl, tx + 3.12, ry, 2.30, 0.52, [[(asm, dict(size=9.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, tx + 5.46, ry, 2.04, 0.52, [[(res, dict(size=10, bold=True, color=ORG if hi else INK, font=MONO))]], align='r', margin=0)
        if idx < 3:
            box(sl, tx + 0.20, ry + 0.54, tw - 0.40, 0.008, '', fill='EAEBE6')
        ry += 0.56

    render_clean_wave(sl, 0.60, 4.24, 12.13, 2.86, accent_c=ORG, accent_hi='71717A',
                      frame_fill='000000', frame_line=INK, frame_lw=1.0, frame_radius=0.03,
                      badge_shape=MSO_SHAPE.ROUNDED_RECTANGLE,
                      caption='VERDI TRACE   //   255 – 315 ns   //   R-TYPE BOUNDARY', caption_c='A1A1AA')

    out = os.path.join(SOURCE_DIR, '03_Teenage_Industrial.pptx')
    prs.save(out)
    return out


# ==============================================================================
# 04. SEOUL GALLERY EDITORIAL (갤러리 에디토리얼 / 킨포크·모노클 매거진)
# - Warm Sand Ivory #F6F1E9 + Pure Warm White #FFFDF9 + Deep Charcoal #1C1917 + Forest Olive #2F4F3E
# - Vertical sunlit travertine fine-art photograph on Cover & Agenda, serene generous margins, Georgia Serif
# ==============================================================================
def build_04_gallery_editorial():
    BG, CARD, HAIR = 'F6F1E9', 'FFFDF9', 'DDD4C6'
    INK, MUTED, FAINT = '1C1917', '675F55', '9A9082'
    OLIVE, OLIVE_LT = '2F4F3E', 'E8EFEA'
    prs = new_prs('04 Seoul Gallery Editorial', dict(
        dk1=INK, lt1=BG, dk2=MUTED, lt2=CARD,
        accent1=OLIVE, accent2='8B6F4E', accent3='A89F91', accent4='4E6E5D',
        accent5='C5B9A8', accent6='57534E', hlink=OLIVE, folHlink='8B6F4E'
    ))

    def hdr(sl, chap, title, sub, pg):
        box(sl, 0.78, 0.42, 6.00, 0.24,
            [[(chap, dict(size=8.8, bold=True, color=OLIVE, font=MONO, spc=110))]], margin=0)
        box(sl, 11.40, 0.42, 1.15, 0.24,
            [[(f'No. {pg:02d}', dict(size=10, italic=True, color=MUTED, font=SERIF))]], align='r', margin=0)
        box(sl, 0.78, 0.70, 11.77, 0.46, [[(title, dict(size=23.5, bold=True, color=INK))]], margin=0)
        if sub:
            box(sl, 0.78, 1.18, 11.77, 0.28, [[(sub, dict(size=12, color=MUTED))]], margin=0)
        box(sl, 0.78, 1.54, 11.77, 0.01, '', fill=HAIR)

    # --- Slide 1: Gallery Editorial Split Magazine Cover ---
    sl = add_blank(prs, BG)
    # Right 43% Vertical Sunlit Architectural Travertine Photograph (gallery crop)
    place_picture_cover(sl, ART_04, 7.62, 0.00, 5.713, 7.50)

    # Left 57% Serene Editorial Typography with generous margins
    box(sl, 0.88, 0.82, 5.80, 0.26,
        [[('ARCHITECTURE MONOGRAPH   ·   SYSTEMVERILOG RTL', dict(size=8.8, bold=True, color=OLIVE, font=MONO, spc=110))]], margin=0)
    box(sl, 0.88, 1.18, 0.90, 0.025, '', fill=OLIVE)

    box(sl, 0.85, 2.00, 6.10, 1.00,
        [[('RV32I', dict(size=60, bold=True, color=INK, font=SERIF))]], margin=0)
    box(sl, 0.88, 3.04, 6.10, 0.86,
        [[('Single-Cycle CPU\n설계 및 검증', dict(size=29, bold=True, color=INK))]], margin=0, line_sp=1.18)
    box(sl, 0.88, 4.32, 5.80, 0.76,
        [[('37개 기본 명령어 데이터패스와 제어 신호 근거,\n경계값 시뮬레이션 및 func.c 전 구간 파형 분석',
           dict(size=13, color=MUTED))]], margin=0)

    # Calm Editorial Folio Bottom Left
    box(sl, 0.88, 5.96, 5.80, 0.01, '', fill=HAIR)
    box(sl, 0.88, 6.16, 2.40, 0.56,
        [[('PRESENTED BY', dict(size=7.8, bold=True, color=FAINT, font=MONO, spc=90))],
         [('발표자 이름', dict(size=13, bold=True, color=INK))]], margin=0)
    box(sl, 3.40, 6.16, 2.20, 0.56,
        [[('AFFILIATION', dict(size=7.8, bold=True, color=FAINT, font=MONO, spc=90))],
         [('소속 / 팀명', dict(size=13, bold=True, color=INK))]], margin=0)
    box(sl, 5.70, 6.16, 1.30, 0.56,
        [[('DATE', dict(size=7.8, bold=True, color=FAINT, font=MONO, spc=90))],
         [('2026. 12.', dict(size=12.5, italic=True, color=OLIVE, font=SERIF))]], margin=0)

    # --- Slide 2: Serene Editorial Split Index Spread ---
    sl = add_blank(prs, BG)
    # Left narrow gallery architectural strip
    place_picture_cover(sl, ART_04, 0.00, 0.00, 3.25, 7.50)

    box(sl, 3.92, 0.68, 8.60, 0.26, [[('CONTENTS', dict(size=9, bold=True, color=OLIVE, font=MONO, spc=130))]], margin=0)
    box(sl, 3.90, 0.96, 8.60, 0.64, [[('발표 목차', dict(size=28, bold=True, color=INK))]], margin=0)
    box(sl, 3.92, 1.72, 8.62, 0.012, '', fill=INK)

    y = 1.98
    for idx, (num, title, desc, chips) in enumerate(AGENDA):
        rh = 1.36 if chips else 1.12
        box(sl, 3.92, y + 0.04, 0.85, 0.56,
            [[(num, dict(size=26, italic=True, color=OLIVE if idx in (0, 2) else FAINT, font=SERIF))]], margin=0)
        box(sl, 4.90, y + 0.04, 7.60, 0.42, [[(title, dict(size=18, bold=True, color=INK))]], margin=0)
        box(sl, 4.90, y + 0.48, 7.60, 0.30, [[(desc, dict(size=11.5, color=MUTED))]], margin=0)
        if chips:
            box(sl, 4.90, y + 0.84, 7.60, 0.28,
                [[('   ·   '.join(chips), dict(size=9.5, color=OLIVE if idx == 2 else MUTED,
                                               font=MONO if chips[0].isascii() else KR))]], margin=0)
        y += rh
        if idx < 3:
            box(sl, 3.92, y - 0.08, 8.62, 0.01, '', fill=HAIR)

    # --- Slide 3: Calm Open Monograph Specification (NO heavy filled boxes!) ---
    sl = add_blank(prs, BG)
    hdr(sl, 'CHAPTER 01   ·   SPECIFICATION', 'RV32I CPU 스펙',
        'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32-bit Single-Cycle 프로세서', 3)

    # Left: Pure Open Editorial Typography Spec Table
    box(sl, 0.78, 1.76, 5.65, 0.28, [[('Hardware Specification', dict(size=12, italic=True, bold=True, color=OLIVE, font=SERIF))]], margin=0)
    sy = 2.18
    for idx, (k, v) in enumerate(SPEC_ITEMS):
        dim = (idx == len(SPEC_ITEMS) - 1)
        box(sl, 0.78, sy, 1.62, 0.46, [[(k, dict(size=10.5, bold=True, color=FAINT if dim else INK))]], margin=0)
        box(sl, 2.48, sy, 3.95, 0.46, [[(v, dict(size=10.5, color=FAINT if dim else MUTED))]], margin=0)
        if idx < len(SPEC_ITEMS) - 1:
            box(sl, 0.78, sy + 0.49, 5.65, 0.008, '', fill=HAIR)
        sy += 0.52

    # Subtle vertical divider
    box(sl, 6.72, 1.80, 0.01, 5.10, '', fill=HAIR)

    # Right: Monumental Serif Focal Stat + Serene ISA List
    box(sl, 7.04, 1.72, 1.50, 0.90, [[('37', dict(size=54, bold=True, color=OLIVE, font=SERIF))]], margin=0)
    box(sl, 8.58, 1.92, 3.95, 0.62,
        [[('Supported Instructions', dict(size=13, italic=True, bold=True, color=INK, font=SERIF))],
         [('RV32I 기본 40개 중 37개 구현 · CPI = 1', dict(size=10.5, color=MUTED))]], margin=0)
    box(sl, 7.04, 2.74, 5.51, 0.01, '', fill=HAIR)

    iy = 2.94
    for idx_g, (gname, cnt, ops_s) in enumerate(ISA_GROUPS):
        hi = (idx_g == 0)
        box(sl, 7.04, iy + 0.04, 0.60, 0.32,
            [[(gname, dict(size=10, bold=True, color=CARD if hi else OLIVE, font=SERIF))]],
            fill=OLIVE if hi else OLIVE_LT, align='c', margin=0)
        box(sl, 7.80, iy, 4.18, 0.42, [[(ops_s, dict(size=9.5, color=INK, font=MONO))]], margin=0)
        box(sl, 12.06, iy, 0.48, 0.42, [[(f'{cnt}', dict(size=11, italic=True, color=OLIVE if hi else FAINT, font=SERIF))]], align='r', margin=0)
        iy += 0.52
    box(sl, 7.04, 6.66, 5.51, 0.26, [[('Excluded  ·  FENCE, ECALL, EBREAK', dict(size=9.5, italic=True, color=FAINT, font=SERIF))]], margin=0)

    # --- Slide 4: R-Type Datapath (Museum Mat + Serene Editorial Spec) ---
    sl = add_blank(prs, BG)
    hdr(sl, 'CHAPTER 03   ·   DATA PATH', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정한다', 4)

    # Left: Museum-mat framed crisp plate
    box(sl, 0.78, 1.78, 6.08, 5.20, '', fill=CARD, line=HAIR, lw=0.8)
    place_picture_fit(sl, ASSET_DATAPATH, 0.94, 1.92, 5.76, 4.72)
    box(sl, 0.94, 6.68, 5.76, 0.22, [[('Figure 3.1  —  R-Type Single-Cycle Datapath', dict(size=8.8, italic=True, color=FAINT, font=SERIF))]], align='c', margin=0)

    # Right: Open Editorial Format + Control Table (zero heavy boxes!)
    rx, rw = 7.22, 5.33
    box(sl, rx, 1.78, rw, 0.26, [[('Instruction Format (32-bit)', dict(size=11.5, italic=True, bold=True, color=OLIVE, font=SERIF))]], margin=0)
    fx = rx
    for flab, brng, bits, is_key in R_FIELDS:
        fw = rw * (bits / 32.0)
        box(sl, fx, 2.12, fw - 0.02, 0.36,
            [[(flab, dict(size=9.5, bold=True, color=CARD if is_key else INK, font=MONO))]],
            fill=OLIVE if is_key else 'EAE2D4', align='c', margin=0)
        box(sl, fx, 2.52, fw - 0.02, 0.20, [[(brng, dict(size=7.5, color=FAINT, font=MONO))]], align='c', margin=0)
        fx += fw

    box(sl, rx, 2.98, rw, 0.26, [[('Control Signals & Rationale', dict(size=11.5, italic=True, bold=True, color=OLIVE, font=SERIF))]], margin=0)
    box(sl, rx, 3.30, rw, 0.015, '', fill=INK)
    cy = 3.44
    for idx, (sig, val, why, hi) in enumerate(R_CTRL):
        box(sl, rx, cy, 1.32, 0.50, [[(sig, dict(size=10.5, bold=True, color=INK, font=MONO))]], margin=0)
        box(sl, rx + 1.38, cy, 1.00, 0.50, [[(val, dict(size=10.5, bold=True, color=OLIVE if hi else MUTED, font=MONO))]], margin=0)
        box(sl, rx + 2.44, cy, 2.88, 0.50, [[(why, dict(size=10, color=MUTED))]], margin=0)
        if idx < len(R_CTRL) - 1:
            box(sl, rx, cy + 0.54, rw, 0.008, '', fill=HAIR)
        cy += 0.58

    # --- Slide 5: R-Type 경계값 Simulation ---
    sl = add_blank(prs, BG)
    hdr(sl, 'CHAPTER 03   ·   SIMULATION', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', 5)

    render_clean_code(sl, 0.78, 1.74, 4.10, 2.40, bg='221E1A', kw_c='B8D8C2', num_c='E6C37A', txt_c='F5EFE6',
                      accent_c=OLIVE, accent_hi='8B6F4E', radius=0.02, label_c='A69D91', pt=10.5)

    tx, tw = 5.14, 7.41
    box(sl, tx, 1.74, tw, 2.40, '', fill=CARD, line=HAIR, lw=0.75)
    ry = 1.86
    for idx, (num, _, b1, b2, asm, res) in enumerate(R_CASES):
        hi = idx in (0, 3)
        box(sl, tx + 0.20, ry + 0.12, 0.30, 0.28, num,
            size=11, italic=True, bold=True, color=OLIVE if hi else FAINT, font=SERIF, align='c', margin=0)
        box(sl, tx + 0.58, ry, 2.40, 0.50, [[(b1, dict(size=10.5, bold=True, color=INK))], [(b2, dict(size=8.8, color=MUTED))]], margin=0)
        box(sl, tx + 3.04, ry, 2.22, 0.50, [[(asm, dict(size=9.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, tx + 5.30, ry, 1.92, 0.50, [[(res, dict(size=10, bold=True, color=OLIVE if hi else INK, font=MONO))]], align='r', margin=0)
        if idx < 3:
            box(sl, tx + 0.20, ry + 0.53, tw - 0.40, 0.008, '', fill=HAIR)
        ry += 0.55

    render_clean_wave(sl, 0.78, 4.30, 11.77, 2.82, accent_c=OLIVE, accent_hi='9E825E',
                      frame_fill='000000', frame_line=HAIR, frame_lw=0.8, frame_radius=0.01,
                      caption='Figure 3.2  —  Verdi Boundary Simulation Waveform (255 – 315 ns)', caption_c='C5B9A8')

    out = os.path.join(SOURCE_DIR, '04_Seoul_Gallery_Editorial.pptx')
    prs.save(out)
    return out


# ==============================================================================
# 05. NEO-SWISS COBALT (네오 스위스 코발트 / 볼드 모던 에이전시 · Pentagram)
# - Pure Gallery White #FFFFFF + Deep Midnight #0B1120 + Bold Yves Klein Cobalt #0038FF
# - Full-bleed Klein Cobalt acrylic fin sculpture cover, Asymmetric Full-Cobalt Agenda split, fearless scale
# ==============================================================================
def build_05_neo_cobalt():
    BG, ICE, HAIR = 'FFFFFF', 'F2F5FF', 'E2E8F0'
    INK, MUTED, FAINT = '0B1120', '475569', '94A3B8'
    COB = '0038FF'
    prs = new_prs('05 Neo-Swiss Cobalt', dict(
        dk1=INK, lt1=BG, dk2=MUTED, lt2=ICE,
        accent1=COB, accent2=INK, accent3='3B82F6', accent4='64748B',
        accent5='CBD5E1', accent6='1E293B', hlink=COB, folHlink=INK
    ))

    def hdr(sl, sec_no, title, sub, pg):
        box(sl, 0.65, 0.36, 0.52, 0.30,
            [[(sec_no, dict(size=10, bold=True, color='FFFFFF', font=MONO))]],
            fill=COB, align='c', margin=0)
        box(sl, 1.32, 0.38, 6.00, 0.26, [[('RV32I SINGLE-CYCLE CPU', dict(size=8.8, bold=True, color=FAINT, font=MONO, spc=100))]], margin=0)
        box(sl, 11.50, 0.38, 1.18, 0.26, [[(f'{pg:02d} / 05', dict(size=9.5, bold=True, color=COB, font=MONO))]], align='r', margin=0)
        box(sl, 0.65, 0.78, 12.03, 0.48, [[(title, dict(size=25, bold=True, color=INK))]], margin=0)
        if sub:
            box(sl, 0.65, 1.28, 12.03, 0.28, [[(sub, dict(size=12.5, color=MUTED))]], margin=0)
        box(sl, 0.65, 1.64, 12.03, 0.015, '', fill=INK)

    # --- Slide 1: Full-Bleed Yves Klein Cobalt Glass Fin Sculpture Cover ---
    sl = add_blank(prs, BG)
    place_picture_cover(sl, ART_05, 0, 0, 13.333, 7.50)

    # Top Cobalt Bar Accent
    box(sl, 0.85, 0.76, 0.72, 0.08, '', fill=COB)
    box(sl, 0.85, 0.96, 5.40, 0.26,
        [[('PROCESSOR ARCHITECTURE  ·  VERIFICATION', dict(size=9, bold=True, color=COB, font=MONO, spc=110))]], margin=0)

    # Monumental Agency Typography
    box(sl, 0.82, 1.80, 6.20, 1.08,
        [[('RV32I', dict(size=68, bold=True, color=INK, font=SANS))]], margin=0)
    box(sl, 0.85, 2.94, 6.10, 0.62,
        [[('Single-Cycle CPU', dict(size=32, bold=True, color=COB, font=SANS))]], margin=0)
    box(sl, 0.85, 3.62, 5.80, 0.56,
        [[('설계 및 검증', dict(size=28, bold=True, color=INK))]], margin=0)
    box(sl, 0.85, 4.38, 5.20, 0.68,
        [[('37개 명령어 데이터패스 · 경계값 검증 · func.c 전 구간 파형 분석',
           dict(size=12.5, color=MUTED))]], margin=0)

    # Clean Stark Metadata Bottom-Left
    box(sl, 0.85, 6.16, 4.90, 0.015, '', fill=INK)
    box(sl, 0.85, 6.32, 5.40, 0.34,
        [[('발표자 이름', dict(size=12.5, bold=True, color=INK)),
          ('   /   소속 · 팀명   /   2026. 12.', dict(size=11.5, color=MUTED))]], margin=0)

    # --- Slide 2: Bold Asymmetric Full-Bleed Klein Cobalt Split Agenda ---
    sl = add_blank(prs, BG)
    box(sl, 0.00, 0.00, 4.65, 7.50, '', fill=COB)
    box(sl, 0.75, 0.82, 3.20, 0.28, [[('00  //  AGENDA', dict(size=9.5, bold=True, color='A8C0FF', font=MONO, spc=110))]], margin=0)
    box(sl, 0.72, 1.24, 3.40, 0.82, [[('발표 목차', dict(size=38, bold=True, color='FFFFFF'))]], margin=0)
    box(sl, 0.75, 2.24, 0.80, 0.04, '', fill='FFFFFF')
    box(sl, 0.75, 2.52, 3.25, 1.50,
        [[('RV32I 프로세서 사양 정의부터 메모리 모델, 9종 명령어 경계값 검증, func.c 전체 실행 파형까지 4단계로 검증한다.',
           dict(size=12.5, color='DCE6FF'))]], anchor='t', margin=0)
    box(sl, 0.75, 6.10, 3.25, 0.72,
        [[('37 / 40 ISA  ·  CPI = 1', dict(size=11, bold=True, color='FFFFFF', font=MONO))],
         [('SystemVerilog · Synopsys Verdi', dict(size=9.5, color='A8C0FF', font=MONO))]], margin=0)

    # Right 65%: Pure White Ultra-Crisp Chapter List
    y = 0.86
    for idx, (num, title, desc, chips) in enumerate(AGENDA):
        rh = 1.66 if chips else 1.36
        box(sl, 5.30, y + 0.04, 0.82, 0.56, [[(num, dict(size=28, bold=True, color=COB if idx == 2 else INK, font=SANS))]], margin=0)
        box(sl, 6.26, y + 0.06, 6.40, 0.44, [[(title, dict(size=19, bold=True, color=INK))]], margin=0)
        box(sl, 6.26, y + 0.52, 6.40, 0.32, [[(desc, dict(size=11.5, color=MUTED))]], margin=0)
        if chips:
            px = 6.26
            for ch in chips[:6]:
                pw = 0.64 if len(ch) <= 4 else 1.18
                box(sl, px, y + 0.96, pw, 0.32,
                    [[(ch, dict(size=9.5, bold=True, color=COB, font=MONO if ch.isascii() else KR))]],
                    fill=ICE, align='c', margin=0)
                px += pw + 0.08
            if len(chips) > 6:
                box(sl, px, y + 0.96, 0.74, 0.32, [[('+3', dict(size=9.5, bold=True, color=MUTED, font=MONO))]],
                    fill='F1F5F9', align='c', margin=0)
        y += rh
        if idx < 3:
            box(sl, 5.30, y - 0.14, 7.38, 0.01, '', fill=HAIR)

    # --- Slide 3: Bold Cobalt KPI Rail + Crisp White Open Tables ---
    sl = add_blank(prs, BG)
    hdr(sl, '01', 'RV32I CPU 스펙',
        'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32-bit Single-Cycle CPU', 3)

    # Left Bold Cobalt Vertical Metric Column
    box(sl, 0.65, 1.86, 2.30, 5.14, '', fill=COB)
    for i, (bv, bl) in enumerate([('37/40', 'RV32I ISA 구현'), ('CPI 1', 'Single-Cycle'), ('32-bit', '32 Reg · 804B ROM')]):
        ky = 2.16 + i * 1.56
        box(sl, 0.88, ky, 1.84, 0.56, [[(bv, dict(size=28, bold=True, color='FFFFFF', font=SANS))]], margin=0)
        box(sl, 0.88, ky + 0.60, 1.84, 0.34, [[(bl, dict(size=10, color='DCE6FF'))]], margin=0)
        if i < 2:
            box(sl, 0.88, ky + 1.24, 1.84, 0.01, '', fill='3360FF')

    # Middle: Clean Borderless Spec List
    box(sl, 3.26, 1.86, 4.65, 0.28, [[('HARDWARE SPEC', dict(size=9, bold=True, color=COB, font=MONO, spc=90))]], margin=0)
    sy = 2.22
    for idx, (k, v) in enumerate(SPEC_ITEMS):
        dim = (idx == len(SPEC_ITEMS) - 1)
        box(sl, 3.26, sy, 1.38, 0.46, [[(k, dict(size=10, bold=True, color=FAINT if dim else INK))]], margin=0)
        box(sl, 4.68, sy, 3.25, 0.46, [[(v, dict(size=10, color=FAINT if dim else MUTED))]], margin=0)
        if idx < len(SPEC_ITEMS) - 1:
            box(sl, 3.26, sy + 0.49, 4.65, 0.008, '', fill=HAIR)
        sy += 0.52

    # Right: Clean Monochrome + Cobalt ISA List
    box(sl, 8.20, 1.86, 4.48, 0.28, [[('37 INSTRUCTIONS', dict(size=9, bold=True, color=COB, font=MONO, spc=90))]], margin=0)
    iy = 2.24
    for idx_g, (gname, cnt, ops_s) in enumerate(ISA_GROUPS):
        hi = (idx_g == 0)
        box(sl, 8.20, iy + 0.04, 0.56, 0.34,
            [[(gname, dict(size=9.5, bold=True, color='FFFFFF' if hi else COB, font=MONO))]],
            fill=COB if hi else ICE, align='c', margin=0)
        box(sl, 8.88, iy, 3.36, 0.44, [[(ops_s, dict(size=9.2, color=INK, font=MONO))]], margin=0)
        box(sl, 12.28, iy, 0.40, 0.44, [[(str(cnt), dict(size=10.5, bold=True, color=COB if hi else FAINT, font=MONO))]], align='r', margin=0)
        if idx_g < len(ISA_GROUPS) - 1:
            box(sl, 8.20, iy + 0.52, 4.48, 0.008, '', fill=HAIR)
        iy += 0.62
    box(sl, 8.20, 6.62, 4.48, 0.34, [[('미구현  ·  FENCE · ECALL · EBREAK', dict(size=9, color=FAINT, font=MONO))]], fill='F8FAFC', align='c', margin=0)

    # --- Slide 4: R-Type Datapath (Cobalt Bracketed Plate + Stark Agency Spec) ---
    sl = add_blank(prs, BG)
    hdr(sl, '03', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정한다', 4)

    # Left: Bold thin Cobalt top accent + clean gallery frame
    box(sl, 0.65, 1.84, 6.26, 0.06, '', fill=COB)
    box(sl, 0.65, 1.90, 6.26, 5.14, '', fill=BG, line=HAIR, lw=0.8)
    place_picture_fit(sl, ASSET_DATAPATH, 0.78, 2.02, 6.00, 4.90)

    rx, rw = 7.22, 5.46
    box(sl, rx, 1.84, rw, 0.24, [[('32-BIT FORMAT', dict(size=9, bold=True, color=COB, font=MONO, spc=90))]], margin=0)
    fx = rx
    for flab, brng, bits, is_key in R_FIELDS:
        fw = rw * (bits / 32.0)
        box(sl, fx, 2.16, fw - 0.03, 0.38,
            [[(flab, dict(size=9.5, bold=True, color='FFFFFF' if is_key else INK, font=MONO))]],
            fill=COB if is_key else ICE, align='c', margin=0)
        box(sl, fx, 2.58, fw - 0.03, 0.20, [[(brng, dict(size=7.5, color=FAINT, font=MONO))]], align='c', margin=0)
        fx += fw

    box(sl, rx, 3.04, rw, 0.26, [[('CONTROL SIGNALS', dict(size=9, bold=True, color=COB, font=MONO, spc=90))]], margin=0)
    box(sl, rx, 3.36, rw, 0.02, '', fill=INK)
    cy = 3.50
    for idx, (sig, val, why, hi) in enumerate(R_CTRL):
        box(sl, rx, cy, 1.32, 0.48, [[(sig, dict(size=10.5, bold=True, color=INK, font=MONO))]], margin=0)
        box(sl, rx + 1.38, cy + 0.08, 0.96, 0.32,
            [[(val, dict(size=9.5, bold=True, color='FFFFFF' if hi else COB, font=MONO))]],
            fill=COB if hi else ICE, align='c', margin=0)
        box(sl, rx + 2.48, cy, 2.98, 0.48, [[(why, dict(size=10, color=MUTED))]], margin=0)
        if idx < len(R_CTRL) - 1:
            box(sl, rx, cy + 0.53, rw, 0.008, '', fill=HAIR)
        cy += 0.58

    # --- Slide 5: R-Type 경계값 Simulation ---
    sl = add_blank(prs, BG)
    hdr(sl, '03', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', 5)

    render_clean_code(sl, 0.65, 1.82, 4.18, 2.38, bg=INK, kw_c='60A5FA', num_c='FACC15', txt_c='F8FAFC',
                      accent_c=COB, accent_hi='475569', radius=0, label_c='94A3B8', pt=10.5,
                      badge_shape=MSO_SHAPE.RECTANGLE)

    tx, tw = 5.08, 7.60
    box(sl, tx, 1.82, tw, 0.02, '', fill=INK)
    ry = 1.92
    for idx, (num, _, b1, b2, asm, res) in enumerate(R_CASES):
        hi = idx in (0, 3)
        box(sl, tx, ry + 0.12, 0.28, 0.26, str(idx + 1), fill=COB if hi else INK,
            size=9.5, bold=True, color='FFFFFF', align='c', margin=0)
        box(sl, tx + 0.42, ry, 2.50, 0.50, [[(b1, dict(size=10.5, bold=True, color=INK))], [(b2, dict(size=8.8, color=MUTED))]], margin=0)
        box(sl, tx + 2.98, ry, 2.32, 0.50, [[(asm, dict(size=9.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, tx + 5.36, ry, 2.24, 0.50, [[(res, dict(size=10, bold=True, color=COB if hi else INK, font=MONO))]], align='r', margin=0)
        box(sl, tx, ry + 0.53, tw, 0.008 if idx < 3 else 0.02, '', fill=HAIR if idx < 3 else INK)
        ry += 0.56

    render_clean_wave(sl, 0.65, 4.34, 12.03, 2.80, accent_c=COB, accent_hi='64748B',
                      frame_fill='000000', frame_line=COB, frame_lw=1.2, frame_radius=0,
                      badge_shape=MSO_SHAPE.RECTANGLE,
                      caption='VERDI WAVEFORM   //   255 – 315 ns   //   R-TYPE BOUNDARY', caption_c='93C5FD')

    out = os.path.join(SOURCE_DIR, '05_Neo_Swiss_Cobalt.pptx')
    prs.save(out)
    return out


if __name__ == '__main__':
    for fn in (build_01_apple_silicon, build_02_aurora_glass, build_03_industrial,
               build_04_gallery_editorial, build_05_neo_cobalt):
        p = fn()
        print('Generated:', p)
