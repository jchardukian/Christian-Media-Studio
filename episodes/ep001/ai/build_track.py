#!/usr/bin/env python3
"""Assemble the ep001 v6 picture: illustrated shots (smooth drift; clips at 1x), v5 frames for the infographic scenes,
0.5 s cross-dissolves between scenes, then the transparent overlay layer and the v5 audio mix.
usage: build_track.py [--only SCENE ...] [--final]"""
import json, math, pathlib, subprocess, sys
from shots import SHOTS, SHORT, SHORT2, SHORT3
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
B = ROOT / 'episodes/ep001/build'; V5 = B / 'v5/longform.mp4'; OUT = HERE / 'out'; OUT.mkdir(exist_ok=True)
FPS, XF, W, H = 30, 0.5, 1920, 1080
def run(*a): subprocess.run([str(x) for x in a], check=True)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))

# scene ranges from the timings (same rule as the engine)
T = json.load(open(B / 'narration_timings.json')); beats = T['beats']; END = T['duration']
order = []; [order.append(b['scene']) for b in beats if b['scene'] not in order]
start = {sc: (0.0 if i == 0 else [b for b in beats if b['scene'] == sc][0]['start'] - 0.45) for i, sc in enumerate(order)}
V5SC = {'math', 'notlist', 'steps'}
A = {sc: start[sc] + (0.6 if sc in V5SC else 0.0) for sc in order}          # where each scene's segment begins
segend = {sc: (A[order[i + 1]] + XF if i < len(order) - 1 else END) for i, sc in enumerate(order)}

# shots per scene, with resolved sources
byid = {s[0]: s for s in SHOTS + SHORT + SHORT3 + [x for x in SHORT2 if not x[2].startswith('reuse:')]}
def src(sid):
    s = byid[sid]; k = s[2]
    if k.startswith('reuse:'): return src(k.split(':')[1])
    img = HERE / 'img' / f'{sid}.png'; clip = HERE / 'clip' / f'{sid}.mp4'
    return img, (clip if clip.exists() else None)
def scene_of(t): return max((sc for sc in order if start[sc] <= t + 0.06), key=lambda sc: start[sc])
plan = {sc: [] for sc in order}
for s in SHOTS:
    if s[2] == 'v5': continue
    plan[scene_of(s[1])].append(s)

MOVES = [('in', 1.02, 1.07, .5, .5, .5, .5), ('panR', 1.07, 1.07, .45, .5, .55, .5), ('out', 1.07, 1.02, .5, .48, .5, .5),
         ('panL', 1.07, 1.07, .55, .5, .45, .5), ('rise', 1.06, 1.06, .5, .55, .5, .45)]
CLIPMOVE = ('gentle', 1.04, 1.07, .5, .5, .5, .5)   # starts slightly in: hides edge artifacts
STILLMAX = 5.0   # owner rule 2026-12-05: never more than ~5 s without motion
CLIPMAX = {'st4b': 2.4, 'v_contrast': 9.4, 'cr9': 1.8}   # cr9: Leah crosses over after ~2 s, contradicting 'different directions'   # use only the first part of a clip (QC: she stands and leaves frame later)

