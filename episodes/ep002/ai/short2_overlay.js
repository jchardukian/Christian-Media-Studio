// ep002 Short 2, "3 things to do when worry wakes you at 3 a.m."
(function () {
  const { scene, scrim, headline, card, captions } = SN;
  scene('hook', ({ root, sent }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: '3 things to try at 3 a.m.', lines: ['3 things to try', 'at 3 a.m.'], x: 540, y: 300, size: 100, maxW: 940, color: '#fbf3e4' }); return u => h.update(u - sent('k1', 1, -0.2), 99, 0.12); }, 0.0);
  const step = (id, n, text) => scene(id, ({ root }) => { scrim(root, 640, 0.55); const a = headline(root, n, 200, 120, '#f2c14e'), b = headline(root, text, 360, 78, '#fbf3e4'); return u => { a.update(u - 0.1, 99, 0.12); b.update(u - 0.9, 99, 0.12); }; });
  step('one', '1', 'Split the list: today or tomorrow');
  scene('two', ({ root, word, D }) => {
    scrim(root, 640, 0.55); const a = headline(root, '2', 200, 120, '#f2c14e'), b = headline(root, 'Turn each worry into a request', 360, 78, '#fbf3e4');
    const f = card(root, 'k3', '1 Peter 5:7', word(/^casting/, -0.2), D);
    return u => { a.update(u - 0.1, 99, 0.12); b.update(u - 0.9, 99, 0.12); f(u); };
  });
  step('three', '3', 'Do today’s next thing');
  scene('send', ({ root, sent }) => {
    scrim(root, 900);
    const h = headline(root, 'Constant worry? Talk to a doctor or counselor too.', 330, 72, '#fff2c8');
    const cta = S.label(root, { text: '▶  Watch the full story', size: 48, bg: '#fbf3e4' }); const t = sent('k5', 1, -0.2);
    return u => { h.update(u - 0.2, 99, 0.12); cta.update(u - t, 540, 600, 99); if (u < t) cta.g.setAttribute('opacity', 0); };
  }, 0.3);
  captions();
})();
