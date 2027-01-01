#!/usr/bin/env python3
"""Hook rework 2027-01-01 (coordinator's Ark-study rules: frame-1 text <= 8 words on 2 lines, famous name first + a
number + a question; the first spoken sentence matches it word for word from 0.05 s). Splices build/hook_raw.wav
(tools/narrate.py --script build/hook_script.json --out hook_raw) over the first beat of both placed takes; every later
beat stays where it was. Also rewrites the first beat's text in script.json / script_tt.json.
usage: python3 tools/pillars/objm_rehook.py EPDIR"""
import json, pathlib, sys, numpy as np, soundfile as sf
ep = pathlib.Path(sys.argv[1]); B = ep / "build"
h, sr = sf.read(B / "hook_raw.wav"); HT = json.load(open(B / "hook_raw_timings.json"))["beats"][0]
h = h[int((HT["start"]) * sr): int(HT["end"] * sr)]; sh = 0.05 - HT["start"]
text = json.load(open(B / "hook_script.json"))["beats"][0]["text"]
for sfx in ("", "_tt"):
    y, sr2 = sf.read(B / f"short_narration{sfx}.wav"); assert sr2 == sr
    T = json.load(open(B / f"short_narration{sfx}_timings.json"))
    b0, b1 = T["beats"][0], T["beats"][1]
    assert 0.05 + len(h) / sr < b1["start"] - 0.1, "hook runs into beat 2"
    y[: int((b1["start"] - 0.02) * sr)] = 0.0; i = int(0.05 * sr); y[i:i + len(h)] = h
    b0["start"] = 0.05; b0["end"] = round(0.05 + len(h) / sr, 3)
    b0["sentences"] = [{"text": s["text"], "start": round(s["start"] + sh, 3), "end": round(s["end"] + sh, 3)} for s in HT["sentences"]]
    sf.write(B / f"short_narration{sfx}.wav", y, sr); json.dump(T, open(B / f"short_narration{sfx}_timings.json", "w"), indent=1, ensure_ascii=False)
    S = json.load(open(ep / f"script{sfx}.json")); S["beats"][0]["text"] = text
    S["note"] = S["note"].split(" Hook reworked")[0] + " Hook reworked 2027-01-01 (Ark-study rules): '" + text + "'"
    json.dump(S, open(ep / f"script{sfx}.json", "w"), indent=1, ensure_ascii=False)
    print(sfx or "yt", b0["sentences"])
