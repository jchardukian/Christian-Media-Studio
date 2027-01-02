#!/usr/bin/env python3
"""QC for a finished race video: decode errors, frozen frames, loudness/true peak, speech-recognition word match
against the narration script, and a labelled contact sheet.

usage: python3 tools/race/qc.py VIDEO.mp4 TIMINGS.json CONTACT.png --every 2 [--cols 7] [--thumb 270]
Prints a JSON summary on the last line.
"""
import argparse, difflib, json, os, re, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("timings"); ap.add_argument("contact")
    ap.add_argument("--every", type=float, default=2); ap.add_argument("--cols", type=int, default=7); ap.add_argument("--thumb", type=int, default=270)
    a = ap.parse_args(); out = {}
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.video]).stdout)
    out["duration"] = round(dur, 3)
    p = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate,nb_frames", "-of", "json", a.video])
    out["video"] = json.loads(p.stdout)["streams"][0]
    # 1 decode
    p = run(["ffmpeg", "-v", "error", "-i", a.video, "-f", "null", "-"]); out["decode_errors"] = len([l for l in p.stderr.splitlines() if l.strip()])
    # 2 frozen frames (2 s at -60 dB)
    p = run(["ffmpeg", "-v", "info", "-i", a.video, "-vf", "freezedetect=n=-60dB:d=2", "-map", "0:v", "-f", "null", "-"])
    fr = re.findall(r"freeze_start: ([\d.]+)|freeze_end: ([\d.]+)", p.stderr)
    starts = [float(s) for s, _ in fr if s]; ends = [float(e) for _, e in fr if e]
    out["freezes"] = [[round(s, 2), round(ends[i], 2) if i < len(ends) else round(dur, 2)] for i, s in enumerate(starts)]
    # 3 loudness
    p = run(["ffmpeg", "-nostats", "-i", a.video, "-af", "ebur128=peak=true", "-f", "null", "-"])
    s = p.stderr[p.stderr.rfind("Summary"):]
    out["lufs"] = float(re.search(r"I:\s+(-?[\d.]+)", s)[1]); out["true_peak_dbtp"] = float(re.search(r"Peak:\s+(-?[\d.]+)", s)[1])
    out["lra"] = float(re.search(r"LRA:\s+(-?[\d.]+)", s)[1])
    # 4 ASR on the final file's audio (decoded to a wav first; avoids av decode issues)
    with tempfile.TemporaryDirectory() as td:
        wav = f"{td}/a.wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-ac", "1", "-ar", "16000", wav], check=True)
        from faster_whisper import WhisperModel
        m = WhisperModel("small.en", device="cpu", compute_type="int8")
        import soundfile as sf, numpy as np
        y, _sr = sf.read(wav, dtype="float32")  # pass samples, not a path: some faster-whisper/av versions fail to open files
        segs, _ = m.transcribe(y, beam_size=5, word_timestamps=False)
        hyp_text = " ".join(x.text for x in segs)
        T = json.load(open(a.timings))
        ref_text = " ".join(snt["text"] for b in T["beats"] for snt in b["sentences"])
        key = lambda w: re.sub(r"[^a-z0-9]", "", w.lower().replace("’", "'"))
        R = [key(w) for w in ref_text.split() if key(w)]; H = [key(w) for w in hyp_text.split() if key(w)]
        sm = difflib.SequenceMatcher(a=R, b=H, autojunk=False)
        eq = sum(i2 - i1 for t, i1, i2, _, _ in sm.get_opcodes() if t == "equal")
        out["asr_match"] = f"{eq}/{len(R)} ({eq / len(R):.1%})"
        out["asr_diffs"] = [[" ".join(R[i1:i2]), " ".join(H[j1:j2])] for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"]
        out["asr_text"] = hyp_text.strip()
        # 5 contact sheet
        ts = [round(x * a.every, 2) for x in range(int(dur / a.every) + 1) if x * a.every < dur - 0.2] + [round(dur - 0.2, 2)]
        tw = a.thumb; th = int(tw * out["video"]["height"] / out["video"]["width"]); rows = -(-len(ts) // a.cols)
        sheet = Image.new("RGB", (a.cols * tw, rows * (th + 26)), "#111"); d = ImageDraw.Draw(sheet)
        f = ImageFont.truetype(os.path.join(ROOT, "assets/fonts/Nunito[wght].ttf"), 18)
        for i, t in enumerate(ts):
            pth = f"{td}/{i}.png"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", a.video, "-frames:v", "1", pth], check=True)
            x, y = (i % a.cols) * tw, (i // a.cols) * (th + 26)
            sheet.paste(Image.open(pth).resize((tw, th)), (x, y + 26)); d.text((x + 6, y + 3), f"{int(t // 60)}:{t % 60:04.1f}", fill="#f2c14e", font=f)
        sheet.save(a.contact); out["contact_frames"] = len(ts)
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
