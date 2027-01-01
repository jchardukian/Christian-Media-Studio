// Verse in Context v039 (2027-01-01, Jesus question-title batch): John 8:57–59, the stones in the temple. Frame 0: an enraged man raising a stone (st1).
// Big 2-line question hook title from frame 0; the series tag waits until 2.5 s (tagIn). THE VERSE main card; silentEnd.
VERSE_SHORT({
  ref: 'John 8:57–59',
  numFont: true,
  silentEnd: true,
  tagIn: 2.5,
  hook: { lines: ['Why the', 'stones?'], size: 104, y: 1250, shrink: 2.6 },
  cards: [
    { ref: 'John 8:58', src: 'JOH 8:58', main: true, size: 72, y: 900, t0: (w, b) => w(/^before$/, b('s2').start) - 0.3, t1: (w, b) => b('s2').end + 0.35 },
  ],
});
