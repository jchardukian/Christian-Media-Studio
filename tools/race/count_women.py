#!/usr/bin/env python3
"""race002: count women's names in the World English Bible, 66-book Protestant canon, Genesis -> Revelation.

Same rules and text as tools/race/count_names.py (race001), reused from it: whole words, case-sensitive,
possessive-aware, no hyphen compounds, grouped by the NAME as written ("Mary" = every Mary; "Tamar" = all three women
named Tamar). Different names for one woman stay separate (Sarai/Sarah, Hadassah/Esther, Prisca/Priscilla,
Tabitha/Dorcas).

Women only: where the same spelling is also a man, a place, a clan chief, a tune or a mythic monster, only the verses
where it names a woman are counted (ONLY / EXCLUDE below; reasons in docs/research/race-women-method.md). Where a verse
does not say whether the person is a woman or a man, it is left out.

Writes
  data/bible/race_women_by_book.csv      cumulative counts at the end of each of the 66 books (row 0 = start)
  data/bible/race_women_by_chapter.csv   the same per chapter (the renderer times overtakes from it)
  data/bible/race_women_by_verse.csv     the race002 renderer input: one row per verse where a shown name's count changes,
                                         plus the last verse of every chapter; only names that ever reach the top 11
  data/bible/race_women_extra.json       final counts, per-book counts, Mary by woman, exclusions, verse-level lead changes

usage: python3 tools/race/count_women.py [--vpl .cache/eng-web/eng-web_vpl.txt]
"""
import argparse, csv, json, pathlib
from collections import OrderedDict
import count_names as C

ROOT = C.ROOT
BOOKS, NT_START = C.BOOKS, C.NT_START

# every woman's name in the 66 books that we could find (a scan of all capitalised words with 12+ mentions found no
# other woman's name). Left out on purpose: goddesses (Asherah, Ashtoreth, Artemis), the allegorical sisters Oholah and
# Oholibah (Ezekiel 23), Ephrathah (mostly the place; the woman is counted under Ephrath), and names whose only
# uses do not say the person is a woman (Ahlai, Anah).
CANDIDATES = [
    # Genesis
    "Eve", "Adah", "Zillah", "Naamah", "Sarai", "Sarah", "Milcah", "Iscah", "Hagar", "Reumah", "Keturah", "Rebekah",
    "Judith", "Basemath", "Mahalath", "Rachel", "Leah", "Bilhah", "Zilpah", "Dinah", "Deborah", "Oholibamah", "Timna",
    "Tamar", "Shua", "Asenath", "Serah", "Mehetabel", "Matred",
    # Exodus - Judges
    "Shiphrah", "Puah", "Jochebed", "Miriam", "Zipporah", "Elisheba", "Shelomith", "Cozbi", "Mahlah", "Noah", "Hoglah",
    "Tirzah", "Rahab", "Achsah", "Jael", "Delilah",
    # Ruth - Kings
    "Naomi", "Orpah", "Ruth", "Hannah", "Peninnah", "Ahinoam", "Michal", "Merab", "Abigail", "Zeruiah", "Maacah", "Haggith",
    "Abital", "Eglah", "Rizpah", "Bathsheba", "Abishag", "Tahpenes", "Taphath", "Jezebel", "Athaliah", "Jehosheba",
    "Zibiah", "Jehoaddin", "Jecoliah", "Jerusha", "Abijah", "Hephzibah", "Meshullemeth", "Jedidah", "Huldah", "Hamutal",
    "Zebidah", "Nehushta", "Azubah",
    # Chronicles - Malachi
    "Jerioth", "Ephrath", "Ephah", "Atarah", "Abihail", "Helah", "Naarah", "Hazzelelponi", "Bithiah", "Hammolecheth",
    "Sheerah", "Hushim", "Baara", "Hodesh", "Zeruah", "Bathshua", "Jehoshabeath", "Jehoaddan", "Noadiah", "Esther",
    "Hadassah", "Vashti", "Zeresh", "Jemimah", "Keziah", "Gomer", "Lo-Ruhamah",
    # New Testament
    "Mary", "Elizabeth", "Anna", "Martha", "Joanna", "Susanna", "Salome", "Herodias", "Sapphira", "Candace", "Tabitha",
    "Dorcas", "Lydia", "Rhoda", "Damaris", "Priscilla", "Prisca", "Drusilla", "Bernice", "Phoebe", "Junia", "Tryphaena",
    "Tryphosa", "Persis", "Julia", "Chloe", "Euodia", "Syntyche", "Eunice", "Lois", "Claudia", "Apphia",
]

