// Verse in Context v029 (2026-12-23, new-format batch): Mark 5:39–42, Jairus' daughter. Big hook title 'They laughed / at Jesus'
// from frame 0 over the laughing mourners (ja1); every digit in Nunito (numFont). THE VERSE (5:41) from 'He took her hand' over
// ja3; 5:39, 5:40 and 5:42 are spoken only (captions), so nothing covers her rising. silentEnd: the end card follows the last line.
VERSE_SHORT({
  ref: 'Mark 5:39–42',
  numFont: true,
  silentEnd: true,
  hook: { lines: ['They laughed', 'at Jesus'], size: 96, y: 1250, shrink: 2.6 },
  cards: [
    { ref: 'Mark 5:41', src: 'MAR 5:41', main: true, size: 64, y: 900, t0: (w, b) => b('a4').start - 0.25, t1: (w, b) => b('a4').end + 0.3 },
  ],
});
