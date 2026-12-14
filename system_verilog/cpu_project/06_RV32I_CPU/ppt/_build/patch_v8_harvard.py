# Patch RV32I_발표_정안성_v8.pptx in-place (preserving user's manual edits/animations on S03 & S04)
# Slide 4 (1-2 RV32I CPU 스펙):
#   1. Table 14 Row 1 ('구조'): Single-cycle · Harvard 구조 (CPI = 1) + sub-line Instruction · Data memory 분리
#   2. Add clean 'Harvard 구조 채택 근거' section & card under Table 14 on the left column (y = 4.72 .. 6.48)

import copy
import shutil
import sys
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

E = lambda v: int(round(Inches(v)))
FONT_KR = 'Noto Sans KR'
K, INK, G1, CARD = '000000', '222222', '6B6B6B', 'F3F3F3'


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
            for txt, sz, col, bold in row:
                r = p.add_run()
                r.text = txt
                r.font.size = Pt(sz)
                r.font.bold = bold
                r.font.color.rgb = RGBColor.from_string(col)
                r.font.name = FONT_KR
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


def patch(path):
    prs = Presentation('_build/v8_user_before_harvard.pptx')
    sl4 = prs.slides[3]
    by_id = {sh.shape_id: sh for sh in sl4.shapes}

    # 1. Update Table 14 Row 1 ('구조') by cloning Row 0 col 1's 2-paragraph style
    tbl_sh = by_id[15]
    tbl_el = tbl_sh._element.find('.//' + qn('a:tbl'))
    trs = tbl_el.findall(qn('a:tr'))
    tr0, tr1 = trs[0], trs[1]

    # Set Row 1 height to 0.56 in (matching Row 0 & Row 5)
    tr1.set('h', str(E(0.56)))
    tbl_sh.height = sum(int(tr.get('h')) for tr in trs)

    # Clone txBody structure from Row 0 col 1 into Row 1 col 1 so formatting is 100% identical
    tc0_1 = tr0.findall(qn('a:tc'))[1]
    tc1_1 = tr1.findall(qn('a:tc'))[1]
    old_tx = tc1_1.find(qn('a:txBody'))
    new_tx = copy.deepcopy(tc0_1.find(qn('a:txBody')))
    ps = new_tx.findall(qn('a:p'))
    ps[0].findall(qn('a:r'))[0].find(qn('a:t')).text = 'Single-cycle · Harvard (CPI = 1)'
    for r in ps[0].findall(qn('a:r'))[1:]:
        ps[0].remove(r)
    ps[1].findall(qn('a:r'))[0].find(qn('a:t')).text = 'Instruction · Data memory 분리'
    for r in ps[1].findall(qn('a:r'))[1:]:
        ps[1].remove(r)
    tc1_1.replace(old_tx, new_tx)

    # 2. Add 'Harvard 구조 채택 근거' block under Table 14 (y = 4.72 .. 6.46, left x = 0.40, w = 4.75)
    # Remove previous Harvard shapes if re-run
    for sh in list(sl4.shapes):
        if sh.name.startswith('harvard_'):
            sh._element.getparent().remove(sh._element)

    # Clone header + rule from existing id=13 ('하드웨어 사양') & id=14 (rule) for identical typography
    max_id = max(sh.shape_id for sh in sl4.shapes)
    hdr_el = copy.deepcopy(by_id[13]._element)
    hdr_el.find('.//' + qn('p:cNvPr')).set('id', str(max_id + 1))
    hdr_el.find('.//' + qn('p:cNvPr')).set('name', 'harvard_title')
    sl4.shapes._spTree.append(hdr_el)
    hdr_sh = [sh for sh in sl4.shapes if sh.shape_id == max_id + 1][0]
    hdr_sh.left, hdr_sh.top = E(0.40), E(4.72)
    p0 = hdr_el.txBody.findall(qn('a:p'))[0]
    rs = p0.findall(qn('a:r'))
    rs[0].find(qn('a:t')).text = 'Harvard 구조 채택 근거'
    for r in rs[1:]:
        p0.remove(r)
    r_sub = copy.deepcopy(rs[0])
    r_sub.find(qn('a:t')).text = '    메모리 분리 설계'
    rp = r_sub.find(qn('a:rPr'))
    rp.set('sz', '1150')
    rp.set('b', '0')
    sf = rp.find(qn('a:solidFill'))
    if sf is not None:
        clr = sf.find(qn('a:srgbClr'))
        if clr is not None:
            clr.set('val', G1)
    p0.append(r_sub)

    rule_el = copy.deepcopy(by_id[14]._element)
    rule_el.find('.//' + qn('p:cNvPr')).set('id', str(max_id + 2))
    rule_el.find('.//' + qn('p:cNvPr')).set('name', 'harvard_rule')
    sl4.shapes._spTree.append(rule_el)
    rule_sh = [sh for sh in sl4.shapes if sh.shape_id == max_id + 2][0]
    rule_sh.left, rule_sh.top = E(0.40), E(5.09)

    card_bg = add_box(sl4, 0.40, 5.18, 4.75, 1.32, fill=CARD)
    card_bg._element.find('.//' + qn('p:cNvPr')).set('id', str(max_id + 3))
    card_bg._element.find('.//' + qn('p:cNvPr')).set('name', 'harvard_bg')

    bar = add_box(sl4, 0.40, 5.18, 0.055, 1.32, fill=K)
    bar._element.find('.//' + qn('p:cNvPr')).set('id', str(max_id + 4))
    bar._element.find('.//' + qn('p:cNvPr')).set('name', 'harvard_bar')

    body = add_box(
        sl4, 0.58, 5.26, 4.46, 1.16,
        [[('• 동시 접근 : ', 10.5, K, True), ('lw · sw 시 명령 인출 · 데이터 접근 동시 수행', 10.5, INK, False)],
         [('• 충돌 방지 : ', 10.5, K, True), ('Inst. ROM · Data RAM 분리로 CPI = 1 유지', 10.5, INK, False)],
         [('• 개별 최적화 : ', 10.5, K, True), ('읽기 전용 ROM과 쓰기 RAM을 독립 합성', 10.5, INK, False)]],
        al='l', anc='ctr', line_spacing=1.35
    )
    body._element.find('.//' + qn('p:cNvPr')).set('id', str(max_id + 5))
    body._element.find('.//' + qn('p:cNvPr')).set('name', 'harvard_body')

    # Update Slide 4 speaker note cleanly
    nt = sl4.notes_slide.notes_text_frame
    nt.text = (
        '[1-2 CPU 스펙 발표 포인트]\n'
        '1. Harvard 구조: Single-cycle CPU는 lw · sw 명령 실행 시 한 클럭 안에서 명령어 인출(Inst. MEM)과 '
        '데이터 읽기/쓰기(Data MEM)를 동시에 수행해야 하므로, 두 메모리를 물리적으로 분리한 Harvard 구조를 채택했습니다.\n'
        '2. 메모리 합성 차이: 두 메모리 모두 Combinational read라 BRAM이 아닌 CLB 자원으로 합성됩니다. '
        'Instruction memory는 읽기 전용이라 LUT 58개짜리 ROM으로 끝나지만, Data memory는 8 bit 단일 배열에 '
        'SW 1회로 최대 4개 주소를 동시 쓰기하므로 1 Write Port인 LUTRAM에 매핑되지 못하고 FF 2,048개 + LUT 10,669개로 합성됩니다.\n'
        '3. 해결: 8 bit bank 4개로 분리해 bank당 1 Write Port로 맞추면 LUTRAM으로 합성되어 전체 LUT가 92% 감소합니다.'
    )

    prs.save(path)
    print(f'Patched {path} successfully.')


if __name__ == '__main__':
    patch(sys.argv[1] if len(sys.argv) > 1 else 'RV32I_발표_정안성_v8.pptx')
