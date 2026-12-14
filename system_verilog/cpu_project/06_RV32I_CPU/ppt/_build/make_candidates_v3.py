# 5 Radically Distinct v3 Design Candidates (Different Cover Geometries, Content Layouts & Moods) -> ../source/
import os
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.shapes import MSO_CONNECTOR
from pptx.util import Inches, Pt
from cand_v2_core import (
    HERE, SOURCE_DIR, ASSET_DATAPATH, KR, MONO, SERIF, SANS,
    AGENDA, SPEC_ITEMS, ISA_GROUPS, R_FIELDS, R_CTRL, R_CASES,
    new_prs, add_blank, box, rgb, place_picture_fit, place_picture_cover,
    render_clean_code, render_clean_wave
)

V3_ART = os.path.join(HERE, 'cand_v3_assets')
ART_01 = os.path.join(V3_ART, '01_toss.jpg')
ART_02 = os.path.join(V3_ART, '02_blueprint.jpg')
ART_03 = os.path.join(V3_ART, '03_noir_lime.jpg')
ART_04 = os.path.join(V3_ART, '04_organic_banner.jpg')
ART_05 = os.path.join(V3_ART, '05_oxford_banner.jpg')

os.makedirs(SOURCE_DIR, exist_ok=True)


def hline(sl, x1, y1, x2, y2, color, w=1.5):
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(w)
    return c


