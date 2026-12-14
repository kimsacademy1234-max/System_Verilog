# v23 -> v24 :
# 1) Remove S43 (4-3 안쪽 루프 j = 0 회전 요약)
# 2) Move S44 (data[ ] 전체 변화 · MAIN STACK 파형 0~4620ns) to the end of Section 4 (right before 5-1 결론)
# 3) Update !!navno, !!navsub, !!navpage across all slides, p14:sectionLst, and S24 roadmap label
import zipfile
from lxml import etree
from pptx import Presentation
from pptx.oxml.ns import qn

SRC = '/home/yns2027/System_Verilog/system_verilog/cpu_project/06_RV32I_CPU/ppt/draft_slide11_v23.pptx'
OUT = '/home/yns2027/System_Verilog/system_verilog/cpu_project/06_RV32I_CPU/ppt/draft_slide11_v24.pptx'

P14 = 'http://schemas.microsoft.com/office/powerpoint/2010/main'


def main():
    prs = Presentation(SRC)
    sldIdLst = prs.slides._sldIdLst
    sids = list(sldIdLst)
    assert len(sids) == 74, f'Expected 74 slides in v23, got {len(sids)}'

    # Verify target slides before modifying
    sl_del = prs.slides[42]   # S43: 안쪽 루프 j = 0 회전 요약
    sl_mov = prs.slides[43]   # S44: data[ ] 전체 변화
    sl_51  = prs.slides[64]   # S65: 5-1 결론

    def get_title(sl):
        for sh in sl.shapes:
            if sh.has_text_frame and abs(sh.top.inches - 0.29) < 0.08 and sh.left.inches > 0.9:
                return sh.text_frame.text.strip().replace('\n', ' ')
        return ''

    assert '회전 요약' in get_title(sl_del), f'Unexpected S43: {get_title(sl_del)}'
    assert '전체 변화' in get_title(sl_mov), f'Unexpected S44: {get_title(sl_mov)}'
    assert '결론' in get_title(sl_51), f'Unexpected S65: {get_title(sl_51)}'

    sid_del = sids[42]
    sid_mov = sids[43]
    sid_51  = sids[64]
    id_del = sid_del.get('id')
    id_mov = sid_mov.get('id')

    # 1. Remove S43 from sldIdLst and drop its rel
    sldIdLst.remove(sid_del)
    prs.part.drop_rel(sid_del.get(qn('r:id')))

    # 2. Move S44 right before 5-1 결론 in sldIdLst
    sldIdLst.remove(sid_mov)
    idx_51 = list(sldIdLst).index(sid_51)
    sldIdLst.insert(idx_51, sid_mov)

    # 3. Update p14:sectionLst: remove id_del, move id_mov to end of '4 func.c 동작'
    for sec in prs.part._element.iter(f'{{{P14}}}section'):
        if sec.get('name') == '4 func.c 동작':
            slst = sec.find(f'{{{P14}}}sldIdLst')
            mov_el = None
            for el in list(slst):
                if el.get('id') == id_del:
                    slst.remove(el)
                elif el.get('id') == id_mov:
                    mov_el = el
            assert mov_el is not None, 'id_mov not found in section 4'
            slst.remove(mov_el)
            slst.append(mov_el)
            break

    # 4. Update moved slide's !!navno ('4-5') and !!navsub ('전체 실행 요약  ·  파형')
    for sh in sl_mov.shapes:
        if sh.name == '!!navno':
            sh.text_frame.paragraphs[0].runs[0].text = '4-5'
        elif sh.name == '!!navsub':
            sh.text_frame.paragraphs[0].runs[0].text = '바깥 루프 · 종료  ·  정렬 과정 전체'

    # 5. Update Slide 24 (4-0 func.c 소개) roadmap card 4-3 text: '비교 · 회전 요약' -> '비교 · 분기 확인'
    sl24 = prs.slides[23]
    for sh in sl24.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip() == '비교 · 회전 요약':
            sh.text_frame.paragraphs[0].runs[0].text = '비교 · 분기 확인'

    # 6. Resync !!navpage across ALL slides (1-based)
    for idx, sl in enumerate(prs.slides, 1):
        for sh in sl.shapes:
            if sh.name == '!!navpage':
                p = sh.text_frame.paragraphs[0]
                if p.runs:
                    p.runs[0].text = str(idx)
                else:
                    p.text = str(idx)

    prs.save(OUT)

    # Full validation
    with zipfile.ZipFile(OUT) as z:
        names = set(z.namelist())
        for n in names:
            if n.endswith('.xml') or n.endswith('.rels'):
                etree.fromstring(z.read(n))

    prs_chk = Presentation(OUT)
    sld_ids = {el.get('id') for el in prs_chk.slides._sldIdLst}
    sec_ids = set()
    for sec in prs_chk.part._element.iter(f'{{{P14}}}section'):
        ids = [e.get('id') for e in sec.iter(f'{{{P14}}}sldId')]
        sec_ids.update(ids)
        print(f'  Section {sec.get("name"):18s}: count={len(ids)}')
    assert sec_ids == sld_ids, f'Section mismatch! extra={sec_ids-sld_ids} missing={sld_ids-sec_ids}'

    # Print boundary around new S42..S44 and S61..S65
    print(f'\nSaved & validated {OUT} ({len(prs_chk.slides)} slides):')
    for si in [41, 42, 43, 61, 62, 63, 64]:
        sl = prs_chk.slides[si - 1]
        no = pg = ''
        for sh in sl.shapes:
            if sh.name == '!!navno': no = sh.text_frame.text.strip()
            if sh.name == '!!navpage': pg = sh.text_frame.text.strip()
        print(f'  [S{si:02d}] navno={no:4s} pg={pg:2s} | {get_title(sl)[:55]}')


if __name__ == '__main__':
    main()
