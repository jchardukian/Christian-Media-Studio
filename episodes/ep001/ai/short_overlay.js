// ep001 Short v6 overlay (1080x1920, rendered with --alpha over the illustrated vertical track).
// Headlines, labels, the Matthew 18:33 card and word captions, timed exactly as in the v4 Short. smath keeps its v4 frames.
(function () {
  const { el, g, ramp, kf } = S;
  const T = window.TIMINGS, beats = T.beats, WORDS = (window.EXTRA && window.EXTRA.words) || [];
  window.EPISODE_DURATION = T.duration;
  const order = []; beats.forEach(b => { if (!order.includes(b.scene)) order.push(b.scene); });
  const range = {};
  order.forEach((sc, i) => { const bs = beats.filter(b => b.scene === sc); range[sc] = { start: i ? bs[0].start - 0.25 : 0, beats: bs }; });
  order.forEach((sc, i) => { range[sc].end = i < order.length - 1 ? range[order[i + 1]].start : T.duration; });
  let cardActive = false, inMath = false;
  function scene(id, build, fade = 0.35) {
    const r = range[id];
    S.addScene({ start: r.start, dur: r.end - r.start, fadeIn: fade, fadeOut: fade, build(root) {
      const sent = (bid, i, off = 0) => beats.find(b => b.id === bid).sentences[i].start - r.start + off;
      return build({ root, sent, D: r.end - r.start });
    } });
  }
  const headline = (p, text, y, size = 84, color = '#fbf3e4') => S.title(p, { text, x: 540, y, size, maxW: 940, color });
  // soft dark gradient behind top text, so headlines read on bright paintings
  let gid = 0;
  function scrim(p, h = 760, a = 0.62) {
    const id = 'scrim' + (gid++); const defs = el('defs', {}, p); const lg = el('linearGradient', { id, x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
    el('stop', { offset: '0', 'stop-color': '#0b1022', 'stop-opacity': a }, lg); el('stop', { offset: '0.6', 'stop-color': '#0b1022', 'stop-opacity': a * 0.55 }, lg);
    el('stop', { offset: '1', 'stop-color': '#0b1022', 'stop-opacity': 0 }, lg);
    return el('rect', { x: -10, y: -10, width: 1100, height: h, fill: `url(#${id})` }, p);
  }
  scene('hook', ({ root }) => { scrim(root, 620, 0.45); const h = headline(root, 'A debt that would take 164,000 years to repay', 300, 92); return u => h.update(u - 0.9, 99, 0.12); }, 0.0);
  // debt math over the painted king/treasury shots (replaces the plain v4 math frames)
  scene('smath', ({ root }) => {
    scrim(root, 1020, 0.7);
    const T0 = range.smath.start, L = t => t - T0;
    const owed = S.title(root, { text: '10,000 talents', x: 540, y: 330, size: 116, color: '#f2c14e' });
    const l1 = S.title(root, { text: '1 talent ≈ 6,000 denarii', x: 540, y: 230, size: 60, maxW: 960, color: '#fbf3e4' });
    const l2 = S.title(root, { text: '1 denarius ≈ 1 day’s wage', x: 540, y: 330, size: 60, maxW: 960, color: '#fbf3e4' });
    const l3 = S.title(root, { text: '10,000 talents ≈ 60,000,000 days', x: 540, y: 450, size: 58, maxW: 980, color: '#f2c14e' });
    const l4 = S.title(root, { text: '164,000+ years', x: 540, y: 640, size: 132, color: '#fff2c8' });
    return u => {
      owed.update(u - L(8.4), L(10.05) - L(8.4), 0.12);
      l1.update(u - L(10.3), 99, 0.12); l2.update(u - L(13.4), 99, 0.12);
      l3.update(u - L(16.3), 99, 0.12); l4.update(u - L(19.7), 99, 0.12);
    };
  });
  scene('sfree', ({ root }) => { scrim(root, 620); const h = S.title(root, { lines: ['FORGIVEN.', 'ALL OF IT.'], x: 540, y: 300, size: 110, color: '#fff2c8' }); return u => h.update(u - 0.1, 99, 0.1); });
  scene('sgrab', ({ root, sent }) => { const lab = S.label(root, { text: '100 denarii', size: 44 }); const t = sent('h4', 0, 2.0); return u => { lab.update(u - t, 540, 300, 99); if (u < t) lab.g.setAttribute('opacity', 0); }; });
  scene('scontrast', ({ root, sent, D }) => {
    const la = S.label(root, { text: 'forgiven', size: 46, bg: '#f2c14e' }), lb = S.label(root, { text: 'demanded', size: 46 });
    const dim = el('rect', { x: -10, y: -10, width: 1100, height: 1940, fill: '#0b1022', opacity: 0 }, root);
    const card = S.scriptureCard(root, { text: beats.find(b => b.id === 'h5').cards[0].text, pretty: 'Matthew 18:33', x: 540, y: 960, w: 960, size: 58 });
    const tc = sent('h5', 2, -0.2);
    return u => {
      la.update(u - 0.3, 540, 200, tc); lb.update(u - 1.2, 540, 1240, tc);
      cardActive = u > tc && u < D - 0.2;
      if (u > tc) card.update(u - tc, D - tc + 0.3); else card.g.setAttribute('opacity', 0);
      dim.setAttribute('opacity', 0.55 * ramp(u, tc, tc + 0.5));
    };
  });
  scene('send', ({ root, sent }) => {
    scrim(root, 940);
    const h = headline(root, 'Forgiveness starts with remembering how much you’ve been forgiven.', 420, 74);
    const cta = S.label(root, { text: '▶  Watch the full story', size: 48, bg: '#fbf3e4' });
    const tcta = sent('h6', 2, -0.2);
    return u => { h.update(u - sent('h6', 1, -0.2), 99, 0.12); cta.update(u - tcta, 540, 760, 99); if (u < tcta) cta.g.setAttribute('opacity', 0); };
  }, 0.3);
  // captions (hidden under the scripture card)
  const capG = S.g(document.getElementById('stage'));
  const cap = S.captions(capG, WORDS, { x: 540, y: 1560, size: 68, maxChars: 16 });
  const m = range.smath;
  S.overlays.push(t => { inMath = t >= m.start && t < m.end; capG.setAttribute('opacity', cardActive ? 0 : 1); cap.update(t); });
})();
