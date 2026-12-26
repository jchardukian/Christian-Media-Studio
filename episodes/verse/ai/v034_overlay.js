// Verse in Context v034 (2026-12-26, Jesus batch): Mark 4:37–41, the storm. Frame 0 is a TRUE close-up of a terrified, soaked
// disciple with a huge wave behind him (sk1). Big hook title (4:38) from frame 0, clear of the face; the series tag waits until
// 2.5 s (tagIn). THE VERSE (4:39 'Peace! Be still!') over Jesus standing in the stern (sk3); the calm and 4:41 are spoken only. silentEnd.
VERSE_SHORT({
  ref: 'Mark 4:37–41',
  numFont: true,
  silentEnd: true,
  tagIn: 2.5,
  hook: { lines: ['“Don’t you care', 'that we are dying?”'], size: 76, y: 1330, shrink: 2.6 },   // lower than the batch's 1250: sk1's chin reaches ~y 1150 at 1-1.5 s
  cards: [
    { ref: 'Mark 4:39', src: 'MAR 4:39', main: true, size: 80, y: 900, t0: (w, b) => w(/^Peace!$/, b('s3').start) - 0.3, t1: (w, b) => b('s3').end + 0.35 },
  ],
});
