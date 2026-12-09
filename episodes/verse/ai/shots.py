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

# ---- Proven-topic story Shorts (2026-12-09): prompts come straight from the scripts' "shots" (episodes/verse/v00N.json,
# DRAFT 2 after docs/research/review-v007-v010.md); here only the reference pictures (character consistency) and the cut
# times (from build/v00N_words.json) are added. Playback notes in the clip prompts ("played forward and back") are stripped.
# Each shot is used once in order, except v007: SEQ below re-uses h1 and the tail of h1b ('id@use' = another use of a clip).
import json as _json, re as _re
def _story(n, refs, ip_pre={}):
    d = _json.loads((ROOT / f'episodes/verse/v00{n}.json').read_text())
    return {s['id']: (refs.get(s['id'], []), ip_pre.get(s['id'], '') + s['picture_prompt'],
                      _re.sub(r' ?\((it is played|held about)[^)]*\)', '', s['clip_prompt'])) for s in d['shots']}
_S7 = _story(7, {'h1b': ['h1.png'], 'h3': ['h1.png'], 'h4': ['h1.png']},
             {k: "The boy David and his brother Eliab look exactly like the two people in the reference picture (same faces, hair, "
                 "clothes). " if k == 'h1b' else "David looks exactly like the teenage shepherd boy in the reference picture (same "
                 "face, curly auburn hair, tunic); ignore the other person in it. " for k in ('h1b', 'h3', 'h4')})
_S8 = _story(8, {'k1': [R_PJ], 'k2': ['k1.png'], 'k3a': ['k1.png', R_PJ], 'k3b': ['k1.png', R_PJ], 'k4': ['k1.png']},
             {**{k: "The thin man looks exactly like the kneeling man in the first reference picture (same face, beard, hair, cloak). "
                 "Jesus looks like the figure in the second reference picture, seen only from behind. " for k in ('k3a', 'k3b')},
              **{k: "The man looks exactly like the kneeling man in the reference picture (same face, beard, hair, cloak); ignore "
                 "the other people in it. " for k in ('k2', 'k4')}})
V7 = [C(sid, t, *_S7[sid]) for sid, t in (('h1', 0.0), ('h1b', 4.6), ('h2', 15.4), ('h3', 21.5), ('h4', 26.1))]   # 1 Samuel 17
V8 = [C(sid, t, *_S8[sid]) for sid, t in (('k1', 0.0), ('k2', 4.6), ('k3a', 14.5), ('k3b', 22.4), ('k4', 27.9))]   # Mark 1:40-42
# v007 cut sequence (script's shot_timing_note, retimed on build/v007_words.json): h1 hook; h1b forward once under "Eliab
# hears David asking about Goliath"; h1 again under the 17:28 card; the keeper; the last part of h1b (David turns back to the
# soldiers) under "He answers in one line, then turns away"; Saul; the brook to the end.
SEQ = {'7': [('h1', 0.0), ('h1b', 4.6), ('h1@2', 9.2), ('h2', 15.4), ('h1b@tail', 18.3), ('h3', 21.5), ('h4', 26.1)]}
ALL = {'1': V1, '2': V2, '3': V3, '4': V4, '5': V5, '6': V6, '7': V7, '8': V8}
