# 5조_RV32I_발표_정안성_(수정).pptx -> 5조_RV32I_발표_정안성_(수정)_v2.pptx
# 1. Slide 4 (1-2 RV32I CPU 스펙):
#    - 우측 '메모리 합성 결과'를 y = 1.00으로 상단 정렬 (좌측 '하드웨어 사양'과 수평 맞춤)
#    - 우측 하단(y = 4.72 .. 6.97)에 '구현 ISA 목록 (RV32I 37 / 40개)' 7개 타입별 표 추가
#    - 좌측 하단 'Harvard 구조 채택 근거' 카드 높이를 우측 하단(6.97)과 정확히 맞춤
# 2. Slide 5 (2 메모리 영역과 내부 레지스터):
#    - 우측 '배치 기준 근거' 및 연결된 3개 강조 테두리/애니메이션 제거
#    - 우측에 'CPU 내부 레지스터 (RV32I x0–x31 ABI)' 표 + func.c 핵심 활용 요약 박스 추가
#    - 제목 · !!navsub · Slide 2 목차 정합성 업데이트

import copy
import sys
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

E = lambda v: int(round(Inches(v)))
FONT_KR = 'Noto Sans KR'
FONT_MONO = 'Consolas'

K = '000000'
INK = '222222'
G1 = '6B6B6B'
G2 = '8A8A8A'
CARD = 'F3F3F3'
LINE_LT = 'E0E0E0'
WHITE = 'FFFFFF'
RED = 'DC2626'
BLUE = '2563EB'
AMBER = 'B45309'


def set_cell_style(cell, runs, fill=None, al='l', borders=('E2E2E2', 6350),
                   ml=0.05, mr=0.05, mt=0.015, mb=0.015):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcPr.set('anchor', 'ctr')
    tcPr.set('marL', str(E(ml)))
    tcPr.set('marR', str(E(mr)))
    tcPr.set('marT', str(E(mt)))
    tcPr.set('marB', str(E(mb)))

    # Clear existing borders & fills
    for tag in ('a:lnL', 'a:lnR', 'a:lnT', 'a:lnB', 'a:solidFill', 'a:noFill'):
        old = tcPr.find(qn(tag))
        if old is not None:
            tcPr.remove(old)

    # Bottom/top hairline borders only (clean Swiss table style)
    b_col, b_w = borders
    for side in ('a:lnL', 'a:lnR'):
        ln = tcPr.makeelement(qn(side), {'w': '0'})
        ln.append(ln.makeelement(qn('a:noFill'), {}))
        tcPr.append(ln)
    for side in ('a:lnT', 'a:lnB'):
        ln = tcPr.makeelement(qn(side), {'w': str(b_w)})
        sf = ln.makeelement(qn('a:solidFill'), {})
        sf.append(sf.makeelement(qn('a:srgbClr'), {'val': b_col}))
        ln.append(sf)
        tcPr.append(ln)

    if fill:
        sf = tcPr.makeelement(qn('a:solidFill'), {})
        sf.append(sf.makeelement(qn('a:srgbClr'), {'val': fill}))
        tcPr.append(sf)
    else:
        tcPr.append(tcPr.makeelement(qn('a:noFill'), {}))

    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[al]
    # Remove any extra paragraphs/runs
    for extra_p in tc.find(qn('a:txBody')).findall(qn('a:p'))[1:]:
        tc.find(qn('a:txBody')).remove(extra_p)
    for r in list(p._p.findall(qn('a:r'))):
        p._p.remove(r)

    for spec in runs:
        if len(spec) == 4:
            txt, sz, col, bold = spec
            fnt = FONT_KR
        else:
            txt, sz, col, bold, fnt = spec
        r = p.add_run()
        r.text = txt
        r.font.size = Pt(sz)
        r.font.bold = bold
        r.font.color.rgb = RGBColor.from_string(col)
        r.font.name = fnt
        rPr = r._r.get_or_add_rPr()
        latin = rPr.find(qn('a:latin'))
        ea = rPr.find(qn('a:ea'))
        if ea is None:
            ea = rPr.makeelement(qn('a:ea'), {'typeface': FONT_KR})
            if latin is not None:
                latin.addnext(ea)
            else:
                rPr.append(ea)
        else:
            ea.set('typeface', FONT_KR)


