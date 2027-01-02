#!/usr/bin/env python3
"""Hook rework 2026-12-17: the hook's first word moves from 0.25 s to 0.05 s (checklist rule 1: first words at 0 s).
Moves a1 ("Adam was still alive when Noah's father was born. How is that possible?") 0.2 s earlier in
build/short_narration[_tt].wav, shifts its timings and caption words; everything from a2 on is untouched.
Accuracy hedge (review 2026-12-17): a2's second sentence "Genesis' own numbers say so." becomes "Genesis' Hebrew
numbers say so." (Kokoro bm_george, speed 1.12, trimmed as tools/narrate.py does), placed at 9.50 s, so the hook is
tied to the Hebrew (Masoretic) ages within 12 s; a3 (12.133 s) on is untouched.
Old files kept as *_v1."""
import json, pathlib, shutil, numpy as np, soundfile as sf
B = pathlib.Path(__file__).resolve().parent / "build"
NEW = 0.05
S2_TEXT, S2_AT = "Genesis' Hebrew numbers say so.", 9.50
import sys; sys.path.insert(0, str(B.parents[3] / "tools")); from narrate import tts_text
from kokoro_onnx import Kokoro
_k = Kokoro(str(B.parents[3] / ".cache/kokoro-v1.0.onnx"), str(B.parents[3] / ".cache/voices-v1.0.bin"))
_a, _sr = _k.create(tts_text(S2_TEXT), voice="bm_george", speed=1.12, lang="en-gb")
_nz = np.where(np.abs(_a) > 0.004)[0]; S2 = _a[max(0, _nz[0] - 240): _nz[-1] + 600]
for v in ("", "_tt"):
    files = [B / f"short_narration{v}.wav", B / f"short_narration{v}_timings.json", B / f"short_words{v}.json", B / f"short_timings_sfx{v}.json"]
    for p in files:
        old = p.with_name(p.stem + "_v1" + p.suffix)
        if not old.exists(): shutil.copy(p, old)
    y, sr = sf.read(files[0].with_name(files[0].stem + "_v1.wav"))
    T = json.load(open(files[1].with_name(files[1].stem + "_v1.json")))
    a1, a2 = T["beats"][0], T["beats"][1]; assert a1["id"] == "a1" and a2["id"] == "a2"
    sh = NEW - a1["start"]
    seg = y[int(a1["start"] * sr): int(a1["end"] * sr)].copy()
    out = y.copy(); out[: int(a2["start"] * sr) - 1] = 0
    i = int(NEW * sr); out[i: i + len(seg)] = seg
    a1.update(start=round(NEW, 3), end=round(a1["end"] + sh, 3),
              sentences=[dict(s, start=round(s["start"] + sh, 3), end=round(s["end"] + sh, 3)) for s in a1["sentences"]])
    assert _sr == sr; s2 = a2["sentences"][1]; a3 = T["beats"][2]
    out[int(s2["start"] * sr): int(a3["start"] * sr) - 1] = 0
    i = int(S2_AT * sr); out[i: i + len(S2)] = S2; e2 = S2_AT + len(S2) / sr; assert e2 < a3["start"] - 0.2
    s2.update(text=S2_TEXT, start=S2_AT, end=round(e2, 3)); a2["end"] = round(e2, 3)
    sf.write(files[0], out, sr); json.dump(T, open(files[1], "w"), indent=1, ensure_ascii=False)
    W = json.load(open(files[2].with_name(files[2].stem + "_v1.json")))
    for w in W:
        if w["s"] < a2["start"] - 0.1: w["s"] = round(max(0.0, w["s"] + sh), 3); w["e"] = round(w["e"] + sh, 3)
    json.dump(W, open(files[2], "w"), indent=1, ensure_ascii=False)
    S = json.load(open(files[3].with_name(files[3].stem + "_v1.json"))); S["beats"] = T["beats"]
    json.dump(S, open(files[3], "w"), indent=1, ensure_ascii=False)
    print(v or "yt", a1["start"], a1["end"], a2["start"], W[:3])
