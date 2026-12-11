# race001 portraits: what is still missing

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
| David | episodes/verse/ai/img/g7.png | Photoreal. Shows David as a youth (1 Samuel 17 set). Optional: a second, adult "king" portrait would suit the "King of Israel" subtitle better. |
| Saul | episodes/verse/ai/img/g6.png | Photoreal, crowned king. |
| Moses | episodes/verse/ai/img/x2.png | Photoreal, white-bearded (burning-bush set). |
| Aaron | episodes/verse/ai/img/x7.png | Photoreal. |
| Jesus | episodes/verse/ai/img/m5.png | Photoreal. |
| Joshua | episodes/verse/ai/img/j6.png | Photoreal. |
| Peter | episodes/ep001/ai/img/R_peter_jesus.png | **Illustrated style.** It does not match the photoreal set, so replace it. |
| Paul | episodes/ep004/ai/img/R_paul.png | **Illustrated style.** It does not match the photoreal set, so replace it. |
| Caleb, Elijah, Elisha | verse j6 / R_elijah / R_elisha | Ready but not currently in any top 12. |

## Missing (medallion placeholder now). Priority 1: spotlight leaders
| Name | One-line visual description |
|---|---|
| Adam | The first man, in his thirties, strong and unadorned, dark tousled hair and short beard, simple animal-skin garment (Gen 3:21), garden greenery behind. |
| Cain | Adam's elder son, a farmer in his twenties, weathered tanned face, dark curly hair and short beard, rough wool tunic, a troubled and guarded look, fields behind. |
| Noah | An elderly patriarch, long white beard, deeply lined kind face, rough brown robe, with weathered timber of the ark softly blurred behind. |
| Abram | A man in his seventies setting out from Haran, grey-streaked beard, sun-darkened face, striped wool mantle and head cloth, desert caravan blurred behind. The same man as Abraham, so one portrait can serve both. |
| Abraham | A very old patriarch, long white beard, calm and dignified face, cream-and-brown striped robe and head covering, starry dusk sky behind (Gen 15:5). |
| Jacob | A patriarch in his prime, dark beard with first grey, intelligent watchful eyes, a shepherd's staff, layered wool cloak, hills of Canaan behind. |

## Missing. Priority 2: in the top 10 of the Short
| Name | One-line visual description |
|---|---|
| Joseph | A young Hebrew man raised to power in Egypt, clean-shaven in the Egyptian manner, linen garment and gold collar, calm intelligent face. |
| Solomon | A king in his forties, neatly trimmed dark beard, rich purple-and-gold robe, gold circlet, thoughtful wise expression, palace light. |
| Isaac | A gentle middle-aged patriarch, brown beard, soft calm eyes, simple wool robe, evening field behind (Gen 24:63). |
| Samuel | An aged prophet and judge, long grey beard, plain dark mantle, a ram's-horn oil flask in hand, solemn expression. |
| Sarah | An elderly woman of striking dignity, silver hair under a cream head covering, warm smile lines, tent interior behind. The same woman as Sarai, so one portrait can serve both. |
| Sarai | The same woman younger (about 65), dark hair with grey under a head covering, beautiful and composed (Gen 12:11). |
| Esau | A rugged hunter, ruddy complexion, thick reddish hair and beard (Gen 25:25), bow over his shoulder, outdoorsman's leather. |
| Laban | A shrewd middle-aged herd owner, greying beard, sharp eyes, fine but practical robe, flocks behind. |
| Lot | Abraham's nephew, a middle-aged man, dark beard, city clothes of Sodom, worried expression, dusk sky behind. |
| Rebekah | A young woman with a water jar at a well, dark hair under a light veil, kind confident face (Gen 24:15). |
| Rachel | A young shepherdess, dark hair, beautiful features, plain wool dress and head covering, sheep at a well behind (Gen 29:9). |
| Eve | The first woman, in her twenties, long dark hair, simple animal-skin garment, garden greenery behind. |
| Abel | Adam's younger son, a shepherd in his late teens, gentle face, short dark hair, wool tunic, a lamb in his arms. |
| Seth | Adam's third son, a young man, calm earnest face, dark hair and beard, simple tunic. |
| Enoch | An old man of quiet holiness, white beard, serene upward gaze, simple robe, soft light around him (Gen 5:24). |
| Balaam | A foreign seer, middle-aged, Mesopotamian-style robe and headdress, trimmed beard, uneasy eyes; a donkey can be blurred behind. |
| Joab | David's battle-hardened commander, forties, scarred face, short dark beard, bronze helmet and leather armour. |
| Absalom | David's handsome son, young, very long thick dark hair (2 Sam 14:25–26), fine royal robe, proud expression. |
| Jeremiah | A prophet in his thirties to fifties, sorrowful eyes, dark beard, rough mantle, a wooden yoke on his shoulders (Jer 27:2). |

## Missing. Priority 3: only in the long-form's top 12
| Name | One-line visual description |
|---|---|
| Eleazar | Aaron's son, the priest after him, in his forties, dark beard, white linen priestly robe and turban. |
| Leah | Jacob's first wife, a young woman with tender, weak eyes (Gen 29:17), modest wool dress and head covering, gentle face. |
| Hezekiah | A king of Judah in his forties, dark beard, royal robe and simple gold crown, praying expression (2 Kings 20:2–3). |
| Jonathan | Saul's son, a young warrior prince, short dark beard, leather armour, a bow on his shoulder, loyal open face. |

Total: 29 names need a new portrait, plus replacement portraits for Peter and Paul, plus an optional adult David.
If a portrait is AI-generated, the publish disclosure in `episodes/race001/publish.json` already says portraits are AI-generated images.
