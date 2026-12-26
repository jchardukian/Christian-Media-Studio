#!/usr/bin/env python3
"""Trim painted 'paper' borders the image model sometimes adds, then re-fit to 16:9. Originals kept in img/raw/."""
import sys, pathlib, shutil, numpy as np
from PIL import Image
RAW = pathlib.Path('img/raw'); RAW.mkdir(parents=True, exist_ok=True)
def edge_ok(a):  # a: line of pixels (N,3); border-like = bright, low variance, low saturation
    m = a.mean(0); return m.mean() > 185 and a.std(0).mean() < 28 and (m.max() - m.min()) < 45
def trim(im):
    a = np.asarray(im.convert('RGB')).astype(float); h, w, _ = a.shape
    t = 0
    while t < h * .14 and edge_ok(a[t, int(w*.1):int(w*.9)]): t += 1
    b = 0
    while b < h * .14 and edge_ok(a[h-1-b, int(w*.1):int(w*.9)]): b += 1
    l = 0
    while l < w * .14 and edge_ok(a[int(h*.1):int(h*.9), l]): l += 1
    r = 0
    while r < w * .14 and edge_ok(a[int(h*.1):int(h*.9), w-1-r]): r += 1
    return (l, t, r, b)
def fit(im, W=1376, H=768):
    s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2; return im.crop((x, y, x + W, y + H))
for p in sys.argv[1:]:
    p = pathlib.Path(p); raw = RAW / p.name
    if not raw.exists(): shutil.copy(p, raw)
    im = Image.open(raw); l, t, r, b = trim(im)
    if max(l, t, r, b) == 0: print(p.name, 'clean'); continue
    pad = 6  # eat soft deckled edge
    box = (l + pad if l else 0, t + pad if t else 0, im.width - (r + pad if r else 0), im.height - (b + pad if b else 0))
    fit(im.crop(box)).save(p); print(p.name, 'trimmed', (l, t, r, b))
