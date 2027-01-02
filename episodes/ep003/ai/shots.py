"""ep003 shot list (unanswered prayer, ~5.5 min). Times are seconds on build/narration_timings.json.
kind: 'still' = one image, smooth drift (<= 5 s); 'still2' = wide then punch-in; 'clip' = image then a 5 s Kling Standard clip;
'reuse:ID' = a library asset (generic only, varied by mirror/crop/grade). Hook rule: first 10 s all clips; no still run > 5 s."""

STYLE = ("Warm hand-painted 2D storybook illustration, gouache and soft watercolour texture, clean confident shapes, "
         "expressive but natural faces, gentle rim light, rich warm palette. Cinematic composition, 16:9, full-bleed, "
         "one single continuous painting, no borders, no panels. Not photorealistic, not 3D render. "
         "No text, no letters, no numbers, no logos, no captions anywhere in the image.")
ANCIENT = " First-century Judea setting, historically plausible clothing and architecture, no modern objects."
OLDTEST = " Ancient Israel around 1000 BC, historically plausible clothing and architecture, no modern objects."
MODERN = " Present-day American suburban setting."
ELENA = ("Elena (the woman in the reference sheet: mid-fifties, warm olive skin, shoulder-length dark-brown hair with silver "
         "streaks, kind brown eyes, a small gold cross necklace; exactly one Elena in the image)")
CARDI, ROBE = " She wears a dusty-rose cardigan over a cream top.", " She wears a navy dressing gown over pyjamas."
DANIEL = ("Daniel, Elena's son (the young man in the reference sheet: late twenties, olive skin, short dark curly hair, light "
          "stubble, green flannel shirt)")
BOY = "young Daniel (the eight-year-old boy in the reference sheet: dark curly hair, red striped T-shirt under denim overalls)"
FRIENDS = ("Elena's two church friends (from the reference sheet: Ruth, an older Black woman with short grey natural hair and a "
           "mustard sweater; and Grace, a woman in her forties with a long auburn braid and round glasses)")
JESUS = ("Jesus (from the reference sheet: long dark hair, cream robe, terracotta mantle), shown reverently from behind or "
         "at a distance with his face not visible")
R_E, R_F, R_J = 'R_elena.png', 'R_friends.png', 'R_peter_jesus.png'
SHEET = STYLE.replace('Cinematic composition, 16:9, full-bleed, one single continuous painting, no borders, no panels. ', '')

REFS = {
 R_E: (SHEET + " Character reference sheet on a plain cream background, present-day characters, head-to-knee, front and "
       "three-quarter views. (1) ELENA: a mother in her mid-fifties, warm olive skin, shoulder-length dark-brown hair with "
       "silver streaks, kind tired brown eyes, small gold cross necklace; shown once in a dusty-rose cardigan over a cream top "
       "and once in a navy dressing gown over pyjamas. (2) DANIEL, her adult son: late twenties, olive skin, short dark curly "
       "hair, light stubble, green flannel shirt, jeans; gentle, ordinary expression. (3) YOUNG DANIEL: the same boy at eight, "
       "dark curly hair, red striped T-shirt, smiling.", []),
 R_F: (SHEET + " Character reference sheet on a plain cream background, two present-day women, head-to-knee, front and "
       "three-quarter views. (1) RUTH: about seventy, Black, short grey natural hair, warm smile, mustard-yellow sweater, "
       "reading glasses on a chain. (2) GRACE: early forties, fair skin with freckles, long auburn braid, round glasses, "
       "olive-green jacket.", []),
}
S = lambda sid, t, kind, refs, ip, cp=None: (sid, t, kind, refs, ip, cp)
SHOTS = []

