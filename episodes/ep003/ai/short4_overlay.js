// ep003 Short 4 (extra, draft), "She Prayed the Same Prayer Every Night for 6 Months" (Elena; re-cut from the long-form)
(function () {
  const { scene, scrim, headline, cards, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: 'The same prayer, every night, for 6 months', lines: ['The same prayer,', 'every night, for 6 months'], x: 540, y: 300, size: 84, maxW: 960, color: '#fbf3e4' }); return u => h.update(u - 0.2, 99, 0.12); }, 0.0);
  scene('night', ({ root, sent }) => { scrim(root, 700); const h = headline(root, 'Is God even listening?', 330, 92, '#f2c14e'); return u => h.update(u - sent('e2', 2, -0.1), 99, 0.12); });
  scene('resolution', ({ root, sent, D }) => cards(root, sent, [['e3', 0, 'Psalm 13:1', 2, -0.25, 0.35], ['e3', 1, 'Psalm 13:5', 4, -0.25]], D));
  scene('friends', ({ root, sent }) => { scrim(root, 700); const h = S.title(root, { text: 'She isn’t praying alone anymore.', lines: ['She isn’t praying', 'alone anymore.'], x: 540, y: 300, size: 84, maxW: 960, color: '#fff2c8' }); return u => h.update(u - sent('e4', 1, -0.1), 99, 0.12); });
  scene('ending', () => () => {});
  scene('send', ({ root }) => {
    scrim(root, 900);
    const cta = S.label(root, { text: '▶  Watch the full video', size: 48, bg: '#fbf3e4' });
    return u => { cta.update(u - 0.2, 540, 420, 99); };
  }, 0.3);
  captions();
})();
