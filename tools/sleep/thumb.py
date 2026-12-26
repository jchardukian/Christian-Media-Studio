#!/usr/bin/env python3
"""$0 code-drawn thumbnail (1280x720) for a Psalms-for-sleep video, in the channel's thumbnail style
(deliverables/thumbnails/v6: heavy Nunito Black capitals, cream line + gold line, dark navy outline and soft shadow).
The picture is the video's own night scene (tools/sleep/night.py), lifted a little for small screens.
usage: thumb.py OUT.jpg [LINE1] [LINE2] [KICKER]"""
import pathlib, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import night
ROOT = pathlib.Path(__file__).resolve().parents[2]
out = sys.argv[1]; l1 = sys.argv[2] if len(sys.argv) > 2 else "PSALMS"; l2 = sys.argv[3] if len(sys.argv) > 3 else "FOR SLEEP"
kick = sys.argv[4] if len(sys.argv) > 4 else "1 HOUR OF CALM SCRIPTURE"
W, H = 1280, 720
N = night.Night(None, W, H, 3600)
N.moon_pos = lambda t: (0.79 * W, 0.2 * H)
N.ff = N.ff[:4]
img = N.frame(1500.0).astype(np.float32) / 255
img = np.clip(img * 1.45 + 0.015, 0, 1)                       # thumbnails are seen small and bright: lift the night
im = Image.fromarray((img * 255).astype(np.uint8)).convert("RGBA")
# soft navy scrim on the left so the words sit on calm dark sky
sc = Image.new("L", (W, H), 0); d = ImageDraw.Draw(sc)
for x in range(W):
    d.line([(x, 0), (x, H)], fill=int(150 * max(0, 1 - x / (0.62 * W)) ** 1.6))
navy = Image.new("RGBA", (W, H), (11, 16, 34, 255)); im = Image.composite(navy, im, sc)
F = str(ROOT / "assets/fonts/NunitoBlack-static.ttf")
def text(layer, xy, s, size, fill, stroke=10):
    f = ImageFont.truetype(F, size)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0] + 4, xy[1] + 7), s, font=f, fill=(5, 8, 20, 200), stroke_width=stroke, stroke_fill=(5, 8, 20, 200))
    layer.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(layer).text(xy, s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(20, 26, 51, 255))
text(im, (70, 170), l1, 150, (251, 243, 228, 255))
text(im, (70, 330), l2, 132, (242, 193, 78, 255))
f = ImageFont.truetype(F, 34); tw = ImageDraw.Draw(im).textlength(kick, font=f)
pill = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
pd.rounded_rectangle([70, 500, 70 + tw + 44, 558], radius=29, fill=(11, 16, 34, 210), outline=(242, 193, 78, 230), width=3)
pd.text((92, 506), kick, font=f, fill=(251, 243, 228, 255)); im.alpha_composite(pill)
im.convert("RGB").save(out, quality=92); print(out)
