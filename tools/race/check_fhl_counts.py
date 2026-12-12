#!/usr/bin/env python3
"""race003 independent recount: re-counts FAITH, HOPE and LOVE in the WEB New Testament with its own simple tokenizer (not
the regex in count_fhl.py) and asserts that

  1. the final counts match the last row of race_fhl_by_verse.csv and race_fhl_by_book.csv (and race_fhl_extra.json);
  2. every row of race_fhl_by_verse.csv (the table the video is drawn from) equals the running count at that verse, so
     every number on screen is a real cumulative count in canonical order;
  3. every fact the narration states is true for these counts:
       - first place changes hands six times (Matt 16:8, 23:6; Mark 4:40, 12:33; Heb 11:9; 1 John 4:12), four of them in the Gospels;
       - John's Gospel: love 49 times, faith 0;
       - love is first at 1 Cor 13:13, whose text says "The greatest of these is love";
       - faith takes first place in Hebrews 11 and keeps it through James; love takes it back in 1 John (4:8 says "God is love");
       - final: love 278, faith 247, hope 86; Hebrews 6:19 calls hope "an anchor of the soul".
usage: python3 tools/race/check_fhl_counts.py [--vpl .cache/eng-web/eng-web_vpl.txt]
"""
import argparse, csv, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
NT = "MAT MAR LUK JOH ACT ROM 1CO 2CO GAL EPH PHI COL 1TH 2TH 1TI 2TI TIT PHM HEB JAM 1PE 2PE 1JO 2JO 3JO JUD REV".split()
FORMS = {"Love": {"love", "loves", "loved", "loving"}, "Faith": {"faith"}, "Hope": {"hope", "hopes", "hoped", "hoping"}}
WORD = {f: k for k, fs in FORMS.items() for f in fs}


def tokens(text):
    for tok in re.split(r"[^A-Za-z’'\-]+", text):
        tok = tok.strip("’'").lower()
        if tok.endswith("’s") or tok.endswith("'s"): tok = tok[:-2]
        yield tok


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--vpl", default=str(ROOT / ".cache/eng-web/eng-web_vpl.txt")); a = ap.parse_args()
    run = {k: 0 for k in FORMS}; at = {}; text = {}; books = set(); per_book = {b: {k: 0 for k in FORMS} for b in NT}
    order = []; leader = None; changes = []
    for line in open(a.vpl, encoding="utf-8"):
        m = re.match(r"(\S+) (\d+):(\d+) (.*)", line.rstrip("\n"))
        if not m or m[1] not in NT: continue
        ref = f"{m[1]} {int(m[2])}:{int(m[3])}"; books.add(m[1]); text[ref] = m[4]; order.append(ref)
        for tok in tokens(m[4]):
            if tok in WORD: run[WORD[tok]] += 1; per_book[m[1]][WORD[tok]] += 1
        at[ref] = dict(run)
        top = max(run.values())
        if top and (leader is None or run[leader] < top):
            leader = next(k for k in sorted(FORMS, key=lambda k: -run[k]) if run[k] == top); changes.append((ref, leader))
    assert len(books) == 27, len(books)
    ok = True
    def check(name, cond):
        nonlocal ok; print(f"  {'ok  ' if cond else 'FAIL'} {name}"); ok &= bool(cond)
    print("independent recount (WEB New Testament):", ", ".join(f"{k} {v}" for k, v in run.items()))
    rows = list(csv.DictReader(open(ROOT / "data/bible/race_fhl_by_verse.csv")))
    brows = list(csv.DictReader(open(ROOT / "data/bible/race_fhl_by_book.csv")))
    extra = json.loads((ROOT / "data/bible/race_fhl_extra.json").read_text())
    check("final row of race_fhl_by_verse.csv matches", all(int(rows[-1][k]) == run[k] for k in FORMS))
    check("final row of race_fhl_by_book.csv matches", all(int(brows[-1][k]) == run[k] for k in FORMS))
    check("race_fhl_extra.json final matches", extra["final"] == run)
    wrong = [(r["ref"], k) for r in rows[1:] for k in FORMS if int(r[k]) != at[r["ref"]][k]]
    check(f"all {len(rows) - 1} verse rows x 3 words equal the running count at their verse" + (f" (wrong: {wrong[:3]})" if wrong else ""), not wrong)
    check("every verse where a count changes has a row", {r["ref"] for r in rows[1:]} >= {ref for i, ref in enumerate(order) if at[ref] != (at[order[i - 1]] if i else {k: 0 for k in FORMS})})
    print("  lead changes (ties keep the earlier leader):", changes)
    want = [("MAT 5:43", "Love"), ("MAT 16:8", "Faith"), ("MAT 23:6", "Love"), ("MAR 4:40", "Faith"), ("MAR 12:33", "Love"), ("HEB 11:9", "Faith"), ("1JO 4:12", "Love")]
    check("six changes of first place, at Matt 16:8, 23:6; Mark 4:40, 12:33; Heb 11:9; 1 John 4:12", changes == want)
    check("four of them in the Gospels", sum(1 for r, _ in changes[1:] if r.split()[0] in ("MAT", "MAR", "LUK", "JOH")) == 4)
    check(f"John's Gospel: love {per_book['JOH']['Love']}, faith {per_book['JOH']['Faith']}", per_book["JOH"]["Love"] == 49 and per_book["JOH"]["Faith"] == 0)
    s = at["1CO 13:13"]; check(f"love is first at 1 Cor 13:13 ({s})", s["Love"] > s["Faith"] > s["Hope"])
    check("1 Cor 13:13 says 'The greatest of these is love.'", "The greatest of these is love." in text["1CO 13:13"])
    jam_end = at[[r for r in order if r.startswith("JAM ")][-1]]
    check(f"faith still first at the end of James ({jam_end})", jam_end["Faith"] > jam_end["Love"])
    check("1 John 4:8 says 'God is love.'", "God is love." in text["1JO 4:8"])
    check("final: love 278, faith 247, hope 86", run == {"Love": 278, "Faith": 247, "Hope": 86})
    check("Hebrews 6:19 says hope is 'an anchor of the soul'", "hope we have as an anchor of the soul" in text["HEB 6:19"])
    # pinned comment facts: John says "believe" instead; the derived words, if counted, would not change the order
    bel = sum(1 for r, t in text.items() if r.startswith("JOH ") for tok in tokens(t) if tok.lower() in {"believe", "believes", "believed", "believing"})
    check(f"John's Gospel: believe / believes / believed / believing = {bel} (pinned comment says 100)", bel == 100)
    der = {"Love": {"beloved", "lover", "lovers", "lovely"}, "Faith": {"faithful", "faithfulness", "faithless", "unfaithful"}}
    dc = {k: sum(1 for t in text.values() for tok in tokens(t) if re.sub(r"[’']s$", "", tok.lower()) in v) for k, v in der.items()}
    check(f"derived words: beloved etc. {dc['Love']}, faithful etc. {dc['Faith']}; with them love {278 + dc['Love']} still beats faith {247 + dc['Faith']}",
          (dc["Love"], dc["Faith"]) == (74, 58) and 278 + dc["Love"] > 247 + dc["Faith"])
    print("PASS" if ok else "FAIL"); raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
