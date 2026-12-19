#!/usr/bin/env python3
"""The free short cut of v026 ($0, from the same render): drops beats a4-a5 (Genesis 6:3 and "Readers still debate…"),
i.e. data.json cuts.cut1 .. cuts.cut2, both snapped to frame boundaries. The picture is cut from a finished master
(nothing on screen straddles the cut points: see make_overlay.py), the narration is cut at the same points, and the
music and sound cues are rebuilt for the shorter timeline (a whoosh covers the join).
usage: python3 episodes/pillars/p009_adam_to_80/make_bcut.py MASTER.mp4 OUT.mp4"""
import json, pathlib, subprocess, sys
import numpy as np, soundfile as sf
EP = pathlib.Path(__file__).resolve().parent; B = EP / "build"; ROOT = EP.parents[2]
src, out = sys.argv[1], sys.argv[2]
D = json.load(open(EP / "data.json")); FPS = D["fps"]
c1 = round(D["cuts"]["cut1"] * FPS) / FPS; c2 = round(D["cuts"]["cut2"] * FPS) / FPS; gap = c2 - c1
dur_b = round(D["duration"] - gap, 4)
# narration
y, sr = sf.read(B / "short_narration_pad.wav")
yb = np.concatenate([y[: int(round(c1 * sr))], y[int(round(c2 * sr)):]])[: int(round(dur_b * sr))]
sf.write(B / "short_b_narration_pad.wav", yb, sr)
# timings + cues for the short timeline
T = json.load(open(B / "short_timings_sfx.json"))
sh = lambda t: t if t < c1 else t - gap
beats = []
for b in T["beats"]:
    if b["id"] in ("a4", "a5"): continue
    b = json.loads(json.dumps(b)); b["start"] = round(sh(b["start"]), 3); b["end"] = round(sh(b["end"]), 3)
    for s in b["sentences"]: s["start"] = round(sh(s["start"]), 3); s["end"] = round(sh(s["end"]), 3)
    beats.append(b)
cues = [dict(e, t=round(sh(e["t"]), 3)) for e in T["ark_sfx"] if e["t"] < c1 - 0.3 or e["t"] >= c2]
cues.append({"kind": "whoosh", "t": round(c1 - 0.25, 3), "g": 0.24, "d": 0.8})
T2 = dict(T, beats=beats, duration=dur_b, ark_sfx=sorted(cues, key=lambda e: e["t"]), bcut={"cut1": c1, "cut2": c2})
json.dump(T2, open(B / "short_b_timings_sfx.json", "w"), indent=1, ensure_ascii=False)
run = lambda *a: subprocess.run([sys.executable, *a], check=True, cwd=ROOT)
run("tools/music.py", str(EP.relative_to(ROOT)), "--timings", "short_b_timings_sfx.json", "--out", "music_b.wav")
run("tools/sfx_mix.py", str(EP.relative_to(ROOT)), "--timings", "short_b_timings_sfx.json", "--narration", "short_b_narration_pad.wav",
    "--music", "music_b.wav", "--out", "mix_b.wav", "--events", "ark")
fc = (f"[0:v]trim=start=0:end={c1:.4f},setpts=PTS-STARTPTS[a];[0:v]trim=start={c2:.4f},setpts=PTS-STARTPTS[b];"
      f"[a][b]concat=n=2:v=1:a=0[v]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", str(B / "mix_b.wav"), "-filter_complex", fc, "-map", "[v]", "-map", "1:a",
                "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                "-ar", "48000", "-t", f"{dur_b:.3f}", "-movflags", "+faststart", out], check=True)
print("wrote", out, "cut", c1, "->", c2, "duration", dur_b)
