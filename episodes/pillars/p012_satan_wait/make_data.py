#!/usr/bin/env python3
"""p012 (Why hasn't God destroyed Satan yet?): writes data.json (the shot list for tools/pillars/whywait.py) and
overlay.json (hook, verse pills, cards, captions, end card for tools/pillars/noahyear_finish.py).
Times follow build/short_narration_timings.json (first word at 0.05 s). A new shot or camera change every ~1.5-2 s.
usage: python3 episodes/pillars/p012_satan_wait/make_data.py"""
import json, pathlib

EP = pathlib.Path(__file__).resolve().parent
DUR = 106.2

# presets: (pos0, pos1, tgt0, tgt1, lens, fstop); coordinates relative to the set's base point (see whywait.py)
P = {
    "S_hook": ((0.45, -1.25, 0.5), (0.22, -1.2, 0.6), (-0.02, 0, 0.86), (-0.02, 0, 0.88), 35, 2.8),
    "S_coil": ((1.5, -1.6, 0.25), (0.9, -2.0, 0.32), (0, 0, 0.3), (0, 0, 0.35), 28, 4),
    "S_wide": ((2.2, -3.6, 0.9), (1.4, -3.9, 1.1), (0, 0, 0.6), (0, 0, 0.7), 26, 5.6),
    "S_hilt": ((0.28, -0.5, 1.15), (-0.15, -0.52, 1.05), (0, 0, 1.0), (0, 0, 0.98), 45, 2.8),
    "S_blade": ((0.32, -0.55, 0.5), (0.25, -0.55, 0.95), (0, 0, 0.45), (0, 0, 0.98), 40, 2.8),
    "S_head": ((-0.62, -1.32, 0.78), (-0.45, -1.22, 0.7), (-0.3, -0.62, 0.6), (-0.3, -0.62, 0.62), 50, 2.8),
    "S_glow": ((0.15, -2.6, 0.55), (0.05, -1.9, 0.5), (0, 40, 3), (0, 40, 2), 32, 8),
    "G_close": ((0.35, -0.9, 1.15), (0.2, -0.95, 1.15), (0, 0, 1.03), (0, 0, 1.03), 45, 2.8),
    "G_top": ((0.15, -0.42, 1.1), (0.05, -0.42, 1.03), (0, 0, 1.03), (0, 0, 1.03), 60, 2.8),
    "G_orbit": ((-0.8, -0.7, 1.2), (0.2, -1.05, 1.3), (0, 0, 1.0), (0, 0, 1.02), 35, 4),
    "G_low": ((0.5, -0.6, 0.85), (0.6, -0.4, 0.9), (0, 0, 1.1), (0, 0, 1.1), 30, 4),
    "G_candle": ((0.9, -0.7, 1.05), (0.7, -0.9, 1.1), (0.2, 0, 1.0), (0.15, 0, 1.0), 40, 2.8),
    "F_wide": ((0, -5, 1.1), (0.25, -4.5, 1.2), (0, 2, 0.8), (0, 2, 0.8), 30, 5.6),
    "F_low": ((-0.5, -2.6, 0.6), (0.3, -2.6, 0.65), (0, 0, 0.9), (0.1, 0, 0.9), 28, 4),
    "F_heads": ((0.5, -2.2, 1.05), (0.2, -2.15, 1.07), (0.3, -1.6, 0.95), (0.2, -1.6, 0.97), 50, 2.8),
    "F_sickle": ((1.6, -3.4, 0.5), (1.4, -3.3, 0.42), (1.2, -2.6, 0.05), (1.2, -2.6, 0.05), 40, 2.8),
    "F_aerial": ((-4, -6, 4), (-3, -6, 3.6), (0, 1, 0.5), (0, 1, 0.5), 24, 8),
    "C_wide": ((-3, -20, -2), (-2, -19, -2), (0, 0, 2), (0, 0, 2), 35, 8),
    "C_low": ((1.5, -5, -0.6), (0.8, -5.2, -0.4), (0, 0, 2.5), (0, 0, 2.5), 24, 5.6),
    "C_beam": ((0.9, -2.2, 3.0), (-0.6, -2.3, 3.0), (0, 0, 2.8), (0, 0, 2.8), 40, 4),
    "C_push": ((0, -12, 0.5), (0, -9, 0.8), (0, 0, 2.4), (0, 0, 2.4), 30, 8),
    "C_side": ((-6, -4, 1.0), (-5, -5.5, 1.2), (0, 0, 2.2), (0, 0, 2.2), 35, 5.6),
    "H_heel": ((-0.55, -0.45, 0.2), (-0.6, -0.3, 0.22), (0, 0.05, 0.08), (0, 0.05, 0.08), 45, 2.8),
    "H_snake": ((-1.2, -0.9, 0.12), (-0.8, -1.0, 0.14), (-0.1, 0, 0.06), (-0.1, 0, 0.06), 35, 2.8),
    "H_close": ((0.55, -0.6, 0.25), (0.5, -0.65, 0.28), (0.0, 0.02, 0.1), (0.0, 0.02, 0.1), 40, 2.8),
    "H_top": ((0.3, -0.9, 0.9), (0.1, -0.8, 0.8), (0, 0, 0.1), (0, 0, 0.1), 35, 4),
    "D_wide": ((0.8, -5.5, 1.4), (0.6, -5.2, 1.4), (0, 0, 1.3), (0, 0, 1.3), 30, 5.6),
    "D_push": ((0, -4, 1.3), (0, -2.2, 1.3), (0, 2, 1.2), (0, 2, 1.2), 28, 5.6),
    "D_side": ((-2.5, -3, 1.6), (-1.6, -3.2, 1.5), (0, 0.5, 1.1), (0, 0.5, 1.1), 32, 5.6),
    "D_lamp": ((-0.5, -1.4, 2.0), (-0.3, -1.5, 1.9), (-0.85, -0.55, 2.0), (-0.85, -0.55, 2.0), 50, 2.8),
}
SET = {"S": "sword", "G": "glass", "F": "field", "C": "cross", "H": "heel", "D": "door"}


