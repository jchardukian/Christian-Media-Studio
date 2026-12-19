// Rig test sheet: expressions (t=0.5), turns + hands (t=1.5), cast lineup with lighting (t=2.5)
(function () {
  const { el, g } = S;
  window.EPISODE_DURATION = 4;
  const CAST = {
    anna: { skin: '#e8b48f', hair: 'bun', hairColor: '#4a2e24', top: '#c8643b', bottom: '#2f3b5c', seed: 3 },
    leah: { skin: '#b9825c', hair: 'curly', hairColor: '#2a1d1a', top: '#5d8fb0', bottom: '#3b3550', seed: 5 },
    peter: { era: 'ancient', skin: '#c98b62', hair: 'short', hairColor: '#6a5646', beard: '#6a5646', robe: '#8a6a4a', mantle: '#5e7d5a', sash: '#4a3a2a', seed: 7 },
    king: { era: 'ancient', skin: '#d9a07a', hair: 'short', hairColor: '#3b2a22', beard: '#3b2a22', robe: '#6b4a6e', mantle: '#d9a93a', sash: '#d9a93a', crown: true, seed: 11 },
    s1: { era: 'ancient', skin: '#b67a52', hair: 'wrap', hairColor: '#c9b48e', band: '#7a5a3a', robe: '#7c8aa0', sash: '#4e5870', seed: 13 },
    s2: { era: 'ancient', skin: '#8a5636', hair: 'bald', hairColor: '#2a1d1a', beard: '#2a1d1a', robe: '#a68f6a', sash: '#6b5236', seed: 15 },
  };
  const add = (i, build) => S.addScene({ start: i, dur: 1, fadeIn: 0, fadeOut: 0, build });
  const lab = (p, x, y, t) => el('text', { x, y, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 800, 'font-size': 26, fill: '#2a2438', text: t }, p);
  add(0, root => {
    S.rect(root, 0, 0, 1920, 1080, '#efe3cc');
    const names = Object.keys(S.EXPR); const ps = [];
    names.forEach((n, i) => { const c = i % 8, r = Math.floor(i / 8); const x = 140 + c * 235, y = 470 + r * 520;
      const w = g(root, { transform: `translate(${x},${y}) scale(2.1) translate(0,330)` }); const p = S.person(w, CAST.anna); ps.push([p, n]); lab(root, x, y + 30, n); });
    return u => ps.forEach(([p, n]) => p.update(10, { expr: S.EXPR[n], idle: 0, breath: 0, blink: false }));
  });
  add(1, root => {
    S.rect(root, 0, 0, 1920, 1080, '#efe3cc');
    const ps = [];
    [-1, -0.6, -0.3, 0, 0.3, 0.6, 1].forEach((tn, i) => { const w = g(root, { transform: `translate(${150 + i * 270},520) scale(1.7) translate(0,330)` }); ps.push([S.person(w, CAST.leah), { turn: tn, expr: S.EXPR.smile }]); lab(root, 150 + i * 270, 560, 'turn ' + tn); });
    ['open', 'fist', 'point', 'hold', 'relaxed'].forEach((h, i) => { const w = g(root, { transform: `translate(${250 + i * 360},1040) scale(1.05)` });
      ps.push([S.person(w, CAST.s1), { pose: S.POSE.open, lh: h, rh: h, expr: S.EXPR.neutral }]); lab(root, 250 + i * 360, 1070, h); });
    return u => ps.forEach(([p, st]) => p.update(10, Object.assign({ idle: 0, breath: 0, blink: false }, st)));
  });
  add(2, root => {
    S.rect(root, 0, 0, 1920, 1080, S.linGrad([[0, '#2b3560'], [1, '#7a5a7a']]));
    el('circle', { cx: 100, cy: 200, r: 500, fill: S.radGrad([[0, '#ffd9a0', 0.5], [1, '#ffd9a0', 0]]) }, root);
    const ps = [];
    const list = [['anna', 'hurt', 'chest'], ['leah', 'worried', 'cover'], ['peter', 'thinking', 'count'], ['king', 'stern', 'decree'], ['s1', 'angry', 'grab'], ['s2', 'tearful', 'plead']];
    list.forEach(([c, e, po], i) => { const w = g(root, { transform: `translate(${190 + i * 310},1000) scale(1.55)` }); ps.push([S.person(w, CAST[c]), { expr: S.EXPR[e], pose: S.POSE[po], turn: 0.35, light: { dir: -0.9, shade: 0.3, rim: 0.45 } }]); });
    return u => ps.forEach(([p, st]) => p.update(10, Object.assign({ idle: 0, breath: 0, blink: false }, st)));
  });
  add(3, root => {
    S.rect(root, 0, 0, 1920, 1080, '#efe3cc'); const ps = [];
    ['open', 'fist', 'point', 'hold', 'relaxed'].forEach((h, i) => { const w = g(root, { transform: `translate(${200 + i * 380},1500) scale(3.2)` });
      ps.push([S.person(w, CAST.anna), { pose: S.POSE.open, lh: h, rh: h }]); lab(root, 200 + i * 380, 1040, h); });
    return u => ps.forEach(([p, st]) => p.update(10, Object.assign({ idle: 0, breath: 0, blink: false }, st)));
  });
})();
