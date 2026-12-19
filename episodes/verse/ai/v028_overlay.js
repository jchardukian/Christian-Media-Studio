// Verse in Context v028 (2026-12-19, Elijah Part 2): 1 Kings 19:11–13, sequel to v017. Big two-line hook title from frame 0
// (y 1250, clear of the captions, below Elijah's face in el1); kicker 'VERSE IN CONTEXT · PART 2' for the whole video; every
// digit in Nunito (numFont). 1KI 19:11 is spoken only (captions). THE VERSE (1KI 19:12) mid-frame over the still, burnt slope
// (el6); the 1KI 19:13 label (whole clause) high over the cave roof and evening sky of el8, so Elijah stays visible. silentEnd:
// the end card is silent and follows the last line.
VERSE_SHORT({
  ref: '1 Kings 19:11–13',
  kicker: 'VERSE IN CONTEXT · PART 2',
  numFont: true,
  silentEnd: true,
  hook: { lines: ['A wind tore the mountains.', 'God wasn’t in it.'], size: 76, y: 1250, shrink: 3.5 },
  cards: [
    { ref: '1 Kings 19:12', src: '1KI 19:12', main: true, size: 58, y: 940, t0: (w, b) => w(/^After$/, b('w5').start - 0.4) - 0.3, t1: (w, b) => b('w5').end + 0.35 },
    { ref: '1 Kings 19:13', src: '1KI 19:13', label: true, size: 44, y: 500, t0: (w, b) => w(/^When$/, b('w7').start) - 0.2, t1: (w, b) => b('w7').end + 0.3 },
  ],
});
