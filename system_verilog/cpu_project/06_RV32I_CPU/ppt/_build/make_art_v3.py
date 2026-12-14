# Copy 01 & 02 curated visuals + synthesize 3 museum-grade procedural graphic art backdrops (03, 04, 05)
import os
import math
import shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ART_DIR = '/home/yns2027/.gemini/antigravity-cli/brain/264bc2a3-cd95-438d-8fba-f8e7b4c30b8e'
OUT_DIR = '/home/yns2027/System_Verilog/system_verilog/cpu_project/06_RV32I_CPU/ppt/_build/cand_v3_assets'
os.makedirs(OUT_DIR, exist_ok=True)

shutil.copy2(os.path.join(ART_DIR, '01_toss_stage_1797167116775.jpg'), os.path.join(OUT_DIR, '01_toss.jpg'))
shutil.copy2(os.path.join(ART_DIR, '02_blueprint_dark_v2_1797167122684.jpg'), os.path.join(OUT_DIR, '02_blueprint.jpg'))


def make_03_noir_lime():
    """Figma Config / Nothing Tech kinetic graphic poster art: Deep Matte Graphite + Crisp Acid Lime Geometry + Micro Dot Grid."""
    W, H = 1920, 1080
    # Base matte carbon with subtle cool top-right studio falloff
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    xn, yn = x / W, y / H
    base = np.zeros((H, W, 3), dtype=np.float32)
    base[:, :, 0] = 17 + 8 * (1 - yn)
    base[:, :, 1] = 17 + 9 * (1 - yn)
    base[:, :, 2] = 20 + 10 * (1 - yn)

    # Subtle ambient lime glow on far bottom-right
    d2 = ((xn - 0.88) ** 2) / 0.14 + ((yn - 0.78) ** 2) / 0.22
    glow = np.exp(-d2 * 1.4)
    base[:, :, 0] += glow * 52
    base[:, :, 1] += glow * 70
    base[:, :, 2] += glow * 6

    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')

    # Subtle precision dot-matrix grid on right half (Nothing Tech signature!)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    for gx in range(1060, 1880, 28):
        for gy in range(60, 1020, 28):
            dist = math.hypot((gx - 1540) / 520.0, (gy - 540) / 480.0)
            if dist < 1.05:
                a = int(max(0, (1.05 - dist) * 65))
                dr.ellipse([gx - 2, gy - 2, gx + 2, gy + 2], fill=(255, 255, 255, a))

    # Crisp diagonal Swiss kinetic bars on right edge (Acid Lime #C8FF00 + Frosted Dark Graphite)
    dr.polygon([(1420, 0), (1920, 0), (1920, 1080), (1210, 1080)], fill=(24, 26, 30, 190))
    # Sharp Acid Lime accent diagonal beam
    dr.polygon([(1412, 0), (1446, 0), (1236, 1080), (1202, 1080)], fill=(200, 255, 0, 255))
    # Subtle parallel white hairlines
    dr.line([(1468, 0), (1258, 1080)], fill=(255, 255, 255, 45), width=2)
    dr.line([(1680, 0), (1470, 1080)], fill=(200, 255, 0, 90), width=2)

    # Geometric stepped signal bars (abstract CPU clock/bus rhythm on right dark plane)
    bars = [(1490, 260, 280, 34, (200, 255, 0, 230)),
            (1450, 322, 360, 34, (255, 255, 255, 32)),
            (1530, 384, 240, 34, (255, 255, 255, 22)),
            (1410, 446, 390, 34, (200, 255, 0, 120)),
            (1480, 508, 300, 34, (255, 255, 255, 30)),
            (1380, 570, 440, 34, (200, 255, 0, 255)),
            (1440, 632, 310, 34, (255, 255, 255, 24)),
            (1510, 694, 220, 34, (200, 255, 0, 80))]
    for bx, by, bw, bh, bc in bars:
        dr.rounded_rectangle([bx, by, bx + bw, by + bh], radius=6, fill=bc)

    out = Image.alpha_composite(im, ov).convert('RGB')
    out.save(os.path.join(OUT_DIR, '03_noir_lime.jpg'), quality=95)


