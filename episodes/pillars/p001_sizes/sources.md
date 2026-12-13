# pillars_p001_sizes: sources

"Bible Sizes, to Scale". Pillar height is proportional to the size in feet. Every biblical number was checked against the World English Bible (`data/bible/engwebp_vpl.txt`) with `tools/scripture.py` (`lookup`) on 2026-12-13.

## The conversion (shown on screen)
The Bible gives these sizes in **cubits** (forearm lengths). The video converts at **1 cubit ≈ 18 inches (about 45 cm)**, the most common estimate, and says so in the header ("1 cubit ≈ 18 inches (about 45 cm)"). The cubit was not one fixed length: estimates run from about 17.5 in (common cubit) to about 20.6 in (royal/long cubit). The Bible itself shows more than one standard: 2 Chronicles 3:3 gives the temple "by cubits after the first measure", and Ezekiel 40:5 uses a cubit "and a hand width". At a long cubit every size here is about 15% larger; the order does not change. A **span** is taken as half a cubit (9 in).

| Pillar | Cubits | Feet (at 18 in) | Reference | WEB text | Note |
|---|---|---|---|---|---|
| Goliath | 6½ (six cubits and a span) | 9¾ ft (2.97 m) | 1 Samuel 17:4 | "…Goliath of Gath, whose height was six cubits and a span went out." | **Text variant, labelled on the pillar:** the Hebrew (Masoretic) text, which the WEB follows, has six cubits and a span; the Greek Septuagint and the Dead Sea Scroll 4QSam(a) have *four* cubits and a span (4½ cubits ≈ 6¾ ft). The pillar reads "6½ CUBITS · 1 SAM 17:4" and "SOME OLD MSS: 4½ CUBITS (6¾ FT)". |
| Og's bed | 9 (length) | 13½ ft (4.1 m) | Deuteronomy 3:11 | "…his bedstead was a bedstead of iron… Nine cubits was its length, and four cubits its width, after the cubit of a man." | A **length**, not a height: the pillar's unit line says FEET LONG. |
| Cherubim | 10 | 15 ft (4.6 m) | 1 Kings 6:23 | "In the inner sanctuary he made two cherubim of olive wood, each ten cubits high." | |
| Most Holy Place | 20 | 30 ft (9.1 m) | 1 Kings 6:20 (name: 6:16) | "Within the inner sanctuary was twenty cubits in length, and twenty cubits in width, and twenty cubits in its height. He overlaid it with pure gold." / 6:16 "…an inner sanctuary, even for the most holy place." | A gold-covered cube (emblem). |
| Solomon's temple | 30 | 45 ft (13.7 m) | 1 Kings 6:2 | "The house which King Solomon built for the LORD had a length of sixty cubits, and its width twenty, and its height thirty cubits." | Height of the house. (2 Chronicles 3:4 gives the porch a height of 120; that is not used.) |
| Haman's gallows | 50 | 75 ft (22.9 m) | Esther 5:14; 7:9 | "Let a gallows be made fifty cubits high…" / "Behold, the gallows fifty cubits high, which Haman has made for Mordecai…" | Emblem is a scroll (the book of Esther), not a gallows. |
| Golden image | 60 | 90 ft (27.4 m) | Daniel 3:1 | "Nebuchadnezzar the king made an image of gold, whose height was sixty cubits and its width six cubits." | The hero. End captions: "60 CUBITS OF GOLD · DANIEL 3:1", then "3 MEN REFUSED TO BOW · DAN 3:18" (Shadrach, Meshach and Abednego, 3:12–18; 3:18: "we will not serve your gods or worship the golden image which you have set up"). |

Hook (frame 1): "90 FEET OF GOLD" (60 cubits × 18 in = 90 ft). "Of gold": Daniel 3:1 "an image of gold".
Order on screen (ascending): Goliath 9¾, Og's bed 13½, cherubim 15, Most Holy Place 30, temple 45, gallows 75, golden image 90.
Ruler on the hero pillar: 10 FT … 70 FT ticks, same scale as the pillars.
No faces or AI images: labels, numbers and small emblems made from 3D primitives (sword, bed, wings, gold cube, temple, scroll, a faceless robed statue).

## Build (all $0, code only)
- `blender -b -P tools/pillars/pillars.py -- episodes/pillars/p001_sizes/data.json FRAMES_DIR --samples 8` (Blender 4.0 Eevee, 1080x1920, 30 fps; 2 processes)
- `python3 tools/pillars/finish.py episodes/pillars/p001_sizes/data.json FRAMES_DIR deliverables/review/videos/pillars_p001_sizes.mp4`
- `python3 tools/pillars/qc.py VIDEO episodes/pillars/p001_sizes/qc_contact.jpg` → `qc.json`
