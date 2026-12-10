#!/usr/bin/env python3
"""Bar chart race renderer (Pillow + numpy -> ffmpeg), reusable for any "entities over time" race.

Input
  * a CSV of time steps x entities: one row per step (row 0 = the starting state), some meta columns (named in the
    config: a big label such as the book, a group such as the testament, a segment index for the progress strip, an
    optional sub-label such as the chapter) and one numeric column per entity;
  * a JSON config: canvas, layout, style, entity colours/emblems, the timeline (keyframes [time_s, step_position]),
    and optional overlays (hook title, word captions, quote cards, row highlights, a labelled value extension, end card).
Config keys (see episodes/race001/build_race.py for a complete example that writes one):
  csv, meta_cols, label_col, sublabel_col, group_col, segment_col   data file and its non-entity columns
  w, h, fps, duration, timeline [[t, pos], ...], top_n              canvas, length, keyframes (pos = row index, fractional)
  pos_smooth, swap_time, scale_tau, min_scale, tie_order            motion feel (seconds) and tie-break order
  entities {name: {color, emblem, label, initials}}                 emblem: crown cross tablets stairs star sheaf staff
                                                                     horn key scroll ark leaf flame dove, else the initial
  layout {top, pitch, bar_h, bar_x, bar_max, avatar_x, avatar, rank_x, name_size, value_size, tick_size, rank_size}
  header {kicker, kicker_xy, lines, title_xy, size}; panel {label_xy, label_size, strip [x,y,w,h], strip_labels, footnote ...}
  hook {t1, y, size, lines, gold_lines}; captions {words, x, y, size, max_chars, start, end}
  cards [{t0, t1, text, ref, xy, w}]; highlights [{entity, t0, t1}]; extend {entity, t0, value, label, note}
  endcard {t0, dur, kicker, lines, follow, brand}

Motion
  * the step position follows the keyframes (piecewise linear) and is then Gaussian-smoothed (eased) in time;
  * values are linearly interpolated between steps, so numbers count up continuously;
  * each bar's row is a critically damped spring towards its rank, so overtakes slide smoothly, entries rise
    from below and exits sink and fade;
  * the axis scale follows the leader with a smoothed (causal) lag; gridlines cross-fade between nice steps;
  * the background drifts slowly and the leader bar carries a light sweep, so no frame is ever frozen.

usage: python3 tools/race/race.py CONFIG.json OUT.mp4 [--workers 4] [--from S] [--to S] [--stills 1,5,9 --stilldir D]
"""
import argparse, csv, json, math, os, pathlib, subprocess, sys, colorsys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[2]
FONTS = ROOT / "assets/fonts"
NAVY, NAVY2, GOLD, CREAM, INK = "#0b1022", "#141a33", "#f2c14e", "#fbf3e4", "#141a33"
SS = 2  # supersampling factor (all drawing happens at SS x the output size, then reduced)

# ---------------------------------------------------------------- helpers
_fc = {}


def font(kind, size, wght=None):
    """kind: fraunces | nunito | garamond_i | nunito_black. size in OUTPUT px (scaled by SS here)."""
    key = (kind, int(round(size * SS)), wght)
    if key in _fc: return _fc[key]
    files = {"fraunces": "Fraunces[SOFT,WONK,opsz,wght].ttf", "nunito": "Nunito[wght].ttf",
             "garamond_i": "EBGaramond-Italic[wght].ttf", "nunito_black": "NunitoBlack-static.ttf"}
    f = ImageFont.truetype(str(FONTS / files[kind]), key[1])
    try:
        if kind == "fraunces": f.set_variation_by_axes([min(144, max(9, size)), wght or 700, 0, 0])
        elif kind == "nunito": f.set_variation_by_axes([wght or 800])
        elif kind == "garamond_i": f.set_variation_by_axes([wght or 500])
    except Exception:
        pass
    _fc[key] = f
    return f


def rgb(h, a=255):
    h = h.lstrip("#"); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def lum(h):
    r, g, b, _ = rgb(h)
    f = lambda c: (c / 255) / 12.92 if c / 255 <= 0.03928 else ((c / 255 + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ramp(t, a, b): return clamp((t - a) / (b - a)) if b != a else float(t >= a)
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3


def fmt(v): return f"{int(round(v)):,}"


def gauss_smooth(x, sigma_frames):
    if sigma_frames < 0.5: return x
    r = int(3 * sigma_frames); k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma_frames) ** 2); k /= k.sum()
    pad = np.concatenate([np.full(r, x[0]), x, np.full(r, x[-1])])
    return np.convolve(pad, k, mode="valid")


def S(v): return int(round(v * SS))


# ---------------------------------------------------------------- emblems (simple code-drawn symbols, no pictures)
def _poly(d, pts, box, fill):
    x0, y0, s = box; d.polygon([(x0 + px * s, y0 + py * s) for px, py in pts], fill=fill)


def _rect(d, r, box, fill, rad=0):
    x0, y0, s = box; xy = [x0 + r[0] * s, y0 + r[1] * s, x0 + r[2] * s, y0 + r[3] * s]
    d.rounded_rectangle(xy, radius=rad * s, fill=fill) if rad else d.rectangle(xy, fill=fill)


def _ell(d, r, box, fill=None, outline=None, width=0):
    x0, y0, s = box; d.ellipse([x0 + r[0] * s, y0 + r[1] * s, x0 + r[2] * s, y0 + r[3] * s], fill=fill, outline=outline, width=int(width * s) if width else 0)


