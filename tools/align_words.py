"""Word-level timestamps for captions: local Whisper timings mapped onto the exact
script words (so captions never show ASR spelling errors). Also reports ASR word
error rate as a pronunciation/intelligibility proxy.
usage: python3 tools/align_words.py episodes/ep001/build/short_narration.wav episodes/ep001/build/short_narration_timings.json out.json"""
import sys, json, re, difflib, numpy as np, soundfile as sf, librosa
from faster_whisper import WhisperModel
wav, timings, out = sys.argv[1:4]
T = json.load(open(timings))
script_words = [w for b in T["beats"] for s in b["sentences"] for w in s["text"].split()]
y, sr = sf.read(wav); y = librosa.resample(y.astype(np.float32), orig_sr=sr, target_sr=16000)
m = WhisperModel("small.en", device="cpu", compute_type="int8")
segs, _ = m.transcribe(y, word_timestamps=True, beam_size=5)
hyp = [w for s in segs for w in s.words]
key = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
A = [key(w) for w in script_words]; Bk = [key(w.word) for w in hyp]
sm = difflib.SequenceMatcher(a=A, b=Bk, autojunk=False)
times = [None] * len(A)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1): times[i1 + k] = (hyp[j1 + k].start, hyp[j1 + k].end)
    elif j2 > j1:  # spread replaced span over hyp span
        s0, e0 = hyp[j1].start, hyp[j2 - 1].end
        for k in range(i2 - i1):
            times[i1 + k] = (s0 + (e0 - s0) * k / (i2 - i1), s0 + (e0 - s0) * (k + 1) / (i2 - i1))
# fill gaps by interpolation
for i in range(len(times)):
    if times[i] is None:
        prev = next((times[j] for j in range(i - 1, -1, -1) if times[j]), (0, 0))
        nxt = next((times[j] for j in range(i + 1, len(times)) if times[j]), (prev[1] + 0.3, prev[1] + 0.6))
        times[i] = (prev[1], min(nxt[0], prev[1] + 0.35))
words = [{"w": w.replace("“", "").replace("”", "").replace("’", "'"), "s": round(a, 3), "e": round(b, 3)} for w, (a, b) in zip(script_words, times)]
hl = re.compile(r"(thousand|million|hundred|sixty|forgave|mountain|mercy|forgiven|throat|real|math|twist|years|denarii|talents)", re.I)
for w in words: w["hl"] = bool(hl.search(w["w"]))
json.dump(words, open(out, "w"), indent=0)
eq = sum(i2 - i1 for t, i1, i2, _, _ in sm.get_opcodes() if t == "equal")
print(f"{len(words)} words aligned; exact ASR matches {eq}/{len(A)} ({eq/len(A):.1%})")
