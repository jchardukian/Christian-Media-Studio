// ep003 Short 2, "There's a prayer in the Bible for when God feels silent"
(function () {
  const { scene, scrim, headline, card, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: 'A prayer for when God feels silent', lines: ['A prayer for when', 'God feels silent'], x: 540, y: 300, size: 96, maxW: 960, color: '#fbf3e4' }); return u => h.update(u - 0.2, 99, 0.12); }, 0.0);
  scene('psalm', ({ root, D }) => card(root, 'w2', 'Psalm 13:1', 0.0, D));
  scene('point', ({ root, sent }) => { scrim(root, 700); const h = headline(root, 'Honest prayer is still prayer.', 330, 84, '#fff2c8'); return u => h.update(u - sent('w3', 1, -0.1), 99, 0.12); });
  scene('end', ({ root, word, D }) => card(root, 'w4', 'Psalm 13:5', word(/^trust/, -0.6), D));
  scene('send', ({ root }) => {
    scrim(root, 900);
    const cta = S.label(root, { text: '▶  Watch the full video', size: 48, bg: '#fbf3e4' });
    return u => { cta.update(u - 0.2, 540, 420, 99); };
  }, 0.3);
  captions();
})();