def add_box(slide, x, y, w, h, rows=None, al='l', anc='ctr',
            fill=None, line=None, lw=0.75, line_spacing=None):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, E(x), E(y), E(w), E(h))
    sh.shadow.inherit = False
    if fill:
        sh.fill.solid()
        sh.fill.fore_color.rgb = RGBColor.from_string(fill)
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = RGBColor.from_string(line)
        sh.line.width = Pt(lw)
    else:
        sh.line.fill.background()

    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = {'ctr': MSO_ANCHOR.MIDDLE, 't': MSO_ANCHOR.TOP}[anc]

    if rows:
        for k, row in enumerate(rows):
            p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
            p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[al]
            if line_spacing is not None:
                p.line_spacing = line_spacing
            for spec in row:
                if len(spec) == 4:
                    txt, sz, col, bold = spec
                    fnt = FONT_KR
                else:
                    txt, sz, col, bold, fnt = spec
                r = p.add_run()
                r.text = txt
                r.font.size = Pt(sz)
                r.font.bold = bold
                r.font.color.rgb = RGBColor.from_string(col)
                r.font.name = fnt
                rPr = r._r.get_or_add_rPr()
                latin = rPr.find(qn('a:latin'))
                ea = rPr.find(qn('a:ea'))
                if ea is None:
                    ea = rPr.makeelement(qn('a:ea'), {'typeface': FONT_KR})
                    if latin is not None:
                        latin.addnext(ea)
                    else:
                        rPr.append(ea)
                else:
                    ea.set('typeface', FONT_KR)
    return sh


def set_single_text(shape, text):
    txBody = shape._element.txBody
    ps = txBody.findall(qn('a:p'))
    for p in ps[1:]:
        txBody.remove(p)
    p = ps[0]
    rs = p.findall(qn('a:r'))
    for r in rs[1:]:
        p.remove(r)
    rs[0].find(qn('a:t')).text = text


