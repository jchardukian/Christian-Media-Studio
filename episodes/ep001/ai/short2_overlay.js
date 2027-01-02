// ep001 Short 2, "What forgiveness is NOT"
(function () {
  const { scene, scrim, headline, captions } = SN;
  const NOT = (root, items, y0) => items.map((t, i) => S.title(root, { text: '✕  ' + t, x: 540, y: y0 + i * 112, size: 66, maxW: 980, color: '#f2c14e' }));
  const head = root => headline(root, 'Forgiveness is NOT…', 230, 96, '#fff2c8');
  scene('hook', ({ root }) => { scrim(root, 640, 0.5); const h = headline(root, 'Why can’t I let it go?', 300, 104); return u => h.update(u - 0.5, 99, 0.12); }, 0.0);
  scene('not1', ({ root, sent }) => { scrim(root, 900); const h = head(root); const [a] = NOT(root, ['pretending it didn’t hurt'], 380); return u => { h.update(u - 0.1, 99, 0.12); a.update(u - sent('a2', 1, -0.1), 99, 0.12); }; });
  scene('not2', ({ root }) => { scrim(root, 900); const h = head(root); const [a, b] = NOT(root, ['pretending it didn’t hurt', 'saying it was okay'], 380); return u => { h.update(9, 99, 0.12); a.update(9, 99, 0.12); b.update(u - 0.2, 99, 0.12); }; }, 0.15);
  scene('not3', ({ root }) => { scrim(root, 1000); const h = head(root); const [a, b, c] = NOT(root, ['pretending it didn’t hurt', 'saying it was okay', 'trusting them again'], 380); return u => { h.update(9, 99, 0.12); a.update(9, 99, 0.12); b.update(9, 99, 0.12); c.update(u - 0.2, 99, 0.12); }; }, 0.15);
  scene('not4', ({ root, sent }) => { scrim(root, 1100); const h = head(root); const it = NOT(root, ['pretending it didn’t hurt', 'saying it was okay', 'trusting them again', 'forgetting'], 380); const d = headline(root, 'It’s a decision about the debt.', 900, 70, '#fff2c8'); const td = sent('a5', 1, 0); return u => { h.update(9, 99, 0.12); it.forEach((x, i) => x.update(i < 3 ? 9 : u - 0.2, 99, 0.12)); d.update(u - td, 99, 0.12); }; }, 0.15);
  scene('send', ({ root, sent }) => {
    scrim(root, 900);
    const h = headline(root, 'The full story + 4 practical steps', 380, 74);
    const cta = S.label(root, { text: '▶  Watch the full story', size: 48, bg: '#fbf3e4' });
    return u => { h.update(u - 0.1, 99, 0.12); cta.update(u - 0.8, 540, 660, 99); if (u < 0.8) cta.g.setAttribute('opacity', 0); };
  }, 0.3);
  captions();
})();
