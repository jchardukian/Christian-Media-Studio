#!/usr/bin/env python3
"""ASR check: transcribe a WAV with faster-whisper (numpy array from soundfile, not a path) and list every place the
recognised words differ from the expected text. usage: asr_check.py WAV (TIMINGS.json | --text "expected") [--from S --to S]"""
import sys, json, re, difflib, numpy as np, soundfile as sf, librosa
from faster_whisper import WhisperModel
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
y, sr = sf.read(a[0], dtype='float32'); y = y.mean(1) if y.ndim > 1 else y
t0, t1 = float(opt('--from', 0)), opt('--to'); y = y[int(t0 * sr): int(float(t1) * sr) if t1 else None]
y = librosa.resample(y, orig_sr=sr, target_sr=16000)
exp = opt('--text') or ' '.join(s['text'] for b in json.load(open(a[1]))['beats'] for s in b['sentences'])
m = WhisperModel('small.en', device='cpu', compute_type='int8')
segs, _ = m.transcribe(y, beam_size=5); hyp = ' '.join(s.text for s in segs)
num = {'1': 'one', '2': 'two', '3': 'three', '988': 'nine eight eight'}
key = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
A = [key(w) for w in exp.split() if key(w)]; B = [key(w) for w in hyp.split() if key(w)]
sm = difflib.SequenceMatcher(a=A, b=B, autojunk=False); diffs = [(t, ' '.join(A[i1:i2]), ' '.join(B[j1:j2])) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal']
print('ASR:', hyp.strip()[:400] + ('…' if len(hyp) > 400 else ''))
print(f'words {len(A)}, matched {sum(b.size for b in sm.get_matching_blocks())} ({100*sum(b.size for b in sm.get_matching_blocks())/max(1,len(A)):.1f}%)')
for t, x, z in diffs: print(f'  {t:8} script: {x!r:40} heard: {z!r}')
