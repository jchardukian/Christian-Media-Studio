// ep004 Short 4 (extra, draft), Marcus: "No more yelling" -> new every morning (re-cut from the long-form)
(function () {
  const { scene, scrim, headline, cards, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: 'His promise: no more yelling', lines: ['His promise:', 'no more yelling'], x: 540, y: 300, size: 100, maxW: 960, color: '#fbf3e4' }); return u => h.update(u - 0.2, 99, 0.12); }, 0.0);
  scene('fail', ({ root, sent }) => { scrim(root, 700); const h = S.title(root, { text: 'Is God getting tired of me?', lines: ['Is God getting', 'tired of me?'], x: 540, y: 300, size: 92, maxW: 960, color: '#f2c14e' }); return u => h.update(u - sent('m2', 3, -0.1), 99, 0.12); });
  scene('resolution', ({ root, sent }) => { scrim(root, 700); const h = headline(root, 'Start again tomorrow.', 330, 92, '#fff2c8'); return u => h.update(u - sent('m3', 3, -0.1), 99, 0.12); });
  scene('ending', ({ root, sent, word, D }) => {
    const c = cards(root, sent, [['m4', 0, 'Lamentations 3:22', 0, word(/^mercies/, -0.55) - sent('m4', 0), 0.2], ['m4', 1, 'Lamentations 3:23', 1, -0.15, 0.15]], D);
    const s = scrim(root, 700); s.setAttribute('opacity', 0);
    const h = headline(root, 'New every morning.', 330, 96, '#f2c14e');
    return u => { c(u); const t = sent('m4', 3, -0.1); s.setAttribute('opacity', Math.min(1, Math.max(0, (u - t) / 0.3))); h.update(u - t, 99, 0.12); };
  });
  scene('send', ({ root }) => {
    scrim(root, 900);
    const cta = S.label(root, { text: '▶  Watch the full video', size: 48, bg: '#fbf3e4' });
    return u => { cta.update(u - 0.2, 540, 420, 99); };
  }, 0.3);
  captions();
})();
