#!/usr/bin/env python3
"""Add the end-card tail: 8 s of silence after the narration (music and the end card play over it). Idempotent."""
import json, pathlib, numpy as np, soundfile as sf
B = pathlib.Path(__file__).resolve().parents[1] / 'build'; PAD = 8.0
T = json.load(open(B / 'narration_timings.json'))
if 'end_pad' not in T:
    y, sr = sf.read(B / 'narration.wav'); T['end_card_start'] = round(T['duration'] - 1.0, 3)
    sf.write(B / 'narration.wav', np.concatenate([y, np.zeros(int(PAD * sr), y.dtype)]), sr)
    T['duration'] = round(T['duration'] + PAD, 3); T['end_pad'] = PAD
    (B / 'narration_timings.json').write_text(json.dumps(T, indent=1, ensure_ascii=False))
print('duration', T['duration'], 'end card from', T['end_card_start'])
