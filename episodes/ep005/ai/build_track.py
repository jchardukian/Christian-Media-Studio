#!/usr/bin/env python3
"""Assemble the ep005 picture: illustrated shots (smooth drift; clips at 1x; still2 = wide then punch-in), library reuse
(mirrored), 0.5 s cross-dissolves between scenes. usage: build_track.py [--only SCENE ...] [--final]"""
import json, math, pathlib, subprocess, sys
from shots import SHOTS
import re as _re, shots_short as _ss
from shots_short import SHORT1, SHORT2, SHORT3
SHORTS = {int(k[5:]): v for k, v in vars(_ss).items() if _re.fullmatch(r'SHORT\d+', k)}   # Shorts 1-3 plus any extra Shorts (re-cuts)
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
B = ROOT / 'episodes/ep005/build'; LIB = ROOT / 'episodes/ep001/ai'; OUT = HERE / 'out'; OUT.mkdir(exist_ok=True)
FPS, XF, W, H = 30, 0.5, 1920, 1080
def run(*a): subprocess.run([str(x) for x in a], check=True)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))

# scene ranges from the timings (same rule as the engine)
T = json.load(open(B / 'narration_timings.json')); beats = T['beats']; END = T['duration']
order = []; [order.append(b['scene']) for b in beats if b['scene'] not in order]
start = {sc: (0.0 if i == 0 else [b for b in beats if b['scene'] == sc][0]['start'] - 0.45) for i, sc in enumerate(order)}
V5SC = set()
A = {sc: start[sc] + (0.6 if sc in V5SC else 0.0) for sc in order}          # where each scene's segment begins
segend = {sc: (A[order[i + 1]] + XF if i < len(order) - 1 else END) for i, sc in enumerate(order)}

# shots per scene, with resolved sources
byid = {s[0]: s for s in SHOTS + [x for n in sorted(SHORTS) for x in SHORTS[n]]}
def src(sid):
    s = byid[sid]; k = s[2]
    if k.startswith('reuse:'):
        r = k.split(':')[1]; lib = LIB
        if r[:3] == 'ep0' and '.' in r: e, r = r.split('.', 1); lib = ROOT / 'episodes' / e / 'ai'   # e.g. reuse:ep003.p3
        elif r in byid: return src(r)
        c = lib / 'clip' / f'{r}.mp4'
        return lib / 'img' / f'{r}.png', (c if c.exists() else None)
    img = HERE / 'img' / f'{sid}.png'; clip = HERE / 'clip' / f'{sid}.mp4'
    return img, (clip if clip.exists() else None)
def scene_of(t): return max((sc for sc in order if start[sc] <= t + 0.06), key=lambda sc: start[sc])
plan = {sc: [] for sc in order}
for s in SHOTS:
    plan[scene_of(s[1])].append(s)

MOVES = [('in', 1.02, 1.07, .5, .5, .5, .5), ('panR', 1.07, 1.07, .45, .5, .55, .5), ('out', 1.07, 1.02, .5, .48, .5, .5),
         ('panL', 1.07, 1.07, .55, .5, .45, .5), ('rise', 1.06, 1.06, .5, .55, .5, .45)]
CLIPMOVE = ('gentle', 1.04, 1.07, .5, .5, .5, .5)   # starts slightly in: hides edge artifacts
STILLMAX = 5.0
PUNCH = {}   # optional per-shot punch-in centre (x, y) for still2, set after QC   # owner rule 2026-12-05: never more than ~5 s without motion
PPLOOP = {'n7', 'x1', 'q3'}   # ping-pong played twice (trimmed clip too short for its slot)
CLIPMAX = {'n7': 1.35, 'e6': 2.1, 'x1': 2.0, 'q3': 3.0, 'g1': 2.03}   # QC trims (seconds of the raw clip kept): n7 and e6 breath vapour indoors (from 1.4 s and 2.2 s); x1 (ep003 t1) page lifts and smears from 2.1 s; q3 hands start to merge after 3 s; g1 string lights grow on the window frame after 2 s
CLIPSTART = {}
CLIPFIRST = {'f1', 'n6', 'e6'}   # play the clip before any hold, so no still run tops 5 s
NOPP = {'u3', 'f1', 'j4', 'j5', 'x4', 'e6', 'r5', 'e1', 'k2'}   # kneeling/walking/opening/closing/flame steadying: never played backward
# extra Shorts re-use long-form clips under their own shot ids: they carry the source clip's QC trims (shots_short.X_*),
# and VCROP re-frames a 16:9 clip as 9:16 (centre x, zoom, centre y) before the vertical scale
CLIPMAX.update(getattr(_ss, 'X_CLIPMAX', {})); CLIPSTART.update(getattr(_ss, 'X_CLIPSTART', {})); CLIPFIRST |= getattr(_ss, 'X_CLIPFIRST', set()); NOPP |= getattr(_ss, 'X_NOPP', set())
VCROP = getattr(_ss, 'VCROP', {})
# minor-character safeguard (approval doc): Sophie's bedroom shots are framed from the chest up: a fixed crop (zoom, centre x, y)
ZOOM = {'p1': (1.3, .5, .22), 'p4': (1.35, .45, .2), 'y1': (1.4, .55, .25), 'r5': (1.3, .45, .25), 'g1': (1.35, .5, .45), 'g2': (1.35, .5, .42),
        'g3': (1.25, .5, .35), 'g5': (1.2, .5, .3),
        'k6': (1.3, .5, 0.0), 'k2b': (1.2, .98, .5)}   # g3: crops a text-like rug fringe; g5: crops a white blur at the bottom; k6: moves Sophie's face below the Short's headline and send pill; k2b: keeps Jesus's turned-away head (lost profile, enlarged in 9:16) out of the Short's frame
