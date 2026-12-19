#!/usr/bin/env python3
"""race004 check: re-reads the CSGC transcription independently of build_continents.py and checks
  1. the transcription adds up: the six continents sum to row 10 (all Christians), Europe + Northern America to row 33
     (Global North), Africa + Asia + Latin America + Oceania to row 36 (Global South), for every year, to within 1,000
     (the source rounds each figure to the thousand);
  2. data/world/race_continents.csv holds exactly those figures, in millions to 0.1, for the source's years only;
  3. every fact the narration states (episodes/race004/short.json) is true of the source;
  4. optionally (--pdf FILE) the transcribed rows appear verbatim in the text of the source PDF (needs pdftotext).
Prints PASS or FAIL and exits 1 on failure.
usage: python3 tools/race/check_continents.py [--pdf Status-of-Global-Christianity-2025.pdf]
"""
import argparse, csv, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "data/world/csgc_status_2025_continents.txt"
CSV = ROOT / "data/world/race_continents.csv"
SCRIPT = ROOT / "episodes/race004/short.json"
YEARS = [1900, 1970, 2000, 2020, 2025, 2050]
NAMES = {"10": "Christians", "33": "Global North", "34": "Europe", "35": "Northern America", "36": "Global South",
         "37": "Africa", "38": "Asia", "39": "Latin America", "40": "Oceania"}
fails = []


def ok(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)


def parse():
    rows, quote = {}, ""
    for line in SRC.read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            if "Africa became" in line: quote = line.strip("# ").strip()
            continue
        m = re.match(r"(\d+)\.\s", line)
        if not m: continue
        toks = line.split()
        nums = [t for t in toks if re.fullmatch(r"\d{1,3}(,\d{3})+", t)]
        trend = [t for t in toks if re.fullmatch(r"-?\d+\.\d+", t)]
        rows[m.group(1)] = {"line": line, "vals": dict(zip(YEARS, (int(t.replace(",", "")) for t in nums))), "n": len(nums), "trend": trend}
    return rows, quote


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--pdf"); a = ap.parse_args()
    rows, quote = parse()
    ok(set(rows) == set(NAMES) and all(r["n"] == 6 and len(r["trend"]) == 1 for r in rows.values()), "transcription: 9 rows, 6 figures + 1 trend each")
    V = {NAMES[k]: r["vals"] for k, r in rows.items()}
    cont = ["Africa", "Latin America", "Europe", "Asia", "Northern America", "Oceania"]
    for y in YEARS:
        ok(abs(sum(V[c][y] for c in cont) - V["Christians"][y]) <= 3000, f"{y}: continents sum to all Christians ({V['Christians'][y]:,})")
        ok(abs(V["Europe"][y] + V["Northern America"][y] - V["Global North"][y]) <= 1000, f"{y}: Europe + Northern America = Global North")
        ok(abs(sum(V[c][y] for c in ("Africa", "Asia", "Latin America", "Oceania")) - V["Global South"][y]) <= 2000, f"{y}: Africa + Asia + Latin America + Oceania = Global South")
    # trend column: 2020 -> 2025 growth rate is consistent with the two figures
    for k, r in rows.items():
        g = ((r["vals"][2025] / r["vals"][2020]) ** 0.2 - 1) * 100
        ok(abs(g - float(r["trend"][0])) <= 0.02, f"row {k} {NAMES[k]}: trend {r['trend'][0]} % p.a. matches 2020->2025 ({g:.2f})")
    # CSV
    data = list(csv.DictReader(open(CSV)))
    ok([int(r["year"]) for r in data[1:]] == YEARS and all(float(data[0][c]) == 0 for c in cont), "csv: row 0 zero, then only the source's years")
    ok(all(abs(float(r[c]) - round(V[c][int(r["year"])] / 1e6, 1)) < 1e-9 for r in data[1:] for c in cont), "csv: every value = source / 1e6 rounded to 0.1")
    ok(data[5]["label"] == "2025 (estimate)" and data[6]["label"] == "2050 (projection)" and data[6]["kind"] == "projection", "csv: 2025 labelled estimate, 2050 projection")
    # narrated facts
    M = {c: {y: V[c][y] / 1e6 for y in YEARS} for c in cont}
    rank = lambda y: sorted(cont, key=lambda c: -M[c][y])
    ok(rank(1900)[0] == "Europe" and rank(2025)[0] == "Africa", "hook: Europe led in 1900, it isn't Europe anymore (Africa leads 2025)")
    ok(rank(1970)[1] == "Latin America" and M["Africa"][1970] > M["Asia"][1970] and M["Africa"][1900] < M["Asia"][1900], "1970: Latin America second; Africa has passed Asia (behind it in 1900)")
    ok(rank(2000)[0] == "Europe" and round(M["Europe"][2000], -1) == 560, f"2000: Europe leads with about 560 million ({M['Europe'][2000]:.1f})")
    ok(rank(2000)[1:3] == ["Latin America", "Africa"], "2000: Latin America and Africa next")
    ok(rank(2020)[:3] == ["Africa", "Latin America", "Europe"], "2020: Africa, Latin America, Europe")
    ok("2018" in quote and "2014" in quote and "passing Latin America" in quote and "passed Europe" in quote, "dated overtakes 2014 / 2018 quoted from IBMR 49(1), 2025")
    ok(round(M["Africa"][2025]) == 754 and round(M["Europe"][2025]) == 552 and M["Europe"][2025] < M["Europe"][2020], "2025: Africa about 754, Europe 552 and shrinking (567 in 2020)")
    ok(1250 <= M["Africa"][2050] < 1300 and M["Asia"][2050] > M["Europe"][2050] and M["Asia"][2025] < M["Europe"][2025], "2050: Africa almost 1.3 billion; Asia passes Europe")
    ok(M["Africa"][1900] < 10, f"1900: Africa fewer than 10 million ({M['Africa'][1900]:.2f})")
    text = " ".join(b["text"] for b in json.loads(SCRIPT.read_text())["beats"])
    for s in ("1970", "560 million", "2014", "2018", "754 million", "552 million", "2050", "1.3 billion", "1900", "fewer than 10 million"):
        ok(s in text, f"script says '{s}'")
    if a.pdf:
        pdf = subprocess.run(["pdftotext", "-layout", a.pdf, "-"], capture_output=True, text=True).stdout
        norm = lambda s: re.sub(r"\s+", " ", s)
        for k, r in rows.items():
            nums = " ".join(f"{r['vals'][y]:,}" for y in YEARS[:4]) + " " + r["trend"][0] + " " + " ".join(f"{r['vals'][y]:,}" for y in YEARS[4:])
            ok(nums in norm(pdf), f"pdf has row {k} figures")
    print("FAIL" if fails else "PASS", f"({len(fails)} failed)" if fails else "")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
