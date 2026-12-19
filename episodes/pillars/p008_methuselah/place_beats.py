#!/usr/bin/env python3
"""Hook rework 2026-12-17: place each beat of build/short_narration_raw.wav (tools/narrate.py --speed 1.12 --tight
--pause_sentence 0.15 --tail 0.8) at a fixed start. The new hook ("The Bible's oldest man died the year of the Flood.
Did he drown?") is 0.62 s longer than the old one, so every later beat (and the 3D timeline in data.json, the
overlay and the SFX cues) moves 0.6 s later than in the first cut. Writes build/short_narration.wav + timings."""
import json, pathlib, numpy as np, soundfile as sf
B = pathlib.Path(__file__).resolve().parent / "build"
SHIFT, DUR = 0.6, 25.8
OLD = {"m2": 3.953, "m3": 7.445, "m4": 10.444, "m5": 13.386, "m6": 16.142, "m7": 21.251}   # first cut's starts
fixed = {"m1": 0.05, **{k: round(v + SHIFT, 3) for k, v in OLD.items()}}
y, sr = sf.read(B / "short_narration_raw.wav"); T = json.load(open(B / "short_narration_raw_timings.json"))
out = np.zeros(int(DUR * sr)); t_prev = -1.0
for b in T["beats"]:
    st = fixed[b["id"]]; assert st >= t_prev + 0.15, b["id"]
    seg = y[int(b["start"] * sr): int(b["end"] * sr)]; i = int(st * sr); out[i:i + len(seg)] = seg[: len(out) - i]
    sh = st - b["start"]; b["start"] = round(st, 3); b["end"] = round(b["end"] + sh, 3)
    for s in b["sentences"]: s["start"] = round(s["start"] + sh, 3); s["end"] = round(s["end"] + sh, 3)
    t_prev = b["end"]
assert t_prev < DUR - 0.4
T["duration"] = DUR; T["placed"] = fixed
sf.write(B / "short_narration.wav", out, sr)
json.dump(T, open(B / "short_narration_timings.json", "w"), indent=1, ensure_ascii=False)
print([(b["id"], b["start"], b["end"]) for b in T["beats"]])
