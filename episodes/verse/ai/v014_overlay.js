// Verse in Context v014, 2 Kings 5:1–14 (story Short; Elijah & Elisha, Part 2 of 3). The top kicker is the series marker
// (cfg.kicker); the end card matches the send line (v014.json "endcard": "Part 3: Elisha and a borrowed ax" + "Follow for
// more"). The hook label is the spoken first line ('People with no names'), not scripture. Labels (style "label"): 2KI 5:1,
// 5:3 and 5:10; full cards for 2KI 5:13 and 5:14 (THE VERSE). QC 2026-12-10: the script's 'high, y 560' put the 5:14 card over
// Naaman's face in z8 (his face fills the upper third), so it sits low at y 1620, over the water: face and raised hand stay visible.
VERSE_SHORT({
  ref: '2 Kings 5:1–14',
  kicker: 'ELIJAH & ELISHA · 2 of 3',
  hook: { lines: ['People with', 'no names'], label: true, shrink: 2.9 },
  cards: [
    { ref: '2 Kings 5:1', src: '2KI 5:1', label: true, t0: (w, b) => w(/^but$/, b('u2').start) - 0.2, t1: (w, b) => b('u2').sentences[1].start - 0.1 },
    { ref: '2 Kings 5:3', src: '2KI 5:3', label: true, t0: (w, b) => w(/^would$/, b('u2').sentences[1].start) - 0.2, t1: (w, b) => b('u2').end + 0.35 },
    { ref: '2 Kings 5:10', src: '2KI 5:10', label: true, size: 44, t0: (w, b) => w(/^Go$/, b('u3').sentences[1].start) - 0.2, t1: (w, b) => b('u3').end + 0.35 },
    { ref: '2 Kings 5:13', src: '2KI 5:13', t0: (w, b) => w(/^if$/, b('u4').sentences[1].start) - 0.3, t1: (w, b) => b('u4').end + 0.35 },
    { ref: '2 Kings 5:14', src: '2KI 5:14', main: true, y: 1620, t0: (w, b) => w(/^his$/, b('u5').start) - 0.3, t1: (w, b) => b('u5').end + 0.35 },
  ],
});
