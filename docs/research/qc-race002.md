# race002 "Which Woman Is Named Most in the Bible?": QC report (Short v1)

**Status:** test build.
- Nothing was committed, pushed, published or scheduled. (A WIP commit 28e2492 of the early counter files was made by the parent session, not by this task.)
- $0 was spent. There were no paid API calls, and fal.py was not touched.

## Deliverables
- **Short:** deliverables/review/videos/race002_short_v1.mp4 (1080x1920, 30 fps, 52.0 s, 1,560 frames, 29.7 MB)
- **Contact sheet:** deliverables/review/race002_short_v1_contact.png (every 2 s)
- **Episode folder:** episodes/race002/
  - build_race.py, short.json, entities.json, publish.json
  - portraits/: 6 copied PNGs plus MISSING.md
  - build/: narration, words, music, mix, race config
- **Method note:** docs/research/race-women-method.md
- **Counter:** tools/race/count_women.py
- **Independent recount:** tools/race/check_women_counts.py
- **Data:** data/bible/race_women_by_verse.csv (new), and race_women_by_chapter.csv, race_women_by_book.csv and race_women_extra.json (all regenerated)
- **Renderer:** tools/race/race.py has two new opt-in config keys, both off by default. race001 still renders (checked).
  - `placeholder: "cameo"`
  - `swap_style`

## Data
- **Text:** WEB, 66 books, 31,103 verses, counted in canonical order.
- **Candidates:** 139 women's names.
- **Rules:** as race001. One bar per name; aliases stay separate.

**Final top 10:**
| # | Name | Count |
|---|---|---|
| 1 | Esther | 55 |
| 2 | Mary | 54 |
| 3 | Rachel | 48 |
| 4 | Sarah | 42 |
| 5 | Leah | 35 |
| 6 | Rebekah | 31 |
| 7 | Zeruiah | 26 |
| 8= | Tamar | 23 |
| 8= | Jezebel | 23 |
| 10 | Naomi | 22 |

Next: Sarai 17, Michal 17, Abigail 17.

**Independent recount** (`python3 tools/race/check_women_counts.py`, its own tokenizer):
```
independent recount (WEB, 66 books): Esther 55, Mary 54, Rachel 48, Sarah 42, Leah 35, Rebekah 31, Zeruiah 26, Tamar 23, Jezebel 23, Naomi 22
  race_women_by_book.csv: final row MATCHES
  race_women_by_chapter.csv: final row MATCHES
  race_women_by_verse.csv: final row MATCHES
  race_women_by_verse.csv: 1821 rows x 10 names checked against the running count at their verse: all match
  opening check, 224 Genesis rows x 8 more names (Eve, Adah, Zillah, Naamah, Sarai, Milcah, Iscah, Hagar): all match
  10th Naomi 22, 11th Sarai 17
PASS
```
The second WEB file, data/bible/engwebp_vpl.txt, gives the same top 10.

## Hook: "Which woman is named most in the Bible? It isn't Mary."
- **By name, as shown:** Esther 55, Mary 54.
- **By woman:** Sarah (with Sarai) 59, Esther (with Hadassah) 56, Mary of Nazareth 19.
- So "It isn't Mary" holds both ways.
- The narration closes on both readings:
  - "Esther, 55. Mary, 54. One short."
  - "that's every Mary together, at least six women. Count Sarai and Sarah as one woman, and Sarah leads, with 59."
- **Risk:** the margin is 1, so the claim is tied to the WEB. Other translations spell some names differently (KJV "Sara", "Rebecca"). The description names the WEB.

## Lead changes (verse level; time in the Short)
| Time | New leader | Verse |
|---|---|---|
| 0:00 | Eve | Gen 3:20 |
| 0:00.8 | Adah | Gen 4:23, tied 3-3 with Zillah, Adah first on tie order |
| 0:03.2 | Sarai | Gen 12:5 |
| 0:11.5 | Sarah | Gen 20:16, passes Sarai |
| 0:15.0 | Rachel | Gen 35:19, the verse of her death |
| 0:25.7 | Esther | Esth 8:4 |
| 0:46.1 | "Sarah + Sarai" | the labelled extension to 59 |

Narrated overtakes:
- Mary passes Rachel at John 20:11, 49 to 48.
- Mary passes Sarah at John 11:19, 39 to 38.

