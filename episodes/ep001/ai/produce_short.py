#!/usr/bin/env python3
"""Short v6 assets (9:16). usage: produce_short.py images|clips"""
import sys, pathlib, concurrent.futures as cf, json
import fal
from shots import SHORT, SHORT2, SHORT3
SHORT = SHORT + SHORT2 + SHORT3
IMG, CLIP = pathlib.Path('img'), pathlib.Path('clip')
def ji(s):
    sid, t, k, refs, ip, cp = s; out = IMG / f'{sid}.png'
    if out.exists(): return 'skip ' + sid
    fal.image(str(out), ip, [str(IMG / r) for r in refs], ar='9:16', tag=sid); return 'img ' + sid
def jc(s):
    sid, t, k, refs, ip, cp = s; out = CLIP / f'{sid}.mp4'
    if out.exists(): return 'skip ' + sid
    fal.video(str(out), str(IMG / f'{sid}.png'), cp, 'std', tag=sid); return 'clip ' + sid
fn = ji if sys.argv[1] == 'images' else jc
items = [s for s in SHORT if s[2] in (('still', 'clip') if sys.argv[1] == 'images' else ('clip',))]
with cf.ThreadPoolExecutor(5) as ex:
    for f in cf.as_completed([ex.submit(fn, s) for s in items]):
        try: print(f.result(), flush=True)
        except BaseException as e: print('ERR', e, flush=True)
L = json.load(open('ledger.json')); print(f"ledger total ${L['total']:.2f}")
