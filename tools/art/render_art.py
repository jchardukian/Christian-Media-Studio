#!/usr/bin/env python3
"""Paintings Explained: code-drawn motion over one public-domain painting, at $0 (Pillow + numpy + ffmpeg).

Reads EPDIR/shots.json (shot list, parallax layers, callouts) and the narration timings/words in EPDIR/build, and
writes EPDIR/build/track.mp4 (1080x1920, 30 fps, picture only). The text frame (series tag, hook label, scripture cards,
word captions) is laid over it by tools/art/finish.sh with the verse Shorts' engine overlay, so the look matches them.

What moves (owner rule: first 10 s fully animated, never a still > 5 s; detail crops <= 4 s each):
  * camera: every shot is an eased push / pan / rotate between two views of the painting. The easing keeps 35 % linear
    speed, so the camera never stops, even at a shot's ends; a shot keeps moving through the cross-dissolve into the next.
  * 2.5D parallax: hand-drawn, feathered polygon masks cut the painting into depth layers. Each layer is moved with its
    own extra push and offset, over a background plate in which the cut-outs were filled (normalized-convolution blur
    fill), so the figures separate from the ground as the camera moves.
  * light and dust: soft light rays that drift and breathe, and two depths of drifting gold dust (as in tools/race).
  * callouts in painting coordinates (they follow the camera): ring (drawn on), glow, arrow (drawn on), label pill;
    screen-fixed: tag pill (e.g. "ONE READING"), credit plate (title / artist / date / museum).
  * vignette and film grain (grain changes every frame).

shots.json (coordinates are fractions of the painting's width (x) and height (y); h = the view's height as a fraction of
the painting's height, so h 1.0 shows the full height; rot in degrees):
 {"painting": "episodes/art/a002/img/painting.jpg", "max_px": 6000,
  "layers": [{"name": "woman", "depth": 1.0, "poly": [[x, y], ...], "feather": 0.012}],   # back to front
  "shots": [{"t": 0.0, "a": [cx, cy, h, rot], "b": [cx, cy, h, rot], "par": [dx, dy], "zpar": 0.05, "xf": 0.22, "note": ""}],
  "callouts": [{"type": "ring", "t0": 2.0, "t1": 4.0, "at": [x, y], "r": 0.06, "label": "SHAVED HEAD", "lpos": [dx, dy]}],
  "rays": {"from": [0.15, -0.1], "strength": 0.16}, "dust": 90}
Times may be numbers or word anchors "regex#k+off" (case-sensitive) (k-th caption word matching regex, from words.json), e.g. "dragon#2-0.3".
A shot runs from its t to the next shot's t (the last to the end). usage: render_art.py EPDIR [--from S --to S] [--stills 3,8]
"""
import argparse, json, math, pathlib, re, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

Image.MAX_IMAGE_PIXELS = None
ROOT = pathlib.Path(__file__).resolve().parents[2]
W, H, FPS = 1080, 1920, 30
GOLD, CREAM, NAVY = (242, 193, 78), (251, 243, 228), (11, 16, 34)
FONTS = ROOT / "assets/fonts"


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease(p): return 0.65 * smooth(p) + 0.35 * clamp(p)        # never fully still: 35 % linear speed at the ends
def ramp(t, a, b): return smooth((t - a) / (b - a)) if b != a else float(t >= a)
def font(name, size): return ImageFont.truetype(str(FONTS / name), size)


def resolve_time(v, words):
    if isinstance(v, (int, float)): return float(v)
    m = re.match(r"^(.+?)#(\d+)([+-][\d.]+)?$", v) or re.match(r"^(.+?)()([+-][\d.]+)?$", v)
    rx, k, off = m[1], int(m[2] or 1), float(m[3] or 0)
    hits = [w for w in words if re.search(rx, w["w"])]   # case-sensitive: "This" is not "this"
    if len(hits) < k: raise SystemExit(f"time anchor {v!r}: only {len(hits)} words match")
    return hits[k - 1]["s"] + off


