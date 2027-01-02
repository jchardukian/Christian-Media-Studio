#!/usr/bin/env python3
"""Finish "Noah's ark to scale" (pillars p003): all 2D text over the Blender frames from tools/pillars/ark.py, then the
mixed audio, H.264 MP4. Text: the hook header, the Gen 6:15 card, labels pinned to 3D points (anchors.json), the cubit
chip, word captions (Short style: Nunito Black capitals, navy outline, each word lights as it is spoken, key words in
gold, no box), and the end card over the blurred live frame.

usage: python3 tools/pillars/ark_finish.py EPDIR FRAMES_DIR OUT.mp4 [--variant yt|tt] [--frames 1,300 --png DIR]
EPDIR holds data.json, overlay.json and build/ (short_words.json, mix.wav).
"""
import argparse, json, pathlib, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[2]
FONTS = ROOT / "assets/fonts"
GOLD, CREAM, NAVY = (242, 193, 78), (251, 243, 228), (11, 16, 34)
W, H, FPS = 1080, 1920, 30
_fc = {}


def font(name, size, wght=None):
    k = (name, size, wght)
    if k not in _fc:
        f = ImageFont.truetype(str(FONTS / name), size)
        if wght:
            try: f.set_variation_by_axes([min(144, size), wght, 0, 0] if name.startswith("Fraunces") else [wght])
            except Exception: pass
        _fc[k] = f
    return _fc[k]


def ease(a, b, t): x = min(1.0, max(0.0, (t - a) / max(1e-6, b - a))); return x * x * (3 - 2 * x)


def env(t, t0, t1, fi=0.3, fo=0.3): return ease(t0, t0 + fi, t) * (1 - ease(t1 - fo, t1, t))


def spaced(d, cx, y, s, f, fill, sp):
    w = sum(d.textlength(c, font=f) for c in s) + sp * (len(s) - 1); x = cx - w / 2
    for c in s: d.text((x, y), c, font=f, fill=fill, anchor="ls"); x += d.textlength(c, font=f) + sp


def shadowed(layer_fn, blur=6, alpha=190, off=4):
    """Draw with layer_fn(draw, fill_override) twice: a blurred dark shadow, then the real thing."""
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer_fn(ImageDraw.Draw(sh), (0, 0, 0, alpha), off)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer_fn(ImageDraw.Draw(fg), None, 0)
    return Image.alpha_composite(sh, fg)


def with_alpha(im, a):
    if a >= 0.999: return im
    r, g, b, al = im.split(); al = al.point(lambda v: int(v * a)); return Image.merge("RGBA", (r, g, b, al))


def veil(h, strength=165):
    v = np.zeros((H, W, 4), np.uint8); v[..., :3] = NAVY
    ys = np.arange(H); a = (strength * np.clip(1 - ys / h, 0, 1) ** 1.6).astype(np.uint8); v[..., 3] = a[:, None]
    return Image.fromarray(v, "RGBA")


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]


# ---- static layers (built once) ---------------------------------------------------------------------------------
def header_layer(O):
    def draw(d, fill, off):
        o = off
        spaced(d, W / 2 + o, 214 + o, O["kicker"], font("Nunito[wght].ttf", 30, 900), fill or GOLD + (255,), 7)
        d.text((W / 2 + o, 372 + o), O["hook"], font=font("NunitoBlack-static.ttf", 150), fill=fill or GOLD + (255,), anchor="ms")
        d.text((W / 2 + o, 456 + o), O["title"], font=font("Fraunces[SOFT,WONK,opsz,wght].ttf", 70, 800), fill=fill or CREAM + (255,), anchor="ms")
        d.text((W / 2 + o, 506 + o), O["subline"], font=font("Nunito[wght].ttf", 32, 800), fill=fill or CREAM + (230,), anchor="ms")
    return Image.alpha_composite(veil(660), shadowed(draw))


def tag_layer(O):
    def draw(d, fill, off):
        spaced(d, W / 2 + off, 200 + off, O["tag"], font("Nunito[wght].ttf", 30, 900), fill or GOLD + (255,), 7)
    return Image.alpha_composite(veil(330, 120), shadowed(draw, 5, 200, 3))


def card_layer(c):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fq = font("Fraunces[SOFT,WONK,opsz,wght].ttf", c.get("size", 54), 700); fr = font("Nunito[wght].ttf", 30, 900)
    lines = wrap(d, c["text"], fq, 860); lh = int(fq.size * 1.22)
    top = c.get("y", 300); hgt = 96 + lh * len(lines) + 40
    box = [60, top, W - 60, top + hgt]
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([b + (12 if i % 2 else 0) for i, b in enumerate(box)], 36, fill=(0, 0, 0, 150))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(18))); d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, 36, fill=NAVY + (232,), outline=GOLD + (255,), width=3)
    spaced(d, W / 2, top + 66, c["ref"], fr, GOLD + (255,), 6)
    for i, ln in enumerate(lines):
        d.text((W / 2, top + 96 + lh * (i + 0.8)), ln, font=fq, fill=CREAM + (255,), anchor="ms")
    return im


