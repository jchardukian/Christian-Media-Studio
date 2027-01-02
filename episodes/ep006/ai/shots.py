"""ep006 picture plan ("3 Men in the Bible Who NEVER Died?"). $0: owned assets only.

Each shot runs from its time to the next shot's time (seconds on build/narration_timings.json).
kinds:
  ('v', ID, opts)  vertical clip episodes/verse/ai/clip/ID.mp4 (716x1284) centred over a blurred, darkened copy of itself
  ('p', SS, opts)  the p000 pillars master (deliverables/review/videos/pillars_p000_v2.mp4) from SS seconds, its header
                   cropped off, centred over a blurred copy (the same treatment)
  ('k', PATH, opts) a still picture (portrait) over a blurred copy, with a slow Ken Burns move; kept <= 5 s (owner rule)
  ('x', None, {})  under an opaque code-drawn graphic of the overlay (ai/overlay.js): plain dark frame
opts: m = mirror, ss = start in the clip, pp = ping-pong allowed (static subjects only: faces, fire, people standing)
Clip content map (verse/*.json shots): r1 Elijah close-up; r2 Carmel altar fire + Elijah; r3 Elijah walking, wilderness;
r8 Elijah from behind, walking into sunrise; t2 Elisha by the Jordan; t3 company of prophets at the Jordan; t5 four
prophets standing; t6 Elisha at the river; x1/x2/x5/x6 Moses at Horeb; x7 Moses and Aaron (10 s); m1 Jesus walking with
disciples; w2 a scribe reading a scroll; w4 travellers in the desert at night; w6 a hill town at dusk (Salem stand-in);
g5 an old shepherd walking the hills at dawn; n2 night hillside; j1 men on a ridge at dawn; j2 men walking a dry path.
"""
import json, pathlib
B = pathlib.Path(__file__).resolve().parents[1] / 'build'
T = json.load(open(B / 'narration_timings.json'))
SB = {b['id']: b for b in T['beats']}
def s(bid, i, off=0.0): return round(SB[bid]['sentences'][i]['start'] + off, 3)
def e(bid, i, off=0.0): return round(SB[bid]['sentences'][i]['end'] + off, 3)
END = T['duration']
P = 'episodes/race001/portraits/'
PP = dict(pp=1)

