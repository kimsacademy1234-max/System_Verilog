# Shared primitives & authentic RV32I CPU data for the 5 Design Candidates
import os
import re
from lxml import etree
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET_DATAPATH = os.path.join(HERE, 'cand_assets', 'R_datapath.png')
ASSET_WAVE_R   = os.path.join(HERE, 'wave4', 'R.png')
SOURCE_DIR     = os.path.abspath(os.path.join(HERE, '..', 'source'))

KR    = '맑은 고딕'
MONO  = 'Consolas'
SERIF = 'Georgia'
SANS  = 'Segoe UI'

# ---------------- Real RV32I CPU Content ----------------
AGENDA_ITEMS = [
    ('01', 'RV32I CPU 스펙', '구조 · 레지스터 · 메모리 크기 · 지원 명령 37개', []),
    ('02', '메모리 할당', '변수가 저장되는 영역과 함수별 stack frame', []),
    ('03', '명령어 타입별 동작', 'Data path · 제어 신호 근거 → 경계값 simulation',
     ['R', 'I', 'IL', 'S', 'B', 'JAL', 'JALR', 'LUI', 'AUIPC']),
    ('04', 'func.c 전체 동작', 'C code → asm → Register · Stack → 파형',
     ['main 진입', 'bubble_sort', '안쪽 루프', 'swap', '바깥 루프']),
]

SPEC_ROWS = [
    ('ISA',             'RV32I (37 / 40개 구현)'),
    ('구조',            'Single-cycle (모든 명령 1 cycle, CPI = 1)'),
    ('데이터 폭',       '32-bit, little-endian'),
    ('Register file',   '32-bit × 32개, 읽기 2 · 쓰기 1 port, x0 = 0 고정'),
    ('PC',              'reset 시 0x0 (비동기), PC + 4 또는 점프 주소'),
    ('Instruction mem', 'ROM 201 word (804 byte), word 단위 읽기'),
    ('Data memory',     'RAM 256 byte, 1 · 2 · 4 byte 접근'),
    ('메모리 타이밍',   '읽기 = 조합 회로,  쓰기 = clk 상승 에지'),
    ('미구현',          'misalign 검사, CSR, interrupt'),
]

ISA_GROUPS = [
    ('R',    10, ['ADD', 'SUB', 'SLL', 'SLT', 'SLTU', 'XOR', 'SRL', 'SRA', 'OR', 'AND']),
    ('I',     9, ['ADDI', 'SLTI', 'SLTIU', 'XORI', 'ORI', 'ANDI', 'SLLI', 'SRLI', 'SRAI']),
    ('IL',    5, ['LB', 'LH', 'LW', 'LBU', 'LHU']),
    ('S',     3, ['SB', 'SH', 'SW']),
    ('B',     6, ['BEQ', 'BNE', 'BLT', 'BGE', 'BLTU', 'BGEU']),
    ('J·JL',  2, ['JAL', 'JALR']),
    ('U',     2, ['LUI', 'AUIPC']),
]

R_BITFIELDS = [
    ('funct7', '31:25', 7),
    ('rs2',    '24:20', 5),
    ('rs1',    '19:15', 5),
    ('f3',     '14:12', 3),
    ('rd',     '11:7',  5),
    ('opcode', '6:0',   7),
]

R_OPS_PAIRS = [
    ('ADD',  '0 / 000', 'rs1 + rs2',       'SUB',  '1 / 000', 'rs1 - rs2'),
    ('SLL',  '0 / 001', 'rs1 << rs2[4:0]', 'SRL',  '0 / 101', 'rs1 >> rs2[4:0]'),
    ('SRA',  '1 / 101', 'rs1 >>> rs2[4:0]','XOR',  '0 / 100', 'rs1 ^ rs2'),
    ('OR',   '0 / 110', 'rs1 | rs2',       'AND',  '0 / 111', 'rs1 & rs2'),
    ('SLT',  '0 / 010', 'rs1 < rs2 (s)',   'SLTU', '0 / 011', 'rs1 < rs2 (u)'),
]

R_CTRL_SIGNALS = [
    ('write_en',    '1',          '연산 결과를 rd에 저장'),
    ('alu_src',     '0',          'ALU 입력 B = RD2 (rs2)'),
    ('alu_control', '{f7[5],f3}', 'f3가 같은 ADD/SUB를 f7[5]로 구분'),
    ('wb_src',      '0',          'WD = alu_result'),
    ('dwe',         '0',          '데이터 메모리에 쓰지 않음'),
    ('branch/jump', '0',          '다음 PC = PC + 4 (jal/jalr 미사용)'),
]

R_CODE = [
    'int max = 0x7FFFFFFF, one = 1;',
    'int min = 0x80000000, n = 31;',
    '',
    'r = max + one;',
    'r = min - one;',
    'r = min >> n;',
    'r = min < max;',
    'r = (unsigned)min < (unsigned)max;',
]

