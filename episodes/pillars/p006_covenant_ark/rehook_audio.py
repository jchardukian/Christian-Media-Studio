#!/usr/bin/env python3
"""Hook rework 2026-12-17: put the new c1 (build/c1_raw.wav, narrated from build/c1_script.json with
tools/narrate.py --speed 1.12 --tight --pause_sentence 0.25) into the existing 126.3 s narration tracks.
c1 now starts at 0.05 s (first word at the very start) and c2 ("It was smaller than most people picture.", same
audio) moves from 9.141 s to 8.70 s so there is no long pause in the first 10 s. Everything from c3 (11.88 s) on is
untouched. Writes build/short_narration[_tt].wav and build/short_narration[_tt]_timings.json (old ones kept as *_v1)."""
import json, pathlib, shutil, numpy as np, soundfile as sf
B = pathlib.Path(__file__).resolve().parent / "build"
C1_AT, C2_AT = 0.05, 8.70
c1, sr = sf.read(B / "c1_raw.wav"); C = json.load(open(B / "c1_raw_timings.json"))["beats"][0]
for v in ("", "_tt"):
    wav, tim = B / f"short_narration{v}.wav", B / f"short_narration{v}_timings.json"
    for p in (wav, tim):
        old = p.with_name(p.stem + "_v1" + p.suffix)
        if not old.exists(): shutil.copy(p, old)
    y, sr2 = sf.read(wav.with_name(wav.stem + "_v1.wav")); assert sr2 == sr
    T = json.load(open(tim.with_name(tim.stem + "_v1.json")))
    b1, b2, b3 = T["beats"][:3]; assert b2["id"] == "c2" and b3["id"] == "c3"
    seg2 = y[int(b2["start"] * sr): int(b2["end"] * sr)].copy()
    out = y.copy(); out[: int(b3["start"] * sr) - 1] = 0
    seg1 = c1[int(C["start"] * sr): int(C["end"] * sr)]
    i = int(C1_AT * sr); out[i: i + len(seg1)] = seg1
    i = int(C2_AT * sr); out[i: i + len(seg2)] = seg2
    assert C1_AT + len(seg1) / sr < C2_AT and C2_AT + len(seg2) / sr < b3["start"]
    sh1 = C1_AT - C["start"]; nb1 = dict(C, start=round(C1_AT, 3), end=round(C["end"] + sh1, 3),
                                          sentences=[dict(s, start=round(s["start"] + sh1, 3), end=round(s["end"] + sh1, 3)) for s in C["sentences"]])
    sh2 = C2_AT - b2["start"]; b2.update(start=round(C2_AT, 3), end=round(b2["end"] + sh2, 3),
                                         sentences=[dict(s, start=round(s["start"] + sh2, 3), end=round(s["end"] + sh2, 3)) for s in b2["sentences"]])
    T["beats"][0] = nb1
    sf.write(wav, out, sr); json.dump(T, open(tim, "w"), indent=1, ensure_ascii=False)
    print(v or "yt", [(b["id"], b["start"], b["end"]) for b in T["beats"][:3]])
