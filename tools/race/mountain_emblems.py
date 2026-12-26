#!/usr/bin/env python3
"""race008: code-drawn mountain emblems, one per mountain, used by the renderer in place of portraits ($0, no AI images).

Each emblem is a polished-gold mountain on the same jewel ground (the bar's colour) and gold ring as race003/race006's
emblems. The outline of each mountain is a design choice made in code (a seeded profile per name, so no two look alike),
not a survey of the real mountain. Three carry a small sign of their best-known Bible scene, kept generic:
  Zion: a walled city on the summit; Sinai: two tablets above a cloud; Olives: small olive trees on the slope.
The initial sits on a dark enamel plate, as on race006's banners, so bars stay easy to tell apart.
usage: python3 tools/race/mountain_emblems.py episodes/race008/entities.json episodes/race008/portraits
"""
import json, math, pathlib, sys, zlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import race as R


def profile(name, D):
    """polygon points of a mountain silhouette: a main peak plus seeded shoulders, base at y = 0.74 D"""
    rng = np.random.default_rng(zlib.crc32(name.encode()))
    base = D * 0.74; x0, x1 = D * 0.12, D * 0.88
    px = D * rng.uniform(0.40, 0.60); py = D * rng.uniform(0.20, 0.34); hw = D * rng.uniform(0.26, 0.40)
    xs = np.linspace(x0, x1, 241); ys = []
    sh = [(D * rng.uniform(0.18, 0.36), D * rng.uniform(0.38, 0.62), D * rng.uniform(0.10, 0.20)),
          (D * rng.uniform(0.64, 0.82), D * rng.uniform(0.38, 0.62), D * rng.uniform(0.10, 0.20))]
    if rng.random() < 0.35: sh = sh[:1] if rng.random() < 0.5 else sh[1:]   # some have one shoulder only
    for x in xs:
        h = base - (base - py) * max(0, 1 - abs(x - px) / hw) ** rng.uniform(0.9, 1.0)
        for sx, sy, sw in sh: h = min(h, base - (base - sy) * max(0, 1 - abs(x - sx) / sw))
        h = base - (base - h) * min(1, (x - x0) / (D * 0.1), (x1 - x) / (D * 0.1))   # slopes meet the base, no cliff at the ring
        ys.append(h)
    ys = np.array(ys); ys += np.sin(xs / D * 11 + rng.uniform(0, 6)) * D * 0.007 * (ys < base - D * 0.02)   # gentle ridges
    return [(x0, base)] + list(zip(xs, ys)) + [(x1, base)], (px, py)


