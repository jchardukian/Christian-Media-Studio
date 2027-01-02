#!/usr/bin/env python3
"""Contact sheet of a video, one frame every STEP s (plus the last), labelled with the time. usage: contact.py VIDEO OUT.png [STEP] [T0,T1,...]"""
import subprocess, sys, pathlib, tempfile
from PIL import Image, ImageDraw, ImageFont
v, out = sys.argv[1], sys.argv[2]; step = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
L = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v]))
ts = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [round(i * step, 2) for i in range(int(L / step) + 1) if i * step < L - 0.2] + [round(L - 0.2, 1)]
tw, th, cols = 270, 480, 8; rows = -(-len(ts) // cols)
sheet = Image.new('RGB', (cols * tw, rows * (th + 30)), '#111'); d = ImageDraw.Draw(sheet)
f = ImageFont.truetype(str(pathlib.Path(__file__).resolve().parents[4] / 'assets/fonts/Nunito[wght].ttf'), 22)
with tempfile.TemporaryDirectory() as td:
    for i, t in enumerate(ts):
        p = f'{td}/{i}.png'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', v, '-frames:v', '1', p], check=True)
        x, y = (i % cols) * tw, (i // cols) * (th + 30); sheet.paste(Image.open(p).resize((tw, th)), (x, y + 30))
        d.text((x + 6, y + 3), f'{t:.1f} s', fill='#f2c14e', font=f)
sheet.save(out); print(out, len(ts), 'frames')
