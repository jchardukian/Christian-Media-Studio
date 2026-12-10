// Verse in Context v013, 2 Kings 6:1–7 (story Short; Elijah & Elisha, Part 3 of 3). The top kicker is the series marker
// (cfg.kicker); the end card is v013.json "endcard" ('Follow for more', the last spoken line). The hook label is the spoken
// first words ('A borrowed ax head'), not scripture. Labels: 2KI 6:5 (first part, placed high so the splash stays visible),
// both 2KI 6:6 labels (high, so the rising iron stays visible; '2KI 6:6#2' = the second script card with that ref) and 2KI 6:7;
// one full card, 2KI 6:5 'Alas, my master! For it was borrowed.' (THE VERSE). QC 2026-12-10: the card sits low (y 1560) so the
// man's face (t1) and the four prophets' faces (t5) stay visible; the 6:7 label sits high (y 470) so the lifted iron stays visible. The 6:7 label sits inside the label's “ ”, so
// 'Take it' takes single marks on screen only (as in v008/v012); the script's text (checked by tools/scripture.py) keeps the WEB's.
VERSE_SHORT({
  ref: '2 Kings 6:1–7',
  kicker: 'ELIJAH & ELISHA · 3 of 3',
  hook: { lines: ['A borrowed', 'ax head'], label: true, shrink: 2.9 },
  cards: [
    { ref: '2 Kings 6:5', src: '2KI 6:5', label: true, y: 520, t0: (w, b) => w(/^ax$/, b('s2').sentences[1].start) - 0.2, t1: (w, b) => b('s2').sentences[2].start - 0.05 },
    { ref: '2 Kings 6:5', src: '2KI 6:5#2', main: true, y: 1560, t0: (w, b) => w(/^Alas/, b('s2').sentences[2].start) - 0.3, t1: (w, b) => b('s2').end + 0.35 },
    { ref: '2 Kings 6:6', src: '2KI 6:6', label: true, y: 520, t0: (w, b) => w(/^Where$/, b('s3').start) - 0.2, t1: (w, b) => b('s3').sentences[1].start - 0.05 },
    { ref: '2 Kings 6:6', src: '2KI 6:6#2', label: true, y: 520, t0: (w, b) => w(/^made$/, b('s3').sentences[1].start) - 0.2, t1: (w, b) => b('s3').sentences[2].start - 0.05 },
    { ref: '2 Kings 6:7', src: '2KI 6:7', text: 'He said, ‘Take it.’ …', label: true, y: 470, t0: (w, b) => w(/^He$/, b('s3').sentences[2].start) - 0.2, t1: (w, b) => b('s3').end + 0.35 },
  ],
});
