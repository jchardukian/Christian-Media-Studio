# race001 portraits: status

The renderer (`tools/race/race.py`) loads `episodes/race001/portraits/<Name>.png` for each bar and for the leader
spotlight. If the file is missing it draws a bronze medallion with the initial. To fill a slot, drop a square PNG
(at least 512x512, face centred, eyes about 40% from the top) named exactly as below and re-render. No code change is needed.

**Scope.** This lists every name that appears in the top 12 of the long-form or the top 10 of the Short at any moment (37 names),
plus every spotlight leader. The leaders, in order, are Adam, Cain, Noah, Abram, Abraham, Jacob, Moses, David, and Jesus (incl. 'Christ').

**House style for new portraits.** Match the existing photoreal set (David, Saul, Moses, Aaron, Jesus, Joshua):
> photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, warm late-afternoon light, shallow depth of
> field, softly blurred background, natural skin texture, no text, square 1:1, face centred.

Add the one-line description below to that prompt.

## Already filled (crops of the channel's existing images)
| Name | Source | Note |
|---|---|---|
| Saul | episodes/verse/ai/img/g6.png | Photoreal, crowned king. |
| Moses | episodes/verse/ai/img/x2.png | Photoreal, white-bearded (burning-bush set). |
| Aaron | episodes/verse/ai/img/x7.png | Photoreal. |
| Jesus | episodes/verse/ai/img/m5.png | Photoreal. |
| Joshua | episodes/verse/ai/img/j6.png | Photoreal. |
| Caleb, Elijah, Elisha | verse j6 / R_elijah / R_elisha | Ready but not currently in any top 12. |

## AI-generated (2026-12-11)
32 images at $0.08 each ($2.56 of the $3.50 approved; see episodes/verse/ai/ledger.json, tags `race001_<Name>`), no redos.
Raw 1024x1024 files are in `raw/`; `episodes/race001/make_portraits.py` cuts the 512x512 face-centred squares from them (re-running it is free and gives the same files).
Each was checked by eye for sex, age, realism, no text, modest dress for the women, and a match with the photoreal set.

