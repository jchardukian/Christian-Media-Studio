#!/usr/bin/env python3
"""ep002 poll refresh: worry won, so its end-card slot is refilled with the next backlog topic (habits, Proverbs 6).
The ep002 thumbnail itself reuses deliverables/thumbnails/v6/thumb_worry.jpg (painted Maya, no cost)."""
import pathlib, json, fal
from shots import STYLE, MODERN
OUT = pathlib.Path('img/thumbs'); OUT.mkdir(parents=True, exist_ok=True)
COMP = (" Thumbnail composition: the person fills the LEFT 45% of the frame, large and close (head and shoulders to waist), "
        "with a clear readable emotional expression; the RIGHT 55% is a calm, darker, uncluttered background area (space for big title text). "
        "Strong contrast, rich colour, eye-catching at small size.")
P = (f"{STYLE}{MODERN} 1 a.m. on a living-room couch: a man in his early thirties (South Asian, short black hair, navy t-shirt) "
     "sits in the dark lit only by the glow of the phone in his hand, frustrated and tired, rubbing his brow with his other hand, "
     "caught in the same habit again; an unopened gym bag and a dusty guitar in the shadows behind him.{COMP}").replace('{COMP}', COMP)
out = OUT / 'thumb_habits.png'
if not out.exists(): fal.image(str(out), P, [], ar='16:9', tag='thumb_habits')
print('ledger', json.load(open('ledger.json'))['total'])
