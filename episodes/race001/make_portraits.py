#!/usr/bin/env python3
"""race001 portrait slots: square, face-centred crops ($0, no new generation; re-running is free).
Writes episodes/race001/portraits/<Name>.png (512x512). Each crop was checked by eye for the right character.
CROPS: crops from the channel's existing pictures. AI: crops of the race001 AI portraits generated 2026-12-11
(raw 1024x1024 files in portraits/raw/; David, Peter and Paul now come from there, the old crops are in portraits/old/).
Names without a picture get a bronze medallion at render time (tools/race/race.py) and are listed in MISSING.md."""
import pathlib
from PIL import Image, ImageEnhance
R = pathlib.Path(__file__).resolve().parents[2]; I = R / "episodes/verse/ai/img"
CROPS = {  # name: (source, centre x, centre y, square size)   source scene
    "Saul":   (I / "g6.png", 282, 712, 250),   # v007: King Saul seated, bronze circlet
    "Moses":  (I / "x2.png", 384, 480, 300),   # v010: Moses at the burning bush
    "Aaron":  (I / "x7.png", 587, 525, 210),   # v010: Aaron (blue mantle) greeting Moses (Exodus 4:27)
    "Jesus":  (I / "m5.png", 530, 400, 160),   # v008: Jesus and the man with leprosy (Mark 1:40-42)
    "Joshua": (I / "j6.png", 458, 565, 240),   # v009: Joshua (dark blue mantle), Numbers 14
    "Caleb":  (I / "j6.png", 184, 555, 240),   # v009: Caleb (ochre mantle)
    "Elijah": (I / "R_elijah.png", None, None, None),   # v012 reference picture
    "Elisha": (I / "R_elisha.png", None, None, None),   # v013 reference picture
}
AI_SIZE = 700   # square side cut from each 1024x1024 raw file, eyes placed 40% from the top
AI = {  # name: (raw file in portraits/raw/, eye-centre x, eye-centre y), picked by eye
    "Adam": ("Adam", 496, 432), "Cain": ("Cain", 528, 400), "Noah": ("Noah", 512, 416), "Abraham": ("Abraham", 512, 320),
    "Abram": ("Abram", 480, 440), "Jacob": ("Jacob", 512, 400), "David": ("KingDavid", 512, 400), "Peter": ("Peter", 544, 288),
    "Paul": ("Paul", 528, 304), "Joseph": ("Joseph", 480, 304), "Solomon": ("Solomon", 528, 360), "Isaac": ("Isaac", 480, 336),
    "Samuel": ("Samuel", 528, 256), "Sarah": ("Sarah", 528, 304), "Sarai": ("Sarai", 512, 400), "Esau": ("Esau", 512, 320),
    "Laban": ("Laban", 512, 448), "Lot": ("Lot", 528, 368), "Rebekah": ("Rebekah", 512, 336), "Rachel": ("Rachel", 512, 368),
    "Eve": ("Eve", 512, 320), "Abel": ("Abel", 496, 400), "Seth": ("Seth", 512, 416), "Enoch": ("Enoch", 512, 352),
    "Balaam": ("Balaam", 496, 416), "Joab": ("Joab", 512, 352), "Absalom": ("Absalom", 480, 320), "Jeremiah": ("Jeremiah", 512, 384),
    "Eleazar": ("Eleazar", 512, 416), "Leah": ("Leah", 528, 384), "Hezekiah": ("Hezekiah", 496, 320), "Jonathan": ("Jonathan", 512, 320),
}
assert not set(AI) & set(CROPS)


def main():
    out = R / "episodes/race001/portraits"; out.mkdir(exist_ok=True)
    for n, (src, cx, cy, sz) in CROPS.items():
        im = Image.open(src).convert("RGB")
        if cx is None:  # reference pictures: find the face by hand-picked fractions
            w, h = im.size; cx, cy, sz = {"Elijah": (384, 700, 420), "Elisha": (372, 462, 180)}[n]
        c = im.crop((cx - sz // 2, cy - sz // 2, cx + sz // 2, cy + sz // 2)).resize((512, 512), Image.LANCZOS)
        c = ImageEnhance.Contrast(c).enhance(1.06); c = ImageEnhance.Color(c).enhance(0.95)
        c.save(out / f"{n}.png")
        print(n, src.name, (cx, cy, sz))
    for n, (raw, ex, ey) in AI.items():   # AI portraits: plain crop, no grading (already in the house look)
        im = Image.open(out / "raw" / f"{raw}.png").convert("RGB"); W, H = im.size; S = AI_SIZE
        l = min(max(ex - S // 2, 0), W - S); t = min(max(ey - int(0.4 * S), 0), H - S)
        im.crop((l, t, l + S, t + S)).resize((512, 512), Image.LANCZOS).save(out / f"{n}.png")
        print(n, f"raw/{raw}.png", (ex, ey, S))


if __name__ == "__main__":
    main()
