#!/usr/bin/env python3
"""race004: Christians by continent, 1900 -> 2025 (+ the 2050 projection), from the Center for the Study of Global
Christianity's "Status of Global Christianity, 2025" table (World Christian Database), transcribed in
data/world/csgc_status_2025_continents.txt.

Only the years the source gives are rows: 1900, 1970, 2000, 2020, 2025 (estimate), 2050 (projection). The renderer moves
the bars between two rows; those in-between values are animation, not data (docs/research/race-continents-method.md).
Values are in millions, rounded to 0.1 million.

Writes data/world/race_continents.csv (row 0 = all zero, never shown; row 1 = 1900) and prints the table.
usage: python3 tools/race/build_continents.py
"""
import csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "data/world/csgc_status_2025_continents.txt"
YEARS = [1900, 1970, 2000, 2020, 2025, 2050]          # source columns (the trend column is skipped)
LABEL = {2025: "2025 (estimate)", 2050: "2050 (projection)"}
ROWS = {"Africa": "37.", "Latin America": "39.", "Europe": "34.", "Asia": "38.", "Northern America": "35.", "Oceania": "40."}


def read_source():
    out = {}
    for line in open(SRC, encoding="utf-8"):
        if line.startswith("#") or not line.strip(): continue
        num = line.split()[0]
        nums = re.findall(r"-?[\d,]+(?:\.\d+)?", line[len(num):].split(")")[-1] if ")" in line else line[len(num):])
        vals = [x for x in nums if "," in x]                   # the population columns (the trend column has no comma)
        assert len(vals) == 6, (line, vals)
        out[num] = dict(zip(YEARS, (int(v.replace(",", "")) for v in vals)))
    return out


def main():
    src = read_source(); names = list(ROWS)
    data = {n: src[ROWS[n]] for n in names}
    with open(ROOT / "data/world/race_continents.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["step", "label", "year", "kind", "seg"] + names)
        w.writerow([0, "Start", 0, "none", 0] + [0] * len(names))
        for i, y in enumerate(YEARS, 1):
            w.writerow([i, LABEL.get(y, str(y)), y, "projection" if y == 2050 else "estimate", i] + [round(data[n][y] / 1e6, 1) for n in names])
    for y in YEARS: print(y, {n: round(data[n][y] / 1e6, 1) for n in sorted(names, key=lambda n: -data[n][y])})


if __name__ == "__main__":
    main()
