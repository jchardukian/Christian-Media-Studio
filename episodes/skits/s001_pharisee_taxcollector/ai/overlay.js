// Skit s001 overlay (rendered with --alpha over the picture): the house Short frame from verse_common.js. Series tag = a
// "DRAMATIZATION" kicker over a "Luke 18:9–14" pill (the on-screen dramatization label), shown for the first ~9 s; the hook title
// (the Pharisee's own line, same words as the cover) big from frame 0, shrinking into the tag; Nunito Black word captions;
// one full scripture card for Jesus' verdict, Luke 18:14 (WEB), while the narrator reads it.
VERSE_SHORT({
  ref: 'Luke 18:9–14', kicker: 'DRAMATIZATION', numFont: true,
  hook: { lines: ['“I fast twice a week.', 'Open the gate.”'], size: 86, y: 1180, shrink: 2.7 },
  tagHide: [[9.0, 999]],
  cards: [
    { ref: 'Luke 18:14', src: 'LUK 18:14', size: 52, y: 960, t0: (w, b) => b('n2').start - 0.3, t1: (w, b) => b('n2').end + 0.4 },
  ],
});
