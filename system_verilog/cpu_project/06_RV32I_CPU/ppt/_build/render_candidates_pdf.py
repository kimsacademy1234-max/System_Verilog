# Render all 5 PPTX candidates in ../source/ into ONE unified PDF (Page 1: 5x5 Comparison Sheet + Pages 2-26: Full Slides)
import os
import io
import glob
import math
import html
import pymupdf
from PIL import Image, ImageDraw, ImageFilter
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.abspath(os.path.join(HERE, '..', 'source'))
OUT_PDF = os.path.join(SOURCE_DIR, '00_Design_Candidates_All.pdf')
PREVIEW_PNG = os.path.join(HERE, 'cand_v3_assets', '_overview_v3.png')

# 13.3333 in x 7.5 in in PDF points (72 pt/in)
W_PT, H_PT = 960.0, 540.0

FONT_DIR = '/usr/share/fonts/truetype'
CSS_FONTS = """
@font-face { font-family: 'LatoR'; src: url('lato/Lato-Regular.ttf'); }
@font-face { font-family: 'LatoB'; src: url('lato/Lato-Bold.ttf'); }
@font-face { font-family: 'LatoI'; src: url('lato/Lato-Italic.ttf'); }
@font-face { font-family: 'MonoR'; src: url('dejavu/DejaVuSansMono.ttf'); }
@font-face { font-family: 'MonoB'; src: url('dejavu/DejaVuSansMono-Bold.ttf'); }
@font-face { font-family: 'SerifR'; src: url('dejavu/DejaVuSerif.ttf'); }
@font-face { font-family: 'SerifB'; src: url('dejavu/DejaVuSerif-Bold.ttf'); }
* { margin: 0; padding: 0; box-sizing: border-box; }
"""


def hex_to_rgb01(h):
    h = h.lstrip('#')
    return (int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0)


def hex_to_rgb255(h):
    h = h.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def get_slide_bg(sl):
    bg = sl._element.cSld.find(qn('p:bg'))
    if bg is not None:
        sc = bg.find('.//' + qn('a:srgbClr'))
        if sc is not None:
            return sc.get('val', 'FFFFFF')
    return 'FFFFFF'


