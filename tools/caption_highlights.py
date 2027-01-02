"""Caption words for a Short: aligned words (tools/align_words.py) + gold key-word highlights (Shorts style).
usage: python3 tools/caption_highlights.py episodes/ep004 short4 'regex of words to light up in gold'"""
import json, re, sys, pathlib
ep, name, hl = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
W = json.load(open(ep / 'build' / f'{name}_words.json'))
for w in W: w['hl'] = bool(re.search(hl, w['w'].lower().strip('.,!?:;\'"“”')))
json.dump({'words': W}, open(ep / 'build' / f'{name}_extra.json', 'w'))
print(name, len(W), 'words,', sum(w['hl'] for w in W), 'highlighted:', ' '.join(w['w'] for w in W if w['hl']))
