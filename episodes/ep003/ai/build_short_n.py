#!/usr/bin/env python3
"""Assemble an ep003 Short picture (usage: build_short_n.py N, N = 1, 2 or 3) (1080x1920): vertical shots with smooth drift and clips, 0.4 s dissolves."""
import json
from build_track import shot_video, run, dur, OUT, B, FPS
import sys, shots_short
N = sys.argv[1]; SHORT = getattr(shots_short, 'SHORT' + N)
W, H, XF = 1080, 1920, 0.4
T = json.load(open(B / f'short{N}_narration_timings.json')); beats = T['beats']; END = T['duration']
order = []; [order.append(b['scene']) for b in beats if b['scene'] not in order]
start = {sc: (0.0 if i == 0 else [b for b in beats if b['scene'] == sc][0]['start'] - 0.25) for i, sc in enumerate(order)}
segend = {sc: (start[order[i + 1]] + XF if i < len(order) - 1 else END) for i, sc in enumerate(order)}
VMOVES = [('in', 1.00, 1.05, .5, .5, .5, .5), ('rise', 1.06, 1.06, .5, .54, .5, .46), ('out', 1.06, 1.01, .5, .5, .5, .5)]
def scene_of(t): return max((sc for sc in order if start[sc] <= t + 0.2), key=lambda sc: start[sc])
plan = {sc: [] for sc in order}
for s in SHORT: plan[scene_of(s[1])].append(s)
# a scene with no shot of its own (shots dropped for budget) is covered by the previous shot running on
order = [sc for sc in order if plan[sc]]
segend = {sc: (start[order[i + 1]] + XF if i < len(order) - 1 else END) for i, sc in enumerate(order)}
files = []; k = 0
for sc in order:
    shots = plan[sc]; parts = []
    for j, s in enumerate(shots):
        t0 = start[sc] if j == 0 else s[1]; t1 = shots[j + 1][1] if j + 1 < len(shots) else segend[sc]
        f = OUT / f's{N}_shot_{s[0]}.mp4'; print(sc, s[0], f'{t0:.2f}-{t1:.2f}', flush=True)
        shot_video(s[0], k, t1 - t0, f, W=W, H=H, moves=VMOVES); parts.append(f); k += 1
    f = OUT / f's{N}_{order.index(sc)}_{sc}.mp4'
    (OUT / f's{N}_{sc}.txt').write_text(''.join(f"file '{x.name}'\n" for x in parts))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', OUT / f's{N}_{sc}.txt', '-c', 'copy', f)
    files.append(f)
inp = []; [inp.extend(['-i', f]) for f in files]
fc = []; prev = '[0:v]'
for i in range(1, len(files)):
    lab = f'[x{i}]' if i < len(files) - 1 else '[vout]'
    fc.append(f'{prev}[{i}:v]xfade=transition=fade:duration={XF}:offset={start[order[i]]:.3f}{lab}'); prev = lab
run('ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[vout]', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', OUT / f'short{N}_track.mp4')
print('short track', dur(OUT / f'short{N}_track.mp4'))
