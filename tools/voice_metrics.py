"""Objective proxies for voice comparison. These do NOT replace human listening:
- WER via local Whisper (intelligibility / pronunciation proxy)
- speaking rate (wpm) and pause ratio (pacing proxy)
- pitch variability in semitones (monotony proxy)"""
import sys, re, glob, numpy as np, librosa
from faster_whisper import WhisperModel
ref = sys.argv[1]; files = sys.argv[2:]
m = WhisperModel("small.en", device="cpu", compute_type="int8")
def words(s): return re.sub(r"[^a-z0-9' ]", " ", s.lower().replace("’","'")).split()
def wer(r, h):
    d = np.arange(len(h)+1)
    for i in range(1, len(r)+1):
        prev, d[0] = d.copy(), i
        for j in range(1, len(h)+1):
            d[j] = min(prev[j]+1, d[j-1]+1, prev[j-1]+(r[i-1]!=h[j-1]))
    return d[-1]/len(r)
R = words(ref)
print(f"{'file':28} {'dur':>5} {'wpm':>4} {'pause%':>6} {'pitchSD(st)':>11} {'WER':>5}  diffs")
for f in files:
    y, sr = librosa.load(f, sr=22050); dur = len(y)/sr
    segs, _ = m.transcribe(librosa.resample(y, orig_sr=sr, target_sr=16000).astype(np.float32), beam_size=5); hyp = " ".join(s.text for s in segs)
    H = words(hyp)
    rms = librosa.feature.rms(y=y)[0]; pause = float((rms < 0.1*np.median(rms[rms>0])).mean())
    f0, vf, _ = librosa.pyin(y, fmin=60, fmax=400, sr=sr); f0 = f0[~np.isnan(f0)]
    st = 12*np.log2(f0/np.median(f0)); 
    diff = [w for w in H if w not in R][:6]
    print(f"{f.split('/')[-1]:28} {dur:5.1f} {len(R)/dur*60:4.0f} {pause*100:6.1f} {st.std():11.2f} {wer(R,H):5.2f}  {diff}")
