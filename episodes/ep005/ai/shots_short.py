"""ep005 Shorts (9:16). Each picture re-frames an approved long-form picture as a tall composition (edit endpoint with that
picture + the character sheet as references, $0.08), then a 5 s Kling clip ($0.21): every Short shot moves (hook rule).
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
