"""Crop a painted white border off a generated picture and restore the original aspect (here 9:16). usage: deborder.py ID..."""
import sys, shutil, pathlib
from PIL import Image
for sid in sys.argv[1:]:
    p = pathlib.Path(f'img/{sid}.png'); raw = pathlib.Path(f'img/raw/{sid}.png')
    if not raw.exists(): shutil.copy(p, raw)
    im = Image.open(raw).convert('RGB'); g = im.convert('L'); w, h = im.size
    def inner(get, n):  # first index where the line is not near-white
        for i in range(n // 4):
            if sum(get(i)) / len(get(i)) < 225: return i
        return 0
    rowv = lambda y: [g.getpixel((x, y)) for x in range(w // 4, 3 * w // 4, 8)]
    colv = lambda x: [g.getpixel((x, y)) for y in range(h // 4, 3 * h // 4, 8)]
    t = inner(rowv, h); b = h - 1 - inner(lambda i: rowv(h - 1 - i), h)
    l = inner(colv, w); r = w - 1 - inner(lambda i: colv(w - 1 - i), w)
    pad = 6; l, t, r, b = l + pad, t + pad, r - pad, b - pad
    cw, ch = r - l, b - t; ar = w / h
    if cw / ch > ar: nw = int(ch * ar); l += (cw - nw) // 2; r = l + nw
    else: nh = int(cw / ar); t += (ch - nh) // 2; b = t + nh
    im.crop((l, t, r, b)).resize((w, h), Image.LANCZOS).save(p); print(sid, (l, t, r, b))
