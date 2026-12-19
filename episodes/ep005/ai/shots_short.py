"""ep005 Shorts (9:16). Each picture re-frames an approved long-form picture as a tall composition (edit endpoint with that
picture + the character sheet as references, $0.08), then a 5 s clip ($0.21): every Short shot moves (hook rule).
A shot given as R(...) re-uses an ep005 long-form clip centre-cropped to 9:16 (no cost)."""
from shots import STYLE, SOPHIE, LEADER, MOM, THOMAS, FATHER, SON, JESUS, R_S, R_A, R_J
V = STYLE.replace('Cinematic composition, 16:9, full-bleed,', 'Tall vertical 9:16 composition, full-bleed,')
RF = lambda extra: (f"{V} Re-frame the scene in the first reference picture as a tall vertical picture: same place, same lighting, "
                    f"same people and clothing, same painting style; main subject centred in the middle third, simple uncluttered "
                    f"top and bottom areas (room for on-screen text). {extra} The painting fills the whole tall frame edge to edge: extend the scene upward and downward (ceiling, sky, floor); no blank bands, no padding, no inset picture, no repeated panels.")
CALM = " Gentle, natural motion at normal speed; the camera stays steady with only a slight slow push-in. Faces and hands stay stable."
Q = lambda sid, t, src, refs, ip, cp: (sid, t, 'clip', [src if src.endswith('.png') else src + '.png'] + refs, RF(ip), cp + CALM)
R = lambda sid, t, lib: (sid, t, 'reuse:' + lib, [], '', None)
SHORT1 = [   # They called him "Doubting Thomas"
 Q('q1', 0.0, 'th2', [R_A], f"Close view of {THOMAS} by an oil lamp in the evening, arms folded, his face pained and stubborn.",
   "Thomas slowly shakes his head, his jaw tight; the lamp flame flickers."),
 Q('q2', 5.02, 'th1', [R_A], f"Evening in a lamp-lit upper room: {THOMAS} stands apart by an oil lamp, arms folded, sceptical; behind him several disciples talk excitedly.",
   "The disciples behind him gesture excitedly; Thomas slowly shakes his head; the lamp flickers."),
 Q('q3', 14.64, 'u2', [R_A, R_J], f"In the lamp-lit upper room, {JESUS}, in the foreground with his back to the camera, holds his open hands out toward {THOMAS}, who faces him, stunned. Exactly one Thomas and exactly one Jesus in the image; the other disciples stand far back. No wounds detailed.",
   "Jesus slowly holds out his open hands; Thomas stares, then his face softens; Jesus keeps his back to the camera."),
 Q('q4', 22.99, 'u5', [R_A], f"Close view of {THOMAS} kneeling in warm lamplight, looking up with tears of awe and joy, his hand on his heart.",
   "Thomas looks up in awe, his lips moving; his hand presses on his heart; the lamplight flickers."),
 R('q5', 30.21, 'u1'),
]
SHORT2 = [   # "I believe. Help my unbelief!"
 Q('k1', 0.0, 'f2', [R_A, R_J], f"{FATHER} kneels in the dust before {JESUS}, who stands in the foreground seen from behind; the father's hands are clasped, his face pleading; {SON} sits calmly beside him.",
   "The father pleads with his clasped hands; Jesus stays still with his back to the camera; dust drifts."),
 Q('k2', 4.08, 'f1', [R_A, R_J], f"A Galilean village square: {FATHER} walks forward with his arm around {SON}, who leans on him, weak but calm; a crowd at a distance.",
   "The father walks slowly forward with his arm around his son; dust drifts."),
 R('k2b', 9.12, 'f2'),   # long-form f2 centre-cropped: the father kneels and pleads (k2 walks, so it is never played backward)
 Q('k3', 12.4, 'f3', [R_A, R_J], f"{JESUS}, seen from behind over his shoulder, speaks to {FATHER}, who kneels and looks up at him, hopeful and afraid.",
   "The father looks up and listens, his lips trembling; Jesus stays still with his back to the camera."),
 Q('k4', 17.52, 'f4', [R_A], f"Close view of {FATHER} kneeling, crying out with tears in his eyes, one hand pressed to his chest.",
   "He cries out with his hand on his chest, tears running down; his shoulders shake."),
 Q('k5', 21.83, 'f6', [R_A, R_J], f"{FATHER} kneels and holds {SON} close in his arms; the boy is calm and resting; the father's face is full of relief; soft afternoon light.",
   "The father holds his son close and rocks gently; the boy rests his head on his father's shoulder."),
 R('k6', 28.71, 'y2'),
]
SHORT3 = [   # 3 things to do when you doubt your faith
 Q('g1', 0.0, 'p4', [R_S], f"Night in a cosy teenage bedroom: {SOPHIE} sits up on her bed against the headboard holding her glowing phone in her lap, looking up toward the dark window, uncertain. Framed from mid-chest up. No text on the screen.",
   "She slowly lifts her eyes from the phone toward the window and takes a slow breath; the string lights glow."),
 Q('g2', 4.04, 'y1', [R_S], f"Night in a cosy teenage bedroom: {SOPHIE} sits on the edge of her bed with her hands clasped, eyes open, praying honestly, soft lamp light. Framed from mid-chest up.",
   "Her lips move softly in prayer, eyes open; she glances up; the lamp glows."),
 Q('g3', 12.34, 'w1', [R_S], f"A busy, bright public café with other customers nearby: {SOPHIE} and {LEADER} sit across a small table by the front window with two mugs; Sophie talks, the leader listens kindly.",
   "Sophie talks and gestures a little; the leader nods; other customers move in the background; steam rises from the mugs."),
 Q('g4', 17.98, 'w4', [R_S], f"A bright clinic waiting room with a few other people waiting: {SOPHIE} sits beside {MOM}, who holds her hand; both calm.",
   "Mom gives Sophie's hand a gentle squeeze and smiles; others wait quietly."),
 Q('g5', 29.07, 'x2', [R_S], f"Afternoon at the kitchen table: {SOPHIE} reads an open Bible slowly with a pencil in her hand; only faint illegible marks, no readable text. Framed from mid-chest up.",
   "She reads slowly and turns a page; she writes a small note."),
]

