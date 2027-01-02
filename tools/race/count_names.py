#!/usr/bin/env python3
"""Count people's names in the World English Bible, 66-book Protestant canon, Genesis -> Revelation.

Rules (see docs/research/race-names-method.md):
  * whole words, case-sensitive, possessive-aware ("David's", "Jesus'" count); a name joined to another word by a
    hyphen does not count (no "Bar-Jesus"-style compounds);
  * grouped by the NAME as written ("Saul" = King Saul + Saul of Tarsus; "John" = the Baptist + the apostle + Mark ...);
  * a few per-name exclusions where the same spelling is not that person's name (EXCLUDE below);
  * nations, tribes, places, titles and divine names are not candidates (Israel, Judah, the tribal names, Pharaoh, God,
    LORD, Yahweh ...).

Writes
  data/bible/race_names_by_book.csv      cumulative counts at the end of each of the 66 books (row 0 = start, all zero)
  data/bible/race_names_by_chapter.csv   the same per chapter (used by the renderer to time overtakes inside a book)
  data/bible/race_names_extra.json       per-book (non-cumulative) counts, "Christ" counts, spot-check verse lists

usage: python3 tools/race/count_names.py [--vpl .cache/eng-web/eng-web_vpl.txt]
"""
import argparse, csv, json, pathlib, re
from collections import OrderedDict

ROOT = pathlib.Path(__file__).resolve().parents[2]

# 66-book Protestant canon in its normal order: (code in the WEB vpl file, display name, testament)
BOOKS = [
    ("GEN", "Genesis"), ("EXO", "Exodus"), ("LEV", "Leviticus"), ("NUM", "Numbers"), ("DEU", "Deuteronomy"),
    ("JOS", "Joshua"), ("JDG", "Judges"), ("RUT", "Ruth"), ("1SA", "1 Samuel"), ("2SA", "2 Samuel"),
    ("1KI", "1 Kings"), ("2KI", "2 Kings"), ("1CH", "1 Chronicles"), ("2CH", "2 Chronicles"), ("EZR", "Ezra"),
    ("NEH", "Nehemiah"), ("EST", "Esther"), ("JOB", "Job"), ("PSA", "Psalms"), ("PRO", "Proverbs"),
    ("ECC", "Ecclesiastes"), ("SOL", "Song of Songs"), ("ISA", "Isaiah"), ("JER", "Jeremiah"), ("LAM", "Lamentations"),
    ("EZE", "Ezekiel"), ("DAN", "Daniel"), ("HOS", "Hosea"), ("JOE", "Joel"), ("AMO", "Amos"), ("OBA", "Obadiah"),
    ("JON", "Jonah"), ("MIC", "Micah"), ("NAH", "Nahum"), ("HAB", "Habakkuk"), ("ZEP", "Zephaniah"), ("HAG", "Haggai"),
    ("ZEC", "Zechariah"), ("MAL", "Malachi"),
    ("MAT", "Matthew"), ("MAR", "Mark"), ("LUK", "Luke"), ("JOH", "John"), ("ACT", "Acts"), ("ROM", "Romans"),
    ("1CO", "1 Corinthians"), ("2CO", "2 Corinthians"), ("GAL", "Galatians"), ("EPH", "Ephesians"),
    ("PHI", "Philippians"), ("COL", "Colossians"), ("1TH", "1 Thessalonians"), ("2TH", "2 Thessalonians"),
    ("1TI", "1 Timothy"), ("2TI", "2 Timothy"), ("TIT", "Titus"), ("PHM", "Philemon"), ("HEB", "Hebrews"),
    ("JAM", "James"), ("1PE", "1 Peter"), ("2PE", "2 Peter"), ("1JO", "1 John"), ("2JO", "2 John"), ("3JO", "3 John"),
    ("JUD", "Jude"), ("REV", "Revelation"),
]
NT_START = 39  # index of Matthew

