#!/usr/bin/env python3
"""QC for a Paintings Explained Short (the checks of docs/research/qc-v015.md), on the finished file:
format and length; loudness (ebur128, true peak); decode errors; freezedetect; ASR (faster-whisper small.en on a 16 kHz
mono wav read with soundfile, compared with the script's spoken words); scripture (tools/scripture.py on the script, and
every on-screen card's display text = its verified WEB text plus "…" only); chime count (sfx_mix --count_only).
usage: qc.py EPDIR VIDEO   -> prints a report and writes EPDIR/build/qc.json"""
import difflib, json, pathlib, re, subprocess, sys
import numpy as np, soundfile as sf
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "tools")); import scripture
ep, video = pathlib.Path(sys.argv[1]), sys.argv[2]; B = ep / "build"; Q = {}
sh = lambda *a: subprocess.run([str(x) for x in a], capture_output=True, text=True)
pr = json.loads(sh("ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,width,height,r_frame_rate,sample_rate", "-of", "json", video).stdout)
Q["format"] = {"duration_s": round(float(pr["format"]["duration"]), 2), "size_mb": round(int(pr["format"]["size"]) / 2**20, 1),
               "streams": [{k: s.get(k) for k in ("codec_name", "width", "height", "r_frame_rate", "sample_rate") if s.get(k)} for s in pr["streams"]]}
e = sh("ffmpeg", "-nostats", "-i", video, "-af", "ebur128=peak=true", "-f", "null", "-").stderr.split("Summary:")[-1]
g = lambda k: float(re.search(k + r":\s+(-?[\d.]+)", e)[1])
Q["loudness"] = {"integrated_lufs": g("I"), "true_peak_dbtp": g("Peak"), "lra_lu": g("LRA")}
Q["decode_errors"] = len([l for l in sh("ffmpeg", "-v", "error", "-i", video, "-f", "null", "-").stderr.splitlines() if l.strip()])
fz = sh("ffmpeg", "-i", video, "-vf", "freezedetect=n=0.003:d=1", "-map", "0:v", "-f", "null", "-").stderr
Q["freezes_1s"] = fz.count("freeze_start")
wav = B / "qc_16k.wav"; sh("ffmpeg", "-y", "-v", "error", "-i", video, "-ac", "1", "-ar", "16000", wav)
y, sr = sf.read(str(wav), dtype="float32")
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8")
hyp = " ".join(s.text for s in m.transcribe(y, beam_size=5)[0])
T = json.loads((B / "narration_timings.json").read_text())
ref = " ".join(s["text"] for b in T["beats"] for s in b["sentences"])
key = lambda s: [re.sub(r"[^a-z0-9]", "", w.lower()) for w in s.replace("—", " ").split() if re.sub(r"[^a-z0-9]", "", w.lower())]
A_, H_ = key(ref), key(hyp); sm = difflib.SequenceMatcher(a=A_, b=H_, autojunk=False)
miss = [(" ".join(A_[i1:i2]), " ".join(H_[j1:j2])) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"]
Q["asr"] = {"matched": sum(b.size for b in sm.get_matching_blocks()), "words": len(A_), "differences": miss, "transcript": hyp.strip()}
S = json.loads((ep / "script.json").read_text()); n = 0; cardbad = []
for b in S["beats"]:
    _, qs = scripture.resolve(b["text"]); n += len(qs)
    for c in b.get("cards", []):
        full = scripture.lookup(c["ref"]); n += 1
        if scripture.norm(c["text"]) not in scripture.norm(full): cardbad.append(c["ref"])
        if c.get("display_text", c["text"]).replace("…", "") != c["text"]: cardbad.append(c["ref"] + " (display text)")
Q["scripture"] = {"verified": n, "problems": cardbad}
cc = sh(sys.executable, ROOT / "tools/sfx_mix.py", ep.relative_to(ROOT) if ep.is_absolute() else ep, "--timings", "narration_timings.json", "--events", "versen2", "--count_only").stdout.strip()
Q["chimes"] = cc
(B / "qc.json").write_text(json.dumps(Q, indent=1, ensure_ascii=False))
print(json.dumps({k: v for k, v in Q.items() if k != "asr"}, indent=1, ensure_ascii=False))
print("ASR", Q["asr"]["matched"], "/", Q["asr"]["words"], "differences:", miss)
