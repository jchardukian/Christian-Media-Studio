# race003 "Faith, Hope or Love?": counting method

The Short counts the words of 1 Corinthians 13:13 ("faith, hope, and love remain") through the New Testament and races them, Matthew to Revelation.

**Code**
- Counter: `tools/race/count_fhl.py`. It uses the text loader of `tools/race/count_names.py`.
- Independent recount: `tools/race/check_fhl_counts.py`. It has its own tokenizer and does not import the counter.
- Re-run both with:

  ```
  python3 tools/race/count_fhl.py && python3 tools/race/check_fhl_counts.py
  ```

  Add `--vpl data/bible/engwebp_vpl.txt` to cross-check on the second WEB file. The result is PASS on both files, with the same counts.

**Data**
- `data/bible/race_fhl_by_verse.csv`: the table the video is drawn from. It has 728 rows: one for every verse where a count changes, plus the last verse of every chapter.
- `race_fhl_by_book.csv`: running totals at the end of each book.
- `race_fhl_extra.json`: final counts, word forms found, derived words, lead changes and every counted verse.

## Text and order
- **Translation.** World English Bible (WEB, public domain), `.cache/eng-web/eng-web_vpl.txt`, the same file race001 and race002 used.
- **Scope.** The 27 books of the New Testament only, in the 66-book Protestant canon: 7,958 verses and 260 chapters. The Old Testament is not counted. The title and the narration both say "the New Testament".
- **Order.** Counts are cumulative in canonical order, Matthew → Revelation, verse by verse. The race shows where each word stands after each verse. This is reading order, not the order the books were written.

## Counting rules
1. **Whole words, any capitalisation.** A possessive counts ("love's"). A word joined to another by a hyphen does not.
2. **Each word with its own inflections, and nothing derived.** The forms counted, and how often each appears:

   | Bar | Forms counted | Found |
   |---|---|---|
   | Love | love, loves, loved, loving | love 207, loves 26, loved 43, loving 2 = **278** |
   | Faith | faith | **247** |
   | Hope | hope, hopes, hoped, hoping | hope 76, hoped 6, hoping 2, hopes 2 = **86** |

   - The on-screen subtitle under each word lists these forms. The footnote says "Each word with its own forms (loves, loved, hoped…)".
   - "Faith" has no verb in English. The verb that goes with it is "believe", which is a different word and is not counted.
3. **Every use counts, whatever the sense.** That covers noun and verb, love for God and love of honour. For example, Matt 23:6 ("love the place of honor at feasts") counts. One of the Gospel lead changes falls on that verse, so it matters. The video does not claim that each use is the virtue.
4. **Derived words are not counted.** They are listed here so viewers can check:

   | Word | Derived words (not counted) | Total |
   |---|---|---|
   | Love | beloved 66, lovers 6, lover 1, lovely 1 | 74 |
   | Faith | faithful 53, faithless 3, faithfulness 1, unfaithful 1 | 58 |
   | Hope | hopeful 0 | 0 |

   With them, the result is love 352, faith 305, hope 86. The order is the same, and the pinned comment says so.

## What the video shows
- **Every number on screen is a real running count at the verse the chart has reached.** The chart moves from one counted verse to the next. When it moves fast, the bars and numbers in between are animation; they are not data.
- **The opening starts in Matthew 6 (MAT 6:31)** so that two bars are on screen from frame 0. That is the running count at that verse. The first lead changes then play while the question is spoken.

**Lead changes (verse level; a tie keeps the earlier leader):**

| Verse | Leader | Love | Faith | Hope |
|---|---|---|---|---|
| Matt 5:43 | Love (first leader) | 1 | 0 | 0 |
| Matt 16:8 | Faith | 8 | 9 | 1 |
| Matt 23:6 | Love | 12 | 11 | 1 |
| Mark 4:40 | Faith | 13 | 14 | 1 |
| Mark 12:33 | Love | 18 | 17 | 1 |
| Heb 11:9 | Faith | 199 | 200 | 78 |
| 1 John 4:12 | Love | 242 | 240 | 84 |

That is six changes of first place. Four of them are in the Gospels, which is the narration's "they swap first place again and again".

**Facts the narration states** (each one is checked by `check_fhl_counts.py`):
- "John's Gospel uses love 49 times. Faith? Not once." John: love 49, faith 0. John uses believe, believes, believed and believing 100 times instead (the pinned comment).
- "Paul's letters bring faith roaring back." Faith in Romans is 42 and in Galatians 22, against love 16 and 5. Love keeps first place.
- "First Corinthians 13 says the greatest of these is love." 1 Cor 13:13 in the WEB: "...The greatest of these is love." After that verse the count is love 111, faith 90, hope 37.
- "Then Hebrews 11... faith takes first place." Faith passes love at Heb 11:9, 200 to 199. Hebrews 11 alone uses "faith" 24 times.
- "It stays on top through James, until First John. God is love." After James: faith 233, love 205. Love passes again at 1 John 4:12, 242 to 240. 1 John 4:8 says "God is love."
- "Final count: love, 278. Faith, 247. Hope, 86."
- "Hebrews calls it an anchor of the soul." Heb 6:19: "This hope we have as an anchor of the soul."

## Images and sound
- **No faces.** Each word is a gold emblem drawn in code by `race.py` (`emblem`): a heart for love, a cross for faith and an anchor for hope (Heb 6:19). There are no portraits, no AI images and no cost.
- **Section backdrops** are existing blurred images from `episodes/verse/ai/img/`, re-used at $0.
- **Narration:** Kokoro `bm_george` (synthetic), from `tools/narrate.py`.
- **Music:** original, made by `tools/music.py`.
- **Mix:** −14 LUFS, true peak ≤ −1 dBTP.
