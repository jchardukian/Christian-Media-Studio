#!/usr/bin/env python3
"""ep005 poll card: the 'Still waiting on God?' choice (Waiting, Abraham and Sarah) needs a painted thumbnail ($0.08).
The other choice reuses deliverables/thumbnails/v6/thumb_alone.jpg (no cost). Text is added by thumbs_text.js."""
import pathlib, json, fal
from shots import STYLE
OUT = pathlib.Path('img/thumbs'); OUT.mkdir(parents=True, exist_ok=True)
COMP = (" Thumbnail composition: the person fills the LEFT 45% of the frame, large and close (head and shoulders to waist), "
        "with a clear readable emotional expression; the RIGHT 55% is a calm, darker, uncluttered background area (space for big title text). "
        "Strong contrast, rich colour, eye-catching at small size.")
P = (f"{STYLE} Present-day American suburb at dusk: a woman in her late thirties (Latina, dark wavy hair in a loose bun, rust-red "
     "knit sweater) sits on her front porch steps holding a mug in both hands, looking up at the first stars in a deep blue evening "
     "sky, patient but weary, still hoping; a porch light glows behind her." + COMP)
out = OUT / 'thumb_waiting.png'
if not out.exists(): fal.image(str(out), P, [], ar='16:9', tag='thumb_waiting')
print('ledger', json.load(open('ledger.json'))['total'])