# ---- Extra Shorts (draft, 2026-12-08): $0 re-cuts. Narration re-cut from existing sentences (tools/recut_narration.py);
# every shot re-uses an approved long-form clip/picture, re-framed 9:16 by VCROP (centre x, zoom, centre y of the crop).
# Shot ids are new, so each carries its source clip's QC trims and never-backward flags here (build_track.py reads X_*).
VCROP, X_CLIPMAX, X_CLIPSTART, X_CLIPFIRST, X_NOPP = {}, {}, {}, set(), set()
def RX(sid, t, lib, x=.5, z=1.0, y=.5, nopp=False, clipmax=None, first=False, clipstart=None):
    VCROP[sid] = (x, z, y)
    if clipstart: X_CLIPSTART[sid] = clipstart
    if nopp: X_NOPP.add(sid)
    if clipmax: X_CLIPMAX[sid] = clipmax
    if first: X_CLIPFIRST.add(sid)
    return (sid, t, 'reuse:' + lib, [], '', None)
SHORT4 = [   # Even John the Baptist sent Jesus a question (Matthew 11:3-11)
 RX('5a', 0.0, 'j1', x=.20),                         # John at the prison bars, speaking to his disciples
 RX('5b', 3.39, 'ps1', x=.43),                       # night window with a lamp (card: Matthew 11:3)
 RX('5c', 9.21, 'j1', x=.80),                        # the two disciples at the bars, listening ("for his disciples' sake")
 RX('5c2', 13.4, 'j2', x=.50),                       # still: John alone in the cell, looking up ("his own honest question")
 RX('5d', 16.3, 'j3', x=.69),                        # John's disciples before Jesus (his back/edge only; crop keeps his head out)
 RX('5e', 19.03, 'j4', x=.43, nopp=True),            # "the lame walk" (card: Matthew 11:5)
 RX('5f', 25.13, 'j5', x=.50, nopp=True),            # "as they left": the disciples walk away
 RX('5g', 29.8, 'ep002.h1', x=.43),                  # Jesus, seen from behind, speaks to the crowd (card: Matthew 11:11); library reuse, mirrored
 RX('5h', 33.91, 'e1', x=.45, nopp=True),            # a small lamp flame: "Is doubt a sin?"
]
SHORT5 = [   # Sophie's 2 a.m. question -> told her leader, her mom, reads John with friends (minor safeguards as in the long-form)
 RX('6a', 0.0, 'p1', x=.43, z=1.25, y=.25),          # bedroom at night, chest-up (ZOOM rule for p1)
 RX('6b', 5.0, 'p1', x=.62, clipstart=1.0),          # wider, same clip: Sophie types, her own hands, the moon in the window (QC: replaced p2, whose hands did not match her skin tone; starts at 1.0 s so the cut is not on a blink)
 RX('6c', 8.4, 'p4', x=.40, z=1.3, y=.2),           # lowers the phone and looks up, chest-up: "What if none of it is true? Is it a sin to even ask?"
 RX('6d', 13.37, 'r1', x=.62),                       # youth group: other teens on the couch, Sophie and the leader
 RX('6e', 17.6, 'r2', x=.40),                        # Sophie tells her youth leader (group in the room)
 RX('6f', 24.35, 'r3', x=.42),                       # still: Sophie and her mom hug in the kitchen
 RX('6g', 27.0, 'r4', x=.40),                        # a few of them read John together
 RX('6h', 31.54, 'r5', x=.45, z=1.3, y=.25, nopp=True),  # she prays with her Bible (card: Mark 9:24, shown only)
 RX('6i', 34.91, 'e2', x=.55),                       # a reed by the river at sunrise
]
