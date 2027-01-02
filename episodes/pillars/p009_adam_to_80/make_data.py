#!/usr/bin/env python3
"""Writes data.json for p009 / verse v026 ("If Adam lived 930 years, why do we only live to 80?") and the code-drawn
plaque for the Psalm 90:10 pillar. Every number on screen is read here from the WEB text (data/bible/engwebp_vpl.txt)
and asserted. The camera keys follow build/short_narration_timings.json (place_beats.py); the layout mirrors
tools/pillars/pillars.py (keep_order, SPACING 3.3, PW 1.7, hmax 19.5 -> height proportional to years).
usage: python3 episodes/pillars/p009_adam_to_80/make_data.py"""
import json, math, pathlib, re
from PIL import Image, ImageDraw, ImageFont

EP = pathlib.Path(__file__).resolve().parent
ROOT = EP.parents[2]
WEB = {l.split(" ", 2)[0] + " " + l.split(" ", 2)[1]: l.split(" ", 2)[2].strip() for l in open(ROOT / "data/bible/engwebp_vpl.txt") if l.count(" ") >= 2}
W2N = {"seventy-five": 75, "one hundred": 100, "five hundred": 500, "nine hundred thirty": 930, "nine hundred fifty": 950,
       "one hundred seventy-five": 175, "one hundred twenty": 120, "seventy": 70, "eighty": 80}
def has(ref, words): assert words in WEB[ref], (ref, words); return W2N[words]
ADAM = has("GEN 5:5", "nine hundred thirty")
NOAH = has("GEN 9:29", "nine hundred fifty")
SHEM = has("GEN 11:10", "one hundred") + has("GEN 11:11", "five hundred")     # 100 at Arpachshad's birth + 500 after
ABRAHAM = has("GEN 25:7", "one hundred seventy-five")
MOSES = has("DEU 34:7", "one hundred twenty")
G63 = has("GEN 6:3", "one hundred twenty")
PS70, PS80 = has("PSA 90:10", "seventy"), has("PSA 90:10", "eighty")
assert WEB["PSA 90:1"].startswith("A Prayer by Moses, the man of God.")
assert (ADAM, NOAH, SHEM, ABRAHAM, MOSES, G63, PS70, PS80) == (930, 950, 600, 175, 120, 120, 70, 80)
assert "two years after the flood" in WEB["GEN 11:10"]   # Shem was born before the Flood: the script says "His son Shem"

# ---- the plaque on the Psalm 90:10 pillar (code-drawn, $0; digits in Nunito) -------------------------------------
F = ROOT / "assets/fonts"
S = 1024; im = Image.new("RGB", (S, S), (16, 23, 51)); d = ImageDraw.Draw(im)
d.rectangle([22, 22, S - 23, S - 23], outline=(242, 193, 78), width=10)
cx = S // 2   # hourglass (gold outline), the passing of "our days"
g = (242, 193, 78)
d.line([(cx - 150, 150), (cx + 150, 150)], fill=g, width=16); d.line([(cx - 150, 520), (cx + 150, 520)], fill=g, width=16)
d.line([(cx - 115, 160), (cx - 12, 335), (cx - 115, 510)], fill=g, width=12, joint="curve")
d.line([(cx + 115, 160), (cx + 12, 335), (cx + 115, 510)], fill=g, width=12, joint="curve")
d.polygon([(cx - 70, 505), (cx + 70, 505), (cx, 430)], fill=g); d.polygon([(cx - 40, 215), (cx + 40, 215), (cx, 290)], fill=g)
d.line([(cx, 300), (cx, 470)], fill=g, width=4)
f1 = ImageFont.truetype(str(F / "NunitoBlack-static.ttf"), 150); f2 = ImageFont.truetype(str(F / "NunitoBlack-static.ttf"), 92)
d.text((cx, 720), "OUR DAYS", font=f1, fill=(251, 243, 228), anchor="ms")
d.text((cx, 880), "PSALM 90:10", font=f2, fill=g, anchor="ms")
im.save(EP / "plaque_ps90.png")

