// ep002 Short 4 (extra, draft), "Worry Assumes No One Is Paying Attention" (re-cut from the long-form)
(function () {
  const { scene, scrim, headline, card, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: 'Is anyone paying attention?', lines: ['Is anyone paying', 'attention?'], x: 540, y: 300, size: 100, maxW: 960, color: '#fbf3e4' }); return u => h.update(u - 0.2, 99, 0.12); }, 0.0);
  scene('birds', ({ root, D }) => card(root, 'v2', 'Matthew 6:26', 0.0, D));
  scene('search', () => () => {});
  scene('value', ({ root, sent }) => { scrim(root, 700); const h = headline(root, 'He isn’t ignoring you.', 330, 92, '#f2c14e'); return u => h.update(u - sent('v4', 1, -0.1), 99, 0.12); });
  scene('send', ({ root }) => {
    scrim(root, 900);
    const cta = S.label(root, { text: '▶  Watch the full story', size: 48, bg: '#fbf3e4' });
    return u => { cta.update(u - 0.2, 540, 420, 99); };
  }, 0.3);
  captions();
})();
