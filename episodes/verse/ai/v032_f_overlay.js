// Verse in Context v032_f (2026-12-25, first-frame re-edit of v032: the series tag waits until 2.5 s; see shots.py VARIANT _f). Was v032 (2026-12-23): 1 Kings 18:22–38, Carmel. Big hook title 'Elijah mocked / 450 prophets'
// from frame 0 (v032_f: over Elijah calling out, ca2), set in Nunito 900 (hook.font) so its digits are Nunito like the pill and card ref.
// THE VERSE (18:27, the mock) over ca2; 18:38 is spoken only (captions), so nothing covers the falling fire. God is never shown.
VERSE_SHORT({
  ref: '1 Kings 18:22–38',
  numFont: true,
  silentEnd: true,
  tagIn: 2.5,
  hook: { lines: ['Elijah mocked', '450 prophets'], size: 92, y: 1250, shrink: 3.3, font: 'Nunito', weight: 900 },
  cards: [
    { ref: '1 Kings 18:27', src: '1KI 18:27', main: true, size: 64, y: 900, t0: (w, b) => w(/^Cry$/, b('d3').start) - 0.3, t1: (w, b) => b('d3').end + 0.35 },
  ],
});
