#!/usr/bin/env python3
"""Paintings Explained: build/extra.json for the text overlay (tools/art/overlay.js over episodes/verse/ai/verse_common.js):
caption words with gold highlights (shots.json frame.highlight regex) and the frame config (series kicker, reference pill,
hook label, scripture cards with times taken from the narration). A card is up from 0.3 s before its quote's first word to
0.35 s after its beat ends; "style": "label" cards are lower-third quote labels (the painting stays visible), the rest
full cards ("main": true gets the gold THE VERSE tab; the chime cap keeps its chime). usage: overlay_data.py EPDIR"""
import json, pathlib, re, sys
ep = pathlib.Path(sys.argv[1]); B = ep / "build"
S = json.loads((ep / "script.json").read_text()); F = json.loads((ep / "shots.json").read_text()).get("frame", {})
T = json.loads((B / "narration_timings.json").read_text()); W = json.loads((B / "words.json").read_text())
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1])); import scripture
key = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
for w in W: w["hl"] = bool(re.search(F.get("highlight", "$^"), w["w"].lower().strip('.,!?:;\'"')))
cards = []
for b in T["beats"]:
    for c in b.get("cards", []):
        first = key(c["text"].split()[0]); ws = [w for w in W if b["start"] - 0.3 <= w["s"] <= b["end"] + 0.1]
        t0 = next((w["s"] for w in ws if key(w["w"]) == first), b["start"]) - 0.3
        cards.append({"ref": scripture.pretty_ref(c["ref"]), "src": c["ref"], "label": c.get("style") == "label", "main": bool(c.get("main")),
                      "y": c.get("y"), "size": c.get("size"), "t0": round(t0, 3), "t1": round(b["end"] + 0.35, 3)})
for a_, b_ in zip(cards, cards[1:]): a_["t1"] = round(min(a_["t1"], b_["t0"] - 0.35), 3)   # never two cards at once (a label fades out over 0.25 s)
art = {"ref": S["reference_pill"], "kicker": S.get("kicker", "PAINTINGS EXPLAINED"),
       "hook": {"lines": S["hook_title"]["lines"], "label": True, "shrink": F.get("hook_shrink", 2.7), "labelSize": F.get("hook_label_size", 50)}, "cards": cards}
json.dump({"words": W, "art": art}, open(B / "extra.json", "w"), ensure_ascii=False, indent=1)
print(ep.name, len(W), "words,", sum(w["hl"] for w in W), "highlighted;", len(cards), "cards:", ", ".join(f"{c['ref']} {c['t0']:.2f}-{c['t1']:.2f}" for c in cards))
