#!/usr/bin/env python3
"""Assemble the ep006 picture track (16:9, 1920x1080, 30 fps) from ai/shots.py: vertical clips, the p000 pillars master
and portraits, each centred over a blurred, darkened copy of itself. Hard cuts; the overlay (ai/overlay.js) adds the
code-drawn graphics, cards and fades. usage: build_track.py [--check] [--only N ...]"""
import json, pathlib, subprocess, sys
from shots import SHOTS, END
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
OUT = HERE / 'out'; TMP = OUT / 'shots'; TMP.mkdir(parents=True, exist_ok=True)
CLIP = ROOT / 'episodes/verse/ai/clip'; PILLAR = ROOT / 'deliverables/review/videos/pillars_p000_v2.mp4'
W, H, FPS = 1920, 1080, 30
STILLMAX = 5.0          # owner rule: no still picture on screen > 5 s
SLOWMAX = 1.35          # a clip may be slowed this much to fill its slot; beyond that it ping-pongs (if allowed)
def run(*a): subprocess.run([str(x) for x in a], check=True)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))

def plan():
    out = []
    for i, (t, kind, src, o) in enumerate(SHOTS):
        t1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
        assert t1 > t + 0.3, f'shot {i} {src} too short or out of order ({t:.2f}-{t1:.2f})'
        out.append((i, t, t1, kind, src, o))
    return out

# blurred, darkened background + foreground centred at full height. fg filter chain given per kind.
def compose(fg, mirror):
    m = ',hflip' if mirror else ''
    return (f"[0:v]fps={FPS}{m},setsar=1,split[a][b];"
            f"[a]scale=480:270:force_original_aspect_ratio=increase,crop=480:270,gblur=sigma=9,scale={W}:{H},eq=brightness=-0.16:saturation=0.75[bg];"
            f"[b]{fg}[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]")

def shot(i, t0, t1, kind, src, o):
    n = round(t1 * FPS) - round(t0 * FPS); d = n / FPS; out = TMP / f'{i:03d}.mp4'   # frame counts from absolute times: no drift
    enc = ['-frames:v', n, '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', '-r', FPS]
    if kind == 'x':
        run('ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x0b1022:s={W}x{H}:r={FPS}', *enc, out); return out, 'graphic'
    if kind == 'k':
        assert d <= STILLMAX + 0.05, f'still {src} {d:.2f}s > 5 s'
        mv = {'in': (1.0, 1.12, .5, .45, .5, .42), 'out': (1.12, 1.0, .5, .42, .5, .45), 'panR': (1.1, 1.1, .44, .45, .56, .45),
              'rise': (1.08, 1.14, .5, .55, .5, .40)}[o.get('mv', 'in')]
        z0, z1, x0, y0, x1, y1 = mv; p = f'(0.5-0.5*cos(PI*on/{max(1, n - 1)}))'
        z = f'({z0}+({z1}-{z0})*{p})'; cx = f'({x0}+({x1}-{x0})*{p})'; cy = f'({y0}+({y1}-{y0})*{p})'
        img = ROOT / src; fh = 1000 if 'R_elijah' not in src else 1080
        fw = fh if 'R_elijah' not in src else round(fh * 768 / 1376 / 2) * 2
        zp = (f"scale={fw * 2}:{fh * 2},zoompan=z='{z}':x='max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))':y='max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))'"
              f":d=1:s={fw}x{fh}:fps={FPS}")
        run('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', FPS, '-t', f'{d + 0.2:.3f}', '-i', img, '-filter_complex', compose(zp, o.get('m')), '-map', '[v]', *enc, out)
        return out, 'still'
    if kind == 'p':
        path, ss, L = PILLAR, float(src), dur(PILLAR) - float(src)
        fg = 'crop=1080:1400:0:520,scale=834:1080:flags=lanczos'
    else:
        path, ss = CLIP / f'{src}.mp4', o.get('ss', 0.0); L = dur(path) - ss - 0.05
        fg = f'scale=-2:{H}:flags=lanczos'
    inp = ['-ss', f'{ss:.3f}', '-t', f'{min(L, d) + 0.1:.3f}', '-i', path]; how = 'clip'
    if d > L + 0.02:
        if d <= L * SLOWMAX or not o.get('pp'):
            f = d / L; assert f <= SLOWMAX + 0.08, f'shot {i} {src}: {d:.2f}s from a {L:.2f}s clip, no ping-pong allowed'
            fg = f'setpts={f:.4f}*PTS,' + fg; how = f'slow x{f:.2f}'
        else:   # forward, backward, forward ... (static subjects only)
            k = int(d // L) + 1
            pre = TMP / f'{i:03d}_pp.mp4'
            parts = ''.join(f'[f{j}]' if j % 2 == 0 else f'[r{j}]' for j in range(k))
            fc = f"[0:v]fps={FPS},setsar=1,split={k}" + ''.join(f'[s{j}]' for j in range(k)) + ';' + ';'.join(
                (f'[s{j}]null[f{j}]' if j % 2 == 0 else f'[s{j}]reverse,trim=start_frame=1,setpts=PTS-STARTPTS[r{j}]') for j in range(k)) + f';{parts}concat=n={k}:v=1[o]'
            run('ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-t', f'{L:.3f}', '-i', path, '-filter_complex', fc, '-map', '[o]', '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', pre)
            inp = ['-i', pre]; how = f'ping-pong x{k}'
    run('ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', compose(fg, o.get('m')), '-map', '[v]', *enc, out)
    return out, how

if __name__ == '__main__':
    P = plan()
    if '--check' in sys.argv:
        for i, t0, t1, kind, src, o in P: print(f'{i:3d} {t0:7.2f}-{t1:7.2f} {t1 - t0:5.2f} {kind} {src} {o}')
        sys.exit()
    only = set(int(x) for x in sys.argv[sys.argv.index('--only') + 1:]) if '--only' in sys.argv else None
    log = {}
    for i, t0, t1, kind, src, o in P:
        if only is not None and i not in only: continue
        f, how = shot(i, t0, t1, kind, src, o); log[i] = how; print(i, f'{t0:.2f}-{t1:.2f}', kind, src, how, flush=True)
    files = [TMP / f'{i:03d}.mp4' for i, *_ in P]
    (OUT / 'track.txt').write_text(''.join(f"file '{f}'\n" for f in files))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', OUT / 'track.txt', '-c', 'copy', OUT / 'track.mp4')
    print('track', dur(OUT / 'track.mp4'), 'expected', END)