def shot_video(sid, i, d, out, W=W, H=H, moves=None):
    """Render one shot of length d: still hold (if needed) then clip at 1x, with one continuous smooth camera drift."""
    img, clip = src(sid)
    n = round(d * FPS); parts = []
    tmp = OUT / 'tmp'; tmp.mkdir(exist_ok=True)
    BW, BH = 2 * W, 2 * H
    big = f'scale={BW}:{BH}:force_original_aspect_ratio=increase:flags=lanczos,crop={BW}:{BH},setsar=1,fps=30'
    if clip is not None:
        cd = min(dur(clip), CLIPMAX.get(sid, 99), d); hold = max(0.0, d - cd)
        # 5-second rule: a hold longer than STILLMAX is split around the clip (still, clip, then the clip's last frame)
        tail = hold / 2 if hold > STILLMAX else 0.0; hold -= tail
        if hold > 0.04:
            run('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', f'{hold:.3f}', '-i', img, '-vf', big, '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', tmp / f'{sid}_h.mp4'); parts.append(tmp / f'{sid}_h.mp4')
        run('ffmpeg', '-v', 'error', '-y', '-t', f'{cd:.3f}', '-i', clip, '-vf', big, '-an', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', tmp / f'{sid}_c.mp4'); parts.append(tmp / f'{sid}_c.mp4')
        if tail > 0.04:
            run('ffmpeg', '-v', 'error', '-y', '-sseof', '-0.1', '-i', tmp / f'{sid}_c.mp4', '-frames:v', '1', '-update', '1', tmp / f'{sid}_last.png')
            run('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', f'{tail:.3f}', '-i', tmp / f'{sid}_last.png', '-vf', 'fps=30,setsar=1', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', tmp / f'{sid}_t.mp4'); parts.append(tmp / f'{sid}_t.mp4')
        mv = CLIPMOVE
    else:
        run('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', f'{d:.3f}', '-i', img, '-vf', big, '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', tmp / f'{sid}_h.mp4'); parts.append(tmp / f'{sid}_h.mp4')
        mv = (moves or MOVES)[i % len(moves or MOVES)]
    (tmp / f'{sid}.txt').write_text(''.join(f"file '{p.name}'\n" for p in parts))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', tmp / f'{sid}.txt', '-c', 'copy', tmp / f'{sid}_raw.mp4')
    _, z0, z1, x0, y0, x1, y1 = mv
    p = f'(0.5-0.5*cos(PI*on/{max(1, n - 1)}))'   # ease in-out
    z = f'({z0}+({z1}-{z0})*{p})'; cx = f'({x0}+({x1}-{x0})*{p})'; cy = f'({y0}+({y1}-{y0})*{p})'
    zp = f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))':y='max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))':d=1:s={W}x{H}:fps={FPS}"
    run('ffmpeg', '-v', 'error', '-y', '-i', tmp / f'{sid}_raw.mp4', '-vf', f'{zp},tpad=stop_mode=clone:stop_duration=2,setsar=1', '-frames:v', n,
        '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out)

def scene_video(sc):
    out = OUT / f'scene_{order.index(sc):02d}_{sc}.mp4'
    L = segend[sc] - A[sc]
    if sc in V5SC:
        nxt = order[order.index(sc) + 1]
        run('ffmpeg', '-v', 'error', '-y', '-ss', f'{A[sc]:.3f}', '-t', f'{start[nxt] - A[sc]:.3f}', '-i', V5, '-vf', f'fps=30,tpad=stop_mode=clone:stop_duration={XF + 0.2}', '-an',
            '-frames:v', round(L * FPS), '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out)
        return out
    shots = plan[sc]; files = []
    for j, s in enumerate(shots):
        t0 = A[sc] if j == 0 else s[1]; t1 = shots[j + 1][1] if j + 1 < len(shots) else segend[sc]
        f = OUT / 'tmp' / f'shot_{s[0]}.mp4'; shot_video(s[0], j + order.index(sc), t1 - t0, f); files.append(f)
    (OUT / f'{sc}.txt').write_text(''.join(f"file 'tmp/{f.name}'\n" for f in files))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', OUT / f'{sc}.txt', '-c', 'copy', out)
    return out

def join(files, out):
    """xfade chain: segment i+1 dissolves in at A[i+1]."""
    if len(files) == 1: run('ffmpeg', '-v', 'error', '-y', '-i', files[0], '-c', 'copy', out); return
    inp = []; [inp.extend(['-i', f]) for f in files]
    fc = []; prev = '[0:v]'
    for i in range(1, len(files)):
        off = A[order[i]] - A[order[0]]
        lab = f'[x{i}]' if i < len(files) - 1 else '[vout]'
        fc.append(f'{prev}[{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}{lab}'); prev = lab
    run('ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[vout]', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', out)

if __name__ == '__main__':
    only = [a for a in sys.argv[sys.argv.index('--only') + 1:] if not a.startswith('--')] if '--only' in sys.argv else None
    for sc in (only or order):
        print('scene', sc, f'{A[sc]:.2f}-{segend[sc]:.2f}', flush=True); scene_video(sc)
    if '--final' in sys.argv:
        files = [OUT / f'scene_{i:02d}_{sc}.mp4' for i, sc in enumerate(order)]
        join(files, OUT / 'track.mp4'); print('track', dur(OUT / 'track.mp4'))
