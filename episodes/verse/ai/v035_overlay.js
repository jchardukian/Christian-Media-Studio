// Verse in Context v035 (2026-12-26, Jesus batch): Luke 19:5–10, Zacchaeus. Frame 0 is a TRUE close-up of a grumbling onlooker
// with the Jericho crowd behind (zc1). Big hook title 'They all / grumbled' from frame 0, clear of the face; the series tag waits
// until 2.5 s (tagIn). 19:7 and 19:8 are spoken only (captions); THE VERSE (19:10) over Jesus smiling (zc5). silentEnd.
VERSE_SHORT({
  ref: 'Luke 19:5–10',
  numFont: true,
  silentEnd: true,
  tagIn: 2.5,
  hook: { lines: ['They all', 'grumbled'], size: 104, y: 1250, shrink: 2.6 },
  cards: [
    { ref: 'Luke 19:10', src: 'LUK 19:10', main: true, size: 62, y: 900, t0: (w, b) => w(/^the$/, b('z4').start) - 0.3, t1: (w, b) => b('z4').end + 0.35 },
  ],
});
