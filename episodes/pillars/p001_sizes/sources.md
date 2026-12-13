# pillars_p001_sizes: sources

"Bible Sizes, to Scale". Pillar height is proportional to the size in feet. Every biblical number was checked against the World English Bible (`data/bible/engwebp_vpl.txt`) with `tools/scripture.py` (`lookup`) on 2026-12-13.

## The conversion (shown on screen)
The Bible gives these sizes in **cubits** (forearm lengths). The video converts at **1 cubit ≈ 18 inches (about 45 cm)**, the most common estimate, and says so in the header ("1 cubit ≈ 18 inches (about 45 cm)"). The cubit was not one fixed length: estimates run from about 17.5 in (common cubit) to about 20.6 in (royal/long cubit). The Bible itself shows more than one standard: 2 Chronicles 3:3 gives the temple "by cubits after the first measure", and Ezekiel 40:5 uses a cubit "and a hand width". At a long cubit every size here is about 15% larger; the order does not change. A **span** is taken as half a cubit (9 in).

| Pillar | Cubits | Feet (at 18 in) | Reference | WEB text | Note |
|---|---|---|---|---|---|
| Goliath | 6½ (six cubits and a span) | 9¾ ft (2.97 m) | 1 Samuel 17:4 | "…Goliath of Gath, whose height was six cubits and a span went out." | **Text variant, labelled on the pillar:** the Hebrew (Masoretic) text, which the WEB follows, has six cubits and a span; the Greek Septuagint and the Dead Sea Scroll 4QSam(a) have *four* cubits and a span (4½ cubits ≈ 6¾ ft). The pillar reads "6½ CUBITS · 1 SAM 17:4" and "SOME OLD MSS: 4½ CUBITS (6¾ FT)". |
| Og's bed | 9 (length) | 13½ ft (4.1 m) | Deuteronomy 3:11 | "…his bedstead was a bedstead of iron… Nine cubits was its length, and four cubits its width, after the cubit of a man." | A **length**, not a height: the pillar's unit line says FEET LONG. |
| Cherubim | 10 | 15 ft (4.6 m) | 1 Kings 6:23 | "In the inner sanctuary he made two cherubim of olive wood, each ten cubits high." | |
| Most Holy Place | 20 | 30 ft (9.1 m) | 1 Kings 6:20 (name: 6:16) | "Within the inner sanctuary was twenty cubits in length, and twenty cubits in width, and twenty cubits in its height. He overlaid it with pure gold." / 6:16 "…an inner sanctuary, even for the most holy place." | Picture: the gold-lined inner room (generated). |
| Solomon's temple | 30 | 45 ft (13.7 m) | 1 Kings 6:2 | "The house which King Solomon built for the LORD had a length of sixty cubits, and its width twenty, and its height thirty cubits." | Height of the house. (2 Chronicles 3:4 gives the porch a height of 120; that is not used.) |
| Haman's gallows | 50 | 75 ft (22.9 m) | Esther 5:14; 7:9 | "Let a gallows be made fifty cubits high…" / "Behold, the gallows fifty cubits high, which Haman has made for Mordecai…" | Picture: a tall bare timber structure in a Persian courtyard, no people, no rope, nothing hanging (generated). |
| Golden image | 60 | 90 ft (27.4 m) | Daniel 3:1 | "Nebuchadnezzar the king made an image of gold, whose height was sixty cubits and its width six cubits." | The hero. End captions: "60 CUBITS OF GOLD · DANIEL 3:1", then "3 MEN REFUSED TO BOW · DAN 3:18" (Shadrach, Meshach and Abednego, 3:12–18; 3:18: "we will not serve your gods or worship the golden image which you have set up"). |

Hook (frame 1): "90 FEET OF GOLD" (60 cubits × 18 in = 90 ft). "Of gold": Daniel 3:1 "an image of gold".
Order on screen (ascending): Goliath 9¾, Og's bed 13½, cherubim 15, Most Holy Place 30, temple 45, gallows 75, golden image 90.
Ruler on the hero pillar: 10 FT … 70 FT ticks, same scale as the pillars.
Before the 2026-12-13 re-render: no faces or AI images, only labels, numbers and small emblems made from 3D primitives (sword, bed, wings, gold cube, temple, scroll, a faceless robed statue).

## Build (code; $0 apart from the pictures below)
- `blender -b -P tools/pillars/pillars.py -- episodes/pillars/p001_sizes/data.json FRAMES_DIR --samples 8` (Blender 4.0 Eevee, 1080x1920, 30 fps; 2 processes)
- `python3 tools/pillars/finish.py episodes/pillars/p001_sizes/data.json FRAMES_DIR deliverables/review/videos/pillars_p001_sizes.mp4`
- `python3 tools/pillars/qc.py VIDEO episodes/pillars/p001_sizes/qc_contact.jpg` → `qc.json`

## Pictures on the pillars (2026-12-13 re-render)

Owner feedback: the pillars "all look the same, just a gold race". Each pillar now carries a framed picture standing on its cap, flush with the front face, and its own stone/metal tint (left to right: bronze, iron, lapis, marble, verdigris, porphyry, gold (hero)). Pictures are emissive in the render so they read on a phone; no halo over the evil king or the idol (p001/p002); the emblems are gone where a picture stands.

