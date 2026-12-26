#!/usr/bin/env python3
"""race009 portrait slots (Old Testament prophets): the 4 prophets that would otherwise show the code-drawn emblem and are
on screen for a meaningful time (Miriam: second place in the opening seconds; Daniel: 5th at the end and the spotlight of
his own book; Nathan: 9th; Micaiah: 11th, on the final chart).

  python3 episodes/race009/make_portraits.py            free: cut the 512x512 face-centred squares from portraits/raw/
  python3 episodes/race009/make_portraits.py gen NAME.. PAID ($0.08 each, through episodes/verse/ai/fal.py and its hard cap):
                                                        generate raw/<NAME>.png from the prompt below (ledger tag race009_<NAME>)

Owner approved $0.32 (exactly 4 images at $0.08, no redos; commit fd98062). Generated 2026-12-14, one at a time, each
checked by eye: all 4 passed (right sex and age, realistic, no text or watermark, hands normal, modest period dress);
ledger tags race009_<Name>, $0.32 in all (ledger 39.82 -> 40.14). Micaiah's blurred background soldiers look Roman-era
(soft, small; accepted, as no redos were allowed). Faces already made are reused: Moses, Samuel,
Elijah, Elisha, Jeremiah, Balaam from episodes/race001/portraits; Isaiah, Jonah from episodes/race005/portraits. Everyone
else on the chart keeps the code-drawn emblem ("man", or the "woman" cameo for Deborah)."""
import pathlib, sys
from PIL import Image

R = pathlib.Path(__file__).resolve().parents[2]
OUT = R / "episodes/race009/portraits"; RAW = OUT / "raw"

STYLE = ("photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, modest period clothing, warm late-afternoon light, "
         "shallow depth of field, softly blurred background, natural skin texture, no text, no watermark, square 1:1, face centred. ")
PROMPTS = {
    "Miriam": "Miriam the prophetess, sister of Moses and Aaron (Exodus 15:20), a Hebrew woman of about sixty, strong joyful face, "
              "grey-streaked dark hair under a plain undyed wool head covering, a simple woven dress, holding a small hand drum near "
              "her shoulder, the shore of the Red Sea and a pale desert sky softly blurred behind.",
    "Daniel": "Daniel the Hebrew prophet in Babylon (Daniel 6:10), an old man of about seventy, calm and steadfast face, short white beard, "
              "a deep blue Babylonian robe with a simple embroidered border and a plain cloth headband, the glazed brick walls of "
              "Babylon softly blurred behind.",
    "Nathan": "Nathan the prophet at King David's court in Jerusalem (2 Samuel 12:7), a man of about fifty-five, serious and "
              "fearless expression, full dark beard turning grey, a plain brown wool mantle over a long tunic and a simple head "
              "cloth, a stone palace hall softly blurred behind.",
    "Micaiah": "Micaiah son of Imlah, the prophet who stood alone before King Ahab (1 Kings 22:14), a lean man of about forty-five, "
               "steady defiant eyes, short dark beard, a coarse grey wool cloak and a simple head cloth, the gate of Samaria and "
               "soldiers softly blurred behind.",
}

AI_SIZE = 700   # square side cut from each 1024x1024 raw file, eyes placed 40% from the top (as race001/race002/race005)
AI = {"Miriam": (518, 378), "Daniel": (512, 405), "Nathan": (512, 365), "Micaiah": (512, 405)}   # eye centres, picked by eye


def gen(names):
    sys.path.insert(0, str(R / "episodes/verse/ai")); import fal
    RAW.mkdir(parents=True, exist_ok=True)
    for n in names:   # one at a time, each checked by eye before the next
        out = RAW / f"{n}.png"
        if out.exists(): print("exists, skipped", n); continue
        fal.image(str(out), STYLE + PROMPTS[n], ar="1:1", tag=f"race009_{n}"); print("made", n)


def main():
    OUT.mkdir(exist_ok=True)
    for n, (ex, ey) in AI.items():
        im = Image.open(RAW / f"{n}.png").convert("RGB"); W, H = im.size; S = AI_SIZE
        l = min(max(ex - S // 2, 0), W - S); t = min(max(ey - int(0.4 * S), 0), H - S)
        im.crop((l, t, l + S, t + S)).resize((512, 512), Image.LANCZOS).save(OUT / f"{n}.png")
        print(n, f"raw/{n}.png", (ex, ey, S))


if __name__ == "__main__":
    gen(sys.argv[2:]) if sys.argv[1:2] == ["gen"] else main()
