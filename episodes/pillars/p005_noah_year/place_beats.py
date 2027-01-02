#!/usr/bin/env python3
"""Place each narration beat of build/short_narration_raw.wav at a fixed start time (the 3D timeline was rendered to
these times), so a reworded hook/reveal does not shift the picture. Writes build/short_narration.wav + timings.
Starts: n1 0.05 (first word at the very start), n2 4.30, n3 7.80, n4 15.40, n5 at n4's end + 0.38 s."""
import json, pathlib, numpy as np, soundfile as sf
B = pathlib.Path(__file__).resolve().parent / "build"
y, sr = sf.read(B / "short_narration_raw.wav"); T = json.load(open(B / "short_narration_raw_timings.json"))
fixed = {"n1": 0.05, "n2": 4.30, "n3": 7.80, "n4": 15.40}
out = np.zeros(int(24.5 * sr)); t_prev = 0.0
for b in T["beats"]:
    st = fixed.get(b["id"], t_prev + 0.38); assert st >= t_prev, b["id"]
    seg = y[int(b["start"] * sr): int(b["end"] * sr)]; i = int(st * sr); out[i:i + len(seg)] = seg[: len(out) - i]
    sh = st - b["start"]; b["start"] = round(st, 3); b["end"] = round(b["end"] + sh, 3)
    for s in b["sentences"]: s["start"] = round(s["start"] + sh, 3); s["end"] = round(s["end"] + sh, 3)
    t_prev = b["end"]
T["duration"] = 24.5; T["placed"] = {k: v for k, v in fixed.items()}
sf.write(B / "short_narration.wav", out, sr)
json.dump(T, open(B / "short_narration_timings.json", "w"), indent=1, ensure_ascii=False)
print([(b["id"], b["start"], b["end"]) for b in T["beats"]])
