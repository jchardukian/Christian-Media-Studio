#!/usr/bin/env python3
"""race006 (the two censuses, Numbers 1 and 26): adapted from episodes/race003/build_race.py. The data table is
data/bible/race_census.csv (tools/race/census.py): row 0 = after Num 1:21 (Reuben counted), then one row per tribe verse,
Numbers 1 then Numbers 26. Every value on screen is the number a verse states; between rows the bars animate.

short.json beats may carry
  "sync":      [[word, row], ...]   the chart reaches data row <row> (an index into race_census.csv) when the word is spoken;
  "highlight": [[word, tribe], ...] a gold frame on that tribe's row (and the spotlight follows it) until the beat ends;
  "cards":     scripture cards (the quoted words are hidden from the captions while the card is up);
  "endcard":   true                 the end card starts with this beat.
usage: python3 episodes/race006/build_race.py short
"""
import csv, json, pathlib, re, sys
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
EP = ROOT / "episodes/race006"; B = EP / "build"
sys.path.insert(0, str(ROOT / "tools/race"))
ENT = json.loads((EP / "entities.json").read_text())
CSV = "data/bible/race_census.csv"
META = ["step", "ref", "label", "sub", "seg"]
ROWS = list(csv.DictReader(open(ROOT / CSV)))
BOOK = {"NUM": "Numbers"}


def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower().replace("’", "'"))


def word_time(words, w, t0, t1, after=-1.0):
    k = norm(w)
    for x in words:
        if x["s"] > after and t0 - 0.8 <= x["s"] <= t1 + 0.1 and norm(x["w"]) == k: return x["s"]
    raise ValueError(f"word {w!r} not found in {t0:.2f}-{t1:.2f}")


def respread(words, T):
    """any sentence with a word outside its own TTS span gets its words spread over that span by length (race002 fix)"""
    i = 0; fixed = []
    for b in T["beats"]:
        for snt in b["sentences"]:
            n = len(snt["text"].split()); ws = words[i:i + n]; i += n
            if any(not (snt["start"] - 0.3 <= x["s"] <= snt["end"] + 0.05) for x in ws):
                L = [len(x["w"]) + 2 for x in ws]; tot = sum(L); t = snt["start"]; span = snt["end"] - snt["start"]
                for x, l in zip(ws, L):
                    x["s"] = round(t, 3); t += span * l / tot; x["e"] = round(t, 3)
                fixed.append(snt["text"])
    assert i == len(words), (i, len(words))
    if fixed: print("re-spread caption words in:", fixed)
    return words


def pretty(ref):
    b, cv = ref.split(" "); return f"{BOOK[b]} {cv}"


