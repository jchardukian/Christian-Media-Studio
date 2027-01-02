#!/usr/bin/env python3
"""ASR check of a pillars Short's final audio (faster-whisper small.en, local, $0): script words vs what is heard, numbers
normalised (as episodes/pillars/p008_methuselah/asr_check.py, generalised for p010/p011).
usage: asr_short.py AUDIO(wav|mp4) TIMINGS.json  -> JSON (matched %, differences, heard)"""
import sys, json, re, difflib, pathlib, subprocess, numpy as np
from faster_whisper import WhisperModel
T = json.load(open(sys.argv[2]))
script = ' '.join(s['text'] for b in T['beats'] for s in b['sentences'])
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
y = np.frombuffer(raw, np.float32)
segs, _ = WhisperModel('small.en', device='cpu', compute_type='int8').transcribe(y, beam_size=5)
heard = ' '.join(s.text.strip() for s in segs)
NUM = {'11,000': 'eleven thousand', '2,000': 'two thousand', '5,000': 'five thousand', '125': 'a hundred twenty five', '600': 'six hundred',
       '15': 'fifteen', '10': 'ten', '12': 'twelve', '5': 'five', '3': 'three', '8': 'eight'}
def toks(s):
    s = s.lower().replace('’', "'").replace('-', ' ')
    for k, v in NUM.items(): s = re.sub(rf'(?<![\d,]){re.escape(k)}(?![\d,])', v, s)
    return [re.sub(r"[^a-z0-9']", '', w) for w in s.split() if re.sub(r"[^a-z0-9']", '', w)]
a, b = toks(script), toks(heard); sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
diffs = [f"{' '.join(a[i1:i2]) or '-'} -> {' '.join(b[j1:j2]) or '-'}" for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal']
m = sum(i2 - i1 for t, i1, i2, j1, j2 in sm.get_opcodes() if t == 'equal')
print(json.dumps({'audio': pathlib.Path(sys.argv[1]).name, 'script_words': len(a), 'matched': m, 'pct': round(100 * m / len(a), 1),
                  'differences': diffs, 'heard': heard}, indent=1))
