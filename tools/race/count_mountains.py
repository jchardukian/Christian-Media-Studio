#!/usr/bin/env python3
"""race008: which mountain does the Bible name most? Counts named mountains in the World English Bible (66 books),
Genesis -> Revelation, verse by verse in canonical order.

Rule (docs/research/race-mountains-method.md): a mountain is counted ONLY where the verse itself calls it a mountain.
  1. "Mount X" / "the Mount of X" (Mount Sinai, Mount Zion, the Mount of Olives);
  2. "the mountain(s) of X", also "the mountain of the daughter of Zion" (Lamentations 5:18, Isaiah 10:32, 16:1);
  3. apposition in the same phrase, a short fixed list checked by hand (APPOSITION below): "God's mountain, to Horeb"
     (Exodus 3:1), "Horeb, God's Mountain" (1 Kings 19:8), "Zion, my holy mountain" (Joel 3:17), "the mountain (that is)
     called Olivet" (Luke 19:29, 21:37, Acts 1:12), "Mount Siyon (also called Hermon)" (Deuteronomy 4:48), "Tabor among
     the mountains" (Jeremiah 46:18).
  Not counted: the bare name with no mountain word (so "Zion" the city, "daughter of Zion" and "the wilderness of Sinai"
  do not count), "hill(s) of X" ("hill" is a different word), "the mountain of God / of Yahweh" (a description, not a
  name). Whole words, case-sensitive (the name), "Mount"/"mount" either case.
Candidates: every name the WEB writes as "Mount X" or "the Mount of X" at least once (a full scan, listed in CANDIDATES),
so lands that are only ever "the mountains of X" (Israel, Ararat, Bashan, Samaria, Esau, Abarim) are not candidates.
Aliases stay separate (Horeb and Sinai are both kept, as the text names them); "Olivet" is the same name as "the Mount of
Olives" (Greek Elaion), so it is counted under Olives.
Writes data/bible/race_mountains_by_verse.csv (renderer input: one row per verse where a count changes, plus every
chapter's last verse) and data/bible/race_mountains_extra.json (finals, per-book, verse lists, lead changes).
usage: python3 tools/race/count_mountains.py [--vpl .cache/eng-web/eng-web_vpl.txt] [--check data/bible/engwebp_vpl.txt]
"""
import argparse, csv, json, re
from collections import OrderedDict
import count_names as C

ROOT = C.ROOT
CANDIDATES = ["Zion", "Sinai", "Olives", "Seir", "Hor", "Hermon", "Gilboa", "Ebal", "Gerizim", "Carmel", "Tabor", "Gilead",
              "Horeb", "Nebo", "Paran", "Shepher", "Halak", "Moriah", "Ephron", "Jearim", "Baalah", "Heres", "Lebanon",
              "Zalmon", "Bethel", "Zemaraim", "Perazim"]
# (ref, name, how many) checked by hand: the verse names it as a mountain in the same phrase, without "Mount X"/"mountain of X"
APPOSITION = [("EXO 3:1", "Horeb", 1),      # "came to God's mountain, to Horeb"
              ("DEU 4:48", "Hermon", 1),    # "even to Mount Siyon (also called Hermon)"
              ("1KI 19:8", "Horeb", 1),     # "to Horeb, God's Mountain"
              ("JER 46:18", "Tabor", 1),    # "surely like Tabor among the mountains"
              ("JOE 3:17", "Zion", 1),      # "dwelling in Zion, my holy mountain"
              ("LUK 19:29", "Olives", 1),   # "at the mountain that is called Olivet"
              ("LUK 21:37", "Olives", 1),   # "on the mountain that is called Olivet"
              ("ACT 1:12", "Olives", 1)]    # "from the mountain called Olivet"


def rx(name):
    return re.compile(rf"\b(?:[Mm]ount|[Mm]ountains?)(?: of)?(?: the daughter of)? {name}(?![\w\-])")


RX = {n: rx(n) for n in CANDIDATES}