def _line(d, pts, box, fill, w):
    x0, y0, s = box; d.line([(x0 + px * s, y0 + py * s) for px, py in pts], fill=fill, width=max(1, int(w * s)), joint="curve")


def draw_symbol(d, kind, box, ink, bgc=(0, 0, 0, 0)):
    if kind == "crown":
        _poly(d, [(.2, .70), (.18, .34), (.36, .52), (.5, .26), (.64, .52), (.82, .34), (.8, .70)], box, ink)
        _rect(d, (.2, .72, .8, .8), box, ink, .02)
        for cx in (.18, .5, .82): _ell(d, (cx - .05, (.34 if cx != .5 else .26) - .07, cx + .05, (.34 if cx != .5 else .26) + .03), box, ink)
    elif kind == "cross":
        _rect(d, (.44, .18, .56, .84), box, ink, .02); _rect(d, (.26, .34, .74, .46), box, ink, .02)
    elif kind == "tablets":
        for x in (.2, .52):
            _rect(d, (x, .26, x + .28, .8), box, ink, .1)
        for x in (.2, .52):
            for y in (.44, .54, .64): _rect(d, (x + .06, y, x + .22, y + .04), box, bgc)
    elif kind == "stairs":
        pts = [(.18, .82), (.18, .66), (.34, .66), (.34, .5), (.5, .5), (.5, .34), (.66, .34), (.66, .18), (.82, .18), (.82, .82)]
        _poly(d, pts, box, ink)
    elif kind == "star":
        pts = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5; r = .34 if k % 2 == 0 else .14
            pts.append((.5 + r * math.cos(a), .53 + r * math.sin(a)))
        _poly(d, pts, box, ink)
    elif kind == "sheaf":
        for dx, ang in ((0, 0), (-.13, -.25), (.13, .25)):
            _line(d, [(.5, .82), (.5 + dx + ang * .1, .4)], box, ink, .045)
            cx, cy = .5 + dx + ang * .12, .32
            _ell(d, (cx - .06, cy - .12, cx + .06, cy + .1), box, ink)
        _rect(d, (.38, .6, .62, .66), box, ink, .02)
    elif kind == "staff":
        _line(d, [(.5, .84), (.5, .3)], box, ink, .07)
        for cx, cy in ((.5, .22), (.38, .3), (.62, .3), (.42, .16), (.58, .16)): _ell(d, (cx - .07, cy - .07, cx + .07, cy + .07), box, ink)
    elif kind == "horn":
        _poly(d, [(.16, .62), (.2, .5), (.5, .44), (.74, .3), (.86, .26), (.84, .4), (.74, .5), (.5, .58)], box, ink)
        _ell(d, (.76, .2, .9, .46), box, ink)
    elif kind == "key":
        _ell(d, (.16, .32, .44, .6), box, None, ink, .08)
        _rect(d, (.42, .42, .84, .5), box, ink); _rect(d, (.7, .5, .76, .64), box, ink); _rect(d, (.78, .5, .84, .6), box, ink)
    elif kind == "scroll":
        _rect(d, (.24, .28, .76, .72), box, ink, .04)
        _ell(d, (.16, .24, .32, .76), box, ink); _ell(d, (.68, .24, .84, .76), box, ink)
        for y in (.4, .5, .6): _rect(d, (.34, y, .66, y + .045), box, bgc)
    elif kind == "ark":
        _poly(d, [(.12, .56), (.88, .56), (.76, .76), (.24, .76)], box, ink); _rect(d, (.34, .38, .66, .56), box, ink)
        _poly(d, [(.3, .4), (.5, .26), (.7, .4)], box, ink)
    elif kind == "leaf":
        _poly(d, [(.5, .16), (.72, .36), (.74, .58), (.5, .84), (.26, .58), (.28, .36)], box, ink)
        _line(d, [(.5, .3), (.5, .84)], box, bgc, .04)
    elif kind == "flame":
        _poly(d, [(.5, .14), (.66, .4), (.72, .62), (.62, .8), (.5, .84), (.38, .8), (.28, .62), (.36, .42), (.44, .5)], box, ink)
    elif kind == "dove":
        _poly(d, [(.14, .5), (.42, .44), (.62, .2), (.6, .46), (.86, .5), (.6, .62), (.4, .78), (.42, .6)], box, ink)


