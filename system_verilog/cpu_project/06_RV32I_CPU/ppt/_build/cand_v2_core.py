# Canva / Behance-grade PPTX primitives (Soft Shadows, Gradients, Editorial Typography, Cropped Visuals)
import os
import re
from PIL import Image
from lxml import etree
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
V2_ASSETS = os.path.join(HERE, 'cand_v2_assets')
ASSET_DATAPATH = os.path.join(HERE, 'cand_assets', 'R_datapath.png')
ASSET_WAVE_R   = os.path.join(HERE, 'wave4', 'R.png')
SOURCE_DIR     = os.path.abspath(os.path.join(HERE, '..', 'source'))

ART_01 = os.path.join(V2_ASSETS, '01_apple_silicon.jpg')
ART_02 = os.path.join(V2_ASSETS, '02_aurora_glass.jpg')
ART_03 = os.path.join(V2_ASSETS, '03_industrial.jpg')
ART_04 = os.path.join(V2_ASSETS, '04_editorial.jpg')
ART_05 = os.path.join(V2_ASSETS, '05_cobalt.jpg')

KR    = '맑은 고딕'
MONO  = 'Consolas'
SERIF = 'Georgia'
SANS  = 'Segoe UI'

# ---------------- Clean Curated RV32I Content (Breathable & Scannable) ----------------
AGENDA = [
    ('01', 'RV32I CPU 스펙', '32-bit 아키텍처 · 37개 지원 명령어 · 메모리 사양', []),
    ('02', '메모리 할당 구조', '세그먼트 영역 매핑 · 함수별 48B Stack Frame', []),
    ('03', '명령어 타입별 동작', '9종 Data Path · 제어 신호 근거 · 경계값 검증',
     ['R', 'I', 'IL', 'S', 'B', 'JAL', 'JALR', 'LUI', 'AUIPC']),
    ('04', 'func.c 전체 파형 분석', 'C 코드 → 어셈블리 → 레지스터 · 스택 · Verdi 파형',
     ['main 진입', 'bubble_sort', '안쪽 루프', 'swap', '복귀 · 종료']),
]

SPEC_ITEMS = [
    ('ISA',           'RV32I Base  (37 / 40개 명령 구현)'),
    ('아키텍처',       'Single-Cycle  (모든 명령 1 cycle · CPI = 1)'),
    ('데이터 폭',      '32-bit Little-Endian'),
    ('Register File', '32-bit × 32개  (2 Read · 1 Write · x0 = 0 고정)'),
    ('Program Counter', '비동기 Reset 0x0  ·  PC+4 / Branch / Jump'),
    ('Instruction ROM', '201 word  (804 Byte · word 단위 읽기)'),
    ('Data RAM',      '256 Byte  (1 · 2 · 4 Byte 접근 지원)'),
    ('메모리 타이밍',   '읽기 조합 회로  ·  쓰기 clk 상승 에지'),
    ('미구현 범위',    'FENCE · ECALL · EBREAK · Misalign · CSR'),
]

ISA_GROUPS = [
    ('R',    10, 'ADD · SUB · SLL · SLT · SLTU · XOR · SRL · SRA · OR · AND'),
    ('I',     9, 'ADDI · SLTI · SLTIU · XORI · ORI · ANDI · SLLI · SRLI · SRAI'),
    ('IL',    5, 'LB · LH · LW · LBU · LHU'),
    ('S',     3, 'SB · SH · SW'),
    ('B',     6, 'BEQ · BNE · BLT · BGE · BLTU · BGEU'),
    ('J·JL',  2, 'JAL · JALR'),
    ('U',     2, 'LUI · AUIPC'),
]

R_FIELDS = [
    ('funct7', '31:25', 7, True),
    ('rs2',    '24:20', 5, False),
    ('rs1',    '19:15', 5, False),
    ('f3',     '14:12', 3, True),
    ('rd',     '11:7',  5, False),
    ('opcode', '6:0',   7, False),
]

R_CTRL = [
    ('write_en',    '1',          'ALU 연산 결과를 rd에 기록', True),
    ('alu_src',     '0',          'ALU 두 번째 입력 = RD2 (rs2)', False),
    ('alu_control', '{f7[5],f3}', 'f3가 같은 ADD/SUB · SRL/SRA를 f7[5]로 구분', True),
    ('wb_src',      '0',          'Write-Back 경로 = alu_result', False),
    ('dwe',         '0',          'Data RAM 쓰기 비활성화', False),
    ('branch/jump', '0',          '분기·점프 미사용 → 다음 PC = PC + 4', False),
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
    ('01', (3, 3), '양수 최댓값 + 1', '부호 bit 0 → 1 경계', 'add  a5, a3, a2', 'a5 = 0x80000000'),
    ('02', (4, 4), '음수 최솟값 - 1', '부호 bit 1 → 0 경계', 'sub  a5, a4, a2', 'a5 = 0x7FFFFFFF'),
    ('03', (5, 5), 'shift 최댓값 31', 'shamt 5 bit 끝 (0x1F)', 'sra  a5, a4, a1', 'a5 = 0xFFFFFFFF'),
    ('04', (6, 7), '0x80000000 해석', 'signed vs unsigned 비교', 'slt / sltu a5, a4, a3', 'slt 1  ·  sltu 0'),
]