R_CASES = [
    ('1', (3, 3), '양수 최댓값 + 1', '1만 더해도 부호 bit 0 → 1',
     'add  a5, a3, a2', 'x15 = x13 + x12', 'a5 = 0x80000000', '음수 최솟값으로 넘어감'),
    ('2', (4, 4), '음수 최솟값 - 1', '1만 빼도 부호 bit 1 → 0',
     'sub  a5, a4, a2', 'x15 = x14 - x12', 'a5 = 0x7FFFFFFF', '양수 최댓값으로 넘어감'),
    ('3', (5, 5), 'shift 최댓값 31', 'shamt 5 bit 끝 = 0x1F',
     'sra  a5, a4, a1', 'x15 = x14 >>> x11', 'a5 = 0xFFFFFFFF', '부호 bit만 32개 남음'),
    ('4', (6, 7), '0x80000000 두 해석', 'signed 최솟값 vs unsigned 큰 값',
     'slt  a5, a4, a3', 'sltu a5, a4, a3', 'slt  → 0x1', 'sltu → 0x0'),
]

KW = {'int', 'unsigned', 'signed', 'void', 'return', 'for', 'if', 'while'}


# ---------------- PPTX Primitives ----------------
def new_prs(theme_name, theme_colors):
    prs = Presentation()
    prs.slide_width = Inches(13.333333)
    prs.slide_height = Inches(7.5)
    # Update theme XML
    for rel in prs.slide_master.part.rels.values():
        if 'theme' in rel.reltype:
            tpart = rel.target_part
            root = etree.fromstring(tpart.blob)
            cs = root.find('.//' + qn('a:clrScheme'))
            if cs is not None:
                cs.set('name', theme_name)
                for tag, val in theme_colors.items():
                    node = cs.find(qn('a:' + tag))
                    if node is not None:
                        for ch in list(node):
                            node.remove(ch)
                        sc = etree.SubElement(node, qn('a:srgbClr'))
                        sc.set('val', val)
                tpart._blob = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
    return prs


def add_blank(prs, bg_hex):
    blank = prs.slide_layouts[6]
    sl = prs.slides.add_slide(blank)
    set_bg(sl, bg_hex)
    return sl


def set_bg(sl, hex_color):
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


def rgb(h):
    return RGBColor.from_string(h)


def set_alpha(spPr, alpha_pct):
    sf = spPr.find('.//' + qn('a:solidFill'))
    if sf is None:
        return
    sc = sf.find(qn('a:srgbClr'))
    if sc is None:
        return
    for old in sc.findall(qn('a:alpha')):
        sc.remove(old)
    a = etree.SubElement(sc, qn('a:alpha'))
    a.set('val', str(int(alpha_pct * 1000)))


