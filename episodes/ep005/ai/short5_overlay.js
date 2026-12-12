// ep005 Short 5 (extra, draft), "At 2 a.m. She Typed: 'What If None of It Is True?'" (Sophie; re-cut from the long-form)
(function () {
  const { scene, scrim, headline, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: '2 a.m. A question she’d never ask at church', lines: ['2 a.m. A question she’d', 'never ask at church'], x: 540, y: 260, size: 80, maxW: 960, color: '#fbf3e4' }); return u => h.update(u - 0.2, 99, 0.12); }, 0.0);
  scene('phone', ({ root }) => { scrim(root, 640, 0.55); const h = headline(root, 'Is it a sin to even ask?', 260, 88, '#f2c14e'); return u => h.update(u - 0.1, 99, 0.12); });
  scene('resolution', () => () => {});
  scene('together', () => () => {});
  // the father's prayer is shown, not spoken: a scripture card on her hoodie, below her face and above the captions (the captions say different words, so both stay)
  scene('prayer', ({ root, sent, D }) => {
    const c = S.scriptureCard(root, { text: SN.range.prayer.beats[0].cards[0].text, pretty: 'Mark 9:24', x: 540, y: 1200, w: 960, size: 58 });
    const t0 = sent('s5', 0, 0.2); return u => { if (u > t0) c.update(u - t0, D - t0 + 0.3); else c.g.setAttribute('opacity', 0); };
  });
  scene('send', ({ root }) => {
    scrim(root, 900);
    const h = headline(root, 'Is doubt a sin?', 330, 96, '#f2c14e');
    const cta = S.label(root, { text: '▶  Watch the full video', size: 48, bg: '#fbf3e4' });
    return u => { h.update(u - 0.2, 99, 0.12); cta.update(u - 0.6, 540, 500, 99); };
  }, 0.3);
  captions();
})();
