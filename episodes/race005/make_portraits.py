#!/usr/bin/env python3
"""race005 portrait slots (NT names): the 9 single-person names that showed the code-drawn 'man' emblem.

  python3 episodes/race005/make_portraits.py            free: cut the 512x512 face-centred squares from portraits/raw/
  python3 episodes/race005/make_portraits.py gen NAME.. PAID ($0.08 each, through episodes/verse/ai/fal.py and its hard cap):
                                                        generate raw/<NAME>.png from the prompt below (ledger tag race005_<NAME>)

Generated 2026-12-14 (owner approved about $0.72: exactly 9 images, no redos). Each raw file was checked by eye; the eye
centre below was picked by eye. Faces already on screen (Peter, Paul, Moses, Abraham, David, Elijah, Isaac, Solomon) come
from episodes/race001/portraits; group bars keep their code-drawn group emblem (see portraits/MISSING.md)."""
import pathlib, sys
from PIL import Image

R = pathlib.Path(__file__).resolve().parents[2]
OUT = R / "episodes/race005/portraits"; RAW = OUT / "raw"

STYLE = ("photoreal cinematic portrait, head and shoulders, modest period clothing, warm late-afternoon light, "
         "shallow depth of field, softly blurred background, natural skin texture, no text, no watermark, square 1:1, face centred. ")
PROMPTS = {
    "Pilate": "Pontius Pilate, Roman governor of Judea (Matthew 27:24), a clean-shaven Roman man in his late forties, short cropped "
              "greying hair in the Roman style, stern, tired and uneasy expression, wearing a white wool Roman toga with a "
              "purple-red border draped over a tunic (Roman dress, not Jewish dress, no head covering), the stone colonnade of "
              "the governor's praetorium in Jerusalem softly blurred behind.",
    "Isaiah": "Isaiah the Hebrew prophet in Jerusalem (Isaiah 6:8), a man of about fifty, intense and earnest face, dark beard "
              "streaked with grey, a plain brown wool mantle over a long tunic, a simple striped head cloth, the stone walls "
              "and towers of ancient Jerusalem softly blurred behind.",
    "Jonah": "Jonah the Hebrew prophet (Jonah 3:4), a weathered man of about forty with a dark, untidy beard and windswept dark "
             "hair, sun-darkened skin, troubled and reluctant expression, a rough salt-stained wool cloak over a plain tunic, "
             "the walls of Nineveh and a pale sky softly blurred behind.",
    "Zebedee": "Zebedee, a Galilean fisherman, father of the apostles James and John (Mark 1:20), an older man of about sixty, "
               "broad weathered face, full grey beard, kind but proud eyes, a coarse undyed wool tunic and a simple head cloth, "
               "his fishing boat, nets and the Sea of Galilee softly blurred behind.",
    "Perez": "Perez, son of Judah, an ancestor in the genealogy of Matthew 1:3, a young Hebrew man of about twenty-five, short "
             "dark beard, dark curly hair, confident lively face, a plain reddish-brown wool tunic and mantle, the tents and "
             "flocks of the patriarchs in Canaan softly blurred behind.",
    "Hezron": "Hezron, son of Perez, an ancestor in the genealogy of Matthew 1:3, a Hebrew man of about seventy, deeply lined "
              "face, long white beard, white hair under a simple cream head cloth, a dark wool mantle, calm and wise expression, "
              "the mud-brick houses of Egypt's Goshen softly blurred behind.",
    "Amminadab": "Amminadab, an ancestor of King David in the genealogy of Matthew 1:4, a Hebrew man of about forty-five, "
                 "thoughtful face, black beard with a little grey, a dark blue-grey wool head cloth and a plain long-sleeved "
                 "mantle, the tents of Israel's camp in the wilderness softly blurred behind.",
    "Nahshon": "Nahshon, leader of the tribe of Judah in the wilderness, ancestor of David (Matthew 1:4; Numbers 2:3), a strong "
               "Hebrew man of about thirty-five, determined face, thick dark beard, a woven mantle with a simple tribal sash, "
               "a plain head cloth, desert tents and a tribal banner softly blurred behind.",
    "Salmon": "Salmon, father of Boaz in the genealogy of Matthew 1:5, a Hebrew man of about thirty, short neat brown beard, "
              "warm gentle face, a light linen head cloth and a plain ochre wool tunic, the green hills and stone walls of "
              "Bethlehem softly blurred behind.",
}

AI_SIZE = 700   # square side cut from each 1024x1024 raw file, eyes placed 40% from the top (as race001/race002)
AI = {  # name: eye-centre (x, y) in raw/<name>.png, picked by eye
    "Pilate": (513, 413), "Isaiah": (573, 380), "Jonah": (467, 363), "Zebedee": (513, 333), "Perez": (520, 357),
    "Hezron": (513, 320), "Amminadab": (487, 373), "Nahshon": (513, 371), "Salmon": (560, 393),
}


def gen(names):
    sys.path.insert(0, str(R / "episodes/verse/ai")); import fal
    RAW.mkdir(parents=True, exist_ok=True)
    from concurrent.futures import ThreadPoolExecutor
    def one(n):
        out = RAW / f"{n}.png"
        if out.exists(): print("exists, skipped", n); return
        fal.image(str(out), STYLE + PROMPTS[n], ar="1:1", tag=f"race005_{n}"); print("made", n)
    with ThreadPoolExecutor(4) as ex: list(ex.map(one, names))


def main():
    OUT.mkdir(exist_ok=True)
    for n, (ex, ey) in AI.items():
        im = Image.open(RAW / f"{n}.png").convert("RGB"); W, H = im.size; S = AI_SIZE
        l = min(max(ex - S // 2, 0), W - S); t = min(max(ey - int(0.4 * S), 0), H - S)
        im.crop((l, t, l + S, t + S)).resize((512, 512), Image.LANCZOS).save(OUT / f"{n}.png")
        print(n, f"raw/{n}.png", (ex, ey, S))


if __name__ == "__main__":
    gen(sys.argv[2:]) if sys.argv[1:2] == ["gen"] else main()
