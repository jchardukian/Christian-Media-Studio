#!/usr/bin/env python3
"""Writes data.json for p007 (Adam to Abraham timeline). Years are computed here from the Genesis 5 and 11 ages
(Hebrew/Masoretic numbers as in the WEB), year 0 = Adam's creation, read as a continuous chain (no gaps).
Every number used in the narration is asserted below."""
import json, pathlib
G5 = [("Adam", None, 930), ("Seth", 130, 912), ("Enosh", 105, 905), ("Kenan", 90, 910), ("Mahalalel", 70, 895),
      ("Jared", 65, 962), ("Enoch", 162, 365), ("Methuselah", 65, 969), ("Lamech", 187, 777), ("Noah", 182, 950)]
Y = {}; y = 0
for n, father_age, life in G5:          # father_age = the father's age at this man's birth (Gen 5:3, 6, 9, ... 28)
    if father_age: y += father_age
    Y[n] = (y, y + life)
FLOOD = Y["Noah"][0] + 600               # Gen 7:6
Y["Shem"] = (FLOOD + 2 - 100, FLOOD + 2 - 100 + 100 + 500)   # Gen 11:10-11
y = FLOOD + 2                            # Arpachshad born two years after the flood (Gen 11:10)
for n, a, after in [("Arpachshad", 35, 403), ("Shelah", 30, 403), ("Eber", 34, 430), ("Peleg", 30, 209), ("Reu", 32, 207),
                    ("Serug", 30, 200), ("Nahor", 29, 119)]:
    Y[n] = (y, y + a + after); y += a
Y["Terah"] = (y, y + 205)                # Gen 11:24 (Nahor 29), 11:32 (205)
Y["Abram70"] = (Y["Terah"][0] + 70, Y["Terah"][0] + 70 + 175)     # Gen 11:26; 25:7
Y["Abram130"] = (Y["Terah"][0] + 130, Y["Terah"][0] + 130 + 175)  # Gen 11:32 + 12:4 + Acts 7:4
A = lambda c, m="": (_ for _ in ()).throw(AssertionError(m)) if not c else None
A(Y["Seth"][0] == 130); A(Y["Lamech"][0] == 874); A(Y["Adam"][1] == 930); A(Y["Adam"][1] - Y["Lamech"][0] == 56)
A(Y["Methuselah"][1] == FLOOD == 1656); A(Y["Adam"][1] - Y["Methuselah"][0] == 243); A(Y["Noah"][0] - 930 > 0)
A(all(Y[n][0] < 930 for n in ("Seth", "Enosh", "Kenan", "Mahalalel", "Jared", "Enoch", "Methuselah", "Lamech")))
A(Y["Noah"][1] == FLOOD + 350); A(FLOOD - Y["Shem"][0] == 98); A(Y["Shem"][1] - Y["Shem"][0] == 600)
A(Y["Noah"][1] - Y["Abram70"][0] == 58); A(Y["Abram130"][0] - Y["Noah"][1] == 2)
A(Y["Shem"][1] > Y["Abram70"][1]); A(Y["Shem"][1] - Y["Abram130"][0] == 150); A(Y["Terah"][1] - 75 == Y["Abram130"][0])
A(Y["Methuselah"][1] > Y["Shem"][0])
print({k: v for k, v in Y.items()})

GOLD, LAM, NOAH, DIM, G11 = "#f2b233", "#ff7a2e", "#2fb3e8", "#6f86c0", "#4f6496"
t5 = {"Adam": 18.0, "Seth": 19.7, "Enosh": 21.5, "Kenan": 22.4, "Mahalalel": 22.9, "Jared": 23.5, "Enoch": 24.0,
      "Methuselah": 24.5, "Lamech": 25.6, "Noah": 26.4}
ORDER = ["Adam", "Seth", "Enosh", "Kenan", "Mahalalel", "Jared", "Enoch", "Methuselah", "Lamech", "Noah", "Shem",
         "Arpachshad", "Shelah", "Eber", "Peleg", "Reu", "Serug", "Nahor", "Terah", "Abram70", "Abram130"]
