# v12 -> v13 : Warm Minimal (학술/기술 세미나 톤) 전체 리디자인 + 표지 슬라이드 생성 + 기존 plan 메모 삭제
# Usage: python3 v13.py ../draft_slide11_v12.pptx ../draft_slide11_v13.pptx
import sys
import os
from lxml import etree
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'draft_slide11_v12.pptx')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, '..', 'draft_slide11_v13.pptx')

KR = '맑은 고딕'
MONO = 'Consolas'
SERIF = 'Georgia'

# ---------------- Warm Minimal Palette ----------------
BG_IVORY     = 'FAF7F2'
SURFACE_CARD = 'FFFDF9'
SURFACE_TINT = 'F2ECE1'
SURFACE_LIN  = 'EAE2D6'
BORDER_WARM  = 'D8CEC0'
BORDER_SOFT  = 'E5DDD1'
INK_MAIN     = '1F1C18'
INK_MUTED    = '665E54'
INK_FAINT    = '8D8377'
DARK_PANEL   = '221F1D'
DARK_BORDER  = '433B35'
BURGUNDY     = '8F1D2C'
BURGUNDY_LT  = 'F7E5E8'
BURGUNDY_HI  = 'D68692'
TEAL         = '155E6B'
TEAL_LT      = 'DFEEF1'
TEAL_HI      = '7BB5C2'
PINE         = '1D6F63'
OLIVE        = '3C6843'
OCHRE        = 'B06218'
PLUM         = '6A3F75'
ROSE         = '9E4454'
NAVY         = '384D70'
PEWTER       = '6A6157'

# Semantic color remap table (Tailwind v12 -> Warm Minimal v13)
ACCENT_MAP = {
    # Red -> Deep Burgundy
    'DC2626': BURGUNDY,
    'FEE2E2': BURGUNDY_LT,
    'FCA5A5': BURGUNDY_HI,
    'FEF2F2': 'F9ECEE',
    'F87171': 'C95663',
    # Blue -> Deep Petrol Teal
    '2563EB': TEAL,
    'DBEAFE': TEAL_LT,
    '93C5FD': TEAL_HI,
    '60A5FA': '5FA3B3',
    # Teal -> Deep Pine Teal
    '0891B2': PINE,
    'CFFAFE': 'DFEFEA',
    '67E8F9': '78C0B4',
    # Green -> Warm Olive Sage
    '059669': OLIVE,
    'D1FAE5': 'E4EFE6',
    '6EE7B7': '8FB796',
    # Amber -> Burnished Ochre
    'D97706': OCHRE,
    'FEF3C7': 'F8ECDC',
    'FCD34D': 'DFA972',
    'FDE68A': 'F0D290',
    # Purple -> Muted Aubergine
    '7C3AED': PLUM,
    'EDE9FE': 'EFE6F2',
    'C4B5FD': 'B490BE',
    # Pink -> Terracotta Rose
    'DB2777': ROSE,
    'FCE7F3': 'F6E6E9',
    'F9A8D4': 'D6919D',
    # Indigo -> Slate Navy
    '4F46E5': NAVY,
    'E0E7FF': 'E4E9F1',
    'A5B4FC': '8C9EC0',
    # Slate -> Warm Pewter
    '64748B': PEWTER,
    'E2E8F0': 'EAE3D8',
    'CBD5E1': 'D4C9BA',
    # Dark waveform/memory accents
    '1E3A8A': '134A54',
    '111827': '171412',
    '0B1220': '1B1715',
    '3F3F46': '463E37',
    '262B36': DARK_PANEL,
    # Muted grays -> Warm stone grays
    '94A3B8': '9E9488',
    '9CA3AF': INK_FAINT,
    '8B95A7': 'A1978C',
    '6B7280': INK_MUTED,
    '4B5563': '4E473F',
    '475569': '4A433C',
    '374151': '3A342E',
    # Code syntax & bright waveform highlights
    'C084FC': 'DFA3BE',
    'C678DD': 'DFA3BE',
    '7DD3FC': '84C7D2',
    '61AFEF': '84C7D2',
    'FBBF24': 'E9B954',
    '22D3EE': '7DD4D8',
}

