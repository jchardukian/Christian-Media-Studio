# race008 method: mountains named most (Genesis to Revelation)

Short: `episodes/race008` ("Mount Sinai leads this race for twenty-three books. And it still doesn't win.").
Data: `data/bible/race_mountains_by_verse.csv` and `data/bible/race_mountains_extra.json`, built by
`python3 tools/race/count_mountains.py` (2026-12-14). Re-run on the second WEB edition (`data/bible/engwebp_vpl.txt`):
identical finals.

## Rule: counted only where the verse calls it a mountain
- World English Bible (WEB), 66 books, 31,103 verses, canonical order, verse by verse.
- A name counts only with a mountain word naming it in the same phrase:
  1. "Mount X" / "the Mount of X" (Mount Sinai, Mount Zion, the Mount of Olives);
  2. "the mountain(s) of X", including "the mountain of the daughter of Zion" (Isaiah 10:32, 16:1; Lamentations 5:18 is
     "the mountain of Zion");
  3. apposition, a fixed hand-checked list of 8: Exodus 3:1 "God's mountain, to Horeb"; Deuteronomy 4:48 "Mount Siyon
     (also called Hermon)" (counted as Hermon); 1 Kings 19:8 "Horeb, God's Mountain"; Jeremiah 46:18 "Tabor among the
     mountains"; Joel 3:17 "Zion, my holy mountain"; Luke 19:29, 21:37, Acts 1:12 "the mountain (that is) called Olivet".
- Not counted: the bare name with no mountain word, so **Zion the city** ("daughter of Zion", "in Zion") and "the
  wilderness of Sinai" do not count; "hill(s) of X" (a different word; it would add 3 to Zion: Psalms 2:6, 133:3, Micah
  4:8, and change nothing at the top); "the mountain of God / of the LORD" (a description, not a name).
- Candidates: every name the WEB writes as "Mount X" or "the Mount of X" at least once (a full scan: 27 names). Lands
  that are only ever "the mountains of X" (Israel, Ararat, Bashan, Samaria, Esau, Abarim) are not candidates.
- Aliases: Horeb and Sinai stay separate, as the text names them (many readers take them as one mountain; added together
  they would tie Zion 24-24, so the hook "it still doesn't win" holds either way; the on-screen footnote says so).
  "Olivet" (Greek *Elaion*, "olive grove") is the Mount of Olives and counts under it (3 of its 15).
- On screen: "Counted only where the verse calls it a mountain: “Mount Zion”, “the mountain of Zion” · World English
  Bible · 66 books" / "Zion the city not counted · “Olivet” counts as Olives · Horeb its own bar (3; with Sinai: 24, a tie)".

## Results (final)
Zion 24 · Sinai 21 · Olives 15 · Seir 14 · Hor 12 · Hermon 8 · Gilboa 6 · Ebal 5 · Gilead 5 · Gerizim 4 · Carmel 4 ·
Tabor 4 · Horeb 3 · Nebo 2 · Paran 2 · Shepher 2 · Halak 2 · ten more with 1 (Moriah, Ephron, Jearim, Baalah, Heres,
Lebanon, Zalmon, Bethel, Zemaraim, Perazim).

Lead changes (verse level): Gen 14:6 Seir; Gen 31:23 Gilead; Exod 19:23 Sinai (4 v 3); Joel 2:32 Zion (18 v 17), Zion
to the end. Sinai is strictly ahead at the end of 23 books in a row (Exodus to Jeremiah: from Exod 19:23 to Lam 4:22);
from Lam 5:18 to Joel 2:31 it is tied with Zion 17-17 (Lamentations, Ezekiel, Daniel, Hosea), so the script says 23, not 27.

## Claims in the script
| claim | check |
|---|---|
| Mount Sinai leads this race for 23 books, and it still doesn't win | strictly ahead at the end of Exodus ... Jeremiah (books 2-24), then tied; final Zion 24, Sinai 21 (with Horeb 24-24) |
| Mount Hor, where Aaron died, climbs to second | Num 33:38; Hor 4 > Gilead 3 at Num 20:27, second to the end of Deuteronomy (12) |
| Through Joshua, Kings and Chronicles, Sinai stays on top | Sinai #1 from Exod 19:23 to Joel 2:31 |
| Psalms and Isaiah keep naming Mount Zion; by Isaiah 37 it's one behind | Zion 1 (2 Kgs 19:31) -> 6 (Psalms) -> 16 (Isa 37:32); Sinai 17 |
| In Lamentations they're tied, 17 each | Lam 5:18 "the mountain of Zion": 17-17 |
| Joel: "in Mount Zion and in Jerusalem there will be those who escape"; Zion takes first place | Joel 2:32 (verbatim, engwebp); 18-17 |
| The Mount of Olives' last mention, after Jesus ascends, puts it third | Acts 1:9 ascension, 1:12 "the mountain called Olivet": Olives 15 > Seir 14 |
| Sinai fights back in Acts and Galatians, to within one | Acts 7:30, 7:38, Gal 4:24, 4:25: Sinai 21, Zion 22 |
| Hebrews: "you have come to Mount Zion" | Heb 12:22 (verbatim); Rev 14:1 makes 24 |
| Final count: Zion 24, Sinai 21, the Mount of Olives 15 | finals above |

Every number on screen is the running count at the verse shown (verse-level rows, renderer `value_snap`); movement
between verses is animation. A count of mentions, not a ranking of importance. Emblems: gold mountains drawn in code
(`tools/race/mountain_emblems.py`); their outlines are a design choice, not the real mountains' shapes.

Subtitle verses: Zion Joel 3:17 · Sinai Lev 26:46 · Olives Zech 14:4 · Seir Gen 36:8 · Hor Num 33:38 · Hermon Deut 3:8 ·
Gilboa 1 Sam 31:8 · Ebal and Gerizim Deut 11:29 · Gilead Gen 31:23 · Carmel 1 Kgs 18:19 · Tabor Judg 4:6 · Horeb Exod 3:1 ·
Nebo Deut 34:1 · Paran Deut 33:2 · Shepher Num 33:23 · Halak Josh 11:17.
