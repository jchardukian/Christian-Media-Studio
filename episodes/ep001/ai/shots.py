"""ep001 v6 shot list (Balanced tier). Times are absolute seconds on the v5 narration timeline.
kind: 'still' = image with a smooth drift; 'clip' = image, then a 5 s Kling Standard clip at 1x (still hold first if the shot is longer);
'v5' = keep the v5 engine frames (infographic scenes). 'reuse' = take another shot's image (and clip)."""

STYLE = ("Warm hand-painted 2D storybook illustration, gouache and soft watercolour texture, clean confident shapes, "
         "expressive but natural faces, gentle rim light, rich warm palette. Cinematic composition, 16:9. "
         "Not photorealistic, not 3D render. No text, no letters, no numbers, no logos, no captions anywhere in the image.")
ANCIENT = " First-century Judea / Galilee setting, historically plausible clothing and architecture, no modern objects."
MODERN = " Present-day setting."

ANNA = "Anna (the woman in the reference sheet: same face, wavy dark-brown shoulder-length hair, oatmeal knit sweater unless stated)"
LEAH = "Leah (the curly-haired woman in the reference sheet: same face, hair and blue blouse)"
KING = "the king (from the reference sheet: same face, greying beard, crimson and gold robe, gold circlet)"
SERV = "the servant (from the reference sheet: thin, short dark beard, messy dark hair, plain linen tunic with rope belt)"
S2 = "the fellow servant (the bald bearded man from the reference sheet, tan tunic)"
PETER = "Peter (from the reference sheet: same face, curly greying hair and beard, olive-green mantle over a brown tunic)"
JESUS = ("Jesus (from the reference sheet: long dark hair, cream robe, terracotta mantle), shown reverently from behind or "
         "at a distance with his face not visible")

R_ANNA, R_KS = 'R_anna.png', 'R_king_servant.png'
R_LS2, R_PJ = 'R_leah_s2.png', 'R_peter_jesus.png'

REFS = {
    R_LS2: (STYLE.replace('Cinematic composition, 16:9. ', '') +
            " Character reference sheet on a plain cream background, two characters each shown front and three-quarter view, "
            "head-to-knee: (1) LEAH, a present-day woman in her early thirties, medium-brown skin, voluminous dark curly hair, "
            "bright confident smile, dusty-blue blouse and dark jeans. (2) THE FELLOW SERVANT, a first-century working man about "
            "forty, deep brown skin, bald head, short black beard, sturdy build, worn tan tunic with a dark sash, sandals.", []),
    R_PJ: (STYLE.replace('Cinematic composition, 16:9. ', '') +
           " Character reference sheet on a plain cream background, two first-century Galilean men: (1) PETER, a fisherman "
           "about forty, sun-weathered olive-brown skin, curly greying dark hair and full beard, warm earnest eyes, brown "
           "tunic with an olive-green mantle, front and three-quarter views. (2) JESUS, shown ONLY from behind and in "
           "back three-quarter view with the face not visible: shoulder-length dark brown hair, cream linen robe, "
           "terracotta-red mantle over one shoulder, sandals. Reverent, simple, dignified.", []),
}