P14 = 'http://schemas.microsoft.com/office/powerpoint/2010/main'
NS_A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
NS_P = 'http://schemas.openxmlformats.org/presentationml/2006/main'


def rgb(h):
    return RGBColor.from_string(h)


def set_alpha(spPr, alpha_pct):
    clr = spPr.find('.//' + qn('a:solidFill'))
    if clr is None:
        return
    sc = clr.find(qn('a:srgbClr'))
    if sc is None:
        return
    for old in sc.findall(qn('a:alpha')):
        sc.remove(old)
    a = etree.SubElement(sc, qn('a:alpha'))
    a.set('val', str(int(alpha_pct * 1000)))


def box(sl, x, y, w, h, text='', *, fill=None, line=None, lw=0.75, size=12, bold=False,
        color=INK_MAIN, font=KR, align='l', anchor='m', shape=MSO_SHAPE.RECTANGLE,
        alpha=None, margin=0.04, dash=None, radius=None, name=None, ea_font=None):
    sp = sl.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sp.adjustments[0] = radius
    if fill:
        sp.fill.solid()
        sp.fill.fore_color.rgb = rgb(fill)
        if alpha is not None:
            set_alpha(sp._element.spPr, alpha)
    else:
        sp.fill.background()
    if line:
        sp.line.color.rgb = rgb(line)
        sp.line.width = Pt(lw)
        if dash:
            ln = sp._element.spPr.find(qn('a:ln'))
            d = etree.SubElement(ln, qn('a:prstDash'))
            d.set('val', dash)
    else:
        sp.line.fill.background()
    sp.shadow.inherit = False

    tf = sp.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    for side in ('left', 'right', 'top', 'bottom'):
        setattr(tf, 'margin_' + side, Inches(margin))
    tf.vertical_anchor = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE, 'b': MSO_ANCHOR.BOTTOM}[anchor]

    if text != '':
        runs_lines = text if isinstance(text, list) else [text]
        for i, ln_ in enumerate(runs_lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[align]
            segs = ln_ if isinstance(ln_, list) else [(ln_, {})]
            for seg, o in segs:
                r = p.add_run()
                r.text = seg
                f = r.font
                f.size = Pt(o.get('size', size))
                f.bold = o.get('bold', bold)
                f.italic = o.get('italic', False)
                f.color.rgb = rgb(o.get('color', color))
                fn = o.get('font', font)
                f.name = fn
                rPr = r._r.get_or_add_rPr()
                if 'spc' in o:
                    rPr.set('spc', str(o['spc']))
                ea = rPr.find(qn('a:ea'))
                if ea is None:
                    ea = etree.SubElement(rPr, qn('a:ea'))
                ea.set('typeface', o.get('ea', ea_font or (KR if fn in (MONO, SERIF) else fn)))
    if name:
        sp.name = name
    return sp


def arrow(sl, x1, y1, x2, y2, color, w=1.25, head=True):
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(w)
    ln = c.line._get_or_add_ln()
    if head:
        t = etree.SubElement(ln, qn('a:tailEnd'))
        t.set('type', 'triangle')
        t.set('w', 'sm')
        t.set('len', 'sm')
    return c


def set_slide_bg(sl, hex_color):
    cSld = sl._element.cSld
    old = cSld.find(qn('p:bg'))
    if old is not None:
        cSld.remove(old)
    bg = etree.Element(qn('p:bg'))
    bgPr = etree.SubElement(bg, qn('p:bgPr'))
    sf = etree.SubElement(bgPr, qn('a:solidFill'))
    sc = etree.SubElement(sf, qn('a:srgbClr'))
    sc.set('val', hex_color)
    etree.SubElement(bgPr, qn('a:effectLst'))
    cSld.insert(0, bg)


def insert_before(spTree, new_sp, ref_sp):
    """Move new_sp XML element immediately before ref_sp inside spTree."""
    el = new_sp._element
    ref = ref_sp._element
    spTree.remove(el)
    idx = list(spTree).index(ref)
    spTree.insert(idx, el)


def update_theme(prs):
    """Update presentation theme1.xml color scheme to Warm Minimal Seminar."""
    theme_map = {
        'dk1': INK_MAIN,
        'lt1': BG_IVORY,
        'dk2': '2C2623',
        'lt2': SURFACE_TINT,
        'accent1': BURGUNDY,
        'accent2': TEAL,
        'accent3': OCHRE,
        'accent4': OLIVE,
        'accent5': PLUM,
        'accent6': PEWTER,
        'hlink': TEAL,
        'folHlink': PLUM,
    }
    for rel in prs.slide_master.part.rels.values():
        if 'theme' in rel.reltype:
            tpart = rel.target_part
            root = etree.fromstring(tpart.blob)
            cs = root.find('.//' + qn('a:clrScheme'))
            if cs is not None:
                cs.set('name', 'Warm Minimal Seminar')
                for tag, val in theme_map.items():
                    node = cs.find(qn('a:' + tag))
                    if node is not None:
                        for child in list(node):
                            node.remove(child)
                        sc = etree.SubElement(node, qn('a:srgbClr'))
                        sc.set('val', val)
                tpart._blob = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)


