// ep006 Short 2 (2026-12-14): "Moses Never Died? The Bible Says He Did". Over the track from ai/shorts.py 2: hook title
// from frame 0 over the moving x2 clip; DEU 34:6 card; MAT 17:3 label; the long-form's claim -> verse -> verdict card
// re-laid for 9:16 (DEU 34:5, THE VERSE: no separate card; the stamp "SCRIPTURE SAYS HE DIED" lands as the verse ends).
(function () {
  const { s, e, CUTS, GOLD, CREAM, RED, panel, txt, stamp, land } = EP6;
  const { el, g, inv, ease } = S;
  VERSE_SHORT({
    kicker: 'WHO NEVER DIED?', ref: 'Deuteronomy 34',
    hook: { lines: ['Moses', 'never died?'], size: 124, y: 1130, shrink: 4.6 },
    tagHide: [[EP6.CUTS.pillar - 0.1, EP6.CUTS.x6 + 0.2]],   // the tag would sit on Moses' portrait on the pillar
    cards: [
      { ref: 'Deuteronomy 34:6', src: 'DEU 34:6', y: 1330, t0: (w, b) => w(/^no$/, b('h2').sentences[0].end) - 0.3, t1: (w, b) => b('h2').end + 0.3 },
      { ref: 'Matthew 17:3', src: 'MAT 17:3', label: true, y: 1390, size: 50, t0: (w, b) => w(/^Moses$/, b('h3').start) - 0.3, t1: (w, b) => b('h3').end + 0.25 },
    ],
  });

  // ---- claim -> verse -> verdict
  const t0 = CUTS.verdict, t1 = CUTS.pillar, tQ = s('h4', 1, -0.25), tStamp = e('h4', 1, -0.4);
  S.addScene({ start: t0, dur: t1 - t0, fadeIn: 0.25, fadeOut: 0, build(root) {
    const bg = panel(root, 9), cam = g(root), rows = [];
    const box = (y, h, label, col, tin) => { const gg = g(cam);
      el('rect', { x: 70, y, width: 940, height: h, rx: 24, fill: 'rgba(251,243,228,0.07)', stroke: col, 'stroke-width': 3 }, gg);
      txt(gg, { text: label, x: 108, y: y + 50, size: 26, font: 'Nunito', weight: 900, color: col, anchor: 'start', spacing: 4, shadow: false }); rows.push([gg, tin]); return gg; };
    const a = box(410, 200, 'THE CLAIM', '#9cc5d9', t0 + 0.15);
    txt(a, { text: 'Moses never died', x: 540, y: 560, size: 72, color: CREAM });
    const strike = el('line', { x1: 230, y1: 536, x2: 230, y2: 536, stroke: RED, 'stroke-width': 9, 'stroke-linecap': 'round' }, a);
    const b = box(650, 430, 'WHAT THE VERSE SAYS', GOLD, tQ);
    const lines = S.wrapPx('“So Moses the servant of the LORD died there in the land of Moab”', 'italic 500 58px "EB Garamond"', 820);
    lines.forEach((ln, i) => txt(b, { text: ln, x: 540, y: 868 + i * 70 - (lines.length - 1) * 35, size: 58, font: 'EB Garamond', italic: true, weight: 500 }));
    txt(b, { text: 'DEUTERONOMY 34:5', x: 540, y: 1040, size: 28, font: 'Nunito', weight: 900, color: GOLD, spacing: 4, shadow: false });
    box(1120, 250, 'VERDICT', RED, tStamp - 0.35);
    const st = stamp(cam, 'SCRIPTURE SAYS HE DIED', 44, RED, true);
    return u => { bg(u); const t = u + t0;
      cam.setAttribute('transform', `translate(540,900) scale(${(1 + 0.035 * inv(0, t1 - t0, u)).toFixed(4)}) translate(-540,-900)`);
      rows.forEach(([r, tin]) => { const k = ease.out(inv(tin, tin + 0.45, t)); r.setAttribute('opacity', k.toFixed(3)); r.setAttribute('transform', `translate(0,${((1 - k) * 30).toFixed(1)})`); });
      const ks = ease.out(inv(tStamp + 0.1, tStamp + 0.45, t)); strike.setAttribute('x2', (230 + 620 * ks).toFixed(1));
      land(st, 540, 1262, t, tStamp, -3); };
  } });
})();
