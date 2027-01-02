#!/usr/bin/env python3
"""Contact sheet of a verse Short, one frame every 2 s (plus the last frame), labelled with the time. usage: contact.py N OUT.png
VSUF=_h (opt-in, hook re-edits 2026-12-22): the sheet of build/v00N_h.mp4.
CONTACT_HOOK=1 (opt-in, 2026-12-26): 0-3 s in 0.5 s steps, then every 2 s; CONTACT_VIDEO=path reads another file (e.g. the
moved master in deliverables/review/videos). Without them the sheet is unchanged."""
import os, subprocess, sys, pathlib, tempfile
from PIL import Image, ImageDraw, ImageFont
n, out = sys.argv[1], sys.argv[2]; v = os.environ.get('CONTACT_VIDEO') or pathlib.Path(__file__).resolve().parents[1] / f'build/v{int(n):03d}{os.environ.get("VSUF", "")}.mp4'
L = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(v)]))
ts = [t for t in range(0, int(L) + 1, 2) if t < L - 0.2] + [round(L - 0.2, 1)]
if os.environ.get('CONTACT_HOOK'): ts = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0] + [t for t in range(4, int(L) + 1, 2) if t < L - 0.2] + [round(L - 0.2, 1)]
tw, th, cols = 270, 480, 7; rows = -(-len(ts) // cols)
sheet = Image.new('RGB', (cols * tw, rows * (th + 30)), '#111'); d = ImageDraw.Draw(sheet)
f = ImageFont.truetype(str(pathlib.Path(__file__).resolve().parents[3] / 'assets/fonts/Nunito[wght].ttf'), 22)
with tempfile.TemporaryDirectory() as td:
    for i, t in enumerate(ts):
        p = f'{td}/{i}.png'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', str(v), '-frames:v', '1', p], check=True)
        x, y = (i % cols) * tw, (i // cols) * (th + 30); sheet.paste(Image.open(p).resize((tw, th)), (x, y + 30))
        d.text((x + 6, y + 3), f'v{int(n):03d}{os.environ.get("VSUF", "")}  {t:.1f} s', fill='#f2c14e', font=f)
sheet.save(out); print(out, len(ts), 'frames')
