// Typography: scripture cards, titles, labels, captions.
// Scripture is always set in the serif (EB Garamond italic) on a paper card with
// reference + translation, so viewers can tell Scripture from commentary at a glance.
(function () {
  const { el, g, set } = S;

  // measure text width with a canvas (fonts are preloaded)
  const ctx = document.createElement('canvas').getContext('2d');
  S.measure = (txt, font) => { ctx.font = font; return ctx.measureText(txt).width; };
  S.wrapPx = function (text, font, maxW) {
    const words = text.split(/\s+/); const lines = []; let cur = '';
    for (const w of words) { const t = cur ? cur + ' ' + w : w; if (S.measure(t, font) > maxW && cur) { lines.push(cur); cur = w; } else cur = t; }
    if (cur) lines.push(cur); return lines;
  };

  // opts: {text, ref, x, y, w, size, align:'center', dark}
  S.scriptureCard = function (parent, o) {
    o = Object.assign({ x: 960, y: 540, w: 1100, size: 52, dark: false, translation: 'World English Bible' }, o);
    const font = `italic 500 ${o.size}px "EB Garamond"`;
    const lines = S.wrapPx('“' + o.text.replace(/^[“"]|[”"]$/g, '') + '”', font, o.w - 140);
    const lh = o.size * 1.28; const h = lines.length * lh + 150;
    const root = g(parent);
    const card = g(root);
    const bgc = o.dark ? 'rgba(18,22,44,0.86)' : '#fbf3e4';
    const fg = o.dark ? '#fbf3e4' : '#2a2438';
    el('rect', { x: -o.w / 2, y: -h / 2, width: o.w, height: h, rx: 14, fill: bgc, filter: 'url(#paperShadow)' }, card);
    el('rect', { x: -o.w / 2 + 16, y: -h / 2 + 16, width: o.w - 32, height: h - 32, rx: 8, fill: 'none', stroke: o.dark ? 'rgba(242,193,78,0.5)' : 'rgba(200,100,59,0.35)', 'stroke-width': 2 }, card);
    const tl = [];
    lines.forEach((ln, i) => tl.push(el('text', { x: 0, y: -h / 2 + 70 + o.size * 0.85 + i * lh, 'text-anchor': 'middle', 'font-family': 'EB Garamond', 'font-style': 'italic', 'font-weight': 500, 'font-size': o.size, fill: fg, text: ln }, card)));
    const refY = h / 2 - 46;
    el('rect', { x: -40, y: refY - 34, width: 80, height: 3, fill: '#c8643b' }, card);
    const ref = el('text', { x: 0, y: refY, 'text-anchor': 'middle', 'font-family': o.refFont || 'Fraunces', 'font-weight': o.refFont ? 800 : 700,   // o.refFont: opt-in (skit s001)
       'font-size': 30, 'letter-spacing': 2, fill: o.dark ? '#f2c14e' : '#a9503a', text: o.pretty.toUpperCase() }, card);
    el('text', { x: 0, y: refY + 30, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 600, 'font-size': 18, 'letter-spacing': 3, fill: o.dark ? 'rgba(251,243,228,0.6)' : 'rgba(42,36,56,0.5)', text: o.translation.toUpperCase() }, card);
    return {
      g: root, h,
      // u: seconds since appear, dur: total time shown
      update(u, dur) {
        const a = S.ease.out(S.inv(0, 0.6, u)), z = 1 - S.ease.sine(S.inv(dur - 0.5, dur, u));
        const vis = Math.min(a, z);
        root.setAttribute('transform', `translate(${o.x},${o.y + (1 - a) * 30}) scale(${0.97 + 0.03 * a})`);
        root.setAttribute('opacity', vis.toFixed(3));
        tl.forEach((t, i) => t.setAttribute('opacity', S.ease.sine(S.inv(0.25 + i * 0.35, 0.85 + i * 0.35, u))));
        ref.setAttribute('opacity', S.inv(0.4, 1.2, u));
      },
    };
  };

  S.title = function (parent, o) {
    o = Object.assign({ x: 960, y: 540, size: 92, color: '#fbf3e4', weight: 800, font: 'Fraunces', anchor: 'middle', maxW: 1500, lh: 1.08, shadow: true }, o);
    const root = g(parent, { transform: `translate(${o.x},${o.y})` });
    const fstr = `${o.weight} ${o.size}px "${o.font}"`;
    const lines = o.lines || S.wrapPx(o.text, fstr, o.maxW);
    const els = lines.map((ln, i) => el('text', { x: 0, y: (i - (lines.length - 1) / 2) * o.size * o.lh + o.size * 0.33, 'text-anchor': o.anchor, 'font-family': o.font, 'font-weight': o.weight, 'font-size': o.size, fill: o.color, filter: o.shadow ? 'url(#softShadow)' : null, 'letter-spacing': o.spacing || 0, text: ln }, root));
    return { g: root, els, update(u, dur = 99, stagger = 0.18) {
      els.forEach((e, i) => { const a = S.ease.out(S.inv(i * stagger, i * stagger + 0.6, u)); e.setAttribute('opacity', a * (1 - S.inv(dur - 0.4, dur, u))); e.setAttribute('transform', `translate(0,${(1 - a) * 24})`); });
    } };
  };

  // small hand-lettered label with pill background
  S.label = function (parent, o) {
    o = Object.assign({ size: 34, bg: '#fbf3e4', fg: '#2a2438', pad: 18 }, o);
    const root = g(parent);
    const w = S.measure(o.text, `800 ${o.size}px Nunito`) + o.pad * 2;
    el('rect', { x: -w / 2, y: -o.size * 0.95, width: w, height: o.size * 1.6, rx: o.size * 0.8, fill: o.bg, filter: 'url(#softShadow)' }, root);
    el('text', { x: 0, y: o.size * 0.18, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 800, 'font-size': o.size, fill: o.fg, text: o.text }, root);
    return { g: root, w, update(u, x, y, dur = 99) {
      const a = S.ease.back(S.inv(0, 0.45, u)); const z = 1 - S.inv(dur - 0.3, dur, u);
      root.setAttribute('transform', `translate(${x},${y}) scale(${Math.max(0.001, a)})`); root.setAttribute('opacity', S.clamp(Math.min(S.inv(0, 0.2, u), z)));
    } };
  };

  // word-level captions (used by the Short). words: [{w, s, e}]
  S.captions = function (parent, words, o) {
    o = Object.assign({ x: 540, y: 1460, size: 74, maxChars: 18, hi: '#f2c14e' }, o);
    // group words into short phrases
    const groups = []; let cur = [];
    for (const w of words) {
      const len = cur.map(c => c.w).join(' ').length + w.w.length;
      const brk = cur.length && (len > o.maxChars || /[.!?,;:]$/.test(cur[cur.length - 1].w) || w.s - cur[cur.length - 1].e > 0.35);
      if (brk) { groups.push(cur); cur = []; }
      cur.push(w);
    }
    if (cur.length) groups.push(cur);
    const root = g(parent);
    return { update(t) {
      while (root.firstChild) root.firstChild.remove();
      const gi = groups.findIndex(gr => t >= gr[0].s - 0.05 && t <= gr[gr.length - 1].e + 0.25);
      if (gi < 0) return;
      const gr = groups[gi];
      const font = `900 ${o.size}px Nunito`;
      const full = gr.map(w => w.w.toUpperCase()).join(' ');
      let x = o.x - S.measure(full, font) / 2;
      const pop = S.ease.back(S.inv(gr[0].s - 0.05, gr[0].s + 0.12, t));
      const gg = g(root, { transform: `translate(${o.x},${o.y}) scale(${0.85 + 0.15 * pop}) translate(${-o.x},${-o.y})` });
      for (const w of gr) {
        const txt = w.w.toUpperCase(); const active = t >= w.s - 0.03;
        const attrs = { x, y: o.y, 'font-family': 'Nunito', 'font-weight': 900, 'font-size': o.size, 'paint-order': 'stroke', stroke: '#141a33', 'stroke-width': 14, 'stroke-linejoin': 'round', fill: active ? (w.hl ? o.hi : '#ffffff') : 'rgba(255,255,255,0.55)', text: txt };
        el('text', attrs, gg);
        x += S.measure(txt + ' ', font);
      }
    } };
  };
})();