# ==============================================================================
# 01. TOSS CLEAN TECH (토스 / 삼성 리서치 스타일 — 클린 코리안 빅테크)
# - Cover: Centered Big Korean Headline + Bottom Panoramic 3D Isometric White/Blue Silicon Stage
# - Palette: Pure White #FFFFFF + Toss Soft Gray #F2F4F6 + Toss Vivid Blue #3182F6 + Deep Ink #191F28
# ==============================================================================
def build_01_toss():
    BG, SURF, SURF2, HAIR = 'FFFFFF', 'F2F4F6', 'E8F3FF', 'E5E8EB'
    INK, SUB, MUTED = '191F28', '4E5968', '8B95A1'
    BLUE = '3182F6'
    prs = new_prs('01 Toss Clean Tech', dict(
        dk1=INK, lt1=BG, dk2=SUB, lt2=SURF,
        accent1=BLUE, accent2='1B64DA', accent3='00B386', accent4='6B7684',
        accent5='E8F3FF', accent6='F2F4F6', hlink=BLUE, folHlink='1B64DA'
    ))

    def hdr(sl, tag, title, sub, pg):
        box(sl, 0.72, 0.42, 4.50, 0.28, [[(tag, dict(size=10.5, bold=True, color=BLUE))]], margin=0)
        box(sl, 11.40, 0.42, 1.21, 0.28, [[(f'{pg:02d} / 05', dict(size=10, bold=True, color=MUTED, font=MONO))]], align='r', margin=0)
        box(sl, 0.72, 0.74, 11.89, 0.50, [[(title, dict(size=26, bold=True, color=INK))]], margin=0)
        if sub:
            box(sl, 0.72, 1.26, 11.89, 0.32, [[(sub, dict(size=13, color=SUB))]], margin=0)

    # --- Slide 1: CENTERED HERO + BOTTOM PANORAMIC 3D STAGE ---
    sl = add_blank(prs, BG)
    place_picture_cover(sl, ART_01, 0, 0, 13.333, 7.50)

    box(sl, 5.22, 0.58, 2.90, 0.36,
        [[('RV32I PROCESSOR DESIGN', dict(size=9.5, bold=True, color=BLUE, font=MONO, spc=60))]],
        fill=SURF2, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
    box(sl, 1.20, 1.12, 10.93, 0.90,
        [[('RV32I Single-Cycle CPU', dict(size=46, bold=True, color=INK, font=SANS))]], align='c', margin=0)
    box(sl, 1.20, 2.02, 10.93, 0.64,
        [[('설계부터 경계값 · 전체 파형 검증까지', dict(size=26, bold=True, color=BLUE))]], align='c', margin=0)
    box(sl, 2.20, 2.74, 8.93, 0.42,
        [[('발표자 이름  ·  소속 / 팀명  ·  2026. 12.', dict(size=12.5, bold=True, color=SUB))]], align='c', margin=0)

    # --- Slide 2: Centered Toss App-Style 2×2 Feature Tiles ---
    sl = add_blank(prs, BG)
    hdr(sl, '00 · 발표 순서', '이렇게 진행합니다', 'CPU 사양과 메모리 구조부터 9종 명령어 · 전체 프로그램 파형까지 한눈에 봅니다', 2)

    grid = [(0.72, 1.82, 5.80, 2.46), (6.81, 1.82, 5.80, 2.46),
            (0.72, 4.54, 5.80, 2.46), (6.81, 4.54, 5.80, 2.46)]
    for idx, ((num, title, desc, chips), (gx, gy, gw, gh)) in enumerate(zip(AGENDA, grid)):
        box(sl, gx, gy, gw, gh, '', fill=SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.10)
        box(sl, gx + 0.34, gy + 0.28, 0.66, 0.44,
            [[(num, dict(size=16, bold=True, color='FFFFFF', font=SANS))]],
            fill=BLUE if idx in (0, 2) else INK, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.35)
        box(sl, gx + 1.18, gy + 0.28, gw - 1.50, 0.44, [[(title, dict(size=19, bold=True, color=INK))]], margin=0)
        box(sl, gx + 0.34, gy + 0.92, gw - 0.68, 0.56, [[(desc, dict(size=12.5, color=SUB))]], anchor='t', margin=0)
        tags = chips[:5] if chips else (['37 / 40 ISA', 'CPI = 1', 'ROM 804B · RAM 256B'] if idx == 0 else ['세그먼트 영역', '48B Stack Frame'])
        px = gx + 0.34
        avail = gw - 0.68
        gap_t = 0.08
        if chips:
            pw_each = (avail - gap_t * (len(tags) - 1)) / len(tags)
            for tg in tags:
                box(sl, px, gy + 1.78, pw_each, 0.38,
                    [[(tg, dict(size=9.5, bold=True, color=BLUE, font=MONO if tg.isascii() else KR))]],
                    fill=BG, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.45)
                px += pw_each + gap_t
        else:
            for tg in tags:
                pw = 1.28 if len(tg) <= 10 else 1.85
                box(sl, px, gy + 1.78, pw, 0.38,
                    [[(tg, dict(size=9.5, bold=True, color=BLUE, font=MONO if tg.isascii() else KR))]],
                    fill=BG, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.45)
                px += pw + 0.10

    # --- Slide 3: Toss Big Stat Strip + Ultra-Legible Spec & ISA ---
    sl = add_blank(prs, BG)
    hdr(sl, '01 · CPU 스펙', 'RV32I Single-Cycle CPU 사양',
        '기본 명령 40개 중 37개를 매 클럭 1 cycle에 실행하는 32-bit 프로세서입니다', 3)

    # Top 3 Oversized Toss Metric Cards
    stats = [('37 / 40', 'RV32I 기본 명령어 구현', True), ('1 cycle', 'Single-Cycle 구조 (CPI = 1)', False), ('804 B · 256 B', 'Instruction ROM / Data RAM', False)]
    for i, (big, sub, hi) in enumerate(stats):
        sx = 0.72 + i * 4.06
        box(sl, sx, 1.76, 3.78, 1.20, '', fill=SURF2 if hi else SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
        box(sl, sx + 0.30, 1.90, 3.18, 0.54, [[(big, dict(size=26, bold=True, color=BLUE if hi else INK, font=SANS))]], margin=0)
        box(sl, sx + 0.30, 2.48, 3.18, 0.32, [[(sub, dict(size=11.5, bold=True, color=SUB))]], margin=0)

    # Bottom Left: Clean Borderless Spec Rows
    box(sl, 0.72, 3.18, 5.82, 3.90, '', fill=SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    sy = 3.36
    for idx, (k, v) in enumerate(SPEC_ITEMS[:8]):
        box(sl, 1.00, sy, 1.56, 0.42, [[(k, dict(size=11, bold=True, color=INK))]], margin=0)
        box(sl, 2.62, sy, 3.68, 0.42, [[(v, dict(size=11, color=SUB))]], margin=0)
        if idx < 7:
            box(sl, 1.00, sy + 0.43, 5.26, 0.008, '', fill=HAIR)
        sy += 0.45

    # Bottom Right: Clean ISA Card
    box(sl, 6.80, 3.18, 5.81, 3.90, '', fill=SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    iy = 3.38
    for idx_g, (gname, cnt, ops_s) in enumerate(ISA_GROUPS):
        hi = (idx_g == 0)
        box(sl, 7.06, iy + 0.04, 0.64, 0.34,
            [[(gname, dict(size=10, bold=True, color='FFFFFF' if hi else BLUE, font=MONO))]],
            fill=BLUE if hi else SURF2, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.35)
        box(sl, 7.86, iy, 4.02, 0.42, [[(ops_s, dict(size=10, bold=True, color=INK, font=MONO))]], margin=0)
        box(sl, 11.94, iy, 0.42, 0.42, [[(f'{cnt}개', dict(size=10.5, bold=True, color=BLUE if hi else MUTED))]], align='r', margin=0)
        iy += 0.46
    box(sl, 7.06, 6.66, 5.30, 0.28, [[('미구현 : FENCE · ECALL · EBREAK · CSR · Interrupt', dict(size=10, color=MUTED))]], margin=0)

    # --- Slide 4: R-Type Datapath (Clean Toss Framing) ---
    sl = add_blank(prs, BG)
    hdr(sl, '03 · 명령어 타입별 동작', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하며, 연산 종류는 funct7[5]와 funct3가 결정합니다', 4)

    box(sl, 0.72, 1.76, 6.22, 5.32, '', fill=SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    box(sl, 0.88, 1.92, 5.90, 5.00, '', fill=BG, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    place_picture_fit(sl, ASSET_DATAPATH, 0.98, 2.02, 5.70, 4.80)

    rx, rw = 7.20, 5.41
    box(sl, rx, 1.76, rw, 1.24, '', fill=SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.09)
    box(sl, rx + 0.26, 1.90, rw - 0.52, 0.26, [[('32-bit 명령어 형식', dict(size=11, bold=True, color=INK))]], margin=0)
    fx, ftot = rx + 0.26, rw - 0.52
    for flab, brng, bits, is_key in R_FIELDS:
        fw = ftot * (bits / 32.0)
        box(sl, fx, 2.24, fw - 0.04, 0.38,
            [[(flab, dict(size=10, bold=True, color='FFFFFF' if is_key else INK, font=MONO))]],
            fill=BLUE if is_key else BG, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25)
        box(sl, fx, 2.66, fw - 0.04, 0.22, [[(brng, dict(size=8, color=MUTED, font=MONO))]], align='c', margin=0)
        fx += fw

    box(sl, rx, 3.20, rw, 3.88, '', fill=SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    box(sl, rx + 0.26, 3.38, rw - 0.52, 0.28, [[('제어 신호 설정 근거', dict(size=12, bold=True, color=INK))]], margin=0)
    cy = 3.78
    for idx, (sig, val, why, hi) in enumerate(R_CTRL):
        box(sl, rx + 0.26, cy, 1.32, 0.44, [[(sig, dict(size=11, bold=True, color=INK, font=MONO))]], margin=0)
        box(sl, rx + 1.62, cy + 0.06, 0.98, 0.32,
            [[(val, dict(size=10, bold=True, color='FFFFFF' if hi else BLUE, font=MONO))]],
            fill=BLUE if hi else BG, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.45)
        box(sl, rx + 2.74, cy, 2.46, 0.44, [[(why, dict(size=10.5, color=SUB))]], margin=0)
        if idx < len(R_CTRL) - 1:
            box(sl, rx + 0.26, cy + 0.48, rw - 0.52, 0.008, '', fill=HAIR)
        cy += 0.52

    # --- Slide 5: R-Type 경계값 Simulation ---
    sl = add_blank(prs, BG)
    hdr(sl, '03 · 경계값 검증', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 모든 ALU 연산 결과가 정확합니다', 5)

    render_clean_code(sl, 0.72, 1.72, 4.18, 2.42, bg='191F28', kw_c='74B3FF', num_c='FCD34D', txt_c='F9FAFB',
                      accent_c=BLUE, accent_hi='4E5968', radius=0.07, label_c='8B95A1', pt=10.5)

    tx, tw = 5.12, 7.49
    box(sl, tx, 1.72, tw, 2.42, '', fill=SURF, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    ry = 1.84
    for idx, (num, _, b1, b2, asm, res) in enumerate(R_CASES):
        hi = idx in (0, 3)
        box(sl, tx + 0.22, ry + 0.13, 0.28, 0.28, str(idx + 1), fill=BLUE if hi else INK,
            shape=MSO_SHAPE.OVAL, size=10, bold=True, color='FFFFFF', align='c', margin=0)
        box(sl, tx + 0.64, ry, 2.38, 0.52, [[(b1, dict(size=11, bold=True, color=INK))], [(b2, dict(size=9.5, color=SUB))]], margin=0)
        box(sl, tx + 3.08, ry, 2.18, 0.52, [[(asm, dict(size=10, bold=True, color=SUB, font=MONO))]], margin=0)
        box(sl, tx + 5.30, ry, 1.98, 0.52, [[(res, dict(size=10.5, bold=True, color=BLUE if hi else INK, font=MONO))]], align='r', margin=0)
        if idx < 3:
            box(sl, tx + 0.22, ry + 0.54, tw - 0.44, 0.008, '', fill=HAIR)
        ry += 0.56

    render_clean_wave(sl, 0.72, 4.30, 11.89, 2.82, accent_c=BLUE, accent_hi='6B7684',
                      frame_fill='000000', frame_radius=0.06,
                      caption='VERDI WAVEFORM  ·  255 – 315 ns  ·  R-TYPE BOUNDARY CHECK', caption_c='93C5FD')

    out = os.path.join(SOURCE_DIR, '01_Toss_Clean_Tech.pptx')
    prs.save(out)
    return out


# ==============================================================================
# 02. CYBER BLUEPRINT DARK (딥 로열 블루프린트 / 반도체 EDA)
# - Cover: Full-Bleed Royal Navy Wafer/PCB Trace Perimeter + Lower-Left Bold Hero + Top Telemetry Bar
# - Agenda: Connected Horizontal Circuit-Node Pipeline (01 ── 02 ── 03 ── 04)
# - Palette: Deep Blueprint Navy #061329 + Surface #0D2040 + Sky #38BDF8 + Warm Gold #FACC15
# ==============================================================================
def build_02_blueprint_dark():
    BG, SURF, BDR = '061329', '0D2040', '1D3A66'
    TXT, SUB, MUTED = 'F8FAFC', 'CBD5E1', '7E97BA'
    SKY, GOLD = '38BDF8', 'FACC15'
    prs = new_prs('02 Cyber Blueprint Dark', dict(
        dk1=TXT, lt1=BG, dk2=SUB, lt2=SURF,
        accent1=SKY, accent2=GOLD, accent3='34D399', accent4='818CF8',
        accent5='1D3A66', accent6=MUTED, hlink=SKY, folHlink=GOLD
    ))

    def hdr(sl, sec, title, sub, pg):
        box(sl, 0.00, 0.00, 13.333, 0.05, '', fill=BDR)
        box(sl, 0.00, 0.00, 2.80, 0.05, '', fill=GOLD)
        box(sl, 0.68, 0.36, 5.50, 0.26, [[(sec, dict(size=9.5, bold=True, color=GOLD, font=MONO, spc=90))]], margin=0)
        box(sl, 10.60, 0.36, 2.05, 0.26, [[(f'CAD-SPEC  //  {pg:02d}', dict(size=9.5, color=MUTED, font=MONO))]], align='r', margin=0)
        box(sl, 0.68, 0.68, 11.97, 0.48, [[(title, dict(size=25, bold=True, color=TXT))]], margin=0)
        if sub:
            box(sl, 0.68, 1.20, 11.97, 0.30, [[(sub, dict(size=12.5, color=SUB))]], margin=0)

    # --- Slide 1: Full-Bleed Dark Blueprint Circuit Perimeter + Lower-Left Hero ---
    sl = add_blank(prs, BG)
    place_picture_cover(sl, ART_02, 0, 0, 13.333, 7.50)

    # Top Edge Technical Telemetry Bar
    box(sl, 0.78, 0.56, 7.80, 0.30,
        [[('RV32I-SC  //  32-BIT SINGLE-CYCLE  //  37 OPS  //  VERDI VERIFIED',
           dict(size=9.5, bold=True, color=SKY, font=MONO, spc=90))]], margin=0)
    box(sl, 0.78, 0.94, 6.20, 0.014, '', fill=BDR)

    # Lower-Left Anchor Hero Typography (completely distinct from center or mid-left!)
    box(sl, 0.78, 3.12, 1.15, 0.06, '', fill=GOLD)
    box(sl, 0.75, 3.32, 7.80, 1.05,
        [[('RV32I ', dict(size=58, bold=True, color=TXT, font=SANS)),
          ('CPU', dict(size=58, bold=True, color=SKY, font=SANS))]], margin=0)
    box(sl, 0.78, 4.40, 7.80, 0.68,
        [[('Single-Cycle 설계 및 검증', dict(size=30, bold=True, color=TXT))]], margin=0)
    box(sl, 0.78, 5.20, 7.20, 0.52,
        [[('데이터패스 · 제어 신호 근거 · 경계값 시뮬레이션 · func.c 전 구간 파형 분석',
           dict(size=13, color=SUB))]], margin=0)
    box(sl, 0.78, 6.26, 7.20, 0.014, '', fill=BDR)
    box(sl, 0.78, 6.44, 7.20, 0.36,
        [[('발표자 이름', dict(size=12.5, bold=True, color=GOLD)),
          ('   |   소속 / 팀명   |   2026. 12.', dict(size=12, color=MUTED))]], margin=0)

    # --- Slide 2: Connected Horizontal Circuit-Node Pipeline Agenda ---
    sl = add_blank(prs, BG)
    hdr(sl, '00  //  PIPELINE OVERVIEW', '발표 목차', '아키텍처 사양 정의부터 메모리 · 9종 타입 검증 · 전체 실행 파형까지 순차 진행', 2)

    # Horizontal glowing bus line across nodes
    hline(sl, 1.90, 2.38, 11.40, 2.38, SKY, 2.0)
    cw, gap = 2.82, 0.23
    for idx, (num, title, desc, chips) in enumerate(AGENDA):
        cx = 0.68 + idx * (cw + gap)
        ac = GOLD if idx == 2 else SKY
        # Glowing node badge on bus
        box(sl, cx + cw / 2 - 0.36, 2.02, 0.72, 0.72,
            [[(num, dict(size=18, bold=True, color=BG, font=MONO))]],
            fill=ac, align='c', margin=0, shape=MSO_SHAPE.OVAL)
        # Vertical trace down
        hline(sl, cx + cw / 2, 2.74, cx + cw / 2, 3.12, ac, 1.5)
        # Translucent Blueprint Card
        box(sl, cx, 3.12, cw, 3.88, '', fill=SURF, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
        box(sl, cx, 3.12, cw, 0.06, '', fill=ac)
        box(sl, cx + 0.22, 3.34, cw - 0.44, 0.46, [[(title, dict(size=16.5, bold=True, color=TXT))]], margin=0)
        box(sl, cx + 0.22, 3.84, cw - 0.44, 0.68, [[(desc, dict(size=11, color=SUB))]], anchor='t', margin=0)
        box(sl, cx + 0.22, 4.60, cw - 0.44, 0.012, '', fill=BDR)
        items = chips[:5] if chips else (['37 / 40 RV32I', 'CPI = 1.0', 'ROM 804B · RAM 256B'] if idx == 0 else ['Segment Mapping', '48B Stack Frame', 'SP / FP Control'])
        for k, it in enumerate(items):
            box(sl, cx + 0.22, 4.78 + k * 0.41, cw - 0.44, 0.32,
                [[(f'▸  {it}', dict(size=10.5, bold=True, color=ac if k == 0 else TXT, font=MONO if it.isascii() else KR))]],
                fill='091833', ml=0.10, margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)

    # --- Slide 3: Dark CAD Hardware Telemetry Grid ---
    sl = add_blank(prs, BG)
    hdr(sl, '01  //  HARDWARE SPEC', 'RV32I CPU 스펙',
        'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32-bit Single-Cycle 코어', 3)

    box(sl, 0.68, 1.72, 5.95, 5.36, '', fill=SURF, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    box(sl, 0.94, 1.90, 5.42, 0.28, [[('CORE PARAMETERS', dict(size=10, bold=True, color=GOLD, font=MONO, spc=80))]], margin=0)
    sy = 2.30
    for idx, (k, v) in enumerate(SPEC_ITEMS):
        dim = (idx == len(SPEC_ITEMS) - 1)
        box(sl, 0.94, sy, 1.66, 0.46, [[(k, dict(size=11, bold=True, color=MUTED if dim else SKY))]], margin=0)
        box(sl, 2.66, sy, 3.74, 0.46, [[(v, dict(size=11, color=MUTED if dim else TXT))]], margin=0)
        if idx < len(SPEC_ITEMS) - 1:
            box(sl, 0.94, sy + 0.49, 5.42, 0.008, '', fill='152C52')
        sy += 0.51

    box(sl, 6.86, 1.72, 5.79, 5.36, '', fill=SURF, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    box(sl, 7.12, 1.90, 5.28, 0.28, [[('IMPLEMENTED ISA  //  37 OF 40', dict(size=10, bold=True, color=SKY, font=MONO, spc=80))]], margin=0)
    iy = 2.34
    for idx_g, (gname, cnt, ops_s) in enumerate(ISA_GROUPS):
        hi = (idx_g == 0)
        box(sl, 7.12, iy + 0.06, 0.66, 0.36,
            [[(gname, dict(size=10.5, bold=True, color=BG if hi else SKY, font=MONO))]],
            fill=GOLD if hi else '122B54', align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
        box(sl, 7.92, iy, 3.92, 0.48, [[(ops_s, dict(size=10, bold=True, color=TXT, font=MONO))]], margin=0)
        box(sl, 11.90, iy, 0.48, 0.48, [[(f'{cnt:02d}', dict(size=11.5, bold=True, color=GOLD if hi else MUTED, font=MONO))]], align='r', margin=0)
        if idx_g < len(ISA_GROUPS) - 1:
            box(sl, 7.12, iy + 0.54, 5.26, 0.008, '', fill='152C52')
        iy += 0.59
    box(sl, 7.12, 6.52, 5.26, 0.36, [[('EXCLUDED  //  FENCE · ECALL · EBREAK', dict(size=9.5, color=MUTED, font=MONO))]],
        fill='091833', line=BDR, lw=0.6, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.16)

    # --- Slide 4: Illuminated Blueprint Schematic Window ---
    sl = add_blank(prs, BG)
    hdr(sl, '03  //  DATAPATH CAD', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정한다', 4)

    box(sl, 0.68, 1.72, 6.26, 5.36, '', fill=SURF, line=SKY, lw=1.1, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    box(sl, 0.84, 1.88, 5.94, 5.04, '', fill='FFFFFF', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03)
    place_picture_fit(sl, ASSET_DATAPATH, 0.94, 1.98, 5.74, 4.84)

    rx, rw = 7.20, 5.45
    box(sl, rx, 1.72, rw, 1.24, '', fill=SURF, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    box(sl, rx + 0.24, 1.86, rw - 0.48, 0.24, [[('32-BIT FORMAT', dict(size=9, bold=True, color=GOLD, font=MONO, spc=80))]], margin=0)
    fx, ftot = rx + 0.24, rw - 0.48
    for flab, brng, bits, is_key in R_FIELDS:
        fw = ftot * (bits / 32.0)
        box(sl, fx, 2.18, fw - 0.04, 0.38,
            [[(flab, dict(size=10, bold=True, color=BG if is_key else TXT, font=MONO))]],
            fill=GOLD if is_key else '122B54', align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
        box(sl, fx, 2.60, fw - 0.04, 0.22, [[(brng, dict(size=8, color=MUTED, font=MONO))]], align='c', margin=0)
        fx += fw

    box(sl, rx, 3.16, rw, 3.92, '', fill=SURF, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    box(sl, rx + 0.24, 3.34, rw - 0.48, 0.26, [[('CONTROL LOGIC  //  TRUTH TABLE', dict(size=9.5, bold=True, color=SKY, font=MONO, spc=80))]], margin=0)
    cy = 3.74
    for idx, (sig, val, why, hi) in enumerate(R_CTRL):
        box(sl, rx + 0.24, cy, 1.32, 0.46, [[(sig, dict(size=11, bold=True, color=TXT, font=MONO))]], margin=0)
        box(sl, rx + 1.60, cy + 0.07, 0.98, 0.32,
            [[(val, dict(size=10, bold=True, color=BG if hi else SKY, font=MONO))]],
            fill=GOLD if hi else '122B54', align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.20)
        box(sl, rx + 2.72, cy, 2.50, 0.46, [[(why, dict(size=10.5, color=SUB))]], margin=0)
        if idx < len(R_CTRL) - 1:
            box(sl, rx + 0.24, cy + 0.50, rw - 0.48, 0.008, '', fill='152C52')
        cy += 0.53

    # --- Slide 5: R-Type 경계값 Simulation ---
    sl = add_blank(prs, BG)
    hdr(sl, '03  //  VERDI SIMULATION', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', 5)

    render_clean_code(sl, 0.68, 1.70, 4.18, 2.42, bg='081833', border=BDR, kw_c=SKY, num_c=GOLD, txt_c=TXT,
                      accent_c=SKY, accent_hi='3B5E8A', radius=0.05, label_c=MUTED, pt=10.5)

    tx, tw = 5.08, 7.57
    box(sl, tx, 1.70, tw, 2.42, '', fill=SURF, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    ry = 1.82
    for idx, (num, _, b1, b2, asm, res) in enumerate(R_CASES):
        hi = idx in (0, 3)
        box(sl, tx + 0.22, ry + 0.13, 0.28, 0.28, str(idx + 1), fill=GOLD if hi else SKY,
            shape=MSO_SHAPE.OVAL, size=10, bold=True, color=BG, align='c', margin=0)
        box(sl, tx + 0.64, ry, 2.40, 0.52, [[(b1, dict(size=11, bold=True, color=TXT))], [(b2, dict(size=9.5, color=MUTED))]], margin=0)
        box(sl, tx + 3.10, ry, 2.22, 0.52, [[(asm, dict(size=10, bold=True, color=SUB, font=MONO))]], margin=0)
        box(sl, tx + 5.36, ry, 2.00, 0.52, [[(res, dict(size=10.5, bold=True, color=GOLD if hi else SKY, font=MONO))]], align='r', margin=0)
        if idx < 3:
            box(sl, tx + 0.22, ry + 0.54, tw - 0.44, 0.008, '', fill='152C52')
        ry += 0.56

    render_clean_wave(sl, 0.68, 4.28, 11.97, 2.84, accent_c=GOLD, accent_hi=SKY,
                      frame_fill='000000', frame_line=BDR, frame_lw=1.0, frame_radius=0.04,
                      caption='VERDI TRACE  //  255 – 315 ns  //  R-TYPE BOUNDARY', caption_c=SKY)

    out = os.path.join(SOURCE_DIR, '02_Cyber_Blueprint_Dark.pptx')
    prs.save(out)
    return out


# ==============================================================================
# 03. BOLD POSTER NOIR (볼드 포스터 누아르 / Figma Config · Nothing Tech)
# - Cover & Agenda: High-voltage Matte Carbon #111113 + Acid Lime #C8FF00 Diagonal Kinetic Poster
# - Content Slides: Ultra-crisp Stark White + Carbon Black + Acid Lime (DATAPATH ON RIGHT!)
# ==============================================================================
def build_03_poster_noir():
    BLK, DARK2, W, GRAY, HAIR = '111113', '1C1D22', 'FFFFFF', 'F4F4F5', 'E4E4E7'
    SUB, MUTED = '3F3F46', '71717A'
    LIME = 'C8FF00'
    prs = new_prs('03 Bold Poster Noir', dict(
        dk1=BLK, lt1=W, dk2=SUB, lt2=GRAY,
        accent1=LIME, accent2=BLK, accent3='27272A', accent4='52525B',
        accent5='A1A1AA', accent6='D4D4D8', hlink=BLK, folHlink=SUB
    ))

    def hdr_light(sl, num, title, sub, pg):
        box(sl, 0.65, 0.36, 0.60, 0.34, [[(num, dict(size=11, bold=True, color=BLK, font=MONO))]], fill=LIME, align='c', margin=0)
        box(sl, 1.38, 0.38, 5.50, 0.30, [[('RV32I SINGLE-CYCLE PROCESSOR', dict(size=9.5, bold=True, color=MUTED, font=MONO, spc=90))]], margin=0)
        box(sl, 11.40, 0.38, 1.28, 0.30, [[(f'{pg:02d} / 05', dict(size=10, bold=True, color=BLK, font=MONO))]], align='r', margin=0)
        box(sl, 0.65, 0.78, 12.03, 0.50, [[(title, dict(size=26, bold=True, color=BLK))]], margin=0)
        if sub:
            box(sl, 0.65, 1.30, 12.03, 0.30, [[(sub, dict(size=12.5, color=SUB))]], margin=0)
        box(sl, 0.65, 1.68, 12.03, 0.025, '', fill=BLK)

    # --- Slide 1: Monumental Acid-Lime & Matte Carbon Graphic Poster Cover ---
    sl = add_blank(prs, BLK)
    place_picture_cover(sl, ART_03, 0, 0, 13.333, 7.50)

    box(sl, 0.80, 0.72, 3.60, 0.36,
        [[('HARDWARE ARCHITECTURE  ·  2026', dict(size=9.5, bold=True, color=BLK, font=MONO, spc=70))]],
        fill=LIME, align='c', margin=0)
    box(sl, 0.76, 1.56, 7.80, 1.35,
        [[('RV32I', dict(size=82, bold=True, color=W, font=SANS))]], margin=0)
    box(sl, 0.80, 2.98, 7.60, 0.76,
        [[('SINGLE-CYCLE CPU', dict(size=34, bold=True, color=LIME, font=SANS))]], margin=0)
    box(sl, 0.80, 3.74, 7.60, 0.60,
        [[('설계 및 검증', dict(size=28, bold=True, color=W))]], margin=0)
    box(sl, 0.80, 4.54, 6.80, 0.64,
        [[('37개 명령어 데이터패스 · 경계값 시뮬레이션 · func.c 전 구간 파형 검증',
           dict(size=13, color='A1A1AA'))]], margin=0)

    box(sl, 0.80, 6.18, 6.50, 0.015, '', fill='2E3038')
    box(sl, 0.80, 6.38, 6.80, 0.36,
        [[('발표자 이름', dict(size=13, bold=True, color=W)),
          ('   //   소속 · 팀명   //   2026. 12.', dict(size=12, color='A1A1AA', font=MONO))]], margin=0)

    # --- Slide 2: Full-Width Stark Dark Kinetic Stripes Agenda ---
    sl = add_blank(prs, BLK)
    box(sl, 0.72, 0.44, 2.20, 0.34, [[('00 // AGENDA', dict(size=9.5, bold=True, color=BLK, font=MONO, spc=70))]], fill=LIME, align='c', margin=0)
    box(sl, 0.72, 0.86, 11.89, 0.56, [[('발표 목차', dict(size=30, bold=True, color=W))]], margin=0)
    box(sl, 0.72, 1.56, 11.89, 0.025, '', fill=LIME)

    y = 1.78
    for idx, (num, title, desc, chips) in enumerate(AGENDA):
        rh = 1.32
        hi = (idx == 2)
        box(sl, 0.72, y, 11.89, rh - 0.10, '', fill=LIME if hi else DARK2)
        box(sl, 0.98, y + 0.16, 1.05, 0.84,
            [[(num, dict(size=36, bold=True, color=BLK if hi else LIME, font=SANS))]], margin=0)
        box(sl, 2.24, y + 0.16, 4.10, 0.46,
            [[(title, dict(size=20, bold=True, color=BLK if hi else W))]], margin=0)
        box(sl, 2.24, y + 0.64, 4.60, 0.36,
            [[(desc, dict(size=11.5, color='27272A' if hi else 'A1A1AA'))]], margin=0)
        tags = chips[:4] if chips else (['37 / 40 ISA', 'CPI = 1'] if idx == 0 else ['Segment Map', '48B Frame'])
        tx_p = 7.10
        avail_p = 12.38 - tx_p
        pw_p = min(1.26, (avail_p - 0.10 * (len(tags) - 1)) / len(tags))
        for tg in tags:
            box(sl, tx_p, y + 0.40, pw_p, 0.40,
                [[(tg, dict(size=9.5, bold=True, color=W if hi else BLK, font=MONO if tg.isascii() else KR))]],
                fill=BLK if hi else LIME, align='c', margin=0)
            tx_p += pw_p + 0.10
        y += rh

    # --- Slide 3: Stark White + Carbon Black + Acid Lime Spec Sheet ---
    sl = add_blank(prs, W)
    hdr_light(sl, '01', 'RV32I CPU 스펙',
              '기본 명령 40개 중 37개를 1 cycle에 실행하는 32-bit Single-Cycle 아키텍처', 3)

    # Left Giant Black Impact Block with Acid Lime focal stat
    box(sl, 0.65, 1.92, 2.65, 5.10, '', fill=BLK)
    box(sl, 0.92, 2.18, 2.10, 0.30, [[('IMPLEMENTED', dict(size=9, bold=True, color=LIME, font=MONO, spc=80))]], margin=0)
    box(sl, 0.90, 2.48, 2.10, 0.95, [[('37', dict(size=60, bold=True, color=LIME, font=SANS))]], margin=0)
    box(sl, 0.92, 3.44, 2.10, 0.36, [[('of 40 RV32I Ops', dict(size=12, bold=True, color=W))]], margin=0)
    box(sl, 0.92, 4.02, 2.10, 0.015, '', fill='2E3038')
    for i, (k, v) in enumerate([('CPI', '1.0 Cycle'), ('WIDTH', '32-bit'), ('ROM', '804 Byte'), ('RAM', '256 Byte')]):
        ky = 4.24 + i * 0.62
        box(sl, 0.92, ky, 0.90, 0.36, [[(k, dict(size=9.5, bold=True, color='A1A1AA', font=MONO))]], margin=0)
        box(sl, 1.82, ky, 1.25, 0.36, [[(v, dict(size=11.5, bold=True, color=W, font=MONO))]], align='r', margin=0)

    # Middle Spec List
    sy = 1.96
    for idx, (k, v) in enumerate(SPEC_ITEMS):
        dim = (idx == len(SPEC_ITEMS) - 1)
        box(sl, 3.58, sy, 1.44, 0.50, [[(k, dict(size=10.5, bold=True, color=MUTED if dim else BLK))]], margin=0)
        box(sl, 5.06, sy, 3.04, 0.50, [[(v, dict(size=10.5, color=MUTED if dim else SUB))]], margin=0)
        if idx < len(SPEC_ITEMS) - 1:
            box(sl, 3.58, sy + 0.52, 4.52, 0.008, '', fill=HAIR)
        sy += 0.56

    # Right ISA Column
    iy = 1.96
    for idx_g, (gname, cnt, ops_s) in enumerate(ISA_GROUPS):
        hi = (idx_g == 0)
        box(sl, 8.38, iy + 0.06, 0.62, 0.38,
            [[(gname, dict(size=10, bold=True, color=BLK, font=MONO))]],
            fill=LIME if hi else GRAY, align='c', margin=0)
        box(sl, 9.14, iy, 3.08, 0.50, [[(ops_s, dict(size=9.8, bold=True, color=BLK, font=MONO))]], margin=0)
        box(sl, 12.24, iy, 0.44, 0.50, [[(str(cnt), dict(size=11, bold=True, color=BLK if hi else MUTED, font=MONO))]], align='r', margin=0)
        if idx_g < len(ISA_GROUPS) - 1:
            box(sl, 8.38, iy + 0.56, 4.30, 0.008, '', fill=HAIR)
        iy += 0.65
    box(sl, 8.38, 6.62, 4.30, 0.40, [[('EXCLUDED  //  FENCE · ECALL · EBREAK', dict(size=9.5, bold=True, color=MUTED, font=MONO))]], fill=GRAY, align='c', margin=0)

    # --- Slide 4: FLIPPED LAYOUT! Left Bold Control Spec + RIGHT-SIDE Datapath Diagram! ---
    sl = add_blank(prs, W)
    hdr_light(sl, '03', 'R-Type  ·  레지스터끼리 연산',
              'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정한다', 4)

    # LEFT: Bit-Field + Bold High-Contrast Control Logic
    lx, lw = 0.65, 5.45
    box(sl, lx, 1.92, lw, 0.28, [[('32-BIT INSTRUCTION FORMAT', dict(size=9.5, bold=True, color=BLK, font=MONO, spc=80))]], margin=0)
    fx = lx
    for flab, brng, bits, is_key in R_FIELDS:
        fw = lw * (bits / 32.0)
        box(sl, fx, 2.26, fw - 0.04, 0.42,
            [[(flab, dict(size=10, bold=True, color=BLK if is_key else W, font=MONO))]],
            fill=LIME if is_key else BLK, align='c', margin=0)
        box(sl, fx, 2.72, fw - 0.04, 0.22, [[(brng, dict(size=8, color=MUTED, font=MONO))]], align='c', margin=0)
        fx += fw

    box(sl, lx, 3.16, lw, 0.28, [[('CONTROL SIGNALS', dict(size=9.5, bold=True, color=BLK, font=MONO, spc=80))]], margin=0)
    box(sl, lx, 3.50, lw, 0.025, '', fill=BLK)
    cy = 3.62
    for idx, (sig, val, why, hi) in enumerate(R_CTRL):
        box(sl, lx, cy, 1.36, 0.48, [[(sig, dict(size=11, bold=True, color=BLK, font=MONO))]], margin=0)
        box(sl, lx + 1.42, cy + 0.07, 1.00, 0.34,
            [[(val, dict(size=10, bold=True, color=BLK, font=MONO))]],
            fill=LIME if hi else GRAY, align='c', margin=0)
        box(sl, lx + 2.56, cy, 2.88, 0.48, [[(why, dict(size=10.5, color=SUB))]], margin=0)
        if idx < len(R_CTRL) - 1:
            box(sl, lx, cy + 0.52, lw, 0.008, '', fill=HAIR)
        cy += 0.57

    # RIGHT: Crisp Black-Framed Datapath Plate
    box(sl, 6.42, 1.92, 6.26, 5.14, '', fill=W, line=BLK, lw=1.4)
    place_picture_fit(sl, ASSET_DATAPATH, 6.56, 2.04, 5.98, 4.90)

    # --- Slide 5: R-Type 경계값 Simulation ---
    sl = add_blank(prs, W)
    hdr_light(sl, '03', 'R-Type  ·  경계값 simulation',
              '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', 5)

    render_clean_code(sl, 0.65, 1.88, 4.18, 2.34, bg=BLK, kw_c=LIME, num_c='FACC15', txt_c=W,
                      accent_c='65A30D', accent_hi='52525B', radius=0, label_c='A1A1AA', pt=10.5,
                      badge_shape=MSO_SHAPE.RECTANGLE)

    tx, tw = 5.06, 7.62
    ry = 1.88
    for idx, (num, _, b1, b2, asm, res) in enumerate(R_CASES):
        hi = idx in (0, 3)
        box(sl, tx, ry + 0.12, 0.30, 0.28, str(idx + 1), fill=LIME if hi else BLK,
            size=10, bold=True, color=BLK if hi else W, align='c', margin=0)
        box(sl, tx + 0.46, ry, 2.48, 0.52, [[(b1, dict(size=11, bold=True, color=BLK))], [(b2, dict(size=9.5, color=MUTED))]], margin=0)
        box(sl, tx + 3.00, ry, 2.34, 0.52, [[(asm, dict(size=10, bold=True, color=SUB, font=MONO))]], margin=0)
        box(sl, tx + 5.40, ry, 2.22, 0.52, [[(res, dict(size=10.5, bold=True, color=BLK, font=MONO))]],
            fill=LIME if hi else None, align='r', mr=0.08 if hi else 0, margin=0)
        box(sl, tx, ry + 0.55, tw, 0.008 if idx < 3 else 0.025, '', fill=HAIR if idx < 3 else BLK)
        ry += 0.58

    render_clean_wave(sl, 0.65, 4.38, 12.03, 2.76, accent_c='84CC16', accent_hi='71717A',
                      frame_fill='000000', frame_line=BLK, frame_lw=1.4, frame_radius=0,
                      badge_shape=MSO_SHAPE.RECTANGLE,
                      caption='VERDI WAVEFORM  //  255 – 315 ns  //  R-TYPE BOUNDARY', caption_c=LIME)

    out = os.path.join(SOURCE_DIR, '03_Bold_Poster_Noir.pptx')
    prs.save(out)
    return out


# ==============================================================================
# 04. SOFT ORGANIC MINIMAL (감성 웜 미니멀 / 캔바 · 미리캔버스 베스트셀러)
# - Cover: Upper Panoramic Rounded Organic Silk-Mesh Banner + Serene Lower Editorial Typography
# - Agenda: 4 Airy Rounded Pastel Vertical Pillars on Warm Cream
# - Palette: Warm Cream #FBF8F3 + Sage #3D6B59 + Terracotta Clay #C96A4B + Espresso #231F1D
# ==============================================================================
def build_04_organic_minimal():
    BG, CARD, HAIR = 'FBF8F3', 'FFFFFF', 'E7DFD3'
    INK, SUB, MUTED = '231F1D', '5C534B', '8E8479'
    SAGE, SAGE_LT = '3D6B59', 'E7F0EC'
    CLAY, CLAY_LT = 'C96A4B', 'F9EAE4'
    SAND_LT = 'F3ECE1'
    SHD = dict(blur_pt=16, dist_pt=5, dir_deg=90, color='5C534B', alpha_pct=6)

    prs = new_prs('04 Soft Organic Minimal', dict(
        dk1=INK, lt1=BG, dk2=SUB, lt2=CARD,
        accent1=SAGE, accent2=CLAY, accent3='B8956A', accent4='6B8E7E',
        accent5=SAND_LT, accent6=MUTED, hlink=SAGE, folHlink=CLAY
    ))

    def hdr(sl, tag, title, sub, pg):
        box(sl, 0.70, 0.38, 2.35, 0.32,
            [[(tag, dict(size=9.5, bold=True, color=SAGE))]],
            fill=SAGE_LT, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
        box(sl, 11.75, 0.38, 0.88, 0.32,
            [[(f'{pg:02d} / 05', dict(size=9.5, bold=True, color=MUTED, font=MONO))]],
            fill=SAND_LT, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
        box(sl, 0.70, 0.78, 11.93, 0.48, [[(title, dict(size=25, bold=True, color=INK))]], margin=0)
        if sub:
            box(sl, 0.70, 1.28, 11.93, 0.30, [[(sub, dict(size=12.5, color=SUB))]], margin=0)

    # --- Slide 1: UPPER PANORAMIC ROUNDED EDITORIAL BANNER + LOWER SERENE TITLE ---
    sl = add_blank(prs, BG)
    # Panoramic silk-mesh Bauhaus banner across top 48% with warm rounded frame!
    place_picture_cover(sl, ART_04, 0.65, 0.55, 12.03, 3.40)
    box(sl, 0.65, 0.55, 12.03, 3.40, '', line=HAIR, lw=0.8)

    # Lower half balanced editorial title + right metadata block
    box(sl, 0.70, 4.30, 2.75, 0.32,
        [[('HARDWARE ARCHITECTURE', dict(size=9, bold=True, color=CLAY, font=MONO, spc=80))]],
        fill=CLAY_LT, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
    box(sl, 0.68, 4.74, 7.60, 0.86,
        [[('RV32I Single-Cycle CPU', dict(size=42, bold=True, color=INK, font=SERIF))]], margin=0)
    box(sl, 0.70, 5.66, 7.60, 0.52,
        [[('설계 및 경계값 · 전체 파형 검증', dict(size=22, bold=True, color=SAGE))]], margin=0)

    # Right clean vertical metadata panel below banner
    box(sl, 8.75, 4.30, 3.93, 2.48, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.10, shadow=SHD)
    for i, (ml, mv) in enumerate([('PRESENTER', '발표자 이름'), ('AFFILIATION', '소속 / 팀명'), ('DATE', '2026. 12.')]):
        my = 4.56 + i * 0.70
        box(sl, 9.06, my, 1.20, 0.40, [[(ml, dict(size=8.5, bold=True, color=MUTED, font=MONO))]], margin=0)
        box(sl, 10.30, my, 2.15, 0.40, [[(mv, dict(size=12.5, bold=True, color=INK))]], align='r', margin=0)
        if i < 2:
            box(sl, 9.06, my + 0.52, 3.32, 0.008, '', fill=HAIR)

    # --- Slide 2: 4 Airy Rounded Pastel Vertical Pillars ---
    sl = add_blank(prs, BG)
    hdr(sl, '00 · 발표 목차', '발표 구성', '네 단계 흐름으로 CPU 구조와 검증 결과를 차분하게 살펴봅니다', 2)

    fills = [SAGE_LT, SAND_LT, CLAY_LT, CARD]
    accs  = [SAGE, '8C7051', CLAY, SAGE]
    cw, gap = 2.80, 0.24
    for idx, ((num, title, desc, chips), cf, ac) in enumerate(zip(AGENDA, fills, accs)):
        cx = 0.70 + idx * (cw + gap)
        box(sl, cx, 1.80, cw, 5.18, '', fill=cf, line=HAIR if cf == CARD else None, lw=0.8,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.10, shadow=SHD if cf == CARD else None)
        box(sl, cx + 0.28, 2.08, 0.64, 0.42,
            [[(num, dict(size=15, bold=True, color='FFFFFF', font=SERIF))]],
            fill=ac, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.45)
        box(sl, cx + 0.28, 2.68, cw - 0.56, 0.48, [[(title, dict(size=17, bold=True, color=INK))]], margin=0)
        box(sl, cx + 0.28, 3.22, cw - 0.56, 0.76, [[(desc, dict(size=11, color=SUB))]], anchor='t', margin=0)
        items = chips[:5] if chips else (['37 / 40 명령어', 'CPI = 1 구조', 'ROM · RAM 사양'] if idx == 0 else ['메모리 영역', '48B Stack Frame', '함수 호출 흐름'])
        for k, it in enumerate(items):
            box(sl, cx + 0.28, 4.24 + k * 0.48, cw - 0.56, 0.38,
                [[(it, dict(size=10.5, bold=True, color=ac, font=MONO if it.isascii() else KR))]],
                fill=CARD if cf != CARD else SAND_LT, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.45)

    # --- Slide 3: Warm Organic Spec + Sage/Clay Cards ---
    sl = add_blank(prs, BG)
    hdr(sl, '01 · CPU 스펙', 'RV32I CPU 스펙',
        'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32-bit CPU입니다', 3)

    box(sl, 0.70, 1.76, 5.82, 5.32, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, shadow=SHD)
    box(sl, 0.98, 1.96, 5.26, 0.30, [[('하드웨어 사양', dict(size=13.5, bold=True, color=SAGE))]], margin=0)
    sy = 2.38
    for idx, (k, v) in enumerate(SPEC_ITEMS):
        dim = (idx == len(SPEC_ITEMS) - 1)
        box(sl, 0.98, sy, 1.58, 0.44, [[(k, dict(size=11, bold=True, color=MUTED if dim else INK))]], margin=0)
        box(sl, 2.62, sy, 3.64, 0.44, [[(v, dict(size=11, color=MUTED if dim else SUB))]], margin=0)
        if idx < len(SPEC_ITEMS) - 1:
            box(sl, 0.98, sy + 0.47, 5.26, 0.008, '', fill=HAIR)
        sy += 0.50

    # Right Top: Twin Warm Pastel Stat Pills
    box(sl, 6.78, 1.76, 2.80, 1.18, '', fill=SAGE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
    box(sl, 7.04, 1.92, 2.28, 0.52, [[('37 / 40', dict(size=26, bold=True, color='FFFFFF', font=SERIF))]], margin=0)
    box(sl, 7.04, 2.48, 2.28, 0.30, [[('구현 명령어 (RV32I)', dict(size=11, color=SAGE_LT))]], margin=0)

    box(sl, 9.82, 1.76, 2.81, 1.18, '', fill=CLAY_LT, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
    box(sl, 10.08, 1.92, 2.28, 0.52, [[('CPI = 1', dict(size=26, bold=True, color=CLAY, font=SERIF))]], margin=0)
    box(sl, 10.08, 2.48, 2.28, 0.30, [[('Single-Cycle 실행', dict(size=11, bold=True, color=SUB))]], margin=0)

    # Right Bottom: Warm ISA Card
    box(sl, 6.78, 3.16, 5.85, 3.92, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, shadow=SHD)
    iy = 3.38
    for idx_g, (gname, cnt, ops_s) in enumerate(ISA_GROUPS):
        hi = (idx_g == 0)
        box(sl, 7.04, iy + 0.04, 0.64, 0.34,
            [[(gname, dict(size=10, bold=True, color='FFFFFF' if hi else SAGE, font=MONO))]],
            fill=CLAY if hi else SAGE_LT, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.4)
        box(sl, 7.82, iy, 4.10, 0.42, [[(ops_s, dict(size=10, bold=True, color=INK, font=MONO))]], margin=0)
        box(sl, 11.98, iy, 0.42, 0.42, [[(str(cnt), dict(size=11, bold=True, color=CLAY if hi else MUTED, font=SERIF))]], align='r', margin=0)
        iy += 0.46
    box(sl, 7.04, 6.66, 5.36, 0.28, [[('미구현  ·  FENCE · ECALL · EBREAK', dict(size=10, color=MUTED))]], margin=0)

    # --- Slide 4: R-Type Datapath (Warm Matted Card) ---
    sl = add_blank(prs, BG)
    hdr(sl, '03 · Data path', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정합니다', 4)

    box(sl, 0.70, 1.76, 6.20, 5.32, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07, shadow=SHD)
    place_picture_fit(sl, ASSET_DATAPATH, 0.86, 1.92, 5.88, 5.00)

    rx, rw = 7.18, 5.45
    box(sl, rx, 1.76, rw, 1.24, '', fill=SAND_LT, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.10)
    box(sl, rx + 0.24, 1.90, rw - 0.48, 0.26, [[('32-bit 명령어 형식', dict(size=11, bold=True, color=INK))]], margin=0)
    fx, ftot = rx + 0.24, rw - 0.48
    for flab, brng, bits, is_key in R_FIELDS:
        fw = ftot * (bits / 32.0)
        box(sl, fx, 2.24, fw - 0.04, 0.38,
            [[(flab, dict(size=10, bold=True, color='FFFFFF' if is_key else INK, font=MONO))]],
            fill=CLAY if is_key else CARD, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.30)
        box(sl, fx, 2.66, fw - 0.04, 0.22, [[(brng, dict(size=8, color=MUTED, font=MONO))]], align='c', margin=0)
        fx += fw

    box(sl, rx, 3.20, rw, 3.88, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, shadow=SHD)
    box(sl, rx + 0.24, 3.38, rw - 0.48, 0.28, [[('제어 신호 및 설계 근거', dict(size=12, bold=True, color=SAGE))]], margin=0)
    cy = 3.78
    for idx, (sig, val, why, hi) in enumerate(R_CTRL):
        box(sl, rx + 0.24, cy, 1.32, 0.44, [[(sig, dict(size=11, bold=True, color=INK, font=MONO))]], margin=0)
        box(sl, rx + 1.60, cy + 0.06, 0.98, 0.32,
            [[(val, dict(size=10, bold=True, color='FFFFFF' if hi else SAGE, font=MONO))]],
            fill=CLAY if hi else SAGE_LT, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.45)
        box(sl, rx + 2.72, cy, 2.48, 0.44, [[(why, dict(size=10.5, color=SUB))]], margin=0)
        if idx < len(R_CTRL) - 1:
            box(sl, rx + 0.24, cy + 0.48, rw - 0.48, 0.008, '', fill=HAIR)
        cy += 0.52

    # --- Slide 5: R-Type 경계값 Simulation ---
    sl = add_blank(prs, BG)
    hdr(sl, '03 · 경계값 검증', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같습니다', 5)

    render_clean_code(sl, 0.70, 1.72, 4.18, 2.42, bg='2A2420', kw_c='E6B39A', num_c='F3D08A', txt_c='FAF6F0',
                      accent_c=CLAY, accent_hi=SAGE, radius=0.07, label_c='A69A8E', pt=10.5, shadow=SHD)

    tx, tw = 5.10, 7.53
    box(sl, tx, 1.72, tw, 2.42, '', fill=CARD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07, shadow=SHD)
    ry = 1.84
    for idx, (num, _, b1, b2, asm, res) in enumerate(R_CASES):
        hi = idx in (0, 3)
        box(sl, tx + 0.22, ry + 0.13, 0.28, 0.28, str(idx + 1), fill=CLAY if hi else SAGE,
            shape=MSO_SHAPE.OVAL, size=10, bold=True, color='FFFFFF', align='c', margin=0)
        box(sl, tx + 0.64, ry, 2.40, 0.52, [[(b1, dict(size=11, bold=True, color=INK))], [(b2, dict(size=9.5, color=MUTED))]], margin=0)
        box(sl, tx + 3.10, ry, 2.20, 0.52, [[(asm, dict(size=10, bold=True, color=SUB, font=MONO))]], margin=0)
        box(sl, tx + 5.34, ry, 1.98, 0.52, [[(res, dict(size=10.5, bold=True, color=CLAY if hi else SAGE, font=MONO))]], align='r', margin=0)
        if idx < 3:
            box(sl, tx + 0.22, ry + 0.54, tw - 0.44, 0.008, '', fill=HAIR)
        ry += 0.56

    render_clean_wave(sl, 0.70, 4.30, 11.93, 2.82, accent_c=CLAY, accent_hi=SAGE,
                      frame_fill='000000', frame_radius=0.06, shadow=SHD,
                      caption='VERDI WAVEFORM  ·  255 – 315 ns  ·  R-TYPE BOUNDARY', caption_c='E6D8C7')

    out = os.path.join(SOURCE_DIR, '04_Soft_Organic_Minimal.pptx')
    prs.save(out)
    return out


# ==============================================================================
# 05. ACADEMIC EXECUTIVE (MIT · 스탠포드 · IEEE 세미나 — 딥 옥스퍼드 네이비 & 크림슨)
# - Cover: Top 46% Deep Oxford Navy Architectural Banner + Crimson Seam + Bottom 54% Crisp White 3-Col Summary
# - Content: Ultra-clear projector-grade academic design (zero clutter, maximum authority)
# ==============================================================================
def build_05_academic_exec():
    BG, TINT, HAIR = 'FFFFFF', 'F4F6F9', 'DCE2EA'
    NAVY, INK, SUB, MUTED = '102038', '111827', '374151', '6B7280'
    CRIM, CRIM_LT = 'B91C1C', 'FEF2F2'
    prs = new_prs('05 Academic Executive', dict(
        dk1=INK, lt1=BG, dk2=NAVY, lt2=TINT,
        accent1=NAVY, accent2=CRIM, accent3='2563EB', accent4='0F766E',
        accent5='475569', accent6=MUTED, hlink=NAVY, folHlink=CRIM
    ))

    def hdr(sl, sec_label, title, sub, pg):
        # Clean Oxford Navy top header bar with subtle crimson accent
        box(sl, 0.00, 0.00, 13.333, 0.92, '', fill=NAVY)
        box(sl, 0.00, 0.92, 13.333, 0.055, '', fill=CRIM)
        box(sl, 0.65, 0.14, 9.50, 0.64, [[(title, dict(size=24, bold=True, color='FFFFFF'))]], margin=0)
        box(sl, 10.20, 0.24, 2.48, 0.44,
            [[(sec_label, dict(size=9.5, bold=True, color='FCA5A5', font=MONO))],
             [(f'Slide {pg:02d} / 05', dict(size=9.5, color='CBD5E1', font=MONO))]], align='r', margin=0)
        if sub:
            box(sl, 0.00, 0.975, 13.333, 0.46, '', fill=TINT)
            box(sl, 0.00, 1.435, 13.333, 0.012, '', fill=HAIR)
            box(sl, 0.65, 0.975, 12.03, 0.46,
                [[('요약  |  ', dict(size=11, bold=True, color=CRIM)), (sub, dict(size=12.5, bold=True, color=NAVY))]], margin=0)

    # --- Slide 1: TOP 46% DEEP OXFORD NAVY BANNER + BOTTOM 54% WHITE 3-COLUMN SUMMARY ---
    sl = add_blank(prs, BG)
    place_picture_cover(sl, ART_05, 0.00, 0.00, 13.333, 3.55)
    box(sl, 0.00, 3.55, 13.333, 0.08, '', fill=CRIM)

    # Top Navy Banner Title
    box(sl, 0.85, 0.56, 7.50, 0.28,
        [[('PROCESSOR ARCHITECTURE TECHNICAL REPORT   ·   SYSTEMVERILOG RTL',
           dict(size=9.5, bold=True, color='93C5FD', font=MONO, spc=90))]], margin=0)
    box(sl, 0.85, 1.06, 11.40, 0.96,
        [[('RV32I Single-Cycle CPU', dict(size=48, bold=True, color='FFFFFF', font=SERIF))]], margin=0)
    box(sl, 0.85, 2.12, 11.40, 0.66,
        [[('설계 및 경계값 · 전체 파형 검증', dict(size=26, bold=True, color='E2E8F0'))]], margin=0)

    # Bottom Crisp White 3-Column Executive Summary
    cols = [
        ('01', 'ARCHITECTURE SPEC', 'RV32I 기본 명령 40개 중 37개 구현\nSingle-Cycle (CPI = 1) · ROM 804B · RAM 256B'),
        ('02', 'BOUNDARY VERIFICATION', '9종 명령어 타입별 Data Path & 제어 근거\n부호·오버플로우·주소 경계값 중심 검증'),
        ('03', 'FULL-PROGRAM TRACE', '실제 C 코드 (func.c · bubble_sort) 빌드\n어셈블리·스택 프레임·Verdi 전 구간 파형 분석'),
    ]
    for i, (cn, ct, cb) in enumerate(cols):
        cx = 0.85 + i * 3.98
        box(sl, cx, 4.06, 0.50, 0.34, [[(cn, dict(size=12, bold=True, color='FFFFFF', font=MONO))]], fill=CRIM if i == 0 else NAVY, align='c', margin=0)
        box(sl, cx + 0.64, 4.08, 3.00, 0.30, [[(ct, dict(size=10, bold=True, color=NAVY, font=MONO, spc=40))]], margin=0)
        box(sl, cx, 4.56, 3.66, 0.96, [[(cb, dict(size=11.5, color=SUB))]], anchor='t', margin=0)
        if i < 2:
            box(sl, cx + 3.80, 4.10, 0.012, 1.40, '', fill=HAIR)

    # Formal Bottom Metadata Bar
    box(sl, 0.85, 6.08, 11.63, 0.015, '', fill=NAVY)
    for i, (ml, mv) in enumerate([('PRESENTER', '발표자 이름'), ('AFFILIATION', '소속 / 팀명'), ('DATE', '2026. 12.')]):
        mx = 0.85 + i * 3.98
        box(sl, mx, 6.26, 3.60, 0.24, [[(ml, dict(size=8.5, bold=True, color=MUTED, font=MONO, spc=80))]], margin=0)
        box(sl, mx, 6.52, 3.60, 0.36, [[(mv, dict(size=13.5, bold=True, color=NAVY))]], margin=0)

    # --- Slide 2: Formal Executive 2-Column Agenda ---
    sl = add_blank(prs, BG)
    hdr(sl, 'CONTENTS', '발표 목차', '프로세서 사양 정의부터 메모리 구조, 9종 명령어 검증, C 프로그램 전체 실행까지', 2)

    # Left Oxford Navy Executive Scope Card
    box(sl, 0.65, 1.76, 3.65, 5.26, '', fill=NAVY)
    box(sl, 0.95, 2.06, 3.05, 0.30, [[('PRESENTATION SCOPE', dict(size=9.5, bold=True, color='FCA5A5', font=MONO, spc=80))]], margin=0)
    box(sl, 0.95, 2.48, 3.05, 1.50,
        [[('32-bit RV32I 코어의 하드웨어 구조와 제어 로직 설계 근거를 제시하고, 경계값 및 실제 C 프로그램 실행 파형으로 동작을 입증합니다.',
           dict(size=12, color='E2E8F0'))]], anchor='t', margin=0)
    box(sl, 0.95, 4.30, 3.05, 0.012, '', fill='2C446B')
    for i, (k, v) in enumerate([('ISA', 'RV32I (37 / 40)'), ('Architecture', 'Single-Cycle'), ('Memory', '804B ROM / 256B RAM'), ('Verification', 'Synopsys Verdi')]):
        ky = 4.54 + i * 0.56
        box(sl, 0.95, ky, 1.30, 0.34, [[(k, dict(size=10, color='93C5FD', font=MONO))]], margin=0)
        box(sl, 2.25, ky, 1.75, 0.34, [[(v, dict(size=10.5, bold=True, color='FFFFFF', font=MONO))]], align='r', margin=0)

    # Right Clean Numbered Academic TOC
    y = 1.78
    for idx, (num, title, desc, chips) in enumerate(AGENDA):
        rh = 1.34 if chips else 1.18
        box(sl, 4.70, y + 0.06, 0.68, 0.48, [[(num, dict(size=16, bold=True, color='FFFFFF', font=SERIF))]],
            fill=CRIM if idx == 2 else NAVY, align='c', margin=0)
        box(sl, 5.60, y + 0.04, 7.05, 0.42, [[(title, dict(size=18.5, bold=True, color=NAVY))]], margin=0)
        box(sl, 5.60, y + 0.48, 7.05, 0.32, [[(desc, dict(size=11.5, color=SUB))]], margin=0)
        if chips:
            box(sl, 5.60, y + 0.84, 7.05, 0.30,
                [[('  ·  '.join(chips), dict(size=10, bold=True, color=CRIM if idx == 3 else NAVY,
                                             font=MONO if chips[0].isascii() else KR))]], margin=0)
        y += rh
        if idx < 3:
            box(sl, 4.70, y - 0.08, 7.98, 0.01, '', fill=HAIR)

    # --- Slide 3: Authoritative Academic Spec Tables ---
    sl = add_blank(prs, BG)
    hdr(sl, 'SECTION 01', 'RV32I CPU 스펙',
        'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32-bit Single-Cycle CPU', 3)

    # Left Table
    box(sl, 0.65, 1.70, 5.88, 0.36, [[('  Table 1.  하드웨어 사양', dict(size=10.5, bold=True, color='FFFFFF'))]], fill=NAVY, margin=0)
    sy = 2.06
    for idx, (k, v) in enumerate(SPEC_ITEMS):
        dim = (idx == len(SPEC_ITEMS) - 1)
        box(sl, 0.65, sy, 1.68, 0.54, [[(k, dict(size=11, bold=True, color=MUTED if dim else NAVY))]],
            fill=TINT if idx % 2 == 0 else BG, line=HAIR, lw=0.5, ml=0.12, margin=0)
        box(sl, 2.33, sy, 4.20, 0.54, [[(v, dict(size=11, color=MUTED if dim else INK))]],
            fill=TINT if idx % 2 == 0 else BG, line=HAIR, lw=0.5, ml=0.12, margin=0)
        sy += 0.54

    # Right Table
    box(sl, 6.80, 1.70, 5.88, 0.36, [[('  Table 2.  지원 명령어 37종', dict(size=10.5, bold=True, color='FFFFFF'))]], fill=NAVY, margin=0)
    iy = 2.12
    for idx_g, (gname, cnt, ops_s) in enumerate(ISA_GROUPS):
        hi = (idx_g == 0)
        box(sl, 6.80, iy, 0.68, 0.54, [[(gname, dict(size=11, bold=True, color='FFFFFF', font=MONO))]],
            fill=CRIM if hi else NAVY, align='c', margin=0)
        box(sl, 7.48, iy, 4.62, 0.54, [[(ops_s, dict(size=10, bold=True, color=INK, font=MONO))]],
            fill=CRIM_LT if hi else (TINT if idx_g % 2 == 0 else BG), line=HAIR, lw=0.5, ml=0.12, margin=0)
        box(sl, 12.10, iy, 0.58, 0.54, [[(str(cnt), dict(size=11.5, bold=True, color=CRIM if hi else NAVY, font=MONO))]],
            fill=TINT, line=HAIR, lw=0.5, align='c', margin=0)
        iy += 0.60
    box(sl, 6.80, iy + 0.08, 5.88, 0.44,
        [[('미구현 (3종)  :  ', dict(size=10.5, bold=True, color=CRIM)), ('FENCE · ECALL · EBREAK', dict(size=10.5, color=SUB, font=MONO))]],
        fill=TINT, line=HAIR, lw=0.8, align='c', margin=0)

    # --- Slide 4: Formal Academic Datapath Plate + Truth Table ---
    sl = add_blank(prs, BG)
    hdr(sl, 'SECTION 03', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정한다', 4)

    box(sl, 0.65, 1.70, 6.24, 0.34, [[('  Fig. 3.1  R-Type Single-Cycle Datapath', dict(size=10, bold=True, color='FFFFFF'))]], fill=NAVY, margin=0)
    box(sl, 0.65, 2.04, 6.24, 5.04, '', fill=BG, line=NAVY, lw=1.0)
    place_picture_fit(sl, ASSET_DATAPATH, 0.78, 2.16, 5.98, 4.80)

    rx, rw = 7.16, 5.52
    box(sl, rx, 1.70, rw, 0.34, [[('  32-bit Instruction Encoding', dict(size=10, bold=True, color='FFFFFF'))]], fill=NAVY, margin=0)
    fx = rx
    for flab, brng, bits, is_key in R_FIELDS:
        fw = rw * (bits / 32.0)
        box(sl, fx, 2.08, fw, 0.40,
            [[(flab, dict(size=10, bold=True, color='FFFFFF' if is_key else NAVY, font=MONO))]],
            fill=CRIM if is_key else TINT, line=HAIR, lw=0.75, align='c', margin=0)
        box(sl, fx, 2.50, fw, 0.24, [[(brng, dict(size=8, color=MUTED, font=MONO))]], align='c', margin=0)
        fx += fw

    box(sl, rx, 2.94, rw, 0.34, [[('  Control Signal Truth Table', dict(size=10, bold=True, color='FFFFFF'))]], fill=NAVY, margin=0)
    cy = 3.28
    for idx, (sig, val, why, hi) in enumerate(R_CTRL):
        rh = 0.63
        bg_r = CRIM_LT if hi else (TINT if idx % 2 == 0 else BG)
        box(sl, rx, cy, 1.40, rh, [[(sig, dict(size=11, bold=True, color=NAVY, font=MONO))]], fill=bg_r, line=HAIR, lw=0.5, ml=0.10, margin=0)
        box(sl, rx + 1.40, cy, 1.04, rh, [[(val, dict(size=11, bold=True, color=CRIM if hi else NAVY, font=MONO))]], fill=bg_r, line=HAIR, lw=0.5, align='c', margin=0)
        box(sl, rx + 2.44, cy, 3.08, rh, [[(why, dict(size=10.5, color=INK))]], fill=bg_r, line=HAIR, lw=0.5, ml=0.10, margin=0)
        cy += rh

    # --- Slide 5: R-Type 경계값 Simulation ---
    sl = add_blank(prs, BG)
    hdr(sl, 'SECTION 03', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', 5)

    render_clean_code(sl, 0.65, 1.68, 4.18, 2.44, bg=NAVY, kw_c='93C5FD', num_c='FDE047', txt_c='F8FAFC',
                      accent_c=CRIM, accent_hi='3B82F6', radius=0.02, label_c='94A3B8', pt=10.5,
                      badge_shape=MSO_SHAPE.RECTANGLE)

    tx, tw = 5.06, 7.62
    box(sl, tx, 1.68, tw, 0.32, '', fill=NAVY)
    for ox, cw, ch in [(0.00, 0.42, '#'), (0.42, 2.46, '경계값과 근거'), (2.88, 2.38, 'asm'), (5.26, 2.36, '결과 (simulation)')]:
        box(sl, tx + ox, 1.68, cw, 0.32, [[(ch, dict(size=10, bold=True, color='FFFFFF'))]], align='c', margin=0)
    ry = 2.00
    rrh = 2.12 / 4
    for idx, (num, _, b1, b2, asm, res) in enumerate(R_CASES):
        hi = idx in (0, 3)
        bg_r = TINT if idx % 2 == 1 else BG
        box(sl, tx, ry, 0.42, rrh, [[(str(idx + 1), dict(size=10.5, bold=True, color='FFFFFF', font=MONO))]],
            fill=CRIM if hi else NAVY, align='c', margin=0)
        box(sl, tx + 0.42, ry, 2.46, rrh, [[(b1, dict(size=10.5, bold=True, color=NAVY))], [(b2, dict(size=9, color=SUB))]],
            fill=bg_r, line=HAIR, lw=0.5, ml=0.08, margin=0)
        box(sl, tx + 2.88, ry, 2.38, rrh, [[(asm, dict(size=10, bold=True, color=INK, font=MONO))]],
            fill=bg_r, line=HAIR, lw=0.5, ml=0.08, margin=0)
        box(sl, tx + 5.26, ry, 2.36, rrh, [[(res, dict(size=10.5, bold=True, color=CRIM if hi else NAVY, font=MONO))]],
            fill=bg_r, line=HAIR, lw=0.5, align='r', mr=0.10, margin=0)
        ry += rrh

    render_clean_wave(sl, 0.65, 4.28, 12.03, 2.84, accent_c=CRIM, accent_hi='3B82F6',
                      frame_fill='000000', frame_line=NAVY, frame_lw=1.2, frame_radius=0,
                      badge_shape=MSO_SHAPE.RECTANGLE,
                      caption='Fig. 3.2  ·  Verdi Boundary Simulation Waveform (255 – 315 ns)', caption_c='CBD5E1')

    out = os.path.join(SOURCE_DIR, '05_Academic_Executive.pptx')
    prs.save(out)
    return out


if __name__ == '__main__':
    for fn in (build_01_toss, build_02_blueprint_dark, build_03_poster_noir,
               build_04_organic_minimal, build_05_academic_exec):
        p = fn()
        print('Generated:', p)
