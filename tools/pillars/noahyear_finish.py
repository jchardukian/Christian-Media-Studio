#!/usr/bin/env python3
"""Finish the 25-second pillar Shorts p005 (Noah's year in the ark) and p008 (Methuselah and the Flood): all 2D text
over the Blender frames (tools/pillars/noahyear.py, tools/pillars/methuselah.py), then the mixed audio, H.264 MP4.

Reuses tools/pillars/ark_finish.py (grade, cards, chips, pinned labels, Short-style word captions, end card). New here:
- a frame-1 hook header of 2-6 huge words (no kicker/logo), in overlay.json "hook_lines" [[text, size, colour]...];
- p005: a day counter (overlay "counter": runs "DAY n", fixed texts, a strike-through), a month calendar strip
  (overlay "months") and 2D rain (overlay "rain");
- captions keep running over the end card until the narration ends.

usage: python3 tools/pillars/noahyear_finish.py EPDIR FRAMES_DIR OUT.mp4 [--variant yt|tt] [--frames_only 1,300 --png DIR]
       [--mix build/mix_tt.wav --words build/short_words_tt.json]   (p010/p011: per-variant spoken close; defaults unchanged)
A missing frame (a --step 2 render) is a 50/50 blend of its neighbours.
"""
import argparse, json, math, pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ark_finish as AF
from ark_finish import font, ease, env, spaced, shadowed, with_alpha, veil, GOLD, CREAM, NAVY, W, H, FPS

RED = (226, 74, 60)


# ark_finish.end_card with the reference line in Nunito instead of Fraunces (a Fraunces "3" reads as "5" small)
def end_card_nunito(frame, t, O, variant, t0):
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
        fr = font("Nunito[wght].ttf", 40, 900); tw = d.textlength(E["ref"], font=fr)   # digits in Nunito (owner 2026-12-16)
        if not fill:
            d.rounded_rectangle([W / 2 - tw / 2 - 30, 590, W / 2 + tw / 2 + 30, 660], 35, fill=(32, 36, 52, 235), outline=GOLD + (255,), width=3)
            d.text((W / 2, 638), E["ref"], font=fr, fill=CREAM + (255,), anchor="ms")
        fl = font("Fraunces[SOFT,WONK,opsz,wght].ttf", 104, 800)
        d.text((W / 2 + o, 900 + o), lines[0], font=fl, fill=fill or CREAM + (255,), anchor="ms")
        d.text((W / 2 + o, 1020 + o), lines[1], font=fl, fill=fill or GOLD + (255,), anchor="ms")
        spaced(d, W / 2 + o, 1180 + o, "The Bible, Lived", font("Nunito[wght].ttf", 40, 800), fill or CREAM + (235,), 2)
    txt = with_alpha(shadowed(draw, 8, 170, 4), ease(t0 + 0.15, t0 + 0.65, t))
    return Image.alpha_composite(out, txt)


def hook_layer(O):
    lines = O["hook_lines"]

    def draw(d, fill, off):
        y = O.get("hook_y", 300); nxt = O.get("hook_spacing") == "next"   # "next": space by the fitted size of the line below
        for i, ln in enumerate(lines):
            text, size, col = ln[:3]
            if len(ln) > 3: y = ln[3]   # optional explicit baseline (p009, mixed line sizes)
            assert col != "serif" or not any(ch.isdigit() for ch in text), "digits must be in Nunito"
            fnt = font("NunitoBlack-static.ttf", size) if col != "serif" else font("Fraunces[SOFT,WONK,opsz,wght].ttf", size, 800)
            while d.textlength(text, font=fnt) > W - 90 and size > 40:
                size -= 4; fnt = font("NunitoBlack-static.ttf", size) if col != "serif" else font("Fraunces[SOFT,WONK,opsz,wght].ttf", size, 800)
            if nxt and i and len(ln) <= 3: y += int(size * 1.08)
            c = GOLD if col == "gold" else CREAM
            d.text((W / 2 + off, y + off), text, font=fnt, fill=fill or c + (255,), anchor="ms",
                   stroke_width=0 if fill else 6, stroke_fill=NAVY + (255,))
            if not nxt: y += int(size * 1.08)
    return Image.alpha_composite(veil(O.get("hook_veil", 760), 175), shadowed(draw, 8, 200, 5))


def big_text(d, text, y, size, col, a, stroke=8):
    f = font("NunitoBlack-static.ttf", size)
    while d.textlength(text, font=f) > W - 80 and size > 40:
        size -= 4; f = font("NunitoBlack-static.ttf", size)
    d.text((W / 2 + 4, y + 6), text, font=f, fill=(0, 0, 0, int(140 * a)), anchor="ms", stroke_width=stroke, stroke_fill=(0, 0, 0, int(140 * a)))
    d.text((W / 2, y), text, font=f, fill=col + (int(255 * a),), anchor="ms", stroke_width=stroke, stroke_fill=NAVY + (int(255 * a),))
    return f


