// ep005 overlay layer (rendered with --alpha over the illustrated track): scripture cards, title, the doubt/unbelief panel, the typed question,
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
  const PRETTY = r => { const m = { PSA: 'Psalm', MAT: 'Matthew', MAR: 'Mark', LUK: 'Luke', JOH: 'John', ROM: 'Romans', HEB: 'Hebrews', '1JO': '1 John', '1CO': '1 Corinthians', JAM: 'James', LAM: 'Lamentations', GAL: 'Galatians', ISA: 'Isaiah' }; const [b, cv] = r.split(' '); return `${m[b] || b} ${cv}`; };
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

  // the typed question: a plain code-drawn search bar (no app names, no usernames), letters appear as spoken
  function typed(root, rel, text, t0, t1, y = 150) {
    const gg = g(root); const w = 1000, h = 92;
    el('rect', { x: 960 - w / 2, y: y - h / 2, width: w, height: h, rx: 46, fill: 'rgba(251,243,228,0.94)', filter: 'url(#softShadow)' }, gg);
    el('circle', { cx: 960 - w / 2 + 52, cy: y - 4, r: 15, fill: 'none', stroke: '#5b6175', 'stroke-width': 5 }, gg);
    el('line', { x1: 960 - w / 2 + 63, y1: y + 7, x2: 960 - w / 2 + 75, y2: y + 19, stroke: '#5b6175', 'stroke-width': 5, 'stroke-linecap': 'round' }, gg);
    const tx = el('text', { x: 960 - w / 2 + 100, y: y + 14, 'font-family': 'Nunito', 'font-weight': 700, 'font-size': 40, fill: '#141a33', text: '' }, gg);
    const cur = el('rect', { x: 0, y: y - 22, width: 4, height: 44, fill: '#141a33' }, gg);
    const dur = Math.max(0.8, Math.min(1.9, (t1 - t0) * 0.7));
    return u => {
      const a = rel(t0), b = rel(t1); if (u < a - 0.3 || u > b) { gg.setAttribute('opacity', 0); return; }
      gg.setAttribute('opacity', Math.min(inv(a - 0.3, a, u), 1 - inv(b - 0.4, b, u)));
      const n = Math.round(text.length * Math.max(0, Math.min(1, (u - a) / dur))); tx.textContent = text.slice(0, n);
      cur.setAttribute('x', 960 - w / 2 + 104 + S.measure(text.slice(0, n), '700 40px Nunito')); cur.setAttribute('opacity', (Math.floor(u * 2.2) % 2 || n < text.length) ? 1 : 0);
      gg.setAttribute('transform', `translate(0,${(1 - Math.min(1, inv(a - 0.3, a + 0.2, u))) * -20})`);
    };
  }
  scene('phone', ({ root, rel }) => {
    const q1 = typed(root, rel, 'What if none of it is true?', sentAbs('b01', 2) - 0.1, sentAbs('b01', 3) + 1.2);
    const q2 = typed(root, rel, 'is it a sin to doubt', sentAbs('b02', 1) - 0.2, range.phone.end - 0.2);
    return u => { q1(u); q2(u); };
  });
  scene('title', ({ root, D }) => {
    scrimTop(root, 520, 0.5);
    const t1 = S.title(root, { text: 'Is Doubt a Sin?', x: 960, y: 215, size: 124, weight: 800, color: '#f2c14e' });
    const t2 = S.title(root, { text: 'What the Bible actually says', x: 960, y: 318, size: 58, weight: 600, color: '#fbf3e4' });
    const t3 = S.title(root, { text: 'JOHN 20 · MARK 9 · PSALM 13', x: 960, y: 400, size: 28, weight: 700, font: 'Nunito', color: 'rgba(251,243,228,0.85)', spacing: 4 });
    return u => { t1.update(u - 0.4, D); t2.update(u - 1.0, D); t3.update(u - 1.6, D); };
  });
  scene('thomas'); scene('upperroom'); scene('father'); scene('prison'); scene('psalm');
  scene('notlist', ({ root, rel }) => {
    const s = i => sentAbs('b12', i), r = i => sentAbs('b13', i), e = r(2) - 0.3, e2 = range.notlist.end - 0.3;
    const sc = scrimTop(root, 560, 0.68);
    const q = line(root, rel, { text: 'So what is doubt?', y: 170, size: 72, color: '#fff2c8' }, s(0) - 0.1, s(2) - 0.4);
    const a = line(root, rel, { text: 'Doubt you struggle with', y: 140, size: 64, color: '#f2c14e' }, r(0) + 3.2, e);
    const m = line(root, rel, { text: 'is not the same as', y: 225, size: 40, color: '#fbf3e4', weight: 600 }, r(0) + 4.0, e);
    const b = line(root, rel, { text: 'unbelief you choose', y: 310, size: 64, color: '#fbf3e4' }, r(0) + 4.6, e);
    const c = line(root, rel, { text: 'People with questions were met,', y: 165, size: 60, color: '#fbf3e4' }, r(2) - 0.1, e2);
    const d = line(root, rel, { text: 'not turned away.', y: 260, size: 66, color: '#f2c14e' }, r(2) + 1.8, e2);
    const sh = u => { const vis = (u >= rel(s(0) - 0.1) && u <= rel(s(2) - 0.4)) || u >= rel(r(0) + 3.0); sc.setAttribute('opacity', vis ? 1 : 0); };
    return u => { sh(u); q(u); a(u); m(u); b(u); c(u); d(u); };
  });
  scene('steps', ({ root, rel, D }) => { scrimTop(root, 420, 0.5); const t = S.title(root, { text: '3 things to try when doubt shows up', x: 960, y: 210, size: 80, weight: 800, color: '#fff2c8' }); return u => t.update(u - rel(sentAbs('b14', 1)) + 0.2, D); });
  scene('step1', ({ root }) => stepHeader(root, 1, 'Bring your doubts to God, honestly', '#c8643b'));
  scene('step2', ({ root, rel }) => {
    const hd = stepHeader(root, 2, 'Don’t doubt alone', '#e9a46a');
    const who = timedLabel(root, rel, 'A pastor · a priest · a youth leader · a friend', 960, 300, sentAbs('b16', 2) + 0.3, sentAbs('b16', 3) - 0.3, { size: 40 });
    const doc = timedLabel(root, rel, 'A doctor or counselor too', 960, 300, sentAbs('b17', 0) + 1.5, sentAbs('b17', 1) - 0.2, { size: 42 });
    const par = timedLabel(root, rel, 'Young? Tell a parent or an adult you trust', 960, 300, sentAbs('b17', 1), sentAbs('b17', 3) - 0.2, { size: 40 });
    const cr = timedLabel(root, rel, 'In crisis?  Call or text 988 (US)  ·  or your local emergency number', 960, 300, sentAbs('b17', 3), range.step2.end - 0.3, { size: 36 });
    const more = timedLabel(root, rel, 'More helplines in the description', 960, 390, sentAbs('b17', 4) - 0.1, range.step2.end - 0.3, { size: 34 });
    return u => { hd(u); who(u); doc(u); par(u); cr(u); more(u); };
  });
  scene('step3', ({ root }) => stepHeader(root, 3, 'Keep looking, and keep showing up', '#8fae8b'));
  scene('resolution');
  scene('ending', ({ root, rel }) => {
    const sc = scrimTop(root, 420, 0.5); const t0 = sentAbs('b20', 3) - 0.2;
    const l1 = line(root, rel, { text: 'Thomas. A desperate father. A psalm-writer.', y: 180, size: 56 }, t0, range.ending.end - 0.3);
    const l2 = line(root, rel, { text: 'Sometimes an honest question is where faith begins to grow.', y: 275, size: 50, color: '#fff2c8' }, sentAbs('b20', 6) - 0.2, range.ending.end - 0.3);
    return u => { sc.setAttribute('opacity', u >= rel(t0) - 0.3 ? 1 : 0); l1(u); l2(u); };
  });
})();
