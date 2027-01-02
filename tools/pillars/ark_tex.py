#!/usr/bin/env python3
"""Textures for tools/pillars/ark.py (drawn in code, $0): an NFL field at 10 px per foot (360 x 160 ft incl. end zones;
NFL Rule 1) and a plain 4-story facade. usage: python3 tools/pillars/ark_tex.py OUTDIR"""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
PX = 10                                        # px per foot
W, H = 360 * PX, 160 * PX
rng = np.random.default_rng(5)

# ---- field -------------------------------------------------------------------------------------------------------
base = np.zeros((H, W, 3), np.float32)
g1, g2, ez = np.array([62, 120, 52]), np.array([54, 108, 46]), np.array([44, 92, 40])
for x0 in range(30 * PX, 330 * PX, 15 * PX):                     # 5-yard mowing stripes between the goal lines
    base[:, x0:x0 + 15 * PX] = g1 if ((x0 - 30 * PX) // (15 * PX)) % 2 == 0 else g2
base[:, :30 * PX] = ez; base[:, 330 * PX:] = ez                  # end zones
base += rng.normal(0, 4, (H, W, 1)).astype(np.float32)            # grass grain
im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
d = ImageDraw.Draw(im); WH = (238, 238, 230); lw = 5
d.rectangle([0, 0, W - 1, H - 1], outline=WH, width=8)            # boundary
for yd in range(0, 101, 5):                                       # goal lines + every 5 yards
    x = 30 * PX + yd * 3 * PX
    d.line([(x, 0), (x, H)], fill=WH, width=lw + (3 if yd in (0, 100) else 0))
hash_y = (int(70.75 * PX), int((160 - 70.75) * PX))               # inbound lines 70 ft 9 in from each sideline
for yd in range(1, 100):
    x = 30 * PX + yd * 3 * PX
    for y in (int(0.67 * PX), H - int(0.67 * PX) - 2 * PX) + hash_y:
        d.line([(x, y), (x, y + 2 * PX)], fill=WH, width=4)
f = ImageFont.truetype(str(ROOT / "assets/fonts/NunitoBlack-static.ttf"), 6 * PX)
for yd in range(10, 100, 10):
    n = str(50 - abs(50 - yd)); x = 30 * PX + yd * 3 * PX
    for y, rot in ((H - 12 * PX, 0), (12 * PX, 180)):            # numbers 12 ft in from each sideline, facing it
        t = Image.new("RGBA", (16 * PX, 8 * PX), (0, 0, 0, 0)); ImageDraw.Draw(t).text((8 * PX, 4 * PX), n, font=f, fill=WH + (255,), anchor="mm")
        t = t.rotate(rot); im.paste(t, (x - 8 * PX, y - 4 * PX), t)
im.save(out / "field.jpg", quality=92)

# ---- 4-story facade (one face; 60 x 44 ft at 10 px/ft) -----------------------------------------------------------
fw, fh = 60 * PX, 44 * PX
fa = Image.new("RGB", (fw, fh), (196, 178, 150)); d = ImageDraw.Draw(fa)
for k in range(4):                                                # 4 stories of 11 ft
    y0 = fh - (k + 1) * 11 * PX
    d.rectangle([0, y0, fw, y0 + 8], fill=(160, 140, 112))       # floor band
    for i in range(6):
        x0 = 4 * PX + i * 9.4 * PX
        lit = rng.random() < 0.45
        d.rectangle([x0, y0 + 3 * PX, x0 + 5 * PX, y0 + 8.5 * PX], fill=(255, 214, 150) if lit else (52, 60, 78))
        d.rectangle([x0, y0 + 3 * PX, x0 + 5 * PX, y0 + 8.5 * PX], outline=(120, 104, 84), width=6)
d.rectangle([0, 0, fw, 12], fill=(140, 122, 98))
fa.save(out / "facade.jpg", quality=92)
print("textures ->", out)
