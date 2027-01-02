#!/usr/bin/env python3
"""Code-drawn night landscape for the Psalms-for-sleep videos ($0, no AI pictures).

A painted-looking valley at night, built from layers: sky gradient with a soft painterly texture, slowly turning stars
that twinkle, a faint Milky Way, the moon crossing the sky over the whole video with its halo, two decks of thin clouds
drifting at different speeds (lit where they pass the moon), three ridges in atmospheric perspective with moonlit rims,
drifting mist, a cottage on the hill with a warm window (the channel's gold), a lake that mirrors all of it with moving
ripples and a moon glitter path, a dark shore with reeds and pines, and a few slow fireflies. Everything moves a little on
every frame, so no stretch is ever motionless (owner rule: first 10 s animated, nothing still for more than 5 s).

The look follows the night: dusk -> night -> deep night -> pre-dawn, keyed to the psalm starts in narration_timings.json
and cross-faded over ~80 s. The cottage light goes out as the night deepens.

Rendered at RW x RH (default 1280x720) as raw RGB on stdout or into an ffmpeg pipe; the finishing step scales to 1080p
and burns the captions. usage:
  night.py EPDIR --still T OUT.png [--w 1920 --h 1080]      one frame (previews, thumbnail)
  night.py EPDIR --range T0 T1 --raw                         raw rgb24 frames to stdout (24 fps)"""
import argparse, json, math, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

FPS = 24
ROOT = pathlib.Path(__file__).resolve().parents[2]


def hexc(h):
    h = h.lstrip("#"); return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)


# palette per look (channel navy #0b1022 is the night sky top)
LOOKS = {
    "dusk":    dict(top="#141a3a", mid="#34345a", hor="#8a5a56", low="#b07a5e", stars=0.35, milky=0.0, far="#3b3a5c", mid_r="#272a46",
                    near="#14182a", mist="#6c6886", mist_a=0.30, water="#2a2c4a", window=1.0, flies=0.9, moon="#f3dfc0", cloud="#5a5072",
                    rim=0.55),
    "night":   dict(top="#0b1022", mid="#152048", hor="#2b3a6a", low="#3a4a78", stars=0.85, milky=0.25, far="#1e2850", mid_r="#141b3a",
                    near="#0a0e1e", mist="#3c4c7e", mist_a=0.22, water="#121a38", window=1.0, flies=0.6, moon="#f6f0dc", cloud="#36426e",
                    rim=0.7),
    "deep":    dict(top="#050818", mid="#0a1030", hor="#17214a", low="#1e2a56", stars=1.0, milky=0.55, far="#131b3c", mid_r="#0d132c",
                    near="#06091a", mist="#28345e", mist_a=0.18, water="#0b1028", window=0.0, flies=0.35, moon="#eef0f4", cloud="#28325e",
                    rim=0.6),
    "predawn": dict(top="#0b1232", mid="#1d2756", hor="#4a527e", low="#7a6a7c", stars=0.45, milky=0.1, far="#2a3160", mid_r="#1a2044",
                    near="#0b1024", mist="#5a6490", mist_a=0.30, water="#1a2246", window=0.0, flies=0.15, moon="#f0eee8", cloud="#555a86",
                    rim=0.5),
}
NUM = ("stars", "milky", "mist_a", "window", "flies", "rim")


def look_vec(name):
    L = LOOKS[name]; return {k: (np.float32(v) if k in NUM else hexc(v)) for k, v in L.items()}