def chip_layer(text, y, size=46):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = font("NunitoBlack-static.ttf", size)
    tw = d.textlength(text, font=f); box = [W / 2 - tw / 2 - 34, y - 46, W / 2 + tw / 2 + 34, y + 30]
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle(box, 40, fill=(0, 0, 0, 150))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, 40, fill=NAVY + (235,), outline=GOLD + (255,), width=3)
    d.text((W / 2, y - 8), text, font=f, fill=GOLD + (255,), anchor="mm")
    return im


def pill(d, cx, cy, big, small, a, scale=1.0):
    """A pinned label: navy pill, gold border, big gold value over a small cream name; a stem down to the anchor dot."""
    fb = font("NunitoBlack-static.ttf", int(52 * scale)); fs = font("Nunito[wght].ttf", int(28 * scale), 900)
    wb = d.textlength(big, font=fb); ws = d.textlength(small, font=fs) + 2 * len(small) if small else 0
    bw = max(wb, ws) + 56; bh = (110 if small else 78) * scale
    x0 = min(max(cx - bw / 2, 40), W - 40 - bw); y0 = cy - bh
    A = lambda c, k=255: c + (int(k * a),)
    d.rounded_rectangle([x0 + 6, y0 + 8, x0 + bw + 6, y0 + bh + 8], 28 * scale, fill=(0, 0, 0, int(110 * a)))
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 28 * scale, fill=A(NAVY, 236), outline=A(GOLD), width=3)
    if small:
        spaced(d, x0 + bw / 2, y0 + 40 * scale, small, fs, A(CREAM, 235), 2)
        d.text((x0 + bw / 2, y0 + 92 * scale), big, font=fb, fill=A(GOLD), anchor="ms")
    else:
        d.text((x0 + bw / 2, y0 + bh / 2 + 2), big, font=fb, fill=A(GOLD), anchor="mm")


def captions(d, t, words, hl, hide):
    if any(a <= t < b for a, b in hide): return
    # groups of words (<= 16 chars, break at punctuation), shown from the first word's start to the next group's
    groups, cur = [], []
    for w in words:
        txt = " ".join(x["w"] for x in cur + [w]).upper()
        if cur and (len(txt) > 16 or re.search(r"[.,:!?]$", cur[-1]["w"])): groups.append(cur); cur = [w]
        else: cur.append(w)
    groups.append(cur)
    g = None
    for i, gr in enumerate(groups):
        end = groups[i + 1][0]["s"] if i + 1 < len(groups) else gr[-1]["e"] + 0.6
        end = min(end, gr[-1]["e"] + 0.6)
        if gr[0]["s"] - 0.05 <= t < end: g = gr
    if not g: return
    f = font("NunitoBlack-static.ttf", 74)
    toks = [re.sub(r"[“”\"]", "", x["w"]).upper() for x in g]
    sp = d.textlength(" ", font=f); tw = sum(d.textlength(s, font=f) for s in toks) + sp * (len(toks) - 1)
    x = W / 2 - tw / 2; y = 1560
    for w, s in zip(g, toks):
        on = t >= w["s"] - 0.04
        key = re.search(hl, w["w"].lower().strip(".,!?:;'\"“”’‘"))
        col = (GOLD if key else CREAM) + ((255,) if on else (150,))
        d.text((x, y), s, font=f, fill=col, anchor="ls", stroke_width=7, stroke_fill=NAVY + ((255,) if on else (150,)))
        x += d.textlength(s, font=f) + sp


def end_card(frame, t, O, variant, t0):
    a = ease(t0, t0 + 0.5, t)
    z = 1 + 0.10 * max(0.0, t - t0) / 3.4                     # slow push-in under the card (keeps the end moving)
    cw, ch = W / z, H / z
    frame = frame.crop((int((W - cw) / 2), int((H - ch) / 2), int((W + cw) / 2), int((H + ch) / 2))).resize((W, H), Image.BICUBIC)
    bl = frame.filter(ImageFilter.GaussianBlur(18 * a)); dim = Image.new("RGBA", (W, H), (8, 10, 20, int(150 * a)))
    out = Image.alpha_composite(bl.convert("RGBA"), dim)
    E = O["endcard"]; lines = E["lines_" + variant]
    def draw(d, fill, off):
        o = off
        spaced(d, W / 2 + o, 560 + o, E["kicker"], font("Nunito[wght].ttf", 34, 900), fill or GOLD + (255,), 8)
        fr = font("Fraunces[SOFT,WONK,opsz,wght].ttf", 40, 700); tw = d.textlength(E["ref"], font=fr)
        if not fill:
            d.rounded_rectangle([W / 2 - tw / 2 - 30, 590, W / 2 + tw / 2 + 30, 660], 35, fill=(32, 36, 52, 235), outline=GOLD + (255,), width=3)
            d.text((W / 2, 638), E["ref"], font=fr, fill=CREAM + (255,), anchor="ms")
        fl = font("Fraunces[SOFT,WONK,opsz,wght].ttf", 104, 800)
        d.text((W / 2 + o, 900 + o), lines[0], font=fl, fill=fill or CREAM + (255,), anchor="ms")
        d.text((W / 2 + o, 1020 + o), lines[1], font=fl, fill=fill or GOLD + (255,), anchor="ms")
        spaced(d, W / 2 + o, 1180 + o, "The Bible, Lived", font("Nunito[wght].ttf", 40, 800), fill or CREAM + (235,), 2)
    txt = with_alpha(shadowed(draw, 8, 170, 4), ease(t0 + 0.15, t0 + 0.65, t))
    return Image.alpha_composite(out, txt)