# (id, start, kind, refs, image prompt, clip prompt or None)
SHOTS = [
 # ---------------- NIGHT (0 - 53.05)
 ('n1', 0.0, 'clip', [R_ANNA], f"{STYLE}{MODERN} 2 a.m. in a cosy small bedroom, deep blue moonlight through a window with a sheer curtain. {ANNA} lies awake in bed on her back, eyes open, staring at the ceiling, troubled; her phone glows face-up on the duvet beside her. Wide shot.",
  "She turns her head on the pillow, sighs, rubs her eyes with one hand and stares at the ceiling again. Curtain drifts slightly. Natural speed, subtle smooth motion."),
 ('n2', 8.75, 'still', [], f"{STYLE}{MODERN} The corner of the same dark blue bedroom at night: an empty armchair in moonlight, a folded blanket on it, quiet and lonely. Medium shot.", None),
 ('n3', 14.6, 'clip', [R_ANNA], f"{STYLE}{MODERN} Night, blue moonlight, cosy bedroom. {ANNA} sits up in bed, frustrated, gesturing with one hand as if arguing with someone who isn't there, mouth open mid-word. Medium shot.",
  "She argues with the empty room, gesturing with her hand, shaking her head, then pauses and presses her lips together. Natural speed, smooth."),
 ('n4', 21.2, 'still', [R_ANNA, R_LS2], f"{STYLE}{MODERN} A warm sunny café, three years earlier: {ANNA} and {LEAH} laughing together over coffee at a small round table by a window, close friends. Warm golden light, softer edges like a memory. Medium shot.", None),
 ('n5', 27.65, 'still', [R_ANNA], f"{STYLE}{MODERN} An open-plan office: two coworkers whisper and glance over their shoulders at {ANNA} (wearing a smart blouse) sitting at her desk, who has just noticed them, hurt. Medium-wide shot.", None),
 ('n6', 28.95, 'clip', [R_ANNA], f"{STYLE}{MODERN} Grey overcast day, an office building entrance: {ANNA} (in a smart blouse and coat) carries a cardboard box of desk items (a plant, a mug, a framed photo) out through glass doors, head down. Medium shot.",
  "She walks slowly forward out of the doors carrying the box, head down, the doors swing shut behind her. Natural walking speed."),
 ('n7', 31.5, 'reuse', [], None, None),   # test frame + Pro clip (reading the phone, tear)
 ('n8', 38.2, 'still', [R_LS2], f"{STYLE}{MODERN} Evening at a lively restaurant: {LEAH} laughing carefree with friends around a table with string lights, raising a glass, untroubled. Medium shot.", None),
 ('n9', 44.3, 'still', [R_ANNA], f"{STYLE}{MODERN} Inside a quiet church in late afternoon, warm light through a tall window: {ANNA} sits alone in a wooden pew, small in the frame, hands in her lap, conflicted. Wide shot.", None),
 ('n10', 48.8, 'clip', [R_ANNA], f"{STYLE}{MODERN} Night, close-up: {ANNA} in bed, face lit cool blue by her phone, tired eyes, thoughtful and hurt. Close-up framing of head and shoulders.",
  "She slowly lowers the phone and looks up, thinking, a small breath. Subtle natural motion."),
 # ---------------- TITLE (53.05 - 67.55)
 ('t1', 53.05, 'still', [], f"{STYLE}{ANCIENT} A starry night sky over dark rolling Galilean hills; in the middle distance an enormous glowing mountain of gold coins rises from the plain, catching warm light. The upper half of the frame is calm empty night sky (space for a title). Wide establishing shot.", None),
 # ---------------- STONES (67.55 - 95.05)
 ('s1', 67.55, 'clip', [R_ANNA], f"{STYLE}{MODERN} A city sidewalk on a grey morning: {ANNA} (in a coat over her sweater) walks bent forward under a heavy burlap sack of stones on her back, while other people stroll past lightly. Medium-wide shot.",
  "She trudges forward slowly under the heavy sack; people walk past her easily. Natural walking speed."),
 ('s2', 77.2, 'clip', [], f"{STYLE}{MODERN} Close-up at night on a kitchen table under a warm lamp: a woman's hands (oatmeal knit sleeves) holding a smooth grey stone above an open burlap sack already half full of stones.",
  "The hands drop the stone into the sack, then pick up another stone and add it too. Natural speed."),
 ('s3', 82.2, 'still', [R_ANNA], f"{STYLE}{MODERN} A small bathroom at night, warm light: {ANNA} alone, seen in profile standing at the sink, frowning and mouthing words as she rehearses an argument; only ONE person in the scene, no mirror reflection visible. Medium shot.", None),
 ('s4', 87.3, 'clip', [R_LS2], f"{STYLE}{MODERN} A bright sunny park path with autumn trees: {LEAH} strolls cheerfully holding a takeaway coffee, carrying nothing else, light and relaxed. Medium shot.",
  "She walks along the path smiling, sipping her coffee, leaves drifting down. Natural walking speed."),
 ('s5', 92.8, 'still', [R_ANNA], f"{STYLE}{MODERN} Dusk in the same city: {ANNA} sits alone on a bench, the heavy burlap sack of stones on the bench beside her, shoulders slumped. Wide shot, long shadows.", None),
 # ---------------- PETER (95.05 - 135.65)
 ('p1', 95.05, 'clip', [R_PJ], f"{STYLE}{ANCIENT} A grassy Galilean hillside above a blue lake in the morning; {JESUS} sits on a rock in the foreground seen from behind, disciples resting nearby; {PETER} walks up the slope toward him. Wide shot.",
  "Peter walks up the slope toward the seated figure, raising a hand to ask a question. Grass sways gently. Natural speed."),
 ('p2', 101.8, 'clip', [R_PJ], f"{STYLE}{ANCIENT} Medium shot of {PETER} on the hillside, earnest and a little proud, holding up one hand counting on his fingers, the lake behind him.",
  "He counts on his fingers while speaking earnestly, nodding. Natural speed, subtle."),
 ('p3', 108.5, 'still', [R_PJ], f"{STYLE}{ANCIENT} Close medium shot of {PETER} smiling, pleased with his own generosity, hands open, warm morning light.", None),
 ('p4', 114.0, 'clip', [R_PJ], f"{STYLE}{ANCIENT} Over-the-shoulder shot from behind {JESUS} (only his shoulder, hair and terracotta mantle in the foreground, face not visible) looking at {PETER} who listens. Hillside and lake behind.",
  "Peter's eyebrows rise and his eyes widen in surprise; he slowly lowers his counting hand. Natural speed."),
 ('p5', 120.8, 'still', [], f"{STYLE}{ANCIENT} Close-up of an old clay tablet on a stone covered with rows of scratched tally marks, cracking apart, warm side light, dust.", None),
 ('p6', 128.7, 'clip', [R_PJ], f"{STYLE}{ANCIENT} Golden late afternoon on the hillside: {JESUS} seen from behind, sitting, teaching a small circle of disciples including {PETER}, who lean in to listen. Wide shot.",
  "The listeners lean in closer; a breeze moves the grass and their cloaks. Natural, gentle motion."),
 # ---------------- KING (135.65 - 152.15)
 ('k1', 135.65, 'still', [R_KS], f"{STYLE}{ANCIENT} A first-century royal hall at golden hour: {KING} sits at a long table piled with scrolls and ledgers, scribes beside him with abacus-like counting boards, settling accounts. Wide shot.", None),
 ('k2', 139.6, 'reuse', [], None, None),   # king_a: servant kneeling before the king with the scroll
 ('k3', 143.8, 'still', [R_KS], f"{STYLE}{ANCIENT} Close-up of {SERV} kneeling in the royal hall, terrified, sweat on his brow, eyes wide, golden light from the side.", None),
 ('k4', 145.2, 'clip', [R_KS], f"{STYLE}{ANCIENT} The royal hall: {KING} stands on the dais pointing sternly; guards lead in the servant's frightened wife and small child toward {SERV}, who kneels. Wide shot.",
  "The king points and speaks a decree; the guards lead the wife and child forward; the servant reaches toward them. Natural speed."),
 # ---------------- MATH (152.15 - 191.95): v5 infographic
 ('math', 152.15, 'v5', [], None, None),
 # ---------------- RELEASE (191.95 - 215.95)
 ('r1', 191.95, 'clip', [R_KS], f"{STYLE}{ANCIENT} The royal hall in warm light: {SERV} on his knees before the dais, hands clasped high, begging desperately. Medium shot.",
  "He bows low with clasped hands, then lifts his face, pleading. Natural speed."),
 ('r2', 198.4, 'still', [R_KS], f"{STYLE}{ANCIENT} Close-up of {KING} seated on the throne, looking down, his stern face beginning to soften with thought, golden light.", None),
 ('r3', 203.7, 'reuse', [], None, None),   # king_clip (Pro): he rises and releases the scroll
 ('r4', 210.1, 'clip', [], f"{STYLE}{ANCIENT} Two torn halves of a long parchment scroll falling through a warm sunbeam onto a stone floor of a royal hall, dust motes.",
  "The torn pieces flutter down slowly through the sunbeam and settle on the floor. Natural speed."),
 ('r5', 212.3, 'clip', [R_KS], f"{STYLE}{ANCIENT} {SERV} steps out through tall open palace doors into bright daylight, seen from behind, arms lifting slightly in relief. Medium-wide shot.",
  "He walks out into the light, arms opening in relief. Natural walking speed."),
 # ---------------- CHOKE (215.95 - 249.05)
 ('c1', 215.95, 'still', [R_KS, R_LS2], f"{STYLE}{ANCIENT} A busy market street at dusk with awnings and lamps: {SERV}, now smiling and carefree, notices {S2} at a stall across the street. Wide shot.", None),
 ('c2', 222.4, 'still', [R_LS2], f"{STYLE}{ANCIENT} Close-up of {S2} anxiously counting a few silver coins in his open palm at a market stall at dusk.", None),
 ('c4', 229.8, 'clip', [R_KS, R_LS2], f"{STYLE}{ANCIENT} The dusk market street: {SERV}, angry, grabs {S2} by the front of his tunic, demanding payment; bystanders recoil. Medium shot.",
  "He grips the man's tunic and shakes him once, shouting a demand; the other man raises his hands. Natural speed, no violence beyond the grab."),
 ('c5', 235.0, 'clip', [R_LS2], f"{STYLE}{ANCIENT} The dusk street: {S2} has fallen to his knees on the cobbles, hands clasped, begging, looking up. Medium shot.",
  "He bows his head and pleads with clasped hands, looking up. Natural speed."),
 ('c6', 243.0, 'still', [R_KS, R_LS2], f"{STYLE}{ANCIENT} Two guards lead {S2} into a dark stone prison cell with iron bars while {SERV} watches coldly with folded arms. Medium-wide shot, cold torchlight.", None),
 # ---------------- CONTRAST (249.05 - 310.05)
 ('x1', 249.05, 'still', [R_KS], f"{STYLE}{ANCIENT} The royal hall, darker and colder light: {KING} on the throne, angry, as guards bring {SERV} back before him. Wide shot.", None),
 ('x2', 253.2, 'clip', [R_KS], f"{STYLE}{ANCIENT} Medium shot of {KING} leaning forward from the throne, pointing at the servant, speaking sternly, disappointed.",
  "The king leans forward and points, speaking firmly; his face shows anger and disappointment. Natural speed."),
 ('x3', 259.2, 'still', [R_KS], f"{STYLE}{ANCIENT} {SERV} being led away by two guards down a torchlit stone corridor, head bowed, seen from behind. Medium-wide shot.", None),
 ('x4', 266.1, 'still', [R_PJ], f"{STYLE}{ANCIENT} A hillside at evening under a dramatic sky: {JESUS} seen from behind, standing, teaching a crowd sitting on the grass below. Wide shot.", None),
 ('x5', 274.5, 'still', [], f"{STYLE}{ANCIENT} A modest stack of worn silver coins on a rough wooden table beside a small leather pouch, warm lamplight. Close-up.", None),
 ('x6', 284.3, 'still', [], f"{STYLE}{ANCIENT} Dramatic scale comparison: a tiny pile of a few silver coins in the foreground on a stone floor, and behind it an enormous towering mountain of gold coins filling the frame, golden light. Wide shot.", None),
 ('x7', 294.5, 'still', [R_ANNA], f"{STYLE}{MODERN} Night, {ANNA} stands at her bedroom window in soft moonlight, one hand on her heart, eyes closed, softening. Medium shot.", None),
 ('x8', 297.1, 'clip', [R_ANNA], f"{STYLE}{MODERN} {ANNA} kneels beside her bed praying by the warm light of a bedside lamp, head bowed, hands folded. Medium shot.",
  "She breathes slowly, bows her head a little lower, her shoulders relax. Subtle natural motion."),
 # ---------------- NOTLIST (310.05 - 346.65): v5 infographic
 ('notlist', 310.05, 'v5', [], None, None),
 # ---------------- HANDOVER (346.65 - 384.25)
 ('h1', 346.65, 'clip', [], f"{STYLE}{ANCIENT} The apostle Paul, an older bald man with a dark grey beard in a brown robe, writes a letter by oil-lamp light with a reed pen on a parchment sheet (no legible writing). Medium shot.",
  "He dips the reed pen and writes steadily; the lamp flame flickers. Natural speed."),
 ('h2', 361.4, 'still', [R_ANNA], f"{STYLE}{MODERN} {ANNA} sits on her sofa holding a heavy old leather ledger book on her lap, hesitating, lamp light. Medium shot.", None),
 ('h3', 368.5, 'still', [R_ANNA], f"{STYLE}{MODERN} Daylight: {ANNA} talks honestly with a kind older woman friend over tea at a kitchen table, being listened to. Medium shot.", None),
 ('h4', 372.4, 'still', [R_ANNA], f"{STYLE}{MODERN} {ANNA} smiles as she leaves a bag of groceries at an elderly neighbour's front door on a sunny street. Medium-wide shot.", None),
 ('h5', 377.0, 'clip', [R_ANNA], f"{STYLE}{MODERN} {ANNA} by a sunlit window holds a folded sheet of paper in her open hands, lifting it toward the warm light, peaceful. Medium shot.",
  "She lifts the folded paper toward the light and opens her hands; she exhales, her face relaxing. Natural speed."),
 # ---------------- CROSS (384.25 - 465.95)
 ('cr1', 384.25, 'still', [R_ANNA], f"{STYLE}{MODERN} Night: {ANNA} sits on the edge of her bed looking at her phone screen (screen not visible), waiting, no reply, blue light. Medium shot.", None),
 ('cr2', 387.6, 'clip', [], f"{STYLE}{ANCIENT} Reverent, distant wide view: three wooden crosses in silhouette on a hill under a dark stormy sky with a break of light through the clouds; no gore, no visible faces.",
  "Storm clouds roll slowly; a shaft of light widens through the clouds. Slow natural motion."),
 ('cr3', 395.3, 'still', [], f"{STYLE}{ANCIENT} Seen from a distance and from behind: Roman soldiers sitting at the foot of a hill casting lots on a cloak, and onlookers standing in groups, stormy light. Wide shot, no faces in focus.", None),
 ('cr4', 399.6, 'still', [], f"{STYLE}{ANCIENT} Old manuscript scrolls and a leather codex on a wooden table by candlelight (no legible writing), a scholar's study. Close-medium shot.", None),
 ('cr5', 405.7, 'reuse:x4', [], None, None),
 ('cr6', 408.8, 'still', [R_ANNA], f"{STYLE}{MODERN} Dawn: {ANNA} stands at her open window, eyes closed, praying quietly, soft pink light on her face. Medium shot.", None),
 ('cr7', 422.7, 'still', [], f"{STYLE}{ANCIENT} Two ordinary first-century village men (one older with a grey beard in a blue-grey cloak, one younger in a plain brown tunic) talking on a dusty village path: the older man gently but honestly confronts the younger, who lowers his head in regret. Medium shot.", None),
 ('cr8', 433.7, 'still', [], f"{STYLE} A row of different churches along a road at sunset: an old stone chapel, a white wooden church, an onion-domed church and a small modern church, warm light. Wide shot.", None),
 ('cr9', 442.3, 'still', [R_ANNA, R_LS2], f"{STYLE}{MODERN} A quiet street: {ANNA} on one sidewalk and {LEAH} on the opposite sidewalk walking in different directions, a wide empty road between them. Wide shot, neutral daylight.", None),
 ('cr10', 450.5, 'still', [], f"{STYLE} Close-up of two hands reaching toward each other from opposite sides of the frame, almost touching but not yet, soft warm background.", None),
 ('cr11', 455.8, 'clip', [], f"{STYLE} A calm lake at dawn, mist on the water, gentle hills, soft gold and pink light, peaceful.",
  "Gentle ripples, mist drifting, a bird glides across. Slow natural motion."),
 # ---------------- STEPS (465.95 - 477.85): v5 infographic
 ('steps', 465.95, 'v5', [], None, None),
 # ---------------- STEP 1-4 (477.85 - 546.95)
 ('st1', 477.85, 'clip', [R_ANNA], f"{STYLE}{MODERN} A sunny morning kitchen: {ANNA} sits at the table writing in a notebook with a pen, a mug of coffee beside her, focused. Medium shot. Leave the upper-left area calm for a heading.",
  "She writes steadily in the notebook, pauses to think, then keeps writing. Natural speed."),
 ('st2', 491.65, 'still', [R_ANNA], f"{STYLE}{MODERN} {ANNA} sits by a window in soft light holding a folded sheet of paper to her chest, eyes closed in prayer. Medium shot. Leave the upper-left area calm for a heading.", None),
 ('st2b', 499.6, 'still', [R_PJ], f"{STYLE}{ANCIENT} Night in an olive grove: {JESUS} kneels in prayer seen from behind, moonlight through the olive branches, reverent and quiet. Wide shot.", None),
 ('st2c', 506.7, 'still', [R_ANNA], f"{STYLE}{MODERN} {ANNA} by the window opens her hands, palms up and empty, a calm determined expression, warm light. Medium close shot.", None),
 ('st3', 512.85, 'clip', [R_ANNA], f"{STYLE}{MODERN} Evening: {ANNA} kneels at her bedside praying with eyes squeezed shut and jaw tight, struggling, hands clenched together. Medium shot. Leave the upper-left area calm for a heading.",
  "She prays with effort, then her clenched hands loosen slightly and she breathes out. Natural speed."),
 ('st4', 527.65, 'clip', [R_ANNA], f"{STYLE}{MODERN} A tree-lined street on an autumn morning: {ANNA} walks along, then pauses as a memory hits, hand to her chest. Medium shot. Leave the upper-left area calm for a heading.",
  "She slows and stops, takes a deep breath with her hand on her chest, then starts walking again. Natural speed."),
 ('st4b', 539.0, 'clip', [R_ANNA], f"{STYLE}{MODERN} {ANNA} crouches by a clear stream in the woods holding a small smooth stone over the water. Medium shot.",
  "She lets the stone drop into the stream; ripples spread; she stands up. Natural speed."),
 # ---------------- RESOLUTION (546.95 - 578.55)
 ('rs1', 546.95, 'reuse:st1', [], None, None),
 ('rs2', 552.0, 'reuse:x8', [], None, None),
 ('rs3', 555.8, 'reuse:n1', [], None, None),
 ('rs4', 562.2, 'still', [R_ANNA], f"{STYLE}{MODERN} A sunny café: {ANNA} sits alone by the window with a book and a cup of tea, content and at peace. Medium shot.", None),
 ('rs5', 568.4, 'clip', [R_ANNA], f"{STYLE}{MODERN} Close-medium shot: {ANNA} at the café table looks down at her phone lighting up on the table (screen not readable), calm.",
  "She looks at the glowing phone, pauses, then gives a small peaceful smile and turns it face down. Natural speed."),
 ('rs6', 573.6, 'clip', [R_ANNA], f"{STYLE}{MODERN} Morning: {ANNA} walks lightly along a sunny riverside path, nothing in her hands, shoulders relaxed. Medium-wide shot.",
  "She walks with light easy steps, breeze in her hair. Natural walking speed."),
 # ---------------- ENDING (578.55 - 599.43)
 ('e1', 578.55, 'clip', [R_ANNA], f"{STYLE}{MODERN} Sunrise from a grassy hilltop: {ANNA}, small in the lower part of the frame, stands with arms gently open facing a huge warm sunrise; the upper half of the frame is calm glowing sky (space for text). Wide shot.",
  "Breeze moves her hair and the grass; the sunrise light slowly grows. Slow natural motion."),
]

