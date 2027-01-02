"""ep002 shot list (~6 min, cost-cut: target $8-10 incl. Shorts). Times are seconds on build/narration_timings.json.
kind: 'still' = one image, smooth drift (<= ~5 s); 'still2' = one image shown wide, then a punch-in on the subject
(two framings, no extra cost; for 5-9 s holds); 'clip' = image then a 5 s Kling Standard clip (split around the clip
if the hold is long); 'reuse:ID' = a library asset from ep001 (generic, no recurring character), varied by mirror/crop."""

STYLE = ("Warm hand-painted 2D storybook illustration, gouache and soft watercolour texture, clean confident shapes, "
         "expressive but natural faces, gentle rim light, rich warm palette. Cinematic composition, 16:9, full-bleed, "
         "one single continuous painting, no borders, no panels. Not photorealistic, not 3D render. "
         "No text, no letters, no numbers, no logos, no captions anywhere in the image.")
ANCIENT = " First-century Galilee setting, historically plausible clothing and architecture, no modern objects."
MODERN = " Present-day American city setting."
MAYA = ("Maya (the woman in the reference sheet: same face, light-brown skin, dark-brown hair in a loose messy bun, "
        "late twenties; exactly one Maya in the image)")
SCRUBS, HOODIE = " She wears teal nurse scrubs.", " She wears a soft grey hoodie and leggings."
MOM = "Maya's mother (the older woman in the reference sheet: short greying curls, cardigan, warm eyes)"
JESUS = ("Jesus (from the reference sheet: long dark hair, cream robe, terracotta mantle), shown reverently from behind or "
         "at a distance with his face not visible")
R_MAYA, R_J = 'R_maya.png', 'R_peter_jesus.png'

REFS = {
 R_MAYA: (STYLE.replace('Cinematic composition, 16:9, full-bleed, one single continuous painting, no borders, no panels. ', '') +
          " Character reference sheet on a plain cream background, two present-day characters, each in front and "
          "three-quarter view, head-to-knee. (1) MAYA: the same young woman as in the attached picture (ignore its text): "
          "late twenties, light-brown skin, large dark-brown eyes, dark-brown hair in a loose messy bun; shown once in teal "
          "nurse scrubs and once in a soft grey hoodie and leggings. (2) MAYA'S MOTHER: about sixty, same skin tone, short "
          "greying curly hair, warm eyes, a burgundy cardigan over a cream blouse.", ['img/maya_thumb.jpg']),
}