# ---- layout (as tools/pillars/pillars.py with keep_order) -------------------------------------------------------
items = [
    {"name": "ADAM", "value": ADAM, "sub": "GENESIS 5:5", "tint": "jade", "portrait": "episodes/race001/portraits/Adam.png"},
    {"name": "NOAH", "value": NOAH, "sub": "GENESIS 9:29", "tint": "bronze", "portrait": "episodes/race001/portraits/Noah.png"},
    {"name": "THE FLOOD", "flood": True},
    {"name": "SHEM", "value": SHEM, "sub": "GENESIS 11:10–11", "tint": "verdigris", "portrait": "episodes/pillars/portraits/Shem.png"},
    {"name": "ABRAHAM", "value": ABRAHAM, "sub": "GENESIS 25:7", "tint": "lapis", "portrait": "episodes/race001/portraits/Abraham.png"},
    {"name": "MOSES", "value": MOSES, "sub": "DEUTERONOMY 34:7", "tint": "marble", "portrait": "episodes/race001/portraits/Moses.png"},
    {"name": "PSALM 90:10", "value": PS80, "compact": True, "tint": "marble", "emit": 1.6, "num_size": 0.7,
     "portrait": "episodes/pillars/p009_adam_to_80/plaque_ps90.png"},
]
SP, PW, HMAX = 3.3, 1.7, 19.5
FY = -PW / 2
K = HMAX / max(e.get("value", 0) or 0 for e in items)
X = [i * SP for i in range(len(items))]
H = [(e.get("value") or 0) * K for e in items]
IX = {e["name"]: i for i, e in enumerate(items)}
LIFT = 0.0


def label_z(i): return max(H[i], 2.35) - 1.05 + LIFT


def pose(i, dist=6.0, yaw=22.0, dz=0.0, dx=0.0, lens=24):
    """pillars.py pose_track (cam_lift 0, a little further back): label + picture sit above the captions."""
    zl = label_z(i) + dz; y = math.radians(yaw)
    tgt = [X[i] + 0.55 + dx, FY, zl + 0.35]
    pos = [X[i] - dist * math.sin(y) + dx, FY - dist * math.cos(y), zl - 0.35]
    return pos, tgt, lens


def pic(i, dist=5.6, yaw=20.0, lens=24, dz=0.1):
    """Look at the label + the picture above it (the picture sits on the cap, h + 0.26 .. h + 1.62)."""
    zc = H[i] + dz; y = math.radians(yaw)
    tgt = [X[i] + 0.45, FY, zc]
    pos = [X[i] - dist * math.sin(y), FY - dist * math.cos(y), zc - 0.6]
    return pos, tgt, lens


T = json.load(open(EP / "build/short_narration_timings.json"))
B = {b["id"]: (b["start"], b["end"]) for b in T["beats"]}
words = json.load(open(EP / "build/short_words.json"))
def wt(w, after=0.0):
    return next(x["s"] for x in words if x["w"].lower().strip(".,?!") == w and x["s"] >= after)

