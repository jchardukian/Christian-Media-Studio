// ep004 overlay layer (rendered with --alpha over the illustrated track): scripture cards, title, the not-list,
// step headers, help labels and the ending lines. Captions are burned in separately (subtitles.py).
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
  const PRETTY = r => { const m = { PSA: 'Psalm', MAT: 'Matthew', MAR: 'Mark', LUK: 'Luke', JOH: 'John', ROM: 'Romans', HEB: 'Hebrews', '1JO': '1 John', '1CO': '1 Corinthians', JAM: 'James', LAM: 'Lamentations' }; const [b, cv] = r.split(' '); return `${m[b] || b} ${cv}`; };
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

  scene('fridge');
  scene('title', ({ root, D }) => {
    scrimTop(root, 520, 0.5);
    const t1 = S.title(root, { text: 'What the Bible Says When You Keep Failing', x: 960, y: 190, size: 66, weight: 600, color: '#fbf3e4' });
    const t2 = S.title(root, { text: 'at the Same Thing', x: 960, y: 305, size: 116, weight: 800, color: '#f2c14e' });
    const t3 = S.title(root, { text: 'ROMANS 7 · LUKE 22 · JOHN 21', x: 960, y: 395, size: 28, weight: 700, font: 'Nunito', color: 'rgba(251,243,228,0.85)', spacing: 4 });
    return u => { t1.update(u - 0.4, D); t2.update(u - 0.9, D); t3.update(u - 1.6, D); };
  });
  scene('paul'); scene('supper'); scene('courtyard'); scene('shore');
  scene('notlist', ({ root, rel }) => {
    const s = i => sentAbs('b12', i), e = s(3) - 0.3, e2 = range.notlist.end - 0.3;
    const sc = scrimTop(root, 560, 0.68);
    const h = line(root, rel, { text: 'Failing again doesn’t have to mean…', y: 150, size: 66, color: '#fff2c8' }, s(0), e);
    const a = line(root, rel, { text: '✕  your faith is fake', y: 250, size: 58, color: '#f2c14e', weight: 600 }, s(1) + 0.3, e);
    const b = line(root, rel, { text: '✕  the end of the story', y: 340, size: 58, color: '#f2c14e', weight: 600 }, s(2) + 0.3, e);
    const c = line(root, rel, { text: 'Fight it as someone who is loved,', y: 170, size: 62, color: '#fbf3e4' }, sentAbs('b13', 2) - 0.1, e2);
    const d = line(root, rel, { text: 'not condemned.', y: 265, size: 66, color: '#f2c14e' }, sentAbs('b13', 2) + 1.6, e2);
    return u => { h(u); a(u); b(u); c(u); d(u); };
  });
  scene('throne');
  scene('steps', ({ root, rel, D }) => { scrimTop(root, 420, 0.5); const t = S.title(root, { text: '3 things to try when it comes back', x: 960, y: 210, size: 84, weight: 800, color: '#fff2c8' }); return u => t.update(u - rel(sentAbs('b15', 1)) + 0.2, D); });
  scene('step1', ({ root }) => stepHeader(root, 1, 'Bring it to God honestly', '#c8643b'));
  scene('step2', ({ root }) => stepHeader(root, 2, 'Plan your way out', '#e9a46a'));
  scene('step3', ({ root, rel }) => {
    const hd = stepHeader(root, 3, 'Don’t fight it alone', '#8fae8b');
    const help = timedLabel(root, rel, 'Doctor · counselor · support group  +  pastor or priest', 960, 300, sentAbs('b18', 4) + 0.3, sentAbs('b18', 6) - 0.2, { size: 40 });
    const safe = timedLabel(root, rel, 'Forgiving never means staying in harm’s way', 960, 300, sentAbs('b18', 6), sentAbs('b18', 7) - 0.2, { size: 40 });
    const em = timedLabel(root, rel, 'In danger?  Call your local emergency number  (US: 911)', 960, 300, sentAbs('b18', 7), range.step3.end - 0.3, { size: 38 });
    return u => { hd(u); help(u); safe(u); em(u); };
  });
  scene('resolution');
  scene('ending', ({ root, rel }) => {
    scrimTop(root, 420, 0.5);
    const l1 = line(root, rel, { text: 'Not new every year. New every morning.', y: 180, size: 60 }, sentAbs('b20', 3) - 0.2, range.ending.end - 0.3);
    const l2 = line(root, rel, { text: 'Today is a new morning.', y: 275, size: 66, color: '#fff2c8' }, sentAbs('b20', 5) - 0.2, range.ending.end - 0.3);
    return u => { l1(u); l2(u); };
  });
})();
