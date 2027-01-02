// Verse in Context v004 HOOK RE-EDIT (2026-12-22): Matthew 18:20. Opens on the twist (spoken "'where two or three are
// gathered' is usually quoted about small prayer meetings. But look at what comes right before.") with a big hook title from
// frame 0 over the moving d1 clip (three people praying in a kitchen), high over the cabinets so the faces stay clear; no
// scripture card in the hook (18:20 is quoted in full under THE VERSE card in g3). Cards and the safety note as in v004_overlay.js.
VERSE_SHORT({
  ref: 'Matthew 18:20',
  numFont: true,
  hook: { lines: ['Look at what comes', 'right before'], size: 92, y: 600, shrink: 3.0 },
  cards: [
    { ref: 'Matthew 18:16', text: 'at the mouth of two or three witnesses every word may be established.',
      t0: (w, b) => w(/^at$/, b('g2').start) - 0.3, t1: (w, b) => b('g2').end + 0.3 },
    { ref: 'Matthew 18:20', main: true, text: 'For where two or three are gathered together in my name, there I am in the middle of them.',
      t0: (w, b) => w(/^For$/, b('g3').start) - 0.3, t1: (w, b) => b('g3').end + 0.35 },
  ],
  notes: [
    { text: 'If someone has harmed you, this isn’t a rule to face them alone. Get safe, and get help.',
      lines: ['If someone has harmed you,', 'this isn’t a rule to face them alone.', 'Get safe, and get help.'],
      t0: (w, b) => b('g2').start + 0.2, t1: (w, b) => b('g2').end + 0.6 },
  ],
});