def smooth(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


def fft_noise(h, w, beta, seed, sx=1.0, sy=1.0):
    """Periodic 2D noise with a 1/f^beta spectrum, normalised to 0..1 (sx/sy stretch features)."""
    r = np.random.default_rng(seed)
    ky = np.fft.fftfreq(h)[:, None] * sy; kx = np.fft.fftfreq(w)[None, :] * sx
    k = np.sqrt(kx ** 2 + ky ** 2); k[0, 0] = 1
    f = np.fft.fft2(r.standard_normal((h, w))) / k ** beta; f[0, 0] = 0
    n = np.real(np.fft.ifft2(f)).astype(np.float32)
    return (n - n.min()) / (n.max() - n.min())


def ridge(w, seed, base, amp, beta=1.6, sx=1.0, damp=0.25):
    n = 1280; r = np.random.default_rng(seed); k = np.fft.rfftfreq(n); k[0] = 1   # fixed sampling: same shape at any size
    f = (r.standard_normal(len(k)) + 1j * r.standard_normal(len(k))) / (k * sx) ** beta; f[0] = 0; f[k > 0.08] *= damp
    y = np.fft.irfft(f, n); y = (y - y.min()) / (y.max() - y.min()); y = np.interp(np.linspace(0, n, w, endpoint=False), np.arange(n), y)
    return base - amp * y


class Night:
    def __init__(self, ep, W=1280, H=720, timeline=None, pan=0, layout=None):
        """W x H is the canvas; with pan > 0 the output is (W - 2*pan) wide and the view drifts slowly sideways across
        the canvas (sub-pixel, +-pan px over ~3.5 min): a calm camera drift so the whole picture is alive.
        layout (opt-in, teaser Short 2026-12-13): overrides for the scene's placements (peaks, pines, cottage_x, bump_x,
        dip_x, dip_w, ff_x, ff_n, moon_r); without it the scene is exactly the long video's."""
        LY = layout or {}; self.fade_in, self.fade_out, self.pal_step = 0.6, 18.0, 0.5
        self.W, self.H = W, H; s = H / 720; self.s = s; self.pan = pan; self.OW = W - 2 * pan
        if timeline is None:
            T = json.loads((pathlib.Path(ep) / "build/narration_timings.json").read_text())
        else:   # preview timeline: four equal looks over the given length
            T = {"duration": timeline, "beats": [{"start": timeline * i / 4, "look": n} for i, n in enumerate(("dusk", "night", "deep", "predawn"))]}
        self.L = T["duration"]
        # look keyframes: each psalm's look starts in the gap before it
        keys = []
        for b in T["beats"]:
            if not keys or b["look"] != keys[-1][1]:
                keys.append((max(0.0, b["start"] - 3.0), b["look"]))
        self.keys = keys
        r = np.random.default_rng(11)
        X = np.arange(W, dtype=np.float32); Y = np.arange(H, dtype=np.float32)
        self.wl = int(0.655 * H)                                   # water line
        # ---- ridges (static masks, 2x supersampled through PIL for smooth edges)
        def mask_from(yline, extra=None):
            ss = 2; im = Image.new("L", (W * ss, H * ss), 0); d = ImageDraw.Draw(im)
            xs = np.linspace(0, W, len(yline)) * ss
            d.polygon([(0, H * ss)] + [(float(x), float(y) * ss) for x, y in zip(xs, yline)] + [(W * ss, H * ss)], fill=255)
            if extra: extra(d, ss)
            return np.asarray(im.resize((W, H), Image.LANCZOS), np.float32) / 255
        # back range: a few distinct peaks (height, position, steepness) with fractal detail on the ridge line
        PEAKS = LY.get("peaks", [(0.29, 0.43, 0.95, 0.70), (0.21, 0.61, 0.8, 1.05), (0.18, 0.77, 0.75, 0.9), (0.12, 0.13, 0.7, 0.8), (0.10, 0.94, 0.8, 0.7)])
        def peak(hgt, px, sl_l, sl_r):
            d = (X - px * W) / W; sl = np.where(d < 0, sl_l, sl_r)
            return 0.62 * H - hgt * H + (np.abs(d) ** 0.82) * sl * H * 0.62     # slightly concave flanks
        prof = np.stack([peak(*p_) for p_ in PEAKS]); self._prof = prof
        self.peak_k = np.argmin(prof, 0); self.peaks = PEAKS
        self.back_y = prof.min(0) + ridge(W, 13, 0, 0.05 * H, 1.15, 1.0, 1.0) + 0.025 * H
        self.far_y = ridge(W, 3, 0.615 * H, 0.09 * H, 1.7, 1.0)
        self.mid_y = ridge(W, 8, 0.655 * H, 0.085 * H, 1.5, 0.8) - 0.03 * H * np.exp(-((X - LY.get("bump_x", 0.24) * W) / (0.2 * W)) ** 2)
        hx = int(LY.get("cottage_x", 0.25) * W); hy = float(self.mid_y[hx])
        self.cottage = (hx, hy)
        def cottage(d, ss):
            u = 1.0 * s * ss; x0, y0 = hx * ss, (hy + 2 * s) * ss
            d.polygon([(x0 - 15 * u, y0), (x0 - 15 * u, y0 - 13 * u), (x0 - 1 * u, y0 - 25 * u), (x0 + 13 * u, y0 - 13 * u), (x0 + 13 * u, y0)], fill=255)
            d.rectangle([x0 + 5 * u, y0 - 27 * u, x0 + 9 * u, y0 - 17 * u], fill=255)   # chimney
            for k in range(5):                                                             # a few round trees beside it
                tx = x0 + (22 + 9 * k) * u * (1 if k % 2 else -1.4); ty = y0 + 1 * u; rr = (6 + 2 * (k % 3)) * u
                d.ellipse([tx - rr, ty - 2.6 * rr, tx + rr, ty], fill=255)
        def treeline(d, ss):   # small conifers along the far hills, thinning out in places
            rr = np.random.default_rng(17); x = 0.0
            while x < W:
                x += rr.uniform(1.5, 4.5) * s
                if math.sin(x / W * 9.0 + 1.3) + 0.3 * rr.standard_normal() < -0.35: continue
                yb = float(np.interp(x, X, self.far_y)) + 2 * s; h = rr.uniform(5, 13) * s; wd = h * rr.uniform(0.22, 0.32)
                d.polygon([((x - wd) * ss, yb * ss), (x * ss, (yb - h) * ss), ((x + wd) * ss, yb * ss)], fill=255)
        self.m_back = mask_from(self.back_y)
        self.m_far = mask_from(self.far_y, treeline)
        self.m_mid = mask_from(self.mid_y, cottage)
        self.m_mid[self.wl:] = 1.0                                    # below water line the mid layer is replaced by water
        # moonlit rims: a thin band just under each ridge top (light from above)
        def rim(m):
            g = np.clip(m - np.roll(m, int(4 * s), axis=0), 0, 1); return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.0 * s)), np.float32) / 255
        self.rim_back, self.rim_far, self.rim_mid = rim(self.m_back), rim(self.m_far), rim(self.m_mid)
        # vertical shading inside the ridges (lighter at the top, painterly texture)
        tex = fft_noise(H, W, 1.3, 21, 3.0, 1.0)
        self.tex = (0.88 + 0.24 * tex)[..., None]
        # mountain faces: each peak's left face catches the moonlight, its right face is in shadow; the crease runs down
        # from the summit and softens with depth, with faint gullies from the painterly texture (classic painted range)
        wk = np.exp(-(prof - prof.min(0)) / (0.07 * H)); wk /= wk.sum(0)      # soft blend where two peaks meet in a valley
        down = np.clip(Y[:, None] - self.back_y[None, :], 0, None)            # pixels below the ridge line
        side = np.zeros((H, W), np.float32)
        for k_, (p_, lean) in enumerate(zip(PEAKS, (0.45, -0.35, 0.3, -0.3, 0.35))):   # creases lean as they run down
            side += wk[k_][None, :] * np.tanh((X[None, :] - p_[1] * W - lean * down) / (9 * s))
        depth = np.clip((Y[:, None] - self.back_y[None, :]) / (0.22 * H), 0, 1)
        gul = fft_noise(H, W, 1.4, 23, 1.0, 5.0) - 0.5
        fac = (-side * (1 - depth) ** 1.2 + 0.5 * gul * (1 - depth))
        fac = np.asarray(Image.fromarray(np.clip((fac + 1) * 127.5, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4.0 * s)), np.float32) / 127.5 - 1
        self.shade_back = (np.clip(1.06 - 0.4 * (Y[:, None] - self.back_y[None, :]) / (0.2 * H), 0.72, 1.06) * (1 + 0.14 * fac))[..., None].astype(np.float32)
        self.shade_far = np.clip(1.15 - 0.55 * (Y[:, None] - self.far_y[None, :]) / (0.2 * H), 0.6, 1.15)[..., None].astype(np.float32)
        self.shade_mid = np.clip(1.1 - 0.5 * (Y[:, None] - self.mid_y[None, :]) / (0.1 * H), 0.65, 1.1)[..., None].astype(np.float32)
        # ---- foreground shore with reeds and pines
        shore = 0.835 * H + 0.04 * H * np.sin(X / W * 2.3 + 0.7) + 0.012 * H * np.sin(X / W * 9.1)
        shore -= 0.11 * H * np.exp(-((X - LY.get("dip_x", 0.92) * W) / (LY.get("dip_w", 0.12) * W)) ** 2)
        def fg_extra(d, ss):
            rr = np.random.default_rng(5)
            for _ in range(int(260 * W / 1280)):                     # reeds and grass blades along the shore
                x = rr.uniform(0, W); y0 = np.interp(x, X, shore) + rr.uniform(0, 6) * s; hgt = rr.uniform(8, 34) * s * (1.4 if rr.random() < 0.2 else 1)
                lean = rr.uniform(-6, 6) * s
                d.polygon([((x - 1.3 * s) * ss, y0 * ss), ((x + lean) * ss, (y0 - hgt) * ss), ((x + 1.3 * s) * ss, y0 * ss)], fill=255)
            for (px, ph) in LY.get("pines", ((0.885, 0.34), (0.94, 0.42), (0.975, 0.29), (0.83, 0.22), (0.05, 0.2), (0.02, 0.27))):   # pines
                x = px * W; base = np.interp(x, X, shore) + 4 * s; top = base - ph * H; tiers = 11
                for k in range(tiers):
                    f = k / tiers; yk = top + (base - top) * f * 0.92; wk = (4 + 0.12 * ph * H * f) * s ** 0 * (0.8 + 0.4 * rr.random())
                    d.polygon([(x * ss, (yk - 0.05 * ph * H) * ss), ((x - wk) * ss, (yk + 0.075 * ph * H) * ss), ((x + wk) * ss, (yk + 0.075 * ph * H) * ss)], fill=255)
                d.rectangle([(x - 2 * s) * ss, (base - 0.1 * ph * H) * ss, (x + 2 * s) * ss, base * ss], fill=255)
        self.m_fg = mask_from(shore, fg_extra)
        self.shore = shore
        # ---- sky texture, milky way, vignette
        self.sky_tex = (0.94 + 0.12 * fft_noise(H, W, 1.8, 31, 1.0, 1.0))[..., None]
        mw = fft_noise(H, W, 1.2, 41, 1.0, 1.0); band = np.exp(-(((Y[:, None] - 0.62 * H) * 0.8 + (X[None, :] - 0.5 * W) * 0.55) / (0.12 * H)) ** 2)
        self.milky = (np.clip(mw - 0.35, 0, 1) * band * 0.22).astype(np.float32)[..., None] * hexc("#c8cfe8")
        OX = np.arange(W - 2 * pan, dtype=np.float32)
        vy = (Y[:, None] / H - 0.48) / 0.75; vx = (OX[None, :] / (W - 2 * pan) - 0.5) / 0.85
        self.vig = np.clip(1 - 0.55 * (vx ** 2 + vy ** 2) ** 1.2, 0.45, 1).astype(np.float32)[..., None]
        self.Yn = (Y / H)[:, None]
        # ---- stars: positions in a sky that slowly turns about a pole above the frame (15 deg/hour, the real rate)
        n = int(620 * W * H / (1280 * 720))
        self.pole = np.array([0.82 * W, -0.75 * H])
        px, py = r.uniform(-0.15, 1.15, n) * W, (r.uniform(0, 1, n) ** 1.5) * 0.7 * H   # a margin so stars drift in and out
        self.s_ang = np.arctan2(py - self.pole[1], px - self.pole[0]); self.s_rad = np.hypot(px - self.pole[0], py - self.pole[1])
        self.s_b = (r.pareto(2.2, n) * 0.5 + 0.3).clip(0, 2.2).astype(np.float32)
        self.s_w = r.uniform(0.5, 2.2, n); self.s_ph = r.uniform(0, 2 * np.pi, n); self.s_amp = r.uniform(0.15, 0.45, n)
        self.s_col = np.stack([r.uniform(0.85, 1, n), r.uniform(0.88, 1, n), np.ones(n)], 1).astype(np.float32)
        # ---- moon sprites
        R = 17 * s * LY.get("moon_r", 1.0); self.moonR = R; g = int(R * 2 + 6)
        yy, xx = np.mgrid[-g:g + 1, -g:g + 1].astype(np.float32); self.mg = g
        self.m_dist = np.sqrt(xx ** 2 + yy ** 2)
        mar = fft_noise(2 * g + 1, 2 * g + 1, 1.4, 51)
        self.m_body = (0.82 + 0.18 * mar) * (0.84 + 0.16 * np.sqrt(np.clip(1 - (self.m_dist / R) ** 2, 0, 1)))   # soft limb, no dark ring
        G = int(420 * s); yy, xx = np.mgrid[-G:G + 1, -G:G + 1].astype(np.float32); dd = np.sqrt(xx ** 2 + yy ** 2)
        halo = 0.22 * np.exp(-(dd / (42 * s)) ** 2) + 0.10 * np.exp(-(dd / (120 * s)) ** 2) + 0.045 * np.exp(-(dd / (210 * s)) ** 2)
        self.halo = np.clip(halo - halo[0, G], 0, None).astype(np.float32)   # zero at the sprite edge: no box seams
        self.G = G
        # ---- clouds and mist (periodic textures, scrolled)
        self.cl1 = fft_noise(int(0.5 * H), 2 * W, 1.9, 61, 4.0, 1.0); self.cl2 = fft_noise(int(0.4 * H), 2 * W, 1.8, 71, 5.0, 1.0)
        self.mist1 = fft_noise(int(0.16 * H), 2 * W, 1.7, 81, 6.0, 1.0); self.mist2 = fft_noise(int(0.2 * H), 2 * W, 1.6, 91, 6.0, 1.0)
        self.glit = fft_noise(H - self.wl, W, 1.0, 101, 3.0, 1.0); self.glit2 = fft_noise(H - self.wl, W, 1.0, 111, 3.0, 1.0)
        # ---- fireflies (slow lissajous paths over the shore)
        fx0, fx1 = LY.get("ff_x", (0.08, 0.92)); rf = np.random.default_rng(LY["ff_seed"]) if "ff_seed" in LY else r
        self.ff = [(rf.uniform(fx0, fx1) * W, rf.uniform(0.74, 0.93) * H, rf.uniform(20, 60) * s, rf.uniform(8, 20) * s, rf.uniform(0.03, 0.07),
                    rf.uniform(0.04, 0.09), rf.uniform(0, 6.3), rf.uniform(0.6, 1.3), rf.uniform(0, 6.3)) for _ in range(LY.get("ff_n", 9))]
        yy, xx = np.mgrid[-8:9, -8:9].astype(np.float32); self.ff_spr = np.exp(-(xx ** 2 + yy ** 2) / (2 * (2.2 * s) ** 2)).astype(np.float32)
        # ---- precomputed pieces for the fast frame path
        rows = lambda m: int(np.argmax(m.max(axis=1) > 1e-3))
        self.r_back = rows(self.m_back); self.r_mid = rows(self.m_mid); self.r_fg = rows(self.m_fg)
        self.sky_rows = int(np.ceil(max(self.back_y.max(), self.far_y.max()))) + 2
        self.cl_env = {h: (np.sin(np.linspace(0, np.pi, h))[:, None] ** 1.5).astype(np.float32) for h in (self.cl1.shape[0], self.cl2.shape[0])}
        h1, h2 = self.mist1.shape[0], self.mist2.shape[0]
        self.mist1_y = int(self.far_y.max() - 0.6 * h1); self.mist2_y = self.wl - int(0.35 * h2)
        self.mist_env1 = (np.sin(np.linspace(0, np.pi, h1))[:, None] ** 2).astype(np.float32)
        self.mist_env2 = (np.sin(np.linspace(0, np.pi, h2))[:, None] ** 2).astype(np.float32)
        Hw = H - self.wl; j = np.arange(Hw, dtype=np.float32)[:, None]; d = j / Hw; xs = np.arange(W, dtype=np.float32)[None, :]
        self.wj, self.wd, self.wx = j, d, xs
        self.amp_x = ((0.4 + 5.0 * d) * s).astype(np.float32); self.amp_y = ((0.3 + 2.0 * d) * s).astype(np.float32)
        self.ph1 = (xs * 0.021 / s + j * 0.55 / s * (1 - 0.5 * d)).astype(np.float32); self.ph2 = (xs * 0.009 / s - j * 0.23 / s).astype(np.float32)
        self.ph3 = (j * 0.8 / s + xs * 0.004 / s).astype(np.float32); self.src_y0 = (self.wl - 1 - j * 0.85).astype(np.float32)
        self.fres = (0.62 - 0.22 * d)[..., None].astype(np.float32); self.col_w = (8 * s + 60 * s * d).astype(np.float32)
        self.gl_fall = (0.35 + 0.65 * (1 - d)).astype(np.float32)
        r_ = int(26 * s); yy, xx = np.mgrid[-r_:r_ + 1, -r_:r_ + 1]
        win = np.exp(-(xx ** 2 + yy ** 2) / (2 * (7 * s) ** 2)) * 0.30; win[(abs(xx) <= 2.2 * s) & (abs(yy) <= 2.6 * s)] = 1.0
        self.win = win.astype(np.float32); self.gold = hexc("#f2c14e") * 0.85; self.fly = hexc("#f6d27a")
        self.dither = (np.random.default_rng(3).random((H, self.OW, 1), np.float32) - 0.5)
        # paper/canvas texture, fixed to the screen like a painting's surface (fine grain + soft blotches, about +-3%)
        paper = 0.6 * fft_noise(H, self.OW, 0.7, 131) + 0.4 * fft_noise(H, self.OW, 1.5, 141)
        self.vig = (self.vig * (0.97 + 0.06 * paper[..., None])).astype(np.float32)
        self._cache_t = None

    # ---------------------------------------------------------------- palette over time
    def palette(self, t):
        XF = 80.0; ks = self.keys
        for k in range(1, len(ks)):
            s = ks[k][0]
            if s - XF / 2 <= t < s + XF / 2:
                w = smooth((t - (s - XF / 2)) / XF); a, b = look_vec(ks[k - 1][1]), look_vec(ks[k][1])
                return {q: a[q] * (1 - w) + b[q] * w for q in a}
        cur = ks[0][1]
        for s, name in ks:
            if t >= s: cur = name
        return look_vec(cur)

    def moon_pos(self, t):
        f = min(max(t / self.L, 0), 1); x = (0.16 + 0.68 * f) * self.W
        y = (0.42 - 0.30 * math.sin(math.pi * (0.1 + 0.8 * f))) * self.H
        return x, y

    def statics(self, P):
        """Everything that depends only on the palette, recomputed every 0.5 s: the sky gradient (rows above the
        ridges) and the ridges/shore as premultiplied layers (colour, alpha), cropped to the rows they cover."""
        H, wl = self.H, self.wl; ys = self.sky_rows
        y = self.Yn[:ys, 0]; stops = [(0.0, P["top"]), (0.32, P["mid"]), (0.56, P["hor"]), (0.66, P["low"]), (1.0, P["low"])]
        g = np.stack([np.interp(y, [q for q, _ in stops], [c[i] for _, c in stops]) for i in range(3)], 1).astype(np.float32)[:, None, :]
        sky = (g * self.sky_tex[:ys] + self.milky[:ys] * P["milky"]).astype(np.float32)
        back_c = P["far"] * 0.62 + P["hor"] * 0.22 + P["mid"] * 0.16
        r0 = self.r_back
        back = back_c * self.tex[r0:wl] * self.shade_back[r0:wl] + self.rim_back[r0:wl, :, None] * P["moon"] * 0.06 * P["rim"]
        far = P["far"] * self.tex[r0:wl] * self.shade_far[r0:wl] + self.rim_far[r0:wl, :, None] * P["moon"] * 0.035 * P["rim"]
        mb, mf = self.m_back[r0:wl, :, None], self.m_far[r0:wl, :, None]
        far = far * 0.86                                                         # nearer hills darker than the range
        C1 = back * mb; A1 = mb; C1f = far * mf; A1f = mf                        # premultiplied; the mist goes between
        r2 = self.r_mid; mm = self.m_mid[r2:wl, :, None]
        C2 = (P["mid_r"] * self.tex[r2:wl] * self.shade_mid[r2:wl] + self.rim_mid[r2:wl, :, None] * P["moon"] * 0.03 * P["rim"]) * mm
        r3 = self.r_fg; mg = self.m_fg[r3:, :, None]
        C3 = P["near"] * (0.9 + 0.1 * self.tex[r3:]) * mg
        f32 = lambda x: np.ascontiguousarray(x, np.float32)
        return dict(sky=f32(sky), C1=f32(C1), A1=f32(1 - A1), C1f=f32(C1f), A1f=f32(1 - A1f), C2=f32(C2), A2=f32(1 - mm), C3=f32(C3), A3=f32(1 - mg))

    def halo_at(self, mx, my):
        """Full-frame moon halo (rows above the water line), cached: the moon moves ~0.2 px/s."""
        key = (round(mx), round(my))
        if getattr(self, "_halo_key", None) != key:
            H, W, G = self.wl, self.W, self.G; ix, iy = key; h = np.zeros((H, W), np.float32)
            ya, yb, xa, xb = max(0, iy - G), min(H, iy + G + 1), max(0, ix - G), min(W, ix + G + 1)
            if ya < yb and xa < xb: h[ya:yb, xa:xb] = self.halo[ya - iy + G: yb - iy + G, xa - ix + G: xb - ix + G]
            self._halo_key, self._halo = key, h
        return self._halo

    # ---------------------------------------------------------------- one frame
    def frame(self, t):
        W, H, s, wl = self.W, self.H, self.s, self.wl
        if self._cache_t is None or abs(t - self._cache_t) >= self.pal_step:
            self._cache_t = t; self.P = self.palette(t); self.st = self.statics(self.P)
        P, S = self.P, self.st
        img = np.zeros((H, W, 3), np.float32)   # zeros, not empty: reused memory can hold NaN bit patterns
        ys = self.sky_rows; sky = img[:ys]; sky[:] = S["sky"]
        # stars (turning sky, twinkle); hidden behind the ridges by the compositing below
        ang = self.s_ang + t * (2 * np.pi / 86400)
        sx = self.pole[0] + self.s_rad * np.cos(ang); sy = self.pole[1] + self.s_rad * np.sin(ang)
        ok = (sx >= 0) & (sx < W - 1) & (sy >= 0) & (sy < ys - 1)
        b = self.s_b * (1 - self.s_amp + self.s_amp * np.sin(self.s_w * t + self.s_ph)) * P["stars"]
        b = b * np.clip((sy / H) * -2.2 + 1.35, 0.25, 1)
        x0, y0 = np.floor(sx[ok]).astype(np.int64), np.floor(sy[ok]).astype(np.int64); fx, fy = sx[ok] - x0, sy[ok] - y0; bb = b[ok]
        idx = np.concatenate([(y0 + dy) * W + x0 + dx for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1))])
        wts = np.concatenate([bb * (1 - fx) * (1 - fy), bb * fx * (1 - fy), bb * (1 - fx) * fy, bb * fx * fy])
        lo, hi = idx.min(), idx.max() + 1
        acc = np.bincount(idx - lo, weights=wts, minlength=hi - lo).astype(np.float32)
        flat = sky.reshape(-1, 3); flat[lo:hi] += acc[:, None] * hexc("#eef1ff")
        # moon halo + disc
        mx, my = self.moon_pos(t); halo = self.halo_at(mx, my)
        sky += halo[:ys, :, None] * P["moon"]
        g = self.mg; R = self.moonR; ix, iy = int(mx), int(my)
        cov = np.clip(R + 0.5 - np.sqrt((np.arange(-g, g + 1)[None, :] + ix - mx) ** 2 + (np.arange(-g, g + 1)[:, None] + iy - my) ** 2), 0, 1)
        sl = img[iy - g: iy + g + 1, ix - g: ix + g + 1]
        sl[:] = sl * (1 - cov[..., None]) + cov[..., None] * (self.m_body[..., None] * P["moon"] * 0.95)
        # clouds: two decks drifting at different speeds, lit near the moon
        for tex, y_0, spd, amax, thr in ((self.cl1, 0.03, 3.4, 0.55, 0.50), (self.cl2, 0.22, 5.5, 0.5, 0.53)):
            h = tex.shape[0]; off = t * spd * s; i0 = int(off) % (2 * W); fr = off - int(off)
            cols = (np.arange(W) + i0) % (2 * W); c = tex[:, cols] * (1 - fr) + tex[:, (cols + 1) % (2 * W)] * fr
            a = smooth((c - thr) / 0.25) * amax * self.cl_env[h]
            yy = int(y_0 * H); reg = img[yy:yy + h]
            col = P["cloud"] * (0.75 + 0.5 * c[..., None]) + halo[yy:yy + h, :, None] * 2.2 * P["moon"]
            a = a[..., None]; reg *= (1 - a); reg += a * col
        # back + far hills, mist, mid hill with cottage (all above the water line)
        r0 = self.r_back; reg = img[r0:wl]; reg *= S["A1"]; reg += S["C1"]
        h = self.mist1.shape[0]; yy = self.mist1_y; off = t * 1.6 * s; i0 = int(off) % (2 * W)
        a = (self.mist1[:, (np.arange(W) + i0) % (2 * W)] * self.mist_env1 * (P["mist_a"] * 1.6))[..., None]
        reg = img[yy:yy + h]; reg *= (1 - a); reg += a * P["mist"]
        reg = img[r0:wl]; reg *= S["A1f"]; reg += S["C1f"]
        r2 = self.r_mid; reg = img[r2:wl]; reg *= S["A2"]; reg += S["C2"]
        # cottage window: warm gold with a slow candle flicker; it goes out as the night deepens
        hx, hy = self.cottage; wv = float(P["window"])
        if wv > 0.01:
            fl = 0.9 + 0.06 * math.sin(t * 1.7) + 0.04 * math.sin(t * 4.3 + 1)
            wx, wy = int(hx - 6 * s), int(hy - 6 * s); r_ = self.win.shape[0] // 2
            img[wy - r_: wy + r_ + 1, wx - r_: wx + r_ + 1] += (self.win * (wv * fl))[..., None] * self.gold
        # lake: mirror of everything above the water line, rippled, darkened, with a glitter path under the moon
        Hw = H - wl; j, d, xs = self.wj, self.wd, self.wx
        dx = self.amp_x * (0.6 * np.sin(self.ph1 - 0.8 * t) + 0.4 * np.sin(self.ph2 + 0.5 * t))
        dy = self.amp_y * np.sin(self.ph3 - 0.6 * t)
        src = np.clip(self.src_y0 + dy, 0, wl - 1).astype(np.intp) * W + np.clip(xs + dx, 0, W - 1).astype(np.intp)
        water = np.take(img.reshape(-1, 3), src, axis=0)
        water *= self.fres; water += P["water"] * 0.35
        off = t * 2.5 * s; i0 = int(off) % W
        sp = self.glit[:, (np.arange(W) + i0) % W] * self.glit2[:, (np.arange(W) - i0) % W]
        gx = np.exp(-((xs - mx) / self.col_w) ** 2)
        mv = float(np.clip((wl - my) / (0.12 * H), 0, 1))
        glitter = np.clip(sp - 0.33, 0, 1) * gx * self.gl_fall * (2.2 * mv * 0.55)
        water += glitter[..., None] * P["moon"]
        img[wl:] = water
        # mist on the water
        h = self.mist2.shape[0]; yy = self.mist2_y; off = t * 2.4 * s; i0 = int(off) % (2 * W)
        a = (self.mist2[:, (np.arange(W) - i0) % (2 * W)] * self.mist_env2 * (P["mist_a"] * 1.3))[..., None]
        reg = img[yy:yy + h]; reg *= (1 - a); reg += a * P["mist"]
        # foreground shore
        r3 = self.r_fg; reg = img[r3:]; reg *= S["A3"]; reg += S["C3"]
        # fireflies
        fv = float(P["flies"])
        if fv > 0.01:
            for (x0_, y0_, ax, ay, wx_, wy_, ph, pw, pp) in self.ff:
                x = x0_ + ax * math.sin(wx_ * t + ph); y = y0_ + ay * math.sin(wy_ * t + ph * 1.7)
                a = fv * 0.55 * max(0.0, math.sin(t * 2 * math.pi / (5.5 / pw) + pp)) ** 2
                if a < 0.01: continue
                xi, yi = int(x), int(y)
                if 8 <= xi < W - 9 and 8 <= yi < H - 9:
                    img[yi - 8: yi + 9, xi - 8: xi + 9] += (self.ff_spr * a)[..., None] * self.fly
        # slow camera drift across the canvas (sub-pixel), then vignette + paper, fade in/out, dither, 8 bit
        if self.pan:
            x = self.pan * (1 + 0.95 * math.sin(2 * math.pi * t / 210.0)); x0 = int(x); fr = np.float32(x - x0); OW = self.OW
            img = img[:, x0:x0 + OW] * (1 - fr) + img[:, x0 + 1:x0 + 1 + OW] * fr
        f = min(1.0, t / self.fade_in if self.fade_in > 0 else 1.0) * min(1.0, max(0.0, (self.L - t) / self.fade_out))
        img *= self.vig * (255 * f); img += self.dither
        np.clip(img, 0, 255, out=img)
        return img.astype(np.uint8)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("episode")
    ap.add_argument("--still", nargs=2); ap.add_argument("--range", nargs=2, type=float); ap.add_argument("--raw", action="store_true")
    ap.add_argument("--preview", type=float, help="no timings yet: preview timeline of this length (s)")
    ap.add_argument("--pan", type=int, default=0, help="canvas margin for the slow camera drift (output is w-2*pan wide)")
    ap.add_argument("--w", type=int, default=1280); ap.add_argument("--h", type=int, default=720)
    a = ap.parse_args()
    N = Night(a.episode, a.w, a.h, a.preview, a.pan)
    if a.still:
        Image.fromarray(N.frame(float(a.still[0]))).save(a.still[1]); return
    t0, t1 = a.range; out = sys.stdout.buffer
    f0, f1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    for f in range(f0, f1):
        out.write(N.frame(f / FPS).tobytes())


if __name__ == "__main__":
    main()
