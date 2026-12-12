# race002 portraits: status

The renderer (`tools/race/race.py`) loads `episodes/race002/portraits/<Name>.png` for each bar and for the leader
spotlight. race002 sets `placeholder: "cameo"`: a woman with no portrait is drawn as an ivory cameo of a veiled woman on
her own bar colour, with her initial on a small gold plate. It is meant to look like a deliberate design, not a missing picture.
To fill a slot, drop a square PNG (at least 512x512, face centred, eyes about 40% from the top) named exactly as below and
re-render. No code change is needed.

**Scope.** This covers every name that appears in the Short's top 10 at any moment (28 names), plus every spotlight leader.
The leaders, in order, are Eve, Adah, Sarai, Sarah, Rachel, Esther, and at the end Sarah again ("Sarah + Sarai").

## Already filled (copied from episodes/race001/portraits, $0)
Eve, Sarah, Sarai, Rebekah, Rachel, Leah (copied by make_portraits.py).

## AI-generated (2026-12-11)
12 images at $0.08 each = **$0.96** (owner: "Approved for all faces if it's under a dollar"; see episodes/verse/ai/ledger.json,
tags `race002_<Name>`), no redos. Raw 1024x1024 files are in `raw/`; `episodes/race002/make_portraits.py` cuts the 512x512
face-centred squares from them and copies the six race001 women (re-running it is free and gives the same files).
Each raw file was checked by eye: right sex and age, realistic, no text or watermark, no extra limbs, modest period dress,
a head covering (Jezebel: a royal headdress), and a match with the race001 photoreal set.
Picked by screen time: the seven named by the owner, then Milcah (16.5 s in the Short's top 10), Hagar (16.5 s), Zillah (13.9 s),
Naamah (13.0 s) and, with the unused redo slot, Iscah (10.7 s).

| Name | Raw file | Cost | Description used (added to the house-style prompt below) |
|---|---|---|---|
| Esther | raw/Esther.png | $0.08 | Young Jewish queen of Persia (Esther 5:1), about 25, jewelled long veil and slender gold crown, high-necked deep-blue and gold royal robe, composed and resolute, Persian palace columns behind. |
| Adah | raw/Adah.png | $0.08 | Lamech's wife (Gen 4:19-20), twenties, dark braided hair under an undyed wool head cloth, plain wool dress, tents and herds behind. |
| Mary | raw/Mary.png | $0.08 | Mary of Nazareth (Luke 1:27), about sixteen, gentle and thoughtful, cream and pale-blue linen head covering, plain wool dress, stone house behind. The bar is every Mary together; the spotlight subtitle still says "Every Mary, grouped". |
| Zeruiah | raw/Zeruiah.png | $0.08 | David's sister, mother of Joab (1 Chr 2:16), a Bethlehem matron in her forties, dark hair with grey under a brown wool head covering, hills of Judah behind. |
| Tamar | raw/Tamar.png | $0.08 | Tamar the daughter of David (2 Sam 13:18), a young princess, grave face, light veil, richly coloured long robe, Jerusalem courtyard behind. The bar is three women; the subtitle says "Three women". |
| Jezebel | raw/Jezebel.png | $0.08 | Phoenician queen of Israel in her forties (2 Kgs 9:30), painted eyes, gold and jewelled royal headdress, high-necked long-sleeved purple robe, proud and cold; fully and modestly dressed. |
| Naomi | raw/Naomi.png | $0.08 | Widow from Bethlehem (Ruth 1:22), about sixty, kind lined face, grey hair under a dark wool head covering, barley fields behind. |
| Milcah | raw/Milcah.png | $0.08 | Nahor's wife, Rebekah's grandmother (Gen 11:29), sixties, grey hair under a striped head covering, mud-brick houses behind. (The bar is two women; the subtitle says "Two women".) |
| Hagar | raw/Hagar.png | $0.08 | Sarai's Egyptian servant (Gen 16:7), twenties, dark brown skin, plain linen head cloth, wilderness spring behind. |
| Zillah | raw/Zillah.png | $0.08 | Lamech's second wife (Gen 4:22), twenties, russet wool head cloth, plain wool dress, a forge's glow behind. |
| Naamah | raw/Naamah.png | $0.08 | Tubal Cain's sister (Gen 4:22), about eighteen, light linen head cloth, simple woven dress, early settlement behind. |
| Iscah | raw/Iscah.png | $0.08 | Haran's daughter, Milcah's sister (Gen 11:29), about twenty, pale head cloth, mud-brick city of Ur behind. |

Contact sheet of every slot: deliverables/review/race002_portraits_sheet.png.

## Still missing: 10 names (cameo emblem; about $0.80 at $0.08 each; not approved)
All ten are on screen in the Short's top 10 for under 7 s each (Bilhah 6.8 s, Dinah 5.4, Zilpah 3.5, Michal 2.7, Miriam 1.2,
Keturah 0.7, Abigail 0.7, Hannah 0.5, Ruth 0.3, Deborah 0.2). They keep the cameo placeholder.

**House style.** Match the race001 photoreal set. Add the one-line description to this prompt:
> photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, modest period clothing, warm late-afternoon light,
> shallow depth of field, softly blurred background, natural skin texture, no text, square 1:1, face centred.

Most of the women wear a head covering, as in the existing Sarah, Sarai, Rebekah, Rachel and Leah.

1. **Keturah**: Abraham's later wife, a woman in her thirties, calm face, dark hair under an indigo head covering, tents behind (Gen 25:1).
2. **Bilhah**: Rachel's servant, a young woman, shy, careful face, dark hair under a plain wool head cloth, sheepfold behind (Gen 30:3).
3. **Zilpah**: Leah's servant, a young woman, warm and steady expression, dark hair under an undyed head cloth, tent interior behind (Gen 30:9).
4. **Dinah**: Jacob's daughter, about sixteen, dark hair under a light veil, embroidered dress, the town of Shechem blurred behind (Gen 34:1).
5. **Miriam**: Moses' sister, an older prophetess of about eighty, joyful lined face, grey hair under a light head covering, a tambourine in hand, the sea shore behind (Exo 15:20).
6. **Deborah**: prophet and judge, in her forties, wise and commanding face, dark hair under a deep-green head covering, a palm tree behind (Judg 4:5).
7. **Ruth**: a young Moabite widow, in her twenties, gentle determined face, dark hair under a simple head covering, an armful of barley, fields behind (Ruth 2:2).
8. **Hannah**: Samuel's mother, in her twenties to thirties, tear-bright eyes, quiet hopeful face, dark hair under a cream head covering, the Shiloh sanctuary blurred behind (1 Sam 1:10).
9. **Abigail**: Nabal's wife, later David's wife: a beautiful, intelligent woman in her twenties to thirties (1 Sam 25:3), dark hair under a fine head covering, a laden donkey blurred behind.
10. **Michal**: Saul's daughter and David's first wife, in her twenties, a princess with dark hair, gold earrings and a fine veil, a palace window behind (2 Sam 6:16).

If these are generated, the disclosure in `episodes/race002/publish.json` already says the portraits are AI-generated artistic impressions.
