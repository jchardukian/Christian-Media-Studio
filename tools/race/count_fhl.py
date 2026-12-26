#!/usr/bin/env python3
"""race003: count the words FAITH, HOPE and LOVE (1 Corinthians 13:13) in the New Testament of the World English Bible,
Matthew -> Revelation, verse by verse in canonical order.

Rules (docs/research/race-faith-hope-love-method.md):
  * whole words, case-insensitive; a possessive counts ("love’s"); a word joined to another by a hyphen does not;
  * each word with its own inflections only, no derived words:
        love  = love, loves, loved, loving       (not beloved, lover(s), lovely)
        faith = faith                            (not faithful, faithfulness, faithless, unfaithful)
        hope  = hope, hopes, hoped, hoping       (not hopeful: the WEB NT has none)
    every use is counted, whatever the sense (noun or verb; "love the place of honor" in Matt 23:6 counts too);
  * the 27 books of the New Testament only (7,957 verses).

Writes
  data/bible/race_fhl_by_verse.csv     the race003 renderer input: one row per verse where a count changes, plus the
                                       last verse of every chapter; book_index is the NT book number (Matthew = 1)
  data/bible/race_fhl_by_book.csv      cumulative counts at the end of each of the 27 books
  data/bible/race_fhl_extra.json       final counts, per-book counts, word forms, verse-level lead changes, derived-word
                                       counts (for the method note), every counted verse

usage: python3 tools/race/count_fhl.py [--vpl .cache/eng-web/eng-web_vpl.txt]
"""
import argparse, csv, json, re
from collections import OrderedDict
import count_names as C

ROOT = C.ROOT
NT = C.BOOKS[C.NT_START:]
FORMS = OrderedDict([("Love", ["love", "loves", "loved", "loving"]), ("Faith", ["faith"]), ("Hope", ["hope", "hopes", "hoped", "hoping"])])
DERIVED = {"Love": ["beloved", "lover", "lovers", "lovely"], "Faith": ["faithful", "faithfulness", "faithless", "unfaithful"], "Hope": ["hopeful"]}
POSS = r"(?:[’']s)?"


def word_re(forms):
    return re.compile(rf"(?<![\w\-])(?:{'|'.join(forms)}){POSS}(?![\w\-])", re.I)


RX = {k: word_re(v) for k, v in FORMS.items()}


def count(text):
    return {k: len(rx.findall(text)) for k, rx in RX.items()}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--vpl", default=str(ROOT / ".cache/eng-web/eng-web_vpl.txt")); a = ap.parse_args()
    codes = [b for b, _ in NT]; disp = dict(NT); bi = {b: i + 1 for i, b in enumerate(codes)}
    verses = [x for x in C.load(a.vpl) if x[0] in bi]
    assert len({b for b, *_ in verses}) == 27, "expected 27 NT books"
    words = list(FORMS)
    last_of_chap = {}
    for i, (b, c, v, t) in enumerate(verses): last_of_chap[(b, c)] = i
    run = {w: 0 for w in words}; snaps = []; per_book = OrderedDict((b, {w: 0 for w in words}) for b in codes)
    refs = {w: [] for w in words}; leader = None; lead_changes = []; forms = {w: {} for w in words}
    for i, (b, c, v, t) in enumerate(verses):
        k = count(t); ch = False
        for w in words:
            if k[w]:
                run[w] += k[w]; per_book[b][w] += k[w]; refs[w].append([f"{b} {c}:{v}", k[w]]); ch = True
                for m in RX[w].findall(t): f = re.sub(r"[’']s$", "", m.lower()); forms[w][f] = forms[w].get(f, 0) + 1
        m = max(run.values())
        if m and (leader is None or run[leader] < m):   # a tie keeps the earlier leader
            new = next(w for w in sorted(words, key=lambda w: -run[w]) if run[w] == m)
            lead_changes.append({"ref": f"{b} {c}:{v}", "leader": new, "counts": dict(run)}); leader = new
        if ch or last_of_chap[(b, c)] == i: snaps.append((b, c, v, dict(run)))
    out = ROOT / "data/bible"
    with open(out / "race_fhl_by_verse.csv", "w", newline="") as f:
        wr = csv.writer(f); wr.writerow(["step", "ref", "book_code", "book", "chapter", "verse", "testament", "book_index"] + words)
        wr.writerow([0, "", "", "Start", 0, 0, "NT", 0] + [0] * len(words))
        for j, (b, c, v, r) in enumerate(snaps):
            wr.writerow([j + 1, f"{b} {c}:{v}", b, disp[b], c, v, "NT", bi[b]] + [r[w] for w in words])
    with open(out / "race_fhl_by_book.csv", "w", newline="") as f:
        wr = csv.writer(f); wr.writerow(["step", "book_code", "book", "testament", "book_index"] + words)
        cum = {w: 0 for w in words}; wr.writerow([0, "", "Start", "NT", 0] + [0] * len(words))
        for b in codes:
            for w in words: cum[w] += per_book[b][w]
            wr.writerow([bi[b], b, disp[b], "NT", bi[b]] + [cum[w] for w in words])
    derived = {w: {d: sum(len(re.findall(rf"(?<![\w\-]){d}{POSS}(?![\w\-])", t, re.I)) for *_, t in verses) for d in ds} for w, ds in DERIVED.items()}
    extra = {
        "source": "World English Bible (public domain), eng-web_vpl.txt, New Testament (27 books)",
        "verses_counted": len(verses), "chapters": len(last_of_chap), "forms_counted": FORMS, "final": run,
        "forms_found": forms, "derived_not_counted": derived,
        "lead_changes_verse_level": lead_changes, "verse_rows": len(snaps),
        "per_book": {b: per_book[b] for b in codes}, "refs": refs,
    }
    (out / "race_fhl_extra.json").write_text(json.dumps(extra, indent=1, ensure_ascii=False))
    print(f"{len(verses)} NT verses, {len(last_of_chap)} chapters, {len(snaps)} rows; final {run}; forms {forms}")
    print("derived (not counted):", derived)
    for x in lead_changes: print("lead:", x["ref"], x["leader"], x["counts"])


if __name__ == "__main__":
    main()
