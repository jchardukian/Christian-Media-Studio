// Verse in Context v033 (2026-12-26, Jesus batch): Mark 2:5–12, the paralyzed man let down through the roof. Frame 0 is a TRUE
// close-up of a silent, suspicious scribe (rf1; Mark 2:6-8: they reasoned "in their hearts", never shown speaking). Big hook title
// 'They thought / he blasphemed' from frame 0, clear of the face; the series tag waits until 2.5 s (tagIn). THE VERSE (2:7) over the
// silent scribes (rf4); 2:5, 2:11 and 2:12 are spoken only (captions), so nothing covers him walking out. silentEnd.
VERSE_SHORT({
  ref: 'Mark 2:5–12',
  numFont: true,
  silentEnd: true,
  tagIn: 2.5,
  hook: { lines: ['They thought', 'he blasphemed'], size: 96, y: 1250, shrink: 2.6 },
  cards: [
    { ref: 'Mark 2:7', src: 'MAR 2:7', main: true, size: 64, y: 900, t0: (w, b) => w(/^Who$/, b('p3').start) - 0.3, t1: (w, b) => b('p3').end + 0.35 },
  ],
});
