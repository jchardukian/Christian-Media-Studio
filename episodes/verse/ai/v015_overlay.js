// Verse in Context v015, Luke 2:8–16 (Christmas Day story Short: the shepherds). The hook label is the spoken first line
// ('Shepherds on the night shift'), not scripture. Labels (style "label"): LUK 2:8 (high, y 520, over the night sky), 2:9 and
// 2:10 (low, y 1600 / 1560, so the angel and the shepherds' faces stay visible), 2:12 (low, under the trough) and 2:16 (high,
// over the rock ceiling; it fades in only after the 2:14 card has gone, QC 2026-12-11); full cards for LUK 2:11 (THE VERSE, high at y 560 so the shepherds' faces stay visible) and 2:14.
VERSE_SHORT({
  ref: 'Luke 2:8–16',
  hook: { lines: ['Shepherds on', 'the night shift'], label: true, shrink: 2.9 },
  cards: [
    { ref: 'Luke 2:8', src: 'LUK 2:8', label: true, y: 520, t0: (w, b) => w(/^keeping$/, b('h1').start) - 0.2, t1: (w, b) => b('h1').end + 0.35 },
    { ref: 'Luke 2:9', src: 'LUK 2:9', label: true, size: 46, y: 1600, t0: (w, b) => w(/^an$/, b('h2').start) - 0.2, t1: (w, b) => b('h2').end + 0.35 },
    { ref: 'Luke 2:10', src: 'LUK 2:10', label: true, size: 46, y: 1560, t0: (w, b) => w(/^Don/, b('h3').start) - 0.2, t1: (w, b) => b('h3').end + 0.35 },
    { ref: 'Luke 2:11', src: 'LUK 2:11', main: true, y: 560, t0: (w, b) => w(/^For$/, b('h4').start - 0.4) - 0.3, t1: (w, b) => b('h4').end + 0.35 },
    { ref: 'Luke 2:12', src: 'LUK 2:12', label: true, y: 1560, t0: (w, b) => w(/^baby$/, b('h5').start) - 0.35, t1: (w, b) => b('h5').end + 0.35 },
    { ref: 'Luke 2:14', src: 'LUK 2:14', t0: (w, b) => w(/^Glory$/, b('h6').start) - 0.3, t1: (w, b) => b('h6').end - 0.05 },
    { ref: 'Luke 2:16', src: 'LUK 2:16', label: true, y: 470, t0: (w, b) => w(/^They$/, b('h7').start - 0.4) + 0.15, t1: (w, b) => b('h7').sentences[1].start - 0.1 },
  ],
});
