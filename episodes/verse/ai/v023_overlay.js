// Verse in Context v023 (2026-12-18, Leper Part 2): Mark 1:43–45, sequel to v008. Big hook title from frame 0 (y 1250, clear of the
// captions) under Jesus on the road; kicker 'VERSE IN CONTEXT · PART 2' for the whole video; every digit in Nunito (numFont).
// Label for 1:44 (whole verse, low, over the blurred foreground of k3), the main card for 1:45 (THE VERSE, low, so Jesus stays
// visible), the second 1:45 label high over the wilderness sky. silentEnd: the end card is silent and follows the last line.
VERSE_SHORT({
  ref: 'Mark 1:43–45',
  kicker: 'VERSE IN CONTEXT · PART 2',
  numFont: true,
  silentEnd: true,
  hook: { lines: ['After one healing, Jesus', 'couldn’t openly enter a town'], size: 70, y: 1250, shrink: 3.2 },
  cards: [
    { ref: 'Mark 1:44', src: 'MAR 1:44', label: true, size: 42, y: 1440, t0: (w, b) => w(/^See$/, b('p3').start - 0.4) - 0.2, t1: (w, b) => b('p3').end + 0.3 },
    { ref: 'Mark 1:45', src: 'MAR 1:45', main: true, size: 56, y: 1400, t0: (w, b) => w(/^So$/, b('p5').start - 0.4) - 0.3, t1: (w, b) => b('p5').end + 0.35 },
    { ref: 'Mark 1:45', src: 'MAR 1:45#2', label: true, size: 46, y: 520, t0: (w, b) => w(/^People$/, b('p9').start - 0.4) - 0.2, t1: (w, b) => b('p9').end + 0.3 },
  ],
});
