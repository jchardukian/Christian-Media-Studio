// ep006 overlay ("3 Men in the Bible Who NEVER Died?"), rendered with --alpha over ai/out/track.mp4.
// Code-drawn, $0: scripture cards (from script.json cards), the Genesis 5 list with its "then he died" stamps, the
// lifespans chart, the claim -> verse -> verdict cards, the separation and whirlwind (2 Kings 2:11), maps, labels.
// Opaque graphics paint their own animated background (drifting dust, moving glow) so no frame is ever still.
// Scripture text on screen is always exact WEB wording (Garamond italic); readings/interpretations are labelled as such
// (Nunito, "A COMMON READING" / "READINGS, NOT SCRIPTURE"). Captions are burned in separately (ai/subtitles.py).
(function () {
  const { el, g, ramp, inv, clamp, ease, lerp } = S;
  const T = window.TIMINGS, B = {}; T.beats.forEach(b => { B[b.id] = b; });
  const WORDS = (window.EXTRA && window.EXTRA.words) || [];
  const s = (id, i, o = 0) => B[id].sentences[i].start + o, e = (id, i, o = 0) => B[id].sentences[i].end + o;
  const key = x => x.toLowerCase().replace(/[^a-z0-9]/g, '');
  const word = (w, after, fb) => { const t = WORDS.find(x => x.s >= after - 0.3 && key(x.w) === key(w)); return t ? t.s : (fb === undefined ? after : fb); };
  window.EPISODE_DURATION = T.duration;
  const GOLD = '#f2c14e', CREAM = '#fbf3e4', NAVY = '#0b1022', RED = '#c8473a', FIRE = '#ff9a3c';

  // ---------- pictures: loaded once into <defs>, drawn with <use> (the renderer waits for them: SCENES_READY)
  const IMG = { Adam: 'race001/portraits/Adam.png', Seth: 'race001/portraits/Seth.png', Enoch: 'race001/portraits/Enoch.png',
    Methuselah: 'pillars/portraits/Methuselah.png', Lamech: 'pillars/portraits/Lamech.png', Noah: 'race001/portraits/Noah.png',
    Elijah: 'race001/portraits/Elijah.png', Elisha: 'race001/portraits/Elisha.png', Moses: 'race001/portraits/Moses.png' };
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

  // ---------- shared pieces
  function panel(root, seed = 1, warm = false) {
    el('rect', { x: -20, y: -20, width: 1960, height: 1120, fill: S.linGrad(warm ? [[0, '#3a2030'], [0.55, '#1a1730'], [1, '#090b1a']] : [[0, '#161d3c'], [1, '#070a18']]) }, root);
    const glow = el('ellipse', { cx: 960, cy: 520, rx: 820, ry: 470, fill: S.radGrad([[0, GOLD, warm ? 0.16 : 0.11], [1, GOLD, 0]]) }, root);
    const R = S.rand(seed * 7919), dots = [];
    for (let i = 0; i < 46; i++) dots.push({ x: R() * 1920, y: R() * 1080, r: 1.2 + R() * 3.2, v: 8 + R() * 22, ph: R() * 6, o: 0.15 + R() * 0.45, c: el('circle', { r: 2, fill: R() < 0.8 ? GOLD : CREAM }, root) });
    return u => {
      // slow constant-speed drift of the whole panel (about 6-7 px/s): graphic screens never sit still (owner motion rule; freezedetect)
      root.setAttribute('transform', `translate(${(Math.sin(u * 0.55 + seed) * 12).toFixed(2)},${(Math.cos(u * 0.55 + seed) * 9).toFixed(2)})`);
      glow.setAttribute('cx', 960 + Math.sin(u * 0.23 + seed) * 140); glow.setAttribute('cy', 520 + Math.cos(u * 0.19 + seed) * 50);
      for (const d of dots) {
        const y = ((d.y - u * d.v) % 1180 + 1180) % 1180 - 50, x = d.x + Math.sin(u * 0.6 + d.ph) * 18;
        d.c.setAttribute('cx', x.toFixed(1)); d.c.setAttribute('cy', y.toFixed(1)); d.c.setAttribute('r', d.r);
        d.c.setAttribute('opacity', (d.o * (0.6 + 0.4 * Math.sin(u * 1.3 + d.ph))).toFixed(3));
      }
    };
  }
  function txt(p, o) {
    return el('text', Object.assign({ 'text-anchor': o.anchor || 'middle', 'font-family': o.font || 'Fraunces', 'font-weight': o.weight || 800, 'font-size': o.size || 48,
      fill: o.color || CREAM, 'font-style': o.italic ? 'italic' : null, 'letter-spacing': o.spacing || 0, filter: o.shadow === false ? null : 'url(#softShadow)', text: o.text }, o.x !== undefined ? { x: o.x, y: o.y } : {}), p);
  }
  // fade/slide helper: visible between a and b (scene-local), returns 0..1
  const vis = (u, a, b, fi = 0.4, fo = 0.4) => Math.min(ease.out(inv(a, a + fi, u)), 1 - ease.sine(inv(b - fo, b, u)));
  function show(node, u, a, b, dy = 18, fi = 0.45) { const v = vis(u, a, b, fi); node.setAttribute('opacity', v.toFixed(3)); node.setAttribute('transform', `translate(0,${((1 - Math.min(1, inv(a, a + fi, u))) * dy).toFixed(1)})`); return v; }
  // pill label (reference or section tag)
  function pill(p, text, o = {}) {
    const size = o.size || 30, font = `${o.weight || 900} ${size}px Nunito`, sp = o.spacing === undefined ? 2 : o.spacing, w = S.measure(text, font) + sp * text.length + size * 1.4;
    const gg = g(p);
    el('rect', { x: o.left ? 0 : -w / 2, y: -size * 0.95, width: w, height: size * 1.75, rx: size * 0.87, fill: o.bg || 'rgba(11,16,34,0.78)', stroke: o.stroke || 'rgba(242,193,78,0.75)', 'stroke-width': 2.5 }, gg);
    el('text', { x: o.left ? w / 2 : 0, y: size * 0.33, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': o.weight || 900, 'font-size': size, fill: o.color || GOLD, 'letter-spacing': o.spacing === undefined ? 2 : o.spacing, text }, gg);
    return { g: gg, w };
  }
  // a timed overlay label (absolute times), slides in
  function tag(text, x, y, t0, t1, o = {}) {
    S.addScene({ start: t0, dur: t1 - t0, fadeIn: 0, fadeOut: 0, build(root) {
      const pp = pill(root, text, o); const D = t1 - t0;
      return u => { const a = ease.back(inv(0, 0.45, u)), v = Math.min(inv(0, 0.2, u), 1 - inv(D - 0.35, D, u));
        pp.g.setAttribute('transform', `translate(${x},${y}) scale(${(0.85 + 0.15 * a).toFixed(3)})`); pp.g.setAttribute('opacity', clamp(v).toFixed(3)); };
    } });
  }
  // an interpretation note: small kicker + sentence, on a dark band (clearly not scripture)
  function reading(kicker, text, t0, t1, y = 175, o = {}) {
    S.addScene({ start: t0, dur: t1 - t0, fadeIn: 0, fadeOut: 0, build(root) {
      const D = t1 - t0, gg = g(root), size = o.size || 44;
      const lines = S.wrapPx(text, `800 ${size}px Nunito`, 1500), h = 70 + lines.length * size * 1.25;
      el('rect', { x: 960 - 840, y: y - 58, width: 1680, height: h + 20, rx: 24, fill: 'rgba(11,16,34,0.80)', stroke: 'rgba(251,243,228,0.25)', 'stroke-width': 2 }, gg);
      txt(gg, { text: kicker, x: 960, y: y - 12, size: 24, font: 'Nunito', weight: 900, color: o.kc || '#9cc5d9', spacing: 4, shadow: false });
      lines.forEach((ln, i) => txt(gg, { text: ln, x: 960, y: y + 40 + i * size * 1.25, size, font: 'Nunito', weight: 800, color: CREAM, shadow: false }));
      return u => show(gg, u, 0, D, 16);
    } });
  }

  // ---------- scripture cards (every card in script.json), timed to their sentences
  const PRETTY = { HEB: 'Hebrews', GEN: 'Genesis', '2KI': '2 Kings', PSA: 'Psalm', DEU: 'Deuteronomy', JOH: 'John', MAT: 'Matthew', MAL: 'Malachi', '2CH': '2 Chronicles', '1CO': '1 Corinthians', '1TH': '1 Thessalonians' };
  const pretty = r => { const [b, cv] = r.split(' '); return `${PRETTY[b] || b} ${cv.replace('-', '–')}`; };
  const CARDPOS = { '2KI 2:11': { y: 812, w: 1560, size: 44 }, 'HEB 7:3': { size: 50, w: 1240 } };
  const norm = x => x.replace(/[“”‘’"']/g, '').replace(/\s+/g, ' ').toLowerCase();
  const cards = [];
  for (const b of T.beats) for (const c of b.cards || []) {
    const head = norm(c.text).slice(0, 22), tail = norm(c.text).slice(-14);
    const s0 = b.sentences.find(x => norm(x.text).includes(head)) || b.sentences[0];
    const s1 = b.sentences.find(x => norm(x.text).includes(tail) && x.start >= s0.start) || s0;
    cards.push({ c, t0: s0.start - 0.25, t1: s1.end + 1.6 });
  }
  cards.sort((a, b) => a.t0 - b.t0);
  for (let i = 0; i < cards.length - 1; i++) cards[i].t1 = Math.min(cards[i].t1, cards[i + 1].t0 - 0.1);
  for (const ct of cards) {
    const D = ct.t1 - ct.t0, pos = CARDPOS[ct.c.ref] || {};
    S.addScene({ start: ct.t0, dur: D, fadeIn: 0, fadeOut: 0, build(root) {
      const dim = el('rect', { x: -10, y: -10, width: 1940, height: 1100, fill: NAVY, opacity: 0 }, root);
      const card = S.scriptureCard(root, Object.assign({ text: ct.c.text, pretty: pretty(ct.c.ref), x: 960, y: 520, w: 1180, size: 54 }, pos));
      const dmax = pos.y ? 0.15 : 0.38;
      // the Genesis 5:23-24 card sits ~8 s over a graphic (no footage under it): a slow push-in keeps the picture moving
      const push = ct.c.ref === 'GEN 5:23-24';
      return u => { card.update(u, D); if (push) { const k = inv(0, D, u), y0 = pos.y || 520; card.g.setAttribute('transform', card.g.getAttribute('transform').replace(/scale\(([\d.]+)\)/, (m, v) => `scale(${(+v * (1 + 0.10 * k)).toFixed(4)})`) + ` translate(0,${(-24 * k).toFixed(2)})`); }
        dim.setAttribute('opacity', (dmax * Math.min(inv(0, 0.5, u), 1 - inv(D - 0.5, D, u))).toFixed(3)); };
    } });
  }

  // ---------- hook (0-43 s): clips underneath; light labels only
  tag('HEBREWS 9:27', 250, 96, 1.0, s('b01', 1, 0.2), { size: 28 });
  function sparks(t0, t1, cx, o = {}) {   // embers / whirlwind particles over footage
    S.addScene({ start: t0, dur: t1 - t0, fadeIn: 0.5, fadeOut: 0.5, build(root) {
      const R = S.rand(o.seed || 5), P = [], n = o.n || 90;
      const glow = el('ellipse', { cx, cy: 560, rx: 520, ry: 640, fill: S.radGrad([[0, FIRE, o.whirl ? 0.30 : 0.18], [1, FIRE, 0]]) }, root);
      for (let i = 0; i < n; i++) P.push({ a: R() * 6.283, r0: 40 + R() * 260, h: R(), v: 0.08 + R() * 0.16, sz: 2 + R() * 6, ph: R() * 9, c: el('circle', { fill: R() < 0.5 ? FIRE : (R() < 0.6 ? GOLD : '#ffd9a0') }, root) });
      return u => {
        glow.setAttribute('opacity', (0.75 + 0.25 * Math.sin(u * 3.1)).toFixed(3));
        for (const p of P) {
          const k = ((p.h + u * p.v) % 1);                        // 0 bottom .. 1 top
          let x, y;
          if (o.whirl) { const r = p.r0 * (0.35 + 0.85 * k); const a = p.a + u * (2.2 + 1.5 * (1 - k)); x = cx + Math.cos(a) * r; y = 1120 - k * 1240 + Math.sin(a) * r * 0.18; }
          else { x = cx + Math.sin(p.a + u * 0.9) * p.r0 * 1.6; y = 1120 - k * 1240; }
          p.c.setAttribute('cx', x.toFixed(1)); p.c.setAttribute('cy', y.toFixed(1)); p.c.setAttribute('r', (p.sz * (1 - 0.6 * k)).toFixed(2));
          p.c.setAttribute('opacity', (Math.sin(Math.PI * k) * (0.55 + 0.45 * Math.sin(u * 7 + p.ph))).toFixed(3));
        }
      };
    } });
  }
  sparks(s('b02', 1, -0.15), s('b02', 2, -0.2), 960, { seed: 3, n: 70, whirl: true });
  const tMel = word('Melchizedek', s('b02', 2));
  S.addScene({ start: tMel - 0.2, dur: s('b03', 0, -0.3) - tMel + 0.2, fadeIn: 0, fadeOut: 0.3, build(root) {
    const D = s('b03', 0, -0.3) - tMel + 0.2, a = txt(root, { text: 'MELCHIZEDEK?', x: 960, y: 190, size: 96, color: GOLD });
    const ref = pill(root, 'HEBREWS 7:3', { size: 28 }); const tr = word('neither', s('b02', 2)) - tMel + 0.2;
    return u => { show(a, u, 0, D, 24); ref.g.setAttribute('opacity', vis(u, tr, D).toFixed(3)); ref.g.setAttribute('transform', 'translate(960,265)'); };
  } });
  [['MOSES?', s('b03', 0, -0.15), s('b03', 0, 1.55)], ['JOHN?', s('b03', 0, 1.55), s('b03', 1, -0.1)]].forEach(([t, a, b]) =>
    S.addScene({ start: a, dur: b - a, fadeIn: 0, fadeOut: 0, build(root) { const x = txt(root, { text: t, x: 960, y: 190, size: 96, color: GOLD }); return u => show(x, u, 0, b - a, 20, 0.25); } }));
  // title
  S.addScene({ start: s('b03', 1, -0.1), dur: s('b04', 0, -0.7) - s('b03', 1, -0.1), fadeIn: 0, fadeOut: 0.5, build(root) {
    const D = s('b04', 0, -0.7) - s('b03', 1, -0.1);
    const id = S.uid('sc'), lg = el('linearGradient', { id, x1: 0, y1: 0, x2: 0, y2: 1 }, S.defs);
    [[0, 0.72], [0.75, 0.55], [1, 0]].forEach(([o, a]) => el('stop', { offset: o, 'stop-color': NAVY, 'stop-opacity': a }, lg));
    const sc = el('rect', { x: -10, y: -10, width: 1940, height: 560, fill: `url(#${id})` }, root);
    const t1 = S.title(root, { text: '3 Men in the Bible', y: 170, size: 86, color: CREAM });
    const t2 = S.title(root, { text: 'Who NEVER Died?', y: 285, size: 128, color: GOLD });
    const t3 = S.title(root, { text: 'CHECKED VERSE BY VERSE', y: 385, size: 32, font: 'Nunito', weight: 900, color: 'rgba(251,243,228,0.9)', spacing: 6 });
    return u => { sc.setAttribute('opacity', vis(u, 0, D, 0.5)); t1.update(u - 0.2, D); t2.update(u - 0.7, D); t3.update(u - 1.4, D); };
  } });

  // ---------- Enoch: the Genesis 5 list
  const ROWS = [
    ['Adam', 930, 'Adam', s('b04', 2, -0.2), e('b04', 2, -0.45)], ['Seth', 912, 'Seth', s('b04', 3, -0.2), e('b04', 3, -0.45)],
    ['Enosh', 905, null, s('b04', 4, -0.2), e('b04', 4, -0.45)], ['Kenan', 910, null, s('b04', 5, -0.2), e('b04', 5, -0.45)],
    ['Mahalalel', 895, null, s('b04', 6, -0.2), e('b04', 6, -0.45)], ['Jared', 962, null, s('b04', 7, -0.2), e('b04', 7, -0.45)],
    ['Enoch', 365, 'Enoch', s('b05', 0, 0.9), null], ['Methuselah', 969, 'Methuselah', s('b06', 2, 0.4), e('b06', 3, -0.45)],
    ['Lamech', 777, 'Lamech', s('b06', 4, -0.25), e('b06', 4, -0.45)], ['Noah', null, 'Noah', s('b07', 0, 0.3), null]];
  const tTook = s('b06', 1, -0.1);
  function stamp(p, text = 'THEN HE DIED', size = 30, col = RED) {
    const gg = g(p), w = S.measure(text, `900 ${size}px Nunito`) + 34;
    el('rect', { x: -w / 2, y: -size * 0.95, width: w, height: size * 1.7, rx: 8, fill: 'rgba(200,71,58,0.10)', stroke: col, 'stroke-width': 4 }, gg);
    el('text', { x: 0, y: size * 0.36, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 900, 'font-size': size, fill: col, 'letter-spacing': 2, text }, gg);
    return gg;
  }
  const land = (node, x, y, u, t, rot = -6) => {   // a stamp lands at local time t
    const k = inv(t, t + 0.18, u); node.setAttribute('opacity', u < t ? 0 : 1);
    node.setAttribute('transform', `translate(${x},${y}) rotate(${rot}) scale(${(1.7 - 0.7 * ease.out(k)).toFixed(3)})`);
  };
  function genList(t0, t1, phase) {
    S.addScene({ start: t0, dur: t1 - t0, fadeIn: phase === 1 ? 0.5 : 0.35, fadeOut: 0.35, build(root) {
      const D = t1 - t0, abs = u => u + t0, top = g(root), bg = panel(top, phase), cam = g(top), Y0 = 195, DY = 77;
      txt(cam, { text: 'GENESIS 5', x: 960, y: 92, size: 30, font: 'Nunito', weight: 900, color: GOLD, spacing: 8 });
      txt(cam, { text: 'From Adam to Noah', x: 960, y: 146, size: 44, weight: 700 });
      const rows = ROWS.map(([name, yrs, pk, tin, tst], i) => {
        const y = Y0 + i * DY, gg = g(cam);
        el('rect', { x: 430, y: y - 36, width: 1060, height: 70, rx: 35, fill: name === 'Enoch' ? 'rgba(242,193,78,0.16)' : 'rgba(251,243,228,0.06)' }, gg);
        if (pk) { const pg = portrait(gg, pk, 62, true, name === 'Enoch' ? GOLD : 'rgba(251,243,228,0.6)'); pg.setAttribute('transform', `translate(472,${y})`); }
        else { el('circle', { cx: 472, cy: y, r: 31, fill: '#2a3560', stroke: 'rgba(251,243,228,0.6)', 'stroke-width': 3 }, gg); txt(gg, { text: name[0], x: 472, y: y + 12, size: 32, shadow: false }); }
        txt(gg, { text: name, x: 530, y: y + 15, size: 44, anchor: 'start', weight: 700, color: name === 'Enoch' ? GOLD : CREAM });
        txt(gg, { text: yrs ? `${yrs} YEARS` : '500+ YEARS…', x: 1080, y: y + 12, size: 30, font: 'Nunito', weight: 900, anchor: 'end', color: 'rgba(251,243,228,0.85)', spacing: 2, shadow: false });
        const st = tst ? stamp(gg) : null;
        let took = null, cont = null;
        if (name === 'Enoch') { took = g(gg); el('rect', { x: -150, y: -30, width: 300, height: 58, rx: 10, fill: 'none', stroke: 'rgba(242,193,78,0.7)', 'stroke-width': 3, 'stroke-dasharray': '10 8' }, took); txt(took, { text: 'GOD TOOK HIM', x: 0, y: 11, size: 30, font: 'Nunito', weight: 900, color: GOLD, spacing: 2 }); }
        if (name === 'Noah') cont = txt(gg, { text: 'story continues (Gen 9:29)', x: 1300, y: y + 10, size: 26, font: 'Nunito', weight: 700, color: 'rgba(251,243,228,0.6)', shadow: false });
        return { name, y, gg, tin, tst, st, took, cont };
      });
      let count = null;
      if (phase === 2) { count = g(top); el('rect', { x: 1500, y: 360, width: 360, height: 210, rx: 24, fill: 'rgba(11,16,34,0.85)', stroke: GOLD, 'stroke-width': 3 }, count);
        txt(count, { text: '8 of 9', x: 1680, y: 450, size: 72, color: GOLD }); txt(count, { text: '“then he died”', x: 1680, y: 515, size: 36, font: 'EB Garamond', italic: true, weight: 500 }); }
      return u => {
        bg(u); const t = abs(u);
        cam.setAttribute('transform', `translate(960,540) scale(${(1 + 0.025 * Math.sin(u * 0.12)).toFixed(4)}) translate(-960,-540)`);
        for (const r of rows) {
          const on = phase === 2 ? (r.name !== 'Noah' || t >= r.tin) : t >= r.tin;
          const a = phase === 2 && r.name !== 'Noah' ? 1 : ease.out(inv(r.tin, r.tin + 0.45, t));
          // phase 1: while "Start in Genesis chapter five… from Adam to Noah" is said, the whole line shows faintly (no empty panel)
          const ghost = phase === 1 ? 0.2 * ease.out(inv(t0 + 0.9 + rows.indexOf(r) * 0.22, t0 + 1.5 + rows.indexOf(r) * 0.22, t)) * (1 - inv(s('b04', 2, -0.6), s('b04', 2, 0.1), t)) : 0;
          r.gg.setAttribute('opacity', on ? (a * (phase === 2 && t > s('b07', 2, -0.2) && r.name !== 'Enoch' ? 0.55 : 1)).toFixed(3) : ghost.toFixed(3));
          r.gg.setAttribute('transform', `translate(${((1 - a) * -40).toFixed(1)},0)`);
          if (r.st) land(r.st, 1300, r.y, t, r.tst);
          if (r.took) { r.took.setAttribute('transform', `translate(1300,${r.y})`); r.took.setAttribute('opacity', t < r.tin ? 0 : (0.35 + 0.65 * ease.out(inv(tTook, tTook + 0.6, phase === 2 ? 1e9 : t)) * (0.85 + 0.15 * Math.sin(u * 4))).toFixed(3)); }
        }
        if (count) count.setAttribute('opacity', vis(t, s('b07', 1, -0.2), 1e9));
        if (phase === 2) top.setAttribute('opacity', (1 - inv(s('b07', 3, -0.4), s('b07', 3, 0.1), t)).toFixed(3));
      };
    } });
  }
  genList(s('b04', 0, -0.7), s('b06', 3, -0.25), 1);
  // over Methuselah's pillar: the stamp lands beside it
  S.addScene({ start: s('b06', 3, -0.25), dur: s('b06', 4, -0.3) - s('b06', 3, -0.25), fadeIn: 0, fadeOut: 0, build(root) {
    const t0 = s('b06', 3, -0.25), st = stamp(root, 'THEN HE DIED', 40), ref = pill(root, 'GENESIS 5:27', { size: 28 });
    return u => { land(st, 1500, 560, u + t0, e('b06', 3, -0.45), -8); ref.g.setAttribute('transform', 'translate(420,560)'); ref.g.setAttribute('opacity', vis(u, 0.6, 99)); };
  } });
  genList(s('b06', 4, -0.3), s('b07', 3, 0.15), 2);
  // lifespans chart (the shortest life)
  S.addScene({ start: s('b07', 3, -0.35), dur: s('b08', 0, -0.7) - s('b07', 3, -0.35), fadeIn: 0.45, fadeOut: 0.4, build(root) {
    const D = s('b08', 0, -0.7) - s('b07', 3, -0.35), bg = panel(root, 4), L = ROWS.filter(r => r[1]);
    txt(root, { text: 'YEARS LIVED · GENESIS 5', x: 960, y: 100, size: 30, font: 'Nunito', weight: 900, color: GOLD, spacing: 6 });
    const bars = L.map(([n, y], i) => { const gg = g(root), yy = 175 + i * 84, col = n === 'Enoch' ? GOLD : '#8d97b8';
      txt(gg, { text: n, x: 520, y: yy + 14, size: 38, anchor: 'end', weight: 700, color: n === 'Enoch' ? GOLD : CREAM });
      const r = el('rect', { x: 550, y: yy - 26, height: 52, rx: 10, width: 0, fill: col }, gg);
      const v = txt(gg, { text: String(y), x: 0, y: yy + 13, size: 34, font: 'Nunito', weight: 900, anchor: 'start', color: CREAM, shadow: false });
      return { n, y, r, v, gg }; });
    const note = g(root); txt(note, { text: 'less than half of any other', x: 1320, y: 175 + 6 * 84 + 14, size: 40, font: 'Nunito', weight: 900, color: GOLD, anchor: 'start' });
    return u => { bg(u);
      bars.forEach((b, i) => { const k = ease.out(inv(0.2 + i * 0.12, 1.2 + i * 0.12, u)), w = 980 * b.y / 969 * k;
        b.r.setAttribute('width', w.toFixed(1)); b.v.setAttribute('x', (565 + w).toFixed(1)); b.v.setAttribute('opacity', k.toFixed(3));
        b.gg.setAttribute('opacity', (b.n === 'Enoch' || u < 3.4 ? 1 : 0.5).toFixed(2)); });
      const tn = s('b07', 3, 3.2) - s('b07', 3, -0.35); note.setAttribute('opacity', vis(u, tn, D)); note.setAttribute('transform', `translate(${((1 - ease.out(inv(tn, tn + 0.5, u))) * -30).toFixed(1)},0)`);
    };
  } });
  tag('MAN #1 · ENOCH', 230, 62, s('b04', 0, -0.2), s('b04', 1, 0.6), { size: 26 });

  // "he was not found": the portrait dissolves into light
  S.addScene({ start: s('b08', 4, -0.25), dur: s('b09', 0, -0.3) - s('b08', 4, -0.25), fadeIn: 0.3, fadeOut: 0.35, build(root) {
    const D = s('b09', 0, -0.3) - s('b08', 4, -0.25), bg = panel(root, 6, true), pg = portrait(root, 'Enoch', 440), R = S.rand(11), P = [];
    const q = txt(root, { text: '“he was not found”', x: 960, y: 140, size: 58, font: 'EB Garamond', italic: true, weight: 500 });
    const ref = txt(root, { text: 'GENESIS 5:24', x: 960, y: 196, size: 26, font: 'Nunito', weight: 900, color: GOLD, spacing: 4 });
    for (let i = 0; i < 120; i++) P.push({ x: 960 + (R() - 0.5) * 440, y: 560 + (R() - 0.5) * 440, v: 60 + R() * 160, d: R() * 1.6, c: el('circle', { r: 1.5 + R() * 3.5, fill: R() < 0.6 ? GOLD : CREAM }, root) });
    return u => { bg(u); const k = inv(0.9, D - 0.4, u);
      pg.setAttribute('transform', `translate(960,${(560 - 30 * k).toFixed(1)}) scale(${(1 + 0.05 * k).toFixed(3)})`); pg.setAttribute('opacity', (1 - ease.inOut(k)).toFixed(3));
      for (const p of P) { const t = Math.max(0, u - 0.9 - p.d * k); p.c.setAttribute('cx', p.x.toFixed(1)); p.c.setAttribute('cy', (p.y - t * p.v).toFixed(1)); p.c.setAttribute('opacity', (u < 0.9 ? 0 : clamp(1 - t / 2.2) * k * 1.6).toFixed(3)); }
      q.setAttribute('opacity', vis(u, 0.3, D)); ref.setAttribute('opacity', vis(u, 0.6, D)); };
  } });
  // "translated" = carried across
  S.addScene({ start: s('b09', 3, -0.25), dur: s('b10', 0, -0.25) - s('b09', 3, -0.25), fadeIn: 0.35, fadeOut: 0.35, build(root) {
    const D = s('b10', 0, -0.25) - s('b09', 3, -0.25), bg = panel(root, 7);
    const w = txt(root, { text: 'TRANSLATED', x: 960, y: 250, size: 110, color: GOLD, spacing: 6 });
    const m = txt(root, { text: 'carried across: moved from one place to another', x: 960, y: 340, size: 44, font: 'Nunito', weight: 800 });
    const r = txt(root, { text: 'HEBREWS 11:5', x: 960, y: 140, size: 26, font: 'Nunito', weight: 900, color: 'rgba(251,243,228,0.8)', spacing: 5 });
    const path = el('path', { d: 'M 560 780 Q 960 380 1360 780', fill: 'none', stroke: GOLD, 'stroke-width': 6, 'stroke-linecap': 'round', 'stroke-dasharray': '1200', 'stroke-dashoffset': 1200 }, root);
    [560, 1360].forEach(x => el('circle', { cx: x, cy: 780, r: 14, fill: CREAM }, root));
    const dot = el('circle', { r: 20, fill: GOLD, filter: 'url(#softShadow)' }, root), halo = el('circle', { r: 46, fill: S.radGrad([[0, GOLD, 0.55], [1, GOLD, 0]]) }, root);
    return u => { bg(u); show(w, u, 0.1, D); show(m, u, 0.5, D); r.setAttribute('opacity', vis(u, 0.2, D));
      const k = ease.inOut(inv(0.7, 3.4, u)); path.setAttribute('stroke-dashoffset', (1200 * (1 - k)).toFixed(1));
      const x = lerp(560, 1360, k), y = (1 - k) * (1 - k) * 780 + 2 * (1 - k) * k * 380 + k * k * 780;
      [dot, halo].forEach(c => { c.setAttribute('cx', x.toFixed(1)); c.setAttribute('cy', y.toFixed(1)); c.setAttribute('opacity', vis(u, 0.6, D)); }); };
  } });
  // man #1 / man #2 badges
  function badge(title, sub, t0, t1) {
    S.addScene({ start: t0, dur: t1 - t0, fadeIn: 0, fadeOut: 0, build(root) {
      const D = t1 - t0, gg = g(root), w = 860;
      el('rect', { x: 960 - w / 2, y: 70, width: w, height: 170, rx: 28, fill: 'rgba(11,16,34,0.86)', stroke: GOLD, 'stroke-width': 3 }, gg);
      el('circle', { cx: 960 - w / 2 + 92, cy: 155, r: 48, fill: GOLD }, gg);
      el('path', { d: `M ${960 - w / 2 + 68} 157 l 17 18 l 34 -40`, fill: 'none', stroke: NAVY, 'stroke-width': 11, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, gg);
      txt(gg, { text: title, x: 960 - w / 2 + 170, y: 148, size: 54, anchor: 'start', color: GOLD });
      txt(gg, { text: sub, x: 960 - w / 2 + 172, y: 202, size: 28, font: 'Nunito', weight: 800, anchor: 'start', shadow: false });
      return u => { const a = ease.back(inv(0, 0.5, u)); gg.setAttribute('opacity', vis(u, 0, D, 0.25)); gg.setAttribute('transform', `translate(960,155) scale(${(0.8 + 0.2 * a).toFixed(3)}) translate(-960,-155)`); };
    } });
  }
  badge('MAN #1: ENOCH', 'Taken, “so that he wouldn’t see death” · Heb 11:5', s('b10', 1, -0.15), s('b10', 3, -0.2));

  // ---------- Elijah
  tag('MAN #2 · ELIJAH', 240, 62, s('b11', 0, -0.1), s('b11', 0, 4.4), { size: 26 });
  tag('1 KINGS 18', 1660, 96, s('b11', 0, 4.0), s('b11', 1, -0.1), { size: 26 });
  // route map
  S.addScene({ start: s('b12', 0, -0.2), dur: s('b12', 1, -0.2) - s('b12', 0, -0.2), fadeIn: 0.35, fadeOut: 0.35, build(root) {
    const t0 = s('b12', 0, -0.2), D = s('b12', 1, -0.2) - t0, bg = panel(root, 8);
    txt(root, { text: '2 KINGS 2', x: 160, y: 110, size: 30, font: 'Nunito', weight: 900, color: GOLD, anchor: 'start', spacing: 6 });
    txt(root, { text: 'schematic · not to scale', x: 160, y: 150, size: 24, font: 'Nunito', weight: 700, color: 'rgba(251,243,228,0.6)', anchor: 'start', shadow: false });
    el('path', { d: 'M 1430 90 C 1400 260 1470 380 1420 520 S 1450 820 1400 1000', fill: 'none', stroke: '#5d8fb0', 'stroke-width': 14, 'stroke-linecap': 'round', opacity: 0.85 }, root);
    txt(root, { text: 'JORDAN RIVER', x: 1500, y: 300, size: 26, font: 'Nunito', weight: 900, color: '#9cc5d9', anchor: 'start', spacing: 3, shadow: false });
    const P = [['GILGAL', 760, 250, s('b12', 0, 0.6)], ['BETHEL', 560, 520, word('Bethel', s('b12', 0))], ['JERICHO', 1120, 720, word('Jericho', s('b12', 0))], ['THE JORDAN', 1400, 740, word('Jordan', s('b12', 0))]];
    const segs = [], marks = P.map(([n, x, y], i) => { const gg = g(root); el('circle', { cx: x, cy: y, r: 16, fill: GOLD, stroke: NAVY, 'stroke-width': 4 }, gg);
      txt(gg, { text: n, x: x + (i === 3 ? -26 : 28), y: y - 22, size: 34, font: 'Nunito', weight: 900, anchor: i === 3 ? 'end' : 'start' }); return gg; });
    for (let i = 1; i < P.length; i++) { const [, x0, y0] = P[i - 1], [, x1, y1] = P[i], L = Math.hypot(x1 - x0, y1 - y0);
      segs.push({ el: el('line', { x1: x0, y1: y0, x2: x1, y2: y1, stroke: CREAM, 'stroke-width': 6, 'stroke-dasharray': `${L}`, 'stroke-dashoffset': L, 'stroke-linecap': 'round' }, root), L, a: P[i - 1][3], b: P[i][3] }); }
    marks.forEach(m => root.appendChild(m));
    return u => { bg(u); const t = u + t0;
      marks.forEach((m, i) => { const a = ease.back(inv(P[i][3] - 0.15, P[i][3] + 0.35, t)); m.setAttribute('opacity', clamp(a * 2)); });
      segs.forEach(sg => sg.el.setAttribute('stroke-dashoffset', (sg.L * (1 - ease.inOut(inv(sg.a, sg.b, t)))).toFixed(1))); };
  } });
  tag('2 KINGS 2:8', 1660, 96, s('b13', 1, -0.1), s('b13', 2, 2.4), { size: 26 });
  reading('A COMMON READING', 'The firstborn son’s “double portion” (Deuteronomy 21:17): Elisha asks to be Elijah’s heir', s('b14', 1, -0.1), s('b14', 2, -0.4), 150, { size: 40 });
  // the separation (2 Kings 2:11)
  const tFire = word('chariot', s('b15', 1)), tWhirl = word('whirlwind', s('b15', 1, 4));
  S.addScene({ start: s('b15', 0, -0.25), dur: s('b16', 1, -0.3) - s('b15', 0, -0.25), fadeIn: 0.4, fadeOut: 0.35, build(root) {
    const t0 = s('b15', 0, -0.25), D = s('b16', 1, -0.3) - t0;
    el('rect', { x: -20, y: -20, width: 1960, height: 1120, fill: S.linGrad([[0, '#141a3a'], [0.6, '#3b2436'], [1, '#6b3a2a']]) }, root);
    const bgd = panel(g(root, { opacity: 0.6 }), 9, true);
    const L = g(root), Rr = g(root); portrait(L, 'Elijah', 300); portrait(Rr, 'Elisha', 300);
    const nl = txt(L, { text: 'ELIJAH', x: 0, y: 205, size: 34, font: 'Nunito', weight: 900, spacing: 4 }), nr = txt(Rr, { text: 'ELISHA', x: 0, y: 205, size: 34, font: 'Nunito', weight: 900, spacing: 4 });
    const R = S.rand(21), F = [], Wp = [];
    for (let i = 0; i < 150; i++) F.push({ x: (R() - 0.5), h: R(), v: 0.5 + R() * 0.9, sz: 3 + R() * 9, ph: R() * 9, c: el('circle', { fill: R() < 0.55 ? FIRE : (R() < 0.5 ? GOLD : '#ffd9a0') }, root) });
    for (let i = 0; i < 140; i++) Wp.push({ a: R() * 6.283, r0: 50 + R() * 170, h: R(), v: 0.25 + R() * 0.35, sz: 2 + R() * 6, c: el('circle', { fill: R() < 0.5 ? '#ffd9a0' : FIRE }, root) });
    const note = g(root); el('rect', { x: 360, y: 60, width: 1200, height: 84, rx: 42, fill: 'rgba(11,16,34,0.82)', stroke: 'rgba(251,243,228,0.35)', 'stroke-width': 2 }, note);
    txt(note, { text: 'OFTEN PAINTED: ELIJAH RIDING THE CHARIOT', x: 960, y: 115, size: 36, font: 'Nunito', weight: 900, color: CREAM, spacing: 2 });
    return u => { bgd(u); const t = u + t0;
      const sep = ease.inOut(inv(tFire, tFire + 1.6, t)), up = ease.in(inv(tWhirl + 0.2, tWhirl + 4.2, t));
      const bob = k => Math.sin(u * 2.4 + k) * 6;
      L.setAttribute('transform', `translate(${(790 - 230 * sep).toFixed(1)},${(420 + bob(0) - 760 * up).toFixed(1)}) scale(${(1 - 0.55 * up).toFixed(3)})`); L.setAttribute('opacity', (1 - inv(0.55, 1, up)).toFixed(3));
      Rr.setAttribute('transform', `translate(${(1130 + 230 * sep).toFixed(1)},${(420 + bob(2)).toFixed(1)})`);
      const fi = Math.min(inv(tFire - 0.2, tFire + 0.8, t), 1 - inv(tWhirl + 4.5, tWhirl + 7.5, t)) * (u < D - 0.1 ? 1 : 0);
      for (const p of F) { const k = (p.h + u * p.v * 0.6) % 1, x = 960 + p.x * (60 + 260 * sep) + Math.sin(u * 3 + p.ph) * 20, y = -40 + k * 1160;
        p.c.setAttribute('cx', x.toFixed(1)); p.c.setAttribute('cy', y.toFixed(1)); p.c.setAttribute('r', (p.sz * (0.5 + 0.5 * Math.sin(Math.PI * k))).toFixed(2)); p.c.setAttribute('opacity', (fi * (0.5 + 0.5 * Math.sin(u * 8 + p.ph))).toFixed(3)); }
      const wi = Math.min(inv(tWhirl - 0.3, tWhirl + 0.7, t), 1 - inv(tWhirl + 5, tWhirl + 6.5, t));
      const cx = 790 - 230 * sep, cy = 420 - 760 * up;
      for (const p of Wp) { const k = (p.h + u * p.v) % 1, r = p.r0 * (0.4 + 0.9 * k), a = p.a + u * 4.2;
        p.c.setAttribute('cx', (cx + Math.cos(a) * r).toFixed(1)); p.c.setAttribute('cy', (cy + 380 - k * 900 + Math.sin(a) * r * 0.22).toFixed(1)); p.c.setAttribute('r', p.sz.toFixed(2)); p.c.setAttribute('opacity', (wi * Math.sin(Math.PI * k)).toFixed(3)); }
      note.setAttribute('opacity', vis(t, s('b16', 0, -0.2), 1e9, 0.35));
    };
  } });
  sparks(s('b16', 1, -0.3), s('b16', 1, 4.8), 960, { seed: 9, n: 130, whirl: true });
  sparks(s('b16', 1, 4.8), s('b16', 2, -0.15), 960, { seed: 12, n: 60 });
  reading('WHAT THE VERSE SAYS', 'Fire came between them, and a whirlwind took Elijah up', s('b16', 1, -0.1), s('b16', 2, -0.3), 150, { size: 44, kc: GOLD });
  tag('2 KINGS 2:13–14', 1640, 96, s('b17', 0, -0.1), s('b17', 1, -0.3), { size: 26 });
  // 50 men / 3 days / 0
  S.addScene({ start: s('b18', 0, -0.1), dur: s('b18', 3, -0.05) - s('b18', 0, -0.1), fadeIn: 0.25, fadeOut: 0.3, build(root) {
    const t0 = s('b18', 0, -0.1), bg = panel(root, 10);
    txt(root, { text: '2 KINGS 2:17', x: 960, y: 170, size: 28, font: 'Nunito', weight: 900, color: GOLD, spacing: 6 });
    const C = [['50', 'MEN', s('b18', 0)], ['3', 'DAYS', s('b18', 1)], ['0', 'FOUND', s('b18', 2)]].map(([n, l, tt], i) => { const gg = g(root);
      txt(gg, { text: n, x: 0, y: 40, size: 220, color: i === 2 ? GOLD : CREAM }); txt(gg, { text: l, x: 0, y: 130, size: 46, font: 'Nunito', weight: 900, spacing: 6 }); return { gg, tt, x: 480 + i * 480 }; });
    return u => { bg(u); const t = u + t0; C.forEach(c => { const a = ease.back(inv(c.tt - 0.1, c.tt + 0.35, t)); c.gg.setAttribute('opacity', clamp(a * 1.5)); c.gg.setAttribute('transform', `translate(${c.x},520) scale(${Math.max(0.01, 0.7 + 0.3 * a).toFixed(3)})`); }); };
  } });
  badge('MAN #2: ELIJAH', 'Taken up “by a whirlwind into heaven” · 2 Kgs 2:11', s('b18', 4, -0.2), s('b19', 0, -0.5));

  // ---------- the third man
  function icon(p, kind) {
    const gg = g(p);
    el('circle', { cx: 0, cy: 0, r: 115, fill: '#2a3560', stroke: GOLD, 'stroke-width': 5 }, gg);
    if (kind === 'crown') {
      el('path', { d: 'M -62 22 L -70 -38 L -34 -8 L 0 -52 L 34 -8 L 70 -38 L 62 22 Z', fill: GOLD }, gg); el('rect', { x: -62, y: 28, width: 124, height: 18, rx: 4, fill: GOLD }, gg);
      el('path', { d: 'M -30 62 q 30 -16 60 0', stroke: CREAM, 'stroke-width': 7, fill: 'none', 'stroke-linecap': 'round' }, gg);
    } else {
      el('rect', { x: -56, y: -62, width: 112, height: 124, rx: 10, fill: CREAM }, gg);
      for (let i = 0; i < 5; i++) el('rect', { x: -38, y: -38 + i * 20, width: i === 4 ? 46 : 76, height: 7, rx: 3, fill: '#a9503a' }, gg);
      el('path', { d: 'M 30 40 l 40 -60', stroke: GOLD, 'stroke-width': 9, 'stroke-linecap': 'round' }, gg);
    }
    return gg;
  }
  S.addScene({ start: s('b19', 0, -0.45), dur: s('b20', 0, -0.4) - s('b19', 0, -0.45), fadeIn: 0.4, fadeOut: 0.4, build(root) {
    const t0 = s('b19', 0, -0.45), bg = panel(root, 12);
    const ttl = txt(root, { text: 'THE THIRD MAN?', x: 960, y: 150, size: 92, color: GOLD });
    const who = [['MELCHIZEDEK', 'priest-king of Salem', 'crown', 'HEBREWS 7:3'], ['MOSES', 'the lawgiver', 'Moses', 'DEUTERONOMY 34:6'], ['JOHN', 'the apostle', 'scroll', 'JOHN 21:23']];
    let after = s('b19', 1);
    // empty slots with a "?" while "Now, the third man. Lists don't agree…" is said (no empty panel before the names)
    const slots = who.map((w, i) => { const gg = g(root);
      el('rect', { x: -200, y: -250, width: 400, height: 520, rx: 26, fill: 'rgba(251,243,228,0.03)', stroke: 'rgba(242,193,78,0.45)', 'stroke-width': 3, 'stroke-dasharray': '14 10' }, gg);
      txt(gg, { text: '?', x: 0, y: 40, size: 200, color: 'rgba(242,193,78,0.55)' }); return gg; });
    const C = who.map(([n, sub, k, ref], i) => { const gg = g(root), x = 500 + i * 460;
      el('rect', { x: -200, y: -250, width: 400, height: 520, rx: 26, fill: 'rgba(251,243,228,0.07)', stroke: 'rgba(242,193,78,0.6)', 'stroke-width': 3 }, gg);
      if (k === 'Moses') portrait(gg, 'Moses', 230, true).setAttribute('transform', 'translate(0,-90)'); else icon(gg, k).setAttribute('transform', 'translate(0,-90)');
      txt(gg, { text: n, x: 0, y: 92, size: n.length > 8 ? 46 : 56, color: CREAM }); txt(gg, { text: sub, x: 0, y: 140, size: 28, font: 'Nunito', weight: 800, color: 'rgba(251,243,228,0.75)', shadow: false });
      const r = txt(gg, { text: ref, x: 0, y: 222, size: 26, font: 'Nunito', weight: 900, color: GOLD, spacing: 3, shadow: false });
      const q = txt(gg, { text: '?', x: 150, y: -170, size: 90, color: GOLD });
      const tt = word(n === 'JOHN' ? 'John' : (n === 'MOSES' ? 'Moses' : 'Melchizedek'), after); after = tt;
      return { gg, x, tt, r, q }; });
    const tr = s('b19', 2, -0.1);
    return u => { bg(u); const t = u + t0; show(ttl, t, s('b19', 0, -0.3), 1e9, 20);
      C.forEach((c, i) => { const a = ease.out(inv(c.tt - 0.2, c.tt + 0.4, t));
        const sa = ease.out(inv(s('b19', 0, 0.5) + i * 0.35, s('b19', 0, 1.1) + i * 0.35, t)) * (1 - a);
        slots[i].setAttribute('opacity', sa.toFixed(3)); slots[i].setAttribute('transform', `translate(${c.x},600) scale(${(0.96 + 0.04 * Math.sin(u * 2 + i)).toFixed(4)})`); c.gg.setAttribute('opacity', a.toFixed(3)); c.gg.setAttribute('transform', `translate(${c.x},${(600 + (1 - a) * 50).toFixed(1)})`);
        c.r.setAttribute('opacity', inv(tr + i * 0.5, tr + i * 0.5 + 0.4, t).toFixed(3)); c.q.setAttribute('transform', `rotate(${(Math.sin(u * 1.5 + i) * 6).toFixed(2)},150,-200)`); }); };
  } });
  tag('THIRD MAN? 1 · MELCHIZEDEK', 300, 62, s('b20', 0, -0.2), s('b20', 0, 5.0), { size: 26 });
  tag('GENESIS 14', 1680, 96, s('b20', 0, 0.8), s('b20', 1, -0.4), { size: 26 });
  // the record: no parents, no birth, no death
  S.addScene({ start: s('b20', 4, -0.2), dur: s('b21', 0, -0.2) - s('b20', 4, -0.2), fadeIn: 0.3, fadeOut: 0.35, build(root) {
    const t0 = s('b20', 4, -0.2), bg = panel(root, 13), gg = g(root);
    el('rect', { x: 560, y: 220, width: 800, height: 600, rx: 16, fill: CREAM, filter: 'url(#paperShadow)' }, gg);
    txt(gg, { text: 'GENESIS 14 · MELCHIZEDEK', x: 960, y: 300, size: 32, font: 'Nunito', weight: 900, color: '#a9503a', spacing: 4, shadow: false });
    const rows = [['PARENTS', s('b20', 4)], ['BIRTH', s('b20', 5)], ['DEATH', s('b20', 6)]].map(([l, tt], i) => { const y = 430 + i * 130;
      txt(gg, { text: l, x: 640, y, size: 40, font: 'Nunito', weight: 900, color: '#2a2438', anchor: 'start', shadow: false });
      el('line', { x1: 860, y1: y + 10, x2: 1280, y2: y + 10, stroke: 'rgba(42,36,56,0.3)', 'stroke-width': 3 }, gg);
      return { v: txt(gg, { text: 'not recorded', x: 1280, y, size: 46, font: 'EB Garamond', italic: true, weight: 600, color: RED, anchor: 'end', shadow: false }), tt }; });
    return u => { bg(u); const t = u + t0; gg.setAttribute('transform', `translate(0,${(Math.sin(u * 0.8) * 6).toFixed(1)})`); rows.forEach(r => r.v.setAttribute('opacity', inv(r.tt - 0.05, r.tt + 0.3, t).toFixed(3))); };
  } });
  // Hebrews 7:3 next to what Genesis records
  S.addScene({ start: s('b22', 0, -0.3), dur: s('b22', 2, -0.2) - s('b22', 0, -0.3), fadeIn: 0.35, fadeOut: 0.35, build(root) {
    const t0 = s('b22', 0, -0.3), bg = panel(root, 14);
    txt(root, { text: 'HEBREWS 7:3 SAYS', x: 620, y: 150, size: 32, font: 'Nunito', weight: 900, color: GOLD, spacing: 4 });
    txt(root, { text: 'GENESIS 14 RECORDS', x: 1320, y: 150, size: 32, font: 'Nunito', weight: 900, color: '#9cc5d9', spacing: 4 });
    const L = ['without father', 'without mother', 'without genealogy', 'neither beginning of days', 'nor end of life'], Rr = ['no father named', 'no mother named', 'no family line', 'no birth', 'no death'];
    const rows = L.map((l, i) => { const gg = g(root), y = 250 + i * 92;
      txt(gg, { text: `“${l}”`, x: 620, y, size: 46, font: 'EB Garamond', italic: true, weight: 500 });
      el('line', { x1: 900, y1: y - 14, x2: 1050, y2: y - 14, stroke: 'rgba(251,243,228,0.45)', 'stroke-width': 3, 'stroke-dasharray': '8 8' }, gg);
      txt(gg, { text: Rr[i], x: 1320, y, size: 40, font: 'Nunito', weight: 800, color: '#cfe3ee' }); return gg; });
    const band = g(root); el('rect', { x: 260, y: 735, width: 1400, height: 150, rx: 24, fill: 'rgba(11,16,34,0.85)', stroke: 'rgba(156,197,217,0.6)', 'stroke-width': 2 }, band);
    txt(band, { text: 'A COMMON READING', x: 960, y: 785, size: 24, font: 'Nunito', weight: 900, color: '#9cc5d9', spacing: 4, shadow: false });
    txt(band, { text: 'Hebrews is describing what Genesis leaves out', x: 960, y: 845, size: 44, font: 'Nunito', weight: 800, shadow: false });
    return u => { bg(u); const t = u + t0; rows.forEach((r, i) => { const a = ease.out(inv(t0 + 0.4 + i * 0.75, t0 + 0.9 + i * 0.75, t)); r.setAttribute('opacity', a.toFixed(3)); r.setAttribute('transform', `translate(${((1 - a) * -30).toFixed(1)},0)`); });
      band.setAttribute('opacity', vis(t, s('b22', 1, -0.2), 1e9)); };
  } });
  reading('ANOTHER VIEW', 'Some Christians see Melchizedek as an appearance of Christ himself', s('b23', 0, -0.1), s('b23', 1, -0.3), 150, { size: 42 });
  // claim -> verse -> verdict
  function verdict(t0, t1, tStamp, claim, quote, ref, verdictText, sub) {
    S.addScene({ start: t0, dur: t1 - t0, fadeIn: 0.3, fadeOut: 0.35, build(root) {
      const bg = panel(root, Math.round(t0)); const rows = [];
      const box = (y, h, label, col) => { const gg = g(root); el('rect', { x: 260, y, width: 1400, height: h, rx: 22, fill: 'rgba(251,243,228,0.07)', stroke: col, 'stroke-width': 3 }, gg);
        txt(gg, { text: label, x: 300, y: y + 46, size: 24, font: 'Nunito', weight: 900, color: col, anchor: 'start', spacing: 4, shadow: false }); rows.push(gg); return gg; };
      const a = box(90, 170, 'THE CLAIM', '#9cc5d9'); txt(a, { text: claim, x: 960, y: 205, size: 58, color: CREAM });
      const b = box(290, 300, 'WHAT THE VERSE SAYS', GOLD);
      S.wrapPx(`“${quote}”`, 'italic 500 50px "EB Garamond"', 1250).forEach((ln, i, arr) => txt(b, { text: ln, x: 960, y: 420 + i * 62 - (arr.length - 1) * 31, size: 50, font: 'EB Garamond', italic: true, weight: 500 }));
      txt(b, { text: ref, x: 960, y: 560, size: 26, font: 'Nunito', weight: 900, color: GOLD, spacing: 4, shadow: false });
      const c = box(620, 230, 'VERDICT', RED);
      const st = g(root); const sw = S.measure(verdictText, '900 50px Nunito') + 2 * verdictText.length + 190;
      el('rect', { x: -sw / 2, y: -48, width: sw, height: 96, rx: 14, fill: 'rgba(200,71,58,0.15)', stroke: RED, 'stroke-width': 6 }, st);
      el('path', { d: `M ${-sw / 2 + 40} -20 l 40 40 m 0 -40 l -40 40`, stroke: RED, 'stroke-width': 10, 'stroke-linecap': 'round' }, st);
      el('text', { x: 50, y: 17, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 900, 'font-size': 50, fill: RED, 'letter-spacing': 2, text: verdictText }, st);
      const sb = sub ? txt(root, { text: sub, x: 960, y: 838, size: 30, font: 'Nunito', weight: 800, color: 'rgba(251,243,228,0.85)', shadow: false }) : null;
      return u => { bg(u); const t = u + t0; if (sb) sb.setAttribute('opacity', inv(tStamp + 0.3, tStamp + 0.8, t).toFixed(3)); rows.forEach((r, i) => { const k = ease.out(inv(t0 + i * 0.15, t0 + 0.45 + i * 0.15, t)); r.setAttribute('opacity', k.toFixed(3)); r.setAttribute('transform', `translate(0,${((1 - k) * 24).toFixed(1)})`); });
        land(st, 960, 742, t, tStamp, -3); };
    } });
  }
  verdict(s('b23', 2, -0.25), s('b24', 0, -0.25), s('b23', 2, 0.35), 'Melchizedek never died', 'having neither beginning of days nor end of life', 'HEBREWS 7:3', 'A MYSTERY, NOT A “NEVER DIED”', 'No verse says he was taken, as Scripture says of Enoch and Elijah');
  tag('THIRD MAN? 2 · MOSES', 260, 62, s('b24', 0, -0.2), s('b24', 0, 4.4), { size: 26 });
  tag('JUDE 9', 1720, 96, s('b24', 2, -0.1), s('b24', 3, -0.3), { size: 26 });
  tag('MATTHEW 17:3', 1680, 96, s('b24', 3, -0.1), s('b25', 0, -0.4), { size: 26 });
  tag('DEUTERONOMY 34:7', 1640, 96, s('b25', 2, -0.1), s('b25', 3, 2.4), { size: 26 });
  verdict(s('b25', 4, -0.25), s('b26', 0, -0.2), s('b25', 4, 0.35), 'Moses never died', 'So Moses the servant of the LORD died there in the land of Moab', 'DEUTERONOMY 34:5', 'SCRIPTURE SAYS HE DIED');
  tag('THIRD MAN? 3 · JOHN', 250, 62, s('b26', 0, -0.1), s('b26', 0, 5.0), { size: 26 });
  tag('JOHN 21:20–23', 1660, 96, s('b26', 1, -0.2), s('b26', 2, -0.4), { size: 26 });
  // the rumor
  S.addScene({ start: s('b26', 3, -0.3), dur: s('b27', 3, -0.2) - s('b26', 3, -0.3), fadeIn: 0.35, fadeOut: 0.35, build(root) {
    const t0 = s('b26', 3, -0.3), bg = panel(root, 16), R = S.rand(33);
    txt(root, { text: 'THE RUMOR', x: 960, y: 140, size: 34, font: 'Nunito', weight: 900, color: GOLD, spacing: 8 });
    const bub = []; for (let i = 0; i < 9; i++) { const gg = g(root), w = 430;
      el('rect', { x: -w / 2, y: -50, width: w, height: 100, rx: 50, fill: CREAM }, gg); el('path', { d: 'M -60 46 l -30 40 l 70 -40 z', fill: CREAM }, gg);
      txt(gg, { text: '“He won’t die!”', x: 0, y: 16, size: 44, font: 'Nunito', weight: 900, color: '#2a2438', shadow: false });
      bub.push({ gg, x: 330 + (i % 3) * 630 + (R() - 0.5) * 120, y: 330 + Math.floor(i / 3) * 210 + (R() - 0.5) * 60, tt: 0.15 + i * 0.22, ph: R() * 6 }); }
    const fix = g(root); el('rect', { x: 330, y: 760, width: 1260, height: 120, rx: 24, fill: 'rgba(11,16,34,0.88)', stroke: GOLD, 'stroke-width': 3 }, fix);
    txt(fix, { text: 'John’s death: not recorded · the rumor: corrected (John 21:23)', x: 960, y: 835, size: 40, font: 'Nunito', weight: 800, shadow: false });
    return u => { bg(u); const t = u + t0, late = inv(s('b27', 2, -0.3), s('b27', 2, 0.4), t);
      bub.forEach(b => { const a = ease.back(inv(b.tt, b.tt + 0.35, u)); b.gg.setAttribute('opacity', (clamp(a * 1.4) * (1 - 0.75 * late)).toFixed(3));
        b.gg.setAttribute('transform', `translate(${b.x.toFixed(1)},${(b.y + Math.sin(u * 1.4 + b.ph) * 8).toFixed(1)}) scale(${Math.max(0.01, 0.6 + 0.4 * a).toFixed(3)})`); });
      fix.setAttribute('opacity', late.toFixed(3)); };
  } });
  verdict(s('b27', 4, -0.25), s('b28', 0, -0.25), s('b27', 4, 0.35), 'John would never die', 'Yet Jesus didn’t say to him that he wouldn’t die', 'JOHN 21:23', 'JESUS NEVER PROMISED IT');

  // ---------- scorecard, then the three questions
  S.addScene({ start: s('b28', 0, -0.25), dur: s('b30', 0, -0.25) - s('b28', 0, -0.25), fadeIn: 0.35, fadeOut: 0.4, build(root) {
    const t0 = s('b28', 0, -0.25), D = s('b30', 0, -0.25) - t0, bg = panel(root, 17), sc = g(root), qs = g(root);
    txt(sc, { text: 'THE SCORECARD', x: 960, y: 120, size: 64, color: GOLD });
    const R = [['Enoch', 'Taken, so he would not see death', 'Gen 5:24 · Heb 11:5', 1], ['Elijah', 'Taken up by a whirlwind; never found', '2 Kings 2:11, 17', 1],
      ['Melchizedek', 'No birth or death recorded, but no taking', 'Gen 14 · Heb 7:3', 0], ['Moses', 'Died; his grave is unknown', 'Deut 34:5–6', 0], ['John', 'A rumor his own Gospel corrects', 'John 21:23', 0]];
    const rows = R.map(([n, d, r, ok], i) => { const gg = g(sc), y = 245 + i * 118;
      el('rect', { x: 230, y: y - 50, width: 1460, height: 100, rx: 22, fill: ok ? 'rgba(242,193,78,0.13)' : 'rgba(251,243,228,0.06)' }, gg);
      el('circle', { cx: 300, cy: y, r: 34, fill: ok ? GOLD : 'none', stroke: ok ? GOLD : RED, 'stroke-width': 5 }, gg);
      el('path', { d: ok ? `M 283 ${y + 2} l 12 13 l 23 -28` : `M 287 ${y - 13} l 26 26 m 0 -26 l -26 26`, stroke: ok ? NAVY : RED, 'stroke-width': 8, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, gg);
      txt(gg, { text: n, x: 360, y: y + 16, size: 48, anchor: 'start', color: ok ? GOLD : CREAM });
      txt(gg, { text: d, x: 700, y: y + 4, size: 34, anchor: 'start', font: 'Nunito', weight: 800, shadow: false });
      txt(gg, { text: r, x: 700, y: y + 40, size: 24, anchor: 'start', font: 'Nunito', weight: 800, color: 'rgba(251,243,228,0.6)', shadow: false });
      return { gg, tt: s('b28', i + 1, -0.15) }; });
    const two = g(sc); el('rect', { x: 560, y: 795, width: 800, height: 110, rx: 55, fill: GOLD }, two);
    txt(two, { text: 'TWO MEN, NOT THREE', x: 960, y: 871, size: 60, color: NAVY, shadow: false });
    txt(qs, { text: '3 HONEST QUESTIONS', x: 960, y: 190, size: 76, color: GOLD });
    const Q = [['1', 'Elijah comes back?', 'Matthew 17 · Malachi 4 · John 1'], ['2', '“No one has ascended into heaven”?', 'John 3:13'], ['3', 'A letter from Elijah?', '2 Chronicles 21']].map(([n, q, r], i) => { const gg = g(qs), y = 360 + i * 160;
      el('circle', { cx: 380, cy: y, r: 46, fill: GOLD }, gg); txt(gg, { text: n, x: 380, y: y + 20, size: 56, color: NAVY, shadow: false });
      txt(gg, { text: q, x: 460, y: y + 6, size: 52, anchor: 'start', weight: 700 }); txt(gg, { text: r, x: 462, y: y + 52, size: 26, anchor: 'start', font: 'Nunito', weight: 800, color: 'rgba(251,243,228,0.65)', shadow: false });
      return { gg, tt: s('b29', 1, 0.2 + i * 0.9) }; });
    const ns = txt(qs, { text: 'Not all of them are settled.', x: 960, y: 880, size: 40, font: 'Nunito', weight: 800, color: '#9cc5d9' });
    const tq = s('b29', 0, -0.4);
    return u => { bg(u); const t = u + t0;
      rows.forEach(r => { const a = ease.out(inv(r.tt, r.tt + 0.45, t)); r.gg.setAttribute('opacity', a.toFixed(3)); r.gg.setAttribute('transform', `translate(${((1 - a) * -40).toFixed(1)},0)`); });
      two.setAttribute('opacity', inv(s('b28', 6, -0.15), s('b28', 6, 0.25), t).toFixed(3)); sc.setAttribute('opacity', (1 - inv(tq, tq + 0.5, t)).toFixed(3));
      qs.setAttribute('opacity', inv(tq + 0.3, tq + 0.8, t).toFixed(3));
      Q.forEach(q => { const a = ease.out(inv(q.tt, q.tt + 0.45, t)); q.gg.setAttribute('opacity', a.toFixed(3)); q.gg.setAttribute('transform', `translate(${((1 - a) * -40).toFixed(1)},0)`); });
      ns.setAttribute('opacity', inv(s('b29', 2, -0.2), s('b29', 2, 0.3), t).toFixed(3)); };
  } });
  tag('QUESTION 1 · ELIJAH COMES BACK', 330, 62, s('b30', 0, -0.1), s('b30', 1, 0.3), { size: 26 });
  tag('“Are you Elijah?”   “I am not.”   JOHN 1:21', 960, 175, s('b30', 4, 0.4), s('b31', 0, -0.4), { size: 36, weight: 800, spacing: 0, color: CREAM });
  reading('A COMMON READING', 'John came in Elijah’s role, “in the spirit and power of Elijah” (Luke 1:17), not as Elijah in person', s('b31', 0, -0.1), s('b31', 1, -0.3), 150, { size: 38 });
  reading('ANOTHER VIEW', 'Elijah himself returns before the end; some link him to the two witnesses of Revelation 11 (they are not named)', s('b31', 1, -0.1), s('b31', 2, -0.25), 150, { size: 38 });
  tag('CHRISTIANS HOLD DIFFERENT VIEWS', 960, 175, s('b31', 2, -0.1), s('b31', 2, 2.5), { size: 34 });
  tag('QUESTION 2 · JOHN 3:13', 250, 62, s('b32', 0, -0.2), s('b32', 0, 6.0), { size: 26 });
  // readings of John 3:13
  S.addScene({ start: s('b32', 1, -0.3), dur: s('b33', 0, -0.3) - s('b32', 1, -0.3), fadeIn: 0.35, fadeOut: 0.35, build(root) {
    const t0 = s('b32', 1, -0.3), bg = panel(root, 18);
    txt(root, { text: 'HOW DO THEY FIT?', x: 960, y: 140, size: 76, color: GOLD });
    txt(root, { text: 'JOHN 3:13  ·  2 KINGS 2:11', x: 960, y: 205, size: 28, font: 'Nunito', weight: 900, color: 'rgba(251,243,228,0.75)', spacing: 4, shadow: false });
    const tg = pill(root, 'READINGS, NOT SCRIPTURE', { size: 24, color: '#9cc5d9', stroke: 'rgba(156,197,217,0.7)' }); tg.g.setAttribute('transform', 'translate(960,268)');
    const C = [['A READING', 'No one has gone up and come back to reveal God, the way Jesus came down', s('b32', 2, -0.1)],
      ['ANOTHER', 'Elijah didn’t ascend by his own power; he was taken', s('b32', 3, -0.1)]].map(([k, t, tt], i) => { const gg = g(root), y = 380 + i * 205;
      el('rect', { x: 260, y, width: 1400, height: 175, rx: 24, fill: 'rgba(251,243,228,0.07)', stroke: 'rgba(156,197,217,0.6)', 'stroke-width': 2 }, gg);
      txt(gg, { text: k, x: 300, y: y + 44, size: 24, font: 'Nunito', weight: 900, color: '#9cc5d9', anchor: 'start', spacing: 4, shadow: false });
      S.wrapPx(t, '800 42px Nunito', 1300).forEach((ln, j) => txt(gg, { text: ln, x: 960, y: y + 100 + j * 50, size: 42, font: 'Nunito', weight: 800, shadow: false })); return { gg, tt }; });
    const end = txt(root, { text: 'The text doesn’t spell out how the two fit.', x: 960, y: 860, size: 44, weight: 700, color: CREAM });
    return u => { bg(u); const t = u + t0; C.forEach(c => { const a = ease.out(inv(c.tt, c.tt + 0.45, t)); c.gg.setAttribute('opacity', a.toFixed(3)); c.gg.setAttribute('transform', `translate(0,${((1 - a) * 24).toFixed(1)})`); });
      end.setAttribute('opacity', inv(s('b32', 4, -0.2), s('b32', 4, 0.3), t).toFixed(3)); tg.g.setAttribute('opacity', inv(0.5, 1, u).toFixed(3)); };
  } });
  // the letter: what 2 Kings and 2 Chronicles each say
  S.addScene({ start: s('b33', 0, -0.3), dur: s('b34', 0, -0.3) - s('b33', 0, -0.3), fadeIn: 0.35, fadeOut: 0.4, build(root) {
    const t0 = s('b33', 0, -0.3), bg = panel(root, 19);
    const hd = pill(root, 'QUESTION 3 · A LETTER FROM ELIJAH?', { size: 30 }); hd.g.setAttribute('transform', 'translate(960,110)');
    el('line', { x1: 300, y1: 330, x2: 1620, y2: 330, stroke: 'rgba(251,243,228,0.35)', 'stroke-width': 4 }, root);
    const N = [['2 KINGS 2', 'Elijah is taken up', null, s('b33', 1, 0.2)], ['2 KINGS 3:11', 'Elisha, “who poured water', 'on the hands of Elijah”', s('b33', 1, 2.6)], ['2 CHRONICLES 21:12', 'In Jehoram’s reign:', 'a letter from Elijah', s('b33', 2, -0.1)]]
      .map(([r, a, b, tt], i) => { const gg = g(root), x = 400 + i * 560; el('circle', { cx: x, cy: 330, r: 22, fill: i === 2 ? GOLD : CREAM }, gg);
        txt(gg, { text: r, x, y: 270, size: 30, font: 'Nunito', weight: 900, color: GOLD, spacing: 2 });
        txt(gg, { text: a, x, y: 410, size: 36, font: i === 1 ? 'EB Garamond' : 'Nunito', italic: i === 1, weight: i === 1 ? 500 : 800, shadow: false });
        if (b) txt(gg, { text: b, x, y: 456, size: 36, font: i === 1 ? 'EB Garamond' : 'Nunito', italic: i === 1, weight: i === 1 ? 500 : 800, shadow: false }); return { gg, tt }; });
    const V = [['A READING', 'Elijah wrote it beforehand, seeing what was coming', s('b33', 3, -0.1)], ['ANOTHER', 'The events overlap more than a quick reading suggests', s('b33', 4, -0.1)]].map(([k, t, tt], i) => { const gg = g(root), y = 560 + i * 140;
      el('rect', { x: 300, y, width: 1320, height: 118, rx: 22, fill: 'rgba(251,243,228,0.07)', stroke: 'rgba(156,197,217,0.6)', 'stroke-width': 2 }, gg);
      txt(gg, { text: k, x: 340, y: y + 42, size: 22, font: 'Nunito', weight: 900, color: '#9cc5d9', anchor: 'start', spacing: 4, shadow: false });
      txt(gg, { text: t, x: 960, y: y + 88, size: 38, font: 'Nunito', weight: 800, shadow: false }); return { gg, tt }; });
    const pz = txt(root, { text: 'A GENUINE PUZZLE', x: 960, y: 880, size: 46, font: 'Nunito', weight: 900, color: GOLD, spacing: 6 });
    return u => { bg(u); const t = u + t0; hd.g.setAttribute('opacity', inv(0.1, 0.5, u).toFixed(3));
      [...N, ...V].forEach(c => { const a = ease.out(inv(c.tt, c.tt + 0.45, t)); c.gg.setAttribute('opacity', a.toFixed(3)); c.gg.setAttribute('transform', `translate(0,${((1 - a) * 22).toFixed(1)})`); });
      pz.setAttribute('opacity', inv(s('b33', 5, -0.2), s('b33', 5, 0.3), t).toFixed(3)); };
  } });

  // ---------- ending
  tag('GENESIS 5:24', 1680, 96, s('b35', 3, -0.2), s('b35', 4, 1.0), { size: 26 });
  S.addScene({ start: s('b35', 5, -0.2), dur: T.end_card_start - s('b35', 5, -0.2), fadeIn: 0, fadeOut: 0, build(root) {
    const D = T.end_card_start - s('b35', 5, -0.2), gg = g(root);
    el('rect', { x: 460, y: 95, width: 1000, height: 150, rx: 30, fill: 'rgba(11,16,34,0.86)', stroke: GOLD, 'stroke-width': 3 }, gg);
    txt(gg, { text: 'Which verse surprised you most?', x: 960, y: 165, size: 52, color: CREAM });
    txt(gg, { text: 'TELL US IN THE COMMENTS', x: 960, y: 215, size: 28, font: 'Nunito', weight: 900, color: GOLD, spacing: 5, shadow: false });
    return u => { const a = ease.back(inv(0, 0.5, u)); gg.setAttribute('opacity', vis(u, 0, D, 0.3, 0.3)); gg.setAttribute('transform', `translate(960,170) scale(${(0.85 + 0.15 * a).toFixed(3)}) translate(-960,-170)`); };
  } });
  // end card (end screen elements go in the lower half)
  S.addScene({ start: T.end_card_start, dur: T.duration - T.end_card_start, fadeIn: 0.6, fadeOut: 0, build(root) {
    const bg = panel(root, 21, true);
    const pg = portrait(root, 'Enoch', 150, true); pg.setAttribute('transform', 'translate(960,150)');
    const a = txt(root, { text: '“Enoch walked with God”', x: 960, y: 318, size: 72, font: 'EB Garamond', italic: true, weight: 500, color: GOLD });
    const r = txt(root, { text: 'GENESIS 5:24', x: 960, y: 372, size: 26, font: 'Nunito', weight: 900, color: 'rgba(251,243,228,0.8)', spacing: 5, shadow: false });
    const c = txt(root, { text: 'THE BIBLE, LIVED', x: 960, y: 470, size: 40, font: 'Nunito', weight: 900, color: CREAM, spacing: 8 });
    const d = txt(root, { text: 'Subscribe for more of the Bible, verse by verse', x: 960, y: 525, size: 34, font: 'Nunito', weight: 700, color: 'rgba(251,243,228,0.85)', shadow: false });
    return u => { bg(u); pg.setAttribute('opacity', inv(0.2, 0.8, u)); show(a, u, 0.4, 99); show(r, u, 0.8, 99); show(c, u, 1.3, 99); show(d, u, 1.7, 99); };
  } });
})();
