// ep002 Short 3 (extra, draft), "Jesus' Most Practical Line About Worry" (re-cut from the long-form)
(function () {
  const { scene, scrim, headline, card, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: 'Living every day at once?', lines: ['Living every day', 'at once?'], x: 540, y: 300, size: 100, maxW: 960, color: '#fbf3e4' }); return u => h.update(u - 0.2, 99, 0.12); }, 0.0);
  scene('tomorrow', ({ root, D }) => card(root, 't2', 'Matthew 6:34', 0.0, D));
  scene('carry', ({ root, sent }) => { scrim(root, 700); const h = headline(root, 'One day at a time.', 330, 92, '#f2c14e'); return u => h.update(u - sent('t3', 2, -0.1), 99, 0.12); });
  scene('today', ({ root }) => { scrim(root, 700); const h = S.title(root, { text: 'Write it down. Give it to God.', lines: ['Write it down.', 'Give it to God.'], x: 540, y: 300, size: 88, maxW: 960, color: '#fff2c8' }); return u => h.update(u - 0.6, 99, 0.12); });
  scene('send', ({ root }) => {
    scrim(root, 900);
    const cta = S.label(root, { text: '▶  Watch the full story', size: 48, bg: '#fbf3e4' });
    return u => { cta.update(u - 0.2, 540, 420, 99); };
  }, 0.3);
  captions();
})();
