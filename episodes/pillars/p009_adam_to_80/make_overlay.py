#!/usr/bin/env python3
"""Writes overlay.json (all 2D text for tools/pillars/noahyear_finish.py) and build/short_timings_sfx.json (sound cues for
tools/sfx_mix.py --events ark) for p009 / verse v026. Times come from build/short_words.json and data.json "cuts"
(the free short cut drops cut1..cut2, so nothing on screen may straddle those two times)."""
import json, pathlib
EP = pathlib.Path(__file__).resolve().parent
D = json.load(open(EP / "data.json")); C = D["cuts"]
words = json.load(open(EP / "build/short_words.json"))
T = json.load(open(EP / "build/short_narration_timings.json")); B = {b["id"]: (b["start"], b["end"]) for b in T["beats"]}
def wt(w, after=0.0): return next(x["s"] for x in words if x["w"].lower().strip(".,?!") == w and x["s"] >= after)
CUT1, CUT2, END_T, NARR_END = C["cut1"], C["cut2"], C["end_t"], C["narration_end"]
r = lambda x: round(x, 2)
O = {
 "hook_lines": [["ADAM LIVED", 104, "cream", 290], ["930 YEARS.", 168, "gold", 462], ["WHY DO WE ONLY", 96, "cream", 610],
                ["LIVE TO 80?", 150, "gold", 770]],
 "hook_y": 300, "hook_veil": 960, "header_out": r(B["a1"][1] + 0.05),
 "tag": "BIBLE LIFESPANS · TO SCALE", "kicker": "", "gamma": 1.0,
 "cards": [
  {"ref": "GENESIS 6:3 (WEB)", "text": "so his days will be one hundred twenty years.", "t0": r(B["a4"][0] + 0.05), "t1": r(CUT2 - 0.3), "y": 280, "size": 56},
  {"ref": "PSALM 90:10 (WEB)", "text": "\u201cThe days of our years are seventy, or even by reason of strength eighty years\u2026\u201d",
   "t0": r(B["a6"][0] + 0.05), "t1": r(B["a6"][1] + 0.15), "y": 280, "size": 54, "main": True},
 ],
 "chips": [
  {"text": "A LIFESPAN LIMIT?", "t0": r(B["a5"][0] - 0.1), "t1": r(CUT2 - 0.3), "y": 1300, "size": 50},
  {"text": "OR 120 YEARS UNTIL THE FLOOD?", "t0": r(B["a5"][0] + 0.5), "t1": r(CUT2 - 0.3), "y": 1400, "size": 46},
  {"text": "PSALM 90:10 · 70–80 YEARS", "t0": r(wt("seventy", 24) - 0.1), "t1": r(B["a6"][1] + 0.15), "y": 712, "size": 50},   # between the card and the plaque
 ],
 "labels": [
  {"anchor": "ps80", "t0": -0.3, "t1": 2.2, "small": "US?", "big": "80", "dx": -130, "ymin": 820, "scale": 1.25},
  {"anchor": "flood", "t0": r(wt("then") - 0.1), "t1": r(wt("shem") - 0.1), "small": "", "big": "THE FLOOD", "ymin": 700, "dot": False, "scale": 1.15},
  {"anchor": "line_r", "t0": r(wt("years", 17) - 0.2), "t1": r(B["a5"][0] - 0.15), "small": "GENESIS 6:3", "big": "120 YEARS", "dy": -520, "ymin": 720, "dot": False, "scale": 1.15},   # floats above Abraham's 175, not on it
  {"anchor": "moses", "t0": r(wt("moses", 30) - 0.5), "t1": r(wt("twenty", 33) + 0.1), "small": "PSALM 90'S HEADING", "big": "BY MOSES",
   "switch": [[r(wt("lived", 32) - 0.15), "120 YEARS", "MOSES"]], "ymin": 410, "scale": 1.2},
  {"anchor": "adam", "t0": r(wt("twenty", 33) - 0.1), "t1": r(END_T + 0.3), "small": "ADAM", "big": "930", "ymin": 560, "scale": 1.1},
  {"anchor": "ps80", "t0": r(wt("twenty", 33) - 0.1), "t1": r(END_T + 0.3), "small": "US?", "big": "80", "dx": -60, "dy": -260, "ymin": 820, "dot": False, "scale": 1.1},
 ],
 "captions_hide": [[r(B["a6"][0] + 0.05), r(B["a6"][1] + 0.15)], [r(CUT2 - 0.12), r(CUT2 + 0.2)], [r(CUT1 - 0.05), r(CUT1 + 0.12)]],
 "highlight": "^(adam|noah|shem|abraham|moses|flood|psalm|eighty|seventy|hundred|thirty|fifty|six|seventy-five|twenty|nine|ninety|why|debate|lifespan|heading)$",
 "end_t": END_T, "narration_end": NARR_END,
 "endcard": {"kicker": "BIBLE LIFESPANS TO SCALE", "ref": "Genesis 5:5 \u00b7 Psalm 90:10",
             "lines_yt": ["Subscribe for more", "Bible numbers"], "lines_tt": ["Follow for more", "Bible numbers"]},
}
json.dump(O, open(EP / "overlay.json", "w"), indent=1, ensure_ascii=False)

# sound cues (ark events: whoosh / thud / chime). Two chimes only: the open and "eighty" on THE VERSE.
cues = [("whoosh", 0.0, 0.32, 0.9), ("chime", 0.25, 0.4, 880), ("whoosh", 0.4, 0.12, 2.6),
        ("whoosh", B["a1"][1] + 0.1, 0.24, 0.7), ("whoosh", wt("then") - 0.3, 0.3, 1.8), ("thud", wt("flood", 6) + 0.25, 0.35, 0),
        ("whoosh", wt("shem") - 0.35, 0.22, 0.7), ("whoosh", wt("abraham") - 0.5, 0.28, 0.9), ("whoosh", wt("moses", 12) - 0.35, 0.22, 0.7),
        ("whoosh", B["a4"][0] + 0.05, 0.22, 1.0), ("whoosh", wt("one", 16) - 0.1, 0.14, 1.6), ("thud", wt("years", 17) + 0.5, 0.3, 0),
        ("whoosh", CUT2 - 0.6, 0.2, 0.8), ("whoosh", B["a6"][0] + 0.1, 0.22, 0.8), ("chime", wt("eighty", 27) + 0.05, 0.4, 988),
        ("whoosh", B["a6"][1] + 0.1, 0.22, 0.9), ("whoosh", wt("lived", 32) - 0.4, 0.26, 2.2), ("whoosh", END_T - 0.1, 0.14, 1.2)]
S = dict(T); S["duration"] = D["duration"]
S["ark_sfx"] = [{"kind": k, "t": r(t), "g": g, **({"d": x} if k == "whoosh" else {"f": x} if k == "chime" else {})} for k, t, g, x in cues]
json.dump(S, open(EP / "build/short_timings_sfx.json", "w"), indent=1, ensure_ascii=False)
print("overlay + sfx cues written;", sum(c[0] == "chime" for c in cues), "chimes")