## Opening
- The chart and Eve's spotlight are on screen at frame 0; there is no title card (hook.card false).
- 0.4 s: Adah and Zillah fly in.
- 0.8 s: NEW LEADER Adah.
- 2.5 s: Sarai, Milcah and Iscah pop in.
- 3.2 s: NEW LEADER Sarai, as "It isn't Mary" is spoken.
- **Values.** The race is now drawn from a verse-level table: one row per verse where a shown count changes, plus every chapter end. Between frames, only two adjacent verse states are blended, and numbers are rounded. So every count on screen is a real cumulative count at a real verse. race001 instead interpolated evenly across a chapter.
- **One exception, by design:** the final "Sarah + Sarai" extension counts up from 42 to 59 over about 1.8 s. The in-between numbers are partial sums (42 plus k of Sarai's mentions), as with race001's "Christ" extension.

## QC numbers
| Check | Result |
|---|---|
| Resolution / fps / frames | 1080x1920 / 30 / 1,560 |
| Duration | 52.0 s |
| Decode errors | 0 |
| Frozen stretches (freezedetect -60 dB, 2 s) | none |
| Motion audit (10 fps, mean abs diff < 0.15) | longest near-static run 0.3 s; nothing close to the 5 s limit |
| Loudness | -14.1 LUFS, true peak -1.6 dBTP, LRA 1.6 |
| ASR (faster-whisper small.en) vs script | 115/116 (99.1%); the only diff is "ten" heard as "10" |
| Narration | Kokoro bm_george, speed 1.06, --tight (same as race001) |
| Music | tools/music.py (original, FluidSynth), same scene cues as race001 |
| SFX/mix | tools/sfx_mix.py --events race (lead-change whoosh and impact, overtake chimes) |

**Safe zone** (same layout as race001):
- kicker y≈288, title y≈346, two footnote lines y≈384-410;
- hero y≈430-760;
- book label and timeline y≈836-960;
- bars y≈1022-1530;
- caption baseline y 1600.
All key text sits between y 250 and 1600.

**Fixes during QC:**
- **"Can she catch Esther?"** Kokoro garbled it (ASR heard "Kanchi Kanchi Esther"). Changed to "Will she catch Esther?", checked by ASR alone first.
- **"takes the lead"** was heard as "takes the laid". Changed to "takes first place", and s4 to "She stays on top …".
- **Caption timing.** Whisper squeezed three sentences into the wrong time. build_race.py now re-spreads any sentence whose words fall outside its own TTS span.

## Labels during swaps (opt-in `swap_style`)
- Rows moving up (the overtakers) are drawn last, so they sit on top.
- A row moving down fades its name and value only while an overtaker is within 0.75 rank of it. The first try faded every down-moving row, which blanked too many labels; it was replaced by this proximity rule.
- **Evidence.** Stills were compared at 13.1, 14.1, 15.1, 21.4, 21.6 and 29.5 s, with and without the style; the final versions are in this scratchpad, swap2_sheet.png.
  - The overtaker's name and number are always clean.
  - The passed row's text no longer prints on top of it.
- **Measured.** Two rows within 0.5 rank of each other for 8.2 s in total (32 events). The longest is 1.3 s at 0:21.4, the Judges→Kings rush where Tamar, Zeruiah, Jezebel, Michal and Abigail enter together.
- **Remaining.**
  - In that rush the bars and portraits of crossing rows still overlap for about 1 s, but the labels no longer collide.
  - At 0:00.4 Adah and Zillah fly in together, both labelled.

## Portraits
- **Reused** from race001 ($0): Eve, Sarah, Sarai, Rebekah, Rachel, Leah.
- **Cameo placeholder.** Every other woman gets a new code-drawn "cameo" (`placeholder: "cameo"`): an ivory veiled-woman silhouette on her own bar colour, a gold rim and her initial on a gold plate. It replaces race001's bronze initial medallion, so the gaps read as a deliberate set.
- **Missing: 22 names**, about $1.76 at $0.08 each. All are listed with house-style lines in episodes/race002/portraits/MISSING.md, in priority order:
  1. Leaders: Esther, Adah.
  2. Final top 10: Mary, Zeruiah, Tamar, Jezebel, Naomi.
  3. The rest: Zillah, Naamah, Milcah, Iscah, Hagar, Keturah, Bilhah, Zilpah, Dinah, Miriam, Deborah, Ruth, Hannah, Abigail, Michal.
- **Largest visual gap:** Esther, the final leader, is a cameo in the spotlight from 0:25.7 to 0:46.
- **Owner decision:** whether "Mary" (a grouped name) should get a face at all. MISSING.md suggests Mary of Nazareth as the option.

## Publish copy (episodes/race002/publish.json)
- **Titles:**
  - Statement: "The Most-Named Woman in the Bible Isn't Mary #shorts"
  - Question: "Which Woman Is Named Most in the Bible? #shorts"
- **Description:** carries the top 10, the method (WEB, 66 books, canonical order, names as written, one bar per name), the Mary breakdown, aliases kept separate, exclusions, and the disclosure.
- **Disclosure:** synthetic voice; AI-generated portraits as artistic impressions, with cameo emblems where there is no portrait; WEB public domain.
- **Also included:** the TikTok caption, the pinned comment (Mary 19/14/11; Esther 56 with Hadassah; Sarah 59) and the altered/synthetic flag.

## Doubts / owner calls
1. **Margin of one.** Esther leads Mary 55 to 54. It is true for the WEB, but a commenter using the KJV or NIV may get different numbers. The pinned comment and description name the WEB.
2. **Adah as the second spotlight leader** is a tie-break: Adah and Zillah are 3-3 at Gen 4:23. The chart shows both at 3, and the narration does not mention her.
3. **Grouped bars:** Tamar is three women, Mary at least six. Both are said on screen (footnote) and in the description.
4. **Esther's spotlight** is a cameo for about 20 s. Generating the Esther portrait alone ($0.08) would fix the main visual gap.
5. **Opening frame:** frame 0 has only Eve on the chart, with Adah and Zillah arriving at 0.4 s. It is sparser than race001's first frame.

## Cleanup
- Removed the no-audio intermediate (episodes/race002/build/short_noaudio.mp4) and the temporary still folders from this task.
- No .parts folders are left.
- Nothing I did not create was deleted.


## v2 (2026-12-11): 12 new portraits
- Same config and audio mix as v1; only the faces changed.
- 1080x1920, 30 fps, 52.0 s, 1,560 frames, 0 decode errors, no frozen stretches.
- −14.1 LUFS, −1.6 dBTP, LRA 1.6. ASR 115/116.
- check_women_counts.py: PASS.
- 18 of 28 women now have a portrait. The 10 cameos each stay in the top 10 for 6.8 s or less.
- Mary's bar (every Mary) shows Mary of Nazareth, and its subtitle reads "Every Mary, grouped". Tamar's and Milcah's bars group several women, and each shows one of them.
