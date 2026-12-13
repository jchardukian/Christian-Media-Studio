#!/usr/bin/env python3
"""race006: the two censuses of Israel's fighting men (Numbers 1 and Numbers 26), read straight from the World English
Bible text. Every tribe's number is parsed from the spelled-out words in its own verse (e.g. "fifty-nine thousand three
hundred" -> 59300), and each census is checked against the total the text itself gives (Num 1:46 and 26:51).

Rows (the renderer input data/bible/race_census.csv): row 0 = the state after Num 1:21 (Reuben counted); then one row per
tribe verse in text order: Numbers 1 (12 tribes appear one by one), then Numbers 26 (each tribe's number is replaced by its
second count, in the order the text gives them). Levi is not in either count (Num 1:47, 26:62).

usage: python3 tools/race/census.py [--vpl data/bible/engwebp_vpl.txt]   (prints a PASS/FAIL report)
"""
import argparse, csv, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
UNITS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
                                     "fifteen sixteen seventeen eighteen nineteen".split())}
TENS = {w: 10 * (i + 2) for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split())}
# tribe -> verse of its count (Numbers 1, then Numbers 26), in text order
FIRST = [("Reuben", "1:21"), ("Simeon", "1:23"), ("Gad", "1:25"), ("Judah", "1:27"), ("Issachar", "1:29"), ("Zebulun", "1:31"),
         ("Ephraim", "1:33"), ("Manasseh", "1:35"), ("Benjamin", "1:37"), ("Dan", "1:39"), ("Asher", "1:41"), ("Naphtali", "1:43")]
SECOND = [("Reuben", "26:7"), ("Simeon", "26:14"), ("Gad", "26:18"), ("Judah", "26:22"), ("Issachar", "26:25"), ("Zebulun", "26:27"),
          ("Manasseh", "26:34"), ("Ephraim", "26:37"), ("Benjamin", "26:41"), ("Dan", "26:43"), ("Asher", "26:47"), ("Naphtali", "26:50")]
TOTALS = {"first": "1:46", "second": "26:51"}


def words_to_int(s):
    """the LAST spelled-out number in a verse ("... were fifty-nine thousand three hundred.")"""
    toks = re.findall(r"[a-z]+", s.lower().replace("-", " "))
    best, cur, total, inside = None, 0, 0, False
    for w in toks + ["."]:
        if w in UNITS: cur += UNITS[w]; inside = True
        elif w in TENS: cur += TENS[w]; inside = True
        elif w == "hundred" and inside: cur *= 100
        elif w == "thousand" and inside: total += cur * 1000; cur = 0
        elif w == "and" and inside: continue
        else:
            if inside: best = total + cur
            cur, total, inside = 0, 0, False
    return best


def verses(vpl):
    out = {}
    for line in open(vpl, encoding="utf-8"):
        m = re.match(r"^NUM (\d+:\d+) (.*)$", line.strip())
        if m: out[m[1]] = m[2]
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--vpl", default=str(ROOT / "data/bible/engwebp_vpl.txt")); a = ap.parse_args()
    V = verses(a.vpl); ok = True; data = {"first": {}, "second": {}}
    for key, lst in (("first", FIRST), ("second", SECOND)):
        for tribe, ref in lst:
            n = words_to_int(V[ref]); data[key][tribe] = n
            src_ok = tribe.lower() in V[ref].lower() or (tribe == "Dan" and "Shuhamites" in V[ref]) or (key == "second")
            print(f"  {key:6} {tribe:9} Num {ref:6} {n:>7,}   «{V[ref][-70:]}»")
        tot = words_to_int(V[TOTALS[key]]); s = sum(data[key].values())
        print(f"  {key} census: sum {s:,} vs text total (Num {TOTALS[key]}) {tot:,} -> {'PASS' if s == tot else 'FAIL'}")
        ok &= s == tot
    # Numbers 26: each count verse belongs to its tribe (the tribe's own section), checked by the section's opening verse
    heads = {"Reuben": "26:5", "Simeon": "26:12", "Gad": "26:15", "Judah": "26:19", "Issachar": "26:23", "Zebulun": "26:26",
             "Manasseh": "26:29", "Ephraim": "26:35", "Benjamin": "26:38", "Dan": "26:42", "Asher": "26:44", "Naphtali": "26:48"}
    for tribe, ref in heads.items():
        h = V[ref]; good = tribe in h or (tribe == "Reuben" and "Reuben" in h) or (tribe == "Gad" and "Gad" in h)
        if not good: print("  section head check FAIL", tribe, ref, h[:80]); ok = False
    # Numbers 1: the count verse names its tribe
    for tribe, ref in FIRST:
        if f"tribe of {tribe}" not in V[ref]: print("  tribe name check FAIL", tribe, ref); ok = False
    d = {t: data["second"][t] - data["first"][t] for t in data["first"]}
    facts = {
        "simeon_drop": d["Simeon"] == -37100, "simeon_pct_over_60": -d["Simeon"] / data["first"]["Simeon"] > 0.6,
        "simeon_third_in_first": sorted(data["first"], key=lambda t: -data["first"][t]).index("Simeon") == 2,
        "simeon_last_in_second": min(data["second"], key=data["second"].get) == "Simeon",
        "manasseh_last_in_first": min(data["first"], key=data["first"].get) == "Manasseh",
        "manasseh_gain": d["Manasseh"] == 20500,
        "judah_top_both": max(data["first"], key=data["first"].get) == "Judah" == max(data["second"], key=data["second"].get),
        "judah_first": data["first"]["Judah"] == 74600, "simeon_first": data["first"]["Simeon"] == 59300, "simeon_second": data["second"]["Simeon"] == 22200,
        "total_drop_1820": sum(data["first"].values()) - sum(data["second"].values()) == 1820,
        "totals": (sum(data["first"].values()), sum(data["second"].values())) == (603550, 601730),
        "biggest_drop_is_simeon": min(d, key=d.get) == "Simeon", "biggest_gain_is_manasseh": max(d, key=d.get) == "Manasseh",
    }
    for k, v in facts.items(): print(f"  fact {k}: {'PASS' if v else 'FAIL'}"); ok &= v
    print("  changes:", {t: f"{v:+,}" for t, v in sorted(d.items(), key=lambda x: x[1])})
    # renderer CSV
    tribes = [t for t, _ in FIRST]; cur = {t: 0 for t in tribes}; rows = []
    def row(ref, seg, sec):
        rows.append({"step": len(rows), "ref": f"NUM {ref}", "label": f"Numbers {ref}", "sub": sec, "seg": seg, **{t: cur[t] for t in tribes}})
    for i, (t, ref) in enumerate(FIRST):
        cur[t] = data["first"][t]
        row(ref, 1, "first")
    for t, ref in SECOND:
        cur[t] = data["second"][t]; row(ref, 2, "second")
    out = ROOT / "data/bible/race_census.csv"
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    (ROOT / "data/bible/race_census.json").write_text(json.dumps({"first": data["first"], "second": data["second"], "change": d,
        "first_total": sum(data["first"].values()), "second_total": sum(data["second"].values()), "source": a.vpl.split("/")[-1]}, indent=1))
    print("wrote", out.relative_to(ROOT), len(rows), "rows;", "ALL PASS" if ok else "FAILURES")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
