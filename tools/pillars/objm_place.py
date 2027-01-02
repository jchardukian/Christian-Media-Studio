#!/usr/bin/env python3
"""Object-mystery Shorts (p010 Goliath's armor, p011 the bronze Sea, 2027-01-01): trim the narration's lead-in so the
first word lands at 0.05 s (as p008), pad to the Short's duration, and shift the timings. Does both the YouTube
(build/short_narration_raw*) and TikTok (build/short_narration_tt_raw*) takes; they differ only in the last beat.
usage: python3 tools/pillars/objm_place.py EPDIR DURATION"""
import json, pathlib, sys, numpy as np, soundfile as sf
ep = pathlib.Path(sys.argv[1]); DUR = float(sys.argv[2]); B = ep / "build"
for raw, out in (("short_narration_raw", "short_narration"), ("short_narration_tt_raw", "short_narration_tt")):
    y, sr = sf.read(B / f"{raw}.wav"); T = json.load(open(B / f"{raw}_timings.json"))
    sh = T["beats"][0]["sentences"][0]["start"] - 0.05
    y = y[int(sh * sr):]; o = np.zeros(int(DUR * sr)); o[:min(len(y), len(o))] = y[:len(o)]
    for b in T["beats"]:
        b["start"] = round(b["start"] - sh, 3); b["end"] = round(b["end"] - sh, 3)
        for s in b["sentences"]: s["start"] = round(s["start"] - sh, 3); s["end"] = round(s["end"] - sh, 3)
    assert T["beats"][-1]["end"] < DUR - 0.4, "narration runs into the tail"
    T["duration"] = DUR; T["lead_trim_s"] = round(sh, 3)
    sf.write(B / f"{out}.wav", o, sr); json.dump(T, open(B / f"{out}_timings.json", "w"), indent=1, ensure_ascii=False)
    print(out, [(b["id"], b["start"], b["end"]) for b in T["beats"]])
