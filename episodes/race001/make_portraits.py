#!/usr/bin/env python3
"""race001 portrait slots: square, face-centred crops from the channel's existing pictures ($0, no new generation).
Writes episodes/race001/portraits/<Name>.png (512x512). Each crop was checked by eye for the right character.
Names without a picture get a bronze medallion at render time (tools/race/race.py) and are listed in MISSING.md."""
import pathlib
from PIL import Image, ImageEnhance
R = pathlib.Path(__file__).resolve().parents[2]; I = R / "episodes/verse/ai/img"
CROPS = {  # name: (source, centre x, centre y, square size)   source scene
    "David":  (I / "g7.png", 300, 425, 300),   # v007: young David in Saul's tent (1 Sam 17)
    "Saul":   (I / "g6.png", 282, 712, 250),   # v007: King Saul seated, bronze circlet
    "Moses":  (I / "x2.png", 384, 480, 300),   # v010: Moses at the burning bush
    "Aaron":  (I / "x7.png", 587, 525, 210),   # v010: Aaron (blue mantle) greeting Moses (Exodus 4:27)
    "Jesus":  (I / "m5.png", 530, 400, 160),   # v008: Jesus and the man with leprosy (Mark 1:40-42)
    "Joshua": (I / "j6.png", 458, 565, 240),   # v009: Joshua (dark blue mantle), Numbers 14
    "Caleb":  (I / "j6.png", 184, 555, 240),   # v009: Caleb (ochre mantle)
    "Elijah": (I / "R_elijah.png", None, None, None),   # v012 reference picture
    "Elisha": (I / "R_elisha.png", None, None, None),   # v013 reference picture
    "Peter":  (R / "episodes/ep001/ai/img/R_peter_jesus.png", 690, 190, 250),  # ep001 character sheet (illustrated style)
    "Paul":   (R / "episodes/ep004/ai/img/R_paul.png", 600, 300, 330),         # ep004 reference (illustrated style)
}
ILLUSTRATED = {"Peter", "Paul"}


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


if __name__ == "__main__":
    main()
