// ep001 Short 3, "What if they never apologize?"
(function () {
  const { scene, scrim, headline, card, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = headline(root, 'What if they never apologize?', 300, 100); return u => h.update(u - 0.3, 99, 0.12); }, 0.0);
  scene('cross', ({ root, word, D }) => card(root, 'c2', 'Luke 23:34', word(/^Father/, -0.2), D));
  scene('mark', ({ root, sent, word, D }) => {
    scrim(root, 560, 0.5);
    const note = S.label(root, { text: 'Some early manuscripts omit Luke 23:34', size: 40 });
    const f = card(root, 'c3', 'Mark 11:25', word(/^Whenever/, -0.2), D); const tn = sent('c3', 0, -0.1), tw = word(/^Whenever/, -0.2);
    return u => { note.update(u - tn, 540, 260, tw - tn); if (u < tn || u > tw) note.g.setAttribute('opacity', 0); f(u); };
  });
  scene('apart', ({ root, sent }) => {
    scrim(root, 820);
    const a = headline(root, 'Revenge isn’t ours to take.', 250, 78, '#fff2c8');
    const b = headline(root, 'Releasing the debt ≠ trusting them again', 470, 70, '#f2c14e');
    return u => { a.update(u - sent('c4', 1, 0.2), 99, 0.12); b.update(u - sent('c4', 1, 3.2), 99, 0.12); };
  });
  scene('send', ({ root, sent }) => {
    scrim(root, 900);
    const h = headline(root, 'You can let go, even without an apology.', 380, 80);
    const cta = S.label(root, { text: '▶  Watch the full story', size: 48, bg: '#fbf3e4' });
    const t = sent('c5', 1, -0.2);
    return u => { h.update(u - 0.1, 99, 0.12); cta.update(u - t, 540, 660, 99); if (u < t) cta.g.setAttribute('opacity', 0); };
  }, 0.3);
  captions();
})();