# ~70 candidate people's names. Left out on purpose (documented): Israel, Judah and the other tribal names (Reuben, Simeon,
# Levi, Dan, Naphtali, Gad, Asher, Issachar, Zebulun, Benjamin, Ephraim, Manasseh: mostly tribes or territories),
# nation/place names (Edom, Moab, Ammon, Egypt ...), titles (Pharaoh, Caesar), God / LORD / Yahweh / Lord.
CANDIDATES = [
    "Adam", "Eve", "Cain", "Abel", "Seth", "Enoch", "Noah", "Abraham", "Abram", "Sarah", "Sarai", "Lot", "Isaac", "Rebekah",
    "Jacob", "Esau", "Laban", "Rachel", "Leah", "Joseph", "Moses", "Aaron", "Miriam", "Joshua", "Caleb", "Eleazar", "Phinehas",
    "Balaam", "Korah", "Gideon", "Samson", "Deborah", "Ruth", "Naomi", "Boaz", "Eli", "Samuel", "Saul", "Jonathan", "David",
    "Bathsheba", "Nathan", "Solomon", "Absalom", "Joab", "Abner", "Rehoboam", "Jeroboam", "Ahab", "Jezebel", "Elijah",
    "Elisha", "Jehu", "Hezekiah", "Josiah", "Zedekiah", "Nebuchadnezzar", "Isaiah", "Jeremiah", "Ezekiel", "Daniel", "Ezra",
    "Nehemiah", "Mordecai", "Esther", "Haman", "Job", "Jonah", "Zerubbabel",
    "Jesus", "Peter", "Simon", "John", "James", "Andrew", "Philip", "Thomas", "Judas", "Matthew", "Mary", "Martha", "Lazarus",
    "Herod", "Pilate", "Paul", "Barnabas", "Silas", "Timothy", "Stephen",
]
# same spelling, not that person's name (book code, chapter:verse) or a pattern that marks a place name
EXCLUDE = {
    "Eli": {"refs": {"MAT 27:46"}, "why": "\"Eli, Eli, lima sabachthani\" is Aramaic/Hebrew for \"My God\", not the priest Eli"},
    "Abel": {"next_cap": True, "why": "\"Abel\" + another name is a place (Abel Beth Maacah, Abel Meholah, Abel Mizraim ...)"},
    "Jesus": {"prev_word": "Bar", "why": "\"Bar Jesus\" (Acts 13:6) is a different man's name (Elymas the sorcerer)"},
}
EXTRA_TERMS = ["Christ"]   # computed and reported, not a race entity

POSS = r"(?:[’']s|[’'])?"


def name_re(name):
    # whole word, case-sensitive; not glued to a hyphen or letter on either side; an optional possessive
    return re.compile(rf"(?<![\w\-]){re.escape(name)}{POSS}(?![\w\-])")


def load(vpl):
    want = {c for c, _ in BOOKS}
    verses = []  # (book, chapter, verse, text)
    for line in open(vpl, encoding="utf-8"):
        m = re.match(r"(\S+) (\d+):(\d+) (.*)", line.rstrip("\n"))
        if m and m.group(1) in want:
            verses.append((m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)))
    return verses


