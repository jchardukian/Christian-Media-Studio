// Verse in Context v012 ~20 s CUT (2026-12-23, $0 test): 1 Kings 19:1–8 (Elijah & Elisha, Part 1 of 3). Big hook title from
// frame 0 (low, y 1250, under Elijah's face in r1; the spoken hook is not scripture, so no quotation marks); the series marker
// as the kicker for the whole video; every digit in Nunito (numFont). THE VERSE is 1KI 19:4 (low, y 1500: Elijah sinking under
// the bush, then his bowed face, stay visible, as in v012); 1KI 19:5 'Arise and eat!' is a label (no dimming, so the angel's
// touch and words stay in full view) at y 1060, between the angel's hand and Elijah's eyes, as in v012.
VERSE_SHORT({
  ref: '1 Kings 19:1–8',
  kicker: 'ELIJAH & ELISHA · 1 of 3',
  numFont: true,
  hook: { lines: ['Elijah asked', 'to die'], size: 104, y: 1250, shrink: 2.6 },
  cards: [
    { ref: '1 Kings 19:4', src: '1KI 19:4', main: true, y: 1500, t0: (w, b) => w(/^It$/, b('q2').start) - 0.3, t1: (w, b) => b('q2').end + 0.35 },
    { ref: '1 Kings 19:5', src: '1KI 19:5', label: true, y: 1060, t0: (w, b) => w(/^Arise$/, b('q3').start) - 0.2, t1: (w, b) => b('q3').end + 0.3 },
  ],
});