def make_emblem(name, spec, diam):
    """A round avatar: the entity colour, a cream rim, and a symbol (or the initial) in navy. diam in output px."""
    D = S(diam); im = Image.new("RGBA", (D * 2, D * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    col = spec["color"]
    d.ellipse([0, 0, 2 * D - 1, 2 * D - 1], fill=rgb(CREAM, 235))
    pad = int(D * 0.1); d.ellipse([pad, pad, 2 * D - 1 - pad, 2 * D - 1 - pad], fill=rgb(col))
    ink = rgb(NAVY) if lum(col) > 0.18 else rgb(CREAM)
    sym = spec.get("emblem")
    if sym and sym != "initial":
        m = int(D * 0.32); draw_symbol(d, sym, (m, m, 2 * D - 2 * m), ink, rgb(col))
    else:
        f = ImageFont.truetype(str(FONTS / "NunitoBlack-static.ttf"), int(D * 0.95))
        d.text((D, D * 1.04), spec.get("initials", name[:1]), font=f, fill=ink, anchor="mm")
    return im.resize((D, D), Image.LANCZOS)


# ---------------------------------------------------------------- data + precomputed motion
class Race:
    def __init__(self, cfg):
        self.cfg = cfg
        self.W, self.H, self.fps = cfg["w"], cfg["h"], cfg.get("fps", 30)
        rows = list(csv.DictReader(open(ROOT / cfg["csv"] if not os.path.isabs(cfg["csv"]) else cfg["csv"])))
        meta = cfg["meta_cols"]
        self.ents = [c for c in rows[0].keys() if c not in meta]
        self.M = np.array([[float(r[e]) for e in self.ents] for r in rows])
        self.labels = [r[cfg["label_col"]] for r in rows]
        self.sublabels = [r.get(cfg.get("sublabel_col", ""), "") for r in rows]
        self.groups = [r.get(cfg.get("group_col", ""), "") for r in rows]
        self.segs = [int(r[cfg["segment_col"]]) for r in rows] if cfg.get("segment_col") else [0] * len(rows)
        self.nseg = max(self.segs)
        # first and last row of each segment (for progress within a segment)
        self.seg_rows = {}
        for i, s in enumerate(self.segs):
            if i == 0: continue
            a, b = self.seg_rows.get(s, (i, i)); self.seg_rows[s] = (min(a, i), max(b, i))
        self.dur = cfg["duration"]; self.N = int(round(self.dur * self.fps))
        t = np.arange(self.N) / self.fps
        kf = np.array(cfg["timeline"], float)
        pos = np.interp(t, kf[:, 0], kf[:, 1])
        self.pos = np.clip(gauss_smooth(pos, cfg.get("pos_smooth", 0.4) * self.fps), 0, len(rows) - 1)
        i0 = np.clip(np.floor(self.pos).astype(int), 0, len(rows) - 2); fr = (self.pos - i0)[:, None]
        self.V = self.M[i0] * (1 - fr) + self.M[i0 + 1] * fr
        # labelled value extension (e.g. Jesus incl. 'Christ'): the entity's value eases up to a new total
        self.ext = cfg.get("extend")
        self.ext_k = np.zeros(self.N)
        if self.ext:
            ei = self.ents.index(self.ext["entity"])
            k = np.array([smooth(ramp(x, self.ext["t0"], self.ext["t0"] + self.ext.get("grow", 1.6))) for x in t])
            self.ext_k = k; self.ext_base = self.V[:, ei].copy()
            self.V[:, ei] = self.V[:, ei] + k * (self.ext["value"] - self.V[:, ei])
        # ranks -> spring-smoothed rows
        topn = cfg["top_n"]; E = len(self.ents)
        order_key = {e: i for i, e in enumerate(cfg.get("tie_order", self.ents))}
        tie = np.array([order_key.get(e, 999) for e in self.ents]) * 1e-6
        self.Y = np.zeros((self.N, E)); y = np.full(E, topn + 1.0); vy = np.zeros(E)
        w0 = 2 * math.pi / cfg.get("swap_time", 0.55); dt = 1 / self.fps
        alive = np.zeros(E, bool)
        for f in range(self.N):
            v = self.V[f]
            idx = np.lexsort((tie, -v))
            rank = np.empty(E); rank[idx] = np.arange(E)
            target = np.where((v >= 0.5) & (rank < topn), rank, topn + 0.35)
            newly = (v >= 0.5) & ~alive; y[newly] = topn + 0.6; vy[newly] = 0; alive |= v >= 0.5
            # critically damped spring, sub-stepped for stability
            for _ in range(4):
                h = dt / 4; a = w0 * w0 * (target - y) - 2 * w0 * vy; vy += a * h; y += vy * h
            self.Y[f] = y
        # axis scale: follows the leader (causal smoothing, never below the value of any shown bar)
        lead = self.V.max(1); sc = np.zeros(self.N); s = max(lead[0], cfg.get("min_scale", 5))
        tau = cfg.get("scale_tau", 0.35)
        for f in range(self.N):
            tgt = max(lead[f], cfg.get("min_scale", 5)); s += (tgt - s) * (1 - math.exp(-dt / tau)); s = max(s, lead[f] * 0.97)
            sc[f] = s
        self.scale = sc
        # "breathing" camera: where the chart barely moves (bars change < breathe_px per frame), a gentle push in and out
        # (Gaussian-smoothed, so it never holds still), keeping every stretch in motion
        Lb = cfg["layout"]; br = cfg.get("breathe")
        self.zb = np.ones(self.N)
        if br:
            px = np.zeros(self.N)
            px[1:] = np.maximum(np.abs(np.diff(self.V / self.scale[:, None] * Lb["bar_max"], axis=0)).max(1),
                                np.abs(np.diff(self.Y, axis=0)).max(1) * Lb["pitch"])
            slow = (gauss_smooth(px, 0.2 * self.fps) < br.get("px", 0.25)).astype(float)
            g = gauss_smooth(slow, br.get("sigma", 1.0) * self.fps)
            ph = np.arange(self.N) / self.fps * 2 * np.pi / br.get("period", 7.0)
            self.zb = 1 + br.get("amount", 0.02) * g * (0.55 - 0.45 * np.cos(ph))
        self.row_at = np.clip(np.ceil(self.pos - 1e-9).astype(int), 1, len(rows) - 1)
        # label change bookkeeping (for the book-name transition)
        self.lab_change = np.zeros(self.N, int); self.lab_prev = [""] * self.N
        last, lf, prev = None, 0, ""
        for f in range(self.N):
            L = self.labels[self.row_at[f]]
            if L != last:
                prev, lf, last = (last or ""), f, L
            self.lab_change[f] = lf; self.lab_prev[f] = prev
        self.emb = {e: make_emblem(e, self.spec(e), cfg["layout"]["avatar"]) for e in self.ents}
        words = cfg.get("captions", {}).get("words")
        self.words = json.load(open(words)) if words else []
        self.cap_groups = self._groups([w for w in self.words if not w.get("hide")]) if self.words else []
        self.bg = self._background()

    def spec(self, e):
        s = dict(self.cfg.get("entities", {}).get(e, {}))
        if "color" not in s:
            pal = self.cfg.get("fallback_palette", ["#8fb3a8", "#c9a27a", "#a99ccc", "#c98f8f", "#8fa9c9", "#b8b878", "#d0a0b8", "#7fb8c4"])
            s["color"] = pal[sum(map(ord, e)) % len(pal)]
        s.setdefault("label", e)
        return s

    def _groups(self, words):
        mc = self.cfg["captions"].get("max_chars", 18); groups, cur = [], []
        for w in words:
            ln = len(" ".join(c["w"] for c in cur)) + len(w["w"])
            brk = cur and (ln > mc or cur[-1]["w"][-1:] in ".!?,;:" or w["s"] - cur[-1]["e"] > 0.35)
            if brk: groups.append(cur); cur = []
            cur.append(w)
        if cur: groups.append(cur)
        return groups

    def _background(self):
        """A navy gradient with soft warm/plum glows, 12% larger than the frame so it can drift."""
        W, H = S(self.W * 1.12), S(self.H * 1.12)
        sw, sh = max(8, W // 16), max(8, H // 16)
        yy, xx = np.mgrid[0:sh, 0:sw] / np.array([sh, sw])[:, None, None]
        top, bot = np.array(rgb(NAVY)[:3], float), np.array(rgb(NAVY2)[:3], float)
        img = top[None, None] * (1 - yy[..., None]) + bot[None, None] * yy[..., None]
        for (cx, cy, r, col, a) in self.cfg.get("glows", [(0.78, 0.22, 0.45, GOLD, 0.10), (0.18, 0.85, 0.5, "#5b3f5e", 0.22), (0.5, 0.5, 0.7, "#2a2438", 0.25)]):
            d = np.sqrt(((xx - cx) * sw / sh) ** 2 + (yy - cy) ** 2) / r
            k = np.clip(1 - d, 0, 1) ** 2 * a
            img = img * (1 - k[..., None]) + np.array(rgb(col)[:3], float)[None, None] * k[..., None]
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
        return im.filter(ImageFilter.GaussianBlur(S(6)))

    # ------------------------------------------------------------ drawing
    def frame(self, f, for_endcard=False):
        cfg, L = self.cfg, self.cfg["layout"]; t = f / self.fps
        W, H = S(self.W), S(self.H)
        # drifting background
        ox = (self.bg.width - W) / 2 * (1 + 0.8 * math.sin(t * 0.11)); oy = (self.bg.height - H) / 2 * (1 + 0.8 * math.cos(t * 0.083))
        im = self.bg.crop((int(ox), int(oy), int(ox) + W, int(oy) + H)).convert("RGB")
        d = ImageDraw.Draw(im, "RGBA")
        ec = cfg.get("endcard")
        if ec and t >= ec["t0"] + 0.45 and not for_endcard:
            return self.endcard(f)
        self.draw_header(d, t)
        self.draw_chart(im, d, f, t)
        self.draw_panel(d, f, t)
        zm = cfg.get("hold_zoom")  # a slow camera push while the finished chart is held, so the frame never freezes
        z = self.zb[min(f, self.N - 1)]
        if zm and t > zm["t0"]:
            z *= 1 + zm["amount"] * smooth(ramp(t, zm["t0"], zm["t1"])) if zm.get("ease", True) else 1 + zm["amount"] * ramp(t, zm["t0"], zm["t1"])
        if z > 1.0002:
            c = (zm or cfg.get("breathe"))["center"]
            cx, cy = S(c[0]), S(c[1]); W2, H2 = im.size
            box = (cx - cx / z, cy - cy / z, cx + (W2 - cx) / z, cy + (H2 - cy) / z)
            im = im.transform(im.size, Image.EXTENT, box, Image.BILINEAR); d = ImageDraw.Draw(im, "RGBA")
        self.draw_cards(d, t)
        self.draw_captions(d, t)
        self.draw_hook(im, d, t)
        if ec and t >= ec["t0"] and not for_endcard:
            a = ramp(t, ec["t0"], ec["t0"] + 0.45)
            im = Image.blend(im, self.endcard(f), a)
        return im

    def text(self, d, xy, s, f, fill, anchor="ls", stroke=0, stroke_fill=None, spacing=0):
        x, y = S(xy[0]), S(xy[1])
        if spacing:  # letter-spaced kicker
            total = sum(f.getlength(c) for c in s) + S(spacing) * (len(s) - 1)
            if anchor[0] == "m": x -= total / 2
            elif anchor[0] == "r": x -= total
            for c in s:
                d.text((x, y), c, font=f, fill=fill, anchor="l" + anchor[1], stroke_width=S(stroke) if stroke else 0, stroke_fill=stroke_fill)
                x += f.getlength(c) + S(spacing)
            return
        d.text((x, y), s, font=f, fill=fill, anchor=anchor, stroke_width=S(stroke) if stroke else 0, stroke_fill=stroke_fill)

    def draw_header(self, d, t):
        hd = self.cfg.get("header");
        if not hd: return
        hk = self.cfg.get("hook"); a = 1.0 if not hk else ramp(t, hk["t1"] + 0.2, hk["t1"] + 0.6)
        if a <= 0: return
        self.text(d, hd["kicker_xy"], hd["kicker"], font("nunito", hd.get("kicker_size", 26), 900), rgb(GOLD, int(255 * a)), anchor=hd.get("anchor", "ms"), spacing=hd.get("kicker_spacing", 5))
        for i, ln in enumerate(hd["lines"]):
            x, y = hd["title_xy"]; self.text(d, (x, y + i * hd["size"] * 1.12), ln, font("fraunces", hd["size"], 800), rgb(CREAM, int(255 * a)), anchor=hd.get("anchor", "ms"))

    def draw_chart(self, im, d, f, t):
        L = self.cfg["layout"]; topn = self.cfg["top_n"]
        x0, y0, pitch, bh = L["bar_x"], L["top"], L["pitch"], L["bar_h"]; maxlen = L["bar_max"]
        sc = self.scale[f]; Y = self.Y[f]; V = self.V[f]
        # gridlines + tick labels
        gf = font("nunito", L.get("tick_size", 20), 700)
        steps = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000]
        ideal = sc / 4.2; j = max(0, min(len(steps) - 2, int(np.searchsorted(steps, ideal)) - 1))
        lo, hi = steps[j], steps[j + 1]
        u = smooth(ramp(math.log10(max(ideal, 1e-6)), math.log10(lo), math.log10(hi)))
        lines = {}
        for step, w in ((lo, 1 - u), (hi, u)):
            k = 1
            while k * step <= sc * 1.02:
                lines[k * step] = max(lines.get(k * step, 0), w); k += 1
        for val, w in lines.items():
            x = x0 + val / sc * maxlen
            fade = w * (1 - ramp(x, x0 + maxlen * 0.98, x0 + maxlen * 1.04))
            if fade > 0.02:
                d.line([(S(x), S(y0 - 18)), (S(x), S(y0 + topn * pitch - 8))], fill=rgb(CREAM, int(34 * fade)), width=S(1.5))
                self.text(d, (x, y0 - 26), fmt(val), gf, rgb(CREAM, int(130 * fade)), anchor="ms")
        d.line([(S(x0), S(y0 - 18)), (S(x0), S(y0 + topn * pitch - 8))], fill=rgb(CREAM, 70), width=S(2))
        # rank numbers
        rf = font("nunito", L.get("rank_size", 22), 800)
        for r in range(topn):
            self.text(d, (L["rank_x"], y0 + r * pitch + bh / 2 + 8), str(r + 1), rf, rgb(CREAM, 110), anchor="ms")
        hl = self.highlight_amounts(t)
        nf = font("nunito", L.get("name_size", 26), 800); vf = font("nunito", L.get("value_size", 26), 900)
        order = np.argsort(-Y)  # draw lower rows first so a rising bar passes over
        leader = int(np.argmax(V))
        for ei in order:
            y = Y[ei]
            if V[ei] < 0.5 or y > topn + 0.45: continue
            alpha = 1 - ramp(y, topn - 0.7, topn + 0.15)
            if alpha <= 0.01: continue
            e = self.ents[ei]; sp = self.spec(e); A = int(255 * alpha)
            yt = y0 + y * pitch; length = max(4, V[ei] / sc * maxlen)
            h = hl.get(e, 0)
            if h > 0:  # highlight: a soft gold frame around the row
                d.rounded_rectangle([S(L["rank_x"] - 24), S(yt - 7), S(x0 + length + L.get("value_gap", 14) + 120), S(yt + bh + 7)], radius=S(14),
                                    fill=rgb(GOLD, int(40 * h * alpha)), outline=rgb(GOLD, int(220 * h * alpha)), width=S(2.5))
            col = sp["color"]
            ext_len = 0
            if self.ext and e == self.ext["entity"] and self.ext_k[f] > 0:
                base = self.ext_base[f]; ext_len = length - max(4, base / sc * maxlen); length_base = length - ext_len
            else:
                length_base = length
            # shadow + bar
            d.rounded_rectangle([S(x0), S(yt + 4), S(x0 + length_base + 3), S(yt + bh + 4)], radius=S(8), fill=(0, 0, 0, int(70 * alpha)))
            d.rounded_rectangle([S(x0), S(yt), S(x0 + length_base), S(yt + bh)], radius=S(8), fill=rgb(col, A))
            d.rectangle([S(x0), S(yt), S(x0 + min(10, length_base)), S(yt + bh)], fill=rgb(col, A))
            d.rounded_rectangle([S(x0 + 2), S(yt + 3), S(x0 + max(4, length_base - 4)), S(yt + bh * 0.42)], radius=S(6), fill=(255, 255, 255, int(28 * alpha)))
            if ext_len > 0:  # the extension: striped, lighter, clearly a different part of the bar
                xa, xb = x0 + length_base, x0 + length
                d.rounded_rectangle([S(xa), S(yt), S(xb), S(yt + bh)], radius=S(8), fill=rgb(self.ext.get("color", GOLD), int(110 * alpha)),
                                    outline=rgb(self.ext.get("color", GOLD), A), width=S(2))
                sx = xa - bh
                while sx < xb:
                    p1, p2 = (max(xa, sx), yt + bh - (max(xa, sx) - sx)), (min(xb, sx + bh), yt + bh - (min(xb, sx + bh) - sx))
                    d.line([(S(p1[0]), S(p1[1])), (S(p2[0]), S(p2[1]))], fill=rgb(self.ext.get("color", GOLD), int(200 * alpha)), width=S(3))
                    sx += 16
            if ei == leader and length_base > 60:  # light sweep on the leader
                ph = (t * 0.45) % 1.6
                sx = x0 + ph / 1.2 * (length_base + 120) - 60
                for k2, wd in ((0, 26), (30, 10)):
                    xa, xb = max(x0 + 2, sx + k2), min(x0 + length_base - 4, sx + k2 + wd)
                    if xb > xa: d.rectangle([S(xa), S(yt + 2), S(xb), S(yt + bh - 2)], fill=(255, 255, 255, int(38 * alpha)))
            # avatar
            av = self.emb[e]; scale_av = 1 + 0.12 * h
            ax = L["avatar_x"]; ay = yt + bh / 2
            if scale_av != 1:
                av = av.resize((int(av.width * scale_av), int(av.height * scale_av)), Image.LANCZOS)
            if alpha < 0.999:
                av = av.copy(); av.putalpha(av.getchannel("A").point(lambda p: int(p * alpha)))
            im.paste(av, (S(ax) - av.width // 2, S(ay) - av.height // 2), av)
            # name + value
            label = sp["label"]
            if self.ext and e == self.ext["entity"] and self.ext_k[f] > 0.5: label = self.ext["label"]
            nw = nf.getlength(label) / SS
            ink = NAVY if lum(col) > 0.18 else CREAM
            ty = yt + bh / 2 + L.get("name_size", 26) * 0.36
            if nw + 26 < length_base:
                self.text(d, (x0 + 14, ty), label, nf, rgb(ink, A), anchor="ls")
                vx = x0 + length + L.get("value_gap", 14)
            else:
                self.text(d, (x0 + length + 12, ty), label, nf, rgb(CREAM, A), anchor="ls", stroke=3, stroke_fill=rgb(NAVY, A))
                vx = x0 + length + 12 + nw + 14
            self.text(d, (vx, ty), fmt(V[ei]), vf, rgb(GOLD if h > 0 else CREAM, A), anchor="ls", stroke=3, stroke_fill=rgb(NAVY, A))
            if ext_len > 0 and self.ext.get("note"):
                self.text(d, (vx + vf.getlength(fmt(V[ei])) / SS + 14, ty), self.ext["note"], font("nunito", L.get("name_size", 26) * 0.72, 800),
                          rgb(GOLD, int(A * self.ext_k[f])), anchor="ls", stroke=3, stroke_fill=rgb(NAVY, A))

    def highlight_amounts(self, t):
        out = {}
        for h in self.cfg.get("highlights", []):
            a = ramp(t, h["t0"], h["t0"] + 0.25) * (1 - ramp(t, h["t1"], h["t1"] + 0.4))
            if a > 0: out[h["entity"]] = max(out.get(h["entity"], 0), a * (0.85 + 0.15 * math.sin(t * 6)))
        return out

    def draw_panel(self, d, f, t):
        P = self.cfg["panel"]; r = self.row_at[f]
        lab = self.labels[r]; lf = self.lab_change[f]; prev = self.lab_prev[f]
        k = clamp((f - lf) / (P.get("label_anim", 0.3) * self.fps)) if prev else 1.0
        bf = font("fraunces", P["label_size"], 800)
        size = P["label_size"]
        # shrink long names to fit
        maxw = P.get("label_maxw", 520)
        def fit(s):
            fo = bf; sz = size
            while fo.getlength(s) / SS > maxw and sz > 30: sz -= 4; fo = font("fraunces", sz, 800)
            return fo
        x, y = P["label_xy"]
        if prev and k < 0.45:  # the old name lifts away first, then the new one rises in (no double-printed names)
            self.text(d, (x, y - 30 * k), prev, fit(prev), rgb(CREAM, int(255 * (1 - k / 0.45))), anchor=P.get("anchor", "ms"))
        kn = ramp(k, 0.4, 1.0)
        if kn > 0: self.text(d, (x, y + 24 * (1 - kn)), lab, fit(lab), rgb(CREAM, int(255 * kn)), anchor=P.get("anchor", "ms"))
        g = self.groups[r]
        if P.get("group_names"):
            self.text(d, P["group_xy"], P["group_names"].get(g, g), font("nunito", P.get("group_size", 24), 900), rgb(GOLD), anchor=P.get("anchor", "ms"), spacing=4)
        if P.get("show_sublabel") and self.sublabels[r]:
            self.text(d, P["sub_xy"], f"{P.get('sub_prefix', '')}{self.sublabels[r]}", font("nunito", P.get("sub_size", 24), 700), rgb(CREAM, 170), anchor=P.get("anchor", "ms"))
        # progress strip: one cell per segment, filled up to the current position
        sx, sy, sw, sh = P["strip"]; n = self.nseg; gap = P.get("strip_gap", 2); cw = (sw - gap * (n - 1)) / n
        seg = self.segs[r]; a, b = self.seg_rows[seg]
        frac = clamp((self.pos[f] - (a - 1)) / max(1e-6, (b - (a - 1))))
        split = P.get("strip_split", n)
        for i in range(1, n + 1):
            cx = sx + (i - 1) * (cw + gap)
            base = GOLD if i <= split else CREAM
            d.rectangle([S(cx), S(sy), S(cx + cw), S(sy + sh)], fill=rgb(base, 50))
            fill = 1 if i < seg else (frac if i == seg else 0)
            if fill > 0: d.rectangle([S(cx), S(sy), S(cx + cw * fill), S(sy + sh)], fill=rgb(base, 235))
        mx = sx + (seg - 1) * (cw + gap) + cw * frac
        d.polygon([(S(mx), S(sy - 3)), (S(mx - 9), S(sy - 17)), (S(mx + 9), S(sy - 17))], fill=rgb(CREAM))
        lf2 = font("nunito", P.get("strip_label_size", 18), 900)
        for txt, x0r, x1r, colr in P.get("strip_labels", []):
            xa = sx + (x0r) * (cw + gap); xb = sx + (x1r) * (cw + gap) - gap
            self.text(d, ((xa + xb) / 2, sy + sh + P.get("strip_label_dy", 26)), txt, lf2, rgb(colr, 200), anchor="ms", spacing=3)
        if P.get("footnote"):
            for i, ln in enumerate(P["footnote"]["lines"]):
                fx, fy = P["footnote"]["xy"]
                self.text(d, (fx, fy + i * P["footnote"].get("size", 18) * 1.35), ln, font("nunito", P["footnote"].get("size", 18), 700), rgb(CREAM, 150), anchor=P["footnote"].get("anchor", "ms"))

    def draw_cards(self, d, t):
        for c in self.cfg.get("cards", []):
            a = ramp(t, c["t0"], c["t0"] + 0.35) * (1 - ramp(t, c["t1"], c["t1"] + 0.35))
            if a <= 0: continue
            cx, cy, cw = c["xy"][0], c["xy"][1], c["w"]
            fs = c.get("size", 34); qf = font("garamond_i", fs, 500)
            words, lines, cur = ("“" + c["text"] + "”").split(), [], ""
            for w in words:
                tr = (cur + " " + w).strip()
                if qf.getlength(tr) / SS > cw - 60 and cur: lines.append(cur); cur = w
                else: cur = tr
            lines.append(cur)
            lh = fs * 1.22; hgt = len(lines) * lh + 30 + 46; up = 14 * (1 - ease_out(ramp(t, c["t0"], c["t0"] + 0.35)))
            top = cy - hgt / 2 + up
            d.rounded_rectangle([S(cx - cw / 2), S(top), S(cx + cw / 2), S(top + hgt)], radius=S(22), fill=rgb(NAVY, int(225 * a)), outline=rgb(GOLD, int(255 * a)), width=S(3))
            for i, ln in enumerate(lines):
                self.text(d, (cx, top + 22 + lh * (i + 0.8)), ln, qf, rgb(CREAM, int(255 * a)), anchor="ms")
            self.text(d, (cx, top + hgt - 22), c["ref"], font("nunito", 24, 900), rgb(GOLD, int(255 * a)), anchor="ms", spacing=2)

    def draw_captions(self, d, t):
        C = self.cfg.get("captions")
        if not C or not self.cap_groups: return
        if t < C.get("start", 0) or t > C.get("end", 1e9): return
        for c in self.cfg.get("cards", []):
            if c["t0"] - 0.05 <= t <= c["t1"] + 0.2 and C.get("hide_with_cards"): return
        gr = next((g for g in self.cap_groups if g[0]["s"] - 0.05 <= t <= g[-1]["e"] + 0.25), None)
        if not gr: return
        size = C["size"]; fo = font("nunito_black", size)
        full = " ".join(w["w"].upper() for w in gr); x = C["x"] - fo.getlength(full) / SS / 2
        pop = clamp(ramp(t, gr[0]["s"] - 0.05, gr[0]["s"] + 0.12))
        if pop < 1:  # small pop-in like the Shorts' captions
            size2 = size * (0.88 + 0.12 * ease_out(pop)); fo = font("nunito_black", size2); x = C["x"] - fo.getlength(full) / SS / 2
        for w in gr:
            txt = w["w"].upper(); active = t >= w["s"] - 0.03
            fill = (rgb(GOLD) if w.get("hl") else rgb("#ffffff")) if active else (255, 255, 255, 140)
            self.text(d, (x, C["y"]), txt, fo, fill, anchor="ls", stroke=C.get("stroke", 7), stroke_fill=rgb(INK))
            x += fo.getlength(txt + " ") / SS

    def draw_hook(self, im, d, t):
        hk = self.cfg.get("hook")
        if not hk or t > hk["t1"] + 0.7: return
        k = smooth(ramp(t, hk["t1"], hk["t1"] + 0.6))
        a = 1 - k
        # scrim
        cy = hk["y"]; half = hk.get("scrim", 330)
        for i in range(24):
            yy = cy - half + i * 2 * half / 24; w = 1 - abs(i - 11.5) / 12
            d.rectangle([0, S(yy), S(self.W), S(yy + 2 * half / 24 + 1)], fill=rgb(NAVY, int(225 * min(1, w * 1.4) * a)))
        size = hk["size"] * (1 + 0.04 * math.sin(min(t, hk["t1"]) * 1.3)) * (1 - 0.3 * k)
        fo = font("fraunces", size, 800)
        n = len(hk["lines"]); y = cy - (n - 1) * size * 0.56 + size * 0.35 - 60 * k
        for i, ln in enumerate(hk["lines"]):
            col = GOLD if i in hk.get("gold_lines", []) else CREAM
            self.text(d, (self.W / 2, y + i * size * 1.12), ln, fo, rgb(col, int(255 * a)), anchor="ms", stroke=2, stroke_fill=rgb(NAVY, int(120 * a)))
        if hk.get("kicker"):
            self.text(d, (self.W / 2, cy - (n - 1) * size * 0.56 - size * 0.9), hk["kicker"], font("nunito", hk.get("kicker_size", 32), 900), rgb(GOLD, int(255 * a)), anchor="ms", spacing=6)

    def endcard(self, f):
        ec = self.cfg["endcard"]; t = f / self.fps
        if not hasattr(self, "_ec_bg"):
            f0 = int(ec["t0"] * self.fps)
            base = self.frame(f0, for_endcard=True)
            self._ec_bg = base.filter(ImageFilter.GaussianBlur(S(16))).point(lambda p: int(p * 0.45))
        u = t - ec["t0"]; z = 1 + 0.06 * u / max(1, ec.get("dur", 3))
        W, H = self._ec_bg.size
        cw, ch = int(W / z), int(H / z); im = self._ec_bg.crop(((W - cw) // 2, (H - ch) // 2, (W + cw) // 2, (H + ch) // 2)).resize((W, H), Image.BILINEAR)
        d = ImageDraw.Draw(im, "RGBA")
        up = lambda d0: (ease_out(ramp(u, d0, d0 + 0.8)), 24 * (1 - ease_out(ramp(u, d0, d0 + 0.8))))
        cx = self.W / 2; y = ec["y"]
        self.text(d, (cx, ec.get("kicker_y", y - 200)), ec["kicker"], font("nunito", ec.get("kicker_size", 34), 900), rgb(GOLD), anchor="ms", spacing=7)
        a, dy = up(0.2); size = ec.get("size", 100)
        for i, ln in enumerate(ec["lines"]):
            self.text(d, (cx, y + i * size * 1.08 + dy), ln, font("fraunces", size, 800), rgb(GOLD if i else CREAM, int(255 * a)), anchor="ms")
        yl = y + len(ec["lines"]) * size * 1.08
        if ec.get("follow"):
            a, dy = up(0.6)
            self.text(d, (cx, yl + ec.get("follow_gap", 40) + dy), ec["follow"], font("nunito", ec.get("follow_size", 60), 800), rgb(CREAM, int(255 * a)), anchor="ms")
        a, dy = up(0.9)
        self.text(d, (cx, yl + ec.get("brand_gap", 150) + dy), ec.get("brand", "The Bible, Lived"), font("nunito", ec.get("brand_size", 44), 800), rgb(CREAM, int(215 * a)), anchor="ms", spacing=2)
        return im

    def out(self, f):
        return self.frame(f).reduce(SS) if SS > 1 else self.frame(f)


# ---------------------------------------------------------------- parallel encode
R = None


def work(args):
    f0, f1, path, fps, W, H = args
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        ff.stdin.write(R.out(f).tobytes())
        if (f - f0) % 600 == 0: print(f"  [{os.getpid()}] frame {f}/{f1}", flush=True)
    ff.stdin.close(); ff.wait()
    return path


def main():
    global R
    ap = argparse.ArgumentParser(); ap.add_argument("config"); ap.add_argument("out")
    ap.add_argument("--workers", type=int, default=4); ap.add_argument("--from", dest="t0", type=float, default=0); ap.add_argument("--to", dest="t1", type=float)
    ap.add_argument("--stills"); ap.add_argument("--stilldir")
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    R = Race(cfg)
    if a.stills:
        os.makedirs(a.stilldir, exist_ok=True)
        for s in a.stills.split(","):
            R.out(int(float(s) * R.fps)).save(f"{a.stilldir}/still_{float(s):07.2f}.png")
        print("stills ->", a.stilldir); return
    f0 = int(a.t0 * R.fps); f1 = int((a.t1 or R.dur) * R.fps)
    n = max(1, min(a.workers, (f1 - f0) // 60)); cuts = np.linspace(f0, f1, n + 1).astype(int)
    tmp = pathlib.Path(a.out + ".parts"); tmp.mkdir(parents=True, exist_ok=True)
    jobs = [(int(cuts[i]), int(cuts[i + 1]), str(tmp / f"p{i}.mp4"), R.fps, R.W, R.H) for i in range(n)]
    import multiprocessing as mp
    with mp.get_context("fork").Pool(n) as pool: parts = pool.map(work, jobs)
    (tmp / "list.txt").write_text("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-c", "copy", a.out], check=True)
    for p in parts: os.remove(p)
    os.remove(tmp / "list.txt"); tmp.rmdir()
    print("rendered", a.out, f"{(f1 - f0) / R.fps:.1f}s")


if __name__ == "__main__":
    main()
