# race002 portraits: status

The renderer (`tools/race/race.py`) loads `episodes/race002/portraits/<Name>.png` for each bar and for the leader
spotlight. race002 sets `placeholder: "cameo"`: a woman with no portrait is drawn as an ivory cameo of a veiled woman on
her own bar colour, with her initial on a small gold plate. It is meant to look like a deliberate design, not a missing picture.
To fill a slot, drop a square PNG (at least 512x512, face centred, eyes about 40% from the top) named exactly as below and
re-render. No code change is needed.

**Scope.** This covers every name that appears in the Short's top 10 at any moment (28 names), plus every spotlight leader.
The leaders, in order, are Eve, Adah, Sarai, Sarah, Rachel, Esther, and at the end Sarah again ("Sarah + Sarai").

## Already filled (copied from episodes/race001/portraits, $0)
Eve, Sarah, Sarai, Rebekah, Rachel, Leah.

## Still missing: 22 names (about $1.76 at $0.08 each; nothing generated, no money spent)

**House style.** Match the race001 photoreal set. Add the one-line description to this prompt:
> photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, modest period clothing, warm late-afternoon light,
> shallow depth of field, softly blurred background, natural skin texture, no text, square 1:1, face centred.

Most of the women wear a head covering, as in the existing Sarah, Sarai, Rebekah, Rachel and Leah.

**Grouped names.** A bar is one NAME, so a few bars stand for several women. Each line below says which woman the portrait
shows. For Mary in particular, one face would suggest one woman. Mary of Nazareth has the most of the 54 mentions (19), but
keeping the cameo for Mary is also a fair choice. The owner should decide.

### Priority 1: spotlight leaders
1. **Esther**: the final leader, on screen in the spotlight for about 20 s. A young Jewish queen of Persia, dark hair under a
   jewelled veil and a slender gold crown, deep-blue and gold royal robe, composed and resolute expression, Persian palace
   columns softly blurred behind (Esther 5:1).
2. **Adah**: leads at 0:01 (tied with Zillah). Lamech's wife in the earliest generations, in her twenties, dark braided hair under a
   simple undyed wool head cloth, plain wool dress, tents and herds of the first herdsmen blurred behind (Gen 4:19-20).

### Priority 2: the final top 10
3. **Mary**: if a face is wanted, Mary of Nazareth: a young Galilean woman of about sixteen, gentle and thoughtful face,
   cream and pale-blue linen head covering, plain wool dress, a Nazareth stone house blurred behind (Luke 1:27). (Grouped name; see the note above.)
4. **Zeruiah**: David's sister and mother of Joab, Abishai and Asahel (1 Chr 2:16). A Bethlehem matron in her forties, strong
   weathered face, dark hair with grey under a brown wool head covering, hills of Judah behind.
5. **Tamar**: three women share the name. Show Tamar the daughter of David, who has 14 of the 23 mentions (Judah's daughter-in-law has 8, Absalom's daughter 1): a young princess
   with a beautiful, grave face, dark hair, a richly coloured long robe (2 Sam 13:18), and a light veil.
6. **Jezebel**: a Phoenician queen of Israel in her forties, painted eyes and an elaborate headdress (2 Kgs 9:30), purple
   robe and gold jewellery, proud and cold expression, palace window light. Still modest dress.
7. **Naomi**: an older widow from Bethlehem, about sixty, kind lined face showing grief and warmth, grey hair under a dark
   wool head covering, barley fields behind (Ruth 1:22).

### Priority 3: in the Short's top 10 for part of the race (in order of appearance)
8. **Zillah**: Lamech's second wife, in her twenties, dark hair under a russet wool head cloth, plain wool dress, a forge's glow blurred behind (Gen 4:22).
9. **Naamah**: Tubal Cain's sister, a young woman of about eighteen, dark hair under a light linen head cloth, simple woven dress, early settlement blurred behind (Gen 4:22).
10. **Milcah**: Nahor's wife and Rebekah's grandmother, in her sixties, dignified face, grey hair under a striped head covering, Haran's mud-brick houses behind (Gen 11:29).
11. **Iscah**: Haran's daughter and Milcah's sister, a young woman, dark hair under a pale head cloth, Ur of the Chaldeans blurred behind (Gen 11:29).
12. **Hagar**: Sarai's Egyptian servant, in her twenties, dark skin, dark hair under a plain linen head cloth, wilderness and a spring behind (Gen 16:7).
13. **Keturah**: Abraham's later wife, a woman in her thirties, calm face, dark hair under an indigo head covering, tents behind (Gen 25:1).
14. **Bilhah**: Rachel's servant, a young woman, shy, careful face, dark hair under a plain wool head cloth, sheepfold behind (Gen 30:3).
15. **Zilpah**: Leah's servant, a young woman, warm and steady expression, dark hair under an undyed head cloth, tent interior behind (Gen 30:9).
16. **Dinah**: Jacob's daughter, about sixteen, dark hair under a light veil, embroidered dress, the town of Shechem blurred behind (Gen 34:1).
17. **Miriam**: Moses' sister, an older prophetess of about eighty, joyful lined face, grey hair under a light head covering, a tambourine in hand, the sea shore behind (Exo 15:20).
18. **Deborah**: prophet and judge, in her forties, wise and commanding face, dark hair under a deep-green head covering, a palm tree behind (Judg 4:5).
19. **Ruth**: a young Moabite widow, in her twenties, gentle determined face, dark hair under a simple head covering, an armful of barley, fields behind (Ruth 2:2).
20. **Hannah**: Samuel's mother, in her twenties to thirties, tear-bright eyes, quiet hopeful face, dark hair under a cream head covering, the Shiloh sanctuary blurred behind (1 Sam 1:10).
21. **Abigail**: Nabal's wife, later David's wife: a beautiful, intelligent woman in her twenties to thirties (1 Sam 25:3), dark hair under a fine head covering, a laden donkey blurred behind.
22. **Michal**: Saul's daughter and David's first wife, in her twenties, a princess with dark hair, gold earrings and a fine veil, a palace window behind (2 Sam 6:16).

If these are generated, the disclosure in `episodes/race002/publish.json` already says the portraits are AI-generated artistic impressions.
