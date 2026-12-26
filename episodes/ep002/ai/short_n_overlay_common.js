// Shared helpers for ep001 Shorts 2 and 3 (1080x1920, rendered with --alpha over the vertical track).
(function () {
  const { el, g, ramp } = S;
  const T = window.TIMINGS, beats = T.beats, WORDS = (window.EXTRA && window.EXTRA.words) || [];
  window.EPISODE_DURATION = T.duration;
  const order = []; beats.forEach(b => { if (!order.includes(b.scene)) order.push(b.scene); });
  const range = {};
  order.forEach((sc, i) => { const bs = beats.filter(b => b.scene === sc); range[sc] = { start: i ? bs[0].start - 0.25 : 0, beats: bs }; });
  order.forEach((sc, i) => { range[sc].end = i < order.length - 1 ? range[order[i + 1]].start : T.duration; });
  const st = { cardActive: false };
  let gid = 0;
  function scrim(p, h = 760, a = 0.62) {
    const id = 'scrim' + (gid++); const defs = el('defs', {}, p); const lg = el('linearGradient', { id, x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
    el('stop', { offset: '0', 'stop-color': '#0b1022', 'stop-opacity': a }, lg); el('stop', { offset: '0.6', 'stop-color': '#0b1022', 'stop-opacity': a * 0.55 }, lg);
    el('stop', { offset: '1', 'stop-color': '#0b1022', 'stop-opacity': 0 }, lg);
    return el('rect', { x: -10, y: -10, width: 1100, height: h, fill: `url(#${id})` }, p);
  }
  function scene(id, build, fade = 0.35) {
    const r = range[id];
    S.addScene({ start: r.start, dur: r.end - r.start, fadeIn: fade, fadeOut: fade, build(root) {
      const sent = (bid, i, off = 0) => beats.find(b => b.id === bid).sentences[i].start - r.start + off;
      const word = (re, off = 0) => { const w = WORDS.find(x => x.s >= r.start && re.test(x.w)); return (w ? w.s : r.start) - r.start + off; };
      return build({ root, sent, word, D: r.end - r.start });
    } });
  }
  const headline = (p, text, y, size = 84, color = '#fbf3e4') => S.title(p, { text, x: 540, y, size, maxW: 940, color });
  function card(root, bid, pretty, t0, D) {
    const dim = el('rect', { x: -10, y: -10, width: 1100, height: 1940, fill: '#0b1022', opacity: 0 }, root);
    const c = S.scriptureCard(root, { text: beats.find(b => b.id === bid).cards[0].text, pretty, x: 540, y: 900, w: 960, size: 58 });
    return u => { st.cardActive = u > t0 && u < D - 0.2; if (u > t0) c.update(u - t0, D - t0 + 0.3); else c.g.setAttribute('opacity', 0); dim.setAttribute('opacity', 0.55 * ramp(u, t0, t0 + 0.5)); };
  }
  // scripture cards of one scene (a beat may hold several): each shows from just before its words until the next starts
  // (list entries: [beat id, card index, reference, sentence index, start offset, optional end offset after the sentence (default 1.0)])
  function cards(root, sent, list, D) {
    const dim = el('rect', { x: -10, y: -10, width: 1100, height: 1940, fill: '#0b1022', opacity: 0 }, root);
    const len = (bid, si) => { const x = beats.find(b => b.id === bid).sentences[si]; return x.end - x.start; };
    const cs = list.map(([bid, k, pretty, si, off, eo]) => ({ t0: sent(bid, si, off || -0.25), e: sent(bid, si, len(bid, si) + (eo === undefined ? 1.0 : eo)), c: S.scriptureCard(root, { text: beats.find(b => b.id === bid).cards[k].text, pretty, x: 540, y: 900, w: 960, size: 58 }) }));
    cs.forEach((x, i) => { x.t1 = Math.min(x.e, i + 1 < cs.length ? cs[i + 1].t0 - 0.05 : D - 0.15, D - 0.15); });
    return u => {
      let on = false;
      for (const x of cs) { if (u > x.t0 && u < x.t1) { x.c.update(u - x.t0, x.t1 - x.t0 + 0.3); on = true; } else x.c.g.setAttribute('opacity', 0); }
      st.cardActive = on; dim.setAttribute('opacity', on ? 0.55 : Math.max(0, +dim.getAttribute('opacity') - 0.08));
    };
  }
  function captions() {
    const capG = S.g(document.getElementById('stage'));
    const cap = S.captions(capG, WORDS, { x: 540, y: 1560, size: 68, maxChars: 16 });
    S.overlays.push(t => { capG.setAttribute('opacity', st.cardActive ? 0 : 1); cap.update(t); });
  }
  window.SN = { scene, scrim, headline, card, cards, captions, st, range };
})();
