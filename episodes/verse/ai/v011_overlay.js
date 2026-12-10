// Verse in Context v011, Matthew 2:1–12 (Christmas story Short). The hook label is the spoken first line ('Wise men ...
// asking for directions'), not scripture. Labels (style "label": MAT 2:2 full verse, MAT 2:5) are small lower-third quote
// labels; full cards for MAT 2:6 (reference line 'Matthew 2:6 · see Micah 5:2', the script's ref_note) and MAT 2:10
// (THE VERSE, high at y 560 so the travellers' joyful faces stay visible; review #7).
VERSE_SHORT({
  ref: 'Matthew 2:1–12',
  hook: { lines: ['Wise men asking', 'for directions'], label: true, shrink: 2.9 },
  cards: [
    { ref: 'Matthew 2:2', src: 'MAT 2:2', label: true, size: 46, t0: (w, b) => w(/^Where$/, b('p2').start) - 0.2, t1: (w, b) => b('p2').end + 0.35 },
    { ref: 'Matthew 2:5', src: 'MAT 2:5', label: true, t0: (w, b) => w(/^In$/, b('p3').sentences[1].start) - 0.2, t1: (w, b) => w(/^for$/, b('p3').sentences[1].start) - 0.45 },
    { ref: 'Matthew 2:6 · see Micah 5:2', src: 'MAT 2:6', t0: (w, b) => w(/^for$/, b('p3').sentences[1].start) - 0.3, t1: (w, b) => b('p3').end + 0.35 },
    { ref: 'Matthew 2:10', src: 'MAT 2:10', main: true, y: 560, t0: (w, b) => w(/^When$/, b('p4').start) - 0.3, t1: (w, b) => b('p4').end + 0.35 },
  ],
});
