// Verse in Context v005, Romans 8:28 (the hook title's leading "…" is styling: the quote starts mid-verse)
const ROM_AND = (w, b) => w(/^and$/, b('r2').start);          // "…within ourselves, and the Spirit…": card hand-over
VERSE_SHORT({
  ref: 'Romans 8:28',
  hook: { lines: ['“…all things', 'work together', 'for good”'], size: 116, y: 760, shrink: 2.5 },
  cards: [
    { ref: 'Romans 8:23', text: 'even we ourselves groan within ourselves', t0: (w, b) => w(/^even$/, b('r2').start) - 0.3, t1: (w, b) => ROM_AND(w, b) - 0.6 },
    { ref: 'Romans 8:26', text: 'the Spirit also helps our weaknesses', t0: (w, b) => ROM_AND(w, b) - 0.2, t1: (w, b) => b('r2').end + 0.3 },
    { ref: 'Romans 8:28', main: true, text: 'We know that all things work together for good for those who love God, for those who are called according to his purpose.',
      t0: (w, b) => w(/^We$/, b('r3').start) - 0.3, t1: (w, b) => b('r3').end + 0.3 },
    { ref: 'Romans 8:29', text: 'to be conformed to the image of his Son', t0: (w, b) => w(/^to$/, b('r4').start) - 0.3, t1: (w, b) => b('r4').end + 0.3 },
  ],
});