CHAIN = {"Adam": 106.9, "Methuselah": 109.2, "Shem": 110.1, "Abram70": 110.5, "Abram130": 110.5}
people = []
for i, n in enumerate(ORDER):
    col = GOLD if n in CHAIN else LAM if n == "Lamech" else NOAH if n == "Noah" else G11 if i > 10 and n != "Terah" else DIM
    p = {"name": n, "birth": Y[n][0], "death": Y[n][1], "row": i, "color": col}
    # Hook rework 2026-12-17 (owner: opening and 12-18 s too dark/slow): Adam's and Lamech's bars are already 3/4
    # grown on frame 1; the preview (5.4 s) is kept and the rest of the line to Abraham grows in at 11.9-13.6 s
    # (Abram only on the Terah-130 reading, which needs no claim about Noah), so 12-17 s shows the whole wall
    # instead of an empty grid. Everything shrinks at 17.2 s ("...from Adam's creation") and is rebuilt as before.
    PRE = []                                         # the preview of the rest of the line (not Abram70)
    if n not in t5 and n != "Abram70": PRE = [[12.3 + 0.25 * (i - 10), 1, 0.8], [17.2, 0, 0.6]]
    if n in t5:
        grow = [[t5[n], 1]]
        if n in ("Adam", "Lamech"): grow = [[-0.4, 1, 0.6], [17.2, 0, 0.6]] + grow
        else: grow = [[5.4 + 0.12 * i, 1, 0.8], [17.2, 0, 0.6]] + grow
    elif n == "Shem": grow = PRE + [[50.5, 1]]
    elif n == "Terah": grow = PRE + [[62.3, 1]]
    elif n == "Abram70": grow = [[67.2, 1]]
    elif n == "Abram130": grow = PRE + [[79.2, 1]]
    else: grow = PRE + [[44.6 + 0.2 * (i - 11), 1]]
    glow0 = 0.55 if col in (DIM, G11) else 0.9
    glow = []
    focus = {"Adam": [[0.0, 1.5], [5.3, glow0], [97.6, 1.5], [104.0, glow0]], "Lamech": [[0.0, 1.5], [5.3, glow0], [99.0, 1.5], [104.0, glow0]],
             "Methuselah": [[34.5, 1.5], [44.0, glow0]], "Shem": [[50.5, 1.5], [58.5, glow0], [84.6, 1.5], [90.0, glow0]],
             "Noah": [[46.9, 1.5], [50.0, glow0], [68.6, 1.5], [72.0, glow0]], "Abram70": [[67.2, 1.5], [72.0, glow0]],
             "Abram130": [[79.2, 1.5], [84.0, glow0]]}.get(n, [])
    glow = focus + ([[CHAIN[n], 1.6]] if n in CHAIN else [[104.6, 0.15]])
    p.update({"grow": grow, "glow0": glow0, "glow": glow})
    people.append(p)