def remap_slide_colors(sl):
    """Context-aware Warm Minimal color remapping for an existing v12 slide."""
    for sh in sl.shapes:
        nm = sh.name
        is_mask = 'mask' in nm.lower()

        # Special case: waveform scroll masks MUST match slide ivory background
        if is_mask and sh.fill.type == 1:
            sh.fill.fore_color.rgb = rgb(BG_IVORY)
            continue

        # Track whether this shape is a dark code/asm panel (fill == 262B36)
        was_dark_panel = False
        spPr = sh._element.find(qn('p:spPr'))
        if spPr is not None:
            sf = spPr.find(qn('a:solidFill'))
            if sf is not None:
                sc = sf.find(qn('a:srgbClr'))
                if sc is not None and sc.get('val', '').upper() == '262B36':
                    was_dark_panel = True

        # Iterate all srgbClr inside this shape (covers shapes, connectors, tables, text runs)
        for sc in sh._element.iter(qn('a:srgbClr')):
            val = sc.get('val', '').upper()
            parent = sc.getparent()
            gp = parent.getparent() if parent is not None else None
            gp_tag = gp.tag if gp is not None else ''
            has_alpha = sc.find(qn('a:alpha')) is not None

            is_text = gp_tag.endswith('rPr')
            is_line = gp_tag.endswith('ln') or gp_tag.endswith(('lnL', 'lnR', 'lnT', 'lnB'))
            is_fill = gp_tag.endswith('spPr') or gp_tag.endswith('tcPr')

            # Preserve black ABI overlay fill on Verdi waveforms
            if val == '000000':
                continue

            if val == 'FFFFFF':
                if is_text:
                    sc.set('val', SURFACE_CARD)
                elif is_line:
                    sc.set('val', SURFACE_CARD)
                elif is_fill:
                    if has_alpha:
                        # Translucent white code highlight band on dark panel -> keep clean warm white
                        sc.set('val', 'FFF9F0')
                    else:
                        sc.set('val', SURFACE_CARD)
                continue

            if val in ('E5E7EB', 'F3F4F6', 'F9FAFB'):
                if is_text:
                    sc.set('val', 'F2ECE4')
                elif is_fill or is_line:
                    if val == 'E5E7EB':
                        sc.set('val', 'E2D9CC')
                    elif val == 'F9FAFB':
                        sc.set('val', 'F4EEE4')
                    else:
                        sc.set('val', 'EFE8DD')
                continue

            if val == 'F8FAFC':
                sc.set('val', 'F6F0E6')
                continue

            if val == 'F1F5F9':
                sc.set('val', SURFACE_LIN)
                continue

            if val == '1F2937':
                if is_text:
                    sc.set('val', INK_MAIN)
                else:
                    # Table headers, active minimap, dark box headers
                    sc.set('val', '2C2623')
                continue

            if val in ACCENT_MAP:
                sc.set('val', ACCENT_MAP[val])

        # Add a refined dark warm border around dark code/asm panels for architectural framing
        if was_dark_panel and spPr is not None:
            ln = spPr.find(qn('a:ln'))
            no_line = (ln is None) or (ln.find(qn('a:noFill')) is not None)
            if no_line:
                sh.line.color.rgb = rgb(DARK_BORDER)
                sh.line.width = Pt(0.85)


