# RV32I_발표_정안성_v7.pptx -> RV32I_발표_정안성_v8.pptx
# 1. 1-1 목적과 개요 전면 개편:
#    - 설계 목적 · 프로젝트 개요 보강
#    - 컴파일 옵션 명시 (riscv64-unknown-elf-gcc: -march=rv32i -mabi=ilp32, -O0, -nostdlib, -mcmodel=medany)
#    - 중복된 명령어 개수(37개 구현 명령) 제거 (1-2 CPU 스펙에 이미 기재)
#    - FPGA 합성 결과(LUT 52%, WNS -7.071 ns 개선 필요)를 핵심 결과 요약으로 통합 + 부록 A-8 링크 연결
# 2. 기존 1-3 합성 결과를 부록 A-8 (FPGA 합성 결과)로 이동:
#    - 슬라이드 순서 · PowerPoint 구역 · 상단 네비게이션 · 목차(Slide 2) · 전체 쪽 번호(1~77) 정합성 반영

import copy
import sys
import uuid
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

E = lambda v: int(round(Inches(v)))
RID = qn('r:id')
SLIDE_REL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide'
P14 = '{http://schemas.microsoft.com/office/powerpoint/2010/main}'

FONT_KR = 'Noto Sans KR'
FONT_MONO = 'Consolas'

# Palette (strictly matching existing v7 Swiss-editorial monochrome + restrained semantic accents)
K = '000000'
INK = '222222'
G1 = '6B6B6B'
G2 = '8A8A8A'
CARD = 'F3F3F3'
CARD_ALT = 'F7F8FA'
LINE_LT = 'D9D9D9'
RED = 'DC2626'
BLUE = '2563EB'
WHITE = 'FFFFFF'


def nm_map(slide):
    return {sh.name: sh for sh in slide.shapes}


def set_hlink(slide, shape, target_slide):
    cNvPr = shape._element.find('.//' + qn('p:cNvPr'))
    old = cNvPr.find(qn('a:hlinkClick'))
    if old is not None:
        cNvPr.remove(old)
    rid = slide.part.relate_to(target_slide.part, SLIDE_REL)
    hl = cNvPr.makeelement(qn('a:hlinkClick'), {RID: rid, 'action': 'ppaction://hlinksldjump'})
    cNvPr.append(hl)


def set_nav_active(shape, active: bool):
    color = K if active else G2
    bold = '1' if active else '0'
    for rPr in shape._element.iter(qn('a:rPr')):
        rPr.set('b', bold)
        sf = rPr.find(qn('a:solidFill'))
        if sf is not None:
            clr = sf.find(qn('a:srgbClr'))
            if clr is not None:
                clr.set('val', color)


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


def add_box(slide, x, y, w, h, rows=None, al='l', anc='ctr',
            fill=None, line=None, lw=0.75, shape_type=MSO_SHAPE.RECTANGLE,
            ml=0.0, mr=0.0, mt=0.0, mb=0.0, line_spacing=None):
    sh = slide.shapes.add_shape(shape_type, E(x), E(y), E(w), E(h))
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
    tf.margin_left = E(ml)
    tf.margin_right = E(mr)
    tf.margin_top = E(mt)
    tf.margin_bottom = E(mb)
    tf.vertical_anchor = {'ctr': MSO_ANCHOR.MIDDLE, 't': MSO_ANCHOR.TOP, 'b': MSO_ANCHOR.BOTTOM}[anc]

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


def add_section_header(slide, x, y, w, title, sub=''):
    runs = [(title, 14.5, K, True)]
    if sub:
        runs.append(('    ' + sub, 10.5, G1, False))
    add_box(slide, x, y, w, 0.30, [runs], al='l', anc='ctr')
    add_box(slide, x, y + 0.32, w, 0.012, fill=K)


def add_arrow(slide, x1, y1, x2, y2, color=K, width_pt=1.5):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(x1), E(y1), E(x2), E(y2))
    c.line.color.rgb = RGBColor.from_string(color)
    c.line.width = Pt(width_pt)
    ln = c.line._get_or_add_ln()
    ln.append(ln.makeelement(qn('a:tailEnd'), {'type': 'triangle', 'w': 'med', 'len': 'med'}))
    return c


