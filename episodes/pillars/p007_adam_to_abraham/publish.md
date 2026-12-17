# pillars_p007_adam_abraham: publish pack (NOT scheduled; for the owner's review)

Files: `deliverables/review/videos/pillars_p007_adam_abraham.mp4` (YouTube: spoken + end card "Subscribe for the next timeline") and `deliverables/review/videos/pillars_p007_adam_abraham_tt.mp4` (TikTok: "Follow for the next timeline"; otherwise identical, claim on screen and spoken from 0 s). 1080x1920, 30 fps, H.264 + AAC, **127.5 s** (long-Short length test, 90–140 s band). Cost $0 (code-drawn 3D, local TTS, original music).

**YouTube title (56 chars):** Adam Was Still Alive When Noah's Father Was Born #shorts

Alternatives: "4 Lives From Adam to Abraham #shorts" (36) · "Adam Lived 56 Years Alongside Noah's Father #shorts" (51)

Hook = title = frame 1 = first sentence: on screen "ADAM WAS STILL ALIVE / WHEN NOAH'S FATHER WAS BORN" over growing 3D timeline bars; spoken "Adam was still alive when Noah's father was born. How is that possible?"

**YouTube description:**
> Add up the ages in Genesis 5 and 11 (the Hebrew/Masoretic numbers most Bibles follow), counting years from Adam's creation: Lamech, Noah's father, is born in year 874; Adam dies in year 930 (Genesis 5:5: "All the days that Adam lived were nine hundred thirty years, then he died."). That's 56 years at the same time. Methuselah (969 years) dies in year 1656, the year of the flood. Shem, born 98 years before the flood, lived 600 years. So four lives reach from Adam to Abraham: Adam, Methuselah, Shem, Abraham.
>
> Where readings differ: Genesis 11:26 says "Terah lived seventy years, and became the father of Abram, Nahor, and Haran." If Abram was born then (year 1948), Noah was alive for Abram's first 58 years. But Terah died at 205 (Genesis 11:32), and Acts 7:4 says Abram left Haran after his father died, at 75 (Genesis 12:4), which puts Abram's birth at Terah's 130 (year 2008), two years after Noah died. Either way Shem was alive for at least the first 150 years of Abraham's life. We show both readings.
>
> This assumes the lists have no gaps, which scholars debate, and uses the Masoretic numbers; the Greek Septuagint and the Samaritan Pentateuch give different ages, which would change the overlaps. The timeline is an illustration of these numbers, not a dating claim.
>
> References: Genesis 5:1–32; 7:6, 11; 9:28–29; 11:10–32; 12:4; 25:7; Acts 7:4.
>
> 3D animation drawn in code by us (no AI pictures). Narration: synthetic voice. Music: original.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Genesis #Adam #Abraham #BibleFacts #Shorts

**Tags:** bible, adam, noah, methuselah, shem, abraham, genesis 5, genesis 11, bible timeline, genealogy, bible facts, christian

**TikTok caption:** Adam was still alive when Noah's father was born. Using the ages in Genesis 5 and 11: Lamech born year 874, Adam dies year 930, 56 years overlap. Four lives reach from Adam to Abraham: Adam, Methuselah, Shem, Abraham (assumes no gaps; Septuagint numbers differ). #Bible #BibleTok #Genesis #Christian #BibleFacts (Synthetic voice; Scripture: World English Bible, public domain.)

**AI label:** YouTube "altered or synthetic content": **Yes** (synthetic narration voice). TikTok: AI-generated label **on** (synthetic voice). No AI images.

YouTube category Education (27), not made for kids.

## QC (2026-12-17, `qc.json`, `qc_contact.jpg`, copy at `deliverables/review/pillars_p007_adam_abraham_contact.jpg`)
- YT master sha256 `574525b5ab20a9f38c6038e4ba4612072b8508b6673cfac02fd9e879e32244d4`; TikTok `_tt` sha256 `0017a67617e740440137acd601deabc9f313ceb26554e40391bcbce1b7b2773e`.
- 127.5 s, 0 decode errors, no freezes > 1 s, −14.1 LUFS, true peak −1.9 dBTP (both files; AAC first measured −1.4, fixed by re-muxing the audio through a limiter, video stream copied).
- Chimes: 3 (40.4 s "the very year of the flood", 101.8 s "fifty-six years", 110.5 s "Adam, Methuselah, Shem, and Abraham").
- Motion: bars grow and the camera glides from frame 1; longest near-still 1.77 s (end card). Rule: pass.
- ASR of the final audio: 97.1% (301/310); every number heard correctly; misses are name spellings (Mahalalel, Lamech ×2, Nahor, Haran ×2), a swallowed "we'll", and a tokenizer split of "hundred fifty". TT ending heard as "Follow for the next timeline."
- Scripture gate: `tools/scripture.py` OK (6 quotations, both scripts); 3 cards (Gen 9:28, 11:26, 5:5) exact WEB text.
- Numbers: computed in `make_data.py` with asserts (Seth 130, Lamech 874, Methuselah 687–1656, flood 1656, Noah 1056–2006, Shem 1558–2158, Terah 1878–2083, Abram 1948 or 2008); double-checked by hand against Genesis 5/11 and 9:28–29.
- Digits: every on-screen digit is Nunito.
- Checklist (§4): question at 0 s ("Adam" first word); title/frame 1/first sentence same promise; stakes by 5 s ("the first man alive in the same years as the family of the flood"); second loop ("hold on to that number") resolved in the last third (56 years at 101.8 s); ≤1 card in first 10 s (0); ends on a viewer line ("How many generations of your own family can you name?") before Subscribe/Follow.

## Weak spots (known, not fixed)
- 12–18 s (the "Hebrew ages / count the years" setup) is mostly dark grid with few bars yet: low-information stretch.
- Labels on the far-left names (Kenan, Mahalalel, Jared) are small.
- The Terah-130 reading (Acts 7:4) is a few-second explanation; viewers may need to rewind.
- Spoken Subscribe/Follow is the last line (see p006 note on checklist rule 7).
- Rendered at 0.6 scale / 6 samples, upscaled.
