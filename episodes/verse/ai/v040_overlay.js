// Verse in Context v040 (2027-01-01, Jesus question-title batch): Mark 10:13–16, the children. Frame 0: a stern disciple pushing a mother and her little child away (ch1).
// Big 2-line question hook title from frame 0; the series tag waits until 2.5 s (tagIn). THE VERSE main card; silentEnd.
// The 10:14 card sits low (y 1290), below Jesus' face: at y 900 it covered his face while the children run into his arms (ch3).
VERSE_SHORT({
  ref: 'Mark 10:13–16',
  numFont: true,
  silentEnd: true,
  tagIn: 2.5,
  hook: { lines: ['Why was Jesus', 'angry?'], size: 92, y: 1250, shrink: 2.6 },
  cards: [
    { ref: 'Mark 10:14', src: 'MAR 10:14', main: true, size: 56, y: 1290, t0: (w, b) => w(/^Allow$/, b('c3').start) - 0.3, t1: (w, b) => b('c3').end + 0.35 },
  ],
});