def snake2_at(t):   # head of the field serpent (whywait.py: path (-1.8,-2.2)->(0.54,-1.03), moving 0.12, 0.05 m/s)
    return (0.54 + (0.12 * t) % 6.0, -1.03 + (0.05 * t) % 2.5)


# (t0, preset[, "m" mirror]) -- the cut list
CUTS = [
    (0.0, "S_hook"), (2.4, "S_coil"), (4.0, "S_hilt"), (5.0, "G_close"), (6.5, "G_orbit"), (8.0, "G_top"),
    (9.05, "S_wide"), (10.7, "S_glow"), (12.2, "G_low"), (14.0, "G_top", "m"), (15.4, "S_wide"), (17.3, "G_candle"),
    # Jesus' picture: the field
    (19.5, "F_aerial"), (21.1, "F_wide"), (22.6, "F_heads", "m"), (24.0, "F_low"), (25.6, "F_heads"), (27.2, "F_low", "m"),
    (28.9, "F_heads", "m"), (30.5, "F_wide", "m"), (32.0, "F_sickle"), (33.6, "F_aerial", "m"), (35.0, "F_heads"),
    (37.0, "F_low", "m"), (38.6, "F_heads"), (40.2, "F_sickle", "m"),
    # the cross
    (42.3, "C_wide"), (44.2, "C_push"), (46.0, "C_low"), (47.6, "S_blade", "m"), (49.0, "C_beam"), (50.6, "C_side"),
    (52.2, "S_wide", "m"), (53.6, "C_low", "m"), (55.2, "C_wide", "m"), (56.8, "C_beam", "m"), (58.4, "S_hilt", "m"),
    (59.2, "S_blade"), (60.6, "C_push"),
    # the wait is mercy (2 Peter 3:9, as interpretation)
    (62.0, "G_orbit", "m"), (63.9, "G_close"), (65.5, "G_top"), (67.3, "F_aerial"), (69.0, "F_wide"), (70.7, "G_orbit"),
    (72.3, "C_push"), (74.0, "F_heads"), (75.4, "D_wide"), (77.0, "D_side"), (78.7, "G_close", "m"), (80.3, "D_side", "m"),
    (81.6, "F_wide"), (82.4, "D_push"),
    # the end is fixed
    (84.3, "S_glow"), (86.0, "S_wide"), (87.3, "S_glow", "m"), (89.0, "S_coil"), (90.5, "S_blade"), (92.0, "H_snake"),
    (93.6, "H_heel"), (95.1, "C_low"), (96.6, "H_snake", "m"), (98.2, "H_heel", "m"), (99.5, "C_wide"), (101.2, "D_push"),
    (103.0, "C_push"),
]


