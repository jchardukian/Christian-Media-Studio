"""ep002 Shorts (9:16). Each picture re-frames an approved long-form picture as a tall composition (edit endpoint with that
picture + Maya's sheet as references, $0.08). Clips on 3 shots per Short; the rest drift. ('reuse:ID' = another Short shot.)"""
from shots import STYLE, MAYA, JESUS, R_MAYA, R_J
V = STYLE.replace('Cinematic composition, 16:9, full-bleed,', 'Tall vertical 9:16 composition, full-bleed,')
RF = lambda src, extra='': (f"{V} Re-frame the scene in the first reference picture as a tall vertical picture: same place, same lighting, "
                           f"same people and clothing, same painting style; main subject centred in the middle third, simple uncluttered "
                           f"top and bottom areas (room for on-screen text). {extra}")
S = lambda sid, t, kind, refs, ip, cp=None: (sid, t, kind, refs, ip, cp)
SHORT1 = [
 S('q1', 0.0, 'clip', ['h3.png', R_MAYA], RF('h3', f"{MAYA} lies awake in bed at night, eyes open, a plain round wall clock without numerals above her."),
   "She lies awake, blinking, then turns her head toward the clock; the clock's hands move slowly; moonlight. Calm, natural, normal speed."),
 S('q2', 5.4, 'still', ['h2.png'], RF('h2', "An hourglass with sand running beside a candle, close view.")),
 S('q3', 7.8, 'still', ['h4.png', R_MAYA], RF('h4', f"{MAYA} in teal scrubs leans exhausted against a hospital vending machine at night, eyes closed.")),
 S('q4', 10.5, 'clip', ['h1.png', R_J], RF('h1', f"{JESUS} seen from behind on a hillside, teaching a crowd who face the viewer; some smile in surprise."),
   "A breeze moves the grass and robes; people in the crowd smile and nod; slow gentle push-in. Calm, natural, normal speed."),
 S('q5', 15.6, 'still', ['b3.png'], RF('b3', "Sparrows perched on an old stone wall beside a Galilean field, warm light.")),
 S('q6', 19.0, 'still', ['f2.png'], RF('f2', "A single red wild anemone with dew, glowing in morning light, hills beyond.")),
 S('q7', 21.1, 'clip', ['a7.png', R_MAYA], RF('a7', f"{MAYA} stands at her apartment window as dawn breaks over the city."),
   "She breathes out slowly and her shoulders relax as the sunrise brightens; very slow push-in. Calm, natural, normal speed."),
 S('q8', 26.8, 'still', ['e1.png', R_MAYA], RF('e1', f"{MAYA} in teal scrubs walks out of hospital doors into a golden sunrise, a light smile.")),
]
SHORT2 = [
 S('k1', 0.0, 'clip', ['s1.png', R_MAYA], RF('s1', f"3 a.m.: {MAYA} sits up in bed and reaches to switch on the bedside lamp."),
   "She switches on the lamp and warm light fills the room; she sits up, rubbing her eyes. Calm, natural, normal speed."),
 S('k2', 5.0, 'still', ['m6.png', R_MAYA], RF('m6', f"{MAYA} sits on the edge of her bed in the dark, head in her hands.")),
 S('k3', 7.9, 'clip', ['s2.png'], RF('s2', "Close-up by lamplight: a hand writes a short list of illegible scribbles on the back of a long paper receipt on a nightstand. No readable letters."),
   "The hand writes a few lines of scribble, then draws a short line between items; lamp glow; still camera. Natural, normal speed."),
 S('k4', 13.3, 'still', ['r1.png'], RF('r1', "A receipt with a short handwritten list of illegible scribbles on a nightstand beside a lamp, night.")),
 S('k5', 16.7, 'still', ['s4.png', R_MAYA], RF('s4', f"{MAYA} kneels beside her bed at night praying, the receipt held between her folded hands.")),
 S('k6', 20.5, 'still', ['s6.png', R_MAYA], RF('s6', f"{MAYA} looks up from prayer with gentle relief, lamp light.")),
 S('k7', 24.3, 'clip', ['s7.png', R_MAYA], RF('s7', f"Morning sunlight: {MAYA} in teal scrubs makes coffee in her small kitchen."),
   "She pours coffee and takes a calm breath, steam rising, morning light; natural, normal speed."),
 S('k8', 29.5, 'still', ['s9.png', R_MAYA], RF('s9', f"{MAYA} in teal scrubs hands a cup of water to a smiling elderly patient in a hospital bed.")),
 S('k9', 31.3, 'still', ['n6.png', R_MAYA], RF('n6', f"{MAYA} sits on a sofa in a cosy counselling room talking; a counsellor with a notepad listens.")),
 S('k10', 35.6, 'reuse:q8', [], ''),
]

