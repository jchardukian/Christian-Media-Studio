// Verse in Context v022 (2026-12-16, the cry from the cross): Mark 15:33–36 and Psalm 22. Big hook title from frame 0, lowish
// (y 1260, clear of the captions) under the crosses. Full card only for Mark 15:34 (THE VERSE, low over the torso, so Jesus' lifted face stays
// visible; the inner quotations take single marks inside the card's own quotation marks, from the script's display_text);
// labels for 15:33 (low), 15:35 (high, over the sky), Psalm 22:1 (low, under David) and 22:24 (high, over the dawn sky).
VERSE_SHORT({
  ref: 'Mark 15:33–36 · Psalm 22',
  hook: { lines: ['Jesus’ cry from the cross is', 'the first line of a psalm'], size: 70, y: 1260, shrink: 3.2 },
  cards: [
    { ref: 'Mark 15:33', src: 'MAR 15:33', label: true, size: 46, y: 1600, t0: (w, b) => w(/^When$/, b('h2').start - 0.4) - 0.2, t1: (w, b) => b('h2').end + 0.3 },
    { ref: 'Mark 15:34', src: 'MAR 15:34', main: true, keepQuote: true, size: 54, y: 1330, t0: (w, b) => w(/^At$/, b('h3').start - 0.4) - 0.3, t1: (w, b) => b('h3').end + 0.35 },
    { ref: 'Mark 15:35', src: 'MAR 15:35', label: true, size: 46, y: 500, t0: (w, b) => w(/^Behold/, b('h4').start - 0.4) - 0.2, t1: (w, b) => b('h4').sentences[0].end + 0.3 },
    { ref: 'Psalm 22:1', src: 'PSA 22:1', label: true, size: 46, y: 1560, t0: (w, b) => w(/^opening$/, b('h5').start - 0.4) - 0.2, t1: (w, b) => b('h5').end + 0.3 },
    { ref: 'Psalm 22:24', src: 'PSA 22:24', label: true, size: 46, y: 470, t0: (w, b) => w(/^when$/, b('h6').start - 0.4) - 0.2, t1: (w, b) => b('h6').sentences[0].end + 0.3 },
  ],
});