def shot(i):
    c = CUTS[i]; t0 = c[0]; t1 = CUTS[i + 1][0] if i + 1 < len(CUTS) else 107.0; d = t1 - t0   # the last shot was rendered to 107 s, then trimmed to DUR
    name = c[1]; mir = len(c) > 2
    if name == "F_snake":
        hx, hy = snake2_at(t0)
        p0, p1, q0, q1, lens, fs = (hx + 0.9, hy - 1.3, 0.35), (hx + 0.6, hy - 1.4, 0.3), (hx - 0.5, hy - 0.3, 0.05), (hx - 0.3, hy - 0.2, 0.05), 35, 2.8
    else:
        p0, p1, q0, q1, lens, fs = P[name]
    if mir:   # mirror the camera's x offset around the target (same shot from the other side)
        p0 = (2 * q0[0] - p0[0], p0[1], p0[2]); p1 = (2 * q1[0] - p1[0], p1[1], p1[2])
    return {"t0": round(t0, 3), "set": SET[name[0]], "preset": name + (" (mirrored)" if mir else ""), "fstop": fs,
            "keys": [[0, list(p0), list(q0), lens], [round(d, 3), list(p1), list(q1), lens]]}


shots = [shot(i) for i in range(len(CUTS))]
longest = max(shots[i + 1]["t0"] - shots[i]["t0"] for i in range(len(shots) - 1))
data = {"id": "pillars_p012_satan_wait", "scene": "whywait", "w": 1080, "h": 1920, "fps": 30, "duration": DUR, "exposure": 0.3,
        "note": "Symbols, not depictions: sword, hourglass, wheat and darnel, cross on a hill, a marble heel on a serpent, an open door; "
                "the lake of fire only as a far glow. Cut list in make_data.py; longest shot before the end card %.1f s." % longest,
        "shots": shots}
json.dump(data, open(EP / "data.json", "w"), indent=1)

chips = [  # verse pills during each scripture beat (Nunito; digits in Nunito)
    ("MATTHEW 8:29", 9.1, 14.0), ("MATTHEW 13:29–30", 26.4, 34.7), ("MATTHEW 13:39", 37.0, 41.9), ("JOHN 12:31", 45.6, 48.9),
    ("HEBREWS 2:14", 49.1, 54.9), ("COLOSSIANS 2:15", 55.3, 59.1), ("2 PETER 3:9", 67.3, 75.2), ("REVELATION 20:10", 87.3, 91.8),
    ("GENESIS 3:15", 92.1, 95.0), ("ROMANS 16:20", 95.2, 99.3),
]
overlay = {
    "hook_lines": [["WHY HASN'T GOD", 118, "gold"], ["DESTROYED SATAN YET?", 118, "cream"]],
    "hook_y": 330, "hook_veil": 620, "hook_spacing": "next", "header_out": 4.1,
    "tag": "WHY HASN'T GOD DESTROYED SATAN YET?", "kicker": "", "gamma": 1.0,
    "cards": [
        {"ref": "2 PETER 3:9 (WEB)", "text": "The Lord is not slow concerning his promise, as some count slowness; but he is patient with us, not wishing that anyone should perish", "t0": 67.35, "t1": 75.3, "y": 280, "size": 50, "main": True},
        {"ref": "ROMANS 16:20 (WEB)", "text": "the God of peace will quickly crush Satan under your feet.", "t0": 95.2, "t1": 99.4, "y": 280, "size": 56},
    ],
    "chips": [{"text": t, "t0": a, "t1": b, "y": 1440, "size": 40} for t, a, b in chips] + [
        {"text": "JESUS' PARABLE · MATTHEW 13", "t0": 19.6, "t1": 26.1, "y": 360, "size": 38},
        {"text": "ONE READING OF 2 PETER 3:9", "t0": 75.5, "t1": 84.1, "y": 360, "size": 38},
    ],
    "labels": [],
    "captions_hide": [[67.3, 75.2], [95.15, 99.4]],
    "highlight": "^(why|god|satan|destroyed|wait|second|time|demons|set|jesus|wheat|weeds|darnel|harvest|devil|cross|death|nothing|blow|patient|mercy|perish|room|you|fixed|fire|crush|feet|head|ask|subscribe|follow)$",
    "end_t": 103.0, "narration_end": 105.2,
    "endcard": {"kicker": "WHY THE WAIT?", "ref": "2 Peter 3:9 · Revelation 20:10", "lines_yt": ["Subscribe for", "the next one"],
                "lines_tt": ["Follow for", "the next one"]},
}
json.dump(overlay, open(EP / "overlay.json", "w"), indent=1, ensure_ascii=False)
print(len(shots), "shots; longest", round(longest, 2), "s")
