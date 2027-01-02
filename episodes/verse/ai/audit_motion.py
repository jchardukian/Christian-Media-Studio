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
def audit_edit(n):
    """v007/v008 (shots.EDIT, 2026-12-09 owner rule): every clip forward only; no clip footage used twice (no loop, no
    ping-pong); no segment past its clip's end (no freeze padding); a clip's two segments never back to back unless it is
    the same shot continuing; speed 0.85-1 before the end card; at most 9 distinct clips. Then, on the built track (if it
    exists), frame checks: no frozen run >= 0.3 s, and no frame that repeats an earlier frame of the same clip (catches a
    reversed or looped segment). Returns the number of violations."""
    import json, subprocess, numpy as np
    pl = bt.edit_plan(n); bad = []; T = json.load(open(bt.TIM(n)))   # VSUF=_s (2026-12-23): the variant's timings
    OFF = T['beats'][-1]['start'] - 0.35; used = {}
    print(f'== v{int(n):03d}{bt.VSUF} (forward-only edit): {pl[-1][2]:.2f} s, {len({e[0] for e in pl})} clips, {sum(not e[5] for e in pl)} shots')
    import re as _re                                              # Shorts whose end card is blurred over the live track
    LIVE = (_re.search(r'LIVE_END=\$\{LIVE_END-"([^"]*)"\}', (bt.HERE / 'finish.sh').read_text()) or [None, ''])[1].split()
    DRIFT = (_re.search(r'END_DRIFT=\$\{END_DRIFT-"([^"]*)"\}', (bt.HERE / 'finish.sh').read_text()) or [None, ''])[1].split()
    holds = []
    for i, (cid, t0, t1, cin, sp, cont) in enumerate(pl):
        if sp == 0:                                               # opt-in end-card hold (2026-12-10): only under the blurred end card
            print(f'    {t0:6.2f}-{t1:6.2f} hold  {cid} last frame, under the blurred end card')
            # follow CTA (2026-12-12): with finish.sh END_DRIFT the blurred end card background pushes in slowly, so the held
            # frame keeps moving on screen; the hold may then run up to the owner's 5 s still limit (else 3 s as before)
            hmax = 5.0 if str(int(n)) in DRIFT else 3.0
            if not (i == len(pl) - 1 and cont and t0 >= OFF - 0.01 and str(int(n)) in LIVE and t1 - t0 <= hmax + 1e-6):
                bad.append(f'{cid} @ {t0:.2f}: hold allowed only as the last entry, under the blurred live end card, at most {hmax:.0f} s')
            holds.append((t0, t1)); continue
        clip = bt.src(cid)[1]; cl = bt.dur(clip) if clip.exists() else (10.04 if bt.byid[cid][2] == 'clip10' else 5.0417)
        c1 = cin + (t1 - t0) * sp
        cl = min(cl, getattr(bt.shots, 'USABLE', {}).get(cid, cl))   # QC limit (a flaw later in the clip)
        print(f'    {t0:6.2f}-{t1:6.2f} anim  {cid} clip {cin:.2f}-{c1:.2f} of {cl:.2f} s at {sp}x' + (' (same shot, under the end card)' if cont else '') + ('' if clip.exists() else ' [clip missing]'))
        if not 0 < sp <= 1: bad.append(f'{cid} @ {t0:.2f}: speed {sp} (forward only, never faster or reversed)')
        if sp < 0.85 and t0 < OFF - 0.01: bad.append(f'{cid} @ {t0:.2f}: speed {sp} below 0.85 before the end card')
        if c1 > cl + 0.005: bad.append(f'{cid} @ {t0:.2f}: needs clip up to {c1:.3f} s, clip is {cl:.3f} s (would freeze)')
        for a, b in used.get(cid, []):
            if cin < b - 0.005 and a < c1 - 0.005: bad.append(f'{cid} @ {t0:.2f}: re-uses clip footage {max(a, cin):.2f}-{min(b, c1):.2f} s (loop)')
        if i and pl[i - 1][4] == 0: bad.append(f'{cid} @ {t0:.2f}: footage after a hold (a hold must be the last entry)')
        elif i and pl[i - 1][0] == cid and not (cont and abs(pl[i - 1][3] + (pl[i - 1][2] - pl[i - 1][1]) * pl[i - 1][4] - cin) < 0.01):
            bad.append(f'{cid} @ {t0:.2f}: same clip back to back')
        used.setdefault(cid, []).append((cin, c1))
    if len(used) > 9: bad.append(f'{len(used)} distinct clips (max 9)')
    trk = bt.OUT / f'v{n}{bt.VSUF}_track.mp4'
    if trk.exists():
        raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(trk), '-vf', 'scale=72:128,format=gray', '-f', 'rawvideo', '-'])
        F = np.frombuffer(raw, np.uint8).reshape(-1, 128, 72).astype(np.float32); nf = len(F)
        cut = np.zeros(nf, int)                                   # which edit entry each frame belongs to
        for i, e in enumerate(pl): cut[round(e[1] * 30):] = i
        d = np.abs(np.diff(F, axis=0)).mean((1, 2)); still, run0, worst = 0, None, 0.0
        inhold = lambda k: any(round(a * 30) - 1 <= k < round(b * 30) for a, b in holds)
        for k, v in enumerate(d):                                 # frozen: consecutive frame differences ~0
            if v < 0.08 and not inhold(k): run0 = k if run0 is None else run0
            else:
                if run0 is not None and (k - run0) / 30 >= 0.3: bad.append(f'frozen {run0/30:.2f}-{k/30:.2f} s'); still += 1
                run0 = None
        rep = 0                                                   # a frame that repeats any earlier frame (>= 10 frames back)
        for k in range(12, nf):                                   # much more closely than the frame 10 back: a reversed, looped
            if inhold(k): continue                                 # the opt-in end-card hold (checked above)
            m = np.abs(F[max(0, k - 400):k - 9] - F[k]).mean((1, 2)).min()   # or re-used segment. Calibrated 2026-12-09: forward
            r10 = np.abs(F[k - 10] - F[k]).mean()                 # clips score 1.0; ping-pong 0.03, re-use 0.003, v004/v006 flagged
            if m < 0.6 and m < 0.3 * r10:
                rep += 1
                if rep <= 3: bad.append(f'frame {k/30:.2f} s repeats an earlier frame (reversed, looped or re-used footage)')
        print(f'  track frames {nf} ({nf/30:.2f} s): frozen runs >= 0.3 s: {still}; repeated frames: {rep}; min frame-to-frame change {d.min():.2f}'
              + (f'; end-card hold {sum(b - a for a, b in holds):.2f} s (allowed, under the blurred end card)' if holds else ''))
    else: print('  (no built track yet: frame checks skipped)')
    print(f'  stills in first 10 s: none (every entry is a clip); violations: {len(bad)}'); [print('   !', b) for b in bad]
    return len(bad)

