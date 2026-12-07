#!/usr/bin/env python3
"""Long-form subtitles: burned-in phrase captions (ASS) plus an .srt for YouTube closed captions.
Words come from tools/align_words.py (script spelling, Whisper timing). Phrases: at most 2 lines of ~38 chars,
broken at punctuation. While a scripture card shows the same words on screen, those words are left out of the
burned-in captions (the .srt keeps everything).
usage: subtitles.py  ->  out/subs.ass, ../publish/ep005_longform.en.srt"""
import json, pathlib, re, difflib
HERE = pathlib.Path(__file__).resolve().parent; B = HERE.parents[0] / 'build'
W = json.load(open(B / 'long_words.json')); T = json.load(open(B / 'narration_timings.json'))
END = T['duration']; MAXC, MAXDUR = 38, 4.2
key = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())

# words covered by an on-screen scripture card
hide = set(); K = [key(w['w']) for w in W]
for b in T['beats']:
    for c in b.get('cards') or []:
        q = [key(x) for x in c['text'].split() if key(x)]
        lo = max(0, next(i for i, w in enumerate(W) if w['s'] >= b['start'] - 0.5)); hi = lo + 400
        sm = difflib.SequenceMatcher(a=K[lo:hi], b=q, autojunk=False); m = sm.find_longest_match(0, len(K[lo:hi]), 0, len(q))
        if m.size >= max(2, int(len(q) * 0.6)):
            a = lo + m.a - m.b; hide.update(range(max(a, 0), a + len(q)))

def phrases(ws):
    """Split a list of (index, word) into caption phrases."""
    out, cur = [], []
    for i, w in ws:
        cur.append((i, w)); txt = ' '.join(x['w'] for _, x in cur)
        nxt_gap = (W[i + 1]['s'] - w['e']) if i + 1 < len(W) else 9
        end_here = (re.search(r'[.?!]["”’]?$', w['w']) or (re.search(r'[,;:—]$', w['w']) and len(txt) > 22)
                    or nxt_gap > 0.45 or len(txt) > MAXC * 2 - 12 or cur[-1][1]['e'] - cur[0][1]['s'] > MAXDUR)
        if end_here: out.append(cur); cur = []
    if cur: out.append(cur)
    return out

WEAK = {'a', 'an', 'the', 'to', 'be', 'of', 'and', 'is', 'in', 'on', 'for', 'that', 'than', 'with', 'you', 'he', 'she', 'it', 'was', 'his', 'her', 'your', 'more', 'what'}
def lines(txt):
    if len(txt) <= MAXC: return txt
    words = txt.split(); best = None
    for k in range(1, len(words)):
        a, b = ' '.join(words[:k]), ' '.join(words[k:]); sc = abs(len(a) - len(b)) + (0 if re.search(r'[,;:]$', words[k - 1]) else 6) + (8 if words[k - 1].lower() in WEAK else 0) + (99 if max(len(a), len(b)) > MAXC + 4 else 0)
        if best is None or sc < best[0]: best = (sc, a, b)
    return best[1] + '\\N' + best[2]

def ts_ass(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); return f'{int(h)}:{int(m):02d}:{s:05.2f}'
def ts_srt(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); return f'{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)):03d}'

def events(skip):
    ws = [(i, w) for i, w in enumerate(W) if i not in skip]; ev = []
    # keep phrases within a run of consecutive words (a hidden span breaks the run)
    runs, cur = [], []
    for i, w in ws:
        if cur and i != cur[-1][0] + 1: runs.append(cur); cur = []
        cur.append((i, w))
    if cur: runs.append(cur)
    for r in runs:
        for p in phrases(r):
            s, e = p[0][1]['s'], p[-1][1]['e']; ev.append([s, e, ' '.join(x['w'] for _, x in p)])
    for k in range(len(ev)):   # hold each caption a little, never overlapping the next
        nxt = ev[k + 1][0] if k + 1 < len(ev) else END
        ev[k][1] = min(max(ev[k][1] + 0.25, ev[k][0] + 0.9), nxt - 0.04, END)
    return ev

burn = events(hide); full = events(set())
# burned-in captions in the Short's style: Nunito Black capitals, navy outline, words light up as spoken, key words gold
HL = re.compile(r"^(doubt|doubts|doubting|believe|believing|believed|unbelief|unbelieving|faith|honest|honestly|questions?|alone|prayer|pray|prays|trust|help|burdens?)\W*$", re.I)
def groups(skip, maxc=24):
    out, cur = [], []
    for i, w in enumerate(W):
        if i in skip:
            if cur: out.append(cur); cur = []
            continue
        if cur:
            ln = len(' '.join(x['w'] for x in cur)) + 1 + len(w['w'])
            if ln > maxc or re.search(r'[.!?,;:—]["”’]?$', cur[-1]['w']) or w['s'] - cur[-1]['e'] > 0.35: out.append(cur); cur = []
        cur.append(w)
    if cur: out.append(cur)
    return out
G = groups(hide); ev = []
for k, gr in enumerate(G):
    s0 = gr[0]['s'] - 0.05; e0 = gr[-1]['e'] + 0.25
    if k + 1 < len(G): e0 = min(e0, G[k + 1][0]['s'] - 0.06)
    e0 = max(e0, s0 + 0.5)
    t = r'{\fscx86\fscy86\t(0,130,\fscx100\fscy100)}' + '{\\k%d}' % max(0, round((gr[0]['s'] - 0.03 - s0) * 100))
    for n, w in enumerate(gr):
        nxt = gr[n + 1]['s'] - 0.03 if n + 1 < len(gr) else e0
        word = w['w'].upper().replace('{', '').replace('}', '')
        col = r'{\1c&H4EC1F2&}' if HL.search(w['w']) else ''
        t += '{\\k%d}%s%s%s' % (max(1, round((nxt - (w['s'] - 0.03)) * 100)), col, word, r'{\1c&HFFFFFF&}' if col else '') + (' ' if n + 1 < len(gr) else '')
    ev.append((s0, e0, t))
ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1920", "PlayResY: 1080", "WrapStyle: 2", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Cap,Nunito Black,62,&H00FFFFFF,&H73FFFFFF,&H00331A14,&H80000000,0,0,0,0,100,100,0.5,0,1,6,2,2,160,160,78,1", "",
       "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
ass += [f"Dialogue: 0,{ts_ass(s)},{ts_ass(e)},Cap,,0,0,0,,{t}" for s, e, t in ev]
burn = ev
(HERE / 'out/subs.ass').write_text('\n'.join(ass) + '\n')
pub = HERE.parents[0] / 'publish'; pub.mkdir(exist_ok=True)
(pub / 'ep005_longform.en.srt').write_text(''.join(f"{k + 1}\n{ts_srt(s)} --> {ts_srt(e)}\n{lines(t).replace(chr(92) + 'N', chr(10))}\n\n" for k, (s, e, t) in enumerate(full)))
print(len(burn), 'burned captions,', len(full), 'srt cues,', len(hide), 'words left to scripture cards')
