#!/usr/bin/env python3
"""Finish a long (~2 min) 3D pillars Short (p006 covenant ark, p007 timeline): 2D text over the Blender frames, the
mixed audio, H.264 MP4. Reuses the look of tools/pillars/ark_finish.py (cards, chips, pinned labels, Short-style word
captions, end card), with two changes for the 2026-12-16 hook rules: the opening is the hook words only (2-6 huge words,
no kicker, logo or title card) over the moving 3D frame, and small name tags can be pinned to 3D points.

Frames may be rendered at every other frame (blender --step 2): a missing even frame is the 50/50 blend of its two
neighbours, or a copy of the earlier one when a camera cut (data.json shot t0) falls between them.

usage: python3 tools/pillars/long_finish.py EPDIR FRAMES_DIR OUT.mp4 [--variant yt|tt] [--frames_only 1,300 --png DIR]
       [--crf 19] [--base OLD.mp4 --upto N]
--base/--upto (hook rework 2026-12-17): frames 1..N are drawn fresh; frames after N are copied from an earlier master
of the same picture (decoded), so only the re-rendered opening needs Blender frames. The audio is the new mix.
EPDIR holds data.json, overlay.json and build/ (short_words[_tt].json, mix[_tt].wav).
"""
import argparse, json, pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ark_finish as AF
from ark_finish import W, H, FPS, GOLD, CREAM, NAVY, font, ease, env, shadowed, with_alpha, veil, pill, captions, grade
from ark_finish import ImageFilter


def end_card(frame, t, O, variant, t0):
    """ark_finish.end_card, but the reference pill is set in Nunito: Fraunces' flat-top 3 reads as a 5 at phone size
    (owner, 2026-12-16), so no digit on screen is in Fraunces."""
    a = ease(t0, t0 + 0.5, t)
    z = 1 + 0.10 * max(0.0, t - t0) / 3.4
    cw, ch = W / z, H / z
    frame = frame.crop((int((W - cw) / 2), int((H - ch) / 2), int((W + cw) / 2), int((H + ch) / 2))).resize((W, H), Image.BICUBIC)
    bl = frame.filter(ImageFilter.GaussianBlur(18 * a)); dim = Image.new("RGBA", (W, H), (8, 10, 20, int(150 * a)))
    out = Image.alpha_composite(bl.convert("RGBA"), dim)
    E = O["endcard"]; lines = E["lines_" + variant]
    def draw(d, fill, off):
        o = off
        AF.spaced(d, W / 2 + o, 560 + o, E["kicker"], font("Nunito[wght].ttf", 34, 900), fill or GOLD + (255,), 8)
        fr = font("Nunito[wght].ttf", 40, 800); tw = d.textlength(E["ref"], font=fr)
        if not fill:
            d.rounded_rectangle([W / 2 - tw / 2 - 30, 590, W / 2 + tw / 2 + 30, 660], 35, fill=(32, 36, 52, 235), outline=GOLD + (255,), width=3)
            d.text((W / 2, 638), E["ref"], font=fr, fill=CREAM + (255,), anchor="ms")
        fl = font("Fraunces[SOFT,WONK,opsz,wght].ttf", 104, 800)
        for i, ln in enumerate(lines):
            f2 = fl
            while d.textlength(ln, font=f2) > W - 80: f2 = font("Fraunces[SOFT,WONK,opsz,wght].ttf", f2.size - 4, 800)
            d.text((W / 2 + o, 900 + 120 * i + o), ln, font=f2, fill=fill or (CREAM if i == 0 else GOLD) + (255,), anchor="ms")
        AF.spaced(d, W / 2 + o, 1180 + o, "The Bible, Lived", font("Nunito[wght].ttf", 40, 800), fill or CREAM + (235,), 2)
    txt = with_alpha(shadowed(draw, 8, 170, 4), ease(t0 + 0.15, t0 + 0.65, t))
    return Image.alpha_composite(out, txt)


def hook_layer(O):
    hk = O["hook"]
    def draw(d, fill, off):
        o = off; y = hk.get("y", 330)
        for i, (txt, size, col) in enumerate(hk["lines"]):
            while d.textlength(txt, font=font("NunitoBlack-static.ttf", size)) > W - 90: size -= 2   # fit the width
            f = font("NunitoBlack-static.ttf", size)
            d.text((W / 2 + o, y + o), txt, font=f, fill=fill or (GOLD if col == "gold" else CREAM) + (255,), anchor="ms",
                   stroke_width=0 if fill else 6, stroke_fill=NAVY + (255,))
            y += int(size * 1.08)
    return Image.alpha_composite(veil(hk.get("veil", 620), 150), shadowed(draw, 8, 200, 5))