def build_v8(src_path, dst_path):
    prs = Presentation(src_path)
    slides = list(prs.slides)

    s_toc = slides[1]   # S02: Contents
    s_ov = slides[2]    # S03: 1-1 목적과 개요
    s_spec = slides[3]  # S04: 1-2 RV32I CPU 스펙
    s_syn = slides[4]   # S05: 1-3 합성 결과 -> will move to S77 (A-8)
    s_a1 = slides[70]   # S71: A-1
    s_a7 = slides[76]   # S77: A-7

    assert nm_map(s_ov)['!!navno'].text_frame.text.strip() == '1-1', 'S03 must be 1-1'
    assert nm_map(s_spec)['!!navno'].text_frame.text.strip() == '1-2', 'S04 must be 1-2'
    assert nm_map(s_syn)['!!navno'].text_frame.text.strip() == '1-3', 'S05 must be 1-3'
    assert nm_map(s_a7)['!!navno'].text_frame.text.strip() == 'A-7', 'S77 must be A-7'

    # =========================================================================
    # 1. Move S05 (1-3 합성 결과) -> end of presentation as Appendix A-8
    # =========================================================================
    sldIdLst = prs.slides._sldIdLst
    sld_ids = list(sldIdLst)
    syn_el = sld_ids[4]
    assert int(syn_el.get('id')) == s_syn.slide_id
    sldIdLst.remove(syn_el)
    sldIdLst.append(syn_el)

    # Update PowerPoint sections (remove from '1 개요 · 스펙', append to '부록')
    for sec in prs.part._element.iter(P14 + 'section'):
        lst = sec.find(P14 + 'sldIdLst')
        for z in list(lst):
            if z.get('id') == str(s_syn.slide_id):
                lst.remove(z)
    for sec in prs.part._element.iter(P14 + 'section'):
        if sec.get('name') == '부록':
            lst = sec.find(P14 + 'sldIdLst')
            lst.append(lst.makeelement(P14 + 'sldId', {'id': str(s_syn.slide_id)}))

    # Update A-8 nav bar, number, navsub, and title
    syn_nm = nm_map(s_syn)
    set_single_text(syn_nm['!!navno'], 'A-8')
    set_nav_active(syn_nm['!!nav1'], False)
    set_nav_active(syn_nm['!!navA'], True)
    set_hlink(s_syn, syn_nm['!!nav1'], s_ov)
    set_hlink(s_syn, syn_nm['!!navA'], s_a1)

    # Clone !!navsub from A-7 onto A-8 for full appendix consistency
    if '!!navsub' not in syn_nm:
        sub_el = copy.deepcopy(nm_map(s_a7)['!!navsub']._element)
        next_id = max(sh.shape_id for sh in s_syn.shapes) + 1
        sub_el.find('.//' + qn('p:cNvPr')).set('id', str(next_id))
        s_syn.shapes._spTree.append(sub_el)
        set_single_text(nm_map(s_syn)['!!navsub'], 'FPGA 합성 결과')
    else:
        set_single_text(syn_nm['!!navsub'], 'FPGA 합성 결과')

    # Update A-8 title: "FPGA 합성 결과     Basys3 (XC7A35T) · Vivado 2020.2"
    syn_title = [sh for sh in s_syn.shapes if sh.name == 'Rectangle 9' and sh.top < E(0.5)][0]
    tb = syn_title._element.txBody
    ps = tb.findall(qn('a:p'))
    for p in ps[1:]:
        tb.remove(p)
    p = ps[0]
    rs = p.findall(qn('a:r'))
    for r in rs[1:]:
        p.remove(r)
    r0 = rs[0]
    r0.find(qn('a:t')).text = 'FPGA 합성 결과'
    r1 = copy.deepcopy(r0)
    r1.find(qn('a:t')).text = '     Basys3 (XC7A35T) · Vivado 2020.2'
    rp1 = r1.find(qn('a:rPr'))
    rp1.set('sz', '1400')
    rp1.set('b', '0')
    sf1 = rp1.find(qn('a:solidFill'))
    if sf1 is not None:
        c1 = sf1.find(qn('a:srgbClr'))
        if c1 is not None:
            c1.set('val', '444444')
    p.append(r1)

    # =========================================================================
    # 2. Update Slide 2 (Contents 발표 목차)
    # =========================================================================
    toc_13 = [sh for sh in s_toc.shapes if sh.has_text_frame and sh.text_frame.text.startswith('1-3')]
    assert len(toc_13) == 1, f'Expected 1-3 in TOC, got {len(toc_13)}'
    toc_13[0]._element.getparent().remove(toc_13[0]._element)

    # Update appendix column subtitle
    app_hdr = [sh for sh in s_toc.shapes if sh.has_text_frame and sh.text_frame.text.strip() == 'imm · 경계값 기준']
    if app_hdr:
        set_single_text(app_hdr[0], 'imm · 경계값 · 합성')

    # Add A-8 FPGA 합성 결과 right under A-7 초기값 적재
    toc_a7 = [sh for sh in s_toc.shapes if sh.has_text_frame and sh.text_frame.text.startswith('A-7')][0]
    new_a8_el = copy.deepcopy(toc_a7._element)
    toc_a7._element.addnext(new_a8_el)
    new_id = max(sh.shape_id for sh in s_toc.shapes) + 1
    cNvPr = new_a8_el.find('.//' + qn('p:cNvPr'))
    cNvPr.set('id', str(new_id))
    cNvPr.set('name', 'toc A-8')
    toc_a8 = [sh for sh in s_toc.shapes if sh.shape_id == new_id][0]
    rs = new_a8_el.findall('.//' + qn('a:r'))
    rs[0].find(qn('a:t')).text = 'A-8   '
    rs[1].find(qn('a:t')).text = 'FPGA 합성 결과'
    toc_a8.left = toc_a7.left
    toc_a8.top = toc_a7.top + E(0.29)
    set_hlink(s_toc, toc_a8, s_syn)

    # =========================================================================
    # 3. Redesign Slide 3 (1-1 목적과 개요)
    # =========================================================================
    keep_names = {'!!nav1', '!!nav2', '!!nav3', '!!nav4', '!!nav5', '!!navA',
                  '!!navpage', '!!navno', '!!navrule'}
    title_sh = [sh for sh in s_ov.shapes if sh.name == 'Rectangle 9' and sh.top < E(0.5)][0]
    for sh in list(s_ov.shapes):
        if sh.name in keep_names or sh.shape_id == title_sh.shape_id:
            continue
        sh._element.getparent().remove(sh._element)

    # -----------------------------------------------------------------
    # Band 1: 설계 목적 (y = 0.94 .. 2.54)
    # -----------------------------------------------------------------
    add_section_header(
        s_ov, 0.40, 0.94, 12.53,
        '설계 목적',
        'RV32I Single-Cycle CPU 설계부터 C 프로그램 검증 · FPGA 합성 병목 진단까지'
    )
    add_box(
        s_ov, 0.40, 1.33, 12.53, 0.34,
        [[('RV32I 명령을 1 cycle에 실행하는 CPU를 SystemVerilog RTL로 설계하고, C 프로그램 실행 · FPGA 합성으로 검증', 15.0, K, True)]],
        al='l', anc='ctr'
    )

    purpose_cards = [
        ('1', 'C → RTL 실행 원리 검증',
         '변수 · 배열 · 함수 호출(Stack Frame)이',
         '단일 Datapath에서 실행되는 과정 확인'),
        ('2', '경계값 · 실프로그램 검증',
         'type_test.c(경계값) · func.c(정렬)를',
         'VCS 자동 비교와 Verdi 파형으로 확인'),
        ('3', 'SoC 확장용 Core · 병목 진단',
         '주변장치(GPIO · UART) 연결용 SoC Core',
         'FPGA 합성으로 LUT · Timing 한계 분석'),
    ]
    cw, cgap = 4.02, 0.235
    for k, (num, head, l1, l2) in enumerate(purpose_cards):
        cx = 0.40 + k * (cw + cgap)
        add_box(s_ov, cx, 1.72, cw, 0.82, fill=CARD)
        add_box(s_ov, cx + 0.14, 1.84, 0.26, 0.26,
                [[(num, 10.0, WHITE, True)]], al='c', anc='ctr',
                fill=K, shape_type=MSO_SHAPE.OVAL)
        add_box(s_ov, cx + 0.48, 1.82, cw - 0.58, 0.28,
                [[(head, 12.0, K, True)]], al='l', anc='ctr')
        add_box(s_ov, cx + 0.48, 2.11, cw - 0.58, 0.38,
                [[(l1, 10.2, INK, False)], [(l2, 10.2, INK, False)]],
                al='l', anc='t', line_spacing=1.15)

    # -----------------------------------------------------------------
    # Band 2: 프로젝트 개요 + 컴파일 옵션 (y = 2.72 .. 4.70)
    # -----------------------------------------------------------------
    add_section_header(
        s_ov, 0.40, 2.72, 12.53,
        '프로젝트 개요',
        'C 코드 컴파일 → RTL 시뮬레이션 → FPGA 합성 평가 전체 흐름 및 컴파일 환경'
    )

    flow_steps = [
        ('C 프로그램', 'type_test.c · func.c', False),
        ('크로스 컴파일', 'riscv64-unknown-elf-gcc', False),
        ('ROM 적재', '기계어 → Inst. MEM', False),
        ('RV32I CPU', 'SystemVerilog RTL', True),
        ('시뮬레이션 검증', 'VCS 비교 · Verdi 파형', False),
        ('FPGA 합성 평가', 'Vivado 2020.2 · Basys3', False),
    ]
    fw, fgap = 1.84, 0.298
    for k, (fa, fb, on) in enumerate(flow_steps):
        fx = 0.40 + k * (fw + fgap)
        sub_font = FONT_MONO if k == 1 else FONT_KR
        sub_sz = 8.5 if k == 1 else 9.8
        add_box(
            s_ov, fx, 3.14, fw, 0.76,
            [[(fa, 12.0, WHITE if on else K, True)],
             [(fb, sub_sz, 'D9D9D9' if on else G1, False, sub_font)]],
            al='c', anc='ctr', fill=K if on else CARD, line_spacing=1.18
        )
        if k < len(flow_steps) - 1:
            add_arrow(s_ov, fx + fw + 0.04, 3.52, fx + fw + fgap - 0.04, 3.52)

    # Compile options callout strip (y = 4.02 .. 4.70)
    add_box(s_ov, 0.40, 4.02, 12.53, 0.68, fill=CARD_ALT, line=LINE_LT, lw=0.75)
    add_box(s_ov, 0.40, 4.02, 0.065, 0.68, fill=K)
    add_box(
        s_ov, 0.58, 4.09, 2.40, 0.54,
        [[('컴파일 옵션', 11.5, K, True)],
         [('riscv64-unknown-elf-gcc', 9.0, G1, False, FONT_MONO)]],
        al='l', anc='ctr', line_spacing=1.18
    )
    add_box(s_ov, 3.06, 4.13, 0.012, 0.46, fill=LINE_LT)

    opt_cols = [
        (3.22, 3.16,
         [('-march=rv32i  -mabi=ilp32', 10.2, K, True, FONT_MONO)],
         [('32-bit 기본 정수 ISA만 생성 (M · C 확장 제외)', 9.3, INK, False)]),
        (6.48, 3.22,
         [('-O0', 10.5, RED, True, FONT_MONO), ('  (func.c 최적화 OFF)', 9.5, K, True)],
         [('C 코드 · 어셈블리 · Stack Frame(s0) 1:1 추적', 9.3, INK, False)]),
        (9.80, 3.05,
         [('-nostdlib', 10.2, K, True, FONT_MONO), ('  /  ', 9.2, G1, False),
          ('-mcmodel=medany', 9.8, K, True, FONT_MONO)],
         [('베어메탈 ROM 직적재 · AUIPC 주소 확인', 9.3, INK, False)]),
    ]
    for ox, ow, r1, r2 in opt_cols:
        add_box(s_ov, ox, 4.09, ow, 0.54, [r1, r2], al='l', anc='ctr', line_spacing=1.22)

    # -----------------------------------------------------------------
    # Band 3: 핵심 결과 요약 — 시뮬레이션 검증 + FPGA 합성 결과 통합 (y = 4.88 .. 7.10)
    # (중복된 명령어 개수 37개 제거 -> 1-2 CPU 스펙에서 설명)
    # -----------------------------------------------------------------
    add_box(s_ov, 0.40, 4.88, 9.95, 0.30,
            [[('핵심 결과 요약', 14.5, K, True),
              ('    시뮬레이션 기능 검증 완료 · FPGA 합성 자원 및 타이밍 평가 통합 결과', 10.5, G1, False)]],
            al='l', anc='ctr')
    add_box(s_ov, 0.40, 5.20, 12.53, 0.012, fill=K)
    # Clickable link to Appendix A-8
    lnk_a8 = add_box(
        s_ov, 10.45, 4.88, 2.48, 0.30,
        [[('FPGA 합성 상세 → 부록 A-8', 10.0, BLUE, True)]],
        al='r', anc='ctr'
    )
    set_hlink(s_ov, lnk_a8, s_syn)

    # Card 1: 시뮬레이션 기능 검증
    c1x = 0.40
    add_box(s_ov, c1x, 5.30, cw, 1.80, fill=CARD)
    add_box(s_ov, c1x, 5.30, cw, 0.045, fill=K)
    add_box(s_ov, c1x + 0.18, 5.42, cw - 0.36, 0.24,
            [[('기능 검증  ·  VCS · Verdi', 10.0, G1, True)]], al='l', anc='ctr')
    add_box(s_ov, c1x + 0.18, 5.66, cw - 0.36, 0.44,
            [[('PASS', 23.0, K, True), ('   FAIL 0건', 12.5, INK, True)]], al='l', anc='ctr')
    add_box(s_ov, c1x + 0.18, 6.14, cw - 0.36, 0.012, fill=LINE_LT)
    add_box(s_ov, c1x + 0.18, 6.22, cw - 0.36, 0.80,
            [[('• type_test.c : 타입별 경계값 453 / 453 일치', 10.2, INK, False)],
             [('• func.c : bubble sort 449 cycle (CPI = 1)', 10.2, INK, False)],
             [('• 매 cycle Register · Memory · PC 자동 비교', 10.2, INK, False)]],
            al='l', anc='t', line_spacing=1.22)

    # Card 2: FPGA 합성 자원 사용량 (LUT 52%)
    c2x = 0.40 + (cw + cgap)
    add_box(s_ov, c2x, 5.30, cw, 1.80, fill=CARD)
    add_box(s_ov, c2x, 5.30, cw, 0.045, fill=RED)
    add_box(s_ov, c2x + 0.18, 5.42, cw - 0.36, 0.24,
            [[('FPGA 합성 · 자원  (Basys3 XC7A35T)', 10.0, G1, True)]], al='l', anc='ctr')
    add_box(s_ov, c2x + 0.18, 5.66, cw - 0.36, 0.44,
            [[('LUT 52%', 23.0, RED, True), ('   10,896 / 20,800', 11.5, INK, True)]], al='l', anc='ctr')
    # Visual 52.4% usage bar + FF stat
    bar_w = 2.30
    add_box(s_ov, c2x + 0.18, 6.14, bar_w, 0.13, fill='DCDCDC')
    add_box(s_ov, c2x + 0.18, 6.14, bar_w * 0.5238, 0.13, fill=RED)
    add_box(s_ov, c2x + 0.18 + bar_w + 0.10, 6.11, cw - 0.36 - bar_w - 0.10, 0.19,
            [[('FF 2,080 (5%)', 9.3, G1, True)]], al='r', anc='ctr')
    add_box(s_ov, c2x + 0.18, 6.35, cw - 0.36, 0.68,
            [[('• Data memory FF 분해로 선택 회로가 LUT 점유', 10.2, INK, False)],
             [('• 개선 : Byte bank 4개 분리 시 LUT 92% 감소', 10.2, K, True)]],
            al='l', anc='t', line_spacing=1.24)

    # Card 3: FPGA 합성 Timing (WNS 개선 필요)
    c3x = 0.40 + 2 * (cw + cgap)
    add_box(s_ov, c3x, 5.30, cw, 1.80, fill=CARD)
    add_box(s_ov, c3x, 5.30, cw, 0.045, fill=RED)
    add_box(s_ov, c3x + 0.18, 5.42, cw - 0.36, 0.24,
            [[('FPGA 합성 · Timing  (100 MHz 제약)', 10.0, G1, True)]], al='l', anc='ctr')
    add_box(s_ov, c3x + 0.18, 5.66, cw - 0.36, 0.44,
            [[('WNS -7.071 ns', 20.5, RED, True), ('  개선 필요', 11.5, RED, True)]], al='l', anc='ctr')
    add_box(s_ov, c3x + 0.18, 6.14, cw - 0.36, 0.012, fill=LINE_LT)
    add_box(s_ov, c3x + 0.18, 6.22, cw - 0.36, 0.80,
            [[('• 100 MHz 불가 → 필요 주기 17.1 ns (≈ 58 MHz)', 10.2, INK, False)],
             [('• Setup 위반 2,144건 (Hold 0) · Critical : lw', 10.2, INK, False)],
             [('• 개선 : 50 MHz 하향 · 근본 해결은 Pipeline', 10.2, K, True)]],
            al='l', anc='t', line_spacing=1.22)

    # Normalize shape IDs on S03 to guarantee uniqueness
    for idx_s, sh in enumerate(s_ov.shapes, 2):
        sh._element.find('.//' + qn('p:cNvPr')).set('id', str(idx_s))

    # Add concise presenter notes to Slide 3
    nt = s_ov.notes_slide.notes_text_frame
    nt.text = (
        '[1-1 목적과 개요 발표 포인트]\n'
        '1. 설계 목적: RV32I Single-Cycle CPU를 SystemVerilog RTL로 직접 설계하고, '
        'C 프로그램(type_test.c, func.c)이 기계어·Datapath·Stack Frame에서 동작하는 과정을 검증하며, '
        '향후 SoC 확장을 위한 Core 확보 및 FPGA 합성 병목(LUT · Timing)을 사전 진단하는 것이 목표입니다.\n'
        '2. 컴파일 옵션: riscv64-unknown-elf-gcc에 -march=rv32i -mabi=ilp32로 기본 정수 명령어만 생성했고, '
        'func.c는 C 코드와 어셈블리·스택 프레임(s0) 변화를 1:1로 추적하기 위해 최적화 옵션(-O0)을 껐습니다. '
        '-nostdlib로 베어메탈 ROM에 직접 적재했으며, AUIPC 검증에는 -mcmodel=medany를 사용했습니다.\n'
        '3. 핵심 결과: 시뮬레이션은 두 프로그램 모두 FAIL 0건으로 통과했으나, Basys3 FPGA 합성 결과 '
        'LUT 52%(10,896개) 사용 및 100 MHz 기준 WNS -7.071 ns(필요 주기 약 17.1 ns)로 개선이 필요함을 확인했습니다. '
        '세부 Vivado 리포트는 부록 A-8에 정리했습니다.'
    )

    # =========================================================================
    # 4. Update !!navpage on ALL slides (1..77) + deduplicate slidenum UUIDs
    # =========================================================================
    seen_uuids = set()
    for page_no, sl in enumerate(prs.slides, 1):
        pg_sh = nm_map(sl).get('!!navpage')
        if pg_sh is None:
            continue
        flds = list(pg_sh._element.iter(qn('a:fld')))
        if flds:
            for fld in flds:
                uid = fld.get('id')
                if uid in seen_uuids or not uid:
                    uid = '{' + str(uuid.uuid4()).upper() + '}'
                    fld.set('id', uid)
                seen_uuids.add(uid)
                t = fld.find(qn('a:t'))
                if t is not None:
                    t.text = str(page_no)
        else:
            set_single_text(pg_sh, str(page_no))

    prs.save(dst_path)
    print(f'Saved {dst_path} ({len(prs.slides)} slides)')


if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else 'RV32I_발표_정안성_v7.pptx'
    dst = sys.argv[2] if len(sys.argv) > 2 else 'RV32I_발표_정안성_v8.pptx'
    build_v8(src, dst)
