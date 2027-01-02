// ep003 Short 3, "3 things to do when God seems silent"
(function () {
  const { scene, scrim, headline, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: '3 things to do when God seems silent', lines: ['3 things to do when', 'God seems silent'], x: 540, y: 300, size: 92, maxW: 960, color: '#fbf3e4' }); return u => h.update(u - 0.2, 99, 0.12); }, 0.0);
  const step = (id, n, text) => scene(id, ({ root }) => { scrim(root, 640, 0.55); const a = headline(root, n, 200, 120, '#f2c14e'), b = headline(root, text, 360, 78, '#fbf3e4'); return u => { a.update(u - 0.1, 99, 0.12); b.update(u - 0.9, 99, 0.12); }; });
  step('one', '1', 'Pray honestly'); step('two', '2', 'Keep a record'); step('three', '3', 'Don’t wait alone');
  scene('send', ({ root }) => {
    scrim(root, 900);
    const h = headline(root, 'Feeling hopeless? Talk to a doctor or counselor too.', 330, 66, '#fff2c8');
    const cta = S.label(root, { text: '▶  Watch the full video', size: 48, bg: '#fbf3e4' });
    return u => { h.update(u - 0.2, 99, 0.12); cta.update(u - 0.8, 540, 560, 99); };
  }, 0.3);
  captions();
})();
