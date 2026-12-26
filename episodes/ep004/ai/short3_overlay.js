// ep004 Short 3, "3 things to do when you keep failing at the same thing"
(function () {
  const { scene, scrim, headline, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: 'Same failure, again?', lines: ['Same failure,', 'again?'], x: 540, y: 300, size: 110, maxW: 960, color: '#fbf3e4' }); return u => h.update(u - 0.2, 99, 0.12); }, 0.0);
  const step = (id, n, text) => scene(id, ({ root }) => { scrim(root, 640, 0.55); const a = headline(root, n, 200, 120, '#f2c14e'), b = headline(root, text, 360, 78, '#fbf3e4'); return u => { a.update(u - 0.1, 99, 0.12); b.update(u - 0.9, 99, 0.12); }; });
  step('step1', '1', 'Confess it honestly'); step('step2', '2', 'Plan your way out'); step('step3', '3', 'Don’t fight it alone');
  scene('send', ({ root }) => {
    scrim(root, 900);
    const h = headline(root, 'Addiction, or anyone in danger? Get help now.', 330, 66, '#fff2c8');
    const cta = S.label(root, { text: '▶  Watch the full video', size: 48, bg: '#fbf3e4' });
    return u => { h.update(u - 0.2, 99, 0.12); cta.update(u - 0.8, 540, 560, 99); };
  }, 0.3);
  captions();
})();