def tag_text(d, x, y, text, a, size=34, col=CREAM):
    f = font("Nunito[wght].ttf", size, 900)
    d.text((x + 3, y + 3), text, font=f, fill=(0, 0, 0, int(170 * a)), anchor="mm")
    d.text((x, y), text, font=f, fill=col + (int(255 * a),), anchor="mm", stroke_width=4, stroke_fill=NAVY + (int(220 * a),))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("frames"); ap.add_argument("out")
    ap.add_argument("--variant", default="yt"); ap.add_argument("--frames_only"); ap.add_argument("--png")
    ap.add_argument("--crf", default="19"); ap.add_argument("--base"); ap.add_argument("--upto", type=int, default=0)
    a = ap.parse_args()
    ep = pathlib.Path(a.ep); D = json.load(open(ep / "data.json")); O = json.load(open(ep / "overlay.json"))
    AF.GAMMA = O.get("gamma", 1.0)
    fr = pathlib.Path(a.frames); A = json.load(open(fr / "anchors.json"))
    sfx = "" if a.variant == "yt" else "_tt"
    words = json.load(open(ep / f"build/short_words{sfx}.json"))
    NF = int(round(D["duration"] * FPS))
    cuts = [s["t0"] for s in D["shots"]]
    HOOK = hook_layer(O); TAG = AF.tag_layer(O)
    CARDS = [(c, AF.card_layer(c)) for c in O["cards"]]
    CHIPS = [(c, AF.chip_layer(c["text"], c["y"], c.get("size", 46))) for c in O["chips"]]
    hide = [tuple(h) for h in O["captions_hide"]]

    def src(f):
        p = fr / f"f_{f:04d}.jpg"
        if p.exists(): return Image.open(p).convert("RGB")
        lo, hi = f - 1, f + 1
        while lo > 1 and not (fr / f"f_{lo:04d}.jpg").exists(): lo -= 1
        while hi < NF and not (fr / f"f_{hi:04d}.jpg").exists(): hi += 1
        A0 = Image.open(fr / f"f_{lo:04d}.jpg").convert("RGB")
        if not (fr / f"f_{hi:04d}.jpg").exists(): return A0
        t_lo, t_hi = (lo - 1) / FPS, (hi - 1) / FPS
        if any(t_lo < c <= t_hi for c in cuts):                     # a camera cut between them: hold, then cut
            t = (f - 1) / FPS
            return A0 if not any(t_lo < c <= t for c in cuts) else Image.open(fr / f"f_{hi:04d}.jpg").convert("RGB")
        k = (f - lo) / (hi - lo)
        return Image.blend(A0, Image.open(fr / f"f_{hi:04d}.jpg").convert("RGB"), k)

    def frame(f):
        t = (f - 1) / FPS
        s = src(f)
        if s.size != (W, H): s = s.resize((W, H), Image.LANCZOS)
        im = grade(s).convert("RGBA")
        if t >= O["end_t"]:
            return end_card(im, t, O, a.variant, O["end_t"])
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for L in O.get("tags", []):
            if not (L["t0"] <= t < L["t1"]): continue
            x, y, z = A[str(f)][L["anchor"]]
            if z <= 0 or not (-200 < x < W + 200): continue
            al = env(t, L["t0"], L["t1"], 0.25, 0.2)
            hw = d.textlength(L["text"], font=font("Nunito[wght].ttf", L.get("size", 34), 900)) / 2 + 30
            tx = min(max(x + L.get("dx", 0), hw), W - hw); ty = min(max(y + L.get("dy", -30), 300), 1440)
            tag_text(d, tx, ty, L["text"], al, L.get("size", 34), GOLD if L.get("gold") else CREAM)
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
            if L.get("dot", True) and 0 < x < W and 0 < y < H:
                d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=GOLD + (int(255 * al),), outline=NAVY + (int(255 * al),), width=3)
        im = Image.alpha_composite(im, ov)
        ha = 1 - ease(O["header_out"] - 0.35, O["header_out"], t)
        if ha > 0:
            z = 0.94 + 0.06 * ease(0, 0.35, t)                       # the hook words punch in over the first 0.35 s
            hk = HOOK if z >= 0.999 else HOOK.resize((int(W * z), int(H * z)), Image.BICUBIC)
            if hk.size != (W, H):
                pad = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pad.alpha_composite(hk, ((W - hk.width) // 2, 0)); hk = pad
            im = Image.alpha_composite(im, with_alpha(hk, ha))
        ta = ease(O["header_out"], O["header_out"] + 0.4, t)
        if ta > 0: im = Image.alpha_composite(im, with_alpha(TAG, ta))
        for c, lay in CARDS + CHIPS:
            e = env(t, c["t0"], c["t1"], 0.3, 0.3)
            if e > 0: im = Image.alpha_composite(im, with_alpha(lay, e))
        cap = Image.new("RGBA", (W, H), (0, 0, 0, 0)); captions(ImageDraw.Draw(cap), t, words, O["highlight"], hide)
        return Image.alpha_composite(im, cap)

    if a.frames_only:
        pathlib.Path(a.png).mkdir(parents=True, exist_ok=True)
        for f in map(int, a.frames_only.split(",")): frame(f).convert("RGB").save(f"{a.png}/o_{f:04d}.jpg", quality=90)
        return
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", str(ep / f"build/mix{sfx}.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", a.crf,
                          "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{D['duration']:.3f}",
                          "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
    base = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", a.base, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                            stdout=subprocess.PIPE) if a.base else None
    for f in range(1, NF + 1):
        old = base.stdout.read(W * H * 3) if base else None
        if base and f > a.upto:
            assert len(old) == W * H * 3, f"base master ended at frame {f}"
            p.stdin.write(old)
        else:
            p.stdin.write(frame(f).convert("RGB").tobytes())
        if f % 300 == 0: print("frame", f, flush=True)
    if base: base.stdout.close(); base.wait()
    p.stdin.close(); p.wait(); print("wrote", a.out)


if __name__ == "__main__":
    main()