def add_editorial_chrome(sl, slide_num, section_name, is_agenda=False, is_report=False):
    """Add Warm Minimal editorial header chrome, conclusion strip, datapath plates, and slide number."""
    spTree = sl.shapes._spTree

    # 1. Inspect existing header shapes (title, conclusion, right section chip)
    title_sh = None
    concl_sh = None
    chip_sh = None
    datapath_pics = []

    for sh in list(sl.shapes):
        if sh.name.startswith('!!'):
            continue
        if sh.shape_type == 13 and 'datapath' in sh.name.lower():
            datapath_pics.append(sh)
        if not sh.has_text_frame:
            continue
        t = sh.text_frame.text.strip()
        if not t:
            continue
        top = sh.top.inches
        left = sh.left.inches
        if abs(top - 0.22) < 0.06 and abs(left - 0.40) < 0.06:
            title_sh = sh
        elif abs(top - 0.74) < 0.06 and abs(left - 0.40) < 0.06 and t.startswith('결론'):
            concl_sh = sh
        elif abs(top - 0.30) < 0.06 and left >= 8.5:
            chip_sh = sh

    # 2. Frame datapath images in clean warm-bordered figure plates (only once per slide)
    if datapath_pics:
        dp = datapath_pics[0]
        pad = 0.05
        plate = box(sl,
                    dp.left.inches - pad, dp.top.inches - pad,
                    dp.width.inches + 2 * pad, dp.height.inches + 2 * pad,
                    '', fill='FFFFFF', line=BORDER_WARM, lw=1.0,
                    shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.015,
                    name='_dp_plate')
        insert_before(spTree, plate, dp)

    # 3. Tune title font size on very long titles so it never crowds top-right metadata
    if title_sh is not None:
        tlen = len(title_sh.text_frame.text.strip())
        if tlen > 52:
            for p in title_sh.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(21.5)
        elif tlen > 42:
            for p in title_sh.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(22.5)

    # 4. Editorial Conclusion Callout Strip (placed directly behind conclusion text, above !!*mask)
    if concl_sh is not None:
        concl_sh.text_frame.margin_left = Inches(0.15)
        concl_sh.text_frame.margin_right = Inches(0.10)
        concl_sh.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        concl_sh.top = Inches(0.72)
        concl_sh.height = Inches(0.38)
        for p in concl_sh.text_frame.paragraphs:
            for r in p.runs:
                r.font.size = Pt(14)

        strip_bg = box(sl, 0.40, 0.72, 12.53, 0.38, '',
                       fill=SURFACE_TINT, line=BORDER_SOFT, lw=0.6,
                       name='!!_concl_bg')
        strip_bar = box(sl, 0.40, 0.72, 0.055, 0.38, '',
                        fill=BURGUNDY, name='!!_concl_bar')
        insert_before(spTree, strip_bg, concl_sh)
        insert_before(spTree, strip_bar, concl_sh)

    # 5. Top Dual-Accent Editorial Rule (y=0.00..0.055) — !! prefixed for rock-steady Morph
    box(sl, 0.00, 0.00, 2.85, 0.055, '', fill=BURGUNDY, name='!!_hdr_bar_l')
    box(sl, 2.85, 0.00, 9.28, 0.055, '', fill=BORDER_WARM, name='!!_hdr_bar_m')
    box(sl, 12.13, 0.00, 1.203, 0.055, '', fill=TEAL, name='!!_hdr_bar_r')

    # 6. Title Left Vertical Accent Tick
    box(sl, 0.25, 0.25, 0.055, 0.39, '', fill=BURGUNDY, name='!!_hdr_tick')

    # 7. Hairline Divider below header (y=1.145)
    box(sl, 0.40, 1.145, 12.53, 0.014, '', fill=BORDER_WARM, name='!!_hdr_div')

    # 8. Top-Right Section Label + Hairline Separator + Minimalist Slide Number
    if chip_sh is not None:
        chip_sh.left = Inches(8.35)
        chip_sh.top = Inches(0.28)
        chip_sh.width = Inches(3.98)
        chip_sh.height = Inches(0.28)
        for p in chip_sh.text_frame.paragraphs:
            p.alignment = PP_ALIGN.RIGHT
            for r in p.runs:
                r.font.size = Pt(10.5)
                r.font.color.rgb = rgb(BURGUNDY if is_report else TEAL)
    else:
        lbl = 'CONTENTS' if is_agenda else section_name
        if lbl:
            box(sl, 8.35, 0.28, 3.98, 0.28,
                [[(lbl, dict(size=10.5, bold=True, color=TEAL,
                             font=MONO if is_agenda else KR))]],
                align='r', margin=0, name='!!_sec_lbl')

    # Separator + Page Number
    box(sl, 12.43, 0.31, 0.014, 0.22, '', fill='C9BEB0', name='!!_sec_sep')
    pg_txt = 'NOTE' if is_report else f'{slide_num:02d}'
    box(sl, 12.48, 0.26, 0.47, 0.31,
        [[(pg_txt, dict(size=9.5 if is_report else 11.5, bold=True,
                        color=BURGUNDY if is_report else INK_MUTED,
                        font=MONO if is_report else SERIF))]],
        align='r', margin=0, name='!!_pg_num')


