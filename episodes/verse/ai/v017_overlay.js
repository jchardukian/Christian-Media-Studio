// Verse in Context v017 (2026-12-13 re-cut of the v012/v013 footage): 1 Kings 19. Big number hook title from frame 0
// ('The only one left? / God said 7,000'); full cards for 1KI 19:10 (low), 18:13 (low) and 19:18 (THE VERSE).
VERSE_SHORT({
  ref: '1 Kings 19',
  hook: { lines: ['The only one left?', 'God said 7,000'], size: 100, shrink: 4.5 },
  cards: [
    { ref: '1 Kings 19:10', src: '1KI 19:10', y: 1330, t0: (w, b) => w(/^I,?$/, b('h4').start) - 0.3, t1: (w, b) => b('h4').end + 0.35 },
    { ref: '1 Kings 18:13', src: '1KI 18:13', y: 1330, t0: (w, b) => w(/^one$/, b('h5').start) - 0.3, t1: (w, b) => b('h5').end + 0.35 },
    { ref: '1 Kings 19:18', src: '1KI 19:18', main: true, t0: (w, b) => w(/^Yet$/, b('h6').start) - 0.3, t1: (w, b) => b('h6').end + 0.35 },
  ],
});
