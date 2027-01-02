// ep002 overlay layer (rendered with --alpha over the illustrated track): scripture cards, title, the worry-hours math,
// the not-list, step headers and the ending lines. Captions are burned in separately (subtitles.py).
(function () {
  const { el, g, kf, ramp, inv } = S;
  const T = window.TIMINGS, beats = T.beats;
  const order = []; beats.forEach(b => { if (!order.includes(b.scene)) order.push(b.scene); });
  const range = {};
  order.forEach((sc, i) => { const bs = beats.filter(b => b.scene === sc); range[sc] = { start: i === 0 ? 0 : bs[0].start - 0.45, beats: bs }; });
  order.forEach((sc, i) => { range[sc].end = i < order.length - 1 ? range[order[i + 1]].start : T.duration; });
  window.EPISODE_DURATION = T.duration;

  const norm = s => s.replace(/[“”‘’"']/g, '').replace(/\s+/g, ' ').toLowerCase();
  function cardTimes(sc) {
    const out = [];
    for (const b of range[sc].beats) for (const c of b.cards || []) {
      const head = norm(c.text).slice(0, 22), tail = norm(c.text).slice(-14);
      const s0 = b.sentences.find(s => norm(s.text).includes(head)) || b.sentences[0];
      const s1 = b.sentences.find(s => norm(s.text).includes(tail) && s.start >= s0.start) || s0;
      out.push({ c, t0: s0.start - 0.25, t1: s1.end + 1.6 });
    }
    out.sort((a, b) => a.t0 - b.t0);
    for (let i = 0; i < out.length - 1; i++) out[i].t1 = Math.min(out[i].t1, out[i + 1].t0 - 0.1);
    out.forEach(o => { o.t1 = Math.min(o.t1, range[sc].end - 0.1); });
    return out;
  }
  const PRETTY = r => { const m = { MAT: 'Matthew', MAR: 'Mark', LUK: 'Luke', ROM: 'Romans', EPH: 'Ephesians', COL: 'Colossians', '1PE': '1 Peter', PHI: 'Philippians' }; const [b, cv] = r.split(' '); return `${m[b] || b} ${cv}`; };
  const sentAbs = (bid, i) => beats.find(x => x.id === bid).sentences[i].start;

  function scene(id, build, opt = {}) {
    const r = range[id]; if (!r) return;
    S.addScene({ start: r.start, dur: r.end - r.start, fadeIn: 0.5, fadeOut: 0.5,
      build(root) {
        const D = r.end - r.start, rel = t => t - r.start;
        const upd = build ? build({ root, D, rel }) : (() => {});
        const cardLayer = g(root); const dim = el('rect', { x: -10, y: -10, width: S.W + 20, height: S.H + 20, fill: '#0b1022', opacity: 0 }, cardLayer);
        const cp = Object.assign({ x: 960, y: 540, w: 1120, size: 54 }, opt.card || {});
        const cards = cardTimes(id).map(ct => ({ ct, card: S.scriptureCard(cardLayer, Object.assign({ text: ct.c.text, pretty: PRETTY(ct.c.ref) }, cp)) }));
        return (u) => {
          upd(u);
          let dv = 0;
          for (const { ct, card } of cards) {
            const a = rel(ct.t0), b = rel(ct.t1);
            if (u >= a && u <= b) { card.update(u - a, b - a); dv = Math.max(dv, Math.min(inv(0, 0.5, u - a), 1 - inv(b - a - 0.5, b - a, u - a))); }
            else card.g.setAttribute('opacity', 0);
          }
          dim.setAttribute('opacity', 0.38 * dv);
        };
      } });
  }
  // a label shown between two absolute times
  function timedLabel(root, rel, text, x, y, t0, t1, o = {}) {
    const lab = S.label(root, Object.assign({ text, size: 40 }, o));
    return u => { const a = rel(t0), b = rel(t1); if (u < a || u > b) { lab.g.setAttribute('opacity', 0); return; } lab.update(u - a, x, y, b - a); };
  }
  function stepHeader(parent, n, text, col) {
    const gg = g(parent);
    el('rect', { x: -70, y: -62, width: 140 + S.measure(text, '800 52px Fraunces') + 60, height: 124, rx: 62, fill: 'rgba(11,16,34,0.42)' }, gg);
    el('circle', { cx: 0, cy: 0, r: 46, fill: col, filter: 'url(#softShadow)' }, gg);
    el('text', { x: 0, y: 17, 'text-anchor': 'middle', 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 52, fill: '#fbf3e4', text: String(n) }, gg);
    el('text', { x: 70, y: 16, 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 52, fill: '#fbf3e4', filter: 'url(#softShadow)', text }, gg);
    return u => { const a = ramp(u, 0.2, 0.8, 'out'); gg.setAttribute('transform', `translate(${150 + (1 - a) * -60},120)`); gg.setAttribute('opacity', a); };
  }


  function scrimTop(p, h = 470, a = 0.55) {
    const id = 'st' + Math.random().toString(36).slice(2, 7); const defs = el('defs', {}, p); const lg = el('linearGradient', { id, x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
    el('stop', { offset: '0', 'stop-color': '#0b1022', 'stop-opacity': a }, lg); el('stop', { offset: '0.7', 'stop-color': '#0b1022', 'stop-opacity': a * 0.85 }, lg); el('stop', { offset: '1', 'stop-color': '#0b1022', 'stop-opacity': 0 }, lg);
    return el('rect', { x: -10, y: -10, width: 1940, height: h, fill: `url(#${id})` }, p);
  }
  // a line of text that appears at an absolute time and stays until t1
  function line(root, rel, o, t0, t1) { const t = S.title(root, Object.assign({ x: 960, weight: 700 }, o)); return u => { if (u < rel(t0)) { t.g.setAttribute('opacity', 0); return; } t.g.setAttribute('opacity', 1); t.update(u - rel(t0), rel(t1) - rel(t0), 0.12); }; }

  scene('night');
  scene('title', ({ root, D }) => {
    scrimTop(root, 520, 0.5);
    const t1 = S.title(root, { text: 'What Jesus Said About', x: 960, y: 200, size: 76, weight: 600, color: '#fbf3e4' });
    const t2 = S.title(root, { text: 'Worrying About Tomorrow', x: 960, y: 310, size: 112, weight: 800, color: '#f2c14e' });
    const t3 = S.title(root, { text: 'MATTHEW 6:25–34', x: 960, y: 400, size: 28, weight: 700, font: 'Nunito', color: 'rgba(251,243,228,0.85)', spacing: 4 });
    return u => { t1.update(u - 0.4, D); t2.update(u - 0.9, D); t3.update(u - 1.6, D); };
  });
  scene('loop'); scene('crowd'); scene('birds'); scene('lilies');
  scene('math', ({ root, rel }) => {
    scrimTop(root, 560, 0.68);
    const s = i => sentAbs('b12', i), end = range.math.end - 0.3;
    const a = line(root, rel, { text: '2 hours a night', y: 170, size: 74, color: '#fbf3e4' }, s(1) - 0.1, end);
    const b = line(root, rel, { text: '× 365 nights = 730 hours', y: 270, size: 64, color: '#fbf3e4' }, s(1) + 2.4, end);
    const c = line(root, rel, { text: '≈ a whole month, around the clock', y: 380, size: 66, color: '#f2c14e' }, s(2) - 0.1, end);
    return u => { a(u); b(u); c(u); };
  });
  scene('notlist', ({ root, rel }) => {
    const s = i => sentAbs('b13', i), e = sentAbs('b13', 2) - 0.2;
    scrimTop(root, 520, 0.68);
    const h = line(root, rel, { text: 'Jesus is NOT saying…', y: 150, size: 70, color: '#fff2c8' }, s(0), e);
    const a = line(root, rel, { text: '✕  don’t plan', y: 250, size: 58, color: '#f2c14e', weight: 600 }, s(1) + 0.4, e);
    const b = line(root, rel, { text: '✕  don’t care about your family, bills or work', y: 340, size: 58, color: '#f2c14e', weight: 600 }, s(1) + 2.0, e);
    const help = timedLabel(root, rel, 'Doctor or licensed counselor  +  pastor or priest', 960, 150, sentAbs('b14', 0) + 4.6, sentAbs('b14', 2) + 2.6, { size: 40 });
    return u => { h(u); a(u); b(u); help(u); };
  });
  scene('father'); scene('tomorrow'); scene('paul');
  scene('steps', ({ root, rel, D }) => { scrimTop(root, 420, 0.5); const t = S.title(root, { text: '3 handles for 3 a.m.', x: 960, y: 210, size: 92, weight: 800, color: '#fff2c8' }); return u => t.update(u - rel(sentAbs('b21', 1)) + 0.2, D); });
  scene('step1', ({ root }) => stepHeader(root, 1, 'Split the list: today or tomorrow', '#c8643b'));
  scene('step2', ({ root }) => stepHeader(root, 2, 'Turn each worry into a request', '#e9a46a'), { card: { x: 960, y: 560, w: 1120, size: 54 } });
  scene('step3', ({ root }) => stepHeader(root, 3, 'Do today’s next thing', '#8fae8b'));
  scene('resolution');
  scene('ending', ({ root, rel }) => {
    scrimTop(root, 420, 0.5);
    const l1 = line(root, rel, { text: 'Worry asks you to live every day at once.', y: 180, size: 62 }, sentAbs('b26', 0) - 0.2, range.ending.end - 0.3);
    const l2 = line(root, rel, { text: 'Jesus invites you to live one.', y: 275, size: 66, color: '#fff2c8' }, sentAbs('b26', 1) - 0.2, range.ending.end - 0.3);
    return u => { l1(u); l2(u); };
  });
})();
