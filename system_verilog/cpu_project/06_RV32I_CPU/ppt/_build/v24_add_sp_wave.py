# Integrate user's 그림 59 (ra / sp / s0 waveform, 0~4620ns) cleanly into Slide 63 of draft_slide11_v24.pptx
# Pixel-for-pixel time-axis aligned directly above MAIN STACK (Picture 1), spanning all 6 phase bands seamlessly.
import os
import zipfile
import numpy as np
from PIL import Image
from lxml import etree
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

PATH = '/home/yns2027/System_Verilog/system_verilog/cpu_project/06_RV32I_CPU/ppt/draft_slide11_v24.pptx'
WORK = '/home/yns2027/System_Verilog/system_verilog/cpu_project/06_RV32I_CPU/ppt/_build/s63_inspect'
os.makedirs(WORK, exist_ok=True)
REG_IMG = os.path.join(WORK, 'reg_ra_sp_s0.png')

FONT_KR = 'Noto Sans KR'
FONT_MONO = 'Consolas'


def rgb(h):
    return RGBColor.from_string(h)


def build_reg_strip_image(pic68_blob):
    """Extract ONLY ra(row2), sp(row3), s0(row9) from 그림 59, aligned pixel-for-pixel to Picture 1 (W=2522)."""
    tmp = os.path.join(WORK, 'raw_68.png')
    with open(tmp, 'wb') as f:
        f.write(pic68_blob)
    im = np.array(Image.open(tmp).convert('RGB'))
    # Shift 2 px left so divider (x=447) matches Picture 1 divider (x=445), width = 2522
    shifted = im[:, 2:2 + 2522, :]
    # Slice exact 30-px rows for ra (y=59..89), sp (y=88..118), s0 (y=266..296)
    r_ra = shifted[59:89, :, :].copy()
    r_sp = shifted[88:118, :, :].copy()
    r_s0 = shifted[266:296, :, :].copy()
    # Clean left label pane (x < 395) to solid black so native PPT labels sit cleanly without cyan highlight
    for row in (r_ra, r_sp, r_s0):
        row[:, :395, :] = 0
    # Add 2px subtle separator between rows -> total height = 94 px
    sep = np.full((2, 2522, 3), 38, dtype=np.uint8)
    sep[:, :395, :] = 0
    out = np.vstack([r_ra, sep, r_sp, sep, r_s0])
    Image.fromarray(out).save(REG_IMG)
    return out.shape  # (H, W, 3)


def add_box(sl, x, y, w, h, lines, *, fill=None, line=None, lw=0.75, align='c', font=FONT_MONO, size=9, bold=True, color='FFFFFF', margin=0.02):
    sp = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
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
    for side in ('left', 'right', 'top', 'bottom'):
        setattr(tf, 'margin_' + side, Inches(margin))
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for i, txt in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[align]
        r = p.add_run()
        r.text = txt
        r.font.name = font
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = rgb(color)
        rPr = r._r.get_or_add_rPr()
        ea = rPr.find(qn('a:ea'))
        if ea is None:
            ea = etree.SubElement(rPr, qn('a:ea'))
        ea.set('typeface', FONT_KR if font == FONT_MONO else font)
    return sp