S = lambda sid, t, kind, refs, ip, cp=None: (sid, t, kind, refs, ip, cp)
SHOTS = [
 # NIGHT 0-30.2
 S('m1', 0.0, 'clip', [R_MAYA], f"{STYLE}{MODERN} 3 a.m., a small apartment bedroom in deep blue moonlight. {MAYA} lies awake in bed on her side, eyes open, troubled; a phone glows on the nightstand.{SCRUBS} Medium-wide shot.",
   "She blinks slowly and shifts under the blanket, unable to sleep; the curtain stirs; slow gentle push-in. Calm, natural, normal speed."),
 S('m2', 6.0, 'still', [R_MAYA], f"{STYLE}{MODERN} Close-up of {MAYA} on her pillow at night, eyes open, staring at the ceiling, cool moonlight across her face, a worried crease in her brow."),
 S('m3', 10.5, 'still', [], f"{STYLE}{MODERN} Dim kitchen counter at night: an opened envelope and a folded bill beside keys and a hospital ID lanyard, lit by the blue glow of a microwave clock. No readable text."),
 S('m4', 14.5, 'still', [R_MAYA], f"{STYLE}{MODERN} Memory-toned warm scene: {MOM} sits in a hospital clinic waiting room holding an appointment card, trying to smile; {MAYA} beside her holds her hand.{HOODIE}"),
 S('m5', 18.5, 'still2', [R_MAYA], f"{STYLE}{MODERN} A quiet hospital corridor at night, soft fluorescent light. {MAYA} in teal scrubs walks away down the corridor, glancing back over her shoulder, uneasy. Wide shot.",
   "She walks slowly down the corridor and glances back over her shoulder; gentle camera follow. Calm, natural, normal speed."),
 S('m6', 23.8, 'still', [R_MAYA], f"{STYLE}{MODERN} {MAYA} sits on the edge of her bed in the dark, elbows on knees, head in her hands, moonlight from the window.{HOODIE}"),
 S('m7', 27.0, 'still', [], f"{STYLE}{MODERN} View from a dark apartment window over a sleeping city at 3 a.m.: deep navy sky, a few lit windows, a single streetlight."),
 # TITLE 30.2-37.5
 S('t0', 30.2, 'reuse:p6', [], ''),
 # LOOP 37.5-51.5
 S('l1', 37.5, 'clip', [R_MAYA], f"{STYLE}{MODERN} {MAYA} sits alone at a small kitchen table at night, hands around an untouched mug of tea, staring into space, a single pendant lamp.{HOODIE}",
   "Steam curls from the mug; she turns the mug slowly in her hands, lost in thought; very slow push-in. Calm, natural, normal speed."),
 S('l2', 43.0, 'still2', [R_MAYA], f"{STYLE}{MODERN} Top-down view of a living room at night: {MAYA} pacing on a round rug, a faint worn circular path in the rug around her, lamp light.{HOODIE}"),
 # CROWD 51.5-79.4
 S('c1', 51.5, 'clip', [R_J], f"{STYLE}{ANCIENT} A wide green hillside above the Sea of Galilee: a large crowd of ordinary men, women and children sit on the grass; {JESUS} stands at a distance teaching. Golden afternoon light.",
   "A soft breeze moves the grass and garments; people in the crowd shift and listen; slow gentle pan. Calm, natural, normal speed."),
 S('c2', 56.8, 'still', [], f"{STYLE}{ANCIENT} A first-century farmer stands in a dry, patchy barley field, worried, shading his eyes as he looks at a cloudless sky."),
 S('c3', 60.6, 'reuse:ep001.p2', [], f"{STYLE}{ANCIENT} A weathered fisherman mends torn nets beside an empty wooden boat on the shore of Galilee, early morning."),
 S('c5', 69.8, 'reuse:cr7', [], ''),
 S('c6', 73.8, 'still2', [], f"{STYLE}{ANCIENT} Close group of listeners in the crowd on the hillside, mixed ages, faces turned toward someone speaking off-frame, intent and hopeful; an old man holds a small coin pouch."),
 # BIRDS 79.4-108.7
 S('b1', 79.4, 'clip', [], f"{STYLE}{ANCIENT} A flock of small brown sparrows rises from a golden field above the Sea of Galilee at late afternoon, hills beyond.",
   "The sparrows lift off the field and wheel across the sky; grass sways; slow camera tilt up. Calm, natural, normal speed."),
 S('b2', 84.8, 'still', [R_J], f"{STYLE}{ANCIENT} {JESUS} seen from behind on the hillside, one arm raised pointing toward birds in the sky; the seated crowd beyond him looks up."),
 S('b3', 88.8, 'still2', [], f"{STYLE}{ANCIENT} Several sparrows perched on an old stone wall beside a field, close view, warm light."),
 S('b4', 94.8, 'still2', [], f"{STYLE}{ANCIENT} A single sparrow hops among stones and dry grass searching the ground for seeds, close low-angle view.",
   "The sparrow pecks and searches among the stones, finds a seed, then flutters away; natural bird movement, normal speed."),
 S('b6', 104.2, 'still', [R_MAYA], f"{STYLE}{MODERN} Dawn: {MAYA} in teal scrubs stands at a hospital break-room window holding a paper cup, watching a few sparrows on the ledge outside."),
 # LILIES 108.7-123.5
 S('f1', 108.7, 'clip', [], f"{STYLE}{ANCIENT} A Galilean hillside covered in red wild anemones and small wildflowers swaying in the wind, sunlit, the lake far below.",
   "The wildflowers sway gently in the breeze, petals catching the light; slow drifting camera. Calm, natural, normal speed."),
 S('f2', 114.0, 'still', [], f"{STYLE}{ANCIENT} Close-up of a single red wild anemone with dew on its petals, glowing in morning light, soft background."),
 S('f3', 118.0, 'still2', [], f"{STYLE}{ANCIENT} King Solomon in all his glory: a splendid ancient Israelite throne hall, a king seen from behind in rich purple-and-gold embroidered robes, gold everywhere, courtiers in the distance."),
 # MATH 123.5-148.1
 S('h1', 123.5, 'still', [R_J], f"{STYLE}{ANCIENT} {JESUS} seen from behind, teaching; in the crowd facing him a man and a woman break into small surprised smiles."),
 S('h2', 127.6, 'still', [], f"{STYLE} An hourglass with sand running, on a wooden table beside a candle in a dark room, close view."),
 S('h3', 132.3, 'still2', [R_MAYA], f"{STYLE}{MODERN} {MAYA} lies awake in bed in the dark, a plain round wall clock without numerals above the dresser, moonlight.{HOODIE}",
   "She turns over and stares at the ceiling; the clock's hands move slowly; moonlight shifts. Calm, natural, normal speed."),
 S('h4', 137.8, 'still', [R_MAYA], f"{STYLE}{MODERN} {MAYA} in teal scrubs, exhausted, leans against a hospital vending machine at night with her eyes closed."),
 S('h5', 141.6, 'still2', [R_MAYA], f"{STYLE}{MODERN} Sunrise through a bedroom window; {MAYA} sits up in bed still awake, tired, the night gone.{HOODIE}"),
 # NOT-LIST 148.1-187.2
 S('n1', 148.1, 'still', [R_MAYA], f"{STYLE}{MODERN} Morning: {MAYA} at her kitchen table writing in a paper planner with a pen, calm, coffee mug, sunlight.{HOODIE}"),
 S('n2', 152.4, 'still', [R_MAYA], f"{STYLE}{MODERN} {MAYA} hugs {MOM} warmly on a front porch, autumn afternoon.{HOODIE}"),
 S('n3', 156.4, 'still', [R_J], f"{STYLE}{ANCIENT} Seen from directly behind {JESUS}: only his back, long hair and terracotta mantle are visible, his face completely hidden, as he rests a reassuring hand on the shoulder of a worried fisherman who faces the viewer and looks up at him; Galilee shore, gentle evening light."),
 S('n4', 160.9, 'still2', [R_MAYA], f"{STYLE}{MODERN} {MAYA} in teal scrubs pauses on a hospital stairwell landing by a window, eyes closed, taking a slow breath, morning light."),
 S('n5', 167.3, 'still', [R_MAYA], f"{STYLE}{MODERN} A calm doctor's office: {MAYA} sits talking with a kind female doctor in a white coat, who listens.{HOODIE}"),
 S('n6', 171.6, 'still', [R_MAYA], f"{STYLE}{MODERN} A cosy counselling room: {MAYA} sits on a sofa speaking; a counsellor with a notepad listens attentively, plants and soft lamp.{HOODIE}"),
 S('n7', 176.2, 'still', [R_MAYA], f"{STYLE}{MODERN} {MAYA} sits in a quiet empty church pew talking with an older pastor in a cardigan, afternoon light through tall windows.{HOODIE}"),
 S('n8', 180.6, 'reuse:cr8x', [], ''),
 S('n9', 184.0, 'still', [R_MAYA], f"{STYLE}{MODERN} {MAYA} walks out of a building into bright daylight, shoulders lighter, a small hopeful look.{HOODIE}"),
 # FATHER 187.2-214.1
 S('p1', 187.2, 'reuse:cr11', [], ''),
 S('p2', 192.2, 'still', [], f"{STYLE}{ANCIENT} Ripening fields of golden grain on the hills of Galilee under a warm sun, a small village beyond. Landscape only: no people, no figures anywhere."),
 S('p3', 196.0, 'still', [], f"{STYLE}{ANCIENT} Still life: a simple wooden table with flatbread, a few grilled fish on a plate and a clay jug of water, warm window light. No people, no hands, no figures anywhere in the image."),
 S('p4', 200.3, 'still2', [R_MAYA], f"{STYLE}{MODERN} Night: {MAYA} on a small apartment balcony looks up at a sky full of stars, a blanket around her shoulders.",
   "She looks up at the stars and pulls the blanket closer; stars twinkle; very slow push-in. Calm, natural, normal speed."),
 S('p5', 205.6, 'still2', [R_MAYA], f"{STYLE}{MODERN} {MAYA} carries a paper grocery bag with a loaf of bread and fruit up her apartment steps, ordinary afternoon.{HOODIE}"),
 # TOMORROW 214.1-238.1
 S('w1', 214.1, 'still', [R_J], f"{STYLE}{ANCIENT} {JESUS} and a few disciples seen from behind, walking along a dirt road into the hills at dawn."),
 S('w2', 218.6, 'still2', [], f"{STYLE}{ANCIENT} A long dirt road winding over the Galilean hills toward the rising sun, morning mist."),
 S('w3', 225.9, 'still2', [R_MAYA], f"{STYLE}{MODERN} {MAYA} struggles up an apartment stairwell carrying two heavy overstuffed bags in each hand, straining.{HOODIE}",
   "She trudges up the stairs with the heavy bags, pausing to catch her breath; natural movement, normal speed."),
 S('w4', 231.2, 'still', [R_MAYA], f"{STYLE}{MODERN} {MAYA} sets down a pile of heavy bags on a landing and stands upright with relief, holding just one small bag.{HOODIE}"),
 S('w5', 234.6, 'still', [R_MAYA], f"{STYLE}{MODERN} {MAYA} walks lightly along a tree-lined sidewalk in morning sun, carrying one small tote bag.{HOODIE}"),
 # PAUL 238.1-272.2
 S('a1', 238.1, 'reuse:h1', [], ''),
 S('a2', 243.2, 'still', [], f"{STYLE}{ANCIENT} A Roman prison room with rough stone walls, a single beam of light from a small high window, iron chains on the wall, a scroll and an oil lamp on a bench. No people."),
 S('a3', 247.6, 'still2', [], f"{STYLE}{ANCIENT} A Roman soldier stands guard by a heavy wooden door in a torch-lit stone corridor at night."),
 S('a5', 257.2, 'clip', [R_MAYA], f"{STYLE}{MODERN} {MAYA} prays at her kitchen table at night, eyes closed, hands folded, a lamp glowing, a mug beside her.{HOODIE}",
   "She breathes slowly with her eyes closed in prayer; the lamp light flickers softly; very slow push-in. Calm, natural, normal speed."),
 S('a6', 262.6, 'still', [R_MAYA], f"{STYLE}{MODERN} Close-up of {MAYA}'s face, eyes closed, a tear on her cheek, but calm, warm lamp light."),
 S('a7', 266.8, 'still', [R_MAYA], f"{STYLE}{MODERN} {MAYA} stands at her apartment window as the first light of dawn appears over the city.{HOODIE}"),
 # STEPS 272.2-316.7
 S('s1', 272.2, 'still2', [R_MAYA], f"{STYLE}{MODERN} 3 a.m.: {MAYA} sits up in bed and switches on the bedside lamp, warm light against the blue room.{HOODIE}"),
 S('s2', 279.4, 'clip', [], f"{STYLE}{MODERN} Close-up by lamplight: a woman's hand writes a short list with a pen on the back of a long paper store receipt on a nightstand; only illegible scribbles, no readable letters.",
   "The hand writes a few lines of scribble, then draws a short line between items; lamp glow; still camera. Natural, normal speed."),
 S('s4', 288.0, 'still', [R_MAYA], f"{STYLE}{MODERN} {MAYA} kneels beside her bed at night, praying, the receipt list held between her folded hands.{HOODIE}"),
 S('s5', 292.4, 'still', [], f"{STYLE}{MODERN} Close-up of folded praying hands holding a small paper receipt, soft lamp light."),
 S('s6', 296.6, 'still2', [R_MAYA], f"{STYLE}{MODERN} {MAYA} looks up from prayer with gentle relief, lamp light, the room calm.{HOODIE}"),
 S('s7', 305.2, 'still', [R_MAYA], f"{STYLE}{MODERN} Morning sunlight: {MAYA} makes coffee in her small kitchen, a little rested.{SCRUBS}"),
 S('s8', 309.2, 'clip', [R_MAYA], f"{STYLE}{MODERN} {MAYA} in teal scrubs at a hospital nurses' station starts her shift, clipping on her ID badge, steady and focused, daylight.",
   "She clips on her badge and picks up a chart, ready to work; colleagues move in the background; calm, natural, normal speed."),
 S('s9', 314.0, 'still', [R_MAYA], f"{STYLE}{MODERN} {MAYA} in teal scrubs hands a cup of water to an elderly patient sitting up in a hospital bed, who smiles."),
 # RESOLUTION 316.7-341.2
 S('r1', 316.7, 'still', [], f"{STYLE}{MODERN} A paper receipt with a short handwritten list of illegible scribbles lies on a nightstand beside a lamp and a phone, night."),
 S('r2', 320.6, 'still', [R_MAYA], f"{STYLE}{MODERN} At a hospital nurses' station {MAYA} in teal scrubs talks with an older charge nurse who nods and points to a chart, daytime."),
 S('r3', 324.6, 'still', [R_MAYA], f"{STYLE}{MODERN} {MAYA} sits cross-legged on her bed at night praying over the receipt list, lamp on, peaceful.{HOODIE}"),
 S('r4', 328.6, 'still', [R_MAYA], f"{STYLE}{MODERN} {MAYA} on the phone in her kitchen, smiling with relief, afternoon light.{HOODIE}"),
 S('r5', 332.6, 'clip', [R_MAYA], f"{STYLE}{MODERN} {MAYA} asleep peacefully in bed, moonlight, the receipt on the nightstand beside the lamp.{HOODIE}",
   "She sleeps peacefully, breathing slowly; the curtain stirs; moonlight shifts softly; very slow pull-back. Calm, natural, normal speed."),
 # ENDING 341.2-354.8
 S('e1', 341.2, 'clip', [R_MAYA], f"{STYLE}{MODERN} {MAYA} in teal scrubs walks out of the hospital doors into a golden sunrise, a light smile.",
   "She walks out into the sunrise, breathing in the morning air; gentle camera follow. Calm, natural, normal speed."),
 S('e3', 350.6, 'still', [], f"{STYLE}{ANCIENT} Wild red anemones on a Galilean hillside in warm sunlight, the lake beyond."),
]

