# pillars_p002_reigns: sources

"Who Reigned the Longest?" Years each king of David's line reigned. Pillar height is proportional to years reigned. Every number was checked against the World English Bible (`data/bible/engwebp_vpl.txt`) with `tools/scripture.py` (`lookup`) on 2026-12-13. Numbers are the lengths the text gives; scholars debate co-regencies (e.g. Uzziah with Jotham, Manasseh with Hezekiah), which the video does not go into.

| Pillar | Years | Reference | WEB text |
|---|---|---|---|
| Rehoboam | 17 | 1 Kings 14:21 | "…Rehoboam was forty-one years old when he began to reign, and he reigned seventeen years in Jerusalem…" |
| Jehoshaphat | 25 | 1 Kings 22:42 | "Jehoshaphat was thirty-five years old when he began to reign; and he reigned twenty-five years in Jerusalem." |
| Hezekiah | 29 | 2 Kings 18:2 | "He was twenty-five years old when he began to reign, and he reigned twenty-nine years in Jerusalem." (Hezekiah named in 18:1) |
| Josiah | 31 | 2 Kings 22:1 | "Josiah was eight years old when he began to reign, and he reigned thirty-one years in Jerusalem." |
| David | 40 | 1 Kings 2:11 (also 2 Samuel 5:4–5) | "The days that David reigned over Israel were forty years; he reigned seven years in Hebron, and he reigned thirty-three years in Jerusalem." |
| Solomon | 40 | 1 Kings 11:42 | "The time that Solomon reigned in Jerusalem over all Israel was forty years." |
| Asa | 41 | 1 Kings 15:10 | "He reigned forty-one years in Jerusalem." (Asa named in 15:9) |
| Uzziah | 52 | 2 Chronicles 26:3 (as Azariah: 2 Kings 15:1–2) | "Uzziah was sixteen years old when he began to reign; and he reigned fifty-two years in Jerusalem." |
| Manasseh | 55 | 2 Kings 21:1; 2 Chronicles 33:1 | "Manasseh was twelve years old when he began to reign, and he reigned fifty-five years in Jerusalem." |

## Claims in the captions
- "LONGEST REIGN IN ISRAEL OR JUDAH": 55 years is the longest reign the Bible gives any king of Judah or of the northern kingdom. Next: Uzziah/Azariah 52; the longest in the north is Jeroboam II, 41 years (2 Kings 14:23). Saul: the WEB reads "forty-two years" in 1 Samuel 13:1 (the Hebrew number there is damaged) and Acts 13:21 gives forty; below 55 either way.
- "EVIL KING, YET HE REPENTED · 2 CHR 33": 2 Chronicles 33:2 "He did that which was evil in the LORD's sight…"; 33:9 "…so that they did more evil than did the nations whom the LORD destroyed…"; 33:12–13 "When he was in distress, he begged the LORD his God, and humbled himself greatly… He prayed to him; and he was entreated by him, and heard his supplication… Then Manasseh knew that the LORD was God."

Hook (frame 1): "55 YEARS". Order on screen (ascending): Rehoboam 17, Jehoshaphat 25, Hezekiah 29, Josiah 31, David 40, Solomon 40, Asa 41, Uzziah 52, Manasseh 55.
Ruler on the hero pillar: 10 YRS … 40 YRS, same scale as the pillars.
Before the 2026-12-13 re-render: no faces or AI images, only labels, numbers and small emblems made from 3D primitives (crowns, sword, star, scroll, harp, temple).

## Build (code; $0 apart from the pictures below)
- `blender -b -P tools/pillars/pillars.py -- episodes/pillars/p002_reigns/data.json FRAMES_DIR --samples 8`
- `python3 tools/pillars/finish.py episodes/pillars/p002_reigns/data.json FRAMES_DIR deliverables/review/videos/pillars_p002_reigns.mp4`
- `python3 tools/pillars/qc.py VIDEO episodes/pillars/p002_reigns/qc_contact.jpg` → `qc.json`

## Pictures on the pillars (2026-12-13 re-render)

Owner feedback: the pillars "all look the same, just a gold race". Each pillar now carries a framed picture standing on its cap, flush with the front face, and its own stone/metal tint (left to right: porphyry, lapis, verdigris, marble, bronze, amethyst, jade, silver, gold (hero)). Pictures are emissive in the render so they read on a phone; no halo over the evil king or the idol (p001/p002); the emblems are gone where a picture stands.

