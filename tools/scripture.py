"""Exact scripture lookup + verification against the local public-domain
World English Bible (engwebp edition, eBible.org, uses "the LORD").

Script text marks quotations as:
    [[MAT 18:22]]                 -> full verse(s) inserted verbatim
    [[MAT 18:21-22]]              -> verse range inserted verbatim
    [[ROM 12:18|as much as it is up to you]]  -> excerpt; must be an exact
                                     substring of the cited verse(s)
Run `python3 tools/scripture.py episodes/ep001/script.json` to verify.
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
BIBLE = ROOT / "data/bible/engwebp_vpl.txt"
BOOK_NAMES = {
    "GEN": "Genesis", "MAT": "Matthew", "MAR": "Mark", "2CO": "2 Corinthians", "LUK": "Luke", "JOH": "John", "ACT": "Acts",
    "ROM": "Romans", "EPH": "Ephesians", "COL": "Colossians", "PHI": "Philippians", "1PE": "1 Peter", "2PE": "2 Peter",
    "HEB": "Hebrews", "PSA": "Psalm", "PRO": "Proverbs", "ISA": "Isaiah", "JAM": "James", "JUD": "Jude", "GAL": "Galatians", "JER": "Jeremiah", "LAM": "Lamentations", "1JO": "1 John", "1CO": "1 Corinthians", "REV": "Revelation",
    "DEU": "Deuteronomy", "EXO": "Exodus", "NUM": "Numbers", "1SA": "1 Samuel", "1KI": "1 Kings", "2KI": "2 Kings", "2CH": "2 Chronicles", "MAL": "Malachi", "1TH": "1 Thessalonians", "1TI": "1 Timothy",
}
_verses = None


def verses():
    global _verses
    if _verses is None:
        _verses = {}
        for line in BIBLE.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^(\w{3}) (\d+):(\d+) (.*)$", line)
            if m:
                _verses[(m[1], int(m[2]), int(m[3]))] = m[4].strip()
    return _verses


def parse_ref(ref):
    m = re.match(r"^(\w{3}) (\d+):(\d+)(?:-(\d+))?$", ref.strip())
    if not m:
        raise ValueError(f"bad reference {ref!r}")
    b, c, v1 = m[1], int(m[2]), int(m[3])
    v2 = int(m[4]) if m[4] else v1
    return b, c, v1, v2


def lookup(ref):
    b, c, v1, v2 = parse_ref(ref)
    out = []
    for v in range(v1, v2 + 1):
        key = (b, c, v)
        if key not in verses():
            raise KeyError(f"{ref}: verse {b} {c}:{v} not found in local WEB text")
        out.append(verses()[key])
    return " ".join(out)


def pretty_ref(ref):
    b, c, v1, v2 = parse_ref(ref)
    return f"{BOOK_NAMES.get(b, b)} {c}:{v1}" + (f"–{v2}" if v2 != v1 else "")


def norm(s):
    return (s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
            .replace("—", "-").replace("–", "-"))


TOKEN = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")


def resolve(text):
    """Replace scripture tokens with verified exact text. Returns (text, quotes)."""
    quotes = []

    def sub(m):
        ref, excerpt = m[1].strip(), m[2]
        full = lookup(ref)
        if excerpt:
            if norm(excerpt.strip()) not in norm(full):
                raise ValueError(f"Excerpt not found verbatim in {ref}:\n  excerpt: {excerpt}\n  verse:   {full}")
            q = excerpt.strip()
        else:
            q = full
        quotes.append({"ref": ref, "pretty": pretty_ref(ref), "text": q, "full_verse": full})
        return q

    return TOKEN.sub(sub, text), quotes


def verify_script(path):
    data = json.loads(pathlib.Path(path).read_text())
    n = 0
    for beat in data["beats"]:
        _, qs = resolve(beat["text"])
        for card in beat.get("cards", []):
            full = lookup(card["ref"])
            if norm(card["text"]) not in norm(full):
                raise ValueError(f"Card text for {card['ref']} not verbatim: {card['text']}")
            n += 1
        n += len(qs)
    print(f"OK: {n} scripture quotations verified verbatim against {BIBLE.name}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1].endswith(".json"):
        verify_script(sys.argv[1])
    else:
        for r in sys.argv[1:]:
            print(pretty_ref(r), "|", lookup(r))