def enhance_agenda_slide(sl):
    """Upgrade Slide 2 (발표 목차) cards into Warm Minimal editorial layout while keeping all hyperlinks."""
    spTree = sl.shapes._spTree
    # Subtitle beneath 발표 목차
    box(sl, 0.40, 0.72, 12.53, 0.36,
        [[('CONTENTS  ·  ', dict(size=12, bold=True, color=TEAL, font=MONO)),
          ('각 섹션 카드 또는 세부 칩을 클릭하면 해당 슬라이드로 바로 이동합니다', dict(size=13, color=INK_MUTED))]],
        margin=0, name='_agenda_sub')

    card_accents = {
        'Rounded Rectangle 2':  (PINE, '01'),
        'Rounded Rectangle 6':  (PLUM, '02'),
        'Rounded Rectangle 10': (TEAL, '03'),
        'Rounded Rectangle 23': (BURGUNDY, '04'),
    }
    oval_nums = {'Oval 3': '01', 'Oval 7': '02', 'Oval 11': '03', 'Oval 24': '04'}

    for sh in list(sl.shapes):
        nm = sh.name
        if nm in card_accents:
            accent, _ = card_accents[nm]
            sh.fill.solid()
            sh.fill.fore_color.rgb = rgb(SURFACE_CARD)
            sh.line.color.rgb = rgb(BORDER_WARM)
            sh.line.width = Pt(1.0)
            # Insert sleek vertical left accent stripe right after the card (on top of card, non-blocking)
            stripe = box(sl, sh.left.inches + 0.01, sh.top.inches + 0.14,
                         0.075, sh.height.inches - 0.28, '',
                         fill=accent, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.4,
                         name=f'_ag_stripe_{nm}')
            # Place stripe right after card so text/chips stay on top
            el = stripe._element
            spTree.remove(el)
            idx = list(spTree).index(sh._element)
            spTree.insert(idx + 1, el)
        elif nm in oval_nums:
            # Refined serif numeral inside section badge
            tf = sh.text_frame
            tf.paragraphs[0].runs[0].text = oval_nums[nm]
            tf.paragraphs[0].runs[0].font.name = SERIF
            tf.paragraphs[0].runs[0].font.size = Pt(19)
        elif nm.startswith('Rounded Rectangle ') and sh.has_text_frame and sh.text_frame.text.strip():
            # Sub-topic chips: add subtle crisp border matching chip accent
            sh.line.color.rgb = rgb(BORDER_WARM)
            sh.line.width = Pt(0.75)


