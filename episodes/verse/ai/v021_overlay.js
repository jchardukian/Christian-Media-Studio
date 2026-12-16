// Verse in Context v021 (2026-12-16, the Nazareth cliff): Luke 4:16–30. Big hook title from frame 0 (y 1200, clear of the captions) over the
// crowd, below Jesus' face. Full card only for 4:30 (THE VERSE, low, so Jesus' face stays visible as he walks through them);
// labels for 4:18 (low, under the reader), 4:21 and 4:22 (high, over the synagogue wall) and 4:29 (low, under the hilltop).
VERSE_SHORT({
  ref: 'Luke 4:16–30',
  hook: { lines: ['His own hometown tried to', 'throw Jesus off a cliff'], size: 72, y: 1200, shrink: 3.0 },
  cards: [
    { ref: 'Luke 4:18', src: 'LUK 4:18', label: true, size: 46, y: 1600, t0: (w, b) => w(/^The$/, b('h2').start - 0.4) - 0.2, t1: (w, b) => b('h2').end + 0.3 },
    { ref: 'Luke 4:21', src: 'LUK 4:21', label: true, size: 46, y: 520, t0: (w, b) => w(/^Today/, b('h3').start - 0.4) - 0.2, t1: (w, b) => b('h3').end + 0.3 },
    { ref: 'Luke 4:22', src: 'LUK 4:22', label: true, size: 46, y: 520, t0: (w, b) => w(/^Isn/, b('h4').start - 0.4) - 0.2, t1: (w, b) => b('h4').end + 0.3 },
    { ref: 'Luke 4:29', src: 'LUK 4:29', label: true, size: 46, y: 1600, t0: (w, b) => w(/^led$/, b('h7').start - 0.4) - 0.2, t1: (w, b) => b('h7').end + 0.3 },
    { ref: 'Luke 4:30', src: 'LUK 4:30', main: true, y: 1400, t0: (w, b) => w(/^But$/, b('h8').start - 0.4) - 0.3, t1: (w, b) => b('h8').end + 0.35 },
  ],
});
