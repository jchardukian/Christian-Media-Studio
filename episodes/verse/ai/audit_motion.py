#!/usr/bin/env python3
"""Audit a verse Short against the owner's hook rule (2026-12-06): first 10 s animated clips only; after that a still
picture is on screen at most 5 s before the next animation. Reads the same plan as build_track.py. usage: audit_motion.py [1 2 3]"""
import sys
import build_track as bt
HOOK, MAXRUN = 10.0, 5.0
def timeline(n):
    out = []
    for sid, t0, t1 in bt.plan(n):
        cd0, pp, cd, hold, tail = bt.segs(sid, t1 - t0); t = t0
        for k, d, lab in (('still', hold, sid), ('anim', cd, sid), ('still', tail, sid + '(last frame)')):
            if d > 0.04: out.append((t, t + d, k, lab)); t += d
    return out
bad_total = 0
for n in (sys.argv[1:] or ['1', '2', '3', '4', '5', '6', '7', '8']):
    tl = timeline(n); bad = []
    hook = [(a, min(b, HOOK), lab) for a, b, k, lab in tl if k == 'still' and a < HOOK - 0.01]
    run = None
    for a, b, k, lab in tl + [(1e9, 1e9, 'anim', 'END')]:
        if k == 'still': run = run or [a, b, []]; run[1] = b; run[2].append(lab)
        else:
            if run and run[1] - run[0] > MAXRUN + 0.05 and run[0] >= HOOK - 0.01: bad.append(run)
            run = None
    anim = sum(b - a for a, b, k, _ in tl if k == 'anim'); tot = tl[-1][1]
    print(f'== v00{n}: {tot:.1f} s, animated {anim:.1f} s ({100*anim/tot:.0f}%)')
    print('  stills in first 10 s:', ', '.join(f'{lab} {a:.1f}-{b:.1f}' for a, b, lab in hook) or 'none')
    print(f'  picture runs > 5 s after the hook: {len(bad)}')
    for a, b, labs in bad: print(f'    {a:6.1f}-{b:6.1f} ({b-a:4.1f} s) {" ".join(dict.fromkeys(labs))}')
    for a, b, k, lab in tl: print(f'    {a:6.2f}-{b:6.2f} {k:5} {lab}')
    bad_total += len(bad) + len(hook)
print('VIOLATIONS', bad_total)