New images: 6 × $0.08 = **$0.48**, generated once each, no retries (fal.ai, the same image model as the race portraits, via `tools/fal_gen.py image OUT "prompt" --ar 1:1`; ledger `episodes/_lab/ai_test/ledger.json`). Raw 1024x1024 files are in `episodes/pillars/portraits/raw/`; `episodes/pillars/portraits/make_pictures.py` cuts the 640x640 squares ($0 to re-run). Each was checked by eye: no text, no extra limbs, era-appropriate dress and setting.

| Pillar | Picture file | Source | Cost |
|---|---|---|---|
| Rehoboam | `episodes/pillars/portraits/Rehoboam.png` (raw `raw/Rehoboam.png`) | generated, prompt below | $0.08 |
| Jehoshaphat | `episodes/pillars/portraits/Jehoshaphat.png` (raw `raw/Jehoshaphat.png`) | generated, prompt below | $0.08 |
| Hezekiah | `episodes/race001/portraits/Hezekiah.png` | reused race001 portrait (already paid) | $0 |
| Josiah | `episodes/pillars/portraits/Josiah.png` (raw `raw/Josiah.png`) | generated, prompt below | $0.08 |
| David | `episodes/race001/portraits/David.png` | reused race001 portrait (already paid) | $0 |
| Solomon | `episodes/race001/portraits/Solomon.png` | reused race001 portrait (already paid) | $0 |
| Asa | `episodes/pillars/portraits/Asa.png` (raw `raw/Asa.png`) | generated, prompt below | $0.08 |
| Uzziah | `episodes/pillars/portraits/Uzziah.png` (raw `raw/Uzziah.png`) | generated, prompt below | $0.08 |
| Manasseh (king of Judah) | `episodes/pillars/portraits/KingManasseh.png` (raw `raw/KingManasseh.png`) | generated, prompt below | $0.08 |

Prompts (verbatim):

- **Rehoboam**: Photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, warm late-afternoon light, shallow depth of field, softly blurred background, natural skin texture, no text, no letters, square 1:1, face centred. King Rehoboam of Judah in his early forties, son of Solomon, proud stubborn expression, neat black beard, gold crown, rich crimson-and-gold royal robe, Jerusalem palace stonework softly blurred behind (1 Kings 12).
- **Jehoshaphat**: Photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, warm late-afternoon light, shallow depth of field, softly blurred background, natural skin texture, no text, no letters, square 1:1, face centred. King Jehoshaphat of Judah in his fifties, devout and steady, greying dark beard, calm resolute eyes, gold crown, deep blue royal robe with gold trim, Jerusalem stonework softly blurred behind (2 Chronicles 17).
- **Josiah**: Photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, warm late-afternoon light, shallow depth of field, softly blurred background, natural skin texture, no text, no letters, square 1:1, face centred. King Josiah of Judah as a young man in his twenties, earnest reverent face, short dark beard, simple gold circlet, white-and-blue royal robe, holding an old scroll of the Law, temple stonework softly blurred behind (2 Kings 22).
- **Asa**: Photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, warm late-afternoon light, shallow depth of field, softly blurred background, natural skin texture, no text, no letters, square 1:1, face centred. King Asa of Judah, an older king in his sixties, white-streaked beard, stern faithful face, gold crown, olive-green and gold royal robe, Jerusalem walls softly blurred behind (1 Kings 15).
- **Uzziah**: Photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, warm late-afternoon light, shallow depth of field, softly blurred background, natural skin texture, no text, no letters, square 1:1, face centred. King Uzziah of Judah in his fifties, strong builder-king, trimmed greying beard, confident face, gold crown, purple-and-gold royal robe, stone watchtowers of Jerusalem softly blurred behind (2 Chronicles 26).
- **KingManasseh**: Photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, warm late-afternoon light, shallow depth of field, softly blurred background, natural skin texture, no text, no letters, square 1:1, face centred. King Manasseh of Judah, a crowned king in his forties, heavy brows, hard proud unsmiling face, black beard, ornate gold crown, dark crimson royal robe, dim palace with braziers softly blurred behind (2 Kings 21). An ordinary human king, no halo, no glow.

Numbers: every label shows its real final number from the moment it is visible (no count-up, so no intermediate values such as "7" for Goliath). The hero shows "???" until the camera finds its top (the second chime), then its real number.
