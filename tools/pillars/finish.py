#!/usr/bin/env python3
"""Finish a pillars Short: 2D header (race-Short text frame), end caption, original music bed + at most 2 chimes,
loudness -14 LUFS / true peak <= -2.0 dBTP, H.264 MP4.

usage: python3 tools/pillars/finish.py DATA.json FRAMES_DIR OUT.mp4 [--keep]
FRAMES_DIR holds f_0001.jpg ... and render_info.json from tools/pillars/pillars.py.
DATA.json optional keys: kicker, hook (a big number line above the title, e.g. "969 YEARS": the opening frame leads with
the number), title, subline, header_out_t (s), end_caption, end_caption_t (s), end_caption_y (px, default 1560), end_caption2 + end_caption2_t (a second
caption that replaces the first), chimes [[t, freq], ...].
"""
import argparse, json, os, pathlib, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf, mido
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from sfx_mix import chime, SR  # noqa: E402  (procedural chime, same as every other Short)
FONTS = ROOT / "assets/fonts"
SF2 = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
GOLD, CREAM, NAVY = (242, 193, 78), (251, 243, 228), (11, 16, 34)


def font(name, size, wght=None):
    f = ImageFont.truetype(str(FONTS / name), size)
    if wght:
        try:
            f.set_variation_by_axes([min(144, size), wght, 0, 0] if name.startswith("Fraunces") else [wght])
        except Exception:
            pass
    return f


def spaced(d, xy, s, f, fill, spacing, anchor_center=True):
    w = sum(d.textlength(c, font=f) for c in s) + spacing * (len(s) - 1)
    x = xy[0] - w / 2 if anchor_center else xy[0]
    for c in s:
        d.text((x, xy[1]), c, font=f, fill=fill, anchor="ls"); x += d.textlength(c, font=f) + spacing


def header_png(D, W, H, path):
    S = 2; im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    # soft navy veil behind the header so it reads over bright sky
    veil = Image.new("L", (W * S, H * S), 0); vd = ImageDraw.Draw(veil)
    hook = D.get("hook"); vh = 640 if hook else 560
    for y in range(0, vh * S):
        a = int(160 * (1 - y / (vh * S)) ** 1.6); vd.line([(0, y), (W * S, y)], fill=a)
    im.paste(Image.new("RGBA", im.size, NAVY + (255,)), (0, 0), veil)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    d = ImageDraw.Draw(im)
    kf = font("Nunito[wght].ttf", 30 * S, 900); tf = font("Fraunces[SOFT,WONK,opsz,wght].ttf", 78 * S, 800)
    sf_ = font("Nunito[wght].ttf", 30 * S, 800)
    cx = W * S // 2
    ys = (222, 0, 312, 362) if not hook else (214, 372, 456, 504)   # kicker, hook, title, subline baselines
    hf = font("NunitoBlack-static.ttf", 150 * S)
    if hook:
        while d.textlength(hook, font=hf) > 980 * S: hf = font("NunitoBlack-static.ttf", int(hf.size * 0.95))
    if not hook: ys = (262, 0, 352, 404)
    for dd, fill in ((sd, (0, 0, 0, 200)), (d, None)):
        off = 4 * S if dd is sd else 0
        spaced(dd, (cx + off, ys[0] * S + off), D.get("kicker", "THE BIBLE, LIVED"), kf, fill or GOLD + (255,), 7 * S)
        if hook:
            dd.text((cx + off, ys[1] * S + off), hook, font=hf, fill=fill or GOLD + (255,), anchor="ms")
        dd.text((cx + off, ys[2] * S + off), D["title"], font=tf, fill=fill or CREAM + (255,), anchor="ms")
        dd.text((cx + off, ys[3] * S + off), D.get("subline", ""), font=sf_, fill=fill or (CREAM + (225,)), anchor="ms")
    sh = sh.filter(ImageFilter.GaussianBlur(6 * S))
    out = Image.alpha_composite(sh, im)
    out.resize((W, H), Image.LANCZOS).save(path)


