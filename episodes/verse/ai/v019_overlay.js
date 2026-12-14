// Verse in Context v019 (2026-12-14, Jonah's prayer inside the fish): Jonah 1:17–2:10. Big twist hook title from frame 0
// ('Inside the fish, Jonah prayed / like he was already rescued', low at y 1180 so Jonah's lifted face stays clear; weekly review 2026-12-14 §6: claim on screen in frame 1, no
// scripture card in the first 2 s; the first card comes at ~8.7 s). Full cards for JON 1:17 (low, over the sinking Jonah and
// the fish) and JON 2:2 (THE VERSE, high, so Jonah kneeling in the light stays visible); labels for 2:1 (low, under his
// face), 2:6 (low), 2:9 (middle, between Jonah and the fish) and 2:10 (high, over the dawn sky).
VERSE_SHORT({
  ref: 'Jonah 1:17–2:10',
  hook: { lines: ['Inside the fish, Jonah prayed', 'like he was already rescued'], size: 72, y: 1180, shrink: 3.0 },
  cards: [
    { ref: 'Jonah 1:17', src: 'JON 1:17', y: 1330, t0: (w, b) => w(/^The$/, b('h2').start + 4) - 0.3, t1: (w, b) => b('h2').end + 0.35 },
    { ref: 'Jonah 2:1', src: 'JON 2:1', label: true, size: 46, y: 1600, t0: (w, b) => w(/^Then$/, b('h3').start) - 0.2, t1: (w, b) => b('h3').end + 0.3 },
    { ref: 'Jonah 2:2', src: 'JON 2:2', main: true, y: 560, t0: (w, b) => w(/^I$/, b('h4').start) - 0.3, t1: (w, b) => b('h4').end + 0.35 },
    { ref: 'Jonah 2:6', src: 'JON 2:6', label: true, size: 46, y: 1560, t0: (w, b) => w(/^you$/, b('h6').start) - 0.2, t1: (w, b) => b('h6').end + 0.3 },
    { ref: 'Jonah 2:9', src: 'JON 2:9', label: true, size: 46, y: 1000, t0: (w, b) => w(/^Salvation$/, b('h7').start) - 0.2, t1: (w, b) => b('h7').end + 0.3 },
    { ref: 'Jonah 2:10', src: 'JON 2:10', label: true, size: 46, y: 470, t0: (w, b) => w(/^the$/, b('h8').start + 0.4) - 0.2, t1: (w, b) => b('h8').end + 0.35 },
  ],
});
