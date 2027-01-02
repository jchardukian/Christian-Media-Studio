// Verse in Context v031_f (2026-12-25, first-frame re-edit of v031: the series tag waits until 2.5 s; see shots.py VARIANT _f). Was v031 (2026-12-23): 1 Timothy 6:6–10. Big hook title 'Not in / the Bible' from frame 0 over
// the spilling coins (mo1); every digit in Nunito. THE VERSE (6:10) over the merchant clutching his bag (mo3); the 6:6 label low,
// under Paul's face (mo5). silentEnd.
VERSE_SHORT({
  ref: '1 Timothy 6:6–10',
  numFont: true,
  silentEnd: true,
  tagIn: 2.5,
  hook: { lines: ['Not in', 'the Bible'], size: 104, y: 1250, shrink: 3.2 },   // as v031: lower collides with the captions; on the hands/coins, clear of the face
  cards: [
    { ref: '1 Timothy 6:10', src: '1TI 6:10', main: true, size: 62, y: 900, t0: (w, b) => w(/^For$/, b('c2').start) - 0.3, t1: (w, b) => b('c2').end + 0.35 },
    { ref: '1 Timothy 6:6', src: '1TI 6:6', label: true, size: 54, y: 1480, t0: (w, b) => w(/^But$/, b('c4').start) - 0.2, t1: (w, b) => b('c4').end + 0.3 },
  ],
});
