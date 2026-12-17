# pillars_p008_methuselah: publish pack (NOT scheduled; for the owner's review)

Files: `deliverables/review/videos/pillars_p008_methuselah.mp4` (YouTube: end card "Subscribe to see the next one") and `deliverables/review/videos/pillars_p008_methuselah_tt.mp4` (TikTok: end card "Follow to see the next one"; otherwise identical). 1080x1920, 30 fps, H.264 + AAC, 25.0 s. Cost $0 (code-drawn 3D, local TTS, original music).

**Length test:** ~25 s (docs/research/virality-deep-dive-2026-12-16.md §2 P5). Structure per docs/research/why-they-went-viral-2026-12-16.md §4: the claim and "Do the math." are the first spoken words (0.05 s); title, frame-1 text and first sentence match; one card in the first 10 s; the proof (969, then Genesis 5:27 read aloud) comes last; the interpretation is said out loud ("It never says how he died."); the last line is a question to the viewer ("Had you noticed?").

**Spoken close:** as p005, no spoken "Subscribe"/"Follow" (checklist rule 7, lead's update 2026-12-16); the YouTube end card says "Subscribe to see the next one", TikTok's "Follow to see the next one". **Departs from the owner's spoken-Subscribe rule; owner to confirm** (a spoken close would push it past 25 s; re-mix is $0).

**YouTube title (45 chars):** Methuselah Died the Year of the Flood #shorts

Alternatives: "The Oldest Man Died the Year of the Flood #shorts" · "Methuselah's Age Hides a Flood Clue #shorts"

Frame-1 text: "METHUSELAH / DIED THE YEAR / OF THE FLOOD". First words: "Methuselah died the year of the Flood. Do the math."

**YouTube description:**
> Methuselah died the year of the Flood, and Genesis never says it outright: it's in the numbers. Methuselah "lived one hundred eighty-seven years, then became the father of Lamech" (Genesis 5:25). Lamech "lived one hundred eighty-two years, then became the father of a son. He named him Noah" (5:28–29). "Noah was six hundred years old when the flood of waters came on the earth" (7:6). 187 + 182 + 600 = 969, and "All the days of Methuselah were nine hundred sixty-nine years, then he died" (5:27).
>
> What the Bible does not say: how he died, or whether it was before or during the Flood. Ages are given in whole years, so "the same year" is as exact as the text allows. These are the Hebrew (Masoretic) numbers, used by the World English Bible and most English Bibles. The Greek Septuagint's numbers differ (in most manuscripts Methuselah is 167 at Lamech's birth and Lamech 188 at Noah's), which would put Methuselah's death 14 years after the Flood.
>
> References: Genesis 5:25–29; 7:6; 5:27.
>
> 3D animation drawn in code by us (no AI pictures). Narration: synthetic voice. Music: original.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Methuselah #Genesis #BibleFacts #Shorts

**Tags:** bible, methuselah, methuselah flood, oldest man in the bible, genesis 5, noah, lamech, the flood, bible facts, christian

**TikTok caption:** Methuselah died the year of the Flood. Do the math: 187 (Gen 5:25) + 182 (5:28) + 600 (7:6) = 969, his age when he died (5:27). The Bible never says how he died. (Hebrew/Masoretic numbers; the Greek Septuagint's differ.) Had you noticed? #Bible #BibleTok #Methuselah #Christian #BibleFacts (Synthetic voice; Scripture: World English Bible, public domain.)

**AI label:** YouTube "altered or synthetic content": **Yes** (synthetic narration voice). TikTok: AI-generated label **on** (synthetic voice). No AI images.

YouTube category Education (27), not made for kids.

## QC (2026-12-17, `qc.json`, `qc_contact.jpg`, copy at `deliverables/review/pillars_p008_methuselah_contact.jpg`)
- YT master sha256 `569e5162636a019be4a9b38b55ee5bce24751a51346c94864803e9ab5a15aff1`; TikTok `_tt` sha256 `fbe2a134d5e501bf533a3fb6394bcb8905a3dde865715fb8e5f69ee2f7944c4c`.
- 25.0 s, 750 frames, 0 decode errors, no freezes > 1 s, −14.0 LUFS, true peak −1.8 dBTP (both files).
- Chimes: 2 (15.05 s "nine hundred sixty-nine", 18.95 s the 969 tower meets the stack). Other cues: whooshes on the 6 cuts and the two water rises, a thud as each block lands.
- Motion: camera moves throughout, blocks grow, water rises; first 10 s all animation; longest near-still 0.57 s. Rule: pass.
- ASR of the final audio: 96.9% (62/64); the two misses are "Lamech" heard as "Laimach" (said LAY-mek, a standard pronunciation).
- Scripture gate: `tools/scripture.py` OK; cards Gen 5:25 and 5:27 checked by hand (verbatim WEB). Arithmetic 187 + 182 + 600 = 969 asserted in `methuselah.py` and checked by hand.
- Digits: all on-screen digits are Nunito (labels, chips, end-card reference); card text has no digits.
- Fixed before the final: number labels enlarged (1.45×) and kept below the cards (the 187 and 969 labels overlapped the card); the anchor dot is no longer drawn over a label's digits; camera kept above the water in the hook and the last shot (it was under the surface).

## Known weak spots (not fixed)
- The hook is a flash-forward (the finished 969 tower with the water rising) and the build then starts from empty ground: a viewer may not connect the two at first.
- No portraits: the blocks are identified by labels only (METHUSELAH 187, LAMECH +182, NOAH +600).
- The water's screen-space reflections smear a little on the towers in the hook.
- Frames rendered at 0.6 scale and upscaled (text at full res).
- The spoken close has no "Subscribe" (see above): owner to confirm.

