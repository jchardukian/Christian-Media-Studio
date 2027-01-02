# pillars_p007_adam_abraham: publish pack (NOT scheduled; for the owner's review)

Files: `deliverables/review/videos/pillars_p007_adam_abraham.mp4` (YouTube: spoken + end card "Subscribe for the next timeline") and `deliverables/review/videos/pillars_p007_adam_abraham_tt.mp4` (TikTok: "Follow for the next timeline"; otherwise identical, claim on screen and spoken from 0 s). 1080x1920, 30 fps, H.264 + AAC, **127.5 s** (long-Short length test, 90–140 s band). Cost $0 (code-drawn 3D, local TTS, original music).

**YouTube title (56 chars):** Adam Was Still Alive When Noah's Father Was Born #shorts (kept; hedged on frame 1 and in the description)

Hedged alternative if the owner wants the qualifier in the title too: "By Genesis' Numbers, Adam Was Alive When Noah's Father Was Born #shorts" (71).

Alternatives: "4 Lives From Adam to Abraham #shorts" (36) · "Adam Lived 56 Years Alongside Noah's Father #shorts" (51)

Hook = title = frame 1 = first sentence: on screen "ADAM WAS STILL ALIVE / WHEN NOAH'S FATHER / WAS BORN. HOW?" with "BY GENESIS' HEBREW NUMBERS" under it, over Adam's and Lamech's bars (already 3/4 grown on frame 1) and their glowing overlap; spoken from 0.05 s "Adam was still alive when Noah's father was born. How is that possible?"

**Hook rework (2026-12-17; owner: the hook was weak, the opening and 12–18 s dark and slow).** The words stayed (the owner found them OK); the first word moved from 0.25 s to 0.05 s. The picture is new: the whole timeline was re-rendered on a brighter blue (frame-1 average luma was 28 of 255, near-black navy); the hook text gained "HOW?" and the qualifier line; and 12–18 s, the "Hebrew ages, count from Adam's creation" setup that was an empty dark grid, is now a tracking shot down the whole line from Adam to Abraham with the bars growing in and ADAM / NOAH / ABRAHAM tagged (the preview shows Abram on the Terah-130 reading, which needs no claim about Noah), then everything resets and is rebuilt from Seth as before. Accuracy hedge (review 2026-12-17): the hook is tied to the Hebrew numbers on frame 1 ("BY GENESIS' HEBREW NUMBERS") and in the narration at 9.5 s ("Genesis' Hebrew numbers say so.", was "Genesis' own numbers say so."), and the Masoretic chip and "we'll use the Hebrew ages most Bibles follow" follow at 12 s. Nothing says Abraham met Noah; the claims (Adam–Lamech 56 years, Shem alive for at least Abraham's first 150 years) hold on both readings of Abram's birth.

**YouTube description:**
> By Genesis' Hebrew numbers, Adam was still alive when Noah's father was born. Add up the ages in Genesis 5 and 11 (the Hebrew/Masoretic numbers most Bibles follow), counting years from Adam's creation: Lamech, Noah's father, is born in year 874; Adam dies in year 930 (Genesis 5:5: "All the days that Adam lived were nine hundred thirty years, then he died."). That's 56 years at the same time. Methuselah (969 years) dies in year 1656, the year of the flood. Shem, born 98 years before the flood, lived 600 years. So four lives reach from Adam to Abraham: Adam, Methuselah, Shem, Abraham.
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

**TikTok caption:** By Genesis' Hebrew numbers, Adam was still alive when Noah's father was born. Using the ages in Genesis 5 and 11: Lamech born year 874, Adam dies year 930, 56 years overlap. Four lives reach from Adam to Abraham: Adam, Methuselah, Shem, Abraham (assumes no gaps; Septuagint numbers differ). #Bible #BibleTok #Genesis #Christian #BibleFacts (Synthetic voice; Scripture: World English Bible, public domain.)

**AI label:** YouTube "altered or synthetic content": **Yes** (synthetic narration voice). TikTok: AI-generated label **on** (synthetic voice). No AI images.

YouTube category Education (27), not made for kids.

## QC (2026-12-17, after the hook rework; `qc.json`, `qc_contact.jpg`, copy at `deliverables/review/pillars_p007_adam_abraham_contact.jpg`; first-3-s hook sheets `deliverables/review/pillars_p007_adam_abraham_hook3s.jpg` and `_tt_hook3s.jpg`)
- YT master sha256 `37d3db3616d63fc573819465198904309a76810cd40d964b8a758e20fb263456`; TikTok `_tt` sha256 `21c8677bec9cf58b449ac1eb0f5e165ba54b5a26320dbd9af3a1ade1b212dbc9`. 45.2 MB each.
- 127.5 s, 0 decode errors, no freezes > 1 s, −14.1 LUFS, true peak −1.5 dBTP (both files).
- Chimes: 3 (40.4 s "the very year of the flood", 101.8 s "fifty-six years", 110.5 s "Adam, Methuselah, Shem, and Abraham").
- Motion: bars grow and the camera glides from frame 1; first 10 s all animation; 12–18 s is now a tracking shot with bars growing in; longest near-still 1.77 s (end card). Rule: pass.
- Brightness: whole Short re-rendered on a brighter blue; frame-1 average luma about 60 (first cut 28); darkest frame in the file 32.4.
- ASR of the final audio: 95.8% (297/310); every number heard correctly; misses are name spellings ("Abram" heard as "Abraham" ×5, Lamech ×2, Mahalalel, Nahor), "Genesis'" → "Genesis", a swallowed "we'll", and a tokenizer split of "hundred fifty". TT ending heard as "Follow for the next timeline."
- Scripture gate: `tools/scripture.py` OK (6 quotations, both scripts); 3 cards (Gen 9:28, 11:26, 5:5) exact WEB text.
- Numbers: computed in `make_data.py` with asserts (unchanged); the preview at 12–17 s shows Abram on the Terah-130 reading only, so it implies no Noah–Abram overlap.
- Digits: every on-screen digit is Nunito.
- Checklist (§4): question at 0.05 s ("Adam" first word); title/frame 1/first sentence same promise; stakes by 5 s; second loop ("hold on to that number") resolved in the last third (56 years at 101.8 s); no card in the first 10 s; ends on a viewer line before Subscribe/Follow (owner kept the endings, 2026-12-17).

## Weak spots (known, not fixed)
- 12–18 s is fixed (tracking shot down the whole line), but the bars reset at 17.2 s and are rebuilt from Seth: the preview and the rebuild may read as a repeat.
- Frame 1: the qualifier line "BY GENESIS' HEBREW NUMBERS" sits over Adam's gold bar (readable, with a dark outline); the lower half of most frames is the dark glossy floor.
- Labels on the far-left names (Kenan, Mahalalel, Jared) are small.
- The Terah-130 reading (Acts 7:4) is a few-second explanation; viewers may need to rewind.
- Spoken Subscribe/Follow is the last line; the owner kept it (2026-12-17).
- The title has no hedge ("Adam Was Still Alive When Noah's Father Was Born"); frame 1, the narration at 9.5 s and the description carry it. A hedged title is listed above.
- Rendered at 0.6 scale / 6 samples, upscaled.

## Not scheduled (owner 2026-12-17: "That one seems low quality and too generic.")
Dropped. Do not post.
