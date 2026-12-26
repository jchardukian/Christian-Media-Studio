// Core: SVG helpers, easing, keyframes, camera, scene timeline.
// Everything is a pure function of time so any frame can be rendered independently
// (lets several workers render different frame ranges in parallel).
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const S = (window.S = {});

  S.W = (window.STAGE && window.STAGE.w) || 1920; S.H = (window.STAGE && window.STAGE.h) || 1080;

  S.el = function (tag, attrs, parent) {
    const e = document.createElementNS(NS, tag);
    if (attrs) for (const k in attrs) {
      if (k === 'text') e.textContent = attrs[k];
      else if (attrs[k] !== undefined && attrs[k] !== null) e.setAttribute(k, attrs[k]);
    }
    if (parent) parent.appendChild(e);
    return e;
  };
  S.g = (parent, attrs) => S.el('g', attrs || {}, parent);
  S.set = (e, attrs) => { for (const k in attrs) e.setAttribute(k, attrs[k]); return e; };

  // ---------- math ----------
  S.clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  S.lerp = (a, b, t) => a + (b - a) * t;
  S.inv = (a, b, x) => S.clamp((x - a) / (b - a));
  S.ease = {
    linear: t => t,
    in: t => t * t * t,
    out: t => 1 - Math.pow(1 - t, 3),
    inOut: t => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2),
    sine: t => -(Math.cos(Math.PI * t) - 1) / 2,
    back: t => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); },
  };
  // smooth 0..1 ramp between a and b
  S.ramp = (t, a, b, e = 'inOut') => S.ease[e](S.inv(a, b, t));
  // keyframes: [[t, value, easeName?], ...]; value may be number or object of numbers
  S.kf = function (t, keys) {
    if (t <= keys[0][0]) return keys[0][1];
    for (let i = 0; i < keys.length - 1; i++) {
      const [t0, v0] = keys[i], [t1, v1, e] = keys[i + 1];
      if (t <= t1) {
        const u = S.ease[e || 'inOut'](S.inv(t0, t1, t));
        if (typeof v0 === 'number') return S.lerp(v0, v1, u);
        const o = {};
        for (const k in v0) o[k] = typeof v0[k] === 'number' ? S.lerp(v0[k], v1[k], u) : (u < 0.5 ? v0[k] : v1[k]);
        return o;
      }
    }
    return keys[keys.length - 1][1];
  };
  // deterministic pseudo-random
  S.rand = function (seed) {
    let s = seed >>> 0 || 1;
    return () => { s ^= s << 13; s ^= s >>> 17; s ^= s << 5; return ((s >>> 0) % 100000) / 100000; };
  };
  // smooth 1D noise (sum of sines) for organic idle motion
  S.wobble = (t, seed = 0, f = 1) => (Math.sin(t * 1.3 * f + seed) * 0.5 + Math.sin(t * 0.71 * f + seed * 2.1) * 0.3 + Math.sin(t * 2.3 * f + seed * 0.7) * 0.2);

  // ---------- defs (gradients, filters) ----------
  S.uid = (() => { let i = 0; return p => (p || 'id') + (++i); })();
  S.defs = null;
  S.linGrad = function (stops, x1 = 0, y1 = 0, x2 = 0, y2 = 1) {
    const id = S.uid('lg');
    const g = S.el('linearGradient', { id, x1, y1, x2, y2 }, S.defs);
    stops.forEach(([o, c, op]) => S.el('stop', { offset: o, 'stop-color': c, 'stop-opacity': op === undefined ? 1 : op }, g));
    return `url(#${id})`;
  };
  S.radGrad = function (stops, cx = 0.5, cy = 0.5, r = 0.5) {
    const id = S.uid('rg');
    const g = S.el('radialGradient', { id, cx, cy, r }, S.defs);
    stops.forEach(([o, c, op]) => S.el('stop', { offset: o, 'stop-color': c, 'stop-opacity': op === undefined ? 1 : op }, g));
    return `url(#${id})`;
  };

  // ---------- palette (house style: warm cut-paper storybook) ----------
  S.P = {
    ink: '#1f2a44', night: '#1b2340', night2: '#2a3560', dusk: '#e9a46a', gold: '#f2c14e', amber: '#e8933a',
    cream: '#fbf3e4', paper: '#f4e8d0', terracotta: '#c8643b', clay: '#a9503a', sage: '#8fae8b', olive: '#5e7d5a',
    forest: '#3f5d4a', sky: '#9cc5d9', skyDeep: '#5d8fb0', rose: '#e58f86', plum: '#6b4a6e', stone: '#b9aa95',
    white: '#fffdf7', shadow: '#0e1326',
  };

  // ---------- scene timeline ----------
  // A scene: { start, dur, build(root, ctx) -> update(tLocal, ctx) , fadeIn, fadeOut }
  S.scenes = [];
  S.addScene = function (sc) { S.scenes.push(sc); return sc; };

  let root, stage, overlay, grainImg, built = new Map();
  S.init = function () {
    root = document.getElementById('stage');
    S.defs = S.el('defs', {}, root);
    // shared filters
    const f = S.el('filter', { id: 'paperShadow', x: '-20%', y: '-20%', width: '140%', height: '150%' }, S.defs);
    S.el('feDropShadow', { dx: 0, dy: 6, stdDeviation: 7, 'flood-color': '#0b1022', 'flood-opacity': 0.28 }, f);
    const f2 = S.el('filter', { id: 'softShadow', x: '-20%', y: '-20%', width: '140%', height: '150%' }, S.defs);
    S.el('feDropShadow', { dx: 0, dy: 3, stdDeviation: 4, 'flood-color': '#0b1022', 'flood-opacity': 0.22 }, f2);
    const f3 = S.el('filter', { id: 'glow', x: '-50%', y: '-50%', width: '200%', height: '200%' }, S.defs);
    S.el('feGaussianBlur', { stdDeviation: 18 }, f3);
    const f4 = S.el('filter', { id: 'blur6', x: '-20%', y: '-20%', width: '140%', height: '140%' }, S.defs);
    S.el('feGaussianBlur', { stdDeviation: 6 }, f4);
    const f5 = S.el('filter', { id: 'blur2' }, S.defs);
    S.el('feGaussianBlur', { stdDeviation: 2 }, f5);

    stage = S.g(root, { id: 'scenes' });
    overlay = S.g(root, { id: 'overlay' });
    // vignette
    S.el('rect', { width: S.W, height: S.H, fill: S.radGrad([[0.55, '#000', 0], [1, '#0a0d1c', 0.42]], 0.5, 0.5, 0.75), 'pointer-events': 'none' }, overlay);
    // film/paper grain (shifted every frame)
    const pat = S.el('pattern', { id: 'grainPat', width: 512, height: 512, patternUnits: 'userSpaceOnUse' }, S.defs);
    grainImg = S.el('image', { href: 'lib/grain.png', width: 512, height: 512 }, pat);
    S.grainRect = S.el('rect', { width: S.W, height: S.H, fill: 'url(#grainPat)', opacity: 0.07, style: 'mix-blend-mode:overlay' }, overlay);
    S.overlay = overlay;
  };

  // persistent overlays (captions etc.) can register an update fn
  S.overlays = [];

  S.renderAt = function (t) {
    // activate scenes overlapping t
    for (const sc of S.scenes) {
      const fi = sc.fadeIn === undefined ? 0.5 : sc.fadeIn, fo = sc.fadeOut === undefined ? 0.5 : sc.fadeOut;
      const active = t >= sc.start - 1e-6 && t < sc.start + sc.dur + fo;
      if (active) {
        if (!built.has(sc)) {
          const g = S.g(stage, {});
          // keep z-order by start time
          const ctx = { scene: sc };
          const upd = sc.build(g, ctx);
          built.set(sc, { g, upd, ctx });
          const arr = [...built.entries()].sort((a, b) => a[0].start - b[0].start);
          arr.forEach(([, v]) => stage.appendChild(v.g));
        }
        const b = built.get(sc);
        const tl = t - sc.start;
        let op = 1;
        if (fi > 0) op = Math.min(op, S.ease.sine(S.inv(0, fi, tl)));
        if (tl > sc.dur) op = Math.min(op, 1 - S.ease.sine(S.inv(sc.dur, sc.dur + fo, tl)));
        b.g.setAttribute('opacity', op.toFixed(4));
        b.upd(tl, b.ctx);
      } else if (built.has(sc)) {
        built.get(sc).g.remove();
        built.delete(sc);
      }
    }
    const k = Math.floor(t * 24) % 8;
    S.grainRect.setAttribute('transform', `translate(${(k * 97) % 512 - 512},${(k * 211) % 512 - 512})`);
    for (const o of S.overlays) o(t);
  };

  // ---------- camera with parallax layers ----------
  // layers: array of {g, depth}; depth 0 = static far background, 1 = subject plane, >1 foreground
  S.camera = function (layers, cam) {
    for (const L of layers) {
      const d = L.depth;
      const z = 1 + (cam.z - 1) * d;
      const x = cam.x * d, y = cam.y * d;
      const rot = (cam.r || 0) * d;
      const cx = L.cx === undefined ? 960 : L.cx, cy = L.cy === undefined ? 540 : L.cy;
      L.g.setAttribute('transform', `translate(${S.W / 2},${S.H / 2}) rotate(${rot}) scale(${z}) translate(${-cx - x},${-cy - y})`);
    }
  };

  // ---------- text helpers ----------
  S.wrap = function (text, maxChars) {
    const words = text.split(/\s+/); const lines = []; let cur = '';
    for (const w of words) {
      if ((cur + ' ' + w).trim().length > maxChars && cur) { lines.push(cur); cur = w; }
      else cur = (cur + ' ' + w).trim();
    }
    if (cur) lines.push(cur);
    return lines;
  };
})();