_yy, _xx = np.ogrid[:H, :W]
VIG = np.clip(1 - 0.56 * np.clip(np.sqrt(((_xx - W / 2) / (W / 2)) ** 2 + ((_yy - H / 2) / (H / 2)) ** 2) - 0.55, 0, 1) ** 1.5, 0, 1)[..., None]


GAMMA = 1.0   # overlay.json "gamma" (p004 night scene: < 1 lifts the shadows a little); 1.0 = the p003 grade unchanged


def grade(im):
    """Light finishing grade: +12% contrast, +12% saturation, soft vignette (the render alone reads brown-on-brown)."""
    from PIL import ImageEnhance
    im = ImageEnhance.Color(ImageEnhance.Contrast(im.convert("RGB")).enhance(1.12)).enhance(1.12)
    a = np.asarray(im, np.float32)
    if GAMMA != 1.0: a = 255.0 * (a / 255.0) ** GAMMA
    return Image.fromarray(np.clip(a * VIG, 0, 255).astype(np.uint8))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("frames"); ap.add_argument("out")
    ap.add_argument("--variant", default="yt"); ap.add_argument("--frames_only"); ap.add_argument("--png")
    a = ap.parse_args()
    ep = pathlib.Path(a.ep); D = json.load(open(ep / "data.json")); O = json.load(open(ep / "overlay.json"))
    global GAMMA; GAMMA = O.get("gamma", 1.0)
    fr = pathlib.Path(a.frames); A = json.load(open(fr / "anchors.json"))
    words = json.load(open(ep / "build/short_words.json"))
    NF = int(round(D["duration"] * FPS))
    HDR, TAG = header_layer(O), tag_layer(O)
    CARDS = [(c, card_layer(c)) for c in O["cards"]]
    CHIPS = [(c, chip_layer(c["text"], c["y"])) for c in O["chips"]]
    hide = [tuple(h) for h in O["captions_hide"]]
    def frame(f):
        t = (f - 1) / FPS
        src = Image.open(fr / f"f_{f:04d}.jpg")
        if src.size != (W, H): src = src.resize((W, H), Image.LANCZOS)   # frames rendered at --scale < 1 (p004: 0.75)
        im = grade(src).convert("RGBA")
        if t >= O["end_t"]:
            return end_card(im, t, O, a.variant, O["end_t"])
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for L in O["labels"]:
            if not (L["t0"] <= t < L["t1"]): continue
            x, y, z = A[str(f)][L["anchor"]]
            if z <= 0: continue
            al = env(t, L["t0"], L["t1"], 0.25, 0.2)
            big = L["big"]
            for sw in L.get("switch", []):
                if t >= sw[0]: big = sw[1]
            cy = min(max(y + L.get("dy", -24), 330 if t > O["header_out"] else 700), 1420)
            pill(d, x + L.get("dx", 0), cy, big, L.get("small", ""), al, L.get("scale", 1.0))
            if L.get("dot", True):
                d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=GOLD + (int(255 * al),), outline=NAVY + (int(255 * al),), width=3)
        im = Image.alpha_composite(im, ov)
        ha = 1 - ease(O["header_out"] - 0.35, O["header_out"], t)
        if ha > 0: im = Image.alpha_composite(im, with_alpha(HDR, ha))
        ta = ease(O["header_out"], O["header_out"] + 0.4, t)
        if ta > 0: im = Image.alpha_composite(im, with_alpha(TAG, ta))
        for c, lay in CARDS + CHIPS:
            e = env(t, c["t0"], c["t1"], 0.3, 0.3)
            if e > 0: im = Image.alpha_composite(im, with_alpha(lay, e))
        cap = Image.new("RGBA", (W, H), (0, 0, 0, 0)); captions(ImageDraw.Draw(cap), t, words, O["highlight"], hide)
        return Image.alpha_composite(im, cap)
    if a.frames_only:
        pathlib.Path(a.png).mkdir(parents=True, exist_ok=True)
        for f in map(int, a.frames_only.split(",")): frame(f).convert("RGB").save(f"{a.png}/o_{f:04d}.jpg", quality=92)
        return
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", str(ep / "build/mix.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
                          "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{D['duration']:.3f}",
                          "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
    for f in range(1, NF + 1):
        p.stdin.write(frame(f).convert("RGB").tobytes())
        if f % 150 == 0: print("frame", f, flush=True)
    p.stdin.close(); p.wait(); print("wrote", a.out)


if __name__ == "__main__":
    main()
