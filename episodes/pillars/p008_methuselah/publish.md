# pillars_p008_methuselah: publish pack (scheduled 2026-12-17)

Files: `deliverables/review/videos/pillars_p008_methuselah.mp4` (YouTube: end card "Subscribe to see the next one") and `deliverables/review/videos/pillars_p008_methuselah_tt.mp4` (TikTok: end card "Follow to see the next one"; otherwise identical). 1080x1920, 30 fps, H.264 + AAC, 25.8 s. Cost $0 (code-drawn 3D, local TTS, original music).

**Length test:** ~25 s (docs/research/virality-deep-dive-2026-12-16.md §2 P5). Structure per docs/research/why-they-went-viral-2026-12-16.md §4: a question is the first spoken words (0.05 s); title, frame-1 text and first sentence match; one card in the first 10 s; the proof (969, then Genesis 5:27 read aloud) comes last; the hook's question is answered last and plainly ("Did he drown? The Bible never says how he died.").

**Hook (reworked 2026-12-17; owner: the first hook was weak and would get a bad swipe rate).** Spoken from 0.05 s: "The Bible's oldest man died the year of the Flood. Did he drown?" (12 words; "Bible's oldest man" in the first 4; stakes: a death and the Flood in one line). On frame 1, over the gold 969 tower as the water rises up it: "THE BIBLE'S OLDEST MAN / DIED THE YEAR / OF THE FLOOD. / DID HE DROWN?" with "BY GENESIS' HEBREW AGES" under it (accuracy review 2026-12-17: the Flood-year match holds only in the Hebrew/Masoretic numbers); the header after the hook reads "GENESIS 5 · HEBREW (MASORETIC) AGES". Payoff (last line, 21.9 s): "Did he drown? The Bible never says how he died." The first cut opened "Methuselah died the year of the Flood. Do the math." and ended "Had you noticed?". The rest (187 + 182 + 600 = 969, Genesis 5:25 and 5:27, the Masoretic chip) is unchanged, 0.6 s later.

**Spoken close:** as p005, no spoken "Subscribe"/"Follow" (checklist rule 7, lead's update 2026-12-16); the YouTube end card says "Subscribe to see the next one", TikTok's "Follow to see the next one". The owner chose to keep the endings as built (2026-12-17).

**YouTube title (71 chars):** The Bible's Oldest Man Died the Year of the Flood. Did He Drown? #shorts

(First cut's title: "Methuselah Died the Year of the Flood #shorts".)

Alternatives: "Methuselah Died the Year of the Flood. Did He Drown? #shorts" · "The Oldest Man in the Bible Died the Year of the Flood #shorts"

Frame-1 text: "THE BIBLE'S OLDEST MAN / DIED THE YEAR / OF THE FLOOD. / DID HE DROWN?" + "BY GENESIS' HEBREW AGES". First words: "The Bible's oldest man died the year of the Flood. Did he drown?"

**YouTube description:**
> The Bible's oldest man, Methuselah (969 years), died the year of the Flood, by the Hebrew numbers of Genesis. Did he drown? The Bible never says how he died. Genesis never states the Flood-year match outright: it's in the numbers. Methuselah "lived one hundred eighty-seven years, then became the father of Lamech" (Genesis 5:25). Lamech "lived one hundred eighty-two years, then became the father of a son. He named him Noah" (5:28–29). "Noah was six hundred years old when the flood of waters came on the earth" (7:6). 187 + 182 + 600 = 969, and "All the days of Methuselah were nine hundred sixty-nine years, then he died" (5:27).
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

**TikTok caption:** The Bible's oldest man died the year of the Flood. Did he drown? Methuselah, by Genesis' Hebrew numbers: 187 (Gen 5:25) + 182 (5:28) + 600 (7:6) = 969, his age when he died (5:27). The Bible never says how he died. (Hebrew/Masoretic numbers; the Greek Septuagint's differ.) #Bible #BibleTok #Methuselah #Christian #BibleFacts (Synthetic voice; Scripture: World English Bible, public domain.)

**AI label:** YouTube "altered or synthetic content": **Yes** (synthetic narration voice). TikTok: AI-generated label **on** (synthetic voice). No AI images.

YouTube category Education (27), not made for kids.

## QC (2026-12-17, after the hook rework; `qc.json`, `qc_contact.jpg`, copy at `deliverables/review/pillars_p008_methuselah_contact.jpg`; first-3-s hook sheets `deliverables/review/pillars_p008_methuselah_hook3s.jpg` and `_tt_hook3s.jpg`)
- YT master sha256 `8b5c8dc6cf38df51c17893e9ecfd31698bd243d3c9a149db7cd35ffec8b8f8ab`; TikTok `_tt` sha256 `94627be73adf1dea67a1fa5445b937678dee4499c6a73c98514064bb9975a32d`. 14.8 MB each.
- 25.8 s, 774 frames, 0 decode errors, no freezes > 1 s, −14.0 LUFS, true peak −1.5 dBTP (both files).
- Chimes: 2 (15.65 s "nine hundred sixty-nine", 19.55 s the 969 tower meets the stack). Other cues: whooshes on the 6 cuts and the two water rises, a thud as each block lands.
- Motion: camera moves throughout, blocks grow, water rises; first 10 s all animation; longest near-still 0.57 s. Rule: pass. Frame 1 is the bright gold tower at dusk with the water already rising.
- ASR of the final audio: 97.1% (66/68); the two misses are "Lamech" heard as "Laimach" (said LAY-mek). Hook and payoff heard word for word.
- Scripture gate: `tools/scripture.py` OK; cards Gen 5:25 and 5:27 verbatim WEB. Arithmetic 187 + 182 + 600 = 969 asserted in `methuselah.py`.
- Accuracy: "the Bible's oldest man" = the longest age the Bible gives (969, Gen 5:27); "BY GENESIS' HEBREW AGES" on frame 1 and "GENESIS 5 · HEBREW (MASORETIC) AGES" in the header from 4 s, plus the Masoretic chip at the end; the Septuagint note is in the description. The video never says he drowned: the hook asks, and the last line answers "The Bible never says how he died."
- Digits: all on-screen digits are Nunito.

## Known weak spots (not fixed)
- The hook is a flash-forward (the finished 969 tower with the water rising over it) and the build then starts from empty ground: a viewer may not connect the two at first. At 3–4 s the tower is under water and the frame is mostly water and the gold Flood line (still moving, but low on detail).
- The picture of the tower going under while "Did he drown?" is asked leans toward "yes"; the narration answers plainly at the end that the Bible doesn't say.
- No portraits: the blocks are identified by labels only (METHUSELAH 187, LAMECH +182, NOAH +600).
- The water's screen-space reflections smear a little on the towers in the hook.
- Frames rendered at 0.6 scale and upscaled (text at full res).
- The spoken close has no "Subscribe" (end card only); the owner kept this ending.


## Scheduled (owner: "You can schedule all except Abraham", 2026-12-17)
- YouTube Thu Dec 24 4 PM CT: Buffer `6b23e9b4204cd612b5e9adc4` (R2 `pillars_p008_methuselah_8b5c8dc6.mp4`).
- TikTok Thu Dec 24 5 PM CT: Buffer `6b23e9b79e0b1ec716d5c8d8` (R2 `pillars_p008_methuselah_tt_94627be7.mp4`).