def make_gradient_png(w_px, h_px, c1_hex, c2_hex, angle_deg, radius_px=0, is_oval=False):
    """Render smooth 2-stop gradient with rounded-rect/oval alpha mask into PNG bytes."""
    w_px = max(4, int(w_px))
    h_px = max(4, int(h_px))
    c1 = hex_to_rgb255(c1_hex)
    c2 = hex_to_rgb255(c2_hex)
    rad = math.radians(angle_deg)
    dx, dy = math.cos(rad), math.sin(rad)

    im = Image.new('RGBA', (w_px, h_px))
    px = im.load()
    # project corners to normalize t in [0, 1]
    corners = [(0, 0), (w_px - 1, 0), (0, h_px - 1), (w_px - 1, h_px - 1)]
    projs = [x * dx + y * dy for x, y in corners]
    pmin, pmax = min(projs), max(projs)
    span = max(1e-5, pmax - pmin)

    for y in range(h_px):
        ydy = y * dy
        for x in range(w_px):
            t = max(0.0, min(1.0, (x * dx + ydy - pmin) / span))
            r = int(c1[0] + (c2[0] - c1[0]) * t)
            g = int(c1[1] + (c2[1] - c1[1]) * t)
            b = int(c1[2] + (c2[2] - c1[2]) * t)
            px[x, y] = (r, g, b, 255)

    if is_oval or radius_px > 0:
        mask = Image.new('L', (w_px, h_px), 0)
        d = ImageDraw.Draw(mask)
        if is_oval:
            d.ellipse([0, 0, w_px - 1, h_px - 1], fill=255)
        else:
            d.rounded_rectangle([0, 0, w_px - 1, h_px - 1], radius=min(radius_px, min(w_px, h_px) // 2), fill=255)
        im.putalpha(mask)

    buf = io.BytesIO()
    im.save(buf, format='PNG')
    return buf.getvalue()


def make_shadow_png(w_pt, h_pt, radius_pt, blur_pt, dist_pt, color_hex, alpha_pct, is_oval=False):
    """Render genuine soft Gaussian drop shadow into transparent PNG bytes + pad_pt."""
    scale = 2.0
    pad_pt = blur_pt * 1.6 + dist_pt + 4
    W = max(8, int((w_pt + 2 * pad_pt) * scale))
    H = max(8, int((h_pt + 2 * pad_pt) * scale))
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r, g, b = hex_to_rgb255(color_hex)
    a = int(255 * (alpha_pct / 100.0) * 1.35)
    x0 = int(pad_pt * scale)
    y0 = int((pad_pt + dist_pt) * scale)
    x1 = int((pad_pt + w_pt) * scale)
    y1 = int((pad_pt + dist_pt + h_pt) * scale)
    if is_oval:
        d.ellipse([x0, y0, x1, y1], fill=(r, g, b, min(255, a)))
    elif radius_pt > 0:
        d.rounded_rectangle([x0, y0, x1, y1], radius=int(radius_pt * scale), fill=(r, g, b, min(255, a)))
    else:
        d.rectangle([x0, y0, x1, y1], fill=(r, g, b, min(255, a)))
    im = im.filter(ImageFilter.GaussianBlur(radius=max(1.0, blur_pt * scale * 0.45)))
    buf = io.BytesIO()
    im.save(buf, format='PNG')
    return buf.getvalue(), pad_pt


def draw_rounded_rect_path(page, rect, radius_pt, fill_rgb=None, fill_opacity=1.0,
                           stroke_rgb=None, stroke_w=0.0, dash=None, is_oval=False):
    sh = page.new_shape()
    if is_oval:
        sh.draw_oval(rect)
    elif radius_pt > 0.2:
        r = min(radius_pt, min(rect.width, rect.height) / 2.0)
        frac = min(0.5, r / max(1e-3, min(rect.width, rect.height)))
        sh.draw_rect(rect, radius=frac)
    else:
        sh.draw_rect(rect)

    kwargs = {}
    if fill_rgb is not None:
        kwargs['fill'] = fill_rgb
        kwargs['fill_opacity'] = fill_opacity
    if stroke_rgb is not None and stroke_w > 0:
        kwargs['color'] = stroke_rgb
        kwargs['width'] = stroke_w
        if dash:
            kwargs['dashes'] = '[4 3] 0'
    else:
        kwargs['color'] = None
    sh.finish(**kwargs)
    sh.commit()


def font_family_css(font_name, bold, italic):
    fn = (font_name or '').lower()
    if 'consolas' in fn or 'mono' in fn:
        fam = "'MonoB', 'korea-ss'" if bold else "'MonoR', 'korea-ss'"
    elif 'georgia' in fn or 'serif' in fn:
        fam = "'SerifB', 'korea-ss'" if bold else "'SerifR', 'korea-ss'"
    else:
        if bold:
            fam = "'LatoB', 'korea-ss'"
        elif italic:
            fam = "'LatoI', 'korea-ss'"
        else:
            fam = "'LatoR', 'korea-ss'"
    return fam


def render_slide_to_page(sl, page, archive):
    # 1. Background
    bg_hex = get_slide_bg(sl)
    page.draw_rect(pymupdf.Rect(0, 0, W_PT, H_PT), color=None, fill=hex_to_rgb01(bg_hex))

    # 2. Shapes in z-order
    for sh in sl.shapes:
        x = sh.left.inches * 72.0
        y = sh.top.inches * 72.0
        w = sh.width.inches * 72.0
        h = sh.height.inches * 72.0
        rect = pymupdf.Rect(x, y, x + w, y + h)

        # Connector line (shape_type == 9)
        if sh.shape_type == 9:
            spPr = sh._element.find(qn('p:spPr'))
            if spPr is not None:
                ln = spPr.find(qn('a:ln'))
                if ln is not None:
                    sc = ln.find('.//' + qn('a:srgbClr'))
                    if sc is not None:
                        col = hex_to_rgb01(sc.get('val'))
                        sw = int(ln.get('w', '12700')) / 12700.0
                        page.draw_line((x, y), (x + w, y + h), color=col, width=sw)
            continue

        # Picture
        if sh.shape_type == 13:
            blob = sh.image.blob
            cl = sh.crop_left or 0.0
            cr = sh.crop_right or 0.0
            ct = sh.crop_top or 0.0
            cb = sh.crop_bottom or 0.0
            if cl > 0.001 or cr > 0.001 or ct > 0.001 or cb > 0.001:
                im = Image.open(io.BytesIO(blob))
                iw, ih = im.size
                im = im.crop((int(iw * cl), int(ih * ct), int(iw * (1 - cr)), int(ih * (1 - cb))))
                buf = io.BytesIO()
                im.save(buf, format='PNG')
                blob = buf.getvalue()
            page.insert_image(rect, stream=blob, keep_proportion=False)
            continue

        # Autoshape / TextBox
        spPr = sh._element.find(qn('p:spPr'))
        is_oval = False
        radius_pt = 0.0
        if spPr is not None:
            pg = spPr.find(qn('a:prstGeom'))
            if pg is not None:
                prst = pg.get('prst', '')
                if prst == 'ellipse':
                    is_oval = True
                elif prst == 'roundRect':
                    adj = 0.16667
                    av = pg.find('.//' + qn('a:gd'))
                    if av is not None and av.get('fmla', '').startswith('val '):
                        adj = int(av.get('fmla').split()[1]) / 100000.0
                    radius_pt = min(w, h) * adj

        # Shadow
        if spPr is not None:
            shdw = spPr.find('.//' + qn('a:outerShdw'))
            if shdw is not None:
                blur_pt = int(shdw.get('blurRad', '228600')) / 12700.0
                dist_pt = int(shdw.get('dist', '76200')) / 12700.0
                sc = shdw.find(qn('a:srgbClr'))
                scol = sc.get('val', '0F172A') if sc is not None else '0F172A'
                al = sc.find(qn('a:alpha')) if sc is not None else None
                apct = int(al.get('val', '8000')) / 1000.0 if al is not None else 8.0
                s_bytes, pad_pt = make_shadow_png(w, h, radius_pt, blur_pt, dist_pt, scol, apct, is_oval=is_oval)
                s_rect = pymupdf.Rect(x - pad_pt, y - pad_pt, x + w + pad_pt, y + h + pad_pt)
                page.insert_image(s_rect, stream=s_bytes, keep_proportion=False)

        # Fill (gradient or solid)
        fill_rgb, fill_op = None, 1.0
        has_grad = False
        if spPr is not None:
            gf = spPr.find(qn('a:gradFill'))
            if gf is not None:
                gs = gf.findall('.//' + qn('a:gs'))
                if len(gs) >= 2:
                    c1 = gs[0].find(qn('a:srgbClr')).get('val')
                    c2 = gs[-1].find(qn('a:srgbClr')).get('val')
                    lin = gf.find(qn('a:lin'))
                    ang = int(lin.get('ang', '8100000')) / 60000.0 if lin is not None else 135.0
                    g_bytes = make_gradient_png(w * 2, h * 2, c1, c2, ang, radius_px=int(radius_pt * 2), is_oval=is_oval)
                    page.insert_image(rect, stream=g_bytes, keep_proportion=False)
                    has_grad = True
            if not has_grad:
                sf = spPr.find(qn('a:solidFill'))
                if sf is not None:
                    sc = sf.find(qn('a:srgbClr'))
                    if sc is not None:
                        fill_rgb = hex_to_rgb01(sc.get('val'))
                        al = sc.find(qn('a:alpha'))
                        if al is not None:
                            fill_op = int(al.get('val')) / 100000.0

        # Border
        stroke_rgb, stroke_w, dash = None, 0.0, False
        if spPr is not None:
            ln = spPr.find(qn('a:ln'))
            if ln is not None and ln.find(qn('a:noFill')) is None:
                sc = ln.find('.//' + qn('a:srgbClr'))
                if sc is not None:
                    stroke_rgb = hex_to_rgb01(sc.get('val'))
                    stroke_w = int(ln.get('w', '9525')) / 12700.0
                    dash = ln.find(qn('a:prstDash')) is not None

        if fill_rgb is not None or stroke_rgb is not None:
            draw_rounded_rect_path(page, rect, radius_pt, fill_rgb=fill_rgb, fill_opacity=fill_op,
                                   stroke_rgb=stroke_rgb, stroke_w=stroke_w, dash=dash, is_oval=is_oval)

        # Text
        if sh.has_text_frame and sh.text_frame.text.strip():
            tf = sh.text_frame
            ml = (tf.margin_left.inches * 72.0) if tf.margin_left is not None else 0.0
            mr = (tf.margin_right.inches * 72.0) if tf.margin_right is not None else 0.0
            mt = (tf.margin_top.inches * 72.0) if tf.margin_top is not None else 0.0
            mb = (tf.margin_bottom.inches * 72.0) if tf.margin_bottom is not None else 0.0
            trect = pymupdf.Rect(x + ml, y + mt, max(x + ml + 4, x + w - mr), max(y + mt + 4, y + h - mb))

            valign = 'middle'
            if tf.vertical_anchor == MSO_ANCHOR.TOP:
                valign = 'top'
            elif tf.vertical_anchor == MSO_ANCHOR.BOTTOM:
                valign = 'bottom'

            p_htmls = []
            for p in tf.paragraphs:
                al_map = {PP_ALIGN.CENTER: 'center', PP_ALIGN.RIGHT: 'right', PP_ALIGN.LEFT: 'left'}
                talign = al_map.get(p.alignment, 'left')
                lsp = f'line-height:{p.line_spacing:.2f};' if isinstance(p.line_spacing, float) else 'line-height:1.18;'
                runs_h = []
                for r in p.runs:
                    txt = html.escape(r.text).replace('\n', '<br/>').replace('\u00A0', '&nbsp;')
                    sz = r.font.size.pt if r.font.size else 12.0
                    # Scale slightly (0.94) so Droid Sans Fallback / Lato matches Malgun Gothic metrics cleanly without wrapping
                    sz_r = sz * 0.94
                    bold = bool(r.font.bold)
                    ital = bool(r.font.italic)
                    col_h = '111111'
                    try:
                        if r.font.color and r.font.color.rgb:
                            col_h = str(r.font.color.rgb)
                    except Exception:
                        pass
                    fam = font_family_css(r.font.name, bold, ital)
                    fw = '700' if bold else '400'
                    fs = 'italic' if ital else 'normal'
                    # Check letter spacing
                    rPr = r._r.find(qn('a:rPr'))
                    spc_css = ''
                    if rPr is not None and rPr.get('spc'):
                        spc_pt = int(rPr.get('spc')) / 100.0 * 0.65
                        spc_css = f'letter-spacing:{spc_pt:.2f}pt;'
                    runs_h.append(
                        f'<span style="font-family:{fam};font-size:{sz_r:.2f}pt;font-weight:{fw};'
                        f'font-style:{fs};color:#{col_h};{spc_css}">{txt}</span>'
                    )
                p_htmls.append(f'<div style="text-align:{talign};{lsp}width:100%;">{"".join(runs_h)}</div>')

            body_html = "".join(p_htmls)
            raw_txt = tf.text.strip()
            max_sz = max((r.font.size.pt * 0.94 if r.font.size else 11.0)
                         for p in tf.paragraphs for r in p.runs) if any(p.runs for p in tf.paragraphs) else 11.0
            n_explicit = len(tf.paragraphs) + sum(p.text.count('\n') for p in tf.paragraphs)
            # Estimate wrapped lines accurately for vertical centering
            est_lines = n_explicit
            if tf.word_wrap and trect.width > 10 and n_explicit == 1:
                # Korean char ~1.0*sz, ASCII ~0.58*sz
                est_w = sum(max_sz * (1.0 if ord(c) > 127 else 0.58) for c in raw_txt)
                est_lines = max(1, int(math.ceil(est_w / max(10.0, trect.width))))

            est_h = est_lines * max_sz * 1.20
            if valign == 'middle' and est_h < trect.height:
                dy = max(0.0, (trect.height - est_h) / 2.0)
                trect = pymupdf.Rect(trect.x0, trect.y0 + dy, trect.x1, trect.y1 + 6)
            elif valign == 'bottom' and est_h < trect.height:
                dy = max(0.0, trect.height - est_h)
                trect = pymupdf.Rect(trect.x0, trect.y0 + dy, trect.x1, trect.y1 + 6)

            if not tf.word_wrap:
                trect = pymupdf.Rect(trect.x0, trect.y0, min(W_PT, trect.x1 + 24), trect.y1 + 4)
            else:
                trect = pymupdf.Rect(trect.x0, trect.y0, min(W_PT, trect.x1 + 4), trect.y1 + 4)

            page.insert_htmlbox(trect, body_html, css=CSS_FONTS, archive=archive, scale_low=0.85)


def main():
    files = sorted(glob.glob(os.path.join(SOURCE_DIR, '*.pptx')))
    assert len(files) == 5, f'Expected 5 candidate pptx files, found {len(files)}'

    archive = pymupdf.Archive(FONT_DIR)
    # First render all 25 individual slides into a temp document
    slides_doc = pymupdf.open()
    meta_rows = []

    labels = [
        ('01', 'Toss Clean Tech',      '중앙 히어로 · 하단 3D 칩 & 토스 블루'),
        ('02', 'Cyber Blueprint Dark', '딥 로열 블루프린트 · 시안/골드 회로'),
        ('03', 'Bold Poster Noir',     '매트 블랙 & 애시드 라임 · 볼드 포스터'),
        ('04', 'Soft Organic Minimal', '파노라마 실크 배너 · 세이지 & 클레이'),
        ('05', 'Academic Executive',   '옥스퍼드 네이비 배너 · 크림슨 아카데믹'),
    ]

    for idx_f, fpath in enumerate(files):
        prs = Presentation(fpath)
        start_p = len(slides_doc)
        for sl in prs.slides:
            pg = slides_doc.new_page(width=W_PT, height=H_PT)
            render_slide_to_page(sl, pg, archive)
        meta_rows.append((labels[idx_f], start_p, len(prs.slides)))
        print(f'Rendered {os.path.basename(fpath)} ({len(prs.slides)} slides)')

    # Build Final Unified PDF:
    # Page 1 = Clean 1-Page Visual Comparison Board (5 candidates x 5 slides)
    # Pages 2..26 = Full-resolution 16:9 slides of all 5 candidates
    out = pymupdf.open()
    board = out.new_page(width=W_PT, height=H_PT)
    board.draw_rect(pymupdf.Rect(0, 0, W_PT, H_PT), color=None, fill=hex_to_rgb01('F8F9FB'))

    # Board Header
    board.insert_htmlbox(
        pymupdf.Rect(28, 14, 932, 46),
        '<div style="font-family:\'LatoB\',\'korea-ss\';font-size:15pt;font-weight:700;color:#0F172A;">'
        'RV32I Single-Cycle CPU &nbsp;·&nbsp; <span style="color:#0038FF;">디자인 후보군 5종 한눈에 비교</span>'
        '<span style="font-family:\'LatoR\',\'korea-ss\';font-size:9pt;font-weight:400;color:#64748B;">'
        ' &nbsp;&nbsp;|&nbsp;&nbsp; 아래 2 ~ 26페이지에서 각 후보의 전체 슬라이드를 원본 크기로 확인하실 수 있습니다</span></div>',
        css=CSS_FONTS, archive=archive
    )
    # Column headers
    col_names = ['1. 표지 (Cover)', '2. 목차 (Agenda)', '3. CPU 스펙', '4. R-Type 데이터패스', '5. R-Type 경계값 파형']
    left_lbl_w = 152.0
    gap_x = 10.0
    thumb_w = (W_PT - 28 - left_lbl_w - 28 - gap_x * 4) / 5.0
    thumb_h = thumb_w * (9.0 / 16.0)
    for ci, cname in enumerate(col_names):
        tx = 28 + left_lbl_w + ci * (thumb_w + gap_x)
        board.insert_htmlbox(
            pymupdf.Rect(tx, 44, tx + thumb_w, 58),
            f'<div style="text-align:center;font-family:\'LatoB\',\'korea-ss\';font-size:7.5pt;color:#475569;">{cname}</div>',
            css=CSS_FONTS, archive=archive
        )

    # Append all 25 full-size slides FIRST so clickable links can jump to Pages 2..26!
    out.insert_pdf(slides_doc)
    board = out[0]

    # 5 rows of thumbnails (rendered straight from slides_doc via vector show_pdf_page!)
    row_y0 = 62.0
    row_step = (H_PT - row_y0 - 16.0) / 5.0
    for r_i, ((num, name, desc), start_p, cnt) in enumerate(meta_rows):
        ry = row_y0 + r_i * row_step
        # Row label card
        board.insert_htmlbox(
            pymupdf.Rect(28, ry + 6, 28 + left_lbl_w - 10, ry + thumb_h),
            f'<div style="font-family:\'MonoB\';font-size:8pt;color:#0038FF;font-weight:700;">OPTION {num}</div>'
            f'<div style="font-family:\'LatoB\';font-size:10.5pt;color:#0F172A;font-weight:700;margin-top:2pt;">{name}</div>'
            f'<div style="font-family:\'korea-ss\';font-size:7.5pt;color:#64748B;margin-top:3pt;line-height:1.25;">{desc}</div>',
            css=CSS_FONTS, archive=archive
        )
        for ci in range(cnt):
            tx = 28 + left_lbl_w + ci * (thumb_w + gap_x)
            tr = pymupdf.Rect(tx, ry + 4, tx + thumb_w, ry + 4 + thumb_h)
            board.show_pdf_page(tr, slides_doc, start_p + ci)
            board.draw_rect(tr, color=hex_to_rgb01('CBD5E1'), width=0.6)
            # Clickable internal jump link to the full-size slide!
            board.insert_link({'kind': pymupdf.LINK_GOTO, 'from': tr, 'page': 1 + start_p + ci})
        if r_i < 4:
            board.draw_line((28, ry + row_step - 3), (W_PT - 28, ry + row_step - 3), color=hex_to_rgb01('E2E8F0'), width=0.5)

    try:
        out.subset_fonts()
    except Exception:
        pass
    out.save(OUT_PDF, deflate=True, garbage=3)
    print(f'Saved unified PDF: {OUT_PDF} ({len(out)} pages, {os.path.getsize(OUT_PDF)//1024} KB)')

    # Also save Page 1 contact sheet + sample covers & content slides for self-inspection
    pix = out[0].get_pixmap(dpi=160)
    pix.save(PREVIEW_PNG)
    for pi in (1, 6, 11, 16, 21, 3, 14):
        out[pi].get_pixmap(dpi=120).save(os.path.join(HERE, 'cand_v3_assets', f'_chk_v3_p{pi}.png'))
    out.close()
    slides_doc.close()


if __name__ == '__main__':
    main()
