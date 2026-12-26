# race006 method: Israel's two censuses (Numbers 1 and Numbers 26)

Short: `episodes/race006` ("Which tribe lost 37,100 men?"). Data: `data/bible/race_census.csv` / `.json`, built and
checked by `python3 tools/race/census.py` (ALL PASS, 2026-12-13).

## Source and what is counted
- Text: World English Bible (WEB), `.cache/eng-web/eng-web_vpl.txt`; the same parse is run on the second WEB edition
  (`data/bible/engwebp_vpl.txt`) and both agree.
- The value for each tribe is the number its own verse states, spelled out in words in the WEB, parsed to digits:
  - first count (Sinai, Numbers 1): 1:21, 1:23, 1:25, 1:27, 1:29, 1:31, 1:33, 1:35, 1:37, 1:39, 1:41, 1:43;
  - second count (plains of Moab, Numbers 26): 26:7, 26:14, 26:18, 26:22, 26:25, 26:27, 26:34, 26:37, 26:41, 26:43,
    26:47, 26:50.
- Who was counted: men twenty years old and upward who were able to go out to war (Num 1:3; 26:2). Levi was not
  counted (Num 1:47-49; 26:62); Joseph's tribe is counted as Ephraim and Manasseh. On screen: "FIGHTING MEN, 20 AND OLDER"
  and the footnote "Levi not counted (Numbers 1:47) · Joseph's tribe = Ephraim + Manasseh".
- Checks: the twelve parsed values sum to the totals the text itself gives: 603,550 (Num 1:46) and 601,730 (Num 26:51).
  PASS on both editions.

## Claims in the script, each checked by census.py
| claim | numbers |
|---|---|
| one tribe lost 37,100 fighting men | Simeon 59,300 (1:23) -> 22,200 (26:14); the largest drop of any tribe |
| in the first count Judah led, with 74,600 | 1:27; Judah first in both counts (76,500 at 26:22) |
| Simeon was third, with 59,300 | behind Judah 74,600 and Dan 62,700 |
| Reuben dropped a little | 46,500 -> 43,730 (-2,770) |
| from third place to last | Simeon 22,200 is the lowest of the twelve in Numbers 26 |
| just before this count, 24,000 died in a plague | Num 25:9 (the census follows "after the plague", 26:1). The script says "The Bible doesn't say why" and makes no causal claim. |
| Manasseh, last in the first count, grew by 20,500 | 32,200 (1:35, lowest) -> 52,700 (26:34); the largest gain |
| final count: Judah still first, Simeon last | 76,500 / 22,200 |
| no man of the first count left except Caleb and Joshua | Num 26:65, quoted word for word (scripture.py: OK) |

All changes: Simeon -37,100, Ephraim -8,000, Naphtali -8,000, Gad -5,150, Reuben -2,770, Dan +1,700, Judah +1,900,
Zebulun +3,100, Issachar +9,900, Benjamin +10,200, Asher +11,900, Manasseh +20,500.

## How the chart moves
24 rows: each tribe's bar appears when its verse is read (Numbers 1, then Numbers 26 replaces each value in the order the
chapter gives them). Numbers on screen are the values the verses state; movement between rows is animation. Emblems are
tribal banners drawn in code (`tools/race/tribe_banners.py`, after the "standards" of Num 2:2); colours are design
choices, not a claim about the historical standards.
