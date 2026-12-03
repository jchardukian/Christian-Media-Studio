// ep001 scene plan. Scene boundaries + scripture-card timing come from narration timings,
// so re-narrating (different voice/speed) re-flows the whole edit automatically.
(function () {
  const { el, g, set, P, kf, ramp, ease, clamp, inv } = S;
  const T = window.TIMINGS;
  const beats = T.beats;
  const order = []; beats.forEach(b => { if (!order.includes(b.scene)) order.push(b.scene); });
  const range = {};
  order.forEach((sc, i) => {
    const bs = beats.filter(b => b.scene === sc);
    const start = i === 0 ? 0 : bs[0].start - 0.45;
    range[sc] = { start, beats: bs };
  });
  order.forEach((sc, i) => { range[sc].end = i < order.length - 1 ? range[order[i + 1]].start : T.duration; });
  window.EPISODE_DURATION = T.duration;
  window.SCENE_RANGES = range;

  const norm = s => s.replace(/[“”‘’"']/g, '').replace(/\s+/g, ' ').toLowerCase();
  function cardTimes(sc) {
    const out = [];
    for (const b of range[sc].beats) for (const c of b.cards || []) {
      const head = norm(c.text).slice(0, 22), tail = norm(c.text).slice(-14);
      const s0 = b.sentences.find(s => norm(s.text).includes(head)) || b.sentences[0];
      const s1 = b.sentences.find(s => norm(s.text).includes(tail) && s.start >= s0.start) || s0;
      out.push({ c, b, t0: s0.start - 0.25, t1: s1.end + 1.6 });
    }
    out.sort((a, b) => a.t0 - b.t0);
    for (let i = 0; i < out.length - 1; i++) out[i].t1 = Math.min(out[i].t1, out[i + 1].t0 - 0.1);
    out.forEach(o => { o.t1 = Math.min(o.t1, range[sc].end - 0.1); });
    return out;
  }
  const PRETTY = r => { const m = { MAT: 'Matthew', MAR: 'Mark', LUK: 'Luke', ROM: 'Romans', EPH: 'Ephesians', COL: 'Colossians', '1PE': '1 Peter' }; const [b, cv] = r.split(' '); return `${m[b] || b} ${cv}`; };

  // ---- cast (consistent designs across scenes) ----
  const CAST = {
    anna: { skin: '#e8b48f', hair: 'bun', hairColor: '#4a2e24', top: '#c8643b', bottom: '#2f3b5c', seed: 3 },
    leah: { skin: '#b9825c', hair: 'curly', hairColor: '#2a1d1a', top: '#5d8fb0', bottom: '#3b3550', seed: 5 },
    peter: { era: 'ancient', skin: '#c98b62', hair: 'short', hairColor: '#6a5646', beard: '#6a5646', robe: '#8a6a4a', mantle: '#5e7d5a', sash: '#4a3a2a', seed: 7 },
    jesus: { era: 'ancient', back: true, hair: 'long', hairColor: '#4a3326', robe: '#efe4cf', mantle: '#a9503a', sash: '#a9503a', seed: 9 },
    king: { era: 'ancient', skin: '#d9a07a', hair: 'short', hairColor: '#3b2a22', beard: '#3b2a22', robe: '#6b4a6e', mantle: '#d9a93a', sash: '#d9a93a', crown: true, seed: 11 },
    s1: { era: 'ancient', skin: '#b67a52', hair: 'wrap', hairColor: '#c9b48e', band: '#7a5a3a', robe: '#7c8aa0', sash: '#4e5870', seed: 13 },
    s2: { era: 'ancient', skin: '#8a5636', hair: 'bald', hairColor: '#2a1d1a', beard: '#2a1d1a', robe: '#a68f6a', sash: '#6b5236', seed: 15 },
    wife: { era: 'ancient', skin: '#b67a52', hair: 'wrap', hairColor: '#6b4a6e', band: '#4e3a5a', robe: '#8fae8b', sash: '#5e7d5a', seed: 31 },
    child: { era: 'ancient', skin: '#b67a52', hair: 'short', hairColor: '#2a1d1a', robe: '#d9c39a', sash: '#a9503a', seed: 33 },
    guard: { era: 'ancient', skin: '#a86c47', hair: 'wrap', hairColor: '#8e3b3b', band: '#3b2a22', robe: '#8e3b3b', sash: '#3b2a22', seed: 21 },
  };
  const PAL_LIGHT = { dir: -0.7, shade: 0.26, rim: 0.42, rimColor: 'rgba(255,226,160,0.5)' };

  // ---- scene helper ----
  function scene(id, build, opt = {}) {
    const r = range[id]; if (!r) return;
    S.addScene({ start: r.start, dur: r.end - r.start, fadeIn: opt.fadeIn === undefined ? 0.6 : opt.fadeIn, fadeOut: opt.fadeOut === undefined ? 0.6 : opt.fadeOut,
      build(root) {
        const L = d => ({ g: g(root), depth: d });
        const at = (bid, off = 0) => { const b = beats.find(x => x.id === bid); return b.start - r.start + off; };
        const sent = (bid, i, off = 0) => { const b = beats.find(x => x.id === bid); return b.sentences[i].start - r.start + off; };
        const D = r.end - r.start;
        const ctx = { L, at, sent, D, root };
        const upd = build(ctx);
        // scripture cards for this scene
        const cardLayer = g(root); const dim = el('rect', { x: -10, y: -10, width: S.W + 20, height: S.H + 20, fill: '#0b1022', opacity: 0 }, cardLayer);
        const cp = Object.assign({ x: 960, y: 540, w: 1120, size: 54 }, opt.card || {});
        const cards = cardTimes(id).map(ct => {
          const pos = Object.assign({}, cp, (opt.cardFor || {})[ct.c.ref] || {});
          return { ct, card: S.scriptureCard(cardLayer, Object.assign({ text: ct.c.text, pretty: PRETTY(ct.c.ref) }, pos)) };
        });
        return (u) => {
          S.LIGHT = opt.light || null;
          upd(u);
          let dimv = 0;
          for (const { ct, card } of cards) {
            const a = ct.t0 - r.start, b = ct.t1 - r.start;
            if (u >= a && u <= b) { card.update(u - a, b - a); dimv = Math.max(dimv, Math.min(inv(0, 0.5, u - a), 1 - inv(b - a - 0.5, b - a, u - a))); }
            else card.g.setAttribute('opacity', 0);
          }
          dim.setAttribute('opacity', (opt.dim === undefined ? 0.32 : opt.dim) * dimv);
        };
      } });
  }

  // =========================================================== 1. NIGHT
  scene('night', ({ L, at, sent, D }) => {
    const bg = L(0.35), mid = L(1), fg = L(1.25), ui = { g: g(L(0).g.parentNode) };
    const H = S.bedroom([bg.g, mid.g, fg.g]);
    const anna = S.person(mid.g, CAST.anna);
    // blanket in front of her legs
    const blanket = el('path', { d: 'M420,640 C560,600 760,600 900,630 L1290,640 L1290,800 L420,800Z', fill: '#7c8fb8', filter: 'url(#paperShadow)' }, mid.g);
    el('path', { d: 'M460,700 C640,680 900,690 1270,700', stroke: 'rgba(255,255,255,0.15)', 'stroke-width': 6, fill: 'none' }, mid.g);
    el('path', { d: 'M520,650 C600,700 640,760 620,800 M980,640 C1020,700 1100,740 1150,800', stroke: 'rgba(20,24,60,0.25)', 'stroke-width': 8, fill: 'none' }, mid.g);
    // phone in hand (glow lights her face from below)
    let phoneGlow, screen;
    anna.hold('R', pg => { phoneGlow = el('circle', { cx: 0, cy: -10, r: 170, fill: S.radGrad([[0, '#a8d4ff', 0.5], [1, '#a8d4ff', 0]]) }, pg); S.rect(pg, -16, -34, 32, 54, '#141828', { rx: 6 }); screen = S.rect(pg, -12, -30, 24, 46, '#cfe6ff', { rx: 3 }); });
    const faceGlow = el('ellipse', { cx: 0, cy: 0, rx: 70, ry: 60, fill: S.radGrad([[0, '#bfe0ff', 0.32], [1, '#bfe0ff', 0]]), style: 'mix-blend-mode:screen' }, mid.g);
    // thought bubble with mini replay
    const bub = S.bubble(fg.g, 0, 0, 520, 330);
    const mA = S.person(bub.inner, CAST.anna), mL = S.person(bub.inner, CAST.leah);
    const whisper = g(bub.inner);
    const listeners = [0, 1, 2].map(i => S.crowdFigure(whisper, 40 + i));
    const ripples = [0, 1, 2].map(i => el('circle', { r: 20, fill: 'none', stroke: '#c8643b', 'stroke-width': 4 }, whisper));
    const job = g(bub.inner);
    S.rect(job, -70, -40, 140, 90, '#b48a5a', { rx: 6 }); S.rect(job, -60, -30, 120, 10, '#8a6640');
    el('text', { x: 0, y: 30, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 800, 'font-size': 26, fill: '#fbf3e4', text: 'DESK' }, job);
    const title = S.title(ui.g, { text: 'Someone who never said sorry', x: 960, y: 930, size: 64, weight: 700 });
    const tA = at('b01'), tB = at('b02'), tC = at('b03');
    const s = (b, i, o = 0) => sent(b, i, o);
    // performance: expression and pose keyed to the narration, blended
    const EX = [[0, { ...S.EXPR.worried, lookY: 4, lookX: 1 }], [s('b01', 2), { ...S.EXPR.thinking, lookX: 5, lookY: -1 }], [s('b01', 3), { ...S.EXPR.sad, lookY: 3 }],
      [s('b01', 4), { ...S.EXPR.stern, lookX: 3 }], [s('b01', 4, 3.6), { ...S.EXPR.angry, lookX: 2 }], [s('b01', 4, 5.6), { ...S.EXPR.stern, mouth: 0.25, lidTilt: -3 }],
      [tB - 0.4, { ...S.EXPR.sad, lookY: 4 }], [s('b02', 1), { ...S.EXPR.hurt, lookY: 4 }], [s('b02', 2), { ...S.EXPR.tearful, lookY: 2, lookX: 2 }],
      [s('b02', 3), { ...S.EXPR.tearful, lookX: 6, lookY: -2 }], [tC, { ...S.EXPR.sad, lookX: 2, lookY: 1, tear: 0.6 }], [s('b03', 4), { ...S.EXPR.worried, lookX: 4, lookY: -2 }]];
    const PO = [[0, 'phone'], [s('b01', 4, 0.4), { ...S.POSE.phone, ls: 24, le: 40, lh: 'fist' }], [s('b01', 4, 6.2), 'phone'], [s('b02', 3), 'chest'], [s('b03', 4), { ...S.POSE.chest, tilt: 2 }]];
    const TURN = [[0, 0.25], [s('b01', 2), 0.45], [s('b01', 3), 0.2], [s('b02', 3), 0.55, 'inOut'], [tC, 0.4], [D, 0.5]];
    return (u) => {
      H.stars.update(u); H.beamMotes.update(u);
      const cam = kf(u, [[0, { x: 120, y: 20, z: 1.08 }], [tB - 1, { x: 40, y: -20, z: 1.25 }, 'inOut'], [s('b02', 3), { x: 20, y: -40, z: 1.32 }],
        [tC, { x: -110, y: -90, z: 1.6 }], [tC + 6, { x: -150, y: -95, z: 2.1 }], [D, { x: -158, y: -95, z: 2.3 }]]);
      S.camera([bg, mid, fg], cam);
      const sigh = Math.exp(-Math.pow((u - s('b01', 3, 1.2)) / 0.9, 2)) + Math.exp(-Math.pow((u - s('b02', 4, 0.4)) / 0.9, 2));
      const ex = S.exprAt(u, EX, 0.7);
      const muttering = u > s('b01', 4, 0.3) && u < s('b01', 4, 5.4);
      anna.update(u, { x: 720, y: 790, scale: 1.0, pose: S.poseAt(u, PO, 0.8), expr: ex, turn: kf(u, TURN), talk: muttering, leanAdd: -3 * sigh, nod: sigh * 0.8 + (u > s('b02', 4) && u < tC ? 0.8 : 0), breath: 1 + sigh * 3,
        light: { dir: 0.75, shade: 0.3, rim: 0.55, rimColor: 'rgba(185,205,255,0.6)' } });
      const glow = 0.8 + 0.2 * Math.sin(u * 3);
      phoneGlow.setAttribute('opacity', 0.6 * glow);
      screen.setAttribute('fill', muttering ? '#e9f3ff' : '#cfe6ff');
      faceGlow.setAttribute('transform', `translate(${735},${425})`); faceGlow.setAttribute('opacity', u < s('b02', 3) ? 0.9 : 0.35);
      // bubble timing: replay argument (b01), confidence spreading (b02)
      const bOn = Math.min(ramp(u, 2.0, 2.8, 'out'), 1 - ramp(u, tC - 0.8, tC, 'sine'));
      bub.g.setAttribute('transform', `translate(${1170},${300}) scale(${0.2 + 0.8 * bOn})`); bub.g.setAttribute('opacity', bOn);
      const phase2 = u > tB;
      const loop = (u * 0.8) % 2;
      mA.update(u, { x: -110, y: 130, scale: 0.42, pose: phase2 ? S.POSE.idle : (loop < 1 ? S.POSE.point : S.POSE.open), expr: phase2 ? S.EXPR.hurt : S.EXPR.angry, talk: !phase2 && u < tB - 0.5, turn: 0.5 });
      mL.update(u, { x: 110, y: 130, scale: 0.42, flip: true, pose: phase2 ? S.POSE.chest : S.POSE.shrug, expr: phase2 ? S.EXPR.smile : { ...S.EXPR.neutral, mouth: -0.1 }, talk: phase2, turn: 0.5 });
      mA.root.setAttribute('opacity', phase2 ? ramp(u, sent('b02', 2, 0), sent('b02', 2, 0.8)) : 1);
      whisper.setAttribute('opacity', phase2 ? 1 - ramp(u, sent('b02', 2, -0.3), sent('b02', 2, 0.3)) : 0);
      listeners.forEach((f, i) => f.setAttribute('transform', `translate(${170 + i * 55},${130}) scale(${0.42})`));
      ripples.forEach((c, i) => { const k = ((u * 0.7 + i / 3) % 1); set(c, { cx: 120, cy: 0, r: 20 + k * 140, opacity: phase2 ? (1 - k) * 0.6 : 0 }); });
      if (phase2) { mL.root.setAttribute('transform', mL.root.getAttribute('transform').replace(/translate\([^)]*\)/, 'translate(40,130)')); }
      job.setAttribute('opacity', ramp(u, sent('b02', 2, 0), sent('b02', 2, 0.6)) * (1 - ramp(u, tC - 1.2, tC - 0.6)));
      job.setAttribute('transform', `translate(-120,${60 + ramp(u, sent('b02', 2, 0.3), sent('b02', 2, 2.2), 'in') * 160}) rotate(${ramp(u, sent('b02', 2, 0.3), sent('b02', 2, 2.2)) * 18})`);
      title.update(u - (tC + 2.5), D - tC - 2.5);
    };
  });

  // =========================================================== 2. TITLE
  scene('title', ({ L, D }) => {
    const bg = L(0.2), mid = L(0.6), fg = L(1);
    S.sky(bg.g, [[0, '#1b2340'], [1, '#3a2f55']]);
    const st = S.stars(bg.g, 120, 21);
    S.hill(mid.g, { y: 900, amp: 50, color: '#2a3560', seed: 7 });
    const mtn = g(mid.g); S.coinMountain(mtn, 760, 420, 3);
    const pouch = S.pouch(fg.g, 1480, 950, 0.9);
    const t1 = S.title(fg.g, { text: 'How to Forgive', x: 960, y: 210, size: 120, weight: 800, color: '#fbf3e4' });
    const t2 = S.title(fg.g, { text: 'Someone Who Never Said Sorry', x: 960, y: 330, size: 76, weight: 600, color: '#f2c14e' });
    const t3 = S.title(fg.g, { text: 'MATTHEW 18 · THE PARABLE OF THE UNFORGIVING SERVANT', x: 960, y: 420, size: 26, weight: 700, font: 'Nunito', color: 'rgba(251,243,228,0.75)', spacing: 4, shadow: false });
    const fg2 = L(1.3); S.hill(fg2.g, { y: 1060, amp: 30, color: '#1b2340', seed: 9 });
    return (u) => {
      st.update(u);
      S.camera([bg, mid, fg, fg2], { x: kf(u, [[0, -40], [D, 40]]), y: kf(u, [[0, 30], [D, -10]]), z: kf(u, [[0, 1.08], [D, 1.0]]) });
      mtn.setAttribute('transform', `translate(600,${930 + (1 - ramp(u, 0.8, 4, 'out')) * 460}) scale(0.8)`);
      pouch.setAttribute('opacity', ramp(u, 3.5, 4.5));
      t1.update(u - 0.4, D); t2.update(u - 1.0, D); t3.update(u - 1.8, D);
    };
  });

  // =========================================================== 3. STONES (carrying it)
  scene('stones', ({ L, at, sent, D }) => {
    const bg = L(0.15), far = L(0.4), mid = L(1), fg = L(1.6);
    S.sky(bg.g, [[0, '#7c6d9a'], [0.6, '#e2a07a'], [1, '#f0c08c']]);
    S.sun(bg.g, 1500, 640, 70, '#ffdca0');
    const scroll1 = g(far.g), scroll2 = g(mid.g), scroll3 = g(fg.g);
    S.hill(scroll1, { y: 700, amp: 60, color: '#9b7f9c', seed: 3, w: 6000 });
    S.hill(scroll2, { y: 840, amp: 20, color: '#b98c6a', seed: 4, w: 6000 });
    el('rect', { x: -2000, y: 860, width: 9000, height: 40, fill: '#d9b48a' }, scroll2);
    // foreground grass hides legs (walk = bob + scroll)
    el('rect', { x: -2400, y: 905, width: 9000, height: 700, fill: '#4f6e4c' }, scroll3);
    for (let i = 0; i < 260; i++) el('path', { d: `M${-2000 + i * 34},925 q8,-${150 + (i * 37) % 90} ${16 + (i % 5) * 4},-${250 + (i * 53) % 110} q2,${100} ${12 + (i % 3) * 3},${250 + (i * 53) % 110}Z`, fill: ['#5e7d5a', '#4f6e4c', '#6f8f62'][i % 3] }, scroll3);
    const leahG = g(far.g); const leah = S.person(leahG, CAST.leah);
    const anna = S.person(mid.g, CAST.anna);
    const sack = g(mid.g); const sackBody = el('path', { d: '', fill: '#8a6a4a', filter: 'url(#paperShadow)' }, sack);
    const stones = []; for (let i = 0; i < 9; i++) stones.push(S.stone(mid.g, 0, 0, 26 + (i % 3) * 6, i + 1));
    const labels = ['what she said', 'the lost job', 'the silence', 'what I should have said', 'replay', 'replay'].map((t, i) => S.label(mid.g, { text: t, size: 28, bg: i > 3 ? '#e9dcc4' : '#fbf3e4' }));
    // arm the sack after anna so it sits over her back
    mid.g.insertBefore(sack, anna.root); stones.forEach(s => mid.g.insertBefore(s, anna.root)); labels.forEach(l => mid.g.appendChild(l.g));
    const tS = at('b05'), tL = at('b06');
    const drops = [sent('b05', 2, 0.2), sent('b05', 2, 1.6), sent('b05', 3, 0.3), sent('b05', 4, 0.3), sent('b05', 5, 0.3), sent('b05', 5, 1.4), sent('b05', 5, 2.4), sent('b05', 5, 3.2), sent('b05', 5, 3.9)];
    return (u) => {
      const walk = u * 120;
      scroll1.setAttribute('transform', `translate(${-walk * 0.3 % 2000},0)`);
      scroll2.setAttribute('transform', `translate(${-walk % 2000},0)`);
      scroll3.setAttribute('transform', `translate(${-(walk * 1.6) % 2000},0)`);
      const nIn = drops.filter(d => u > d + 0.6).length;
      const heavy = nIn / drops.length;
      const bob = Math.abs(Math.sin(u * 4.2)) * (10 - heavy * 5);
      const ax = 880, ay = 1000 + bob;
      anna.update(u, { x: ax, y: ay, scale: 1, pose: Object.assign({}, S.POSE.chest, { lean: 4 + heavy * 14, ls: -10, le: -120, rs: -10, re: -120 }), expr: heavy > 0.6 ? S.EXPR.hurt : S.EXPR.worried, turn: 0.4 });
      const sw = 90 + heavy * 150, sh = 110 + heavy * 170;
      const sx = ax - 70 - heavy * 70, sy = ay - 210 - heavy * 10;
      sackBody.setAttribute('d', `M${sx - sw / 2},${sy} C${sx - sw / 2 - 30},${sy - sh * 0.9} ${sx + sw / 2 + 30},${sy - sh * 0.9} ${sx + sw / 2},${sy} C${sx + sw / 2},${sy + 60} ${sx - sw / 2},${sy + 60} ${sx - sw / 2},${sy}Z`);
      stones.forEach((s, i) => {
        const d = drops[i]; const k = ease.in(inv(d, d + 0.6, u));
        const tx = sx + ((i * 37) % 60 - 30) * (sw / 140), ty = sy - sh * 0.55 + (i % 3) * 10;
        const fx = tx + 60, fy = sy - 520;
        set(s, { transform: `translate(${S.lerp(fx, tx, k)},${S.lerp(fy, ty, k)}) rotate(${(1 - k) * 90})`, opacity: u > d ? (k < 1 ? 1 : 0) : 0 });
      });
      labels.forEach((l, i) => { const d = drops[i] - 0.2; l.update(u - d, ax + 260 + (i % 2) * 40, 380 + i * 80 - (u - d) * 12, 2.4); if (u < d) l.g.setAttribute('opacity', 0); });
      // b06: Leah strolling light in the distance
      const lo = ramp(u, tL - 0.3, tL + 0.7);
      leahG.setAttribute('opacity', lo);
      leah.update(u, { x: 1750 - (u - tL) * 20, y: 860 + Math.abs(Math.sin(u * 4.6)) * 8, scale: 0.55, pose: S.POSE.relaxed, expr: S.EXPR.smile, flip: true });
      S.camera([bg, far, mid, fg], kf(u, [[0, { x: 0, y: 0, z: 1 }], [tL - 0.5, { x: 40, y: -30, z: 1.12 }], [tL + 1.5, { x: 220, y: -40, z: 1.0 }], [D, { x: 260, y: -40, z: 1.02 }]]));
    };
  });

  // =========================================================== 4. PETER
  scene('peter', ({ L, at, sent, D }) => {
    const bg = L(0.1), far = L(0.35), mid = L(0.7), near = L(1);
    const H = S.galilee([bg.g, far.g, mid.g, near.g], { seed: 4 });
    const jesus = S.person(near.g, CAST.jesus), peter = S.person(near.g, CAST.peter);
    const nums = g(near.g);
    const seven = el('text', { 'text-anchor': 'middle', 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 150, fill: '#fbf3e4', filter: 'url(#softShadow)', text: '7' }, nums);
    const seventy = el('text', { 'text-anchor': 'middle', 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 130, fill: '#f2c14e', filter: 'url(#softShadow)', text: '70 × 7' }, nums);
    const tallyG = g(near.g); const tallies = [];
    for (let i = 0; i < 70; i++) tallies.push(el('rect', { x: 1100 + (i % 14) * 44 + Math.floor((i % 14) / 5) * 20, y: 140 + Math.floor(i / 14) * 70, width: 9, height: 52, rx: 4, fill: '#fbf3e4', opacity: 0 }, tallyG));
    const strike = el('path', { d: 'M1060,120 L1760,520', stroke: '#c8643b', 'stroke-width': 16, 'stroke-linecap': 'round', 'stroke-dasharray': 820, 'stroke-dashoffset': 820 }, tallyG);
    const t7 = at('b07'), t8 = at('b08'), t9 = at('b09');
    const t70 = sent('b08', 2, 1.2);
    return (u) => {
      H.crowd && H.crowd.forEach(([f, x, y, s, ph]) => f.setAttribute('transform', `translate(${x},${y + Math.sin(u * 1.5 + ph) * 2}) scale(${s})`));
      S.camera([bg, far, mid, near], kf(u, [[0, { x: -120, y: 60, z: 1.05 }], [t8, { x: 0, y: 20, z: 1.15 }], [t9, { x: 60, y: -20, z: 1.08 }], [D, { x: 180, y: -40, z: 1.14 }]]));
      jesus.update(u, { x: 560, y: 1010, scale: 1.0, pose: u > t8 && u < t9 + 4 ? S.POSE.open : S.POSE.relaxed });
      const counting = u < t8;
      peter.update(u, { x: 920, y: 1010, scale: 1.0, flip: true, turn: 0.5, pose: counting ? S.POSE.count : (u < t9 ? S.POSE.shrug : S.POSE.chest), expr: counting ? S.EXPR.thinking : (u < t9 ? S.EXPR.surprised : S.EXPR.compassion), talk: u > t7 + 2 && u < t8 - 2 });
      // 7 then 70x7
      const s7 = ramp(u, sent('b07', 1, 1.5), sent('b07', 1, 2.3), 'back') * (1 - ramp(u, t70 - 0.4, t70));
      set(seven, { x: 1000, y: 380 - s7 * 20, opacity: s7 });
      const s70 = ramp(u, t70, t70 + 0.6, 'back') * (1 - ramp(u, t9 + 1.5, t9 + 2.2));
      set(seventy, { x: 1000, y: 360, opacity: s70, transform: `translate(1000,360) scale(${0.6 + 0.4 * s70}) translate(-1000,-360)` });
      // b09: tallies counting... then struck through ("if you're counting, you've missed it")
      const tc = sent('b09', 1, 0) - 1.5, ts = sent('b09', 2, 0);
      tallies.forEach((r, i) => r.setAttribute('opacity', (u > tc + i * 0.045 ? 0.9 : 0) * (1 - ramp(u, sent('b09', 3, 0), sent('b09', 3, 0.6)))));
      strike.setAttribute('stroke-dashoffset', 820 * (1 - ramp(u, ts, ts + 0.6, 'out')));
      strike.setAttribute('opacity', 1 - ramp(u, sent('b09', 3, 0), sent('b09', 3, 0.6)));
    };
  }, { card: { x: 1300, y: 330, w: 980, size: 46 }, dim: 0.18 });

  // =========================================================== 5. KING
  scene('king', ({ L, at, sent, D }) => {
    const bg = L(0.4), mid = L(1), fg = L(1.35);
    const H = S.palace([bg.g, mid.g, fg.g]);
    const king = S.person(mid.g, CAST.king);
    const guard = S.person(mid.g, CAST.guard), guard2 = S.person(mid.g, CAST.guard);
    const wife = S.person(mid.g, CAST.wife), child = S.person(mid.g, CAST.child);
    const s1 = S.person(mid.g, CAST.s1);
    const led = S.ledger(fg.g, 0, 0, 1.0, '10,000 talents');
    const t1 = sent('b10', 1), t2 = sent('b10', 2), t3 = sent('b10', 3);
    const KX = [[0, { ...S.EXPR.stern, lookY: 3, lookX: -1 }], [t1 + 1.5, { ...S.EXPR.stern, lookX: 3, lookY: 1 }], [t2, { ...S.EXPR.stern, lookX: 4, lookY: 3, lidTilt: -3 }], [t3, { ...S.EXPR.angry, lookX: 3, lookY: 2 }]];
    const KP = [[0, 'scroll'], [t1 + 1.5, { ...S.POSE.scroll, ls: -4, le: -50, rs: 8, re: 6, lh: 'hold' }], [t3, 'decree']];
    const SX = [[0, S.EXPR.worried], [t2, { ...S.EXPR.hurt, lookX: 3, lookY: -3 }], [t3 + 1.2, { ...S.EXPR.tearful, lookX: -5, lookY: 0 }]];
    return (u) => {
      H.flicker(u);
      S.camera([bg, mid, fg], kf(u, [[0, { x: -220, y: 40, z: 1.0 }], [t2, { x: -40, y: 0, z: 1.12 }], [t3, { x: 60, y: -30, z: 1.2 }], [D, { x: 160, y: -70, z: 1.32 }]]));
      king.update(u, { x: 1400, y: 820, scale: 1.0, flip: true, pose: S.poseAt(u, KP, 0.6), expr: S.exprAt(u, KX, 0.5), turn: 0.35, talk: u > t3 && u < t3 + 3.5, leanAdd: u > t3 ? -3 : 0, light: PAL_LIGHT });
      const walk = ramp(u, 0.3, t2 - 0.6, 'inOut');
      const step = (k, ph = 0) => Math.abs(Math.sin(u * 4.5 + ph)) * 7 * (k > 0 && k < 1 ? 1 : 0);
      guard.update(u, { x: 260 + walk * 520, y: 860 - step(walk), scale: 1.0, pose: S.POSE.idle, expr: S.EXPR.stern, turn: 0.4, light: PAL_LIGHT });
      const kneel = u > t2 + 0.3;
      s1.update(u, { x: 400 + walk * 580, y: 870 - (kneel ? 0 : step(walk, 1)), scale: 1.0, kneel, pose: kneel ? (u > t3 + 1.2 ? S.POSE.plead : S.POSE.beg) : S.POSE.relaxed, expr: S.exprAt(u, SX, 0.6),
        turn: u > t3 + 1.2 ? -0.4 : 0.45, flip: u > t3 + 1.2, talk: kneel && u < t3, light: PAL_LIGHT });
      // family is brought in when the sale is ordered
      const fam = ramp(u, t3 + 0.4, t3 + 3.4, 'out');
      wife.update(u, { x: -120 + fam * 520, y: 875 - step(fam), scale: 0.92, pose: fam >= 1 ? S.POSE.cover : S.POSE.carry, expr: fam >= 1 ? S.EXPR.tearful : S.EXPR.worried, turn: 0.4, opacity: ramp(u, t3 + 0.4, t3 + 1), light: PAL_LIGHT });
      child.update(u, { x: -40 + fam * 520, y: 880 - step(fam, 2), scale: 0.6, pose: S.POSE.reach, expr: S.EXPR.worried, turn: 0.5, opacity: ramp(u, t3 + 0.4, t3 + 1), light: PAL_LIGHT });
      guard2.update(u, { x: -260 + fam * 480, y: 860 - step(fam, 1), scale: 1.0, pose: S.POSE.point, expr: S.EXPR.stern, turn: 0.4, opacity: ramp(u, t3 + 0.4, t3 + 1), light: PAL_LIGHT });
      const lo = ramp(u, sent('b10', 1, -0.6), sent('b10', 1, 0.3), 'back');
      led.g.setAttribute('transform', `translate(${1180},${380 + (1 - lo) * 60}) scale(${0.85 * lo + 0.001}) rotate(-4)`);
      led.g.setAttribute('opacity', lo);
    };
  }, { card: { x: 960, y: 150, w: 900, size: 44 }, dim: 0, light: PAL_LIGHT });

  // =========================================================== 6. MATH
  scene('math', ({ L, at, sent, D }) => {
    const bg = L(0), mid = L(1);
    S.rect(bg.g, -200, -200, 2400, 1500, '#f4e8d0');
    el('rect', { x: -200, y: -200, width: 2400, height: 1500, fill: 'url(#grainPat)', opacity: 0.08 }, bg.g);
    const lineTxt = (y, a, b, c) => {
      const gg = g(mid.g);
      const tA = el('text', { x: 600, y, 'text-anchor': 'end', 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 64, fill: '#2a2438', text: a }, gg);
      const eq = el('text', { x: 670, y, 'text-anchor': 'middle', 'font-family': 'Fraunces', 'font-weight': 400, 'font-size': 72, fill: '#c8643b', text: '≈' }, gg);
      const tB = el('text', { x: 740, y, 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 68, fill: '#a9503a', text: b }, gg);
      const sub = el('text', { x: 740, y: y + 46, 'font-family': 'Nunito', 'font-weight': 700, 'font-size': 28, fill: 'rgba(42,36,56,0.6)', text: c }, gg);
      return { g: gg, tB };
    };
    const l1 = lineTxt(220, '1 talent', '6,000 denarii', 'a unit of weight, not a coin');
    const l2 = lineTxt(400, '1 denarius', '1 day’s wage', 'for a laborer (Matthew 20:2)');
    const l3 = lineTxt(580, '10,000 talents', '60,000,000', 'days of wages');
    const l4 = lineTxt(800, 'working daily', '164,000+ years', 'to earn it');
    const big = g(mid.g); const mtn = g(big); S.coinMountain(mtn, 620, 520, 5);
    // scale storytelling: one laborer at the foot of the debt, warm pool of light behind the pile
    const glow = el('ellipse', { cx: 1590, cy: 700, rx: 520, ry: 420, fill: '#ffd27a', opacity: 0, filter: 'url(#blur6)' }, bg.g);
    const wg = g(mid.g); const worker = S.person(wg, CAST.s1);
    const lab = S.label(mid.g, { text: 'unpayable', size: 40, bg: '#c8643b', fg: '#fbf3e4' });
    const c1 = at('b11') + 0.6, c2 = sent('b11', 2, 0), c3 = at('b12'), c4 = sent('b12', 1, 0), c5 = sent('b12', 3, 0);
    const counter = l3.tB, yrs = l4.tB;
    return (u) => {
      S.camera([bg, mid], kf(u, [[0, { x: -60, y: -60, z: 1.15 }], [c3, { x: 0, y: 0, z: 1.0 }], [c5, { x: 0, y: 20, z: 1.0 }], [D, { x: 0, y: 20, z: 1.0 }]]));
      [[l1, c1], [l2, c2], [l3, c3], [l4, c4]].forEach(([l, t]) => { const a = ramp(u, t, t + 0.7, 'out'); l.g.setAttribute('opacity', a); l.g.setAttribute('transform', `translate(${(1 - a) * -40},0)`); });
      const n = Math.round(60000000 * ease.out(inv(c3 + 0.3, c3 + 2.6, u)));
      counter.textContent = n.toLocaleString('en-US');
      const y = Math.round(164000 * ease.out(inv(c4 + 0.3, c4 + 2.2, u)));
      yrs.textContent = (y >= 164000 ? '164,000+' : y.toLocaleString('en-US')) + ' years';
      const m = ramp(u, c3, c5, 'out');
      mtn.setAttribute('transform', `translate(1590,${1100 - m * 220}) scale(${0.3 + 0.65 * m})`);
      glow.setAttribute('opacity', 0.45 * m);
      const wIn = ramp(u, c3 - 0.5, c3 + 1.5, 'out'), look = ramp(u, c4, c4 + 1.5);
      worker.update(u, { x: 1230 + wIn * 120, y: 905, scale: 0.34, pose: look > 0.5 ? S.POSE.cover : S.POSE.idle, turn: 0.6 - look * 0.2,
        expr: look > 0.3 ? { ...S.EXPR.hurt, lookX: 4, lookY: -6 } : { ...S.EXPR.worried, lookX: 5, lookY: -4 } });
      wg.setAttribute('opacity', wIn);
      lab.update(u - c5, 1590, 470, 99); if (u < c5) lab.g.setAttribute('opacity', 0);
    };
  }, { card: { x: 1400, y: 880, w: 760, size: 40 }, cardFor: {}, dim: 0 });

  // =========================================================== 7. RELEASE
  scene('release', ({ L, at, sent, D }) => {
    const bg = L(0.4), mid = L(1), fg = L(1.3);
    const H = S.palace([bg.g, mid.g, fg.g]);
    const rays = S.rays(fg.g, 1200, -200, { n: 9, len: 1500, spread: 60, op: 0.0 });
    const king = S.person(mid.g, CAST.king), s1 = S.person(mid.g, CAST.s1);
    const left = S.ledger(fg.g, 0, 0, 1, '10,000'), right = S.ledger(fg.g, 0, 0, 1, 'talents');
    const clipL = el('clipPath', { id: 'clipLeftLedger' }, S.defs); el('rect', { x: -200, y: -260, width: 200, height: 520 }, clipL);
    const clipR = el('clipPath', { id: 'clipRightLedger' }, S.defs); el('rect', { x: 0, y: -260, width: 200, height: 520 }, clipR);
    left.g.setAttribute('clip-path', 'url(#clipLeftLedger)'); right.g.setAttribute('clip-path', 'url(#clipRightLedger)');
    const leftW = g(fg.g), rightW = g(fg.g); leftW.appendChild(left.g); rightW.appendChild(right.g);
    left.text.textContent = '10,000 talents'; right.text.textContent = '10,000 talents';
    const bits = []; const rr = S.rand(77); for (let i = 0; i < 26; i++) bits.push([el('rect', { width: 14 + rr() * 16, height: 10 + rr() * 10, fill: '#f3e3bf' }, fg.g), rr(), rr()]);
    const tTear = sent('b13', 3, 1.0), tFree = at('b14'), tWalk = sent('b14', 2);
    const tImp = sent('b13', 1), tPlan = sent('b13', 2), tComp = sent('b13', 3);
    const KX = [[0, { ...S.EXPR.stern, lookX: 4, lookY: 4 }], [tImp, { ...S.EXPR.stern, browA: -6, lidTilt: -2, lookX: 4, lookY: 4 }], [tPlan, { ...S.EXPR.thinking, lookX: 4, lookY: 4 }],
      [tComp, { ...S.EXPR.compassion, lookX: 4, lookY: 4 }], [tFree, { ...S.EXPR.smile, lookX: 4, lookY: 3 }]];
    const KP = [[0, 'scroll'], [tComp, { ...S.POSE.offer, ls: 10, le: -30, rs: 10, re: -30 }], [tTear, 'open'], [tFree + 1, 'relaxed']];
    const SX = [[0, { ...S.EXPR.tearful, lookX: 4, lookY: -4 }], [tImp, { ...S.EXPR.hurt, lookX: 4, lookY: -4 }], [tTear, { ...S.EXPR.surprised, lookX: 4, lookY: -5 }],
      [tFree, { ...S.EXPR.joy, lookX: 4, lookY: -3, tear: 0.5 }], [tWalk, { ...S.EXPR.joy }]];
    return (u) => {
      H.flicker(u);
      S.camera([bg, mid, fg], kf(u, [[0, { x: 20, y: -10, z: 1.25 }], [tComp, { x: 160, y: -40, z: 1.35 }], [tTear, { x: 120, y: -20, z: 1.2 }], [tFree, { x: 0, y: 0, z: 1.05 }], [D, { x: -80, y: 20, z: 1.0 }]]));
      const torn = ramp(u, tTear, tTear + 1.6, 'out');
      const kStep = ramp(u, tComp + 0.5, tComp + 2.5, 'inOut');
      king.update(u, { x: 1400 - kStep * 110, y: 820 + kStep * 30, scale: 1, flip: true, pose: S.poseAt(u, KP, 0.8), expr: S.exprAt(u, KX, 0.9), turn: 0.35, nod: u > tComp && u < tComp + 2 ? 0.6 : 0, light: PAL_LIGHT });
      const up = ramp(u, tFree + 0.2, tFree + 1.2);
      const out = ramp(u, tWalk, D, 'in');
      s1.update(u, { x: 990 - out * 900, y: 870 - (out > 0 ? Math.abs(Math.sin(u * 5)) * 8 : 0), scale: 1, kneel: up < 0.5, pose: u < tFree ? S.POSE.plead : (u < tWalk ? S.POSE.open : S.POSE.wave),
        expr: S.exprAt(u, SX, 0.6), talk: u < tImp - 0.3, turn: u > tWalk ? -0.6 : 0.45, flip: u > tWalk, leanAdd: u < tFree ? Math.sin(u * 1.3) * 2 : 0, light: PAL_LIGHT });
      const lx = 1120, ly = 300;
      const fadeL = 1 - ramp(u, tTear + 0.8, tTear + 1.8); leftW.setAttribute('opacity', fadeL); rightW.setAttribute('opacity', fadeL);
      leftW.setAttribute('transform', `translate(${lx - torn * 300},${ly - torn * 60}) rotate(${-4 - torn * 28}) scale(${0.85 * (1 - ramp(u, tFree, tFree + 1.4) * 0.999)})`);
      rightW.setAttribute('transform', `translate(${lx + torn * 300},${ly - torn * 40}) rotate(${-4 + torn * 34}) scale(${0.85 * (1 - ramp(u, tFree, tFree + 1.4) * 0.999)})`);
      bits.forEach(([b, a, c], i) => { const k = inv(tTear + 0.2, tTear + 5, u); set(b, { x: lx + (a - 0.5) * 600 * k, y: ly - k * (300 + c * 500) + Math.sin(u * 3 + i) * 20, opacity: k > 0 ? (1 - k) : 0, transform: `rotate(${k * 200 * (a - 0.5)},${lx},${ly})` }); });
      rays.update(u); rays.g.querySelectorAll('path').forEach(p => p.setAttribute('opacity', torn));
    };
  }, { card: { x: 640, y: 210, w: 1000, size: 44 }, dim: 0.12, light: PAL_LIGHT });

  // =========================================================== 8. CHOKE (the small debt)
  scene('choke', ({ L, at, sent, D }) => {
    const bg = L(0.3), mid = L(1), fg = L(1.4);
    S.sky(bg.g, [[0, '#5b5a86'], [0.6, '#d88d6b'], [1, '#f2b483']]);
    S.sun(bg.g, -80, 520, 110, '#ffd9a0');
    // street: houses with doors, awnings, lit windows, hanging cloth
    const ar = S.rand(55);
    for (let i = -3; i < 10; i++) {
      const x = i * 300, top = 300 - (i % 3) * 60, c = ['#b98c6a', '#a9774f', '#c9a275'][(i + 9) % 3];
      S.rect(bg.g, x, top, 260, 800, c); S.rect(bg.g, x + 90, 520, 70, 110, '#5a392b', { rx: 30 });
      S.rect(bg.g, x + 30, top + 60, 44, 44, ar() < 0.5 ? '#ffcf73' : '#5a392b', { rx: 6, opacity: 0.9 });
      const aw = ['#a9503a', '#5e7d5a', '#d9a93a', '#6b4a6e'][Math.floor(ar() * 4)];
      el('path', { d: `M${x + 60},${top + 200} L${x + 200},${top + 200} L${x + 220},${top + 250} L${x + 40},${top + 250}Z`, fill: aw, filter: 'url(#softShadow)' }, bg.g);
      for (let k = 0; k < 5; k++) S.rect(bg.g, x + 44 + k * 36, top + 250, 18, 10, aw, { rx: 5 });
    }
    el('path', { d: 'M-600,330 C200,420 1200,380 2600,320', stroke: '#5b3a2e', 'stroke-width': 3, fill: 'none' }, bg.g);
    for (let k = 0; k < 9; k++) el('path', { d: `M${-300 + k * 320},${380 + Math.sin(k) * 10} l30,60 l30,-60Z`, fill: ['#c8643b', '#8fae8b', '#e9a46a'][k % 3] }, bg.g);
    S.rect(mid.g, -800, 880, 3600, 500, '#8c6a4c');
    for (let i = 0; i < 18; i++) S.rect(mid.g, -800 + i * 200, 900 + (i % 2) * 40, 120, 6, 'rgba(60,30,20,0.18)', { rx: 3 });
    const pots = g(mid.g); [[160, 0.9], [1720, 1.1], [1820, 0.8]].forEach(([x, k]) => { const p = g(pots, { transform: `translate(${x},880) scale(${k})` }); el('path', { d: 'M-40,0 C-60,-60 -40,-110 0,-112 C40,-110 60,-60 40,0Z', fill: '#a9573a', filter: 'url(#softShadow)' }, p); S.rect(p, -22, -126, 44, 18, '#8e4a30', { rx: 6 }); });
    const s1 = S.person(mid.g, CAST.s1), s2 = S.person(mid.g, CAST.s2);
    const pouch = S.pouch(mid.g, 0, 0, 0.8); const pl = S.label(mid.g, { text: '100 denarii', size: 34 });
    // foreground silhouettes for depth
    el('path', { d: 'M-200,1200 L-200,250 C-120,200 -40,240 20,300 L40,1200Z', fill: '#2a1d24', opacity: 0.85, filter: 'url(#blur6)' }, fg.g);
    const bars = g(fg.g); for (let i = 0; i < 9; i++) S.rect(bars, 1050 + i * 70, -100, 22, 1300, '#2a2438', { rx: 10 });
    S.rect(bars, 1020, 220, 640, 24, '#2a2438', { rx: 10 });
    const LT = { dir: -0.85, shade: 0.3, rim: 0.55, rimColor: 'rgba(255,200,140,0.6)' };
    const tSpot = sent('b15', 0, 2.2), tGrab = sent('b15', 3, 0.5), tBeg = at('b16'), tRefuse = sent('b16', 2), tJail = sent('b16', 2, 0.6);
    const AX = [[0, { ...S.EXPR.joy, lookX: 3 }], [tSpot, { ...S.EXPR.surprised, lookX: 5 }], [tSpot + 1.4, { ...S.EXPR.thinking, lookX: 5 }], [sent('b15', 2), { ...S.EXPR.stern, lookX: 5 }],
      [tGrab - 0.6, { ...S.EXPR.angry, lookX: 5 }], [tRefuse, { ...S.EXPR.angry, lookX: 4, lookY: 4 }]];
    const AP = [[0, 'relaxed'], [tSpot, 'idle'], [sent('b15', 2), 'fists'], [tGrab, 'grab'], [tBeg + 1, { ...S.POSE.fists, ls: 6, le: 14 }], [tRefuse, 'decree']];
    const BX = [[0, { ...S.EXPR.neutral, lookX: -2 }], [tSpot, { ...S.EXPR.smile, lookX: 4 }], [sent('b15', 2), { ...S.EXPR.worried, lookX: 4 }], [tGrab, { ...S.EXPR.surprised, lookX: 4, lookY: -2 }],
      [tBeg + 0.5, { ...S.EXPR.tearful, lookX: 4, lookY: -4 }]];
    return (u) => {
      S.camera([bg, mid, fg], kf(u, [[0, { x: -300, y: 0, z: 1.0 }], [tSpot, { x: -120, y: -20, z: 1.08 }], [tGrab - 0.4, { x: 40, y: -60, z: 1.22 }], [tGrab + 0.2, { x: 60, y: -70, z: 1.3 }, 'out'], [tBeg, { x: 80, y: -20, z: 1.12 }], [D, { x: 180, y: -30, z: 1.18 }]]));
      const appr = ramp(u, 0.5, tSpot, 'inOut');
      const lunge = ramp(u, tGrab - 0.4, tGrab + 0.2, 'out');
      s1.update(u, { x: 300 + appr * 400 + ramp(u, sent('b15', 2, 1), tGrab - 0.4) * 120 + lunge * 170, y: 900 - (appr > 0 && appr < 1 ? Math.abs(Math.sin(u * 5)) * 8 : 0), scale: 1, pose: S.poseAt(u, AP, 0.35), expr: S.exprAt(u, AX, 0.5),
        talk: (u > tGrab && u < tGrab + 2.4) || (u > tRefuse && u < tRefuse + 1.6), turn: 0.5, leanAdd: lunge * 10, light: LT });
      const kneel = u > tBeg + 0.5;
      const recoil = ramp(u, tGrab, tGrab + 0.4, 'out') * (1 - ramp(u, tBeg, tBeg + 0.5));
      s2.update(u, { x: 1260 + recoil * 20, y: 900, scale: 1, flip: true, kneel, pose: kneel ? S.POSE.plead : (u > tGrab ? S.POSE.beg : S.POSE.idle), expr: S.exprAt(u, BX, 0.4), talk: kneel && u < tBeg + 3.4, turn: 0.35, leanAdd: -recoil * 12, light: LT });
      const inJail = ramp(u, tJail, tJail + 1.2, 'out');
      pouch.setAttribute('transform', `translate(1340,${880}) scale(0.7)`); pouch.setAttribute('opacity', ramp(u, sent('b15', 0, 2), sent('b15', 0, 3)));
      pl.update(u - sent('b15', 0, 2.5), 1340, 740, sent('b15', 3, 0) - sent('b15', 0, 2.5)); if (u < sent('b15', 0, 2.5)) pl.g.setAttribute('opacity', 0);
      bars.setAttribute('transform', `translate(0,${-1300 + inJail * 1300})`);
    };
  }, { card: { x: 700, y: 180, w: 1050, size: 44 }, dim: 0.1 });

  // =========================================================== 9. CONTRAST
  scene('contrast', ({ L, at, sent, D }) => {
    const bg = L(0.2), mid = L(1);
    S.sky(bg.g, [[0, '#1f2a44'], [1, '#3a3f6a']]);
    const st = S.stars(bg.g, 60, 33);
    S.rect(mid.g, -600, 900, 3200, 400, '#2a3560');
    const mtnG = g(mid.g); S.coinMountain(mtnG, 900, 640, 12);
    const pouch = S.pouch(mid.g, 1500, 900, 0.7);
    const lA = S.label(mid.g, { text: '10,000 talents · forgiven', size: 36, bg: '#f2c14e', fg: '#2a2438' });
    const lB = S.label(mid.g, { text: '100 denarii · demanded', size: 36, bg: '#fbf3e4', fg: '#2a2438' });
    const beam = el('path', { d: 'M0,0 L700,0', stroke: '#c9a275', 'stroke-width': 14, 'stroke-linecap': 'round' }, mid.g);
    const real = S.title(mid.g, { text: 'The debt was real. The story is about scale.', x: 960, y: 140, size: 54, weight: 700 });
    const t17 = at('b17'), t18 = at('b18'), t19 = at('b19'), tScale = sent('b18', 4, 0);
    return (u) => {
      st.update(u);
      S.camera([bg, mid], kf(u, [[0, { x: 0, y: 0, z: 1.05 }], [t18, { x: 0, y: 0, z: 1.0 }], [tScale, { x: 0, y: 40, z: 0.95 }], [t19, { x: -200, y: 60, z: 1.15 }], [D, { x: -260, y: 60, z: 1.22 }]]));
      mtnG.setAttribute('transform', `translate(560,900) scale(${0.9 + 0.1 * Math.sin(u * 0.3)})`);
      lA.update(u - 0.6, 560, 250, 99); lB.update(u - 1.2, 1500, 700, t19 - 1.2);
      real.update(u - tScale, sent('b18', 6, 1) - tScale);
      beam.setAttribute('opacity', 0);
      pouch.setAttribute('opacity', 1);
    };
  }, { card: { x: 960, y: 520, w: 1200, size: 52 }, dim: 0.45 });

  // =========================================================== 10. NOT-LIST
  scene('notlist', ({ L, at, sent, D }) => {
    const bg = L(0), mid = L(1);
    S.rect(bg.g, -300, -300, 2600, 1700, '#efe0c4');
    el('rect', { x: -300, y: -300, width: 2600, height: 1700, fill: 'url(#grainPat)', opacity: 0.1 }, bg.g);
    const head = S.title(mid.g, { text: 'Forgiveness is not…', x: 960, y: 140, size: 72, color: '#2a2438', shadow: false });
    const items = [
      ['Pretending it didn’t hurt', 'mask', sent('b20', 2, 0)],
      ['Saying it was okay', 'check', at('b21')],
      ['Trusting again, or staying where you’re not safe', 'door', sent('b21', 1, 0)],
      ['Forgetting', 'eraser', sent('b21', 2, 0)],
    ];
    const tiles = items.map(([txt, icon, t], i) => {
      const gg = g(mid.g); const x = 240 + (i % 2) * 740, y = 300 + Math.floor(i / 2) * 290;
      S.rect(gg, 0, 0, 680, 240, '#fbf5e8', { rx: 18, filter: 'url(#paperShadow)' });
      const ic = g(gg, { transform: 'translate(110,120)' });
      if (icon === 'mask') { el('path', { d: 'M-60,-30 C-60,-60 60,-60 60,-30 C60,30 30,60 0,60 C-30,60 -60,30 -60,-30Z', fill: '#e9a46a' }, ic); el('ellipse', { cx: -24, cy: -10, rx: 14, ry: 9, fill: '#2a2438' }, ic); el('ellipse', { cx: 24, cy: -10, rx: 14, ry: 9, fill: '#2a2438' }, ic); el('path', { d: 'M-22,26 Q0,40 22,26', stroke: '#2a2438', 'stroke-width': 6, fill: 'none', 'stroke-linecap': 'round' }, ic); }
      if (icon === 'check') { el('circle', { r: 60, fill: '#8fae8b' }, ic); el('path', { d: 'M-28,0 L-6,24 L30,-22', stroke: '#fff', 'stroke-width': 14, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, ic); }
      if (icon === 'door') { S.rect(ic, -45, -70, 90, 140, '#a9503a', { rx: 8 }); el('circle', { cx: 25, cy: 0, r: 8, fill: '#f2c14e' }, ic); S.rect(ic, -58, -78, 116, 10, '#5a392b'); }
      if (icon === 'eraser') { el('path', { d: 'M-60,20 L0,-50 L60,0 L10,60 L-30,60Z', fill: '#e58f86' }, ic); el('path', { d: 'M-60,20 L-20,-26 L26,14 L-10,60 L-30,60Z', fill: '#fbf3e4' }, ic); }
      const lines = S.wrapPx(txt, '800 40px Nunito', 440);
      lines.forEach((ln, j) => el('text', { x: 210, y: 120 + (j - (lines.length - 1) / 2) * 50 + 14, 'font-family': 'Nunito', 'font-weight': 800, 'font-size': 40, fill: '#2a2438', text: ln }, gg));
      const no = el('path', { d: 'M40,40 L180,200 M180,40 L40,200', stroke: '#c8643b', 'stroke-width': 14, 'stroke-linecap': 'round', 'stroke-dasharray': 440, 'stroke-dashoffset': 440, opacity: 0.9 }, gg);
      return { gg, x, y, t, no };
    });
    const fin = S.title(mid.g, { text: 'A decision about the debt — not a memory wipe.', x: 960, y: 950, size: 52, color: '#a9503a', shadow: false, weight: 700 });
    const tFin = sent('b21', beats.find(b => b.id === 'b21').sentences.length - 1, 0);
    return (u) => {
      S.camera([bg, mid], { x: kf(u, [[0, -20], [D, 20]]), y: kf(u, [[0, -20], [D, 30]]), z: kf(u, [[0, 1.06], [D, 1.0]]) });
      head.update(u - 0.3, D);
      tiles.forEach(({ gg, x, y, t, no }) => { const a = ramp(u, t - 0.3, t + 0.4, 'back'); gg.setAttribute('transform', `translate(${x},${y + (1 - a) * 40}) `); gg.setAttribute('opacity', clamp(a)); no.setAttribute('stroke-dashoffset', 440 * (1 - ramp(u, t + 1.2, t + 1.8, 'out'))); });
      fin.update(u - tFin, D);
    };
  });

  // =========================================================== 11. HANDOVER (Romans 12)
  scene('handover', ({ L, at, sent, D }) => {
    const bg = L(0.2), mid = L(0.6), near = L(1), fg = L(1.3);
    S.sky(bg.g, [[0, '#2c3a6a'], [0.5, '#8a6f9a'], [1, '#f2b483']]);
    const rays = S.rays(bg.g, 1300, -120, { n: 9, len: 1500, spread: 70, op: 0.2 });
    S.hill(mid.g, { y: 820, amp: 50, color: '#6f6a8e', seed: 14 });
    S.hill(near.g, { y: 930, amp: 30, color: '#4f5a7a', seed: 15 });
    const anna = S.person(near.g, CAST.anna);
    const paper = g(near.g); S.rect(paper, -40, -50, 80, 100, '#f3e3bf', { rx: 4, filter: 'url(#softShadow)' }); for (let i = 0; i < 4; i++) S.rect(paper, -28, -30 + i * 18, 56, 5, '#b49b74');
    const motes = S.motes(fg.g, 34, 4, '#fff1c2');
    const phr = [['Revenge belongs to God', sent('b23', 1, 0)], ['Truth and protection still matter', sent('b23', 2, 0)], ['Overcome evil with good', sent('b23', 3, 0)]].map(([t, tt], i) => [S.label(fg.g, { text: t, size: 34 }), tt, i]);
    const tLift = sent('b23', 4, 0);
    return (u) => {
      rays.update(u); motes.update(u);
      S.camera([bg, mid, near, fg], kf(u, [[0, { x: -60, y: 40, z: 1.1 }], [tLift, { x: 0, y: 0, z: 1.0 }], [D, { x: 100, y: -120, z: 1.05 }]]));
      anna.update(u, { x: 700, y: 960, scale: 1, pose: u < tLift ? S.POSE.offer : S.POSE.open, expr: u < tLift ? S.EXPR.sad : S.EXPR.relieved, turn: 0.4, lookY: -4 });
      const k = ease.inOut(inv(tLift + 0.4, D - 0.5, u));
      paper.setAttribute('transform', `translate(${S.lerp(770, 1300, k)},${S.lerp(735, 80, k) + Math.sin(u * 2) * 6 * (k > 0 ? 1 : 0)}) rotate(${Math.sin(u * 1.4) * 8 * k}) scale(${1 - 0.6 * k})`);
      paper.setAttribute('opacity', 1 - ramp(u, D - 2.5, D - 0.5));
      phr.forEach(([l, tt, i]) => { l.update(u - tt, 1320, 340 + i * 120, tLift + 2 - tt); if (u < tt) l.g.setAttribute('opacity', 0); });
    };
  }, { card: { x: 960, y: 210, w: 1200, size: 48 } });

  // =========================================================== 12. CROSS / no-apology / bridge
  scene('cross', ({ L, at, sent, D }) => {
    const bg = L(0.15), far = L(0.45), mid = L(1);
    S.sky(bg.g, [[0, '#3a2f55'], [0.55, '#c0646a'], [1, '#f2a66e']]);
    S.sun(bg.g, 960, 640, 120, '#ffd59a');
    const crossG = g(far.g);
    S.hill(crossG, { y: 700, amp: 30, color: '#3b2a3e', seed: 22, waves: 1 });
    [[820, 0.7], [960, 1], [1100, 0.7]].forEach(([x, s]) => { const c = g(crossG, { transform: `translate(${x},${640}) scale(${s})` }); S.rect(c, -7, -150, 14, 170, '#2a1d2a'); S.rect(c, -50, -120, 100, 12, '#2a1d2a'); });
    // bridge scene (b26)
    const br = g(mid.g);
    S.rect(br, -600, 900, 3200, 400, '#4f5a7a');
    el('path', { d: 'M760,920 C840,980 1080,980 1160,920 L1160,1200 L760,1200Z', fill: '#5d8fb0' }, br);
    const anna = S.person(br, CAST.anna), leah = S.person(br, CAST.leah);
    const planksA = [], planksB = [];
    for (let i = 0; i < 5; i++) planksA.push(S.rect(br, 700 + i * 52, 880 - Math.sin((i + 0.5) / 10 * Math.PI) * 60, 48, 22, '#b48a5a', { rx: 4 }));
    for (let i = 0; i < 5; i++) planksB.push(S.rect(br, 960 + i * 52, 880 - Math.sin((i + 5.5) / 10 * Math.PI) * 60, 48, 22, '#8a7a6a', { rx: 4, opacity: 0.35, 'stroke-dasharray': '6 6', stroke: '#fbf3e4', 'stroke-width': 2 }));
    const lbA = S.label(br, { text: 'release · your part', size: 30 }), lbB = S.label(br, { text: 'reconciliation · takes two', size: 30, bg: '#e9dcc4' });
    const t26 = at('b26'), tBridge = sent('b26', 3, 0);
    return (u) => {
      const bOn = ramp(u, tBridge - 1, tBridge + 0.2);
      crossG.setAttribute('opacity', 1 - bOn * 0.85);
      br.setAttribute('opacity', bOn);
      S.camera([bg, far, mid], kf(u, [[0, { x: 0, y: 60, z: 1.2 }], [t26, { x: 0, y: 0, z: 1.0 }], [tBridge, { x: 0, y: 40, z: 1.0 }], [D, { x: 0, y: 60, z: 1.1 }]]));
      anna.update(u, { x: 560, y: 930, scale: 0.7, pose: S.POSE.relaxed, expr: S.EXPR.compassion, turn: 0.5 });
      leah.update(u, { x: 1380, y: 930, scale: 0.7, flip: true, pose: S.POSE.idle, expr: S.EXPR.neutral, turn: 0.5 });
      planksA.forEach((p, i) => p.setAttribute('opacity', ramp(u, tBridge + 1 + i * 0.5, tBridge + 1.4 + i * 0.5)));
      lbA.update(u - (tBridge + 2), 760, 760, 99); lbB.update(u - (tBridge + 4.2), 1200, 760, 99);
      if (u < tBridge + 2) lbA.g.setAttribute('opacity', 0); if (u < tBridge + 4.2) lbB.g.setAttribute('opacity', 0);
    };
  }, { card: { x: 960, y: 320, w: 1200, size: 50 }, dim: 0.2 });

  // =========================================================== 13. STEPS INTRO
  scene('steps', ({ L, D }) => {
    const bg = L(0), mid = L(1);
    S.rect(bg.g, -300, -300, 2600, 1700, '#f4e8d0');
    const t = S.title(mid.g, { text: 'Four handles to hold onto', x: 960, y: 330, size: 80, color: '#2a2438', shadow: false });
    const names = ['Name the debt', 'Hand it over', 'Pray for them', 'Expect to do it again'];
    const chips = names.map((n, i) => { const gg = g(mid.g); el('circle', { cx: 0, cy: 0, r: 70, fill: ['#c8643b', '#e9a46a', '#8fae8b', '#5d8fb0'][i], filter: 'url(#paperShadow)' }, gg); el('text', { x: 0, y: 26, 'text-anchor': 'middle', 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 76, fill: '#fbf3e4', text: String(i + 1) }, gg); el('text', { x: 0, y: 140, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 800, 'font-size': 32, fill: '#2a2438', text: n }, gg); return gg; });
    return (u) => {
      S.camera([bg, mid], { x: 0, y: 0, z: kf(u, [[0, 1.04], [D, 1.0]]) });
      t.update(u - 0.2, D);
      chips.forEach((c, i) => { const a = ramp(u, 1.2 + i * 0.5, 1.7 + i * 0.5, 'back'); c.setAttribute('transform', `translate(${390 + i * 380},${620}) scale(${Math.max(0.001, a)})`); });
    };
  });

  // helper for step headers
  function stepHeader(parent, n, text, col) {
    const gg = g(parent);
    el('circle', { cx: 0, cy: 0, r: 46, fill: col, filter: 'url(#softShadow)' }, gg);
    el('text', { x: 0, y: 17, 'text-anchor': 'middle', 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 52, fill: '#fbf3e4', text: String(n) }, gg);
    el('text', { x: 70, y: 16, 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 52, fill: '#fbf3e4', filter: 'url(#softShadow)', text }, gg);
    return { g: gg, update(u) { const a = ramp(u, 0.2, 0.8, 'out'); gg.setAttribute('transform', `translate(${120 + (1 - a) * -60},110)`); gg.setAttribute('opacity', a); } };
  }

  // =========================================================== 14. STEP 1 — name the debt (kitchen table)
  scene('step1', ({ L, at, D }) => {
    const bg = L(0.4), mid = L(1), ui = L(0);
    S.rect(bg.g, -600, -400, 3200, 1900, '#e4c89a');
    S.rect(bg.g, 1200, 120, 380, 300, '#f6e3b8', { rx: 10 }); S.rect(bg.g, 1210, 130, 360, 280, '#a8cbe0'); S.sun(bg.g, 1460, 220, 40, '#fff2c8');
    for (let i = 0; i < 4; i++) S.rect(bg.g, 200 + i * 120, 260, 90, 120, ['#c8643b', '#8fae8b', '#5d8fb0', '#e9a46a'][i], { rx: 6 });
    const anna = S.person(mid.g, CAST.anna);
    S.rect(mid.g, 300, 760, 1400, 50, '#8a5a3a', { rx: 10, filter: 'url(#paperShadow)' }); S.rect(mid.g, 380, 800, 40, 400, '#6b4535'); S.rect(mid.g, 1580, 800, 40, 400, '#6b4535');
    const nb = S.notebook(mid.g, 1000, 742, 0.9); nb.g.setAttribute('transform', 'translate(1000,742) scale(0.75,0.28)');
    const mug = g(mid.g, { transform: 'translate(1400,730)' }); S.rect(mug, -30, -60, 60, 70, '#fbf3e4', { rx: 10 }); el('path', { d: 'M30,-44 C56,-44 56,-6 30,-6', stroke: '#fbf3e4', 'stroke-width': 10, fill: 'none' }, mug);
    const hd = stepHeader(ui.g, 1, 'Name the debt', '#c8643b');
    return (u) => {
      S.camera([bg, mid], kf(u, [[0, { x: 0, y: 0, z: 1.0 }], [D, { x: 80, y: 40, z: 1.14 }]]));
      anna.update(u, { x: 860, y: 930, scale: 1, pose: S.POSE.write, expr: S.EXPR.thinking, turn: 0.5, lookY: 6, lookX: 4 });
      nb.write(inv(1.5, D - 1, u));
      hd.update(u);
    };
  });

  // =========================================================== 15. STEP 2 — hand it over (window, paper to light)
  scene('step2', ({ L, at, sent, D }) => {
    const bg = L(0.3), mid = L(1), fg = L(1.3), ui = L(0);
    S.rect(bg.g, -600, -400, 3200, 1900, '#3a4a7a');
    S.rect(bg.g, 860, 60, 640, 760, '#f6d7a6', { rx: 12 }); S.rect(bg.g, 880, 80, 600, 720, S.linGrad([[0, '#ffe7b5'], [1, '#f2b483']]));
    const rays = S.rays(bg.g, 1180, 120, { n: 8, len: 1300, spread: 80, op: 0.22, rot: 20 });
    const anna = S.person(mid.g, CAST.anna);
    const paper = g(fg.g); S.rect(paper, -36, -46, 72, 92, '#f3e3bf', { rx: 4, filter: 'url(#softShadow)' });
    const motes = S.motes(fg.g, 26, 8, '#fff1c2');
    const hd = stepHeader(ui.g, 2, 'Hand it over', '#e9a46a');
    return (u) => {
      rays.update(u); motes.update(u);
      S.camera([bg, mid, fg], kf(u, [[0, { x: -40, y: 20, z: 1.05 }], [D, { x: 40, y: -20, z: 1.12 }]]));
      const lift = ramp(u, 4, 9, 'inOut');
      anna.update(u, { x: 600, y: 1080, scale: 1.05, pose: lift < 0.3 ? S.POSE.offer : S.POSE.open, expr: lift < 0.3 ? S.EXPR.pray : S.EXPR.relieved, turn: 0.6, lookY: -5, lookX: 5 });
      paper.setAttribute('transform', `translate(${S.lerp(680, 1180, lift)},${S.lerp(820, 260, lift) + Math.sin(u * 2) * 5}) rotate(${lift * 20}) scale(${1 - lift * 0.5})`);
      paper.setAttribute('opacity', 1 - ramp(u, 9, 10.5));
      hd.update(u);
    };
  }, { card: { x: 1380, y: 900, w: 860, size: 42 }, dim: 0.1 });

  // =========================================================== 16. STEP 3 — pray for them
  scene('step3', ({ L, D }) => {
    const bg = L(0.3), mid = L(1), fg = L(1.2), ui = L(0);
    const H = S.bedroom([bg.g, mid.g, fg.g]);
    const anna = S.person(mid.g, CAST.anna);
    const bub = S.bubble(fg.g, 0, 0, 380, 260); const mL = S.person(bub.inner, CAST.leah);
    const halo = el('circle', { cx: 0, cy: -10, r: 120, fill: S.radGrad([[0, '#ffe2a0', 0.7], [1, '#ffe2a0', 0]]) }, bub.inner); bub.inner.insertBefore(halo, bub.inner.firstChild);
    const hd = stepHeader(ui.g, 3, 'Pray for them', '#8fae8b');
    return (u) => {
      H.stars.update(u); H.lampGlow.setAttribute('opacity', 1);
      S.camera([bg, mid, fg], kf(u, [[0, { x: -20, y: 40, z: 1.05 }], [D, { x: 40, y: 20, z: 1.14 }]]));
      anna.update(u, { x: 1080, y: 900, scale: 1, kneel: true, pose: S.POSE.pray, expr: S.EXPR.pray, turn: 0.2 });
      const b = ramp(u, 2, 3, 'out'); bub.g.setAttribute('transform', `translate(1400,330) scale(${0.2 + 0.8 * b})`); bub.g.setAttribute('opacity', b);
      mL.update(u, { x: 0, y: 110, scale: 0.4, pose: S.POSE.idle, expr: S.EXPR.neutral });
      hd.update(u);
    };
  }, { card: { x: 640, y: 300, w: 900, size: 46 }, dim: 0.15 });

  // =========================================================== 17. STEP 4 — expect to do it again
  scene('step4', ({ L, at, sent, D }) => {
    const bg = L(0.35), mid = L(1), fg = L(1.25), ui = L(0);
    const H = S.bedroom([bg.g, mid.g, fg.g]);
    const anna = S.person(mid.g, CAST.anna);
    el('path', { d: 'M420,640 C560,600 760,600 900,630 L1290,640 L1290,800 L420,800Z', fill: '#7c8fb8', filter: 'url(#paperShadow)' }, mid.g);
    const bub = S.bubble(fg.g, 0, 0, 420, 280); const mL = S.person(bub.inner, CAST.leah); const mA = S.person(bub.inner, CAST.anna);
    const tallies = g(fg.g); const tl = [0, 1, 2].map(i => el('text', { x: 130, y: 250 + i * 66, 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 52, fill: '#f2c14e', text: `released ×${i + 1}` }, tallies));
    const hd = stepHeader(ui.g, 4, 'Expect to do it again', '#5d8fb0');
    const cyc = [2.5, 8, 13];
    return (u) => {
      H.stars.update(u);
      S.camera([bg, mid, fg], kf(u, [[0, { x: 100, y: 0, z: 1.1 }], [D, { x: 200, y: -30, z: 1.2 }]]));
      // the replay pops up and is released, three times
      let b = 0, rel = 0;
      cyc.forEach(c => { const on = ramp(u, c, c + 0.5, 'out') * (1 - ramp(u, c + 3, c + 3.8)); b = Math.max(b, on); });
      const released = cyc.filter(c => u > c + 3.2).length;
      bub.g.setAttribute('transform', `translate(1000,270) scale(${0.2 + 0.8 * b})`); bub.g.setAttribute('opacity', b);
      mA.update(u, { x: -90, y: 120, scale: 0.36, pose: S.POSE.point, expr: S.EXPR.angry, talk: true });
      mL.update(u, { x: 90, y: 120, scale: 0.36, flip: true, pose: S.POSE.shrug });
      const breathing = b < 0.5 && u > cyc[0];
      anna.update(u, { x: 720, y: 790, scale: 1, pose: breathing ? S.POSE.chest : S.POSE.headHands, expr: breathing ? S.EXPR.relieved : S.EXPR.hurt, turn: 0.3 });
      tl.forEach((t, i) => t.setAttribute('opacity', i < released ? 1 : 0));
      hd.update(u);
    };
  });

  // =========================================================== 18. RESOLUTION
  scene('resolution', ({ L, at, sent, D }) => {
    const bg = L(0.15), far = L(0.45), mid = L(1), fg = L(1.4);
    S.sky(bg.g, [[0, '#9cc5d9'], [0.7, '#f6d7a6'], [1, '#f2c49a']]);
    S.sun(bg.g, 1450, 300, 90, '#fff0c0');
    S.cloud(bg.g, 400, 200, 1.1); S.cloud(bg.g, 1100, 140, 0.8);
    S.hill(far.g, { y: 720, amp: 50, color: '#a9c49a', seed: 31 });
    S.hill(mid.g, { y: 880, amp: 30, color: '#8fae8b', seed: 32 });
    const flowers = g(mid.g); const fr = S.rand(5); const fl = [];
    for (let i = 0; i < 40; i++) { const x = -300 + fr() * 2600, y = 900 + fr() * 140; const f = g(flowers); el('path', { d: 'M0,0 L0,-50', stroke: '#5e7d5a', 'stroke-width': 4 }, f); for (let k = 0; k < 5; k++) el('ellipse', { cx: Math.cos(k * 1.256) * 9, cy: -50 + Math.sin(k * 1.256) * 9, rx: 8, ry: 5, fill: ['#fbf3e4', '#f2c14e', '#e58f86'][i % 3], transform: `rotate(${k * 72},${Math.cos(k * 1.256) * 9},${-50 + Math.sin(k * 1.256) * 9})` }, f); fl.push([f, x, y, fr() * 6]); }
    const anna = S.person(mid.g, CAST.anna);
    const phone = S.phoneScreen(fg.g, 0, 0, 1, 'Leah');
    const birds = [0, 1, 2].map(() => S.bird(bg.g, 1.1));
    const t33 = at('b33'), tPhone = sent('b33', 2, 0);
    return (u) => {
      fl.forEach(([f, x, y, ph]) => f.setAttribute('transform', `translate(${x},${y}) rotate(${Math.sin(u * 1.2 + ph) * 4})`));
      birds.forEach((b, i) => b.update(u, ((u * 70 + i * 180) % 2600) - 300, 260 + i * 50 + Math.sin(u + i) * 20, i));
      S.camera([bg, far, mid, fg], kf(u, [[0, { x: -200, y: 0, z: 1.0 }], [t33, { x: 0, y: -20, z: 1.1 }], [D, { x: 60, y: -40, z: 1.16 }]]));
      const walking = u < tPhone - 0.5;
      anna.update(u, { x: 700 + Math.min(u, tPhone) * 12, y: 1000 + (walking ? Math.abs(Math.sin(u * 4)) * 8 : 0), scale: 1, pose: walking ? S.POSE.relaxed : S.POSE.phone, expr: u < tPhone + 1.5 ? S.EXPR.smile : S.EXPR.relieved, turn: 0.4 });
      const pk = ramp(u, tPhone, tPhone + 0.7, 'back') * (1 - ramp(u, D - 3, D - 2));
      phone.g.setAttribute('transform', `translate(${1350},${560 + (1 - pk) * 500}) rotate(${-6 + pk * 4}) scale(0.95)`);
      phone.g.setAttribute('opacity', clamp(pk));
    };
  });

  // =========================================================== 19. ENDING
  scene('ending', ({ L, at, sent, D }) => {
    const bg = L(0.1), far = L(0.4), mid = L(1);
    S.sky(bg.g, [[0, '#f6c99a'], [0.6, '#f2a66e'], [1, '#e7855a']]);
    S.sun(bg.g, 960, 700, 130, '#ffe2a6');
    const rays = S.rays(bg.g, 960, 700, { n: 12, len: 1500, spread: 360, op: 0.12 });
    S.hill(far.g, { y: 780, amp: 40, color: '#b57a6a', seed: 41 });
    S.hill(mid.g, { y: 900, amp: 30, color: '#7d6a7e', seed: 42 });
    const anna = S.person(mid.g, CAST.anna);
    const line1 = S.title(mid.g, { text: 'Forgiveness doesn’t change what happened.', x: 960, y: 230, size: 62, weight: 700 });
    const line2 = S.title(mid.g, { text: 'It changes who’s holding the debt.', x: 960, y: 320, size: 62, weight: 700, color: '#fff2c8' });
    return (u) => {
      rays.update(u);
      S.camera([bg, far, mid], kf(u, [[0, { x: 0, y: 40, z: 1.15 }], [D, { x: 0, y: -40, z: 1.0 }]]));
      anna.update(u, { x: 960, y: 930, scale: 0.55, pose: S.POSE.open, expr: S.EXPR.relieved });
      line1.update(u - 0.2, sent('b34', 2, -0.3)); line2.update(u - sent('b34', 1, 0), sent('b34', 2, -0.3) - sent('b34', 1, 0));
    };
  }, { card: { x: 960, y: 330, w: 1100, size: 54 }, fadeOut: 1.5 });
})();
