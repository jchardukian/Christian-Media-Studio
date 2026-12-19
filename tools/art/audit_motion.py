#!/usr/bin/env python3
"""Motion audit for a Paintings Explained Short (the art equivalent of episodes/verse/ai/audit_motion.py).

Owner rules (2026-12-05/06): the first 10 s fully animated, no still picture; after that no still on screen > 5 s.
For a painting Short "still" means the picture is not moving, so the audit measures the camera itself, frame by frame,
from the same plan the renderer uses (tools/art/render_art.py):
  1. plan: every shot is <= 4.0 s (detail crops of <= 4 s, sprint plan section 3); every shot's two views differ.
  2. camera speed: for every frame, the mean on-screen movement of the painting (9 sample points, frame to frame, in
     output pixels); a frame is "still" below MIN_SPEED px/frame (0.25 px = 7.5 px/s, slower than any planned move).
     Violations: any still frame in the first 10 s; any run of still frames > 5 s after it.
  3. built track (EPDIR/build/track.mp4, if present): mean absolute frame-to-frame change on a blurred 1/8 picture;
     a run of >= 0.3 s under FROZEN is a frozen stretch (a render or concat fault).
Light rays, dust and grain move on every frame as well but are NOT counted: the rule is judged on the painting alone.
usage: audit_motion.py EPDIR [EPDIR ...]   -> prints a report, last line "VIOLATIONS n"."""
import math, pathlib, subprocess, sys
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import render_art as R

HOOK, MAXRUN, MAXSHOT, MIN_SPEED, FROZEN = 10.0, 5.0, 4.0, 0.25, 0.08


def cam_speed(A, f):
    t0, t1 = f / R.FPS, (f + 1) / R.FPS
    now, nxt = A.shots_at(t0), A.shots_at(t1)
    sh = next((s for s in now if any(s is n for n in nxt)), None)   # the shot on screen in both frames (it keeps moving
    if sh is None: return float("inf")                              # through a dissolve); none = a hard cut
    v0, p0 = A.view(sh, t0); v1, p1 = A.view(sh, t1)
    M0, M1 = A.affine(v0, p0, 0.0, sh), A.affine(v1, p1, 0.0, sh)
    d = []
    for u in (180, 540, 900):
        for q in (320, 960, 1600):
            x, y = M0[0] * u + M0[1] * q + M0[2], M0[3] * u + M0[4] * q + M0[5]
            u2, q2 = A.to_screen(M1, x, y); d.append(math.hypot(u2 - u, q2 - q))
    return float(np.mean(d))


def audit(ep):
    A = R.Art(ep); bad = []
    print(f"== {pathlib.Path(ep).name}: {A.L:.2f} s, {len(A.shots)} shots, {len(A.callouts)} callouts, {len(A.layers)} parallax layers")
    for i, s in enumerate(A.shots):
        d = min(s["t1"], A.L) - s["t0"]
        moving = any(abs(a - b) > 1e-6 for a, b in zip(s["a"], s["b"]))
        print(f"    {s['t0']:6.2f}-{min(s['t1'], A.L):6.2f} {d:4.2f} s  {'move ' if moving else 'STILL'} {s.get('note', '')}")
        if d > MAXSHOT + 0.01 and i < len(A.shots) - 1: bad.append(f"shot {i + 1} at {s['t0']:.2f}: {d:.2f} s > {MAXSHOT} s")
        if d > MAXSHOT + 0.01 and i == len(A.shots) - 1 and s["t0"] < A.L - MAXSHOT: bad.append(f"last shot {d:.2f} s > {MAXSHOT} s")
        if not moving: bad.append(f"shot {i + 1} at {s['t0']:.2f}: no camera move")
    sp = np.array([cam_speed(A, f) for f in range(A.N - 1)])
    still = sp < MIN_SPEED
    hook_still = [f for f in range(min(A.N - 1, int(HOOK * R.FPS))) if still[f]]
    if hook_still: bad.append(f"{len(hook_still)} still frames in the first 10 s (first at {hook_still[0] / R.FPS:.2f} s)")
    run0 = None; longest = 0.0
    for f in range(len(still) + 1):
        if f < len(still) and still[f]: run0 = f if run0 is None else run0
        elif run0 is not None:
            L = (f - run0) / R.FPS; longest = max(longest, L)
            if L > MAXRUN and run0 / R.FPS >= HOOK: bad.append(f"still {run0 / R.FPS:.2f}-{f / R.FPS:.2f} s ({L:.2f} s)")
            run0 = None
    fin = sp[np.isfinite(sp)]
    print(f"  camera speed (px/frame): min {fin.min():.2f}, median {np.median(fin):.2f}; still frames (< {MIN_SPEED}): {int(still.sum())};"
          f" longest still run {longest:.2f} s; still frames in the first 10 s: {len(hook_still)}")
    trk = pathlib.Path(ep) / "build/track.mp4"
    if trk.exists():
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(trk), "-vf", "scale=135:240,gblur=sigma=2,format=gray", "-f", "rawvideo", "-"])
        F = np.frombuffer(raw, np.uint8).reshape(-1, 240, 135).astype(np.float32)
        dd = np.abs(np.diff(F, axis=0)).mean((1, 2)); run0, frozen = None, 0
        for k, v in enumerate(list(dd) + [99]):
            if v < FROZEN: run0 = k if run0 is None else run0
            else:
                if run0 is not None and (k - run0) / R.FPS >= 0.3: bad.append(f"frozen track {run0 / R.FPS:.2f}-{k / R.FPS:.2f} s"); frozen += 1
                run0 = None
        print(f"  built track: {len(F)} frames ({len(F) / R.FPS:.2f} s); frame-to-frame change min {dd.min():.2f}, median {np.median(dd):.2f}; frozen runs >= 0.3 s: {frozen}")
    else:
        print("  (no built track yet: frame check skipped)")
    print(f"  violations: {len(bad)}"); [print("   !", b) for b in bad]
    return len(bad)


if __name__ == "__main__":
    print("VIOLATIONS", sum(audit(e) for e in sys.argv[1:]))
