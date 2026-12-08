"""ep004 Shorts (9:16). Each picture re-frames an approved long-form picture as a tall composition (edit endpoint with that
picture + the character sheet as references, $0.08), then a 5 s Kling clip ($0.21): every Short shot moves (hook rule)."""
from shots import STYLE, MARCUS, KIDS, DAVE, PAUL, PETER, JESUS, R_M, R_PJ, R_PA, HENLEY, HOODIE
V = STYLE.replace('Cinematic composition, 16:9, full-bleed,', 'Tall vertical 9:16 composition, full-bleed,')
RF = lambda extra: (f"{V} Re-frame the scene in the first reference picture as a tall vertical picture: same place, same lighting, "
                    f"same people and clothing, same painting style; main subject centred in the middle third, simple uncluttered "
                    f"top and bottom areas (room for on-screen text). {extra} The painting fills the whole tall frame edge to edge: extend the scene upward and downward (ceiling, sky, floor); no blank bands, no padding, no inset picture, no repeated panels.")
CALM = " Gentle, natural motion at normal speed; the camera stays steady with only a slight slow push-in. Faces and hands stay stable."
Q = lambda sid, t, src, refs, ip, cp: (sid, t, 'clip', [src if src.endswith('.png') else src + '.png'] + refs, RF(ip), cp + CALM)
SHORT1 = [   # Peter failed Jesus 3 times
 Q('q1', 0.0, 'c1', [R_PJ], f"Night in a stone courtyard: {PETER} warms his hands at a small charcoal fire; a servant girl across the fire points at him.",
   "The fire crackles and sparks rise; Peter turns his face away, shaking his head."),
 Q('q2', 5.34, 's2', [R_PJ], f"At the lamp-lit supper table, {JESUS}, seen from behind over his shoulder, speaks gently to {PETER}, who listens closely.",
   "Peter listens closely and his brow tightens; the lamp flames flicker; Jesus stays still with his back to the camera."),
 Q('q3', 14.18, 'c3', [R_PJ], f"Night: {PETER} walks out through a stone gateway into the dark street, his face in his hands, weeping.",
   "Peter walks slowly out through the gateway, his shoulders shaking as he weeps; torchlight flickers behind him."),
 Q('q4', 19.01, 'h3', [R_PJ], f"By a charcoal fire on the lakeshore at morning, {PETER} lifts his face and nods, tears in his eyes; {JESUS}, seen from behind, rests a hand on his shoulder.",
   "Peter lifts his face and nods slowly, his eyes wet; Jesus's hand stays on his shoulder; smoke drifts."),
 Q('q5', 29.09, 'h4', [R_PJ], f"Sunrise: {JESUS} and {PETER} walk side by side along the pebbled shore of the Sea of Galilee, both seen from behind, the lake glowing gold.",
   "They walk slowly side by side along the shore away from the camera; gentle waves lap; the light glows."),
]
SHORT2 = [   # Paul wrote: "What I hate, that I do"
 Q('k1', 0.0, 'a6', [R_PA], f"{PAUL} kneels on the floor of a small lamp-lit room, both hands lifted, crying out to God, face full of longing.",
   "He lifts his hands higher and his lips move in a cry of prayer; the lamp flame trembles."),
 Q('k2', 4.99, 'a2', [R_PA], f"{PAUL} stands in a small lamp-lit room, one hand pressed to his forehead, eyes closed, troubled.",
   "He presses his hand to his forehead and slowly lowers his head; the lamp flame flickers."),
 Q('k3', 10.15, 'R_paul.png', [], f"{PAUL} sits in a lamp-lit room with an unrolled letter on his knees, a quiet peace on his face.",
   "He looks up from the letter and his face softens into calm; the lamp flame glows warmer."),
 Q('k4', 20.48, 'a4', [R_M], f"Night: {MARCUS} reads an open Bible at his kitchen table under a pendant lamp, his finger on a line.{HOODIE} No readable text.",
   "His finger moves slowly along the line; he stops, closes his eyes and nods slightly."),
]
SHORT3 = [   # 3 things to do when you keep failing
 Q('j1', 0.0, 'y1', [R_M], f"Early morning: {MARCUS} sits on the edge of his bed, head bowed, hands clasped, praying honestly, soft blue light from the window.{HENLEY}",
   "His lips move softly in prayer; he bows his head lower; the light slowly warms."),
 Q('j2', 4.30, 'y5', [R_M], f"Close view of {MARCUS} in a church pew, eyes closed, his face slowly relaxing into peace as coloured window light falls on him.{HENLEY}",
   "He breathes out slowly and his face relaxes; the coloured light shimmers gently."),
 Q('j3', 11.95, 'v3', [R_M], f"Evening in a busy kitchen: {MARCUS} stands at the counter, closes his eyes and takes a slow deep breath, calming himself.{HOODIE}",
   "He closes his eyes and breathes in slowly, then breathes out; his shoulders relax."),
 Q('j4', 20.18, 'w1', [R_M], f"Morning in a cosy diner booth: {MARCUS} talks honestly with {DAVE} over coffee; Dave listens kindly.{HENLEY}",
   "Marcus talks and gestures a little; Dave nods and listens; steam rises from the coffee cups."),
 Q('j5', 29.9, 'w8', [], "A small brick church at dusk in winter, its windows glowing warm, snow on the roof. No people.",
   "Light snow falls slowly; the windows glow warmer as the sky darkens."),
]

