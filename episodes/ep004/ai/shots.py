"""ep004 shot list (keep failing at the same thing, ~5.5 min). Times are seconds on build/narration_timings.json.
kind: 'still' = one image, smooth drift (<= 5 s); 'clip' = image then a 5 s Kling Standard clip;
'reuse:ep003.ID' = an ep003 picture/clip (Paul). Hook rule: first 10 s all clips; no still run > 5 s.
Safety (editorial review 2026-12-07): Marcus's anger is never shown: no raised hand, no thrown objects, no cowering or
crying children. We show the note, his regret and the repair. The children are seen from behind or softly out of focus."""

STYLE = ("Warm hand-painted 2D storybook illustration, gouache and soft watercolour texture, clean confident shapes, "
         "expressive but natural faces, gentle rim light, rich warm palette. Cinematic composition, 16:9, full-bleed, "
         "one single continuous painting, no borders, no panels. Not photorealistic, not 3D render. "
         "No text, no letters, no numbers, no logos, no captions anywhere in the image.")
ANCIENT = " First-century Judea and Galilee setting, historically plausible clothing and architecture, no modern objects."
MODERN = " Present-day American suburban setting in winter."
MARCUS = ("Marcus (the man in the reference sheet: late thirties, warm medium-brown skin, short black hair, neatly trimmed "
          "black beard, kind dark eyes; exactly one Marcus in the image)")
HENLEY, HOODIE = " He wears a heather-grey henley shirt and dark jeans.", " He wears a navy hooded sweatshirt."
KIDS = ("his two children (from the reference sheet: a nine-year-old girl with two puffs of curly black hair and a yellow "
        "cardigan, and a six-year-old boy with short curly black hair and a green dinosaur T-shirt), seen from behind or "
        "softly out of focus, their faces not detailed")
DAVE = ("Dave, Marcus's friend from church (from the reference sheet: about sixty-five, fair skin, white hair, short white "
        "beard, round wire glasses, red plaid flannel shirt)")
PAUL = ("the apostle Paul (the man in the reference picture: a bald older man with a grey beard in a brown travelling "
        "cloak)")
PETER = "Peter (from the reference sheet: curly greying hair and beard, olive-green mantle over a brown tunic)"
JESUS = ("Jesus (from the reference sheet: long dark hair, cream robe, terracotta mantle), shown reverently from behind or "
         "at a distance with his face not visible")
R_M, R_PJ, R_PA = 'R_marcus.png', 'R_peter_jesus.png', 'R_paul.png'   # R_paul.png = ep003 picture p3
SHEET = STYLE.replace('Cinematic composition, 16:9, full-bleed, one single continuous painting, no borders, no panels. ', '')
REFS = {
 R_M: (SHEET + " Character reference sheet on a plain cream background, present-day characters, head-to-knee, front and "
       "three-quarter views. (1) MARCUS: a dad in his late thirties, warm medium-brown skin, short black hair, neatly "
       "trimmed black beard, kind dark eyes; shown once in a heather-grey henley shirt and jeans, once in a navy hooded "
       "sweatshirt. (2) his daughter, nine, two puffs of curly black hair, yellow cardigan, and his son, six, short curly "
       "black hair, green dinosaur T-shirt, standing together, shown small. (3) DAVE: about sixty-five, fair skin, white "
       "hair, short white beard, round wire glasses, red plaid flannel shirt, warm smile.", []),
}
import json as _json, pathlib as _pl, re as _re
_T = _json.loads((_pl.Path(__file__).resolve().parents[1] / 'build/narration_timings.json').read_text())
_SENT = {f"{b['id']}.{i}": s['start'] for b in _T['beats'] for i, s in enumerate(b['sentences'])}
def at(a):
    if isinstance(a, (int, float)): return float(a)
    m = _re.match(r'^(b\d\d\.\d+)([+-][\d.]+)?$', a); return round(_SENT[m[1]] + float(m[2] or 0), 2)
