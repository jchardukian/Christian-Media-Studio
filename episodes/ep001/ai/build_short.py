#!/usr/bin/env python3
"""Assemble the ep001 Short v6 picture (1080x1920): illustrated vertical shots with smooth drift, the v4 Short's own
frames for the smath scene, 0.4 s dissolves. Overlay and audio are added by finish_short.sh."""
import json
from build_track import shot_video, run, dur, OUT, B, FPS
from shots import SHORT
W, H, XF = 1080, 1920, 0.4
T = json.load(open(B / 'short_narration_timings.json')); beats = T['beats']; END = T['duration']
order = []; [order.append(b['scene']) for b in beats if b['scene'] not in order]
start = {sc: (0.0 if i == 0 else [b for b in beats if b['scene'] == sc][0]['start'] - 0.25) for i, sc in enumerate(order)}
segend = {sc: (start[order[i + 1]] + XF if i < len(order) - 1 else END) for i, sc in enumerate(order)}
V4 = B / 'v4/short.mp4'
VMOVES = [('in', 1.00, 1.05, .5, .5, .5, .5), ('rise', 1.06, 1.06, .5, .54, .5, .46), ('out', 1.06, 1.01, .5, .5, .5, .5)]
files = []
for k, (sc, s) in enumerate(zip(order, SHORT)):
    f = OUT / f'short_{k}_{sc}.mp4'; d = segend[sc] - start[sc]
    print(sc, s[0], f'{start[sc]:.2f}-{segend[sc]:.2f}', flush=True)
    if s[2] == 'v5':
        run('ffmpeg', '-v', 'error', '-y', '-ss', f'{start[sc]:.3f}', '-i', V4, '-an', '-vf', 'fps=30,tpad=stop_mode=clone:stop_duration=1',
            '-frames:v', round(d * FPS), '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', f)
    else:
        shot_video(s[0], k, d, f, W=W, H=H, moves=VMOVES)
    files.append(f)
inp = []; [inp.extend(['-i', f]) for f in files]
fc = []; prev = '[0:v]'
for i in range(1, len(files)):
    lab = f'[x{i}]' if i < len(files) - 1 else '[vout]'
    fc.append(f'{prev}[{i}:v]xfade=transition=fade:duration={XF}:offset={start[order[i]]:.3f}{lab}'); prev = lab
run('ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[vout]', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', OUT / 'short_track.mp4')
print('short track', dur(OUT / 'short_track.mp4'))
