#!/usr/bin/env python3
"""race009 (Old Testament prophets named most, Genesis to Revelation): a copy of episodes/race008/build_race.py on the
verse-level table data/bible/race_prophets_by_verse.csv (tools/race/count_prophets.py: one row per verse where a count
changes + every chapter end), so every value on screen is a real cumulative count at a real verse; value_snap on.
Faces from episodes/race009/portraits (4 new, $0.32), race005 and race001 (reused, $0); prophets with no portrait show the
code-drawn emblem ("man", or the "woman" cameo). The spotlight follows the narrated name (hero_follow_highlights), since
Moses leads from Exodus 2 to the end. OT/NT timeline strip. Short only.
Two kinds: "short" (TikTok master, Follow close, short.json) and "short_yt" (YouTube, Subscribe close, short_yt.json);
each reads build/<kind>_narration_timings.json and build/<kind>_words.json and writes build/<kind>_race.json.

race001 notes follow: turn the narration timings + word timings + the name counts into race-renderer configs.

Each beat in short.json / script.json may carry
  "sync":      [[word, target], ...]  the race position when that word is spoken. target = "GEN 3:20" (start of that
               verse), "end:GEN" (end of the book), "end" (Revelation 22 done) or "pass:A>B" (the moment A's count
               passes B's, found in the data);
  "highlight": [[word, entity], ...]  a gold frame on that entity's row from the word until the beat ends;
  "extend":    [word, entity]         the labelled 'Christ' extension starts at that word;
  "endcard":   true                   the end card starts with this beat.
usage: python3 episodes/race009/build_race.py short|short_yt
"""
import csv, json, pathlib, re, sys
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
EP = ROOT / "episodes/race009"; B = EP / "build"
sys.path.insert(0, str(ROOT / "tools/race"))
import count_names as C

ENT = json.loads((EP / "entities.json").read_text())


def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower().replace("’", "'"))


CSV = "data/bible/race_prophets_by_verse.csv"
META = ["step", "ref", "book_code", "book", "chapter", "verse", "testament", "book_index"]


def positions():
    rows = list(csv.DictReader(open(ROOT / CSV)))
    names = [k for k in rows[0].keys() if k not in META]
    M = np.array([[float(r[n]) for n in names] for r in rows])
    order = {f"{b} {c}:{v}": i for i, (b, c, v, _) in enumerate(C.load(str(ROOT / ".cache/eng-web/eng-web_vpl.txt")))}
    ordr = [-1] + [order[r["ref"]] for r in rows[1:]]
    last = {}
    for i, r in enumerate(rows):
        if i: last[r["book_code"]] = i
    return rows, names, M, order, ordr, last


ROWS, NAMES, M, ORDER, ORDR, LAST = positions()


