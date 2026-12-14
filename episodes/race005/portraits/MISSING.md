# race005 portraits: status (reserve race, NT names; not scheduled)

The renderer loads faces from `episodes/race005/portraits/<Name>.png` first, then from `episodes/race001/portraits/`.

**Faces reused from race001** ($0): Peter, Paul, Moses, Abraham, David, Elijah, Isaac, Solomon.

**Group bars:** the bar is several people with one name, so it never gets one person's face. These show a code-drawn group
emblem with an "Every X, grouped" subtitle and need no portrait:
- John, Simon, Herod, James, Joseph, Philip and Jacob (`group`);
- Mary (`group_w`).

## AI portraits (generated 2026-12-14, $0.72)
Owner approved about $0.72: exactly 9 images at $0.08, no redos. All 9 were generated once and all 9 passed the visual
check (right sex and age, realistic, no text or watermark, no extra limbs, modest period dress, matches the race001 set), so
no name keeps the code-drawn "man" emblem. Ledger: `episodes/verse/ai/ledger.json`, tags `race005_<Name>`, $0.08 each,
total $0.72 (ledger total 36.78 -> 37.50; the fal.py cap was raised to 37.50 for this batch and now equals the spend).

Raw 1024x1024 files are in `raw/`; `make_portraits.py` cuts the 512x512 face-centred squares (700 px square, eyes 40% from
the top, eye centres picked by eye). Prompts are in `episodes/race005/make_portraits.py`. Contact sheet:
`deliverables/review/race005_portraits_sheet.png`.

| Name | Who | Portrait |
|---|---|---|
| Pilate | Pontius Pilate, Roman governor | clean-shaven Roman, late 40s, cropped grey hair, white toga with purple-red border, praetorium colonnade |
| Isaiah | the prophet | about 50, dark beard streaked grey, striped head cloth, brown wool mantle, Jerusalem walls |
| Jonah | the prophet | about 40, windswept hair, untidy dark beard, salt-stained cloak, Nineveh's walls |
| Zebedee | father of James and John | Galilean fisherman about 60, grey beard, head cloth, net in hand, boats on the Sea of Galilee |
| Perez | son of Judah (Matthew 1) | young man about 25, short dark beard, curly hair, smiling, tents and flocks in Canaan |
| Hezron | son of Perez (Matthew 1) | about 70, long white beard, cream head cloth, Goshen houses |
| Amminadab | ancestor of David (Matthew 1) | about 45, black beard with a little grey, dark blue-grey head cloth, wilderness camp |
| Nahshon | ancestor of David (Matthew 1) | about 35, thick dark beard, head cloth, tribal sash, desert tents and a lion banner |
| Salmon | father of Boaz (Matthew 1) | about 30, short brown beard, linen head cloth, ochre tunic, Bethlehem hills |

To replace a face, drop a square PNG named `<Name>.png` here and re-render. No code change is needed.
