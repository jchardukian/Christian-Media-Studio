#!/usr/bin/env python3
"""race007: which number word does the Bible use most? Counts the number words TWO to TWELVE and FORTY in the World
English Bible (66 books), Genesis -> Revelation, verse by verse in canonical order.

Rules (docs/research/race-number-words-method.md):
  * whole words, case-insensitive; a hyphen separates words, so "twenty-seven" counts one SEVEN and "seven hundred" counts
    one SEVEN (the word is written there);
  * the cardinal word only: not ordinals (seventh), not other words built on it (seventy, sevenfold, twelfth, fortieth);
  * ONE is left out: in English it is mostly a pronoun ("no one", "the one who"), not a number, so a count of it would not
    measure the number;
  * every use counts, whatever is being counted.
Writes data/bible/race_numbers_by_verse.csv (renderer input: one row per verse where a count changes, plus every chapter's
last verse) and data/bible/race_numbers_extra.json (finals, per-book, verse-level lead changes, the ONE count for the note).
usage: python3 tools/race/count_numbers.py [--vpl .cache/eng-web/eng-web_vpl.txt] [--check data/bible/engwebp_vpl.txt]
"""
import argparse, csv, json, re
from collections import OrderedDict
import count_names as C

ROOT = C.ROOT
WORDS = OrderedDict((w.capitalize(), w) for w in "two three four five six seven eight nine ten eleven twelve forty".split())
RX = {k: re.compile(rf"(?<![A-Za-z]){w}(?![A-Za-z])", re.I) for k, w in WORDS.items()}
ONE = re.compile(r"(?<![A-Za-z])one(?![A-Za-z])", re.I)


def tally(vpl):
    verses = C.load(vpl); run = {k: 0 for k in WORDS}; snaps = []; per_book = OrderedDict(); lead = None; lcs = []
    last = {}
    for i, (b, c, v, t) in enumerate(verses): last[(b, c)] = i
    for i, (b, c, v, t) in enumerate(verses):
        ch = False; pb = per_book.setdefault(b, {k: 0 for k in WORDS})
        for k, rx in RX.items():
            n = len(rx.findall(t))
            if n: run[k] += n; pb[k] += n; ch = True
        m = max(run.values())
        if m and (lead is None or run[lead] < m):
            lead = next(k for k in sorted(WORDS, key=lambda k: -run[k]) if run[k] == m); lcs.append({"ref": f"{b} {c}:{v}", "leader": lead, "counts": dict(run)})
        if ch or last[(b, c)] == i: snaps.append((b, c, v, dict(run)))
    one = sum(len(ONE.findall(t)) for *_, t in verses)
    return verses, run, snaps, per_book, lcs, one


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--vpl", default=str(ROOT / ".cache/eng-web/eng-web_vpl.txt"))
    ap.add_argument("--check", default=str(ROOT / "data/bible/engwebp_vpl.txt")); a = ap.parse_args()
    verses, run, snaps, per_book, lcs, one = tally(a.vpl)
    disp = dict(C.BOOKS); bi = {b: i + 1 for i, (b, _) in enumerate(C.BOOKS)}
    with open(ROOT / "data/bible/race_numbers_by_verse.csv", "w", newline="") as f:
        wr = csv.writer(f); wr.writerow(["step", "ref", "book_code", "book", "chapter", "verse", "testament", "book_index"] + list(WORDS))
        wr.writerow([0, "", "", "Start", 0, 0, "OT", 0] + [0] * len(WORDS))
        for j, (b, c, v, r) in enumerate(snaps):
            wr.writerow([j + 1, f"{b} {c}:{v}", b, disp[b], c, v, "OT" if bi[b] <= C.NT_START else "NT", bi[b]] + [r[k] for k in WORDS])
    # second edition (the "LORD" edition used for scripture checks): the same counts?
    _, run2, *_ = tally(a.check)
    extra = {"source": a.vpl.split("/")[-1], "books": len(per_book), "verses": len(verses), "final": run,
             "final_other_edition": run2, "editions_agree": run == run2, "one_not_counted": one,
             "lead_changes_verse_level": lcs, "per_book": per_book, "rows": len(snaps)}
    (ROOT / "data/bible/race_numbers_extra.json").write_text(json.dumps(extra, indent=1))
    print(f"{len(per_book)} books, {len(verses)} verses, {len(snaps)} rows")
    print("final:", sorted(run.items(), key=lambda x: -x[1]))
    print("other edition agrees:", run == run2, "" if run == run2 else run2)
    print("ONE (not counted):", one)
    for x in lcs: print("lead:", x["ref"], x["leader"], {k: v for k, v in x["counts"].items() if v})


if __name__ == "__main__":
    main()
