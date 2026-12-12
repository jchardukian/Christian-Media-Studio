#!/usr/bin/env python3
"""race002 portrait slots (women named most).

  python3 episodes/race002/make_portraits.py            free: cut the 512x512 face-centred squares from portraits/raw/
                                                        and copy the race001 women (Eve, Sarah, Sarai, Rebekah, Rachel, Leah)
  python3 episodes/race002/make_portraits.py gen NAME.. PAID ($0.08 each, through episodes/verse/ai/fal.py and its hard cap):
                                                        generate raw/<NAME>.png from the prompt below (ledger tag race002_<NAME>)

The AI portraits were generated 2026-12-11 (owner: "Approved for all faces if it's under a dollar"). Each raw file was checked
by eye; the eye centre below was picked by eye. Women with no portrait are drawn as a cameo at render time (tools/race/race.py)."""
import pathlib, shutil, sys
from PIL import Image

R = pathlib.Path(__file__).resolve().parents[2]
OUT = R / "episodes/race002/portraits"; RAW = OUT / "raw"
FROM_RACE001 = ["Eve", "Sarah", "Sarai", "Rebekah", "Rachel", "Leah"]

STYLE = ("photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, modest period clothing, warm late-afternoon light, "
         "shallow depth of field, softly blurred background, natural skin texture, no text, no watermark, square 1:1, face centred. ")
PROMPTS = {
    "Esther": "Esther, a young Jewish woman who became queen of Persia (Esther 5:1), about twenty-five, regal but modest: dark hair under a "
              "jewelled long veil that covers her hair and shoulders, a slender gold crown, a high-necked deep-blue and gold royal robe with long "
              "sleeves, composed and resolute expression, Persian palace columns softly blurred behind.",
    "Adah": "Adah, wife of Lamech in the earliest generations (Genesis 4:19-20), a woman in her twenties, dark braided hair under a simple undyed "
            "wool head cloth, plain long-sleeved wool dress, tents and herds of the first herdsmen blurred behind.",
    "Mary": "Mary of Nazareth (Luke 1:27), a young Galilean woman of about sixteen, gentle and thoughtful face, cream and pale-blue linen head "
            "covering over her hair, plain long-sleeved wool dress, a Nazareth stone house blurred behind.",
    "Zeruiah": "Zeruiah, sister of King David and mother of Joab (1 Chronicles 2:16), a Bethlehem matron in her forties, strong weathered face, "
               "dark hair with some grey under a brown wool head covering, plain wool dress, the hills of Judah behind.",
    "Tamar": "Tamar, daughter of King David (2 Samuel 13:18), a young princess of about eighteen with a beautiful, grave face, dark hair under "
             "a light veil, a richly coloured long-sleeved robe of many colours, high neckline, palace courtyard of Jerusalem softly blurred behind.",
    "Jezebel": "Jezebel, a Phoenician queen of Israel in her forties (2 Kings 9:30), painted dark eyes, an elaborate gold and jewelled royal "
               "headdress over her hair, a high-necked long-sleeved purple robe and gold jewellery, proud and cold expression, light from a "
               "palace window. Fully and modestly dressed, dignified, not glamorous.",
    "Naomi": "Naomi, an older widow from Bethlehem (Ruth 1:22), about sixty, kind lined face showing grief and warmth, grey hair under a dark "
             "wool head covering, plain wool dress, barley fields behind.",
    "Milcah": "Milcah, wife of Nahor and grandmother of Rebekah (Genesis 11:29), a woman in her sixties, dignified face, grey hair under a "
              "striped wool head covering, plain dress, Haran's mud-brick houses behind.",
    "Hagar": "Hagar, Sarai's Egyptian servant (Genesis 16:7), a woman in her twenties, dark brown skin, dark hair under a plain linen head "
             "cloth, simple linen dress, the wilderness and a spring of water behind.",
    "Zillah": "Zillah, second wife of Lamech (Genesis 4:22), a woman in her twenties, dark hair under a russet wool head cloth, plain "
              "long-sleeved wool dress, the warm glow of a bronze-smith's forge blurred behind.",
    "Naamah": "Naamah, sister of Tubal Cain (Genesis 4:22), a young woman of about eighteen, dark hair under a light linen head cloth, simple "
              "woven long-sleeved dress, an early settlement of tents and huts blurred behind.",
    "Iscah": "Iscah, daughter of Haran and sister of Milcah (Genesis 11:29), a young woman of about twenty, dark hair under a pale head cloth, "
             "plain dress, the mud-brick city of Ur of the Chaldeans blurred behind.",
}

AI_SIZE = 700   # square side cut from each 1024x1024 raw file, eyes placed 40% from the top (as race001)
AI = {  # name: eye-centre (x, y) in raw/<name>.png, picked by eye
    "Esther": (524, 370), "Adah": (526, 354), "Mary": (514, 356), "Zeruiah": (518, 340), "Tamar": (520, 330), "Jezebel": (512, 310),
    "Naomi": (518, 390), "Milcah": (522, 360), "Hagar": (508, 390), "Zillah": (496, 320), "Naamah": (516, 330), "Iscah": (510, 415),
}


def gen(names):
    sys.path.insert(0, str(R / "episodes/verse/ai")); import fal
    RAW.mkdir(parents=True, exist_ok=True)
    from concurrent.futures import ThreadPoolExecutor
    def one(n):
        out = RAW / f"{n}.png"
        if out.exists(): print("exists, skipped", n); return
        fal.image(str(out), STYLE + PROMPTS[n], ar="1:1", tag=f"race002_{n}"); print("made", n)
    with ThreadPoolExecutor(4) as ex: list(ex.map(one, names))


def main():
    OUT.mkdir(exist_ok=True)
    for n in FROM_RACE001: shutil.copyfile(R / f"episodes/race001/portraits/{n}.png", OUT / f"{n}.png")
    for n, (ex, ey) in AI.items():
        im = Image.open(RAW / f"{n}.png").convert("RGB"); W, H = im.size; S = AI_SIZE
        l = min(max(ex - S // 2, 0), W - S); t = min(max(ey - int(0.4 * S), 0), H - S)
        im.crop((l, t, l + S, t + S)).resize((512, 512), Image.LANCZOS).save(OUT / f"{n}.png")
        print(n, f"raw/{n}.png", (ex, ey, S))


if __name__ == "__main__":
    gen(sys.argv[2:]) if sys.argv[1:2] == ["gen"] else main()
