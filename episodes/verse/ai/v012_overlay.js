// Verse in Context v012, 1 Kings 19:1–8 (story Short; Elijah & Elisha, Part 1 of 3). The top kicker is the series marker
// (cfg.kicker, opt-in) in place of 'VERSE IN CONTEXT'; the end card matches the send line (v012.json "endcard"). The hook
// label is the spoken first line, not scripture. Both 1KI 19:5 quotes are lower-third labels ('1KI 19:5#2' = the second
// script card with that ref); full cards for 1KI 19:4 and 19:7 (THE VERSE). 'LORD' is spoken 'Lord' (checked by ASR).
VERSE_SHORT({
  ref: '1 Kings 19:1–8',
  kicker: 'ELIJAH & ELISHA · 1 of 3',
  hook: { lines: ['Elijah asked', 'to die'], label: true, shrink: 2.9 },
  cards: [
    { ref: '1 Kings 19:4', src: '1KI 19:4', y: 1330, t0: (w, b) => w(/^It$/, b('q2').sentences[1].start) - 0.3, t1: (w, b) => b('q2').end + 0.35 },
    { ref: '1 Kings 19:5', src: '1KI 19:5', label: true, y: 470, t0: (w, b) => w(/^lay$/, b('q3').sentences[1].start) - 0.2, t1: (w, b) => w(/^an$/, b('q3').sentences[1].start) - 0.45 },
    { ref: '1 Kings 19:5', src: '1KI 19:5#2', label: true, y: 1060, t0: (w, b) => w(/^an$/, b('q3').sentences[1].start) - 0.2, t1: (w, b) => b('q3').end + 0.35 },
    { ref: '1 Kings 19:7', src: '1KI 19:7', main: true, y: 560, t0: (w, b) => w(/^Arise$/, b('q4').sentences[2].start) - 0.3, t1: (w, b) => b('q4').end + 0.35 },
  ],
});
