// Verse in Context v007, 1 Samuel 17 (story Short). The hook title is a spoken line, not scripture, so no quotation marks.
// Cards name their script ref (src) and show its display_text: 17:28 starts and ends mid-verse, 17:33 ends mid-verse.
VERSE_SHORT({
  ref: '1 Samuel 17:28–37',
  hook: { lines: ['David’s first giant', 'wasn’t Goliath'], size: 100, y: 760, shrink: 2.9 },
  cards: [
    { ref: '1 Samuel 17:28', src: '1SA 17:28', t0: (w, b) => w(/^With$/, b('h2').start) - 0.3, t1: (w, b) => b('h2').end + 0.3 },
    { ref: '1 Samuel 17:33', src: '1SA 17:33', t0: (w, b) => w(/^You$/, b('h4').start) - 0.3, t1: (w, b) => b('h4').end + 0.3 },
    { ref: '1 Samuel 17:37', src: '1SA 17:37', main: true, t0: (w, b) => w(/^The$/, b('h5').start) - 0.3, t1: (w, b) => b('h5').end + 0.35 },
  ],
});
