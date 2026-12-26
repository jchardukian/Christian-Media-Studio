// Verse in Context v013 ~20 s CUT (2026-12-23, $0 test): 2 Kings 6:1–7 (Elijah & Elisha, Part 3 of 3). Big hook title from
// frame 0 (low, y 1250, over the river below the swing in t4); the series marker as the kicker; every digit in Nunito
// (numFont). THE VERSE is 2KI 6:5 'Alas, my master! For it was borrowed.' (low, y 1560, so the man's face in t1 stays
// visible, as in v013); 2KI 6:6 'made the iron float.' is a label, low (y 1620, in the captions' place, below the
// iron): no dimming, and Elisha's face (top of t7, framed wide) and the floating iron (t6, t7) stay in full view.
VERSE_SHORT({
  ref: '2 Kings 6:1–7',
  kicker: 'ELIJAH & ELISHA · 3 of 3',
  numFont: true,
  hook: { lines: ['A borrowed', 'ax head'], size: 104, y: 1250, shrink: 2.6 },
  cards: [
    { ref: '2 Kings 6:5', src: '2KI 6:5', main: true, y: 1560, t0: (w, b) => w(/^Alas/, b('s2').start) - 0.3, t1: (w, b) => b('s2').end + 0.35 },
    { ref: '2 Kings 6:6', src: '2KI 6:6', label: true, y: 1620, t0: (w, b) => w(/^made$/, b('s3').start) - 0.2, t1: (w, b) => b('s3').end + 0.3 },
  ],
});
