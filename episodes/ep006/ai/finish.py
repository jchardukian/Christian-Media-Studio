#!/usr/bin/env python3
"""Finish ep006 in 30 s chunks (the disk is tight: a whole qtrle alpha overlay would be ~10 GB):
for each chunk, render the overlay (alpha) with the engine, composite it over ai/out/track.mp4, burn the captions
(ai/out/subs.ass), encode H.264, delete the overlay chunk. Then join the chunks and add build/mix.wav.
Outputs: build/v1/ep006_longform_master.mp4 (1080p, for upload) and deliverables/review/videos/ep006_longform.mp4
(720p review copy, under GitHub's 100 MB limit). usage: finish.py [--from-chunk N | --chunks 1,5] [--only-join]"""
import json, math, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; EP = HERE.parent; ROOT = EP.parents[1]
OUT = HERE / 'out'; CH = OUT / 'chunks'; CH.mkdir(parents=True, exist_ok=True)
T = json.load(open(EP / 'build/narration_timings.json')); END = T['duration']; FPS = 30; STEP = 30.0
def run(*a, **k): subprocess.run([str(x) for x in a], check=True, **k)
n = math.ceil(END / STEP); first = int(sys.argv[sys.argv.index('--from-chunk') + 1]) if '--from-chunk' in sys.argv else 0
if '--only-join' not in sys.argv:
    todo = [int(x) for x in sys.argv[sys.argv.index('--chunks') + 1].split(',')] if '--chunks' in sys.argv else range(first, n)
    for i in todo:
        A0, B0 = i * STEP, min(END, (i + 1) * STEP); ov = OUT / 'ov_chunk.mov'; out = CH / f'c{i:02d}.mp4'; halves = []
        # each 30 s chunk is made from 15 s halves: a moving full-frame overlay in qtrle is ~1.3 GB per 30 s, and the disk is tight
        for h, (a, b) in enumerate([(A0, min(B0, A0 + STEP / 2)), (A0 + STEP / 2, B0)]):
            if b - a < 1e-6: continue
            run('nice', '-n', '10', 'node', 'engine/render.js', '--scenes', '../episodes/ep006/ai/overlay.js', '--timings', 'episodes/ep006/build/narration_timings.json',
                '--extra', 'episodes/ep006/build/overlay_extra.json', '--alpha', '1', '--workers', '4', '--from', a, '--to', b, '--out', ov, cwd=ROOT, stdout=subprocess.DEVNULL)
            import shutil; shutil.rmtree(OUT / 'ov_chunk.mov.parts', ignore_errors=True)
            nf = round(b * FPS) - round(a * FPS); hp = CH / f'c{i:02d}_{h}.mp4'; halves.append(hp)
            fc = (f"[0:v]setpts=PTS-STARTPTS[t];[1:v]setpts=PTS-STARTPTS[o];[t][o]overlay=format=auto:eof_action=pass,setpts=PTS+{a}/TB,"
                  f"ass={OUT / 'subs.ass'}:fontsdir={ROOT / 'assets/fonts'},setpts=PTS-STARTPTS,format=yuv420p[v]")
            run('nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', OUT / 'track.mp4', '-i', ov, '-filter_complex', fc, '-map', '[v]',
                '-frames:v', nf, '-r', FPS, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', hp)
            ov.unlink()
        (CH / 'halves.txt').write_text(''.join(f"file '{f}'\n" for f in halves))
        run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', CH / 'halves.txt', '-c', 'copy', out)
        for f in halves: f.unlink()
        a, b = A0, B0
        print('chunk', i, f'{a:.1f}-{b:.1f}', flush=True)
files = [CH / f'c{i:02d}.mp4' for i in range(n)]  # (halves.txt is not part of the join)
(OUT / 'chunks.txt').write_text(''.join(f"file '{f}'\n" for f in files))
V1 = EP / 'build/v1'; V1.mkdir(exist_ok=True); M = V1 / 'ep006_longform_master.mp4'
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', OUT / 'chunks.txt', '-i', EP / 'build/mix.wav', '-map', '0:v', '-map', '1:a',
    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{END:.3f}', '-movflags', '+faststart', M)
R = ROOT / 'deliverables/review/videos/ep006_longform.mp4'
run('nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-i', M, '-vf', 'scale=1280:720:flags=lanczos', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '950k',
    '-maxrate', '1800k', '-bufsize', '3600k', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', R)
print('master', M, '\nreview', R)