def tally(vpl):
    verses = C.load(vpl); app = {}
    for ref, n, k in APPOSITION: app.setdefault(ref, {})[n] = k
    run = OrderedDict((n, 0) for n in CANDIDATES); snaps = []; per_book = OrderedDict(); lead = None; lcs = []; refs = {n: [] for n in CANDIDATES}
    last = {}
    for i, (b, c, v, t) in enumerate(verses): last[(b, c)] = i
    seen_app = set()
    for i, (b, c, v, t) in enumerate(verses):
        ref = f"{b} {c}:{v}"; ch = False; pb = per_book.setdefault(b, {n: 0 for n in CANDIDATES})
        for n in CANDIDATES:
            k = len(RX[n].findall(t)) + app.get(ref, {}).get(n, 0)
            if app.get(ref, {}).get(n): seen_app.add((ref, n))
            if k: run[n] += k; pb[n] += k; ch = True; refs[n].append([ref, k])
        m = max(run.values())
        if m and (lead is None or run[lead] < m):
            lead = next(n for n in CANDIDATES if run[n] == m) if lead is None or run[lead] < m else lead
            lcs.append({"ref": ref, "leader": lead, "counts": {k2: v2 for k2, v2 in run.items() if v2}})
        if ch or last[(b, c)] == i: snaps.append((b, c, v, dict(run)))
    assert len(seen_app) == len(APPOSITION), "an apposition verse was not found"
    return verses, run, snaps, per_book, lcs, refs


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--vpl", default=str(ROOT / ".cache/eng-web/eng-web_vpl.txt"))
    ap.add_argument("--check", default=str(ROOT / "data/bible/engwebp_vpl.txt")); a = ap.parse_args()
    verses, run, snaps, per_book, lcs, refs = tally(a.vpl)
    disp = dict(C.BOOKS); bi = {b: i + 1 for i, (b, _) in enumerate(C.BOOKS)}
    # race columns: every mountain that is ever in the top 12 (ties broken by CANDIDATES order, as tie_order on screen)
    shown = set()
    for b, c, v, r in snaps:
        shown |= {n for n in sorted(CANDIDATES, key=lambda n: (-r[n], CANDIDATES.index(n)))[:12] if r[n]}
    shown = sorted(shown, key=lambda n: (-run[n], CANDIDATES.index(n)))
    with open(ROOT / "data/bible/race_mountains_by_verse.csv", "w", newline="") as f:
        wr = csv.writer(f); wr.writerow(["step", "ref", "book_code", "book", "chapter", "verse", "testament", "book_index"] + shown)
        wr.writerow([0, "", "", "Start", 0, 0, "OT", 0] + [0] * len(shown))
        for j, (b, c, v, r) in enumerate(snaps):
            wr.writerow([j + 1, f"{b} {c}:{v}", b, disp[b], c, v, "OT" if bi[b] <= C.NT_START else "NT", bi[b]] + [r[k] for k in shown])
    _, run2, *_ = tally(a.check)
    extra = {"source": a.vpl.split("/")[-1], "books": len(per_book), "verses": len(verses), "final": run,
             "final_other_edition": run2, "editions_agree": run == run2, "race_columns": shown,
             "lead_changes_verse_level": lcs, "per_book": {b: {k: v for k, v in d.items() if v} for b, d in per_book.items() if any(d.values())},
             "verses_by_name": refs, "rows": len(snaps)}
    (ROOT / "data/bible/race_mountains_extra.json").write_text(json.dumps(extra, indent=1))
    print(f"{len(per_book)} books, {len(verses)} verses, {len(snaps)} rows")
    print("final:", [(n, run[n]) for n in sorted(CANDIDATES, key=lambda n: -run[n])])
    print("other edition agrees:", run == run2, "" if run == run2 else run2)
    for x in lcs: print("lead:", x["ref"], x["leader"], x["counts"])


if __name__ == "__main__":
    main()
