#!/usr/bin/env python3
"""Dim sleep captions (ASS, burned in) + full .srt + chapter list for a Psalms-for-sleep video.

Captions keep the channel's caption look (Nunito Black capitals, navy outline, no box, lower third) but are made for
sleep: soft off-white at ~65% opacity, a thin translucent outline, one phrase at a time with slow fades, no word-by-word
highlight, no gold key words, no pop-in scale. Phrases never cross a verse and break at punctuation (one line, at most
~40 characters, two lines only for a long unbroken run).
Psalm titles: a small quiet label at each psalm start (top left; "PSALM" in Nunito Black, spaced, dim gold; the number in
Fraunces, dim cream), and an opening title card. Words come from tools/align_words.py (script spelling, Whisper timing).
usage: captions.py EPDIR   -> build/subs.ass, publish/sleep_s001.en.srt, build/chapters.json"""
import json, pathlib, re, sys
ep = pathlib.Path(sys.argv[1]); B = ep / "build"; PUB = ep / "publish"; PUB.mkdir(exist_ok=True)
T = json.loads((B / "narration_timings.json").read_text()); W = json.loads((B / "words.json").read_text())
END = T["duration"]; MAXC = 44

# word index -> beat (verse) id, so phrases never run across a verse
bounds = []; i = 0
for b in T["beats"]:
    n = sum(len(s["text"].split()) for s in b["sentences"]); bounds.append((i, i + n, b)); i += n
assert i == len(W), (i, len(W))


WEAK = {"a", "an", "the", "of", "to", "and", "in", "on", "for", "my", "your", "his", "her", "their", "our", "its", "with", "from",
        "by", "at", "is", "be", "will", "shall", "who", "that", "as", "i", "me", "you", "he", "o", "all", "than", "not", "don't"}
GOOD_START = {"and", "but", "for", "who", "that", "when", "like", "because", "with", "from", "in", "on", "to", "as", "until",
              "where", "which", "or", "nor", "so", "than", "into", "before", "over", "under", "through"}
key = lambda w: re.sub(r"[^a-z']", "", w.lower().replace("’", "'"))


