// Reusable environments + props. Each builder returns handles for animation.
(function () {
  const { el, g, set, P } = S;

  S.rect = (p, x, y, w, h, fill, extra) => el('rect', Object.assign({ x, y, width: w, height: h, fill }, extra || {}), p);

  S.sky = function (p, stops, w = 3200, h = 1800) {
    return el('rect', { x: -(w - 1920) / 2, y: -(h - 1080) / 2, width: w, height: h, fill: S.linGrad(stops) }, p);
  };

  // rolling hill band (cut-paper layer)
  S.hill = function (p, { y = 700, amp = 60, color = P.sage, seed = 1, w = 3400, waves = 3, shadow = true }) {
    const r = S.rand(seed); const x0 = -(w - 1920) / 2; const pts = [];
    const ph = r() * 6, ph2 = r() * 6;
    for (let i = 0; i <= 60; i++) {
      const x = x0 + (w * i) / 60;
      const yy = y - amp * (Math.sin((i / 60) * Math.PI * waves + ph) * 0.7 + Math.sin((i / 60) * Math.PI * waves * 2.3 + ph2) * 0.3);
      pts.push(`${x.toFixed(1)},${yy.toFixed(1)}`);
    }
    return el('path', { d: `M${x0},2000 L${pts.join(' L')} L${x0 + w},2000Z`, fill: color, filter: shadow ? 'url(#paperShadow)' : null }, p);
  };

  S.stars = function (p, n = 80, seed = 3, area = [-600, -500, 3100, 900]) {
    const r = S.rand(seed); const gg = g(p); const list = [];
    for (let i = 0; i < n; i++) {
      const c = el('circle', { cx: area[0] + r() * (area[2] - area[0]), cy: area[1] + r() * (area[3] - area[1]), r: 0.8 + r() * 2.2, fill: '#fff8e0' }, gg);
      list.push([c, r() * 6, 0.5 + r()]);
    }
    return { g: gg, update(t) { for (const [c, ph, sp] of list) c.setAttribute('opacity', 0.45 + 0.55 * (0.5 + 0.5 * Math.sin(t * sp * 1.7 + ph))); } };
  };

  S.moon = function (p, x, y, r = 60) {
    const gg = g(p);
    el('circle', { cx: x, cy: y, r: r * 3.2, fill: S.radGrad([[0, '#fff3c4', 0.35], [1, '#fff3c4', 0]]) }, gg);
    el('circle', { cx: x, cy: y, r, fill: '#fbefc9' }, gg);
    el('circle', { cx: x - r * 0.3, cy: y - r * 0.2, r: r * 0.16, fill: '#efdcaa' }, gg);
    el('circle', { cx: x + r * 0.25, cy: y + r * 0.3, r: r * 0.1, fill: '#efdcaa' }, gg);
    return gg;
  };

  S.sun = function (p, x, y, r = 90, col = '#ffd98a') {
    const gg = g(p);
    el('circle', { cx: x, cy: y, r: r * 4, fill: S.radGrad([[0, col, 0.55], [1, col, 0]]) }, gg);
    el('circle', { cx: x, cy: y, r, fill: col }, gg);
    return gg;
  };

  S.cloud = function (p, x, y, s = 1, col = '#fff6e8', op = 0.9) {
    const gg = g(p, { transform: `translate(${x},${y}) scale(${s})`, opacity: op });
    el('path', { d: 'M-160,20 C-170,-20 -120,-40 -90,-24 C-80,-70 -10,-80 10,-40 C30,-76 110,-70 110,-20 C150,-30 180,0 160,20Z', fill: col }, gg);
    return gg;
  };

  // god-rays: soft beams from a point
  S.rays = function (p, x, y, { n = 7, len = 1400, spread = 70, col = '#fff1c2', op = 0.18, rot = 0 } = {}) {
    const gg = g(p, { transform: `translate(${x},${y})`, style: 'mix-blend-mode:screen' });
    const beams = [];
    for (let i = 0; i < n; i++) {
      const a = rot - spread / 2 + (spread * i) / (n - 1);
      const b = el('path', { d: `M0,0 L${-40},${len} L${40},${len}Z`, fill: S.linGrad([[0, col, op], [1, col, 0]]), transform: `rotate(${a})` }, gg);
      beams.push([b, a, i]);
    }
    return { g: gg, update(t) { for (const [b, a, i] of beams) b.setAttribute('transform', `rotate(${a + Math.sin(t * 0.4 + i) * 2.5}) scale(${1 + 0.6 * (0.5 + 0.5 * Math.sin(t * 0.7 + i * 1.7))},1)`); } };
  };

  // floating dust motes / embers
  S.motes = function (p, n = 30, seed = 5, col = '#fff3c4', area = [0, 0, 1920, 1080]) {
    const r = S.rand(seed); const gg = g(p); const list = [];
    for (let i = 0; i < n; i++) list.push([el('circle', { r: 1.5 + r() * 3.5, fill: col }, gg), r(), r(), 0.3 + r() * 0.7, r() * 6]);
    return { g: gg, update(t) {
      for (const [c, a, b, sp, ph] of list) {
        const x = area[0] + ((a * (area[2] - area[0]) + Math.sin(t * 0.3 * sp + ph) * 60) % (area[2] - area[0]));
        const y = area[1] + (((b * (area[3] - area[1]) - t * 18 * sp) % (area[3] - area[1])) + (area[3] - area[1])) % (area[3] - area[1]);
        set(c, { cx: x, cy: y, opacity: 0.25 + 0.5 * (0.5 + 0.5 * Math.sin(t * sp * 2 + ph)) });
      }
    } };
  };

  // ---------- night bedroom ----------
  S.bedroom = function (layers, opt = {}) {
    const [bg, mid, fg] = layers; const H = {};
    S.rect(bg, -700, -400, 3300, 1900, '#243056');
    // wallpaper stripes
    for (let i = -10; i < 40; i++) S.rect(bg, i * 90, -400, 44, 1900, 'rgba(255,255,255,0.025)');
    // window
    const win = g(bg, { transform: 'translate(1180,150)' });
    S.rect(win, -14, -14, 468, 448, '#3c4a7a', { rx: 10 });
    S.rect(win, 0, 0, 440, 420, S.linGrad([[0, '#141b3a'], [1, '#2e3c70']]));
    const st = S.stars(win, 26, 11, [10, 10, 430, 300]); H.stars = st;
    S.moon(win, 320, 110, 46);
    S.hill(win, { y: 380, amp: 20, color: '#1a2446', seed: 4, w: 440, shadow: false });
    S.rect(win, 213, 0, 14, 420, '#3c4a7a'); S.rect(win, 0, 203, 440, 14, '#3c4a7a');
    el('path', { d: 'M-40,-30 C30,120 40,300 -10,470 L-70,470 L-70,-30Z', fill: '#7a3b4a', filter: 'url(#paperShadow)' }, win);
    el('path', { d: 'M480,-30 C410,120 400,300 450,470 L510,470 L510,-30Z', fill: '#7a3b4a', filter: 'url(#paperShadow)' }, win);
    // moonlight patch
    el('path', { d: 'M1200,580 L1640,580 L1900,1100 L1000,1100Z', fill: 'rgba(170,190,255,0.06)' }, bg);
    // wall details: framed pictures, shelf with books, plant by the window
    const wall = g(bg);
    for (const [fx, fy, fw, fh, c] of [[120, 250, 150, 190, '#8fae8b'], [300, 300, 110, 130, '#c8643b'], [-120, 330, 130, 100, '#e9a46a']]) {
      S.rect(wall, fx - 8, fy - 8, fw + 16, fh + 16, '#5b3a2e', { rx: 4, filter: 'url(#softShadow)' });
      S.rect(wall, fx, fy, fw, fh, '#2e3a66');
      el('path', { d: `M${fx},${fy + fh} L${fx + fw * 0.4},${fy + fh * 0.45} L${fx + fw * 0.65},${fy + fh * 0.7} L${fx + fw},${fy + fh * 0.35} L${fx + fw},${fy + fh}Z`, fill: c, opacity: 0.55 }, wall);
    }
    S.rect(wall, 1700, 470, 300, 16, '#5b3a2e', { filter: 'url(#softShadow)' });
    [['#a9503a', 28, 90], ['#5e7d5a', 22, 78], ['#d9a93a', 30, 96], ['#6b4a6e', 20, 70], ['#7c8fb8', 26, 88]].forEach(([c, w, h], i, arr) => {
      const x = 1720 + arr.slice(0, i).reduce((a, b) => a + b[1] + 4, 0); S.rect(wall, x, 470 - h, w, h, c, { rx: 3 }); });
    const plant = g(bg, { transform: 'translate(1110,860)' });
    S.rect(plant, -40, -90, 80, 90, '#8e5a3e', { rx: 10, filter: 'url(#softShadow)' });
    for (let i = 0; i < 7; i++) el('path', { d: `M0,-80 C${-60 + i * 20},-170 ${-80 + i * 27},-230 ${-70 + i * 24},-260`, stroke: '#3f5a4a', 'stroke-width': 16, fill: 'none', 'stroke-linecap': 'round' }, plant);
    // floor
    S.rect(bg, -700, 860, 3300, 700, '#1c2546');
    for (let i = 0; i < 14; i++) S.rect(bg, -700, 880 + i * 46, 3300, 3, 'rgba(255,255,255,0.025)');
    el('ellipse', { cx: 880, cy: 990, rx: 640, ry: 70, fill: '#6b3b4a', opacity: 0.85 }, bg);
    el('ellipse', { cx: 880, cy: 990, rx: 560, ry: 52, fill: 'none', stroke: '#d9a93a', 'stroke-width': 4, opacity: 0.35 }, bg);
    // moonbeam (drawn over the room, screen-blended)
    H.beam = g(fg || mid, { style: 'mix-blend-mode:screen', opacity: 0.9 });
    el('path', { d: 'M1190,160 L1630,160 L1180,1100 L380,1100Z', fill: S.linGrad([[0, '#9fb6ff', 0.22], [1, '#9fb6ff', 0]], 0, 0, 0, 1), filter: 'url(#blur6)' }, H.beam);
    H.beamMotes = S.motes(H.beam, 26, 17, '#dfe8ff', [700, 200, 1500, 1000]);
    // bed
    const bed = g(mid, { transform: 'translate(420,560)', filter: 'url(#paperShadow)' });
    S.rect(bed, -40, -170, 40, 470, '#5b3a2e', { rx: 12 });
    S.rect(bed, 0, 120, 860, 110, '#6b4535', { rx: 16 });
    S.rect(bed, 0, 40, 860, 110, '#e9dcc4', { rx: 20 });
    H.bed = bed;
    H.pillow = el('ellipse', { cx: 120, cy: 34, rx: 120, ry: 44, fill: '#f6eedf' }, bed);
    // nightstand + lamp + phone
    const ns = g(mid, { transform: 'translate(1360,700)', filter: 'url(#paperShadow)' });
    S.rect(ns, 0, 0, 200, 190, '#6b4535', { rx: 10 });
    S.rect(ns, 14, 70, 172, 8, '#5a392b');
    H.lampGlow = el('circle', { cx: 100, cy: -150, r: 260, fill: S.radGrad([[0, '#ffd27a', 0.55], [1, '#ffd27a', 0]]), opacity: 0 }, ns);
    el('rect', { x: 92, y: -110, width: 16, height: 110, fill: '#c9a46a' }, ns);
    H.shade = el('path', { d: 'M40,-110 L160,-110 L130,-200 L70,-200Z', fill: '#e8c48a' }, ns);
    const phone = g(ns, { transform: 'translate(150,-14) rotate(-8)' });
    S.rect(phone, -24, -10, 48, 14, '#15192c', { rx: 4 });
    H.phoneGlow = el('ellipse', { cx: 0, cy: -16, rx: 70, ry: 26, fill: S.radGrad([[0, '#9fd0ff', 0.6], [1, '#9fd0ff', 0]]), opacity: 0 }, phone);
    H.ns = ns;
    return H;
  };

  // ---------- ancient courtyard / palace ----------
  S.palace = function (layers) {
    const [bg, mid, fg] = layers; const H = {};
    S.rect(bg, -700, -400, 3300, 1900, '#d8b98a');
    S.rect(bg, -700, 800, 3300, 800, '#a9774f');
    for (let i = -6; i < 30; i++) S.rect(bg, i * 160, 800, 4, 800, 'rgba(0,0,0,0.06)');
    // arches
    for (let i = -2; i < 8; i++) {
      const x = i * 380 + 40; const a = g(bg, { transform: `translate(${x},0)` });
      el('path', { d: 'M40,800 L40,300 A150,150 0 0 1 340,300 L340,800Z', fill: '#f0d9b0' }, a);
      el('path', { d: 'M80,800 L80,320 A110,110 0 0 1 300,320 L300,800Z', fill: S.linGrad([[0, '#f6c77f'], [1, '#e9a46a']]) }, a);
      S.rect(a, -20, 160, 60, 640, '#c9a275', { filter: 'url(#softShadow)' });
    }
    // floor sheen + tiles, light shafts through the arches, hanging lamps
    for (let i = 0; i < 6; i++) S.rect(bg, -700, 820 + i * 60, 3300, 2, 'rgba(255,240,210,0.08)');
    el('ellipse', { cx: 1400, cy: 840, rx: 700, ry: 50, fill: 'rgba(255,230,170,0.18)', filter: 'url(#blur6)' }, bg);
    const shafts = g(bg, { style: 'mix-blend-mode:screen' });
    for (let i = -1; i < 6; i++) { const x = i * 380 + 230; el('path', { d: `M${x - 70},330 L${x + 70},330 L${x + 330},860 L${x + 60},860Z`, fill: S.linGrad([[0, '#fff1c2', 0.25], [1, '#fff1c2', 0]], 0, 0, 0, 1), filter: 'url(#blur6)' }, shafts); }
    H.lamps = [];
    for (const x of [520, 980, 1880]) { const lg = g(bg, { transform: `translate(${x},0)` });
      el('line', { x1: 0, y1: -100, x2: 0, y2: 170, stroke: '#5b3a2e', 'stroke-width': 4 }, lg);
      const glow = el('circle', { cx: 0, cy: 200, r: 140, fill: S.radGrad([[0, '#ffcf73', 0.55], [1, '#ffcf73', 0]]) }, lg);
      el('path', { d: 'M-30,170 L30,170 L20,220 L-20,220Z', fill: '#b7832e' }, lg); el('ellipse', { cx: 0, cy: 222, rx: 22, ry: 6, fill: '#ffe2a0' }, lg);
      H.lamps.push(glow); }
    // curtains / banners
    for (const x of [-120, 1950]) el('path', { d: `M${x},-100 C${x + 120},200 ${x + 90},600 ${x + 140},900 L${x - 60},900 L${x - 60},-100Z`, fill: '#6b4a6e', filter: 'url(#paperShadow)' }, mid);
    // throne
    const th = g(mid, { transform: 'translate(1400,800)', filter: 'url(#paperShadow)' });
    el('path', { d: 'M-130,0 L-130,-420 C-130,-470 130,-470 130,-420 L130,0Z', fill: '#8e3b3b' }, th);
    el('path', { d: 'M-100,-40 L-100,-390 C-100,-420 100,-420 100,-390 L100,-40Z', fill: '#b5534a' }, th);
    S.rect(th, -160, -150, 320, 40, '#d9a93a', { rx: 12 });
    S.rect(th, -180, -10, 360, 30, '#7a3434', { rx: 8 });
    H.throne = th;
    if (fg) { // foreground pillars, out of focus, for depth
      for (const x of [-260, 2160]) { S.rect(fg, x - 90, -300, 180, 1700, '#5a3a2a', { filter: 'url(#blur6)' }); S.rect(fg, x - 120, 760, 240, 60, '#4a2e22', { filter: 'url(#blur6)' }); }
    }
    H.flicker = t => H.lamps.forEach((l, i) => l.setAttribute('opacity', 0.85 + 0.15 * Math.sin(t * 7 + i * 2) * Math.sin(t * 3.1 + i)));
    return H;
  };

  // ---------- Galilean hillside at golden hour ----------
  S.galilee = function (layers, { crowd = true, seed = 2 } = {}) {
    const [bg, far, mid, near] = layers; const H = {};
    S.sky(bg, [[0, '#f6c99a'], [0.55, '#f2a66e'], [1, '#e7855a']]);
    H.sun = S.sun(bg, 1500, 420, 80, '#ffe2a6');
    S.cloud(bg, 400, 220, 1.2, '#ffe9cf', 0.7); S.cloud(bg, 1250, 160, 0.9, '#ffe9cf', 0.6);
    // sea
    el('rect', { x: -700, y: 560, width: 3300, height: 200, fill: S.linGrad([[0, '#7fa7b5'], [1, '#5f8ea2']]) }, far);
    for (let i = 0; i < 14; i++) el('rect', { x: -500 + i * 230, y: 600 + (i % 3) * 30, width: 90, height: 3, rx: 2, fill: '#fff2da', opacity: 0.5 }, far);
    S.hill(far, { y: 590, amp: 35, color: '#9a8fae', seed: seed + 1, waves: 2 });
    S.hill(mid, { y: 720, amp: 50, color: '#b5b56f', seed: seed + 2, waves: 2 });
    if (crowd) {
      const cg = g(mid); H.crowd = [];
      const r = S.rand(seed * 31);
      for (let i = 0; i < 46; i++) {
        const x = -300 + r() * 2500, y = 700 + r() * 70, s = 0.55 + r() * 0.15;
        const f = S.crowdFigure(cg, seed * 100 + i); f.setAttribute('transform', `translate(${x},${y}) scale(${s})`);
        H.crowd.push([f, x, y, s, r() * 6]);
      }
    }
    S.hill(near, { y: 900, amp: 40, color: '#7d9a5e', seed: seed + 3, waves: 1.5 });
    // olive tree
    const tr = g(near, { transform: 'translate(220,880)', filter: 'url(#paperShadow)' });
    el('path', { d: 'M-14,0 C-20,-80 10,-140 -6,-220 L14,-220 C26,-140 6,-80 18,0Z', fill: '#5a4535' }, tr);
    for (const [x, y, rr] of [[-60, -250, 80], [40, -280, 90], [100, -220, 70], [-20, -320, 70], [-110, -200, 60]]) el('circle', { cx: x, cy: y, r: rr, fill: '#6f8a5a' }, tr);
    H.tree = tr;
    return H;
  };

  // ---------- Coins / money ----------
  S.coin = function (p, x, y, r = 22, face = '#e9b949', edge = '#b8862a') {
    const gg = g(p, { transform: `translate(${x},${y})` });
    el('ellipse', { cx: 0, cy: 4, rx: r, ry: r * 0.42, fill: edge }, gg);
    el('ellipse', { cx: 0, cy: 0, rx: r, ry: r * 0.42, fill: face }, gg);
    el('ellipse', { cx: 0, cy: 0, rx: r * 0.62, ry: r * 0.25, fill: 'none', stroke: edge, 'stroke-width': 2 }, gg);
    return gg;
  };
  S.coinMountain = function (p, w = 900, h = 600, seed = 9) {
    const gg = g(p); const r = S.rand(seed);
    el('path', { d: `M${-w / 2},0 C${-w / 3},${-h * 0.5} ${-w / 8},${-h} 0,${-h} C${w / 8},${-h} ${w / 3},${-h * 0.5} ${w / 2},0Z`, fill: '#d29a35' }, gg);
    for (let i = 0; i < 260; i++) {
      const yy = -r() * h * 0.98; const half = (w / 2) * Math.pow(1 - (-yy) / h, 0.75) * 0.95;
      S.coin(gg, (r() * 2 - 1) * half, yy, 14 + r() * 10, r() < 0.5 ? '#efc65a' : '#e2b043');
    }
    for (let i = 0; i < 18; i++) el('circle', { cx: (r() * 2 - 1) * w * 0.3, cy: -r() * h * 0.8, r: 3 + r() * 4, fill: '#fff6d0', opacity: 0.9 }, gg);
    return gg;
  };
  S.pouch = function (p, x, y, s = 1) {
    const gg = g(p, { transform: `translate(${x},${y}) scale(${s})`, filter: 'url(#softShadow)' });
    el('path', { d: 'M-50,0 C-70,-40 -50,-80 -18,-92 L18,-92 C50,-80 70,-40 50,0Z', fill: '#9a6a42' }, gg);
    el('path', { d: 'M-24,-92 C-30,-112 -10,-118 0,-106 C10,-118 30,-112 24,-92Z', fill: '#8a5a36' }, gg);
    el('rect', { x: -26, y: -96, width: 52, height: 8, rx: 4, fill: '#5e3d24' }, gg);
    return gg;
  };

  // ---------- paper props ----------
  S.ledger = function (p, x, y, s = 1, text = '10,000 talents') {
    const gg = g(p, { transform: `translate(${x},${y}) scale(${s})`, filter: 'url(#paperShadow)' });
    el('path', { d: 'M-140,-180 L140,-180 L140,180 L-140,180Z', fill: '#f3e3bf' }, gg);
    el('rect', { x: -160, y: -200, width: 320, height: 34, rx: 17, fill: '#d9c08f' }, gg);
    el('rect', { x: -160, y: 166, width: 320, height: 34, rx: 17, fill: '#d9c08f' }, gg);
    for (let i = 0; i < 6; i++) el('rect', { x: -100, y: -130 + i * 34, width: 140 + ((i * 53) % 60), height: 7, rx: 3, fill: '#b49b74', opacity: 0.6 }, gg);
    const tx = el('text', { x: 0, y: 120, 'text-anchor': 'middle', 'font-family': 'Fraunces', 'font-weight': 700, 'font-size': 34, fill: '#7a2f2c', text }, gg);
    return { g: gg, text: tx };
  };
  S.notebook = function (p, x, y, s = 1) {
    const gg = g(p, { transform: `translate(${x},${y}) scale(${s})`, filter: 'url(#paperShadow)' });
    S.rect(gg, -170, -120, 340, 240, '#fbf5e8', { rx: 6 });
    S.rect(gg, -4, -120, 8, 240, '#e2d6bf');
    const lines = [];
    for (let i = 0; i < 6; i++) {
      el('rect', { x: -150, y: -80 + i * 32, width: 130, height: 2, fill: '#c9d6e6' }, gg);
      el('rect', { x: 20, y: -80 + i * 32, width: 130, height: 2, fill: '#c9d6e6' }, gg);
      lines.push(el('path', { d: `M${20},${-86 + i * 32} q10,-8 20,0 t20,0 t20,0 t20,0 t20,0 t20,0`, stroke: '#3b4a7a', 'stroke-width': 3, fill: 'none', 'stroke-dasharray': 140, 'stroke-dashoffset': 140, 'stroke-linecap': 'round' }, gg));
    }
    return { g: gg, write(u) { lines.forEach((l, i) => l.setAttribute('stroke-dashoffset', 140 * (1 - S.clamp(u * 6 - i)))); } };
  };
  S.phoneScreen = function (p, x, y, s = 1, name = 'Leah') {
    const gg = g(p, { transform: `translate(${x},${y}) scale(${s})`, filter: 'url(#paperShadow)' });
    S.rect(gg, -110, -200, 220, 400, '#1b2033', { rx: 30 });
    S.rect(gg, -96, -180, 192, 360, '#2d3a63', { rx: 18 });
    const n = g(gg, { transform: 'translate(0,-90)' });
    S.rect(n, -84, -40, 168, 80, '#f4efe4', { rx: 16 });
    el('circle', { cx: -50, cy: 0, r: 22, fill: '#e58f86' }, n);
    el('text', { x: -50, y: 8, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 800, 'font-size': 22, fill: '#fff', text: name[0] }, n);
    el('text', { x: -18, y: -4, 'font-family': 'Nunito', 'font-weight': 800, 'font-size': 22, fill: '#1f2a44', text: name }, n);
    el('rect', { x: -18, y: 8, width: 80, height: 8, rx: 4, fill: '#b9b4a8' }, n);
    return { g: gg, note: n };
  };
  S.stone = function (p, x, y, r = 40, seed = 1) {
    const rr = S.rand(seed); const pts = [];
    for (let i = 0; i < 9; i++) { const a = (i / 9) * Math.PI * 2; const k = r * (0.8 + rr() * 0.3); pts.push(`${(Math.cos(a) * k).toFixed(1)},${(Math.sin(a) * k * 0.8).toFixed(1)}`); }
    const gg = g(p, { transform: `translate(${x},${y})` });
    el('polygon', { points: pts.join(' '), fill: ['#8d8a96', '#7c7886', '#9a96a0'][seed % 3], 'stroke-linejoin': 'round', stroke: '#6c6876', 'stroke-width': 3 }, gg);
    el('ellipse', { cx: -r * 0.25, cy: -r * 0.25, rx: r * 0.3, ry: r * 0.14, fill: '#fff', opacity: 0.18 }, gg);
    return gg;
  };
  S.bird = function (p, s = 1, col = '#2b3150') {
    const gg = g(p); const wing = el('path', { d: '', fill: col }, gg);
    el('ellipse', { cx: 0, cy: 0, rx: 16, ry: 7, fill: col }, gg);
    return { g: gg, update(t, x, y, ph = 0) { const f = Math.sin(t * 9 + ph); wing.setAttribute('d', `M-14,0 Q-6,${-26 * f} 2,0 Q10,${-26 * f} 20,${-4}Z`); gg.setAttribute('transform', `translate(${x},${y}) scale(${s})`); } };
  };
  S.bubble = function (p, x, y, w = 360, h = 220) {
    const gg = g(p, { transform: `translate(${x},${y})` });
    el('ellipse', { cx: 0, cy: 0, rx: w / 2, ry: h / 2, fill: '#f4efe4', filter: 'url(#paperShadow)' }, gg);
    el('circle', { cx: -w * 0.32, cy: h * 0.62, r: 18, fill: '#f4efe4' }, gg);
    el('circle', { cx: -w * 0.42, cy: h * 0.86, r: 10, fill: '#f4efe4' }, gg);
    const inner = g(gg);
    return { g: gg, inner };
  };
})();
