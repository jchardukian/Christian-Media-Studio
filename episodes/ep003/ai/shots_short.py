"""ep003 Shorts (9:16). Each picture re-frames an approved long-form picture as a tall composition (edit endpoint with that
picture + the character sheet as references, $0.08), then a 5 s Kling clip ($0.21): every Short shot moves (hook rule)."""
from shots import STYLE, ELENA, FRIENDS, JESUS, R_E, R_F, R_J, CARDI, ROBE
V = STYLE.replace('Cinematic composition, 16:9, full-bleed,', 'Tall vertical 9:16 composition, full-bleed,')
RF = lambda extra: (f"{V} Re-frame the scene in the first reference picture as a tall vertical picture: same place, same lighting, "
                    f"same people and clothing, same painting style; main subject centred in the middle third, simple uncluttered "
                    f"top and bottom areas (room for on-screen text). {extra} The painting fills the whole tall frame edge to edge: extend the scene upward and downward (ceiling, sky, floor); no blank bands, no padding, no inset picture, no repeated panels.")
CALM = " Gentle, natural motion at normal speed; the camera stays steady with only a slight slow push-in. Faces and hands stay stable."
Q = lambda sid, t, src, refs, ip, cp: (sid, t, 'clip', [src + '.png'] + refs, RF(ip), cp + CALM)
SHORT1 = [   # Even Jesus asked God to take his suffering away
 Q('q1', 0.0, 'g3', [R_J], f"In moonlight, {JESUS} kneels by a large rock in the olive grove of Gethsemane, seen from behind, head bowed low.",
   "He bows lower in prayer, his shoulders heaving with a deep breath; his face stays hidden; olive leaves stir."),
 Q('q2', 3.99, 'g1', [R_J], f"Night in the olive grove of Gethsemane: {JESUS} walks ahead among twisted olive trees, seen from behind, disciples following.",
   "They walk slowly among the olive trees, Jesus ahead with his back to the camera; leaves stir in the moonlight."),
 Q('q3', 9.11, 'g5', [], "Close view in moonlight: a man's hand pressed on a rough rock among fallen olive leaves (hand only, no face).",
   "The hand tightens slowly on the rock; olive leaves tremble in the night breeze."),
 Q('q4', 12.67, 'g7', [], "Morning light breaking through dark clouds over ancient Jerusalem; on a far hill outside the walls stand three small distant crosses, tiny in the landscape, no visible figures on them.",
   "Sunbeams slowly widen through the parting clouds; the light moves across the hills."),
 Q('q5', 18.75, 'g9', [R_E], f"Close view of {ELENA} at her dark bedroom window at night, moonlight on her face, eyes glistening.{ROBE}",
   "She closes her eyes and a tear runs down; she breathes in slowly and steadies herself."),
 Q('q6', 24.07, 'f7', [R_J], f"Night in the olive grove: {JESUS} kneels in prayer by the rock, seen from behind, moonlight, a calm stillness.",
   "He stays kneeling in prayer, face hidden; moonlight slowly brightens; olive leaves stir."),
]
SHORT2 = [   # A prayer in the Bible for when God feels silent
 Q('k1', 0.0, 'd1', [], "Night on a palace rooftop in ancient Jerusalem: a young king with auburn hair and a simple gold circlet sits alone with a small lyre, looking up at the stars, troubled.",
   "He lifts his face to the stars and rests his hand on the lyre strings without playing; his cloak stirs in the night breeze."),
 Q('k2', 4.05, 'd2', [], "The young king kneels alone on the stone rooftop at night, head bowed into his hands, the dark city below.",
   "He presses his hands to his face and his shoulders rise with a slow breath; a night breeze moves his cloak."),
 Q('k3', 10.10, 'd5', [R_E], f"{ELENA} sits at her kitchen table at night, eyes closed, hands open on the table, praying honestly, a tear on her cheek.{CARDI}",
   "Her lips move softly in prayer and she breathes out slowly; the lamp glows."),
 Q('k4', 16.77, 'd7', [], "At dawn the young king stands at the rooftop parapet, first sunlight warming his face, calmer, the lyre in his hand.",
   "He breathes in the morning air and the sunlight slowly warms his face; his cloak stirs."),
 Q('k5', 22.43, 'd8', [], "Sunrise over the Judean hills and the walls of ancient Jerusalem, golden light spreading across the valley.",
   "The sun rises and golden light slowly spreads across the hills; morning mist drifts."),
]
SHORT3 = [   # 3 things to do when God seems silent
 Q('j1', 0.0, 'e5', [R_E], f"{ELENA} kneels beside her bed in blue moonlight, hands folded on the quilt, head bowed in prayer.{ROBE}",
   "She stays kneeling in prayer, her shoulders rising with a slow breath; the curtain stirs in the moonlight."),
 Q('j2', 3.50, 'x4', [R_E], f"{ELENA} lifts her face toward the window, eyes closed, speaking honestly to God, lamp light.{ROBE}",
   "Her lips move softly as she prays; the lamp light flickers gently."),
 Q('j3', 8.55, 'x5', [R_E], f"{ELENA} writes in a small leather prayer journal at her kitchen table by lamplight; only illegible scribbles, no readable text.{CARDI}",
   "She writes a line in the journal, pauses, and writes again; the lamp glows."),
 Q('j4', 13.07, 'x7', [R_E], f"{ELENA} turns back through older pages of her prayer journal, a small surprised smile.{CARDI}",
   "She turns a page back, reads, and a small smile appears."),
 Q('j5', 15.83, 'x8', [R_E, R_F], f"Evening: {ELENA} opens her front door to welcome {FRIENDS}, porch light glowing.{CARDI}",
   "Elena opens the door wider and smiles; Ruth steps forward to hug her; Grace smiles."),
 Q('j6', 21.59, 'r5', [R_E, R_F], f"Thursday evening: {ELENA} and {FRIENDS} sit around a kitchen table holding hands, heads bowed in prayer, warm pendant light.{CARDI}",
   "They hold hands and pray quietly; Ruth squeezes Elena's hand; the pendant light glows."),
]
# q5: the re-frame of g9 came back letterboxed, then with a visible seam; draw it fresh as a tall picture from the sheet.
SHORT1 = [(s[0], s[1], s[2], [R_E], f"{V} Close view of {ELENA} standing at her dark bedroom window at night, one hand on the glass, moonlight on her face, eyes glistening; the dark room behind her.{ROBE}", s[5]) if s[0] == 'q5' else s for s in SHORT1]

# Budget (owner cap $20): four Short shots are dropped and the clip before/after covers their time (played forward then
# back), so the three Shorts need 13 clips instead of 17. Their pictures stay in img/ unused ($0.32).
def _drop(lst, gone, move=None):
    out = [s for s in lst if s[0] not in gone]
    return [(s[0], move[s[0]], *s[2:]) if move and s[0] in move else s for s in out]
SHORT1 = _drop(SHORT1, {'q2'}, {'q3': 3.99})
SHORT2 = _drop(SHORT2, {'k4'}, {'k5': 16.77})
SHORT3 = _drop(SHORT3, {'j2', 'j4'})
