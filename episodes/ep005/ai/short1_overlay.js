// ep005 Short 1, "They Called Him 'Doubting Thomas.' Here's What Jesus Did"
(function () {
  const { scene, scrim, headline, cards, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: 'They called him Doubting Thomas', lines: ['They called him', '“Doubting Thomas”'], x: 540, y: 300, size: 92, maxW: 960, color: '#fbf3e4' }); return u => h.update(u - 0.2, 99, 0.12); }, 0.0);
  scene('thomas', ({ root, sent, D }) => cards(root, sent, [['t2', 0, 'John 20:25', 0, 1.0]], D));
  scene('upperroom', ({ root, sent, D }) => cards(root, sent, [['t3', 0, 'John 20:27', 0, 2.6], ['t3', 1, 'John 20:27', 1, -0.1], ['t4', 0, 'John 20:28', 2, 1.1]], D));
  scene('send', ({ root }) => {
    scrim(root, 900);
    const h = headline(root, 'Is doubt a sin?', 330, 96, '#f2c14e');
    const cta = S.label(root, { text: '▶  Watch the full video', size: 48, bg: '#fbf3e4' });
    return u => { h.update(u - 0.2, 99, 0.12); cta.update(u - 0.8, 540, 500, 99); };
  }, 0.3);
  captions();
})();