ASSUME = 5.04   # planning only: length of a clip not generated yet (audit_motion.py --plan)

def shot_video(sid, i, d, out, W=W, H=H, moves=None, _kind=None):
    """Render one shot of length d: still hold (if needed) then clip at 1x, with one continuous smooth camera drift."""
    img, clip = src(sid)
    kind = _kind or byid[sid][2]
    if kind == 'still2' and d > 1.0:
        a = round(d / 2 * FPS) / FPS
        shot_video(sid, i, a, OUT / 'tmp' / f'{sid}_A.mp4', W, H, [('out', 1.08, 1.02, .5, .5, .5, .5)], _kind='still')
        shot_video(sid, i, d - a, OUT / 'tmp' / f'{sid}_B.mp4', W, H, [('tight', 1.30, 1.36, *PUNCH.get(sid, (.5, .45)), *PUNCH.get(sid, (.5, .45)))], _kind='still')
        (OUT / 'tmp' / f'{sid}_AB.txt').write_text(f"file '{sid}_A.mp4'\nfile '{sid}_B.mp4'\n")
        run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', OUT / 'tmp' / f'{sid}_AB.txt', '-c', 'copy', out); return
    flip = ',hflip' if kind.startswith('reuse:') and kind.split(':')[1] not in byid else ''   # library reuse is varied by mirroring; ep005 callbacks are not
    n = round(d * FPS); parts = []
    tmp = OUT / 'tmp'; tmp.mkdir(exist_ok=True)
    BW, BH = 2 * W, 2 * H
    zc = ''
    if sid in ZOOM: z, zx, zy = ZOOM[sid]; zc = f'crop=iw/{z}:ih/{z}:(iw-iw/{z})*{zx}:(ih-ih/{z})*{zy},'
    vc = ''
    if sid in VCROP: vx, vz, vy = VCROP[sid]; vc = f'crop=ih*9/16/{vz}:ih/{vz}:(iw-ih*9/16/{vz})*{vx}:(ih-ih/{vz})*{vy},'
    big = vc + zc + f'scale={BW}:{BH}:force_original_aspect_ratio=increase:flags=lanczos,crop={BW}:{BH},setsar=1,fps=30' + flip
    if clip is not None:
        ss = CLIPSTART.get(sid, 0.0); cd0 = min(dur(clip) - ss, CLIPMAX.get(sid, 99)); pp = sid not in NOPP and d > cd0 + 0.04
        cd = min((4 if sid in PPLOOP else 2) * cd0 if pp else cd0, d); hold = max(0.0, d - cd)
        # 5-second rule: a hold longer than STILLMAX is split around the clip (still, clip, then the clip's last frame)
        tail = hold / 2 if hold > STILLMAX else 0.0; hold -= tail
        if sid in CLIPFIRST: tail, hold = tail + hold, 0.0
        if hold > 0.04:
            run('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', f'{hold:.3f}', '-i', img, '-vf', big, '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', tmp / f'{sid}_h.mp4'); parts.append(tmp / f'{sid}_h.mp4')
        if pp:   # hook rule 2026-12-06: play the clip forward, then backward, instead of holding a still
            run('ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-t', f'{cd0:.3f}', '-i', clip, '-filter_complex', '[0:v]fps=30,split[f][r];[r]reverse,trim=start_frame=1[rv];[f][rv]concat=n=2:v=1[o]', '-map', '[o]', '-an', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', tmp / f'{sid}_pp.mp4')
            clip, ss = tmp / f'{sid}_pp.mp4', 0.0
            if sid in PPLOOP:
                (tmp / f'{sid}_pp2.txt').write_text(f"file '{sid}_pp.mp4'\nfile '{sid}_pp.mp4'\n")
                run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', tmp / f'{sid}_pp2.txt', '-c', 'copy', tmp / f'{sid}_pp2.mp4'); clip = tmp / f'{sid}_pp2.mp4'
        run('ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-t', f'{cd:.3f}', '-i', clip, '-vf', big, '-an', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', tmp / f'{sid}_c.mp4'); parts.append(tmp / f'{sid}_c.mp4')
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
