#!/usr/bin/env python3
"""Bar chart race renderer v2 ("premium" look): Pillow + numpy -> ffmpeg, reusable for any entities-over-time race.

Input
  * a CSV of time steps x entities (one row per step, row 0 = the starting state) with a few meta columns named in the
    config (a big label such as the book, a group such as the testament, a segment index for the timeline strip);
  * a JSON config (see episodes/race001/build_race.py, which writes a complete one).

Look (v2, 2026-12-10, after the owner asked for "polished and expensive", faces instead of letters)
  * cinematic backdrop: a heavily blurred, darkened, warm-graded photograph per section (crossfaded), with vignette,
    soft light rays, film grain and drifting dust, all moving slowly (parallax);
  * a LEADER SPOTLIGHT: a large portrait of the current #1 (debounced), name, an accurate one-line subtitle and a big
    counting number; on a lead change a light sweep + flare, a push/crossfade to the new leader and a "NEW LEADER"
    ribbon; the portrait keeps a slow push-in and the light particles keep drifting, so it is never a still;
  * bars: jewel-tone gradients with gloss, bevel and soft shadow, rounded ends, each ending in a circular portrait with
    a thin gold ring (portraits from <portraits_dir>/<Name>.png, else a bronze medallion with the initial);
  * section kicker + big book name with animated transitions, a glowing OT->NT timeline marker, refined rank numerals,
    ticking numbers, motion ghosts on fast swaps and a subtle whole-frame camera drift.

Motion (unchanged from v1): keyframed step position, Gaussian-eased; values interpolated between steps; ranks follow a
critically damped spring; the axis scale lags the leader smoothly.

Config keys: csv, meta_cols, label_col, sublabel_col, group_col, segment_col; w, h, fps, duration, timeline, top_n;
pos_smooth, swap_time, scale_tau, min_scale, tie_order, row_label ("nearest"), hero_follow_highlights, snaps, projection_row; entities {name: {color, label, subtitle, emblem}}; portraits_dir
(a folder or a list of folders); panel.strip_labels / panel.strip_split = 0 (no testament divider);
sections [[first_segment, title], ...]; backdrops [[first_segment, image_path], ...]; layout {...}; hero {...};
header {...}; panel {...}; hook {...}; captions {...}; cards [...]; highlights [...]; extend {...}; endcard {...};
breathe {...}; hold_zoom {...}; leader_hold (s).

usage: python3 tools/race/race.py CONFIG.json OUT.mp4 [--workers 4] [--from S] [--to S] [--stills 1,5,9 --stilldir D]
"""
import argparse, csv, json, math, os, pathlib, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageEnhance

ROOT = pathlib.Path(__file__).resolve().parents[2]
FONTS = ROOT / "assets/fonts"
NAVY, NAVY2, GOLD, CREAM, INK = "#0b1022", "#141a33", "#f2c14e", "#fbf3e4", "#141a33"
BRONZE = "#8a5a2b"
SS = 2  # supersampling factor: everything is drawn at SS x the output size, then reduced

_fc = {}


def font(kind, size, wght=None):
    key = (kind, int(round(size * SS)), wght)
    if key in _fc: return _fc[key]
    files = {"fraunces": "Fraunces[SOFT,WONK,opsz,wght].ttf", "nunito": "Nunito[wght].ttf",
             "garamond_i": "EBGaramond-Italic[wght].ttf", "nunito_black": "NunitoBlack-static.ttf",
             "fraunces_i": "Fraunces-Italic[SOFT,WONK,opsz,wght].ttf"}
    f = ImageFont.truetype(str(FONTS / files[kind]), key[1])
    try:
        if kind.startswith("fraunces"): f.set_variation_by_axes([min(144, max(9, size)), wght or 700, 0, 0])
        elif kind == "nunito": f.set_variation_by_axes([wght or 800])
        elif kind == "garamond_i": f.set_variation_by_axes([wght or 500])
    except Exception:
        pass
    _fc[key] = f
    return f


def rgb(h, a=255):
    h = h.lstrip("#"); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def mix(c1, c2, k):
    a, b = rgb(c1), rgb(c2); return tuple(int(a[i] * (1 - k) + b[i] * k) for i in range(3))


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ramp(t, a, b): return clamp((t - a) / (b - a)) if b != a else float(t >= a)
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_back(x, s=1.4): x = clamp(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def fmt(v): return f"{int(round(v)):,}"
def S(v): return int(round(v * SS))


def gauss_smooth(x, sigma_frames):
    if sigma_frames < 0.5: return x
    r = int(3 * sigma_frames); k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma_frames) ** 2); k /= k.sum()
    pad = np.concatenate([np.full(r, x[0]), x, np.full(r, x[-1])])
    return np.convolve(pad, k, mode="valid")


def radial(size, inner, outer, power=1.6):
    """RGBA radial glow (centre colour/alpha -> transparent)."""
    yy, xx = np.mgrid[0:size, 0:size]; d = np.sqrt((xx - size / 2) ** 2 + (yy - size / 2) ** 2) / (size / 2)
    a = np.clip(1 - d, 0, 1) ** power
    out = np.zeros((size, size, 4), np.uint8); out[..., :3] = inner[:3]; out[..., 3] = (a * outer).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def circle_mask(d, feather=1.5):
    m = Image.new("L", (d * 4, d * 4), 0); ImageDraw.Draw(m).ellipse([0, 0, d * 4 - 1, d * 4 - 1], fill=255)
    return m.resize((d, d), Image.LANCZOS)


def gradient_text(d_img, xy, text, fo, top, bot, anchor="ls", shadow=True):
    """Text filled with a vertical gradient (top -> bottom colour), with a soft drop shadow. xy in SS pixels."""
    l, t, r, b = fo.getbbox(text, anchor=anchor); w, h = r - l + 4, b - t + 4
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).text((-l + 2, -t + 2), text, font=fo, fill=255, anchor=anchor)
    g = np.linspace(0, 1, h)[:, None, None]
    col = (np.array(rgb(top)[:3]) * (1 - g) + np.array(rgb(bot)[:3]) * g).repeat(w, 1).astype(np.uint8)
    fill = Image.fromarray(col, "RGB")
    x, y = int(xy[0] + l - 2), int(xy[1] + t - 2)
    if shadow:
        sh = m.filter(ImageFilter.GaussianBlur(S(3))).point(lambda p: int(p * 0.65))
        d_img.paste((0, 0, 0), (x + S(2), y + S(3)), sh)
    d_img.paste(fill, (x, y), m)


