#!/usr/bin/env python3
"""Generate ep005 assets: refs, then images, then clips. Skips anything already on disk. usage: produce.py refs|images|clips [ids...]"""
import sys, pathlib, concurrent.futures as cf
import fal
from shots import SHOTS, REFS
IMG, CLIP = pathlib.Path('img'), pathlib.Path('clip')
def job_img(s):
    sid, t, kind, refs, ip, cp = s; out = IMG / f'{sid}.png'
    if out.exists(): return f'skip {sid}'
    fal.image(str(out), ip, [str(IMG / r) for r in refs], tag=sid); return f'img {sid}'
def job_clip(s):
    sid, t, kind, refs, ip, cp = s; out = CLIP / f'{sid}.mp4'
    if out.exists(): return f'skip {sid}'
    fal.video(str(out), str(IMG / f'{sid}.png'), cp, 'std', tag=sid); return f'clip {sid}'
def run(fn, items, n=5):
    with cf.ThreadPoolExecutor(n) as ex:
        for f in cf.as_completed([ex.submit(fn, s) for s in items]):
            try: print(f.result(), flush=True)
            except BaseException as e: print('ERR', e, flush=True)
mode, ids = sys.argv[1], set(sys.argv[2:])
if mode == 'refs':
    run(lambda kv: (fal.image(str(IMG / kv[0]), kv[1][0], [str(IMG / r) for r in kv[1][1]], tag=kv[0]) if not (IMG / kv[0]).exists() else None) or kv[0], list(REFS.items()))
elif mode == 'images':
    run(job_img, [s for s in SHOTS if s[2] in ('still', 'still2', 'clip') and (not ids or s[0] in ids)])
elif mode == 'clips':
    run(job_clip, [s for s in SHOTS if s[2] == 'clip' and (not ids or s[0] in ids)])
import json; L = json.load(open('ledger.json')); print(f"ledger total ${L['total']:.2f} / ${L['cap']:.2f}")
