#!/usr/bin/env python3
"""Vertical (9:16) night scene for a Psalms-for-sleep teaser Short: the same code-drawn valley as night.py (same layers,
palettes, paper texture), recomposed for a phone. The scene is drawn as a wide canvas (CW x CH) with the peaks, cottage,
pines, shore hill and fireflies placed inside a central 9:16 window; each frame that window is cut out at sub-pixel
precision and scaled to 1080x1920 with a slow camera move (push-in and sideways drift) so motion reads on a phone.

Changes against the long video, all for a short phone watch: the picture starts at once (no fade from black), the moon is
larger and sits in the window, more fireflies, the light shifts from dusk towards night over the Short (palette updated
every frame), the vignette is re-centred on the vertical window, and the exposure is lifted for phone screens.
usage: night_short.py EPDIR --range T0 T1 --raw [--fps 30]    raw rgb24 1080x1920 frames to stdout
       night_short.py EPDIR --still T OUT.png"""
import argparse, json, math, pathlib, sys
import numpy as np
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from night import Night, fft_noise

CW, CH = 2276, 1280                 # canvas (s = 1.78); the 9:16 window is 720x1280 at zoom 1
OW, OH = 1080, 1920
WX0 = 0.5                            # window centre, as a share of CW
LAYOUT = dict(
    peaks=[(0.27, 0.47, 0.95, 0.75), (0.20, 0.585, 0.8, 1.05), (0.15, 0.375, 0.75, 0.9), (0.18, 0.77, 0.75, 0.9), (0.12, 0.13, 0.7, 0.8)],
    cottage_x=0.415, bump_x=0.405,
    pines=((0.606, 0.30), (0.627, 0.40), (0.646, 0.27), (0.59, 0.19), (0.352, 0.17), (0.338, 0.24)),
    dip_x=0.63, dip_w=0.05, ff_x=(0.355, 0.645), ff_n=16, ff_seed=7, moon_r=1.15)
PUSH = 0.075                         # push-in over the whole Short (1.0 -> 1.075)
DRIFT = 26.0                         # sideways drift of the window centre over the Short (canvas px)


class NightShort:
    def __init__(self, ep, length):
        self.L = length
        N = Night(ep, CW, CH, timeline=length, pan=0, layout=LAYOUT)
        N.keys = [(0.0, "dusk"), (40.0, "night")]        # dusk -> night over the Short (night.py's 80 s cross-fade)
        N.L = 1e9; N.fade_in = 0.0; N.pal_step = 1 / 30   # no fade in or out; smooth light change
        N.moon_pos = self.moon_pos
        # vignette and paper re-centred on the vertical window (night.py's formula, on the window's shape)
        Y = np.arange(CH, dtype=np.float32)[:, None] / CH; X = np.arange(CW, dtype=np.float32)[None, :]
        ww = CH * 9 / 16
        vy = (Y - 0.46) / 0.78; vx = (X - WX0 * CW) / ww / 0.9
        vig = np.clip(1 - 0.5 * (vx ** 2 + vy ** 2) ** 1.2, 0.45, 1).astype(np.float32)[..., None]
        paper = 0.6 * fft_noise(CH, CW, 0.7, 131) + 0.4 * fft_noise(CH, CW, 1.5, 141)
        N.vig = (vig * (0.97 + 0.06 * paper[..., None])).astype(np.float32)
        self.N = N

    def moon_pos(self, t):
        f = min(max(t / self.L, 0), 1)                    # rises slowly up and to the right, inside the window
        return (0.408 + 0.016 * f) * CW, (0.275 - 0.03 * f) * CH   # below the series tag, glitter path in the lake

    def frame(self, t):
        # exposure lift for phone screens (the long video is watched dim, in a dark room; a Short is seen in a feed):
        # a tanh curve lifts the shadows and mid-tones and rolls off the highlights (moon, window, fireflies) without clipping
        x = self.N.frame(t).astype(np.float32) / 255; x = np.tanh(x * 1.2) / np.tanh(1.2)
        img = Image.fromarray((x * 255 + 0.5).astype(np.uint8))
        f = min(max(t / self.L, 0), 1); e = f * f * (3 - 2 * f)
        z = 1 + PUSH * (0.35 * f + 0.65 * e)
        h = CH / z; w = h * 9 / 16
        cx = WX0 * CW + DRIFT * (e - 0.5); cy = CH * (0.5 + 0.06 * (1 - 1 / z))   # push in slightly towards the lake
        box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
        return np.asarray(img.resize((OW, OH), Image.LANCZOS, box=box))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("episode")
    ap.add_argument("--still", nargs=2); ap.add_argument("--range", nargs=2, type=float); ap.add_argument("--raw", action="store_true")
    ap.add_argument("--fps", type=int, default=30); ap.add_argument("--length", type=float)
    a = ap.parse_args()
    L = a.length or json.loads((pathlib.Path(a.episode) / "build/narration_timings.json").read_text())["duration"]
    R = NightShort(a.episode, L)
    if a.still:
        Image.fromarray(R.frame(float(a.still[0]))).save(a.still[1]); return
    out = sys.stdout.buffer
    for f in range(int(round(a.range[0] * a.fps)), int(round(a.range[1] * a.fps))):
        out.write(R.frame(f / a.fps).tobytes())


if __name__ == "__main__":
    main()
