// Verse in Context v005 HOOK RE-EDIT (2026-12-22): Romans 8:28. Opens on the twist (spoken "The verse on sympathy cards was
// written in a chapter about suffering.") with a big hook title from frame 0 over the moving e1 clip (a woman reading a
// sympathy card), low, below her face; no scripture card in the hook. Then a short beat r1 with a label card for the 8:28
// words; the rest (8:23, 8:26, THE VERSE 8:28, 8:29) as in v005_overlay.js.
const ROM_AND = (w, b) => w(/^and$/, b('r2').start);          // "…within ourselves, and the Spirit…": card hand-over
VERSE_SHORT({
  ref: 'Romans 8:28',
  numFont: true,
  hook: { lines: ['Written in a chapter', 'about suffering'], size: 84, y: 1320, shrink: 3.0 },
  cards: [
    { ref: 'Romans 8:28', text: '…all things work together for good …', label: true, size: 54, y: 1330,
      t0: (w, b) => w(/^all$/, b('r1').start) - 0.2, t1: (w, b) => b('r1').end + 0.25 },
    { ref: 'Romans 8:23', text: 'even we ourselves groan within ourselves', t0: (w, b) => w(/^even$/, b('r2').start) - 0.3, t1: (w, b) => ROM_AND(w, b) - 0.6 },
    { ref: 'Romans 8:26', text: 'the Spirit also helps our weaknesses', t0: (w, b) => ROM_AND(w, b) - 0.2, t1: (w, b) => b('r2').end + 0.3 },
    { ref: 'Romans 8:28', main: true, text: 'We know that all things work together for good for those who love God, for those who are called according to his purpose.',
      t0: (w, b) => w(/^We$/, b('r3').start) - 0.3, t1: (w, b) => b('r3').end + 0.35 },
    { ref: 'Romans 8:29', text: 'to be conformed to the image of his Son', t0: (w, b) => w(/^to$/, b('r4').start) - 0.3, t1: (w, b) => b('r4').end + 0.3 },
  ],
});
