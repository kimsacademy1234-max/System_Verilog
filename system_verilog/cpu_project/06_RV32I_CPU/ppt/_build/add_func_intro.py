# Insert Slide 24 (4-0 func.c 소개) right before 4-1 in draft_slide11_v21.pptx
# Preserves 100% of v21 design language, top nav hyperlinks, Slide 2 TOC, sections, and page numbers.
import copy
import os
import re
import zipfile
from lxml import etree
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

SRC_PATH = '/home/yns2027/System_Verilog/system_verilog/cpu_project/06_RV32I_CPU/ppt/draft_slide11_v21.pptx'
OUT_PATH = '/home/yns2027/System_Verilog/system_verilog/cpu_project/06_RV32I_CPU/ppt/draft_slide11_v22.pptx'

FONT_KR = 'Noto Sans KR'
FONT_BLK = 'Noto Sans KR Black'
FONT_MONO = 'Consolas'

P14 = 'http://schemas.microsoft.com/office/powerpoint/2010/main'
RT_SLIDE = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide'

C_FULL = [
    'void main(void) {',
    '  int data[6] = {5,3,1,2,4};',
    '  int lui = 0;',
    '  bubble_sort(data, 5);',
    '  lui = 0x12345678;',
    '  while (1);',
    '}',
    'int bubble_sort(int *arr, int num) {',
    '  for (int j = 0; j < num-1; j++) {',
    '    for (int i = 0; i < num-1-j; i++) {',
    '      if (arr[i] < arr[i+1])',
    '        swap(&arr[i], &arr[i+1]);',
    '    }',
    '  }',
    '  return 0;',
    '}',
    'void swap(int *a, int *b) {',
    '  int temp;',
    '  temp = *a;',
    '  *a = *b;',
    '  *b = temp;',
    '}',
]
KW = {'void', 'int', 'for', 'if', 'while', 'return'}
FN = {'main', 'bubble_sort', 'swap'}


def rgb(h):
    return RGBColor.from_string(h)


def set_slide_hlink(sl, sp, target_slide):
    """Attach or update ppaction://hlinksldjump on shape cNvPr."""
    cNvPr = sp._element.find('.//' + qn('p:cNvPr'))
    old = cNvPr.find(qn('a:hlinkClick'))
    if old is not None:
        cNvPr.remove(old)
    rid = sl.part.relate_to(target_slide.part, RT_SLIDE)
    hl = etree.SubElement(cNvPr, qn('a:hlinkClick'))
    hl.set(qn('r:id'), rid)
    hl.set('action', 'ppaction://hlinksldjump')


def box(sl, x, y, w, h, text='', *, fill=None, line=None, lw=0.75, size=11, bold=False,
        color='111111', font=FONT_KR, align='l', anchor='m', shape=MSO_SHAPE.RECTANGLE,
        margin=0.04, ml=None, mr=None, mt=None, mb=None, radius=None, name=None, line_sp=None):
    sp = sl.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sp.adjustments[0] = radius
    if fill:
        sp.fill.solid()
        sp.fill.fore_color.rgb = rgb(fill)
    else:
        sp.fill.background()
    if line:
        sp.line.color.rgb = rgb(line)
        sp.line.width = Pt(lw)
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
                f.color.rgb = rgb(o.get('color', color))
                fn = o.get('font', font)
                f.name = fn
                rPr = r._r.get_or_add_rPr()
                ea = rPr.find(qn('a:ea'))
                if ea is None:
                    ea = etree.SubElement(rPr, qn('a:ea'))
                ea.set('typeface', FONT_KR if fn == FONT_MONO else fn)
    if name:
        sp.name = name
    return sp