def target_pos(tgt, after):
    """row position: row k = the counts just after verse ROWS[k]['ref']; 'GEN 3:20' = the state just before that verse"""
    if tgt == "end": return float(len(ROWS) - 1)
    if tgt.startswith("end:"): return float(LAST[tgt[4:]])
    if tgt.startswith("pass:"):
        a, b = tgt[5:].split(">"); ia, ib = NAMES.index(a), NAMES.index(b)
        d = M[:, ia] - M[:, ib]
        for i in range(max(1, int(np.floor(after))), len(ROWS)):
            if d[i] > 0 and d[i - 1] <= 0:
                return max(i - 0.25, after + 1e-3)   # the verse that puts A ahead lands as the word is spoken
        raise ValueError(f"{a} never passes {b} after {after}")
    o = ORDER[tgt]
    j = max(k for k in range(len(ROWS)) if ORDR[k] < o)
    return float(j)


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
    assert kind in ("short", "short_yt"), kind
    short = True; yt = kind == "short_yt"
    T = json.loads((B / f"{kind}_narration_timings.json").read_text())
    words = json.loads((B / f"{kind}_words.json").read_text())
    script = json.loads((EP / f"{kind}.json").read_text())
    words = respread(words, T)
    beats = {b["id"]: b for b in script["beats"]}
    # word highlight in captions: names we race + numbers
    keyn = {norm(e) for e in ENT["entities"]}
    for w in words: w["hl"] = norm(w["w"]) in keyn or bool(re.search(r"\d", w["w"]))
    kf, sfx, highlights, cards, ext, endc = [[0.0, round(target_pos(script.get("race_start", "GEN 1:1"), 0), 4)]], [], [], [], None, None
    for tb in T["beats"]:
        sb = beats[tb["id"]]; t0, t1 = tb["start"], tb["end"]
        for w, tgt in sb.get("sync", []):
            tw = word_time(words, w, t0, t1, kf[-1][0] + 0.05); p = target_pos(tgt, kf[-1][1])
            if tw < kf[-1][0] + 0.05 or p < kf[-1][1] - 1e-6: raise ValueError(f"non-monotonic sync at {tb['id']} {w} {tgt}: {tw:.2f},{p:.2f} after {kf[-1]}")
            kf.append([round(tw, 3), round(p, 4)])
            if tgt.startswith("pass:"): sfx.append({"t": round(tw - 0.05, 3), "kind": "pass"})
        for w, e in sb.get("highlight", []):
            highlights.append({"entity": e, "t0": round(word_time(words, w, t0, t1) - 0.05, 3), "t1": round(t1 + (0.2 if short else 0.0), 3)})
        if "extend" in sb:
            ext = {"entity": sb["extend"][1], "t0": round(word_time(words, sb["extend"][0], t0, t1), 3)}
            sfx.append({"t": ext["t0"], "kind": "pass"})
        if sb.get("endcard"): endc = t0 - 0.35
        for c in sb.get("cards", []):  # quote cards: hide the quoted words from the captions while the card is up
            q = [norm(x) for x in c["text"].split()]
            ws = [x for x in words if t0 - 0.05 <= x["s"] <= t1 + 0.05]
            for i in range(len(ws) - len(q) + 1):
                if [norm(x["w"]) for x in ws[i:i + len(q)]] == q:
                    for x in ws[i:i + len(q)]: x["hide"] = True
                    cards.append({"t0": round(ws[i]["s"] - 0.3, 3), "t1": round(ws[i + len(q) - 1]["e"] + 1.2, 3), "text": c["text"], "ref": C_pretty(c["ref"])})
                    break
            else: raise ValueError("card words not found " + c["ref"])
    # the race ends at the "end" anchor and holds; extension total from the data
    dur = T["duration"]
    # highlights end when the extension starts (the 'Christ' bar has its own label)
    for h in highlights:
        if ext and h["t0"] < ext["t0"] < h["t1"]: h["t1"] = ext["t0"] - 0.1
    cfg = {
        "csv": CSV, "meta_cols": META,
        "label_col": "book", "sublabel_col": "chapter", "group_col": "testament", "segment_col": "book_index",
        "fps": 30, "duration": round(dur, 3), "timeline": kf, "top_n": 12,
        "pos_smooth": 0.22 if short else 0.45, "swap_time": 0.42 if short else 0.7, "scale_tau": 0.3 if short else 0.45,
        "entities": ENT["entities"], "tie_order": ENT["tie_order"],
        "highlights": highlights, "cards": cards,
        "extend": None,
    }
    cfg.update({"portraits_dir": ["episodes/race009/portraits", "episodes/race005/portraits", "episodes/race001/portraits"], "placeholder": "cameo", "leader_hold": 0.5, "value_snap": True,
                "swap_style": {"up_vy": 0.25, "down_vy": [0.2, 0.8], "down_fade": 1.0}, "particles": 70, "grain": True,
                "sections": SECTIONS, "backdrops": BACKDROPS})
    if short:
        cfg.update({"w": 1080, "h": 1920, "top_n": 12, "min_scale": 5, "leader_hold": 0.3, "hero_follow_highlights": True,
            "layout": {"top": 1004, "pitch": 46, "bar_h": 35, "bar_x": 96, "bar_max": 630, "rank_x": 50, "avatar_scale": 1.36,
                       "name_size": 28, "value_size": 28, "tick_size": 18, "rank_size": 27, "tick_labels_dominant": True},
            "header": {"kicker": "THE BIBLE, LIVED", "kicker_xy": [540, 288], "kicker_size": 24, "lines": ["Which Prophet Is Named Most?"],
                       "title_xy": [540, 348], "size": 50},
            "hero": {"x": 292, "y": 590, "size": 320, "ribbon_xy": [292, 762], "ribbon_size": 22,
                     "name_xy": [500, 560], "name_size": 82, "name_maxw": 540, "sub_xy": [504, 606], "sub_size": 21,
                     "num_xy": [500, 718], "num_size": 108, "unit_xy": [506, 760], "unit": "TIMES NAMED IN THE BIBLE", "unit_size": 19},
            "panel": {"section_xy": [540, 836], "section_size": 22, "label_xy": [540, 908], "label_size": 64, "label_maxw": 860, "label_anim": 0.22,
                      "show_sublabel": False, "strip": [96, 930, 888, 12], "strip_split": 39, "strip_label_size": 15,
                      "footnote": {"xy": [540, 388], "size": 18, "lines": FOOT}},
            "captions": {"words": None, "x": 540, "y": 1600, "size": 52, "max_chars": 20, "stroke": 7, "start": 0},
            "hook": {"t1": 2.9, "card": False, "y": 960, "size": 104, "lines": [""], "scrim": 420},
            "endcard": {"t0": round(endc, 3), "dur": round(dur - endc, 3), "kicker": "THE BIBLE, LIVED", "kicker_y": 640, "y": 820, "size": 92,
                        "lines": ["A new Bible race", "every Sunday", "& Wednesday"], "follow": "Subscribe to see the next race" if yt else "Follow so you don’t miss the next one", "follow_size": 46, "follow_gap": 50, "zoom": 0.14,
                        "brand": "Old Testament prophets · Genesis to Revelation", "brand_size": 34, "brand_gap": 170}})
        for c in cfg["cards"]: c.update(xy=[540, 640], w=920)
    else:
        raise SystemExit("race009 is a Short only")
    # camera push from the end of the race to the end card (linear, so it never pauses)
    tend = kf[-1][0]
    cfg["hold_zoom"] = {"t0": tend, "t1": endc + 0.5, "amount": 0.025 if short else 0.03, "ease": False,
                        "center": [540, 900] if short else [400, 560]}
    cfg["breathe"] = {"px": 0.1, "amount": 0.014, "sigma": 1.0, "center": cfg["hold_zoom"]["center"]}
    # the 'Christ' note sits beside the value; keep captions below everything
    wpath = B / f"{kind}_caption_words.json"; wpath.write_text(json.dumps(words, ensure_ascii=False))
    cfg["captions"]["words"] = str(wpath)
    if short: cfg["captions"]["end"] = endc + 0.2
    else: cfg["captions"]["end"] = endc + 0.2
    (B / f"{kind}_race.json").write_text(json.dumps(cfg, indent=1, ensure_ascii=False))
    # timings copy with race sound cues for tools/sfx_mix.py --events race
    import race as RR   # the renderer's own debounced leader, so the sound lands on the spotlight change
    RC = RR.Race(cfg, sprites=False); t_hook = cfg["hook"]["t1"] + 0.4 if cfg["hook"].get("card", True) else 0.0
    lcs = [{"t": round(max(f / RC.fps, t_hook), 3), "who": RC.ents[RC.leader[f]]} for f in RC.lead_changes]
    # (from race008) a narrated overtake whose spotlight change lands a little earlier (position smoothing reaches ahead of a
    # tie, e.g. Zion 17-17 Sinai before Joel 2:32) gets its chime on the spotlight change, so sound and picture agree
    for s_ in sfx:
        near = [x["t"] for x in lcs if -1.8 <= x["t"] - s_["t"] <= 0.3]
        if near: s_["t"] = round(near[-1], 3)
    T2 = dict(T, race_sfx=sfx, race_lead_changes=lcs)
    (B / f"{kind}_timings_sfx.json").write_text(json.dumps(T2, indent=1, ensure_ascii=False))
    print(kind, "keyframes", len(kf), "highlights", len(highlights), "cards", len(cards), "sfx", len(sfx), "endcard", endc, "dur", dur)


