// Three thumbnail concepts, one per second of "time" (render stills at 0.5, 1.5, 2.5).
(function () {
  const { el, g } = S;
  window.EPISODE_DURATION = 4;
  const anna = { skin: '#e8b48f', hair: 'bun', hairColor: '#4a2e24', top: '#c8643b', bottom: '#2f3b5c', seed: 3 };
  const s1 = { era: 'ancient', skin: '#b67a52', hair: 'wrap', hairColor: '#c9b48e', band: '#7a5a3a', robe: '#7c8aa0', sash: '#4e5870', seed: 13 };
  const s2 = { era: 'ancient', skin: '#8a5636', hair: 'bald', hairColor: '#2a1d1a', beard: '#2a1d1a', robe: '#a68f6a', sash: '#6b5236', seed: 15 };
  const big = (p, lines, x, y, size, color, anchor = 'start', stroke = '#141a33') => lines.forEach((ln, i) => el('text', { x, y: y + i * size * 1.0, 'text-anchor': anchor, 'font-family': 'Nunito', 'font-weight': 1000, 'font-size': size, fill: Array.isArray(color) ? color[i] : color, 'paint-order': 'stroke', stroke, 'stroke-width': size * 0.16, 'stroke-linejoin': 'round', text: ln }, p));
  const add = (i, build) => S.addScene({ start: i, dur: 1, fadeIn: 0, fadeOut: 0, build });

  // A — emotional close-up: the unsent apology
  add(0, root => {
    S.rect(root, 0, 0, 1920, 1080, S.linGrad([[0, '#1b2340'], [1, '#2e3c70']]));
    el('circle', { cx: 760, cy: 560, r: 620, fill: S.radGrad([[0, '#a8d4ff', 0.35], [1, '#a8d4ff', 0]]) }, root);
    const w = g(root, { transform: 'translate(520,1640) scale(2.8)' });
    const a = S.person(w, anna); a.update(0.2, { pose: S.POSE.phone, expr: Object.assign({}, S.EXPR.tearful, { lookX: 3, lookY: 4 }), turn: 0.3, idle: 0, breath: 0, blink: false, light: { dir: 0.8, shade: 0.32, rim: 0.6, rimColor: 'rgba(185,205,255,0.65)' } });
    const ph = S.phoneScreen(root, 0, 0, 1, 'Leah'); ph.g.setAttribute('transform', 'translate(1420,800) rotate(8) scale(1.5)');
    big(root, ['NEVER', 'SAID SORRY?'], 1330, 200, 160, ['#fbf3e4', '#f2c14e'], 'middle');
    return () => {};
  });

  // A2 — same as A, non-redundant text
  add(3, root => {
    S.rect(root, 0, 0, 1920, 1080, S.linGrad([[0, '#1b2340'], [1, '#2e3c70']]));
    el('circle', { cx: 760, cy: 560, r: 620, fill: S.radGrad([[0, '#a8d4ff', 0.35], [1, '#a8d4ff', 0]]) }, root);
    const w = g(root, { transform: 'translate(520,1640) scale(2.8)' });
    const a = S.person(w, anna); a.update(0.2, { pose: S.POSE.phone, expr: Object.assign({}, S.EXPR.tearful, { lookX: 3, lookY: 4 }), turn: 0.3, idle: 0, breath: 0, blink: false, light: { dir: 0.8, shade: 0.32, rim: 0.6, rimColor: 'rgba(185,205,255,0.65)' } });
    const ph = S.phoneScreen(root, 0, 0, 1, 'Leah'); ph.g.setAttribute('transform', 'translate(1420,800) rotate(8) scale(1.5)');
    big(root, ['STILL', 'HURTING?'], 1330, 200, 170, ['#fbf3e4', '#f2c14e'], 'middle');
    return () => {};
  });

  // B — the scale contrast (mountain vs pouch)
  add(1, root => {
    S.rect(root, 0, 0, 1920, 1080, S.linGrad([[0, '#1f2a44'], [1, '#3a3f6a']]));
    S.rays(root, 620, 120, { n: 9, len: 1200, spread: 80, op: 0.22 });
    const m = g(root, { transform: 'translate(620,1060) scale(1.25)' }); S.coinMountain(m, 900, 720, 12);
    const p = S.pouch(root, 1560, 1000, 0.75);
    big(root, ['10,000'], 620, 190, 170, '#f2c14e', 'middle');
    big(root, ['vs'], 1250, 640, 90, '#fbf3e4', 'middle');
    big(root, ['100'], 1560, 800, 150, '#fbf3e4', 'middle');
    const lab = S.label(root, { text: 'Jesus’ forgiveness math', size: 44 }); lab.update(5, 1500, 260);
    return () => {};
  });

  // C — the confrontation (fellow servant grabbed) with king's shadow
  add(2, root => {
    S.rect(root, 0, 0, 1920, 1080, S.linGrad([[0, '#e2a07a'], [1, '#8e3b3b']]));
    const sh = g(root, { transform: 'translate(1520,1300) scale(3.2)', opacity: 0.22 });
    const k = S.person(sh, { era: 'ancient', crown: true, robe: '#000', skin: '#000', hairColor: '#000', beard: '#000', back: true, sash: '#000', mantle: '#000' }); k.update(0, { pose: S.POSE.point, idle: 0, breath: 0 });
    const w = g(root, { transform: 'translate(0,140)' });
    const a = S.person(w, s1); a.update(0, { x: 640, y: 1180, scale: 1.9, pose: S.POSE.grab, expr: S.EXPR.angry, turn: 0.5, idle: 0, breath: 0, blink: false, leanAdd: 8, light: { dir: -0.8, shade: 0.3, rim: 0.55, rimColor: 'rgba(255,200,140,0.6)' } });
    const b = S.person(w, s2); b.update(0, { x: 1180, y: 1180, scale: 1.9, flip: true, pose: S.POSE.plead, expr: S.EXPR.tearful, turn: 0.3, idle: 0, breath: 0, blink: false, light: { dir: -0.8, shade: 0.3, rim: 0.55, rimColor: 'rgba(255,200,140,0.6)' } });
    big(root, ['HE WAS', 'FORGIVEN', 'FIRST'], 90, 190, 128, ['#fbf3e4', '#f2c14e', '#fbf3e4']);
    return () => {};
  });
})();
