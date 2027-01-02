// ep002 Short 1, "You lose a month a year to worry"
(function () {
  const { scene, scrim, headline, card, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = headline(root, 'You lose a month a year to worry?', 300, 96); return u => h.update(u - 0.3, 99, 0.12); }, 0.0);
  scene('month', ({ root }) => {
    scrim(root, 760, 0.6);
    const a = headline(root, '2 hours a night × 365', 250, 76, '#fbf3e4'), b = headline(root, '= 730 hours', 370, 96, '#f2c14e'), c = headline(root, '≈ a whole month', 490, 84, '#fff2c8');
    return u => { a.update(u - 0.1, 99, 0.12); b.update(u - 0.9, 99, 0.12); c.update(u - 2.0, 99, 0.12); };
  });
  scene('question', ({ root, word, D }) => card(root, 'w3', 'Matthew 6:27', word(/^Which/, -0.2), D));
  scene('point', ({ root, sent }) => { scrim(root, 700); const h = headline(root, 'Your Father knows what you need.', 330, 84, '#fff2c8'); return u => h.update(u - sent('w4', 2, -0.1), 99, 0.12); });
  scene('send', ({ root }) => {
    scrim(root, 900);
    const cta = S.label(root, { text: '▶  Watch the full story', size: 48, bg: '#fbf3e4' });
    return u => { cta.update(u - 0.2, 540, 420, 99); };
  }, 0.3);
  captions();
})();