def caption_png(text, W, H, path, y=1560):
    S = 2; im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = font("NunitoBlack-static.ttf", 50 * S)
    while d.textlength(text, font=f) > 940 * S: f = font("NunitoBlack-static.ttf", int(f.size * 0.95))
    tw = d.textlength(text, font=f); pad = 34 * S
    box = [W * S / 2 - tw / 2 - pad, (y - 62) * S, W * S / 2 + tw / 2 + pad, (y + 26) * S]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle(box, radius=44 * S, fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(14 * S)); im = Image.alpha_composite(im, sh); d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, radius=44 * S, fill=NAVY + (235,), outline=GOLD + (255,), width=3 * S)
    d.text((W * S / 2, (y - 18) * S), text, font=f, fill=GOLD + (255,), anchor="mm")
    im.resize((W, H), Image.LANCZOS).save(path)


def music(dur, finale_t, out_wav, td):
    """Original bed: piano 8ths + strings + bass, D major 'story' progression, swelling to a held chord at the finale."""
    bpm = 84; beat = 60 / bpm; bar = 4 * beat
    prog = [[50, 54, 57, 62, 66], [47, 54, 59, 62, 66], [43, 50, 55, 59, 62], [45, 52, 57, 61, 64]]  # D Bm G A
    mid = mido.MidiFile(ticks_per_beat=480); ev = {"piano": [], "pad": [], "bass": [], "bell": []}
    chans = {"piano": (0, 0, 96), "pad": (1, 49, 70), "bass": (2, 48, 64), "bell": (3, 14, 58)}  # piano, strings, strings, tubular bells
    t = 0.0; b = 0; rnd = np.random.default_rng(11)
    while t < finale_t - 0.05:
        notes = prog[b % 4]; vel = 52 + int(8 * t / finale_t)
        for n in notes[1:4]: ev["pad"] += [(t, "on", 1, n, vel - 12), (t + bar * 0.98, "off", 1, n, 0)]
        root = notes[0] - 12; ev["bass"] += [(t, "on", 2, root, vel - 6), (t + bar * 0.97, "off", 2, root, 0)]
        for i, idx in enumerate([0, 2, 3, 4, 3, 2, 4, 3]):
            tt = t + i * beat / 2
            if tt >= finale_t - 0.05: break
            n = notes[idx] + 12; v = vel + int(rnd.integers(-5, 6)) - (6 if i % 2 else 0)
            ev["piano"] += [(tt, "on", 0, n, v), (tt + beat * 0.9, "off", 0, n, 0)]
        t += bar; b += 1
    # finale: held D(add9) voicing, low octave + high melody note
    end = dur + 0.5
    for n in (38, 50, 57, 62, 64, 66, 69):
        ch = 2 if n < 45 else 1
        ev["pad" if ch == 1 else "bass"] += [(finale_t, "on", ch, n, 66), (end, "off", ch, n, 0)]
    for k, n in enumerate((74, 78, 81, 86)):
        tt = finale_t + k * beat / 2; ev["piano"] += [(tt, "on", 0, n, 70 - 4 * k), (end, "off", 0, n, 0)]
    for name, (ch, prg, vol) in chans.items():
        tr = mido.MidiTrack(); mid.tracks.append(tr)
        if name == "piano": tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm)))
        tr += [mido.Message("program_change", channel=ch, program=prg, time=0),
               mido.Message("control_change", channel=ch, control=91, value=85, time=0),
               mido.Message("control_change", channel=ch, control=7, value=vol, time=0)]
        last = 0.0
        for s, kind, c, n, v in sorted(ev[name], key=lambda e: (e[0], e[1] == "on")):
            ticks = int(round((s - last) / beat * 480)); last += ticks * beat / 480
            tr.append(mido.Message("note_on" if kind == "on" else "note_off", channel=c, note=n, velocity=v, time=max(0, ticks)))
    midp = f"{td}/m.mid"; raw = f"{td}/m_raw.wav"; mid.save(midp)
    subprocess.run(["fluidsynth", "-ni", "-g", "0.7", "-r", str(SR), "-F", raw, SF2, midp], check=True, capture_output=True)
    x, sr = sf.read(raw); x = x if x.ndim == 2 else np.stack([x, x], 1)
    n = int(dur * SR); x = np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n]
    tt = np.arange(n) / SR
    x *= np.minimum(1, tt / 0.25)[:, None] * np.clip((dur - tt) / 1.3, 0, 1)[:, None]   # tiny fade-in (music starts on frame 0), fade-out
    sf.write(out_wav, x, SR)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("data"); ap.add_argument("frames"); ap.add_argument("out")
    a = ap.parse_args()
    D = json.load(open(a.data)); info = json.load(open(os.path.join(a.frames, "render_info.json")))
    W, H, FPS, dur = D.get("w", 1080), D.get("h", 1920), D.get("fps", 30), info["duration"]
    fin = info["finale"]
    with tempfile.TemporaryDirectory() as td:
        header_png(D, W, H, f"{td}/header.png")
        cap_t = D.get("end_caption_t", fin["label"] + 0.2)
        cy = D.get("end_caption_y", 1560)   # 1560 = lower third; ~300 = in the sky above the hero (clear of its ruler)
        caption_png(D.get("end_caption", "THE LONGEST LIFE IN THE BIBLE"), W, H, f"{td}/cap.png", y=cy)
        cap2 = D.get("end_caption2"); cap2_t = D.get("end_caption2_t", cap_t + 1.8)
        caption_png(cap2 or " ", W, H, f"{td}/cap2.png", y=cy)
        music(dur, fin["top_found"] - 0.15, f"{td}/music.wav", td)
        x, _ = sf.read(f"{td}/music.wav")
        chimes = D.get("chimes", [[0.25, 660], [fin["top_found"], 880]])[:2]   # owner cap: 2 chimes at most
        for t0, f in chimes:
            c = np.asarray(chime(f)) * 0.9; i = int(t0 * SR); m = min(len(c), len(x) - i)
            x[i:i + m] += c[:m, None]
        sf.write(f"{td}/mix.wav", x, SR)
        # two-pass loudnorm to -14 LUFS / -2.0 dBTP
        p = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{td}/mix.wav", "-af", "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json",
                            "-f", "null", "-"], capture_output=True, text=True)
        m = json.loads(p.stderr[p.stderr.rfind("{"):])
        ln = (f"loudnorm=I=-14:TP=-2.0:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
              f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{td}/mix.wav", "-af", ln + ",aresample=48000", "-ar", "48000", f"{td}/final.wav"], check=True)
        hdr_out = D.get("header_out_t", fin["wide"] - 0.6)   # header leaves before the wide shot / crown would collide with it
        fc = (f"[1:v]format=rgba,fade=t=out:st={hdr_out:.2f}:d=0.5:alpha=1[hd];[0:v][hd]overlay=0:0[v1];[2:v]format=rgba,fade=t=in:st={cap_t:.2f}:d=0.5:alpha=1")
        if cap2:   # the first caption hands over to the second
            fc += (f",fade=t=out:st={cap2_t:.2f}:d=0.35:alpha=1[cap];[v1][cap]overlay=0:0:shortest=1[v2];"
                   f"[4:v]format=rgba,fade=t=in:st={cap2_t + 0.15:.2f}:d=0.4:alpha=1[cap2];[v2][cap2]overlay=0:0:shortest=1,format=yuv420p[v]")
        else:
            fc += "[cap];[v1][cap]overlay=0:0:shortest=1,format=yuv420p[v]"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(a.frames, "f_%04d.jpg"),
                        "-loop", "1", "-framerate", str(FPS), "-i", f"{td}/header.png",
                        "-loop", "1", "-framerate", str(FPS), "-i", f"{td}/cap.png", "-i", f"{td}/final.wav",
                        "-loop", "1", "-framerate", str(FPS), "-i", f"{td}/cap2.png",
                        "-filter_complex", fc, "-map", "[v]", "-map", "3:a", "-frames:v", str(info["frames"]),
                        "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-profile:v", "high", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", a.out], check=True)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
