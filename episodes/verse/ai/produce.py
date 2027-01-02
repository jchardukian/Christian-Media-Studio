#!/usr/bin/env python3
"""Verse Short assets (9:16). usage: produce.py images|clips [ID ...]  (skips files that exist; hard cap in fal.py)"""
import sys, pathlib, concurrent.futures as cf, json
import fal
from shots import ALL
HERE = pathlib.Path(__file__).resolve().parent; IMG, CLIP = HERE / 'img', HERE / 'clip'
def ref(r): return r if r.startswith('/') else str(IMG / r)
def ji(s):
    sid, t, k, refs, ip, cp = s; out = IMG / f'{sid}.png'
    if out.exists(): return 'skip ' + sid
    fal.image(str(out), ip, [ref(r) for r in refs], ar='9:16', tag=sid); return 'img ' + sid
def jc(s):
    sid, t, k, refs, ip, cp = s; out = CLIP / f'{sid}.mp4'
    if out.exists(): return 'skip ' + sid
    fal.video(str(out), str(IMG / f'{sid}.png'), cp, 'std10' if k == 'clip10' else 'std', tag=sid); return 'clip ' + sid
fn = ji if sys.argv[1] == 'images' else jc
ids = sys.argv[2:]
items = [s for v in ALL.values() for s in v if s[2] in ('clip', 'clip10') and (not ids or s[0] in ids)]
with cf.ThreadPoolExecutor(5) as ex:
    for f in cf.as_completed([ex.submit(fn, s) for s in items]):
        try: print(f.result(), flush=True)
        except BaseException as e: print('ERR', e, flush=True)
print(f"ledger total ${json.load(open(HERE / 'ledger.json'))['total']:.2f}")
