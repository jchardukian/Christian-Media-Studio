# race001 "Who's Named Most in the Bible?": QC report (v2, premium look)

Status: test build. Nothing was committed, pushed, uploaded, published or scheduled. No paid APIs were used, and no YouTube video was downloaded.

## Deliverables
- Short v2: deliverables/review/videos/race001_short_v2.mp4 (1080x1920, 30 fps, 54.67 s)
- Short contact sheet: deliverables/review/race001_short_v2_contact.png
- Long-form v2 (rendered after the Short looked right): deliverables/review/videos/race001_long_v2.mp4 (1920x1080, 30 fps, 5:15)
- Long-form contact sheet: deliverables/review/race001_long_v2_contact.png
- Full-res stills, in the scratchpad /tmp/claude-0/-home-user-Christian-Media-Studio/6ec3f952-d64a-59b7-90c5-90a2381707f0/scratchpad/:
  - race001_short_v2_still_1_early_abraham_new_leader.png
  - race001_short_v2_still_2_mid_david_takes_lead_1chronicles.png
  - race001_short_v2_still_3_finale_jesus_incl_christ.png
- Portrait slots: episodes/race001/portraits/ (11 crops) plus MISSING.md
- v1 kept for comparison: deliverables/review/videos/race001_short_v1.mp4

## Data (unchanged)
- Text: WEB, 66 books.
- Counting rules: whole word, case-sensitive, possessive-aware, people only.
- Excluded: Israel, Judah, God and LORD.
- Final top 12: David 1,139; Jesus 979; Moses 857; Saul 424; Jacob 386; Aaron 352; Solomon 306; Abraham 251; Joseph 251; Joshua 222; Peter 162; Paul 161.
- "Christ" appears 561 times. Jesus or Christ, with "Jesus Christ" counted once, totals 1,290. The extension is always labelled "Jesus (incl. 'Christ')"; in the spotlight the subtitle reads "Incl. the title 'Christ'".
- The hook "David is named more often than Jesus" holds for names as written.
- Grep spot-check, regex over the 66 books, matches the CSV: David 1,139, Moses 857, Saul 424.

## What changed (v1 to v2)
- **Faces.**
  - Every bar ends in a circular portrait about 1.36x the bar height, with a gold ring and a soft shadow.
  - Portraits load from episodes/race001/portraits/<Name>.png. All are graded with one warm grade and a vignette so they sit in the same light.
  - Names without a portrait get a bronze medallion with an embossed initial.
- **Leader spotlight.**
  - A large hero portrait of the current #1 (Short: upper middle, y 430 to 750, above the chart; long-form: the right third).
  - Name in Fraunces, a neutral subtitle (e.g. "King of Israel", "Lawgiver", "Patriarch"), a large gold-gradient counting number, and "TIMES NAMED".
  - The leader is debounced (it must hold for 0.5 s).
  - On a change: the glow pulses, a light sweep and flare cross the portrait, the old portrait crossfades and pushes out, and a "NEW LEADER" ribbon pops.
  - At all times: a slow push-in and parallax wander on the portrait, a rotating gold arc on the outer ring, and drifting light particles in two layers.
- **Sound.** Each spotlight change gets a soft whoosh into a low impact, timed to the renderer's own debounced changes. Overtake chimes are kept. If an overtake lands on a lead change, it keeps its chime and drops its whoosh.
- **Styling.**
  - Jewel-tone bars: a deep-to-bright gradient, top gloss, bevel, soft drop shadow, and rounded ends. A light sheen runs on the leader's bar.
  - New palette: David gold, Jesus crimson, Moses amber, Saul sapphire, Jacob emerald, Aaron amethyst, and others.
  - Cinematic backdrop: a channel photo per section, heavily blurred, darkened and warm-graded, with vignette, light rays, film grain and slow parallax. Backdrops crossfade on section change.
- **Section headers** with animated transitions: Beginnings & Patriarchs, The Exodus, The Promised Land, The Kings, Return from Exile, Poetry & Wisdom, The Prophets, The Gospels, The Early Church, The Letters, The Revelation.
- **Book name.** Shown large, with a slide and fade transition.
- **Timeline.** A refined OT to NT strip with a gold-to-cream fill, a testament divider, book ticks and a glowing marker.
- **Chart details.** Fraunces rank numerals and dotted gridlines.
- **Camera.** The whole frame drifts slowly and "breathes"; there is a push-in after the race ends.
- **Short layout.** Top 10 (was 12) to make room for the spotlight.
- **Narration, captions, music and mix are kept.** Captions are drawn after the camera move, below the chart (baseline y 1600), so they never collide with the chart or the hero.
- **Fixes.**
  - Ghost "motion trail" pills were removed because they read as artifacts.
  - Labels soften while a row is flying past.
  - Fixed a PIL quirk where alpha-0 text drew opaque.
  - The Short now dwells on 1 Chronicles while "In First Chronicles, David finally passes Moses" is spoken (it used to flash past in 0.25 s). It does the same on Colossians to 1 Thessalonians for "In First Thessalonians, he passes Moses". These are timeline syncs only; no words changed.
