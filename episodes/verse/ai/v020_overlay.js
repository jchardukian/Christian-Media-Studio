// Verse in Context v020 (2026-12-16, Aaron's rod before Pharaoh): Exodus 7:8–13 (+ 8:19). Big hook title from frame 0, high
// (y 520) so the snakes on the floor stay clear. Full card only for 7:12 (THE VERSE, high, over the palace above the snakes);
// labels for 7:9 (low), 7:10 (high), 7:11 (over the magicians' robes), 7:13 (low, under Pharaoh's face) and 8:19 (high).
VERSE_SHORT({
  ref: 'Exodus 7:8–13',
  hook: { lines: ['Pharaoh’s magicians copied', 'Aaron’s miracle. Then his', 'rod swallowed theirs'], size: 68, y: 520, shrink: 4.6 },
  cards: [
    { ref: 'Exodus 7:9', src: 'EXO 7:9', label: true, size: 46, y: 1600, t0: (w, b) => w(/^Pharaoh$/, b('h2').start) - 0.2, t1: (w, b) => b('h2').end + 0.3 },
    { ref: 'Exodus 7:10', src: 'EXO 7:10', label: true, size: 46, y: 520, t0: (w, b) => w(/^Aaron$/, b('h3').start) - 0.2, t1: (w, b) => b('h3').end + 0.3 },
    { ref: 'Exodus 7:11', src: 'EXO 7:11', label: true, size: 46, y: 1480, t0: (w, b) => w(/^They$/, b('h4').start) - 0.2, t1: (w, b) => b('h4').end + 0.3 },
    { ref: 'Exodus 7:12', src: 'EXO 7:12', main: true, y: 560, t0: (w, b) => w(/^they$/, b('h5').start) - 0.3, t1: (w, b) => b('h5').end + 0.35 },
    { ref: 'Exodus 7:13', src: 'EXO 7:13', label: true, size: 46, y: 1560, t0: (w, b) => w(/^Pharaoh/, b('h6').start) - 0.2, t1: (w, b) => b('h6').end + 0.3 },
    { ref: 'Exodus 8:19', src: 'EXO 8:19', label: true, size: 46, y: 520, t0: (w, b) => w(/^told$/, b('h7').start) - 0.2, t1: (w, b) => b('h7').end + 0.1 },
  ],
});
