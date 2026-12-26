// Verse in Context v001, Jeremiah 29:11 (card texts = the narration's WEB quotes; "…" marks words the narration skips)
VERSE_SHORT({
  ref: 'Jeremiah 29:11',
  hook: { lines: ['“For I know', 'the thoughts', 'that I think', 'toward you…”'], size: 104, y: 760, shrink: 2.9 },
  cards: [
    { ref: 'Jeremiah 29:5', text: 'Plant gardens and eat their fruit.', t0: (w, b) => w(/^Plant$/, b('j2').start) - 0.3, t1: (w, b) => b('j2').end + 0.3 },
    { ref: 'Jeremiah 29:10', text: 'After seventy years are accomplished for Babylon, I will visit you …',
      t0: (w, b) => w(/^After$/, b('j3').start) - 0.3, t1: (w, b) => b('j3').end + 0.3 },
    { ref: 'Jeremiah 29:11', main: true, size: 56, text: 'For I know the thoughts that I think toward you … thoughts of peace, and not of evil, to give you hope and a future.',
      t0: (w, b) => w(/^For$/, b('j4').start) - 0.3, t1: (w, b) => b('j4').end + 0.35 },
  ],
});