- **Disclosure.** publish.json no longer says "no AI images". It now discloses AI-generated portraits as artistic impressions, in both descriptions, the TikTok caption and the altered/synthetic flag.

## Portraits: real vs placeholder
Real portraits are crops of the channel's own existing AI images, at $0. Each crop was checked visually to show the right character.

| Name | Source and style |
|---|---|
| David | verse g7, photoreal. Shows young David (1 Samuel 17 set); see the note below. |
| Saul | verse g6, photoreal |
| Moses | verse x2, photoreal |
| Aaron | verse x7, photoreal |
| Jesus | verse m5, photoreal |
| Joshua | verse j6, photoreal |
| Peter | ep001 R_peter_jesus, illustrated style. Mismatched; replace. |
| Paul | ep004 R_paul, illustrated style. Mismatched; replace. |
| Caleb, Elijah, Elisha | Ready, but they never reach a top 12. |

- **David.** The portrait shows him young (the 1 Samuel 17 set). An adult "king" portrait would fit the "King of Israel" subtitle better.
- **Peter and Paul.** In the Short (top 10) they never appear. In the long-form they appear at #11 and #12 near the end.
- **Placeholders.** 29 names use the bronze medallion. This includes the first six spotlight leaders (Adam, Cain, Noah, Abram, Abraham, Jacob), so the Short's first ~14 s spotlight a medallion, not a face. That is the biggest remaining visual gap.

## MISSING list (full; also in episodes/race001/portraits/MISSING.md)
**House style to add to each line:** photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, warm late-afternoon light, shallow depth of field, softly blurred background, no text, square 1:1, face centred.

### Priority 1: spotlight leaders
- Adam: the first man, in his thirties, dark tousled hair and short beard, simple animal-skin garment (Gen 3:21), garden greenery behind.
- Cain: Adam's elder son, a farmer in his twenties, weathered tanned face, dark curly hair and short beard, rough wool tunic, guarded troubled look, fields behind.
- Noah: elderly patriarch, long white beard, deeply lined kind face, rough brown robe, weathered ark timbers blurred behind.
- Abram: a man in his seventies setting out from Haran, grey-streaked beard, sun-darkened face, striped wool mantle and head cloth, caravan blurred behind. One portrait can serve Abram and Abraham.
- Abraham: a very old patriarch, long white beard, calm dignified face, cream-and-brown striped robe and head covering, starry dusk sky behind (Gen 15:5).
- Jacob: a patriarch in his prime, dark beard with first grey, watchful intelligent eyes, shepherd's staff, layered wool cloak, hills of Canaan behind.

### Priority 2: in the Short's top 10
- Joseph: a young Hebrew man raised to power in Egypt, clean-shaven in the Egyptian manner, linen garment and gold collar, calm intelligent face.
- Solomon: a king in his forties, trimmed dark beard, purple-and-gold robe, gold circlet, thoughtful wise expression, palace light.
- Isaac: a gentle middle-aged patriarch, brown beard, soft calm eyes, simple wool robe, evening field behind (Gen 24:63).
- Samuel: an aged prophet and judge, long grey beard, plain dark mantle, ram's-horn oil flask, solemn.
- Sarah: an elderly woman of great dignity, silver hair under a cream head covering, warm smile lines, tent interior behind. One portrait can serve Sarai and Sarah.
- Sarai: the same woman younger (about 65), dark hair with grey under a head covering, beautiful and composed (Gen 12:11).
- Esau: a rugged hunter, ruddy complexion, thick reddish hair and beard (Gen 25:25), bow over his shoulder, leather.
- Laban: a shrewd middle-aged herd owner, greying beard, sharp eyes, fine but practical robe, flocks behind.
- Lot: Abraham's nephew, middle-aged, dark beard, city clothes, worried expression, dusk sky behind.
- Rebekah: a young woman with a water jar at a well, dark hair under a light veil, kind confident face (Gen 24:15).
- Rachel: a young shepherdess, dark hair, beautiful features, plain wool dress and head covering, sheep at a well (Gen 29:9).
- Eve: the first woman, in her twenties, long dark hair, simple animal-skin garment, garden greenery behind.
- Abel: Adam's younger son, a shepherd in his late teens, gentle face, short dark hair, wool tunic, a lamb in his arms.
- Seth: Adam's third son, a young man, calm earnest face, dark hair and beard, simple tunic.
- Enoch: an old man of quiet holiness, white beard, serene upward gaze, simple robe, soft light (Gen 5:24).
- Balaam: a foreign seer, middle-aged, Mesopotamian robe and headdress, trimmed beard, uneasy eyes, donkey blurred behind.
- Joab: David's battle-hardened commander, forties, scarred face, short dark beard, bronze helmet, leather armour.
- Absalom: David's handsome son, young, very long thick dark hair (2 Sam 14:25-26), royal robe, proud expression.
- Jeremiah: a prophet, sorrowful eyes, dark beard, rough mantle, a wooden yoke on his shoulders (Jer 27:2).

