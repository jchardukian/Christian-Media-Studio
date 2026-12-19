#!/usr/bin/env python3
"""Second 5 s clip for long Short shots: continue from the first clip's last frame, then join (clip/<id>.mp4 becomes ~10 s)."""
import subprocess, pathlib, fal
from shots import SHORT
LONG = {'v_treasury': "The slow camera move continues upward over the endless gold; coins keep trickling; warm light. Natural speed.",
        'v_contrast': "The slow camera move continues up the gold mountain toward the light; glints shimmer across the coins. Natural speed."}
for sid, prompt in LONG.items():
    a, b, last = pathlib.Path(f'clip/{sid}_a.mp4'), pathlib.Path(f'clip/{sid}_b.mp4'), pathlib.Path(f'img/{sid}_last.png')
    c = pathlib.Path(f'clip/{sid}.mp4')
    if b.exists(): print('skip', sid); continue
    if not a.exists(): c.rename(a)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.05', '-i', str(a), '-frames:v', '1', str(last)], check=True)
    fal.video(str(b), str(last), prompt, 'std', tag=sid + '_b')
    (pathlib.Path('clip') / f'{sid}.txt').write_text(f"file '{a.name}'\nfile '{b.name}'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'clip/{sid}.txt', '-c', 'copy', str(c)], check=True)
    print('extended', sid)