New images: 7 × $0.08 = **$0.56**, generated once each, no retries (fal.ai, the same image model as the race portraits, via `tools/fal_gen.py image OUT "prompt" --ar 1:1`; ledger `episodes/_lab/ai_test/ledger.json`). Raw 1024x1024 files are in `episodes/pillars/portraits/raw/`; `episodes/pillars/portraits/make_pictures.py` cuts the 640x640 squares ($0 to re-run). Each was checked by eye: no text, no extra limbs, era-appropriate dress and setting.

| Pillar | Picture file | Source | Cost |
|---|---|---|---|
| Goliath | `episodes/pillars/portraits/Goliath.png` (raw `raw/Goliath.png`) | generated, prompt below | $0.08 |
| Og's bed | `episodes/pillars/portraits/OgsBed.png` (raw `raw/OgsBed.png`) | generated, prompt below | $0.08 |
| Cherubim | `episodes/pillars/portraits/Cherubim.png` (raw `raw/Cherubim.png`) | generated, prompt below | $0.08 |
| Most Holy Place | `episodes/pillars/portraits/MostHolyPlace.png` (raw `raw/MostHolyPlace.png`) | generated, prompt below | $0.08 |
| Solomon's temple | `episodes/pillars/portraits/SolomonsTemple.png` (raw `raw/SolomonsTemple.png`) | generated, prompt below | $0.08 |
| Haman's gallows | `episodes/pillars/portraits/HamansGallows.png` (raw `raw/HamansGallows.png`) | generated, prompt below | $0.08 |
| Golden image | `episodes/pillars/portraits/GoldenImage.png` (raw `raw/GoldenImage.png`) | generated, prompt below | $0.08 |

Prompts (verbatim):

- **Goliath**: Photoreal cinematic image, warm late-afternoon light, rich detail, ancient Near-Eastern setting, historically plausible, no text, no letters, no people unless stated, square 1:1, subject centred. Goliath the Philistine champion, a giant warrior shown from the waist up, bronze helmet, bronze scale armour, bronze javelin across his shoulders, thick dark beard, fierce face, Valley of Elah battlefield softly blurred behind (1 Samuel 17:4-7). Only this one man, two arms, natural anatomy.
- **OgsBed**: Photoreal cinematic image, warm late-afternoon light, rich detail, ancient Near-Eastern setting, historically plausible, no text, no letters, no people unless stated, square 1:1, subject centred. An enormous ancient bedstead made of dark forged iron (Deuteronomy 3:11), far longer than a man, heavy plain iron frame and legs with simple Bronze-Age rivets, standing in a dim stone hall, a small clay oil lamp on the floor beside it for scale. No people.
- **Cherubim**: Photoreal cinematic image, warm late-afternoon light, rich detail, ancient Near-Eastern setting, historically plausible, no text, no letters, no people unless stated, square 1:1, subject centred. The two great cherubim of olive wood overlaid with gold inside the Most Holy Place of Solomon's temple (1 Kings 6:23-28), standing side by side, their outstretched wings touching the walls and each other in the middle, dim interior lit by warm lamplight. No people.
- **MostHolyPlace**: Photoreal cinematic image, warm late-afternoon light, rich detail, ancient Near-Eastern setting, historically plausible, no text, no letters, no people unless stated, square 1:1, subject centred. Interior of the Most Holy Place of Solomon's temple, a cube-shaped room lined with cedar overlaid with pure gold (1 Kings 6:20), carved palm trees and open flowers on the walls, the ark of the covenant beneath two large golden cherubim, dim warm lamplight. No people.
- **SolomonsTemple**: Photoreal cinematic image, warm late-afternoon light, rich detail, ancient Near-Eastern setting, historically plausible, no text, no letters, no people unless stated, square 1:1, subject centred. Exterior of Solomon's temple in Jerusalem, a tall rectangular cut-stone sanctuary with a high porch and two great bronze pillars at the entrance (1 Kings 6-7), stone courtyard and bronze altar in front, golden late-afternoon light. No people.
- **HamansGallows**: Photoreal cinematic image, warm late-afternoon light, rich detail, ancient Near-Eastern setting, historically plausible, no text, no letters, no people unless stated, square 1:1, subject centred. A towering bare wooden pole structure of rough timber, about 75 feet tall, rising high above the courtyard of a wealthy Persian house in Susa (Esther 5:14), ominous dusk sky. No people, no rope, nothing hanging, not graphic.
- **GoldenImage**: Photoreal cinematic image, warm late-afternoon light, rich detail, ancient Near-Eastern setting, historically plausible, no text, no letters, no people unless stated, square 1:1, subject centred. A very tall, slender, plain gold statue of a standing robed figure with a simple featureless face on a stone base on the plain of Dura near Babylon (Daniel 3:1), about ten times taller than it is wide, seen from far away under hazy desert light, a tiny crowd of standing people at its base for scale. Plain and austere, not glorified, no worship, no bowing, no glow, no rays.

Numbers: every label shows its real final number from the moment it is visible (no count-up, so no intermediate values such as "7" for Goliath). The hero shows "???" until the camera finds its top (the second chime), then its real number.