WIDE = ([X[-1] + 16.2, FY - 20.0, 4.0], [X[3] + 0.1, 0.0, 7.5], 26)          # the whole row from the right, low (frame 1)
WIDE_END = ([X[-1] + 14.8, FY - 18.6, 4.6], [X[3] + 0.3, 0.0, 7.8], 26)
k = lambda t, p: [round(t, 3), [round(v, 3) for v in p[0]], [round(v, 3) for v in p[1]], p[2]]
t_noah, t_flood, t_shem, t_abr, t_mos = wt("noah"), wt("flood", 6), wt("shem"), wt("abraham"), wt("moses", 12)
a4, a5, a6, a7 = B["a4"], B["a5"], B["a6"], B["a7"]
CUT1 = round((B["a3"][1] + a4[0]) / 2, 2)      # the free short cut drops a4-a5 (Gen 6:3 + the debate)
CUT2 = round((a5[1] + a6[0]) / 2, 2)
mos = pose(IX["MOSES"]); mos_b = pose(IX["MOSES"], dist=5.6, dz=-0.3)
keys = [
    k(0.0, WIDE),
    k(1.7, ([X[-1] + 2.0, FY - 18.0, 11.0], [X[1], 0.0, 14.0], 24)),
    k(3.4, pose(0, dist=7.0)),                                               # Adam's label
    k(4.3, pose(0, dist=5.6, dx=0.6)),
    k(t_noah + 0.35, pose(1)),                                               # Noah
    k(t_noah + 1.15, pose(1, dist=5.6, dx=0.35, dz=-0.8)),
    k(t_flood + 0.2, ([X[2] - 0.2, FY - 11.0, 8.0], [X[2] + 0.1, 2.0, 2.2], 24)),   # back and down: Noah, the water, Shem
    k(t_shem + 0.3, pose(3, dz=-0.3)),                                                # Shem
    k(t_shem + 1.4, pose(3, dist=5.6, dx=0.35, dz=-0.9)),
    k((t_shem + 1.4 + t_abr + 0.45) / 2, pose(4, dist=8.0, dz=3.2, dx=-1.6)),   # swoop down, clear of Shem's face
    k(t_abr + 0.45, pose(4)),                                                # Abraham
    k(t_abr + 1.6, pose(4, dist=5.6, dx=0.35, dz=-0.3)),
    k(t_mos + 0.25, mos),                                                    # Moses
    k(CUT1, mos_b),
    k(a4[0] + 1.4, ([X[5] + 3.6, FY - 8.5, 5.2], [X[3] + 0.5, 0.0, 4.4], 24)),   # up and right of Moses: the 120 line runs left
    k(a4[1], ([X[5] + 4.6, FY - 10.0, 5.8], [X[2] + 1.0, 0.0, 4.8], 24)),
    k(a5[0] + 1.6, ([X[5] + 4.2, FY - 10.8, 5.4], [X[2] + 2.2, 0.0, 4.4], 24)),
    k(CUT2 - 0.05, mos_b),                                                   # back on Moses for the short cut's join
    k(a6[0] + 1.0, pic(IX["PSALM 90:10"], dist=6.6, yaw=24, dz=1.2)),       # the glowing 80, low in frame under the card
    k(a6[1], pic(IX["PSALM 90:10"], dist=5.0, yaw=6, dz=1.0)),
    k(wt("moses", 30) - 0.1, pic(IX["MOSES"], dist=6.3, dz=-0.55)),        # "Its heading names who wrote it. Moses."
    k(wt("man", 31) + 0.2, pic(IX["MOSES"], dist=5.9, dz=-0.5)),
    k(B["a7"][1] + 0.3, WIDE_END),                                          # pull back: Adam's 930 and the 80 again
    k(B["a7"][1] + 2.6, WIDE),                                              # ends on frame 1's picture (loop)
]
NARR_END = B["a7"][1]
END_T = round(NARR_END + 0.25, 2)
DUR = round(END_T + 2.3, 2)
tl = T["duration"]
D = {
    "id": "pillars_p009_adam_to_80",
    "note": "verse v026. Lifespans in Bible order (keep_order): Adam 930 (Gen 5:5), Noah 950 (9:29), the Flood, Shem 600 (11:10-11 = 100 + 500), Abraham 175 (25:7), Moses 120 (Deut 34:7), then the glowing Psalm 90:10 pillar (80). Heights to scale. Generated by make_data.py from the WEB text and build/short_narration_timings.json.",
    "kicker": "THE BIBLE, LIVED", "unit": "YEARS", "w": 1080, "h": 1920, "fps": 30, "duration": DUR,
    "keep_order": True, "hmax": HMAX, "cam_lift": LIFT, "hero": IX["PSALM 90:10"], "hero_halo": False,
    "crown_t": [wt("eighty", 27) - 0.6, wt("eighty", 27) + 0.9], "crown_energy": 900, "portrait_glow": 0.55,
    "flood_t": [wt("then") - 0.55, t_flood + 0.3],
    "level_line": {"value": G63, "from": IX["MOSES"], "to": 0, "t0": wt("one", 16) - 0.1, "t1": wt("years", 17) + 0.5,
                   "fade": [a5[1] - 0.5, CUT2 - 0.1]},
    "items": items,
    "anchors": {"adam": [X[0], FY, H[0] + 1.75], "noah": [X[1], FY, H[1] + 1.75], "flood": [X[2], FY, 0.4],
                "shem": [X[3], FY, H[3] + 1.75], "abraham": [X[4], FY, H[4] + 1.75], "moses": [X[5], FY, H[5] + 1.75],
                "ps80": [X[6], FY, H[6] + 1.75], "ps80_base": [X[6], FY, H[6] * 0.55],
                "line_l": [X[0] + 1.2, FY - 0.35, G63 * K], "line_r": [X[5] - 0.2, FY - 0.35, G63 * K]},
    "shots": [{"t0": 0.0, "keys": keys}],
    "cuts": {"cut1": CUT1, "cut2": CUT2, "narration_end": NARR_END, "end_t": END_T},
}
json.dump(D, open(EP / "data.json", "w"), indent=1, ensure_ascii=False)
print("duration", DUR, "cuts", CUT1, CUT2, "end_t", END_T, "K", round(K, 5), "heights", [round(h, 2) for h in H])