def counter(d, t, C):
    """C: {"y", "size", "parts": [{"t0","t1","from","to","run":[a,b]} | {"t0","t1","text"}], "strike": [t0, t1]}"""
    for p in C["parts"]:
        if not (p["t0"] <= t < p["t1"]): continue
        a = env(t, p["t0"], p["t1"], 0.2, 0.25)
        if "text" in p:
            txt = p["text"]
        else:
            r0, r1 = p.get("run", [p["t0"], p["t1"]])
            k = min(1.0, max(0.0, (t - r0) / (r1 - r0))); k = 1 - (1 - k) ** 2       # fast, then settles
            txt = "DAY %d" % round(p["from"] + (p["to"] - p["from"]) * k)
        y = p.get("y", C["y"]); size = p.get("size", C["size"])
        f = big_text(d, txt, y, size, tuple(p.get("col", GOLD)), a)
        if p.get("sub"):
            spaced(d, W / 2, y + 62, p["sub"], font("Nunito[wght].ttf", 34, 900), CREAM + (int(240 * a),), 4)
        s = C.get("strike")
        if s and s[0] <= t < s[1] and p.get("strikeable"):
            k = ease(s[0], s[0] + 0.3, t); tw = d.textlength(txt, font=f)
            x0 = W / 2 - tw / 2 - 20; x1 = x0 + (tw + 40) * k; yy = y - size * 0.36
            d.line([(x0, yy + 10), (x1, yy - 10)], fill=RED + (int(255 * a),), width=16)


def months(d, t, M):
    """A calendar strip: one box per month from 600/2 to 601/2 (13 boxes), filled as the year passes."""
    if not (M["t0"] <= t < M["t1"]): return
    a = env(t, M["t0"], M["t1"], 0.25, 0.25)
    labels = [str(m) for m in range(2, 13)] + ["1", "2"]
    n = len(labels); bw, gap = 62, 8; x0 = W / 2 - (n * bw + (n - 1) * gap) / 2; y = M["y"]
    k = min(1.0, max(0.0, (t - M["fill"][0]) / (M["fill"][1] - M["fill"][0])))
    filled = k * (n - 1 + 10 / 30)                     # the last box only to day 27 (10 days past day 17)
    fl = font("NunitoBlack-static.ttf", 30); fy = font("Nunito[wght].ttf", 28, 900)
    for i, lb in enumerate(labels):
        x = x0 + i * (bw + gap); c = max(0.0, min(1.0, filled - i))
        col = (63, 111, 196) if i < 11 else (242, 193, 78)
        d.rounded_rectangle([x + 3, y + 5, x + bw + 3, y + 74], 12, fill=(0, 0, 0, int(110 * a)))
        d.rounded_rectangle([x, y, x + bw, y + 70], 12, fill=NAVY + (int(225 * a),), outline=CREAM + (int(160 * a),), width=2)
        if c > 0:
            d.rounded_rectangle([x + 4, y + 4, x + 4 + (bw - 8) * c, y + 66], 9, fill=col + (int(235 * a),))
        d.text((x + bw / 2, y + 47), lb, font=fl, fill=CREAM + (int(255 * a),), anchor="ms")
    for cx, txt in ((x0 + (11 * (bw + gap) - gap) / 2, "YEAR 600 · MONTH"), (x0 + 11 * (bw + gap) + (2 * bw + gap) / 2, "601")):
        d.text((cx, y - 18), txt, font=fy, fill=GOLD + (int(255 * a),), anchor="ms", stroke_width=5, stroke_fill=NAVY + (int(255 * a),))


_rng = np.random.default_rng(11)
DROPS = [(_rng.uniform(-200, W + 200), _rng.uniform(0, H), _rng.uniform(0.6, 1.0)) for _ in range(260)]


