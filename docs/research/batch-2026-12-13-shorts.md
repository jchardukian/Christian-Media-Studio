# Shorts batch 2026-12-13: 2 races + 3 re-cuts ($0, NOT scheduled; owner review first)

Built at $0 (Kokoro bm_george narration, code-drawn charts, footage already owned). Each has an episode folder with the
script, sources/method, `qc.json` and a publish draft; review files in `deliverables/review/videos/`.

| id | YouTube title | hook line (spoken + on screen from frame 0) | length | QC |
|---|---|---|---|---|
| race006 | One Tribe of Israel Lost 37,100 Men. Which One? #shorts | "One tribe of Israel lost 37,100 fighting men in the wilderness. Which one?" | 58.5 s | PASS (rev.): labels show verse numbers only; decode 0, -14.1 LUFS / -1.5 dBTP, ASR 121/122, 2 chimes, no freezes, facts ALL PASS, scripture OK |
| race007 | Seven Finishes 3rd of 12 Bible Number Words #shorts | "Seven is the Bible's most famous number. But of these twelve number words, it doesn't even finish second." | 52.5 s | PASS (rev.): decode 0, -14.2 LUFS / -1.5 dBTP, ASR 113/115, 2 chimes, no freezes |
| v016 | 40 Days of Fear Cost Israel 40 Years #shorts | "Forty days of fear cost Israel forty years." | 42.8 s | PASS (rev.): scouts framed tight; decode 0, -14.1 / -1.5, ASR all words (digits aside), 2 chimes, motion audit 0, scripture 6/6 |
| v017 | Elijah Thought He Was Alone. God Said 7,000 #shorts | "Elijah told God he was the only one left. God said seven thousand." | 40.9 s | PASS: decode 0, -14.1 / -1.5, ASR 109/113 (digits, "There"→"Though"), 2 chimes, motion audit 0, scripture 6/6 |
| v018 | The Bible Never Puts the Wise Men at the Manger #shorts | "The Bible never puts the wise men at the manger." | 43.8 s | PASS (rev.): decode 0, -14.1 / -1.5, ASR 120/120, 2 chimes, motion audit 0, scripture 7/7 |

Files: `deliverables/review/videos/{race006_short_v1,race007_short_v1,verse_v016_v1,verse_v017_v1,verse_v018_v1}.mp4`;
contact sheets `deliverables/review/{race006_short_v1,race007_short_v1}_contact.png`, `deliverables/review/verse_v01{6,7,8}_contact.png`.
Publish drafts: `episodes/race006/publish.md`, `episodes/race007/publish.md`, `episodes/verse/publish.md` (v016-v018 section).
Methods: `docs/research/race-census-method.md`, `docs/research/race-number-words-method.md`.

## Suggested slots (check against the live Buffer queue before scheduling)
Known gaps at 2026-12-13: no Short on Dec 18 or Jan 3; queue ends Jan 9. Races go on Sun/Wed (race001-004: Dec 13, 16,
20, 23; race005 is built but unscheduled).

| date | Short | why |
|---|---|---|
| Fri Dec 18 | v017 (Elijah, 7,000) | fills the Dec 18 gap; stands alone (v012 series posts later) |
| Sun Dec 27 | race006 (census) | next free race slot |
| Wed Dec 30 | race005 (reserve) or race007 | keeps the Sun/Wed race rhythm |
| Sun Jan 3 | race007 (number words) or race005 | fills the Jan 3 gap with a race |
| Wed Jan 6 | v018 (wise men) | Epiphany |
| Fri Jan 8 | v016 (40 days / 40 years) | a week after v009 (same footage, Numbers 13-14) posts Dec 31 |

## Revisions 2026-12-13 (coordinator review, $0)
- race006: number labels (spotlight and bars) show only the verse's own number (race.py opt-in `value_snap`); frame 0
  reads Simeon 59,300 (Num 1:23), never an in-between count. Chart rows enlarged for phone size (checked at 1/3 scale).
- race007: spoken hook and title compare the twelve selected words; on-screen footnote adds the compound rule
  ("twenty-seven" adds a seven) and "Only two to twelve + forty"; rows enlarged.
- v016: the "twelve scouts" clip is framed tight (about nine men), no countable crowd above twelve.
- v018: hook "The Bible never puts the wise men at the manger"; timing spoken as inference ("Matthew gives no date. Many
  readers infer ..."); the later-visit line plays over a scribe studying a scroll, not the trough.

## Honest weak spots
- race006: the Jephunneh name is a rare word (phonemes set by hand; ASR still spells it "Jephana").
- Re-cuts reuse clips viewers of v009/v011/v012/v013/v015 have seen; v016's tight scouts framing is upscaled
  (slightly softer); v017 has no cave clip for Horeb; v018's Luke line shows an older kneeling shepherd at the trough
  (captioned as shepherds).