| Name | Raw file | Description used |
|---|---|---|
| David | raw/KingDavid.png | Replaces the teenage David crop. King David in his forties, gold crown, full dark beard with a little grey, blue-and-crimson royal robe, Jerusalem stonework behind. |
| Peter | raw/Peter.png | Replaces the illustrated crop. Galilean fisherman in his late forties, curly grey-and-black hair and grey beard, rough wool tunic and mantle, Sea of Galilee behind. |
| Paul | raw/Paul.png | Replaces the illustrated crop. Man in his fifties, balding, long dark beard streaked with grey, dark traveller's cloak, scroll in hand, Roman-era street behind. |
| Adam | raw/Adam.png | The first man, in his thirties, strong and unadorned, dark tousled hair and short beard, simple animal-skin garment (Gen 3:21), garden greenery behind. |
| Cain | raw/Cain.png | Adam's elder son, a farmer in his twenties, weathered tanned face, dark curly hair and short beard, rough wool tunic, a troubled and guarded look, fields behind. |
| Noah | raw/Noah.png | An elderly patriarch, long white beard, deeply lined kind face, rough brown robe, with weathered timber of the ark softly blurred behind. |
| Abram | raw/Abram.png | A man in his seventies setting out from Haran, grey-streaked beard, sun-darkened face, striped wool mantle and head cloth, desert caravan blurred behind. The same man as Abraham, so one portrait can serve both. Made from the Abraham picture as a reference, so it is the same face, younger. |
| Abraham | raw/Abraham.png | A very old patriarch, long white beard, calm and dignified face, cream-and-brown striped robe and head covering, starry dusk sky behind (Gen 15:5). |
| Jacob | raw/Jacob.png | A patriarch in his prime, dark beard with first grey, intelligent watchful eyes, a shepherd's staff, layered wool cloak, hills of Canaan behind. |
| Joseph | raw/Joseph.png | A young Hebrew man raised to power in Egypt, clean-shaven in the Egyptian manner, linen garment and gold collar, calm intelligent face. |
| Solomon | raw/Solomon.png | A king in his forties, neatly trimmed dark beard, rich purple-and-gold robe, gold circlet, thoughtful wise expression, palace light. |
| Isaac | raw/Isaac.png | A gentle middle-aged patriarch, brown beard, soft calm eyes, simple wool robe, evening field behind (Gen 24:63). |
| Samuel | raw/Samuel.png | An aged prophet and judge, long grey beard, plain dark mantle, a ram's-horn oil flask in hand, solemn expression. |
| Sarah | raw/Sarah.png | An elderly woman of striking dignity, silver hair under a cream head covering, warm smile lines, tent interior behind. The same woman as Sarai, so one portrait can serve both. |
| Sarai | raw/Sarai.png | The same woman younger (about 65), dark hair with grey under a head covering, beautiful and composed (Gen 12:11). Made from the Sarah picture as a reference, so it is the same face, younger. |
| Esau | raw/Esau.png | A rugged hunter, ruddy complexion, thick reddish hair and beard (Gen 25:25), bow over his shoulder, outdoorsman's leather. |
| Laban | raw/Laban.png | A shrewd middle-aged herd owner, greying beard, sharp eyes, fine but practical robe, flocks behind. |
| Lot | raw/Lot.png | Abraham's nephew, a middle-aged man, dark beard, city clothes of Sodom, worried expression, dusk sky behind. |
| Rebekah | raw/Rebekah.png | A young woman with a water jar at a well, dark hair under a light veil, kind confident face (Gen 24:15). |
| Rachel | raw/Rachel.png | A young shepherdess, dark hair, beautiful features, plain wool dress and head covering, sheep at a well behind (Gen 29:9). |
| Eve | raw/Eve.png | The first woman, in her twenties, long dark hair, simple animal-skin garment, garden greenery behind. Modest sleeveless skin garment; checked by eye. |
| Abel | raw/Abel.png | Adam's younger son, a shepherd in his late teens, gentle face, short dark hair, wool tunic, a lamb in his arms. |
| Seth | raw/Seth.png | Adam's third son, a young man, calm earnest face, dark hair and beard, simple tunic. |
| Enoch | raw/Enoch.png | An old man of quiet holiness, white beard, serene upward gaze, simple robe, soft light around him (Gen 5:24). |
| Balaam | raw/Balaam.png | A foreign seer, middle-aged, Mesopotamian-style robe and headdress, trimmed beard, uneasy eyes; a donkey can be blurred behind. |
| Joab | raw/Joab.png | David's battle-hardened commander, forties, scarred face, short dark beard, bronze helmet and leather armour. |
| Absalom | raw/Absalom.png | David's handsome son, young, very long thick dark hair (2 Sam 14:25–26), fine royal robe, proud expression. |
| Jeremiah | raw/Jeremiah.png | A prophet in his thirties to fifties, sorrowful eyes, dark beard, rough mantle, a wooden yoke on his shoulders (Jer 27:2). |
| Eleazar | raw/Eleazar.png | Aaron's son, the priest after him, in his forties, dark beard, white linen priestly robe and turban. |
| Leah | raw/Leah.png | Jacob's first wife, a young woman with tender, weak eyes (Gen 29:17), modest wool dress and head covering, gentle face. |
| Hezekiah | raw/Hezekiah.png | A king of Judah in his forties, dark beard, royal robe and simple gold crown, praying expression (2 Kings 20:2–3). |
| Jonathan | raw/Jonathan.png | Saul's son, a young warrior prince, short dark beard, leather armour, a bow on his shoulder, loyal open face. |

The previous David (youth, verse g7), Peter and Paul (illustrated) crops are kept in `old/`.

## Still missing
None. All 37 names that reach the top 12 of the long-form or the top 10 of the Short now have a portrait, and so does every spotlight leader.

If a portrait is AI-generated, the publish disclosure in `episodes/race001/publish.json` already says portraits are AI-generated images.