def box(sl, x, y, w, h, text='', *, fill=None, line=None, lw=0.75, size=12, bold=False,
        color='111111', font=KR, align='l', anchor='m', shape=MSO_SHAPE.RECTANGLE,
        alpha=None, margin=0.04, ml=None, mr=None, mt=None, mb=None, dash=None,
        radius=None, name=None, ea_font=None, spc=None, line_sp=None):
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
    tf.margin_left   = Inches(margin if ml is None else ml)
    tf.margin_right  = Inches(margin if mr is None else mr)
    tf.margin_top    = Inches(margin if mt is None else mt)
    tf.margin_bottom = Inches(margin if mb is None else mb)
    tf.vertical_anchor = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE, 'b': MSO_ANCHOR.BOTTOM}[anchor]

    if text != '':
        runs_lines = text if isinstance(text, list) else [text]
        for i, ln_ in enumerate(runs_lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[align]
            if line_sp is not None:
                p.line_spacing = line_sp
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
                s_val = o.get('spc', spc)
                if s_val is not None:
                    rPr.set('spc', str(s_val))
                ea = rPr.find(qn('a:ea'))
                if ea is None:
                    ea = etree.SubElement(rPr, qn('a:ea'))
                ea.set('typeface', o.get('ea', ea_font or (KR if fn in (MONO, SERIF, SANS) else fn)))
    if name:
        sp.name = name
    return sp


def line_conn(sl, x1, y1, x2, y2, color, w=1.0, head=False, dash=None):
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(w)
    ln = c.line._get_or_add_ln()
    if dash:
        d = etree.SubElement(ln, qn('a:prstDash'))
        d.set('val', dash)
    if head:
        t = etree.SubElement(ln, qn('a:tailEnd'))
        t.set('type', 'triangle')
        t.set('w', 'sm')
        t.set('len', 'sm')
    return c


def place_picture_fit(sl, img_path, x, y, max_w, max_h, img_w, img_h, align='c'):
    """Place image preserving exact aspect ratio inside (x, y, max_w, max_h)."""
    ratio = img_w / img_h
    if max_w / max_h > ratio:
        h = max_h
        w = h * ratio
    else:
        w = max_w
        h = w / ratio
    px = x + (max_w - w) / 2 if align == 'c' else x
    py = y + (max_h - h) / 2
    pic = sl.shapes.add_picture(img_path, Inches(px), Inches(py), width=Inches(w))
    return pic, px, py, w, h


def render_code_panel(sl, x, y, w, h, *, bg, border, kw_c, num_c, txt_c, badge_cols,
                      radius=0.03, border_lw=0.8, label_c='888888', title_tag='boundary_R.c',
                      badge_shape=MSO_SHAPE.OVAL, pt=11):
    """Render syntax-highlighted R-type boundary C code with crisp case badges."""
    box(sl, x, y, w, h, '', fill=bg, line=border, lw=border_lw,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE if radius > 0 else MSO_SHAPE.RECTANGLE,
        radius=radius if radius > 0 else None)
    # Subtle header tag inside code panel
    box(sl, x + w - 1.55, y + 0.04, 1.42, 0.18,
        [[(title_tag, dict(size=8.0, color=label_c, font=MONO))]], align='r', margin=0)

    lh = min(0.255, (h - 0.34) / len(R_CODE))
    y0 = y + 0.25 + (h - 0.32 - lh * len(R_CODE)) / 2
    cwid = 0.5498 * pt / 72

    # Highlight boxes for the 4 cases
    for idx, (num, (la, lb), *_rest) in enumerate(R_CASES):
        c_main, c_lite = badge_cols[idx]
        max_len = max(len(R_CODE[k]) for k in range(la, lb + 1))
        box(sl, x + 0.44, y0 + lh * la + 0.01, min(w - 0.54, cwid * max_len + 0.14),
            lh * (lb - la + 1) - 0.02, '', fill=c_main, alpha=16, line=c_lite, lw=1.25)
        box(sl, x + 0.12, y0 + lh * la + (lh * (lb - la + 1) - 0.23) / 2, 0.23, 0.23,
            num, fill=c_main, shape=badge_shape, size=9.5, bold=True, color='FFFFFF',
            align='c', margin=0)

    # Code lines
    for k, ln in enumerate(R_CODE):
        segs = []
        for tok in re.findall(r'\s+|[A-Za-z_]\w*|0x[0-9a-fA-F]+|\d+|.', ln):
            if tok in KW:
                c = kw_c
            elif re.fullmatch(r'0x[0-9a-fA-F]+|\d+', tok):
                c = num_c
            else:
                c = txt_c
            segs.append((tok.replace(' ', '\u00A0'), dict(size=pt, font=MONO, color=c)))
        tb = box(sl, x + 0.48, y0 + lh * k, w - 0.54, lh, [segs or [(' ', {})]], margin=0)
        tb.text_frame.word_wrap = False


def render_wave_with_badges(sl, x, y, max_w, max_h, badge_cols, *,
                            frame_fill=None, frame_line=None, frame_lw=0.8,
                            frame_radius=0.02, badge_shape=MSO_SHAPE.OVAL,
                            caption=None, caption_c='888888'):
    """Place actual Verdi waveform wave4/R.png with exact aspect ratio & case markers."""
    pad = 0.06 if frame_fill or frame_line else 0.0
    if frame_fill or frame_line:
        box(sl, x, y, max_w, max_h, '', fill=frame_fill, line=frame_line, lw=frame_lw,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE if frame_radius > 0 else MSO_SHAPE.RECTANGLE,
            radius=frame_radius if frame_radius > 0 else None)
    top_extra = 0.24 if caption else 0.0
    if caption:
        box(sl, x + 0.14, y + 0.04, max_w - 0.28, 0.20,
            [[(caption, dict(size=8.5, bold=True, color=caption_c, font=MONO))]], margin=0)

    pic, px, py, pw, ph = place_picture_fit(
        sl, ASSET_WAVE_R,
        x + pad, y + pad + top_extra,
        max_w - 2 * pad, max_h - 2 * pad - top_extra,
        1436, 360, align='c'
    )
    # Place clean case markers ①②③④ aligned to the 4 cycle columns of wave4/R.png
    # wave4/R.png: X0 ≈ 11.4% of W, 6 cycles spanning 11.4%..99.6% (each cycle ≈ 14.7% of W)
    # Cases: 1 -> cyc 0..1, 2 -> cyc 1..2, 3 -> cyc 2..3, 4 -> cyc 3..5
    x0_frac = 0.132
    cw_frac = 0.1435
    spans = [(0, 1), (1, 2), (2, 3), (3, 5)]
    for idx, (ca, cb) in enumerate(spans):
        c_main, c_lite = badge_cols[idx]
        xa = px + pw * (x0_frac + cw_frac * ca)
        xb = px + pw * (x0_frac + cw_frac * cb)
        box(sl, xa + 0.02, py + 0.10, (xb - xa) - 0.04, ph - 0.13, '',
            fill=c_main, alpha=11, line=c_lite, lw=1.35)
        box(sl, (xa + xb) / 2 - 0.12, py - 0.01, 0.24, 0.24, str(idx + 1),
            fill=c_main, shape=badge_shape, size=10, bold=True, color='FFFFFF',
            align='c', margin=0)
    return pic
