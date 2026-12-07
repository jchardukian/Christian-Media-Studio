"""Crop a generated picture to a region (fractions of width/height) keeping its aspect ratio, then scale back to the
original size; the original is kept in img/raw/. Used to cut text, signs or faces at the frame edge for free.
usage: crop.py ID X0 Y0 WIDTH_FRACTION   (height follows from the aspect)"""
import sys, shutil, pathlib
from PIL import Image
sid, x0, y0, wf = sys.argv[1], *map(float, sys.argv[2:5])
p = pathlib.Path(f'img/{sid}.png'); raw = pathlib.Path(f'img/raw/{sid}.png'); raw.parent.mkdir(exist_ok=True)
if not raw.exists(): shutil.copy(p, raw)
im = Image.open(raw).convert('RGB'); w, h = im.size
box = (int(x0 * w), int(y0 * h), int((x0 + wf) * w), int(y0 * h + wf * h))
assert box[2] <= w and box[3] <= h, box
im.crop(box).resize((w, h), Image.LANCZOS).save(p); print(sid, box)
