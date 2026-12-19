#!/usr/bin/env python3
"""v026 / p009: trim the narration's 0.25 s lead-in to 0.05 s (the hook is spoken from 0.05 s, as p008), keep every pause
of tools/narrate.py (--tight --speed 1.13 --pause_sentence 0.14 --tail 0.7, the verse house settings). Writes
build/short_narration.wav + build/short_narration_timings.json (the 3D timeline in data.json follows these times)."""
import json, pathlib, numpy as np, soundfile as sf
B = pathlib.Path(__file__).resolve().parent / "build"
TRIM = 0.20
y, sr = sf.read(B / "short_narration_raw.wav"); T = json.load(open(B / "short_narration_raw_timings.json"))
out = y[int(TRIM * sr):]
for b in T["beats"]:
    b["start"] = round(b["start"] - TRIM, 3); b["end"] = round(b["end"] - TRIM, 3)
    for s in b["sentences"]: s["start"] = round(s["start"] - TRIM, 3); s["end"] = round(s["end"] - TRIM, 3)
T["duration"] = round(len(out) / sr, 3); T["lead_trim_s"] = TRIM
sf.write(B / "short_narration.wav", out, sr)
json.dump(T, open(B / "short_narration_timings.json", "w"), indent=1, ensure_ascii=False)
print(T["duration"], [(b["id"], b["start"], b["end"]) for b in T["beats"]])