KW = {'int', 'unsigned', 'signed', 'void', 'return', 'for', 'if', 'while'}


# ---------------- OpenXML Visual Craft Helpers ----------------
def rgb(h):
    return RGBColor.from_string(h)


def new_prs(theme_name, theme_colors):
    prs = Presentation()
    prs.slide_width = Inches(13.333333)
    prs.slide_height = Inches(7.5)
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
    sl = prs.slides.add_slide(prs.slide_layouts[6])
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


def set_grad_fill(sp, c1, c2, angle_deg=135):
    """Apply smooth 2-stop OpenXML linear gradient fill."""
    spPr = sp._element.spPr
    for tag in ('a:solidFill', 'a:noFill', 'a:gradFill'):
        old = spPr.find(qn(tag))
        if old is not None:
            spPr.remove(old)
    gf = etree.Element(qn('a:gradFill'))
    gsLst = etree.SubElement(gf, qn('a:gsLst'))
    for pos, col in ((0, c1), (100000, c2)):
        gs = etree.SubElement(gsLst, qn('a:gs'))
        gs.set('pos', str(pos))
        sf = etree.SubElement(gs, qn('a:srgbClr'))
        sf.set('val', col)
    lin = etree.SubElement(gf, qn('a:lin'))
    lin.set('ang', str(int(angle_deg * 60000)))
    lin.set('scaled', '1')
    # Insert right after prstGeom / xfrm
    geom = spPr.find(qn('a:prstGeom'))
    idx = list(spPr).index(geom) + 1 if geom is not None else len(spPr)
    spPr.insert(idx, gf)


def add_soft_shadow(sp, blur_pt=18, dist_pt=6, dir_deg=90, color='0F172A', alpha_pct=8):
    """Apply subtle, modern Canva/Apple diffuse drop shadow via OpenXML effectLst."""
    spPr = sp._element.spPr
    old = spPr.find(qn('a:effectLst'))
    if old is not None:
        spPr.remove(old)
    el = etree.SubElement(spPr, qn('a:effectLst'))
    sh = etree.SubElement(el, qn('a:outerShdw'))
    sh.set('blurRad', str(int(blur_pt * 12700)))
    sh.set('dist', str(int(dist_pt * 12700)))
    sh.set('dir', str(int(dir_deg * 60000)))
    sh.set('algn', 'ctr')
    sh.set('rotWithShape', '0')
    sc = etree.SubElement(sh, qn('a:srgbClr'))
    sc.set('val', color)
    al = etree.SubElement(sc, qn('a:alpha'))
    al.set('val', str(int(alpha_pct * 1000)))


def box(sl, x, y, w, h, text='', *, fill=None, line=None, lw=0.75, size=12, bold=False,
        italic=False, color='111111', font=KR, align='l', anchor='m', shape=MSO_SHAPE.RECTANGLE,
        alpha=None, margin=0.04, ml=None, mr=None, mt=None, mb=None, dash=None,
        radius=None, name=None, ea_font=None, spc=None, line_sp=None,
        grad=None, shadow=None):
    sp = sl.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sp.adjustments[0] = radius
    if grad is not None:
        set_grad_fill(sp, grad[0], grad[1], grad[2] if len(grad) > 2 else 135)
    elif fill:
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
    if shadow is not None:
        add_soft_shadow(sp, **shadow)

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
                f.italic = o.get('italic', italic)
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


def place_picture_fit(sl, img_path, x, y, max_w, max_h, align='c'):
    im = Image.open(img_path)
    iw, ih = im.size
    ratio = iw / ih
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


def place_picture_cover(sl, img_path, x, y, w, h, crop_anchor='c'):
    """Place image filling (x, y, w, h) seamlessly via exact aspect-preserving crop (zero distortion)."""
    im = Image.open(img_path)
    iw, ih = im.size
    src_r = iw / ih
    dst_r = w / h
    pic = sl.shapes.add_picture(img_path, Inches(x), Inches(y), width=Inches(w), height=Inches(h))
    if abs(src_r - dst_r) > 0.005:
        if src_r > dst_r:
            # crop left/right
            keep = dst_r / src_r
            cut = 1.0 - keep
            if crop_anchor == 'r':
                pic.crop_left = cut
                pic.crop_right = 0.0
            elif crop_anchor == 'l':
                pic.crop_left = 0.0
                pic.crop_right = cut
            else:
                pic.crop_left = cut / 2
                pic.crop_right = cut / 2
        else:
            keep = src_r / dst_r
            cut = 1.0 - keep
            pic.crop_top = cut / 2
            pic.crop_bottom = cut / 2
    return pic


