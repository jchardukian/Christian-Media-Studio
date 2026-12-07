"""ep005 shot list (Is Doubt a Sin?, ~6 min). Times are seconds on build/narration_timings.json.
kind: 'still' = one image, smooth drift (<= 5 s); 'clip' = image then a 5 s Kling Standard clip;
'reuse:ep00N.ID' = an ep003/ep004 generic picture/clip (library rules: generic only, at most 6, each varied);
'reuse:ID' = an ep005 shot shown again (callbacks). Hook rule: first 10 s all clips; no still run > 5 s.
Minor-character safeguards (approval doc): Sophie (about 16) is always fully dressed in her mustard hoodie, framed from
mid-chest up in her bedroom; no one-to-one private scene with an adult; adult/teen scenes are public with other people
visible, or with her mom; no tears, no self-harm imagery, no readable phone text (the typed question is code-drawn).
Jesus only from behind or at a distance. Thomas is never shown touching the wounds. The boy: no convulsions, only the plea
and the calm after."""

STYLE = ("Warm hand-painted 2D storybook illustration, gouache and soft watercolour texture, clean confident shapes, "
         "expressive but natural faces, gentle rim light, rich warm palette. Cinematic composition, 16:9, full-bleed, "
         "one single continuous painting, no borders, no panels. Not photorealistic, not 3D render. "
         "No text, no letters, no numbers, no logos, no captions anywhere in the image.")
ANCIENT = " First-century Judea and Galilee setting, historically plausible clothing and architecture, no modern objects."
MODERN = " Present-day American suburban setting in winter."
SOPHIE = ("Sophie (the teenage girl in the reference sheet: about sixteen, East Asian, long straight black hair, soft round "
          "face; exactly one Sophie in the image), fully dressed in her loose mustard-yellow hooded sweatshirt")
LEADER = ("the youth leader (from the reference sheet: a woman in her mid-thirties, warm brown skin, dark curly hair tied "
          "back, teal cardigan over a white top)")
MOM = ("Sophie's mom (from the reference sheet: mid-forties, East Asian, shoulder-length black hair, camel coat or "
       "oatmeal sweater)")
THOMAS = ("Thomas (from the reference sheet: a lean man about thirty, short dark beard, dark wavy hair, rust-red tunic "
          "and a grey-blue mantle; exactly one Thomas in the image)")
FATHER = ("the father (from the reference sheet: a Galilean man in his forties, greying beard, brown head-cloth, faded "
          "blue tunic)")
SON = "his son (from the reference sheet: about ten, short curly dark hair, plain cream tunic)"
JOHN = ("John the Baptist (from the reference sheet: gaunt, long wild dark hair and beard, rough camel-hair garment with a "
        "leather belt)")
JESUS = ("Jesus (from the reference sheet: long dark hair, cream robe, terracotta mantle), shown reverently from behind or "
         "at a distance with his face not visible")
BEDROOM = (" Night in a cosy teenage bedroom: string lights, a bookshelf, a plant, a window with a crescent moon; she sits "
           "up on her bed against the headboard, fully dressed, framed from mid-chest up.")
