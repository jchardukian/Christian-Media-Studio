#!/usr/bin/env python3
"""ep005 v1 QC fix (owner rule: fix cheap flaws): Sophie's mom read as a teen/sister. Make her clearly mid-forties.
usage: momfix.py ref | img ID... | clip ID...   (originals kept as img/raw/<id>_oldmom.png)"""
import sys, pathlib, shutil
import fal
from shots import SHOTS, STYLE
from shots_short import SHORT3, V
IMG, CLIP, RAW = pathlib.Path('img'), pathlib.Path('clip'), pathlib.Path('img/raw')
MOM_LOOK = ("a mother in her mid-to-late forties, clearly a generation older than her sixteen-year-old daughter: East Asian, "
            "shoulder-length black hair with visible grey strands at the temples, fine smile lines and crow's feet around "
            "her eyes, slightly fuller mature face and build, small earrings, a camel-coloured cardigan over a cream blouse")
def ref():
    fal.image(str(IMG / 'R_mom.png'), STYLE.replace('Cinematic composition, 16:9, full-bleed, one single continuous painting, no borders, no panels. ', '') +
              f" Character reference sheet on a plain cream background, head-to-waist, front and three-quarter views, shown twice side by side: "
              f"Sophie's mom from the reference picture, redrawn as {MOM_LOOK}. Warm, kind expression. Same painting style. Nobody else in the image.",
              [str(IMG / 'R_sophie.png')], tag='R_mom')
def img(sid):
    tall = sid.startswith('g'); src = RAW / f'{sid}_oldmom.png'
    if not src.exists(): shutil.copy(IMG / f'{sid}.png', src)
    base = V if tall else STYLE
    p = (f"{base} Edit the first picture. Keep everything exactly the same: composition, framing, setting, lighting, painting "
         f"style, every other person, and Sophie (the teenage girl in the mustard-yellow hoodie) completely unchanged. Change only "
         f"Sophie's mom (the East Asian woman with her) so she is {MOM_LOOK}, matching the woman in the second reference picture. "
         f"Same pose and position for her. No added people, no text.")
    if sid == 'r4':   # first try changed the youth leader instead: name both women
        p = (f"{base} Edit the first picture. Keep everything exactly the same: composition, the five people at the table "
             f"(including the youth leader, the Black woman with dark curly hair in the teal cardigan, who must stay exactly as she is) "
             f"and the man by the coffee urn. Change only the small East Asian woman standing in the background at the right by the "
             f"coffee urn, holding a cup (Sophie's mom), so she is {MOM_LOOK}, matching the woman in the second reference picture. "
             f"Same pose, size and position for her. No added people, no text.")
    fal.image(str(IMG / f'{sid}.png'), p, [str(src), str(IMG / 'R_mom.png')], ar='9:16' if tall else '16:9', tag=f'{sid} mom fix')
def clip(sid):
    s = next(x for x in SHOTS + SHORT3 if x[0] == sid)
    fal.video(str(CLIP / f'{sid}.mp4'), str(IMG / f'{sid}.png'), s[5], 'std', tag=f'{sid} mom fix')
mode = sys.argv[1]
if mode == 'ref': ref()
else:
    for sid in sys.argv[2:]: (img if mode == 'img' else clip)(sid); print(mode, sid, flush=True)
import json; L = json.load(open('ledger.json')); print(f"ledger total ${L['total']:.2f} / ${L['cap']:.2f}")
