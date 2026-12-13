// Verse in Context v018 (2026-12-13 re-cut of the v011/v015 footage, Epiphany): Matthew 2:1–16 with Luke 2:16. Big twist
// hook title from frame 0 ('The Bible never puts / the wise men at the manger', revised 2026-12-13); full cards for LUK 2:16 (high, the baby stays visible),
// MAT 2:2 (low) and MAT 2:11 (THE VERSE).
VERSE_SHORT({
  ref: 'Matthew 2:1–16',
  hook: { lines: ['The Bible never puts', 'the wise men at the manger'], size: 88, shrink: 2.9 },
  cards: [
    { ref: 'Luke 2:16', src: 'LUK 2:16', y: 560, t0: (w, b) => w(/^lying$/, b('h2').start) - 0.3, t1: (w, b) => b('h2').end + 0.35 },
    { ref: 'Matthew 2:2', src: 'MAT 2:2', y: 1330, t0: (w, b) => w(/^Where$/, b('h3').start) - 0.3, t1: (w, b) => b('h3').end + 0.35 },
    { ref: 'Matthew 2:11', src: 'MAT 2:11', main: true, t0: (w, b) => w(/^They$/, b('h5').start) - 0.3, t1: (w, b) => b('h5').end + 0.35 },
  ],
});
