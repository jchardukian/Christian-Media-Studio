#!/usr/bin/env python3
"""race009: which Old Testament prophet does the Bible name most? Counts prophets' names in the World English Bible
(66 books), Genesis -> Revelation, verse by verse in canonical order.

Who is a prophet here (docs/research/race-prophets-method.md):
  * the 16 prophets with books named after them (Isaiah, Jeremiah, Ezekiel, Daniel, Hosea, Joel, Amos, Obadiah, Jonah,
    Micah, Nahum, Habakkuk, Zephaniah, Haggai, Zechariah, Malachi), and
  * every Old Testament person the Bible (either Testament) calls a prophet or prophetess, by name or in the story
    (Moses Deut 34:10, Miriam Exod 15:20, Balaam 2 Pet 2:16, Deborah Judg 4:4, Samuel 1 Sam 3:20, Gad 1 Sam 22:5, Nathan
    2 Sam 7:2, Ahijah 1 Kgs 14:2, Shemaiah 2 Chr 12:5, Iddo 2 Chr 13:22, Jehu son of Hanani 1 Kgs 16:7, Elijah 1 Kgs 18:36,
    Micaiah 1 Kgs 22:7-8, Elisha 2 Kgs 6:12, Oded 2 Chr 15:8, Huldah 2 Kgs 22:14, Hananiah Jer 28:1, Noadiah Neh 6:14);
  * left out: Abraham (Gen 20:7), Aaron (Exod 7:1, "your prophet" = Moses' spokesman) and David (Acts 2:30), each called a
    prophet once but known first as patriarch, high priest and king; and New Testament people (John the Baptist, Anna,
    Agabus ...): this is a race of the Old Testament's prophets (their mentions in the New Testament count).
Counted BY PERSON, not by spelling: whole words, case-sensitive, possessive-aware (count_names.name_re). A name that
other people also bear counts only where it means the prophet: ONLY (the prophet's verses) or NOT (other men's verses)
below, each checked by hand against the verse. So "Jeremiah" in 2 Kings 23:31 (Hamutal's father) or "Nathan" in
2 Samuel 5:14 (David's son) do not count; no bar groups several people.
Writes data/bible/race_prophets_by_verse.csv (renderer input: one row per verse where a count changes, plus every chapter's
last verse) and data/bible/race_prophets_extra.json.
usage: python3 tools/race/count_prophets.py [--vpl .cache/eng-web/eng-web_vpl.txt] [--check data/bible/engwebp_vpl.txt]
"""
import argparse, csv, json
from collections import OrderedDict
import count_names as C

ROOT = C.ROOT
S = lambda s: set(s.split())
# name -> None (every use is the prophet), ("not", refs) or ("only", refs); refs as "BOOK C:V" with "_" for the space
PROPHETS = OrderedDict([
    ("Moses", None), ("Miriam", ("not", S("1CH_4:17"))), ("Balaam", None), ("Deborah", ("not", S("GEN_35:8"))),
    ("Samuel", None),
    ("Gad", ("only", S("1SA_22:5 2SA_24:11 2SA_24:13 2SA_24:14 2SA_24:18 2SA_24:19 1CH_21:9 1CH_21:11 1CH_21:13 1CH_21:18 1CH_21:19 1CH_29:29 2CH_29:25"))),
    ("Nathan", ("only", S("2SA_7:2 2SA_7:3 2SA_7:4 2SA_7:17 2SA_12:1 2SA_12:5 2SA_12:7 2SA_12:13 2SA_12:15 2SA_12:25 1KI_1:8 1KI_1:10 1KI_1:11 "
                          "1KI_1:22 1KI_1:23 1KI_1:24 1KI_1:32 1KI_1:34 1KI_1:38 1KI_1:44 1KI_1:45 1CH_17:1 1CH_17:2 1CH_17:3 1CH_17:15 "
                          "1CH_29:29 2CH_9:29 2CH_29:25 PSA_51:1"))),
    ("Ahijah", ("only", S("1KI_11:29 1KI_11:30 1KI_12:15 1KI_14:2 1KI_14:4 1KI_14:5 1KI_14:6 1KI_14:18 1KI_15:29 2CH_9:29 2CH_10:15"))),
    ("Shemaiah", ("only", S("1KI_12:22 2CH_11:2 2CH_12:5 2CH_12:7 2CH_12:15"))),
    ("Iddo", ("only", S("2CH_9:29 2CH_12:15 2CH_13:22"))),
    ("Jehu", ("only", S("1KI_16:1 1KI_16:7 1KI_16:12 2CH_19:2 2CH_20:34"))),
    ("Elijah", ("not", S("1CH_8:27 EZR_10:21 EZR_10:26"))),
    ("Micaiah", ("only", S("1KI_22:8 1KI_22:9 1KI_22:13 1KI_22:14 1KI_22:15 1KI_22:19 1KI_22:24 1KI_22:25 1KI_22:26 1KI_22:28 "
                           "2CH_18:7 2CH_18:8 2CH_18:12 2CH_18:13 2CH_18:14 2CH_18:18 2CH_18:23 2CH_18:24 2CH_18:25 2CH_18:27"))),
    ("Elisha", None), ("Oded", None), ("Huldah", None),
    ("Jonah", ("not", S("MAT_16:17 JOH_1:42 JOH_21:15 JOH_21:16 JOH_21:17"))),
    ("Amos", ("not", S("LUK_3:25"))), ("Hosea", None),
    ("Isaiah", None), ("Micah", ("only", S("JER_26:18 MIC_1:1"))),
    ("Jeremiah", ("not", S("2KI_23:31 2KI_24:18 1CH_5:24 1CH_12:4 1CH_12:10 1CH_12:13 NEH_10:2 NEH_12:1 NEH_12:12 NEH_12:34 JER_35:3 JER_52:1"))),
    ("Hananiah", ("only", S("JER_28:1 JER_28:5 JER_28:10 JER_28:11 JER_28:12 JER_28:13 JER_28:15 JER_28:17"))),
    ("Ezekiel", None), ("Daniel", ("not", S("1CH_3:1 EZR_8:2 NEH_10:6"))),
    ("Joel", ("only", S("JOE_1:1 ACT_2:16"))), ("Obadiah", ("only", S("OBA_1:1"))), ("Nahum", ("only", S("NAH_1:1"))),
    ("Habakkuk", None), ("Zephaniah", ("only", S("ZEP_1:1"))), ("Noadiah", ("only", S("NEH_6:14"))),
    ("Haggai", None), ("Zechariah", ("only", S("EZR_5:1 EZR_6:14 ZEC_1:1 ZEC_1:7 ZEC_7:1 ZEC_7:8"))), ("Malachi", None),
])
LEFT_OUT = {"Abraham": "GEN 20:7", "Aaron": "EXO 7:1", "David": "ACT 2:30"}


