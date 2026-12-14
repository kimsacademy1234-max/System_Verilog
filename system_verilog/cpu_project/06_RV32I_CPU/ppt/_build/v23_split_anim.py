# v22 -> v23 : Split each animation step on the 8 Section-4 code-analysis slides into 2 clicks:
#   Click A: (func.c + func.dump) highlight/exit
#   Click B: (Register + Stack) update/exit
import copy
import zipfile
from lxml import etree
from pptx import Presentation

SRC = '/home/yns2027/System_Verilog/system_verilog/cpu_project/06_RV32I_CPU/ppt/draft_slide11_v22.pptx'
OUT = '/home/yns2027/System_Verilog/system_verilog/cpu_project/06_RV32I_CPU/ppt/draft_slide11_v23.pptx'

P = '{http://schemas.openxmlformats.org/presentationml/2006/main}'
TARGET_SLIDES = [25, 30, 31, 40, 45, 54, 57, 62]  # 1-based in v22
SPLIT_X = 9.35  # Left (func.c + func.dump) <= 8.50", Right (Register + Stack) >= 9.42"


def make_click_par(effects):
    """Wrap a non-empty list of effect <p:par> nodes into a valid PowerPoint click <p:par>."""
    outer_par = etree.Element(P + 'par')
    outer_ctn = etree.SubElement(outer_par, P + 'cTn', id='0', fill='hold')
    st1 = etree.SubElement(outer_ctn, P + 'stCondLst')
    etree.SubElement(st1, P + 'cond', delay='indefinite')
    ch1 = etree.SubElement(outer_ctn, P + 'childTnLst')

    inner_par = etree.SubElement(ch1, P + 'par')
    inner_ctn = etree.SubElement(inner_par, P + 'cTn', id='0', fill='hold')
    st2 = etree.SubElement(inner_ctn, P + 'stCondLst')
    etree.SubElement(st2, P + 'cond', delay='0')
    ch2 = etree.SubElement(inner_ctn, P + 'childTnLst')

    for idx, eff in enumerate(effects):
        eff_copy = copy.deepcopy(eff)
        eff_ctn = eff_copy.find(P + 'cTn')
        if eff_ctn is not None:
            eff_ctn.set('nodeType', 'clickEffect' if idx == 0 else 'withEffect')
        ch2.append(eff_copy)

    return outer_par


def split_slide_animations(sl, slide_num):
    sp_x = {str(sh.shape_id): sh.left.inches for sh in sl.shapes}
    timing = sl._element.find('.//' + P + 'timing')
    assert timing is not None, f'No timing on slide {slide_num}'

    main_ctl = None
    for seq in timing.iter(P + 'seq'):
        cTn = seq.find(P + 'cTn')
        if cTn is not None and cTn.get('nodeType') == 'mainSeq':
            main_ctl = cTn.find(P + 'childTnLst')
            break
    assert main_ctl is not None, f'No mainSeq on slide {slide_num}'

    orig_clicks = list(main_ctl.findall(P + 'par'))
    new_clicks = []
    report = []

    for ci, click_par in enumerate(orig_clicks, 1):
        # Locate effect <p:par> list inside click_par -> cTn -> childTnLst -> par -> cTn -> childTnLst
        inner_pars = click_par.findall(f'./{P}cTn/{P}childTnLst/{P}par/{P}cTn/{P}childTnLst/{P}par')
        assert inner_pars, f'Unexpected timing structure on slide {slide_num} click {ci}'

        left_effs, right_effs = [], []
        for eff in inner_pars:
            tgts = [st.get('spid') for st in eff.iter(P + 'spTgt')]
            assert tgts, f'Effect without spTgt on slide {slide_num} click {ci}'
            xs = [sp_x[t] for t in tgts if t in sp_x]
            assert xs, f'Unknown spid {tgts} on slide {slide_num}'
            if all(x < SPLIT_X for x in xs):
                left_effs.append(eff)
            elif all(x >= SPLIT_X for x in xs):
                right_effs.append(eff)
            else:
                raise RuntimeError(f'Mixed L/R effect on slide {slide_num} click {ci}: {tgts}')

        if left_effs and right_effs:
            new_clicks.append(make_click_par(left_effs))
            new_clicks.append(make_click_par(right_effs))
            report.append((ci, len(left_effs), len(right_effs)))
        elif left_effs:
            new_clicks.append(make_click_par(left_effs))
            report.append((ci, len(left_effs), 0))
        elif right_effs:
            new_clicks.append(make_click_par(right_effs))
            report.append((ci, 0, len(right_effs)))

    # Replace children of mainSeq childTnLst
    for old_c in orig_clicks:
        main_ctl.remove(old_c)
    for nc in new_clicks:
        main_ctl.append(nc)

    # Renumber ALL cTn ids sequentially across timing tree
    next_id = 1
    for ctn in timing.iter(P + 'cTn'):
        ctn.set('id', str(next_id))
        next_id += 1

    return len(orig_clicks), len(new_clicks), report


def main():
    prs = Presentation(SRC)
    print(f'Loaded {SRC} ({len(prs.slides)} slides)')

    for si in TARGET_SLIDES:
        sl = prs.slides[si - 1]
        old_n, new_n, rep = split_slide_animations(sl, si)
        title = ''
        for sh in sl.shapes:
            if sh.has_text_frame and abs(sh.top.inches - 0.29) < 0.08 and sh.left.inches > 0.9:
                title = sh.text_frame.text.strip().replace('\n', ' ')[:40]
                break
        print(f'  [S{si:02d}] {title:40s} : {old_n} -> {new_n} clicks | {rep}')

    prs.save(OUT)

    # Full XML & animation integrity validation
    with zipfile.ZipFile(OUT) as z:
        for n in z.namelist():
            if n.endswith('.xml') or n.endswith('.rels'):
                etree.fromstring(z.read(n))

    prs_chk = Presentation(OUT)
    for si in TARGET_SLIDES:
        sl = prs_chk.slides[si - 1]
        sp_ids = {str(sh.shape_id) for sh in sl.shapes}
        timing = sl._element.find('.//' + P + 'timing')
        ctn_ids = [c.get('id') for c in timing.iter(P + 'cTn')]
        assert len(ctn_ids) == len(set(ctn_ids)), f'Duplicate cTn id on S{si}'
        for st in timing.iter(P + 'spTgt'):
            assert st.get('spid') in sp_ids, f'Broken spid {st.get("spid")} on S{si}'
        # Verify clickEffect count == number of clicks
        main_ctl = [s.find(P + 'cTn').find(P + 'childTnLst') for s in timing.iter(P + 'seq')
                    if s.find(P + 'cTn').get('nodeType') == 'mainSeq'][0]
        click_pars = main_ctl.findall(P + 'par')
        for cp in click_pars:
            effs = cp.findall(f'./{P}cTn/{P}childTnLst/{P}par/{P}cTn/{P}childTnLst/{P}par/{P}cTn')
            assert effs[0].get('nodeType') == 'clickEffect'
            assert all(e.get('nodeType') == 'withEffect' for e in effs[1:])

    print(f'Saved & validated {OUT} ({len(prs_chk.slides)} slides) - ALL CHECKS PASSED!')


if __name__ == '__main__':
    main()