def build_rev2(src_path, dst_path):
    prs = Presentation(src_path)

    # =========================================================================
    # 1. SLIDE 4 (1-2 RV32I CPU 스펙): Add RV32I 37-instruction ISA table
    # =========================================================================
    sl4 = prs.slides[3]
    by4 = {sh.shape_id: sh for sh in sl4.shapes}

    # Move right-column '메모리 합성 결과' back to y = 1.00 (aligned with '하드웨어 사양')
    dy = by4[22].top - E(1.00)
    for sid in (22, 23, 24, 43):
        by4[sid].top -= dy
    # Place LUT note cleanly right below Table 23 (Table 23 ends at 1.46 + 2.72 = 4.18)
    by4[43].top = E(4.23)
    by4[43].height = E(0.36)

    # Stretch left-column Harvard card bottom to align with right-column ISA table (6.97)
    by4[46].height = E(1.79)  # 5.18 .. 6.97
    by4[47].height = E(1.79)  # 5.18 .. 6.97
    by4[48].top = E(5.26)
    by4[48].height = E(1.63)

    # Add right-bottom header: '구현 ISA 목록    RV32I 37 / 40개' at y = 4.72 (exact match to left)
    max4 = max(sh.shape_id for sh in sl4.shapes)
    isa_hdr = copy.deepcopy(by4[22]._element)
    isa_hdr.find('.//' + qn('p:cNvPr')).set('id', str(max4 + 1))
    isa_hdr.find('.//' + qn('p:cNvPr')).set('name', 'isa_title')
    sl4.shapes._spTree.append(isa_hdr)
    isa_hdr_sh = [sh for sh in sl4.shapes if sh.shape_id == max4 + 1][0]
    isa_hdr_sh.left, isa_hdr_sh.top = E(5.55), E(4.72)
    p0 = isa_hdr.txBody.findall(qn('a:p'))[0]
    rs = p0.findall(qn('a:r'))
    rs[0].find(qn('a:t')).text = '구현 ISA 목록'
    if len(rs) > 1:
        rs[1].find(qn('a:t')).text = '    RV32I 기본 정수 명령 37 / 40개  (미구현 : FENCE · ECALL · EBREAK)'
        for extra_r in rs[2:]:
            p0.remove(extra_r)

    isa_rule = copy.deepcopy(by4[23]._element)
    isa_rule.find('.//' + qn('p:cNvPr')).set('id', str(max4 + 2))
    isa_rule.find('.//' + qn('p:cNvPr')).set('name', 'isa_rule')
    sl4.shapes._spTree.append(isa_rule)
    isa_rule_sh = [sh for sh in sl4.shapes if sh.shape_id == max4 + 2][0]
    isa_rule_sh.left, isa_rule_sh.top = E(5.55), E(5.09)

    # 7-row ISA table (y = 5.18 .. 6.97, w = 7.38, h = 1.79)
    isa_rows = [
        ('R (10)', 'ADD  SUB  SLL  SLT  SLTU  XOR  SRL  SRA  OR  AND', '레지스터 연산 · Shift'),
        ('I (9)',  'ADDI  SLTI  SLTIU  XORI  ORI  ANDI  SLLI  SRLI  SRAI', '상수(imm) 연산 · Shift'),
        ('IL (5)', 'LB  LH  LW  LBU  LHU', '메모리 읽기 (Load)'),
        ('S (3)',  'SB  SH  SW', '메모리 쓰기 (Store)'),
        ('B (6)',  'BEQ  BNE  BLT  BGE  BLTU  BGEU', '조건 분기 (Branch)'),
        ('J (2)',  'JAL  JALR', '무조건 점프 · 함수 복귀'),
        ('U (2)',  'LUI  AUIPC', '상위 20 bit · PC 상대 주소'),
    ]
    tbl_shape = sl4.shapes.add_table(len(isa_rows), 3, E(5.55), E(5.18), E(7.38), E(1.79))
    tbl_shape._element.find('.//' + qn('p:cNvPr')).set('id', str(max4 + 3))
    tbl_shape._element.find('.//' + qn('p:cNvPr')).set('name', 'isa_table')
    tbl = tbl_shape.table
    # Disable PowerPoint default banding styles so our explicit fills rule
    tblPr = tbl._tbl.tblPr
    for attr in ('bandRow', 'firstRow', 'lastRow', 'bandCol', 'firstCol', 'lastCol'):
        tblPr.set(attr, '0')
    for child in list(tblPr):
        if child.tag == qn('a:tableStyleId'):
            tblPr.remove(child)

    col_ws = (0.86, 4.62, 1.90)
    for ci, cw in enumerate(col_ws):
        tbl.columns[ci].width = E(cw)

    row_h = 1.79 / len(isa_rows)
    for ri, (typ, ops, desc) in enumerate(isa_rows):
        tbl.rows[ri].height = E(row_h)
        bg = 'FAFAFA' if ri % 2 == 1 else WHITE
        set_cell_style(tbl.cell(ri, 0), [(typ, 9.5, K, True)], fill=CARD, al='c', ml=0.03, mr=0.03)
        set_cell_style(tbl.cell(ri, 1), [(ops, 9.3, INK, True, FONT_MONO)], fill=bg, al='l', ml=0.09, mr=0.04)
        set_cell_style(tbl.cell(ri, 2), [(desc, 9.2, G1, False)], fill=bg, al='l', ml=0.06, mr=0.04)

    # =========================================================================
    # 2. SLIDE 5 (2 메모리 영역과 내부 레지스터): Replace '배치 기준 근거' with RV32I Registers
    # =========================================================================
    sl5 = prs.slides[4]
    by5 = {sh.shape_id: sh for sh in sl5.shapes}

    # Remove '배치 기준 근거' shapes (57..83, including the 3 old overlay borders 63, 78, 83)
    for sid in range(57, 84):
        if sid in by5:
            by5[sid]._element.getparent().remove(by5[sid]._element)

    # Remove stale animation timing tree that only targeted deleted shapes 59..83
    timing = sl5._element.find(qn('p:timing'))
    if timing is not None:
        sl5._element.remove(timing)

    # Update Slide 5 title & !!navsub
    title5 = by5[11]
    p5 = title5._element.txBody.findall(qn('a:p'))[0]
    rs5 = p5.findall(qn('a:r'))
    rs5[0].find(qn('a:t')).text = '메모리 영역과 내부 레지스터'
    if len(rs5) > 1:
        rs5[1].find(qn('a:t')).text = '     C 프로그램 메모리 배치 · RV32I ABI 레지스터'
        for extra_r in rs5[2:]:
            p5.remove(extra_r)

    navsub5 = [sh for sh in sl5.shapes if sh.name == '!!navsub'][0]
    set_single_text(navsub5, '메모리 · 레지스터')

    # Update Slide 2 TOC sub-item under '02 메모리 할당'
    sl2 = prs.slides[1]
    for sh in sl2.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip() == '영역과 배치 이유':
            set_single_text(sh, '메모리 · 레지스터')

    # Add right-column section header: 'CPU 내부 레지스터    RV32I x0–x31 ABI'
    rx, rw = 9.05, 3.88
    max5 = max(sh.shape_id for sh in sl5.shapes)

    reg_hdr = copy.deepcopy(by5[14]._element)
    reg_hdr.find('.//' + qn('p:cNvPr')).set('id', str(max5 + 1))
    reg_hdr.find('.//' + qn('p:cNvPr')).set('name', 'reg_title')
    sl5.shapes._spTree.append(reg_hdr)
    reg_hdr_sh = [sh for sh in sl5.shapes if sh.shape_id == max5 + 1][0]
    reg_hdr_sh.left, reg_hdr_sh.top, reg_hdr_sh.width = E(rx), E(1.06), E(rw)
    pr0 = reg_hdr.txBody.findall(qn('a:p'))[0]
    rrs = pr0.findall(qn('a:r'))
    rrs[0].find(qn('a:t')).text = 'CPU 내부 레지스터'
    for extra_r in rrs[1:]:
        pr0.remove(extra_r)
    r_sub = copy.deepcopy(rrs[0])
    r_sub.find(qn('a:t')).text = '   RV32I x0–x31'
    rp = r_sub.find(qn('a:rPr'))
    rp.set('sz', '1100')
    rp.set('b', '0')
    sf = rp.find(qn('a:solidFill'))
    if sf is not None:
        clr = sf.find(qn('a:srgbClr'))
        if clr is not None:
            clr.set('val', G1)
    pr0.append(r_sub)

    reg_rule = copy.deepcopy(by5[15]._element)
    reg_rule.find('.//' + qn('p:cNvPr')).set('id', str(max5 + 2))
    reg_rule.find('.//' + qn('p:cNvPr')).set('name', 'reg_rule')
    sl5.shapes._spTree.append(reg_rule)
    reg_rule_sh = [sh for sh in sl5.shapes if sh.shape_id == max5 + 2][0]
    reg_rule_sh.left, reg_rule_sh.top, reg_rule_sh.width = E(rx), E(1.43), E(rw)

    # 13-row (1 header + 12 groups) RV32I Register ABI Table (y = 1.52 .. 5.96, h = 4.44)
    reg_rows = [
        ('x0',      'zero',  '상수 0 고정 (쓰기 무시)', '—',      None,     K),
        ('x1',      'ra',    'Return Address (복귀)',   'Caller', 'FEF2F2', RED),
        ('x2',      'sp',    'Stack Pointer (스택 끝)', 'Callee', 'FEF2F2', RED),
        ('x3',      'gp',    'Global Pointer (전역)',   '—',      None,     INK),
        ('x4',      'tp',    'Thread Pointer (스레드)', '—',      None,     INK),
        ('x5–x7',   't0–t2', '임시 레지스터 (Temp)',    'Caller', None,     INK),
        ('x8',      's0/fp', 'Frame Pointer (기준점)',  'Callee', 'EFF6FF', BLUE),
        ('x9',      's1',    'Saved 레지스터',          'Callee', None,     INK),
        ('x10–x11', 'a0–a1', '함수 인자 1~2 · 반환값',  'Caller', 'FFFBEB', AMBER),
        ('x12–x17', 'a2–a7', '함수 인자 3~8 (a5 연산)', 'Caller', None,     INK),
        ('x18–x27', 's2–s11','Saved 레지스터',          'Callee', None,     INK),
        ('x28–x31', 't3–t6', '임시 레지스터 (Temp)',    'Caller', None,     INK),
    ]
    rtbl_sh = sl5.shapes.add_table(len(reg_rows) + 1, 4, E(rx), E(1.52), E(rw), E(4.44))
    rtbl_sh._element.find('.//' + qn('p:cNvPr')).set('id', str(max5 + 3))
    rtbl_sh._element.find('.//' + qn('p:cNvPr')).set('name', 'reg_table')
    rtbl = rtbl_sh.table
    rtblPr = rtbl._tbl.tblPr
    for attr in ('bandRow', 'firstRow', 'lastRow', 'bandCol', 'firstCol', 'lastCol'):
        rtblPr.set(attr, '0')
    for child in list(rtblPr):
        if child.tag == qn('a:tableStyleId'):
            rtblPr.remove(child)

    r_cols = (0.76, 0.66, 1.90, 0.56)
    for ci, cw in enumerate(r_cols):
        rtbl.columns[ci].width = E(cw)

    # Header row
    rtbl.rows[0].height = E(0.30)
    for ci, htxt in enumerate(('Reg', 'ABI', '역할', '보존')):
        set_cell_style(rtbl.cell(0, ci), [(htxt, 9.0, WHITE, True)],
                       fill='161616', al='c' if ci != 2 else 'l',
                       borders=('161616', 6350), ml=0.04, mr=0.04)

    r_h = (4.44 - 0.30) / len(reg_rows)  # 0.345 in per row
    for ri, (reg, abi, role, saver, hi_bg, accent) in enumerate(reg_rows, 1):
        rtbl.rows[ri].height = E(r_h)
        bg = hi_bg if hi_bg else (WHITE if ri % 2 == 1 else 'FAFAFA')
        is_hi = hi_bg is not None
        set_cell_style(rtbl.cell(ri, 0), [(reg, 8.8, accent if is_hi else INK, is_hi, FONT_MONO)],
                       fill=bg, al='c', ml=0.02, mr=0.02)
        set_cell_style(rtbl.cell(ri, 1), [(abi, 9.0, accent if is_hi else K, True, FONT_MONO)],
                       fill=bg, al='c', ml=0.02, mr=0.02)
        set_cell_style(rtbl.cell(ri, 2), [(role, 8.8, K if is_hi else INK, is_hi)],
                       fill=bg, al='l', ml=0.05, mr=0.02)
        set_cell_style(rtbl.cell(ri, 3), [(saver, 8.2, G1, False)],
                       fill=bg, al='c', ml=0.02, mr=0.02)

    # Bottom summary note card (y = 6.04 .. 6.73, aligned with left table bottom 6.73!)
    r_bg = add_box(sl5, rx, 6.04, rw, 0.69, fill=CARD)
    r_bg._element.find('.//' + qn('p:cNvPr')).set('id', str(max5 + 4))
    r_bg._element.find('.//' + qn('p:cNvPr')).set('name', 'reg_note_bg')

    r_bar = add_box(sl5, rx, 6.04, 0.05, 0.69, fill=K)
    r_bar._element.find('.//' + qn('p:cNvPr')).set('id', str(max5 + 5))
    r_bar._element.find('.//' + qn('p:cNvPr')).set('name', 'reg_note_bar')

    r_txt = add_box(
        sl5, rx + 0.14, 6.08, rw - 0.20, 0.61,
        [[('func.c 핵심 활용', 9.3, K, True), ('  (강조 표시)', 8.5, G1, False)],
         [('• ', 8.5, INK, False), ('sp · ra', 8.5, RED, True, FONT_MONO), (' / ', 8.5, G1, False),
          ('s0(fp)', 8.5, BLUE, True, FONT_MONO), (' : Stack Frame 생성 · 복귀 관리', 8.5, INK, False)],
         [('• ', 8.5, INK, False), ('a0 · a1', 8.5, AMBER, True, FONT_MONO), (' : 인자 전달(&data, 5) · 반환값', 8.5, INK, False)]],
        al='l', anc='ctr', line_spacing=1.22
    )
    r_txt._element.find('.//' + qn('p:cNvPr')).set('id', str(max5 + 6))
    r_txt._element.find('.//' + qn('p:cNvPr')).set('name', 'reg_note_txt')

    # Add Slide 5 speaker note
    nt5 = sl5.notes_slide.notes_text_frame
    nt5.text = (
        '[2 메모리 영역과 내부 레지스터 발표 포인트]\n'
        '1. 좌측은 C 프로그램의 표준 메모리 영역(.text ~ Stack)이며, 본 CPU에서는 Stack이 RAM 최상위(256)에서 '
        '아래로 내려오며 함수 호출마다 48 byte씩 frame을 생성합니다.\n'
        '2. 우측은 RV32I CPU 내부 32개 레지스터의 ABI 역할입니다. '
        '특히 뒤의 func.c 파형 분석에서 자주 등장하는 x1(ra: 복귀 주소), x2(sp: 스택 포인터), '
        'x8(s0/fp: 현재 프레임 상단 고정 기준점), x10~x11(a0~a1: 인자·반환값)을 중심으로 보시면 이해가 쉽습니다.\n'
        '3. Callee-saved(sp, s0~s11)는 호출된 함수가 수정 시 스택에 백업 후 복원해야 하며, '
        '실제로 func.c 프롤로그에서 sw ra, 44(sp)와 sw s0, 40(sp)로 이를 수행합니다.'
    )

    prs.save(dst_path)
    print(f'Saved {dst_path} ({len(prs.slides)} slides)')


if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else '5조_RV32I_발표_정안성_(수정).pptx'
    dst = sys.argv[2] if len(sys.argv) > 2 else '5조_RV32I_발표_정안성_(수정)_v2.pptx'
    build_rev2(src, dst)