def count_verse(name, rx, b, c, v, text):
    ex = EXCLUDE.get(name, {})
    if f"{b} {c}:{v}" in ex.get("refs", ()):
        return 0
    n = 0
    for m in rx.finditer(text):
        after = text[m.end():]
        before = text[:m.start()]
        if ex.get("next_cap") and re.match(r"\s+[A-Z][a-z]", after):
            continue
        if ex.get("prev_word") and re.search(rf"\b{ex['prev_word']}\s+$", before):
            continue
        n += 1
    return n


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--vpl", default=str(ROOT / ".cache/eng-web/eng-web_vpl.txt"))
    a = ap.parse_args()
    verses = load(a.vpl)
    names = CANDIDATES + EXTRA_TERMS
    rx = {n: name_re(n) for n in names}
    per_book = OrderedDict((b, {n: 0 for n in names}) for b, _ in BOOKS)
    per_chap = OrderedDict()   # (book, chapter) -> counts
    refs = {n: [] for n in ["David", "Jesus", "Moses", "Christ"]}
    for b, c, v, t in verses:
        pc = per_chap.setdefault((b, c), {n: 0 for n in names})
        for n in names:
            k = count_verse(n, rx[n], b, c, v, t)
            if k:
                per_book[b][n] += k; pc[n] += k
                if n in refs: refs[n].append([f"{b} {c}:{v}", k])
    assert len({b for b, *_ in verses}) == 66, "expected 66 books"
    out = ROOT / "data/bible"; out.mkdir(parents=True, exist_ok=True)
    disp = dict(BOOKS)

    def write(path, rows):
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["step", "book_code", "book", "chapter", "testament", "book_index"] + CANDIDATES)
            for r in rows: w.writerow(r)

    # per book (cumulative)
    cum = {n: 0 for n in names}; rows = [[0, "", "Start", 0, "OT", 0] + [0] * len(CANDIDATES)]
    christ_cum = []
    for i, (b, _) in enumerate(BOOKS):
        for n in names: cum[n] += per_book[b][n]
        rows.append([i + 1, b, disp[b], "", "OT" if i < NT_START else "NT", i + 1] + [cum[n] for n in CANDIDATES])
        christ_cum.append(cum["Christ"])
    write(out / "race_names_by_book.csv", rows)
    # per chapter (cumulative)
    cum = {n: 0 for n in names}; rows = [[0, "", "Start", 0, "OT", 0] + [0] * len(CANDIDATES)]
    bi = {b: i for i, (b, _) in enumerate(BOOKS)}
    for k, ((b, c), cnt) in enumerate(per_chap.items()):
        for n in names: cum[n] += cnt[n]
        rows.append([k + 1, b, disp[b], c, "OT" if bi[b] < NT_START else "NT", bi[b] + 1] + [cum[n] for n in CANDIDATES])
    write(out / "race_names_by_chapter.csv", rows)
    final = {n: cum[n] for n in names}
    top = sorted(CANDIDATES, key=lambda n: -final[n])
    # references to Jesus by "Jesus" or "Christ", with "Jesus Christ" / "Christ Jesus" counted once (for the labelled
    # 'Jesus (incl. Christ)' bar); Bar Jesus excluded as above
    jc = 0
    pair = re.compile(r"(?<![\w\-])(?:Jesus Christ|Christ Jesus)(?:[’']s|[’'])?(?![\w\-])")
    for b, c, v, t in verses:
        n_pair = len(pair.findall(t))
        jc += count_verse("Jesus", rx["Jesus"], b, c, v, t) + count_verse("Christ", rx["Christ"], b, c, v, t) - n_pair
    extra = {
        "source": "World English Bible (public domain), eng-web_vpl.txt, 66-book Protestant canon",
        "verses_counted": len(verses), "chapters": len(per_chap),
        "final": {n: final[n] for n in top}, "christ_total": final["Christ"], "jesus_or_christ_total": jc,
        "christ_cumulative_by_book": christ_cum,
        "per_book": {b: {n: v for n, v in per_book[b].items() if v} for b in per_book},
        "exclusions": {k: v["why"] for k, v in EXCLUDE.items()},
        "refs": refs,
    }
    (out / "race_names_extra.json").write_text(json.dumps(extra, indent=1, ensure_ascii=False))
    print(f"{len(verses)} verses, {len(per_chap)} chapters")
    for i, n in enumerate(top[:20], 1): print(f"{i:2} {n:14} {final[n]}")
    print("Christ", final["Christ"], "Jesus-or-Christ (pair once)", jc)


if __name__ == "__main__":
    main()
