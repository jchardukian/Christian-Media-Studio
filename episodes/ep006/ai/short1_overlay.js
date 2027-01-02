// ep006 Short 1 (2026-12-14): "8 Lives in Genesis 5 End With 'Then He Died.' Enoch's Doesn't". Over the track from
// ai/shorts.py 1: hook title from frame 0 over the moving g5 clip; the Genesis 5 list (9:16 re-layout of the long-form's)
// with "THEN HE DIED" stamps on the eight, Enoch's row gold ("GOD TOOK HIM"); GEN 5:24 (THE VERSE) and HEB 11:5 cards;
// Enoch's portrait dissolving into light ("he was not found"); a stamp beside Methuselah's 969 pillar.
(function () {
  const { s, e, word, CUTS, GOLD, CREAM, RED, portrait, panel, txt, vis, stamp, land } = EP6;
  const { el, g, inv, ease } = S;
  VERSE_SHORT({
    kicker: 'WHO NEVER DIED?', ref: 'Genesis 5',
    hook: { lines: ['8 lives end', 'the same way.', 'One doesn’t.'], size: 104, y: 610, shrink: 4.55 },
    tagHide: [[EP6.CUTS.pillarM + 0.2, EP6.CUTS.walk + 0.3]],   // the tag would sit on Methuselah's portrait
    cards: [
      { ref: 'Genesis 5:24', src: 'GEN 5:24', main: true, y: 1330, t0: (w, b) => w(/^Enoch$/, b('h3').sentences[0].end) - 0.3, t1: (w, b) => b('h3').end + 0.3 },
      { ref: 'Hebrews 11:5', src: 'HEB 11:5', y: 1330, t0: (w, b) => w(/^was$/, b('h4').start) - 0.3, t1: (w, b) => b('h4').end + 0.35 },
    ],
  });

  // ---- the Genesis 5 list
  const t0 = CUTS.list, t1 = CUTS.pillarE, tE = s('h3', 0);
  const stJ = e('h2', 2, -0.4), stS = e('h2', 1, -0.4);
  const ROWS = [['Adam', 930, 'Adam', e('h2', 0, -0.4)], ['Seth', 912, 'Seth', stS],
    ['Enosh', 905, null, stS + (stJ - stS) * 0.25], ['Kenan', 910, null, stS + (stJ - stS) * 0.5], ['Mahalalel', 895, null, stS + (stJ - stS) * 0.75],
    ['Jared', 962, null, stJ], ['Enoch', 365, 'Enoch', null], ['Methuselah', 969, 'Methuselah', stJ + 0.3], ['Lamech', 777, 'Lamech', stJ + 0.55],
    ['Noah', null, 'Noah', null]];
  S.addScene({ start: t0, dur: t1 - t0, fadeIn: 0, fadeOut: 0, build(root) {
    const top = g(root), bg = panel(top, 2), cam = g(top), Y0 = 590, DY = 86;
    txt(cam, { text: 'GENESIS 5', x: 540, y: 432, size: 34, font: 'Nunito', weight: 900, color: GOLD, spacing: 8 });
    txt(cam, { text: 'From Adam to Noah', x: 540, y: 500, size: 54, weight: 700 });
    const rows = ROWS.map(([name, yrs, pk, tst], i) => {
      const y = Y0 + i * DY, gg = g(cam), en = name === 'Enoch';
      const hl = el('rect', { x: 60, y: y - 37, width: 960, height: 74, rx: 37, fill: en ? 'rgba(242,193,78,0.10)' : 'rgba(251,243,228,0.07)', stroke: en ? GOLD : 'none', 'stroke-width': 3, 'stroke-opacity': 0 }, gg);
      if (pk) { const pg = portrait(gg, pk, 62, true, en ? GOLD : 'rgba(251,243,228,0.6)'); pg.setAttribute('transform', `translate(106,${y})`); }
      else { el('circle', { cx: 106, cy: y, r: 31, fill: '#2a3560', stroke: 'rgba(251,243,228,0.6)', 'stroke-width': 3 }, gg); txt(gg, { text: name[0], x: 106, y: y + 12, size: 32, shadow: false }); }
      txt(gg, { text: name, x: 154, y: y + 15, size: 44, anchor: 'start', weight: 700, color: en ? GOLD : CREAM });
      txt(gg, { text: yrs ? `${yrs} YRS` : '500+ YRS…', x: 640, y: y + 11, size: 30, font: 'Nunito', weight: 900, anchor: 'end', color: 'rgba(251,243,228,0.85)', spacing: 1, shadow: false });
      const st = tst ? stamp(gg, 'THEN HE DIED', 28, '#e0503f') : null;
      let took = null, cont = null;
      if (en) { took = g(gg); el('rect', { x: -150, y: -29, width: 300, height: 58, rx: 10, fill: 'rgba(242,193,78,0.12)', stroke: GOLD, 'stroke-width': 3, 'stroke-dasharray': '10 8' }, took);
        txt(took, { text: 'GOD TOOK HIM', x: 0, y: 11, size: 30, font: 'Nunito', weight: 900, color: GOLD, spacing: 2 }); }
      if (name === 'Noah') cont = txt(gg, { text: 'story goes on (Gen 9)', x: 830, y: y + 10, size: 26, font: 'Nunito', weight: 800, color: 'rgba(251,243,228,0.6)', shadow: false });
      return { name, y, gg, hl, tst, st, took, en, tin: t0 + 0.05 + i * 0.07 };
    });
    return u => {
      bg(u); const t = u + t0, kE = ease.out(inv(tE, tE + 0.4, t));
      const z = 1 + 0.05 * inv(0, t1 - t0, u);
      cam.setAttribute('transform', `translate(540,900) scale(${z.toFixed(4)}) translate(-540,${(-900 - 30 * kE).toFixed(1)})`);
      for (const r of rows) {
        const a = ease.out(inv(r.tin, r.tin + 0.35, t));
        r.gg.setAttribute('opacity', (a * (r.en ? 1 : 1 - 0.5 * kE)).toFixed(3));
        r.gg.setAttribute('transform', `translate(${((1 - a) * -60).toFixed(1)},0)`);
        if (r.st) land(r.st, 830, r.y, t, r.tst);
        if (r.took) { r.took.setAttribute('transform', `translate(830,${r.y}) scale(${(1 + 0.25 * (1 - ease.back(inv(tE, tE + 0.45, t)))).toFixed(3)})`);
          r.took.setAttribute('opacity', (t < tE ? 0 : kE * (0.85 + 0.15 * Math.sin(u * 5))).toFixed(3));
          r.hl.setAttribute('stroke-opacity', kE.toFixed(3)); r.hl.setAttribute('fill', `rgba(242,193,78,${(0.10 + 0.14 * kE).toFixed(3)})`); }
      }
    };
  } });

  // ---- "he was not found": Enoch's portrait dissolves into light (under the GEN 5:24 card)
  const d0 = CUTS.dissolve, d1 = CUTS.heb;
  S.addScene({ start: d0, dur: d1 - d0, fadeIn: 0, fadeOut: 0, build(root) {
    const D = d1 - d0, bg = panel(root, 6, true), pg = portrait(root, 'Enoch', 560), R = S.rand(11), P = [];
    for (let i = 0; i < 150; i++) P.push({ x: 540 + (R() - 0.5) * 560, y: 760 + (R() - 0.5) * 560, v: 70 + R() * 170, d: R() * 1.4, c: el('circle', { r: 1.5 + R() * 4, fill: R() < 0.6 ? GOLD : CREAM }, root) });
    return u => { bg(u); const k = inv(0.25, D - 0.2, u);
      pg.setAttribute('transform', `translate(540,${(760 - 40 * k).toFixed(1)}) scale(${(1 + 0.06 * k).toFixed(3)})`); pg.setAttribute('opacity', (1 - ease.inOut(k)).toFixed(3));
      for (const p of P) { const t = Math.max(0, u - 0.25 - p.d * k); p.c.setAttribute('cx', p.x.toFixed(1)); p.c.setAttribute('cy', (p.y - t * p.v).toFixed(1)); p.c.setAttribute('opacity', (u < 0.25 ? 0 : Math.max(0, 1 - t / 2.0) * Math.min(1, k * 2.2)).toFixed(3)); } };
  } });

  // ---- Methuselah's pillar: the drumbeat starts again
  const m0 = CUTS.pillarM, m1 = CUTS.walk, tM = e('h5', 0, -0.4);
  S.addScene({ start: m0, dur: m1 - m0, fadeIn: 0, fadeOut: 0, build(root) {
    const st = stamp(root, 'THEN HE DIED', 46, '#e0503f'), lab = g(root);
    const L = 'THE LONGEST LIFE IN THE BIBLE', lw = S.measure(L, '900 30px Nunito') + 2 * L.length + 56;
    el('rect', { x: -lw / 2, y: -30, width: lw, height: 60, rx: 30, fill: 'rgba(11,16,34,0.78)', stroke: GOLD, 'stroke-width': 3 }, lab);
    txt(lab, { text: L, x: 0, y: 11, size: 30, font: 'Nunito', weight: 900, color: GOLD, spacing: 2, shadow: false });
    const tL = word('longest', s('h5', 0));
    return u => { const t = u + m0; land(st, 540, 1405, t, tM, -6);
      const a = vis(t, tL - 0.2, m1 + 1, 0.35); lab.setAttribute('opacity', a.toFixed(3)); lab.setAttribute('transform', `translate(540,${(300 - 16 * (1 - a)).toFixed(1)})`);
      };
  } });
})();
