#!/usr/bin/env python3
"""race002 independent recount: re-counts the final top 10 women's names straight from the WEB text, with its own
simple tokenizer (not the regex in count_names.py / count_women.py), and asserts that

  1. the final counts match the last row of race_women_by_book.csv, race_women_by_chapter.csv and race_women_by_verse.csv;
  2. every row (and, for Genesis, also the eight names that move in the fast opening) of race_women_by_verse.csv (the table the video is drawn from) equals the running count at that verse,
     so every number on screen, the fast opening included, is a real cumulative count in canonical order;
  3. the 11th name in the final table is below the 10th (the top 10 is not decided by a tie at the cut).

The only exclusion among the top 10 is Tamar as a place name (six verses, listed below).
usage: python3 tools/race/check_women_counts.py [--vpl .cache/eng-web/eng-web_vpl.txt]
"""
import argparse, csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
TOP10 = ["Esther", "Mary", "Rachel", "Sarah", "Leah", "Rebekah", "Zeruiah", "Tamar", "Jezebel", "Naomi"]
OPENING = ["Eve", "Adah", "Zillah", "Naamah", "Sarai", "Milcah", "Iscah", "Hagar"]   # the names that move in the fast opening
PLACES = {"Tamar": {"GEN 14:7", "JDG 20:33", "1KI 9:18", "2CH 20:2", "EZE 47:19", "EZE 48:28"}}
CANON = ("GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SOL ISA JER LAM EZE DAN HOS "
         "JOE AMO OBA JON MIC NAH HAB ZEP HAG ZEC MAL MAT MAR LUK JOH ACT ROM 1CO 2CO GAL EPH PHI COL 1TH 2TH 1TI 2TI TIT PHM "
         "HEB JAM 1PE 2PE 1JO 2JO 3JO JUD REV").split()


def tokens(text):
    # split on anything that is not a letter, apostrophe or hyphen; strip a possessive; keep the case
    for tok in re.split(r"[^A-Za-z’'\-]+", text):
        tok = tok.strip("’'")
        if tok.endswith("’s") or tok.endswith("'s"): tok = tok[:-2]
        yield tok


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--vpl", default=str(ROOT / ".cache/eng-web/eng-web_vpl.txt")); a = ap.parse_args()
    run = {n: 0 for n in TOP10 + OPENING}; at = {}; books = set()
    canon = set(CANON)
    for line in open(a.vpl, encoding="utf-8"):
        m = re.match(r"(\S+) (\d+):(\d+) (.*)", line.rstrip("\n"))
        if not m or m[1] not in canon: continue
        ref = f"{m[1]} {int(m[2])}:{int(m[3])}"; books.add(m[1])
        for tok in tokens(m[4]):
            if tok in run and ref not in PLACES.get(tok, ()): run[tok] += 1
        at[ref] = dict(run)
    assert len(books) == 66, len(books)
    print("independent recount (WEB, 66 books):", ", ".join(f"{n} {run[n]}" for n in TOP10))
    ok = True
    for fn in ("race_women_by_book.csv", "race_women_by_chapter.csv", "race_women_by_verse.csv"):
        rows = list(csv.DictReader(open(ROOT / "data/bible" / fn)))
        last = rows[-1]; bad = {n: (int(last[n]), run[n]) for n in TOP10 if int(last[n]) != run[n]}
        print(f"  {fn}: final row {'MATCHES' if not bad else 'MISMATCH ' + str(bad)}"); ok &= not bad
        if fn == "race_women_by_verse.csv":
            wrong = [(r["ref"], n, int(r[n]), at[r["ref"]][n]) for r in rows[1:] for n in TOP10 if int(r[n]) != at[r["ref"]][n]]
            print(f"  {fn}: {len(rows) - 1} rows x {len(TOP10)} names checked against the running count at their verse: "
                  f"{'all match' if not wrong else str(len(wrong)) + ' wrong, e.g. ' + str(wrong[:3])}"); ok &= not wrong
            final = sorted(((int(v), k) for k, v in last.items() if k not in ("step", "ref", "book_code", "book", "chapter", "verse", "testament", "book_index")), reverse=True)
            gen = [r for r in rows[1:] if r["book_code"] == "GEN"]
            wrong2 = [(r["ref"], n) for r in gen for n in OPENING if int(r[n]) != at[r["ref"]][n]]
            print(f"  opening check, {len(gen)} Genesis rows x {len(OPENING)} more names ({', '.join(OPENING)}): {'all match' if not wrong2 else wrong2[:3]}")
            ok &= not wrong2
            print(f"  10th {final[9][1]} {final[9][0]}, 11th {final[10][1]} {final[10][0]}"); ok &= final[10][0] < final[9][0]
            ok &= [k for _, k in final[:10]] and set(k for _, k in final[:10]) == set(TOP10)
    print("PASS" if ok else "FAIL"); raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
