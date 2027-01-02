// Paintings Explained: the verse Shorts' text frame (episodes/verse/ai/verse_common.js) driven by build/extra.json
// (tools/art/overlay_data.py): kicker "PAINTINGS EXPLAINED", the reference pill, the white hook label, scripture cards
// and labels at times from the narration, and the Nunito word captions. finish.sh renders it with --alpha over the track.
(function () {
  const X = window.EXTRA.art;
  VERSE_SHORT({ ref: X.ref, kicker: X.kicker, hook: X.hook,
    cards: X.cards.map(c => Object.assign({}, c, { y: c.y || undefined, size: c.size || undefined, t0: () => c.t0, t1: () => c.t1 })) });
})();