# ---------------- 5-second rule (owner 2026-12-05: "never go more than like 5 seconds without some form of motion")
# Extra pictures split every remaining still stretch over 5 s at a sentence break; clips with a long hold are centred (build_track).
HEAD = " Leave the upper-left area calm for a heading."
EXTRA = [
 ('n2x', 11.6, 'still', [R_ANNA], f"{STYLE}{MODERN} Night, deep blue moonlit bedroom: close-up of {ANNA} lying in bed holding her phone above her face, the screen's cool glow on her face, thumb hovering, hesitating. Close shot.", None),
 ('n4x', 24.3, 'still', [R_ANNA, R_LS2], f"{STYLE}{MODERN} The same warm sunny café, three years earlier, softer edges like a memory: {ANNA} leans across the small round table and quietly confides something to {LEAH}, who leans in close to listen. Medium close shot. Full-bleed painting that fills the entire frame edge to edge, no borders, no white margins, no vignette frame.", None),
 ('s3x', 84.5, 'still', [R_ANNA], f"{STYLE}{MODERN} Night, a dim kitchen lit by one warm lamp: {ANNA} sits alone at the table gripping a mug with both hands, staring into space, lips pressed tight, replaying an argument in her head. Only one person in the scene. Medium shot.", None),
 ('p3x', 111.0, 'still', [R_PJ], f"{STYLE}{ANCIENT} By the Sea of Galilee in warm morning light: {PETER} counts on his fingers, holding up both hands, earnest and a little proud, fishing boats and nets behind him. Medium shot.", None),
 ('p5x', 125.2, 'still', [], f"{STYLE}{ANCIENT} Close-up of a hand brushing across a dark stone surface, smudging away rows of chalk tally marks into a soft cloud of dust, warm side light.", None),
 ('r2x', 200.6, 'still', [R_KS], f"{STYLE}{ANCIENT} A golden throne room: {KING} raises one open hand in a gentle, calm gesture toward {SERV}, who kneels on the floor and looks up in stunned disbelief. Medium-wide shot.", None),
 ('c1x', 219.3, 'still', [R_KS, R_LS2], f"{STYLE}{ANCIENT} A busy market street at dusk with awnings and lamps: {SERV}, his smile gone hard and cold, strides through the crowd toward {S2}, who has his back turned at a stall. Medium shot.", None),
 ('x3x', 262.8, 'still', [R_KS], f"{STYLE}{ANCIENT} A dim stone prison cell: {SERV} sits alone on the straw-covered floor, head in his hands, iron chains at his ankles, one thin shaft of light from a high window. Medium shot. Full-bleed painting that fills the entire frame edge to edge, no borders, no white margins, no vignette frame.", None),
 ('cr4x', 402.8, 'still', [], f"{STYLE}{ANCIENT} A scholar's hands carefully unroll an old scroll beside an open leather codex on a wooden table, comparing them by candlelight (no legible writing). Close shot.", None),
 ('cr8x', 438.0, 'still', [], f"{STYLE}{MODERN} A small, diverse group of adults sit around a wooden table in a warm church hall with open Bibles (no legible writing) and coffee cups, earnestly but kindly discussing. Medium-wide shot.", None),
 ('cr10x', 453.0, 'still', [], f"{STYLE}{MODERN} Two small figures stand at opposite ends of a long footbridge over a river in soft morning light; one has taken a step forward, the other has not moved yet. Wide shot.", None),
 ('st2x', 494.3, 'still', [R_ANNA], f"{STYLE}{MODERN} Close-up of the hands of {ANNA}, folded in prayer around a folded sheet of paper, soft window light, oatmeal knit sleeves.{HEAD}", None),
 ('st2cx', 509.1, 'still', [R_ANNA], f"{STYLE}{MODERN} By her front door in warm light, {ANNA} sets a heavy old canvas bag down on the floor and straightens up, shoulders lighter, a quiet breath of relief. Medium shot.{HEAD}", None),
 ('rs4x', 564.8, 'still', [R_ANNA], f"{STYLE}{MODERN} A sunny café: {ANNA}, the ONLY person at her table, sits alone by the window looking out at the street, thoughtful but calm; the chair opposite her is clearly empty. Exactly one woman in the image, no reflections, no second copy of her. Medium shot.", None),
]
SHOTS += EXTRA
SHOTS.sort(key=lambda s: s[1])

