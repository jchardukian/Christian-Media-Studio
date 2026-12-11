#!/usr/bin/env python3
"""race004: count people's names in the New Testament of the World English Bible (27 books), Matthew -> Revelation,
verse by verse in canonical order, leaving out the name "Jesus" (he would win by far: 979).

Same rules and text as tools/race/count_names.py (race001), reused from it: whole words, case-sensitive,
possessive-aware, no hyphen compounds, grouped by the NAME as written ("John" = the Baptist + the apostle + John Mark;
"Simon" = Simon Peter + the other Simons). Different names for one person stay separate (Simon/Peter/Cephas,
Saul/Paul, Tabitha/Dorcas, Silas/Silvanus, Prisca/Priscilla). race001's per-name exclusions (count_names.EXCLUDE) apply.

People only, as race001: not counted are God, Lord, Christ and other titles (Caesar, Pharaoh, Rabbi), angels and
spirits (Gabriel, Michael, Satan, Beelzebul), nations, tribes and places, and the tribal names race001 also left out
(Judah, Levi, Simeon, Benjamin, Manasseh, Asher, Zebulun, Naphtali, ...).

CANDIDATES is every person's name used at least twice in the NT (a scan of every capitalised word used 2+ times in
the 27 books, each classified as a person, place, people, title, spirit or ordinary word; see
docs/research/race-nt-names-method.md). A name used once can never reach the top 10 shown on screen, because the
race starts on screen at the end of Matthew 1, when the 10th place already has 2.

Writes
  data/bible/race_ntnames_by_verse.csv   the race004 renderer input: one row per verse where a shown name's count changes,
                                         plus the last verse of every chapter; only names that are ever in the top 11
                                         after Matthew 1 (book_index = NT book number, Matthew = 1)
  data/bible/race_ntnames_by_book.csv    cumulative counts for every candidate at the end of each of the 27 books
  data/bible/race_ntnames_extra.json     final counts, per-book counts, lead changes, tie order, Peter/Paul notes

usage: python3 tools/race/count_nt_names.py [--vpl .cache/eng-web/eng-web_vpl.txt]
"""
import argparse, csv, json
from collections import OrderedDict
import count_names as C

ROOT = C.ROOT
NT = C.BOOKS[C.NT_START:]

