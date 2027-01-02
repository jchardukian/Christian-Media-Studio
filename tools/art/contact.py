#!/usr/bin/env python3
"""Contact sheet of a finished Short: one frame every 2 s (plus the last), labelled with the time.
usage: contact.py VIDEO OUT.png LABEL   (adapted from episodes/verse/ai/contact.py)"""
import subprocess, sys, pathlib, tempfile
from PIL import Image, ImageDraw, ImageFont
v, out, lab = sys.argv[1], sys.argv[2], sys.argv[3]
L = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v]))
ts = [t for t in range(0, int(L) + 1, 2) if t < L - 0.2] + [round(L - 0.2, 1)]
tw, th, cols = 270, 480, 7; rows = -(-len(ts) // cols)
sheet = Image.new('RGB', (cols * tw, rows * (th + 30)), '#111'); d = ImageDraw.Draw(sheet)
f = ImageFont.truetype(str(pathlib.Path(__file__).resolve().parents[2] / 'assets/fonts/Nunito[wght].ttf'), 22)
with tempfile.TemporaryDirectory() as td:
    for i, t in enumerate(ts):
        p = f'{td}/{i}.png'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', v, '-frames:v', '1', p], check=True)
        x, y = (i % cols) * tw, (i // cols) * (th + 30); sheet.paste(Image.open(p).resize((tw, th)), (x, y + 30))
        d.text((x + 6, y + 3), f'{lab}  {t:.1f} s', fill='#f2c14e', font=f)
sheet.save(out); print(out, len(ts), 'frames')
