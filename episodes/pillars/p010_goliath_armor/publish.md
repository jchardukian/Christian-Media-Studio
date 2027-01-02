# pillars_p010_goliath: publish pack (scheduled 2027-01-02)

Files: `deliverables/review/videos/pillars_p010_goliath.mp4` (YouTube, ends "Subscribe for the next Bible mystery.") and `deliverables/review/videos/pillars_p010_goliath_tt.mp4` (TikTok, ends "Follow for the next Bible mystery."). 1080x1920, 30 fps, H.264 + AAC, 112.8 s. Cost $0 (code-drawn Blender 3D, local Kokoro bm_george voice, original FluidSynth music). Sources and numbers: `sources.md`.

**Model:** p006 Ark of the Covenant (77.5% stayed; 1:44 watched of 2:06). Long cut per the coordinator's retention note (2027-01-01): 90–130 s, answer held to the last third: ≈ 125 LB at 78.8 s (70%).

**Hook (Ark-study rules):** frame-1 text "GOLIATH'S COAT: 5,000 SHEKELS. / HOW HEAVY IS THAT?" over the moving scale-mail coat on the balance; spoken word for word from 0.05 s: "Goliath's coat: 5,000 shekels. How heavy is that?" (numbers checked, labelled in sources.md). Header tag after 4 s: "1 SAMUEL 17:5–7 · WEIGHTS APPROXIMATE".

**YouTube title:** Goliath's Coat: 5,000 Shekels. How Heavy Is That?

**YouTube description:**
> Goliath's coat: 5,000 shekels. How heavy is that? The Bible gives the weights. 1 Samuel 17:5–7: "He had a helmet of bronze on his head, and he wore a coat of mail; and the weight of the coat was five thousand shekels of bronze. He had bronze shin armor on his legs and a bronze javelin between his shoulders. The staff of his spear was like a weaver's beam; and his spear's head weighed six hundred shekels of iron."
> 
> "Coat of mail" here is literally a "coat of scales" in Hebrew, the same word used for the scales of a fish (Leviticus 11:9): scale armor.
> 
> In modern terms (approximate): a shekel was a weight, not yet a coin. Inscribed stone shekel weights found in Judah (from later centuries) come out around 11.3–11.5 grams; estimates vary. That makes the coat of mail about 57 kg (about 125 lb), more than eight 15-lb bowling balls, and the spear head about 6.8–6.9 kg (about 15 lb), about one heavy bowling ball. The Bible gives no weight for the helmet or the shin armor. And he came out in it "morning and evening" for forty days (1 Samuel 17:16).
> 
> And David? Saul dressed him in armor, but David said, "I can't go with these, for I have not tested them," and took them off (1 Samuel 17:39). He took his staff, five smooth stones and his sling (17:40), and told Goliath: "You come to me with a sword, with a spear, and with a javelin; but I come to you in the name of the LORD of Armies" (17:45).
> 
> The 3D scene is an illustration: the coat, helmet, shin armor, spear head and scale are drawn from the text, not from a known original. The bowling balls are a modern comparison.
> 
> References: 1 Samuel 17:5–7, 16, 38–40, 45; Leviticus 11:9.
> 
> 3D animation drawn in code by us (no AI pictures). Narration: synthetic voice. Music: original.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
> 
> #Bible #Goliath #DavidAndGoliath #BibleMystery #BibleFacts #Shorts

**Tags:** bible, goliath, goliath armor, david and goliath, 1 samuel 17, shekel, bible weights, bible facts, to scale, christian

**TikTok caption:** Goliath's coat: 5,000 shekels. How heavy is that? About 125 lb. His spear's head: 600 shekels of iron, about 15 lb (1 Samuel 17:5–7; at about 11.4–11.5 g a shekel, estimates vary). And David took off Saul's armor and picked up a sling (17:39–40). #Bible #BibleTok #Goliath #Christian #BibleFacts #BibleMystery (Synthetic voice; Scripture: World English Bible, public domain.)

**AI label:** YouTube altered/synthetic: Yes (synthetic voice); TikTok AI-generated: on. No AI images. Category Education (27), not made for kids, notify subscribers on.

## QC (`qc.json`, `qc_contact.jpg`; copies `deliverables/review/pillars_p010_goliath_contact.jpg`, hook sheet `deliverables/review/pillars_p010_goliath_hook3s.jpg`)
- YT sha256 `a9a3e0628961b75cd56b488215e26b492bd22ac8ff79d3e7427456181057383f` (65.4 MB); TikTok sha256 `ca3017ab930729113ae944ab9ca8f423c7e92b5ba3dc86bd205b2bd2dc4101dc` (65.4 MB).
- 112.8 s, 3384 frames, 0 decode errors, no freezes > 1 s, -14.1 LUFS, true peak -1.4 dBTP (both files).
- Motion: longest near-still 0.97 s; first 10 s all motion. Chimes: 2 (78.85 s reveal, 97.1 s 1 Sam 17:45).
- ASR of final audio: 98.4% (number words show as digits (ASR normalisation, not errors); one real miss: 'You come to me' heard 'He come' (17:45, under music swell)). Hook and ending heard word for word on both files.
- Scripture: tools/scripture.py OK (6 quotations); all cards verbatim WEB, no digits in Fraunces. All on-screen digits Nunito.

## Known weak spots (not fixed)
- ASR hears 17:45's unstressed 'You come to me' as 'He come' under the music swell (clean narration is fine).
- The David section (83–93 s) shows the scale and the stones, not David; the stone shekel weights are small lumps on a block.
- Frames rendered at 0.6 scale and upscaled (text at full res); some frames blended (every other frame rendered, all fast action rendered fully).

## Scheduled (Buffer, read back OK)
- YouTube Mon Jan 4, 8:30 PM CT (2027-01-05 02:30 UTC): `6b38585d392b2fb2d3052511` (R2 `pillars_p010_goliath_a9a3e062.mp4`).
- TikTok Mon Jan 4, 9:30 PM CT: `6b38585e85d68a419c86f19f` (R2 `pillars_p010_goliath_tt_ca3017ab.mp4`).
- Spacing: 3 h from the nearest YouTube post; longest YouTube gap through Jan 14 is 17.5 h. Jan 3 and Jan 10 evenings couldn't meet the 3 h spacing, so this used the nearest free evening slot.
