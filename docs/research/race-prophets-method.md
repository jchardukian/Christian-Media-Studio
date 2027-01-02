# race009 method: Old Testament prophets named most (Genesis to Revelation)

Short: `episodes/race009` ("The prophet whose donkey talked is named more often than Isaiah.").
Data: `data/bible/race_prophets_by_verse.csv` and `data/bible/race_prophets_extra.json`, built by
`python3 tools/race/count_prophets.py` (2026-12-14). Re-run on the second WEB edition: identical finals.

## Who counts as a prophet
- The 16 prophets with books named after them (Isaiah to Malachi), plus every Old Testament person the Bible (either
  Testament) calls a prophet or prophetess: Moses (Deut 34:10), Miriam (Exod 15:20), Balaam (2 Pet 2:16), Deborah
  (Judg 4:4), Samuel (1 Sam 3:20), Gad (1 Sam 22:5), Nathan (2 Sam 7:2), Ahijah (1 Kgs 14:2), Shemaiah (2 Chr 12:5),
  Iddo (2 Chr 13:22), Jehu son of Hanani (1 Kgs 16:7), Elijah (1 Kgs 18:36), Micaiah (1 Kgs 22:7-8), Elisha (2 Kgs 6:12),
  Oded (2 Chr 15:8), Huldah (2 Kgs 22:14), Hananiah (Jer 28:1), Noadiah (Neh 6:14). 34 people.
- Left out: Abraham (Gen 20:7), Aaron (Exod 7:1, "your prophet" = Moses' spokesman) and David (Acts 2:30), each called a
  prophet once but known first as patriarch, high priest and king (with them, David 1,139 and Aaron 352 would be 1st and
  3rd). New Testament people (John the Baptist, Anna, Agabus ...) are not in this race of the Old Testament's prophets;
  the New Testament's mentions of the Old Testament prophets do count.
- On screen: "Old Testament prophets: everyone the Bible calls a prophet(ess), + the 16 with books · World English Bible ·
  66 books" / "Each name counted only where it means that prophet · Abraham, Aaron, David left out (called a prophet once)".

## How names are counted: by person
- Whole words, case-sensitive, possessive-aware (`count_names.name_re`), WEB 66 books, verse by verse.
- A name that other people also bear counts only where it means the prophet (hand-checked verse lists in
  `count_prophets.py`; the script asserts each listed verse contains the name). Examples: Jeremiah leaves out 12 verses
  about other Jeremiahs (2 Kgs 23:31, 1 Chr 12:4 ...); Nathan counts only the prophet's 29 verses (not David's son);
  Jonah leaves out "Simon son of Jonah" (Matt 16:17, John 1:42, 21:15-17); Gad counts only the prophet (13), not the son
  of Jacob or the tribe; Jehu only Jehu son of Hanani (5), not King Jehu; Micah, Joel, Obadiah, Zechariah, Zephaniah only
  the prophet. Ezekiel's "Daniel" (Ezek 14:14, 20; 28:3) is counted as the prophet Daniel (the usual reading; some take it
  as an older Danel; it changes nothing on screen: Daniel would be 77, still 5th). No bar groups several people.

## Results (final)
Moses 857 · Samuel 143 · Jeremiah 138 · Elijah 98 · Daniel 80 · Balaam 63 · Elisha 61 · Isaiah 53 · Nathan 30 ·
Jonah 28 · Micaiah 20 · Miriam 14 · Gad 13 · Ahijah 13 · Haggai 11 · Deborah 9 · Hananiah 9 · Amos 7 · Zechariah 6 ·
Shemaiah 5 · Jehu 5 · Hosea 4 · Iddo 3 · Oded 3 · Huldah 2 · Micah 2 · Ezekiel 2 · Joel 2 · Habakkuk 2 · Obadiah 1 ·
Nahum 1 · Zephaniah 1 · Noadiah 1 · Malachi 1.

Moses leads from his first mention (Exod 2:10) to the end. Second place: Miriam (Exod 15:20), Balaam (passes her at
Num 22:20), Samuel (passes Balaam at 1 Sam 9:27) to the end. Jeremiah's closest approach to Samuel: 2 behind (138 v 140,
from Matt 27:9 until Acts 3:24).

## Claims in the script
| claim | check |
|---|---|
| The prophet whose donkey talked is named more often than Isaiah | Balaam (Num 22:28; "the prophet" 2 Pet 2:16) 63 v Isaiah 53 |
| Moses takes first place in Exodus and never gives it back | #1 from Exod 2:10 to Rev 22:21 |
| Balaam holds second through Judges, until Samuel passes him | Balaam 2nd from Num 22:20; Samuel 59 > Balaam 58 at 1 Sam 9:27 |
| Elijah climbs into third in 2 Kings, the moment Elisha picks up his mantle | 2 Kgs 2:13 "He also took up Elijah's mantle": Elijah 59 > Balaam 58 (Samuel 131) |
| Jeremiah's own book: he passes Elijah and closes in on Samuel | Jer 36:32: 68 > 67; end of Jeremiah 134 v Samuel 140 |
| In the Gospels, Matthew names Jeremiah three times; now he's two behind | Matt 2:17, 16:14, 27:9: 138 v 140 |
| Acts and Hebrews name Samuel three more times | Acts 3:24, 13:20, Heb 11:32: 143 |
| Isaiah never catches Balaam, 63 to 53 | Isaiah is first named at 2 Kgs 19:2, when Balaam already has 58; Isaiah's highest is 53; Balaam ends 63; never level |
| Final count: Moses 857, Samuel 143, Jeremiah 138 | finals above |

Every number on screen is the running count at the verse shown (verse-level rows, renderer `value_snap`).
Faces: reused from race001 (Moses, Samuel, Jeremiah, Elijah, Elisha, Balaam) and race005 (Isaiah, Jonah); the others show
the code-drawn emblem.
