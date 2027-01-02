#!/usr/bin/env python3
"""race004: code-drawn globe emblems, one per continent, used by the renderer in place of portraits.

Each emblem is an orthographic globe centred on the continent: a jewel-tone ocean in the bar's colour, the other land
dimmed, the continent itself in polished gold, a faint graticule and a specular light, inside a thin gold ring.

Map data: Natural Earth 1:110m Admin 0 countries (public domain, naturalearthdata.com), GeoJSON copy at
  https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_admin_0_countries.geojson
The continents follow the World Christian Database regions used by the race data:
  Europe = Natural Earth CONTINENT "Europe" (including Russia, as in the source table);
  Northern America = SUBREGION "Northern America" (Canada, USA, Greenland);
  Latin America = SUBREGIONs "Central America", "Caribbean" and CONTINENT "South America";
  Africa, Asia, Oceania = their CONTINENT.

usage: python3 tools/race/continent_emblems.py NE_110M_COUNTRIES.geojson episodes/race004/portraits
"""
import json, math, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import race as R

CONT = {  # name: (centre lon, lat, bar colour, member test)
    "Africa": (18, 4, "#d08a2e", lambda p: p["CONTINENT"] == "Africa"),
    "Latin America": (-72, -12, "#2fa37a", lambda p: p["CONTINENT"] == "South America" or p["SUBREGION"] in ("Central America", "Caribbean")),
    "Europe": (38, 52, "#3f6fd1", lambda p: p["CONTINENT"] == "Europe"),
    "Asia": (92, 28, "#c2334d", lambda p: p["CONTINENT"] == "Asia"),
    "Northern America": (-98, 50, "#8a5cc9", lambda p: p["SUBREGION"] == "Northern America"),
    "Oceania": (148, -22, "#2a9bb0", lambda p: p["CONTINENT"] == "Oceania"),
}


def rings(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    for poly in polys:
        yield poly[0]


def ortho(lon, lat, lon0, lat0):
    l, p, l0, p0 = map(math.radians, (lon, lat, lon0, lat0))
    cosc = math.sin(p0) * math.sin(p) + math.cos(p0) * math.cos(p) * math.cos(l - l0)
    x = math.cos(p) * math.sin(l - l0); y = math.cos(p0) * math.sin(p) - math.sin(p0) * math.cos(p) * math.cos(l - l0)
    return x, y, cosc


def globe(feats, name, d=512):
    lon0, lat0, col, member = CONT[name]
    K = 3; D = d * K; cx = cy = D / 2; Rr = D * 0.40
    yy, xx = np.mgrid[0:D, 0:D]
    bg = R._jewel_ground(D, col, xx, yy)
    # ocean sphere: lit from the upper left
    rr = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / Rr
    c = np.array(R.rgb(col)[:3], float)
    light = np.clip(1.15 - 0.75 * np.sqrt(((xx - cx + Rr * 0.4) / Rr) ** 2 + ((yy - cy + Rr * 0.45) / Rr) ** 2), 0.25, 1.15)[..., None]
    ocean = Image.fromarray(np.clip(c * 0.55 * light + 10, 0, 255).astype(np.uint8), "RGB")
    sphere = Image.new("L", (D, D), 0); ImageDraw.Draw(sphere).ellipse([cx - Rr, cy - Rr, cx + Rr, cy + Rr], fill=255)
    sh = sphere.filter(ImageFilter.GaussianBlur(D * 0.02)).point(lambda p: int(p * 0.7))
    bg.paste((5, 3, 2), (int(D * 0.012), int(D * 0.02)), sh)
    bg.paste(ocean, (0, 0), sphere)
    other = Image.new("L", (D, D), 0); mine = Image.new("L", (D, D), 0)
    od, md = ImageDraw.Draw(other), ImageDraw.Draw(mine)
    for f in feats:
        p = f["properties"]
        if p["CONTINENT"] in ("Antarctica", "Seven seas (open ocean)"): continue
        tgt = md if member(p) else od
        for ring in rings(f["geometry"]):
            pr = [ortho(lon, lat, lon0, lat0) for lon, lat in ring]
            if sum(cc < 0 for *_, cc in pr) > len(pr) / 2: continue          # mostly on the far side: not drawn
            pts = []
            for x, y, cosc in pr:
                if cosc < 0:   # a few far-side points: pin to the limb so the outline closes along the edge
                    n = math.hypot(x, y) or 1; x, y = x / n, y / n
                pts.append((cx + x * Rr, cy - y * Rr))
            if len(pts) > 2: tgt.polygon(pts, fill=255)
    other = ImageChops.multiply(other, sphere).filter(ImageFilter.GaussianBlur(K * 0.5))
    mine = ImageChops.multiply(mine, sphere).filter(ImageFilter.GaussianBlur(K * 0.5))
    bg.paste(tuple(int(v * 0.5 + 40) for v in R.rgb(col)[:3]), (0, 0), other.point(lambda q: int(q * 0.85)))
    # graticule
    gr = Image.new("L", (D, D), 0); gd = ImageDraw.Draw(gr)
    for lon in range(-180, 180, 30):
        pts = [ortho(lon, la, lon0, lat0) for la in range(-90, 91, 3)]
        gd.line([(cx + x * Rr, cy - y * Rr) for x, y, cc in pts if cc > 0], fill=255, width=K)
    for la in range(-60, 61, 30):
        pts = [ortho(lo, la, lon0, lat0) for lo in range(-180, 181, 3)]
        seg = []
        for x, y, cc in pts:
            if cc > 0: seg.append((cx + x * Rr, cy - y * Rr))
            elif seg: gd.line(seg, fill=255, width=K) if len(seg) > 1 else None; seg = []
        if len(seg) > 1: gd.line(seg, fill=255, width=K)
    bg.paste((255, 225, 160), (0, 0), ImageChops.multiply(gr, sphere).point(lambda q: int(q * 0.22)))
    R._gold_fill(bg, mine, D, K)
    # specular light and rim
    spec = R.radial(int(Rr * 1.1), (255, 245, 225, 255), 70, 2.0)
    bg.alpha_composite(spec, (int(cx - Rr * 0.95), int(cy - Rr * 0.95)))
    dr = ImageDraw.Draw(bg)
    dr.ellipse([cx - Rr, cy - Rr, cx + Rr, cy + Rr], outline=(240, 200, 130, 200), width=max(2, D // 160))
    dr.ellipse([D * 0.06, D * 0.06, D * 0.94, D * 0.94], outline=(236, 200, 130, 150), width=max(2, D // 70))
    return bg.resize((d, d), Image.LANCZOS)


def main():
    src, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    feats = json.load(open(src))["features"]
    for name in CONT:
        globe(feats, name).convert("RGB").save(out / f"{name}.png")
        print("wrote", out / f"{name}.png")


if __name__ == "__main__":
    main()
