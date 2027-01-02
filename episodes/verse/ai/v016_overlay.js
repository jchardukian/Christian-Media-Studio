// Verse in Context v016 (2026-12-13 re-cut of the v009 footage): Numbers 13–14 and Joshua 14. Big number hook title from
// frame 0 ('40 days of fear / cost them 40 years'); full cards for NUM 14:4 (low), NUM 14:34 (THE VERSE) and JOS 14:12 (low).
VERSE_SHORT({
  ref: 'Numbers 13–14 · Joshua 14',
  hook: { lines: ['40 days of fear', 'cost them 40 years'], size: 100, shrink: 3.0 },
  cards: [
    { ref: 'Numbers 14:4', src: 'NUM 14:4', y: 1330, t0: (w, b) => w(/^Let/, b('h3').start) - 0.3, t1: (w, b) => b('h3').end + 0.35 },
    { ref: 'Numbers 14:34', src: 'NUM 14:34', main: true, t0: (w, b) => w(/^even$/, b('h4').start) - 0.3, t1: (w, b) => b('h4').end + 0.35 },
    { ref: 'Joshua 14:12', src: 'JOS 14:12', y: 1330, t0: (w, b) => w(/^give$/, b('h6').start) - 0.3, t1: (w, b) => b('h6').end + 0.35 },
  ],
});
