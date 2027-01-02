#!/usr/bin/env python3
"""ASR check of a pillars Short's final audio (faster-whisper small.en, local, $0): script words vs what is heard.
Number words on both sides are turned into integers first ("nine hundred thirty", "nine thirty" and "930" all -> 930),
so a number heard wrong shows up as a difference.
usage: asr_check_long.py EPDIR AUDIO [--tt]   -> JSON (matched %, differences)"""
import sys, json, re, difflib, pathlib, subprocess, numpy as np
from faster_whisper import WhisperModel
ep = pathlib.Path(sys.argv[1]); tt = "--tt" in sys.argv
T = json.load(open(ep / "build" / ("short_narration_tt_timings.json" if tt else "short_narration_timings.json")))
script = ' '.join(s['text'] for b in T['beats'] for s in b['sentences'])
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[2], '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
y = np.frombuffer(raw, np.float32)
segs, _ = WhisperModel('small.en', device='cpu', compute_type='int8').transcribe(y, beam_size=5)
heard = ' '.join(s.text.strip() for s in segs)
ONES = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split())}
TENS = {w: 10 * (i + 2) for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split())}


def run_value(r):
    """Value of a run of number words, e.g. [nine, hundred, sixty, nine] -> [969]; [nine, thirty] -> [930]."""
    r = [w for w in r if w != "and"]
    def small(ws):              # 0-99 from e.g. [sixty, nine] / [twelve] / [forty]
        if len(ws) == 1: return ONES.get(ws[0], TENS.get(ws[0]))
        if len(ws) == 2 and ws[0] in TENS and ws[1] in ONES and ONES[ws[1]] < 10: return TENS[ws[0]] + ONES[ws[1]]
        return None
    if "hundred" in r:
        k = r.index("hundred"); pre = small(r[:k]) if k else 1; post = small(r[k + 1:]) if r[k + 1:] else 0
        if pre is not None and post is not None: return [pre * 100 + post]
    v = small(r)
    if v is not None: return [v]
    if len(r) >= 2 and r[0] in ONES and ONES[r[0]] < 10 and small(r[1:]) is not None and small(r[1:]) >= 10:
        return [ONES[r[0]] * 100 + small(r[1:])]        # colloquial years: "nine thirty", "eight seventy four"
    return [ONES.get(w, TENS.get(w)) for w in r]


def numwords(toks):
    out, i = [], 0
    while i < len(toks):
        w = toks[i]
        if w in ONES or w in TENS or (w == "a" and i + 1 < len(toks) and toks[i + 1] == "hundred"):
            run = [] if w == "a" else [w]; i += 1
            while i < len(toks) and (toks[i] in ONES or toks[i] in TENS or toks[i] in ("hundred", "and")):
                if toks[i] == "and" and not (i + 1 < len(toks) and (toks[i + 1] in ONES or toks[i + 1] in TENS) and "hundred" in run): break
                run.append(toks[i]); i += 1
            out += [str(x) for x in run_value(run)]
        else:
            out.append(w); i += 1
    return [x for x in out if x != "|"]


def toks(s):
    s = s.lower().replace('’', "'").replace('-', ' ')
    s = re.sub(r"[,.;:?!]", " | ", s)
    w = [re.sub(r"[^a-z0-9'|]", '', x) for x in s.split()]
    return numwords([x for x in w if x])


a, b = toks(script), toks(heard); sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
diffs = [f"{' '.join(a[i1:i2]) or '-'} -> {' '.join(b[j1:j2]) or '-'}" for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal']
m = sum(i2 - i1 for t, i1, i2, j1, j2 in sm.get_opcodes() if t == 'equal')
print(json.dumps({'audio': pathlib.Path(sys.argv[2]).name, 'script_words': len(a), 'matched': m, 'pct': round(100 * m / len(a), 1),
                  'differences': diffs, 'heard': heard}, indent=1))
