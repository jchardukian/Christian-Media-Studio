#!/usr/bin/env python3
"""Contact sheet of a vertical Short (as episodes/verse/ai/contact.py): one frame every STEP s (default 2) plus the
last frame, labelled with the time. usage: contact_short.py VIDEO OUT.jpg [STEP]"""
import pathlib, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
v, out = sys.argv[1], sys.argv[2]; step = float(sys.argv[3]) if len(sys.argv) > 3 else 2
L = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v]))
ts = [round(i * step, 2) for i in range(int(L / step) + 1) if i * step < L - 0.3] + [round(L - 0.2, 1)]
tw, th, cols = 270, 480, 7; rows = -(-len(ts) // cols)
sheet = Image.new('RGB', (cols * tw, rows * (th + 30)), '#111'); d = ImageDraw.Draw(sheet)
f = ImageFont.truetype(str(pathlib.Path(__file__).resolve().parents[2] / 'assets/fonts/Nunito[wght].ttf'), 22)
with tempfile.TemporaryDirectory() as td:
    for i, t in enumerate(ts):
        p = f'{td}/{i}.png'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', v, '-frames:v', '1', p], check=True)
        x, y = (i % cols) * tw, (i // cols) * (th + 30); sheet.paste(Image.open(p).resize((tw, th), Image.LANCZOS), (x, y + 30))
        d.text((x + 6, y + 3), f'{t:.1f} s', fill='#f2c14e', font=f)
sheet.save(out, quality=90); print(out, len(ts), 'frames')
