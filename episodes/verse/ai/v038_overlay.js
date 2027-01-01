// Verse in Context v038 (2027-01-01, Jesus question-title batch): Mark 5:25–34, the woman in the crowd. Frame 0: the desperate woman squeezed in the pressing crowd (wt1).
// Big 2-line question hook title from frame 0; the series tag waits until 2.5 s (tagIn). THE VERSE main card; silentEnd.
// The 5:34 card sits low (y 1290), below Jesus' face (wt5 is framed high, so at y 900 it covered his face).
VERSE_SHORT({
  ref: 'Mark 5:25–34',
  numFont: true,
  silentEnd: true,
  tagIn: 2.5,
  hook: { lines: ['Who touched', 'me?'], size: 104, y: 1250, shrink: 2.6 },
  cards: [
    { ref: 'Mark 5:34', src: 'MAR 5:34', main: true, size: 72, y: 1290, t0: (w, b) => w(/^Daughter,$/, b('w5').start) - 0.3, t1: (w, b) => b('w5').end + 0.35 },
  ],
});