### Priority 3: only in the long-form's top 12
- Eleazar: Aaron's son and successor as priest, forties, dark beard, white linen priestly robe and turban.
- Leah: Jacob's first wife, young, tender weak eyes (Gen 29:17), modest wool dress and head covering.
- Hezekiah: a king of Judah in his forties, dark beard, royal robe, simple gold crown, praying expression (2 Kings 20:2-3).
- Jonathan: Saul's son, a young warrior prince, short dark beard, leather armour, bow on his shoulder, loyal open face.

### Replacements
- Peter and Paul: photoreal replacements are needed for style match. Peter: a fisherman apostle, broad weathered face, curly grey-dark beard. Paul: a lean, balding, bearded apostle with intense eyes.
- Optional adult David: a king in his forties, red-brown beard, gold crown, royal robe.

Drop new PNGs in with the exact names and re-run tools/race/race.py. No code change is needed.

## QC numbers
| Check | Short v2 | Long v2 |
|---|---|---|
| Resolution / fps / frames | 1080x1920 / 30 / 1640 | 1920x1080 / 30 / 9451 |
| Duration | 54.67 s (under 60 s) | 5:15.0 |
| Decode errors | 0 | 0 |
| Frozen stretches (freezedetect -60 dB, 2 s) | none | none |
| Loudness | -14.2 LUFS, TP -1.6 dBTP, LRA 1.6 | -14.0 LUFS, TP -1.4 dBTP, LRA 1.7 |
| ASR (faster-whisper small.en) vs script | 109/111 (98.2%); diffs only "first" heard as "1" | 671/681 (98.5%); diffs are "first"/"1", Abram heard as Abraham, "lead" heard as "lade", "David's"/"David" |
| Hook at frame 0 | "Who's named most in the Bible?" | same |
| End card | "Follow for more", 2.3 s | "Which name surprised you most?", about 9 s |

- **Safe zone (Short).** The kicker sits at about y 270. The hero spans about y 420-775. Bars run y 1022-1508. The caption baseline is y 1600. All key text is between y 250 and 1600.
- **Lead changes in the Short:** Adam (shown after the hook), Cain 6.7 s, Noah 7.9 s, Abram 8.8 s, Abraham 9.5 s, Jacob 10.9 s, Moses 14.1 s, David 23.7 s, Jesus (incl. 'Christ') 50.6 s.

## Known limits / next
- The first six spotlight leaders are medallions until portraits exist. This is the main gap against "faces instead of writing".
- During the fast Genesis swaps, several rows overlap for a moment. Labels soften but can still crowd for about 1 s.
- The long-form v2 was rendered and passes QC, but was reviewed less deeply than the Short:
  - Its opening 20 s has a nearly empty chart (Genesis 3-4 have few names), as in v1.
  - One book-name transition (1 to 2 Corinthians) briefly overlaps when the race moves fast.
- Render time on this box: about 2.7 min for the Short and 15.5 min for the long-form (4 workers).
- Temp frames and .parts folders from this work were removed, and so were the no-audio intermediates. Other .parts folders under episodes/verse/ai/out are not from this task and were left alone.

## Files touched (uncommitted)
- **Modified:**
  - tools/race/race.py (v2 renderer)
  - tools/sfx_mix.py (race lead-change SFX)
  - episodes/race001/build_race.py (v2 config)
  - episodes/race001/entities.json (palette and subtitles)
  - episodes/race001/short.json (three timeline syncs; no text change)
  - episodes/race001/publish.json (disclosure, status, file paths)
- **New:**
  - episodes/race001/make_portraits.py
  - episodes/race001/portraits/ (11 PNGs and MISSING.md)
  - the v2 videos and contact sheets under deliverables/review/
