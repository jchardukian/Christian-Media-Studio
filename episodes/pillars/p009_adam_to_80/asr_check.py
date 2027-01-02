#!/usr/bin/env python3
"""ASR check of the p009_adam_to_80 (v026) narration (faster-whisper small.en, local, $0): script words vs what is heard, numbers
normalised. usage: asr_check.py AUDIO (wav or mp4) [TIMINGS.json]  -> JSON (matched %, differences)"""
import sys, json, re, difflib, pathlib, subprocess, numpy as np
from faster_whisper import WhisperModel
B = pathlib.Path(__file__).resolve().parent / 'build'
T = json.load(open(sys.argv[2] if len(sys.argv) > 2 else B / 'short_narration_timings.json'))   # the short cut: build/short_b_timings_sfx.json
script = ' '.join(s['text'] for b in T['beats'] for s in b['sentences'])
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
y = np.frombuffer(raw, np.float32)
segs, _ = WhisperModel('small.en', device='cpu', compute_type='int8').transcribe(y, beam_size=5)
heard = ' '.join(s.text.strip() for s in segs)
NUM = {'930': 'nine hundred thirty', '950': 'nine hundred fifty', '600': 'six hundred', '175': 'a hundred seventy five',
       '120': 'a hundred twenty', '90': 'ninety', '80': 'eighty', '70': 'seventy', '100': 'a hundred'}
def toks(s):
    s = s.lower().replace('’', "'").replace('-', ' ').replace('storey', 'story')
    for k, v in NUM.items(): s = re.sub(rf'\b{k}\b', v, s)
    return [re.sub(r"[^a-z0-9']", '', w) for w in s.split() if re.sub(r"[^a-z0-9']", '', w)]
a, b = toks(script), toks(heard); sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
diffs = [f"{' '.join(a[i1:i2]) or '-'} -> {' '.join(b[j1:j2]) or '-'}" for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal']
m = sum(i2 - i1 for t, i1, i2, j1, j2 in sm.get_opcodes() if t == 'equal')
print(json.dumps({'audio': pathlib.Path(sys.argv[1]).name, 'script_words': len(a), 'matched': m, 'pct': round(100 * m / len(a), 1),
                  'differences': diffs, 'heard': heard}, indent=1))