SCENES = [('night', 0.0), ('title', 53.05), ('stones', 67.55), ('peter', 95.05), ('king', 135.65), ('math', 152.15),
          ('release', 191.95), ('choke', 215.95), ('contrast', 249.05), ('notlist', 310.05), ('handover', 346.65),
          ('cross', 384.25), ('steps', 465.95), ('step1', 477.85), ('step2', 491.65), ('step3', 512.85), ('step4', 527.65),
          ('resolution', 546.95), ('ending', 578.55)]
END = 599.433

# ---------------- SHORT (vertical 1080x1920), reusing the long-form's art as references
VSTYLE = STYLE.replace('Cinematic composition, 16:9.', 'Vertical 9:16 composition for a phone screen; keep the top fifth and the band at 75-85% height calm (space for headline and captions).')
SHORT = [
 # (id, start, kind, refs, prompt, clip prompt)
 ('v_hook', 0.0, 'clip', ['R_king_servant.png', 't1.png'], f"{VSTYLE}{ANCIENT} {SERV} stands small at the foot of an enormous towering mountain of gold coins that rises far above him into a starry night sky, looking up in shock; warm glow from the coins. Same painted style as the reference landscape.",
  "Slow smooth camera tilt up from the man to the top of the towering coin mountain. Natural speed."),
 ('v_owe', 6.75, 'clip', ['R_king_servant.png'], f"{VSTYLE}{ANCIENT} The royal hall: {KING} on his throne points sternly down at {SERV}, who kneels on the steps below him; a very long unrolled scroll of debts spills from the king's hand down the steps past the servant. The upper third of the frame is calm, shadowed hall wall (space for large text). Full-bleed painting filling the entire tall frame edge to edge; no borders, margins, panels or letterboxing.",
  "The king slowly lowers his pointing hand; the long scroll unrolls further down the steps; the servant bows his head lower. Natural speed."),
 ('v_treasury', 10.1, 'clip', ['R_king_servant.png'], f"{VSTYLE}{ANCIENT} A vast royal treasury vault: towering mountains of gold coins fill the lower half of the frame and rise toward the vaulted ceiling; {SERV} stands tiny at the bottom, looking up in dread. The upper 40% of the frame is calm, dark vaulted ceiling (space for large numbers). Full-bleed painting filling the entire tall frame edge to edge; no borders, margins, panels or letterboxing.",
  "Slow smooth camera tilt up from the tiny man to the towering gold; a few coins slide down the pile; dust glints in the light. Natural speed."),
 ('v_free', 21.25, 'clip', ['R_king_servant.png'], f"{VSTYLE}{ANCIENT} The royal hall in golden light: {KING} stands and tears a long scroll in two above {SERV}, who kneels looking up in disbelief. Full-bleed painting filling the entire tall frame edge to edge; no borders, margins, panels or letterboxing.",
  "The king pulls the scroll apart and the torn halves fall; the servant's face turns from fear to astonished relief. Natural speed."),
 ('v_grab', 23.65, 'clip', ['R_king_servant.png', 'R_leah_s2.png'], f"{VSTYLE}{ANCIENT} The dusk market street: {SERV}, angry, grabs {S2} by the front of his tunic demanding payment; bystanders recoil. Full-bleed painting filling the entire tall frame edge to edge; no borders, margins, panels or letterboxing.",
  "He grips the man's tunic and shakes him once, shouting a demand; the other man raises his hands. Natural speed."),
 ('v_contrast', 31.95, 'clip', ['x6.png'], f"{VSTYLE}{ANCIENT} Dramatic scale comparison: a few silver coins on a stone floor at the bottom of the frame, and an enormous mountain of gold coins towering above them, golden light. Same style as the reference image.",
  "Slow smooth camera rise from the few silver coins up the face of the gold mountain; light glints across the coins. Natural speed."),
 ('v_end', 43.85, 'clip', ['e1.png', 'R_anna.png'], f"{VSTYLE}{MODERN} Sunrise from a grassy hilltop: {ANNA}, in the lower half of the frame, stands with arms gently open facing a huge warm sunrise. Same scene and style as the reference image.",
  "Breeze moves her hair and the grass; the sunrise light slowly grows. Slow natural motion."),
]
SHORT_END = 53.588

