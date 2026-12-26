#!/usr/bin/env python3
"""Write a Psalms-for-sleep script.json: whole psalms, verse by verse, as verified WEB tokens.

Each psalm's superscription (the heading such as "A Psalm by David." that the WEB prints inside verse 1) is not read:
verse 1 becomes an excerpt token starting at the first spoken words, which tools/scripture.py checks is verbatim.
Everything else, "Selah" included, is read exactly as printed.
usage: make_script.py EPDIR   (psalm order and spoken intro/outro lines live in PLAN below)"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "tools")); import scripture

INTRO = ("Welcome. Settle in, and let your breathing slow. "
         "For the next hour, we'll rest in the Psalms, read slowly from the World English Bible. "
         "There's nothing you need to do now. Just rest.")
OUTRO = "Rest now, and sleep in peace."
# psalm -> words of verse 1 where the reading starts (None = verse 1 has no superscription)
START = {4: "Answer me when I call", 23: "The LORD is my shepherd", 121: "I will lift up my eyes", 91: None,
         46: "God is our refuge", 62: "My soul rests in God alone", 131: "LORD, my heart", 16: "Preserve me, God",
         27: "The LORD is my light", 34: "I will bless the LORD", 103: "Praise the LORD, my soul", 8: "LORD, our Lord",
         19: "The heavens declare", 84: "How lovely are your dwellings", 42: "As the deer pants", 43: None,
         86: "Hear, LORD", 32: "Blessed is he", 65: "Praise waits for you", 85: "LORD, you have been favorable",
         138: "I will give you thanks", 145: "I will exalt you", 146: None, 147: None, 113: None,
         130: "Out of the depths", 126: "When the LORD brought back", 127: "Unless the LORD builds", 134: "Look!", 128: "Blessed is everyone", 133: "See how good",
         33: None, 116: None, 125: "Those who trust", 61: "Hear my cry, God"}
SCENES = ["dusk", "night", "deep", "predawn"]


def psalm_beats(p, scene):
    n = max(v for (b, c, v) in scripture.verses() if b == "PSA" and c == p)
    out = []
    for v in range(1, n + 1):
        ref = f"PSA {p}:{v}"; full = scripture.lookup(ref)
        if v == 1 and START.get(p):
            i = full.find(START[p]); assert i >= 0, (p, START[p])
            tok = f"[[{ref}|{full[i:]}]]"
        else:
            tok = f"[[{ref}]]"
        out.append({"id": f"p{p}v{v}", "psalm": p, "verse": v, "scene": f"psa{p}", "look": scene, "kind": "verse", "text": tok})
    return out


def main():
    ep = ROOT / sys.argv[1]; plan = json.loads((ep / "plan.json").read_text())
    beats = [{"id": "intro", "psalm": None, "scene": "intro", "look": plan["psalms"][0]["look"], "kind": "intro", "text": INTRO}]
    for item in plan["psalms"]:
        beats += psalm_beats(item["psalm"], item["look"])
    last = plan["psalms"][-1]["look"]
    beats.append({"id": "close48", "psalm": 4, "verse": 8, "scene": "close", "look": last, "kind": "reprise", "text": "[[PSA 4:8]]"})
    beats.append({"id": "outro", "psalm": None, "scene": "outro", "look": last, "kind": "outro", "text": OUTRO})
    (ep / "script.json").write_text(json.dumps({"title": plan["title"], "beats": beats}, indent=1, ensure_ascii=False))
    words = sum(len(scripture.resolve(b["text"])[0].split()) for b in beats)
    print(len(beats), "beats,", words, "words")


if __name__ == "__main__":
    main()