def main():
    prs = Presentation(PATH)
    sl = prs.slides[62]  # Slide 63 (0-based 62)

    # Locate Picture 1 and 그림 59
    pic1 = None
    pic59 = None
    for sh in sl.shapes:
        if sh.name == 'Picture 1':
            pic1 = sh
        elif sh.name == '그림 59':
            pic59 = sh
    assert pic1 is not None, 'Picture 1 not found on S63'
    assert pic59 is not None, '그림 59 not found on S63 (already processed?)'

    # 1. Compose clean 3-row REG strip image aligned pixel-for-pixel to Picture 1
    build_reg_strip_image(pic59.image.blob)

    # 2. Remove raw off-slide 그림 59
    spTree = sl.shapes._spTree
    spTree.remove(pic59._element)

    # 3. Shift Picture 1 + all its overlays down by DY = +0.62" (from y=1.58..6.30 -> y=2.20..6.92)
    #    Extend the 6 vertical phase highlight bands (Rectangle 18..23) to cover y=1.54..6.92 (h=5.38")
    #    Tighten bottom summary strip (y=6.46, h=0.62 -> y=6.98, h=0.46)
    DY = Inches(0.62)
    phase_band_names = {f'Rectangle {k}' for k in range(18, 24)}
    bottom_strip_names = {'Rectangle 47', 'Rectangle 49', 'Rectangle 51', 'Rectangle 53', 'Rectangle 55', 'Rectangle 57'}
    phase_bar_names = {'Rectangle 46', 'Rounded Rectangle 48', 'Rounded Rectangle 50',
                       'Rounded Rectangle 52', 'Rounded Rectangle 54', 'Rounded Rectangle 56', 'Rounded Rectangle 58'}

    for sh in sl.shapes:
        nm = sh.name
        if nm.startswith('!!nav'):
            continue
        if nm == 'Rectangle 43':
            # Update subtitle to mention REGISTER · MAIN STACK
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if 'MAIN STACK 파형' in r.text:
                        r.text = r.text.replace('MAIN STACK 파형', 'REGISTER · MAIN STACK 파형')
            continue
        if nm == 'Rectangle 44':
            # Update conclusion to mention sp · s0 stack pointer movement too
            runs = sh.text_frame.paragraphs[0].runs
            if len(runs) >= 2:
                runs[1].text = 'swap 4번으로 {5,3,1,2,4} → {5,4,3,2,1} 정렬 완료, sp · s0 프레임 이동과 main 복귀 후 lui 저장 확인'
            continue
        if nm in phase_bar_names:
            sh.top = Inches(1.19)
            sh.height = Inches(0.28)
            continue
        if nm in phase_band_names:
            sh.top = Inches(1.52)
            sh.height = Inches(5.40)
            continue
        if nm in bottom_strip_names:
            sh.top = Inches(6.98)
            sh.height = Inches(0.46)
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if r.font.size and r.font.size.pt > 10.5:
                        r.font.size = Pt(10.5)
            continue
        # Shift everything else in waveform region (y >= 1.55 and y < 6.40) down by +0.62"
        if 1.55 <= sh.top.inches < 6.40:
            sh.top = int(sh.top + DY)

    # 4. Insert the 3-row REG waveform strip at (0.35, 1.52, w=12.08, h=0.64) directly above Picture 1
    #    Place it right BEFORE Rectangle 18 (first phase band) so phase bands tint it too!
    reg_pic = sl.shapes.add_picture(REG_IMG, Inches(0.35), Inches(1.52), width=Inches(12.08), height=Inches(0.64))
    reg_pic.name = 'REG_strip_ra_sp_s0'

    # Move reg_pic directly after Picture 1 in z-order (so it sits UNDER the semi-transparent phase bands!)
    pic1_idx = list(spTree).index(pic1._element)
    spTree.remove(reg_pic._element)
    spTree.insert(pic1_idx + 1, reg_pic._element)

    # 5. Add crisp left group badge + row labels matching stack_MAIN & M[208..236]
    #    Left group badge: REG / FILE (0.05, 1.52, 0.92 x 0.64)
    lbl_grp = add_box(sl, 0.05, 1.52, 0.92, 0.64, ['REG', 'FILE'], fill='161616', font=FONT_KR, size=9, bold=True, color='FFFFFF', margin=0.01)
    lbl_grp.name = 'reg_FILE_badge'

    row_specs = [
        ('ra (x1)', '333333'),
        ('sp (x2)', 'DC2626'),
        ('s0 (x8)', '2563EB'),
    ]
    rh = 0.64 / 3.0
    for idx_r, (lab, col) in enumerate(row_specs):
        ry = 1.52 + idx_r * rh
        sp = add_box(sl, 0.97, ry, 0.81, rh - 0.008, [lab], fill=col, font=FONT_MONO, size=8.5, bold=True, color='FFFFFF', margin=0.01)
        sp.name = f'reg_lbl_{idx_r}'

    prs.save(PATH)

    # Validate XML integrity
    with zipfile.ZipFile(PATH) as z:
        for n in z.namelist():
            if n.endswith('.xml') or n.endswith('.rels'):
                etree.fromstring(z.read(n))

    print(f'Successfully integrated ra/sp/s0 waveform onto Slide 63 of {PATH}!')


if __name__ == '__main__':
    main()
