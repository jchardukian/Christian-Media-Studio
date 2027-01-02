// ep004 Short 2, "Paul wrote: 'What I hate, that I do'"
(function () {
  const { scene, scrim, headline, card, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: '“What I hate, that I do”', lines: ['“What I hate,', 'that I do”'], x: 540, y: 300, size: 104, maxW: 960, color: '#fbf3e4' }); return u => h.update(u - 0.2, 99, 0.12); }, 0.0);
  scene('paul', ({ root, word, D }) => card(root, 'r2', 'Romans 7:15', word(/^practice/, -0.6), Math.min(D, 5.3)));
  scene('point', ({ root, sent }) => { scrim(root, 700); const h = headline(root, 'Keep fighting it, as someone who is loved.', 330, 80, '#fff2c8'); return u => h.update(u - sent('r4', 1, -0.1), 99, 0.12); });
  scene('send', ({ root }) => {
    scrim(root, 900);
    const cta = S.label(root, { text: '▶  Watch the full video', size: 48, bg: '#fbf3e4' });
    return u => { cta.update(u - 0.2, 540, 420, 99); };
  }, 0.3);
  captions();
})();
