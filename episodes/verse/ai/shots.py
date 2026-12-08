"""Verse in Context Shorts v001-v003 (9:16). Shot list: (id, cut time s on build/v00N_narration_timings.json, kind, refs,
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
ALL = {'1': V1, '2': V2, '3': V3}