CANDIDATES = [
    # the Gospels
    "Peter", "Simon", "Cephas", "John", "James", "Andrew", "Philip", "Thomas", "Matthew", "Bartholomew", "Thaddaeus",
    "Nathanael", "Judas", "Matthias", "Mary", "Joseph", "Elizabeth", "Zacharias", "Zachariah", "Herod", "Herodias",
    "Pilate", "Caiaphas", "Annas", "Barabbas", "Lazarus", "Martha", "Nicodemus", "Zacchaeus", "Jairus", "Zebedee",
    "Alphaeus", "Joses", "Salome", "Joanna", "Rufus", "Alexander", "Theophilus",
    # Acts and the letters
    "Paul", "Saul", "Barnabas", "Silas", "Silvanus", "Timothy", "Titus", "Stephen", "Apollos", "Aquila", "Priscilla",
    "Prisca", "Cornelius", "Ananias", "Agrippa", "Festus", "Felix", "Bernice", "Gamaliel", "Agabus", "Aeneas",
    "Tabitha", "Dorcas", "Lydia", "Lucius", "Jason", "Crispus", "Sosthenes", "Gallio", "Claudius", "Erastus",
    "Demetrius", "Gaius", "Aristarchus", "Tychicus", "Trophimus", "Lysias", "Tertullus", "Julius", "Publius",
    "Barsabbas", "Justus", "Stephanas", "Epaphras", "Epaphroditus", "Onesimus", "Archippus", "Onesiphorus",
    "Hymenaeus", "Luke", "Demas",
    # Old Testament people named in the NT
    "Adam", "Eve", "Abel", "Cain", "Enoch", "Noah", "Abraham", "Sarah", "Hagar", "Isaac", "Esau", "Jacob", "Moses",
    "Aaron", "Joshua", "Rahab", "Balaam", "Melchizedek", "Samuel", "David", "Solomon", "Elijah", "Isaiah", "Jeremiah",
    "Daniel", "Jonah",
    # the genealogies (Matthew 1, Luke 3)
    "Perez", "Hezron", "Amminadab", "Nahshon", "Salmon", "Boaz", "Obed", "Jesse", "Rehoboam", "Abijah", "Asa",
    "Jehoshaphat", "Joram", "Uzziah", "Jotham", "Ahaz", "Hezekiah", "Amon", "Josiah", "Jechoniah", "Shealtiel",
    "Zerubbabel", "Abiud", "Eliakim", "Azor", "Zadok", "Achim", "Eliud", "Eleazar", "Matthan", "Matthat", "Melchi",
    "Mattathias", "Cainan",
]
NOT_COUNTED = {
    "Jesus": "left out of the race on purpose (979: he would win by far); the video and description say so",
    "titles and divine names": "God, Lord, Christ, Father, Son, Spirit, Caesar, Pharaoh, Rabbi, Teacher, Messiah, Almighty",
    "angels and spirits": "Satan (37), Gabriel, Michael, Beelzebul",
    "tribal names (as race001)": "Judah, Levi, Simeon, Benjamin, Manasseh, Asher, Zebulun, Naphtali, Gad, Reuben, Issachar, Ephraim",
    "nations, peoples and places": "Israel, Jews, Gentiles, Pharisees, Jerusalem, Galilee, Judea, Egypt, Haran (a place in Acts 7) ...",
}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--vpl", default=str(ROOT / ".cache/eng-web/eng-web_vpl.txt")); a = ap.parse_args()
    codes = [b for b, _ in NT]; disp = dict(NT); bi = {b: i + 1 for i, b in enumerate(codes)}
    verses = [x for x in C.load(a.vpl) if x[0] in bi]
    assert len({b for b, *_ in verses}) == 27, "expected 27 NT books"
    names = CANDIDATES; assert len(set(names)) == len(names)
    rx = {n: C.name_re(n) for n in names}
    cnt = lambda n, b, c, v, t: C.count_verse(n, rx[n], b, c, v, t)
    per_book = OrderedDict((b, {n: 0 for n in names}) for b in codes); refs = {n: [] for n in names}
    last_of_chap = {}
    for i, (b, c, v, t) in enumerate(verses): last_of_chap[(b, c)] = i
    run = {n: 0 for n in names}; first = {}; snaps = []; leader = None; lead_changes = []
    for i, (b, c, v, t) in enumerate(verses):
        ch = False
        for n in names:
            k = cnt(n, b, c, v, t)
            if k: run[n] += k; per_book[b][n] += k; refs[n].append([f"{b} {c}:{v}", k]); first.setdefault(n, i); ch = True
        m = max(run.values())
        if m and (leader is None or run[leader] < m):
            new = min((n for n in names if run[n] == m), key=lambda n: first[n])
            lead_changes.append({"ref": f"{b} {c}:{v}", "leader": new, "count": m}); leader = new
        if ch or last_of_chap[(b, c)] == i: snaps.append((b, c, v, dict(run)))
    final = dict(run)
    tie_order = sorted(first, key=lambda n: first[n])              # on a tie, the name used first ranks higher
    tk = {n: k for k, n in enumerate(tie_order)}
    shown = set(); start = next(k for k, s in enumerate(snaps) if s[0] == "MAT" and s[1] == 2) - 1   # end of Matthew 1
    for _, _, _, r in snaps[start:]:
        shown.update(sorted([n for n in names if r[n] > 0], key=lambda n: (-r[n], tk[n]))[:11])
    shown = sorted(shown, key=lambda n: (-final[n], tk[n]))
    out = ROOT / "data/bible"
    with open(out / "race_ntnames_by_verse.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["step", "ref", "book_code", "book", "chapter", "verse", "testament", "book_index"] + shown)
        w.writerow([0, "", "", "Start", 0, 0, "NT", 0] + [0] * len(shown))
        for k, (b, c, v, r) in enumerate(snaps):
            w.writerow([k + 1, f"{b} {c}:{v}", b, disp[b], c, v, "NT", bi[b]] + [r[n] for n in shown])
    with open(out / "race_ntnames_by_book.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["step", "book_code", "book", "testament", "book_index"] + names)
        cum = {n: 0 for n in names}; w.writerow([0, "", "Start", "NT", 0] + [0] * len(names))
        for b in codes:
            for n in names: cum[n] += per_book[b][n]
            w.writerow([bi[b], b, disp[b], "NT", bi[b]] + [cum[n] for n in names])
    top = sorted(names, key=lambda n: (-final[n], tk.get(n, 999)))
    # Peter vs Paul, verse by verse, from Acts on (for the narration)
    duel = []; rp = ru = 0
    for b, c, v, t in verses:
        dp, du = cnt("Peter", b, c, v, t), cnt("Paul", b, c, v, t)
        rp += dp; ru += du
        if (dp or du) and bi[b] >= 5 and (ru >= rp - 2): duel.append([f"{b} {c}:{v}", rp, ru])
    extra = {
        "source": "World English Bible (public domain), eng-web_vpl.txt, New Testament (27 books)",
        "verses_counted": len(verses), "chapters": len(last_of_chap), "candidates": len(names),
        "jesus_not_raced": None,
        "final": {n: final[n] for n in top if final[n]}, "not_counted": NOT_COUNTED,
        "lead_changes_verse_level": lead_changes, "race_columns": shown, "tie_order": [n for n in tie_order if n in shown],
        "verse_rows": len(snaps), "start_row_end_of_matthew_1": start + 1,
        "peter_paul_close": duel,
        "per_book": {b: {n: v for n, v in per_book[b].items() if v} for b in codes},
        "refs": {n: refs[n] for n in top[:12] + ["Saul", "Cephas"]},
    }
    rxj = C.name_re("Jesus"); extra["jesus_not_raced"] = sum(C.count_verse("Jesus", rxj, *x) for x in verses)
    (out / "race_ntnames_extra.json").write_text(json.dumps(extra, indent=1, ensure_ascii=False))
    print(f"{len(verses)} verses, {len(last_of_chap)} chapters, {len(names)} names; Jesus (not raced) {extra['jesus_not_raced']}")
    for i, n in enumerate(top[:16], 1): print(f"{i:2} {n:12} {final[n]}")
    print("lead changes:", [(x["ref"], x["leader"], x["count"]) for x in lead_changes])
    print("race columns", len(shown), shown, "rows", len(snaps))
    print("Peter/Paul close:", duel[-8:])


if __name__ == "__main__":
    main()