SHOTS = [
 # ---- hook (first 10 s: moving clips only)
 (0.0, 'v', 'r1', PP),
 (s('b01', 1, -0.2), 'p', 3.0, {}),             # pillar glide to Enoch's 365
 (s('b01', 2, -0.1), 'v', 'r8', {}),
 (s('b02', 0, -0.3), 'v', 'g5', {}),
 (s('b02', 1, -0.15), 'v', 't2', PP),          # + whirlwind sparks (overlay)
 (s('b02', 2, -0.2), 'v', 'w6', PP),
 (s('b02', 2, 4.6), 'v', 'w2', PP),
 (s('b03', 0, -0.25), 'v', 'x2', {}),
 (s('b03', 0, 1.55), 'v', 'm1', {}),
 (s('b03', 1, -0.1), 'v', 'r2', PP),           # title over the Carmel fire
 (s('b03', 1, 4.9), 'v', 'r3', {}),
 # ---- Enoch: Genesis 5 list (overlay), Methuselah's pillar, back to the list and the lifespans chart
 (s('b04', 0, -0.7), 'x', None, {}),
 (s('b06', 3, -0.25), 'p', 18.0, {}),
 (s('b06', 4, -0.3), 'x', None, {}),
 (s('b08', 0, -0.7), 'v', 'g5', dict(m=1)),
 (s('b08', 1, 0.75), 'p', 5.0, {}),
 (s('b08', 2, 3.5), 'k', P + 'Enoch.png', dict(mv='in')),
 (s('b08', 3, 1.7), 'v', 'w2', PP),
 (s('b08', 4, -0.25), 'x', None, {}),         # "he was not found": portrait dissolves (overlay)
 (s('b09', 0, -0.3), 'v', 'n2', {}),
 (s('b09', 0, 4.7), 'v', 'w4', PP),
 (s('b09', 2, 1.7), 'v', 'g5', dict(ss=0.8)),
 (s('b09', 3, -0.25), 'x', None, {}),         # "translated" = carried across (overlay)
 (s('b10', 0, -0.25), 'k', P + 'Enoch.png', dict(mv='out')),
 (s('b10', 0, 3.7), 'v', 'n2', dict(m=1)),
 (s('b10', 2, -0.05), 'p', 5.5, {}),
 (s('b10', 3, -0.1), 'v', 'w4', dict(m=1, pp=1)),
 # ---- Elijah
 (s('b11', 0, -0.3), 'k', 'episodes/verse/ai/img/R_elijah.png', dict(mv='rise')),
 (s('b11', 0, 3.7), 'v', 'r2', dict(m=1, pp=1)),
 (s('b11', 2, -0.2), 'v', 'r3', {}),
 (s('b11', 3, -0.25), 'v', 'r8', {}),
 (s('b12', 0, -0.2), 'x', None, {}),          # route map Gilgal - Bethel - Jericho - Jordan (overlay)
 (s('b12', 1, -0.2), 'k', P + 'Elijah.png', dict(mv='in')),
 (s('b12', 2, -0.1), 'v', 't2', PP),
 (s('b12', 3, -0.2), 'k', P + 'Elisha.png', dict(mv='panR')),
 (s('b13', 0, -0.25), 'v', 't3', {}),
 (s('b13', 1, -1.1), 'v', 't5', PP),
 (s('b13', 2, -0.25), 'v', 'r3', dict(m=1)),
 (s('b14', 0, -0.05), 'v', 't2', dict(m=1, pp=1, ss=0.5)),
 (s('b14', 0, 4.5), 'k', P + 'Elisha.png', dict(mv='out')),
 (s('b14', 1, -0.25), 'v', 'w2', dict(m=1, pp=1)),
 (s('b14', 2, -0.1), 'v', 'r1', dict(m=1, pp=1)),
 (s('b15', 0, -0.25), 'x', None, {}),          # the separation: fire between the two men, Elijah taken up (overlay)
 (s('b16', 1, -0.3), 'v', 'r8', dict(m=1)),   # + whirlwind (overlay)
 (s('b16', 1, 4.8), 'v', 't2', PP),
 (s('b16', 2, -0.15), 'k', P + 'Elisha.png', dict(mv='rise')),
 (s('b16', 2, 3.8), 'v', 'r8', dict(ss=0.2)),
 # ---- the search
 (s('b17', 0, -0.25), 'v', 't6', {}),
 (s('b17', 1, -0.2), 'v', 't5', dict(m=1, pp=1)),
 (s('b17', 1, 4.9), 'v', 'j2', {}),
 (s('b17', 2, 2.7), 'v', 'j1', {}),
 (s('b18', 0, -0.1), 'x', None, {}),          # 50 men / 3 days / 0 (overlay)
 (s('b18', 3, -0.05), 'v', 'r8', dict(m=1)),
 # ---- the third man
 (s('b19', 0, -0.45), 'x', None, {}),         # line-up: Melchizedek? Moses? John? (overlay)
 (s('b20', 0, -0.4), 'v', 'w4', PP),
 (s('b20', 1, -1.2), 'v', 'w6', dict(m=1, pp=1)),
 (s('b20', 2, -0.1), 'k', P + 'Abraham.png', dict(mv='in')),
 (s('b20', 3, -0.2), 'v', 'w2', dict(ss=0.5)),
 (s('b20', 4, -0.2), 'x', None, {}),          # "no parents / no birth / no death" record (overlay)
 (s('b21', 0, -0.2), 'v', 'w2', dict(m=1, pp=1)),
 (s('b21', 0, 9.8), 'v', 'n2', {}),
 (s('b21', 0, 14.9), 'v', 'g5', dict(m=1, ss=0.4)),
 (s('b22', 0, -0.3), 'x', None, {}),          # Hebrews 7:3 vs what Genesis records (overlay)
 (s('b22', 2, -0.2), 'v', 'm1', {}),
 (s('b22', 2, 4.8), 'k', P + 'Jesus.png', dict(mv='in')),
 (s('b22', 3, -0.2), 'v', 'w6', PP),
 (s('b23', 0, -0.2), 'v', 'm1', dict(m=1)),
 (s('b23', 1, -0.2), 'v', 'n2', dict(m=1, pp=1)),
 (s('b23', 2, -0.25), 'x', None, {}),         # verdict card (overlay)
 # ---- Moses
 (s('b24', 0, -0.25), 'v', 'x2', PP),
 (s('b24', 1, -0.25), 'p', 0.0, {}),
 (s('b24', 2, -0.25), 'v', 'x5', PP),
 (s('b24', 3, -0.2), 'v', 'x6', PP),
 (s('b25', 0, -0.25), 'k', P + 'Moses.png', dict(mv='in')),
 (s('b25', 1, -0.25), 'v', 'x1', PP),
 (s('b25', 2, -0.5), 'v', 'x7', {}),
 (s('b25', 4, -0.25), 'x', None, {}),         # verdict card (overlay)
 # ---- John
 (s('b26', 0, -0.2), 'v', 'm1', {}),
 (s('b26', 1, -0.4), 'v', 't5', dict(m=1, pp=1)),
 (s('b26', 1, 4.0), 'k', P + 'Jesus.png', dict(mv='out')),
 (s('b26', 2, -0.3), 'v', 'j1', dict(m=1)),
 (s('b26', 3, -0.3), 'x', None, {}),          # the rumor spreading (overlay)
 (s('b27', 3, -0.2), 'v', 'w2', dict(ss=1.5)),
 (s('b27', 4, -0.25), 'x', None, {}),         # verdict card (overlay)
 # ---- scorecard, then the honest questions
 (s('b28', 0, -0.25), 'x', None, {}),
 (s('b30', 0, -0.25), 'v', 'r1', dict(m=1, ss=0.4)),
 (s('b30', 1, -0.15), 'v', 'x6', dict(m=1, pp=1)),
 (s('b30', 2, -0.2), 'v', 'r8', {}),
 (s('b30', 2, 5.0), 'v', 'r3', dict(ss=1.0)),
 (s('b30', 3, -0.2), 'v', 't3', dict(m=1)),
 (s('b30', 4, -1.5), 'v', 't5', PP),
 (s('b31', 0, -0.25), 'v', 'w2', dict(ss=0.2, pp=1)),
 (s('b31', 0, 4.9), 'k', 'episodes/verse/ai/img/R_elijah.png', dict(mv='in')),
 (s('b31', 1, -0.25), 'v', 'w4', dict(m=1)),
 (s('b31', 1, 4.8), 'v', 'n2', PP),
 (s('b31', 2, -0.3), 'v', 'r8', dict(m=1, ss=0.5)),
 (s('b32', 0, -0.3), 'v', 'm1', {}),
 (s('b32', 0, 4.8), 'v', 'j1', dict(pp=1)),
 (s('b32', 1, -0.3), 'x', None, {}),          # three readings (overlay)
 (s('b33', 0, -0.3), 'x', None, {}),          # the letter: 2 Kings / 2 Chronicles timeline (overlay)
 # ---- ending
 (s('b34', 0, -0.3), 'v', 'r8', {}),
 (s('b34', 1, 0.6), 'v', 'g5', dict(ss=0.2)),
 (s('b34', 2, 2.8), 'v', 'n2', dict(m=1)),
 (s('b34', 2, 7.8), 'v', 'w4', PP),
 (s('b35', 0, -0.25), 'p', 5.0, {}),
 (s('b35', 3, -0.3), 'v', 'g5', dict(m=1)),
 (s('b35', 5, -0.3), 'v', 'w6', PP),
 (T['end_card_start'] if 'end_card_start' in T else END - 9.0, 'x', None, {}),   # end card (overlay)
]