def clone_nav_from(src_sl, dst_sl, new_no, new_sub, new_page, target_nav4_slide):
    """Clone exact !!nav* chrome from src_sl onto dst_sl with valid relationships."""
    spTree = dst_sl.shapes._spTree
    used_ids = {int(el.get('id')) for el in spTree.iter(qn('p:cNvPr')) if el.get('id', '').isdigit()}
    next_id = max(used_ids, default=1) + 1

    for sh in src_sl.shapes:
        if not sh.name.startswith('!!nav'):
            continue
        el = copy.deepcopy(sh._element)
        cNvPr = el.find('.//' + qn('p:cNvPr'))
        cNvPr.set('id', str(next_id))
        next_id += 1

        # Re-link hlinkClick relationship on dst_sl
        hl = cNvPr.find(qn('a:hlinkClick'))
        if hl is not None:
            old_rid = hl.get(qn('r:id'))
            if sh.name == '!!nav4':
                tgt_part = target_nav4_slide.part
            else:
                tgt_part = src_sl.part.rels[old_rid].target_part
            new_rid = dst_sl.part.relate_to(tgt_part, RT_SLIDE)
            hl.set(qn('r:id'), new_rid)

        spTree.append(el)

    # Update text on !!navno, !!navsub, !!navpage
    for sh in dst_sl.shapes:
        if sh.name == '!!navno':
            sh.text_frame.paragraphs[0].runs[0].text = new_no
        elif sh.name == '!!navsub':
            sh.text_frame.paragraphs[0].runs[0].text = new_sub
        elif sh.name == '!!navpage':
            p = sh.text_frame.paragraphs[0]
            if p.runs:
                p.runs[0].text = str(new_page)
            else:
                p.text = str(new_page)


