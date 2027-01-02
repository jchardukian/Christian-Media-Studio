# pillars_p011_sea: publish pack (scheduled 2027-01-02)

Files: `deliverables/review/videos/pillars_p011_sea.mp4` (YouTube, ends "Subscribe for the next Bible mystery.") and `deliverables/review/videos/pillars_p011_sea_tt.mp4` (TikTok, ends "Follow for the next Bible mystery."). 1080x1920, 30 fps, H.264 + AAC, 120.0 s. Cost $0 (code-drawn Blender 3D, local Kokoro bm_george voice, original FluidSynth music). Sources and numbers: `sources.md`.

**Model:** p006 Ark of the Covenant (77.5% stayed; 1:44 watched of 2:06). Long cut per the coordinator's retention note (2027-01-01): 90–130 s, answer held to the last third: the 2 Chronicles 4:6 answer at 87.7 s (73%).

**Hook (Ark-study rules):** frame-1 text "SOLOMON'S BRONZE SEA / HELD 2,000 BATHS. WHY?" over the bronze bowl on its twelve oxen, camera moving; spoken word for word from 0.05 s: "Solomon's bronze sea held two thousand baths. Why?" (numbers checked, labelled in sources.md). Header tag after 4 s: "1 KINGS 7:23–26 · 1 CUBIT ≈ 18 IN".

**YouTube title:** Solomon's Bronze Sea Held 2,000 Baths. Why?

**YouTube description:**
> Solomon's bronze "sea" held 2,000 baths. Why? 1 Kings 7:23: "He made the molten sea ten cubits from brim to brim, round in shape. Its height was five cubits." It was "a hand width thick," stood on twelve oxen, "three looking toward the north, and three looking toward the west, and three looking toward the south, and three looking toward the east," and "held two thousand baths" (1 Kings 7:23–26). It was cast in clay ground in the plain of the Jordan (1 Kings 7:46) and set on the right side of the house, toward the south-east (7:39).
> 
> What was it for? 2 Chronicles 4:6: "He also made ten basins … The things that belonged to the burnt offering were washed in them, but the sea was for the priests to wash in." In the law of Moses, priests washed before they served (Exodus 30:19). Centuries later the Chaldeans broke up "the bronze sea" and carried the bronze to Babylon (2 Kings 25:13).
> 
> In modern terms (approximate): at a common cubit of about 18 inches (45 cm), it was about 15 ft (4.5 m) across and 7½ ft (2.3 m) high, shown next to a 6-ft man. A bath was a liquid measure the same size as the ephah (Ezekiel 45:11), often estimated at about 22 liters, though estimates vary, so 2,000 baths is roughly 44,000 liters (about 11,600 gallons). 2 Chronicles 4:5 gives 3,000 baths; explanations for the difference vary.
> 
> The 3D scene is an illustration: the bowl's curve, the oxen, the temple behind it and the figures are drawn from the text, not from a known original.
> 
> References: 1 Kings 7:23–26, 39, 46; 2 Chronicles 4:2–6; Exodus 30:19; Ezekiel 45:11; 2 Kings 25:13.
> 
> 3D animation drawn in code by us (no AI pictures). Narration: synthetic voice. Music: original.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
> 
> #Bible #SolomonsTemple #BibleMystery #BibleFacts #Shorts

**Tags:** bible, solomon's temple, bronze sea, molten sea, 1 kings 7, 2 chronicles 4, temple, bible facts, to scale, christian

**TikTok caption:** Solomon's bronze "sea" held 2,000 baths. Why? 10 cubits across (about 15 ft), 5 high, on 12 oxen; 2,000 baths is roughly 11,600 gallons (a bath is about 22 L, estimates vary) (1 Kings 7:23–26). 2 Chronicles 4:6: "the sea was for the priests to wash in." #Bible #BibleTok #SolomonsTemple #Christian #BibleFacts #BibleMystery (Synthetic voice; Scripture: World English Bible, public domain.)

**AI label:** YouTube altered/synthetic: Yes (synthetic voice); TikTok AI-generated: on. No AI images. Category Education (27), not made for kids, notify subscribers on.

