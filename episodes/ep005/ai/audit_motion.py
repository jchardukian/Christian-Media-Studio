#!/usr/bin/env python3
"""Audit a shot plan against the owner's hook rule (2026-12-06): first 10 s animated clips only; after that a still picture
is on screen at most 5 s before the next animation. usage: audit_motion.py [--plan] [long|1|2|3]"""
import json, sys
import build_track as bt
from shots_short import SHORT1, SHORT2, SHORT3
HOOK, MAXRUN = 10.0, 5.0
PLAN = '--plan' in sys.argv   # before generation: count planned clips as ~5 s clips
sys.argv = [a for a in sys.argv if a != '--plan']

def segs_for(sid, d):
    img, clip = bt.src(sid); kind = bt.byid[sid][2]
    planned = PLAN and clip is None and (kind == 'clip' or (kind.startswith('reuse:') and bt.byid.get(kind.split(':')[1], ('', 0, ''))[2] == 'clip'))
    if clip is None and not planned: return [('still', d, sid)]
    cd0 = min((bt.ASSUME if planned else bt.dur(clip)) - bt.CLIPSTART.get(sid, 0.0), bt.CLIPMAX.get(sid, 99)); pp = sid not in bt.NOPP and d > cd0 + 0.04
    cd = min((4 if sid in bt.PPLOOP else 2) * cd0 if pp else cd0, d); hold = max(0.0, d - cd); tail = hold / 2 if hold > bt.STILLMAX else 0.0; hold -= tail
    if sid in bt.CLIPFIRST: tail, hold = tail + hold, 0.0
    return [x for x in (('still', hold, sid), ('anim', cd, sid), ('still', tail, sid + '(last frame)')) if x[1] > 0.04]

def timeline(which):
    if which == 'long':
        order, A, segend, plan = bt.order, bt.A, bt.segend, bt.plan
    else:
        T = json.load(open(bt.B / f'short{which}_narration_timings.json')); beats = T['beats']
        order = []; [order.append(b['scene']) for b in beats if b['scene'] not in order]
        A = {sc: (0.0 if i == 0 else [b for b in beats if b['scene'] == sc][0]['start'] - 0.25) for i, sc in enumerate(order)}
        segend = {sc: (A[order[i + 1]] + 0.4 if i < len(order) - 1 else T['duration']) for i, sc in enumerate(order)}
        sc_of = lambda t: max((sc for sc in order if A[sc] <= t + 0.2), key=lambda sc: A[sc])
        plan = {sc: [] for sc in order}
        for s in {'1': SHORT1, '2': SHORT2, '3': SHORT3}[which]: plan[sc_of(s[1])].append(s)
        order = [sc for sc in order if plan[sc]]; segend = {sc: (A[order[i + 1]] + 0.4 if i < len(order) - 1 else T['duration']) for i, sc in enumerate(order)}
    out = []
    for sc in order:
        sh = plan[sc]
        for j, s in enumerate(sh):
            t0 = A[sc] if j == 0 else s[1]; t1 = sh[j + 1][1] if j + 1 < len(sh) else (A[order[order.index(sc) + 1]] if sc != order[-1] else segend[sc])
            t = t0
            for k, d, lab in segs_for(s[0], t1 - t0): out.append((t, t + d, k, lab)); t += d
    return out

if __name__ == '__main__':
    for w in (sys.argv[1:] or ['long', '1', '2', '3']):
        tl = timeline(w); bad = []
        hook = [(a, min(b, HOOK), lab) for a, b, k, lab in tl if k == 'still' and a < HOOK]
        run = None
        for a, b, k, lab in tl + [(1e9, 1e9, 'anim', 'END')]:
            if k == 'still': run = run or [a, b, []]; run[1] = b; run[2].append(lab)
            else:
                if run and run[1] - run[0] > MAXRUN + 0.05 and run[0] >= HOOK - 0.01: bad.append(run)
                run = None
        anim = sum(b - a for a, b, k, _ in tl if k == 'anim'); tot = tl[-1][1]
        print(f'== {w}: {tot:.1f} s, animated {anim:.1f} s ({100*anim/tot:.0f}%)')
        print('  stills in first 10 s:', ', '.join(f'{lab} {a:.1f}-{b:.1f}' for a, b, lab in hook) or 'none')
        print(f'  picture runs > 5 s after the hook: {len(bad)}, total {sum(r[1]-r[0] for r in bad):.1f} s')
        for a, b, labs in bad: print(f'    {a:6.1f}-{b:6.1f} ({b-a:4.1f} s) {" ".join(dict.fromkeys(labs))}')
