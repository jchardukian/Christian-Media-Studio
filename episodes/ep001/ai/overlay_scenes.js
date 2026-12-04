// ep001 v6 overlay layer (rendered with --alpha over the illustrated track).
// Scripture cards for every illustrated scene, plus the title, amount labels, step headers and the ending lines.
// math / notlist / steps are omitted: those scenes keep their v5 engine frames (which already include their cards).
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
  const PRETTY = r => { const m = { MAT: 'Matthew', MAR: 'Mark', LUK: 'Luke', ROM: 'Romans', EPH: 'Ephesians', COL: 'Colossians', '1PE': '1 Peter' }; const [b, cv] = r.split(' '); return `${m[b] || b} ${cv}`; };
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

  scene('night');
  scene('title', ({ root, D }) => {
    const t1 = S.title(root, { text: 'How to Forgive', x: 960, y: 210, size: 120, weight: 800, color: '#fbf3e4' });
    const t2 = S.title(root, { text: 'Someone Who Never Said Sorry', x: 960, y: 330, size: 76, weight: 600, color: '#f2c14e' });
    const t3 = S.title(root, { text: 'MATTHEW 18 · THE PARABLE OF THE UNFORGIVING SERVANT', x: 960, y: 420, size: 26, weight: 700, font: 'Nunito', color: 'rgba(251,243,228,0.85)', spacing: 4 });
    return u => { t1.update(u - 0.4, D); t2.update(u - 1.0, D); t3.update(u - 1.8, D); };
  });
  scene('stones');
  scene('peter');
  scene('king', ({ root, rel }) => timedLabel(root, rel, '10,000 talents', 1500, 160, sentAbs('b10', 1) - 0.2, sentAbs('b10', 3) - 0.2, { bg: '#f2c14e' }));
  scene('release');
  scene('choke', ({ root, rel }) => timedLabel(root, rel, '100 denarii', 1500, 160, sentAbs('b15', 0) + 3.0, sentAbs('b15', 3) - 0.2));
  scene('contrast', ({ root, rel }) => {
    const a = timedLabel(root, rel, '10,000 talents', 1320, 150, sentAbs('b18', 5) - 0.1, sentAbs('b19', 0) - 0.3, { bg: '#f2c14e' });
    const b = timedLabel(root, rel, '100 denarii', 520, 840, sentAbs('b18', 5) + 0.6, sentAbs('b19', 0) - 0.3);
    return u => { a(u); b(u); };
  });
  scene('handover');
  scene('cross');
  scene('step1', ({ root }) => stepHeader(root, 1, 'Name the debt', '#c8643b'));
  scene('step2', ({ root }) => stepHeader(root, 2, 'Hand it over', '#e9a46a'));
  scene('step3', ({ root }) => stepHeader(root, 3, 'Pray for them', '#8fae8b'));
  scene('step4', ({ root }) => stepHeader(root, 4, 'Expect to do it again', '#5d8fb0'));
  scene('resolution');
  scene('ending', ({ root, rel }) => {
    const l1 = S.title(root, { text: 'Forgiveness doesn’t change what happened.', x: 960, y: 200, size: 62, weight: 700 });
    const l2 = S.title(root, { text: 'It changes who’s holding the debt.', x: 960, y: 290, size: 62, weight: 700, color: '#fff2c8' });
    const e2 = rel(sentAbs('b34', 2)) - 0.3, s1 = rel(sentAbs('b34', 1));
    return u => { l1.update(u - 0.2, e2); l2.update(u - s1, e2 - s1); };
  }, { card: { x: 960, y: 330, w: 1100, size: 54 } });
})();
