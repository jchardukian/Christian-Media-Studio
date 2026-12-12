#!/usr/bin/env python3
"""race004 (which continent has the most Christians? 1900 -> 2050): builds the renderer config from the narration timings
and data/world/race_continents.csv (tools/race/build_continents.py; source: CSGC "Status of Global Christianity, 2025",
World Christian Database). Rows are only the source's years; the bars move between them (animation). Globe emblems in
portraits/ (tools/race/continent_emblems.py). Short only.

Each beat in short.json may carry
  "sync":      [[word, year], ...]  the chart reaches that source year's row when the word is spoken ("1900" ... "2050")
  "highlight": [[word, entity], ...]  a gold frame on that entity's row from the word until the beat ends
  "endcard":   true                   the end card starts with this beat
usage: python3 episodes/race004/build_race.py short
"""
import csv, json, pathlib, re, sys
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
EP = ROOT / "episodes/race004"; B = EP / "build"
sys.path.insert(0, str(ROOT / "tools/race"))
ENT = json.loads((EP / "entities.json").read_text())
CSV = "data/world/race_continents.csv"
META = ["step", "label", "year", "kind", "seg"]
ROWS = list(csv.DictReader(open(ROOT / CSV)))
YEAR_ROW = {r["year"]: i for i, r in enumerate(ROWS) if i}


def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower().replace("’", "'"))

def word_time(words, w, t0, t1, after=-1.0):
    k = norm(w)
    for x in words:
        if x["s"] > after and t0 - 0.8 <= x["s"] <= t1 + 0.1 and norm(x["w"]) == k: return x["s"]
    raise ValueError(f"word {w!r} not found in {t0:.2f}-{t1:.2f}")


def respread(words, T):
    """Whisper sometimes misplaces a few words (race002: 'Can she catch Esther?' was squeezed into 0.3 s before the
    sentence started). Any sentence with a word outside its own TTS span gets its words spread over that span by length."""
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


