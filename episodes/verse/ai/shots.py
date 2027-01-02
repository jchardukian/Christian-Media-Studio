"""Verse in Context Shorts v001-v006 (9:16). Shot list: (id, cut time s on build/v00N_narration_timings.json, kind, refs,
picture prompt, clip prompt). kind 'clip' = new nano-banana-2 picture ($0.08) + 5 s Kling 2.5 Turbo Standard clip ($0.21);
'reuse:epNNN.ID' = a generic library clip (ambient/figure class, never a story moment), mirrored for variety (v1 of v002
used ep002 q4 as its hook; replaced 2026-12-08 by a new b1, owner-approved, so no library clip is reused now).
Hook rule: the first 10 s are clips only; every shot here moves (ping-pong or loop where a slot is longer than a clip).
Jesus is only seen from behind or at a distance. The athlete's shirt carries no team, brand or league logo."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
STYLE = ("Warm hand-painted 2D storybook illustration, gouache and soft watercolour texture, clean confident shapes, "
         "expressive but natural faces, gentle rim light, rich warm palette. Tall vertical 9:16 composition, full-bleed, "
         "one single continuous painting edge to edge, no borders, no panels, no inset picture, no blank bands. "
         "Not photorealistic, not 3D render. No text, no letters, no numbers, no logos, no captions anywhere in the image. "
         "Main subject in the middle third; simple, uncluttered top and bottom areas (room for on-screen text).")
EXILE = " Ancient Babylonia, about 590 BC: historically plausible Judean clothing (wool tunics, cloaks, head-coverings), no modern objects."
GAL = " First-century Galilee: historically plausible clothing and architecture, no modern objects."
PAUL = ("the apostle Paul (the man in the reference picture: a bald older man with a grey beard in a brown travelling cloak; "
        "exactly one Paul)")
R_PAUL = str(ROOT / 'episodes/ep004/ai/img/R_paul.png')
R_PJ = str(ROOT / 'episodes/ep004/ai/img/R_peter_jesus.png')   # Jesus's look; he is only ever seen from behind or at a distance
CALM = " Gentle, natural motion at normal speed; the camera stays steady with only a slight slow push-in. Faces and hands stay stable; no smoke, no mist."
C = lambda sid, t, refs, ip, cp: (sid, t, 'clip', refs, STYLE + ' ' + ip, cp + CALM)

V1 = [   # Jeremiah 29:11
 C('a1', 0.0, [], "Dusk on the dusty plain outside Babylon: a small group of weary Judean exiles (two bearded men, two women in "
   "head-coverings and one small girl) stand together on a dirt road in the lower middle of the frame, seen from behind and in "
   "three-quarter view, carrying cloth bundles, looking toward the vast mud-brick walls of Babylon and its towering gate glazed "
   "in deep blue with golden animal reliefs in the middle distance; date palms; a warm dusty amber sky. Exactly five people, "
   "none cut off at the frame edge." + EXILE,
   "The exiles' cloaks and head-coverings stir in a warm wind; the little girl leans against her mother; the great blue gate glows in the last light."),
 C('a2', 4.6, [], "Soft morning in a small new garden plot inside Babylon: a Judean exile father kneels and gently presses the soil "
   "around a young green seedling with both hands, while his young son kneels beside him watching with a small smile; neat rows of "
   "new shoots, a clay water jar, date palms and the tall mud-brick city wall behind under a soft blue sky. Exactly two people, "
   "both fully inside the frame." + EXILE,
   "The father gently pats the soil around the seedling; the boy smiles and leans closer; palm leaves sway softly in the breeze."),
 C('a3', 20.824, [], "Dawn beside a wide calm river in Babylonia: a large community of Judean exile families (men, women, elders and "
   "children) stand close together on the grassy riverbank, all seen from behind, facing the rising sun across the water; willows "
   "and date palms; a warm golden glow over everything. Many small figures, no faces visible." + EXILE,
   "The sunrise slowly brightens across the water; gentle ripples shimmer; cloaks stir softly in the breeze; a child leans on a parent's shoulder."),
]
V2 = [   # Matthew 7:1 "Judge not"
 C('b1', 0.0, [R_PJ], "Cool early morning, soft blue-gold light: a high, wide view over the shoulder of Jesus (the figure in the "
   "reference sheet: long dark hair, cream robe, terracotta mantle), who stands small in the lower left of the frame seen "
   "completely from behind, his face not visible at all; below him a large crowd of men, women and children sits on the "
   "terraced green hillside listening, sloping down toward the calm blue Sea of Galilee and far hills. Only the back of "
   "Jesus's head is visible; nobody cut off awkwardly at the frame edge." + GAL,
   "The seated crowd listens quietly and a few people nod; the grass and the lake shimmer in a light morning breeze; Jesus stands still with his back to the camera."),
 C('b2', 10.196, ['raw/b2_inset.png'], "Re-frame the scene in the reference picture as one full-bleed tall painting that fills the whole frame edge to edge: extend the workshop upward (wooden roof beams, plastered wall) and downward (earth floor with wood shavings); no blank or blurred bands, no inset picture. Same carpenter, same pose, same style. A first-century Galilean carpenter's workshop in warm afternoon light: a bearded carpenter in a plain tunic "
   "carries a long rough wooden beam balanced on one shoulder, and with mild good humour squints closely at a tiny wood splinter "
   "he holds up between the finger and thumb of his other hand; tools on a workbench, sawdust in a sunbeam. Exactly one person, "
   "fully inside the frame." + GAL,
   "He squints closer at the tiny splinter and raises his eyebrows; the beam on his shoulder stays steady; sawdust floats slowly in the sunbeam."),
 C('b3', 19.624, [], "A fig tree heavy with ripe purple figs and broad green leaves in a sunlit Galilean orchard, close up, the fruit "
   "in the middle of the frame, a low stone wall and soft green hills behind. No people." + GAL,
   "The broad leaves sway gently in a warm breeze and dappled sunlight flickers across the ripe figs."),
 C('b4', 25.0, [], "Golden hour on a quiet village lane in first-century Galilee: a young man sits on a low stone wall with his head "
   "lowered; a kind older friend sits beside him with an arm gently around his shoulders, speaking softly; both in plain tunics "
   "and mantles; olive trees behind. Exactly two people, both fully inside the frame." + GAL,
   "The older friend speaks softly and the young man nods slowly; their mantles and the olive leaves stir in the breeze."),
]
V3 = [   # Philippians 4:13
 C('c1', 0.0, [], "Night under bright stadium floodlights: a young athlete in a plain dark-blue practice jersey (completely plain "
   "fabric: no logos, no numbers, no lettering, no stripes of any team) with black eye-black smudges under his eyes kneels alone "
   "on the grass at the edge of an American football field, head bowed, hands folded in prayer; empty bleachers and glowing "
   "floodlights behind. Exactly one person, fully inside the frame. No logos, no team names, no numbers, no signs anywhere.",
   "He breathes slowly and bows his head a little lower in prayer; the floodlights glow and the grass moves in a light breeze."),
 C('c2', 8.583, [R_PAUL], f"Night in a small bare stone prison room: {PAUL} sits on a low stone bench, a simple iron chain from his "
   "wrist to a ring in the wall, a half-written scroll letter resting on his knee, a small clay oil lamp beside him; a calm, "
   "grateful face; a small barred window high in the wall. Exactly one person, fully inside the frame." + GAL.replace('Galilee', 'Roman world'),
   "He lifts his eyes from the letter and smiles calmly; the chain rests still; the lamp flame flickers softly."),
 C('c3', 19.901, [], "Still life on a rough wooden table in a stone room by lamplight: on the left a round loaf of bread and a small "
   "bunch of grapes, on the right an empty clay bowl, a small clay oil lamp glowing between them. No people." + GAL.replace('Galilee', 'Roman world'),
   "The lamp flame flickers and its warm light breathes gently across the bread and the empty bowl; the camera slowly pushes in."),
 C('c4', 27.95, ['c1.png'], "The same young athlete as in the reference picture (same face, same plain dark-blue jersey with no logo, "
   "no number and no lettering, eye-black under his eyes) sits alone on a wooden bench in a quiet, plain locker room before the "
   "game, elbows on his knees, hands loosely folded, eyes closed, calm and content; plain grey lockers with no signs. Exactly one "
   "person, fully inside the frame. No logos, no text, no numbers anywhere.",
   "He breathes in slowly, his shoulders relax and a calm, content smile appears; the overhead light glows softly."),
]

# ---- Batch 2 (2026-12-08), after the independent review (docs/editorial-review-verse-004-006-independent.md): 4 moving
# clips per Short and no stills; review shot replacements applied. House rules: no smoke, mist, steam or breath vapour;
# no on-image text; nobody cut by the frame edge; exactly the people named; Jesus only from behind, small and far away.
MODERN = (" Present day, a plain modest home: no logos, no brands, no readable text or writing anywhere (cards and papers are "
          "blank or show only soft illegible marks).")
ROMAN = " First-century Roman world: historically plausible clothing and architecture, no modern objects."
V4 = [   # Matthew 18:20
 C('d1', 0.0, [], "Night in a small, warm present-day kitchen lit by one pendant lamp: three adults (a middle-aged man, a young "
   "woman and an older woman with grey hair) sit close together around a small wooden kitchen table, heads bowed and eyes closed, "
   "hands folded on the table in prayer; two plain mugs, a closed book with a plain cover. Exactly three people, all fully inside "
   "the frame and well away from its edges; faces soft and calm." + MODERN,
   "The three keep their hands folded and still in prayer the whole time, heads bowed; only slow, calm breathing moves their shoulders; the lamp light glows softly. Nobody moves their hands."),
 C('d2', 8.45, [], "Late afternoon at the doorway of a simple stone house in a first-century Galilean village: two men in plain wool "
   "tunics and mantles stand face to face in a tense but quiet, serious conversation; the younger man (short black beard, "
   "brown mantle) stands in the open doorway with his arms folded, the older man (greying beard, blue-grey mantle) stands on the "
   "step outside with one open hand raised a little, pleading gently. Exactly two people, both fully inside the frame." + GAL,
   "The older man speaks quietly with a small open-hand gesture; the younger man listens, looks down, and his folded arms loosen slightly; a cloth door curtain stirs."),
 C('d3', 20.25, ['d2.png', R_PJ], "Soft morning light in the stone courtyard of a first-century Galilean house: the two men from the "
   "first reference picture (the younger man with a short black beard and brown mantle, the older man with a greying beard and "
   "blue-grey mantle) sit side by side on a low stone bench with two companions (a white-bearded elder and a young man), all "
   "four with heads bowed in prayer, the two men's shoulders touching. Far in the background, small, through an open archway, "
   "Jesus (the figure in the second reference picture: long dark hair, cream robe, terracotta mantle) sits among a few of his "
   "disciples, seen completely from behind, his face not visible at all. Exactly four people in the foreground, all fully inside "
   "the frame." + GAL,
   "The four men sit still in quiet prayer with heads bowed; every man keeps both hands folded and still in his lap the whole "
   "time, and nobody lifts, reaches or moves a hand or arm; only gentle, slow breathing moves their shoulders; the morning light "
   "on the stone walls shifts very slightly. The figures far in the background through the doorway stay completely still and "
   "small, the man in the terracotta mantle always seen from behind. Exactly four people in the foreground, each with two arms."),   # retake 2026-12-08: take 1 grew a third arm from ~2.7 s (a hand moved to a shoulder)
 C('d4', 28.0, ['d2.png'], "Bright daylight in a first-century Galilean village lane: the same two men as in the reference picture "
   "(the younger man with a short black beard and brown mantle, the older man with a greying beard and blue-grey mantle) stand "
   "face to face, reconciled, their right hands joined in a firm, warm handclasp at the middle of the frame, both smiling "
   "gently; a whitewashed wall and an olive tree behind. Exactly two people, both fully inside the frame, exactly two hands in "
   "the clasp." + GAL,
   "The two men hold the handclasp and nod to each other with warm, relieved smiles; olive leaves stir in the breeze."),
]
V5 = [   # Romans 8:28
 C('e1', 0.0, [], "Soft grey morning light at a present-day kitchen table: a woman in her fifties with shoulder-length brown hair "
   "and a cardigan sits holding an open blank sympathy card with both hands (no writing visible, only soft pale marks), her face "
   "quiet and sad, eyes lowered; a vase of white lilies and a plain cup on the table beside her. Exactly one person, fully inside "
   "the frame, face well away from the edges." + MODERN,
   "She holds the open card still in both hands, reads it, pauses and slowly closes her eyes for a moment; the lily petals barely move. The cup is empty; nothing rises from it, no steam."),
 C('e2', 8.25, [R_PAUL], f"Bright daylight in a plain room of a first-century house with an open window: {PAUL} stands by the "
   "window, one hand raised as he dictates a letter, his face earnest; beside him a younger scribe (short dark hair, clean-shaven, "
   "plain tunic) sits at a low wooden table writing on a sheet of papyrus with a reed pen (only small illegible marks on it). "
   "Exactly two people, both fully inside the frame." + ROMAN,
   "Paul speaks slowly with a small gesture of his raised hand; the scribe writes steadily and glances up; sunlight shifts softly through the window."),
 C('e3', 15.4, ['e1.png'], "After a storm, soft clearing light: the same woman as in the reference picture (fifties, shoulder-length "
   "brown hair, cardigan) sits on the wooden front steps of a plain present-day house; a friend (a woman in her sixties with short "
   "grey hair and a green coat) sits close beside her with one hand resting on her shoulder; wet steps, a few fallen leaves and a "
   "small broken branch on the lawn, the clouds parting behind. Exactly two people, both fully inside the frame." + MODERN,
   "The friend gently pats the woman's shoulder; the woman leans a little toward her and nods; leaves on the lawn stir in a light breeze."),
 C('e4', 23.7, [], "Warm daylight in the courtyard kitchen of a first-century house: a father (dark beard, plain tunic, sleeves "
   "rolled) and his young son (about eight) stand side by side at a wooden table kneading bread dough, the boy watching and "
   "copying his father's hands, both pressing dough with the heels of their hands; flour on the table, a clay bowl. Exactly two "
   "people, both fully inside the frame, each with two hands." + ROMAN,
   "Father and son knead the dough with the same slow rhythm, the boy copying his father's hands and looking up with a small smile."),
]
V6 = [   # Psalm 46:10
 C('f1', 0.0, [], "Dawn over a perfectly calm lake in the hills of ancient Israel: smooth mirror-like water reflecting a soft "
   "peach and pale-blue sky, tall reeds in the lower foreground, gentle hills on the far shore. Clear air. No people, no animals, "
   "no boats.",
   "Tiny ripples spread slowly across the mirror-calm water; the reeds sway very gently; the dawn light brightens slightly."),
 C('f2', 7.3, [], "Harsh midday light on a wide plain in the ancient Near East: an ancient army marches toward the viewer in tight "
   "ranks, bronze helmets, round shields and spears, two horse-drawn chariots at the front; drama and scale; a little dry dust at "
   "the wheels only, clear sky. Soldiers small in the frame, no faces close up, no one cut awkwardly by the frame edge.",
   "The camera stays fixed. The front ranks march steadily forward at a normal walking pace and their spears bob; the chariot horse steps forward. No flags or banners appear."),
 C('f3', 11.6, [], "Early morning light spreading over an empty, quiet battlefield on a grassy plain: in the foreground a broken "
   "wooden bow snapped in two and a shattered spear lying in the grass beside a dented round shield; the plain empty to the "
   "horizon, the air clear, the last dust already settled. No people.",
   "Morning sunlight slowly spreads across the grass toward the broken bow; grass blades sway in a light breeze."),
 C('f4', 23.15, [], "Morning in an ancient walled city of Israel: a clear stream runs through a stone channel between houses; beside "
   "it a small family group (a grey-bearded father, a mother, a teenage girl and a small boy) stands together, the father lifting "
   "one hand as they sing, calm and unafraid; sunlight on the stone walls. Exactly four people, all fully inside the frame." + GAL.replace('Galilee', 'Israel'),
   "The family sings softly together, the father's hand raised; the stream flows and sparkles; the mother puts an arm around the boy."),
]

# ---- Proven-topic story Shorts v007/v008 (2026-12-09, REDESIGNED the same day on the owner's direction to mirror the proven
# 1M+ Bible Shorts: "If they're all animation I don't want any sections to be just pictures or slideshow"). One photoreal,
# cinematic film look (PHOTO), about 8 clips per Short, hard cuts every ~2-5.5 s, every clip played FORWARD ONLY (never
# reversed, looped, ping-ponged or held); a clip may be split across two non-adjacent cuts with no overlap. Prompts come
# from the scripts' "shots" (episodes/verse/v00N.json); here only the style, the reference pictures (character consistency)
# and the edit (EDIT, on build/v00N_words.json) are added. Jesus' face may be shown (owner, 2026-12-09); God the Father never.
import json as _json
PHOTO = ("Photorealistic cinematic film still from a high-budget biblical drama, shot on 35mm film: natural light, shallow "
         "depth of field, soft film grain, realistic skin texture and fabrics, muted warm earthy colour grade. Tall vertical "
         "9:16 frame filled edge to edge with one continuous photograph: no borders, no letterbox bands, no panels, no inset "
         "picture. No text, no letters, no numbers, no logos, no watermark anywhere. Main subject in the middle third; keep the "
         "top and bottom of the frame simple (room for on-screen text).")
LIVE = (" Realistic, natural motion at normal speed, one continuous forward action from start to end; cinematic film look; "
        "faces, hands and bodies stay stable and anatomically correct, no morphing; no smoke, no mist, no text.")
REFNOTE = {'raw/g3_inset': '', 'g3': "David (and Eliab, wherever he appears) look exactly like the two brothers in the {w} reference picture (same faces, hair, clothes). ",
           'g6': "King Saul looks exactly like the seated king in the {w} reference picture (same face, beard, circlet, mantle). ",
           'm1': "Jesus looks exactly like the man walking in front in the {w} reference picture (same face, hair, beard, cream robe, terracotta mantle). ",
           'm3': "The man with leprosy looks exactly like the man walking alone in the {w} reference picture (same face, beard, hair, torn cloak). ",
           'j3': "Caleb (ochre-yellow mantle) and Joshua (dark blue mantle) have the same faces, beards and clothes as the two men in the {w} reference picture. ",
           'x2': "Moses looks exactly like the old shepherd in the {w} reference picture (same face, white-grey beard and hair, dark brown cloak). ",
           'w1': "The eldest wise man looks exactly like the old traveller in the {w} reference picture (same face, long grey beard, deep blue gold-edged coat, dark-red felt cap). ",
           'w2': "The elderly scribe with the scroll looks exactly like the scholar in the {w} reference picture (same face, white beard, cream robe and fringed cream mantle). ",
           'r1': "Elijah looks exactly like the prophet in the {w} reference picture (same face, long wild dark-grey hair and rough beard, coarse dark-brown hair-cloth mantle); he carries no staff. ",
           'r4': "The angel looks exactly like the tall calm man in the plain off-white linen robe in the {w} reference picture (same face and robe; no wings, no halo, no glow). "}
def _story2(n, refs, pre0={}):
    d = _json.loads((ROOT / f'episodes/verse/v{int(n):03d}.json').read_text()); out = []
    for s in d['shots']:
        r = refs.get(s['id'], [])
        pre = ''.join(REFNOTE[x.split('.')[0]].format(w=('first', 'second')[i] if len(r) > 1 else '') .replace('the  ', 'the ') for i, x in enumerate(r)) + ('Same photographic style as the reference pictures. ' if r else '')
        out.append((s['id'], 0.0, s['kind'], r, PHOTO + ' ' + pre0.get(s['id'], '') + pre + s['picture_prompt'], s['clip_prompt'] + LIVE))
    return out
V7 = _story2(7, {'g3': ['raw/g3_inset.png'], 'g1': ['g3.png'], 'g2': ['g3.png'], 'g4': ['g3.png'], 'g6': ['g3.png'], 'g7': ['g3.png', 'g6.png'], 'g8': ['g3.png']},   # 1 Samuel 17
             {'g3': "Re-frame the scene in the reference picture as one full-bleed tall vertical photograph that fills the whole "
                    "frame edge to edge: extend it upward (hills and sky) and downward (the ground and the two brothers' legs and "
                    "feet); no blank, blurred or repeated bands, no inset picture. Same two people, same faces, same pose. "})
# g3 take 1 (2026-12-09) came back as a landscape inset between blurred bands; take 2 re-frames it (raw/g3_inset.png)
V8 = _story2(8, {'m2': ['m1.png', 'm3.png'], 'm4': ['m3.png'], 'm5': ['m1.png', 'm3.png'], 'm6': ['m1.png', 'm3.png'],
                 'm7': ['m3.png', 'm1.png'], 'm8': ['m1.png', 'm3.png']})                                            # Mark 1:40-42
# EDIT (opt-in, v007/v008 only; build_track.py uses it instead of the ping-pong planner): (cut time s, clip id, start s in
# the clip, speed). Each entry plays forward from its start until the next entry's cut; speed < 1 slows it (frame-blended).
# cont=True marks a speed change inside the same shot (no cut). The last entry runs to the end of the narration, under the
# end card (finish.sh LIVE_END) from the last beat - 0.35 s. audit_motion.py checks: forward only, no clip footage used twice,
# no segment past the clip's end, split segments never adjacent, speed >= 0.85 before the end card.
# QC 2026-12-09: g4's clip turns David's bare legs into trousers and boots from frame ~80; with build_track MOVE['g4'] (push-in
# 1.25-1.28x framed high) the legs stay out of frame up to frame 102, so g4 is used only to 3.40 s and g5 carries "He answers
# in one line" (cut to g4's turn on "then", 20.00 s). audit_motion.py enforces USABLE.
USABLE = {'g4': 3.40,
          'x4': 3.00,   # QC 2026-12-09: a staff appears in Moses' hand from frame 75 (3.13 s); the snake shot must have no staff
          'x3': 4.40,   # QC 2026-12-09: from ~4.4 s the flame spreads over the whole bush (reads as a flare-up); steady before
          'w5': 3.70,   # QC 2026-12-10: after ~3.8 s the scribe climbs the steps with a twisted leg; used only to 3.70 s
          'r7': 5.20,   # QC 2026-12-10: from ~5.4 s a second body in a light robe appears lying where Elijah slept; used to 5.20 s
          'z7': 3.00,   # QC 2026-12-10: from ~3.05 s Naaman's cream undertunic turns brown, his hair grows long and a vapour puff rises; used to 3.00 s
          'z5': 3.20,
          't6': 2.45,
          'y2': 4.60,
          'q1': 3.60,   # QC 2026-12-16: from ~3.7 s (take 2) the push-in blurs the floor and the snakes merge; used to 3.60 s
          'o5': 2.10}   # QC 2026-12-16: from ~2.2 s a wisp of smoke rises from the lamp (house rule: no vapour); used to 2.00 s   # QC 2026-12-14: from ~4.7 s an extra sailor slides in at the right edge; used to 4.60 s   # QC 2026-12-10: from ~2.5 s a whole ax with its wooden handle rises (6:6: only the iron); used to 2.45 s   # QC 2026-12-10: from ~3.3 s a hood grows on Naaman's cloak, then dust is kicked up and a pillar appears; used to 3.20 s
EDIT = {
 '7': [(0.00, 'g1', 0.00, 0.93), (2.96, 'g2', 0.00, 0.926), (8.40, 'g3', 0.00, 0.923), (13.86, 'g4', 0.00, 1.0),
       (15.58, 'g5', 0.00, 1.0), (20.00, 'g4', 1.72, 0.96), (21.74, 'g6', 0.00, 1.0), (26.48, 'g7', 0.00, 1.0),
       (31.30, 'g8', 0.00, 1.0), (35.96, 'g1', 2.76, 0.92), (38.42, 'g8', 4.66, 1.0), (40.94, 'g8', 7.18, 0.705, True)],
 '9': [(0.00, 'j1', 0.00, 0.90), (3.00, 'j2', 0.00, 0.90), (4.84, 'j3', 0.00, 0.90), (6.62, 'j4', 0.00, 1.0),
       (10.58, 'j2', 1.656, 0.862), (14.50, 'j5', 0.00, 0.90), (17.28, 'j6', 0.00, 0.90), (21.50, 'j3', 1.602, 0.88),
       (25.40, 'j5', 2.502, 0.89), (28.24, 'j4', 3.96, 0.90), (29.40, 'j6', 3.80, 0.88), (30.80, 'j7', 0.00, 0.90),
       (34.86, 'j1', 2.70, 0.92), (37.40, 'j7', 3.654, 0.90), (41.44, 'j7', 7.29, 0.78, True)],
 '10': [(0.00, 'x1', 0.00, 0.85), (2.84, 'x2', 0.00, 0.85), (6.20, 'x1', 2.414, 0.96), (8.82, 'x2', 2.856, 0.88),
        (11.30, 'x6', 0.00, 0.85), (12.35, 'x3', 1.00, 0.85), (16.30, 'x4', 0.00, 0.85), (19.83, 'x3', 0.00, 0.85),
        (20.96, 'x5', 0.00, 0.875), (26.72, 'x6', 0.893, 0.85), (31.60, 'x7', 0.00, 0.85), (41.39, 'x7', 8.322, 0.51, True)],
 '8': [(0.00, 'm1', 0.00, 1.0), (3.18, 'm2', 0.00, 1.0), (5.94, 'm3', 0.00, 1.0), (10.24, 'm4', 0.00, 1.0),
       (14.68, 'm5', 0.00, 0.958), (19.94, 'm1', 3.18, 0.98), (21.80, 'm6', 0.00, 1.0), (26.84, 'm7', 0.00, 0.90),
       (32.42, 'm2', 2.76, 0.98), (34.70, 'm8', 0.00, 1.0), (37.29, 'm8', 2.59, 0.60, True)],

 # v011/v012 (2026-12-10): the last clip plays at 1.0x until the end card; only the tail under the blurred end card is slower
 # (cont=True) and, opt-in, may end in a hold of its last frame (speed 0: under the blurred live end card only, <= 3 s; the
 # audit enforces both). v012: r7 is cut at 5.20 s (USABLE), so r8 tails at 0.5x and then holds 2.4 s under the end card.
 '11': [(0.00, 'w1', 0.00, 1.0), (4.65, 'w2', 0.00, 1.0), (9.69, 'w3', 0.00, 1.0), (14.73, 'w4', 0.00, 1.0),
        (17.37, 'w5', 0.00, 1.0), (20.97, 'w6', 0.00, 1.0), (26.00, 'w4', 2.64, 0.98), (28.40, 'w7', 0.00, 1.0),
        (33.44, 'w8', 0.00, 1.0), (40.90, 'w8', 7.46, 0.77, True)],
 '12': [(0.00, 'r1', 0.00, 1.0), (2.50, 'r2', 0.00, 0.93), (7.90, 'r3', 0.00, 0.97), (13.08, 'r1', 2.50, 0.97),
        (15.68, 'r4', 0.00, 0.97), (20.86, 'r5', 0.00, 0.97), (23.05, 'r6', 0.00, 0.975), (27.46, 'r7', 0.00, 0.97),
        (32.82, 'r5', 2.124, 0.92), (35.97, 'r8', 0.00, 1.0), (39.63, 'r8', 3.66, 0.50, True), (42.39, 'r8', None, 0, True)],
 # v014 (2026-12-10): z2 is split (the cloak tug, then he looks up); z5 is a $0 cut-in cropped from z4's last frame; the close
 # ('A captive girl. A messenger.') is a $0 callback on the unused tails of z3 and z4, then z8 (the servants stand behind him on
 # the bank) carries 'Servants. None named.' at 1.0x; only its tail under the blurred end card runs at 0.78x.
 '14': [(0.00, 'z1', 0.00, 0.951), (5.30, 'z2', 0.00, 0.85), (8.30, 'z3', 0.00, 1.0), (11.90, 'z2', 2.55, 1.0),
        (14.38, 'z4', 0.00, 0.98), (18.00, 'z5', 0.00, 0.94), (21.40, 'z6', 0.00, 0.94), (26.75, 'z7', 0.00, 0.91),
        (30.05, 'z8', 0.00, 1.0), (34.70, 'z3', 3.60, 1.0), (36.05, 'z4', 3.56, 0.85), (37.75, 'z8', 4.65, 1.0),
        (40.27, 'z8', 7.17, 0.55, True)],   # follow CTA (2026-12-12): the longer send line runs to 45.33 s, so z8's tail
        # under the blurred end card is slowed from 0.78x to 0.55x to reach the clip's end (9.95 of 10.04 s) without a hold
 # v013 (2026-12-10): QC trims, all $0 (no clip-retake money left): t4 throws the WHOLE ax (head and handle) into the river
 # from ~2.35 s, so it plays the swing to 2.25 s, cuts away to Elisha turning (t2's middle) and comes back for the splash
 # only (from 3.40 s); t6 raises a whole ax WITH a handle from ~2.5 s, so it is used only to 2.45 s (the dark iron breaking
 # the surface) and t7 (the floating iron head alone) carries 'made the iron float'; in t7 Elisha's staff grows an ax head
 # from ~1.8 s, hidden by build_track MOVE['t7'] (a 1.5x push-in on the young prophet). t7 is a 5 s clip, so it ends in the
 # opt-in hold under the blurred end card (2.1 s), as v012 does.
 # Follow CTA (2026-12-12): the send line 'Follow for the next story in context.' makes the hold 3.36 s; finish.sh END_DRIFT
 # gives the blurred end card background a slow push-in, so the held frame is never a still (audit: <= 5 s with drift).
 '13': [(0.00, 't1', 0.00, 0.90), (2.90, 't2', 0.00, 0.88), (5.45, 't3', 0.00, 0.95), (10.50, 't4', 0.00, 1.0),
        (12.75, 't2', 2.244, 1.0), (13.55, 't4', 3.40, 0.95), (15.25, 't1', 2.61, 1.0), (17.45, 't5', 0.00, 1.0),
        (19.10, 't2', 3.044, 0.86), (21.40, 't6', 0.00, 0.86), (24.25, 't7', 0.00, 0.88), (26.60, 't5', 1.65, 0.9417),
        (30.20, 't7', 2.07, 0.87), (33.61, 't7', None, 0, True)],
 # v015 (2026-12-11): 7 x 5 s clips cover 0-35.65 s (35.3 s of footage), so n3 (0.85x), n5 (0.87x), n6 (0.93x) and n7 (0.89x)
 # run slightly slow; n2's unused tail (the quiet fold) bridges the baby and the heavenly army ('Then a multitude...'); n6 (the
 # baby) starts under the end of the 2:11 card ('a Savior, who is Christ the Lord'); n8 plays at 1.0x to the end.
 # Independent review fix (2026-12-11): h6 now speaks the full 2:13 excerpt ('Suddenly, ... praising God and saying,'), +1.9 s;
 # absorbed at $0 by n6 at 0.85x and n2's whole unused tail at 0.9x, n7 unchanged at 0.89x.
 '15': [(0.00, 'n1', 0.00, 1.0), (4.04, 'n2', 0.00, 1.0), (6.70, 'n3', 0.00, 0.85), (12.60, 'n4', 0.00, 0.985),
        (17.70, 'n5', 0.00, 0.87), (23.40, 'n6', 0.00, 0.85), (29.30, 'n2', 2.66, 0.9), (31.94, 'n7', 0.00, 0.89),
        (37.53, 'n8', 0.00, 1.0)],
 # v019 (2026-12-14, Jonah 2): 7 clips (six 5 s + one 10 s, y2 usable to 4.60 s) for 47.66 s, so almost every frame is used:
 # 0.87x everywhere (y2's storm at 1.0x); y4 and y1 are split (their tails carry 'Answered. Past tense.' / 'still inside the
 # fish'); y3's tail (Jonah sinking, the fish rising under him) carries 'Salvation belongs to the LORD'; y7 (the shore) runs from
 # 'Only then' to the end card, slows to 0.5x under it and ends in the opt-in hold (<= 3 s, blurred live end card with drift).
 '19': [(0.00, 'y1', 0.00, 0.87), (4.60, 'y2', 0.00, 1.0), (9.00, 'y3', 0.00, 0.87), (12.40, 'y4', 0.00, 0.87),
        (16.65, 'y5', 0.00, 0.87), (22.40, 'y4', 3.70, 0.87), (23.90, 'y1', 4.00, 0.87), (25.05, 'y6', 0.00, 0.87),
        (30.80, 'y3', 2.96, 0.87), (33.05, 'y7', 0.00, 0.87), (44.40, 'y7', 9.875, 0.5, True), (44.70, 'y7', None, 0, True)],
 # v016-v018 (2026-12-13, batch re-cuts at $0): new scripts cut from footage already owned (v009 j-clips, v012 r-clips +
 # v013 t-clips, v011 w-clips + v015 n-clips). Forward only, 0.85-1x before the end card, <= 9 clips; only the tail under
 # the blurred end card runs slower.
 '16': [(0.00, 'j1', 0.00, 0.90), (3.70, 'j2', 0.00, 0.855), (9.55, 'j5', 0.00, 0.926), (14.95, 'j4', 0.00, 0.90),
        (19.95, 'j1', 3.33, 0.88), (21.85, 'j6', 0.00, 0.87), (25.30, 'j3', 0.00, 0.90), (27.75, 'j7', 0.00, 0.93),
        (35.60, 'j3', 2.20, 0.85), (38.89, 'j7', 7.30, 1.0), (39.43, 'j7', 7.84, 0.65, True)],
 '17': [(0.00, 'r1', 0.00, 0.95), (5.30, 'r2', 0.00, 0.95), (9.70, 'r3', 0.00, 0.95), (12.00, 'r6', 0.00, 0.95),
        (13.90, 'r8', 0.00, 0.95), (15.90, 'r5', 0.00, 0.95), (20.00, 't3', 0.00, 0.95), (25.10, 'r8', 1.90, 0.95),
        (28.40, 'r3', 2.185, 0.89), (31.60, 't2', 0.00, 0.95), (34.40, 't5', 0.00, 0.95), (37.557, 't5', 2.999, 0.61, True)],
 # v018 revised 2026-12-13 (coordinator review): the shepherds-at-the-trough clip (n8) now plays only under the Luke line;
 # the later-visit inference ('Matthew gives no date ...') plays over the scribe studying the scroll (w2), never the trough.
 '18': [(0.00, 'w4', 0.00, 0.95), (3.80, 'n8', 0.00, 1.0), (9.40, 'w1', 0.00, 0.95), (12.10, 'w3', 0.00, 0.95),
        (16.60, 'w5', 0.00, 0.95), (19.90, 'w4', 3.61, 0.95), (21.30, 'w8', 0.00, 1.0), (27.30, 'w6', 0.00, 0.95),
        (31.80, 'w2', 0.00, 0.95), (37.10, 'w7', 0.00, 0.95), (40.49, 'w8', 6.00, 1.0)],
 # v020-v022 (2026-12-16): built exactly as v019. v020: q4 and q7 have a light floor band in the bottom ~8% / ~3% (framed out
 # by build_track MOVE_EP); q6 (Pharaoh) is split: its start under 'Then Pharaoh called his sorcerers', its turn-away under
 # 7:13. v021: u1 is split (the hook; its tail, Jesus walking out of the crowd, leads into 4:30). v022: o3b (a second clip of
 # the cross picture) is used from 1.20 s, after a cut to o1's tail, so the two takes never meet; o5 only to 2.00 s (smoke).
 '20': [(0.00, 'q1', 0.00, 0.857), (4.20, 'q2', 0.00, 0.85), (10.10, 'q3', 0.00, 0.85), (15.95, 'q6', 0.00, 0.87),
        (17.90, 'q4', 0.00, 0.93), (23.30, 'q5', 0.00, 0.85), (29.20, 'q6', 1.70, 0.85), (33.06, 'q7', 0.00, 1.0),
        (39.91, 'q7', 6.85, 0.87, True)],
 '21': [(0.00, 'u1', 0.00, 0.88), (3.90, 'u2', 0.00, 0.85), (9.80, 'u3', 0.00, 0.85), (15.70, 'u4', 0.00, 0.85),
        (21.60, 'u5', 0.00, 0.85), (27.50, 'u1', 3.44, 0.85), (29.30, 'u6', 0.00, 0.95), (33.00, 'u7', 0.00, 1.0)],
 '22': [(0.00, 'o1', 0.00, 0.878), (4.10, 'o2', 0.00, 0.90), (9.30, 'o3', 0.00, 0.85), (15.20, 'o1', 3.60, 0.85),
        (16.88, 'o3b', 1.20, 0.85), (20.10, 'o4', 0.00, 0.85), (26.00, 'o5', 0.00, 0.87), (28.30, 'o6', 0.00, 0.88),
        (34.00, 'o7', 0.00, 1.0), (40.87, 'o7', 6.87, 0.868, True)],
}
# ---- v009 (Numbers 13-14) and v010 (Exodus 3-4), 2026-12-09, built exactly as v007/v008 (PHOTO, LIVE, forward-only EDIT).
# 7 clips each (six 5 s + one 10 s). References: j3 = Caleb and Joshua (j7 shows them decades later, aged on purpose:
# "Decades later, both did"); x2 = Moses. God is never depicted: the bush is plain steady flame; in x4 (the snake) no staff.
V9 = _story2(9, {'j1': ['j3.png'], 'j5': ['j3.png'], 'j6': ['j3.png'], 'j7': ['j3.png']})                         # Numbers 13-14
V10 = _story2(10, {s: ['x2.png'] for s in ('x1', 'x4', 'x5', 'x6', 'x7')})                                         # Exodus 3-4
# ---- v011 (Matthew 2, Christmas) and v012 (1 Kings 19, Elijah & Elisha 1 of 3), 2026-12-10, built exactly as v007-v010.
# 8 clips each (seven 5 s + one 10 s). References: w1 = the eldest wise man, w2 = the scribe; r1 = Elijah (copied to
# img/R_elijah.png for the later parts), r4 = the angel (plain man, off-white linen robe, no wings, halo or glow). God is never
# depicted (the Carmel fire is plain flame). Elijah never carries a staff (Elisha's marker).
# Retakes 2026-12-10 (pictures only): w1 take 1 came back as a hooded local elder in a striped shawl, not an eastern traveller;
# w2 take 1 put a blue-striped (modern tallit) shawl on the scribe (review #8 asks for a plain fringed mantle) -> edited from
# take 1; r1 take 1 came back as a landscape inset between blank bands -> re-made with a stronger full-frame portrait clause.
REFNOTE['raw/w2_take1'] = ''
_W1 = ("He is clearly a foreign traveller from Persia, not a local: his head is uncovered except for a soft rounded dark-red "
       "felt cap; he wears a deep blue travelling coat with a gold-embroidered edge, open at the neck over a saffron tunic; no hood, "
       "no shawl, no stripes. ")
_W2 = ("Edit the reference picture: keep everything identical (the same man, face, pose, room, scroll, lamp and table) but make "
       "his shawl a plain undyed cream wool mantle with no stripes at all and no blue anywhere, only small white knotted fringes "
       "(tzitzit) at its corners. ")
_PLAIN = " The scribes' mantles are plain undyed cream wool with no stripes and no blue, small white fringes at the corners."
_R1 = ("Vertical close-up portrait photograph: his head and shoulders fill the whole tall frame from top to bottom, the broom "
       "branches above him and his dark-brown mantle below; no landscape band, no inset picture. ")
V11 = _story2(11, {'w2': ['raw/w2_take1.png'], 'w3': ['w1.png'], 'w4': ['w1.png'], 'w5': ['w2.png'], 'w7': ['w1.png'], 'w8': ['w1.png']},
              {'w1': _W1, 'w2': _W2, 'w3': _W1, 'w7': _W1, 'w8': _W1})                                                    # Matthew 2:1-12
V11 = [s if s[0] != 'w5' else s[:4] + (s[4] + _PLAIN,) + s[5:] for s in V11]
# r1 take 2 (full frame) had a pasted cloth band with a hard seam across the lower third, and the young dark-haired look read
# like a stock Jesus figure; take 3 edits take 2 (same man) into an older, greyer, wilder Elijah in a tight close-up.
REFNOTE['raw/r1_take2_seam'] = ''
_R1 = ("Edit the reference picture into a tight head-and-shoulders close-up of the same man under the same flowering broom bush "
       "(crop away his legs and the cloth over them; no seams, no bands): make him clearly older, in his late fifties, a gaunt, "
       "deeply lined, sun-weathered face, his long wild windblown hair dark grey heavily streaked with grey, a rough unkempt "
       "grey-streaked beard; the same coarse dark-brown hair-cloth mantle over his shoulders. ")
V12 = _story2(12, {'r1': ['raw/r1_take2_seam.png'], 'r2': ['r1.png'], 'r3': ['r1.png'], 'r4': ['r1.png'], 'r5': ['r1.png', 'r4.png'], 'r6': ['r1.png'],
                   'r7': ['r1.png', 'r4.png'], 'r8': ['r1.png']}, {'r1': _R1})                                                       # 1 Kings 19:1-8
# $0 picture fixes 2026-12-10 (no retake money left): w5 and r5 came back as a sharp band (an inset) between blurred bands;
# both are cropped to 9:16 from the sharp band and upscaled (w5: x 230-662, y 304-1072; r5: x 220-546, y 398-977 of the 768x1376
# originals in img/raw/*_take1_inset.png) before animating.
# ---- v014 (2 Kings 5, Naaman; Elijah & Elisha 2 of 3) and v013 (2 Kings 6, the ax head; 3 of 3), 2026-12-10, built exactly
# as v011/v012. References: z1 = Naaman (an Aramean commander, foreign court look, not Israelite), passed to z2, z4, z6-z8;
# t2 = Elisha (copied to img/R_elisha.png for the series and the long-form; bald on top, 2 Kings 2:23; Elijah's mantle, plain
# staff), passed to t3, t6, t7; t1 = the young prophet who lost the ax head, passed to t4 and t7. Elisha is not shown in v014
# (the point of 5:10-11 is that he doesn't come out). Budget (owner total $30.44 for v011-v014): z5's picture is a $0 crop of
# z4's clip (a cut-in on Naaman at the chariot), and t7 is a 5 s clip (not 10 s): v013 is 35.8 s, so the last shot ends in the
# opt-in tail/hold under the blurred end card, as in v012.
REFNOTE.update({'z1': "Naaman looks exactly like the Aramean general in the {w} reference picture (same face, hair and beard; the same armour and cloak wherever he wears them). ",
                't1': "The young prophet who lost the ax head looks exactly like the young man in the {w} reference picture (same face, curly dark hair, short dark beard, brown tunic). ",
                't2': "Elisha looks exactly like the prophet in the {w} reference picture (same face, bald crown, short greying beard, dark-brown hair-cloth mantle, grey-blue tunic, plain staff). "})
_NAAMAN = ("Naaman is clearly a foreign Aramean (Syrian) commander, not an Israelite: his black hair and short beard are neatly "
           "trimmed and oiled in the Aramean court fashion, a gold band on his upper arm, a broad bronze-studded leather belt; no "
           "prayer shawl, no fringes, no helmet. ")
_ELISHA = ("Elisha is visibly older than the young prophets around him: late forties, a weathered face, the top of his head bald "
           "and bare (no head covering, no hood), short dark hair only at the sides, his short dark beard touched with grey. ")
_FULL = ("One single full-frame vertical photograph that fills the whole tall frame from top to bottom; no blurred or blank "
         "bands above or below, no inset picture. ")
# z1 take 1 (2026-12-10) came back as a sharp band (y 302-1074) between blurred bands: $0 fix, cropped to 9:16 from the band
# (x 170-604; original in img/raw/z1_take1_inset.png) and upscaled; that crop is the hook shot and the Naaman reference.
# z4 take 1 came back as a sharp band between blurred bands (img/raw/z4_take1_inset.png); take 2 re-frames it (edit).
REFNOTE['raw/z4_take1_inset'] = ''
_Z4 = ("Re-frame the scene in the first reference picture as one full-bleed tall vertical photograph that fills the whole frame "
       "edge to edge: extend it upward (the stone house wall, the doorway's lintel and clear sky) and downward (the dusty street, "
       "both men's legs and feet, sandals); no blank, blurred or repeated bands, no inset picture, no seams. Same two men, same "
       "faces, same poses (Naaman standing beside his horses), same horses and chariot. ")
V14 = _story2(14, {'z2': ['z1.png'], 'z4': ['raw/z4_take1_inset.png', 'z1.png'], 'z6': ['z1.png'], 'z7': ['z1.png'], 'z8': ['z1.png']},
              {'z1': _NAAMAN, **{z: _FULL for z in ('z2', 'z6', 'z7', 'z8')}, 'z4': _Z4})   # 2 Kings 5:1-14
# z4 take 2 still had a repeated band with a hard seam across the top (y 0-398; img/raw/z4_take2_seam.png): $0 fix, cropped
# below the seam to 9:16 (x 86-634, y 402-1376) and upscaled. Naaman stands beside his horses (5:9 'stood at the door'), not in
# the chariot, so the z4 and z5 clip prompts say so (z5 is a $0 cut-in cropped from z4's clip).
_CP = {'z4': "The messenger steps forward from the doorway toward Naaman and begins to speak calmly; Naaman listens, frowning, and "
             "glances past him at the empty doorway; the horses shift and toss their heads.",
       'z1': "Naaman slowly turns his raised hand and looks at the faint pale patches on it and on his forearm, his jaw tightening; "
             "then he lifts his eyes and stares ahead, proud but troubled, and lowers his hand under the edge of his cloak; the camera "
             "pushes in slowly. No sores appear; the patches stay faint.",
       'z7': "Naaman wades one step deeper, then kneels down into the river so the water closes over him, dips completely under, "
             "and rises again, water streaming from his hair; the servants on the bank watch quietly; the river flows gently; reeds "
             "sway. No splashing frenzy.",
       'z5': "Naaman's face hardens into anger; he throws up one hand in disgust and turns sharply away toward his horses, his cloak "
             "swinging. No shouting into the camera."}
V14 = [s if s[0] not in _CP else s[:5] + (_CP[s[0]] + LIVE,) for s in V14]
# z5: no picture call; img/z5.png is cropped from z4's clip (see qc notes), so its picture prompt is unused
# t1 take 1 came back as a sharp band (y 174-1202) between blurred bands: $0 fix, cropped to 9:16 from the band (x 0-576;
# original in img/raw/t1_take1_inset.png) and upscaled; the crop is the hook shot and the reference for t4 and t7.
V13 = _story2(13, {'t3': ['t2.png'], 't4': ['t1.png'], 't6': ['t2.png'], 't7': ['t1.png', 't2.png']}, {'t1': _FULL, 't2': _FULL + _ELISHA, 't3': _FULL + _ELISHA, **{t: _FULL for t in ('t4', 't5', 't6', 't7')}})   # 2 Kings 6:1-7
# t6 take 1 came back as three stacked panels (river / Elisha / the stick in the water; img/raw/t6_take1_panels.png); take 2
# asks for one continuous shot, Elisha on the bank in the upper half and the stick on the water below him.
_T6 = ("ONE single continuous photograph, NOT a collage: no panels, no split screen, no stacked pictures, no dividing lines. One "
       "camera looking down the riverbank from a slightly high angle: Elisha stands on the muddy bank in the upper half of the "
       "frame, and the calm river fills the lower half, with the short stick floating on it just below him. ")
V13 = [s if s[0] != 't6' else s[:4] + (s[4].replace(_FULL, _FULL + _T6),) + s[5:] for s in V13]
V13 = [s if s[0] != 't7' else s[:2] + ('clip',) + s[3:] for s in V13]   # 5 s, not 10 s (budget; see above)
# ---- v015 (Luke 2:8-16, the shepherds; Christmas Day), 2026-12-11, built exactly as v011 (PHOTO, LIVE, forward-only EDIT).
# 8 clips (seven 5 s + one 10 s). References: n1 = the young shepherd (passed to n2, n3, n5, n7, n8); n3 = the angel (passed
# to n4: clean-shaven, short dark hair, plain white linen robe, no wings, no halo, so he doesn't read as a stock Jesus figure).
REFNOTE.update({'n1': "The young shepherd looks exactly like the young man in the {w} reference picture (same face, short dark beard, undyed wool head-cloth, brown wool cloak). ",
                'n3': "The angel looks exactly like the tall clean-shaven man in the plain white linen robe in the {w} reference picture (same face, short dark hair, robe; no wings, no halo). "})
V15 = _story2(15, {'n2': ['n1.png'], 'n3': ['n1.png'], 'n5': ['n1.png'], 'n7': ['n1.png'], 'n8': ['n1.png'], 'n4': ['n3.png']},
              {s: _FULL for s in ('n1', 'n2', 'n3', 'n4', 'n5', 'n6', 'n7', 'n8')})                                  # Luke 2:8-16
# n6 take 1 came back as three stacked panels (img/raw/n6_take1_panels.png); take 2 re-frames its sharp middle panel
# (img/raw/n6_take1_mid.png: the baby in the stone trough, Mary's hand) as one full-frame vertical photograph.
REFNOTE['raw/n6_take1_mid'] = ''
_N6 = ("Re-frame the scene in the reference picture as ONE single continuous full-bleed tall vertical photograph that fills the "
       "whole frame edge to edge, NOT a collage: no panels, no stacked pictures, no dividing lines, no blank or blurred bands. "
       "Keep the same sleeping baby, the same stone trough, straw and cloth, and the same hand; seen from slightly above, the "
       "trough fills the middle of the frame, with the rough stone floor and straw below it and the dim stone wall with a small "
       "clay oil lamp on a ledge above it. ")
V15 = [s if s[0] != 'n6' else s[:3] + (['raw/n6_take1_mid.png'], s[4].replace(_FULL, _N6)) + s[5:] for s in V15]
# n8 take 1 came back as a sharp band (y 302-1074) between two bands of plain stone wall (img/raw/n8_take1_inset.png); too wide
# to crop to 9:16 without losing people, so take 2 re-frames the band (img/raw/n8_take1_mid.png) as one full-frame photograph.
REFNOTE['raw/n8_take1_mid'] = ''
_N8 = ("Re-frame the scene in the first reference picture as ONE single continuous full-bleed tall vertical photograph that fills "
       "the whole frame edge to edge: extend it upward (the low rough rock ceiling of the room, dim lamplight on the stone) and "
       "downward (the earth floor with scattered straw, the shepherds' knees and sandals); no repeated wall bands, no blank or "
       "blurred bands, no inset picture, no seams. Same people, same faces, same poses, same trough and baby, same doorway. ")
V15 = [s if s[0] != 'n8' else s[:3] + (['raw/n8_take1_mid.png', 'n1.png'], s[4].replace(_FULL, _N8)) + s[5:] for s in V15]
# n3 clip take 1 grew wings from ~1.8 s, then light rays and a smoke plume, and the shepherds dissolved into the flock
# (clip/raw/n3_take1_wings.mp4); take 2 ($0.21, the one clip retake the $3.00 approval allowed) asks for a locked-off camera.
V15 = [s if s[0] != 'n3' else s[:5] + ("Locked-off camera, no camera movement. The shepherds shrink back in fear where they are: the young one keeps "
       "his arm raised against the light, the old one stays on his knees, the boy clings to his cloak; the sheep shuffle and "
       "bunch together. The angel stands perfectly still with his arms at his sides; his plain white robe does not change. "
       "The soft white-gold light over the field stays steady. No wings appear at any time, no light rays, no flashes, no "
       "smoke, no new people." + LIVE,) for s in V15]
# ---- v019 (Jonah 1:17-2:10, Jonah's prayer inside the fish), 2026-12-14, built exactly as v015 (PHOTO, LIVE, forward-only
# EDIT). Owner approved about $2.40 (2026-12-14): 7 pictures + six 5 s clips + one 10 s clip = $2.24. Reference: the race005
# Jonah portrait (owned, $0; copied to img/R_jonah.png) for every shot with Jonah (y6 has no people).
REFNOTE['R_jonah'] = ("Jonah looks exactly like the man in the {w} reference picture (same face, long untidy dark hair streaked "
                      "with grey, grey-streaked dark beard, coarse dark-brown wool cloak). ")
V19 = _story2(19, {s: ['R_jonah.png'] for s in ('y1', 'y2', 'y3', 'y4', 'y5', 'y7')}, {s: _FULL for s in ('y1', 'y2', 'y3', 'y4', 'y5', 'y6', 'y7')})   # Jonah 1:17-2:10
# Picture QC 2026-12-14: y2 and y5 take 1 came back as a sharp band (y 302-1020 / 302-1074) between blurred bands ($0 fix:
# cropped to 9:16 from the band, x 214-618 / 170-604, and upscaled; originals in img/raw/y2_take1_inset.png, y5_take1_inset.png).
# y4 take 1 put a ring of seaweed round Jonah's forehead in front of a bright halo-like glow, which read as a crown on a stock
# Jesus figure (img/raw/y4_take1_crown.png); take 2 ($0.08) edits it out and darkens the glow behind his head.
REFNOTE['raw/y4_take1_crown'] = ''
_Y4 = ("Edit the reference picture: keep everything identical (the same man, face, eyes closed, wet hair and beard, pressed hands, "
       "cloak, framing and lighting on his face) but remove the seaweed from his forehead and head completely: nothing at all on "
       "his head, no band, no wreath, no crown, no ring; his wet hair falls naturally. Make the background behind his head dark: "
       "no bright ring, glow or halo behind his head, only dim, dark, wet ribbed walls. ")
V19 = [s if s[0] != 'y4' else s[:3] + (['raw/y4_take1_crown.png'], PHOTO + ' ' + _Y4 + 'Same photographic style as the reference pictures. ' + _json.loads((ROOT / 'episodes/verse/v019.json').read_text())['shots'][3]['picture_prompt']) + s[5:] for s in V19]
# ---- v020-v022 (2026-12-16): three story Shorts built exactly as v019 (PHOTO, LIVE, _FULL, forward-only EDIT). Owner approved
# 2026-12-16, hard cap $9.00 for all three incl. retries (fal.py CAP 49.14). 7 clips each (six 5 s + one 10 s).
# v020 Exodus 7:8-13 (+8:18-19): Moses = v010's x2 (empty-handed); Aaron (83, white beard, deep-blue mantle) holds and casts
# the rod; q2 defines Aaron, Moses and Pharaoh for the later shots, q4 the three magicians.
REFNOTE['q2'] = ("Aaron (the very old man with the long white beard, deep-blue mantle and the wooden rod), Moses (white-grey beard, dark "
                 "brown cloak, empty-handed) and Pharaoh (blue-and-gold striped royal headcloth, gold collar) look exactly like in the {w} "
                 "reference picture, wherever they appear (same faces, beards, clothes); the same palace hall. ")
REFNOTE['q4'] = ("The three magicians look exactly like the three shaven-headed men in the {w} reference picture (same faces, white linen "
                 "robes, leopard-skin sashes). ")
V20 = _story2(20, {'q2': ['x2.png'], 'q1': ['q2.png'], 'q3': ['q2.png'], 'q4': ['q2.png'], 'q6': ['q2.png'], 'q5': ['q4.png'],
                   'q7': ['q4.png', 'q2.png']}, {s: _FULL for s in ('q1', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7')})   # Exodus 7:8-13
# v021 Luke 4:16-30 and v022 Mark 15:33-36 + Psalm 22: Jesus = v008's m1 (face shown, owner 2026-12-09). On the cross he wears
# no robe (Mark 15:24), so v022 passes m1 as img/R_jesus.png (a symlink to m1.png) whose note takes only his face and hair.
REFNOTE['u1'] = "The village men look like the angry crowd in the {w} reference picture (same plain tunics, head-cloths and rocky hilltop). "
REFNOTE['u2'] = "The same small stone synagogue and the same villagers as in the {w} reference picture. "
V21 = _story2(21, {'u1': ['m1.png'], 'u2': ['m1.png'], 'u3': ['u2.png'], 'u4': ['u2.png'], 'u5': ['m1.png', 'u1.png'],
                   'u6': ['m1.png', 'u1.png'], 'u7': ['m1.png']}, {s: _FULL for s in ('u1', 'u2', 'u3', 'u4', 'u5', 'u6', 'u7')})   # Luke 4:16-30
# Picture QC 2026-12-16: u2 take 1 came back as a sharp band (y 398-977) between repeated wall bands (img/raw/u2_take1_bands.png);
# take 2 re-frames the band (img/raw/u2_inset.png) as one full-frame photo, as v007 g3 / v015 n8 did.
REFNOTE['raw/u2_inset'] = ''
_U2 = ("Re-frame the scene in the reference picture as one full-bleed tall vertical photograph that fills the whole frame edge to "
       "edge: extend it upward (the plain stone wall and one high window with daylight, the wooden roof beams) and downward (the "
       "stone floor and the stone benches with the seated listeners' backs and feet); no repeated windows, no seams, no blank, "
       "blurred or repeated bands, no inset picture. Same man reading the scroll, same face, same clothes, same listeners. ")
V21 = [s if s[0] != 'u2' else s[:3] + (['raw/u2_inset.png', 'm1.png'], s[4].replace(_FULL, _U2)) + s[5:] for s in V21]
REFNOTE['R_jesus'] = ("Jesus has exactly the face, hair and beard of the man walking in front in the {w} reference picture (take only his "
                        "face and hair: on the cross he wears no robe and no mantle, only a plain white linen cloth around his waist). ")
REFNOTE['o1'] = "The same rocky hill, the same three wooden crosses and the same dark sky as in the {w} reference picture. "
REFNOTE['o5'] = ("David looks exactly like the kneeling king in the {w} reference picture (same face, grey-streaked dark beard, dark-red "
                 "mantle, thin gold circlet). ")
V22 = _story2(22, {'o1': ['R_jesus.png'], 'o3': ['R_jesus.png', 'o1.png'], 'o4': ['o1.png'], 'o6': ['o5.png'], 'o7': ['o1.png']},
              {s: _FULL for s in ('o1', 'o2', 'o3', 'o4', 'o5', 'o6', 'o7')})   # Mark 15:33-36, Psalm 22
# Picture QC 2026-12-16 (v020/v022): q6 take 1 had a repeated band below y 916 ($0: cropped to 9:16 from y 0-916, x 140-655,
# upscaled; original img/raw/q6_take1_band.png). q1 and q3 take 1 still showed Aaron's rod (in his hand / lying on the floor)
# beside his serpent, which contradicts 7:10 ('it became a serpent'); o3 take 1 read as a man standing behind a dirt mound in
# front of a cross. All three retaken as edits ($0.08 each) from img/raw/*_take1.png.
for _k in ('raw/q1_take1', 'raw/q3_take1', 'raw/o3_take1'): REFNOTE[_k] = ''
_ED = "Edit the reference picture: keep everything else identical (the same people, faces, clothes, poses, room, light and framing), but "
_FIX = {'q1': _ED + ("Aaron, the old man with the white beard and the deep-blue mantle, now holds nothing: remove the wooden rod from his "
               "hands completely, his hands hang empty at his sides; make the snake nearest to him clearly much larger and thicker than "
               "the other snakes; no stick or rod anywhere on the floor. "),
        'q3': _ED + ("remove the loose wooden stick lying on the floor completely: there is no rod or stick anywhere, only the one coiled "
               "snake at Aaron's feet; Aaron's hands are empty. "),
        'o3': ("Edit the reference picture into a proper low-angle view of a crucifixion, seen from below and close: keep the same man, "
               "face, hair, beard and anguished upward look, but his arms are stretched out flat along the wooden crossbeam behind him "
               "(his hands at the far ends of the beam, out of frame), his body against the upright of the cross; remove the dirt mound "
               "and the ground from the foreground completely: below his waist only the wooden upright and the dark sky; the two other "
               "crosses small in the background. No blood, no wounds, no crown. ")}
for _n, _ids in (('20', ('q1', 'q3')), ('22', ('o3',))):
    ALL_ = {'20': 'V20', '22': 'V22'}[_n]
    globals()[ALL_] = [s if s[0] not in _ids else s[:3] + ([f'raw/{s[0]}_take1.png'], PHOTO + ' ' + _FIX[s[0]] + 'Same photographic style as the reference picture. ' + s[4].split('Same photographic style as the reference pictures. ', 1)[-1]) + s[5:] for s in globals()[ALL_]]
# q5 take 1 had three sharp rectangular patches of white robes pasted over the background (img/raw/q5_take1.png): retaken as an edit.
REFNOTE['raw/q5_take1'] = ''
_FIX['q5'] = _ED + ("remove the three pasted rectangular patches of white robes completely: behind the snakes the background is one "
                    "continuous, softly blurred dark palace hall with a few sandalled feet and white linen hems far back, no rectangles, "
                    "no panels; in the middle of the floor the large brown snake clearly has the tail of a smaller brown snake in its "
                    "open jaws, swallowing it. ")
V20 = [s if s[0] != 'q5' else s[:3] + (['raw/q5_take1.png'], PHOTO + ' ' + _FIX['q5'] + 'Same photographic style as the reference picture. ' + s[4].split('Same photographic style as the reference pictures. ', 1)[-1]) + s[5:] for s in V20]
# q5 take 2 (edit) kept the patches (img/raw/q5_take2.png); take 3 is a fresh picture with no reference and no people.
V20 = [s if s[0] != 'q5' else s[:3] + ([], PHOTO + ' ' + _FULL + ("Close to the polished dark stone floor of an ancient Egyptian palace hall "
       "lit by warm torchlight, low angle: in the middle of the frame a large, thick brown snake has the tail of a smaller brown snake in "
       "its open jaws and is swallowing it; two more small brown snakes lie nearby on the floor. In the soft-focus background, the base "
       "of a painted column and a flickering torch. Natural, not gory: no blood. No people, no feet, no clothing anywhere, no writing.")) + s[5:] for s in V20]
# Clip QC 2026-12-16: q1 take 1 pushed in and grew a second blue-robed Aaron walking forward plus a crowd of extra magicians
# from ~2.1 s (clip/raw/q1_take1_crowd.mp4); q5 take 1 had a modern man in shorts walk in from the top from ~1.8 s
# (clip/raw/q5_take1_man.mp4). Both retaken ($0.21 each) with a locked-off camera and no new people.
_LOCK = ("Locked-off camera, no camera movement, no zoom. No new people appear at any time; nobody walks into the frame; the people "
         "already in the picture stay where they are. ")
V20 = [s if s[0] not in ('q1', 'q5') else s[:5] + (_LOCK + {'q1': "The largest snake slides slowly forward across the stone floor toward "
       "the three smaller snakes, which coil back; the three magicians lean back in alarm where they stand; Aaron stands still, his "
       "hands empty; the torchlight flickers.", 'q5': "The large snake slowly draws the smaller snake's tail further into its jaws, "
       "swallowing it; the other small snakes lie still on the floor; the torch flame flickers in the background."}[s[0]] + LIVE,) for s in V20]
# v022 THE VERSE beat (Mark 15:34) runs ~10.5 s, more than one 5 s clip at >= 0.85x: o3b is a second 5 s clip from the same
# picture (img/o3b.png is a symlink to o3.png; $0.21, no new picture) that continues the moment after the cry.
V22 = V22 + [('o3b', 0.0, 'clip', [], '', "Locked-off camera, no camera movement. Jesus, after the cry, slowly lowers his head a "
              "little, his eyes half closing, breathing heavily; his arms stay stretched along the crossbeam; the dark clouds move "
              "slowly behind him. No new people appear." + LIVE)]
# ---- v023 (2026-12-18): Leper Part 2 (Mark 1:43-45), sequel to v008. Owner approved 2026-12-18, hard cap $3.11 incl. retakes
# (fal.py CAP 52.58 -> 55.69). Built exactly as v021/v022 (PHOTO, _FULL, LIVE, forward-only EDIT). Shot ids k1-k8 (the script's
# n1-n8 collide with v015's img/clip files). Every picture is an edit with v008's own stills as references: Jesus = m1 (+ m5),
# the man = m7 (healed, face clear) + m3 (full figure); m8 = both; m4 = composition only for k7 (Part 1's lonely hillside).
_V23NOTE = {'m1': "Jesus looks exactly like the man in the cream robe and terracotta-red mantle walking in front in the {w} reference picture (same face, hair, beard, cream robe, terracotta mantle). ",
            'm5': "Jesus looks exactly like the standing man in the cream robe and terracotta-red mantle in the {w} reference picture (same face, hair, beard, clothes). ",
            'm7': "The man looks exactly like the kneeling man in the torn grey-brown wool cloak in the {w} reference picture (same face, dark beard, loose dark hair, torn cloak). ",
            'm3': "The man also matches the man in the torn grey-brown cloak walking in front in the {w} reference picture (same face, hair, beard, torn cloak), but healed: clean skin, no hand over his mouth; take only him, none of the other people in it. ",
            'm8': "Jesus and the man look exactly like the two men in front in the {w} reference picture (the standing man in the cream robe and terracotta mantle is Jesus; the kneeling man in the torn grey-brown cloak is the man); take only those two, none of the other people. ",
            'm4': ''}
def _v23():
    d = _json.loads((ROOT / 'episodes/verse/v023.json').read_text()); out = []
    for s in d['shots']:
        r = s['refs']; w = lambda i: ('first', 'second', 'third')[i]
        pre = ''.join(_V23NOTE[x.split('.')[0]].format(w=w(i)) for i, x in enumerate(r)) + 'Same photographic style as the reference pictures. '
        out.append((s['id'], 0.0, s['kind'], r, PHOTO + ' ' + _FULL + pre + s['picture_prompt'], s['clip_prompt'] + LIVE))
    return out
V23 = _v23()
# Picture QC 2026-12-18 (v023): k8 take 1 (img/raw/k8_take1.png) had the villagers walking toward the camera, away from a small
# Jesus behind them, with a village close behind: it read as people leaving him, the opposite of 1:45 'People came to him'.
# Take 2 ($0.08) turns the picture round: Jesus in the middle ground facing the camera, the villagers in the foreground seen
# from behind walking up the paths toward him, open wilderness with no houses.
_K8 = ("Keep Jesus' face, hair, beard and clothing exactly as in the reference pictures of him. Early-morning light over a wide, "
       "empty rocky wilderness valley with dry scrub and pale limestone; no houses, no village anywhere. Jesus (a Middle-Eastern man "
       "of about thirty with a kind, reverent, warm face, warm brown eyes, shoulder-length dark brown hair, short dark beard, cream "
       "linen robe, terracotta-red mantle over one shoulder) stands on a low rise in the middle of the frame, facing the camera, his "
       "face clearly visible, warm and welcoming, one hand slightly open at his side. In the foreground and lower half of the frame, "
       "seen from behind and from the side, six ordinary villagers walk up three footpaths away from the camera toward him: on the "
       "left a father carrying a small child on his shoulders; in the middle an old woman with a walking stick and a young woman "
       "beside her; on the right two fishermen in rough tunics. Their backs are to the camera; they are clearly coming to him. "
       "Exactly seven people, all fully inside the frame and on the ground; no crowd in the distance. Camera slightly high, behind "
       "the villagers. 9:16 vertical. First-century Galilee: period-accurate linen and wool clothing; no modern objects. No text, "
       "letters or signs anywhere in the picture.")
V23 = [s if s[0] != 'k8' else s[:4] + (s[4].split('Same photographic style as the reference pictures. ', 1)[0] + 'Same photographic style as the reference pictures. ' + _K8,
       "The villagers keep walking up the paths toward Jesus, their backs to the camera; Jesus steps forward to meet them with a warm "
       "smile and opens his hands in welcome; the camera slowly pushes in toward him. Faces stay steady; no new people appear." + LIVE) for s in V23]
# Clip QC 2026-12-18 (v023): k1 take 1 (clip/raw/k1_take1_into_village.mp4) had Jesus turn round at ~1.2 s and walk up the road
# INTO the village toward the villagers (the opposite of 1:45), with extra villagers appearing from ~3 s. Retaken ($0.21):
# he turns away from the village and walks off toward the open hills.
V23 = [s if s[0] != 'k1' else s[:5] + ("Very slow push-in, otherwise steady camera. Jesus stands still in the foreground for a moment, looking "
       "toward the village, as the four villagers by the houses point at him and take a few steps toward him; then Jesus calmly turns "
       "to his left, away from the village, and walks off the road toward the right edge of the frame, toward the open hills, his face "
       "in profile. He never walks toward the village or the villagers. Only the same four villagers; no new people appear." + LIVE,) for s in V23]
# k1 take 2 (clip/raw/k1_take2.mp4): he still walks a few steps up the road toward the village (~1.2-3.2 s) before leaving the
# road at the right; in the hook that read as him going INTO town. Take 3 ($0.21, the last clip of the reserve): locked-off
# camera, he turns and leaves straight out of the right edge across the wall. Take 3 is the hook (he turns his back on the
# village and walks off to the right); take 2's tail (him stepping off the road over the wall at the right while the villagers come
# down the road) is kept as k1b (clip/k1b.mp4 = take 2, img/k1b.png a symlink to k1.png) under 'So Jesus could no more openly enter'.
V23 = [s if s[0] != 'k1' else s[:5] + ("Locked-off camera, no camera movement. For the first moment Jesus stands still in the foreground, looking "
       "toward the village, as the four villagers by the houses point at him and start walking toward him down the road. Then Jesus "
       "turns to his left, toward the right edge of the frame, and walks straight out of the frame on the right, over the low stone "
       "wall into the olive trees, away from the village; we see him in profile. He does not walk up the road and does not go toward "
       "the village. Only the same four villagers; no new people appear." + LIVE,) for s in V23]
# v023 edit (2026-12-18), cut on build/v023_words.json: k1 split (the hook: Jesus sees the villagers coming and turns; its
# tail, him leaving the road for the hills, under 'So Jesus could no more openly enter into a city'); k5 carries the wilderness
# into 'Remember the law?'; k6 cut in on the Lev 13:46 line; k7 (the payoff) one unbroken shot at 0.85x; k8 runs under the
# viewer line and the silent end card.
EDIT['23'] = [(0.00, 'k1', 0.00, 0.86), (3.92, 'k2', 0.00, 0.90), (7.42, 'k3', 0.00, 0.90), (11.45, 'k4', 0.00, 0.87),
              (14.55, 'k1b', 3.40, 0.93), (16.25, 'k5', 0.00, 0.87), (22.00, 'k6', 0.00, 0.95), (24.75, 'k7', 0.00, 0.85),
              (30.65, 'k8', 0.00, 0.91)]
USABLE.update({'k4': 2.72,   # QC 2026-12-18: from ~2.75 s a woman with a baby steps out of the left doorway (new person); used to 2.70 s
               'k6': 2.70})  # QC 2026-12-18: from ~2.9 s two extra men walk in at the left and right; used to 2.61 s
V23 = V23 + [('k1b', 0.0, 'clip', [], '', 'k1 take 2 (see above); no new generation')]
# ---- v028 (2026-12-19): Elijah Part 2 (1 Kings 19:11-13), sequel to v017. Owner approved 2026-12-19, hard cap $3.11 incl.
# retakes (fal.py CAP 55.61 -> 58.72). Built as v023 (PHOTO, _FULL, LIVE, forward-only EDIT, silent end card). Shot ids el1-el8
# (no el* files in img/ or clip/; e1-e4 exist, so the exact-id lookup stays unambiguous). Every Elijah picture is an edit with
# v017's own on-screen stills as references: r1 (= R_elijah.png, the face), r2 (full figure in profile), r8 (from behind).
# el3 and el6 have no people (text-to-picture). God is never depicted. el8 is the 10 s clip (clip10).
_V28NOTE = {'r1': "Elijah looks exactly like the prophet in the {w} reference picture (same face, long untamed dark hair streaked with grey, full rough greying beard, coarse dark-brown hair-cloth mantle over an undyed tunic). ",
            'r2': "Elijah's full figure also matches the prophet in the dark-brown hair-cloth mantle and wide leather belt in the {w} reference picture (same face, hair length, mantle, belt); take only him, none of the other people, the altar or the fire in it. ",
            'r8': "Seen from behind, Elijah matches the prophet walking on the path in the {w} reference picture (same long dark-grey hair, dark-brown hair-cloth mantle, leather belt, undyed tunic); take only him. "}
def _v28():
    d = _json.loads((ROOT / 'episodes/verse/v028.json').read_text()); out = []
    for s in d['shots']:
        r = s['refs']; w = lambda i: ('first', 'second', 'third')[i]
        pre = (''.join(_V28NOTE[x.split('.')[0]].format(w=w(i)) for i, x in enumerate(r)) + 'Same photographic style as the reference pictures. ') if r else ''
        k = 'clip10' if s.get('seconds') == 10 else s['kind']
        out.append((s['id'], 0.0, k, r, PHOTO + ' ' + _FULL + pre + s['picture_prompt'], s['clip_prompt'] + LIVE))
    return out
V28 = _v28()
# el1 (dust), el3 (fire smoke), el5 (smoke past the mouth) and el6 (smoke threads in still air) show smoke or dust on purpose,
# so their clip prompts drop LIVE's "no smoke, no mist" (which would contradict the shot); the rest keep LIVE as is.
V28 = [s if s[0] not in ('el1', 'el3', 'el5', 'el6') else s[:5] + (s[5].replace(' no smoke, no mist, no text.', ' no text.'),) for s in V28]
# Picture QC 2026-12-19 (v028): el4 take 1 (img/raw/el4_take1_letterbox.png) came back as a wide band between black bars
# (not full frame) and lit by daylight, not firelight -> take 2 ($0.08) with a stronger full-frame clause and the face filling
# the frame. el7 take 1 (img/raw/el7_take1_daylight.png) was in bright afternoon light right after el6's dusk -> take 2 ($0.08)
# in cool blue dusk light (face and hands of take 1 were fine; it is kept as the fallback).
_EL_FULL = ("IMPORTANT: a single tall vertical portrait-format photograph that fills the entire 9:16 frame edge to edge; absolutely "
            "no black bars, no letterbox, no bands above or below, no inset image. ")
V28 = [s if s[0] != 'el4' else s[:4] + (s[4].replace(_FULL, _FULL + _EL_FULL).replace(
           "Close-up inside the dark cave: the face of Elijah", "Tall vertical close-up filling the whole frame, inside the dark cave at night: the head and shoulders of Elijah").replace(
           "lit only by the flickering orange glow of a fire outside the cave mouth", "lit only by the strong warm orange glow of a fire burning outside the cave mouth, deep shadow on the far side of his face, the dark rock wall behind him filling the top of the frame"),) + s[5:]
       for s in V28]
V28 = [s if s[0] != 'el7' else s[:4] + (s[4].replace(
           "in soft, cool dusk light from the mouth", "in soft, cool blue dusk light after sunset from the cave mouth (no sunlight; beyond the mouth the peaks are dark blue-grey under a deep blue evening sky)"),) + s[5:]
       for s in V28]
# Clip QC 2026-12-19 (v028): el1 take 1 (clip/raw/el1_take1_walks_out.mp4) had Elijah turn and walk OUT of the cave into the
# wind from ~0.8 s: the opposite of the payoff ("The wind didn't bring Elijah out. The quiet did."). Retaken ($0.21): he stays
# at the mouth and steps back into the cave. el6 take 1 (clip/raw/el6_take1_light_streak.mp4) grew a thin glowing ember streak
# rising straight up (~0.5-4.0 s) in THE VERSE shot: it could read as a beam of light standing for the voice (God is never
# depicted). Retaken ($0.21) with no sparks or streaks. el7 (he puts his hands over his face from ~3 s, not the mantle) is used
# only to ~3.0 s (USABLE); el8 covers "he wrapped his face in his mantle, went out".
V28 = [s if s[0] != 'el1' else s[:5] + ("Steady camera with a very slow push-in. Elijah stays at the cave mouth in the left foreground the whole "
       "time: the violent wind whips his hair and mantle, he turns his face away from the blast toward the camera, shields his face "
       "with his forearm and takes one step BACK into the cave, toward the camera. He never walks out of the cave and never turns his "
       "back to the camera. Outside, dust and sand stream past and rocks break off the ridge and tumble down the slope. Exactly one "
       "person; no new people appear." + LIVE.replace(' no smoke, no mist, no text.', ' no text.'),) for s in V28]
V28 = [s if s[0] != 'el6' else s[:5] + ("Slow, steady push-in toward the dark cave mouth for the whole clip. Total stillness: a few thin grey "
       "wisps of smoke rise slowly from the burnt scrub and fade; the last red embers dim; the evening sky stays the same. Nothing else "
       "moves. No sparks, no flying embers, no glowing streaks or lines of light, no lightning, no shooting stars, no light beams, no "
       "shapes in the smoke, no people." + LIVE.replace(' no smoke, no mist, no text.', ' no text.'),) for s in V28]
USABLE.update({'el7': 3.0})   # QC 2026-12-19: from ~3.1 s Elijah covers his face with his hands (not the mantle); used to 3.0 s
# Retakes 2026-12-19 (v028; the $3.11 cap is now fully used, so no further paid takes): el1 take 2 has him braced at the mouth,
# turning from the blast and shielding his face (0-2.3 s), then he walks out onto the slope (~2.5 s on): used to 2.89 s only.
# el6 take 2 has no ember streak but a shooting star crosses the TOP of the sky from ~1.3 s (and a small natural flame flares
# low left ~1.8-3 s): build_track frames el6 low (MOVE_EP zoom 1.25 -> 1.32, centre y 0.60), so the top ~20% of the clip, where
# the streak runs, is never on screen (checked frame by frame). el7 used to 3.12 s (hands rise to his mouth from ~3.2 s).
USABLE.update({'el1': 2.90, 'el7': 3.12})
# v028 edit (2026-12-19), cut on build/v028_words.json: el1 hook (wind) 0-3.4, cut into el2 (quake) just before "Then an
# earthquake"; el3 fire on "Then a fire"; el4 face on "Weeks earlier ... Carmel"; el5 on "God said, Go out"; el6 THE VERSE from
# 17.15 (main card up from ~16.9); el7 on "a thin silence ... The quiet did"; el8 from 26.75 ("When Elijah heard it ... went
# out", label, the last two lines), held under the silent blurred end card for its last 2.8 s (END_DRIFT keeps it moving).
EDIT['28'] = [(0.00, 'el1', 0.00, 0.85), (3.40, 'el2', 0.00, 0.90), (5.75, 'el3', 0.00, 0.90), (9.10, 'el4', 0.00, 0.87),
              (13.10, 'el5', 0.00, 0.87), (17.15, 'el6', 0.00, 0.85), (23.08, 'el7', 0.00, 0.85), (26.75, 'el8', 0.00, 0.85),
              (38.55, 'el8', None, 0, True)]
SEQ = {}   # legacy cut-sequence hook of build_track.plan (v007's old re-use plan, retired 2026-12-09)
ALL = {'1': V1, '2': V2, '3': V3, '4': V4, '5': V5, '6': V6, '7': V7, '8': V8, '9': V9, '10': V10, '11': V11, '12': V12, '13': V13, '14': V14, '15': V15, '19': V19, '20': V20, '21': V21, '22': V22, '23': V23, '28': V28}
# 2026-12-22 hook re-edits of the scheduled v001/v004/v005 (owner: "Yes, re-edit those three"), opt-in through VSUF=_h in
# build_track.py / audit_motion.py / finish.sh: the same clips (no new pictures or clips, $0), the hook clip first and moving
# from frame 0, cut times re-timed to the new narration (build/v00N_h_narration_timings.json; each cut sits in the pause
# before a beat, so the 0.4 s dissolve falls between words). v001: a1 is forward only (NOPP), so a2 still enters at 4.6 s.
# Without VSUF, V1/V4/V5 and every other Short build exactly as before.
_retime = lambda V, cuts: [(s[0], t) + tuple(s[2:]) for s, t in zip(V, cuts)]
VARIANT = {('1', '_h'): _retime(V1, [0.0, 4.6, 19.15]),            # a1 hook (j1), a2 from 4.6 (j1-j3), a3 from j4 (THE VERSE)
           ('4', '_h'): _retime(V4, [0.0, 6.95, 17.98, 25.48]),    # d1 hook (g1), d2 g2, d3 g3 (THE VERSE), d4 g4-g5
           ('5', '_h'): _retime(V5, [0.0, 6.91, 13.67, 21.66])}    # e1 hook (r0-r1), e2 r2, e3 r3 (THE VERSE), e4 r4-r6
# 2026-12-23 ~20 s cuts of the scheduled v012/v013 ($0 test: do shorter, single-moment Shorts hold more viewers than the
# ~40 s cuts?), opt-in through VSUF=_s: forward-only EDIT lists (same rules and audit as EDIT) on
# build/v01N_s_narration_timings.json, the same clips (no new pictures or clips). build_track.py / audit_motion.py use
# VARIANT[(N, '_s')] in place of EDIT[N] only when VSUF=_s; without it EDIT['12'] / EDIT['13'] build exactly as before.
# v012_s: r1 (the face, moving from frame 0) under the hook; r3 (he sinks under the bush) and r1's rest (head bowed, lips
# moving) under 19:4 (THE VERSE, low); r4 from 0.55 s so the angel's hand lands on "touched" (~10.2 s), r5 (the angel
# speaks, Elijah's eyes open) under "Arise and eat!" (label); r6 from 2.2 s (bread in hand, the jar, he lies down on
# "Sleep"), r7's second touch on "Twice", r8 (the journey) from "Only then", 1.0x to the end card, 0.64x under it (no hold).
VARIANT[('12', '_s')] = [(0.00, 'r1', 0.00, 1.0), (2.80, 'r3', 1.00, 1.0), (4.90, 'r1', 2.80, 0.98), (7.15, 'r4', 0.55, 1.0),
                         (10.80, 'r5', 0.00, 1.0), (12.50, 'r6', 2.20, 1.0), (14.70, 'r7', 0.00, 1.0), (15.50, 'r8', 0.00, 1.0),
                         (17.34, 'r8', 1.84, 0.64, True)]
# v013_s: t4's swing from frame 0 under the hook (to 2.20 s: the whole ax flies from ~2.35 s, QC 2026-12-10), the four
# prophets turning to the water (t5's start), t4's splash only (from 3.40 s), t1's turn and cry (from 2.30 s) under 6:5
# (THE VERSE, low); t6 (stick thrown, the iron breaking the surface; used to 2.45 s, USABLE) and t7 (the iron floating, he
# lifts it; MOVE['t7'] keeps the staff's ax head out) under 6:6; t5's relief under "No king. No army."; t7's rest (he holds
# the iron) under "Just a borrowed tool, and God cared"; only the tail under the blurred end card is slower, then the
# opt-in hold (1.82 s, END_DRIFT keeps it moving), as in v013.
VARIANT[('13', '_s')] = [(0.00, 't4', 0.00, 1.0), (2.20, 't5', 0.00, 1.0), (3.00, 't4', 3.40, 1.0), (4.10, 't1', 2.30, 0.90),
                         (7.10, 't6', 0.00, 0.858), (9.95, 't7', 0.00, 1.0), (11.15, 't5', 0.80, 0.95), (13.10, 't7', 1.20, 0.86),
                         (16.44, 't7', 4.072, 0.5, True), (18.34, 't7', None, 0, True)]
# ---- v029-v032 (2026-12-23): new-format batch (15-25 s, one single moment, opening on the conflict). Owner approved the batch,
# hard cap $10.00 incl. retakes (fal.py CAP 58.72 -> 68.72). Built as v023/v028 (PHOTO, _FULL, LIVE, forward-only EDIT, silent
# blurred live end card). Shot id prefixes ja (v029 Mark 5), ey (v030 Matthew 5), mo (v031 1 Timothy 6), ca (v032 1 Kings 18):
# no files with these names existed. Each script shot carries its own reference note ('ref_note': the v023 Jesus notes for m1/m5,
# the v028 Elijah notes for r1/r2, race001's photoreal Paul portrait, or the batch's own earlier picture for a recurring person).
# 'smoke_ok' shots (fire and steam on purpose) drop LIVE's "no smoke, no mist". Additive only: nothing above changes.
def _nf(n):
    d = _json.loads((ROOT / f'episodes/verse/v{n}.json').read_text()); out = []
    for s in d['shots']:
        pre = (s.get('ref_note', '') + 'Same photographic style as the reference pictures. ') if s['refs'] else ''
        cp = s['clip_prompt'] + (LIVE.replace(' no smoke, no mist, no text.', ' no text.') if s.get('smoke_ok') else LIVE)
        out.append((s['id'], 0.0, s['kind'], s['refs'], PHOTO + ' ' + _FULL + pre + s['picture_prompt'], cp))
    return out
V29, V30, V31, V32 = (_nf(n) for n in ('029', '030', '031', '032'))
ALL.update({'29': V29, '30': V30, '31': V31, '32': V32})
# Picture QC 2026-12-23 (v029-v032): ja1, mo1, mo5 and ca5 take 1 (img/raw/*_take1_inset.png) came back as a near-square band
# between blurred bands (not full frame) -> take 2 ($0.08 each) with v028's stronger full-frame clause (_EL_FULL).
_NF_FULL = ('ja1', 'mo1', 'mo5', 'ca5')
V29, V30, V31, V32 = ([s if s[0] not in _NF_FULL else s[:4] + (s[4].replace(_FULL, _FULL + _EL_FULL),) + s[5:] for s in V] for V in (V29, V30, V31, V32))
ALL.update({'29': V29, '30': V30, '31': V31, '32': V32})
# mo1 take 2 (img/raw/mo1_take2_inset.png) was again a band between blurred bands -> take 3 ($0.08) re-frames take 2 as one
# full-bleed tall photograph (the g3/z4/u2 fix), so the merchant, the table and the coins stay as drawn.
_MO1 = ("Re-frame the scene in the reference picture as ONE single continuous full-bleed tall vertical photograph that fills the whole "
        "9:16 frame edge to edge: extend it upward (the dim storeroom wall, shelves with clay jars) and downward (the front of the rough "
        "wooden table and more spilled coins); no blurred, blank or repeated bands, no inset picture. The same man, face, green robe, "
        "pose, hands, coins, pouch and lamp. ")
V31 = [s if s[0] != 'mo1' else s[:3] + (['raw/mo1_take2_inset.png'], PHOTO + ' ' + _MO1 + s[4].split('no inset picture. ', 2)[-1]) + s[5:] for s in V31]
ALL['31'] = V31
# ja4, ey3 and mo3 take 1 (img/raw/*_take1_inset.png, edits of ja3/ey1/mo1) were also bands between blurred bands -> take 2
# ($0.08 each) re-frames each take 1 as one full-bleed tall photograph (same people, faces, poses), as mo1 take 3.
_REFRAME = ("Re-frame the scene in the reference picture as ONE single continuous full-bleed tall vertical photograph that fills the whole "
            "9:16 frame edge to edge: extend it upward and downward with more of the same place; no blurred, blank or repeated bands, no "
            "inset picture. Keep the same people, faces, clothes, poses, hands and light exactly as they are. ")
_rf = lambda s: s[:3] + ([f'raw/{s[0]}_take1_inset.png'], PHOTO + ' ' + _REFRAME + _EL_FULL + s[4].split('Same photographic style as the reference pictures. ', 1)[-1]) + s[5:]
V29 = [_rf(s) if s[0] == 'ja4' else s for s in V29]; V30 = [_rf(s) if s[0] == 'ey3' else s for s in V30]
V31 = [_rf(s) if s[0] == 'mo3' else s for s in V31]
ALL.update({'29': V29, '30': V30, '31': V31})
# ja4 take 2 (img/raw/ja4_take2_seam.png) is full frame but has a hard seam across the bed and the legs at y ~0.75 -> take 3
# ($0.08): a fresh edit with Jesus' series reference first (m5) and ja3 for the room, girl and parents, plus _EL_FULL.
KEEPJ_NF = "Keep Jesus' face, hair, beard and clothing exactly as in the reference pictures of him. "
V29 = [s if s[0] != 'ja4' else s[:3] + (['m5.png', 'ja3.png'], PHOTO + ' ' + _FULL + _EL_FULL + _json.loads((ROOT / 'episodes/verse/v029.json').read_text())['shots'][2]['ref_note']
       + "The room, the girl, her father and her mother look exactly like those in the second reference picture (same faces, hair, clothes, light). "
       "Same photographic style as the reference pictures. " + KEEPJ_NF + [x for x in _json.loads((ROOT / 'episodes/verse/v029.json').read_text())['shots'] if x['id'] == 'ja4'][0]['picture_prompt'].replace(
       "The same room, the same four people as in the reference picture (same Jesus, girl, father, mother, same clothes and light). ", "")) + s[5:] for s in V29]
ALL['29'] = V29
# ey3 and mo3 take 2 (img/raw/ey3_take2_seam.png, mo3_take2_seam.png) are full frame but keep a hard seam where take 1's band
# ended (y ~0.69 / ~0.78): $0 fix, cropped to 9:16 above the seam (ey3 x 140-671, y 0-944; mo3 x 163-768, y 0-1075) and
# upscaled to 768x1376 before the clip.
# Clip QC 2026-12-23 (v029-v032): ey1 from ~2.6 s the fist comes down on the young man (a strike) -> used to 2.51 s; ey4 from
# ~3.4 s a puff of dust/smoke rises in the gateway (house rule: no vapour) -> used to 3.30 s; mo4 from ~2.6 s his hands fuse
# into odd fists -> used to 2.50 s; ca1 Elijah drifts out of frame at the left from ~4.5 s -> used to 4.40 s.
USABLE.update({'ey1': 2.55, 'ey4': 3.32, 'mo4': 2.50, 'ca1': 4.40})
# Edits (2026-12-23), cut in the pauses of build/v0NN_words.json; forward only, hard cuts; the last clip runs under the silent
# blurred end card (speed below 0.85 only after audit_motion's end-card offset).
EDIT['29'] = [(0.00, 'ja1', 0.00, 0.90), (2.50, 'ja2', 0.00, 0.90), (6.15, 'ja1', 2.40, 1.0), (7.70, 'ja3', 0.00, 0.90),
              (10.95, 'ja4', 0.00, 0.93)]
EDIT['30'] = [(0.00, 'ey1', 0.00, 0.85), (2.95, 'ey2', 0.00, 0.94), (7.10, 'ey5', 0.00, 0.85), (9.85, 'ey3', 0.00, 0.85),
              (15.75, 'ey2', 3.91, 0.85), (17.05, 'ey4', 0.00, 0.85), (20.95, 'ey5', 2.40, 0.66)]
EDIT['31'] = [(0.00, 'mo1', 0.00, 0.90), (3.75, 'mo2', 0.00, 0.95), (5.95, 'mo3', 0.00, 0.90), (9.35, 'mo4', 0.00, 0.95),
              (11.75, 'mo2', 2.15, 0.95), (13.30, 'mo5', 0.00, 0.88)]
EDIT['32'] = [(0.00, 'ca1', 0.00, 0.85), (5.15, 'ca2', 0.00, 0.90), (8.65, 'ca3', 0.00, 0.95), (10.75, 'ca4', 0.00, 0.90),
              (12.50, 'ca5', 0.00, 0.79)]
# 2026-12-25 first-frame re-edits (VSUF=_f, $0, the same clips and narration): owner Studio data showed v029 keeping only
# 31.6% of feed viewers on a wide first frame with three text layers, while close-up face openers kept 50-56%. Opt-in through
# VSUF=_f: the series tag waits until 2.5 s (overlay cfg.tagIn) and the opener is the strongest close-up/action framing.
# v030_f: no close-up clip of the angry man exists, so ey1 (the raised fist, 0-2.51 s as before) is punched in on his face
# and fist (build_track MOVE_EP ('30_f', 'ey1', 0.0)); the cut times are unchanged (same narration).
VARIANT[('30', '_f')] = list(EDIT['30'])
# v032_f: opens on ca2 (Elijah calling out, hand cupped to his mouth: the mocking shot the hook title names) under "Four hundred
# fifty prophets of Baal", cuts to the frantic prophets (ca1 from 1.5 s, used to 4.22 s < USABLE 4.40) on "cried out all
# morning... Nothing happened", then back to ca2's rest (arm raised) under "Elijah mocked them: Cry aloud" (THE VERSE). ca2's two
# segments do not overlap (0-1.76 s / 1.80-4.95 s). ca2's opener is a face close-up (punched in ~1.9x, MOVE_EP ('32_f', 'ca2', 0.0)).
VARIANT[('32', '_f')] = [(0.00, 'ca2', 0.00, 0.90), (1.95, 'ca1', 1.50, 0.85), (5.15, 'ca2', 1.80, 0.90)] + list(EDIT['32'][2:])
# v031_f: mo1 (the greedy face over the spilling coins) stays the opener, the edit is unchanged; it is framed on his face and
# hands (MOVE_EP ('31_f', 'mo1', 0.0), owner 2026-12-25: open on a face close-up where possible).
VARIANT[('31', '_f')] = list(EDIT['31'])
# ---- v033-v036 (2026-12-26): Jesus batch. Owner approved the batch, hard cap $10.00 incl. retakes (fal.py CAP 64.95 -> 74.95).
# Built as v029-v032 (PHOTO, _FULL, LIVE, forward-only EDIT, silent blurred live end card), plus the 2026-12-25 first-frame rule
# as a dedicated shot: each Short's first shot (rf1 / sk1 / zc1 / gh1) is its own TRUE close-up picture and clip of the doubter
# or person in trouble (not a punch-in of a wide shot). Every picture carries v028's stronger full-frame clause (_EL_FULL) from
# take 1 (v029-v032 lost 9 pictures to inset bands). Jesus refs: ja2 (v029's medium close-up) + m5 (the series Jesus).
# Shot id prefixes rf (v033 Mark 2 roof), sk (v034 Mark 4 storm), zc (v035 Luke 19 Zacchaeus), gh (v036 Mark 2:17): no files
# with these names existed. Additive only: nothing above changes.
def _jb(n):
    return [s[:4] + (s[4].replace(_FULL, _FULL + _EL_FULL, 1),) + s[5:] for s in _nf(n)]
V33, V34, V35, V36 = (_jb(n) for n in ('033', '034', '035', '036'))
ALL.update({'33': V33, '34': V34, '35': V35, '36': V36})
# Picture QC 2026-12-26 (v033-v036): zc2 and gh2 take 1 (img/raw/*_take1_inset.png) came back as a sharp band between blurred
# bands despite _EL_FULL -> take 2 ($0.08 each) re-frames each take 1 as one full-bleed tall photograph (_REFRAME, as ja4/ey3/mo3).
V35 = [_rf(s) if s[0] == 'zc2' else s for s in V35]; V36 = [_rf(s) if s[0] == 'gh2' else s for s in V36]
ALL.update({'35': V35, '36': V36})
# zc2 take 2 (img/raw/zc2_take2_inset.png) copied take 1's bands -> take 3 ($0.08): a fresh text-to-picture with the tree's whole
# trunk from the dusty ground to the leafy crown, so the composition is tall by nature.
V35 = [s if s[0] != 'zc2' else s[:3] + ([], [x for x in _jb('035') if x[0] == 'zc2'][0][4].replace("Medium shot from below, ",
       "A tall vertical composition: the sycamore-fig's thick trunk rises from the dusty street at the bottom of the frame to the leafy crown at the top, Zacchaeus in its branches in the middle of the frame; ")) + s[5:] for s in V35]
ALL['35'] = V35
# Clip QC 2026-12-26 (v033-v036, every clip at 0.5 s steps): sk3 from ~3.5 s a breaking wave washes through Jesus and the boat
# (he turns half-transparent) -> used to 3.30 s; gh1 from ~4.2 s a puff of vapour rises by the Pharisee's beard (house rule: no
# vapour) -> used to 4.10 s; rf2 from ~3.2 s a stream of clay dust pours from the roof opening -> used to 2.60 s. sk1 (the
# terrified disciple) turns his back to the camera ~1.2-3.6 s, so its hook segment starts at 3.70 s (face turning back, the wave
# breaking over him) and its 0-1.2 s (face, shouting toward the stern) carries "They woke him: Teacher".
USABLE.update({'sk3': 3.30, 'gh1': 4.10, 'rf2': 2.60})
# Edits (2026-12-26), cut in the pauses of build/v0NN_words.json; forward only, hard cuts; the opener is the dedicated close-up
# from frame 0; the last clip runs under the silent blurred end card (speed below 0.85 only after audit_motion's end-card offset,
# opt-in hold at most 5 s under the drifting blurred card).
EDIT['33'] = [(0.00, 'rf1', 0.00, 0.90), (1.95, 'rf2', 0.20, 0.90), (3.25, 'rf3', 0.00, 0.90), (6.50, 'rf1', 1.85, 0.90),
              (7.55, 'rf4', 0.00, 0.90), (10.25, 'rf3', 3.00, 0.90), (12.30, 'rf5', 0.00, 0.90), (14.32, 'rf5', 1.818, 0.62, True),
              (19.20, 'rf5', None, 0, True)]
EDIT['34'] = [(0.00, 'sk1', 3.70, 0.85), (1.55, 'sk2', 0.00, 0.90), (3.80, 'sk1', 0.00, 0.85), (5.20, 'sk2', 2.10, 0.90),
              (7.35, 'sk3', 0.00, 0.90), (10.30, 'sk4', 0.00, 0.90), (13.15, 'sk5', 0.00, 0.70)]
EDIT['35'] = [(0.00, 'zc1', 0.00, 0.90), (1.80, 'zc2', 0.00, 0.90), (3.00, 'zc3', 0.00, 0.90), (4.15, 'zc1', 1.75, 0.90),
              (6.20, 'zc2', 1.30, 0.90), (8.65, 'zc4', 0.00, 0.90), (12.70, 'zc5', 0.00, 0.85), (17.45, 'zc5', 4.0375, 0.39, True)]
EDIT['36'] = [(0.00, 'gh1', 0.00, 0.90), (3.75, 'gh2', 0.00, 0.90), (7.65, 'gh3', 0.00, 0.90), (9.95, 'gh4', 0.00, 0.90),
              (14.25, 'gh5', 0.00, 0.75), (20.95, 'gh5', 5.025, 0, True)]
# ---- v037-v040 (2027-01-01): ~20 s Jesus question-title batch. Owner: "Ok build them, $7 cap" (hard cap $7.00 incl. retakes;
# fal.py CAP 70.99 -> 77.99). Built exactly as v033-v036 (_jb: PHOTO, _FULL + _EL_FULL from take 1, LIVE, forward-only EDIT,
# silent blurred live end card); frame 0 is a dedicated close-up of the danger or tension (ar1 the arresting soldier, wt1 the
# woman in the pressing crowd, st1 the raised stone, ch1 the disciple pushing the mother and child away). Shot id prefixes ar
# (v037 John 18), wt (v038 Mark 5), st (v039 John 8), ch (v040 Mark 10): no files with these names existed. Additive only.
V37, V38, V39, V40 = (_jb(n) for n in ('037', '038', '039', '040'))
ALL.update({'37': V37, '38': V38, '39': V39, '40': V40})
# Picture QC 2027-01-01 (v037-v040): wt2 take 1 (img/raw/wt2_take1_panels.png) came back as three stacked panels and ch2 take 1
# (img/raw/ch2_take1_inset.png) as an inset band with a seam -> take 2 ($0.08 each): a fresh picture with a composition that is
# tall by nature (wt2: from the shoulders of the crowd down to the dusty ground; ch2: Jesus from the waist up, sky above).
V38 = [s if s[0] != 'wt2' else s[:4] + (s[4].replace("A close-up at waist height in a dense pushing crowd on a sunlit street:",
       "A tall vertical composition, one single continuous photograph from the crowd's shoulders at the top of the frame down to the dusty street at the bottom: in a dense pushing crowd on a sunlit street,", 1),) + s[5:] for s in V38]
V40 = [s if s[0] != 'ch2' else s[:4] + (s[4].replace("a medium close-up from the chest up of",
       "a tall vertical composition, one single continuous photograph with the blue sky and rooftops at the top of the frame and the street at the bottom: a medium shot from the waist up of", 1),) + s[5:] for s in V40]
ALL.update({'38': V38, '40': V40})
# Clip QC 2027-01-01 (v037-v040, every clip at 0.5 s steps, ar3/st1 at 0.25 s): ar3 from ~2.7 s the falling soldier in front
# smears into a blurred mass and a puff of dust rises (house rule: no vapour) -> used to 2.60 s; st1 from ~3.25 s the man throws
# the stone and the camera whips (John 8:59 says they took up stones to throw; no throw is shown) -> used to 3.15 s.
USABLE.update({'ar3': 2.60, 'st1': 3.15})
# Edits (2027-01-01), cut in the pauses of build/v0NN_words.json; forward only, hard cuts; the opener is the danger/tension shot
# from frame 0; the last clip runs under the silent blurred end card (speed below 0.85 only after audit_motion's end-card offset;
# v039's opt-in hold is 1.0 s under the drifting blurred card).
EDIT['37'] = [(0.00, 'ar1', 0.00, 0.90), (4.45, 'ar2', 0.00, 0.90), (7.40, 'ar3', 0.00, 0.90), (10.20, 'ar4', 0.00, 0.90),
              (14.35, 'ar5', 0.00, 0.85), (18.95, 'ar5', 3.91, 0.40, True)]
EDIT['38'] = [(0.00, 'wt1', 0.00, 0.90), (2.55, 'wt2', 0.00, 0.90), (4.70, 'wt3', 0.00, 0.90), (7.55, 'wt1', 2.35, 0.90),
              (9.50, 'wt3', 2.60, 0.90), (11.55, 'wt4', 0.00, 0.90), (15.40, 'wt5', 0.00, 0.85), (20.15, 'wt5', 4.0375, 0.35, True)]
EDIT['39'] = [(0.00, 'st1', 0.00, 0.90), (2.40, 'st2', 0.00, 0.90), (3.50, 'st1', 2.16, 0.90), (4.50, 'st2', 1.00, 0.90),
              (8.99, 'st3', 0.00, 0.90), (12.90, 'st4', 0.00, 0.90), (17.85, 'st4', 4.455, 0.38, True), (19.35, 'st4', None, 0, True)]
EDIT['40'] = [(0.00, 'ch1', 0.00, 0.90), (5.55, 'ch2', 0.00, 0.90), (9.30, 'ch3', 0.00, 0.90), (14.85, 'ch2', 3.40, 0.90),
              (16.40, 'ch4', 0.00, 0.90), (18.98, 'ch4', 2.322, 0.80, True)]
