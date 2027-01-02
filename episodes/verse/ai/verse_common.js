// Verse in Context Shorts: shared on-screen frame (1080x1920, rendered with --alpha over the vertical track).
// Owner question (2026-12-07): how is the verse labeled "so it doesn't seem like a random animation"? Every Short uses
//  1. a persistent series tag (gold "VERSE IN CONTEXT" kicker over a pill with the reference), top safe area, frame 0 to
//     the end card; hidden only while a full scripture card is up (the card shows its own reference);
//  2. a hook title (0 to ~3 s): the famous words, large, over the first clip with a scrim, then shrinking into the tag;
//  3. scripture cards for each quoted verse with its reference; the episode's verse carries a gold "THE VERSE" label;
//  4. word captions in the lower third (as on ep004's Shorts); 5. the end card is a separate render (endcard.js).
(function () {
  const { el, g, ramp, inv, ease, clamp } = S;
  const T = window.TIMINGS, beats = T.beats, WORDS = (window.EXTRA && window.EXTRA.words) || [];
  window.EPISODE_DURATION = T.duration;
  let SEND = beats[beats.length - 1].start - 0.35;            // the end card dissolves in here (finish.sh)
  const GOLD = '#f2c14e', CREAM = '#fbf3e4', NAVY = '#0b1022';
  // first caption word at or after `after` whose text matches re
  const wordAt = (re, after = 0) => { const w = WORDS.find(x => x.s >= after - 0.01 && re.test(x.w)); if (!w) throw new Error('no word ' + re); return w.s; };
  const beat = id => beats.find(b => b.id === id);
  // a card named by its script ref (src: '1SA 17:28') shows the script's display_text (the WEB excerpt plus the "…" where
  // it starts or ends mid-verse), else its text; cards that give their own text (v001-v006) are unchanged
  // opt-in (v012 2026-12-10): 'REF#k' names the k-th script card with that ref (two 1KI 19:5 labels); plain refs are unchanged
  const scriptCard = ref => { const [r, k] = ref.split('#'); let i = 0;
    for (const b of beats) for (const c of (b.cards || [])) if (c.ref === r && ++i === (+k || 1)) return c; throw new Error('no card ' + ref); };
  const cardText = c => c.text || (sc => sc.display_text || sc.text)(scriptCard(c.src));

  window.VERSE_SHORT = function (cfg) {
    const svg = document.getElementById('stage');
    // cfg.silentEnd (opt-in, v023 2026-12-18): the end card is silent and comes AFTER the last spoken line (finish.sh SILENT_END),
    // so the tag and the captions stay up through that line
    if (cfg.silentEnd) SEND = beats[beats.length - 1].end + 0.25;
    const st = { card: 0 };                                      // 0..1: how much a scripture card is up
    const dimL = g(svg), hookL = g(svg), capL = g(svg), cardL = g(svg), tagL = g(svg);

    // ---- 1. series tag ----
    const TAG_Y = 296;                                           // pill centre; kicker baseline at 246 -> tag spans ~226-334
    const tag = g(tagL);
    const kick = el('text', { x: 540, y: 246, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 900, 'font-size': 34,
      'letter-spacing': 7, fill: GOLD, 'paint-order': 'stroke', stroke: 'rgba(11,16,34,0.55)', 'stroke-width': 6, 'stroke-linejoin': 'round', text: cfg.kicker || 'VERSE IN CONTEXT' }, tag);
    // cfg.kicker (opt-in, v012 2026-12-10): a series marker (e.g. 'ELIJAH & ELISHA · 1 of 3') in place of the default kicker
    // cfg.numFont (opt-in, skit s001 2026-12-17: every digit on screen in Nunito): the pill and the card reference in Nunito 800
    const PF = cfg.numFont ? 'Nunito' : 'Fraunces', PW = cfg.numFont ? 800 : 700;
    const pf = `${PW} 46px ${PF}`, pw = S.measure(cfg.ref, pf) + 76;
    const pill = g(tag);
    el('rect', { x: -pw / 2, y: -38, width: pw, height: 76, rx: 38, fill: 'rgba(11,16,34,0.74)', stroke: GOLD, 'stroke-width': 3, filter: 'url(#softShadow)' }, pill);
    el('text', { x: 0, y: 16, 'text-anchor': 'middle', 'font-family': PF, 'font-weight': PW, 'font-size': 46, fill: CREAM, text: cfg.ref }, pill);
    const H = cfg.hook, HS = H.shrink || 2.7;                     // hook title starts shrinking at HS, lands at HS+0.6
    S.overlays.push(t => {
      const land = H.label ? 0 : ramp(t, HS + 0.45, HS + 0.65) * (1 - ramp(t, HS + 0.65, HS + 1.0));   // small pulse as the title lands
      pill.setAttribute('transform', `translate(540,${TAG_Y}) scale(${1 + 0.07 * land})`);
      // cfg.tagHide (opt-in, ep006 spin-off Shorts 2026-12-14): [[t0, t1], ...] spans where the tag fades out (e.g. over a portrait)
      const hid = (cfg.tagHide || []).reduce((m, [a, b]) => Math.max(m, ramp(t, a, a + 0.3) * (1 - ramp(t, b - 0.3, b))), 0);
      // cfg.tagIn (opt-in, first-frame re-edits v030_f-v032_f 2026-12-25): the tag is hidden until tagIn s, then fades in over 0.3 s,
      // so frame 0 carries only the picture and the hook title
      const tin = cfg.tagIn === undefined ? 1 : ramp(t, cfg.tagIn, cfg.tagIn + 0.3);
      const vis = (1 - st.card) * (1 - ramp(t, SEND - 0.2, SEND + 0.3)) * (1 - hid) * tin;
      tag.setAttribute('opacity', vis.toFixed(3)); kick.setAttribute('opacity', 1);
    });

    // ---- 2a. hook label (opt-in, v007/v008, 2026-12-09): the proven Shorts' short white label (white box, black text) at
    //      the top for the first ~3 s, in place of the big hook title (both together would clutter the hook).
    if (H.label) {
      const lf = `800 ${H.labelSize || 50}px Nunito`, lt = H.lines.join(' '), lw = S.measure(lt, lf) + 56, ly = H.labelY || 470;
      const lab = g(hookL);
      el('rect', { x: 540 - lw / 2, y: ly - 44, width: lw, height: 88, rx: 12, fill: '#ffffff', filter: 'url(#softShadow)' }, lab);
      el('text', { x: 540, y: ly + 17, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 800, 'font-size': H.labelSize || 50, fill: '#111111', text: lt }, lab);
      S.overlays.push(t => { const a = 1 - ramp(t, HS, HS + 0.3); lab.setAttribute('opacity', a.toFixed(3)); hookL.setAttribute('display', a > 0.001 ? 'inline' : 'none'); });
    }
    // ---- 2. hook title ----
    const hs = H.size || 96, n = H.lines.length, hy = H.y || 760, half = (n * hs * 1.1) / 2 + 260;
    const sid = 'hookScrim';
    const lg = el('linearGradient', { id: sid, x1: 0, y1: 0, x2: 0, y2: 1 }, el('defs', {}, hookL));
    [[0, 0], [0.3, 0.5], [0.42, 0.6], [0.58, 0.6], [0.7, 0.5], [1, 0]].forEach(([o, a]) => el('stop', { offset: o, 'stop-color': NAVY, 'stop-opacity': a }, lg));
    if (!H.label) {
    const scrim = el('rect', { x: -10, y: hy - half, width: 1100, height: 2 * half, fill: `url(#${sid})` }, hookL);
    const tg = g(hookL);
    // H.font (opt-in, v032 2026-12-23): the hook title in another face (Nunito 900), so digits in the hook are Nunito
    const title = S.title(tg, { text: H.lines.join(' '), lines: H.lines, x: 0, y: 0, size: hs, maxW: 960, color: CREAM, ...(H.font ? { font: H.font, weight: H.weight || 900 } : {}) });
    S.overlays.push(t => {
      const k = ease.inOut(inv(HS, HS + 0.6, t));               // 0 = big, 1 = landed in the tag
      const y = hy + (TAG_Y - hy) * k, sc = 1 - 0.72 * k;
      tg.setAttribute('transform', `translate(540,${y.toFixed(1)}) scale(${sc.toFixed(4)})`);
      tg.setAttribute('opacity', (1 - ease.inOut(inv(HS + 0.25, HS + 0.6, t))).toFixed(3));
      title.update(t + 0.6, 99, 0.12);                            // fully legible from frame 0 (no fade-in on the hook)
      scrim.setAttribute('opacity', ((H.scrim === undefined ? 1 : H.scrim) * (1 - ramp(t, HS, HS + 0.6))).toFixed(3));   // H.scrim: opt-in (sleep Short 2026-12-13, dark night scene)
      hookL.setAttribute('display', t > HS + 0.7 ? 'none' : 'inline');
    });
    }

    // ---- 3. scripture cards ----
    const dim = el('rect', { x: -10, y: -10, width: 1100, height: 1940, fill: NAVY, opacity: 0 }, dimL);
    // ---- 3a. label cards (opt-in, v010 2026-12-09; script cards with "style": "label"): a small lower-third quote label
    //      with its reference, not a full card: no dimming, the series tag stays; captions step aside while one is up.
    const labelL = g(svg);
    const labels = cfg.cards.filter(c => c.label).map(c => {
      const t0 = c.t0(wordAt, beat), t1 = c.t1(wordAt, beat), y = c.y || 1400, fs = c.size || 50;
      const q = '“' + cardText(c) + '”', qf = `italic 500 ${fs}px "EB Garamond"`, lines = S.wrapPx(q, qf, 820), lh = fs * 1.2;
      const lg = g(labelL), bw = Math.max(...lines.map(l => S.measure(l, qf)), S.measure(c.ref, '800 32px Nunito')) + 80;
      const bh = lines.length * lh + 34 + 44;
      el('rect', { x: 540 - bw / 2, y: y - bh / 2, width: bw, height: bh, rx: 22, fill: 'rgba(11,16,34,0.82)', stroke: GOLD, 'stroke-width': 3, filter: 'url(#softShadow)' }, lg);
      lines.forEach((ln, i) => el('text', { x: 540, y: y - bh / 2 + 22 + lh * (i + 0.8), 'text-anchor': 'middle', 'font-family': 'EB Garamond',
        'font-style': 'italic', 'font-weight': 500, 'font-size': fs, fill: CREAM, text: ln }, lg));
      el('text', { x: 540, y: y + bh / 2 - 24, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 800, 'font-size': 32,
        'letter-spacing': 2, fill: GOLD, text: c.ref }, lg);
      return { t0, t1, lg };
    });
    st.label = 0;
    S.overlays.push(t => {
      let up = 0;
      labels.forEach(({ t0, t1, lg }) => { const a = ramp(t, t0, t0 + 0.25) * (1 - ramp(t, t1, t1 + 0.25)); up = Math.max(up, a);
        lg.setAttribute('opacity', a.toFixed(3)); lg.setAttribute('display', a > 0.001 ? 'inline' : 'none'); });
      st.label = up;
    });
    const cards = cfg.cards.filter(c => !c.label).map(c => {
      const t0 = c.t0(wordAt, beat), t1 = c.t1(wordAt, beat);
      const text = cardText(c), size = c.size || 58, font = `italic 500 ${size}px "EB Garamond"`, q = '“' + text + '”';
      const nl = w => S.wrapPx(q, font, w - 140).length; let cw = 960;   // narrowest card with the same line count: no orphan word
      while (cw > 560 && nl(cw - 10) === nl(960)) cw -= 10;
      if (c.keepQuote) {                                         // opt-in (v008 1:41): no line may end on a lone opening quote ("‘I")
        const ok = w => !S.wrapPx(q, font, Math.max(w + 20, 620) - 140).some(l => /[‘“]\S{0,2}$/.test(l));
        for (let w = 960; w >= 560; w -= 10) if (nl(w) === nl(960) && ok(w)) cw = w;
      }
      const card = S.scriptureCard(cardL, { text, pretty: c.ref, x: 540, y: c.y || 900, w: Math.max(cw + 20, 620), size, ...(cfg.numFont ? { refFont: 'Nunito' } : {}) });
      if (c.main) {                                              // gold "THE VERSE" label on the card's top edge
        const lab = g(card.g.firstChild, { transform: `translate(0,${-card.h / 2})` });
        const lw = S.measure('THE VERSE', '900 30px Nunito') + 9 * 7 + 56;   // + letter-spacing
        el('rect', { x: -lw / 2, y: -28, width: lw, height: 56, rx: 28, fill: GOLD, filter: 'url(#softShadow)' }, lab);
        el('text', { x: 0, y: 11, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 900, 'font-size': 30, 'letter-spacing': 7, fill: '#141a33', text: 'THE VERSE' }, lab);
      }
      return { t0, t1, card };
    });
    const spans = [];                                            // card spans, merged across gaps < 1.4 s (no tag blink)
    cards.map(c => [c.t0, c.t1 + 0.5]).sort((a, b) => a[0] - b[0]).forEach(([a, b]) => {
      const l = spans[spans.length - 1]; if (l && a - l[1] < 1.4) l[1] = Math.max(l[1], b); else spans.push([a, b]); });
    window.CARD_TIMES = cards.map(c => [c.t0, c.t1]);
    S.overlays.push(t => {
      let up = 0;
      cards.forEach(({ t0, t1, card }) => {
        if (t >= t0 - 0.01 && t <= t1 + 0.6) { card.update(t - t0, t1 - t0 + 0.5); card.g.setAttribute('display', 'inline'); }
        else card.g.setAttribute('display', 'none');
      });
      spans.forEach(([a, b]) => { up = Math.max(up, ramp(t, a - 0.05, a + 0.35) * (1 - ramp(t, b - 0.45, b))); });
      st.card = up; dim.setAttribute('opacity', (0.55 * up).toFixed(3));
    });

    // ---- 4b. on-screen notes (code-drawn, no narration time): e.g. v004's pastoral-safety line during the "go to him
    //      alone" beat (independent review, 2026-12-08). Stays up over scripture cards; sits between the card and captions.
    (cfg.notes || []).forEach(nt => {
      const t0 = nt.t0(wordAt, beat), t1 = nt.t1(wordAt, beat), y = nt.y || 1320, fs = nt.size || 42;
      const ng = g(svg), lines = nt.lines || S.wrapPx(nt.text, `800 ${fs}px Nunito`, 820), lh = fs * 1.3;
      const bw = Math.max(...lines.map(l => S.measure(l, `800 ${fs}px Nunito`))) + 80, bh = lines.length * lh + 44;
      el('rect', { x: 540 - bw / 2, y: y - bh / 2, width: bw, height: bh, rx: 26, fill: 'rgba(11,16,34,0.80)', stroke: GOLD, 'stroke-width': 3, filter: 'url(#softShadow)' }, ng);
      lines.forEach((ln, i) => el('text', { x: 540, y: y - bh / 2 + 22 + lh * (i + 0.78), 'text-anchor': 'middle', 'font-family': 'Nunito',
        'font-weight': 800, 'font-size': fs, fill: CREAM, text: ln }, ng));
      S.overlays.push(t => { const a = ramp(t, t0, t0 + 0.4) * (1 - ramp(t, t1 - 0.4, t1));
        ng.setAttribute('opacity', a.toFixed(3)); ng.setAttribute('display', a > 0.001 ? 'inline' : 'none'); });
    });

    // ---- 4. captions ----
    const cap = S.captions(capL, WORDS, { x: 540, y: 1560, size: 68, maxChars: 16 });
    S.overlays.push(t => { capL.setAttribute('opacity', ((1 - st.card) * (1 - (st.label || 0))).toFixed(3)); capL.setAttribute('display', t > SEND + 0.2 ? 'none' : 'inline'); cap.update(t); });
  };
})();