def emblem(name, accent, d=512):
    K = 3; D = d * K
    yy, xx = np.mgrid[0:D, 0:D]
    bg = R._jewel_ground(D, accent, xx, yy)
    bg.alpha_composite(R.radial(D, (255, 225, 160, 255), 80, 1.8))
    pts, (px, py) = profile(name, D)
    m = Image.new("L", (D, D), 0); md = ImageDraw.Draw(m); md.polygon(pts, fill=255)
    # snow/light ridge: a darker inner face on the right of the peak gives the relief a sunlit and a shaded side
    face = Image.new("L", (D, D), 0)
    ImageDraw.Draw(face).polygon([(px, py), (px + D * 0.30, D * 0.74), (px + D * 0.02, D * 0.74)], fill=255)
    gold = Image.new("L", (D, D), 0); gd = ImageDraw.Draw(gold)
    if name == "Zion":     # walls and towers on the summit
        w = D * 0.2; top = py - D * 0.03
        gd.rectangle([px - w / 2, top, px + w / 2, py + D * 0.09], fill=255)
        for k in range(5):
            cx = px - w / 2 + k * w / 4; gd.rectangle([cx - D * 0.013, top - D * 0.03, cx + D * 0.013, top], fill=255)
        gd.rectangle([px - D * 0.03, top - D * 0.08, px + D * 0.03, top], fill=255)
    elif name == "Sinai":  # two tablets above a cloud on the peak
        for sx in (-1, 1):
            cx = px + sx * D * 0.055; gd.rounded_rectangle([cx - D * 0.045, py - D * 0.17, cx + D * 0.045, py - D * 0.04], radius=D * 0.03, fill=255)
        cl = Image.new("L", (D, D), 0); cd = ImageDraw.Draw(cl)
        for dx, r in ((-0.09, 0.05), (-0.03, 0.065), (0.04, 0.06), (0.1, 0.045)):
            cd.ellipse([px + dx * D - r * D, py + D * 0.02 - r * D, px + dx * D + r * D, py + D * 0.02 + r * D], fill=255)
        bg.paste((236, 228, 214), (0, 0), cl.filter(ImageFilter.GaussianBlur(D * 0.01)).point(lambda p: int(p * 0.55)))
    trees = None
    if name == "Olives":  # small olive trees (dark enamel) on the gold slope
        trees = Image.new("L", (D, D), 0); td = ImageDraw.Draw(trees)
        for tx, ty in ((0.36, 0.64), (0.47, 0.6), (0.58, 0.64), (0.42, 0.7), (0.53, 0.7)):
            tx, ty = tx * D, ty * D
            td.ellipse([tx - D * 0.032, ty - D * 0.045, tx + D * 0.032, ty + D * 0.004], fill=255)
            td.rectangle([tx - D * 0.005, ty, tx + D * 0.005, ty + D * 0.03], fill=255)
    R._gold_fill(bg, m.filter(ImageFilter.GaussianBlur(K * 0.6)), D, K)
    bg.paste((60, 36, 10), (0, 0), Image.composite(face, Image.new("L", (D, D), 0), m).filter(ImageFilter.GaussianBlur(D * 0.01)).point(lambda p: int(p * 0.35)))
    # a pale snowy cap on the main peak
    cap = Image.new("L", (D, D), 0); ImageDraw.Draw(cap).rectangle([0, 0, D, py + D * 0.07], fill=255)
    bg.paste((255, 246, 222), (0, 0), Image.composite(cap, Image.new("L", (D, D), 0), m).filter(ImageFilter.GaussianBlur(D * 0.012)).point(lambda p: int(p * 0.55)))
    if trees: bg.paste((22, 40, 20), (0, 0), trees.filter(ImageFilter.GaussianBlur(K * 0.8)).point(lambda p: int(p * 0.85)))
    if gold.getbbox(): R._gold_fill(bg, gold.filter(ImageFilter.GaussianBlur(K * 0.6)), D, K)
    # initial on a dark enamel plate below the mountain
    pc = (D / 2, D * 0.835); pr = D * 0.085
    ImageDraw.Draw(bg).ellipse([pc[0] - pr, pc[1] - pr, pc[0] + pr, pc[1] + pr], fill=(16, 20, 40, 235))
    rim = Image.new("L", (D, D), 0); ImageDraw.Draw(rim).ellipse([pc[0] - pr, pc[1] - pr, pc[0] + pr, pc[1] + pr], outline=255, width=int(D * 0.01))
    fo = ImageFont.truetype(str(R.FONTS / "Fraunces[SOFT,WONK,opsz,wght].ttf"), int(D * 0.12))
    try: fo.set_variation_by_axes([144, 800, 0, 0])
    except Exception: pass
    letter = Image.new("L", (D, D), 0); ImageDraw.Draw(letter).text(pc, name[:1], font=fo, fill=255, anchor="mm")
    for msk in (rim, letter): R._gold_fill(bg, msk.filter(ImageFilter.GaussianBlur(K * 0.6)), D, K)
    ImageDraw.Draw(bg).ellipse([D * 0.06, D * 0.06, D * 0.94, D * 0.94], outline=(236, 200, 130, 150), width=max(2, D // 70))
    return bg.resize((d, d), Image.LANCZOS).convert("RGB")


if __name__ == "__main__":
    ents = json.load(open(sys.argv[1]))["entities"]; out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    for name, sp in ents.items():
        emblem(name, sp["color"]).save(out / f"{name}.png"); print("mountain", name)
