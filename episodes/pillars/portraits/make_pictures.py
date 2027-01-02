#!/usr/bin/env python3
"""Pictures for the pillar Shorts ($0 to re-run: crops only, no new generation).
Writes episodes/pillars/portraits/<Name>.png (640x640) from the raw 1024x1024 images in raw/ (generated 2026-12-13,
see the episodes' sources.md), plus ModernRecord.png: a plain navy plaque for Jeanne Calment (a real modern person:
no face, no generated likeness). Portraits reused from race001 are read from episodes/race001/portraits/ directly."""
import pathlib
from PIL import Image, ImageDraw, ImageFont

R = pathlib.Path(__file__).resolve().parents[3]; HERE = pathlib.Path(__file__).resolve().parent
FONTS = R / "assets/fonts"
SIZE = 640
CROP = {  # name: (centre x, centre y, square side) in the raw 1024x1024 image, picked by eye (face slightly above centre)
    "Methuselah": (512, 400, 860), "Shem": (512, 420, 800), "Lamech": (512, 400, 820),
    "Rehoboam": (512, 470, 820), "Jehoshaphat": (512, 470, 820), "Josiah": (512, 440, 860),
    "Asa": (512, 440, 820), "Uzziah": (512, 440, 820), "KingManasseh": (512, 440, 820),
    "Goliath": (512, 470, 900), "OgsBed": (512, 512, 1024), "Cherubim": (512, 512, 1024), "MostHolyPlace": (512, 512, 1024),
    "SolomonsTemple": (512, 512, 1024), "HamansGallows": (512, 512, 1024), "GoldenImage": (512, 512, 1024),
}


def crop(name, cx, cy, s):
    im = Image.open(HERE / "raw" / f"{name}.png").convert("RGB"); W, H = im.size
    l = min(max(cx - s // 2, 0), W - s); t = min(max(cy - s // 2, 0), H - s)
    im.crop((l, t, l + s, t + s)).resize((SIZE, SIZE), Image.LANCZOS).save(HERE / f"{name}.png")


def plaque():
    S = 2; n = SIZE * S; im = Image.new("RGB", (n, n), (16, 23, 51)); d = ImageDraw.Draw(im)
    gold, cream = (242, 193, 78), (251, 243, 228)
    for k in range(n):   # soft vertical sheen
        a = 1 - abs(k / n - 0.4) * 0.5; d.line([(0, k), (n, k)], fill=tuple(int(c * a) for c in (22, 32, 70)))
    d.rectangle([18 * S, 18 * S, n - 18 * S, n - 18 * S], outline=gold, width=5 * S)
    cx, cy, r = n // 2, 210 * S, 105 * S   # simple globe: circle, equator, two meridians, two parallels
    w = 7 * S
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=gold, width=w)
    d.line([(cx - r, cy), (cx + r, cy)], fill=gold, width=w)
    d.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r], outline=gold, width=w)
    d.line([(cx, cy - r), (cx, cy + r)], fill=gold, width=w)
    for dy in (-0.55, 0.55):
        hw = r * (1 - dy * dy) ** 0.5; d.line([(cx - hw, cy + dy * r), (cx + hw, cy + dy * r)], fill=gold, width=w)
    f1 = ImageFont.truetype(str(FONTS / "NunitoBlack-static.ttf"), 92 * S)
    f2 = ImageFont.truetype(str(FONTS / "NunitoBlack-static.ttf"), 46 * S)
    d.text((cx, 410 * S), "MODERN", font=f1, fill=cream, anchor="mm")
    d.text((cx, 500 * S), "RECORD", font=f1, fill=cream, anchor="mm")
    d.text((cx, 578 * S), "1875–1997", font=f2, fill=gold, anchor="mm")
    im.resize((SIZE, SIZE), Image.LANCZOS).save(HERE / "ModernRecord.png")


if __name__ == "__main__":
    for k, v in CROP.items():
        if (HERE / "raw" / f"{k}.png").exists(): crop(k, *v); print("crop", k)
    plaque(); print("plaque ModernRecord.png")
