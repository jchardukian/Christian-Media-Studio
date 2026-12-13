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
- "HE DID GREAT EVIL, YET HE REPENTED · 2 CHR 33": 2 Chronicles 33:2 "He did that which was evil in the LORD's sight…"; 33:9 "…so that they did more evil than did the nations whom the LORD destroyed…"; 33:12–13 "When he was in distress, he begged the LORD his God, and humbled himself greatly… He prayed to him; and he was entreated by him, and heard his supplication… Then Manasseh knew that the LORD was God."

Hook (frame 1): "55 YEARS". Order on screen (ascending): Rehoboam 17, Jehoshaphat 25, Hezekiah 29, Josiah 31, David 40, Solomon 40, Asa 41, Uzziah 52, Manasseh 55.
Ruler on the hero pillar: 10 YRS … 40 YRS, same scale as the pillars.
No faces or AI images: labels, numbers and small emblems made from 3D primitives (crowns, sword, star, scroll, harp, temple).

## Build (all $0, code only)
- `blender -b -P tools/pillars/pillars.py -- episodes/pillars/p002_reigns/data.json FRAMES_DIR --samples 8`
- `python3 tools/pillars/finish.py episodes/pillars/p002_reigns/data.json FRAMES_DIR deliverables/review/videos/pillars_p002_reigns.mp4`
- `python3 tools/pillars/qc.py VIDEO episodes/pillars/p002_reigns/qc_contact.jpg` → `qc.json`
