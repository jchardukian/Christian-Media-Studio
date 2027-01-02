// Psalms for Sleep teaser Short (s001_short): on-screen frame over the vertical night scene (rendered with --alpha).
// Reuses the Verse Shorts' frame (episodes/verse/ai/verse_common.js, concatenated in front of this file by
// tools/sleep/build_short.sh): series tag at the top (gold kicker + reference pill), the hook title for the first ~3 s
// that shrinks into the tag, word captions in the lower third (Nunito Black, navy outline, gold key words, no box).
// No scripture cards: the whole Short is Psalm 23, read in full, and the captions carry it.
// The end card (below) comes up as the narration says "For the full hour of Psalms for sleep, tap the video below",
// over the live (still moving) night scene, with the channel name, as on the other Shorts' end cards.
VERSE_SHORT({
  ref: 'Psalm 23',
  kicker: 'PSALMS FOR SLEEP',
  hook: { lines: ['Can’t sleep?', 'Let Psalm 23', 'calm you.'], size: 112, y: 800, shrink: 3.0, scrim: 0.4 },
  cards: [],
});
(function () {
  const { el, g, ramp, ease, inv } = S;
  const T = window.TIMINGS, beats = T.beats, cta = beats[beats.length - 1];
  const t0 = cta.start - 0.35, GOLD = '#f2c14e', CREAM = '#fbf3e4', NAVY = '#0b1022';
  const svg = document.getElementById('stage'), L = g(svg);
  // soft navy scrim (vertical gradient), so the card reads over the moonlit sky and mountain
  const lg = el('linearGradient', { id: 'endScrim', x1: 0, y1: 0, x2: 0, y2: 1 }, el('defs', {}, L));
  [[0, 0], [0.22, 0.35], [0.4, 0.62], [0.62, 0.62], [0.8, 0.35], [1, 0]].forEach(([o, a]) => el('stop', { offset: o, 'stop-color': NAVY, 'stop-opacity': a }, lg));
  const scrim = el('rect', { x: -10, y: 380, width: 1100, height: 1100, fill: 'url(#endScrim)' }, L);
  const k = el('text', { x: 540, y: 640, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 900, 'font-size': 34, 'letter-spacing': 7,
    fill: GOLD, 'paint-order': 'stroke', stroke: 'rgba(11,16,34,0.55)', 'stroke-width': 6, text: 'PSALMS FOR SLEEP' }, L);
  const h1 = g(L), h2 = g(L);
  el('text', { x: 540, y: 790, 'text-anchor': 'middle', 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 100, fill: CREAM, filter: 'url(#softShadow)', text: 'The full hour of' }, h1);
  el('text', { x: 540, y: 902, 'text-anchor': 'middle', 'font-family': 'Fraunces', 'font-weight': 800, 'font-size': 100, fill: GOLD, filter: 'url(#softShadow)', text: 'Psalms for sleep' }, h2);
  const tap = g(L);
  el('text', { x: 540, y: 1062, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 900, 'font-size': 62, fill: CREAM, 'paint-order': 'stroke',
    stroke: '#141a33', 'stroke-width': 12, 'stroke-linejoin': 'round', text: 'TAP THE VIDEO BELOW' }, tap);
  const chev = el('path', { d: 'M -34 0 L 0 30 L 34 0', fill: 'none', stroke: GOLD, 'stroke-width': 11, 'stroke-linecap': 'round', 'stroke-linejoin': 'round',
    filter: 'url(#softShadow)' }, tap);
  const brand = el('text', { x: 540, y: 1250, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 800, 'font-size': 44, 'letter-spacing': 2,
    fill: 'rgba(251,243,228,0.85)', 'paint-order': 'stroke', stroke: 'rgba(11,16,34,0.5)', 'stroke-width': 5, text: 'The Bible, Lived' }, L);
  S.overlays.push(t => {
    const vis = t > t0 - 0.05;
    L.setAttribute('display', vis ? 'inline' : 'none'); if (!vis) return;
    const rise = (el_, d) => { const a = ease.out(inv(t0 + d, t0 + d + 0.8, t)); el_.setAttribute('opacity', a.toFixed(3)); el_.setAttribute('transform', `translate(0,${((1 - a) * 24).toFixed(1)})`); };
    scrim.setAttribute('opacity', ramp(t, t0, t0 + 0.6).toFixed(3));
    rise(k, 0.0); rise(h1, 0.15); rise(h2, 0.35); rise(tap, 0.75); rise(brand, 1.05);
    const bob = 6 * Math.sin((t - t0) * 2 * Math.PI / 1.4);                 // the chevron bobs gently towards the link
    chev.setAttribute('transform', `translate(540,${(1100 + bob).toFixed(1)})`);
  });
})();