def build(kind):
    assert kind == "short", "race006 is a Short only"
    T = json.loads((B / "short_narration_timings.json").read_text())
    words = respread(json.loads((B / "short_words.json").read_text()), T)
    script = json.loads((EP / "short.json").read_text())
    beats = {b["id"]: b for b in script["beats"]}
    keyn = {norm(t) for t in ENT["entities"]} | {"census", "count", "plague", "caleb", "joshua"}
    for w in words: w["hl"] = norm(w["w"]) in keyn or bool(re.search(r"\d", w["w"]))
    kf, highlights, cards, endc = [[0.0, float(script.get("race_start", 0))]], [], [], None
    for tb in T["beats"]:
        sb = beats[tb["id"]]; t0, t1 = tb["start"], tb["end"]
        for w, row in sb.get("sync", []):
            tw = word_time(words, w, t0, t1, kf[-1][0] + 0.05); p = float(row)
            if tw < kf[-1][0] + 0.05 or p < kf[-1][1] - 1e-6: raise ValueError(f"non-monotonic sync at {tb['id']} {w}: {tw:.2f},{p} after {kf[-1]}")
            kf.append([round(tw, 3), p])
        for w, e in sb.get("highlight", []):
            highlights.append({"entity": e, "t0": round(word_time(words, w, t0, t1) - 0.05, 3), "t1": round(t1 + 0.2, 3)})
        if sb.get("endcard"): endc = t0 - 0.35
        for c in sb.get("cards", []):
            q = [norm(x) for x in c["text"].split()]
            ws = [x for x in words if t0 - 0.05 <= x["s"] <= t1 + 0.05]
            for i in range(len(ws) - len(q) + 1):
                if [norm(x["w"]) for x in ws[i:i + len(q)]] == q:
                    for x in ws[i:i + len(q)]: x["hide"] = True
                    cards.append({"t0": round(ws[i]["s"] - 0.3, 3), "t1": round(ws[i + len(q) - 1]["e"] + 1.0, 3), "text": c["text"], "ref": pretty(c["ref"])})
                    break
            else: raise ValueError("card words not found " + c["ref"])
    dur = T["duration"]
    # a highlight ends where the next one begins (the spotlight follows the newest)
    highlights.sort(key=lambda h: h["t0"])
    for a, b in zip(highlights, highlights[1:]): a["t1"] = min(a["t1"], b["t0"] - 0.05)
    cfg = {
        "csv": CSV, "meta_cols": META, "label_col": "label", "sublabel_col": "sub", "group_col": "sub", "segment_col": "seg",
        "fps": 30, "duration": round(dur, 3), "timeline": kf, "top_n": 12,
        "pos_smooth": 0.18, "swap_time": 0.42, "scale_tau": 0.3, "min_scale": 20000,
        "entities": ENT["entities"], "tie_order": ENT["tie_order"], "highlights": highlights, "cards": cards, "extend": None,
        "portraits_dir": "episodes/race006/portraits", "leader_hold": 0.4, "hero_follow_highlights": True,
        "swap_style": {"up_vy": 0.25, "down_vy": [0.2, 0.8], "down_fade": 1.0}, "particles": 70, "grain": True,
        "sections": [[1, "The First Count · Sinai"], [2, "The Second Count · Moab"]],
        "backdrops": [[1, "episodes/verse/ai/img/j4.png"], [2, "episodes/verse/ai/img/j1.png"]],
        "w": 1080, "h": 1920,
        "layout": {"top": 1004, "pitch": 46, "bar_h": 35, "bar_x": 96, "bar_max": 610, "rank_x": 50, "avatar_scale": 1.36,
                   "name_size": 28, "value_size": 28, "tick_size": 18, "rank_size": 27, "tick_labels_dominant": True},
        "value_snap": True,   # QC 2026-12-13: labels show the verse's number, never an interpolated count
        "header": {"kicker": "THE BIBLE, LIVED", "kicker_xy": [540, 288], "kicker_size": 24, "lines": ["Which Tribe Lost 37,100 Men?"],
                   "title_xy": [540, 348], "size": 52},
        "hero": {"x": 292, "y": 590, "size": 320, "ribbon_xy": [292, 762], "ribbon_size": 22,
                 "name_xy": [500, 560], "name_size": 82, "name_maxw": 540, "sub_xy": [504, 606], "sub_size": 20,
                 "num_xy": [500, 718], "num_size": 104, "unit_xy": [506, 760], "unit": "FIGHTING MEN, 20 AND OLDER", "unit_size": 19},
        "panel": {"section_xy": [540, 836], "section_size": 22, "label_xy": [540, 908], "label_size": 64, "label_maxw": 860, "label_anim": 0.22,
                  "show_sublabel": False, "strip": [96, 930, 888, 12], "strip_split": 1, "strip_label_size": 15,
                  "strip_labels": ["NUMBERS 1", "NUMBERS 26"],
                  "footnote": {"xy": [540, 388], "size": 18, "lines": ["Each number as its verse states it · World English Bible",
                                                                       "Levi not counted (Numbers 1:47) · Joseph’s tribe = Ephraim + Manasseh"]}},
        "captions": {"words": None, "x": 540, "y": 1600, "size": 52, "max_chars": 20, "stroke": 7, "start": 0},
        "hook": {"t1": 2.9, "card": False, "y": 960, "size": 104, "lines": [""], "scrim": 420},
        "endcard": {"t0": round(endc, 3), "dur": round(dur - endc, 3), "kicker": "THE BIBLE, LIVED", "kicker_y": 640, "y": 820, "size": 92,
                    "lines": ["A new Bible race", "every Sunday", "& Wednesday"], "follow": "Follow so you don’t miss the next one", "follow_size": 46, "follow_gap": 50, "zoom": 0.14,
                    "brand": "Israel’s two censuses · Numbers 1 & 26", "brand_size": 34, "brand_gap": 170}}
    for c in cfg["cards"]: c.update(xy=[540, 640], w=920)
    tend = kf[-1][0]
    cfg["hold_zoom"] = {"t0": tend, "t1": endc + 0.5, "amount": 0.025, "ease": False, "center": [540, 900]}
    cfg["breathe"] = {"px": 0.1, "amount": 0.014, "sigma": 1.0, "center": [540, 900]}
    wpath = B / "short_caption_words.json"; wpath.write_text(json.dumps(words, ensure_ascii=False))
    cfg["captions"]["words"] = str(wpath); cfg["captions"]["end"] = endc + 0.2
    (B / "short_race.json").write_text(json.dumps(cfg, indent=1, ensure_ascii=False))
    import race as RR   # the renderer's own debounced leader, so the sound lands on the spotlight change
    RC = RR.Race(cfg, sprites=False)
    lcs = [{"t": round(f / RC.fps, 3), "who": RC.ents[RC.leader[f]]} for f in RC.lead_changes]
    sfx = [{"t": round(h["t0"], 3), "kind": "pass"} for h in highlights if h["entity"] in ("Simeon",) and h["t0"] > 18]
    (B / "short_timings_sfx.json").write_text(json.dumps(dict(T, race_sfx=sfx[:1], race_lead_changes=lcs), indent=1, ensure_ascii=False))
    print("keyframes", kf, "\nhighlights", [(h["entity"], h["t0"], h["t1"]) for h in highlights], "\ncards", len(cards), "endcard", endc, "dur", dur,
          "\nlead changes", [(x["t"], x["who"]) for x in lcs])


if __name__ == "__main__":
    build(sys.argv[1])
