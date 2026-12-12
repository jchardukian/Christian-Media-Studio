// Verse in Context v010, Exodus 3–4 (story Short). The hook label is the spoken first line, not scripture. Per the
// script's shot_timing_note, the cards with "style": "label" (EXO 3:11, 3:12, 4:1, 4:10, 4:12) are small lower-third quote
// labels (label: true; no dimming, series tag stays, captions step aside); full cards for EXO 3:14, 4:13 (THE VERSE), 4:14.
// QC 2026-12-09: the 4:1 label sits high (y 455, under the series tag, above Moses' head) so the snake on the sand below stays visible.
const N3_SLOW = b => b('n3').sentences[4];                    // "Moses says, I am slow of speech."
VERSE_SHORT({
  ref: 'Exodus 3–4',
  hook: { lines: ['Moses gave God', 'five excuses'], label: true, shrink: 2.9 },
  cards: [
    { ref: 'Exodus 3:11', src: 'EXO 3:11', label: true, t0: (w, b) => w(/^Who$/, b('n2').start) - 0.2, t1: (w, b) => b('n2').sentences[1].end + 0.35 },
    { ref: 'Exodus 3:12', src: 'EXO 3:12', label: true, t0: (w, b) => w(/^Certainly$/, b('n2').start) - 0.2, t1: (w, b) => b('n2').sentences[2].end + 0.3 },
    { ref: 'Exodus 3:14', src: 'EXO 3:14', t0: (w, b) => w(/^I$/, b('n2').sentences[5].start) - 0.3, t1: (w, b) => b('n2').end + 0.35 },
    { ref: 'Exodus 4:1', src: 'EXO 4:1', label: true, y: 455, t0: (w, b) => w(/^they$/, b('n3').start) - 0.2, t1: (w, b) => b('n3').sentences[1].end + 0.35 },
    { ref: 'Exodus 4:10', src: 'EXO 4:10', label: true, t0: (w, b) => w(/^I$/, N3_SLOW(b).start) - 0.2, t1: (w, b) => N3_SLOW(b).end + 0.3 },
    { ref: 'Exodus 4:12', src: 'EXO 4:12', label: true, t0: (w, b) => w(/^I$/, b('n3').sentences[5].start) - 0.2, t1: (w, b) => b('n3').end + 0.35 },
    { ref: 'Exodus 4:13', src: 'EXO 4:13', main: true, t0: (w, b) => w(/^Oh/, b('n4').start) - 0.3, t1: (w, b) => b('n4').sentences[1].end + 0.35 },
    { ref: 'Exodus 4:14', src: 'EXO 4:14', t0: (w, b) => w(/^The$/, b('n4').sentences[3].start) - 0.3, t1: (w, b) => b('n4').end + 0.35 },
  ],
});