CALM = " Gentle, natural motion at normal speed; the camera stays steady with only a slight slow push-in. Faces and hands stay stable."
C = lambda sid, a, refs, ip, cp: (sid, at(a), 'clip', refs, ip, cp + CALM)
P = lambda sid, a, refs, ip, kind='still': (sid, at(a), kind, refs, ip, None)
R = lambda sid, a, lib: (sid, at(a), 'reuse:' + lib, [], '', None)
M_, PJ, PA = [R_M], [R_PJ], [R_PA]
M = MODERN; A = ANCIENT
SHOTS = [
 # FRIDGE (hook: all clips for the first 10 s)
 C('m1', 0.0, M_, f"{STYLE}{M} New Year's morning in a cosy kitchen, pale winter sun: {MARCUS} leans on the counter writing on a small yellow sticky note with a pen, determined.{HENLEY} Medium shot.",
   "He writes carefully on the sticky note, pauses, and underlines it; steam rises from a coffee mug beside him."),
 C('m2', 'b01.1+1.47', M_, f"{STYLE}{M} {MARCUS} presses a small yellow sticky note onto the door of a fridge covered in children's crayon drawings held by plain round magnets (no letter magnets, no alphabet, no words); the note has only faint illegible marks.{HENLEY}",
   "He presses the note onto the fridge door and smooths it with his thumb, then steps back and nods to himself."),
 P('m3', 'b01.3', M_, f"{STYLE}{M} Evening: {MARCUS} stands alone in the kitchen doorway, one hand on the frame, his face heavy with regret, looking toward the living room where {KIDS} sit quietly on the couch, far away and soft.{HOODIE}"),
 C('m4', 'b01.4', M_, f"{STYLE}{M} Night: {MARCUS} sits alone on the back steps of his house in the cold, elbows on his knees, head bowed into his hands, porch light above.{HOODIE}",
   "He rubs his face slowly with both hands and breathes out a long breath; snowflakes drift past the porch light."),
 P('m5', 'b02.0', [], f"{STYLE}{M} Night, a dark kitchen lit only by the fridge-side window: a small yellow sticky note on the fridge door among children's crayon drawings and magnets, the note with only faint illegible marks. Empty room: no people anywhere in the image."),
 C('m6', 'b02.1', M_, f"{STYLE}{M} Night: {MARCUS} sits alone at the kitchen table under one pendant lamp, hands around a mug, looking up toward the window, quietly asking a question.{HOODIE}",
   "He lifts his eyes slowly toward the window and swallows; the pendant lamp glows steadily."),
 # TITLE
 C('t1', 'b03.0-0.5', [], f"{STYLE}{M} Early morning: an open Bible on a wooden kitchen table, a mug of coffee beside it, frost on the window and pale golden light. No readable text on the pages.",
   "Steam curls from the coffee; the light slowly warms across the pages; a page lifts slightly."),
 C('t2', 'b03.1', PA, f"{STYLE}{A} Night in a small lamp-lit room: {PAUL} sits at a rough wooden table writing a letter on parchment with a reed pen, seen from the side, intent.",
   "He dips the reed pen and writes slowly; the lamp flame flickers; still camera."),
 # PAUL
 R('a1', 'b04.0', 'ep003.p2'),
 C('a2', 'b04.1', PA, f"{STYLE}{A} {PAUL} stands in a small lamp-lit room, one hand pressed to his forehead, eyes closed, troubled, a half-written letter on the table behind him.",
   "He presses his hand to his forehead and slowly lowers his head; the lamp flame flickers."),
 P('a3', 'b05.0', [], f"{STYLE} A quiet old library: a long wooden desk with several ancient scrolls and old leather codices open under a green reading lamp, faint illegible writing only. Empty room: no people anywhere in the image."),
 C('a4', 'b05.1', M_, f"{STYLE}{M} Night: {MARCUS} reads an open Bible at his kitchen table under the pendant lamp, his finger resting on a line, quietly recognising himself.{HOODIE} No readable text.",
   "His finger moves slowly along the line; he stops, closes his eyes and nods slightly."),
 P('a5', 'b05.2', M_, f"{STYLE}{M} Night: {MARCUS} stands at the dark kitchen window, his faint reflection in the glass, his face tired and ashamed.{HOODIE}"),
 C('a6', 'b06.0', PA, f"{STYLE}{A} {PAUL} kneels on the floor of a small lamp-lit room, both hands lifted, crying out to God, face full of longing.",
   "He lifts his hands higher and his lips move in a cry of prayer; the lamp flame trembles."),
 P('a7', 'b06.2', PA, f"{STYLE}{A} {PAUL} sits on the floor leaning back against a rough stone wall, exhausted, eyes closed, an oil lamp burning low beside him."),
 R('a8', 'b06.3', 'ep003.p3'),
 # SUPPER
 C('s1', 'b07.0-0.4', PJ, f"{STYLE}{A} Night: the upper room in Jerusalem, a long low table lit by oil lamps, the disciples reclining around it with bread and cups; {JESUS} sits at the head of the table seen from behind; {PETER} sits near him.",
   "The lamp flames flicker; the disciples turn their heads toward Jesus; bread is passed slowly."),
 P('s2', 'b07.1+3.0', PJ, f"{STYLE}{A} At the lamp-lit supper table, {JESUS}, seen from behind over his shoulder, speaks gently to {PETER}, who listens closely, his face in warm lamplight."),
 C('s3', 'b07.2', PJ, f"{STYLE}{A} Close view of {PETER} at the lamp-lit supper table, listening, his brow furrowed, warm light on his face.",
   "He listens and his brow tightens; he glances down and back up; the lamp flickers."),
 C('s4', 'b07.3', PJ, f"{STYLE}{A} At the lamp-lit supper table {PETER} rises to his feet, one hand on his chest, earnest and determined, declaring his loyalty; {JESUS} seated in the foreground seen from behind.",
   "Peter rises to his feet with his hand on his chest, speaking earnestly; the other disciples look up at him."),
 P('s5', 'b07.4', [], f"{STYLE}{A} A rooster stands silhouetted on a stone wall under a starry night sky over the rooftops of ancient Jerusalem. No people."),
 C('s6', 'b07.4+3.6', PJ, f"{STYLE}{A} Close view of {PETER} at the lamp-lit supper table, his determined face falling into stunned silence. Only Peter and two other disciples are in the frame; Jesus is not in the image.",
   "His face slowly falls; he looks down at the table; the lamp flame dims slightly."),
 # COURTYARD
 C('c1', 'b08.0-0.45', PJ, f"{STYLE}{A} Night in a stone courtyard: {PETER} warms his hands at a small charcoal fire among a few servants and guards; a servant girl across the fire looks at him and points.",
   "The fire crackles and sparks rise; Peter turns his face away from the servant girl, shaking his head."),
 P('c2', 'b08.1', PJ, f"{STYLE}{A} Torch-lit courtyard at night: in the far background {JESUS} stands among guards on a raised walkway, turned toward the courtyard; in the foreground {PETER} by the charcoal fire turns his head toward him, stricken."),
 C('c3', 'b08.2', PJ, f"{STYLE}{A} Night: {PETER} walks out through a stone gateway into the dark street, his face in his hands, weeping.",
   "Peter walks slowly out through the gateway, his shoulders shaking as he weeps; torchlight flickers behind him."),
 P('c4', 'b09.0', PJ, f"{STYLE}{A} First grey light before dawn: {PETER} sits alone on the ground against a stone wall in a narrow street, knees drawn up, head bowed, grieving."),
 C('c5', 'b09.1', PJ, f"{STYLE}{A} Dawn: warm early sunlight slowly reaches {PETER} where he sits against the stone wall; he lifts his tear-streaked face toward the light.",
   "The sunlight creeps across the wall onto his face; he slowly lifts his head toward it."),
 P('c6', 'b09.2', PJ, f"{STYLE}{A} Memory in warm lamplight: at the supper table {JESUS}, seen from behind, rests one hand on the shoulder of {PETER}, who looks at him."),
 # SHORE
 C('h1', 'b10.0-0.45', PJ, f"{STYLE}{A} Dawn on the shore of the Sea of Galilee: a small charcoal fire with fish and bread on the pebbles; {JESUS} stands beside it seen from behind; {PETER}, soaking wet, wades out of the water toward him; a fishing boat behind.",
   "Peter wades out of the shallow water toward the fire; gentle waves lap; smoke drifts from the fire."),
 P('h2', 'b10.1', PJ, f"{STYLE}{A} Morning by a charcoal fire on the lakeshore: {JESUS} sits beside {PETER}, seen from behind; Peter looks down at the fire, grieved, a tear on his cheek."),
 C('h3', 'b10.2', PJ, f"{STYLE}{A} By the charcoal fire on the lakeshore at morning, {PETER} lifts his face and nods, tears in his eyes; {JESUS}, seen from behind, rests a hand on his shoulder.",
   "Peter lifts his face and nods slowly, his eyes wet; Jesus's hand stays on his shoulder; smoke drifts."),
 P('h4', 'b11.0', PJ, f"{STYLE}{A} Sunrise: {JESUS} and {PETER} walk side by side along the pebbled shore of the Sea of Galilee, both seen from behind, the lake glowing gold."),
 C('h5', 'b11.1', PJ, f"{STYLE}{A} Day, in a Jerusalem square: {PETER}, older and confident, stands on stone steps speaking to a large attentive crowd, one hand raised.",
   "Peter speaks with an open hand; the crowd listens and some nod; a breeze moves the cloth awnings."),
 P('h6', 'b11.2', [], f"{STYLE}{A} Fishing boats resting on the calm Sea of Galilee at sunrise, golden light and soft mist. No people."),
 # NOT-LIST
 C('n1', 'b12.0-0.45', M_, f"{STYLE}{M} Morning: {MARCUS} sits in his parked car in the driveway before work, hands on the wheel, thinking, snow on the lawn.{HOODIE}",
   "He breathes out slowly and his breath fogs the window a little; he loosens his grip on the wheel."),
 R('n2', 'b12.2', 'ep003.p4'),
 R('n3', 'b12.3', 'ep003.d3'),
 P('n4', 'b13.0', M_, f"{STYLE}{M} Late evening: {MARCUS} washes dishes alone at the kitchen sink, tired, the window dark.{HOODIE}"),
 C('n5', 'b13.1', M_, f"{STYLE}{M} Night: {MARCUS} sits at his kitchen table with his hands folded and eyes closed in prayer, the pendant lamp glowing warm above him.{HOODIE}",
   "He bows his head a little lower and breathes slowly; his folded hands tighten and relax."),
 # THRONE
 C('r1', 'b14.0-0.45', PJ, f"{STYLE}{A} Day in a crowded Galilean village street: {JESUS}, seen from behind, walks among ordinary people and rests a kind hand on the shoulder of a tired labourer.",
   "Jesus walks slowly through the crowd and lays his hand on the tired man's shoulder; the man looks up."),
 P('r2', 'b14.1', PJ, f"{STYLE}{A} The Judean wilderness at dusk: {JESUS} stands alone among bare rocks and dry hills, seen from behind at a distance."),
 C('r3', 'b14.2-0.8', [], f"{STYLE} Golden light streaming down through parting clouds above quiet hills at sunrise. No people.",
   "The rays of light slowly widen and the clouds drift apart; the light spreads over the hills."),
 C('r4', 'b14.2+4.7', M_, f"{STYLE}{M} Night: {MARCUS} kneels by his bed in a lamp-lit bedroom, hands folded on the quilt, head bowed in prayer.{HOODIE}",
   "He stays kneeling in prayer, his shoulders rising with a slow breath; the lamp glows."),
 # STEPS
 C('x1', 'b15.0-0.45', [], f"{STYLE}{M} Morning: a new paper wall calendar on a kitchen wall beside a window, a winter sunrise outside; the calendar has only blank squares and no readable words or numbers. Empty room: no people, no animals anywhere in the image.",
   "Sunlight slowly moves across the calendar and the wall; a curtain stirs."),
 P('x2', 'b15.1', M_, f"{STYLE}{M} {MARCUS} stands at the kitchen window holding a coffee mug, looking out at a snowy morning yard, thoughtful.{HENLEY}"),
 # STEP 1
 C('y1', 'b16.0-0.45', M_, f"{STYLE}{M} Early morning: {MARCUS} sits on the edge of his bed, head bowed, hands clasped, praying honestly, soft blue light from the window.{HENLEY}",
   "His lips move softly in prayer; he bows his head lower; the light slowly warms."),
 P('y2', 'b16.1+3.0', M_, f"{STYLE}{M} {MARCUS} sits alone in a quiet church pew in morning light, hands folded, coloured light from a stained-glass window falling across the empty pews.{HENLEY}"),
 C('y3', 'b16.2', M_, f"{STYLE}{M} Winter morning: {MARCUS} walks up the snowy steps of a small brick church toward its open wooden door.{HENLEY} He wears a dark winter coat over it.",
   "He climbs the steps slowly toward the open door; light snow falls."),
 P('y4', 'b16.3', [], f"{STYLE} An open Bible resting on a wooden church pew, warm coloured light from a stained-glass window falling across it; no readable text. No people."),
 C('y5', 'b16.3+4.3', M_, f"{STYLE}{M} Close view of {MARCUS} in a church pew, eyes closed, his face slowly relaxing into peace as coloured window light falls on him.{HENLEY}",
   "He breathes out slowly and his face relaxes; the coloured light shimmers gently."),
 # STEP 2
 C('v1', 'b17.0-0.45', M_, f"{STYLE}{M} {MARCUS} writes a short list on a notepad at the kitchen table in the afternoon, thinking; only illegible scribbles, no readable text.{HENLEY}",
   "He writes a line, taps the pen thoughtfully, and writes another line."),
 P('v2', 'b17.2', M_, f"{STYLE}{M} A busy weekday evening kitchen from behind {MARCUS}: pots steaming on the stove, school backpacks on the floor, {KIDS} at the table with homework, a little chaos.{HOODIE}"),
 C('v3', 'b17.3-0.3', M_, f"{STYLE}{M} Evening in the busy kitchen: {MARCUS} stands at the counter, closes his eyes and takes a slow deep breath, calming himself, his hands flat on the counter.{HOODIE}",
   "He closes his eyes and breathes in slowly, then breathes out; his shoulders relax."),
 P('v4', 'b17.4', M_, f"{STYLE}{M} Evening: {MARCUS} steps out onto the back porch for a moment, breathing in the cold air, eyes closed, the warm kitchen glowing behind him.{HOODIE}"),
 C('v5', 'b17.5', M_, f"{STYLE}{M} Late at night: {MARCUS}, tired, sits on the couch in a dim living room lit by a lamp, rubbing his eyes.{HOODIE}",
   "He rubs his tired eyes and leans his head back on the couch; the lamp glows."),
 P('v6', 'b17.8', M_, f"{STYLE}{M} {MARCUS} smiles and sets a board game box on the living-room rug where {KIDS} wait; exactly two children, one girl and one boy; cosy lamplight.{HOODIE}"),
 # STEP 3
 C('w1', 'b18.0-0.45', [R_M], f"{STYLE}{M} Morning in a cosy diner booth: {MARCUS} talks honestly with {DAVE} over coffee; Dave listens kindly.{HENLEY}",
   "Marcus talks and gestures a little; Dave nods and listens; steam rises from the coffee cups."),
 P('w2', 'b18.2+2.2', [R_M], f"{STYLE}{M} In the diner booth, {DAVE} rests a hand on the shoulder of {MARCUS}; both bow their heads to pray.{HENLEY}"),
 C('w3', 'b18.3', M_, f"{STYLE}{M} A small church office with bookshelves: {MARCUS} talks with a kind middle-aged pastor in a grey cardigan, who listens.{HENLEY}",
   "The pastor nods and speaks gently; Marcus listens and nods; small natural gestures."),
 P('w4', 'b18.4', [], f"{STYLE}{M} A church fellowship hall in the evening: a circle of folding chairs, a coffee urn and paper cups on a side table, warm light. No people."),
 C('w5', 'b18.4+4.2', M_, f"{STYLE}{M} A calm counselling room with plants and a soft lamp: {MARCUS} sits on a sofa talking; a kind counsellor with a notepad listens.{HENLEY}",
   "The counsellor nods and speaks gently; Marcus listens and nods; small natural gestures."),
 P('w6', 'b18.6', [], f"{STYLE}{M} A front porch at night, the porch light glowing warm over a closed front door and a welcome mat, light snow. No people."),
 C('w7', 'b18.6+3.9', [], f"{STYLE}{M} A quiet kitchen at sunrise, light coming through the window over the sink, a curtain stirring. No people.",
   "The sunlight slowly grows across the kitchen; the curtain lifts gently."),
 C('w8', 'b18.7+2.5', [], f"{STYLE}{M} A small brick church at dusk in winter, its windows glowing warm, snow on the roof. No people.",
   "Light snow falls slowly; the windows glow warmer as the sky darkens."),
 # RESOLUTION
 C('z1', 'b19.0-0.45', M_, f"{STYLE}{M} Night: {MARCUS} stands alone in a dim hallway outside a child's half-open bedroom door, his hand on the door frame, regretful, about to go in.{HOODIE}",
   "He pauses, breathes in, and gently pushes the door open a little wider; warm light spills out."),
 C('z2', 'b19.1', M_, f"{STYLE}{M} A child's bedroom lit by a night-light: {MARCUS} kneels at eye level beside a bed, apologising gently, one hand on his heart; {KIDS} sit on the bed facing him, seen from behind.{HOODIE}",
   "Marcus speaks gently, his hand on his heart; the girl leans forward and hugs him; the night-light glows."),
 P('z3', 'b19.2', M_, f"{STYLE}{M} Daytime: {MARCUS} stands on his front porch talking on his phone, smiling a little, a coffee mug in his other hand.{HENLEY}"),
 C('z4', 'b19.3', M_, f"{STYLE}{M} {MARCUS} writes a second short line under the first on the small yellow sticky note on the fridge door, children's drawings around it; only faint illegible marks, no readable text.{HOODIE}",
   "He writes a short second line on the note, then smiles softly and taps it."),
 # ENDING
 C('e1', 'b20.0-0.45', [], f"{STYLE}{A} Dusk among the ruins of ancient Jerusalem after its destruction: fallen stones and broken walls; a lone man in a plain dark robe sits among the ruins with a scroll on his knees, seen from behind at a distance.",
   "Dust drifts slowly across the ruins; the man's robe stirs in the wind; the sky glows."),
 P('e2', 'b20.1', [], f"{STYLE}{A} The first light of sunrise breaking over the ruins of ancient Jerusalem, golden rays across fallen stones. No people."),
 C('e3', 'b20.2', M_, f"{STYLE}{M} A bright new morning in the kitchen: {MARCUS} smiles and serves pancakes at the breakfast table to {KIDS}, sunlight streaming in.{HENLEY}",
   "Marcus sets down a plate of pancakes and laughs; sunlight streams in; steam rises from the plates."),
 P('e4', 'b20.4', [], f"{STYLE}{M} A small yellow sticky note with two short lines of faint illegible marks on a fridge door among children's crayon drawings, bright morning sunlight. No people, no readable text."),
 C('e5', 'b20.5', M_, f"{STYLE}{M} {MARCUS} opens the back door onto a bright snowy sunrise and steps out, breathing in the fresh morning air, a gentle hope on his face.{HENLEY}",
   "He opens the door and steps out into the sunrise, breathing in deeply; the light brightens."),
]