R_S, R_A, R_J = 'R_sophie.png', 'R_ancient.png', 'R_jesus.png'   # R_jesus.png = ep004's R_peter_jesus sheet (character class)
SHEET = STYLE.replace('Cinematic composition, 16:9, full-bleed, one single continuous painting, no borders, no panels. ', '')
REFS = {
 R_S: (SHEET + " Character reference sheet on a plain cream background, present-day characters, head-to-waist, front and "
       "three-quarter views, everyone fully and modestly dressed. (1) SOPHIE: the teenage girl in the reference picture, "
       "about sixteen, East Asian, long straight black hair, soft round face, loose mustard-yellow hooded sweatshirt and "
       "dark jeans; shown twice. (2) the YOUTH LEADER: a woman in her mid-thirties, warm brown skin, dark curly hair tied "
       "back, teal cardigan over a white top, kind smile. (3) SOPHIE'S MOM: mid-forties, East Asian, shoulder-length black "
       "hair, oatmeal sweater, gentle face.", ['R_sophie_src.png']),
 R_A: (SHEET + " Character reference sheet on a plain cream background, first-century Galilee, full figure, front and "
       "three-quarter views. (1) THOMAS: a lean man about thirty, short dark beard, dark wavy hair, rust-red tunic and a "
       "grey-blue mantle. (2) a FATHER in his forties, greying beard, brown head-cloth, faded blue tunic, standing with his "
       "SON, about ten, short curly dark hair, plain cream tunic. (3) JOHN THE BAPTIST: gaunt, long wild dark hair and "
       "beard, rough camel-hair garment with a leather belt. Same painting style as the reference picture.", ['R_jesus.png']),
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
S_, A_, AJ = [R_S], [R_A], [R_A, R_J]
M = MODERN; A = ANCIENT
SHOTS = [
 # PHONE (hook: all clips for the first 10 s)
 C('p1', 0.0, S_, f"{STYLE}{M}{BEDROOM} {SOPHIE} holds her phone in both hands, its blank glowing screen lighting her worried face from below; she is typing. No text on the screen. Medium close shot.",
   "Her thumbs type slowly on the phone; she pauses and presses her lips together; the screen glow flickers softly on her face."),
 C('p2', 'b01.1+2.3', S_, f"{STYLE}{M} Night, close view of hands only: the hands of {SOPHIE} hold a phone in the dark, the mustard hoodie sleeves and the front of the hoodie visible; her face and head are completely out of the frame (the frame shows only from her collarbone down to her lap), the phone screen a plain soft glow with nothing on it; a quilt and string lights softly out of focus behind.",
   "Her thumbs hover and tap slowly on the glowing screen, then stop; the string lights twinkle softly."),
 P('p3', 'b01.3', S_, f"{STYLE}{M} Warm memory, Sunday morning: {SOPHIE} sings into a microphone with the church youth band on a small church stage, a teen boy with an acoustic guitar and a teen girl at a keyboard beside her, warm stage lights, a few people in the pews."),
 C('p4', 'b02.0-0.2', S_, f"{STYLE}{M}{BEDROOM} {SOPHIE} lowers the glowing phone to her lap and looks up toward the dark window, uncertain and thoughtful, not crying.",
   "She slowly lowers the phone and lifts her eyes to the window, then takes a slow breath; moonlight and string lights glow."),
 # TITLE
 R('t1', 'b03.0-0.45', 'ep003.s3'),
 # THOMAS
 C('th1', 'b04.0-0.45', A_, f"{STYLE}{A} Evening in a lamp-lit upper room in Jerusalem: in the background several disciples talk excitedly to {THOMAS}, one pointing toward the door with joy; in the foreground Thomas stands apart by an oil lamp, arms folded, sceptical.",
   "The disciples gesture excitedly; Thomas slowly shakes his head, his arms still folded; the lamp flame flickers."),
 C('th2', 'b04.1-0.1', A_, f"{STYLE}{A} Close view of {THOMAS} by an oil lamp in the evening, arms folded, speaking firmly, his face pained and stubborn; behind him only a plain stone wall and two bearded disciples in head-cloths, soft and dim. Nobody else in the image wears a cream robe or a terracotta mantle.",
   "Thomas speaks firmly and shakes his head once; his jaw tightens; the lamp flame flickers."),
 # UPPER ROOM
 C('u1', 'b05.0-0.45', A_, f"{STYLE}{A} Night, eight days later: the disciples sit inside a lamp-lit upper room with the wooden door shut and barred; {THOMAS} sits among them on a low bench, quiet.",
   "The lamp flames flicker; the disciples talk quietly; Thomas looks down at his hands."),
 C('u2', 'b05.1', AJ, f"{STYLE}{A} In an upper room lit only by small clay oil lamps (no lampstands, no menorah), {JESUS}, standing in the foreground with his back to the camera, holds his open hands out toward {THOMAS}, who faces him, stunned, the other disciples behind Thomas. No wounds detailed, no blood.",
   "Jesus slowly holds out his open hands; Thomas stares, frozen, then his face softens; the lamps flicker."),
 C('u3', 'b05.3-0.1', AJ, f"{STYLE}{A} In the lamp-lit upper room, {THOMAS} sinks down onto his knees before {JESUS}, who stands in the foreground with his back fully to the camera: only the back of his head and his long hair are visible, his face turned completely away and not visible at all, not even in profile; Thomas does not touch him. Exactly one Jesus and exactly one Thomas in the image; the other disciples sit along the back wall.",
   "Thomas, kneeling, lifts his clasped hands slightly and gazes up in awe; Jesus stays completely still with his back to the camera."),
 C('u5', 'b06.2', A_, f"{STYLE}{A} Close view of {THOMAS} kneeling in warm lamplight, looking up with tears of awe and joy, his hand on his heart.",
   "Thomas looks up in awe, his lips moving; a tear runs down his cheek; his hand presses on his heart."),
 P('u6', 'b06.4', AJ, f"{STYLE}{A} Warm lamplight: {JESUS}, seen from behind at a distance, stands among the gathered disciples in the upper room; {THOMAS} kneels near him; a window shows the night sky over Jerusalem."),
 # FATHER
 C('f1', 'b07.0-0.45', AJ, f"{STYLE}{A} Day in a Galilean village square, a crowd at a distance: {FATHER} walks toward the camera with his arm around {SON}, who leans on him, weak and pale but calm, both hopeful. Jesus is not in this image; no halos.",
   "The father walks forward slowly, his arm around his son; dust drifts; the crowd turns to look."),
 C('f2', 'b07.1+4.3', AJ, f"{STYLE}{A} {FATHER} kneels in the dust before {JESUS}, who stands in the foreground seen from behind; the father's hands are clasped, his face pleading; {SON} sits calmly beside him; a crowd at a distance.",
   "The father pleads, his clasped hands shaking slightly; Jesus stays still with his back to the camera; dust drifts."),
 P('f3', 'b07.2', AJ, f"{STYLE}{A} {JESUS}, seen from behind over his shoulder, speaks to {FATHER}, who kneels and looks up at him, listening, hopeful and afraid."),
 C('f4', 'b07.3-0.5', A_, f"{STYLE}{A} Close view of {FATHER} kneeling, crying out with tears in his eyes, one hand pressed to his chest, the other reaching out, desperate but hoping.",
   "He cries out with his hand on his chest, tears running down; his outstretched hand trembles."),
 P('f5', 'b08.0', [], f"{STYLE}{A} Wide view of a dusty village square: a crowd of onlookers and a few robed scribes arguing with one another, shaking their heads, sceptical. Small figures, no main character."),
 C('f6', 'b08.1', AJ, f"{STYLE}{A} {FATHER} kneels and holds {SON} close in his arms; the boy is calm and resting, eyes open, and the father's face is full of relief; {JESUS} stands nearby seen from behind; soft afternoon light.",
   "The father holds his son close and rocks gently, smiling through tears; the boy rests his head on his father's shoulder."),
 # PRISON
 C('j1', 'b09.0-0.45', A_, f"{STYLE}{A} A stone prison cell with a shaft of light from a small high window: {JOHN} stands at an iron-barred door speaking earnestly to two of his disciples outside the bars, who listen closely.",
   "John speaks earnestly through the bars; the two disciples nod slowly; dust floats in the shaft of light."),
 P('j2', 'b10.0-0.2', A_, f"{STYLE}{A} Close view of {JOHN} sitting on the floor of his stone prison cell, looking up at a beam of light from the small high window, thoughtful."),
 C('j3', 'b10.1', AJ, f"{STYLE}{A} A sunny Galilean hillside: {JESUS}, seen from behind, speaks to two travel-worn men (John's disciples) with walking staffs, who listen; a crowd sits on the grass beyond.",
   "Jesus gestures gently toward the crowd; the two men listen and look where he points; grass sways."),
 C('j4', 'b10.3', [], f"{STYLE}{A} In a sunny Galilean village street, a man who was lame lets his wooden crutch fall and takes his first steps, laughing; villagers around him lift their hands in amazement.",
   "The man takes slow steady steps forward, laughing with joy; the villagers raise their hands in amazement."),
 C('j5', 'b10.4', [], f"{STYLE}{A} Golden late afternoon: two travel-worn men with walking staffs walk away down a dusty road between olive trees, seen from behind, toward distant hills.",
   "The two men walk slowly away down the road; their cloaks stir in the breeze; olive leaves move."),
 # PSALM
 C('ps1', 'b11.0-0.45', [], f"{STYLE} Night: a single small clay oil lamp burns on a stone windowsill, a dark starry sky beyond the window. No people, no figures anywhere in the image.",
   "The small flame flickers softly in a light draught; the stars twinkle faintly."),
 R('ps2', 'b11.4-0.3', 'ep004.r3'),
 # NOT-LIST (doubt vs unbelief)
 C('n1', 'b12.0-0.45', S_, f"{STYLE}{M} Night: {SOPHIE} sits at her bedroom desk under a desk lamp with an open Bible, her chin on her hand, thinking. Framed from mid-chest up. No readable text.",
   "She taps her pencil slowly against the page and tilts her head, thinking; the lamp glows."),
 C('n2', 'b12.2-0.3', [], f"{STYLE} A single large wave rising on a grey windswept sea under heavy clouds, wind tearing spray from its crest. No people, no boats.",
   "The wave rises and rolls forward, tossed by the wind; the clouds drift; natural ocean motion."),
 P('n3', 'b12.3', [], f"{STYLE}{A} A first-century traveller in a brown cloak stands where a dusty road splits in two, looking one way and then the other, undecided, seen from the side at a distance, evening light."),
 C('n4', 'b12.4', S_, f"{STYLE}{M} Night: {SOPHIE} at her bedroom desk writes small questions in pencil in the margin of an open Bible, thoughtful; only faint illegible marks, no readable text. Framed from mid-chest up.",
   "She writes slowly in the margin, stops, and looks up thoughtfully; the desk lamp glows."),
 P('n5', 'b13.0-0.2', [], f"{STYLE} One wide landscape at golden hour with three churches on gentle hills: an old stone cathedral with a tall spire, an Orthodox church with small onion domes, and a white wooden chapel; tiny far-away people walking toward them."),
 C('n6', 'b13.0+4.6', [], f"{STYLE} Inside a quiet church in the evening: rows of small candles flickering on a stand, warm light on empty wooden pews. No people, no figures anywhere in the image.",
   "The candle flames flicker gently; the warm light shimmers on the pews."),
 C('n7', 'b13.3-0.3', S_, f"{STYLE}{M} Night: {SOPHIE} at her desk looks up from her Bible toward the window, her face easing into a small calm. Framed from mid-chest up.",
   "She lifts her eyes from the page and breathes out slowly; her shoulders relax a little; the lamp glows."),
 # STEPS
 R('s1', 'b14.0-0.45', 'ep004.w7'),
 # STEP 1
 C('y1', 'b15.0-0.45', S_, f"{STYLE}{M}{BEDROOM} {SOPHIE} sits on the edge of her bed with her hands clasped in her lap, eyes open, praying honestly, soft lamp light.",
   "Her lips move softly in prayer, eyes open; she glances up and back down; the lamp glows."),
 C('y2', 'b15.3', S_, f"{STYLE}{M} Close view of {SOPHIE} in her lamp-lit bedroom at night, eyes open and looking upward, quietly speaking a short honest prayer. Framed from mid-chest up.",
   "Her lips move softly; she blinks slowly and takes a calm breath; the lamp light glows."),
 # STEP 2
 C('w1', 'b16.0-0.45', S_, f"{STYLE}{M} Saturday afternoon in a busy, bright public café with other customers at nearby tables and a barista at the counter: {SOPHIE} and {LEADER} sit across a small table by the big front window with two mugs; Sophie talks, the leader listens kindly.",
   "Sophie talks and gestures a little; the leader nods and listens; other customers chat in the background; steam rises from the mugs."),
 P('w2', 'b16.3', S_, f"{STYLE}{M} Wide view of the busy public café: {SOPHIE} and {LEADER} at a table by the front window, an open book on the table between them, other customers at nearby tables, warm light."),
 C('w3', 'b16.3+3.4', S_, f"{STYLE}{M} In the busy public café, {LEADER} smiles and turns an open book on the table toward {SOPHIE}, who leans in to read; other customers in the background.",
   "The leader turns the book toward Sophie and points to a line; Sophie leans in and nods; people move in the background."),
 C('w4', 'b17.0-0.45', S_, f"{STYLE}{M} A bright clinic waiting room with a few other people waiting: {SOPHIE} sits beside {MOM}, who holds her hand; both calm.",
   "Mom gives Sophie's hand a gentle squeeze and smiles; Sophie smiles a little back; others wait quietly."),
 C('w5', 'b17.1', S_, f"{STYLE}{M} Evening in a warm family living room: {SOPHIE} sits on the couch talking to {MOM}, who listens closely beside her, a lamp glowing.",
   "Sophie talks quietly; her mom listens, nods and rests a hand on her shoulder; the lamp glows."),
 C('w6', 'b17.3', [], f"{STYLE}{M} Dawn breaking over a quiet snowy suburban street, warm golden light growing across the houses and trees. No people, no figures anywhere in the image.",
   "The golden light slowly grows across the street; a little snow drifts down."),
 # STEP 3
 R('x1', 'b18.0-0.45', 'ep003.t1'),
 C('x2', 'b18.3', S_, f"{STYLE}{M} Afternoon at the kitchen table: {SOPHIE} reads an open Bible slowly, a pencil in her hand and a mug beside her, a small notebook of questions; only faint illegible marks, no readable text. Framed from mid-chest up.",
   "She reads slowly, then writes a small note; she turns a page."),
 R('x3', 'b18.4', 'u1'),
 C('x4', 'b18.6-0.3', S_, f"{STYLE}{M} Sunday morning: people walk up the steps and through the open wooden doors of a small brick church, snow on the ground; {SOPHIE} and {MOM} walk in among them, seen from behind.",
   "People walk slowly up the steps and in through the doors; light snow falls."),
 # RESOLUTION
 C('r1', 'b19.0-0.45', S_, f"{STYLE}{M} A church youth room on a weeknight, bright and busy, plain painted walls with no posters and no signs: in the foreground {SOPHIE} talks with {LEADER} by a table; behind them four other teenagers (a red-haired boy, a Black boy, a blonde girl and a boy with glasses) play a board game and laugh on a couch.",
   "Sophie talks and the leader listens and nods; the teens behind them laugh and move game pieces."),
 C('r2', 'b19.2', S_, f"{STYLE}{M} In the bright church youth room, {LEADER} smiles warmly and nods, saying she has had questions too; {SOPHIE} listens; other teenagers soft in the background.",
   "The leader smiles and nods and gestures to her own heart; Sophie's face eases; teens move in the background."),
 P('r3', 'b19.4', S_, f"{STYLE}{M} Evening in the family kitchen: {SOPHIE} hugs {MOM}, both smiling, warm lamp light."),
 C('r4', 'b19.5', S_, f"{STYLE}{M} After church on Sunday, a church fellowship hall with plain walls and no signs or notice boards: {SOPHIE}, three other teenagers (a red-haired boy, a Black boy and a blonde girl, none of them looking like Sophie) and {LEADER} sit around a table reading open Bibles together; in the background {MOM} chats with two other parents by a coffee urn. Exactly one Sophie in the image.",
   "The group reads and one teen points to a line; they smile; the parents talk in the background."),
 C('r5', 'b19.6', S_, f"{STYLE}{M}{BEDROOM} {SOPHIE} closes an open Bible on her lap and bows her head to pray, eyes closed, calm and peaceful, lamp light.",
   "She gently closes the Bible and bows her head; her face is calm; the string lights glow."),
 # ENDING
 C('e1', 'b20.0-0.45', [], f"{STYLE} A small clay oil lamp on a rough wooden table in a dark room, its tiny flame burning low and flickering. No people, no figures anywhere in the image.",
   "The tiny flame flickers and almost fades, then slowly grows steady and bright, warming the room."),
 C('e2', 'b20.1', [], f"{STYLE} A single green reed by a quiet riverbank at dawn, its stem bent but unbroken, swaying in a gentle breeze; soft golden light. No people.",
   "The bent reed sways gently in the breeze; the water ripples softly; the light warms."),
 R('e3', 'b20.3', 'u5'), R('e4', 'b20.4', 'f4'), R('e5', 'b20.5', 'ps1'),
 C('e6', 'b20.6-0.3', S_, f"{STYLE}{M} Early morning: {SOPHIE} opens the curtains of her bedroom window and morning light pours in over a snowy street; she looks out with a gentle hope. Framed from mid-chest up.",
   "She draws the curtains open and the warm light spreads over her face; she breathes in slowly."),
]
