// Verse in Context v001 HOOK RE-EDIT (2026-12-22): Jeremiah 29:11. Opens on the twist (spoken "Everyone quotes Jeremiah
// 29:11. But it was first written to exiles in Babylon.") with a big hook title from frame 0 over the moving a1 clip
// (exiles at Babylon's gate), high in the empty sky, and no scripture card in the hook. Cards as in v001_overlay.js.
VERSE_SHORT({
  ref: 'Jeremiah 29:11',
  numFont: true,
  hook: { lines: ['First written', 'to exiles'], size: 112, y: 700, shrink: 3.0 },
  cards: [
    { ref: 'Jeremiah 29:5', text: 'Plant gardens and eat their fruit.', t0: (w, b) => w(/^Plant$/, b('j2').start) - 0.3, t1: (w, b) => b('j2').end + 0.3 },
    { ref: 'Jeremiah 29:10', text: 'After seventy years are accomplished for Babylon, I will visit you …',
      t0: (w, b) => w(/^After$/, b('j3').start) - 0.3, t1: (w, b) => b('j3').end + 0.3 },
    { ref: 'Jeremiah 29:11', main: true, size: 56, text: 'For I know the thoughts that I think toward you … thoughts of peace, and not of evil, to give you hope and a future.',
      t0: (w, b) => w(/^For$/, b('j4').start) - 0.3, t1: (w, b) => b('j4').end + 0.35 },
  ],
});
