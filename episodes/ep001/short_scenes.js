// ep001 Short — native vertical 1080x1920 composition (not a crop of the long-form).
(function () {
  const { el, g, set, kf, ramp, ease, clamp, inv } = S;
  const T = window.TIMINGS, beats = T.beats, WORDS = (window.EXTRA && window.EXTRA.words) || [];
  window.EPISODE_DURATION = T.duration;
  const order = []; beats.forEach(b => { if (!order.includes(b.scene)) order.push(b.scene); });
  const range = {};
  order.forEach((sc, i) => { const bs = beats.filter(b => b.scene === sc); range[sc] = { start: i ? bs[0].start - 0.25 : 0, beats: bs }; });
  order.forEach((sc, i) => { range[sc].end = i < order.length - 1 ? range[order[i + 1]].start : T.duration; });
  const CAST = {
    king: { era: 'ancient', skin: '#d9a07a', hair: 'short', hairColor: '#3b2a22', beard: '#3b2a22', robe: '#6b4a6e', mantle: '#d9a93a', sash: '#d9a93a', crown: true, seed: 11 },
    s1: { era: 'ancient', skin: '#b67a52', hair: 'wrap', hairColor: '#c9b48e', band: '#7a5a3a', robe: '#7c8aa0', sash: '#4e5870', seed: 13 },
    s2: { era: 'ancient', skin: '#8a5636', hair: 'bald', hairColor: '#2a1d1a', beard: '#2a1d1a', robe: '#a68f6a', sash: '#6b5236', seed: 15 },
  };
  let cardActive = false;
  function scene(id, build, fade = 0.35) {
    const r = range[id];
    S.addScene({ start: r.start, dur: r.end - r.start, fadeIn: fade, fadeOut: fade, build(root) {
      const L = d => ({ g: g(root), depth: d, cx: 540, cy: 960 });
      const sent = (bid, i, off = 0) => beats.find(b => b.id === bid).sentences[i].start - r.start + off;
      return build({ L, sent, D: r.end - r.start, root });
    } });
  }
  const headline = (p, text, y, size = 84, color = '#fbf3e4') => S.title(p, { text, x: 540, y, size, maxW: 940, color });

  scene('hook', ({ L, D }) => {
    // opening surprise: frame starts on one small man, then the camera rises up a mountain of coins he owes
    const bg = L(0.2), mid = L(1);
    S.rect(bg.g, -300, -300, 1700, 2600, '#1b2340'); const st = S.stars(bg.g, 90, 5, [-200, -200, 1300, 1400]);
    el('ellipse', { cx: 540, cy: 1100, rx: 700, ry: 600, fill: '#f2b44e', opacity: 0.35, filter: 'url(#blur6)' }, bg.g);
    S.rect(mid.g, -400, 1500, 1900, 900, '#2a2a44');
    const mtn = g(mid.g, { transform: 'translate(540,1510)' }); S.coinMountain(mtn, 1300, 1150, 4);
    const man = S.person(mid.g, CAST.s1);
    const h = headline(mid.g, 'A debt that would take 164,000 years to repay', 300, 92);
    return u => {
      st.update(u);
      const rise = ease.inOut(inv(0.15, 2.0, u));
      S.camera([bg, mid], { x: 0, y: 640 - rise * 640, z: 1.9 - rise * 0.9 });
      man.update(u, { x: 540, y: 1520, scale: 0.6, pose: u < 1.1 ? S.POSE.idle : S.POSE.cover, expr: u < 0.7 ? { ...S.EXPR.neutral, lookY: -2 } : { ...S.EXPR.surprised, lookY: -8 }, turn: 0.15, light: { dir: 0, shade: 0.2, rim: 0.6, rimColor: 'rgba(255,210,120,0.7)' } });
      h.update(u - 0.9, 99, 0.12);
    };
  }, 0.0);

  scene('smath', ({ L, sent, D }) => {
    const bg = L(0), mid = L(1);
    S.rect(bg.g, -300, -300, 1700, 2600, '#f4e8d0');
    const rows = [['1 talent', '≈ 6,000 denarii', sent('h2', 1, 0)], ['1 denarius', '≈ 1 day’s wage', sent('h2', 1, 2.0)], ['10,000 talents', '', sent('h2', 2, 0)], ['', '', sent('h2', 3, 0)]];
    const R = rows.map(([a, b, t], i) => {
      const gg = g(mid.g, { transform: `translate(540,${300 + i * 210})` });
      const ta = el('text', { x: 0, y: 0, 'text-anchor': 'middle', 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 72, fill: '#2a2438', text: a }, gg);
      const tb = el('text', { x: 0, y: 80, 'text-anchor': 'middle', 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 64, fill: '#a9503a', text: b }, gg);
      return { gg, ta, tb, t };
    });
    const mtn = g(mid.g); S.coinMountain(mtn, 700, 560, 4);
    return u => {
      S.camera([bg, mid], { x: 0, y: kf(u, [[0, -40], [D, 40]]), z: 1 });
      R.forEach(({ gg, t }, i) => { const a = ramp(u, t - 0.2, t + 0.4, 'out'); gg.setAttribute('opacity', a); });
      const n = Math.round(60000000 * ease.out(inv(R[2].t, R[2].t + 2, u)));
      R[2].tb.textContent = '≈ ' + n.toLocaleString('en-US') + ' days';
      const y = Math.round(164000 * ease.out(inv(R[3].t, R[3].t + 1.8, u)));
      R[3].ta.textContent = (y >= 164000 ? '164,000+' : y.toLocaleString('en-US')) + ' years';
      R[3].ta.setAttribute('font-size', 96); R[3].ta.setAttribute('fill', '#c8643b');
      const m = ramp(u, R[2].t, D, 'out'); mtn.setAttribute('transform', `translate(540,${1960 - m * 260}) scale(${0.4 + 0.8 * m})`);
    };
  });

  scene('sfree', ({ L, D }) => {
    const bg = L(0.4), mid = L(1), fg = L(1), ui = L(0);
    S.palace([bg.g, mid.g]);
    const rays = S.rays(fg.g, 700, -100, { n: 9, len: 2200, spread: 50, op: 0.25 });
    const king = S.person(mid.g, CAST.king), s1 = S.person(mid.g, CAST.s1);
    const led = S.ledger(fg.g, 0, 0, 1, '10,000 talents');
    const bits = []; const rr = S.rand(9); for (let i = 0; i < 24; i++) bits.push([el('rect', { width: 16, height: 12, fill: '#f3e3bf' }, fg.g), rr(), rr()]);
    const h = S.title(ui.g, { lines: ['FORGIVEN.', 'ALL OF IT.'], x: 540, y: 300, size: 110, color: '#fff2c8' });
    h.els.forEach(e => { e.setAttribute('fill', '#4a1f26'); e.setAttribute('stroke', '#fff2c8'); e.setAttribute('stroke-width', 18); e.setAttribute('paint-order', 'stroke'); e.setAttribute('stroke-linejoin', 'round'); });
    return u => {
      rays.update(u);
      S.camera([bg, mid, fg], { x: 680, y: -360, z: kf(u, [[0, 1.55], [D, 1.65]]) }); S.camera([ui], { x: 0, y: 0, z: 1 });
      king.update(u, { x: 1400, y: 820, flip: true, pose: S.POSE.open, expr: S.EXPR.compassion, turn: 0.3 });
      s1.update(u, { x: 1040, y: 870, kneel: true, pose: S.POSE.beg, expr: u < 1 ? S.EXPR.worried : S.EXPR.surprised, turn: 0.4 });
      const k = ramp(u, 0.4, 1.4, 'out');
      led.g.setAttribute('transform', `translate(1220,${330 - k * 200}) rotate(${-4 + k * 30}) scale(${0.8 * (1 - k) + 0.001})`);
      bits.forEach(([b, a, c], i) => { const q = inv(0.4, 2.2, u); set(b, { x: 1220 + (a - 0.5) * 600 * q, y: 330 - q * (200 + c * 400), opacity: q > 0 ? 1 - q : 0 }); });
      h.update(u - 0.6, 99);
    };
  });

  scene('sgrab', ({ L, sent, D }) => {
    const bg = L(0.3), mid = L(1);
    S.rect(bg.g, -800, -600, 3200, 2400, '#c9a275');
    for (let i = -3; i < 8; i++) S.rect(bg.g, i * 300, 200 - (i % 3) * 60, 260, 900, ['#b98c6a', '#a9774f', '#d1aa80'][(i + 9) % 3]);
    S.rect(mid.g, -800, 880, 3600, 600, '#8c6a4c');
    const s1 = S.person(mid.g, CAST.s1), s2 = S.person(mid.g, CAST.s2);
    const pouch = S.pouch(mid.g, 1170, 880, 0.6);
    const lab = S.label(mid.g, { text: '100 denarii', size: 40 });
    const tg = sent('h4', 1, 0.2);
    return u => {
      S.camera([bg, mid], { x: kf(u, [[0, 420], [tg, 480], [D, 500]]), y: -270, z: kf(u, [[0, 1.4], [tg, 1.5], [D, 1.55]]) });
      const grab = u > tg;
      s1.update(u, { x: grab ? 880 : 760, y: 900, pose: grab ? S.POSE.grab : S.POSE.relaxed, expr: grab ? S.EXPR.angry : S.EXPR.joy, turn: 0.5 });
      s2.update(u, { x: 1180, y: 900, flip: true, pose: grab ? S.POSE.beg : S.POSE.idle, expr: grab ? S.EXPR.surprised : S.EXPR.neutral, turn: 0.3 });
      lab.update(u - 1.2, 1180, 700, tg - 1.2 + 1); if (u < 1.2) lab.g.setAttribute('opacity', 0);
    };
  });

  scene('scontrast', ({ L, sent, D }) => {
    const bg = L(0.2), mid = L(1), ui = L(0);
    S.rect(bg.g, -400, -400, 1900, 2800, '#1f2a44'); const st = S.stars(bg.g, 70, 8, [-300, -300, 1400, 2200]);
    const mtn = g(mid.g); S.coinMountain(mtn, 860, 640, 7);
    const p = S.pouch(mid.g, 540, 1380, 0.55);
    const la = S.label(mid.g, { text: 'forgiven', size: 46, bg: '#f2c14e' }), lb = S.label(mid.g, { text: 'demanded', size: 46 });
    const card = S.scriptureCard(ui.g, { text: beats.find(b => b.id === 'h5').cards[0].text, pretty: 'Matthew 18:33', x: 540, y: 960, w: 960, size: 58 });
    const dim = el('rect', { x: -10, y: -10, width: 1100, height: 1940, fill: '#0b1022', opacity: 0 }, ui.g); ui.g.insertBefore(dim, card.g);
    const tc = sent('h5', 2, -0.2);
    return u => {
      st.update(u);
      S.camera([bg, mid], { x: 0, y: 0, z: kf(u, [[0, 1.0], [D, 1.08]]) });
      mtn.setAttribute('transform', `translate(540,${900})`);
      la.update(u - 0.3, 540, 200, 99); lb.update(u - 1.2, 540, 1240, 99);
      const ca = u > tc; cardActive = ca && u < D - 0.2;
      if (u > tc) card.update(u - tc, D - tc + 0.3); else card.g.setAttribute('opacity', 0);
      dim.setAttribute('opacity', 0.55 * ramp(u, tc, tc + 0.5));
    };
  });

  scene('send', ({ L, sent, D }) => {
    const bg = L(0.1), far = L(0.4), mid = L(1);
    S.sky(bg.g, [[0, '#f6c99a'], [0.6, '#f2a66e'], [1, '#e7855a']], 2400, 3000);
    S.sun(bg.g, 540, 1150, 140, '#ffe2a6');
    const rays = S.rays(bg.g, 540, 1150, { n: 12, len: 1800, spread: 360, op: 0.12 });
    S.hill(far.g, { y: 1250, amp: 40, color: '#b57a6a', seed: 41, w: 2400 });
    S.hill(mid.g, { y: 1400, amp: 30, color: '#7d6a7e', seed: 42, w: 2400 });
    const anna = S.person(mid.g, { skin: '#e8b48f', hair: 'bun', hairColor: '#4a2e24', top: '#c8643b', bottom: '#2f3b5c', seed: 3 });
    const h = headline(mid.g, 'Forgiveness starts with remembering how much you’ve been forgiven.', 420, 74);
    const cta = S.label(mid.g, { text: '▶  Watch the full story', size: 48, bg: '#fbf3e4' });
    const tcta = sent('h6', 2, -0.2);
    return u => {
      rays.update(u);
      S.camera([bg, far, mid], { x: 0, y: kf(u, [[0, 60], [D, -20]]), z: 1 });
      // acting: eyes shut, deep breath, then she lifts her face to the light and opens her arms
      const AX = [[0, { ...S.EXPR.tearful, eye: 0.12 }], [1.4, { ...S.EXPR.relieved, lookY: -4 }], [3.0, { ...S.EXPR.smile, lookY: -5 }]];
      const AP = [[0, 'cover'], [1.2, { ...S.POSE.relaxed }], [2.6, 'open']];
      anna.update(u, { x: 540, y: 1430, scale: 0.75, pose: S.poseAt(u, AP, 0.9), expr: S.exprAt(u, AX, 1.0), nod: u > 1.0 && u < 2.2 ? -0.5 : 0,
        light: { dir: 0, shade: 0.15, rim: 0.7, rimColor: 'rgba(255,214,150,0.8)' } });
      h.update(u - sent('h6', 1, -0.2), 99, 0.12);
      cta.update(u - tcta, 540, 760, 99); if (u < tcta) cta.g.setAttribute('opacity', 0);
    };
  }, 0.3);

  // captions above everything except vignette/grain
  const capG = S.g(document.getElementById('stage'));
  const cap = S.captions(capG, WORDS, { x: 540, y: 1560, size: 68, maxChars: 16 });
  S.overlays.push(t => { capG.setAttribute('opacity', cardActive ? 0 : 1); cap.update(t); });
})();