def build(kind):
    T = json.loads((B / "short_narration_timings.json").read_text())
    words = respread(json.loads((B / "short_words.json").read_text()), T)
    script = json.loads((EP / "short.json").read_text())
    beats = {b["id"]: b for b in script["beats"]}
    keyn = {"africa", "europe", "asia", "latin", "america", "oceania"}
    for w in words: w["hl"] = norm(w["w"]) in keyn or bool(re.search(r"\d", w["w"]))
    kf, highlights, cards, endc = [[0.0, float(YEAR_ROW[script["race_start"]])]], [], [], None
    for tb in T["beats"]:
        sb = beats[tb["id"]]; t0, t1 = tb["start"], tb["end"]
        for w, y in sb.get("sync", []):
            tw = word_time(words, w, t0, t1, kf[-1][0] + 0.05); p = float(YEAR_ROW[y])
            if tw < kf[-1][0] + 0.05 or p < kf[-1][1] - 1e-6: raise ValueError(f"non-monotonic sync {tb['id']} {w} {y}")
            kf.append([round(tw, 3), p])
        for w, e in sb.get("highlight", []):
            highlights.append({"entity": e, "t0": round(word_time(words, w, t0, t1) - 0.05, 3), "t1": round(t1 + 0.2, 3)})
        if sb.get("endcard"): endc = t0 - 0.35
        for c in sb.get("cards", []):   # fact cards (not quotes): shown from the word to the end of the beat
            cards.append({"t0": round(word_time(words, c["word"], t0, t1) - 0.2, 3), "t1": round(t1 - 0.1, 3), "text": c["text"], "ref": c["ref"],
                          "quote": False, "xy": [540, 600], "w": 900, "size": 44})
    # 2000 -> 2020: no data between them, and a blend would show Africa passing Europe before Latin America does (the source
    # dates Latin America passing Europe to 2014 and Africa passing Latin America to 2018). So the chart snaps: it dims on the
    # 2000 figures, swaps to the 2020 figures while dim (no in-between values or ranks are ever drawn), and comes back, while
    # an event card gives the source's dates.
    s4 = next(b for b in T["beats"] if b["id"] == "s4")
    t_from = word_time(words, "just", s4["start"], s4["end"]); t_to = word_time(words, "changes.", s4["start"], s4["end"])
    snap = {"row_from": float(YEAR_ROW["2000"]), "row_to": float(YEAR_ROW["2020"]), "t_swap": round(t_to, 3),
            "fade": [round(t_from - 0.35, 3), round(t_from + 0.05, 3), round(t_to + 1.95, 3), round(t_to + 2.45, 3)], "dim": 0.12}
    cards.append({"t0": round(t_from - 0.05, 3), "t1": round(t_to + 1.6, 3), "quote": False, "keep_hero": True, "xy": [540, 1262], "w": 920, "size": 40,
                  "text": "2014: Latin America passes Europe. 2018: Africa passes Latin America.",
                  "ref": "DATES FROM THE SOURCE · CSGC / IBMR 2025"})
    dur = T["duration"]
    cfg = {
        "csv": CSV, "meta_cols": META, "label_col": "label", "group_col": "kind", "segment_col": "seg",
        "fps": 30, "duration": round(dur, 3), "timeline": kf, "top_n": 6, "min_scale": 20,
        "pos_smooth": 0.15, "row_label": "nearest", "swap_time": 0.5, "scale_tau": 0.35, "value_decimals_below": 100,
        "entities": ENT["entities"], "tie_order": ENT["tie_order"], "highlights": highlights, "cards": cards, "snaps": [snap], "projection_row": YEAR_ROW["2050"], "extend": None,
        "portraits_dir": "episodes/race004/portraits", "leader_hold": 0.5, "hero_follow_highlights": True,
        "swap_style": {"up_vy": 0.25, "down_vy": [0.2, 0.8], "down_fade": 1.0}, "particles": 70, "grain": True,
        "sections": SECTIONS, "backdrops": BACKDROPS,
        "w": 1080, "h": 1920,
        "layout": {"top": 1036, "pitch": 76, "bar_h": 54, "bar_x": 100, "bar_max": 610, "rank_x": 54, "avatar_scale": 1.36,
                   "name_size": 28, "value_size": 31, "tick_size": 17, "tick_labels_dominant": True, "rank_size": 32},
        "header": {"kicker": "THE BIBLE, LIVED", "kicker_xy": [540, 288], "kicker_size": 24, "lines": ["Which Continent Has the Most Christians?"],
                   "title_xy": [540, 346], "size": 42},
        "hero": {"x": 292, "y": 590, "size": 320, "ribbon_xy": [292, 762], "ribbon_size": 22,
                 "name_xy": [500, 560], "name_size": 76, "name_maxw": 540, "sub_xy": [504, 606], "sub_size": 21,
                 "num_xy": [500, 718], "num_size": 108, "unit_xy": [506, 760], "unit": "MILLION CHRISTIANS", "unit_projection": "MILLION · PROJECTED", "unit_size": 20},
        "panel": {"section_xy": [540, 836], "section_size": 22, "label_xy": [540, 908], "label_size": 64, "label_maxw": 860, "label_anim": 0.22,
                  "show_sublabel": False, "strip": [96, 930, 888, 12], "strip_split": 0, "strip_label_size": 15, "strip_labels": ["1900", "2050"],
                  "footnote": {"xy": [540, 384], "size": 18, "lines": ["Estimates in millions · World Christian Database (CSGC, 2025)",
                                                                               "Regions as the source defines them · only its years are data"]}},
        "captions": {"words": None, "x": 540, "y": 1600, "size": 52, "max_chars": 20, "stroke": 7, "start": 0},
        "hook": {"t1": 2.9, "card": False, "y": 960, "size": 104, "lines": [""], "gold_lines": [], "scrim": 420},
        "endcard": {"t0": round(endc, 3), "dur": round(dur - endc, 3), "kicker": "THE BIBLE, LIVED", "kicker_y": 640, "y": 820, "size": 92,
                    # follow CTA (owner approval 2026-12-12): the card matches the spoken close; the longer card (~7 s) pushes in
                    # 14% (about the old 6%-in-2.7 s pace), so it never reads as a still
                    "lines": ["A new race", "every Sunday", "& Wednesday"], "follow": "Follow so you don’t miss the next one", "follow_size": 46, "follow_gap": 50, "zoom": 0.14,
                    "brand": "Christians by continent · 1900 to 2050", "brand_size": 34, "brand_gap": 170},
    }
    tend = kf[-1][0]
    cfg["hold_zoom"] = {"t0": tend, "t1": endc + 0.5, "amount": 0.025, "ease": False, "center": [540, 900]}
    cfg["breathe"] = {"px": 0.1, "amount": 0.014, "sigma": 1.0, "center": [540, 900]}
    wpath = B / "short_caption_words.json"; wpath.write_text(json.dumps(words, ensure_ascii=False))
    cfg["captions"]["words"] = str(wpath); cfg["captions"]["end"] = endc + 0.2
    (B / "short_race.json").write_text(json.dumps(cfg, indent=1, ensure_ascii=False))
    import race as RR
    RC = RR.Race(cfg, sprites=False)
    lcs = [{"t": round(f / RC.fps, 3), "who": RC.ents[RC.leader[f]]} for f in RC.lead_changes]
    (B / "short_timings_sfx.json").write_text(json.dumps(dict(T, race_sfx=[], race_lead_changes=lcs), indent=1, ensure_ascii=False))
    print("keyframes", kf, "lead changes", lcs, "endcard", endc, "dur", dur)


IMG = "episodes/verse/ai/img/"
SECTIONS = [[1, "The 20th century"], [3, "A new millennium"], [5, "Today"], [6, "Projection, not data"]]
BACKDROPS = [[1, IMG + "w6.png"], [3, IMG + "w1.png"], [5, IMG + "m1.png"], [6, IMG + "w7.png"]]

if __name__ == "__main__":
    build(sys.argv[1])
