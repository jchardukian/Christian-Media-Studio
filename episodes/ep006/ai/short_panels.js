// ep006 spin-off Shorts: shared code-drawn pieces for 9:16 (1080x1920), adapted from ai/overlay.js (the long-form's
// Genesis 5 list, stamps, portraits and claim -> verse -> verdict card), re-laid out for vertical. Loaded after
// episodes/verse/ai/verse_common.js (series tag, hook title, scripture cards, word captions) and before shortN_overlay.js.
// Panels are opaque and paint their own moving background (drifting dust, moving glow, slow push-in): never still.
// Layout keeps the series tag zone (y 226-334) and the caption band (y ~1480-1640) clear.
window.EP6 = (function () {
  const { el, g, ramp, inv, clamp, ease } = S;
  const T = window.TIMINGS, B = {}; T.beats.forEach(b => { B[b.id] = b; });
  const WORDS = (window.EXTRA && window.EXTRA.words) || [], CUTS = (window.EXTRA && window.EXTRA.cuts) || {};
  const s = (id, i, o = 0) => B[id].sentences[i].start + o, e = (id, i, o = 0) => B[id].sentences[i < 0 ? B[id].sentences.length + i : i].end + o;
  const key = x => x.toLowerCase().replace(/[^a-z0-9]/g, '');
  const word = (w, after) => { const t = WORDS.find(x => x.s >= after - 0.3 && key(x.w) === key(w)); if (!t) throw new Error('no word ' + w); return t.s; };
  const GOLD = '#f2c14e', CREAM = '#fbf3e4', NAVY = '#0b1022', RED = '#c8473a';

  // pictures: loaded once into <defs>, drawn with <use> (the renderer waits for them: SCENES_READY)
  const IMG = { Adam: 'race001/portraits/Adam.png', Seth: 'race001/portraits/Seth.png', Enoch: 'race001/portraits/Enoch.png',
    Methuselah: 'pillars/portraits/Methuselah.png', Lamech: 'pillars/portraits/Lamech.png', Noah: 'race001/portraits/Noah.png',
    Moses: 'race001/portraits/Moses.png' };
  const loads = [], hold = g(document.getElementById('stage'), { opacity: 0 });
  for (const [k, p] of Object.entries(IMG)) {
    const im = el('image', { id: 'im_' + k, href: '../episodes/' + p, width: 512, height: 512, preserveAspectRatio: 'xMidYMid slice' }, S.defs);
    loads.push(new Promise(r => { im.addEventListener('load', r); im.addEventListener('error', () => { console.error('image failed', k); r(); }); }));
    el('use', { href: '#im_' + k, width: 4, height: 4 }, hold);
  }
  window.SCENES_READY = Promise.race([Promise.all(loads), new Promise(r => setTimeout(r, 8000))]);

  function portrait(p, k, sz, round = false, stroke = GOLD) {
    const gg = g(p), id = S.uid('cp'), cp = el('clipPath', { id }, S.defs);
    if (round) el('circle', { cx: 0, cy: 0, r: sz / 2 }, cp); else el('rect', { x: -sz / 2, y: -sz / 2, width: sz, height: sz, rx: sz * 0.06 }, cp);
    const inner = g(gg, { 'clip-path': `url(#${id})` });
    el('use', { href: '#im_' + k, transform: `translate(${-sz / 2},${-sz / 2}) scale(${sz / 512})` }, inner);
    if (round) el('circle', { cx: 0, cy: 0, r: sz / 2, fill: 'none', stroke, 'stroke-width': Math.max(3, sz * 0.03) }, gg);
    else el('rect', { x: -sz / 2, y: -sz / 2, width: sz, height: sz, rx: sz * 0.06, fill: 'none', stroke, 'stroke-width': Math.max(3, sz * 0.02) }, gg);
    return gg;
  }
  // full-frame animated background: gradient, a wandering glow, rising dust; the whole panel drifts slowly
  function panel(root, seed = 1, warm = false) {
    el('rect', { x: -40, y: -40, width: 1160, height: 2000, fill: S.linGrad(warm ? [[0, '#3a2030'], [0.55, '#1a1730'], [1, '#090b1a']] : [[0, '#161d3c'], [1, '#070a18']]) }, root);
    const glow = el('ellipse', { cx: 540, cy: 900, rx: 620, ry: 820, fill: S.radGrad([[0, GOLD, warm ? 0.17 : 0.12], [1, GOLD, 0]]) }, root);
    const R = S.rand(seed * 7919), dots = [];
    for (let i = 0; i < 60; i++) dots.push({ x: R() * 1080, y: R() * 1920, r: 1.2 + R() * 3.4, v: 10 + R() * 26, ph: R() * 6, o: 0.15 + R() * 0.45, c: el('circle', { r: 2, fill: R() < 0.8 ? GOLD : CREAM }, root) });
    return u => {
      root.setAttribute('transform', `translate(${(Math.sin(u * 0.55 + seed) * 10).toFixed(2)},${(Math.cos(u * 0.55 + seed) * 12).toFixed(2)})`);
      glow.setAttribute('cx', 540 + Math.sin(u * 0.33 + seed) * 120); glow.setAttribute('cy', 900 + Math.cos(u * 0.27 + seed) * 160);
      for (const d of dots) {
        const y = ((d.y - u * d.v) % 2020 + 2020) % 2020 - 50, x = d.x + Math.sin(u * 0.6 + d.ph) * 18;
        d.c.setAttribute('cx', x.toFixed(1)); d.c.setAttribute('cy', y.toFixed(1)); d.c.setAttribute('r', d.r);
        d.c.setAttribute('opacity', (d.o * (0.6 + 0.4 * Math.sin(u * 1.3 + d.ph))).toFixed(3));
      }
    };
  }
  function txt(p, o) {
    return el('text', Object.assign({ 'text-anchor': o.anchor || 'middle', 'font-family': o.font || 'Fraunces', 'font-weight': o.weight || 800, 'font-size': o.size || 48,
      fill: o.color || CREAM, 'font-style': o.italic ? 'italic' : null, 'letter-spacing': o.spacing || 0, filter: o.shadow === false ? null : 'url(#softShadow)', text: o.text }, o.x !== undefined ? { x: o.x, y: o.y } : {}), p);
  }
  const vis = (u, a, b, fi = 0.4, fo = 0.4) => Math.min(ease.out(inv(a, a + fi, u)), 1 - ease.sine(inv(b - fo, b, u)));
  function stamp(p, text = 'THEN HE DIED', size = 30, col = RED, cross = false) {
    const gg = g(p), w = S.measure(text, `900 ${size}px Nunito`) + 2 * text.length + 34 + (cross ? size * 1.6 : 0);
    el('rect', { x: -w / 2, y: -size * 0.95, width: w, height: size * 1.7, rx: 8, fill: 'rgba(200,71,58,0.13)', stroke: col, 'stroke-width': Math.max(4, size / 8) }, gg);
    if (cross) el('path', { d: `M ${-w / 2 + size * 0.55} ${-size * 0.38} l ${size * 0.76} ${size * 0.76} m 0 ${-size * 0.76} l ${-size * 0.76} ${size * 0.76}`, stroke: col, 'stroke-width': size / 5, 'stroke-linecap': 'round' }, gg);
    el('text', { x: cross ? size * 0.8 : 0, y: size * 0.36, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 900, 'font-size': size, fill: col, 'letter-spacing': 2, text }, gg);
    return gg;
  }
  const land = (node, x, y, t, t0, rot = -6) => {   // a stamp lands at absolute time t0
    const k = inv(t0, t0 + 0.18, t); node.setAttribute('opacity', t < t0 ? 0 : 1);
    node.setAttribute('transform', `translate(${x},${y}) rotate(${rot}) scale(${(1.7 - 0.7 * ease.out(k)).toFixed(3)})`);
  };
  return { s, e, word, CUTS, GOLD, CREAM, NAVY, RED, portrait, panel, txt, vis, stamp, land };
})();
