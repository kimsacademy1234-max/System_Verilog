# Generate 5 genuinely distinct, ultra-clean RV32I CPU design candidates inside ../source/
import os
from pptx.enum.shapes import MSO_SHAPE
from cand_core import (
    SOURCE_DIR, ASSET_DATAPATH, KR, MONO, SERIF, SANS,
    AGENDA_ITEMS, SPEC_ROWS, ISA_GROUPS, R_BITFIELDS, R_OPS_PAIRS, R_CTRL_SIGNALS, R_CASES,
    new_prs, add_blank, box, line_conn, place_picture_fit,
    render_code_panel, render_wave_with_badges
)

os.makedirs(SOURCE_DIR, exist_ok=True)


# ==============================================================================
# CANDIDATE 01 : SWISS MONOLITH (스위스 타이포그래피 / 바우하우스 엔지니어링)
# - Pure white #FFFFFF, stark carbon #111111, single Signal Vermilion #E12D1C
# - Zero border-radius (razor sharp), academic booktabs tables, visible structural grid
# ==============================================================================
def build_01_swiss():
    W, BLK, INK, MUTED, LINE, TINT, RED = 'FFFFFF', '111111', '1A1A1A', '666666', 'D4D4D4', 'F5F5F5', 'E12D1C'
    prs = new_prs('01 Swiss Monolith', dict(
        dk1=BLK, lt1=W, dk2='262626', lt2=TINT,
        accent1=RED, accent2='111111', accent3='525252', accent4='737373',
        accent5='A3A3A3', accent6='D4D4D4', hlink=RED, folHlink='525252'
    ))

    def hdr(sl, sec_no, sec_name, title, concl, pg):
        # Stark 2pt black top bar + vermilion block at left
        box(sl, 0.50, 0.28, 12.33, 0.03, '', fill=BLK)
        box(sl, 0.50, 0.28, 0.65, 0.03, '', fill=RED)
        # Running micro-header
        box(sl, 0.50, 0.36, 6.0, 0.22,
            [[(f'{sec_no}  /  {sec_name}', dict(size=8.5, bold=True, color=RED, font=MONO, spc=80))]], margin=0)
        box(sl, 9.80, 0.36, 3.03, 0.22,
            [[(f'RV32I SINGLE-CYCLE CPU   ·   {pg:02d}', dict(size=8.5, color=MUTED, font=MONO))]], align='r', margin=0)
        # Bold Swiss title
        box(sl, 0.50, 0.58, 12.33, 0.44,
            [[(title, dict(size=22, bold=True, color=BLK, font=KR))]], margin=0)
        # Stark hairline + one-line takeaway (no heavy box!)
        box(sl, 0.50, 1.07, 12.33, 0.012, '', fill=LINE)
        if concl:
            box(sl, 0.50, 1.15, 0.14, 0.14, '', fill=RED)
            box(sl, 0.72, 1.09, 12.11, 0.28,
                [[(concl, dict(size=12.5, bold=True, color='333333'))]], margin=0)
            box(sl, 0.50, 1.40, 12.33, 0.012, '', fill=BLK)

    # --- Slide 1: Swiss Poster Grid Cover ---
    sl = add_blank(prs, W)
    # Subtle structural Swiss vertical hairlines
    for gx in (0.50, 4.61, 8.72, 12.83):
        box(sl, gx, 0.00, 0.01, 7.50, '', fill='EFEFEF')
    # Top stark black bar + vermilion square
    box(sl, 0.50, 0.45, 12.33, 0.04, '', fill=BLK)
    box(sl, 0.50, 0.62, 5.5, 0.28,
        [[('TECHNICAL SPECIFICATION  ·  SYSTEMVERILOG RTL', dict(size=9.5, bold=True, color=MUTED, font=MONO, spc=100))]], margin=0)
    box(sl, 10.20, 0.62, 2.63, 0.28,
        [[('REV. 2026 / RV32I', dict(size=9.5, bold=True, color=BLK, font=MONO))]], align='r', margin=0)

    # Vermilion Swiss signal block + monumental typography
    box(sl, 0.50, 1.32, 0.26, 2.55, '', fill=RED)
    box(sl, 1.00, 1.24, 11.8, 1.15,
        [[('RV32I', dict(size=72, bold=True, color=BLK, font=SANS))]], margin=0, anchor='b')
    box(sl, 1.00, 2.40, 11.8, 0.72,
        [[('Single-Cycle CPU 설계 및 검증', dict(size=34, bold=True, color=BLK, font=KR))]], margin=0, anchor='t')
    box(sl, 1.00, 3.22, 9.2, 0.65,
        [[('37개 기본 명령어 데이터패스 구현 · 경계값 시뮬레이션 · func.c 전 구간 파형 검증',
           dict(size=14, color=MUTED))]], margin=0, anchor='t')

    # Swiss horizontal rule dividing poster into upper title / lower data grid
    box(sl, 0.50, 4.38, 12.33, 0.03, '', fill=BLK)

    # 3 Stark Swiss Data Columns (bottom left) + Metadata Column (bottom right)
    stats = [
        ('32-BIT', 'BASE ISA ARCHITECTURE', 'RV32I Little-Endian · 32 Regs'),
        ('37 / 40', 'IMPLEMENTED OPS', 'R · I · IL · S · B · J · JL · U'),
        ('CPI = 1', 'SINGLE-CYCLE CORE', 'ROM 804 B · RAM 256 B · Verdi'),
    ]
    for i, (big, k1, k2) in enumerate(stats):
        sx = 0.50 + i * 2.74
        box(sl, sx, 4.62, 2.55, 0.66,
            [[(big, dict(size=30, bold=True, color=RED if i == 1 else BLK, font=SANS))]], margin=0)
        box(sl, sx, 5.34, 2.55, 0.24,
            [[(k1, dict(size=8.5, bold=True, color=BLK, font=MONO, spc=60))]], margin=0)
        box(sl, sx, 5.58, 2.55, 0.30,
            [[(k2, dict(size=10, color=MUTED))]], margin=0)

    # Metadata block at bottom-right (x=8.72..12.83)
    box(sl, 8.72, 4.62, 4.11, 2.20, '', fill=TINT)
    box(sl, 8.72, 4.62, 4.11, 0.04, '', fill=RED)
    meta = [('PRESENTER', '발표자 이름'), ('AFFILIATION', '소속 / 팀명'), ('DATE', '2026. 12.')]
    for idx, (ml, mv) in enumerate(meta):
        my = 4.86 + idx * 0.62
        box(sl, 8.98, my, 1.30, 0.36, [[(ml, dict(size=8.5, bold=True, color=MUTED, font=MONO))]], margin=0)
        box(sl, 10.30, my, 2.35, 0.36, [[(mv, dict(size=12.5, bold=True, color=BLK))]], margin=0)
        if idx < 2:
            box(sl, 8.98, my + 0.46, 3.60, 0.01, '', fill=LINE)
    box(sl, 0.50, 7.05, 12.33, 0.015, '', fill=BLK)

    # --- Slide 2: Swiss Typographic Index Table Agenda ---
    sl = add_blank(prs, W)
    hdr(sl, '00', 'INDEX', '발표 목차', 'RV32I 프로세서의 아키텍처 스펙부터 9개 타입 경계값 검증, C 프로그램 전체 실행 파형까지 다룬다', 2)

    y = 1.68
    for idx, (num, title, desc, chips) in enumerate(AGENDA_ITEMS):
        rh = 1.46 if chips else 1.12
        # Giant Swiss index number
        box(sl, 0.50, y + 0.06, 1.05, 0.72,
            [[(num, dict(size=34, bold=True, color=RED if idx == 2 else BLK, font=SANS))]], margin=0)
        # Chapter title
        box(sl, 1.75, y + 0.14, 3.60, 0.54,
            [[(title, dict(size=18, bold=True, color=BLK))]], margin=0)
        # Description + sharp monochrome chips
        box(sl, 5.55, y + 0.16, 7.28, 0.42,
            [[(desc, dict(size=12.5, color='444444'))]], margin=0)
        if chips:
            cx = 5.55
            cw = (7.28 - 0.08 * (len(chips) - 1)) / len(chips)
            for ch in chips:
                box(sl, cx, y + 0.74, cw, 0.38,
                    [[(ch, dict(size=10.5 if len(ch) < 6 else 9.5, bold=True,
                                color=BLK, font=MONO if ch.isascii() else KR))]],
                    fill=TINT, line=BLK, lw=0.75, align='c', margin=0)
                cx += cw + 0.08
        y += rh
        box(sl, 0.50, y - 0.06, 12.33, 0.012 if idx < 3 else 0.025, '', fill=LINE if idx < 3 else BLK)

    # --- Slide 3: CPU Spec (Booktabs + Stark Monochrome ISA Matrix) ---
    sl = add_blank(prs, W)
    hdr(sl, '01', 'SPECIFICATION', 'RV32I CPU 스펙',
        'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32-bit Single-Cycle CPU', 3)

    # Left: Academic Booktabs Spec Table
    box(sl, 0.50, 1.62, 6.00, 0.28, [[('01.1  HARDWARE SPECIFICATION', dict(size=9.5, bold=True, color=BLK, font=MONO, spc=60))]], margin=0)
    box(sl, 0.50, 1.94, 6.00, 0.025, '', fill=BLK)
    ty = 2.00
    for k, (item, val) in enumerate(SPEC_ROWS):
        rh = 0.52
        dim = (k == len(SPEC_ROWS) - 1)
        if k % 2 == 1:
            box(sl, 0.50, ty, 6.00, rh, '', fill=TINT)
        box(sl, 0.58, ty, 1.65, rh, [[(item, dict(size=11.5, bold=True, color=MUTED if dim else BLK))]], margin=0)
        box(sl, 2.28, ty, 4.18, rh, [[(val, dict(size=11.5, color=MUTED if dim else '222222'))]], margin=0)
        ty += rh
        box(sl, 0.50, ty - 0.008, 6.00, 0.008 if k < len(SPEC_ROWS) - 1 else 0.025, '', fill=LINE if k < len(SPEC_ROWS) - 1 else BLK)

    # Right: 37 Supported Instructions (Stark Swiss Matrix)
    box(sl, 6.90, 1.62, 5.93, 0.28, [[('01.2  SUPPORTED INSTRUCTIONS  (37 / 40)', dict(size=9.5, bold=True, color=BLK, font=MONO, spc=60))]], margin=0)
    box(sl, 6.90, 1.94, 5.93, 0.025, '', fill=BLK)
    iy = 2.02
    for idx_g, (gname, cnt, ops) in enumerate(ISA_GROUPS):
        nr = (len(ops) + 4) // 5
        gh = 0.31 * nr + 0.12
        # Sharp type block (Black, except R in Vermilion as highlight)
        box(sl, 6.90, iy, 0.68, gh,
            [[(gname, dict(size=12 if len(gname) < 3 else 10, bold=True, color=W, font=MONO))]],
            fill=RED if idx_g == 0 else BLK, align='c', margin=0)
        box(sl, 7.58, iy, 4.70, gh, '', fill=TINT if idx_g % 2 == 0 else W)
        for k, op in enumerate(ops):
            box(sl, 7.66 + (k % 5) * 0.91, iy + 0.06 + (k // 5) * 0.31, 0.88, 0.30,
                [[(op, dict(size=11.5, bold=True, color=BLK, font=MONO))]], align='c', margin=0)
        box(sl, 12.28, iy, 0.55, gh,
            [[(f'{cnt:02d}', dict(size=11, bold=True, color=RED if idx_g == 0 else MUTED, font=MONO))]],
            align='c', margin=0)
        iy += gh + 0.06
        box(sl, 6.90, iy - 0.03, 5.93, 0.008, '', fill=LINE)
    box(sl, 6.90, iy + 0.06, 5.93, 0.40,
        [[('EXCLUDED  ', dict(size=9.5, bold=True, color=RED, font=MONO)),
          ('FENCE · ECALL · EBREAK  (미구현 3종)', dict(size=10.5, color=MUTED, font=MONO))]],
        line=BLK, lw=0.75, dash='dash', align='c', margin=0)

    # --- Slide 4: R-Type Data Path (Swiss Figure + Bitfield + Compact Tables) ---
    sl = add_blank(prs, W)
    hdr(sl, '03', 'DATA PATH', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정한다', 4)

    # Left: Crisp 1pt black hairline figure box
    box(sl, 0.50, 1.62, 6.60, 0.24, [[('FIG 3.1  R-TYPE DATAPATH SCHEMATIC', dict(size=8.5, bold=True, color=MUTED, font=MONO))]], margin=0)
    box(sl, 0.50, 1.88, 6.60, 5.24, '', fill=W, line=BLK, lw=1.0)
    place_picture_fit(sl, ASSET_DATAPATH, 0.56, 1.94, 6.48, 5.12, 1200, 1006)

    # Right Top: 32-bit format
    rx, rw = 7.36, 5.47
    box(sl, rx, 1.62, rw, 0.24, [[('32-BIT INSTRUCTION FORMAT', dict(size=8.5, bold=True, color=BLK, font=MONO))]], margin=0)
    fx = rx
    for idx_b, (flab, brng, bits) in enumerate(R_BITFIELDS):
        fw = rw * (bits / 32.0)
        is_key = flab in ('funct7', 'f3')
        box(sl, fx, 1.88, fw, 0.34, [[(flab, dict(size=9.5, bold=True, color=W if is_key else BLK, font=MONO))]],
            fill=RED if is_key else TINT, line=BLK, lw=0.75, align='c', margin=0)
        box(sl, fx, 2.23, fw, 0.20, [[(brng, dict(size=7.5, color=MUTED, font=MONO))]], align='c', margin=0)
        fx += fw

    # Right Mid: 10 Ops 2-col Booktabs Table
    box(sl, rx, 2.54, rw, 0.24, [[('ALU OPERATIONS  (10 OPS)', dict(size=8.5, bold=True, color=BLK, font=MONO))]], margin=0)
    box(sl, rx, 2.80, rw, 0.02, '', fill=BLK)
    oy = 2.84
    for r_i, (o1, b1, d1, o2, b2, d2) in enumerate(R_OPS_PAIRS):
        rh = 0.31
        if r_i % 2 == 1:
            box(sl, rx, oy, rw, rh, '', fill=TINT)
        # Left pair
        box(sl, rx + 0.04, oy, 0.58, rh, [[(o1, dict(size=9.5, bold=True, color=RED if o1 == 'SUB' else BLK, font=MONO))]], margin=0)
        box(sl, rx + 0.62, oy, 0.72, rh, [[(b1, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, rx + 1.34, oy, 1.32, rh, [[(d1, dict(size=8.5, color='222222', font=MONO))]], margin=0)
        # Mid divider
        box(sl, rx + 2.71, oy + 0.04, 0.01, rh - 0.08, '', fill=LINE)
        # Right pair
        box(sl, rx + 2.78, oy, 0.58, rh, [[(o2, dict(size=9.5, bold=True, color=RED if o2 in ('SUB', 'SRA') else BLK, font=MONO))]], margin=0)
        box(sl, rx + 3.36, oy, 0.72, rh, [[(b2, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, rx + 4.08, oy, 1.36, rh, [[(d2, dict(size=8.5, color='222222', font=MONO))]], margin=0)
        oy += rh
    box(sl, rx, oy, rw, 0.02, '', fill=BLK)

    # Right Bottom: Control Signal Truth Table
    box(sl, rx, 4.56, rw, 0.24, [[('CONTROL SIGNAL TRUTH TABLE', dict(size=8.5, bold=True, color=BLK, font=MONO))]], margin=0)
    box(sl, rx, 4.82, rw, 0.28, '', fill=BLK)
    for cx, cw, ch in [(0.06, 1.35, '신호'), (1.42, 1.05, '값'), (2.52, 2.90, '근거')]:
        box(sl, rx + cx, 4.82, cw, 0.28, [[(ch, dict(size=9.5, bold=True, color=W))]], margin=0)
    cy = 5.10
    for r_i, (sig, val, why) in enumerate(R_CTRL_SIGNALS):
        rh = 0.33
        if r_i % 2 == 1:
            box(sl, rx, cy, rw, rh, '', fill=TINT)
        hi = sig in ('write_en', 'alu_control')
        box(sl, rx + 0.06, cy, 1.35, rh, [[(sig, dict(size=9.5, bold=True, color=BLK, font=MONO))]], margin=0)
        box(sl, rx + 1.42, cy, 1.05, rh, [[(val, dict(size=9.5, bold=True, color=RED if hi else BLK, font=MONO))]], margin=0)
        box(sl, rx + 2.52, cy, 2.90, rh, [[(why, dict(size=9.5, color='333333'))]], margin=0)
        cy += rh
        box(sl, rx, cy - 0.008, rw, 0.008 if r_i < len(R_CTRL_SIGNALS) - 1 else 0.02, '', fill=LINE if r_i < len(R_CTRL_SIGNALS) - 1 else BLK)

    # --- Slide 5: R-Type 경계값 Simulation ---
    sl = add_blank(prs, W)
    hdr(sl, '03', 'BOUNDARY SIMULATION', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', 5)

    swiss_badges = [('111111', '888888'), ('E12D1C', 'F87171'), ('333333', 'A3A3A3'), ('B91C1C', 'FCA5A5')]
    render_code_panel(sl, 0.50, 1.56, 4.10, 2.48,
                      bg='141414', border=BLK, kw_c='F87171', num_c='FBBF24', txt_c='F5F5F5',
                      badge_cols=swiss_badges, radius=0, border_lw=1.0, label_c='888888',
                      badge_shape=MSO_SHAPE.RECTANGLE, pt=10.5)

    # Boundary Table (sharp Swiss grid)
    tx, tw = 4.78, 8.05
    cols = [(0.00, 0.38, '#'), (0.38, 2.82, '경계값과 근거'), (3.20, 2.25, 'asm'), (5.45, 2.60, '결과 (simulation)')]
    box(sl, tx, 1.56, tw, 0.30, '', fill=BLK)
    for ox, cw, ch in cols:
        box(sl, tx + ox, 1.56, cw, 0.30, [[(ch, dict(size=10, bold=True, color=W))]], align='c', margin=0)
    ry = 1.86
    rrh = (2.48 - 0.30) / 4
    for idx, (num, _, b1, b2, a1, a2, r1, r2) in enumerate(R_CASES):
        c_m, _ = swiss_badges[idx]
        if idx % 2 == 1:
            box(sl, tx, ry, tw, rrh, '', fill=TINT)
        box(sl, tx, ry, 0.38, rrh, [[(num, dict(size=11, bold=True, color=W, font=MONO))]], fill=c_m, align='c', margin=0)
        box(sl, tx + 0.44, ry, 2.72, rrh, [[(b1, dict(size=10.5, bold=True, color=BLK))], [(b2, dict(size=9, color=MUTED))]], margin=0)
        box(sl, tx + 3.24, ry, 2.18, rrh, [[(a1, dict(size=9.5, bold=True, color=BLK, font=MONO))], [(a2, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, tx + 5.50, ry, 2.52, rrh, [[(r1, dict(size=10, bold=True, color=RED if idx in (1, 3) else BLK, font=MONO))], [(r2, dict(size=8.5, color='444444'))]], margin=0)
        ry += rrh
        box(sl, tx, ry - 0.008, tw, 0.008 if idx < 3 else 0.02, '', fill=LINE if idx < 3 else BLK)

    # Bottom Waveform (Verdi)
    render_wave_with_badges(sl, 0.50, 4.18, 12.33, 3.06, swiss_badges,
                            frame_fill='000000', frame_line=BLK, frame_lw=1.2, frame_radius=0,
                            badge_shape=MSO_SHAPE.RECTANGLE,
                            caption='VERDI WAVEFORM  ·  255 ~ 315 ns  ·  clk · alu_config · alu_0 · alu_1 · alu_result · x15(a5)',
                            caption_c='A3A3A3')

    out = os.path.join(SOURCE_DIR, '01_Swiss_Monolith.pptx')
    prs.save(out)
    return out


# ==============================================================================
# CANDIDATE 02 : SILICON OBSIDIAN (반도체 키노트 다크 / NVIDIA·RISC-V Summit)
# - Deep Obsidian #090E17, Elevated Slate #111827, Electric Cyan #22D3EE, Signal Amber #F59E0B
# - Cover: Silicon Die Block Diagram; Agenda: 4 Vertical Glass Pillars; Datapath: Luminous Schematic Viewport
# ==============================================================================
def build_02_obsidian():
    BG, SURF, SURF2, BDR = '090E17', '111827', '172033', '243248'
    TXT, MUTED = 'F1F5F9', '94A3B8'
    CYAN, AMBER, EMER, PURP = '22D3EE', 'F59E0B', '34D399', 'A78BFA'
    prs = new_prs('02 Silicon Obsidian', dict(
        dk1=TXT, lt1=BG, dk2=MUTED, lt2=SURF,
        accent1=CYAN, accent2=AMBER, accent3=EMER, accent4=PURP,
        accent5='38BDF8', accent6='64748B', hlink=CYAN, folHlink=PURP
    ))

    def hdr(sl, sec_tag, title, concl, pg):
        # Top subtle cyan glow line
        box(sl, 0.00, 0.00, 13.333, 0.04, '', fill='162235')
        box(sl, 0.00, 0.00, 3.20, 0.04, '', fill=CYAN)
        # Floating pill tag top-left + telemetry top-right
        box(sl, 0.45, 0.22, 2.50, 0.26,
            [[(sec_tag, dict(size=8.5, bold=True, color=CYAN, font=MONO, spc=60))]],
            fill='0F293A', line='164E63', lw=0.75, align='c', margin=0,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.4)
        box(sl, 9.60, 0.22, 3.28, 0.26,
            [[(f'RV32I CORE  //  CPI=1  //  {pg:02d}', dict(size=8.5, color='64748B', font=MONO))]], align='r', margin=0)
        # Crisp bright title
        box(sl, 0.45, 0.52, 12.43, 0.44,
            [[(title, dict(size=22, bold=True, color=TXT))]], margin=0)
        if concl:
            box(sl, 0.45, 1.02, 12.43, 0.38, '', fill='0F1B2D', line='1E3A5F', lw=0.75,
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
            box(sl, 0.45, 1.02, 0.06, 0.38, '', fill=CYAN)
            box(sl, 0.62, 1.02, 12.15, 0.38,
                [[('KEY TAKEAWAY  ', dict(size=9.5, bold=True, color=CYAN, font=MONO)),
                  (concl, dict(size=12.5, color='E2E8F0'))]], margin=0)

    # --- Slide 1: Semiconductor Keynote Cover with Stylized Silicon Die ---
    sl = add_blank(prs, BG)
    # Subtle geometric circuit trace lines across background
    for gy in (1.2, 2.8, 5.9, 6.8):
        box(sl, 0.00, gy, 13.333, 0.008, '', fill='131E30')
    for gx in (7.80, 10.40, 12.70):
        box(sl, gx, 0.00, 0.008, 7.50, '', fill='131E30')
    box(sl, 0.00, 0.00, 13.333, 0.055, '', fill=CYAN)

    # Left Hero Typography
    box(sl, 0.78, 0.92, 3.65, 0.34,
        [[('RISC-V  ·  32-BIT RTL PROCESSOR', dict(size=9.5, bold=True, color=CYAN, font=MONO, spc=80))]],
        fill='0E2636', line='164E63', lw=0.85, align='c', margin=0,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.45)

    box(sl, 0.75, 1.54, 6.80, 0.95,
        [[('RV32I ', dict(size=54, bold=True, color=CYAN, font=SANS)),
          ('CPU', dict(size=54, bold=True, color=TXT, font=SANS))]], margin=0)
    box(sl, 0.78, 2.50, 6.80, 0.78,
        [[('Single-Cycle 설계 및 검증', dict(size=34, bold=True, color=TXT))]], margin=0)
    box(sl, 0.78, 3.44, 6.40, 0.80,
        [[('37개 기본 명령어 데이터패스 & 제어 신호 아키텍처', dict(size=14, color='CBD5E1'))],
         [('경계값 시뮬레이션 · func.c 전 구간 Verdi 파형 검증', dict(size=13.5, color=MUTED))]], margin=0)

    # Telemetry Badges
    badges = [(CYAN, '37 / 40', 'ISA OPS'), (AMBER, 'CPI = 1', 'SINGLE-CYCLE'), (EMER, '32-BIT', 'DATAPATH')]
    for i, (bc, bv, bl) in enumerate(badges):
        bx = 0.78 + i * 2.12
        box(sl, bx, 4.55, 1.94, 0.92, '', fill=SURF, line=BDR, lw=0.85,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.10)
        box(sl, bx + 0.16, 4.68, 1.62, 0.42, [[(bv, dict(size=20, bold=True, color=bc, font=MONO))]], margin=0)
        box(sl, bx + 0.16, 5.12, 1.62, 0.24, [[(bl, dict(size=8.5, bold=True, color=MUTED, font=MONO, spc=60))]], margin=0)

    # Bottom Metadata
    box(sl, 0.78, 6.08, 6.20, 0.012, '', fill=BDR)
    for mx, ml, mv in [(0.78, 'PRESENTER', '발표자 이름'), (2.95, 'AFFILIATION', '소속 / 팀명'), (5.25, 'DATE', '2026. 12.')]:
        box(sl, mx, 6.24, 1.95, 0.22, [[(ml, dict(size=8, bold=True, color='64748B', font=MONO, spc=80))]], margin=0)
        box(sl, mx, 6.48, 1.95, 0.34, [[(mv, dict(size=13, bold=True, color=TXT))]], margin=0)

    # Right: Stylized Silicon Die Architecture Visualization
    dx, dy, dw, dh = 7.72, 0.78, 4.96, 5.95
    box(sl, dx, dy, dw, dh, '', fill=SURF, line='1E3A5F', lw=1.2,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    # Die header
    box(sl, dx + 0.24, dy + 0.22, dw - 0.48, 0.26,
        [[('SILICON DIE FLOORPLAN  //  RV32I_TOP', dict(size=8.5, bold=True, color=CYAN, font=MONO, spc=60))]], margin=0)
    # Die pin stubs along top & bottom edge
    for p_i in range(10):
        px_p = dx + 0.48 + p_i * 0.44
        box(sl, px_p, dy - 0.07, 0.12, 0.07, '', fill='334155')
        box(sl, px_p, dy + dh, 0.12, 0.07, '', fill='334155')

    # Modular Die Blocks inside chip
    die_blocks = [
        (0.24, 0.66, 2.12, 1.32, CYAN,  'IF / PC + ROM',  '201 word (804 B)\nAsync Reset 0x0'),
        (2.54, 0.66, 2.18, 1.32, PURP,  'CONTROL UNIT',   '7-bit Opcode Decode\n37 Instructions'),
        (0.24, 2.18, 2.12, 1.66, EMER,  'REGISTER FILE',  '32 × 32-bit GPR\n2R / 1W · x0 = 0'),
        (2.54, 2.18, 2.18, 1.66, AMBER, '32-BIT ALU',     'ADD·SUB·SLT·SHIFT\nBranch Comparator'),
        (0.24, 4.04, 2.95, 1.15, '38BDF8', 'DATA MEMORY (RAM)', '256 Byte · LB/LH/LW · SB/SH/SW'),
        (3.34, 4.04, 1.38, 1.15, 'F472B6', 'IMM EXT',     'I·S·B\nU·J'),
    ]
    for bx, by, bw, bh, bc, bt, bs in die_blocks:
        box(sl, dx + bx, dy + by, bw, bh, '', fill='0B1322', line=bc, lw=1.1,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
        box(sl, dx + bx, dy + by, bw, 0.055, '', fill=bc)
        box(sl, dx + bx + 0.14, dy + by + 0.14, bw - 0.28, 0.30,
            [[(bt, dict(size=9.5, bold=True, color=bc, font=MONO))]], margin=0)
        box(sl, dx + bx + 0.14, dy + by + 0.46, bw - 0.28, bh - 0.56,
            [[(bs, dict(size=8.8, color='CBD5E1', font=MONO))]], anchor='t', margin=0)
    # Die bus footer
    box(sl, dx + 0.24, dy + 5.38, dw - 0.48, 0.36,
        [[('32-BIT INTERNAL BUS   ·   VERIFIED IN SYNOPSYS VERDI', dict(size=8, bold=True, color=MUTED, font=MONO))]],
        fill='090E17', line=BDR, lw=0.6, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)

    # --- Slide 2: 4-Column Vertical Architectural Pillars Agenda ---
    sl = add_blank(prs, BG)
    hdr(sl, '00 // AGENDA', '발표 목차', '아키텍처 스펙 → 메모리 구조 → 9종 명령어 타입 검증 → C 프로그램 전체 실행 순서로 진행한다', 2)

    pillar_cols = [CYAN, PURP, AMBER, EMER]
    px = 0.45
    pw = 2.94
    pgap = 0.22
    for idx, (num, title, desc, chips) in enumerate(AGENDA_ITEMS):
        ac = pillar_cols[idx]
        box(sl, px, 1.66, pw, 5.42, '', fill=SURF, line=BDR, lw=1.0,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
        box(sl, px, 1.66, pw, 0.08, '', fill=ac)
        box(sl, px + 0.22, 1.92, pw - 0.44, 0.62,
            [[(num, dict(size=32, bold=True, color=ac, font=MONO))]], margin=0)
        box(sl, px + 0.22, 2.58, pw - 0.44, 0.50,
            [[(title, dict(size=16.5, bold=True, color=TXT))]], margin=0)
        box(sl, px + 0.22, 3.12, pw - 0.44, 0.72,
            [[(desc, dict(size=11, color=MUTED))]], anchor='t', margin=0)
        box(sl, px + 0.22, 3.92, pw - 0.44, 0.012, '', fill=BDR)
        # Vertical sub-chips / scope bullets
        if chips:
            cols_n = 3 if len(chips) > 5 else 1
            cy0 = 4.10
            for k, ch in enumerate(chips):
                if cols_n == 3:
                    cw = (pw - 0.44 - 0.14) / 3
                    cx_c = px + 0.22 + (k % 3) * (cw + 0.07)
                    cy_c = cy0 + (k // 3) * 0.48
                    box(sl, cx_c, cy_c, cw, 0.38,
                        [[(ch, dict(size=10, bold=True, color=ac, font=MONO))]],
                        fill='0C1628', line=ac, lw=0.75, align='c', margin=0,
                        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
                else:
                    cy_c = cy0 + k * 0.50
                    box(sl, px + 0.22, cy_c, pw - 0.44, 0.40,
                        [[(f'▸  {ch}', dict(size=11, bold=True, color='E2E8F0'))]],
                        fill='0C1628', line=BDR, lw=0.75, ml=0.12, margin=0,
                        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15)
        else:
            extra = ['• 37 / 40 기본 명령 구현', '• Single-cycle CPI = 1', '• ROM 804 B / RAM 256 B'] if idx == 0 else \
                    ['• .text / .data / .bss / Heap / Stack', '• func.c 메모리 영역 매핑', '• 48-byte 함수별 Stack Frame']
            for k, ex in enumerate(extra):
                box(sl, px + 0.22, 4.12 + k * 0.48, pw - 0.44, 0.40,
                    [[(ex, dict(size=10.5, color='CBD5E1'))]], margin=0)
        px += pw + pgap

    # --- Slide 3: CPU Spec (Dark Hardware Dashboard) ---
    sl = add_blank(prs, BG)
    hdr(sl, '01 // ARCHITECTURE SPEC', 'RV32I CPU 스펙',
        'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32-bit CPU다', 3)

    # Left Card: Hardware Specs
    box(sl, 0.45, 1.60, 6.12, 5.52, '', fill=SURF, line=BDR, lw=1.0,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    box(sl, 0.65, 1.74, 5.72, 0.28, [[('HARDWARE SPECIFICATION', dict(size=9.5, bold=True, color=CYAN, font=MONO, spc=60))]], margin=0)
    ty = 2.08
    for k, (item, val) in enumerate(SPEC_ROWS):
        rh = 0.53
        dim = (k == len(SPEC_ROWS) - 1)
        if k % 2 == 0:
            box(sl, 0.60, ty, 5.82, rh, '', fill='0D1524')
        box(sl, 0.72, ty, 1.62, rh, [[(item, dict(size=11, bold=True, color='64748B' if dim else CYAN))]], margin=0)
        box(sl, 2.38, ty, 3.96, rh, [[(val, dict(size=11, color='64748B' if dim else TXT))]], margin=0)
        ty += rh

    # Right Card: 37 Supported Instructions
    box(sl, 6.78, 1.60, 6.10, 5.52, '', fill=SURF, line=BDR, lw=1.0,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    box(sl, 6.98, 1.74, 5.70, 0.28, [[('SUPPORTED INSTRUCTIONS  (37 / 40)', dict(size=9.5, bold=True, color=AMBER, font=MONO, spc=60))]], margin=0)
    gcols = ['F87171', CYAN, EMER, AMBER, 'FB7185', PURP, '38BDF8']
    iy = 2.08
    for idx_g, (gname, cnt, ops) in enumerate(ISA_GROUPS):
        gc = gcols[idx_g]
        nr = (len(ops) + 4) // 5
        gh = 0.29 * nr + 0.12
        box(sl, 6.98, iy, 0.66, gh, [[(gname, dict(size=11.5 if len(gname) < 3 else 9.5, bold=True, color=BG, font=MONO))]],
            fill=gc, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
        box(sl, 7.72, iy, 4.44, gh, '', fill='0B1220', line='1E293B', lw=0.6,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.10)
        for k, op in enumerate(ops):
            box(sl, 7.78 + (k % 5) * 0.87, iy + 0.06 + (k // 5) * 0.29, 0.84, 0.28,
                [[(op, dict(size=10.5, bold=True, color=TXT, font=MONO))]], align='c', margin=0)
        box(sl, 12.20, iy, 0.48, gh, [[(str(cnt), dict(size=12, bold=True, color=gc, font=MONO))]], align='c', margin=0)
        iy += gh + 0.065
    box(sl, 6.98, iy + 0.04, 5.70, 0.38,
        [[('NOT IMPLEMENTED   ', dict(size=9, bold=True, color='64748B', font=MONO)),
          ('FENCE · ECALL · EBREAK', dict(size=10.5, color=MUTED, font=MONO))]],
        line='334155', lw=0.75, dash='dash', align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)

    # --- Slide 4: R-Type Data Path (Luminous Schematic Viewport on Dark) ---
    sl = add_blank(prs, BG)
    hdr(sl, '03 // DATAPATH', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정한다', 4)

    # Left: Luminous Schematic Viewport (deliberately framed white canvas inside cyan-accented bezel!)
    box(sl, 0.45, 1.58, 6.66, 5.56, '', fill=SURF, line=CYAN, lw=1.0,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03)
    box(sl, 0.45, 1.58, 6.66, 0.32,
        [[('  SCHEMATIC VIEWPORT  //  R-TYPE DATAPATH', dict(size=8.5, bold=True, color=CYAN, font=MONO))]],
        fill='0E2133', margin=0)
    box(sl, 0.56, 1.98, 6.44, 5.06, '', fill='FFFFFF', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.02)
    place_picture_fit(sl, ASSET_DATAPATH, 0.62, 2.02, 6.32, 4.98, 1200, 1006)

    # Right: Dark Spec Cards
    rx, rw = 7.32, 5.56
    # Bitfield card
    box(sl, rx, 1.58, rw, 0.92, '', fill=SURF, line=BDR, lw=0.85, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    box(sl, rx + 0.14, 1.64, rw - 0.28, 0.22, [[('INSTRUCTION FORMAT (32-BIT)', dict(size=8, bold=True, color=CYAN, font=MONO))]], margin=0)
    fx = rx + 0.14
    fw_tot = rw - 0.28
    for flab, brng, bits in R_BITFIELDS:
        fw = fw_tot * (bits / 32.0)
        key = flab in ('funct7', 'f3')
        box(sl, fx, 1.90, fw - 0.02, 0.32, [[(flab, dict(size=9, bold=True, color=BG if key else TXT, font=MONO))]],
            fill=CYAN if key else '1E293B', align='c', margin=0)
        box(sl, fx, 2.24, fw - 0.02, 0.18, [[(brng, dict(size=7.5, color=MUTED, font=MONO))]], align='c', margin=0)
        fx += fw

    # 10 Ops Card
    box(sl, rx, 2.64, rw, 1.92, '', fill=SURF, line=BDR, lw=0.85, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    box(sl, rx + 0.14, 2.70, rw - 0.28, 0.22, [[('ALU OPERATIONS (10 OPS)', dict(size=8, bold=True, color=AMBER, font=MONO))]], margin=0)
    oy = 2.96
    for r_i, (o1, b1, d1, o2, b2, d2) in enumerate(R_OPS_PAIRS):
        rh = 0.30
        if r_i % 2 == 0:
            box(sl, rx + 0.10, oy, rw - 0.20, rh, '', fill='0B1322')
        box(sl, rx + 0.16, oy, 0.54, rh, [[(o1, dict(size=9.5, bold=True, color=AMBER if o1 == 'SUB' else CYAN, font=MONO))]], margin=0)
        box(sl, rx + 0.72, oy, 0.68, rh, [[(b1, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, rx + 1.40, oy, 1.28, rh, [[(d1, dict(size=8.5, color=TXT, font=MONO))]], margin=0)
        box(sl, rx + 2.76, oy + 0.04, 0.01, rh - 0.08, '', fill=BDR)
        box(sl, rx + 2.86, oy, 0.54, rh, [[(o2, dict(size=9.5, bold=True, color=AMBER if o2 in ('SUB', 'SRA') else CYAN, font=MONO))]], margin=0)
        box(sl, rx + 3.42, oy, 0.68, rh, [[(b2, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, rx + 4.10, oy, 1.34, rh, [[(d2, dict(size=8.5, color=TXT, font=MONO))]], margin=0)
        oy += rh

    # Control Signal Card
    box(sl, rx, 4.70, rw, 2.44, '', fill=SURF, line=BDR, lw=0.85, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    box(sl, rx + 0.14, 4.76, rw - 0.28, 0.24, [[('CONTROL SIGNALS & RATIONALE', dict(size=8, bold=True, color=EMER, font=MONO))]], margin=0)
    cy = 5.04
    for r_i, (sig, val, why) in enumerate(R_CTRL_SIGNALS):
        rh = 0.33
        if r_i % 2 == 0:
            box(sl, rx + 0.10, cy, rw - 0.20, rh, '', fill='0B1322')
        hi = sig in ('write_en', 'alu_control')
        box(sl, rx + 0.16, cy, 1.34, rh, [[(sig, dict(size=9.5, bold=True, color=TXT, font=MONO))]], margin=0)
        box(sl, rx + 1.52, cy, 1.00, rh, [[(val, dict(size=9.5, bold=True, color=EMER if hi else MUTED, font=MONO))]], margin=0)
        box(sl, rx + 2.54, cy, 2.90, rh, [[(why, dict(size=9.5, color='CBD5E1'))]], margin=0)
        cy += rh

    # --- Slide 5: R-Type 경계값 Simulation (Seamless Dark Waveform Integration) ---
    sl = add_blank(prs, BG)
    hdr(sl, '03 // SIMULATION', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', 5)

    obs_badges = [('0891B2', CYAN), ('D97706', AMBER), ('059669', EMER), ('7C3AED', PURP)]
    render_code_panel(sl, 0.45, 1.54, 4.10, 2.48,
                      bg='0D1422', border=BDR, kw_c=PURP, num_c=AMBER, txt_c=TXT,
                      badge_cols=obs_badges, radius=0.04, border_lw=0.9, label_c='64748B', pt=10.5)

    # Dark boundary table
    tx, tw = 4.72, 8.16
    box(sl, tx, 1.54, tw, 2.48, '', fill=SURF, line=BDR, lw=0.9, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03)
    cols = [(0.00, 0.40, '#'), (0.40, 2.86, '경계값과 근거'), (3.26, 2.25, 'asm'), (5.51, 2.65, '결과 (simulation)')]
    box(sl, tx, 1.54, tw, 0.30, '', fill='162235')
    for ox, cw, ch in cols:
        box(sl, tx + ox, 1.54, cw, 0.30, [[(ch, dict(size=9.5, bold=True, color=CYAN))]], align='c', margin=0)
    ry = 1.84
    rrh = (2.48 - 0.30) / 4
    for idx, (num, _, b1, b2, a1, a2, r1, r2) in enumerate(R_CASES):
        c_m, c_hi = obs_badges[idx]
        if idx % 2 == 1:
            box(sl, tx, ry, tw, rrh, '', fill='0D1524')
        box(sl, tx + 0.07, ry + (rrh - 0.26) / 2, 0.26, 0.26, num, fill=c_m,
            shape=MSO_SHAPE.OVAL, size=10, bold=True, color='FFFFFF', align='c', margin=0)
        box(sl, tx + 0.44, ry, 2.78, rrh, [[(b1, dict(size=10.5, bold=True, color=TXT))], [(b2, dict(size=8.8, color=MUTED))]], margin=0)
        box(sl, tx + 3.28, ry, 2.20, rrh, [[(a1, dict(size=9.5, bold=True, color='E2E8F0', font=MONO))], [(a2, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, tx + 5.54, ry, 2.58, rrh, [[(r1, dict(size=10, bold=True, color=c_hi, font=MONO))], [(r2, dict(size=8.5, color='CBD5E1'))]], margin=0)
        ry += rrh

    # Bottom Verdi waveform melts right into obsidian!
    render_wave_with_badges(sl, 0.45, 4.16, 12.43, 3.08, obs_badges,
                            frame_fill='000000', frame_line='1E3A5F', frame_lw=1.0, frame_radius=0.03,
                            caption='VERDI WAVEFORM  //  255 – 315 ns  //  R-TYPE BOUNDARY VERIFICATION',
                            caption_c=CYAN)

    out = os.path.join(SOURCE_DIR, '02_Silicon_Obsidian.pptx')
    prs.save(out)
    return out


# ==============================================================================
# CANDIDATE 03 : BLUEPRINT CADET (아키텍처 블루프린트 / IEEE 기술 도면)
# - Cool Drafting Paper #F4F7FB, Deep Blueprint Navy #0D2B52, Cobalt #1D63B8, Copper #C85A17
# - Cover: 42/58 Navy Split + Native Vector CPU Block Diagram; Agenda: Horizontal Connected Timeline
# - Header: Full-bleed Solid Deep Navy Top Band (distinct architectural silhouette!)
# ==============================================================================
def build_03_blueprint():
    BG, NAVY, COBALT, COPPER, ICE, BDR, INK, MUTED = 'F4F7FB', '0D2B52', '1D63B8', 'C85A17', 'E6EEF8', 'C8D6E8', '10223A', '526782'
    prs = new_prs('03 Blueprint Cadet', dict(
        dk1=INK, lt1=BG, dk2=NAVY, lt2=ICE,
        accent1=NAVY, accent2=COBALT, accent3=COPPER, accent4='14746F',
        accent5='4B5EAA', accent6=MUTED, hlink=COBALT, folHlink=NAVY
    ))

    def hdr(sl, sec_code, title, concl, pg):
        # Full-bleed Solid Deep Navy Header Band
        box(sl, 0.00, 0.00, 13.333, 0.86, '', fill=NAVY)
        box(sl, 0.00, 0.86, 13.333, 0.045, '', fill=COPPER)
        box(sl, 0.45, 0.14, 9.20, 0.56, [[(title, dict(size=22, bold=True, color='FFFFFF'))]], margin=0)
        # Right technical datasheet stamp inside navy band
        box(sl, 9.85, 0.18, 3.03, 0.50,
            [[(f'{sec_code}   |   P.{pg:02d}', dict(size=10, bold=True, color='93C5FD', font=MONO))],
             [('RV32I-SC TECHNICAL SPEC', dict(size=7.5, color='7C97B8', font=MONO))]],
            align='r', margin=0)
        if concl:
            box(sl, 0.00, 0.905, 13.333, 0.42, '', fill=ICE)
            box(sl, 0.00, 1.325, 13.333, 0.012, '', fill=BDR)
            box(sl, 0.45, 0.905, 12.43, 0.42,
                [[('CONCLUSION  ▸  ', dict(size=9.5, bold=True, color=COPPER, font=MONO)),
                  (concl, dict(size=12.5, bold=True, color=NAVY))]], margin=0)

    # --- Slide 1: 42/58 Asymmetric Navy Split Blueprint Cover ---
    sl = add_blank(prs, BG)
    # Left 42% Solid Blueprint Navy Panel
    box(sl, 0.00, 0.00, 5.65, 7.50, '', fill=NAVY)
    box(sl, 5.65, 0.00, 0.08, 7.50, '', fill=COPPER)

    # Left datasheet ID + title + metadata
    box(sl, 0.58, 0.72, 4.50, 0.30,
        [[('DOC-ID : RV32I-SC-2026', dict(size=9.5, bold=True, color='93C5FD', font=MONO, spc=80))]],
        line='2A4D7A', lw=0.75, ml=0.10, margin=0)
    box(sl, 0.58, 1.48, 4.65, 0.85,
        [[('RV32I', dict(size=52, bold=True, color='FFFFFF', font=SANS))]], margin=0)
    box(sl, 0.58, 2.34, 4.65, 0.96,
        [[('Single-Cycle CPU', dict(size=28, bold=True, color='93C5FD', font=SANS))],
         [('설계 및 검증', dict(size=28, bold=True, color='FFFFFF'))]], margin=0)
    box(sl, 0.58, 3.68, 4.55, 0.92,
        [[('37개 기본 명령어 데이터패스 구현 및 제어 신호 근거', dict(size=12.5, color='CBD5E1'))],
         [('경계값 시뮬레이션 · func.c 전 구간 파형 검증', dict(size=12, color='94B0CE'))]], margin=0)

    # Left Datasheet Table at bottom
    box(sl, 0.58, 5.15, 4.50, 0.015, '', fill='2A4D7A')
    for idx, (k, v) in enumerate([('PRESENTER', '발표자 이름'), ('TEAM / ORG', '소속 / 팀명'), ('DATE', '2026. 12.'), ('TOOL', 'SystemVerilog · Verdi')]):
        my = 5.32 + idx * 0.44
        box(sl, 0.58, my, 1.50, 0.34, [[(k, dict(size=8.5, bold=True, color='7FA2C9', font=MONO))]], margin=0)
        box(sl, 2.10, my, 2.98, 0.34, [[(v, dict(size=11.5, bold=True, color='FFFFFF'))]], margin=0)

    # Right 58%: Engineering Drafting Grid + Native Vector System Block Architecture
    for gx in (6.2, 7.6, 9.0, 10.4, 11.8):
        box(sl, gx, 0.45, 0.008, 6.60, '', fill='E3ECF6')
    for gy in (1.4, 2.8, 4.2, 5.6):
        box(sl, 6.00, gy, 6.95, 0.008, '', fill='E3ECF6')

    box(sl, 6.18, 0.52, 6.62, 0.30,
        [[('SYSTEM ARCHITECTURE BLOCK DIAGRAM  ·  RV32I SINGLE-CYCLE CORE', dict(size=9, bold=True, color=COBALT, font=MONO, spc=60))]], margin=0)
    box(sl, 6.18, 0.86, 6.62, 0.02, '', fill=NAVY)

    # Vector Architecture Diagram (clean schematic blocks + bus arrows!)
    def blk(x, y, w, h, title, sub, border_c=NAVY, fill_c='FFFFFF', hdr_c=NAVY):
        box(sl, x, y, w, h, '', fill=fill_c, line=border_c, lw=1.2)
        box(sl, x, y, w, 0.28, [[(title, dict(size=8.5, bold=True, color='FFFFFF', font=MONO))]], fill=hdr_c, align='c', margin=0)
        box(sl, x + 0.06, y + 0.32, w - 0.12, h - 0.36, [[(sub, dict(size=8.5, color=INK, font=MONO))]], align='c', margin=0)

    # Top row: PC -> ROM -> Control/Imm
    blk(6.25, 1.25, 1.15, 1.05, 'PC', '32-bit\nReset 0x0', NAVY, 'FFFFFF', NAVY)
    line_conn(sl, 7.40, 1.77, 7.80, 1.77, NAVY, 1.4, head=True)
    blk(7.82, 1.25, 1.65, 1.05, 'INST ROM', '201 word\n804 Byte', COBALT, 'FFFFFF', COBALT)
    line_conn(sl, 9.47, 1.77, 9.88, 1.77, NAVY, 1.4, head=True)
    blk(9.90, 1.25, 2.82, 1.05, 'CONTROL & DECODER', 'opcode · funct3 · funct7\nwrite_en · alu_src · wb_src', COPPER, 'FFF9F5', COPPER)

    # Downward bus from ROM to RegFile & ImmGen
    line_conn(sl, 8.64, 2.30, 8.64, 2.84, COBALT, 1.2, head=True)
    line_conn(sl, 11.30, 2.30, 11.30, 2.84, COPPER, 1.2, head=True, dash='dash')

    # Mid row: RegFile -> ALU -> Data RAM
    blk(6.25, 2.86, 1.95, 1.50, 'REGISTER FILE', '32 × 32-bit\nx0 = 0 fixed\nRD1 / RD2 / WD', NAVY, 'FFFFFF', NAVY)
    line_conn(sl, 8.20, 3.60, 8.66, 3.60, NAVY, 1.4, head=True)
    blk(8.68, 2.86, 1.85, 1.50, '32-BIT ALU', '10 R-ops · I-ops\nBranch Comp\nAddr Calc', COBALT, 'FFFFFF', COBALT)
    line_conn(sl, 10.53, 3.60, 10.95, 3.60, NAVY, 1.4, head=True)
    blk(10.97, 2.86, 1.75, 1.50, 'DATA RAM', '256 Byte\n1·2·4B R/W\nCombinational R', '14746F', 'FFFFFF', '14746F')

    # Bottom row: Imm Extend + Write-Back MUX
    blk(6.25, 4.82, 2.95, 0.92, 'IMM EXTEND UNIT', 'I · S · B · U · J  Sign/Zero Extension', '4B5EAA', 'FFFFFF', '4B5EAA')
    line_conn(sl, 9.20, 5.28, 9.60, 5.28, NAVY, 1.2, head=True)
    blk(9.62, 4.82, 3.10, 0.92, 'WB MUX & PC NEXT', 'ALU | RAM | LUI | AUIPC | PC+4', NAVY, ICE, NAVY)

    # Bottom Spec Summary Strip on Right
    box(sl, 6.18, 6.12, 6.62, 0.82, '', fill='FFFFFF', line=BDR, lw=1.0)
    for i, (m1, m2) in enumerate([('37 / 40 OPS', 'RV32I Base ISA'), ('CPI = 1.0', 'Single-Cycle'), ('100% PASS', 'Boundary + func.c')]):
        bx = 6.32 + i * 2.16
        box(sl, bx, 6.22, 2.02, 0.34, [[(m1, dict(size=13, bold=True, color=COBALT if i != 2 else COPPER, font=MONO))]], align='c', margin=0)
        box(sl, bx, 6.56, 2.02, 0.28, [[(m2, dict(size=9.5, color=MUTED))]], align='c', margin=0)
        if i < 2:
            box(sl, bx + 2.08, 6.26, 0.012, 0.54, '', fill=BDR)

    # --- Slide 2: Horizontal Connected Blueprint Timeline Agenda ---
    sl = add_blank(prs, BG)
    hdr(sl, 'SEC 00', '발표 목차', '프로세서 스펙 정의부터 메모리 모델, 9종 타입별 검증, 최종 C 프로그램 시뮬레이션까지 순차 검증', 2)

    # Connected Horizontal Timeline Rail
    line_conn(sl, 1.50, 2.24, 11.80, 2.24, COBALT, 2.2)
    tcols = [NAVY, '4B5EAA', COBALT, COPPER]
    for idx, (num, title, desc, chips) in enumerate(AGENDA_ITEMS):
        cx = 0.45 + idx * 3.16
        cw = 2.96
        ac = tcols[idx]
        # Node diamond/square on rail
        box(sl, cx + cw / 2 - 0.34, 1.90, 0.68, 0.68,
            [[(num, dict(size=18, bold=True, color='FFFFFF', font=MONO))]],
            fill=ac, line='FFFFFF', lw=2.0, align='c', margin=0,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
        # Vertical stem down to card
        line_conn(sl, cx + cw / 2, 2.58, cx + cw / 2, 2.96, ac, 1.4)
        # Technical Spec Card
        box(sl, cx, 2.96, cw, 4.10, '', fill='FFFFFF', line=BDR, lw=1.0)
        box(sl, cx, 2.96, cw, 0.07, '', fill=ac)
        box(sl, cx + 0.18, 3.16, cw - 0.36, 0.44, [[(title, dict(size=15.5, bold=True, color=NAVY))]], margin=0)
        box(sl, cx + 0.18, 3.64, cw - 0.36, 0.68, [[(desc, dict(size=10.5, color=MUTED))]], anchor='t', margin=0)
        box(sl, cx + 0.18, 4.38, cw - 0.36, 0.012, '', fill=ICE)
        if chips:
            if len(chips) > 5:
                for k, ch in enumerate(chips):
                    bcw = (cw - 0.36 - 0.12) / 3
                    box(sl, cx + 0.18 + (k % 3) * (bcw + 0.06), 4.56 + (k // 3) * 0.44, bcw, 0.34,
                        [[(ch, dict(size=9.5, bold=True, color=ac, font=MONO))]],
                        fill=ICE, line=BDR, lw=0.6, align='c', margin=0)
            else:
                for k, ch in enumerate(chips):
                    box(sl, cx + 0.18, 4.54 + k * 0.45, cw - 0.36, 0.36,
                        [[(f'0{k+1}  {ch}', dict(size=10, bold=True, color=INK, font=KR))]],
                        fill='F8FAFD', line=BDR, lw=0.6, ml=0.10, margin=0)
        else:
            pts = ['ISA 37 / 40 구현', '32b × 32 RegFile', 'ROM 804B · RAM 256B'] if idx == 0 else \
                  ['Code / Data / Heap / Stack', 'func.c 영역 매핑', '함수별 48B Stack Frame']
            for k, pt_s in enumerate(pts):
                box(sl, cx + 0.18, 4.56 + k * 0.46, cw - 0.36, 0.36,
                    [[('■  ', dict(size=8, color=ac)), (pt_s, dict(size=10.5, color=INK))]], margin=0)

    # --- Slide 3: CPU Spec (Datasheet Blueprint) ---
    sl = add_blank(prs, BG)
    hdr(sl, 'SEC 01', 'RV32I CPU 스펙',
        'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32-bit CPU다', 3)

    # Left Datasheet Table
    box(sl, 0.45, 1.54, 6.12, 0.32, [[('  TABLE 1-1  ·  HARDWARE SPECIFICATION', dict(size=9.5, bold=True, color='FFFFFF', font=MONO))]], fill=NAVY, margin=0)
    ty = 1.86
    for k, (item, val) in enumerate(SPEC_ROWS):
        rh = 0.56
        dim = (k == len(SPEC_ROWS) - 1)
        box(sl, 0.45, ty, 1.75, rh, [[(item, dict(size=11, bold=True, color=MUTED if dim else NAVY))]],
            fill=ICE if k % 2 == 0 else 'EEF4FB', line=BDR, lw=0.6, ml=0.10, margin=0)
        box(sl, 2.20, ty, 4.37, rh, [[(val, dict(size=11, color=MUTED if dim else INK))]],
            fill='FFFFFF' if k % 2 == 0 else 'F8FAFD', line=BDR, lw=0.6, ml=0.10, margin=0)
        ty += rh

    # Right ISA Matrix
    box(sl, 6.80, 1.54, 6.08, 0.32, [[('  TABLE 1-2  ·  SUPPORTED ISA  (37 / 40)', dict(size=9.5, bold=True, color='FFFFFF', font=MONO))]], fill=COBALT, margin=0)
    gcols = [COPPER, COBALT, '14746F', 'B45309', '9B2C2C', '4B5EAA', NAVY]
    iy = 1.94
    for idx_g, (gname, cnt, ops) in enumerate(ISA_GROUPS):
        gc = gcols[idx_g]
        nr = (len(ops) + 4) // 5
        gh = 0.31 * nr + 0.13
        box(sl, 6.80, iy, 0.68, gh, [[(gname, dict(size=11.5 if len(gname) < 3 else 9.5, bold=True, color='FFFFFF', font=MONO))]],
            fill=gc, align='c', margin=0)
        box(sl, 7.48, iy, 4.84, gh, '', fill='FFFFFF', line=BDR, lw=0.6)
        for k, op in enumerate(ops):
            box(sl, 7.56 + (k % 5) * 0.94, iy + 0.06 + (k // 5) * 0.31, 0.90, 0.29,
                [[(op, dict(size=11, bold=True, color=INK, font=MONO))]], align='c', margin=0)
        box(sl, 12.32, iy, 0.56, gh, [[(str(cnt), dict(size=12, bold=True, color=gc, font=MONO))]],
            fill=ICE, line=BDR, lw=0.6, align='c', margin=0)
        iy += gh + 0.065
    box(sl, 6.80, iy + 0.04, 6.08, 0.40,
        [[('UNIMPLEMENTED   ', dict(size=9, bold=True, color=COPPER, font=MONO)),
          ('FENCE · ECALL · EBREAK', dict(size=10.5, color=MUTED, font=MONO))]],
        fill='FFFFFF', line=BDR, lw=0.85, dash='dash', align='c', margin=0)

    # --- Slide 4: R-Type Data Path (Technical Blueprint Plate) ---
    sl = add_blank(prs, BG)
    hdr(sl, 'SEC 03', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정한다', 4)

    # Left: Blueprint Figure Box with dark navy header strip
    box(sl, 0.45, 1.54, 6.64, 0.30, [[('  FIG 3-1  ·  R-TYPE SINGLE-CYCLE DATAPATH', dict(size=8.5, bold=True, color='FFFFFF', font=MONO))]], fill=NAVY, margin=0)
    box(sl, 0.45, 1.84, 6.64, 5.26, '', fill='FFFFFF', line=NAVY, lw=1.0)
    place_picture_fit(sl, ASSET_DATAPATH, 0.52, 1.90, 6.50, 5.14, 1200, 1006)

    # Right: Technical Specs
    rx, rw = 7.30, 5.58
    box(sl, rx, 1.54, rw, 0.28, [[('  ENCODING  ·  32-BIT R-TYPE', dict(size=8.5, bold=True, color='FFFFFF', font=MONO))]], fill=COBALT, margin=0)
    fx = rx
    for flab, brng, bits in R_BITFIELDS:
        fw = rw * (bits / 32.0)
        key = flab in ('funct7', 'f3')
        box(sl, fx, 1.82, fw, 0.34, [[(flab, dict(size=9.5, bold=True, color='FFFFFF' if key else NAVY, font=MONO))]],
            fill=COPPER if key else ICE, line=BDR, lw=0.75, align='c', margin=0)
        box(sl, fx, 2.17, fw, 0.20, [[(brng, dict(size=7.5, color=MUTED, font=MONO))]], align='c', margin=0)
        fx += fw

    box(sl, rx, 2.48, rw, 0.28, [[('  ALU OPERATIONS  ·  10 INSTRUCTIONS', dict(size=8.5, bold=True, color='FFFFFF', font=MONO))]], fill=NAVY, margin=0)
    oy = 2.76
    for r_i, (o1, b1, d1, o2, b2, d2) in enumerate(R_OPS_PAIRS):
        rh = 0.31
        box(sl, rx, oy, rw, rh, '', fill='FFFFFF' if r_i % 2 == 0 else 'EEF4FB', line=BDR, lw=0.5)
        box(sl, rx + 0.08, oy, 0.54, rh, [[(o1, dict(size=9.5, bold=True, color=COPPER if o1 == 'SUB' else NAVY, font=MONO))]], margin=0)
        box(sl, rx + 0.64, oy, 0.70, rh, [[(b1, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, rx + 1.34, oy, 1.36, rh, [[(d1, dict(size=8.5, color=INK, font=MONO))]], margin=0)
        box(sl, rx + 2.76, oy, 0.012, rh, '', fill=BDR)
        box(sl, rx + 2.84, oy, 0.54, rh, [[(o2, dict(size=9.5, bold=True, color=COPPER if o2 in ('SUB', 'SRA') else NAVY, font=MONO))]], margin=0)
        box(sl, rx + 3.40, oy, 0.70, rh, [[(b2, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, rx + 4.10, oy, 1.42, rh, [[(d2, dict(size=8.5, color=INK, font=MONO))]], margin=0)
        oy += rh

    box(sl, rx, 4.48, rw, 0.28, [[('  CONTROL SIGNALS  ·  TRUTH TABLE', dict(size=8.5, bold=True, color='FFFFFF', font=MONO))]], fill=NAVY, margin=0)
    cy = 4.76
    for r_i, (sig, val, why) in enumerate(R_CTRL_SIGNALS):
        rh = 0.37
        hi = sig in ('write_en', 'alu_control')
        box(sl, rx, cy, rw, rh, '', fill='FFFFFF' if r_i % 2 == 0 else 'EEF4FB', line=BDR, lw=0.5)
        box(sl, rx + 0.08, cy, 1.35, rh, [[(sig, dict(size=9.5, bold=True, color=NAVY, font=MONO))]], margin=0)
        box(sl, rx + 1.46, cy, 1.02, rh, [[(val, dict(size=9.5, bold=True, color=COPPER if hi else COBALT, font=MONO))]], margin=0)
        box(sl, rx + 2.52, cy, 3.00, rh, [[(why, dict(size=9.5, color=INK))]], margin=0)
        cy += rh

    # --- Slide 5: R-Type 경계값 Simulation ---
    sl = add_blank(prs, BG)
    hdr(sl, 'SEC 03', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', 5)

    bp_badges = [(COBALT, '7DD3FC'), (COPPER, 'FDBA74'), ('14746F', '5EEAD4'), ('4B5EAA', 'A5B4FC')]
    render_code_panel(sl, 0.45, 1.50, 4.10, 2.50,
                      bg='0C1C33', border=NAVY, kw_c='93C5FD', num_c='FDBA74', txt_c='F1F5F9',
                      badge_cols=bp_badges, radius=0.02, border_lw=1.0, label_c='7FA2C9',
                      badge_shape=MSO_SHAPE.ROUNDED_RECTANGLE, pt=10.5)

    tx, tw = 4.72, 8.16
    cols = [(0.00, 0.40, '#'), (0.40, 2.86, '경계값과 근거'), (3.26, 2.25, 'asm'), (5.51, 2.65, '결과 (simulation)')]
    box(sl, tx, 1.50, tw, 0.30, '', fill=NAVY)
    for ox, cw, ch in cols:
        box(sl, tx + ox, 1.50, cw, 0.30, [[(ch, dict(size=9.5, bold=True, color='FFFFFF'))]], align='c', margin=0)
    ry = 1.80
    rrh = (2.50 - 0.30) / 4
    for idx, (num, _, b1, b2, a1, a2, r1, r2) in enumerate(R_CASES):
        c_m, _ = bp_badges[idx]
        box(sl, tx, ry, tw, rrh, '', fill='FFFFFF' if idx % 2 == 0 else 'EEF4FB', line=BDR, lw=0.6)
        box(sl, tx, ry, 0.40, rrh, [[(num, dict(size=11, bold=True, color='FFFFFF', font=MONO))]], fill=c_m, align='c', margin=0)
        box(sl, tx + 0.46, ry, 2.76, rrh, [[(b1, dict(size=10.5, bold=True, color=NAVY))], [(b2, dict(size=8.8, color=MUTED))]], margin=0)
        box(sl, tx + 3.30, ry, 2.18, rrh, [[(a1, dict(size=9.5, bold=True, color=INK, font=MONO))], [(a2, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, tx + 5.56, ry, 2.56, rrh, [[(r1, dict(size=10, bold=True, color=c_m, font=MONO))], [(r2, dict(size=8.5, color=MUTED))]], margin=0)
        ry += rrh

    render_wave_with_badges(sl, 0.45, 4.14, 12.43, 3.10, bp_badges,
                            frame_fill='000000', frame_line=NAVY, frame_lw=1.2, frame_radius=0.01,
                            badge_shape=MSO_SHAPE.ROUNDED_RECTANGLE,
                            caption='FIG 3-2  ·  VERDI SIMULATION WAVEFORM  (255 ~ 315 ns)',
                            caption_c='93C5FD')

    out = os.path.join(SOURCE_DIR, '03_Blueprint_Cadet.pptx')
    prs.save(out)
    return out


# ==============================================================================
# CANDIDATE 04 : NORDIC BENTO (모던 노르딕 벤토 / Linear · Apple HIG 클린)
# - Soft Alabaster #F6F7F5, Pure White Floating Bento Cards #FFFFFF, Forest Emerald #0F5C4A, Coral #D95D39
# - Cover: Modular Bento Grid Showcase; Agenda: 2×2 Airy Bento Grid; Header: Floating Pill Breadcrumb
# ==============================================================================
def build_04_bento():
    BG, CARD, BDR = 'F5F6F3', 'FFFFFF', 'E2E5DF'
    INK, MUTED = '1C2420', '5E6B64'
    EMER, EMER_LT, CORAL, CORAL_LT, SLATE = '0F5C4A', 'E4F2EE', 'D95D39', 'FCECE7', '3A506B'
    prs = new_prs('04 Nordic Bento', dict(
        dk1=INK, lt1=BG, dk2=MUTED, lt2=CARD,
        accent1=EMER, accent2=CORAL, accent3=SLATE, accent4='2E7D6B',
        accent5='8E6C3A', accent6='7C8781', hlink=EMER, folHlink=SLATE
    ))

    def hdr(sl, pill_txt, title, concl, pg):
        # Airy open header — NO heavy top bar! Just floating soft-mint pill + page pill
        box(sl, 0.45, 0.24, 2.65, 0.28,
            [[(pill_txt, dict(size=9, bold=True, color=EMER, font=KR))]],
            fill=EMER_LT, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
        box(sl, 12.18, 0.24, 0.70, 0.28,
            [[(f'{pg:02d} / 05', dict(size=8.5, bold=True, color=MUTED, font=MONO))]],
            fill=CARD, line=BDR, lw=0.75, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
        box(sl, 0.45, 0.56, 12.43, 0.44,
            [[(title, dict(size=22, bold=True, color=INK))]], margin=0)
        if concl:
            box(sl, 0.45, 1.04, 12.43, 0.40, '', fill=CARD, line=BDR, lw=0.85,
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.28)
            box(sl, 0.62, 1.18, 0.12, 0.12, '', fill=CORAL, shape=MSO_SHAPE.OVAL)
            box(sl, 0.84, 1.04, 11.90, 0.40,
                [[(concl, dict(size=12.5, bold=True, color='2C3832'))]], margin=0)

    # --- Slide 1: Modular Bento Showcase Cover ---
    sl = add_blank(prs, BG)
    # Left Large Hero Bento Card
    box(sl, 0.50, 0.50, 7.62, 6.50, '', fill=CARD, line=BDR, lw=1.0,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    box(sl, 0.96, 1.00, 3.30, 0.36,
        [[('●  RV32I PROCESSOR ARCHITECTURE', dict(size=9, bold=True, color=EMER, font=MONO))]],
        fill=EMER_LT, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
    box(sl, 0.96, 1.72, 6.70, 1.72,
        [[('RV32I', dict(size=50, bold=True, color=EMER, font=SANS))],
         [('Single-Cycle CPU 설계 및 검증', dict(size=32, bold=True, color=INK))]], margin=0)
    box(sl, 0.96, 3.68, 6.50, 0.96,
        [[('37개 기본 명령어 데이터패스와 제어 신호 설계 근거,', dict(size=14, color=MUTED))],
         [('경계값 시뮬레이션 및 func.c 전체 실행 파형 검증', dict(size=14, color=MUTED))]], margin=0)

    # Metadata chips at bottom of hero card
    box(sl, 0.96, 5.56, 6.68, 0.012, '', fill=BDR)
    for mx, ml, mv in [(0.96, 'PRESENTER', '발표자 이름'), (3.25, 'AFFILIATION', '소속 / 팀명'), (5.65, 'DATE', '2026. 12.')]:
        box(sl, mx, 5.76, 2.05, 0.24, [[(ml, dict(size=8, bold=True, color='8A9690', font=MONO, spc=80))]], margin=0)
        box(sl, mx, 6.02, 2.05, 0.36, [[(mv, dict(size=13.5, bold=True, color=INK))]], margin=0)

    # Right Bento Column (4 modular cards!)
    rx = 8.34
    # Top-Right: Two small metric bento cards side by side
    box(sl, rx, 0.50, 2.16, 1.98, '', fill=EMER, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.10)
    box(sl, rx + 0.22, 0.72, 1.72, 0.26, [[('EXECUTION', dict(size=8.5, bold=True, color='A7D9CC', font=MONO))]], margin=0)
    box(sl, rx + 0.22, 1.06, 1.72, 0.64, [[('CPI = 1', dict(size=26, bold=True, color='FFFFFF', font=SANS))]], margin=0)
    box(sl, rx + 0.22, 1.82, 1.72, 0.44, [[('모든 명령 1 cycle 실행', dict(size=10, color='D5EFE8'))]], margin=0)

    box(sl, rx + 2.34, 0.50, 2.16, 1.98, '', fill=CARD, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.10)
    box(sl, rx + 2.56, 0.72, 1.72, 0.26, [[('ISA COVERAGE', dict(size=8.5, bold=True, color=CORAL, font=MONO))]], margin=0)
    box(sl, rx + 2.56, 1.06, 1.72, 0.64, [[('37 / 40', dict(size=26, bold=True, color=INK, font=SANS))]], margin=0)
    box(sl, rx + 2.56, 1.82, 1.72, 0.44, [[('RV32I Base ISA 구현', dict(size=10, color=MUTED))]], margin=0)

    # Mid-Right: Instruction Type Tag Cloud Bento Card
    box(sl, rx, 2.68, 4.50, 2.08, '', fill=CARD, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    box(sl, rx + 0.24, 2.86, 4.02, 0.28, [[('9 INSTRUCTION TYPES VERIFIED', dict(size=8.5, bold=True, color=MUTED, font=MONO))]], margin=0)
    tags = ['R-Type', 'I-Type', 'IL-Load', 'S-Store', 'B-Branch', 'JAL', 'JALR', 'LUI', 'AUIPC']
    for k, tg in enumerate(tags):
        tw_c = 1.26
        tx_c = rx + 0.24 + (k % 3) * (tw_c + 0.12)
        ty_c = 3.24 + (k // 3) * 0.46
        hi = k in (0, 4)
        box(sl, tx_c, ty_c, tw_c, 0.36, [[(tg, dict(size=9.5, bold=True, color=CORAL if hi else EMER, font=MONO))]],
            fill=CORAL_LT if hi else EMER_LT, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.45)

    # Bottom-Right: Memory & Verification Card (dark forest slate accent!)
    box(sl, rx, 4.96, 4.50, 2.04, '', fill='1B2722', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    box(sl, rx + 0.24, 5.14, 4.02, 0.28, [[('MEMORY & VERIFICATION', dict(size=8.5, bold=True, color='7CC9B5', font=MONO))]], margin=0)
    for k, (ml, mv) in enumerate([('Instruction ROM', '201 word (804 Byte)'), ('Data RAM', '256 Byte · 1/2/4B'), ('Simulation', 'Boundary + func.c Verdi')]):
        my = 5.52 + k * 0.44
        box(sl, rx + 0.24, my, 1.55, 0.34, [[(ml, dict(size=9.5, color='9AB0A6', font=MONO))]], margin=0)
        box(sl, rx + 1.85, my, 2.42, 0.34, [[(mv, dict(size=10, bold=True, color='FFFFFF', font=MONO))]], align='r', margin=0)

    # --- Slide 2: 2×2 Modular Bento Grid Agenda ---
    sl = add_blank(prs, BG)
    hdr(sl, '00 · 발표 구성', '발표 목차', '핵심 스펙, 메모리 구조, 타입별 동작 검증, C 프로그램 전체 실행의 4단계로 구성된다', 2)

    bento_pos = [(0.45, 1.62, 6.08, 2.60), (6.79, 1.62, 6.08, 2.60),
                 (0.45, 4.44, 6.08, 2.72), (6.79, 4.44, 6.08, 2.72)]
    bento_acc = [(EMER, EMER_LT), (SLATE, 'E8EEF5'), (CORAL, CORAL_LT), ('2E7D6B', EMER_LT)]
    for idx, ((num, title, desc, chips), (bx, by, bw, bh), (ac, alt)) in enumerate(zip(AGENDA_ITEMS, bento_pos, bento_acc)):
        box(sl, bx, by, bw, bh, '', fill=CARD, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
        box(sl, bx + 0.28, by + 0.26, 0.72, 0.38,
            [[(f'PART {num}', dict(size=8.5, bold=True, color=ac, font=MONO))]],
            fill=alt, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.45)
        box(sl, bx + 0.28, by + 0.76, bw - 0.56, 0.46, [[(title, dict(size=19, bold=True, color=INK))]], margin=0)
        box(sl, bx + 0.28, by + 1.24, bw - 0.56, 0.44, [[(desc, dict(size=11.5, color=MUTED))]], margin=0)
        if chips:
            n_row = 5 if len(chips) > 5 else 3
            for k, ch in enumerate(chips):
                cw = (bw - 0.56 - 0.10 * (n_row - 1)) / n_row
                cx_c = bx + 0.28 + (k % n_row) * (cw + 0.10)
                cy_c = by + 1.76 + (k // n_row) * 0.42
                box(sl, cx_c, cy_c, cw, 0.34,
                    [[(ch, dict(size=9.5, bold=True, color=ac, font=MONO if ch.isascii() else KR))]],
                    fill=alt, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.4)
        else:
            pills = ['32-bit ISA', '37/40 Ops', 'CPI = 1', 'ROM 804B · RAM 256B'] if idx == 0 else \
                    ['.text / .data / .bss', 'Stack vs Heap', '48B Stack Frame']
            cx_c = bx + 0.28
            for p_s in pills:
                pw_c = 1.12 if len(p_s) < 12 else 1.78
                box(sl, cx_c, by + 1.86, pw_c, 0.36, [[(p_s, dict(size=9.5, bold=True, color=ac, font=MONO))]],
                    fill=alt, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.4)
                cx_c += pw_c + 0.08

    # --- Slide 3: CPU Spec (Twin Floating Bento Cards) ---
    sl = add_blank(prs, BG)
    hdr(sl, '01 · CPU 스펙', 'RV32I CPU 스펙',
        'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32-bit CPU다', 3)

    # Left Card
    box(sl, 0.45, 1.62, 6.10, 5.52, '', fill=CARD, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    box(sl, 0.70, 1.80, 5.60, 0.30, [[('하드웨어 사양', dict(size=13.5, bold=True, color=INK))]], margin=0)
    ty = 2.18
    for k, (item, val) in enumerate(SPEC_ROWS):
        rh = 0.52
        dim = (k == len(SPEC_ROWS) - 1)
        if k % 2 == 0:
            box(sl, 0.65, ty, 5.70, rh, '', fill='F8F9F7', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
        box(sl, 0.78, ty, 1.58, rh, [[(item, dict(size=11, bold=True, color='8A9690' if dim else EMER))]], margin=0)
        box(sl, 2.40, ty, 3.88, rh, [[(val, dict(size=11, color='8A9690' if dim else INK))]], margin=0)
        ty += rh

    # Right Card
    box(sl, 6.78, 1.62, 6.10, 5.52, '', fill=CARD, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    box(sl, 7.02, 1.80, 5.62, 0.30, [[('지원 명령 37개', dict(size=13.5, bold=True, color=INK))]], margin=0)
    gcols = [(CORAL, CORAL_LT), (EMER, EMER_LT), ('1B7A6E', 'E5F3F1'), ('B07219', 'FAF1E4'),
             ('B84255', 'FAEBEF'), (SLATE, 'E9EFF5'), ('5B4E8A', 'EFEDF7')]
    iy = 2.16
    for idx_g, (gname, cnt, ops) in enumerate(ISA_GROUPS):
        gc, glt = gcols[idx_g]
        nr = (len(ops) + 4) // 5
        gh = 0.285 * nr + 0.115
        box(sl, 7.02, iy, 0.64, gh, [[(gname, dict(size=11 if len(gname) < 3 else 9.5, bold=True, color='FFFFFF', font=MONO))]],
            fill=gc, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.22)
        box(sl, 7.74, iy, 4.38, gh, '', fill=glt, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
        for k, op in enumerate(ops):
            box(sl, 7.80 + (k % 5) * 0.86, iy + 0.055 + (k // 5) * 0.285, 0.84, 0.28,
                [[(op, dict(size=10.5, bold=True, color=INK, font=MONO))]], align='c', margin=0)
        box(sl, 12.18, iy, 0.46, gh, [[(str(cnt), dict(size=11.5, bold=True, color=gc, font=MONO))]], align='c', margin=0)
        iy += gh + 0.06
    box(sl, 7.02, iy + 0.03, 5.62, 0.38,
        [[('미구현  ', dict(size=10, bold=True, color=MUTED)), ('FENCE · ECALL · EBREAK', dict(size=10.5, color=MUTED, font=MONO))]],
        fill='F8F9F7', line=BDR, lw=0.85, dash='dash', align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.35)

    # --- Slide 4: R-Type Data Path (Clean Bento Card Modules) ---
    sl = add_blank(prs, BG)
    hdr(sl, '03 · Data path', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정한다', 4)

    # Left Bento Card for Datapath
    box(sl, 0.45, 1.60, 6.62, 5.56, '', fill=CARD, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    place_picture_fit(sl, ASSET_DATAPATH, 0.56, 1.72, 6.40, 5.32, 1200, 1006)

    # Right Bento Stack (3 rounded cards)
    rx, rw = 7.28, 5.60
    # Card 1: Format
    box(sl, rx, 1.60, rw, 0.94, '', fill=CARD, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
    box(sl, rx + 0.18, 1.68, rw - 0.36, 0.22, [[('명령어 형식', dict(size=9.5, bold=True, color=MUTED))]], margin=0)
    fx = rx + 0.18
    fw_tot = rw - 0.36
    for flab, brng, bits in R_BITFIELDS:
        fw = fw_tot * (bits / 32.0)
        key = flab in ('funct7', 'f3')
        box(sl, fx, 1.94, fw - 0.03, 0.32, [[(flab, dict(size=9, bold=True, color='FFFFFF' if key else EMER, font=MONO))]],
            fill=CORAL if key else EMER_LT, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.20)
        box(sl, fx, 2.28, fw - 0.03, 0.18, [[(brng, dict(size=7.5, color=MUTED, font=MONO))]], align='c', margin=0)
        fx += fw

    # Card 2: 10 Ops
    box(sl, rx, 2.68, rw, 1.92, '', fill=CARD, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    box(sl, rx + 0.18, 2.76, rw - 0.36, 0.22, [[('지원 연산  (10개)', dict(size=9.5, bold=True, color=MUTED))]], margin=0)
    oy = 3.02
    for r_i, (o1, b1, d1, o2, b2, d2) in enumerate(R_OPS_PAIRS):
        rh = 0.29
        if r_i % 2 == 0:
            box(sl, rx + 0.12, oy, rw - 0.24, rh, '', fill='F8F9F7', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
        box(sl, rx + 0.18, oy, 0.54, rh, [[(o1, dict(size=9.5, bold=True, color=CORAL if o1 == 'SUB' else EMER, font=MONO))]], margin=0)
        box(sl, rx + 0.72, oy, 0.68, rh, [[(b1, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, rx + 1.40, oy, 1.28, rh, [[(d1, dict(size=8.5, color=INK, font=MONO))]], margin=0)
        box(sl, rx + 2.84, oy, 0.54, rh, [[(o2, dict(size=9.5, bold=True, color=CORAL if o2 in ('SUB', 'SRA') else EMER, font=MONO))]], margin=0)
        box(sl, rx + 3.38, oy, 0.68, rh, [[(b2, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, rx + 4.06, oy, 1.38, rh, [[(d2, dict(size=8.5, color=INK, font=MONO))]], margin=0)
        oy += rh

    # Card 3: Control Signals
    box(sl, rx, 4.74, rw, 2.42, '', fill=CARD, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    box(sl, rx + 0.18, 4.82, rw - 0.36, 0.24, [[('제어 신호 truth table', dict(size=9.5, bold=True, color=MUTED))]], margin=0)
    cy = 5.10
    for r_i, (sig, val, why) in enumerate(R_CTRL_SIGNALS):
        rh = 0.32
        hi = sig in ('write_en', 'alu_control')
        if r_i % 2 == 0:
            box(sl, rx + 0.12, cy, rw - 0.24, rh, '', fill='F8F9F7', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
        box(sl, rx + 0.18, cy, 1.32, rh, [[(sig, dict(size=9.5, bold=True, color=INK, font=MONO))]], margin=0)
        box(sl, rx + 1.52, cy, 1.00, rh, [[(val, dict(size=9.5, bold=True, color=CORAL if hi else EMER, font=MONO))]], margin=0)
        box(sl, rx + 2.54, cy, 2.90, rh, [[(why, dict(size=9.5, color='3A4540'))]], margin=0)
        cy += rh

    # --- Slide 5: R-Type 경계값 Simulation ---
    sl = add_blank(prs, BG)
    hdr(sl, '03 · 경계값 simulation', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', 5)

    nb_badges = [(EMER, '6EE7B7'), (CORAL, 'FDA4AF'), (SLATE, '93C5FD'), ('8E6C3A', 'FCD34D')]
    render_code_panel(sl, 0.45, 1.56, 4.08, 2.48,
                      bg='1B2420', border='2D3A34', kw_c='86EFAC', num_c='FCD34D', txt_c='F1F5F2',
                      badge_cols=nb_badges, radius=0.05, border_lw=0.8, label_c='7C9187', pt=10.5)

    # Bento Table Card
    tx, tw = 4.70, 8.18
    box(sl, tx, 1.56, tw, 2.48, '', fill=CARD, line=BDR, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    cols = [(0.10, 0.36, '#'), (0.48, 2.78, '경계값과 근거'), (3.30, 2.22, 'asm'), (5.56, 2.52, '결과 (simulation)')]
    box(sl, tx + 0.08, 1.62, tw - 0.16, 0.28, '', fill='F1F3EF', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25)
    for ox, cw, ch in cols:
        box(sl, tx + ox, 1.62, cw, 0.28, [[(ch, dict(size=9.5, bold=True, color=MUTED))]], align='c', margin=0)
    ry = 1.94
    rrh = (2.48 - 0.44) / 4
    for idx, (num, _, b1, b2, a1, a2, r1, r2) in enumerate(R_CASES):
        c_m, _ = nb_badges[idx]
        if idx % 2 == 1:
            box(sl, tx + 0.08, ry, tw - 0.16, rrh, '', fill='F8F9F7', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
        box(sl, tx + 0.14, ry + (rrh - 0.25) / 2, 0.25, 0.25, num, fill=c_m,
            shape=MSO_SHAPE.OVAL, size=10, bold=True, color='FFFFFF', align='c', margin=0)
        box(sl, tx + 0.48, ry, 2.78, rrh, [[(b1, dict(size=10.5, bold=True, color=INK))], [(b2, dict(size=8.8, color=MUTED))]], margin=0)
        box(sl, tx + 3.30, ry, 2.22, rrh, [[(a1, dict(size=9.5, bold=True, color=INK, font=MONO))], [(a2, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, tx + 5.56, ry, 2.52, rrh, [[(r1, dict(size=10, bold=True, color=c_m, font=MONO))], [(r2, dict(size=8.5, color=MUTED))]], margin=0)
        ry += rrh

    render_wave_with_badges(sl, 0.45, 4.18, 12.43, 3.06, nb_badges,
                            frame_fill='000000', frame_line=BDR, frame_lw=1.0, frame_radius=0.04,
                            caption='VERDI SIMULATION  ·  255 – 315 ns  ·  R-TYPE BOUNDARY CHECK',
                            caption_c='7CC9B5')

    out = os.path.join(SOURCE_DIR, '04_Nordic_Bento.pptx')
    prs.save(out)
    return out


# ==============================================================================
# CANDIDATE 05 : EDITORIAL PAPER (에디토리얼 저널 / 아카데믹 모노그래프)
# - Warm Cream Paper #FAF6EE, Espresso Ink #1E1A16, Terracotta #8C2D23, Sage #4A634E, Antique Gold #B38332
# - Cover: Framed Academic Folio Centered Typography; Agenda: 32/68 Split Linen Contents Spread
# - Header: Serif Section Index + Editorial Folio Footer
# ==============================================================================
def build_05_editorial():
    BG, LINEN, CARD, BDR = 'FAF6EE', 'EFE8DA', 'FFFDF9', 'D7CBB8'
    INK, MUTED = '1E1A16', '685E53'
    TERRA, TERRA_LT, SAGE, SAGE_LT, GOLD = '8C2D23', 'F6E6E4', '4A634E', 'E8EFE9', 'B38332'
    prs = new_prs('05 Editorial Paper', dict(
        dk1=INK, lt1=BG, dk2=MUTED, lt2=LINEN,
        accent1=TERRA, accent2=SAGE, accent3=GOLD, accent4='3B596A',
        accent5='6D4C6E', accent6='8A7F72', hlink=TERRA, folHlink=SAGE
    ))

    def hdr(sl, roman, sec_name, title, concl, pg):
        # Left margin editorial rail
        box(sl, 0.00, 0.00, 0.14, 7.50, '', fill=TERRA)
        # Classic Serif section numeral + title
        box(sl, 0.48, 0.24, 0.62, 0.56,
            [[(roman, dict(size=24, bold=True, color=TERRA, font=SERIF))]], margin=0)
        box(sl, 1.12, 0.30, 0.014, 0.42, '', fill=BDR)
        box(sl, 1.28, 0.22, 9.00, 0.22,
            [[(sec_name, dict(size=8.5, bold=True, color=SAGE, font=MONO, spc=90))]], margin=0)
        box(sl, 1.28, 0.42, 10.60, 0.42,
            [[(title, dict(size=21.5, bold=True, color=INK))]], margin=0)
        # Subtle folio page right
        box(sl, 11.90, 0.34, 0.98, 0.30,
            [[(f'p. {pg:02d}', dict(size=10.5, italic=True, color=MUTED, font=SERIF))]], align='r', margin=0)
        if concl:
            box(sl, 0.48, 0.94, 12.40, 0.40, '', fill=LINEN)
            box(sl, 0.48, 0.94, 0.05, 0.40, '', fill=TERRA)
            box(sl, 0.64, 0.94, 12.14, 0.40,
                [[('요지  ·  ', dict(size=10.5, bold=True, color=TERRA)), (concl, dict(size=12.5, color=INK))]], margin=0)
        box(sl, 0.48, 1.40, 12.40, 0.012, '', fill=BDR)

    # --- Slide 1: Framed Academic Monograph Cover (Centered Folio) ---
    sl = add_blank(prs, BG)
    # Double hairline editorial frame
    box(sl, 0.42, 0.38, 12.49, 6.74, '', line=BDR, lw=1.2)
    box(sl, 0.52, 0.48, 12.29, 6.54, '', line='E6DEC9', lw=0.6)
    # Top masthead band inside frame
    box(sl, 0.52, 0.48, 12.29, 0.54, '', fill=LINEN)
    box(sl, 0.85, 0.58, 5.50, 0.34,
        [[('TECHNICAL MONOGRAPH  ·  PROCESSOR ARCHITECTURE', dict(size=9, bold=True, color=MUTED, font=MONO, spc=90))]], margin=0)
    box(sl, 8.80, 0.58, 3.68, 0.34,
        [[('VOL. XIII  ·  RV32I-SC', dict(size=9, bold=True, color=TERRA, font=MONO, spc=80))]], align='r', margin=0)

    # Centered Monumental Serif + Korean Title
    box(sl, 1.20, 1.56, 10.93, 0.34,
        [[('SYSTEMVERILOG RTL IMPLEMENTATION & VERIFICATION', dict(size=10, bold=True, color=SAGE, font=MONO, spc=120))]],
        align='c', margin=0)
    box(sl, 1.20, 1.98, 10.93, 1.00,
        [[('RV32I Single-Cycle CPU', dict(size=48, bold=True, color=INK, font=SERIF))]], align='c', margin=0)
    box(sl, 1.20, 3.00, 10.93, 0.72,
        [[('설계 및 검증 보고서', dict(size=30, bold=True, color=TERRA))]], align='c', margin=0)

    # Editorial ornamental divider (terracotta center bar + gold hairlines)
    box(sl, 4.10, 3.92, 5.13, 0.014, '', fill=BDR)
    box(sl, 6.12, 3.89, 1.09, 0.06, '', fill=TERRA)

    # 3-Column Academic Abstract Strip
    cols_ed = [
        ('I. ARCHITECTURE',  '37 / 40 RV32I ISA · CPI = 1\n32×32b Reg · ROM 804B · RAM 256B'),
        ('II. BOUNDARY SIM', '9종 명령어 타입 데이터패스\n경계값 중심 Verdi 시뮬레이션'),
        ('III. FULL TRACE',  'C 프로그램 (func.c) 빌드\n어셈블리·스택·전체 파형 추적'),
    ]
    for i, (ct, cb) in enumerate(cols_ed):
        cx = 1.05 + i * 3.82
        box(sl, cx, 4.30, 3.55, 0.28, [[(ct, dict(size=9.5, bold=True, color=TERRA if i == 0 else SAGE, font=MONO, spc=60))]], align='c', margin=0)
        box(sl, cx, 4.62, 3.55, 0.78, [[(cb, dict(size=11, color=MUTED))]], align='c', margin=0)
        if i < 2:
            box(sl, cx + 3.68, 4.38, 0.012, 0.92, '', fill=BDR)

    # Bottom Editorial Folio Bar (Editable Metadata)
    box(sl, 0.95, 5.84, 11.43, 0.014, '', fill=BDR)
    box(sl, 1.05, 6.04, 3.50, 0.62,
        [[('PRESENTER', dict(size=8, bold=True, color='9A8E7F', font=MONO, spc=90))],
         [('발표자 이름', dict(size=13.5, bold=True, color=INK))]], align='c', margin=0)
    box(sl, 4.92, 6.04, 3.50, 0.62,
        [[('AFFILIATION', dict(size=8, bold=True, color='9A8E7F', font=MONO, spc=90))],
         [('소속 / 팀명', dict(size=13.5, bold=True, color=INK))]], align='c', margin=0)
    box(sl, 8.78, 6.04, 3.50, 0.62,
        [[('DATE', dict(size=8, bold=True, color='9A8E7F', font=MONO, spc=90))],
         [('2026. 12.', dict(size=13.5, bold=True, color=INK, font=SERIF))]], align='c', margin=0)

    # --- Slide 2: 32/68 Split Warm Linen Contents Spread ---
    sl = add_blank(prs, BG)
    box(sl, 0.00, 0.00, 0.14, 7.50, '', fill=TERRA)
    # Left 32% Solid Warm Linen Sidebar
    box(sl, 0.14, 0.00, 4.10, 7.50, '', fill=LINEN)
    box(sl, 4.24, 0.00, 0.014, 7.50, '', fill=BDR)

    box(sl, 0.56, 0.92, 3.30, 0.30, [[('TABLE OF CONTENTS', dict(size=9, bold=True, color=SAGE, font=MONO, spc=90))]], margin=0)
    box(sl, 0.56, 1.28, 3.30, 0.84, [[('Contents', dict(size=40, italic=True, bold=True, color=INK, font=SERIF))]], margin=0)
    box(sl, 0.56, 2.24, 1.00, 0.04, '', fill=TERRA)
    box(sl, 0.56, 2.54, 3.25, 1.50,
        [[('RV32I Single-Cycle CPU의 하드웨어 사양에서 출발해, 메모리 영역과 9종 명령어 타입의 데이터패스·경계값을 검증하고, 마지막으로 func.c 전체 실행 파형을 분석한다.',
           dict(size=11.5, color=MUTED))]], anchor='t', margin=0)
    # Bottom summary box inside linen sidebar
    box(sl, 0.56, 5.74, 3.25, 1.10,
        [[('SCOPE SUMMARY', dict(size=8.5, bold=True, color=TERRA, font=MONO, spc=70))],
         [('4 Chapters  ·  37 Instructions\nBoundary & Full-Program Sim', dict(size=10.5, color=INK))]],
        fill=BG, line=BDR, lw=0.8, margin=0.14)

    # Right 68%: Classic Editorial Chapter List with Roman numerals
    romans = ['I.', 'II.', 'III.', 'IV.']
    ry = 0.78
    for idx, ((_, title, desc, chips), rom) in enumerate(zip(AGENDA_ITEMS, romans)):
        rh = 1.72 if chips else 1.32
        box(sl, 4.76, ry + 0.04, 0.80, 0.58,
            [[(rom, dict(size=24, italic=True, bold=True, color=TERRA if idx in (0, 2) else SAGE, font=SERIF))]], margin=0)
        box(sl, 5.64, ry + 0.06, 7.10, 0.44, [[(title, dict(size=18.5, bold=True, color=INK))]], margin=0)
        box(sl, 5.64, ry + 0.52, 7.10, 0.36, [[(desc, dict(size=11.5, color=MUTED))]], margin=0)
        if chips:
            cx = 5.64
            cw = (7.10 - 0.08 * (len(chips) - 1)) / len(chips)
            for ch in chips:
                box(sl, cx, ry + 0.98, cw, 0.36,
                    [[(ch, dict(size=9.5, bold=True, color=TERRA if idx == 3 else SAGE,
                                font=MONO if ch.isascii() else KR))]],
                    fill=TERRA_LT if idx == 3 else SAGE_LT, line=BDR, lw=0.6, align='c', margin=0)
                cx += cw + 0.08
        ry += rh
        if idx < 3:
            box(sl, 4.76, ry - 0.14, 8.00, 0.012, '', fill=BDR)

    # --- Slide 3: CPU Spec (Academic Monograph Tables) ---
    sl = add_blank(prs, BG)
    hdr(sl, 'I.', 'CHAPTER 01  ·  SPECIFICATION', 'RV32I CPU 스펙',
        'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32-bit CPU다', 3)

    # Left: Warm Academic Book Table
    box(sl, 0.48, 1.56, 6.06, 0.28, [[('Table 1.  하드웨어 사양', dict(size=11.5, bold=True, color=INK, font=SERIF))]], margin=0)
    box(sl, 0.48, 1.88, 6.06, 0.025, '', fill=INK)
    ty = 1.94
    for k, (item, val) in enumerate(SPEC_ROWS):
        rh = 0.54
        dim = (k == len(SPEC_ROWS) - 1)
        if k % 2 == 1:
            box(sl, 0.48, ty, 6.06, rh, '', fill=LINEN)
        box(sl, 0.58, ty, 1.66, rh, [[(item, dict(size=11, bold=True, color='9A8E7F' if dim else TERRA))]], margin=0)
        box(sl, 2.28, ty, 4.18, rh, [[(val, dict(size=11, color='9A8E7F' if dim else INK))]], margin=0)
        ty += rh
        box(sl, 0.48, ty - 0.008, 6.06, 0.008 if k < len(SPEC_ROWS) - 1 else 0.025, '', fill=BDR if k < len(SPEC_ROWS) - 1 else INK)

    # Right: Warm ISA Groups
    box(sl, 6.86, 1.56, 6.02, 0.28, [[('Table 2.  지원 명령어 37종', dict(size=11.5, bold=True, color=INK, font=SERIF))]], margin=0)
    box(sl, 6.86, 1.88, 6.02, 0.025, '', fill=INK)
    gcols = [(TERRA, TERRA_LT), ('3B596A', 'E5EFF3'), (SAGE, SAGE_LT), (GOLD, 'F7EFE0'),
             ('9E4454', 'F6E7EA'), ('6D4C6E', 'EFE9F0'), ('5E554B', LINEN)]
    iy = 1.96
    for idx_g, (gname, cnt, ops) in enumerate(ISA_GROUPS):
        gc, glt = gcols[idx_g]
        nr = (len(ops) + 4) // 5
        gh = 0.31 * nr + 0.13
        box(sl, 6.86, iy, 0.66, gh, [[(gname, dict(size=11.5 if len(gname) < 3 else 9.5, bold=True, color=CARD, font=SERIF))]],
            fill=gc, align='c', margin=0)
        box(sl, 7.52, iy, 4.82, gh, '', fill=glt, line=BDR, lw=0.5)
        for k, op in enumerate(ops):
            box(sl, 7.60 + (k % 5) * 0.93, iy + 0.06 + (k // 5) * 0.31, 0.88, 0.29,
                [[(op, dict(size=11, bold=True, color=INK, font=MONO))]], align='c', margin=0)
        box(sl, 12.34, iy, 0.54, gh, [[(str(cnt), dict(size=11.5, bold=True, color=gc, font=SERIF))]],
            fill=CARD, line=BDR, lw=0.5, align='c', margin=0)
        iy += gh + 0.065
    box(sl, 6.86, iy + 0.04, 6.02, 0.40,
        [[('미구현 명령어  ·  ', dict(size=10, bold=True, color=MUTED)), ('FENCE · ECALL · EBREAK', dict(size=10.5, color=MUTED, font=MONO))]],
        fill=CARD, line=BDR, lw=0.8, dash='dash', align='c', margin=0)

    # --- Slide 4: R-Type Data Path (Museum-Mat Framed Plate) ---
    sl = add_blank(prs, BG)
    hdr(sl, 'III.', 'CHAPTER 03  ·  DATA PATH', 'R-Type  ·  레지스터끼리 연산',
        'rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정한다', 4)

    # Left: Museum-mat warm linen surround + white inner plate
    box(sl, 0.48, 1.56, 6.60, 5.56, '', fill=LINEN, line=BDR, lw=1.0)
    box(sl, 0.62, 1.70, 6.32, 5.04, '', fill='FFFFFF', line=BDR, lw=0.75)
    place_picture_fit(sl, ASSET_DATAPATH, 0.68, 1.76, 6.20, 4.92, 1200, 1006)
    box(sl, 0.62, 6.78, 6.32, 0.26, [[('Fig. 3.1 — R-Type Single-Cycle Datapath (rs1, rs2 → ALU → rd)', dict(size=9, italic=True, color=MUTED, font=SERIF))]], align='c', margin=0)

    # Right: Editorial Spec Stack
    rx, rw = 7.34, 5.54
    box(sl, rx, 1.56, rw, 0.24, [[('Instruction Format (32-bit)', dict(size=10, bold=True, color=INK, font=SERIF))]], margin=0)
    fx = rx
    for flab, brng, bits in R_BITFIELDS:
        fw = rw * (bits / 32.0)
        key = flab in ('funct7', 'f3')
        box(sl, fx, 1.84, fw, 0.34, [[(flab, dict(size=9.5, bold=True, color=CARD if key else INK, font=MONO))]],
            fill=TERRA if key else LINEN, line=BDR, lw=0.75, align='c', margin=0)
        box(sl, fx, 2.20, fw, 0.20, [[(brng, dict(size=7.5, color=MUTED, font=MONO))]], align='c', margin=0)
        fx += fw

    box(sl, rx, 2.52, rw, 0.24, [[('ALU Operations (10 Instructions)', dict(size=10, bold=True, color=INK, font=SERIF))]], margin=0)
    box(sl, rx, 2.78, rw, 0.02, '', fill=INK)
    oy = 2.82
    for r_i, (o1, b1, d1, o2, b2, d2) in enumerate(R_OPS_PAIRS):
        rh = 0.31
        if r_i % 2 == 1:
            box(sl, rx, oy, rw, rh, '', fill=LINEN)
        box(sl, rx + 0.06, oy, 0.54, rh, [[(o1, dict(size=9.5, bold=True, color=TERRA if o1 == 'SUB' else INK, font=MONO))]], margin=0)
        box(sl, rx + 0.62, oy, 0.70, rh, [[(b1, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, rx + 1.32, oy, 1.34, rh, [[(d1, dict(size=8.5, color=INK, font=MONO))]], margin=0)
        box(sl, rx + 2.72, oy + 0.04, 0.012, rh - 0.08, '', fill=BDR)
        box(sl, rx + 2.82, oy, 0.54, rh, [[(o2, dict(size=9.5, bold=True, color=TERRA if o2 in ('SUB', 'SRA') else INK, font=MONO))]], margin=0)
        box(sl, rx + 3.38, oy, 0.70, rh, [[(b2, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, rx + 4.08, oy, 1.40, rh, [[(d2, dict(size=8.5, color=INK, font=MONO))]], margin=0)
        oy += rh
    box(sl, rx, oy, rw, 0.02, '', fill=INK)

    box(sl, rx, 4.54, rw, 0.24, [[('Control Signals & Design Rationale', dict(size=10, bold=True, color=INK, font=SERIF))]], margin=0)
    box(sl, rx, 4.80, rw, 0.28, '', fill='2B241E')
    for ox, cw, ch in [(0.08, 1.35, '신호'), (1.46, 1.00, '값'), (2.52, 2.94, '설계 근거')]:
        box(sl, rx + ox, 4.80, cw, 0.28, [[(ch, dict(size=9.5, bold=True, color=CARD))]], margin=0)
    cy = 5.08
    for r_i, (sig, val, why) in enumerate(R_CTRL_SIGNALS):
        rh = 0.34
        hi = sig in ('write_en', 'alu_control')
        box(sl, rx, cy, rw, rh, '', fill=CARD if r_i % 2 == 0 else LINEN)
        box(sl, rx + 0.08, cy, 1.35, rh, [[(sig, dict(size=9.5, bold=True, color=INK, font=MONO))]], margin=0)
        box(sl, rx + 1.46, cy, 1.00, rh, [[(val, dict(size=9.5, bold=True, color=TERRA if hi else SAGE, font=MONO))]], margin=0)
        box(sl, rx + 2.52, cy, 2.94, rh, [[(why, dict(size=9.5, color=INK))]], margin=0)
        cy += rh
    box(sl, rx, cy, rw, 0.02, '', fill=INK)

    # --- Slide 5: R-Type 경계값 Simulation ---
    sl = add_blank(prs, BG)
    hdr(sl, 'III.', 'CHAPTER 03  ·  BOUNDARY SIMULATION', 'R-Type  ·  경계값 simulation',
        '부호가 바뀌는 0x7FFFFFFF ↔ 0x80000000 경계에서도 ALU 결과가 기대값과 같다', 5)

    ed_badges = [('3B596A', '89B4C7'), (TERRA, 'D98A82'), (SAGE, '93B898'), (GOLD, 'E8C47A')]
    render_code_panel(sl, 0.48, 1.54, 4.08, 2.48,
                      bg='221D19', border='443A32', kw_c='DFA3BE', num_c='E9B954', txt_c='F3ECE2',
                      badge_cols=ed_badges, radius=0.02, border_lw=0.9, label_c='A69B8E', pt=10.5)

    tx, tw = 4.74, 8.14
    cols = [(0.00, 0.40, '#'), (0.40, 2.84, '경계값과 근거'), (3.24, 2.24, 'asm'), (5.48, 2.66, '결과 (simulation)')]
    box(sl, tx, 1.54, tw, 0.30, '', fill='2B241E')
    for ox, cw, ch in cols:
        box(sl, tx + ox, 1.54, cw, 0.30, [[(ch, dict(size=9.5, bold=True, color=CARD))]], align='c', margin=0)
    ry = 1.84
    rrh = (2.48 - 0.30) / 4
    for idx, (num, _, b1, b2, a1, a2, r1, r2) in enumerate(R_CASES):
        c_m, _ = ed_badges[idx]
        box(sl, tx, ry, tw, rrh, '', fill=CARD if idx % 2 == 0 else LINEN, line=BDR, lw=0.5)
        box(sl, tx, ry, 0.40, rrh, [[(num, dict(size=11, bold=True, color=CARD, font=SERIF))]], fill=c_m, align='c', margin=0)
        box(sl, tx + 0.46, ry, 2.74, rrh, [[(b1, dict(size=10.5, bold=True, color=INK))], [(b2, dict(size=8.8, color=MUTED))]], margin=0)
        box(sl, tx + 3.28, ry, 2.18, rrh, [[(a1, dict(size=9.5, bold=True, color=INK, font=MONO))], [(a2, dict(size=8.5, color=MUTED, font=MONO))]], margin=0)
        box(sl, tx + 5.54, ry, 2.56, rrh, [[(r1, dict(size=10, bold=True, color=c_m, font=MONO))], [(r2, dict(size=8.5, color=MUTED))]], margin=0)
        ry += rrh

    render_wave_with_badges(sl, 0.48, 4.16, 12.40, 3.08, ed_badges,
                            frame_fill='000000', frame_line='443A32', frame_lw=1.0, frame_radius=0.01,
                            caption='Fig. 3.2 — Verdi Boundary Simulation Waveform (255 – 315 ns)',
                            caption_c='D7CBB8')

    out = os.path.join(SOURCE_DIR, '05_Editorial_Paper.pptx')
    prs.save(out)
    return out


if __name__ == '__main__':
    for fn in (build_01_swiss, build_02_obsidian, build_03_blueprint, build_04_bento, build_05_editorial):
        p = fn()
        print('Generated:', p)