# ---- Extra Shorts (draft, 2026-12-08): $0 re-cuts. Narration re-cut from existing sentences (tools/recut_narration.py);
# every shot re-uses an approved long-form clip/picture, re-framed 9:16 by VCROP (centre x, zoom, centre y of the crop).
# Shot ids are new, so each carries its source clip's QC trims and never-backward flags here (build_track.py reads X_*).
VCROP, X_CLIPMAX, X_CLIPSTART, X_CLIPFIRST, X_NOPP = {}, {}, {}, set(), set()
def RX(sid, t, lib, x=.5, z=1.0, y=.5, nopp=False, clipmax=None, first=False):
    VCROP[sid] = (x, z, y)
    if nopp: X_NOPP.add(sid)
    if clipmax: X_CLIPMAX[sid] = clipmax
    if first: X_CLIPFIRST.add(sid)
    return (sid, t, 'reuse:' + lib, [], '', None)
SHORT4 = [   # Marcus: "No more yelling" -> new every morning (story arc; Lamentations 3:22-23)
 RX('4a', 0.0, 'm1', x=.55),                         # writes the promise on a sticky note
 RX('4b', 4.5, 'm2', x=.47, nopp=True, first=True),  # puts it on the fridge (never backward, as in the long-form)
 RX('4c', 9.0, 'm4', x=.38),                         # alone on the porch at night, regret
 RX('4d', 12.22, 'm5', x=1.0),                        # still: the fridge in the dark, the note among the kids' drawings
 RX('4e', 14.9, 'm6', x=.80),                        # at the kitchen table at night, looking up: "Is God getting tired of me?"
 RX('4f', 18.08, 'm3', x=.62),                       # still: watching his kids from the doorway
 RX('4g', 20.6, 'z2', x=.40, nopp=True),             # goes back and says sorry: the hug (never backward)
 RX('4h', 25.2, 'z4', x=.53, nopp=True, first=True), # adds "Start again tomorrow" to the note
 RX('4i', 30.42, 'e1', x=.56),                       # Lamentations: the writer among the ruins
 RX('4j', 37.3, 'e2', x=.55),                        # still: sunrise over the ruins ("new every morning")
 RX('4k', 39.4, 'e5', x=.64, nopp=True, clipmax=1.9, first=True),  # Marcus steps out into the sunrise (QC: 1.3–3.2 s only, framed right; he leaves the 9:16 frame after), then holds
 RX('4l', 44.4, 'e3', x=.50),                        # breakfast with his kids
 RX('4m', 46.44, 't1', x=.40),                       # morning: open Bible and coffee
]
X_CLIPSTART['4k'] = 1.3