# Hook rule (owner, 2026-12-06): first 10 s animated, no still over 5 s after. These stills become 5 s Kling clips made
# from the existing pictures (no new images); clips longer than the shot hold are played forward then backward (build_track).
CALM = " Gentle, natural motion at normal speed; the camera stays steady with only a slight slow push-in. Faces and hands stay stable."
MOTION = {
 'm2': "She blinks slowly, her eyes move toward the window and back; a slow worried breath; moonlight shifts softly." + CALM,
 'm3': "The microwave clock glow flickers faintly; the lanyard sways very slightly; shadows shift as a car's headlights pass outside." + CALM,
 'm5': "She keeps walking slowly away down the corridor; a fluorescent light flickers once." + CALM,
 'm6': "She rubs her forehead with her hands and lets out a long breath, shoulders rising and falling; the curtain stirs." + CALM,
 'l2': "She paces slowly in a circle around the rug; lamp light steady; seen from above." + CALM,
 'c6': "The listeners lean in slightly, a breeze moves their hair and garments, the old man tightens his grip on the pouch." + CALM,
 'b3': "The sparrows hop and turn their heads, one flutters its wings; grass sways in a light breeze." + CALM,
 'b4': "The sparrow hops forward and pecks at the ground, finds a seed; dry grass sways." + CALM,
 'f3': "Torchlight flickers across the gold, the king's embroidered robe catches the light; the king stays facing away; courtiers move quietly." + CALM,
 'h1': "Jesus keeps facing away from the camera and gestures gently as he speaks; the man and woman's smiles grow; grass sways." + CALM,
 'h3': "She turns her head on the pillow toward the clock; the curtain moves slightly in moonlight." + CALM,
 'h5': "Sunlight slowly brightens through the window; she rubs her eyes and sighs." + CALM,
 'n2': "They hold the hug and sway slightly; autumn leaves drift down past the porch." + CALM,
 'n4': "She takes a slow deep breath, shoulders rising and falling, eyes closed; morning light brightens a little." + CALM,
 'n5': "The doctor nods and speaks kindly; Maya listens and nods; small natural hand gestures." + CALM,
 'n7': "The pastor speaks gently and gestures with one hand; Maya listens and nods slowly; dust motes drift in the window light." + CALM,
 'n9': "She steps forward out of the doorway into the light, lifts her face slightly and breathes in." + CALM,
 'p3': "Steam rises gently from the grilled fish; window light flickers softly over the bread; nothing else moves; no people appear." + CALM,
 'p4': "Stars twinkle; a light breeze moves her hair and the blanket; she pulls the blanket a little closer." + CALM,
 'p5': "She keeps climbing the steps at an easy pace with the grocery bag." + CALM,
 'w2': "Morning mist drifts slowly over the hills, the sun rises a little higher, grass sways along the road." + CALM,
 'w3': "She heaves the heavy bags up one more step, straining, breathing hard." + CALM,
 'w4': "She straightens up and rolls her shoulders with relief, breathing out." + CALM,
 'a3': "The torch flame flickers and throws moving light on the stone; the soldier shifts his weight and stays on guard." + CALM,
 'a7': "Dawn light slowly spreads over the city and across her face; she breathes out calmly." + CALM,
 's1': "She reaches over and switches on the lamp; warm light fills the room." + CALM,
 's5': "The hands tighten gently around the receipt in prayer; lamp light flickers softly." + CALM,
 's6': "She slowly lifts her head from prayer and her face relaxes into gentle relief." + CALM,
 's9': "She hands over the cup of water; the patient takes it and smiles warmly." + CALM,
 'r2': "The charge nurse nods and taps the chart; Maya listens and nods; staff walk past softly in the background." + CALM,
 'r3': "She prays quietly, lips moving slightly, then breathes out peacefully; the lamp glows." + CALM,
}
SHOTS = [(s[0], s[1], 'clip', s[3], s[4], MOTION[s[0]]) if s[0] in MOTION else s for s in SHOTS]
