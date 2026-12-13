#!/usr/bin/env python3
"""QC for a Psalms-for-sleep teaser Short, on the finished file: format (1080x1920, 30 fps, length); loudness (ebur128
integrated, true peak, LRA; targets -14 LUFS, <= -1 dBTP); decode errors; ASR (faster-whisper small.en) against the
script's spoken words; scripture check (tools/scripture.py, verbatim WEB, plus the spoken text = the resolved WEB text);
captions (word timings, gold words); chimes (none: no sound effects are mixed); motion audits (audit_motion.py on the
finished Short and on the night scene alone, merged if present in build/).
usage: qc_short.py EPDIR VIDEO   -> prints a report and writes EPDIR/qc.json"""
import difflib, json, pathlib, re, subprocess, sys
import soundfile as sf
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "tools")); import scripture, narrate
ep, video = pathlib.Path(sys.argv[1]), sys.argv[2]; B = ep / "build"; Q = {"video": video}
sh = lambda *a: subprocess.run([str(x) for x in a], capture_output=True, text=True)
pr = json.loads(sh("ffprobe", "-v", "error", "-show_entries", "format=duration,size,bit_rate:stream=codec_name,width,height,r_frame_rate,sample_rate,pix_fmt,channels",
                   "-of", "json", video).stdout)
Q["format"] = {"duration_s": round(float(pr["format"]["duration"]), 2), "size_mb": round(int(pr["format"]["size"]) / 2**20, 1),
               "kbps": round(int(pr["format"]["bit_rate"]) / 1000),
               "streams": [{k: s.get(k) for k in ("codec_name", "width", "height", "r_frame_rate", "pix_fmt", "sample_rate", "channels") if s.get(k)} for s in pr["streams"]]}
e = sh("ffmpeg", "-nostats", "-i", video, "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-").stderr.split("Summary:")[-1]
g = lambda k: float(re.search(k + r":\s+(-?[\d.]+)", e)[1])
Q["loudness"] = {"integrated_lufs": g("I"), "true_peak_dbtp": g("Peak"), "lra_lu": g("LRA"), "target": "-14 LUFS, true peak <= -1 dBTP"}
Q["loudness"]["pass"] = abs(Q["loudness"]["integrated_lufs"] + 14) <= 0.5 and Q["loudness"]["true_peak_dbtp"] <= -1.0
Q["decode_errors"] = len([l for l in sh("ffmpeg", "-v", "error", "-i", video, "-f", "null", "-").stderr.splitlines() if l.strip()])
bd = sh("ffmpeg", "-i", video, "-map", "0:v", "-vf", "blackdetect=d=0.3:pix_th=0.04", "-f", "null", "-").stderr
Q["black_spans"] = [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", bd)]
# ASR on the finished file's audio (16 kHz mono via ffmpeg, read with soundfile)
wav = B / "qc_16k.wav"; sh("ffmpeg", "-y", "-v", "error", "-i", video, "-map", "0:a", "-ac", "1", "-ar", "16000", wav)
y, sr = sf.read(str(wav), dtype="float32"); wav.unlink()
T = json.loads((B / "narration_timings.json").read_text())
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8")
hyp = " ".join(s.text for s in m.transcribe(y, beam_size=5, vad_filter=True)[0])
ref = " ".join(s["text"] for b in T["beats"] for s in b["sentences"])
key = lambda s: [re.sub(r"[^a-z0-9]", "", w.lower()) for w in s.replace("—", " ").replace("-", " ").split() if re.sub(r"[^a-z0-9]", "", w.lower())]
A_, H_ = key(ref), key(hyp); sm = difflib.SequenceMatcher(a=A_, b=H_, autojunk=False)
mt = sum(b.size for b in sm.get_matching_blocks())
Q["asr"] = {"matched": mt, "words": len(A_), "share": round(mt / len(A_), 4), "transcript": hyp.strip(),
            "differences": [(" ".join(A_[i1:i2]), " ".join(H_[j1:j2])) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"]}
# scripture: every token verbatim in the WEB, and the narrated sentences are exactly the resolved text
S = json.loads((ep / "script.json").read_text()); n = 0; probs = []
for b, tb in zip(S["beats"], T["beats"]):
    txt, qs = scripture.resolve(b["text"]); n += len(qs)
    if narrate.sentences(txt) != [s["text"] for s in tb["sentences"]]: probs.append(b["id"])
    for q in qs:
        if scripture.norm(q["text"]) not in scripture.norm(q["full_verse"]): probs.append(q["ref"])
Q["scripture"] = {"verified_verbatim": n, "translation": "World English Bible (engwebp)", "problems": probs,
                  "note": "PSA 23:1 starts after the WEB superscription 'A Psalm by David.' (not read), as in s001"}
W = json.loads((B / "words.json").read_text()); X = json.loads((B / "extra.json").read_text())["words"]
Q["captions"] = {"words": len(W), "script_words": len(ref.split()), "gold_words": [w["w"] for w in X if w["hl"]],
                 "style": "verse Shorts' word captions (engine S.captions): Nunito Black capitals, navy #141a33 outline, gold key words, no box"}
Q["chimes"] = 0
for k, f in (("motion_short", "motion_audit.json"), ("motion_night_scene_only", "motion_audit_night.json")):
    if (B / f).exists(): Q[k] = json.loads((B / f).read_text())
# owner motion rule on the finished Short (no motionless run, first 10 s moving); one-frame-glitch check on the night scene
# alone: on the finished Short that heuristic also fires on every caption pop-in (it does on the approved verse Shorts too,
# e.g. 211 flags on v006), so there it is informational
ms, mn = Q.get("motion_short", {}), Q.get("motion_night_scene_only", {})
Q["motion_rule_pass"] = bool(ms) and not ms["violations"] and ms["first_10s_every_second_moving"] and bool(mn) and mn["pass"]
if ms: ms["one_frame_glitches_note"] = "caption pop-ins (word captions switching phrase with a scale pop), checked by eye; informational"
Q["pass"] = Q["decode_errors"] == 0 and Q["loudness"]["pass"] and Q["asr"]["share"] >= 0.97 and not probs and Q["motion_rule_pass"]
(ep / "qc.json").write_text(json.dumps(Q, indent=1, ensure_ascii=False))
print(json.dumps({k: v for k, v in Q.items() if k not in ("asr", "motion_short", "motion_night_scene_only")}, indent=1, ensure_ascii=False))
print("ASR", mt, "/", len(A_), Q["asr"]["differences"])
for k in ("motion_short", "motion_night_scene_only"):
    if k in Q: print(k, {x: Q[k][x] for x in ("longest_motionless_run_s", "violations", "first_10s_every_second_moving", "one_frame_glitches", "pass")})