class Art:
    def __init__(self, ep):
        self.ep = pathlib.Path(ep); cfg = self.cfg = json.loads((self.ep / "shots.json").read_text())
        B = self.ep / "build"; T = json.loads((B / "narration_timings.json").read_text())
        words = json.loads((B / "words.json").read_text())
        self.L = T["duration"]; self.N = int(round(self.L * FPS))
        rt = lambda v: resolve_time(v, words)
        sh = cfg["shots"]
        self.shots = []
        for i, s in enumerate(sh):
            t0 = rt(s["t"]); t1 = rt(sh[i + 1]["t"]) if i + 1 < len(sh) else self.L + 0.5
            xf = sh[i + 1].get("xf", 0.22) if i + 1 < len(sh) else 0.0
            self.shots.append(dict(s, t0=t0, t1=t1, xf_out=xf))
        self.callouts = [dict(c, t0=rt(c["t0"]), t1=rt(c["t1"])) for c in cfg.get("callouts", [])]
        # painting
        P = Image.open(ROOT / cfg["painting"]).convert("RGB")
        k = min(1.0, cfg.get("max_px", 6000) / max(P.size))
        if k < 1: P = P.resize((round(P.width * k), round(P.height * k)), Image.LANCZOS)
        self.P = P; self.Pw, self.Ph = P.size
        self._layers(); self._light()
        self.f_lab = font("NunitoBlack-static.ttf", 34); self.f_tag = font("NunitoBlack-static.ttf", 36)
        self.f_cr1 = font("EBGaramond-Italic[wght].ttf", 44); self.f_cr2 = font("Nunito[wght].ttf", 30)
        try: self.f_cr2.set_variation_by_axes([800])
        except Exception: pass

    # ------------------------------------------------------------------ layers
    def _mask(self, poly, feather):
        q = 4; m = Image.new("L", (self.Pw // q, self.Ph // q), 0)
        ImageDraw.Draw(m).polygon([(x * self.Pw / q, y * self.Ph / q) for x, y in poly], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(max(1, feather * self.Ph / q)))
        return m.resize((self.Pw, self.Ph), Image.BILINEAR)

    def _layers(self):
        self.layers = []
        union = np.zeros((self.Ph, self.Pw), np.float32)
        for L in self.cfg.get("layers", []):
            m = self._mask(L["poly"], L.get("feather", 0.012))
            rgba = self.P.copy(); rgba.putalpha(m)
            self.layers.append((L, rgba)); union = np.maximum(union, np.asarray(m, np.float32) / 255)
        # background plate: the cut-outs (grown a little) filled from their surroundings (normalized-convolution blur),
        # so a layer's parallax shift never reveals a copy of itself
        if self.layers:
            q = 8; sm = self.P.resize((self.Pw // q, self.Ph // q), Image.BILINEAR)
            grown = Image.fromarray((union * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))
            gm = np.asarray(grown.resize(sm.size, Image.BILINEAR), np.float32) / 255
            a = np.asarray(sm, np.float32); keep = (1 - gm)[..., None]
            num, den = a * keep, np.repeat(keep, 3, 2)
            for r in (6, 14, 30, 60):     # several radii: fill large holes, keep detail at the hole edges
                bn = np.asarray(Image.fromarray(np.clip(num, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32)
                bd = np.asarray(Image.fromarray((den * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
                fill = bn / np.maximum(bd, 1e-3)
                num = num + fill * (1 - den) * (bd > 0.02); den = np.maximum(den, (bd > 0.02).astype(np.float32))
            fill = Image.fromarray(np.clip(num, 0, 255).astype(np.uint8)).resize((self.Pw, self.Ph), Image.BICUBIC)
            fill = fill.filter(ImageFilter.GaussianBlur(3))
            gm_full = grown.filter(ImageFilter.GaussianBlur(6))
            bg = Image.composite(fill, self.P, gm_full)
        else:
            bg = self.P
        self.bg = bg.convert("RGBA")
        # backdrop for views wider than the painting: the painting blurred, dark and warm, a little larger than the frame
        k = max(W * 1.25 / self.Pw, H * 1.25 / self.Ph)
        bd = self.P.resize((int(self.Pw * k / 8), int(self.Ph * k / 8)), Image.BILINEAR).filter(ImageFilter.GaussianBlur(10))
        a = np.asarray(bd, np.float32) * 0.36 * np.array([1.04, 0.95, 0.84])
        self.backdrop = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((int(self.Pw * k), int(self.Ph * k)), Image.BICUBIC)

    # ------------------------------------------------------------------ light, dust, grain, vignette
    def _light(self):
        rc = self.cfg.get("rays", {}); sx, sy = rc.get("from", [0.2, -0.15])
        hw, hh = int(W * 1.3) // 4, int(H * 1.3) // 4
        yy, xx = np.mgrid[0:hh, 0:hw].astype(np.float32)
        ox, oy = sx * hw, sy * hh
        ang = np.arctan2(yy - oy, xx - ox); dist = np.hypot(xx - ox, yy - oy) / hh
        rays = ((0.5 + 0.5 * np.sin(ang * 17)) ** 5 * 0.6 + (0.5 + 0.5 * np.sin(ang * 7 + 1.3)) ** 4 * 0.4) * np.clip(1.25 - dist, 0, 1)
        self.rays = np.asarray(Image.fromarray((rays * 255).astype(np.uint8)).resize((int(W * 1.3), int(H * 1.3)), Image.BICUBIC), np.float32) / 255
        self.ray_k = rc.get("strength", 0.16)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        v = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.47) / (H * 0.62)) ** 2)
        self.vig = (1 - 0.55 * np.clip(v - 0.45, 0, 1) ** 1.3)[..., None].astype(np.float32)
        rng = np.random.default_rng(11)
        self.grain = [rng.normal(0, 4.0, (H // 2, W // 2)).astype(np.float32).repeat(2, 0).repeat(2, 1)[..., None] for _ in range(6)]
        n = self.cfg.get("dust", 90)
        self.dust = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(-0.006, 0.006), -rng.uniform(0.004, 0.018),
                      rng.uniform(0.8, 2.6), rng.uniform(0, 6.28), rng.uniform(0.3, 0.9), i % 2) for i in range(n)]
        self.sprites = {}

    def sprite(self, r):
        r = max(2, int(round(r)))
        if r not in self.sprites:
            d = 8 * r; yy, xx = np.mgrid[0:d, 0:d].astype(np.float32); q = np.hypot(xx - d / 2, yy - d / 2) / (d / 2)
            core = np.clip(1 - q * 4, 0, 1) ** 1.5; halo = np.clip(1 - q, 0, 1) ** 2.2 * 0.25
            a = np.clip(core + halo, 0, 1)
            img = np.zeros((d, d, 4), np.uint8); img[..., 0], img[..., 1], img[..., 2] = 255, 228, 178
            img[..., 3] = (a * 255).astype(np.uint8); self.sprites[r] = Image.fromarray(img, "RGBA")
        return self.sprites[r]

    # ------------------------------------------------------------------ camera
    def view(self, sh, t):
        span = sh["t1"] + sh["xf_out"] - sh["t0"]
        p = ease((t - sh["t0"]) / span)
        v = [a + (b - a) * p for a, b in zip(sh["a"], sh["b"])]
        return v, p

    def affine(self, v, p, depth, sh):
        """output pixel (u, v) -> painting pixel; a deeper layer (depth > 0) gets extra push and offset (parallax)"""
        cx, cy, h, rot = v
        s = h * self.Ph / H
        z = 1 + sh.get("zpar", 0.05) * depth * p
        s /= z
        dx, dy = sh.get("par", [0.0, 0.0])
        cxp = cx * self.Pw - dx * depth * (p - 0.5) * W * s
        cyp = cy * self.Ph - dy * depth * (p - 0.5) * H * s
        c, si = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        a, b = s * c, -s * si; d, e = s * si, s * c
        return (a, b, cxp - a * W / 2 - b * H / 2, d, e, cyp - d * W / 2 - e * H / 2)

    @staticmethod
    def to_screen(A, x, y):
        a, b, c, d, e, f = A; det = a * e - b * d
        u = (e * (x - c) - b * (y - f)) / det; v = (-d * (x - c) + a * (y - f)) / det
        return u, v

    def render_shot(self, sh, t):
        v, p = self.view(sh, t)
        A0 = self.affine(v, p, 0.0, sh)
        corners = [self.to_screen(A0, x, y) for x, y in ((0, 0), (self.Pw, 0), (self.Pw, self.Ph), (0, self.Ph))]
        inside = all(-2 <= u <= W + 2 and -2 <= q <= H + 2 for u, q in corners) or \
            (min(u for u, _ in corners) <= 0 and max(u for u, _ in corners) >= W and min(q for _, q in corners) <= 0 and max(q for _, q in corners) >= H)
        if inside:
            im = Image.new("RGBA", (W, H), NAVY + (255,))
        else:   # the painting is smaller than the frame here: drifting dark backdrop, a soft drop shadow, a thin gold edge
            bw, bh = self.backdrop.size
            ox = (bw - W) / 2 * (1 + 0.6 * math.sin(t * 0.11)); oy = (bh - H) / 2 * (1 + 0.6 * math.cos(t * 0.083))
            im = self.backdrop.crop((int(ox), int(oy), int(ox) + W, int(oy) + H)).convert("RGBA")
            sh_l = Image.new("L", (W // 4, H // 4), 0)
            ImageDraw.Draw(sh_l).polygon([(u / 4 + 3, q / 4 + 6) for u, q in corners], fill=190)
            sh_l = sh_l.filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BILINEAR)
            im = Image.composite(Image.new("RGBA", (W, H), (0, 0, 0, 255)), im, sh_l)
        im.alpha_composite(self.bg.transform((W, H), Image.AFFINE, A0, Image.BICUBIC, fillcolor=(0, 0, 0, 0)))
        for L, rgba in self.layers:
            A = self.affine(v, p, L.get("depth", 1.0), sh)
            im.alpha_composite(rgba.transform((W, H), Image.AFFINE, A, Image.BICUBIC, fillcolor=(0, 0, 0, 0)))
        if not inside:
            ImageDraw.Draw(im).line(corners + [corners[0]], fill=GOLD + (200,), width=3)
        return im, (v, p, sh)

    def shots_at(self, t):
        out = []
        for i, sh in enumerate(self.shots):
            if sh["t0"] <= t < sh["t1"] + sh["xf_out"]:
                out.append(sh)
        return out

    # ------------------------------------------------------------------ callouts
    def callout_layer(self, im, t, cams):
        act = [c for c in self.callouts if c["t0"] - 0.05 <= t <= c["t1"] + 0.35]
        if not act: return im
        # the callout follows the camera of the shot that is on screen at its own start
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d, dg = ImageDraw.Draw(ov), ImageDraw.Draw(glow)
        for c in act:
            a = ramp(t, c["t0"], c["t0"] + 0.3) * (1 - ramp(t, c["t1"], c["t1"] + 0.35))
            if a <= 0.003: continue
            kind = c["type"]
            if kind in ("tag", "credit"):
                self.fixed(ov, d, c, t, a); continue
            # a callout belongs to the shot on screen at its start: it follows that shot's camera and is gone (faded over
            # 0.25 s) before that shot's cut, so it never lingers over the next shot (independent review 2026-12-12)
            own = next((s_ for s_ in self.shots if s_["t0"] <= c["t0"] + 0.01 < s_["t1"]), None)
            cam = next((cm for cm in cams if cm[2] is own), None)
            if cam is None: continue
            v, p, sh = cam
            a *= 1 - ramp(t, sh["t1"] - 0.25, sh["t1"])
            if a <= 0.003: continue
            A = self.affine(v, p, c.get("depth", 0.0), sh); s = A[0] ** 2 + A[3] ** 2; s = math.sqrt(s)
            u, q = self.to_screen(A, c["at"][0] * self.Pw, c["at"][1] * self.Ph)
            if kind == "ring":
                r = c.get("r", 0.05) * self.Ph / s * (1 + 0.03 * math.sin(t * 5))
                k = ramp(t, c["t0"], c["t0"] + 0.55); ang0 = -90 + c.get("rot0", 0); sw = c.get("sweep", 360)
                ry = r * c.get("aspect", 1.0); box = [u - r, q - ry, u + r, q + ry]   # optional part-arc / ellipse
                dg.arc(box, ang0, ang0 + sw * k, fill=GOLD + (int(230 * a),), width=16)
                d.arc(box, ang0, ang0 + sw * k, fill=(255, 226, 150, int(255 * a)), width=5)
            elif kind == "glow":
                r = c.get("r", 0.08) * self.Ph / s
                spr = self.sprite(r / 4).copy(); al = spr.getchannel("A").point(lambda x: int(x * a * (0.75 + 0.25 * math.sin(t * 3))))
                spr.putalpha(al); ov.alpha_composite(spr, (int(u - spr.width / 2), int(q - spr.height / 2)))
                continue
            elif kind == "arrow":
                fx, fy = c.get("from", [0, -260]); x0, y0 = u + fx, q + fy
                k = ramp(t, c["t0"], c["t0"] + 0.45)
                rr = c.get("gap", 0.0) * self.Ph / s; L = math.hypot(u - x0, q - y0); ux, uy = (u - x0) / L, (q - y0) / L
                x1, y1 = x0 + (u - rr * ux - x0) * k, y0 + (q - rr * uy - y0) * k
                for dd, wd, al in ((dg, 14, 200), (d, 6, 255)):
                    dd.line([(x0, y0), (x1, y1)], fill=(GOLD if dd is dg else (255, 226, 150)) + (int(al * a),), width=wd)
                    if k > 0.6:
                        hx, hy = -ux, -uy; hs = 30
                        pts = [(x1, y1), (x1 + hs * (hx * 0.94 - hy * 0.55), y1 + hs * (hy * 0.94 + hx * 0.55)),
                               (x1 + hs * (hx * 0.94 + hy * 0.55), y1 + hs * (hy * 0.94 - hx * 0.55))]
                        dd.polygon(pts, fill=(GOLD if dd is dg else (255, 226, 150)) + (int(al * a * ramp(k, 0.6, 1)),))
            lab = c.get("label")
            if lab:
                lx, ly = c.get("lpos", [0, -150]); x, y = u + lx, q + ly
                x = clamp(x, 60 + self.f_lab.getlength(lab) / 2 + 30, W - 60 - self.f_lab.getlength(lab) / 2 - 30)
                y = clamp(y, 420, 1400)
                yo = 18 * (1 - ramp(t, c["t0"] + 0.2, c["t0"] + 0.55)); la = a * ramp(t, c["t0"] + 0.15, c["t0"] + 0.45)
                tw = self.f_lab.getlength(lab) + 4 * len(lab)
                d.rounded_rectangle([x - tw / 2 - 26, y - 32 + yo, x + tw / 2 + 26, y + 32 + yo], radius=32, fill=NAVY + (int(205 * la),), outline=GOLD + (int(255 * la),), width=3)
                self.spaced(d, (x, y + yo), lab, self.f_lab, CREAM + (int(255 * la),), 4)
        glow = glow.filter(ImageFilter.GaussianBlur(9))
        im.alpha_composite(glow); im.alpha_composite(ov)
        return im

    def spaced(self, d, xy, s, f, fill, sp):
        total = sum(f.getlength(ch) for ch in s) + sp * (len(s) - 1); x = xy[0] - total / 2
        for ch in s:
            d.text((x, xy[1]), ch, font=f, fill=fill, anchor="lm"); x += f.getlength(ch) + sp

    def fixed(self, ov, d, c, t, a):
        x, y = c.get("pos", [540, 420])
        yo = 16 * (1 - ramp(t, c["t0"], c["t0"] + 0.4))
        if c["type"] == "tag":
            s = c["text"]; tw = sum(self.f_tag.getlength(ch) for ch in s) + 6 * (len(s) - 1)
            d.rounded_rectangle([x - tw / 2 - 30, y - 36 + yo, x + tw / 2 + 30, y + 36 + yo], radius=36, fill=GOLD + (int(240 * a),))
            self.spaced(d, (x, y + yo), s, self.f_tag, (20, 26, 51, int(255 * a)), 6)
        else:   # credit plate: italic title, then artist · date · museum
            t1s = c["title"].split("\n"); l2 = c["line2"]
            bw = max([self.f_cr1.getlength(l) for l in t1s] + [self.f_cr2.getlength(l2)]) + 70
            hh = 52 * len(t1s) + 50; top = y - hh / 2 + yo
            d.rounded_rectangle([x - bw / 2, top - 10, x + bw / 2, top + hh + 10], radius=22, fill=NAVY + (int(200 * a),), outline=GOLD + (int(230 * a),), width=2)
            for i, l in enumerate(t1s):
                d.text((x, top + 30 + 52 * i), l, font=self.f_cr1, fill=CREAM + (int(255 * a),), anchor="mm")
            d.text((x, top + 52 * len(t1s) + 24), l2, font=self.f_cr2, fill=GOLD + (int(255 * a),), anchor="mm")

    # ------------------------------------------------------------------ frame
    def frame(self, f):
        t = f / FPS
        act = self.shots_at(t)
        cams = []
        im, cam = self.render_shot(act[0], t); cams.append(cam)
        if len(act) > 1:     # cross-dissolve into the next shot; both keep moving
            nxt = act[1]; im2, cam2 = self.render_shot(nxt, t); cams.append(cam2)
            k = smooth((t - nxt["t0"]) / max(1e-3, act[0]["xf_out"]))
            im = Image.blend(im, im2, k)
        im = self.callout_layer(im, t, cams)
        # dust (two depths; the near layer is bigger and faster)
        for x0, y0, vx, vy, sz, ph, al, layer in self.dust:
            kk = 1.0 if layer == 0 else 1.8
            x = ((x0 + vx * t * kk) % 1) * W; y = ((y0 + vy * t * kk) % 1) * H
            a = al * (0.55 + 0.45 * math.sin(t * 1.4 + ph)) * (0.55 if layer == 0 else 0.95)
            spr = self.sprite(sz * (1 if layer == 0 else 1.6))
            if a < 0.05: continue
            s2 = spr.copy(); s2.putalpha(spr.getchannel("A").point(lambda q: int(q * a)))
            im.alpha_composite(s2, (int(x - s2.width / 2), int(y - s2.height / 2)))
        arr = np.asarray(im.convert("RGB"), np.float32)
        rw, rh = self.rays.shape[1], self.rays.shape[0]
        ox = int((rw - W) / 2 * (1 + 0.8 * math.sin(t * 0.17))); oy = int((rh - H) / 2 * (1 + 0.8 * math.cos(t * 0.13)))
        ray = self.rays[oy:oy + H, ox:ox + W, None] * (self.ray_k * (0.75 + 0.25 * math.sin(t * 0.9)))
        arr = arr + (255 - arr) * ray * np.array([1.0, 0.88, 0.62], np.float32)
        arr = arr * self.vig + self.grain[f % len(self.grain)]
        return np.clip(arr, 0, 255).astype(np.uint8)


def _work(args):
    ep, f0, f1, out = args
    A = Art(ep)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        ff.stdin.write(A.frame(f).tobytes())
    ff.stdin.close(); ff.wait()
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--stills", default=""); ap.add_argument("--from", dest="t0", type=float); ap.add_argument("--to", dest="t1", type=float)
    a = ap.parse_args(); ep = pathlib.Path(a.ep).resolve(); B = ep / "build"; tmp = B / "tmp"; tmp.mkdir(parents=True, exist_ok=True)
    if a.stills:
        A = Art(ep)
        for s in a.stills.split(","):
            Image.fromarray(A.frame(int(round(float(s) * FPS)))).save(tmp / f"still_{float(s):06.2f}.png"); print(tmp / f"still_{float(s):06.2f}.png")
        return
    A = Art(ep); f0 = int(round((a.t0 or 0) * FPS)); f1 = int(round(a.t1 * FPS)) if a.t1 else A.N
    for sh in A.shots: print(f"  {sh['t0']:6.2f}-{sh['t1']:6.2f}  {sh.get('note', '')}")
    cuts = np.linspace(f0, f1, a.workers + 1).astype(int)
    jobs = [(str(ep), cuts[i], cuts[i + 1], tmp / f"part{i}.mp4") for i in range(a.workers)]
    with Pool(a.workers) as pool: parts = pool.map(_work, jobs)
    (tmp / "parts.txt").write_text("".join(f"file '{p.name}'\n" for p in parts))
    out = B / ("track.mp4" if a.t0 is None and a.t1 is None else "track_part.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "parts.txt"), "-c", "copy", str(out)], check=True)
    for p in parts: pathlib.Path(p).unlink()      # disk is tight: keep only the joined track
    print("track", out, (f1 - f0) / FPS, "s")


if __name__ == "__main__":
    main()
