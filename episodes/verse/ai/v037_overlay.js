// Verse in Context v037 (2027-01-01, Jesus question-title batch): John 18:3–8, the arrest in the olive grove. Frame 0: the torch-lit soldiers marching in (ar1).
// Big 2-line question hook title from frame 0; the series tag waits until 2.5 s (tagIn). THE VERSE main card; silentEnd.
VERSE_SHORT({
  ref: 'John 18:3–8',
  numFont: true,
  silentEnd: true,
  tagIn: 2.5,
  hook: { lines: ['Why did they', 'fall down?'], size: 96, y: 1250, shrink: 2.6 },
  cards: [
    { ref: 'John 18:8', src: 'JOH 18:8', main: true, size: 64, y: 900, t0: (w, b) => w(/^If$/, b('a5').start) - 0.3, t1: (w, b) => b('a5').end + 0.35 },
  ],
});
