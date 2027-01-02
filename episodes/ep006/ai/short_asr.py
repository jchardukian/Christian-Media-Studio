#!/usr/bin/env python3
"""ASR check of a spin-off Short's narration (faster-whisper small.en, local, $0): the script words vs what is heard,
numbers normalised (nine hundred thirty = 930). usage: short_asr.py N [WAV]  -> prints JSON (matched %, differences)"""
import sys, json, re, difflib, pathlib, numpy as np, soundfile as sf, librosa
from faster_whisper import WhisperModel
B = pathlib.Path(__file__).resolve().parents[1] / 'build'; n = sys.argv[1]
wav = sys.argv[2] if len(sys.argv) > 2 else str(B / f'short{n}_narration.wav')
T = json.load(open(B / f'short{n}_narration_timings.json'))
script = ' '.join(s['text'] for b in T['beats'] for s in b['sentences'])
y, sr = sf.read(wav); y = y.mean(1) if y.ndim > 1 else y
y = librosa.resample(y.astype(np.float32), orig_sr=sr, target_sr=16000)
segs, _ = WhisperModel('small.en', device='cpu', compute_type='int8').transcribe(y, beam_size=5)
heard = ' '.join(s.text.strip() for s in segs)
NUM = {'930': 'nine hundred thirty', '969': 'nine hundred sixty-nine', '120': 'one hundred twenty', '8': 'eight', '5': 'five', '17': 'seventeen'}
def toks(s):
    s = s.lower().replace('’', "'").replace('-', ' ')
    for k, v in NUM.items(): s = re.sub(rf'\b{k}\b', v.replace('-', ' '), s)
    return [re.sub(r"[^a-z0-9']", '', w) for w in s.split() if re.sub(r"[^a-z0-9']", '', w)]
a, b = toks(script), toks(heard); sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
diffs = [f"{' '.join(a[i1:i2]) or '-'} -> {' '.join(b[j1:j2]) or '-'}" for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal']
m = sum(i2 - i1 for t, i1, i2, j1, j2 in sm.get_opcodes() if t == 'equal')
print(json.dumps({'wav': pathlib.Path(wav).name, 'script_words': len(a), 'matched': m, 'pct': round(100 * m / len(a), 1),
                  'differences': diffs, 'heard': heard}, indent=1))