# ONLY: count just these verses (the name also belongs to men or places). EXCLUDE: count every verse except these.
ONLY = {
    "Maacah": {"refs": {"2SA 3:3", "1KI 15:2", "1KI 15:10", "1KI 15:13", "1CH 2:48", "1CH 3:2", "1CH 7:15", "1CH 7:16",
                        "1CH 8:29", "1CH 9:35", "2CH 11:20", "2CH 11:21", "2CH 11:22", "2CH 15:16"},
               "why": "also a kingdom (2 Sam 10:6, 8; 1 Chr 19:7), part of the town name Abel Beth Maacah, and a man (Achish son of Maacah, 1 Kgs 2:39); "
                      "Gen 22:24, 1 Chr 11:43 and 27:16 do not say whether this Maacah is a woman, so they are left out"},
    "Noah": {"refs": {"NUM 26:33", "NUM 27:1", "NUM 36:11", "JOS 17:3"}, "why": "only Noah the daughter of Zelophehad; Noah of the flood is a man"},
    "Tirzah": {"refs": {"NUM 26:33", "NUM 27:1", "NUM 36:11", "JOS 17:3"}, "why": "only Tirzah the daughter of Zelophehad; elsewhere Tirzah is the city"},
    "Abijah": {"refs": {"1CH 2:24", "2CH 29:1"}, "why": "only Hezron's wife and Hezekiah's mother; the other Abijahs are men"},
    "Timna": {"refs": {"GEN 36:12", "GEN 36:22", "1CH 1:39"}, "why": "Eliphaz's concubine and Lotan's sister; 'chief Timna' and the son of Eliphaz (1 Chr 1:36) are left out"},
    "Shua": {"refs": {"1CH 7:32"}, "why": "only Shua the sister of Japhlet; Shua in Gen 38 and 1 Chr 2:3 is a Canaanite man"},
    "Hushim": {"refs": {"1CH 8:8", "1CH 8:11"}, "why": "only Shaharaim's wife; Hushim in Gen 46:23 and 1 Chr 7:12 is a man"},
    "Abihail": {"refs": {"1CH 2:29", "2CH 11:18"}, "why": "only Abishur's wife and Eliab's daughter; Esther's father and two others are men"},
    "Shelomith": {"refs": {"LEV 24:11", "1CH 3:19"}, "why": "only the two women; men in 1 Chr 23:18 and Ezra 8:10; 2 Chr 11:20 does not say"},
    "Ephah": {"refs": {"1CH 2:46"}, "why": "only Caleb's concubine; elsewhere a man or the Midianite tribe"},
    "Gomer": {"refs": {"HOS 1:3"}, "why": "only Hosea's wife; Gomer son of Japheth is a man and a people"},
    "Ephrath": {"refs": {"1CH 2:19"}, "why": "only Caleb's wife; elsewhere Ephrath is Bethlehem"},
    "Puah": {"refs": {"EXO 1:15"}, "why": "only the midwife; Puah in Judg 10:1 and 1 Chr 7:1 is a man"},
}
EXCLUDE = {
    "Tamar": {"refs": {"GEN 14:7", "JDG 20:33", "1KI 9:18", "2CH 20:2", "EZE 47:19", "EZE 48:28"},
              "why": "places (Hazazon Tamar, Baal Tamar, Tamar in the wilderness, the border town in Ezekiel)"},
    "Rahab": {"refs": {"JOB 9:13", "JOB 26:12", "PSA 87:4", "PSA 89:10", "ISA 30:7", "ISA 51:9"},
              "why": "the sea monster / poetic name for Egypt, not Rahab of Jericho"},
    "Athaliah": {"refs": {"1CH 8:26", "EZR 8:7"}, "why": "two men named Athaliah"},
    "Miriam": {"refs": {"1CH 4:17"}, "why": "a child of Mered's wife; the verse does not say whether a son or a daughter"},
    "Oholibamah": {"refs": {"GEN 36:41", "1CH 1:52"}, "why": "'chief Oholibamah', a clan chief"},
    "Naamah": {"refs": {"JOS 15:41"}, "why": "a town of Judah"},
    "Mahalath": {"refs": {"PSA 53:1"}, "why": "the name of a tune in a psalm heading"},
    "Bilhah": {"refs": {"1CH 4:29"}, "why": "a town of Simeon"},
    "Naarah": {"refs": {"JOS 16:7"}, "why": "a town on Ephraim's border"},
    "Hoglah": {"refs": {"JOS 15:6", "JOS 18:19", "JOS 18:21"}, "why": "the town Beth Hoglah"},
    "Mahlah": {"refs": {"1CH 7:18"}, "why": "a child of Hammolecheth; the verse does not say whether a son or a daughter"},
    "Mehetabel": {"refs": {"NEH 6:10"}, "why": "an ancestor of Shemaiah; not said to be a woman"},
    "Hephzibah": {"refs": {"ISA 62:4"}, "why": "a new name for the land, not the queen mother"},
    "Noadiah": {"refs": {"EZR 8:33"}, "why": "a Levite man; the prophetess is Neh 6:14"},
}

