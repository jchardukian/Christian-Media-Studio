#!/usr/bin/env python3
"""race006: code-drawn tribal standards, one per tribe, used by the renderer in place of portraits ($0, no AI images).
Numbers 2:2: "The children of Israel shall encamp every man by his own standard, with the banners of their fathers' houses."
The text gives no colours or symbols for the banners, so each one is the tribe's bar colour (a design choice, not a claim)
with the tribe's initial in polished gold: a swallow-tailed banner on a gold crossbar and pole, on the same jewel ground and
gold ring as race003's emblems.
usage: python3 tools/race/tribe_banners.py episodes/race006/entities.json episodes/race006/portraits
"""
import json, math, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import race as R


def banner(name, accent, d=512):
    K = 3; D = d * K
    yy, xx = np.mgrid[0:D, 0:D]
    bg = R._jewel_ground(D, accent, xx, yy)
    bg.alpha_composite(R.radial(D, (255, 225, 160, 255), 70, 1.8))
    # cloth: a swallow-tailed banner hanging from a crossbar, with soft vertical folds
    x0, x1, y0, y1, notch = D * 0.29, D * 0.71, D * 0.25, D * 0.80, D * 0.11
    cloth = Image.new("L", (D, D), 0)
    ImageDraw.Draw(cloth).polygon([(x0, y0), (x1, y0), (x1, y1), ((x0 + x1) / 2, y1 - notch), (x0, y1)], fill=255)
    c = np.array(R.rgb(accent)[:3], float)
    fold = 0.80 + 0.20 * np.sin((xx - x0) / (x1 - x0) * math.pi * 3.0) ** 2           # three soft folds
    shade = 1.15 - 0.45 * np.clip((yy - y0) / (y1 - y0), 0, 1)                          # lighter at the top
    col = np.clip(c[None, None, :] * (fold * shade)[..., None] * 0.74 + 6, 0, 255).astype(np.uint8)
    sh = cloth.filter(ImageFilter.GaussianBlur(D * 0.02)).point(lambda p: int(p * 0.7))
    bg.paste((6, 3, 2), (int(D * 0.02), int(D * 0.03)), sh)
    bg.paste(Image.fromarray(col, "RGB"), (0, 0), cloth.filter(ImageFilter.GaussianBlur(K * 0.5)))
    # gold trim (inset outline of the cloth), crossbar with end knobs, pole top finial
    trim = Image.new("L", (D, D), 0); td = ImageDraw.Draw(trim); w = int(D * 0.016); m = D * 0.035
    td.line([(x0 + m, y0 + m), (x1 - m, y0 + m), (x1 - m, y1 - m * 1.2), ((x0 + x1) / 2, y1 - notch - m * 0.9), (x0 + m, y1 - m * 1.2), (x0 + m, y0 + m)], fill=255, width=w, joint="curve")
    gold = Image.new("L", (D, D), 0); gd = ImageDraw.Draw(gold)
    gd.rounded_rectangle([D * 0.22, D * 0.205, D * 0.78, D * 0.245], radius=D * 0.02, fill=255)                 # crossbar
    for cx in (D * 0.22, D * 0.78): gd.ellipse([cx - D * 0.032, D * 0.193, cx + D * 0.032, D * 0.257], fill=255)
    gd.rounded_rectangle([D * 0.488, D * 0.12, D * 0.512, D * 0.215], radius=D * 0.01, fill=255)                 # pole above the bar
    gd.ellipse([D * 0.462, D * 0.085, D * 0.538, D * 0.16], fill=255)                                              # finial
    fo = ImageFont.truetype(str(R.FONTS / "Fraunces[SOFT,WONK,opsz,wght].ttf"), int(D * 0.2))
    try: fo.set_variation_by_axes([144, 800, 0, 0])
    except Exception: pass
    letter = Image.new("L", (D, D), 0)
    ImageDraw.Draw(letter).text(((x0 + x1) / 2, (y0 + y1) / 2 - D * 0.035), name[:1], font=fo, fill=255, anchor="mm")
    # a dark enamel plate behind the initial, so the gold letter reads on every banner colour (amber Judah included)
    pc = ((x0 + x1) / 2, (y0 + y1) / 2 - D * 0.035); pr = D * 0.135
    ImageDraw.Draw(bg).ellipse([pc[0] - pr, pc[1] - pr, pc[0] + pr, pc[1] + pr], fill=(16, 20, 40, 235))
    rim = Image.new("L", (D, D), 0); ImageDraw.Draw(rim).ellipse([pc[0] - pr, pc[1] - pr, pc[0] + pr, pc[1] + pr], outline=255, width=int(D * 0.012))
    for msk in (trim, gold, rim, letter):
        R._gold_fill(bg, msk.filter(ImageFilter.GaussianBlur(K * 0.6)), D, K)
    dr = ImageDraw.Draw(bg)
    dr.ellipse([D * 0.06, D * 0.06, D * 0.94, D * 0.94], outline=(236, 200, 130, 150), width=max(2, D // 70))
    return bg.resize((d, d), Image.LANCZOS).convert("RGB")


if __name__ == "__main__":
    ents = json.load(open(sys.argv[1]))["entities"]; out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    for name, sp in ents.items():
        banner(name, sp["color"]).save(out / f"{name}.png"); print("banner", name)