def _dtext(d, xy, s, f, fill, anchor, sw=0, sf=None):
    """draw text honouring the fill's alpha: Pillow ignores a text fill's alpha with these fonts (it draws them opaque), so
    translucent text is drawn opaque on a small layer whose alpha is then scaled (fixes text fades; race004 v2)"""
    if len(fill) < 4 or fill[3] >= 255:
        d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=sf); return
    bb = d.textbbox(xy, s, font=f, anchor=anchor, stroke_width=sw)
    x0, y0 = int(bb[0]) - 2, int(bb[1]) - 2; w, h = int(bb[2]) - x0 + 4, int(bb[3]) - y0 + 4
    if w <= 0 or h <= 0: return
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((xy[0] - x0, xy[1] - y0), s, font=f, fill=tuple(fill[:3]) + (255,), anchor=anchor, stroke_width=sw,
                             stroke_fill=(tuple(sf[:3]) + (255,)) if sf else None)
    a = fill[3]; lay.putalpha(lay.getchannel("A").point(lambda p: p * a // 255))
    im = d._image
    cx0, cy0 = max(0, -x0), max(0, -y0)
    if cx0 or cy0: lay = lay.crop((cx0, cy0, w, h)); x0 += cx0; y0 += cy0
    if im.mode == "RGBA": im.alpha_composite(lay, (x0, y0))
    else: im.paste(lay, (x0, y0), lay)


# ---------------------------------------------------------------- sprites
def medallion(name, d, accent):
    """Bronze medallion with an embossed initial: the placeholder for names with no portrait yet."""
    D = d
    yy, xx = np.mgrid[0:D, 0:D]; r = np.sqrt((xx - D * 0.38) ** 2 + (yy - D * 0.32) ** 2) / D
    base = np.array(rgb("#6b4422")[:3], float); hi = np.array(rgb("#c48a4a")[:3], float); lo = np.array(rgb("#2a170b")[:3], float)
    k = np.clip(r * 1.25, 0, 1)[..., None]
    img = (hi * (1 - k) + base * k) * (1 - np.clip(r - 0.55, 0, 1)[..., None] * 1.2) + lo * np.clip(r - 0.55, 0, 1)[..., None] * 1.2
    # brushed-metal grain
    rng = np.random.default_rng(sum(map(ord, name))); img += rng.normal(0, 5, (D, D, 1))
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    dr = ImageDraw.Draw(im)
    for w_, a_, inset in ((max(2, D // 40), 150, D * 0.08), (max(1, D // 90), 110, D * 0.115)):
        dr.ellipse([inset, inset, D - inset, D - inset], outline=(240, 200, 140, a_), width=w_)
    fo = ImageFont.truetype(str(FONTS / "Fraunces[SOFT,WONK,opsz,wght].ttf"), int(D * 0.5))
    try: fo.set_variation_by_axes([144, 800, 0, 0])
    except Exception: pass
    ini = name[:1]
    dr.text((D / 2 + D * 0.012, D * 0.53 + D * 0.014), ini, font=fo, fill=(30, 15, 5, 200), anchor="mm")
    dr.text((D / 2 - D * 0.008, D * 0.53 - D * 0.01), ini, font=fo, fill=(255, 225, 170, 120), anchor="mm")
    dr.text((D / 2, D * 0.53), ini, font=fo, fill=(214, 160, 92, 255), anchor="mm")
    return im


def cameo(name, d, accent):
    """race002 placeholder for women with no portrait yet: an ivory cameo of a veiled woman on a jewel ground in the
    woman's own bar colour, with her initial on a small gold plate. Deliberately a 'cameo brooch', so it reads as a
    design choice rather than a missing picture. Opt-in with cfg placeholder = "cameo"."""
    K = 3; D = d * K
    yy, xx = np.mgrid[0:D, 0:D]; r = np.sqrt((xx - D * 0.42) ** 2 + (yy - D * 0.36) ** 2) / D
    c = np.array(rgb(accent or "#7a4a6a")[:3], float)
    ground = c * 0.42 * (1 - np.clip(r * 1.1, 0, 1)[..., None]) + c * 0.16 * np.clip(r * 1.1, 0, 1)[..., None] + 8
    bg = Image.fromarray(np.clip(ground, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    # silhouette (front-facing): a veil draped over the head and shoulders, the face in its opening
    def bell(x0, x1, ytop, ybot, flare):
        pts = []
        for i in range(41):
            u = i / 40; y = ytop + (ybot - ytop) * u; w = (x1 - x0) / 2 * (1 + flare * u ** 1.6)
            pts.append((D * 0.5 - w * D, y * D))
        return pts + [(D - x, y) for x, y in reversed(pts)]
    sil = Image.new("L", (D, D), 0); sd = ImageDraw.Draw(sil)
    sd.ellipse([D * 0.10, D * 0.74, D * 0.90, D * 1.25], fill=255)                               # shoulders / mantle
    sd.polygon(bell(0.33, 0.67, 0.36, 0.86, 0.95), fill=255)                                     # veil falling to the shoulders
    sd.ellipse([D * 0.325, D * 0.17, D * 0.675, D * 0.55], fill=255)                             # veil over the crown
    face = Image.new("L", (D, D), 0); fd = ImageDraw.Draw(face)
    fd.ellipse([D * 0.40, D * 0.30, D * 0.60, D * 0.57], fill=255)                               # face
    sil = sil.filter(ImageFilter.GaussianBlur(K * 1.0)); face = face.filter(ImageFilter.GaussianBlur(K * 1.2))
    # ivory with a soft top-left light, embossed edges
    g = np.clip(1.0 - 0.28 * np.sqrt(((xx - D * 0.38) / D) ** 2 + ((yy - D * 0.25) / D) ** 2), 0, 1)[..., None]
    ivory = Image.fromarray(np.clip(np.array([232, 218, 196], float) * g, 0, 255).astype(np.uint8), "RGB")
    sh = sil.filter(ImageFilter.GaussianBlur(D * 0.015)).point(lambda p: int(p * 0.75))
    bg.paste((8, 4, 4), (int(D * 0.014), int(D * 0.02)), sh)
    bg.paste(ivory, (0, 0), sil)
    hl = ImageChops.subtract(sil, sil.transform(sil.size, Image.AFFINE, (1, 0, -D * 0.01, 0, 1, -D * 0.012))).point(lambda p: int(p * 0.55))
    bg.paste((255, 250, 238), (0, 0), hl)
    # veil fold lines either side of the face
    fold = Image.new("L", (D, D), 0); fo_ = ImageDraw.Draw(fold)
    for sgn in (-1, 1):
        fo_.arc([D * (0.5 - 0.15), D * 0.22, D * (0.5 + 0.15), D * 0.66], 180 if sgn < 0 else 300, 240 if sgn < 0 else 360, fill=255, width=max(2, D // 90))
        fo_.line([(D * (0.5 + sgn * 0.17), D * 0.56), (D * (0.5 + sgn * 0.25), D * 0.84)], fill=255, width=max(2, D // 110))
    fold = fold.filter(ImageFilter.GaussianBlur(K)).point(lambda p: int(p * 0.35))
    bg.paste((120, 100, 80), (0, 0), ImageChops.multiply(fold, sil))
    sh2 = face.filter(ImageFilter.GaussianBlur(D * 0.01)).point(lambda p: int(p * 0.55))
    bg.paste((120, 96, 76), (int(D * 0.008), int(D * 0.012)), sh2)
    bg.paste((244, 230, 210), (0, 0), face)
    dr = ImageDraw.Draw(bg)
    dr.ellipse([D * 0.06, D * 0.06, D * 0.94, D * 0.94], outline=(236, 200, 130, 150), width=max(2, D // 70))
    # initial on a small gold plate at the bottom, so the bars stay identifiable at a glance
    fo = ImageFont.truetype(str(FONTS / "Fraunces[SOFT,WONK,opsz,wght].ttf"), int(D * 0.15))
    try: fo.set_variation_by_axes([144, 800, 0, 0])
    except Exception: pass
    pw = D * 0.13; cx, cy = D * 0.5, D * 0.845
    dr.ellipse([cx - pw, cy - pw * 0.78, cx + pw, cy + pw * 0.78], fill=(214, 166, 80, 255), outline=(255, 232, 170, 255), width=max(2, D // 90))
    dr.text((cx, cy + D * 0.006), name[:1], font=fo, fill=(60, 34, 10, 255), anchor="mm")
    return bg.resize((d, d), Image.LANCZOS)


def _jewel_ground(D, accent, xx, yy):
    r = np.sqrt((xx - D * 0.42) ** 2 + (yy - D * 0.36) ** 2) / D
    c = np.array(rgb(accent or "#7a4a6a")[:3], float)
    g = c * 0.5 * (1 - np.clip(r * 1.1, 0, 1)[..., None]) + c * 0.17 * np.clip(r * 1.1, 0, 1)[..., None] + 8
    return Image.fromarray(np.clip(g, 0, 255).astype(np.uint8), "RGB").convert("RGBA")


def _gold_fill(bg, mask, D, K, top="#fff1c8", mid="#e8b64a", bot="#9a6a1e"):
    """Paste a polished-gold relief through mask: vertical gradient, drop shadow, top-left bevel light, dark lower edge."""
    yy = np.linspace(0, 1, D)[:, None, None]
    t, m_, b = (np.array(rgb(x)[:3], float) for x in (top, mid, bot))
    col = np.where(yy < 0.5, t * (1 - yy * 2) + m_ * yy * 2, m_ * (1 - (yy - 0.5) * 2) + b * (yy - 0.5) * 2).repeat(D, 1)
    gold = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8), "RGB")
    sh = mask.filter(ImageFilter.GaussianBlur(D * 0.018)).point(lambda p: int(p * 0.8))
    bg.paste((10, 5, 2), (int(D * 0.016), int(D * 0.024)), sh)
    bg.paste(gold, (0, 0), mask)
    sft = lambda dx, dy: mask.transform(mask.size, Image.AFFINE, (1, 0, dx, 0, 1, dy))
    bg.paste((255, 250, 225), (0, 0), ImageChops.subtract(mask, sft(-D * 0.012, -D * 0.012)).point(lambda p: int(p * 0.8)))
    bg.paste((70, 40, 8), (0, 0), ImageChops.subtract(mask, sft(D * 0.012, D * 0.014)).point(lambda p: int(p * 0.6)))


def _silhouette(D, cx, top, s, beard=True):
    """A front-facing man in a head cloth (ivory relief), as an L mask plus a face mask. cx, top in px; s = scale (1 = full)."""
    sil = Image.new("L", (D, D), 0); sd = ImageDraw.Draw(sil); face = Image.new("L", (D, D), 0); fd = ImageDraw.Draw(face)
    u = D * s
    sd.ellipse([cx - u * 0.42, top + u * 0.60, cx + u * 0.42, top + u * 1.15], fill=255)                     # shoulders / mantle
    sd.polygon([(cx - u * 0.19, top + u * 0.10), (cx + u * 0.19, top + u * 0.10), (cx + u * 0.30, top + u * 0.70),
                (cx - u * 0.30, top + u * 0.70)], fill=255)                                                    # head cloth falling
    sd.ellipse([cx - u * 0.19, top, cx + u * 0.19, top + u * 0.36], fill=255)                                 # crown of the cloth
    fd.ellipse([cx - u * 0.11, top + u * 0.11, cx + u * 0.11, top + u * 0.37], fill=255)                     # face
    brd = Image.new("L", (D, D), 0); bd = ImageDraw.Draw(brd); band = Image.new("L", (D, D), 0)
    if beard: bd.polygon([(cx - u * 0.115, top + u * 0.25), (cx - u * 0.06, top + u * 0.31), (cx + u * 0.06, top + u * 0.31), (cx + u * 0.115, top + u * 0.25),
                          (cx + u * 0.08, top + u * 0.47), (cx, top + u * 0.52), (cx - u * 0.08, top + u * 0.47)], fill=255)
    ImageDraw.Draw(band).rounded_rectangle([cx - u * 0.2, top + u * 0.075, cx + u * 0.2, top + u * 0.125], radius=u * 0.025, fill=255)   # head-cloth cord
    return sil, face, brd, band


def emblem(kind, name, d, accent):
    """Code-drawn images for bars that should not show a face (opt-in per entity: entities[name].emblem).
    heart / cross / anchor: a polished-gold symbol on a jewel ground in the bar's colour (race003: love, faith, hope).
    man: an ivory relief of a man in a head cloth, initial on a gold plate (race005: a person with no portrait yet).
    group: three such figures, for a bar that groups several people under one name ("every John"; race005);
    group_w: the same with veiled women ("every Mary").
    woman: the race002 cameo."""
    if kind == "woman": return cameo(name, d, accent)
    K = 3; D = d * K
    yy, xx = np.mgrid[0:D, 0:D]
    bg = _jewel_ground(D, accent, xx, yy)
    dr = ImageDraw.Draw(bg)
    if kind.startswith("numeral:"):   # race007: a polished-gold numeral ("numeral:7", "numeral:40") on the jewel ground
        glow = radial(D, (255, 225, 160, 255), 90, 1.8); bg.alpha_composite(glow)
        txt = kind.split(":", 1)[1]; m = Image.new("L", (D, D), 0)
        fo = ImageFont.truetype(str(FONTS / "Fraunces[SOFT,WONK,opsz,wght].ttf"), int(D * (0.56 if len(txt) == 1 else 0.44)))
        try: fo.set_variation_by_axes([144, 900, 0, 0])
        except Exception: pass
        ImageDraw.Draw(m).text((D / 2, D * 0.515), txt, font=fo, fill=255, anchor="mm")
        _gold_fill(bg, m.filter(ImageFilter.GaussianBlur(K * 0.6)), D, K)
    elif kind in ("heart", "cross", "anchor"):
        # soft light behind the symbol
        glow = radial(D, (255, 225, 160, 255), 90, 1.8); bg.alpha_composite(glow)
        m = Image.new("L", (D, D), 0); md = ImageDraw.Draw(m)
        if kind == "heart":
            t = np.linspace(0, 2 * np.pi, 400); x = 16 * np.sin(t) ** 3; y = -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t))
            k = D * 0.0205; md.polygon(list(zip(D / 2 + x * k, D * 0.51 + y * k)), fill=255)
        elif kind == "cross":
            w = D * 0.13; md.rounded_rectangle([D / 2 - w / 2, D * 0.17, D / 2 + w / 2, D * 0.83], radius=w * 0.22, fill=255)
            md.rounded_rectangle([D * 0.27, D * 0.34, D * 0.73, D * 0.34 + w], radius=w * 0.22, fill=255)
        else:  # anchor: ring, stock, shank, curved arms with flukes
            w = D * 0.075; cx = D / 2
            md.ellipse([cx - D * 0.075, D * 0.13, cx + D * 0.075, D * 0.28], outline=255, width=int(w * 0.75))
            md.rounded_rectangle([cx - w / 2, D * 0.26, cx + w / 2, D * 0.80], radius=w * 0.3, fill=255)
            md.rounded_rectangle([cx - D * 0.19, D * 0.32, cx + D * 0.19, D * 0.32 + w * 0.85], radius=w * 0.4, fill=255)
            R = D * 0.27; cy = D * 0.52
            md.arc([cx - R, cy - R, cx + R, cy + R], 20, 160, fill=255, width=int(w))
            for sgn in (-1, 1):
                ang = math.radians(90 - sgn * 70); px, py = cx + R * math.cos(ang) - sgn * w * 0.1, cy + R * math.sin(ang)
                md.polygon([(px - sgn * D * 0.0, py - D * 0.13), (px + sgn * D * 0.075, py + D * 0.02), (px - sgn * D * 0.06, py + D * 0.01)], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(K * 0.6))
        _gold_fill(bg, m, D, K)
    elif kind in ("man", "group", "group_w"):
        ivory = np.clip(np.array([232, 218, 196], float) * np.clip(1.0 - 0.28 * np.sqrt(((xx - D * 0.38) / D) ** 2 + ((yy - D * 0.25) / D) ** 2), 0, 1)[..., None], 0, 255)
        ivory = Image.fromarray(ivory.astype(np.uint8), "RGB")
        fem = kind == "group_w"   # race005: a bar grouping several women ("every Mary"): veiled figures, no beard or cord
        figs = [(D * 0.5, D * 0.20, 0.80, 1.0)] if kind == "man" else \
               [(D * 0.29, D * 0.27, 0.62, 0.78), (D * 0.71, D * 0.27, 0.62, 0.78), (D * 0.5, D * 0.21, 0.76, 1.0)]
        for cx, top, s, tone in figs:
            sil, face, brd, band = _silhouette(D, cx, top, s, beard=not fem)
            if fem: band = Image.new("L", (D, D), 0)
            sil = sil.filter(ImageFilter.GaussianBlur(K)); face = face.filter(ImageFilter.GaussianBlur(K * 1.1))
            brd = brd.filter(ImageFilter.GaussianBlur(K * 1.2)); band = band.filter(ImageFilter.GaussianBlur(K * 0.8))
            sh = sil.filter(ImageFilter.GaussianBlur(D * 0.015)).point(lambda p: int(p * 0.75))
            bg.paste((8, 4, 4), (int(D * 0.014), int(D * 0.02)), sh)
            bg.paste(ImageEnhance.Brightness(ivory).enhance(tone), (0, 0), sil)
            hl = ImageChops.subtract(sil, sil.transform(sil.size, Image.AFFINE, (1, 0, -D * 0.01, 0, 1, -D * 0.012))).point(lambda p: int(p * 0.55))
            bg.paste((255, 250, 238), (0, 0), hl)
            bg.paste(tuple(int(c * tone) for c in (120, 96, 76)), (int(D * 0.008), int(D * 0.012)), face.filter(ImageFilter.GaussianBlur(D * 0.01)).point(lambda p: int(p * 0.5)))
            bg.paste(tuple(int(c * tone) for c in (246, 234, 214)), (0, 0), face)
            bg.paste(tuple(int(c * tone) for c in (196, 176, 148)), (0, 0), brd)                 # beard, a shade darker
            bg.paste(tuple(int(c * tone) for c in (120, 92, 60)), (0, 0), band.point(lambda p: int(p * 0.85)))
        fo = ImageFont.truetype(str(FONTS / "Fraunces[SOFT,WONK,opsz,wght].ttf"), int(D * 0.15))
        try: fo.set_variation_by_axes([144, 800, 0, 0])
        except Exception: pass
        pw = D * 0.13; cx, cy = D * 0.5, D * 0.845
        dr.ellipse([cx - pw, cy - pw * 0.78, cx + pw, cy + pw * 0.78], fill=(214, 166, 80, 255), outline=(255, 232, 170, 255), width=max(2, D // 90))
        dr.text((cx, cy + D * 0.006), name[:1], font=fo, fill=(60, 34, 10, 255), anchor="mm")
    dr.ellipse([D * 0.06, D * 0.06, D * 0.94, D * 0.94], outline=(236, 200, 130, 150), width=max(2, D // 70))
    return bg.resize((d, d), Image.LANCZOS)


def load_face(e, pdir, d, placeholder=None, accent=None, kind=None):
    if kind: return emblem(kind, e, d, accent), False
    pdirs = pdir if isinstance(pdir, list) else [pdir]
    p = next((q / f"{e}.png" for q in pdirs if q and (q / f"{e}.png").exists()), None)
    if p and p.exists():
        im = Image.open(p).convert("RGB").resize((d, d), Image.LANCZOS)
        im = ImageEnhance.Contrast(im).enhance(1.05)
        # gentle warm grade + vignette so every face sits in the same light
        arr = np.asarray(im).astype(float); yy, xx = np.mgrid[0:d, 0:d]
        v = 1 - 0.35 * np.clip(np.sqrt((xx - d / 2) ** 2 + (yy - d * 0.45) ** 2) / (d * 0.62) - 0.45, 0, 1)
        arr = arr * v[..., None] * np.array([1.03, 1.0, 0.94])
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA"), True
    if placeholder == "cameo": return cameo(e, d, accent), False
    return medallion(e, d, None), False


def ring_avatar(face, d, ring=GOLD, ring_w=0.045, shadow=True):
    """Circular face with a thin gold ring and a soft shadow; returned with padding for the shadow."""
    pad = int(d * 0.18); D = d + 2 * pad
    out = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("L", (D, D), 0); ImageDraw.Draw(sh).ellipse([pad, pad + d * 0.05, pad + d, pad + d * 1.05], fill=170)
        sh = sh.filter(ImageFilter.GaussianBlur(d * 0.07)); out.paste((0, 0, 0, 255), (0, 0), sh)
    m = circle_mask(d)
    f2 = face.resize((d, d), Image.LANCZOS); out.paste(f2, (pad, pad), m)
    dr = ImageDraw.Draw(out); w = max(2, int(d * ring_w))
    big = Image.new("RGBA", (D * 3, D * 3), (0, 0, 0, 0)); bd = ImageDraw.Draw(big)
    bd.ellipse([pad * 3, pad * 3, (pad + d) * 3 - 1, (pad + d) * 3 - 1], outline=rgb(ring), width=w * 3)
    bd.arc([pad * 3 + w * 3, pad * 3 + w * 3, (pad + d) * 3 - w * 3, (pad + d) * 3 - w * 3], 200, 340, fill=(255, 240, 200, 120), width=max(3, w * 2))
    out.alpha_composite(big.resize((D, D), Image.LANCZOS))
    return out


def bar_texture(col, L, h):
    """A long bar body: horizontal jewel gradient (deep -> bright at the tip), top gloss, bevel lines."""
    x = np.linspace(0, 1, L)[None, :, None]; y = np.linspace(0, 1, h)[:, None, None]
    c = np.array(rgb(col)[:3], float); deep = c * 0.55; bright = np.minimum(255, c * 1.12 + 10)
    body = deep * (1 - x ** 0.7) + bright * x ** 0.7
    shade = 1.0 + 0.28 * np.exp(-((y - 0.22) / 0.16) ** 2) - 0.30 * np.clip((y - 0.55) / 0.45, 0, 1)
    img = np.clip(body * shade, 0, 255)
    img[:max(1, h // 18)] = np.minimum(255, img[:max(1, h // 18)] * 1.25 + 25)   # top bevel
    img[-max(1, h // 22):] *= 0.6                                               # bottom bevel
    return Image.fromarray(img.astype(np.uint8), "RGB")


# ---------------------------------------------------------------- race
class Race:
    def __init__(self, cfg, sprites=True):
        self.cfg = cfg
        self.W, self.H, self.fps = cfg["w"], cfg["h"], cfg.get("fps", 30)
        rows = list(csv.DictReader(open(ROOT / cfg["csv"] if not os.path.isabs(cfg["csv"]) else cfg["csv"])))
        meta = cfg["meta_cols"]
        self.ents = [c for c in rows[0].keys() if c not in meta]
        self.M = np.array([[float(r[e]) for e in self.ents] for r in rows])
        self.labels = [r[cfg["label_col"]] for r in rows]
        self.sublabels = [r.get(cfg.get("sublabel_col", ""), "") for r in rows]
        self.segs = [int(r[cfg["segment_col"]]) for r in rows] if cfg.get("segment_col") else [0] * len(rows)
        self.nseg = max(self.segs)
        self.seg_rows = {}
        for i, s in enumerate(self.segs):
            if i == 0: continue
            a, b = self.seg_rows.get(s, (i, i)); self.seg_rows[s] = (min(a, i), max(b, i))
        self.dur = cfg["duration"]; self.N = int(round(self.dur * self.fps))
        t = np.arange(self.N) / self.fps; dt = 1 / self.fps
        kf = np.array(cfg["timeline"], float)
        pos = np.interp(t, kf[:, 0], kf[:, 1])
        self.pos = np.clip(gauss_smooth(pos, cfg.get("pos_smooth", 0.4) * self.fps), 0, len(rows) - 1)
        # opt-in snaps (race004): jump from one data row straight to the next, never drawing the values or ranks in between.
        # {"row_from", "row_to", "t_swap", "fade": [out0, out1, in0, in1], "dim"}: the chart dims, the rows swap while dim, it comes back.
        self.snaps = cfg.get("snaps", []); self.chart_a = np.ones(self.N); self.snap_frames = set()
        for sn in self.snaps:
            fo0, fo1, fi0, fi1 = sn["fade"]
            self.pos[(t >= fo0) & (t < sn["t_swap"])] = sn["row_from"]; self.pos[(t >= sn["t_swap"]) & (t <= fi1)] = sn["row_to"]
            dip = np.array([smooth(ramp(x, fo0, fo1)) * (1 - smooth(ramp(x, fi0, fi1))) for x in t])
            self.chart_a = np.minimum(self.chart_a, 1 - (1 - sn.get("dim", 0.1)) * dip)
            self.snap_frames.add(int(round(sn["t_swap"] * self.fps)))
        pr = cfg.get("projection_row")   # opt-in (race004): bars hatched and faded as the chart moves onto a projected row
        self.proj_k = np.clip(self.pos - (pr - 1), 0, 1) if pr else np.zeros(self.N)
        i0 = np.clip(np.floor(self.pos).astype(int), 0, len(rows) - 2); fr = (self.pos - i0)[:, None]
        self.V = self.M[i0] * (1 - fr) + self.M[i0 + 1] * fr
        # opt-in value_snap (race006 2026-12-13): number labels (hero and bars) show the value of the data row the chart is
        # moving to, never an interpolated in-between count; only bar lengths and ranks animate
        self.VL = self.M[np.clip(np.ceil(self.pos - 0.02).astype(int), 0, len(rows) - 1)] if cfg.get("value_snap") else self.V
        self.ext = cfg.get("extend"); self.ext_k = np.zeros(self.N)
        if self.ext:
            ei = self.ents.index(self.ext["entity"])
            k = np.array([smooth(ramp(x, self.ext["t0"], self.ext["t0"] + self.ext.get("grow", 1.6))) for x in t])
            self.ext_k = k; self.ext_base = self.V[:, ei].copy()
            self.V[:, ei] = self.V[:, ei] + k * (self.ext["value"] - self.V[:, ei])
        topn = cfg["top_n"]; E = len(self.ents)
        order_key = {e: i for i, e in enumerate(cfg.get("tie_order", self.ents))}
        tie = np.array([order_key.get(e, 999) for e in self.ents]) * 1e-6
        self.Y = np.zeros((self.N, E)); y = np.full(E, topn + 1.0); vy = np.zeros(E); self.VY = np.zeros((self.N, E))
        w0 = 2 * math.pi / cfg.get("swap_time", 0.55); alive = np.zeros(E, bool)
        rank_now = np.zeros((self.N, E))
        for f in range(self.N):
            v = self.V[f]; idx = np.lexsort((tie, -v)); rank = np.empty(E); rank[idx] = np.arange(E); rank_now[f] = rank
            target = np.where((v >= 0.5) & (rank < topn), rank, topn + 0.35)
            newly = (v >= 0.5) & ~alive; y[newly] = topn + 0.6; vy[newly] = 0; alive |= v >= 0.5
            if f == 0 or f in self.snap_frames: y[:] = target; vy[:] = 0   # frame 0 / a snap: rows start in place (no slide)
            for _ in range(4):
                h = dt / 4; a = w0 * w0 * (target - y) - 2 * w0 * vy; vy += a * h; y += vy * h
            self.Y[f] = y; self.VY[f] = vy
        lead = self.V.max(1); sc = np.zeros(self.N); s = max(lead[0], cfg.get("min_scale", 5)); tau = cfg.get("scale_tau", 0.35)
        for f in range(self.N):
            tgt = max(lead[f], cfg.get("min_scale", 5)); s += (tgt - s) * (1 - math.exp(-dt / tau)); s = max(s, lead[f] * 0.97)
            if f in self.snap_frames: s = tgt
            sc[f] = s
        self.scale = sc
        # debounced leader (the spotlight): a new #1 must hold for leader_hold seconds
        raw = np.where(self.V.max(1) >= 0.5, np.argmin(rank_now, 1), -1)
        hold = int(cfg.get("leader_hold", 0.5) * self.fps); self.leader = np.full(self.N, -1); cur = -1
        for f in range(self.N):
            c = raw[f]
            if c != cur and c >= 0 and (raw[f:f + hold] == c).all(): cur = c
            self.leader[f] = cur
        first = next((x for x in self.leader if x >= 0), -1)   # whoever leads first is in the spotlight from frame 0
        for f in range(self.N):
            if self.leader[f] >= 0: break
            self.leader[f] = first
        self.lead_changes = [f for f in range(1, self.N) if self.leader[f] != self.leader[f - 1] and self.leader[f] >= 0]
        # the spotlight entity: the leader, or (opt-in cfg hero_follow_highlights, race004) the latest highlighted row while it is highlighted
        self.hero = self.leader.copy()
        if cfg.get("hero_follow_highlights"):
            tt = np.arange(self.N) / self.fps; best = np.full(self.N, -1.0)
            for h in cfg.get("highlights", []):
                if h["entity"] not in self.ents: continue
                m = (tt >= h["t0"]) & (tt < h["t1"]) & (h["t0"] > best)
                self.hero[m] = self.ents.index(h["entity"]); best[m] = h["t0"]
        self.hero_changes = [f for f in range(1, self.N) if self.hero[f] != self.hero[f - 1] and self.hero[f] >= 0]
        # camera breathing where the chart barely moves
        Lb = cfg["layout"]; br = cfg.get("breathe"); self.zb = np.ones(self.N)
        if br:
            px = np.zeros(self.N)
            px[1:] = np.maximum(np.abs(np.diff(self.V / self.scale[:, None] * Lb["bar_max"], axis=0)).max(1),
                                np.abs(np.diff(self.Y, axis=0)).max(1) * Lb["pitch"])
            slow = (gauss_smooth(px, 0.2 * self.fps) < br.get("px", 0.25)).astype(float)
            g = gauss_smooth(slow, br.get("sigma", 1.0) * self.fps)
            ph = np.arange(self.N) / self.fps * 2 * np.pi / br.get("period", 7.0)
            self.zb = 1 + br.get("amount", 0.02) * g * (0.55 - 0.45 * np.cos(ph))
        self.row_at = np.clip(np.ceil(self.pos - 1e-9).astype(int), 1, len(rows) - 1)
        if cfg.get("row_label") == "nearest":   # opt-in (race004): year data; the label names the nearest source year, not the next one
            self.row_at = np.clip(np.round(self.pos).astype(int), 1, len(rows) - 1)
        self.lab_change = np.zeros(self.N, int); self.lab_prev = [""] * self.N
        last, lf, prev = None, 0, ""
        for f in range(self.N):
            L = self.labels[self.row_at[f]]
            if L != last: prev, lf, last = (last or ""), f, L
            self.lab_change[f] = lf; self.lab_prev[f] = prev
        self.sec_of = lambda seg: max([s_ for s_ in cfg.get("sections", [[1, ""]]) if s_[0] <= seg], key=lambda x: x[0])[1]
        self.sec_change = np.zeros(self.N, int); self.sec_prev = [""] * self.N; last, lf, prev = None, 0, ""
        for f in range(self.N):
            L = self.sec_of(self.segs[self.row_at[f]])
            if L != last: prev, lf, last = (last or ""), f, L
            self.sec_change[f] = lf; self.sec_prev[f] = prev
        words = cfg.get("captions", {}).get("words")
        self.words = json.load(open(words)) if words else []
        self.cap_groups = self._groups([w for w in self.words if not w.get("hide")]) if self.words else []
        if sprites: self._build_sprites()

    def fmtv(self, v):
        """value label; opt-in cfg value_decimals_below = X (race004): one decimal for values under X (e.g. 9.6 million)"""
        x = self.cfg.get("value_decimals_below")
        return f"{v:,.1f}" if x and round(v, 1) < x else fmt(v)

    # ------------------------------------------------------------ assets
    def spec(self, e):
        s = dict(self.cfg.get("entities", {}).get(e, {}))
        s.setdefault("color", "#9a8f7a"); s.setdefault("label", e); s.setdefault("subtitle", "")
        return s

    def _groups(self, words):
        mc = self.cfg["captions"].get("max_chars", 18); groups, cur = [], []
        for w in words:
            ln = len(" ".join(c["w"] for c in cur)) + len(w["w"])
            if cur and (ln > mc or cur[-1]["w"][-1:] in ".!?,;:" or w["s"] - cur[-1]["e"] > 0.35): groups.append(cur); cur = []
            cur.append(w)
        if cur: groups.append(cur)
        return groups

    def _backdrop(self, path):
        """Blurred, darkened, warm-graded photograph + vignette, rays and grain; 14% larger than the frame for parallax."""
        W, H = S(self.W * 1.14), S(self.H * 1.14)
        src = Image.open(ROOT / path).convert("RGB")
        k = max(W / src.width, H / src.height); src = src.resize((int(src.width * k) + 1, int(src.height * k) + 1), Image.BICUBIC)
        src = src.crop(((src.width - W) // 2, (src.height - H) // 2, (src.width - W) // 2 + W, (src.height - H) // 2 + H))
        small = src.resize((W // 10, H // 10), Image.BILINEAR).filter(ImageFilter.GaussianBlur(5))
        a = np.asarray(small).astype(float) / 255
        a = a * 0.44; a = a * np.array([1.05, 0.93, 0.80]) + np.array([0.035, 0.03, 0.05])   # dark warm grade
        hh, ww = a.shape[:2]; yy, xx = np.mgrid[0:hh, 0:ww]
        vig = 1 - 0.75 * np.clip(np.sqrt(((xx - ww / 2) / (ww * 0.62)) ** 2 + ((yy - hh * 0.42) / (hh * 0.7)) ** 2) - 0.35, 0, 1)
        a = a * vig[..., None]
        # soft light rays from the upper right
        ang = np.arctan2(yy + hh * 0.25, xx - ww * 0.85)
        rays = (0.5 + 0.5 * np.sin(ang * 23)) ** 6 * np.clip(1 - np.sqrt((xx - ww * 0.85) ** 2 + (yy + hh * 0.25) ** 2) / (hh * 1.2), 0, 1)
        a += rays[..., None] * np.array([0.10, 0.08, 0.045])
        im = Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
        return im

    def _build_sprites(self):
        cfg, L = self.cfg, self.cfg["layout"]
        self.backdrops = [(s_, self._backdrop(p)) for s_, p in cfg.get("backdrops", [])]
        if not self.backdrops:
            self.backdrops = [(1, Image.new("RGB", (S(self.W * 1.14), S(self.H * 1.14)), rgb(NAVY)[:3]))]
        rng = np.random.default_rng(5)
        g = (rng.normal(0, 7, (S(self.H) // 2, S(self.W) // 2)) + 128).clip(0, 255).astype(np.uint8)
        self.grain = Image.fromarray(g, "L").resize((S(self.W), S(self.H)), Image.NEAREST)
        n = cfg.get("particles", 70)
        self.parts = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(-0.004, 0.004), -rng.uniform(0.004, 0.016),
                       rng.uniform(1.2, 3.6), rng.uniform(0, 6.28), rng.uniform(0.25, 0.8)) for _ in range(n)]
        pd = cfg.get("portraits_dir")   # a folder, or (race005) a list of folders searched in order
        pdir = [ROOT / x for x in pd] if isinstance(pd, list) else (ROOT / pd if pd else None)
        self.has_face = {}; self.faces = {}
        for e in self.ents:
            face, ok = load_face(e, pdir, 512, cfg.get("placeholder"), self.spec(e)["color"], self.spec(e).get("emblem"))
            self.faces[e] = face; self.has_face[e] = ok
        av = S(L["bar_h"] * L.get("avatar_scale", 1.36))
        self.av = {e: ring_avatar(self.faces[e], av) for e in self.ents}
        bh = S(L["bar_h"]); BL = S(L["bar_max"] + 40)
        self.tex = {e: bar_texture(self.spec(e)["color"], BL, bh) for e in self.ents}
        sh = Image.new("L", (BL + S(40), bh + S(40)), 0)
        ImageDraw.Draw(sh).rounded_rectangle([S(20), S(24), BL + S(20), bh + S(24)], radius=bh // 2, fill=150)
        self.shadow = sh.filter(ImageFilter.GaussianBlur(S(7)))
        Hc = cfg.get("hero")
        if Hc:
            D = S(Hc["size"]); self.hero_mask = circle_mask(D); self.hero_D = D
            self.hero_glow = radial(int(D * 1.9), rgb(GOLD), 120, 2.2)
        self.marker_glow = radial(S(70), rgb(GOLD), 220, 1.8)

    # ------------------------------------------------------------ helpers
    def text(self, d, xy, s, f, fill, anchor="ls", stroke=0, stroke_fill=None, spacing=0, shadow=0):
        if len(fill) > 3 and fill[3] <= 0: return   # PIL draws alpha-0 text opaque in blend mode
        x, y = S(xy[0]), S(xy[1])
        if shadow:
            self.text(d, (xy[0] + shadow * 0.6, xy[1] + shadow), s, f, (0, 0, 0, int(fill[3] * 0.55) if len(fill) > 3 else 140), anchor, spacing=spacing)
        if spacing:
            total = sum(f.getlength(c) for c in s) + S(spacing) * (len(s) - 1)
            if anchor[0] == "m": x -= total / 2
            elif anchor[0] == "r": x -= total
            for c in s:
                _dtext(d, (x, y), c, f, fill, "l" + anchor[1], S(stroke) if stroke else 0, stroke_fill)
                x += f.getlength(c) + S(spacing)
            return
        _dtext(d, (x, y), s, f, fill, anchor, S(stroke) if stroke else 0, stroke_fill)

    # ------------------------------------------------------------ frame
    def frame(self, f, for_endcard=False):
        cfg = self.cfg; t = f / self.fps
        ec = cfg.get("endcard")
        if ec and t >= ec["t0"] + 0.45 and not for_endcard: return self.endcard(f)
        im = self.draw_background(f, t)
        d = ImageDraw.Draw(im, "RGBA")
        self.draw_particles(d, t, layer=0)
        self.draw_header(d, t)
        self.draw_hero(im, d, f, t)
        d = ImageDraw.Draw(im, "RGBA")
        self.draw_section(im, d, f, t)
        self.draw_chart(im, d, f, t)
        self.draw_particles(d, t, layer=1)
        self.draw_cards(d, t)
        self.draw_hook(im, d, t)
        if ec and t >= ec["t0"] and not for_endcard:
            im = Image.blend(im, self.endcard(f), ramp(t, ec["t0"], ec["t0"] + 0.45))
        return im

    def camera(self, im, f, t):
        """Whole-frame camera at output resolution: a slow drift + the breathing / end-of-race push."""
        z = 1.012 + 0.006 * math.sin(t * 0.21)
        z *= self.zb[min(f, self.N - 1)]
        zm = self.cfg.get("hold_zoom")
        if zm and t > zm["t0"]: z *= 1 + zm["amount"] * ramp(t, zm["t0"], zm["t1"])
        c = (zm or {}).get("center", [self.W / 2, self.H / 2])
        cx, cy = c[0] + 6 * math.sin(t * 0.13), c[1] + 5 * math.cos(t * 0.17)
        W2, H2 = im.size
        box = (cx - cx / z, cy - cy / z, cx + (W2 - cx) / z, cy + (H2 - cy) / z)
        return im.transform(im.size, Image.EXTENT, box, Image.BICUBIC)

    def draw_background(self, f, t):
        W, H = S(self.W), S(self.H)
        seg = self.segs[self.row_at[f]]
        cur = [b for b in self.backdrops if b[0] <= seg][-1]
        def crop(img, k=1.0):
            ox = (img.width - W) / 2 * (1 + 0.85 * math.sin(t * 0.07 * k)); oy = (img.height - H) / 2 * (1 + 0.85 * math.cos(t * 0.053 * k))
            return img.crop((int(ox), int(oy), int(ox) + W, int(oy) + H))
        im = crop(cur[1])
        # crossfade over ~1.2 s when a new backdrop's section begins
        idx = self.backdrops.index(cur)
        if idx > 0:
            a, _ = self.seg_rows[cur[0]]; f_in = np.argmax(self.row_at >= a)
            k = (f - f_in) / (1.2 * self.fps)
            if 0 <= k < 1: im = Image.blend(crop(self.backdrops[idx - 1][1]), im, smooth(k))
        im = ImageChops.overlay(im, Image.merge("RGB", [self.grain] * 3)) if self.cfg.get("grain", True) else im
        return im

    def draw_particles(self, d, t, layer):
        W, H = S(self.W), S(self.H); n = len(self.parts)
        for i, (x0, y0, vx, vy, sz, ph, a) in enumerate(self.parts):
            if (i % 2) != layer: continue
            k = 1.0 if layer == 0 else 1.7
            x = ((x0 + vx * t * k) % 1) * W; y = ((y0 + vy * t * k) % 1) * H
            al = a * (0.55 + 0.45 * math.sin(t * 1.3 + ph)) * (0.6 if layer == 0 else 1.0)
            r = S(sz * (1.0 if layer == 0 else 1.4))
            d.ellipse([x - r * 2.4, y - r * 2.4, x + r * 2.4, y + r * 2.4], fill=(255, 214, 150, int(22 * al)))
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 232, 190, int(150 * al)))

    def draw_header(self, d, t):
        hd = self.cfg.get("header")
        if not hd: return
        hk = self.cfg.get("hook"); hk = hk if hk and hk.get("card", True) else None; a = 1.0 if not hk else ramp(t, hk["t1"] + 0.2, hk["t1"] + 0.7)
        if a <= 0: return
        self.text(d, hd["kicker_xy"], hd["kicker"], font("nunito", hd.get("kicker_size", 24), 900), rgb(GOLD, int(235 * a)), anchor=hd.get("anchor", "ms"), spacing=hd.get("kicker_spacing", 6))
        x, y = hd["title_xy"]
        for i, ln in enumerate(hd["lines"]):
            self.text(d, (x, y + i * hd["size"] * 1.1), ln, font("fraunces", hd["size"], 700), rgb(CREAM, int(255 * a)), anchor=hd.get("anchor", "ms"), shadow=3)

    # ------------------------------------------------------------ hero spotlight
    def draw_hero(self, im, d, f, t):
        Hc = self.cfg.get("hero")
        if not Hc: return
        hk = self.cfg.get("hook"); hk = hk if hk and hk.get("card", True) else None; vis = 1.0 if not hk else ramp(t, hk["t1"] + 0.1, hk["t1"] + 0.6)
        ec = self.cfg.get("endcard")
        if vis <= 0 or self.hero[f] < 0: return
        lc = max([c for c in self.hero_changes if c <= f] or [0])
        k = ramp(f - lc, 0, 0.75 * self.fps) if lc else 1.0           # transition progress
        e_new = self.ents[self.hero[f]]; e_old = self.ents[self.hero[lc - 1]] if lc and self.hero[lc - 1] >= 0 else None
        is_lead = not lc or lc in self.lead_changes and self.hero[lc] == self.leader[lc]   # ribbon only for a real new leader
        cx, cy, D = Hc["x"], Hc["y"], self.hero_D
        since = (f - lc) / self.fps if lc else t
        # glow behind the portrait (pulses on a lead change)
        pulse = 1 + 0.9 * math.exp(-since * 2.2) if lc and is_lead else 1
        gl = self.hero_glow
        if pulse != 1:
            gl = gl.copy(); gl.putalpha(gl.getchannel("A").point(lambda p: min(255, int(p * pulse))))
        gl2 = gl.copy(); gl2.putalpha(gl2.getchannel("A").point(lambda p: int(p * vis)))
        im.paste(gl2, (S(cx) - gl.width // 2, S(cy) - gl.height // 2), gl2)

        def portrait(e, alpha, dx, scale):
            if alpha <= 0.01: return
            face = self.faces[e]
            z = 1.04 + 0.05 * ramp(since, 0, 14)                     # slow push-in for as long as the leader holds
            px, py = 0.012 * math.sin(t * 0.4), 0.01 * math.cos(t * 0.33)   # parallax wander
            fw = face.width / z; x0 = (face.width - fw) / 2 + px * face.width; y0 = (face.height - fw) / 2 + py * face.height
            Dd = max(8, int(D * scale))
            img = face.crop((x0, y0, x0 + fw, y0 + fw)).resize((Dd, Dd), Image.BICUBIC)
            m = self.hero_mask if Dd == D else circle_mask(Dd)
            if alpha < 0.999: m = m.point(lambda p: int(p * alpha))
            im.paste(img, (S(cx + dx) - Dd // 2, S(cy) - Dd // 2), m)
        a_new = smooth(ramp(k, 0.15, 0.85)) * vis
        if e_old is not None and k < 1:
            portrait(e_old, (1 - smooth(ramp(k, 0, 0.6))) * vis, -40 * smooth(k), 1 - 0.06 * k)
        portrait(e_new, a_new, 40 * (1 - smooth(ramp(k, 0.15, 0.85))), 0.94 + 0.06 * ease_out(ramp(k, 0.15, 1)))
        # double gold ring
        r = S(Hc["size"] / 2)
        d.ellipse([S(cx) - r - S(3), S(cy) - r - S(3), S(cx) + r + S(3), S(cy) + r + S(3)], outline=rgb(GOLD, int(255 * vis)), width=S(4))
        d.ellipse([S(cx) - r - S(13), S(cy) - r - S(13), S(cx) + r + S(13), S(cy) + r + S(13)], outline=rgb(GOLD, int(90 * vis)), width=S(1.5))
        d.arc([S(cx) - r - S(13), S(cy) - r - S(13), S(cx) + r + S(13), S(cy) + r + S(13)], (t * 25) % 360, (t * 25) % 360 + 70, fill=rgb("#fff1c8", int(200 * vis)), width=S(2.5))
        # light sweep + flare across the portrait on a lead change
        if lc and since < 1.1:
            u = since / 1.1; sx = cx - Hc["size"] * 0.9 + u * Hc["size"] * 1.8
            band = Image.new("L", im.size, 0); bd = ImageDraw.Draw(band)
            for w_, a_ in ((70, 40), (34, 90), (12, 160)):
                bd.polygon([(S(sx - w_), S(cy - r / SS - 40)), (S(sx + w_), S(cy - r / SS - 40)), (S(sx + w_ - 120), S(cy + r / SS + 40)), (S(sx - w_ - 120), S(cy + r / SS + 40))], fill=int(a_ * (1 - u) * vis))
            m = Image.new("L", im.size, 0); m.paste(circle_mask(D + S(30)), (S(cx) - (D + S(30)) // 2, S(cy) - (D + S(30)) // 2))
            im.paste((255, 240, 205), (0, 0), ImageChops.multiply(band, m))
            fl = radial(S(260), rgb("#fff1c8"), int(200 * math.exp(-since * 3.5) * vis), 2.5)
            im.paste(fl, (S(cx + Hc["size"] * 0.33) - fl.width // 2, S(cy - Hc["size"] * 0.33) - fl.height // 2), fl)
        # ribbon: NEW LEADER (or LEADER for the first) for ~2 s
        rs = (f - max(lc, int(((hk or {}).get("t1", -0.4) + 0.4) * self.fps))) / self.fps   # ribbon clock starts after the hook
        if 0 <= rs < 2.2 and vis > 0.5 and is_lead:
            ra = ease_back(ramp(rs, 0.1, 0.5)) * (1 - ramp(rs, 1.8, 2.2))
            if ra > 0.01:
                txt = "NEW LEADER" if lc and e_old else "LEADER"
                rf = font("nunito", Hc.get("ribbon_size", 26), 900); tw = sum(rf.getlength(c) for c in txt) / SS + 6 * (len(txt) - 1)
                rx, ry = Hc["ribbon_xy"]; w2 = (tw + 56) / 2 * min(1, ra)
                d.rounded_rectangle([S(rx - w2), S(ry - 24), S(rx + w2), S(ry + 24)], radius=S(24), fill=rgb(GOLD, int(255 * min(1, ra))))
                ta_ = ramp(rs, 0.16, 0.3) * (1 - ramp(rs, 1.75, 1.95))
                if ta_ > 0: self.text(d, (rx, ry + 9), txt, rf, rgb(NAVY, int(255 * ta_)), anchor="ms", spacing=6)
        # name, subtitle, big number
        sp = self.spec(e_new); ta = smooth(ramp(k, 0.3, 1)) * vis * (1 - self.card_up(t)); dy = 18 * (1 - ease_out(ramp(k, 0.3, 1)))
        label = sp["label"]; sub = sp["subtitle"]
        if self.ext and e_new == self.ext["entity"] and self.ext_k[f] > 0.5: label, sub = self.ext.get("hero_label", label), self.ext.get("hero_sub", sub)
        if e_old is not None and k < 0.35:
            so = self.spec(e_old); oa = (1 - k / 0.35) * vis
            of = font("fraunces", Hc["name_size"], 800)   # the old name shrinks to fit, as the new one does
            while of.getlength(so["label"]) / SS > Hc.get("name_maxw", 520) and of.size > S(30): of = ImageFont.truetype(of.path, of.size - S(4)); of.set_variation_by_axes([144, 800, 0, 0])
            self.text(d, Hc["name_xy"], so["label"], of, rgb(CREAM, int(255 * oa)), anchor=Hc.get("anchor", "ls"))
        nf = font("fraunces", Hc["name_size"], 800)
        while nf.getlength(label) / SS > Hc.get("name_maxw", 520) and nf.size > S(30): nf = ImageFont.truetype(nf.path, nf.size - S(4)); nf.set_variation_by_axes([144, 800, 0, 0])
        self.text(d, (Hc["name_xy"][0], Hc["name_xy"][1] + dy), label, nf, rgb(CREAM, int(255 * ta)), anchor=Hc.get("anchor", "ls"), shadow=4)
        if sub:
            self.text(d, (Hc["sub_xy"][0], Hc["sub_xy"][1] + dy), sub.upper(), font("nunito", Hc.get("sub_size", 24), 900), rgb(GOLD, int(235 * ta)), anchor=Hc.get("anchor", "ls"), spacing=4, shadow=2)
        nv = 1.0 if e_old is None else smooth(ramp(k, 0.3, 1))   # the number changes with the name, never under the old name
        if vis > 0.05 and self.card_up(t) < 0.5 and nv > 0.01:
            vis_n = vis * nv
            val = self.fmtv(self.VL[f, self.hero[f]])
            nx, ny = Hc["num_xy"]; fo = font("fraunces", Hc["num_size"], 900)
            if vis_n > 0.999: gradient_text(im, (S(nx), S(ny)), val, fo, "#fff1c8", "#e0a838", anchor=Hc.get("anchor", "ls"))
            else:
                lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
                gradient_text(lay, (S(nx), S(ny)), val, fo, "#fff1c8", "#e0a838", anchor=Hc.get("anchor", "ls"))
                lay.putalpha(lay.getchannel("A").point(lambda p: int(p * vis_n))); im.paste(lay, (0, 0), lay)
            unit = Hc.get("unit_projection", Hc.get("unit", "mentions")) if self.proj_k[f] > 0.5 else Hc.get("unit", "mentions")
            self.text(d, Hc["unit_xy"], unit, font("nunito", Hc.get("unit_size", 24), 800), rgb(CREAM, int(190 * vis)), anchor=Hc.get("anchor", "ls"), spacing=2)

    # ------------------------------------------------------------ section + timeline
    def draw_section(self, im, d, f, t):
        P = self.cfg["panel"]; r = self.row_at[f]
        hk = self.cfg.get("hook"); hk = hk if hk and hk.get("card", True) else None; vis = 1.0 if not hk else ramp(t, hk["t1"] + 0.1, hk["t1"] + 0.6)
        # section kicker
        sec = self.sec_of(self.segs[r]); sf = self.sec_change[f]; sp = self.sec_prev[f]
        k = clamp((f - sf) / (0.5 * self.fps)) if sp else 1.0
        x, y = P["section_xy"]; kf_ = font("nunito", P.get("section_size", 24), 900)
        if sp and k < 0.4: self.text(d, (x, y), sp.upper(), kf_, rgb(GOLD, int(230 * (1 - k / 0.4) * vis)), anchor=P.get("anchor", "ms"), spacing=7)
        kn = ramp(k, 0.35, 1)
        if kn > 0:
            sp_ = 7 + 10 * (1 - ease_out(kn))
            self.text(d, (x, y), sec.upper(), kf_, rgb(GOLD, int(235 * kn * vis)), anchor=P.get("anchor", "ms"), spacing=sp_)
        # thin ornamental rules either side of the kicker
        tw = sum(kf_.getlength(c) for c in sec.upper()) / SS + 7 * len(sec)
        if P.get("anchor", "ms") == "ms":
            for sgn in (-1, 1):
                xa = x + sgn * (tw / 2 + 18); xb = x + sgn * (tw / 2 + 18 + 60 * kn)
                d.line([(S(xa), S(y - 8)), (S(xb), S(y - 8))], fill=rgb(GOLD, int(150 * vis * kn)), width=S(1.5))
        # book name
        lab = self.labels[r]; lf = self.lab_change[f]; prev = self.lab_prev[f]
        k = clamp((f - lf) / (P.get("label_anim", 0.3) * self.fps)) if prev else 1.0
        size = P["label_size"]; maxw = P.get("label_maxw", 520)
        def fit(s):
            fo = font("fraunces", size, 800); sz = size
            while fo.getlength(s) / SS > maxw and sz > 30: sz -= 4; fo = font("fraunces", sz, 800)
            return fo
        x, y = P["label_xy"]
        if prev and k < 0.45:
            self.text(d, (x, y - 26 * k), prev, fit(prev), rgb(CREAM, int(255 * (1 - k / 0.45) * vis)), anchor=P.get("anchor", "ms"), shadow=3)
        kn = ramp(k, 0.4, 1.0)
        if kn > 0: self.text(d, (x, y + 22 * (1 - kn)), lab, fit(lab), rgb(CREAM, int(255 * kn * vis)), anchor=P.get("anchor", "ms"), shadow=3)
        if P.get("show_sublabel") and self.sublabels[r]:
            self.text(d, P["sub_xy"], f"{P.get('sub_prefix', '')}{self.sublabels[r]}", font("nunito", P.get("sub_size", 22), 700), rgb(CREAM, int(170 * vis)), anchor=P.get("anchor", "ms"))
        # timeline strip: a dark track, a gold->cream fill, testament divider, a glowing marker
        sx, sy, sw, sh = P["strip"]; n = self.nseg
        seg = self.segs[r]; a, b = self.seg_rows[seg]
        frac = clamp((self.pos[f] - (a - 1)) / max(1e-6, (b - (a - 1))))
        prog = ((seg - 1) + frac) / n; split = P.get("strip_split", n) / n
        if P.get("strip_split", n) == 0: split = 1.0   # 0 = no testament divider (race003/004: New Testament only)
        d.rounded_rectangle([S(sx), S(sy), S(sx + sw), S(sy + sh)], radius=S(sh / 2), fill=(0, 0, 0, int(120 * vis)), outline=rgb(GOLD, int(70 * vis)), width=S(1))
        if sw * prog > sh + 4:
            xe = sx + sw * prog
            d.rounded_rectangle([S(sx + 1), S(sy + 1), S(xe), S(sy + sh - 1)], radius=S(sh / 2), fill=rgb(GOLD, int(225 * vis)))
            if sw * (prog - split) > sh + 2:
                d.rounded_rectangle([S(sx + sw * split), S(sy + 1), S(xe), S(sy + sh - 1)], radius=S(sh / 2), fill=rgb("#fff1c8", int(230 * vis)))
            d.rectangle([S(sx + 2), S(sy + 1.5), S(xe - 2), S(sy + sh * 0.4)], fill=(255, 255, 255, int(60 * vis)))
        for i in range(1, n):  # book ticks
            xt = sx + sw * i / n
            d.line([(S(xt), S(sy + sh * 0.25)), (S(xt), S(sy + sh * 0.75))], fill=(0, 0, 0, int(55 * vis)), width=S(1))
        xd = sx + sw * split
        if split < 1: d.line([(S(xd), S(sy - 6)), (S(xd), S(sy + sh + 6))], fill=rgb(CREAM, int(160 * vis)), width=S(2))
        mx = sx + sw * prog; g = self.marker_glow
        if vis > 0.02:
            gg = g if vis > 0.99 else g.copy()
            if vis <= 0.99: gg.putalpha(g.getchannel("A").point(lambda p: int(p * vis)))
            im.paste(gg, (S(mx) - g.width // 2, S(sy + sh / 2) - g.height // 2), gg)
            d.ellipse([S(mx - 7), S(sy + sh / 2 - 7), S(mx + 7), S(sy + sh / 2 + 7)], fill=rgb("#fffaf0", int(255 * vis)))
        lf2 = font("nunito", P.get("strip_label_size", 15), 900)
        sl = P.get("strip_labels", ["OLD TESTAMENT", "NEW TESTAMENT"])   # opt-in (race003/004): e.g. MATTHEW ... REVELATION
        self.text(d, (sx, sy + sh + 26), sl[0], lf2, rgb(GOLD, int(200 * vis)), anchor="ls", spacing=3)
        self.text(d, (sx + sw, sy + sh + 26), sl[1], lf2, rgb(CREAM, int(200 * vis)), anchor="rs", spacing=3)
        if P.get("footnote"):
            fn = P["footnote"]
            for i, ln in enumerate(fn["lines"]):
                self.text(d, (fn["xy"][0], fn["xy"][1] + i * fn.get("size", 18) * 1.35), ln, font("nunito", fn.get("size", 18), 700), rgb(CREAM, int(150 * vis)), anchor=fn.get("anchor", "ms"))

    # ------------------------------------------------------------ chart
    def highlight_amounts(self, t):
        out = {}
        for h in self.cfg.get("highlights", []):
            a = ramp(t, h["t0"], h["t0"] + 0.25) * (1 - ramp(t, h["t1"], h["t1"] + 0.4))
            if a > 0: out[h["entity"]] = max(out.get(h["entity"], 0), a * (0.85 + 0.15 * math.sin(t * 6)))
        return out

    def draw_chart(self, im, d, f, t):
        L = self.cfg["layout"]; topn = self.cfg["top_n"]
        hk = self.cfg.get("hook"); hk = hk if hk and hk.get("card", True) else None; vis = 1.0 if not hk else ramp(t, hk["t1"], hk["t1"] + 0.5)
        x0, y0, pitch, bh, maxlen = L["bar_x"], L["top"], L["pitch"], L["bar_h"], L["bar_max"]
        sc = self.scale[f]; Y = self.Y[f]; V = self.V[f]; vis *= self.chart_a[f]; pk = self.proj_k[f]
        # gridlines that cross-fade between nice steps
        gf = font("nunito", L.get("tick_size", 18), 800)
        steps = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000]   # race006: census sizes up to 76,500
        ideal = sc / 4.0; j = max(0, min(len(steps) - 2, int(np.searchsorted(steps, ideal)) - 1)); lo, hi = steps[j], steps[j + 1]
        u = smooth(ramp(math.log10(max(ideal, 1e-6)), math.log10(lo), math.log10(hi))); lines = {}
        for step, w in ((lo, 1 - u), (hi, u)):
            k = 1
            while k * step <= sc * 1.02: lines[k * step] = max(lines.get(k * step, 0), w); k += 1
        for val, w in lines.items():
            x = x0 + val / sc * maxlen; fade = w * (1 - ramp(x, x0 + maxlen * 0.96, x0 + maxlen * 1.02)) * vis
            if fade > 0.02:
                for yy in range(int(y0 - 10), int(y0 + topn * pitch - 10), 8):  # dotted
                    d.line([(S(x), S(yy)), (S(x), S(yy + 3))], fill=rgb(CREAM, int(40 * fade)), width=S(1.2))
                dom = lo if u < 0.5 else hi   # opt-in tick_labels_dominant (race004): label only the multiples of the dominant step
                lw = fade if not L.get("tick_labels_dominant") else (fade / max(w, 1e-6) if abs(val / dom - round(val / dom)) < 1e-9 else 0)
                if lw > 0.02: self.text(d, (x, y0 - 22), fmt(val), gf, rgb(CREAM, int(120 * lw)), anchor="ms")
        # rank numerals
        rf = font("fraunces", L.get("rank_size", 26), 700)
        for r in range(topn):
            yr = y0 + r * pitch + bh / 2
            self.text(d, (L["rank_x"], yr + L.get("rank_size", 26) * 0.36), str(r + 1), rf, rgb(GOLD if r == 0 else CREAM, int((230 if r == 0 else 120) * vis)), anchor="ms")
        hl = self.highlight_amounts(t)
        nf = font("nunito", L.get("name_size", 24), 900); vf = font("nunito_black", L.get("value_size", 26))
        order = np.argsort(-Y); leader = self.leader[f]
        sw = self.cfg.get("swap_style")   # opt-in (race002): keep labels readable while rows cross
        if sw:   # rows moving up (the overtakers) are drawn last, so they sit on top of the rows they pass
            up = self.VY[f] < -sw.get("up_vy", 0.25)
            order = np.array([i for i in order if not up[i]] + [i for i in order if up[i]], int)
        for ei in order:
            y = Y[ei]
            if V[ei] < 0.5 or y > topn + 0.45: continue
            alpha = (1 - ramp(y, topn - 0.7, topn + 0.15)) * vis
            if alpha <= 0.01: continue
            e = self.ents[ei]; sp = self.spec(e); A = int(255 * alpha)
            yt = y0 + y * pitch; length = max(bh * 0.9, V[ei] / sc * maxlen); h = hl.get(e, 0)
            ext_len = 0
            if self.ext and e == self.ext["entity"] and self.ext_k[f] > 0:
                ext_len = length - max(bh * 0.9, self.ext_base[f] / sc * maxlen)
            lb = length - ext_len
            vy = self.VY[f, ei]
            if h > 0:
                d.rounded_rectangle([S(L["rank_x"] - 22), S(yt - 6), S(x0 + length + 150), S(yt + bh + 6)], radius=S(bh / 2 + 6),
                                    fill=rgb(GOLD, int(36 * h * alpha)), outline=rgb(GOLD, int(220 * h * alpha)), width=S(2.5))
            # shadow
            shw = S(lb); sh = self.shadow
            body = sh.crop((0, 0, max(1, shw - S(20)), sh.height)); end = sh.crop((sh.width - S(60), 0, sh.width, sh.height))
            sha = int(255 * alpha * 0.8)
            im.paste((0, 0, 0), (S(x0) - S(20), S(yt) - S(14)), body.point(lambda p: p * sha // 255))
            im.paste((0, 0, 0), (S(x0) + shw - S(40) - S(0), S(yt) - S(14)), end.point(lambda p: p * sha // 255))
            # body (gradient texture, bright end at the tip) through a rounded mask
            tex = self.tex[e]; Lp = max(2, S(lb)); Hp = S(bh)
            crop = tex.crop((tex.width - Lp, 0, tex.width, Hp)) if Lp <= tex.width else tex.resize((Lp, Hp))
            m = Image.new("L", (Lp, Hp), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, Lp - 1, Hp - 1], radius=Hp // 2, fill=A)
            if pk > 0: m = m.point(lambda p_: int(p_ * (1 - 0.45 * pk)))   # projection: the bar fades ...
            im.paste(crop, (S(x0), S(yt)), m)
            if pk > 0:   # ... and gets a dashed outline and hatching
                xa, xb = x0, x0 + lb
                sx = xa + bh / 2
                while sx < xb - bh / 2:
                    d.line([(S(sx), S(yt + bh - 4)), (S(min(xb - bh / 2, sx + bh - 8)), S(yt + 4))], fill=(255, 255, 255, int(70 * pk * alpha)), width=S(2)); sx += 16
                dx_ = xa + bh / 2
                while dx_ < xb - bh / 2:
                    for yy_ in (yt, yt + bh): d.line([(S(dx_), S(yy_)), (S(min(dx_ + 9, xb - bh / 2)), S(yy_))], fill=rgb("#fff1c8", int(200 * pk * alpha)), width=S(2))
                    dx_ += 16
            if ext_len > 0:  # labelled extension: translucent gold with hatching
                xa, xb = x0 + lb - bh / 2, x0 + length
                d.rounded_rectangle([S(xa), S(yt), S(xb), S(yt + bh)], radius=S(bh / 2), fill=rgb(GOLD, int(90 * alpha)), outline=rgb(GOLD, A), width=S(2))
                sx = xa
                while sx < xb - 6:
                    d.line([(S(max(xa + 4, sx)), S(yt + bh - 3)), (S(min(xb - 4, sx + bh - 6)), S(yt + 3))], fill=rgb("#fff1c8", int(150 * alpha)), width=S(2.5)); sx += 14
            if ei == leader and lb > 80:   # leader sheen
                ph = (t * 0.5) % 1.8; sxp = x0 + ph / 1.3 * (lb + 140) - 70
                for k2, wd, aa in ((0, 30, 46), (36, 10, 60)):
                    xa, xb = max(x0 + bh / 2, sxp + k2), min(x0 + lb - bh / 2, sxp + k2 + wd)
                    if xb > xa: d.rectangle([S(xa), S(yt + 3), S(xb), S(yt + bh - 3)], fill=(255, 255, 255, int(aa * alpha)))
            # portrait at the tip
            av = self.av[e]; s_av = 1 + 0.14 * h
            if s_av != 1: av = av.resize((int(av.width * s_av), int(av.height * s_av)), Image.BICUBIC)
            if alpha < 0.999: av = av.copy(); av.putalpha(av.getchannel("A").point(lambda p: int(p * alpha)))
            tipx = x0 + length; ay = yt + bh / 2
            im.paste(av, (S(tipx) - av.width // 2, S(ay) - av.height // 2), av)
            # name on the bar, value after the portrait
            label = sp["label"]; At = int(A * (1 - 0.75 * ramp(abs(vy), 1.6, 4.0)))   # labels soften while a row is flying past
            if sw and vy > 0:   # a row being passed (moving down) fades its name and value while an overtaker is on top of it
                vis_ = (V >= 0.5) & (Y < topn + 0.45)
                near = [abs(Y[j] - y) for j in range(len(Y)) if j != ei and vis_[j] and self.VY[f, j] < vy - sw.get("rel_vy", 0.3)]
                dist = min(near) if near else 9
                At = int(At * (1 - sw.get("down_fade", 0.85) * ramp(vy, *sw.get("down_vy", [0.25, 1.2]))
                               * (1 - ramp(dist, *sw.get("near", [0.35, 0.75])))))
            if self.ext and e == self.ext["entity"] and self.ext_k[f] > 0: label = self.ext["label"]
            nw = nf.getlength(label) / SS; avr = L["bar_h"] * L.get("avatar_scale", 1.36) / 2
            ty = yt + bh / 2 + L.get("name_size", 24) * 0.36
            vx = tipx + avr + 10
            if nw + 30 + avr < lb:
                self.text(d, (x0 + 16, ty), label, nf, (255, 255, 255, At), anchor="ls", shadow=2)
            else:
                self.text(d, (vx, ty), label, nf, rgb(CREAM, At), anchor="ls", shadow=2); vx += nw + 12
            self.text(d, (vx, ty + 1), self.fmtv(self.VL[f][ei]), vf, rgb(GOLD if (h > 0 or ei == leader) else CREAM, At), anchor="ls", shadow=2)
            if ext_len > 0 and self.ext.get("note"):
                self.text(d, (vx + vf.getlength(self.fmtv(self.VL[f][ei])) / SS + 10, ty), self.ext["note"], font("nunito", L.get("name_size", 24) * 0.75, 900),
                          rgb(GOLD, int(A * self.ext_k[f])), anchor="ls", shadow=2)

    # ------------------------------------------------------------ overlays
    def draw_cards(self, d, t):
        for c in self.cfg.get("cards", []):
            a = ramp(t, c["t0"], c["t0"] + 0.35) * (1 - ramp(t, c["t1"], c["t1"] + 0.35))
            if a <= 0: continue
            cx, cy, cw = c["xy"][0], c["xy"][1], c["w"]; fs = c.get("size", 34); quote = c.get("quote", True)   # opt-in quote: false (race004) = a fact card, upright, no quote marks
            qf = font("garamond_i", fs, 500) if quote else font("fraunces", fs, 700)
            words, lines, cur = (("“" + c["text"] + "”") if quote else c["text"]).split(), [], ""
            for w in words:
                tr = (cur + " " + w).strip()
                if qf.getlength(tr) / SS > cw - 60 and cur: lines.append(cur); cur = w
                else: cur = tr
            lines.append(cur)
            lh = fs * 1.22; hgt = len(lines) * lh + 30 + 46; up = 14 * (1 - ease_out(ramp(t, c["t0"], c["t0"] + 0.35))); top = cy - hgt / 2 + up
            d.rounded_rectangle([S(cx - cw / 2), S(top), S(cx + cw / 2), S(top + hgt)], radius=S(22), fill=rgb(NAVY, int(228 * a)), outline=rgb(GOLD, int(255 * a)), width=S(3))
            for i, ln in enumerate(lines): self.text(d, (cx, top + 22 + lh * (i + 0.8)), ln, qf, rgb(CREAM, int(255 * a)), anchor="ms")
            self.text(d, (cx, top + hgt - 22), c["ref"], font("nunito", 24, 900), rgb(GOLD, int(255 * a)), anchor="ms", spacing=2)

    def card_up(self, t):
        return max([ramp(t, c["t0"], c["t0"] + 0.35) * (1 - ramp(t, c["t1"], c["t1"] + 0.35)) for c in self.cfg.get("cards", []) if not c.get("keep_hero")] or [0])

    def draw_captions(self, d, t):
        C = self.cfg.get("captions")
        if not C or not self.cap_groups or t < C.get("start", 0) or t > C.get("end", 1e9): return
        gr = next((g for g in self.cap_groups if g[0]["s"] - 0.05 <= t <= g[-1]["e"] + 0.25), None)
        if not gr: return
        size = C["size"]; pop = clamp(ramp(t, gr[0]["s"] - 0.05, gr[0]["s"] + 0.12)); size2 = size * (0.88 + 0.12 * ease_out(pop))
        fo = font("nunito_black", size2); full = " ".join(w["w"].upper() for w in gr); x = C["x"] - fo.getlength(full) / SS / 2
        for w in gr:
            txt = w["w"].upper(); active = t >= w["s"] - 0.03
            fill = (rgb(GOLD) if w.get("hl") else rgb("#ffffff")) if active else (255, 255, 255, 140)
            self.text(d, (x, C["y"]), txt, fo, fill, anchor="ls", stroke=C.get("stroke", 7), stroke_fill=rgb(INK))
            x += fo.getlength(txt + " ") / SS

    def draw_hook(self, im, d, t):
        hk = self.cfg.get("hook")
        if not hk or not hk.get("card", True) or t > hk["t1"] + 0.7: return   # card: false = chart on screen from frame 0
        k = smooth(ramp(t, hk["t1"], hk["t1"] + 0.6)); a = 1 - k; cy = hk["y"]
        g = radial(S(900), rgb(NAVY), int(200 * a), 1.0)
        im.paste(g, (S(self.W / 2) - g.width // 2, S(cy) - g.height // 2), g)
        size = hk["size"] * (1 + 0.035 * math.sin(min(t, hk["t1"]) * 1.4)) * (1 - 0.25 * k)
        fo = font("fraunces", size, 800); n = len(hk["lines"]); y = cy - (n - 1) * size * 0.56 + size * 0.35 - 50 * k
        if hk.get("kicker"): self.text(d, (self.W / 2, y - size * 1.05), hk["kicker"], font("nunito", hk.get("kicker_size", 28), 900), rgb(GOLD, int(255 * a)), anchor="ms", spacing=7)
        for i, ln in enumerate(hk["lines"]):
            col = GOLD if i in hk.get("gold_lines", []) else CREAM
            self.text(d, (self.W / 2, y + i * size * 1.1), ln, fo, rgb(col, int(255 * a)), anchor="ms", shadow=5)

    def endcard(self, f):
        ec = self.cfg["endcard"]; t = f / self.fps
        if not hasattr(self, "_ec_bg"):
            base = self.frame(int(ec["t0"] * self.fps), for_endcard=True)
            self._ec_bg = ImageEnhance.Brightness(base.filter(ImageFilter.GaussianBlur(S(16)))).enhance(0.42)
        u = t - ec["t0"]; z = 1 + ec.get("zoom", 0.06) * u / max(1, ec.get("dur", 3)); W, H = self._ec_bg.size   # zoom: opt-in push-in (follow CTA 2026-12-12)
        cw, ch = int(W / z), int(H / z); im = self._ec_bg.crop(((W - cw) // 2, (H - ch) // 2, (W + cw) // 2, (H + ch) // 2)).resize((W, H), Image.BILINEAR)
        d = ImageDraw.Draw(im, "RGBA"); self.draw_particles(d, t, 1)
        up = lambda d0: (ease_out(ramp(u, d0, d0 + 0.8)), 24 * (1 - ease_out(ramp(u, d0, d0 + 0.8))))
        cx = self.W / 2; y = ec["y"]
        self.text(d, (cx, ec.get("kicker_y", y - 200)), ec["kicker"], font("nunito", ec.get("kicker_size", 34), 900), rgb(GOLD), anchor="ms", spacing=7)
        a, dy = up(0.2); size = ec.get("size", 100)
        for i, ln in enumerate(ec["lines"]):
            self.text(d, (cx, y + i * size * 1.08 + dy), ln, font("fraunces", size, 800), rgb(GOLD if i else CREAM, int(255 * a)), anchor="ms", shadow=5)
        yl = y + len(ec["lines"]) * size * 1.08
        if ec.get("follow"):
            a, dy = up(0.6); self.text(d, (cx, yl + ec.get("follow_gap", 40) + dy), ec["follow"], font("nunito", ec.get("follow_size", 60), 800), rgb(CREAM, int(255 * a)), anchor="ms")
        a, dy = up(0.9)
        self.text(d, (cx, yl + ec.get("brand_gap", 150) + dy), ec.get("brand", "The Bible, Lived"), font("nunito", ec.get("brand_size", 44), 800), rgb(CREAM, int(215 * a)), anchor="ms", spacing=2)
        return im

    def out(self, f):
        global SS
        t = f / self.fps; im = self.frame(f)
        im = im.reduce(SS) if SS > 1 else im
        ec = self.cfg.get("endcard")
        if not (ec and t >= ec["t0"] + 0.45): im = self.camera(im, f, t)
        # captions are drawn after the camera move at output resolution, so they never drift into the chart
        if not (ec and t >= ec["t0"] + 0.2):
            keep = SS; SS = 1
            try:
                d = ImageDraw.Draw(im, "RGBA"); self.draw_captions(d, t)
            finally:
                SS = keep
        return im


# ---------------------------------------------------------------- parallel encode
R = None


def work(args):
    f0, f1, path, fps, W, H = args
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        ff.stdin.write(R.out(f).convert("RGB").tobytes())
        if (f - f0) % 300 == 0: print(f"  [{os.getpid()}] frame {f}/{f1}", flush=True)
    ff.stdin.close(); ff.wait()
    return path


def main():
    global R
    ap = argparse.ArgumentParser(); ap.add_argument("config"); ap.add_argument("out")
    ap.add_argument("--workers", type=int, default=4); ap.add_argument("--from", dest="t0", type=float, default=0); ap.add_argument("--to", dest="t1", type=float)
    ap.add_argument("--stills"); ap.add_argument("--stilldir")
    a = ap.parse_args()
    R = Race(json.load(open(a.config)))
    if a.stills:
        os.makedirs(a.stilldir, exist_ok=True)
        for s in a.stills.split(","):
            R.out(int(float(s) * R.fps)).convert("RGB").save(f"{a.stilldir}/still_{float(s):07.2f}.png")
        print("stills ->", a.stilldir); return
    f0 = int(a.t0 * R.fps); f1 = int((a.t1 or R.dur) * R.fps)
    n = max(1, min(a.workers, (f1 - f0) // 60)); cuts = np.linspace(f0, f1, n + 1).astype(int)
    tmp = pathlib.Path(a.out + ".parts"); tmp.mkdir(parents=True, exist_ok=True)
    jobs = [(int(cuts[i]), int(cuts[i + 1]), str(tmp / f"p{i}.mp4"), R.fps, R.W, R.H) for i in range(n)]
    import multiprocessing as mp
    with mp.get_context("fork").Pool(n) as pool: parts = pool.map(work, jobs)
    (tmp / "list.txt").write_text("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-c", "copy", a.out], check=True)
    for p in parts: os.remove(p)
    os.remove(tmp / "list.txt"); tmp.rmdir()
    print("rendered", a.out, f"{(f1 - f0) / R.fps:.1f}s", "lead changes at", [round(x / R.fps, 2) for x in R.lead_changes])


if __name__ == "__main__":
    main()