# Mary, woman by woman (for the "every Mary together" line)
MARY = {
    "Mary the mother of Jesus": ["MAT 1:16", "MAT 1:18", "MAT 1:20", "MAT 2:11", "MAT 13:55", "MAR 6:3", "LUK 1:27", "LUK 1:30", "LUK 1:34",
                                 "LUK 1:38", "LUK 1:39", "LUK 1:41", "LUK 1:46", "LUK 1:56", "LUK 2:5", "LUK 2:16", "LUK 2:19", "LUK 2:34", "ACT 1:14"],
    "Mary Magdalene": ["MAT 27:56", "MAT 27:61", "MAT 28:1", "MAR 15:40", "MAR 15:47", "MAR 16:1", "MAR 16:9", "LUK 8:2", "LUK 24:10",
                       "JOH 19:25", "JOH 20:1", "JOH 20:11", "JOH 20:16", "JOH 20:18"],
    "Mary the mother of James and Joses ('the other Mary')": ["MAT 27:56", "MAT 27:61", "MAT 28:1", "MAR 15:40", "MAR 15:47", "MAR 16:1", "LUK 24:10"],
    "Mary of Bethany, sister of Martha": ["LUK 10:39", "LUK 10:42", "JOH 11:1", "JOH 11:2", "JOH 11:19", "JOH 11:20", "JOH 11:28", "JOH 11:31",
                                          "JOH 11:32", "JOH 11:45", "JOH 12:3"],
    "Mary the wife of Clopas (perhaps the same as the mother of James)": ["JOH 19:25"],
    "Mary the mother of John Mark": ["ACT 12:12"],
    "Mary in Rome": ["ROM 16:6"],
}


