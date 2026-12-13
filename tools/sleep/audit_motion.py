#!/usr/bin/env python3
"""Motion audit of a finished long video, measured on the decoded file (not the plan).

Owner rules: the first 10 s fully animated; nothing on screen motionless for more than 5 s.
The video is decoded at 480x270 grey, 24 fps. For every frame: mean absolute change from the previous frame and the
share of pixels that changed by >= 2 grey levels. A frame is "still" when fewer than 0.05% of pixels changed (i.e. not
even the stars, ripples or clouds moved). Reports the longest still run, every run > 5 s (violations), whether every
1 s window of the first 10 s has motion, and the per-second motion share. Fades to/from black count as motion only if
pixels actually change; the final black tail after the fade is reported separately (not a violation: the video is over).
usage: audit_motion.py VIDEO OUT.json"""
import json, subprocess, sys
import numpy as np
video, out = sys.argv[1], sys.argv[2]
w, h, fps = 480, 270, 24
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-vf", f"scale={w}:{h}:flags=area,format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
prev = None; frac = []; mad = []; lum = []
while True:
    buf = p.stdout.read(w * h)
    if len(buf) < w * h: break
    f = np.frombuffer(buf, np.uint8).astype(np.int16)
    lum.append(float(f.mean()))
    if prev is not None:
        d = np.abs(f - prev); frac.append(float((d >= 2).mean())); mad.append(float(d.mean()))
    prev = f
p.wait()
frac = np.array(frac); mad = np.array(mad); lum = np.array(lum); n = len(lum)
still = frac < 0.0005
# black tail: frames after the last frame brighter than 2 grey levels
last_lit = int(np.max(np.nonzero(lum > 2.0)[0])) if (lum > 2.0).any() else n
runs = []; r0 = None
for i, s in enumerate(list(still) + [False]):
    if s and r0 is None: r0 = i
    elif not s and r0 is not None:
        runs.append((r0 / fps, i / fps)); r0 = None
viol = [(a, b) for a, b in runs if b - a > 5.0 and a * fps < last_lit - fps]
hook = [bool((~still[int(s * fps):int((s + 1) * fps)]).any()) for s in range(10)]
hook_still_frames = int(still[:10 * fps].sum())
R = {"frames": n, "duration_s": round(n / fps, 2), "still_frames": int(still.sum()), "still_share": round(float(still.mean()), 5),
     "longest_still_run_s": round(max([b - a for a, b in runs] or [0]), 2), "runs_over_5s": viol,
     "first_10s_every_second_moving": all(hook), "first_10s_still_frames": hook_still_frames,
     "changed_pixel_share_median": round(float(np.median(frac)), 4), "changed_pixel_share_p1": round(float(np.percentile(frac, 1)), 4),
     "mean_abs_change_median": round(float(np.median(mad)), 3),
     "black_tail_s": round((n - 1 - last_lit) / fps, 2), "luma_mean_median": round(float(np.median(lum)), 1), "luma_max": round(float(lum.max()), 1)}
R["pass"] = (not viol) and all(hook)
json.dump(R, open(out, "w"), indent=1); print(json.dumps(R, indent=1))
