// ep005 Short 4 (extra, draft), "Even John the Baptist Had a Question for Jesus" (re-cut from the long-form)
(function () {
  const { scene, scrim, headline, cards, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: 'Even John the Baptist had a question', lines: ['Even John the Baptist', 'had a question'], x: 540, y: 300, size: 90, maxW: 960, color: '#fbf3e4' }); return u => h.update(u - 0.2, 99, 0.12); }, 0.0);
  scene('prison', ({ root, sent, word, D }) => cards(root, sent, [['j2', 0, 'Matthew 11:3', 0, word(/^Are$/, -0.4) - sent('j2', 0)]], D));
  scene('honest', ({ root, sent }) => { scrim(root, 700); const h = headline(root, 'Jesus didn’t scold him.', 330, 92, '#f2c14e'); return u => h.update(u - sent('j3', 2, -0.1), 99, 0.12); });
  scene('report', ({ root, sent, word, D }) => cards(root, sent, [['j4', 0, 'Matthew 11:5', 0, word(/^blind/, -0.5) - sent('j4', 0)]], D));
  scene('greatest', ({ root, sent, word, D }) => cards(root, sent, [['j5', 0, 'Matthew 11:11', 0, word(/^among/, -0.4) - sent('j5', 0)]], D));
  scene('send', ({ root }) => {
    scrim(root, 900);
    const h = headline(root, 'Is doubt a sin?', 330, 96, '#f2c14e');
    const cta = S.label(root, { text: '▶  Watch the full video', size: 48, bg: '#fbf3e4' });
    return u => { h.update(u - 0.2, 99, 0.12); cta.update(u - 0.8, 540, 500, 99); };
  }, 0.3);
  captions();
})();
