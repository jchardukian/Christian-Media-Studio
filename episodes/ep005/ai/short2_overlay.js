// ep005 Short 2, "'I Believe. Help My Unbelief!' The Most Honest Prayer in the Bible?"
(function () {
  const { scene, scrim, headline, cards, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: 'The most honest prayer in the Bible?', lines: ['The most honest', 'prayer in the Bible?'], x: 540, y: 300, size: 88, maxW: 960, color: '#fbf3e4' }); return u => h.update(u - 0.2, 99, 0.12); }, 0.0);
  scene('father', ({ root, sent, D }) => cards(root, sent, [['f2', 0, 'Mark 9:22', 0, 4.45], ['f2', 1, 'Mark 9:23', 1, 1.0], ['f3', 0, 'Mark 9:24', 0, 1.35]], D));
  scene('healed', ({ root, sent }) => { scrim(root, 700); const h = S.title(root, { text: 'You’re not the first to pray it.', lines: ['You’re not the first', 'to pray it.'], x: 540, y: 300, size: 84, maxW: 960, color: '#fff2c8' }); return u => h.update(u - sent('f4', 3, -0.1), 99, 0.12); });
  scene('send', ({ root }) => {
    scrim(root, 900);
    const h = headline(root, 'Is doubt a sin?', 330, 96, '#f2c14e');
    const cta = S.label(root, { text: '▶  Watch the full video', size: 48, bg: '#fbf3e4' });
    return u => { h.update(u - 0.2, 99, 0.12); cta.update(u - 0.6, 540, 500, 99); };
  }, 0.3);
  captions();
})();