def make_04_organic_banner():
    """Canva / MiriCanvas Bestseller Panoramic Organic Silk Mesh + Bauhaus Arch Banner (Warm Cream, Sage, Terracotta)."""
    W, H = 1920, 720
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    xn, yn = x / W, y / H

    # Smooth multi-center organic pastel silk mesh (Canva Pro signature!)
    c_bg = np.array([247, 242, 232], dtype=np.float32)  # warm sand linen
    img = np.ones((H, W, 3), dtype=np.float32) * c_bg

    blobs = [
        (0.18, 0.45, 0.16, 0.35, np.array([61, 107, 89]),   0.42),  # Sage green
        (0.52, 0.30, 0.18, 0.42, np.array([218, 174, 134]), 0.45),  # Warm apricot sand
        (0.82, 0.58, 0.15, 0.36, np.array([201, 106, 75]),  0.46),  # Terracotta clay
        (0.36, 0.78, 0.20, 0.30, np.array([143, 173, 158]), 0.35),  # Soft eucalyptus
        (0.70, 0.18, 0.14, 0.32, np.array([242, 220, 194]), 0.55),  # Sunlit cream
    ]
    for cx, cy, sx, sy, col, strength in blobs:
        w = np.exp(-(((xn - cx) ** 2) / sx + ((yn - cy) ** 2) / sy)) * strength
        img = img * (1 - w[:, :, None]) + col[None, None, :] * w[:, :, None]

    # Subtle tactile paper grain (authentic MiriCanvas/Kinfolk warmth)
    rng = np.random.default_rng(42)
    noise = rng.normal(0, 2.2, (H, W, 1)).astype(np.float32)
    img = np.clip(img + noise, 0, 255).astype(np.uint8)
    im = Image.fromarray(img, 'RGB').convert('RGBA')

    # Crisp minimal Bauhaus architectural line-art + geometric sun/arch motif overlay
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    # Soft translucent cream arch left-center
    dr.rounded_rectangle([140, 120, 520, 820], radius=190, fill=(255, 252, 246, 135))
    # Concentric crisp fine architectural circles right-center
    dr.ellipse([1160, 110, 1660, 610], outline=(255, 252, 246, 175), width=3)
    dr.ellipse([1230, 180, 1590, 540], outline=(61, 107, 89, 95), width=2)
    # Warm terracotta solid disc accent
    dr.ellipse([1355, 305, 1465, 415], fill=(201, 106, 75, 220))
    # Fine balanced horizon hairlines
    dr.line([(0, 360), (1920, 360)], fill=(255, 252, 246, 110), width=2)
    dr.line([(960, 0), (960, 720)], fill=(255, 252, 246, 95), width=2)
    # Subtle sage geometric step bars center-left
    for i in range(4):
        dr.rounded_rectangle([620 + i * 70, 220 + i * 42, 620 + i * 70 + 210, 242 + i * 42],
                             radius=11, fill=(61, 107, 89, 145 - i * 22))

    out = Image.alpha_composite(im, ov).convert('RGB')
    out.save(os.path.join(OUT_DIR, '04_organic_banner.jpg'), quality=95)


def make_05_oxford_banner():
    """MIT / Stanford / IEEE Executive Oxford Navy Architectural Light-Plane Banner."""
    W, H = 1920, 660
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    xn, yn = x / W, y / H

    # Deep dignified Oxford Navy gradient (#0D1B30 -> #162B4D)
    base = np.zeros((H, W, 3), dtype=np.float32)
    base[:, :, 0] = 13 + 12 * xn + 4 * (1 - yn)
    base[:, :, 1] = 27 + 20 * xn + 8 * (1 - yn)
    base[:, :, 2] = 48 + 34 * xn + 12 * (1 - yn)

    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    # Subtle architectural diagonal glass refraction planes on right 40%
    dr.polygon([(1220, 0), (1540, 0), (1320, H), (1000, H)], fill=(255, 255, 255, 11))
    dr.polygon([(1440, 0), (1760, 0), (1540, H), (1220, H)], fill=(255, 255, 255, 16))
    dr.polygon([(1650, 0), (1920, 0), (1920, H), (1430, H)], fill=(147, 197, 253, 18))

    # Ultra-fine architectural grid lines on right
    for gx in range(1180, 1920, 64):
        dr.line([(gx, 0), (gx, H)], fill=(255, 255, 255, 16), width=1)
    for gy in range(60, H, 64):
        dr.line([(1140, gy), (1920, gy)], fill=(255, 255, 255, 16), width=1)

    # Diagonal silver hairline highlight
    dr.line([(1220, 0), (1000, H)], fill=(186, 214, 247, 55), width=2)
    dr.line([(1440, 0), (1220, H)], fill=(186, 214, 247, 70), width=2)
    # Crisp Crimson micro-line accent top-right
    dr.rectangle([1680, 56, 1840, 62], fill=(200, 30, 30, 240))

    out = Image.alpha_composite(im, ov).convert('RGB')
    out.save(os.path.join(OUT_DIR, '05_oxford_banner.jpg'), quality=95)


if __name__ == '__main__':
    make_03_noir_lime()
    make_04_organic_banner()
    make_05_oxford_banner()
    print('All 5 v3 visual assets ready in', OUT_DIR)