def rule(n):
    r = PROPHETS[n]
    if r is None: return lambda ref: True
    kind, refs = r; refs = {x.replace("_", " ") for x in refs}
    return (lambda ref: ref in refs) if kind == "only" else (lambda ref: ref not in refs)


def tally(vpl):
    verses = C.load(vpl); rx = {n: C.name_re(n) for n in PROPHETS}; ok = {n: rule(n) for n in PROPHETS}
    run = OrderedDict((n, 0) for n in PROPHETS); snaps = []; per_book = OrderedDict(); lead = None; lcs = []
    refs = {n: [] for n in PROPHETS}; seen = set(); last = {}
    for i, (b, c, v, t) in enumerate(verses): last[(b, c)] = i
    for i, (b, c, v, t) in enumerate(verses):
        ref = f"{b} {c}:{v}"; ch = False; pb = per_book.setdefault(b, {n: 0 for n in PROPHETS})
        for n in PROPHETS:
            k = len(rx[n].findall(t))
            if k: seen.add((n, ref))
            if k and ok[n](ref): run[n] += k; pb[n] += k; ch = True; refs[n].append([ref, k])
        m = max(run.values())
        if m and (lead is None or run[lead] < m):
            lead = next(n for n in PROPHETS if run[n] == m); lcs.append({"ref": ref, "leader": lead, "count": m})
        if ch or last[(b, c)] == i: snaps.append((b, c, v, dict(run)))
    # every hand-listed verse must really contain the name (a typo in ONLY/NOT would silently change a count)
    for n, r in PROPHETS.items():
        if r:
            for x in r[1]: assert (n, x.replace("_", " ")) in seen, f"{n}: {x} has no '{n}'"
    return verses, run, snaps, per_book, lcs, refs


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--vpl", default=str(ROOT / ".cache/eng-web/eng-web_vpl.txt"))
    ap.add_argument("--check", default=str(ROOT / "data/bible/engwebp_vpl.txt")); a = ap.parse_args()
    verses, run, snaps, per_book, lcs, refs = tally(a.vpl)
    disp = dict(C.BOOKS); bi = {b: i + 1 for i, (b, _) in enumerate(C.BOOKS)}
    # race columns: every prophet that is ever in the top 12 from the race start on (Exodus 2, Moses' first mention)
    order = list(PROPHETS); shown = set()
    for b, c, v, r in snaps:
        shown |= {n for n in sorted(order, key=lambda n: (-r[n], order.index(n)))[:12] if r[n]}
    shown = sorted(shown, key=lambda n: -run[n])
    with open(ROOT / "data/bible/race_prophets_by_verse.csv", "w", newline="") as f:
        wr = csv.writer(f); wr.writerow(["step", "ref", "book_code", "book", "chapter", "verse", "testament", "book_index"] + shown)
        wr.writerow([0, "", "", "Start", 0, 0, "OT", 0] + [0] * len(shown))
        for j, (b, c, v, r) in enumerate(snaps):
            wr.writerow([j + 1, f"{b} {c}:{v}", b, disp[b], c, v, "OT" if bi[b] <= C.NT_START else "NT", bi[b]] + [r[k] for k in shown])
    _, run2, *_ = tally(a.check)
    extra = {"source": a.vpl.split("/")[-1], "books": len(per_book), "verses": len(verses), "final": run,
             "final_other_edition": run2, "editions_agree": run == run2, "race_columns": shown, "left_out": LEFT_OUT,
             "lead_changes_verse_level": lcs,
             "per_book": {b: {k: v for k, v in d.items() if v} for b, d in per_book.items() if any(d.values())},
             "verses_by_name": refs, "rows": len(snaps)}
    (ROOT / "data/bible/race_prophets_extra.json").write_text(json.dumps(extra, indent=1))
    print(f"{len(per_book)} books, {len(verses)} verses, {len(snaps)} rows; race columns {len(shown)}")
    print("final:", [(n, run[n]) for n in sorted(PROPHETS, key=lambda n: -run[n])])
    print("other edition agrees:", run == run2, "" if run == run2 else run2)
    for x in lcs: print("lead:", x["ref"], x["leader"], x["count"])


if __name__ == "__main__":
    main()