def build_cover_slide(prs, blank_layout):
    """Create a bespoke Warm Minimal Academic / Hardware Architecture Seminar Cover Slide."""
    sl = prs.slides.add_slide(blank_layout)
    set_slide_bg(sl, BG_IVORY)

    # 1. Left Architectural Spine (Burgundy + Thin Petrol Teal Hairline)
    box(sl, 0.00, 0.00, 0.38, 7.50, '', fill=BURGUNDY, name='cover_spine')
    box(sl, 0.44, 0.00, 0.032, 7.50, '', fill=TEAL, name='cover_spine_line')

    # Subtle top warm hairline spanning right of spine
    box(sl, 0.472, 0.00, 12.861, 0.05, '', fill=BORDER_WARM, name='cover_top_rule')

    # 2. Top Editorial Kicker
    box(sl, 0.98, 0.78, 7.10, 0.32,
        [[('HARDWARE ARCHITECTURE SEMINAR   ·   SYSTEMVERILOG RTL',
           dict(size=10.5, bold=True, color=TEAL, font=MONO, spc=80))]],
        margin=0, name='cover_kicker')
    box(sl, 0.98, 1.18, 1.35, 0.045, '', fill=BURGUNDY, name='cover_kicker_bar')

    # 3. Hero Title Block (Asymmetric Editorial Typography)
    box(sl, 0.95, 1.48, 7.15, 0.92,
        [[('RV32I  ', dict(size=48, bold=True, color=BURGUNDY, font=SERIF)),
          ('Single-Cycle', dict(size=42, bold=True, color=INK_MAIN, font=SERIF))]],
        margin=0, anchor='b', name='cover_title_en')
    box(sl, 0.98, 2.38, 7.15, 0.85,
        [[('CPU 설계 및 검증', dict(size=40, bold=True, color=INK_MAIN, font=KR))]],
        margin=0, anchor='t', name='cover_title_kr')

    # 4. Subtitle / Technical Abstract
    box(sl, 0.98, 3.36, 6.95, 0.78,
        [[('37개 기본 명령어 데이터패스 구현 및 제어 신호 근거', dict(size=15, bold=True, color='4E473F'))],
         [('경계값 시뮬레이션 · C 프로그램(func.c) 전 구간 파형 검증', dict(size=14, color=INK_MUTED))]],
        margin=0, anchor='t', name='cover_subtitle')

    # 5. Architectural Spec Metric Strip (4 Warm Parchment Cards)
    metrics = [
        (BURGUNDY, '32-bit',  'RV32I Base ISA'),
        (TEAL,     '37 / 40', '구현 명령어'),
        (OCHRE,    'CPI = 1', 'Single-Cycle'),
        (OLIVE,    'Verdi',   '경계값 · 전체 파형'),
    ]
    mx = 0.98
    mw = 1.62
    mgap = 0.14
    my = 4.46
    for accent, big, sub in metrics:
        box(sl, mx, my, mw, 0.98, '', fill=SURFACE_CARD, line=BORDER_WARM, lw=0.85,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
        box(sl, mx, my, mw, 0.055, '', fill=accent)
        box(sl, mx + 0.10, my + 0.14, mw - 0.20, 0.44,
            [[(big, dict(size=17, bold=True, color=accent, font=SERIF if big != 'Verdi' else MONO))]],
            align='l', margin=0)
        box(sl, mx + 0.10, my + 0.58, mw - 0.20, 0.30,
            [[(sub, dict(size=10.5, color=INK_MUTED))]],
            align='l', margin=0)
        mx += mw + mgap

    # 6. Bottom Editable Metadata Bar (Presenter / Affiliation / Date)
    box(sl, 0.98, 5.96, 6.90, 0.015, '', fill=BORDER_WARM, name='cover_meta_rule')
    meta_cols = [
        (0.98, 2.30, 'PRESENTER',   '발표자 이름'),
        (3.40, 2.50, 'AFFILIATION', '소속 / 팀명'),
        (6.02, 1.86, 'DATE',        '2026. 12.'),
    ]
    for cx, cw, label, val in meta_cols:
        box(sl, cx, 6.12, cw, 0.24,
            [[(label, dict(size=8.5, bold=True, color=INK_FAINT, font=MONO, spc=100))]],
            margin=0)
        box(sl, cx, 6.38, cw, 0.38,
            [[(val, dict(size=14, bold=True, color=INK_MAIN))]],
            margin=0)

    # 7. Right Side: Warm Espresso Architectural Blueprint Card (Native Vector ISA + Datapath)
    px, py, pw, ph = 8.38, 0.62, 4.42, 6.26
    box(sl, px, py, pw, ph, '', fill=DARK_PANEL, line=DARK_BORDER, lw=1.0,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03, name='cover_arch_card')

    # Card inner top accent bar
    box(sl, px + 0.28, py + 0.26, 0.55, 0.04, '', fill=BURGUNDY_HI)
    box(sl, px + 0.28, py + 0.36, pw - 0.56, 0.28,
        [[('RV32I ARCHITECTURE BLUEPRINT', dict(size=9.5, bold=True, color='A1978C', font=MONO, spc=80))]],
        margin=0)

    # Section A: 32-bit Instruction Format Encoding Matrix (6 Types)
    box(sl, px + 0.28, py + 0.78, pw - 0.56, 0.24,
        [[('INSTRUCTION FORMATS  (32-BIT)', dict(size=8.5, bold=True, color=TEAL_HI, font=MONO))]],
        margin=0)

    # Bit-index ruler
    ruler_x = px + 0.66
    ruler_w = pw - 0.94
    box(sl, ruler_x, py + 1.03, ruler_w, 0.18,
        [[('31                     20       15   12    7        0',
           dict(size=7.5, color='8D8377', font=MONO))]],
        margin=0)

    fmt_specs = [
        ('R', BURGUNDY, [('funct7', 7, '9B2838'), ('rs2', 5, '7B2230'), ('rs1', 5, '7B2230'), ('f3', 3, '5D242C'), ('rd', 5, '9B2838'), ('op', 7, '3E3732')]),
        ('I', TEAL,     [('imm[11:0]', 12, '186C7A'), ('rs1', 5, '145460'), ('f3', 3, '1C454D'), ('rd', 5, '186C7A'), ('op', 7, '3E3732')]),
        ('S', OCHRE,    [('imm[11:5]', 7, 'B06218'), ('rs2', 5, '8A4D14'), ('rs1', 5, '8A4D14'), ('f3', 3, '6A3C12'), ('imm', 5, 'B06218'), ('op', 7, '3E3732')]),
        ('B', ROSE,     [('imm', 7, '9E4454'), ('rs2', 5, '7E3542'), ('rs1', 5, '7E3542'), ('f3', 3, '612933'), ('imm', 5, '9E4454'), ('op', 7, '3E3732')]),
        ('U', PLUM,     [('imm[31:12]', 20, '6A3F75'), ('rd', 5, '54315D'), ('op', 7, '3E3732')]),
        ('J', OLIVE,    [('imm[20|10:1|11|19:12]', 20, '3C6843'), ('rd', 5, '2E5134'), ('op', 7, '3E3732')]),
    ]
    fy = py + 1.24
    fh = 0.34
    fgap = 0.08
    for tag, badge_col, fields in fmt_specs:
        # Format letter tag
        box(sl, px + 0.28, fy, 0.32, fh,
            [[(tag, dict(size=10, bold=True, color=SURFACE_CARD, font=MONO))]],
            fill=badge_col, align='c', margin=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
        fx = ruler_x
        for flab, bits, fcol in fields:
            fw = ruler_w * (bits / 32.0)
            box(sl, fx, fy, fw - 0.015, fh,
                [[(flab, dict(size=7.2 if len(flab) > 7 else 7.8, bold=(flab != 'op'),
                              color='F2ECE4' if flab != 'op' else 'B8AEA2', font=MONO))]],
                fill=fcol, line=DARK_PANEL, lw=0.6, align='c', margin=0)
            fx += fw
        fy += fh + fgap

    # Divider inside card
    box(sl, px + 0.28, py + 3.84, pw - 0.56, 0.012, '', fill='3E3732')

    # Section B: Single-Cycle Datapath Flow
    box(sl, px + 0.28, py + 4.00, pw - 0.56, 0.24,
        [[('SINGLE-CYCLE EXECUTION FLOW', dict(size=8.5, bold=True, color='E9B954', font=MONO))]],
        margin=0)

    stages = [
        ('IF',  'PC · ROM',   TEAL),
        ('ID',  'RegFile',    PLUM),
        ('EX',  'ALU · Imm',  BURGUNDY),
        ('MEM', 'Data RAM',   OCHRE),
        ('WB',  'MUX → rd',   OLIVE),
    ]
    sx = px + 0.28
    sw = 0.66
    sgap = 0.14
    sy = py + 4.34
    sh = 0.78
    for idx_s, (st, sub, scol) in enumerate(stages):
        box(sl, sx, sy, sw, sh, '', fill='2C2724', line=scol, lw=1.1,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
        box(sl, sx, sy, sw, 0.26,
            [[(st, dict(size=9.5, bold=True, color=SURFACE_CARD, font=MONO))]],
            fill=scol, align='c', margin=0)
        box(sl, sx + 0.02, sy + 0.30, sw - 0.04, 0.44,
            [[(sub, dict(size=7.5, color='DDD4C6', font=MONO))]],
            align='c', margin=0)
        if idx_s < len(stages) - 1:
            arrow(sl, sx + sw + 0.02, sy + sh / 2, sx + sw + sgap - 0.02, sy + sh / 2, 'A1978C', w=1.0)
        sx += sw + sgap

    # Feedback line (PC + 4 / Branch / Jump loop)
    box(sl, px + 0.28, py + 5.24, pw - 0.56, 0.26,
        [[('↺  PC Update : PC + 4  |  PC + imm  |  (rs1 + imm) & ~1',
           dict(size=8.0, color='A1978C', font=MONO))]],
        fill='1B1816', line='38312D', lw=0.6, align='c', margin=0,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)

    # Bottom hardware spec strip inside card
    box(sl, px + 0.28, py + 5.66, pw - 0.56, 0.012, '', fill='3E3732')
    box(sl, px + 0.28, py + 5.76, pw - 0.56, 0.30,
        [[('ROM 804 B (201w)   ·   RAM 256 B   ·   32 × 32-bit Reg',
           dict(size=8.2, color='B8AEA2', font=MONO))]],
        align='c', margin=0)

    return sl


def get_slide_section_map(prs):
    """Map slide XML id -> section name from p14:sectionLst."""
    smap = {}
    for sec in prs.part._element.iter(f'{{{P14}}}section'):
        sname = sec.get('name', '')
        for sid in sec.iter(f'{{{P14}}}sldId'):
            smap[sid.get('id')] = sname
    return smap


def main():
    prs = Presentation(SRC)
    blank = [l for l in prs.slide_layouts if l.name == '빈 화면'][0]

    # 1. Update presentation theme colors
    update_theme(prs)

    # 2. Gather existing slides & section mapping before replacing Slide 1
    sldIdLst = prs.slides._sldIdLst
    old_sids = list(sldIdLst)
    old_first = old_sids[0]
    sec_map = get_slide_section_map(prs)

    # Clean display labels per section
    sec_display = {
        '목차': '목차',
        '1 스펙': '1 · RV32I CPU 스펙',
        '2 메모리 할당': '2 · 메모리 할당',
        '3 타입별 동작': '3 · 명령어 타입별 동작',
        '4 func.c 전체 동작': '4 · func.c 전체 동작',
        '작업용 리포트': '작업용 · 발표 전 삭제',
    }

    # 3. Restyle all content slides (Slides 2..58 -> indices 1..57)
    total = len(old_sids)
    for idx in range(1, total):
        sl = prs.slides[idx]
        sid_str = old_sids[idx].get('id')
        raw_sec = sec_map.get(sid_str, '')
        disp_sec = sec_display.get(raw_sec, raw_sec)
        is_agenda = (idx == 1)
        is_report = (raw_sec == '작업용 리포트')

        set_slide_bg(sl, BG_IVORY)
        remap_slide_colors(sl)
        if is_agenda:
            enhance_agenda_slide(sl)
        add_editorial_chrome(sl, idx + 1, disp_sec, is_agenda=is_agenda, is_report=is_report)

    # 4. Build new Cover Slide and swap it into Slide 1 position (deleting old plan slide)
    build_cover_slide(prs, blank)
    new_cover_sid = list(sldIdLst)[-1]
    old_first_id = old_first.get('id')
    new_cover_id = new_cover_sid.get('id')

    # Update p14:sectionLst: rename '작업 메모' -> '표지' and update slide id
    for sec in prs.part._element.iter(f'{{{P14}}}section'):
        for sid_el in sec.iter(f'{{{P14}}}sldId'):
            if sid_el.get('id') == old_first_id:
                sec.set('name', '표지')
                sid_el.set('id', new_cover_id)

    # Replace old Slide 1 in sldIdLst and drop its relationship
    sldIdLst.remove(new_cover_sid)
    sldIdLst.replace(old_first, new_cover_sid)
    prs.part.drop_rel(old_first.get(qn('r:id')))

    prs.save(OUT)
    print(f'Saved {OUT} ({len(sldIdLst)} slides)')


if __name__ == '__main__':
    main()