def main():
    prs = Presentation(SRC_PATH)
    # Guard against double insertion
    for sl in prs.slides:
        for sh in sl.shapes:
            if sh.name == '!!navno' and sh.text_frame.text.strip() == '4-0':
                print('Slide 4-0 already exists; aborting to prevent duplicate.')
                return

    sldIdLst = prs.slides._sldIdLst
    old_sids = list(sldIdLst)
    old_s24 = prs.slides[23]   # 4-1 main 진입 (0-based 23)
    # Step target slides for 4-1 .. 4-5 (0-based before insert: 23, 28, 38, 43, 55)
    step_targets = [prs.slides[23], prs.slides[28], prs.slides[38], prs.slides[43], prs.slides[55]]

    blank_layout = old_s24.slide_layout
    new_sl = prs.slides.add_slide(blank_layout)
    new_sid = list(sldIdLst)[-1]

    # 1. Header & Conclusion (exact v21 coordinates and typography)
    box(new_sl, 1.18, 0.29, 11.75, 0.48,
        [[('func.c 소개', dict(size=24, font=FONT_BLK, color='000000')),
          ('     검증용 C 프로그램 구조', dict(size=14, font=FONT_KR, color='444444'))]],
        margin=0, anchor='m')
    box(new_sl, 0.40, 0.83, 12.53, 0.36,
        [[('결론   ', dict(size=17, bold=True, color='000000')),
          ('배열 내림차순 정렬(bubble_sort · swap)과 상수 저장(lui)으로 구성된 22줄 C 프로그램, 총 449 cycle 실행',
           dict(size=17, color='222222'))]],
        margin=0, anchor='m')

    # 2. Left Column: Full func.c Dark Code Panel (exact match to 4-1 Slide 25)
    CX, CY, CW, CH = 0.35, 1.32, 4.00, 5.90
    box(new_sl, CX, CY, CW, CH, '', fill='161616', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.02)
    box(new_sl, CX + CW - 1.20, CY + 0.06, 1.10, 0.22,
        [[('func.c', dict(size=9, color='8B95A7', font=FONT_MONO))]], align='r', margin=0)

    y0 = CY + 0.30
    lh = 0.25
    # Subtle left vertical function group bars inside dark code box
    fn_groups = [
        (0, 6,  'DC2626'),  # main
        (7, 15, '2563EB'),  # bubble_sort
        (16, 21,'D97706'),  # swap
    ]
    for la, lb, col in fn_groups:
        box(new_sl, CX + 0.14, y0 + la * lh + 0.03, 0.05, (lb - la + 1) * lh - 0.06, '', fill=col)

    for i, ln in enumerate(C_FULL):
        runs = []
        for tok in re.findall(r'\s+|[A-Za-z_]\w*|0x[0-9a-fA-F]+|\d+|.', ln):
            c = 'C084FC' if tok in KW else '7DD3FC' if tok in FN else 'FBBF24' if re.fullmatch(r'0x\w+|\d+', tok) else 'E5E7EB'
            runs.append((tok.replace(' ', '\u00A0'), dict(color=c, font=FONT_MONO, size=10)))
        tb = box(new_sl, CX + 0.34, y0 + i * lh, CW - 0.42, lh, [runs], margin=0)
        tb.text_frame.word_wrap = False

    # 3. Right Column (x = 4.55 .. 12.93, w = 8.38)
    RX, RW = 4.55, 8.38

    # 3A. Top 4 Key Metric Cards (exact v21 monochrome style)
    kpis = [
        ('3개 함수',     'main · bubble_sort · swap', '000000'),
        ('0x00 ~ 0x1a8', 'ROM 107 word (428 byte)',   '2563EB'),
        ('449 cycle',    'while(1) 전까지 (CPI = 1)',  'DC2626'),
        ('144 byte',     '최대 Stack (48 B × 3)',      'D97706'),
    ]
    kw = (RW - 0.14 * 3) / 4
    for idx, (big, sub, ac) in enumerate(kpis):
        kx = RX + idx * (kw + 0.14)
        box(new_sl, kx, 1.32, kw, 1.00, '', fill='F4F4F4', line='D9D9D9', lw=0.75)
        box(new_sl, kx, 1.32, kw, 0.045, '', fill=ac)
        box(new_sl, kx + 0.12, 1.44, kw - 0.24, 0.42,
            [[(big, dict(size=17 if len(big) < 10 else 15.5, font=FONT_BLK, color=ac))]], align='c', margin=0)
        box(new_sl, kx + 0.10, 1.90, kw - 0.20, 0.32,
            [[(sub, dict(size=9.5, color='444444'))]], align='c', margin=0)

    # 3B. Middle: 함수별 역할과 메모리 배치 Table
    box(new_sl, RX, 2.50, 4.80, 0.28,
        [[('함수별 역할과 메모리 배치', dict(size=13.5, bold=True, color='000000'))]], margin=0)
    box(new_sl, RX + 4.80, 2.52, RW - 4.80, 0.26,
        [[('riscv64-unknown-elf-gcc -march=rv32i (-O0)', dict(size=9.5, color='6B6B6B', font=FONT_MONO))]],
        align='r', margin=0)

    # Table Header
    ty = 2.84
    col_w = [1.45, 1.25, 1.68, 4.00]
    col_h = ['함수', 'ROM 주소', 'Stack Frame', '동작 및 검증 포인트']
    cx_t = RX
    for w_c, h_t in zip(col_w, col_h):
        box(new_sl, cx_t, ty, w_c, 0.34, [[(h_t, dict(size=10.5, bold=True, color='FFFFFF'))]],
            fill='161616', line='FFFFFF', lw=0.5, align='c', margin=0)
        cx_t += w_c

    fn_rows = [
        ('DC2626', 'FEE2E2', 'main', '0x00 – 0x74', 'M[208..255] (48 B)',
         'data[6] = {5,3,1,2,4} · lui = 0 초기화 후 bubble_sort 호출,\n복귀 후 lui = 0x12345678 저장(LUI+ADDI) → while(1)'),
        ('2563EB', 'DBEAFE', 'bubble_sort', '0x78 – 0x154', 'M[160..207] (48 B)',
         '이중 for 루프 (j: 0→3, i: 0→3-j)로 인접 원소 비교 10회,\narr[i] < arr[i+1]인 4회만 swap(&arr[i], &arr[i+1]) 호출'),
        ('D97706', 'FEF3C7', 'swap', '0x158 – 0x1a8', 'M[112..159] (48 B)',
         'a0 · a1으로 전달받은 주소로 main frame의 data[i] · data[i+1]\n직접 교환, ra · s0 복원 후 ret(jalr)로 호출 지점 복귀'),
    ]
    ry = ty + 0.34
    rh = 0.62
    for idx_r, (ac, tint, fn_n, rom_r, stk_r, desc) in enumerate(fn_rows):
        cx_t = RX
        # Col 0: Function pill/badge
        box(new_sl, cx_t, ry, col_w[0], rh, '', fill=tint, line='D9D9D9', lw=0.5)
        box(new_sl, cx_t, ry, 0.06, rh, '', fill=ac)
        box(new_sl, cx_t + 0.12, ry, col_w[0] - 0.16, rh,
            [[(fn_n, dict(size=11.5, bold=True, color=ac, font=FONT_MONO))]], margin=0)
        cx_t += col_w[0]
        # Col 1: ROM range
        box(new_sl, cx_t, ry, col_w[1], rh, [[(rom_r, dict(size=10, bold=True, color='111111', font=FONT_MONO))]],
            fill='FFFFFF' if idx_r % 2 == 0 else 'FAFAFA', line='D9D9D9', lw=0.5, align='c', margin=0)
        cx_t += col_w[1]
        # Col 2: Stack frame
        box(new_sl, cx_t, ry, col_w[2], rh, [[(stk_r, dict(size=9.8, color='333333', font=FONT_MONO))]],
            fill='FFFFFF' if idx_r % 2 == 0 else 'FAFAFA', line='D9D9D9', lw=0.5, align='c', margin=0)
        cx_t += col_w[2]
        # Col 3: Description
        box(new_sl, cx_t, ry, col_w[3], rh, [[(desc, dict(size=9.8, color='222222'))]],
            fill='FFFFFF' if idx_r % 2 == 0 else 'FAFAFA', line='D9D9D9', lw=0.5, ml=0.10, mr=0.06, margin=0.03)
        ry += rh

    # 3C. Bottom A: 실행 결과 요약 바
    box(new_sl, RX, 5.20, RW, 0.50,
        [[('실행 결과   ', dict(size=10.5, bold=True, color='000000')),
          ('data[0..4] : {5, 3, 1, 2, 4} → ', dict(size=10.5, color='333333', font=FONT_MONO)),
          ('{5, 4, 3, 2, 1}', dict(size=11, bold=True, color='2563EB', font=FONT_MONO)),
          (' (내림차순, 비교 10 · swap 4)   |   ', dict(size=10, color='555555')),
          ('lui = 0x12345678', dict(size=10.5, bold=True, color='D97706', font=FONT_MONO))]],
        fill='F4F4F4', line='D9D9D9', lw=0.75, ml=0.16, mr=0.12, margin=0)

    # 3D. Bottom B: 섹션 4 분석 순서 (4-1 ~ 4-5 clickable roadmap)
    box(new_sl, RX, 5.84, 5.00, 0.24,
        [[('섹션 4 분석 순서', dict(size=12, bold=True, color='000000')),
          ('    클릭 시 해당 파트로 이동', dict(size=9.5, color='6B6B6B'))]], margin=0)

    steps = [
        ('4-1', 'main 진입',      '0x00 – 0x54',   'frame · 배열 초기화', 'DC2626'),
        ('4-2', 'bubble_sort',    '0x58 – 0x13c',  '인자 · 루프 진입',    '2563EB'),
        ('4-3', '안쪽 루프',       'j=0, i=0..3',   '비교 · 회전 요약',    '059669'),
        ('4-4', 'swap',           '0xcc – 0x1a8',  '포인터 교환 · 복귀',  'D97706'),
        ('4-5', '바깥 루프·종료',  'j++ → 0x68',    'main 복귀 · lui',    '7C3AED'),
    ]
    sw = (RW - 0.12 * 4) / 5
    sy_c = 6.14
    for idx_s, (sno, stitle, srng, sdesc, sac) in enumerate(steps):
        sx = RX + idx_s * (sw + 0.12)
        card = box(new_sl, sx, sy_c, sw, 1.08, '', fill='FFFFFF', line='D9D9D9', lw=0.85)
        set_slide_hlink(new_sl, card, step_targets[idx_s])
        box(new_sl, sx, sy_c, sw, 0.28,
            [[(sno, dict(size=10, bold=True, color='FFFFFF', font=FONT_MONO))]],
            fill=sac, align='c', margin=0)
        box(new_sl, sx + 0.06, sy_c + 0.32, sw - 0.12, 0.28,
            [[(stitle, dict(size=11, bold=True, color='000000'))]], align='c', margin=0)
        box(new_sl, sx + 0.06, sy_c + 0.60, sw - 0.12, 0.20,
            [[(srng, dict(size=8.5, color='6B6B6B', font=FONT_MONO))]], align='c', margin=0)
        box(new_sl, sx + 0.06, sy_c + 0.80, sw - 0.12, 0.22,
            [[(sdesc, dict(size=9, color='444444'))]], align='c', margin=0)

    # 4. Clone !!nav* chrome from old Slide 24 onto new_sl
    clone_nav_from(old_s24, new_sl, '4-0', 'func.c 소개', 24, new_sl)

    # 5. Move new_sid into index 23 (Slide 24, right before old Slide 24 = 4-1)
    sldIdLst.remove(new_sid)
    sldIdLst.insert(23, new_sid)

    # 6. Update p14:sectionLst -> prepend new_sid id to '4 func.c 동작'
    new_sid_id = new_sid.get('id')
    for sec in prs.part._element.iter(f'{{{P14}}}section'):
        if sec.get('name') == '4 func.c 동작':
            s_lst = sec.find(f'{{{P14}}}sldIdLst')
            el = etree.Element(f'{{{P14}}}sldId')
            el.set('id', new_sid_id)
            s_lst.insert(0, el)
            break

    # 7. Update !!navpage on Slides 25..74 AND !!nav4 hyperlinks on ALL content slides
    for idx_sl in range(2, len(prs.slides)):
        sl = prs.slides[idx_sl]
        for sh in sl.shapes:
            if sh.name == '!!navpage' and idx_sl >= 24:
                p = sh.text_frame.paragraphs[0]
                if p.runs:
                    p.runs[0].text = str(idx_sl + 1)
                else:
                    p.text = str(idx_sl + 1)
            elif sh.name == '!!nav4':
                set_slide_hlink(sl, sh, new_sl)

    # 8. Update Slide 2 (Contents): point '04 / func.c 전체 동작' to new_sl, shift 4-1..4-5 down, add '4-0   func.c 소개'
    sl2 = prs.slides[1]
    ref_41 = None
    for sh in list(sl2.shapes):
        if sh.name in ('Rectangle 28', 'Oval 29', 'Rectangle 30'):
            set_slide_hlink(sl2, sh, new_sl)
        elif sh.name in ('Rectangle 31', 'Rectangle 32', 'Rectangle 33', 'Rectangle 34', 'Rectangle 35'):
            if sh.name == 'Rectangle 31':
                ref_41 = sh
            sh.top = int(sh.top + Inches(0.29))

    if ref_41 is not None:
        spTree2 = sl2.shapes._spTree
        used_ids2 = {int(el.get('id')) for el in spTree2.iter(qn('p:cNvPr')) if el.get('id', '').isdigit()}
        el40 = copy.deepcopy(ref_41._element)
        cNvPr = el40.find('.//' + qn('p:cNvPr'))
        cNvPr.set('id', str(max(used_ids2) + 1))
        cNvPr.set('name', 'Rectangle 4-0')
        # Position at original 4-1 y = 3.60"
        off = el40.find('.//' + qn('a:off'))
        off.set('y', str(int(Inches(3.60))))
        # Update text runs: '4-0' + '   func.c 소개'
        ts = el40.findall('.//' + qn('a:t'))
        if len(ts) >= 2:
            ts[0].text = '4-0'
            ts[1].text = '   func.c 소개'
        elif len(ts) == 1:
            ts[0].text = '4-0   func.c 소개'
        # Update hyperlink to new_sl
        hl = cNvPr.find(qn('a:hlinkClick'))
        if hl is not None:
            new_rid = sl2.part.relate_to(new_sl.part, RT_SLIDE)
            hl.set(qn('r:id'), new_rid)
        spTree2.append(el40)

    prs.save(OUT_PATH)

    # Validate ZIP XML + rels integrity
    with zipfile.ZipFile(OUT_PATH) as z:
        for n in z.namelist():
            if n.endswith('.xml') or n.endswith('.rels'):
                etree.fromstring(z.read(n))

    prs_chk = Presentation(OUT_PATH)
    print(f'Successfully created {OUT_PATH} with Slide 24 (4-0 func.c 소개)! Total slides: {len(prs_chk.slides)}')


if __name__ == '__main__':
    main()