R = {n: i for i, n in enumerate(ORDER)}
markers = [
    {"year": 874, "on": [[28.0, 31.4], [99.0, 104.4]], "row0": 0, "row1": R["Lamech"], "color": "#ffb36b"},
    {"year": 930, "on": [[97.6, 104.4]], "row0": 0, "row1": R["Lamech"], "color": "#fff1c8"},
    {"year": FLOOD, "on": [[5.4, 17.2], [40.2, 127.5]], "row0": 0, "row1": len(ORDER) - 1, "color": "#4fb8ff", "strength": 3.0, "w": 0.06},
    {"year": Y["Noah"][1], "on": [[68.4, 72.0], [82.0, 84.0]], "row0": R["Noah"], "row1": len(ORDER) - 1, "color": "#5fc6e8"},
]
overlaps = [
    {"y0": 874, "y1": 930, "row0": 0, "row1": R["Lamech"], "on": [[-0.5, 5.3], [101.6, 104.4]]},
    {"y0": Y["Methuselah"][0], "y1": 930, "row0": 0, "row1": R["Methuselah"], "on": [[106.9, 127.5]], "color": "#ffe9a8"},
    {"y0": Y["Shem"][0], "y1": FLOOD, "row0": R["Methuselah"], "row1": R["Shem"], "on": [[55.2, 58.5], [109.2, 127.5]], "color": "#ffe9a8"},
    {"y0": Y["Abram130"][0], "y1": Y["Shem"][1], "row0": R["Shem"], "row1": R["Abram130"], "on": [[84.6, 89.8], [110.1, 127.5]], "color": "#ffe9a8"},
    {"y0": Y["Abram70"][0], "y1": Y["Noah"][1], "row0": R["Noah"], "row1": R["Abram70"], "on": [[68.6, 72.0]], "color": "#9be3ff"},
]
import os
CAM_A, TGT_A, CAM_B, TGT_B = json.loads(os.environ.get("P007_PREVIEW_CAM", "[[0, -11, 9.5], [5, 0, 7.5], [18, -11, 5], [22, 0, 3]]"))
shots = [
    {"t0": 0.0, "keys": [[0.0, [2.6, -12.5, 10.4], [7.2, 0, 8.4], 30], [5.3, [5.2, -11.5, 9.8], [8.0, 0, 8.4], 30]]},
    {"t0": 5.3, "keys": [[5.3, [-5, -10, 11], [9, 0, 7], 26], [11.9, [-3, -12.5, 9], [9, 0, 7], 26]]},
    {"t0": 11.9, "keys": [[11.9, CAM_A, TGT_A, 24], [17.9, CAM_B, TGT_B, 24]]},   # tracking shot down the whole line, Adam to Abraham
    {"t0": 17.9, "keys": [[17.9, [-0.5, -8.5, 11.5], [3.5, 0, 9.5], 28], [25.4, [4.5, -10, 8.5], [7.5, 0, 7.5], 28]]},
    {"t0": 25.4, "keys": [[25.4, [6, -8, 8.2], [9.5, 0, 7.0], 28], [31.5, [8, -7.5, 7.6], [9.8, 0, 6.9], 28]]},
    {"t0": 31.5, "keys": [[31.5, [6, -6.5, 8.6], [8.5, 0, 7.1], 28], [44.3, [15, -7, 7.8], [16.4, 0, 6.6], 28]]},
    {"t0": 44.3, "keys": [[44.3, [14.5, -10, 6.4], [17, 0, 5.0], 28], [58.8, [18.5, -10, 5.6], [19.5, 0, 4.4], 28]]},
    {"t0": 58.8, "keys": [[58.8, [16.5, -9, 3.6], [19.5, 0, 2.0], 28], [75.0, [20, -8.5, 3.0], [20.5, 0, 1.6], 28]]},
    {"t0": 75.0, "keys": [[75.0, [22.5, -8, 3.2], [20.5, 0, 1.6], 28], [90.4, [19, -9.5, 4.2], [19.5, 0, 3.0], 28]]},
    {"t0": 90.4, "keys": [[90.4, [5.5, -6.5, 10.2], [8.2, 0, 9.0], 30], [104.5, [8.8, -5.6, 9.2], [9.2, 0, 8.6], 30]]},
    {"t0": 104.5, "keys": [[104.5, [-3, -10.5, 11.5], [9, 0, 6.0], 24], [111.0, [-1, -12, 10], [9.5, 0, 6.0], 24]]},
    {"t0": 111.0, "keys": [[111.0, [25, -16, 10], [10, 0, 5.5], 24], [127.5, [28, -10, 12.5], [10, 0, 5.5], 24]]},
]
# brighter look (2026-12-17): the first cut was near-black navy (frame-1 luma 28)
SKY, FLOOR, EXPOSURE = ["#3b5bb0", "#16224f"], "#3a4c96", 0.3
D = {"id": "pillars_p007_adam_abraham", "note": "Adam to Abraham lifespans (Genesis 5 and 11, Hebrew numbers), year 0 = Adam's creation. Generated by make_data.py.",
     "w": 1080, "h": 1920, "fps": 30, "duration": 127.5, "years": Y, "people": people, "markers": markers, "overlaps": overlaps,
     "grid_on": [[11.9, 127.5]], "shots": shots, "exposure": EXPOSURE,
     "sky": SKY, "floor": FLOOR}
json.dump(D, open(pathlib.Path(__file__).with_name("data.json"), "w"), indent=1)
