// Verse in Context v006, Psalm 46:10 (card texts = the narration's WEB quotes; 46:10 continues, so its card ends "…")
VERSE_SHORT({
  ref: 'Psalm 46:10',
  hook: { lines: ['“Be still,', 'and know that', 'I am God.”'], size: 120, y: 760, shrink: 2.6 },
  cards: [
    { ref: 'Psalm 46:6', text: 'The nations raged. The kingdoms were moved.', t0: (w, b) => w(/^The$/, b('s2').start) - 0.3, t1: (w, b) => b('s2').sentences[1].end + 0.3 },
    { ref: 'Psalm 46:9', text: 'He makes wars cease to the end of the earth.', t0: (w, b) => w(/^He$/, b('s2').start) - 0.3, t1: (w, b) => b('s2').end + 0.3 },
    { ref: 'Psalm 46:10', main: true, text: 'Be still, and know that I am God. I will be exalted among the nations. …',
      t0: (w, b) => w(/^Be$/, b('s3').start) - 0.3, t1: (w, b) => b('s3').end + 0.35 },
    { ref: 'Psalm 46:11', text: 'The LORD of Armies is with us.', t0: (w, b) => w(/^The$/, b('s4').start) - 0.3, t1: (w, b) => b('s4').end + 0.3 },
  ],
});