# Hook rule (owner, 2026-12-06): first 10 s animated, no still over 5 s after. Existing pictures become 5 s clips.
_CALM = " Gentle, natural motion at normal speed; the camera stays steady with only a slight slow push-in. Faces and hands stay stable."
MOTION = {
 'q2': "Sand pours steadily through the hourglass; the candle flame flickers." + _CALM,
 'q3': "She leans her head back against the vending machine, eyes closed, and breathes out slowly; the machine's light flickers." + _CALM,
 'q5': "The sparrows hop and turn their heads, one flutters its wings; grass sways in a light breeze." + _CALM,
 'k2': "She rubs her forehead with her hands and breathes out slowly, shoulders rising and falling; the curtain stirs." + _CALM,
 'k5': "She prays quietly, head bowed, the receipt held in her folded hands; lamp light flickers softly." + _CALM,
 'k9': "Maya talks and gestures gently; the counsellor nods and writes a note." + _CALM,
}
SHORT1 = [(s[0], s[1], 'clip', s[3], s[4], MOTION[s[0]]) if s[0] in MOTION else s for s in SHORT1]
SHORT2 = [(s[0], s[1], 'clip', s[3], s[4], MOTION[s[0]]) if s[0] in MOTION else s for s in SHORT2]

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
SHORT3 = [   # Worry asks you to live every day at once (Matthew 6:34)
 RX('3a', 0.0, 'p4', x=.28),                         # Maya on the balcony at night under the stars
 RX('3b', 5.56, 'w2', x=.56, nopp=True),             # travellers on a road at sunrise (card: Matthew 6:34)
 RX('3c', 10.6, 'w1', x=.48),                        # still: Jesus and the disciples on the road, from behind
 RX('3d', 13.0, 'w4', x=.50),                        # Maya, tired, on the landing with her bags
 RX('3e', 16.3, 'w3', x=.50, nopp=True, clipmax=3.3),  # carrying every bag up the stairs (QC trim: head leaves frame)
 RX('3f', 20.6, 'p5', x=.62, nopp=True, clipmax=3.5),  # one bag, one step at a time (QC trim: face drift)
 RX('3g', 23.68, 'r3', x=.48, clipmax=2.9),          # praying over her list (QC trim: breath vapour starts ~3.2 s)
 RX('3h', 29.17, 'r5', x=.52),                       # asleep at last
]
SHORT4 = [   # Worry assumes no one is paying attention (Matthew 6:26)
 RX('4a', 0.0, 'm2', x=.45),                         # Maya awake in bed
 RX('4b', 2.9, 'c1', x=.43),                         # Jesus, from behind, teaching the crowd
 RX('4c', 5.37, 'b1', x=.50, nopp=True),             # birds over the lake (card: Matthew 6:26)
 RX('4d', 10.4, 'b2', x=.46),                        # still: Jesus, from behind, points to the birds
 RX('4e', 14.0, 'c6', x=.50),                        # the listening crowd: "Aren't you of much more value than they?"
 RX('4f', 15.70, 'm5', x=.50, nopp=True),            # Maya walks a hospital corridor at night
 RX('4g', 20.6, 'b4', x=.45),                        # a sparrow searching for food among rocks
 RX('4h', 23.5, 'b6', x=.45),                        # still: Maya with coffee, sparrows on the sill
 RX('4i', 26.5, 'a5', x=.40, clipmax=2.3),           # Maya at peace at her table (QC trim: vapour)
 RX('4j', 28.98, 'f1', x=.62, nopp=True),            # a mother and child among the wildflowers
]