def phrases(ws):
    """Clauses at punctuation (or a pause > 0.5 s); a clause longer than MAXC is split into the fewest near-equal parts,
    choosing word boundaries that never leave a weak word (of, the, my ...) at the end of a caption and prefer to start
    the next one with a joining word (and, for, who ...)."""
    clauses, cur = [], []
    for w in ws:
        if cur and (w["s"] - cur[-1]["e"] > 0.5): clauses.append(cur); cur = []
        cur.append(w)
        if re.search(r'[.!?,;:—]["”’]?$', w["w"]): clauses.append(cur); cur = []
    if cur: clauses.append(cur)
    out = []
    for c in clauses:
        txt = lambda xs: " ".join(x["w"] for x in xs)
        if len(txt(c)) <= MAXC: out.append(c); continue
        n = -(-len(txt(c)) // MAXC); best = None
        def split(xs, k):   # best split of xs into k parts
            if k == 1: return (0 if len(txt(xs)) <= MAXC + 2 else 99 + len(txt(xs)), [xs])
            res = None
            for i in range(1, len(xs)):
                L = txt(xs[:i])
                if len(L) > MAXC + 2: break
                pen = abs(len(L) - len(txt(xs)) / k) * 0.15 + (12 if key(xs[i - 1]["w"]) in WEAK else 0) + (0 if key(xs[i]["w"]) in GOOD_START else 3)
                sub = split(xs[i:], k - 1); sc = pen + sub[0]
                if res is None or sc < res[0]: res = (sc, [xs[:i]] + sub[1])
            return res or (999, [xs])
        out += split(c, n)[1]
    # merge short neighbours inside one sentence when the result still fits on one line
    m = []
    for p in out:
        if m and len(txt(m[-1] + p)) <= MAXC and not re.search(r'[.!?]["”’]?$', m[-1][-1]["w"]) and (len(p) <= 2 or len(m[-1]) <= 2):
            m[-1] = m[-1] + p
        else:
            m.append(p)
    return m


ev = []
MINDUR = 1.1   # a caption on screen for less than this (short phrase, or squeezed word timings) blinks: merge it
for a, b_, beat in bounds:
    ps = phrases(W[a:b_])
    k = 0
    while k < len(ps):   # merge a too-short phrase into the next one of the same verse (or the previous, at the end)
        dur = ps[k][-1]["e"] - ps[k][0]["s"]
        if dur < MINDUR and len(ps) > 1:
            if k + 1 < len(ps): ps[k:k + 2] = [ps[k] + ps[k + 1]]
            else: ps[k - 1:k + 1] = [ps[k - 1] + ps[k]]; k -= 1
            continue
        k += 1
    for p in ps:
        t = " ".join(x["w"] for x in p)
        if len(t) > MAXC + 2:   # a merge made it long: two balanced lines
            wds = t.split()
            j = min(range(1, len(wds)), key=lambda i: abs(len(" ".join(wds[:i])) - len(" ".join(wds[i:]))) * 0.5
                    + (0 if re.search(r'[.!?,;:]["”’]?$', wds[i - 1]) else 8) + (10 if key(wds[i - 1]) in WEAK else 0))
            t = " ".join(wds[:j]) + "\\N" + " ".join(wds[j:])
        ev.append([p[0]["s"] - 0.12, p[-1]["e"] + 0.45, t])
for k in range(len(ev)):
    nxt = ev[k + 1][0] if k + 1 < len(ev) else END
    ev[k][1] = min(max(ev[k][1], ev[k][0] + 1.2), nxt - 0.08, END - 1)


def ts_ass(t): h, r = divmod(max(t, 0), 3600); m, s = divmod(r, 60); return f"{int(h)}:{int(m):02d}:{s:05.2f}"
def ts_srt(t): t = max(t, 0); h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"
def esc(s): return s.replace("{", "(").replace("}", ")")


ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1920", "PlayResY: 1080", "WrapStyle: 0", "ScaledBorderAndShadow: yes", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       # soft off-white (#ECE5D5) at ~55% opacity, navy (#141A33) outline at ~45%: readable on the dark shore, never bright
       "Style: Cap,Nunito Black,47,&H59D5E5EC,&H59D5E5EC,&H80331A14,&HFF000000,0,0,0,0,100,100,1.5,0,1,3.2,0,2,220,220,86,1",
       "Style: Lab,Nunito Black,34,&H604EC1F2,&H604EC1F2,&H90331A14,&HFF000000,0,0,0,0,100,100,10,0,1,2,0,7,130,130,96,1",
       "Style: Num,Fraunces,92,&H48E4F3FB,&H48E4F3FB,&H80331A14,&HFF000000,0,0,0,0,100,100,1,0,1,2.5,0,7,130,130,138,1",
       "Style: Title,Fraunces,100,&H38E4F3FB,&H38E4F3FB,&H80331A14,&HFF000000,0,0,0,0,100,100,1,0,1,2.5,0,8,100,100,300,1",
       "Style: Sub,Nunito Black,38,&H404EC1F2,&H404EC1F2,&H80331A14,&HFF000000,0,0,0,0,100,100,10,0,1,2,0,8,100,100,430,1", "",
       "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for s, e, t in ev:
    ass.append(f"Dialogue: 0,{ts_ass(s)},{ts_ass(e)},Cap,,0,0,0,,{{\\fad(280,420)}}{esc(t.upper())}")
# opening title card (fades in under the intro, out before the first psalm)
first_psalm = next(b for b in T["beats"] if b["kind"] == "verse")
ass.append(f"Dialogue: 1,{ts_ass(1.2)},{ts_ass(11.5)},Title,,0,0,0,,{{\\fad(1800,2200)}}Psalms for Sleep")
ass.append(f"Dialogue: 1,{ts_ass(2.2)},{ts_ass(11.5)},Sub,,0,0,0,,{{\\fad(1800,2200)}}SCRIPTURE FOR REST")
# psalm labels + chapters
chapters = [(0.0, "Welcome")]; seen = set()
for b in T["beats"]:
    if b["kind"] == "verse" and b["psalm"] not in seen:
        seen.add(b["psalm"]); s0 = b["start"] - 2.0
        chapters.append((max(0.0, b["start"] - 1.0), f"Psalm {b['psalm']}"))
        ass.append(f"Dialogue: 1,{ts_ass(s0)},{ts_ass(s0 + 10)},Lab,,0,0,0,,{{\\fad(1500,2000)}}PSALM")
        ass.append(f"Dialogue: 1,{ts_ass(s0)},{ts_ass(s0 + 10)},Num,,0,0,0,,{{\\fad(1500,2000)}}{b['psalm']}")
    if b["kind"] == "reprise":
        chapters.append((max(0.0, b["start"] - 1.0), "Psalm 4:8 and good night"))
        ass.append(f"Dialogue: 1,{ts_ass(b['start'] - 2)},{ts_ass(b['start'] + 8)},Lab,,0,0,0,,{{\\fad(1500,2000)}}PSALM")
        ass.append(f"Dialogue: 1,{ts_ass(b['start'] - 2)},{ts_ass(b['start'] + 8)},Num,,0,0,0,,{{\\fad(1500,2000)}}4:8")
(B / "subs.ass").write_text("\n".join(ass) + "\n")


def lines(txt):
    if len(txt) <= 42: return txt
    w = txt.split(); best = min(range(1, len(w)), key=lambda k: abs(len(" ".join(w[:k])) - len(" ".join(w[k:]))))
    return " ".join(w[:best]) + "\n" + " ".join(w[best:])


(PUB / f"sleep_{ep.name}.en.srt").write_text("".join(f"{k + 1}\n{ts_srt(s)} --> {ts_srt(e)}\n{lines(t.replace(chr(92) + "N", " "))}\n\n" for k, (s, e, t) in enumerate(ev)))
fmt = lambda t: f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{int(t % 60):02d}" if t >= 3600 else f"{int(t // 60)}:{int(t % 60):02d}"
(B / "chapters.json").write_text(json.dumps([{"t": round(t, 2), "stamp": fmt(t), "title": n} for t, n in chapters], indent=1))
print(len(ev), "captions; longest", max(len(t) for _, _, t in ev), "chars;", len(chapters), "chapters")