## QC (`qc.json`, `qc_contact.jpg`; copies `deliverables/review/pillars_p011_sea_contact.jpg`, hook sheet `deliverables/review/pillars_p011_sea_hook3s.jpg`)
- YT sha256 `3ff2d498a9c8a25f2b045039ca20d8504f9436dceaa9d2b3537670d1dba0e24d` (78.1 MB); TikTok sha256 `65d5d8044897740d1268b1ac5356c761e67c2d18572a24218f651c0020157ef6` (78.1 MB).
- 120.0 s, 3600 frames, 0 decode errors, no freezes > 1 s, -14.1 LUFS, true peak -1.4 dBTP (both files).
- Motion: longest near-still 1.3 s; first 10 s all motion. Chimes: 2 (87.75 s the answer, 98.2 s Exodus 30:19).
- ASR of final audio: 96.6% (number words show as digits (ASR normalisation); misses are names (Succoth, Zarethan, ephah) and 'LORD's'→'LORD'). Hook and ending heard word for word on both files.
- Scripture: tools/scripture.py OK (8 quotations); all cards verbatim WEB, no digits in Fraunces. All on-screen digits Nunito.

## Known weak spots (not fixed)
- The ten basins of 2 Chronicles 4:6 are read but not modelled; the priests are simple robed figures.
- ASR misses the names Succoth, Zarethan and 'ephah' (Kokoro pronunciation).
- Two long verse cards (7:25, 2 Kings 25:13) stay up 8–9 s; the camera keeps moving under them.

## Scheduled (Buffer, read back OK)
- YouTube Sat Jan 9, 9:30 PM CT (2027-01-10 03:30 UTC): `6b385c216f411e80c7ce86e3` (R2 `pillars_p011_sea_3ff2d498.mp4`).
- TikTok Sat Jan 9, 10:30 PM CT: `6b385c2257624d7ef713fd9e` (R2 `pillars_p011_sea_tt_65d5d804.mp4`).
- Spacing: 3 h from the nearest YouTube post; longest YouTube gap through Jan 14 is 17.5 h. Jan 3 and Jan 10 evenings couldn't meet the 3 h spacing, so this used the nearest free evening slot.

## Oxen rework (2027-01-02, $0, local Blender)
The old oxen read as round lumps. New modelled cast-bronze ox in `tools/pillars/ox_model.py` (used when `data.json` has `"ox_model": "cast"`): the body, neck with dewlap, head (forehead, jaw, muzzle) and jointed legs are lofted and fused into one casting; horns, ears, eyes, nostrils, cloven hooves and a tail with a switch are added on top. The material is aged bronze with dark patina and a little verdigris in the hollows, brighter worn high points, casting pits, and a slightly different tone on each ox. Still 4 groups of 3 facing north, west, south and east, hindquarters inward (1 Kings 7:25). Before/after: `deliverables/review/pillars_p011_oxen_before_after.jpg`.
- All 3600 frames were re-rendered (`--scale 0.6 --samples 6`, every other frame as before). A partial re-render wasn't possible because the old Blender frames were lost when the container restarted. Camera, timing, overlays and text are unchanged.
- Audio: the AAC stream is copied bit-for-bit from the previous masters (md5 identical), so narration, music, chimes and loudness are the same.
- Captions: `build/` was lost too, so the word timings were recovered from the previous masters' frames (each frame's caption state matched against a render). New vs old caption band: identical except 47 single frames (≤1 frame of highlight timing).
- YT sha256 `2684d34dc55501fb9862941f77ed72af49ead42eb04367a2c221dc864e2fd041` (82.3 MB); TikTok sha256 `18a327ec494a99feb4fb2567e0970794f980a51da5cb64dec48bc2fe1fe14555` (82.3 MB).
- QC (both files): 120.0 s, 3600 frames, 0 decode errors, no freezes > 1 s, -14.1 LUFS, true peak -1.4 dBTP, longest near-still 1.27 s, first 10 s all motion, 2 chimes (87.75 s, 98.2 s; audio unchanged). The frame-1 hook "SOLOMON'S BRONZE SEA / HELD 2,000 BATHS. WHY?" is over the moving shot. Overlays are unchanged, so every digit is still in Nunito. Endings: YT "Subscribe for the next Bible mystery", TikTok "Follow for the next Bible mystery". Contact sheet (24 frames, every 5 s) checked: no clipping, popping, washed-out shots or text collisions. New contact sheet `qc_contact.jpg`; hook sheet `deliverables/review/pillars_p011_sea_hook3s.jpg`.
- R2 (public SHA256 verified): `pillars_p011_sea_2684d34d.mp4`, `pillars_p011_sea_tt_18a327ec.mp4`. The old objects are kept.
- Buffer: the same posts were edited in place. The asset was uploaded from the new R2 URLs, and Buffer's copy matches the SHA256. Time, text, title and metadata are unchanged and were read back OK.
  - YouTube `6b385c216f411e80c7ce86e3`, 2027-01-10 03:30 UTC, asset `6b3897cf6e8ec2f4b155350b`.
  - TikTok `6b385c2257624d7ef713fd9e`, 2027-01-10 04:30 UTC, asset `6b3897d33334fdbea48f7743`.
- Still weak: the oxen stand very close together (spacing unchanged, so labels and anchors stay put); the forelegs show a soft crease where they meet the chest.
