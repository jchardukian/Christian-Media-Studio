// Verse in Context v030_f (2026-12-25, first-frame re-edit of v030; owner Studio data: v029 lost 68% of feed viewers on a wide
// first frame with three text layers). Same as v030, but the series tag (kicker + reference pill) is hidden for the first 2.5 s
// and fades in over 0.3 s (tagIn); the opener ey1 is punched in on the angry man and his raised fist (build_track MOVE_EP).
VERSE_SHORT({
  ref: 'Matthew 5:38–39',
  numFont: true,
  silentEnd: true,
  tagIn: 2.5,
  hook: { lines: ['‘An eye for an eye’', 'What Jesus said next'], size: 76, y: 1250, shrink: 3.0 },
  cards: [
    { ref: 'Matthew 5:39', src: 'MAT 5:39', main: true, size: 54, y: 900, t0: (w, b) => b('b4').start - 0.3, t1: (w, b) => b('b4').end + 0.35 },
  ],
});