# ---------------- Shorts 2 and 3 (owner 2026-12-05: "2 shorts minimum for every long form"; $4 approved for both)
FBV = " Full-bleed painting filling the entire tall frame edge to edge; no borders, margins, panels or letterboxing."
NOFACE_C = " Jesus stays seen from behind or far away; his face is never shown."
SHORT2 = [  # "What forgiveness is NOT" (timings: build/short2_narration_timings.json)
 ('q_awake', 0.0, 'clip', [R_ANNA], f"{VSTYLE}{MODERN} 2 a.m., a dark bedroom in deep blue moonlight: {ANNA} lies awake on her back in bed, eyes open, staring at the ceiling, jaw tight, troubled.{FBV}",
  "She blinks slowly and exhales; moonlight shifts softly through the curtain. Natural speed."),
 ('q_carry', 3.5, 'clip', [R_ANNA, R_LS2], f"{VSTYLE}{MODERN} A city sidewalk at dusk: {ANNA} trudges forward bent under a huge heavy burlap sack on her back, straining; far behind her, small and carefree, {LEAH} strolls the other way with empty hands, laughing on her phone.{FBV}",
  "Anna takes slow heavy steps forward under the weight of the sack; in the background Leah keeps strolling away; street lights flicker on. Natural speed."),
 ('v_owe', 9.3, 'reuse:v_owe', [], '', None),
 ('v_free', 14.2, 'reuse:v_free', [], '', None),
 ('q_okay', 18.7, 'clip', [R_ANNA], f"{VSTYLE}{MODERN} Daylight living room: {ANNA} stands, calm but firm, slowly shaking her head no with one hand raised, palm out, a serious steady expression.{FBV}",
  "She slowly shakes her head once, keeping her hand raised calmly; curtains sway slightly. Natural speed."),
 ('q_door', 21.9, 'clip', [R_ANNA], f"{VSTYLE}{MODERN} {ANNA} steps out of a dim apartment doorway into bright warm daylight, carrying a small bag, looking ahead with quiet resolve; the dark room is behind her.{FBV}",
  "She walks out through the doorway into the sunlight and pulls the door closed behind her. Natural speed."),
 ('q_photo', 26.2, 'clip', [R_ANNA, R_LS2], f"{VSTYLE}{MODERN} Close shot: {ANNA} sits by a window holding an old printed photo of herself and {LEAH} laughing together (photo seen at an angle), with a soft, sad but peaceful expression; warm light.{FBV}",
  "She looks at the photo, breathes out slowly, and gently sets it down on the table; light shifts warmly. Natural speed."),
 ('v_end', 32.6, 'reuse:v_end', [], '', None),
]
SHORT3 = [  # "What if they never apologize?" (timings: build/short3_narration_timings.json)
 ('r_phone', 0.0, 'clip', [R_ANNA], f"{VSTYLE}{MODERN} Night, a dim kitchen: {ANNA} sits at the table staring at her phone, waiting, the screen glowing on her face (no legible text), hope fading.{FBV}",
  "She looks at the phone, then slowly lowers it to the table and looks away; the lamp light flickers softly. Natural speed."),
 ('r_crosses', 3.75, 'clip', [], f"{VSTYLE}{ANCIENT} One single continuous painting: three wooden crosses stand small and far away on a rocky hill against a dark stormy sky with a thin break of light; the figures on them are tiny dark silhouettes, no detail; nobody else is in the scene, only the empty hillside, olive trees and sky.{FBV}",
  "Storm clouds roll slowly across the sky; the thin light breaks through and widens a little; grass bends in the wind. Natural speed." + NOFACE_C),
 ('r_soldiers', 8.0, 'clip', [R_PJ], f"{VSTYLE}{ANCIENT} At the foot of a hill under a dark sky, Roman soldiers crouch seen from behind casting lots on the ground; high above and far away, the cross stands as a small dark silhouette against the clouds.{FBV}{NOFACE_C}",
  "The soldiers shake and throw the lots; wind moves their cloaks; clouds drift slowly. Natural speed." + NOFACE_C),
 ('r_scroll', 13.95, 'still', [], f"{VSTYLE}{ANCIENT} One single continuous painting that fills the whole tall frame, no panels: evenly lit by soft warm lamplight, no light beams, no bright bands or glare across the frame; a close, top-down view of a scholar's hands carefully unrolling a long old manuscript scroll that runs the full height of the frame on a wooden table, a leather codex and a candle beside it (no legible writing), warm light.{FBV}", None),
 ('r_teach', 16.9, 'clip', [R_PJ], f"{VSTYLE}{ANCIENT} On a sunny Galilean hillside, {JESUS} sits teaching a small group of listeners, seen from behind and slightly to the side, the lake glowing below.{FBV}{NOFACE_C}",
  "He gestures gently as he speaks; the listeners lean in; grass and robes stir in the breeze. Natural speed." + NOFACE_C),
 ('r_pray', 24.4, 'still', [R_ANNA], f"{VSTYLE}{MODERN} {ANNA} sits alone on the edge of her bed in morning light, eyes closed, both hands open on her knees, palms up, praying quietly.{FBV}", None),
 ('r_apart', 27.4, 'clip', [R_ANNA, R_LS2], f"{VSTYLE}{MODERN} A quiet tree-lined street seen from above: {ANNA} on one sidewalk and {LEAH} on the opposite sidewalk walk in different directions, each alone, autumn leaves between them.{FBV}",
  "They keep walking slowly in opposite directions; a few leaves drift across the road. Natural speed."),
 ('r_release', 32.5, 'clip', [R_ANNA], f"{VSTYLE}{MODERN} Outdoors on a breezy hill, {ANNA} tears a handwritten list on lined paper into pieces (no legible writing), the pieces starting to lift away on the wind, a calm, resolved expression.{FBV}",
  "She tears the paper once more and opens her hands; the pieces flutter away on the wind. Natural speed."),
 ('r_send', 37.9, 'clip', [R_ANNA], f"{VSTYLE}{MODERN} One single continuous painting that fills the whole tall frame, no panels or split scenes. Early morning: {ANNA} walks along a quiet path through tall grass toward a soft golden sunrise, seen from behind and slightly to the side, light and unhurried.{FBV}",
  "She walks slowly forward toward the sunrise; her hair and the grass move in the breeze. Natural speed."),
]
