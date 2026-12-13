#!/usr/bin/env python3
"""Motion audit of a finished long video, measured on the decoded file (not the plan).

Owner rules: the first 10 s fully animated; nothing on screen motionless for more than 5 s.
The video is decoded at 480x270 grey, 24 fps. For every frame: mean absolute change from the previous frame and the
share of pixels that changed by >= 2 grey levels. A frame is "still" when fewer than 0.05% of pixels changed (i.e. not
even the stars, ripples or clouds moved). Reports the longest still run, every run > 5 s (violations), whether every
1 s window of the first 10 s has motion, and the per-second motion share. Fades to/from black count as motion only if
pixels actually change; the final black tail after the fade is reported separately (not a violation: the video is over).
Also flags one-frame glitches (a frame unlike both of its neighbours).
usage: audit_motion.py VIDEO OUT.json [W H FPS]   (opt-in, teaser Short 2026-12-13: 270 480 30 for a vertical 30 fps video)"""
import json, subprocess, sys
import numpy as np
video, out = sys.argv[1], sys.argv[2]
w, h, fps = (int(x) for x in sys.argv[3:6]) if len(sys.argv) > 5 else (480, 270, 24)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-vf", f"scale={w}:{h}:flags=area,format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
prev = None; prev2 = None; frac = []; mad = []; lum = []; glitch = []; ring = []; win = []
while True:
    buf = p.stdout.read(w * h)
    if len(buf) < w * h: break
    f = np.frombuffer(buf, np.uint8).astype(np.int16)
    lum.append(float(f.mean()))
    if prev is not None:
        d = np.abs(f - prev); frac.append(float((d >= 2).mean())); mad.append(float(d.mean()))
        if prev2 is not None:   # one-frame glitch: the middle frame differs from both neighbours far more than they differ
            a_ = np.abs(prev - prev2); skip = np.abs(f - prev2)
            bad = (a_ > 12) & (d > 12) & (skip < 4)
            if bad.mean() > 0.0002: glitch.append((round((len(lum) - 2) / fps, 3), round(float(bad.mean()), 5)))
    prev2 = prev; prev = f
    ring.append(f)
    if len(ring) > fps:            # change over the last second (slow drift is sub-pixel per frame but plain over 1 s)
        win.append(float((np.abs(f - ring.pop(0)) >= 3).mean()))
p.wait()
frac = np.array(frac); mad = np.array(mad); lum = np.array(lum); n = len(lum); win = np.array(win)
still_f = frac < 0.0005
# primary rule: a frame is "motionless" when, over the second leading up to it, under 0.1% of the picture changed by
# >= 3 grey levels. A run of such frames longer than 4 s (plus the 1 s window = 5 s with nothing moving) is a violation.
still = np.concatenate([np.zeros(fps, bool), win < 0.001])
# black tail: frames after the last frame brighter than 2 grey levels
last_lit = int(np.max(np.nonzero(lum > 2.0)[0])) if (lum > 2.0).any() else n
runs = []; r0 = None
for i, s in enumerate(list(still) + [False]):
    if s and r0 is None: r0 = i
    elif not s and r0 is not None:
        runs.append((r0 / fps, i / fps)); r0 = None
viol = [(a, b) for a, b in runs if b - a > 4.0 and a * fps < last_lit - fps]
hook = [bool((~still_f[max(0, int(s * fps) - 1):int((s + 1) * fps) - 1]).any()) and (s == 0 or float(win[max(0, int((s + 1) * fps) - 1 - fps)]) >= 0.001) for s in range(10)]
hook_still_frames = int(still_f[:10 * fps].sum())
R = {"frames": n, "duration_s": round(n / fps, 2), "rule": "motionless = <0.1% of pixels changed by >=3 levels over the preceding 1 s; violation = run >4 s (i.e. >5 s with nothing moving)",
     "motionless_frames": int(still.sum()), "longest_motionless_run_s": round(max([b - a for a, b in runs] or [0]), 2), "violations": viol,
     "one_second_change_share_min": round(float(win[: max(1, last_lit - fps)].min()), 4), "one_second_change_share_median": round(float(np.median(win)), 4),
     "frame_to_frame_still_share_info": round(float(still_f.mean()), 4),
     "first_10s_every_second_moving": all(hook), "first_10s_still_frames": hook_still_frames,
     "changed_pixel_share_median": round(float(np.median(frac)), 4), "changed_pixel_share_p1": round(float(np.percentile(frac, 1)), 4),
     "mean_abs_change_median": round(float(np.median(mad)), 3),
     "black_tail_s": round((n - 1 - last_lit) / fps, 2), "luma_mean_median": round(float(np.median(lum)), 1), "luma_max": round(float(lum.max()), 1)}
R["one_frame_glitches"] = glitch
R["pass"] = (not viol) and all(hook) and not glitch
json.dump(R, open(out, "w"), indent=1); print(json.dumps(R, indent=1))
