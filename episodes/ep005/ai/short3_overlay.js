// ep005 Short 3, "3 Things to Do When You Doubt Your Faith"
(function () {
  const { scene, scrim, headline, cards, captions } = SN;
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = S.title(root, { text: 'Doubting your faith?', lines: ['Doubting', 'your faith?'], x: 540, y: 300, size: 110, maxW: 960, color: '#fbf3e4' }); return u => h.update(u - 0.2, 99, 0.12); }, 0.0);
  const head = (root, n, text) => { scrim(root, 640, 0.55); const a = headline(root, n, 200, 120, '#f2c14e'), b = headline(root, text, 360, 74, '#fbf3e4'); return u => { a.update(u - 0.1, 99, 0.12); b.update(u - 0.9, 99, 0.12); }; };
  scene('step1', ({ root, sent, D }) => { const h = head(root, '1', 'Bring it to God honestly'); const c = cards(root, sent, [['d2', 0, 'Mark 9:24', 2, 2.6]], D); return u => { h(u); c(u); }; });
  scene('step2', ({ root, sent }) => {
    const h = head(root, '2', 'Don’t doubt alone');
    const doc = S.label(root, { text: 'A doctor or counselor too', size: 44 });
    const cr = S.label(root, { text: 'In crisis? Call or text 988 (US)', size: 44 }), cr2 = S.label(root, { text: 'or your local emergency number', size: 40 });
    return u => { h(u); const a = sent('d3', 3), b = sent('d3', 4); if (u > a && u < b - 0.1) doc.update(u - a, 540, 560, b - a - 0.1); else doc.g.setAttribute('opacity', 0);
      if (u > b) { cr.update(u - b, 540, 560, 99); cr2.update(u - b - 0.3, 540, 640, 99); } else { cr.g.setAttribute('opacity', 0); cr2.g.setAttribute('opacity', 0); } };
  });
  scene('step3', ({ root }) => head(root, '3', 'Keep looking. Keep showing up.'));
  scene('send', ({ root }) => {
    scrim(root, 900);
    const h = headline(root, 'Is doubt a sin?', 330, 96, '#f2c14e');
    const cta = S.label(root, { text: '▶  Watch the full video', size: 48, bg: '#fbf3e4' });
    return u => { h.update(u - 0.2, 99, 0.12); cta.update(u - 0.6, 540, 500, 99); };
  }, 0.3);
  captions();
})();