def counter(name):
    rx = C.name_re(name); only = ONLY.get(name, {}).get("refs"); excl = EXCLUDE.get(name, {}).get("refs", set())
    def f(b, c, v, t):
        ref = f"{b} {c}:{v}"
        if (only is not None and ref not in only) or ref in excl: return 0
        return len(rx.findall(t))
    return f


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--vpl", default=str(ROOT / ".cache/eng-web/eng-web_vpl.txt"))
    a = ap.parse_args()
    verses = C.load(a.vpl)
    assert len({b for b, *_ in verses}) == 66, "expected 66 books"
    names = CANDIDATES
    cnt = {n: counter(n) for n in names}
    per_book = OrderedDict((b, {n: 0 for n in names}) for b, _ in BOOKS)
    per_chap = OrderedDict(); refs = {n: [] for n in names}
    for b, c, v, t in verses:
        pc = per_chap.setdefault((b, c), {n: 0 for n in names})
        for n in names:
            k = cnt[n](b, c, v, t)
            if k: per_book[b][n] += k; pc[n] += k; refs[n].append([f"{b} {c}:{v}", k])
    for n, o in ONLY.items():   # every listed verse must really contain the name
        assert {r for r, _ in refs[n]} == o["refs"], n
    out = ROOT / "data/bible"; disp = dict(BOOKS)

    def write(path, rows):
        with open(path, "w", newline="") as f:
            w = csv.writer(f); w.writerow(["step", "book_code", "book", "chapter", "testament", "book_index"] + names)
            for r in rows: w.writerow(r)

    cum = {n: 0 for n in names}; rows = [[0, "", "Start", 0, "OT", 0] + [0] * len(names)]
    for i, (b, _) in enumerate(BOOKS):
        for n in names: cum[n] += per_book[b][n]
        rows.append([i + 1, b, disp[b], "", "OT" if i < NT_START else "NT", i + 1] + [cum[n] for n in names])
    write(out / "race_women_by_book.csv", rows)
    cum = {n: 0 for n in names}; rows = [[0, "", "Start", 0, "OT", 0] + [0] * len(names)]
    bi = {b: i for i, (b, _) in enumerate(BOOKS)}
    for k, ((b, c), x) in enumerate(per_chap.items()):
        for n in names: cum[n] += x[n]
        rows.append([k + 1, b, disp[b], c, "OT" if bi[b] < NT_START else "NT", bi[b] + 1] + [cum[n] for n in names])
    write(out / "race_women_by_chapter.csv", rows)
    final = dict(cum); top = sorted(names, key=lambda n: -final[n])
    # verse-level leader (ties keep the earlier leader) and verse-level overtakes among the top names
    run = {n: 0 for n in names}; leader, lead_changes = None, []
    for b, c, v, t in verses:
        for n in names: run[n] += cnt[n](b, c, v, t)
        m = max(run.values())
        if m and (leader is None or run[leader] < m):
            new = next(n for n in names if run[n] == m)
            lead_changes.append({"ref": f"{b} {c}:{v}", "leader": new, "count": m, "tied_with": [n for n in names if run[n] == m and n != new]})
            leader = new
    # verse-level race table (every value on screen is a real cumulative count at a real verse)
    first = {}
    run = {n: 0 for n in names}; snaps = []
    last_of_chap = {}
    for i, (b, c, v, t) in enumerate(verses): last_of_chap[(b, c)] = i
    for i, (b, c, v, t) in enumerate(verses):
        ch = False
        for n in names:
            k = cnt[n](b, c, v, t)
            if k: run[n] += k; ch = True; first.setdefault(n, i)
        if ch or last_of_chap[(b, c)] == i: snaps.append((b, c, v, dict(run)))
    tie_order = sorted(first, key=lambda n: first[n])          # on a tie, the woman named first ranks higher
    tk = {n: k for k, n in enumerate(tie_order)}
    shown = set()
    for *_, r in snaps:
        top11 = sorted([n for n in names if r[n] > 0], key=lambda n: (-r[n], tk[n]))[:11]
        shown.update(top11)
    shown = sorted(shown, key=lambda n: (-final[n], tk[n]))
    with open(out / "race_women_by_verse.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["step", "ref", "book_code", "book", "chapter", "verse", "testament", "book_index"] + shown)
        w.writerow([0, "", "", "Start", 0, 0, "OT", 0] + [0] * len(shown))
        for k, (b, c, v, r) in enumerate(snaps):
            w.writerow([k + 1, f"{b} {c}:{v}", b, disp[b], c, v, "OT" if bi[b] < NT_START else "NT", bi[b] + 1] + [r[n] for n in shown])
    mary_total = sum(len(v) for v in MARY.values())
    extra = {
        "source": "World English Bible (public domain), eng-web_vpl.txt, 66-book Protestant canon",
        "verses_counted": len(verses), "chapters": len(per_chap), "candidates": len(names),
        "final": {n: final[n] for n in top if final[n]},
        "person_level_notes": {"Sarah + Sarai": final["Sarah"] + final["Sarai"], "Esther + Hadassah": final["Esther"] + final["Hadassah"],
                               "Priscilla + Prisca": final["Priscilla"] + final["Prisca"], "Tabitha + Dorcas": final["Tabitha"] + final["Dorcas"],
                               "Bathsheba + Bathshua": final["Bathsheba"] + final["Bathshua"]},
        "mary_by_woman": {k: len(v) for k, v in MARY.items()},
        "mary_check": f"{mary_total} name mentions over 7 descriptions (verses naming two Marys count once per Mary)",
        "lead_changes_verse_level": lead_changes,
        "race_columns": shown, "tie_order": [n for n in tie_order if n in shown], "verse_rows": len(snaps),
        "per_book": {b: {n: v for n, v in per_book[b].items() if v} for b in per_book},
        "only": {k: v["why"] for k, v in ONLY.items()}, "exclude": {k: v["why"] for k, v in EXCLUDE.items()},
        "refs": {n: refs[n] for n in top[:12]},
    }
    (out / "race_women_extra.json").write_text(json.dumps(extra, indent=1, ensure_ascii=False))
    print(f"{len(verses)} verses, {len(per_chap)} chapters, {len(names)} names")
    for i, n in enumerate(top[:20], 1): print(f"{i:2} {n:12} {final[n]}")
    print("lead changes:", [(x["ref"], x["leader"], x["count"], x["tied_with"]) for x in lead_changes])
    print("race columns", len(shown), shown, "rows", len(snaps))
    print("person level:", extra["person_level_notes"], "mary:", extra["mary_by_woman"], mary_total)


if __name__ == "__main__":
    main()