bad_total = 0
for n in (sys.argv[1:] or ['1', '2', '3', '4', '5', '6', '7', '8']):
    if n in bt.shots.EDIT and (not bt.VSUF or (n, bt.VSUF) in bt.shots.VARIANT): bad_total += audit_edit(n); continue
    tl = timeline(n); bad = []
    hook = [(a, min(b, HOOK), lab) for a, b, k, lab in tl if k == 'still' and a < HOOK - 0.01]
    run = None
    for a, b, k, lab in tl + [(1e9, 1e9, 'anim', 'END')]:
        if k == 'still': run = run or [a, b, []]; run[1] = b; run[2].append(lab)
        else:
            if run and run[1] - run[0] > MAXRUN + 0.05 and run[0] >= HOOK - 0.01: bad.append(run)
            run = None
    anim = sum(b - a for a, b, k, _ in tl if k == 'anim'); tot = tl[-1][1]
    print(f'== v{int(n):03d}{bt.VSUF}: {tot:.1f} s, animated {anim:.1f} s ({100*anim/tot:.0f}%)')
    print('  stills in first 10 s:', ', '.join(f'{lab} {a:.1f}-{b:.1f}' for a, b, lab in hook) or 'none')
    print(f'  picture runs > 5 s after the hook: {len(bad)}')
    for a, b, labs in bad: print(f'    {a:6.1f}-{b:6.1f} ({b-a:4.1f} s) {" ".join(dict.fromkeys(labs))}')
    for a, b, k, lab in tl: print(f'    {a:6.2f}-{b:6.2f} {k:5} {lab}')
    bad_total += len(bad) + len(hook)
print('VIOLATIONS', bad_total)