# Shot times are anchored to narration sentences ('b01.2' = beat b01, sentence 2; '+x' adds seconds) and resolved from
# build/narration_timings.json, so a re-narration keeps the cuts on the words.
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
E, F, J = [R_E], [R_E, R_F], [R_J]
M = MODERN; A = ANCIENT
SHOTS = [
 # NIGHT (hook: all clips for the first 10 s)
 C('e1', 0.0, E, f"{STYLE}{M} Night, a quiet bedroom lit by one bedside lamp. {ELENA} sits on the edge of her bed holding her phone in both hands against her chest, eyes closed in prayer.{ROBE} Medium shot.",
   "She opens her eyes, looks down at the phone and turns its dark screen toward her, hoping; the lamp glows; slow push-in."),
 C('e2', 'b01.1', E, f"{STYLE}{M} A framed family photo on a nightstand in warm lamplight: {ELENA}, younger, hugging {BOY} at a sunny beach; beside it a small wooden cross.",
   "Lamp light flickers softly across the photo frame; very slow push-in toward the smiling boy."),
 C('e3', 'b01.3', E, f"{STYLE}{M} Close view: {ELENA} in bed at night lifts her phone from the nightstand, its blank glowing screen lighting her hopeful face; no text on the screen.{ROBE}",
   "She taps the phone and its glow lights her face; she waits, then her hopeful look slowly fades."),
 P('e4', 'b01.4', E, f"{STYLE}{M} {ELENA} sets the phone face-down on the nightstand and switches off the lamp, the room going blue in moonlight; a quiet, tender sadness.{ROBE}"),
 C('e5', 'b01.6', E, f"{STYLE}{M} {ELENA} kneels beside her bed in blue moonlight, hands folded on the quilt, head bowed in prayer.{ROBE} Wide shot.",
   "She stays kneeling in prayer, her shoulders rising with a slow breath; the curtain stirs in the moonlight."),
 P('e6', 'b02.1', [], f"{STYLE}{M} Exterior at night: a small suburban house under a starry sky, one upstairs window glowing softly, bare tree branches."),
 # TITLE
 C('t1', 'b03.0', [], f"{STYLE}{M} An open Bible on a wooden kitchen table at night, a pair of reading glasses and a cup of tea beside it, warm lamplight. No readable text on the pages.",
   "A light draught turns a few pages slowly; steam curls from the tea; the lamp glows."),
 P('t2', 'b03.2', [], f"{STYLE}{OLDTEST} An ancient scroll of psalms partly unrolled on a stone ledge beside an oil lamp, night; only faint illegible marks on it."),
 # PSALM 13
 C('d1', 'b04.0', [], f"{STYLE}{OLDTEST} Night on a palace rooftop in ancient Jerusalem: a young king with auburn hair and a simple gold circlet sits alone with a small lyre, looking up at the stars, troubled.",
   "He lifts his face to the stars and rests his hand on the lyre strings without playing; his cloak stirs in the night breeze."),
 P('d2', 'b04.2', [], f"{STYLE}{OLDTEST} The young king kneels alone on the stone rooftop at night, head bowed into his hands, the city dark below."),
 C('d3', 'b04.3', [], f"{STYLE}{OLDTEST} Close view by oil-lamp light: a hand writes on a parchment scroll with a reed pen; only faint illegible marks, no readable letters.",
   "The hand writes slowly with the reed pen; the lamp flame flickers; still camera."),
 P('d5', 'b05.3', E, f"{STYLE}{M} {ELENA} sits at her kitchen table at night, eyes closed, both hands open on the table, praying honestly, a tear on her cheek.{CARDI}"),
 C('d6', 'b05.4', E, f"{STYLE}{M} {ELENA} at her kitchen window before dawn, forehead resting near the glass, lips moving in quiet prayer.{CARDI}",
   "Her lips move softly in prayer; her breath faintly fogs the glass; the sky slowly lightens."),
 P('d7', 'b06.1', [], f"{STYLE}{OLDTEST} At dawn the young king stands at the rooftop parapet, the first sunlight warming his face, calmer, the lyre in his hand."),
 C('d8', 'b06.2', [], f"{STYLE}{OLDTEST} Sunrise over the Judean hills and the walls of ancient Jerusalem, golden light spreading across the valley.",
   "The sun rises and golden light slowly spreads across the hills; morning mist drifts."),
 # GETHSEMANE
 C('g1', 'b07.0', J, f"{STYLE}{A} Night in the olive grove of Gethsemane, moonlight through twisted olive trees: {JESUS} walks slowly ahead among the trees, three disciples following behind him.",
   "They walk slowly among the olive trees, Jesus ahead with his back to the camera; leaves stir in the moonlight."),
 P('g2', 'b07.1', J, f"{STYLE}{A} Three tired disciples (one is the grey-haired fisherman Peter from the reference sheet) sit under an olive tree in moonlight, heads drooping with sleep."),
 C('g3', 'b07.1+4.3', J, f"{STYLE}{A} In moonlight, {JESUS} kneels by a large rock in the olive grove, seen from behind, head bowed low, hands on the rock, greatly troubled.",
   "He bows lower in prayer, his shoulders heaving with a deep breath; his face stays hidden; olive leaves stir."),
 P('g4', 'b08.1', J, f"{STYLE}{A} Wide view of the moonlit olive grove: {JESUS} far away, a small figure fallen to the ground in prayer beside a rock, face hidden."),
 C('g5', 'b08.2', [], f"{STYLE}{A} Close view in moonlight: a man's hand pressed on a rough rock among fallen olive leaves (hand only, no face).",
   "The hand tightens slowly on the rock; olive leaves tremble in the night breeze."),
 R('g6', 'b09.1', 'cr2'),
 C('g7', 'b09.2', [], f"{STYLE}{A} Morning light breaking through dark clouds over the walls of ancient Jerusalem, rays of sun across the hills.",
   "Sunbeams slowly widen through the parting clouds; the light moves across the hills."),
 P('g8', 'b09.3', E, f"{STYLE}{M} Night: {ELENA} stands at her bedroom window, one hand resting on the glass, looking out at the dark street.{ROBE}"),
 C('g9', 'b09.3+3.6', E, f"{STYLE}{M} Close-up of {ELENA} at the dark window, moonlight on her face, eyes glistening, quietly holding on.{ROBE}",
   "She closes her eyes and a tear runs down; she breathes in slowly and steadies herself."),
 # PAUL
 R('p1', 'b10.0', 'h1'),
 P('p2', 'b10.2', [], f"{STYLE}{A} The apostle Paul, a bald older man with a grey beard in a brown travelling cloak, kneels in prayer in a small lamp-lit room, hands lifted, pleading."),
 C('p3', 'b11.0', [], f"{STYLE}{A} The apostle Paul, a bald older man with a grey beard, sits in a lamp-lit room with an unrolled letter on his knees, a quiet peace on his face.",
   "He looks up from the letter and his face softens into calm; the lamp flame glows warmer."),
 P('p4', 'b11.1+3.3', [], f"{STYLE}{A} Still life only: an oil lamp glowing on a wooden table beside a rolled letter and a reed pen; warm light in a dark room. No people, no figures, no hands anywhere in the image."),
 # MEANING
 C('m1', 'b12.0', E, f"{STYLE}{M} Autumn afternoon: {ELENA} sits alone on a park bench, hands in her lap, thoughtful, leaves falling around her.{CARDI}",
   "Leaves drift down around her; she looks up at the trees and breathes out slowly."),
 P('m2', 'b12.2', E, f"{STYLE}{M} {ELENA} sits alone in a quiet church pew in afternoon light, hands folded, looking toward the window.{CARDI}"),
 C('m3', 'b12.3', E, f"{STYLE}{M} Morning: {ELENA} waters potted herbs at her kitchen window, a small calm in her face, sunlight.{CARDI}",
   "She waters the herbs; the water sparkles in the sunlight; she touches a leaf gently."),
 # NOT-LIST
 P('n1', 'b13.0', E, f"{STYLE}{M} {ELENA} at her kitchen table with an open journal and a pen, thinking, a mug of tea, evening lamp light.{CARDI}"),
 C('n2', 'b13.1', [], f"{STYLE}{M} An open Bible on a small porch table in the late afternoon breeze, a potted plant beside it. No readable text.",
   "A breeze turns the pages slowly; the plant's leaves sway; warm light."),
 C('n3', 'b13.2', E, f"{STYLE}{M} {ELENA} at the kitchen sink pauses while washing a mug, looking out the window, uncertain.{CARDI}",
   "She stops washing and gazes out the window; water runs softly; her expression is uncertain."),
 P('n4', 'b13.3', E, f"{STYLE}{M} {ELENA} stands in a small church parking lot at dusk, looking up at the white steeple against an orange sky.{CARDI}"),
 C('n5', 'b13.4', [], f"{STYLE}{M} Warm sunlight falls through a window onto a woman's hands folded on a closed Bible on a table (hands only).",
   "The sunlight slowly brightens across the hands and the Bible; dust drifts in the light."),
 # FATHER
 R('f1', 'b14.0', 'r_teach'),
 P('f2', 'b14.1', [], f"{STYLE}{A} A first-century Judean father in a sunny stone courtyard kneels and hands a warm round loaf of bread to his small son."),
 C('f3', 'b14.1+4.3', [], f"{STYLE}{A} In a sunny stone courtyard a small boy holds a round loaf of bread and laughs as his father smiles and ruffles his hair.",
   "The boy takes a bite and laughs; the father smiles and gently ruffles his hair."),
 P('f4', 'b15.0', E, f"{STYLE}{M} Warm memory from twenty years ago, sunny morning: {ELENA} at about thirty-five, with no grey in her dark-brown hair, kneels on a sidewalk to tie the shoe of {BOY}, both smiling."),
 C('f5', 'b15.1', E, f"{STYLE}{M} Warm memory from twenty years ago: {ELENA} at about thirty-five, with no grey in her dark-brown hair, and {BOY} make pancakes together in a sunny kitchen, flour on his nose, both laughing.",
   "They laugh together as she flips a pancake; sunlight; steam rises from the pan."),
 P('f6', 'b15.2+3.0', E, f"{STYLE}{M} Present day: {ELENA} looks at a child's crayon drawing of a house and a sun on her fridge, smiling tenderly.{CARDI}"),
 C('f7', 'b15.3', J, f"{STYLE}{A} Night in the olive grove: {JESUS} kneels in prayer by the rock, seen from behind, moonlight, a calm stillness.",
   "He stays kneeling in prayer, face hidden; moonlight slowly brightens; olive leaves stir."),
 # WIDOW
 C('w1', 'b16.0', [], f"{STYLE}{A} A first-century widow in a dark shawl knocks firmly on a heavy wooden door of a large stone house in a town street.",
   "She knocks on the door again and waits, determined; her shawl moves in the breeze."),
 P('w2', 'b16.0+4.0', [], f"{STYLE}{A} A proud, indifferent judge in fine robes sits on a raised seat with scrolls, waving his hand dismissively at a widow in a dark shawl standing before him."),
 C('w3', 'b16.1', [], f"{STYLE}{A} At dawn the widow in her dark shawl walks up a stone street toward the judge's house again, steady and determined.",
   "She walks steadily up the street toward the house; early light spreads; a bird flies past."),
 # SPIRIT
 C('s1', 'b17.0', E, f"{STYLE}{M} Night: {ELENA} sits on the bedroom floor leaning against the side of her bed, knees drawn up, head bowed, too tired for words.{ROBE}",
   "She sits still, breathing slowly; the moonlight shifts softly across the floor."),
 P('s2', 'b17.1', E, f"{STYLE}{M} A soft warm glow of morning light begins to fill the dark bedroom where {ELENA} sits on the floor against the bed, eyes closed.{ROBE}"),
 C('s3', 'b17.1+2.8', [], f"{STYLE}{M} A sheer white curtain at a bedroom window, moonlight giving way to the first pale dawn. Empty room or place: no people, no figures, no animals anywhere in the image.",
   "The sheer curtain lifts gently in a soft breeze; the pale light grows."),
 # STEPS
 C('x1', 'b18.0', E, f"{STYLE}{M} Evening: {ELENA} pours hot water into a mug in her warm kitchen, calm.{CARDI}",
   "She pours the water and steam rises; she wraps her hands around the mug."),
 P('x2', 'b19.0', E, f"{STYLE}{M} {ELENA} kneels by her bed with an open Bible on the quilt, praying honestly, eyes closed, lamp light.{ROBE}"),
 C('x3', 'b19.2', E, f"{STYLE}{M} Close view: {ELENA}'s finger slowly follows the lines of an open Bible by lamplight; no readable text.",
   "Her finger moves slowly down the page; the lamp light flickers gently."),
 P('x4', 'b19.4', E, f"{STYLE}{M} {ELENA} lifts her face toward the window, eyes closed, speaking honestly to God, lamp light.{ROBE}"),
 C('x5', 'b20.0', E, f"{STYLE}{M} {ELENA} writes in a small leather prayer journal at her kitchen table by lamplight; only illegible scribbles, no readable text.{CARDI}",
   "She writes a line in the journal, pauses, and writes again; the lamp glows."),
 P('x6', 'b20.3', [], f"{STYLE}{M} Close view of an open prayer journal full of handwritten entries (illegible scribbles, no readable text), a pressed flower and a pen."),
 C('x7', 'b20.3+3.4', E, f"{STYLE}{M} {ELENA} turns back through older pages of her prayer journal, a small surprised smile.{CARDI}",
   "She turns a page back, reads, and a small smile appears."),
 C('x8', 'b21.0', F, f"{STYLE}{M} Evening: {ELENA} opens her front door to welcome {FRIENDS}, porch light glowing.{CARDI}",
   "Elena opens the door wider and smiles; Ruth steps forward to hug her; Grace smiles."),
 P('x9', 'b21.2+3.0', F, f"{STYLE}{M} At a kitchen table {ELENA} talks while Ruth from {FRIENDS} holds her hand, listening kindly.{CARDI}"),
 C('x10', 'b21.3', E, f"{STYLE}{M} A calm counselling room: {ELENA} sits on a sofa talking; a kind counsellor with a notepad listens, plants and a soft lamp.{CARDI}",
   "The counsellor nods and speaks gently; Elena listens and nods; small natural gestures."),
 P('x11', 'b21.4', [], f"{STYLE}{M} A phone resting on a kitchen table beside a mug and a small houseplant, warm evening lamp light; the phone screen is dark."),
 C('x12', 'b21.4+3.8', E, f"{STYLE}{M} Dusk on church steps: {ELENA} talks with a kind older pastor in a grey cardigan, who listens.{CARDI}",
   "The pastor nods and speaks gently; Elena listens; the evening light glows."),
 # RESOLUTION
 C('r1', 'b22.0', E, f"{STYLE}{M} Night: {ELENA} kneels at her bed in lamp light with an open Bible, praying, from a low side angle.{ROBE}",
   "She bows her head and her lips move softly in prayer; the lamp glows."),
 P('r2', 'b22.2', [], f"{STYLE}{M} An open Bible on a quilt beside a bedside lamp at night, a reading ribbon across the page; no readable text. Empty room or place: no people, no figures, no animals anywhere in the image."),
 C('r3', 'b22.4', E, f"{STYLE}{M} Close-up of {ELENA}'s face in warm lamp light, eyes closed, a quiet peace.{ROBE}",
   "She breathes out slowly and her face relaxes into peace."),
 P('r4', 'b22.5', [], f"{STYLE}{M} A phone resting face-down on a nightstand beside a lamp and a small wooden cross, night."),
 C('r5', 'b22.7', F, f"{STYLE}{M} Thursday evening: {ELENA} and {FRIENDS} sit around a kitchen table holding hands, heads bowed in prayer, warm pendant light.{CARDI}",
   "They hold hands and pray quietly; Ruth squeezes Elena's hand; the pendant light glows."),
 # ENDING
 C('z1', 'b23.0', E, f"{STYLE}{M} Dawn: {ELENA} stands on her front porch holding a coffee mug, looking down the quiet street, a gentle hope in her face.{CARDI}",
   "She sips her coffee and looks down the street as the sunrise brightens; a bird flies past."),
 P('z2', 'b23.2+2.0', [], f"{STYLE}{M} Sunrise over a quiet tree-lined suburban street, golden light, long shadows. Empty room or place: no people, no figures, no animals anywhere in the image."),
]
