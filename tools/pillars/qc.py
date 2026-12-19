#!/usr/bin/env python3
"""QC for a pillars Short (no narration): decode errors, frozen spans, loudness / true peak, a per-second motion audit
(mean absolute luma change between frames; the owner's rule is no still picture for more than 5 s), black/empty frames,
and a labelled contact sheet.

usage: python3 tools/pillars/qc.py VIDEO.mp4 CONTACT.png [--every 1.0] [--cols 6] [--thumb 270]
Prints a JSON summary on the last line.
"""
import argparse, json, re, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("contact")
    ap.add_argument("--every", type=float, default=1.0); ap.add_argument("--cols", type=int, default=6); ap.add_argument("--thumb", type=int, default=270)
    a = ap.parse_args(); out = {}
    p = run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_name,width,height,r_frame_rate,nb_frames", "-of", "json", a.video])
    j = json.loads(p.stdout); out["duration"] = round(float(j["format"]["duration"]), 3); out["streams"] = j["streams"]
    out["decode_errors"] = len([l for l in run(["ffmpeg", "-v", "error", "-i", a.video, "-f", "null", "-"]).stderr.splitlines() if l.strip()])
    p = run(["ffmpeg", "-v", "info", "-i", a.video, "-vf", "freezedetect=n=-60dB:d=1", "-map", "0:v", "-f", "null", "-"])
    out["freezes_over_1s"] = re.findall(r"freeze_duration: ([\d.]+)", p.stderr)
    p = run(["ffmpeg", "-nostats", "-i", a.video, "-af", "ebur128=peak=true", "-f", "null", "-"]); s = p.stderr[p.stderr.rfind("Summary"):]
    out["lufs"] = float(re.search(r"I:\s+(-?[\d.]+)", s)[1]); out["true_peak_dbtp"] = float(re.search(r"Peak:\s+(-?[\d.]+)", s)[1])
    # motion audit on a 135x240 grey proxy
    w, h = 135, 240
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.video, "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
    d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2)); fps = 30
    per_s = [round(float(d[i:i + fps].mean()), 2) for i in range(0, len(d), fps)]
    out["motion_per_second"] = per_s; out["min_motion"] = min(per_s)
    still = 0; longest = 0
    for v in d:
        still = still + 1 if v < 0.15 else 0; longest = max(longest, still)
    out["longest_still_s"] = round(longest / fps, 2)
    lum = fr.mean(axis=(1, 2)); out["darkest_frame_luma"] = round(float(lum.min()), 1); out["brightest_frame_luma"] = round(float(lum.max()), 1)
    # contact sheet
    ts = np.arange(0, out["duration"] - 0.05, a.every); tw = a.thumb; th = int(tw * 16 / 9)
    rows = (len(ts) + a.cols - 1) // a.cols; sheet = Image.new("RGB", (a.cols * tw, rows * (th + 26)), (12, 14, 24)); dr = ImageDraw.Draw(sheet)
    try: f = ImageFont.truetype("DejaVuSans.ttf", 16)
    except Exception: f = ImageFont.load_default()
    for k, t in enumerate(ts):
        im = Image.open(__import__("io").BytesIO(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", a.video, "-frames:v", "1", "-vf", f"scale={tw}:{th}", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout))
        x, y = (k % a.cols) * tw, (k // a.cols) * (th + 26); sheet.paste(im, (x, y + 26)); dr.text((x + 6, y + 4), f"{t:.1f}s", fill=(242, 193, 78), font=f)
    sheet.save(a.contact)
    print(json.dumps(out))


if __name__ == "__main__":
    main()
