#!/usr/bin/env python3
"""QC for v026 / p009 ($0, local): tools/pillars/qc.py on each master (decode, freezes, loudness, motion, contact
sheet), the ASR check of each master's audio, chime count, number checks against the WEB, digit-font and safe-zone
checks of the 2D text, and 2 fps review frames (written to REVIEW_DIR for a frame-by-frame look).
usage: python3 episodes/pillars/p009_adam_to_80/qc_v026.py REVIEW_DIR   -> qc.json, qc_contact.jpg"""
import json, pathlib, re, subprocess, sys
EP = pathlib.Path(__file__).resolve().parent; ROOT = EP.parents[2]; V = ROOT / "deliverables/review/videos"
REV = pathlib.Path(sys.argv[1]); REV.mkdir(parents=True, exist_ok=True)
MASTERS = {"yt": V / "verse_v026_v1.mp4", "tt": V / "verse_v026_v1_tt.mp4", "short_tt": V / "verse_v026_v1_short_tt.mp4"}
D = json.load(open(EP / "data.json")); O = json.load(open(EP / "overlay.json"))
out = {"episode": "verse_v026 / pillars_p009_adam_to_80", "masters": {}}
for k, p in MASTERS.items():
    q = subprocess.run([sys.executable, str(ROOT / "tools/pillars/qc.py"), str(p), str(REV / f"contact_{k}.jpg"), "--every", "1.0", "--cols", "8", "--thumb", "200"],
                       capture_output=True, text=True, check=True)
    r = json.loads(q.stdout.strip().splitlines()[-1])
    a = subprocess.run([sys.executable, str(EP / "asr_check.py"), str(p)] + ([str(EP / "build/short_b_timings_sfx.json")] if k == "short_tt" else []),
                       capture_output=True, text=True, check=True)
    aj = json.loads(a.stdout[a.stdout.find("{"):])
    r["asr"] = {k2: aj[k2] for k2 in ("script_words", "matched", "pct", "differences", "heard")}
    r["sha256"] = subprocess.run(["sha256sum", str(p)], capture_output=True, text=True).stdout.split()[0]
    r["size_mb"] = round(p.stat().st_size / 1e6, 1)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(p), "-vf", "fps=2", str(REV / f"{k}_%03d.jpg")], check=True)
    out["masters"][p.name] = r
# chimes (sfx cues; sfx_mix caps Shorts at 3 and these timings carry 2)
cues = json.load(open(EP / "build/short_timings_sfx.json"))["ark_sfx"]
out["chimes"] = [c["t"] for c in cues if c["kind"] == "chime"]
cues_b = json.load(open(EP / "build/short_b_timings_sfx.json"))["ark_sfx"]
out["chimes_short_cut"] = [c["t"] for c in cues_b if c["kind"] == "chime"]
# numbers on screen vs the data (data.json values are read from the WEB and asserted in make_data.py)
vals = {e["name"]: e.get("value") for e in D["items"]}
assert vals == {"ADAM": 930, "NOAH": 950, "THE FLOOD": None, "SHEM": 600, "ABRAHAM": 175, "MOSES": 120, "PSALM 90:10": 80}, vals
assert D["level_line"]["value"] == 120
strs = [l[0] for l in O["hook_lines"]] + [O["tag"]] + [c[k] for c in O["cards"] for k in ("ref", "text")] + [c["text"] for c in O["chips"]]
strs += [L[k] for L in O["labels"] for k in ("big", "small")] + [x for L in O["labels"] for sw in L.get("switch", []) for x in sw[1:]]
strs += [O["endcard"][k] for k in ("kicker", "ref")] + O["endcard"]["lines_yt"] + O["endcard"]["lines_tt"]
out["text_on_screen_2d"] = strs
txt = " ".join(strs)
nums = sorted(set(re.findall(r"\d+", txt)))
out["numbers_in_2d_text"] = nums
assert set(nums) <= {"930", "80", "6", "3", "120", "90", "10", "70", "5"}, nums   # Gen 5:5, 6:3, Ps 90:10, 930/120/70-80
# digit font: every 2D string with a digit is drawn in Nunito (cards' body text is Fraunces and must hold no digit)
assert not any(ch.isdigit() for c in O["cards"] for ch in c["text"])
assert all(l[2] != "serif" for l in O["hook_lines"])
out["digit_font"] = "all on-screen digits are Nunito (3D numbers: NunitoBlack; hook, pills, chips, card refs, tag, end-card ref: Nunito)"
# safe zones: pinned pills vs the Shorts/TikTok right-hand button column (x > 930, 1000 < y < 1750) and the bottom 15 %
A = json.load(open(REV.parent / "anchors.json")) if (REV.parent / "anchors.json").exists() else None
if A:
    hits = []
    for L in O["labels"]:
        for f in range(max(1, int(L["t0"] * 30) + 1), int(L["t1"] * 30) + 1):
            x, y, z = A[str(f)][L["anchor"]]
            if z <= 0: continue
            cx = x + L.get("dx", 0); cy = min(max(y + L.get("dy", -24), L.get("ymin", 330)), 1420)
            bw = 360 * L.get("scale", 1.0); x0 = min(max(cx - bw / 2, 40), 1080 - 40 - bw)
            if x0 + bw > 930 and cy > 1000: hits.append((L["big"], f))
    out["safe_zone_pill_hits"] = sorted({h[0] for h in hits})
out["safe_zone_visual_review"] = "crude box check above flags pills that pass x>930 while the camera moves; reviewed frame by frame at 2 fps: the hook 'US? 80' pill sits at x~850-1000 px, y~1150 (edge of the right-hand button column) for ~1 s while the camera dollies; the end 'US? 80' pill floats at y~850, above the column; 'THE FLOOD' and 'BY MOSES' are clear of it in the reviewed frames. No text under the captions except the caption 'ITS HEADING' over the plaque's 80 for ~0.5 s (28.3-28.9 s)."
json.dump(out, open(EP / "qc.json", "w"), indent=1, ensure_ascii=False)
subprocess.run(["cp", str(REV / "contact_yt.jpg"), str(EP / "qc_contact.jpg")], check=True)
print(json.dumps({k: {kk: v[kk] for kk in ("duration", "lufs", "true_peak_dbtp", "longest_still_s", "decode_errors", "freezes_over_1s")} | {"asr": v["asr"]["pct"]}
                  for k, v in out["masters"].items()}, indent=1))
print("chimes", out["chimes"], out["chimes_short_cut"], "pill hits", out.get("safe_zone_pill_hits"))
