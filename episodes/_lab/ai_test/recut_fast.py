#!/usr/bin/env python3
"""$0 re-cut of the test at normal speed: no slow-motion, a cut every 1.5-2.6 s, punch-in close-ups, faster camera moves.
Same narration (v5) as compare_stacked.mp4. Writes new_storyboard_fast.mp4 and compare_stacked_fast.mp4."""
import subprocess, pathlib
T = pathlib.Path('tmp'); T.mkdir(exist_ok=True)
def run(*a): subprocess.run(a, check=True)
# (source, start_s, dur_s, zoom_from, zoom_to, cx_from, cy_from, cx_to, cy_to)  source: still png or clip (played at 1x)
ANNA = [('anna_a_reading.png', 0, 1.9, 1.00, 1.12, .45, .45, .40, .42),   # establishing, quick push
        ('anna_clip.mp4',      0, 2.6, 1.15, 1.25, .40, .45, .40, .42),   # face starts to fall
        ('anna_clip.mp4',    2.6, 2.4, 2.00, 2.20, .39, .36, .39, .38),   # close-up: the tear
        ('tmp/anna_clip_last.png', 0, 0.95, 1.30, 1.45, .40, .40, .40, .40)]
KING = [('king_a.png', 0, 1.6, 2.10, 2.30, .67, .48, .67, .48),            # servant pleading, close
        ('king_a.png', 0, 1.4, 2.20, 2.45, .40, .26, .40, .25),            # king, stern, close
        ('king_clip.mp4', 0, 2.5, 1.00, 1.08, .50, .50, .48, .45),         # wide: he softens, rises
        ('king_clip.mp4', 2.5, 2.5, 1.45, 1.55, .50, .32, .52, .30),       # medium: the scroll released
        ('tmp/king_clip_last.png', 0, 1.9, 2.20, 2.45, .70, .50, .70, .50),# servant's disbelief, close
        ('tmp/king_clip_last.png', 0, 2.0, 1.25, 1.00, .50, .40, .50, .50)]# pull back: the scene
def seg(i, s):
    src, ss, d, z0, z1, x0, y0, x1, y1 = s; out = T / f'f{i:02d}.mp4'; n = round(d * 30)
    p = f'(on/{n})'; z = f'({z0}+({z1}-{z0})*{p})'
    cx = f'({x0}+({x1}-{x0})*{p})'; cy = f'({y0}+({y1}-{y0})*{p})'
    zp = (f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))':"
          f"y='max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))':d={'1' if src.endswith('.mp4') else n}:s=1920x1080:fps=30")
    inp = ['-ss', str(ss), '-t', str(d), '-i', src] if src.endswith('.mp4') else ['-loop', '1', '-t', str(d), '-i', src]
    run('ffmpeg', '-v', 'error', '-y', *inp, '-vf', f'scale=3856:-2,fps=30,{zp},setsar=1', '-frames:v', str(n), '-an',
        '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', str(out))
    return out
parts = [seg(i, s) for i, s in enumerate(ANNA + KING)]
(T / 'fast.txt').write_text(''.join(f"file '{p.name}'\n" for p in parts))
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(T / 'fast.txt'), '-c', 'copy', str(T / 'fast_v.mp4'))
run('ffmpeg', '-v', 'error', '-y', '-i', str(T / 'fast_v.mp4'), '-i', str(T / 'cur.mp4'), '-map', '0:v', '-map', '1:a', '-shortest',
    '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', 'new_storyboard_fast.mp4')
lab = "drawtext=fontfile=tmp/nunito.ttf:text='{}':x=30:y=24:fontsize=46:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=12"
run('ffmpeg', '-v', 'error', '-y', '-i', str(T / 'cur.mp4'), '-i', 'new_storyboard_fast.mp4', '-filter_complex',
    f"[0:v]{lab.format('CURRENT (v5)')}[t];[1:v]{lab.format('NEW (normal speed)')}[b];[t][b]vstack[v]",
    '-map', '[v]', '-map', '0:a', '-shortest', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
    '-movflags', '+faststart', 'compare_stacked_fast.mp4')
print('ok')
