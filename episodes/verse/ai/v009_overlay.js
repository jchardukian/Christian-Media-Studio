// Verse in Context v009, Numbers 13–14 (story Short). The hook label is the spoken first line, not scripture, so no
// quotation marks. Cards name their script ref (src) and show its display_text ("…" where the quote is mid-verse).
VERSE_SHORT({
  ref: 'Numbers 13–14',
  hook: { lines: ['Twelve men saw', 'the same giants'], label: true, shrink: 2.9 },
  cards: [
    { ref: 'Numbers 13:27', src: 'NUM 13:27', y: 560, t0: (w, b) => w(/^Surely$/, b('m2').start) - 0.3, t1: (w, b) => b('m2').sentences[0].end + 0.3 },
    { ref: 'Numbers 13:33', src: 'NUM 13:33', y: 1330, t0: (w, b) => w(/^We$/, b('m2').start) - 0.3, t1: (w, b) => b('m2').end + 0.3 },
    { ref: 'Numbers 13:30', src: 'NUM 13:30', y: 1330, t0: (w, b) => w(/^we$/, b('m3').start) - 0.3, t1: (w, b) => b('m3').sentences[0].end + 0.3 },
    { ref: 'Numbers 14:9', src: 'NUM 14:9', y: 1400, t0: (w, b) => w(/^the$/, b('m3').sentences[1].start) - 0.3, t1: (w, b) => b('m3').end + 0.3 },
    { ref: 'Numbers 14:24', src: 'NUM 14:24', main: true, t0: (w, b) => w(/^But$/, b('m4').start) - 0.3, t1: (w, b) => b('m4').sentences[0].end + 0.35 },
  ],
});
