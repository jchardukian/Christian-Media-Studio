#!/usr/bin/env python3
"""Contact sheet of a long 16:9 video: one frame every STEP seconds (default 60) plus the last, labelled with the time.
usage: contact.py VIDEO OUT.jpg [STEP]"""
import pathlib, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
v, out = sys.argv[1], sys.argv[2]; step = float(sys.argv[3]) if len(sys.argv) > 3 else 60
L = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]))
ts = [i * step for i in range(int(L // step) + 1) if i * step < L - 1] + [round(L - 1.0, 1)]
ts[0] = 5.0
tw, th, cols = 384, 216, 6; rows = -(-len(ts) // cols)
sheet = Image.new("RGB", (cols * tw, rows * (th + 26)), "#111"); d = ImageDraw.Draw(sheet)
f = ImageFont.truetype(str(pathlib.Path(__file__).resolve().parents[2] / "assets/fonts/Nunito[wght].ttf"), 18)
with tempfile.TemporaryDirectory() as td:
    for i, t in enumerate(ts):
        p = f"{td}/{i}.png"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", v, "-frames:v", "1", "-vf", f"scale={tw}:{th}", p], check=True)
        x, y = (i % cols) * tw, (i // cols) * (th + 26); sheet.paste(Image.open(p), (x, y + 26))
        d.text((x + 6, y + 3), f"{int(t // 60)}:{int(t % 60):02d}", fill="#f2c14e", font=f)
sheet.save(out, quality=88); print(out, len(ts), "frames")