def render_clean_code(sl, x, y, w, h, *, bg, border=None, kw_c, num_c, txt_c,
                      accent_c, accent_hi, radius=0.06, label_c='6B7280',
                      title_tag='boundary_R.c', pt=10.5, shadow=None, badge_shape=MSO_SHAPE.OVAL):
    """Minimal, airy Canva/Keynote-style code card with restrained single-accent markers."""
    box(sl, x, y, w, h, '', fill=bg, line=border, lw=0.75 if border else 0,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE if radius > 0 else MSO_SHAPE.RECTANGLE,
        radius=radius if radius > 0 else None, shadow=shadow)
    box(sl, x + w - 1.55, y + 0.08, 1.38, 0.20,
        [[(title_tag, dict(size=8.0, color=label_c, font=MONO))]], align='r', margin=0)

    lh = min(0.255, (h - 0.42) / len(R_CODE))
    y0 = y + 0.30 + (h - 0.40 - lh * len(R_CODE)) / 2
    cwid = 0.5498 * pt / 72

    for idx, (num, (la, lb), *_rest) in enumerate(R_CASES):
        max_len = max(len(R_CODE[k]) for k in range(la, lb + 1))
        hi = (idx == 0 or idx == 3)
        bc = accent_c if hi else accent_hi
        box(sl, x + 0.48, y0 + lh * la + 0.01, min(w - 0.62, cwid * max_len + 0.14),
            lh * (lb - la + 1) - 0.02, '', fill=bc, alpha=16)
        box(sl, x + 0.16, y0 + lh * la + (lh * (lb - la + 1) - 0.20) / 2, 0.22, 0.20,
            str(idx + 1), fill=bc, shape=badge_shape, size=8.5, bold=True, color='FFFFFF',
            align='c', margin=0)

    for k, ln in enumerate(R_CODE):
        segs = []
        for tok in re.findall(r'\s+|[A-Za-z_]\w*|0x[0-9a-fA-F]+|\d+|.', ln):
            c = kw_c if tok in KW else num_c if re.fullmatch(r'0x[0-9a-fA-F]+|\d+', tok) else txt_c
            segs.append((tok.replace(' ', '\u00A0'), dict(size=pt, font=MONO, color=c)))
        tb = box(sl, x + 0.52, y0 + lh * k, w - 0.62, lh, [segs or [(' ', {})]], margin=0)
        tb.text_frame.word_wrap = False


def render_clean_wave(sl, x, y, max_w, max_h, *, accent_c, accent_hi,
                      frame_fill='000000', frame_line=None, frame_lw=0.75,
                      frame_radius=0.05, shadow=None, badge_shape=MSO_SHAPE.OVAL,
                      caption=None, caption_c='9CA3AF'):
    """Clean Verdi waveform frame with restrained single-accent cycle markers."""
    pad = 0.08
    if frame_fill or frame_line or shadow:
        box(sl, x, y, max_w, max_h, '', fill=frame_fill, line=frame_line, lw=frame_lw,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE if frame_radius > 0 else MSO_SHAPE.RECTANGLE,
            radius=frame_radius if frame_radius > 0 else None, shadow=shadow)
    top_extra = 0.24 if caption else 0.0
    if caption:
        box(sl, x + 0.18, y + 0.06, max_w - 0.36, 0.20,
            [[(caption, dict(size=8.2, bold=True, color=caption_c, font=MONO, spc=40))]], margin=0)

    pic, px, py, pw, ph = place_picture_fit(
        sl, ASSET_WAVE_R,
        x + pad, y + pad + top_extra,
        max_w - 2 * pad, max_h - 2 * pad - top_extra
    )
    x0_frac, cw_frac = 0.116, 0.1465
    spans = [(0, 1), (1, 2), (2, 3), (3, 5)]
    for idx, (ca, cb) in enumerate(spans):
        c_m = accent_c if idx in (0, 3) else accent_hi
        xa = px + pw * (x0_frac + cw_frac * ca)
        xb = px + pw * (x0_frac + cw_frac * cb)
        box(sl, xa + 0.02, py + 0.10, (xb - xa) - 0.04, ph - 0.13, '',
            fill=c_m, alpha=11, line=c_m, lw=1.15)
        box(sl, (xa + xb) / 2 - 0.11, py - 0.01, 0.22, 0.22, str(idx + 1),
            fill=c_m, shape=badge_shape, size=9.5, bold=True, color='FFFFFF',
            align='c', margin=0)
    return pic
