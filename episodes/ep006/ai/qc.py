#!/usr/bin/env python3
"""QC for the ep006 16:9 long-form (streams frames, so memory stays low).
Checks: decode errors, freezes > 1 s, loudness / true peak, a per-frame motion audit on the picture area above the caption band
(owner rule: first 10 s animated; after that no still picture > 5 s), and a labelled 16:9 contact sheet.
usage: python3 qc.py VIDEO.mp4 CONTACT.jpg [--every 6] [--cols 8] [--thumb 320]"""
import argparse, io, json, re, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)


ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("contact")
ap.add_argument("--every", type=float, default=6.0); ap.add_argument("--cols", type=int, default=8); ap.add_argument("--thumb", type=int, default=320)
a = ap.parse_args(); out = {}
j = json.loads(run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate", "-of", "json", a.video]).stdout)
out["duration"] = round(float(j["format"]["duration"]), 3); out["streams"] = j["streams"]
out["decode_errors"] = len([l for l in run(["ffmpeg", "-v", "error", "-i", a.video, "-f", "null", "-"]).stderr.splitlines() if l.strip()])
p = run(["ffmpeg", "-v", "info", "-i", a.video, "-vf", "freezedetect=n=-60dB:d=1", "-map", "0:v", "-f", "null", "-"])
out["freezes_over_1s"] = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", p.stderr)]
p = run(["ffmpeg", "-nostats", "-i", a.video, "-af", "ebur128=peak=true", "-f", "null", "-"]); s = p.stderr[p.stderr.rfind("Summary"):]
if re.search(r"I:\s+(-?[\d.]+)", s):
    out["lufs"] = float(re.search(r"I:\s+(-?[\d.]+)", s)[1]); out["true_peak_dbtp"] = float(re.search(r"Peak:\s+(-?[\d.]+)", s)[1])
    out["lra"] = float(re.search(r"LRA:\s+(-?[\d.]+)", s)[1])
# motion audit: 192x108 grey proxy, picture area = top 80 % (the burned captions sit below)
W, H = 192, 108; fs = W * H; HP = int(H * 0.80)
proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.video, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
prev = None; d = []; lum = []
while True:
    b = proc.stdout.read(fs)
    if len(b) < fs: break
    f = np.frombuffer(b, np.uint8).reshape(H, W).astype(np.float32)[:HP]; lum.append(float(f.mean()))
    if prev is not None: d.append(float(np.abs(f - prev).mean()))
    prev = f
proc.wait(); d = np.array(d); fps = 30
per_s = [round(float(d[i:i + fps].mean()), 2) for i in range(0, len(d), fps)]
out["motion_per_second_min"] = min(per_s); out["frames"] = len(lum)
TH = 0.15
def longest(arr, start=0):
    run_ = best = 0; bt = 0
    for i, v in enumerate(arr):
        if i < start: continue
        run_ = run_ + 1 if v < TH else 0
        if run_ > best: best, bt = run_, i
    return round(best / fps, 2), round((bt - best + 1) / fps, 2)
out["longest_still_s"], out["longest_still_at_s"] = longest(d)
out["first10s_longest_still_s"] = longest(d[:10 * fps])[0]
out["still_threshold"] = TH
out["darkest_frame_luma"] = round(min(lum), 1); out["brightest_frame_luma"] = round(max(lum), 1)
low = [i for i, v in enumerate(per_s) if v < 0.3]; out["low_motion_seconds_count"] = len(low)
r = best = 0
for i, v in enumerate(per_s): r = r + 1 if v < 0.3 else 0; best = max(best, r)
out["longest_low_motion_run_s"] = best  # consecutive seconds with mean frame change < 0.3 (slow Ken Burns / slowed clip)
# contact sheet (16:9)
ts = np.arange(1.0, out["duration"] - 0.05, a.every); tw = a.thumb; th = tw * 9 // 16
rows = (len(ts) + a.cols - 1) // a.cols; sheet = Image.new("RGB", (a.cols * tw, rows * (th + 22)), (12, 14, 24)); dr = ImageDraw.Draw(sheet)
try: fnt = ImageFont.truetype("DejaVuSans.ttf", 14)
except Exception: fnt = ImageFont.load_default()
for k, t in enumerate(ts):
    im = Image.open(io.BytesIO(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", a.video, "-frames:v", "1", "-vf", f"scale={tw}:{th}", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout))
    x, y = (k % a.cols) * tw, (k // a.cols) * (th + 22); sheet.paste(im, (x, y + 22))
    dr.text((x + 5, y + 3), f"{int(t // 60)}:{t % 60:04.1f}", fill=(242, 193, 78), font=fnt)
sheet.save(a.contact, quality=85)
print(json.dumps(out))
