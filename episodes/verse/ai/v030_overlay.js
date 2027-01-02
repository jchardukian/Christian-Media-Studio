// Verse in Context v030 (2026-12-23, new-format batch): Matthew 5:38–39, re-angling 'Judge Not': What Jesus Said Next. Big hook
// title from frame 0 over the raised fist (ey1); every digit in Nunito. 5:38 spoken only (captions); THE VERSE (5:39) over ey3
// (the angry man lowering his fist). silentEnd.
VERSE_SHORT({
  ref: 'Matthew 5:38–39',
  numFont: true,
  silentEnd: true,
  hook: { lines: ['‘An eye for an eye’', 'What Jesus said next'], size: 76, y: 1250, shrink: 3.0 },
  cards: [
    { ref: 'Matthew 5:39', src: 'MAT 5:39', main: true, size: 54, y: 900, t0: (w, b) => b('b4').start - 0.3, t1: (w, b) => b('b4').end + 0.35 },
  ],
});
