#!/usr/bin/env python3
"""Painted thumbnails: ep001 (painted, to match v6) and the 4 'pick the next story' options for the v6 end-card poll.
Each future thumbnail doubles as that episode's own thumbnail/first plate if it wins. Charged to the ep001 $26 cap."""
import pathlib, concurrent.futures as cf, json
import fal
from shots import STYLE, MODERN, ANNA
OUT = pathlib.Path('img/thumbs'); OUT.mkdir(parents=True, exist_ok=True)
COMP = (" Thumbnail composition: the person fills the LEFT 45% of the frame, large and close (head and shoulders to waist), "
        "with a clear readable emotional expression; the RIGHT 55% is a calm, darker, uncluttered background area (space for big title text). "
        "Strong contrast, rich colour, eye-catching at small size.")
T = {
 'thumb_ep001': (["img/R_anna.png"], f"{STYLE}{MODERN} Night, deep blue light: {ANNA} sits on her bed, eyes wet, holding her phone, a hand pressed to her chest, hurt but holding it together; the phone screen glows softly (no legible text).{COMP}"),
 'thumb_worry': ([], f"{STYLE}{MODERN} 3 a.m.: a young woman nurse in her late twenties (light-brown skin, dark hair in a loose bun, teal scrubs) sits up in bed wide awake, knees drawn up, anxious eyes, lit by a bedside lamp and city lights through the window; two small sparrows on the outside window ledge.{COMP}"),
 'thumb_prayer': ([], f"{STYLE}{MODERN} Night in a family kitchen: a tired father in his forties (short brown hair, stubble, grey hoodie) kneels by a kitchen chair, hands folded, looking up with weary, pleading eyes; a pile of opened envelopes on the table, a child's crayon drawing on the fridge, warm lamp.{COMP}"),
 'thumb_alone': ([], f"{STYLE}{MODERN} Evening in a bare new city apartment: a young man in his mid-twenties (Black, short curly hair, olive jacket) sits on the floor among unopened moving boxes eating takeout alone, looking out at a rainy window full of other people's lit windows, quietly lonely.{COMP}"),
 'thumb_doubt': ([], f"{STYLE}{MODERN} Night by a bedroom window: a teenage girl of about sixteen (East Asian, long straight black hair, mustard hoodie) holds a closed Bible against her chest and looks up at the stars with an honest, searching, uncertain expression.{COMP}"),
}
def job(k):
    refs, p = T[k]; out = OUT / f'{k}.png'
    if out.exists(): return 'skip ' + k
    fal.image(str(out), p, refs, ar='16:9', tag=k); return 'img ' + k
with cf.ThreadPoolExecutor(5) as ex:
    for f in cf.as_completed([ex.submit(job, k) for k in T]):
        try: print(f.result(), flush=True)
        except BaseException as e: print('ERR', e, flush=True)
print('ledger', json.load(open('ledger.json'))['total'])