def _unused_lead_change_times(cfg):
    kf = np.array(cfg["timeline"]); t = np.arange(0, cfg["duration"], 1 / 30); pos = np.interp(t, kf[:, 0], kf[:, 1])
    i0 = np.clip(np.floor(pos).astype(int), 0, len(M) - 2); fr = (pos - i0)[:, None]; V = M[i0] * (1 - fr) + M[i0 + 1] * fr
    lead = V.argmax(1); out = []
    for k in range(1, len(t)):
        if lead[k] != lead[k - 1] and V[k].max() > 3: out.append(round(float(t[k]), 3))
    return out


def C_pretty(ref):
    b, cv = ref.split(" "); return f"{dict(C.BOOKS)[b]} {cv}"


FOOT = ["Old Testament prophets: everyone the Bible calls a prophet(ess), + the 16 with books · World English Bible · 66 books",
        "Each name counted only where it means that prophet · Abraham, Aaron, David left out (called a prophet once)"]
IMG = "episodes/verse/ai/img/"
# segment = book number (Genesis 1 ... Revelation 66)
SECTIONS = [[1, "The Law"], [6, "History"], [18, "Poetry & Wisdom"], [23, "The Prophets"], [40, "The Gospels"], [44, "Acts & the Letters"], [66, "The Revelation"]]
BACKDROPS = [[1, IMG + "j4.png"], [6, IMG + "g1.png"], [18, IMG + "f4.png"], [23, IMG + "r8.png"], [40, IMG + "m1.png"], [44, IMG + "w2.png"], [66, IMG + "n7.png"]]

if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "short")
