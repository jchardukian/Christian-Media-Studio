// Verse in Context v036 (2026-12-26, Jesus batch): Mark 2:15–17. Frame 0 is a TRUE close-up of a scowling Pharisee with Jesus at
// a meal with tax collectors behind him (gh1). Big hook title 'Not in / the Bible' from frame 0, clear of the face; the series tag
// waits until 2.5 s (tagIn). THE VERSE (2:17) over Jesus speaking (gh4). silentEnd.
VERSE_SHORT({
  ref: 'Mark 2:15–17',
  numFont: true,
  silentEnd: true,
  tagIn: 2.5,
  hook: { lines: ['Not in', 'the Bible'], size: 104, y: 1250, shrink: 2.8 },
  cards: [
    { ref: 'Mark 2:17', src: 'MAR 2:17', main: true, size: 58, y: 900, t0: (w, b) => w(/^Those$/, b('g3').start) - 0.3, t1: (w, b) => b('g3').end + 0.35 },
  ],
});
