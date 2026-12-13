# race007 method: the Bible's number words (two to twelve, and forty)

Short: `episodes/race007` ("Where does seven finish?"). Data: `data/bible/race_numbers_by_verse.csv` and
`data/bible/race_numbers_extra.json`, built by `python3 tools/race/count_numbers.py` (2026-12-13).

## Exact text and words counted
- World English Bible (WEB), 66 books, 31,103 verses (`.cache/eng-web/eng-web_vpl.txt`), Genesis to Revelation in
  canonical order, verse by verse. Re-run on the second WEB edition (`data/bible/engwebp_vpl.txt`): identical finals.
- Words counted: TWO, THREE, FOUR, FIVE, SIX, SEVEN, EIGHT, NINE, TEN, ELEVEN, TWELVE and FORTY. These twelve only.
  It is not a count of every number word in the Bible.
- Whole words, any capitalisation. A hyphen separates words, so "twenty-seven" counts one SEVEN and "seven hundred"
  counts one SEVEN (the word is written there). Every use counts, whatever is being counted.
- Not counted: ordinals (seventh, twelfth), other words built on the number (seventy, sevenfold, fortieth), and other
  number words (twenty, hundred, thousand ...).
- On screen (2026-12-13 revision) the footnote also says "compounds count: “twenty-seven” adds a seven".
- ONE is left out and the Short says so on screen ("“one” left out (mostly “no one”, “the one who”)"): in English it is
  mostly a pronoun, so its count (2,581 whole-word uses) does not measure the number. With ONE included the claim still
  holds: seven would be fourth, not second.

## Results (final)
Two 842 · Three 492 · Seven 466 · Five 346 · Four 321 · Ten 225 · Six 203 · Twelve 189 · Forty 160 · Eight 83 ·
Nine 48 · Eleven 24.

Lead changes (verse level): Gen 1:16 Two, 5:7 Seven, 5:13 Eight, 5:30 Five, 7:3 Seven (the flood), 11:23 Two,
41:27 Seven (Pharaoh's dream), Exod 25:19 Two (the cherubim; Two leads from here to the end).
Three vs Seven: tied 262-262 at 1 Chr 23:8; Three ahead from 1 Chr 23:9 (263-262, Two 492 first) and never behind again.
Revelation: Seven 411 -> 466 (+55); final gap to Three 26.

## Claims in the script
| claim | check |
|---|---|
| of these twelve number words, seven doesn't even finish second | 466, third behind Two 842 and Three 492 (of the twelve words counted) |
| seven takes first place at the flood and again in Pharaoh's dream | lead changes at Gen 7:3 and Gen 41:27 |
| Exodus, the tabernacle: two takes first place and never gives it back | Exod 25:19, leader to Rev 22:21 |
| by First Chronicles, three passes seven for second place | 1 Chr 23:9 |
| seven gains 55 in one book and still ends 26 short | Revelation +55; 492 - 466 = 26 |
| final count: two 842, three 492, seven 466 | finals above |

Numbers on screen are the real running count at the verse shown; movement between counted verses is animation. A word
count, not a claim about which number matters most. Emblems: numerals drawn in code (`numeral:` emblem in race.py).
