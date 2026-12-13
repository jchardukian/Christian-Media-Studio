#!/usr/bin/env python3
"""Dim sleep captions (ASS, burned in) + full .srt + chapter list for a Psalms-for-sleep video.

Captions keep the channel's caption look (Nunito Black capitals, navy outline, no box, lower third) but are made for
sleep: soft off-white at ~55% opacity, a thin translucent outline, one phrase at a time with slow fades, no word-by-word
highlight, no gold key words, no pop-in scale. Phrases never cross a verse and break at punctuation (one line, at most
~40 characters, two lines only for a long unbroken run).
Psalm titles: a small quiet label at each psalm start (top left; "PSALM" in Nunito Black, spaced, dim gold; the number in
Fraunces, dim cream), and an opening title card. Words come from tools/align_words.py (script spelling, Whisper timing).
usage: captions.py EPDIR   -> build/subs.ass, publish/sleep_s001.en.srt, build/chapters.json"""
import json, pathlib, re, sys
ep = pathlib.Path(sys.argv[1]); B = ep / "build"; PUB = ep / "publish"; PUB.mkdir(exist_ok=True)
T = json.loads((B / "narration_timings.json").read_text()); W = json.loads((B / "words.json").read_text())
END = T["duration"]; MAXC = 40

# word index -> beat (verse) id, so phrases never run across a verse
bounds = []; i = 0
for b in T["beats"]:
    n = sum(len(s["text"].split()) for s in b["sentences"]); bounds.append((i, i + n, b)); i += n
assert i == len(W), (i, len(W))


def phrases(ws):
    out, cur = [], []
    for k, w in enumerate(ws):
        if cur:
            txt = " ".join(x["w"] for x in cur)
            ln = len(txt) + 1 + len(w["w"])
            hard = re.search(r'[.!?]["”’]?$', cur[-1]["w"])
            soft = re.search(r'[,;:—]["”’]?$', cur[-1]["w"]) and len(txt) >= 14
            if hard or soft or ln > MAXC or w["s"] - cur[-1]["e"] > 0.5:
                out.append(cur); cur = []
        cur.append(w)
    if cur: out.append(cur)
    # merge a dangling 1-2 word phrase into its neighbour when it fits
    m = []
    for p in out:
        if m and len(" ".join(x["w"] for x in m[-1] + p)) <= MAXC + (8 if len(p) == 1 else 0) and (len(p) <= 2 or len(m[-1]) <= 2) and not re.search(r'[.!?]["”’]?$', m[-1][-1]["w"]):
            m[-1] = m[-1] + p
        else:
            m.append(p)
    return m


ev = []
for a, b_, beat in bounds:
    for p in phrases(W[a:b_]):
        ev.append([p[0]["s"] - 0.12, p[-1]["e"] + 0.45, " ".join(x["w"] for x in p)])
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
       "Style: Cap,Nunito Black,50,&H73D5E5EC,&H73D5E5EC,&H9A331A14,&HFF000000,0,0,0,0,100,100,1.5,0,1,3.2,0,2,220,220,86,1",
       "Style: Lab,Nunito Black,24,&H904EC1F2,&H904EC1F2,&HB0331A14,&HFF000000,0,0,0,0,100,100,9,0,1,1.5,0,7,130,130,100,1",
       "Style: Num,Fraunces,64,&H70E4F3FB,&H70E4F3FB,&HA0331A14,&HFF000000,0,0,0,0,100,100,1,0,1,2,0,7,130,130,128,1",
       "Style: Title,Fraunces,92,&H50E4F3FB,&H50E4F3FB,&H90331A14,&HFF000000,0,0,0,0,100,100,1,0,1,2.5,0,8,100,100,300,1",
       "Style: Sub,Nunito Black,26,&H704EC1F2,&H704EC1F2,&HB0331A14,&HFF000000,0,0,0,0,100,100,9,0,1,1.5,0,8,100,100,420,1", "",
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


(PUB / f"sleep_{ep.name}.en.srt").write_text("".join(f"{k + 1}\n{ts_srt(s)} --> {ts_srt(e)}\n{lines(t)}\n\n" for k, (s, e, t) in enumerate(ev)))
fmt = lambda t: f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{int(t % 60):02d}" if t >= 3600 else f"{int(t // 60)}:{int(t % 60):02d}"
(B / "chapters.json").write_text(json.dumps([{"t": round(t, 2), "stamp": fmt(t), "title": n} for t, n in chapters], indent=1))
print(len(ev), "captions; longest", max(len(t) for _, _, t in ev), "chars;", len(chapters), "chapters")
