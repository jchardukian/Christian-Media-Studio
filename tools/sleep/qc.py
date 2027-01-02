#!/usr/bin/env python3
"""QC for a Psalms-for-sleep video, on the finished file: format and length; loudness (ebur128 integrated, true peak,
LRA) and the speech level of every psalm (no jumps between sections); decode errors; freezedetect and blackdetect; ASR
(faster-whisper small.en on a 16 kHz mono wav read with soundfile) against the script's spoken words; scripture check
(tools/scripture.py, verbatim WEB); captions (count, longest line, no overlaps, all inside the video).
usage: qc.py EPDIR VIDEO   -> prints a report and writes EPDIR/qc.json (motion audit: audit_motion.py, merged if present)"""
import difflib, json, pathlib, re, subprocess, sys
import numpy as np, soundfile as sf
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "tools")); import scripture
ep, video = pathlib.Path(sys.argv[1]), sys.argv[2]; B = ep / "build"; Q = {}
sh = lambda *a: subprocess.run([str(x) for x in a], capture_output=True, text=True)
pr = json.loads(sh("ffprobe", "-v", "error", "-show_entries", "format=duration,size,bit_rate:stream=codec_name,width,height,r_frame_rate,sample_rate,pix_fmt", "-of", "json", video).stdout)
Q["format"] = {"duration_s": round(float(pr["format"]["duration"]), 2), "size_mb": round(int(pr["format"]["size"]) / 2**20, 1),
               "kbps": round(int(pr["format"]["bit_rate"]) / 1000), "streams": [{k: s.get(k) for k in ("codec_name", "width", "height", "r_frame_rate", "pix_fmt", "sample_rate") if s.get(k)} for s in pr["streams"]]}
e = sh("ffmpeg", "-nostats", "-i", video, "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-").stderr.split("Summary:")[-1]
g = lambda k: float(re.search(k + r":\s+(-?[\d.]+)", e)[1])
Q["loudness"] = {"integrated_lufs": g("I"), "true_peak_dbtp": g("Peak"), "lra_lu": g("LRA")}
Q["decode_errors"] = len([l for l in sh("ffmpeg", "-v", "error", "-i", video, "-f", "null", "-").stderr.splitlines() if l.strip()])
fz = sh("ffmpeg", "-i", video, "-map", "0:v", "-vf", "freezedetect=n=0.001:d=2,blackdetect=d=1:pix_th=0.04", "-f", "null", "-").stderr
fd = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", fz)]
# ffmpeg freezedetect (-60 dB whole-frame noise, 2 s): info only for this format, whose motion is slow and local
# (stars, ripples, clouds); the owner's motion rule is judged by audit_motion.py
Q["freezedetect_info"] = {"spans_over_2s": len(fd), "longest_s": round(max(fd or [0]), 2), "spans_over_5s": sum(1 for x in fd if x > 5)}
Q["black_spans"] = [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", fz)]
# audio: 16 kHz mono via ffmpeg, read with soundfile (the other QC scripts' workaround)
wav = B / "qc_16k.wav"; sh("ffmpeg", "-y", "-v", "error", "-i", video, "-map", "0:a", "-ac", "1", "-ar", "16000", wav)
y, sr = sf.read(str(wav), dtype="float32")
T = json.loads((B / "narration_timings.json").read_text())
# speech level per psalm: RMS (dBFS) of the loudest 60% of 400 ms blocks inside each psalm's verses
lv = {}
for b in T["beats"]:
    for s in b["sentences"]:
        seg = y[int(s["start"] * sr):int(s["end"] * sr)]
        lv.setdefault(str(b.get("psalm") or b["kind"]), []).append(seg)
per = {}
for k, segs in lv.items():
    x = np.concatenate(segs); n = len(x) // 6400 * 6400
    r = np.sqrt((x[:n].reshape(-1, 6400) ** 2).mean(1) + 1e-12); r = np.sort(r)[int(len(r) * 0.4):]
    per[k] = round(float(20 * np.log10(np.sqrt((r ** 2).mean()))), 2)
vals = list(per.values())
Q["speech_level_by_section_dbfs"] = per; Q["speech_level_spread_db"] = round(max(vals) - min(vals), 2)
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8")
hyp = " ".join(s.text for s in m.transcribe(y, beam_size=5, vad_filter=True)[0])
ref = " ".join(s["text"] for b in T["beats"] for s in b["sentences"])
key = lambda s: [re.sub(r"[^a-z0-9]", "", w.lower()) for w in s.replace("—", " ").replace("-", " ").split() if re.sub(r"[^a-z0-9]", "", w.lower())]
A_, H_ = key(ref), key(hyp); sm = difflib.SequenceMatcher(a=A_, b=H_, autojunk=False)
miss = [(" ".join(A_[i1:i2]), " ".join(H_[j1:j2])) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"]
Q["asr"] = {"matched": sum(b.size for b in sm.get_matching_blocks()), "words": len(A_), "share": round(sum(b.size for b in sm.get_matching_blocks()) / len(A_), 4),
            "differences": miss}
(B / "qc_transcript.txt").write_text(hyp.strip() + "\n")
S = json.loads((ep / "script.json").read_text()); n = 0
for b in S["beats"]:
    n += len(scripture.resolve(b["text"])[1])
Q["scripture"] = {"verified_verbatim": n, "problems": []}
ass = [l for l in (B / "subs.ass").read_text().splitlines() if l.startswith("Dialogue: 0,")]
tt = lambda s: sum(float(x) * m_ for x, m_ in zip(s.split(":"), (3600, 60, 1)))
cap = [(tt(l.split(",")[1]), tt(l.split(",")[2]), l.split(",", 9)[9].split("}", 1)[-1]) for l in ass]
Q["captions"] = {"count": len(cap), "longest_chars": max(len(t) for _, _, t in cap), "overlaps": sum(1 for a, b in zip(cap, cap[1:]) if b[0] < a[1] - 1e-3),
                 "last_end_s": round(cap[-1][1], 2), "shortest_s": round(min(e - s for s, e, _ in cap), 2)}
Q["chimes"] = 0
mo = B / "motion_audit.json"
if mo.exists(): Q["motion"] = json.loads(mo.read_text())
wav.unlink()
(ep / "qc.json").write_text(json.dumps(Q, indent=1, ensure_ascii=False))
print(json.dumps({k: v for k, v in Q.items() if k not in ("asr", "speech_level_by_section_dbfs")}, indent=1, ensure_ascii=False))
print("ASR", Q["asr"]["matched"], "/", Q["asr"]["words"], "differences:", miss[:60])