def rain(t, R):
    a = env(t, R["t0"], R["t1"], 0.01, R.get("fade", 0.8))
    if a <= 0: return None
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x, y, s in DROPS:
        v = 2600 * s; yy = (y + v * t) % (H + 200) - 100
        xx = (x - 0.28 * v * t) % (W + 400) - 200
        ln = 70 * s
        d.line([(xx, yy), (xx - 0.28 * ln, yy + ln)], fill=(210, 220, 235, int(85 * a * s)), width=2 if s > 0.8 else 1)
    return im.filter(ImageFilter.GaussianBlur(0.6))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("frames"); ap.add_argument("out")
    ap.add_argument("--variant", default="yt"); ap.add_argument("--frames_only"); ap.add_argument("--png")
    ap.add_argument("--mix", default="build/mix.wav"); ap.add_argument("--words", default="build/short_words.json")
    a = ap.parse_args()
    ep = pathlib.Path(a.ep); D = json.load(open(ep / "data.json")); O = json.load(open(ep / "overlay.json"))
    AF.GAMMA = O.get("gamma", 1.0)
    fr = pathlib.Path(a.frames); A = json.load(open(fr / "anchors.json"))
    words = json.load(open(ep / a.words))
    NF = int(round(D["duration"] * FPS))
    HOOK, TAG = hook_layer(O), AF.tag_layer(O)
    assert not any(ch.isdigit() for c in O["cards"] for ch in c["text"]), "card text is set in Fraunces: no digits"
    CARDS = [(c, AF.card_layer(c)) for c in O["cards"]]
    CHIPS = [(c, AF.chip_layer(c["text"], c["y"], c.get("size", 46))) for c in O["chips"]]
    hide = [tuple(h) for h in O["captions_hide"]]
    narr_end = O["narration_end"]

    def frame(f):
        t = (f - 1) / FPS
        fp = fr / f"f_{f:04d}.jpg"
        if fp.exists(): src = Image.open(fp)
        elif (fr / f"f_{f + 1:04d}.jpg").exists(): src = Image.blend(Image.open(fr / f"f_{f - 1:04d}.jpg"), Image.open(fr / f"f_{f + 1:04d}.jpg"), 0.5)
        else: src = Image.open(fr / f"f_{f - 1:04d}.jpg")
        if src.size != (W, H): src = src.resize((W, H), Image.LANCZOS)
        im = AF.grade(src).convert("RGBA")
        if "rain" in O:
            r = rain(t, O["rain"])
            if r: im = Image.alpha_composite(im, r)
        if t >= O["end_t"]:
            im = end_card_nunito(im, t, O, a.variant, O["end_t"])
        else:
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
            for L in O["labels"]:
                if not (L["t0"] <= t < L["t1"]): continue
                x, y, z = A[str(f)][L["anchor"]]
                if z <= 0: continue
                al = env(t, L["t0"], L["t1"], 0.25, 0.2)
                big, small = L["big"], L.get("small", "")
                for sw in L.get("switch", []):
                    if t >= sw[0]: big = sw[1]; small = sw[2] if len(sw) > 2 else small
                cy = min(max(y + L.get("dy", -24), L.get("ymin", 330)), 1420)
                AF.pill(d, x + L.get("dx", 0), cy, big, small, al, L.get("scale", 1.0))
                if L.get("dot", True) and y + L.get("dy", -24) >= L.get("ymin", 330):   # no dot when the pill is pushed down onto it
                    d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=GOLD + (int(255 * al),), outline=NAVY + (int(255 * al),), width=3)
            if "counter" in O: counter(d, t, O["counter"])
            if "months" in O: months(d, t, O["months"])
            im = Image.alpha_composite(im, ov)
            ha = 1 - ease(O["header_out"] - 0.3, O["header_out"], t)
            if ha > 0: im = Image.alpha_composite(im, with_alpha(HOOK, ha))
            ta = ease(O["header_out"], O["header_out"] + 0.4, t) * (1 - ease(O["end_t"] - 0.3, O["end_t"], t))
            if ta > 0: im = Image.alpha_composite(im, with_alpha(TAG, ta))
            for c, lay in CARDS + CHIPS:
                e = env(t, c["t0"], c["t1"], 0.3, 0.3)
                if e > 0: im = Image.alpha_composite(im, with_alpha(lay, e))
        if t < narr_end:
            cap = Image.new("RGBA", (W, H), (0, 0, 0, 0)); AF.captions(ImageDraw.Draw(cap), t, words, O["highlight"], hide)
            im = Image.alpha_composite(im, cap)
        return im

    if a.frames_only:
        pathlib.Path(a.png).mkdir(parents=True, exist_ok=True)
        for f in map(int, a.frames_only.split(",")): frame(f).convert("RGB").save(f"{a.png}/o_{f:04d}.jpg", quality=90)
        return
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", str(ep / a.mix), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
                          "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{D['duration']:.3f}",
                          "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
    for f in range(1, NF + 1):
        p.stdin.write(frame(f).convert("RGB").tobytes())
        if f % 150 == 0: print("frame", f, flush=True)
    p.stdin.close(); p.wait(); print("wrote", a.out)


if __name__ == "__main__":
    main()
