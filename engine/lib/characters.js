// Layered, reusable characters. One parametric rig; identity comes from options
// (skin, hair, clothing, era), performance from interchangeable pose + expression presets.
// Origin = between the feet. Full height ~ 430 units at scale 1.
(function () {
  const { el, g, set } = S;

  S.EXPR = {
    neutral:   { browA: 0,   browY: 0,  mouth: 0.15, open: 0,   eye: 1,    blush: 0.35 },
    smile:     { browA: -4,  browY: -3, mouth: 0.9,  open: 0,   eye: 0.85, blush: 0.6 },
    joy:       { browA: -6,  browY: -6, mouth: 1,    open: 0.6, eye: 0.75, blush: 0.7 },
    sad:       { browA: 16,  browY: 2,  mouth: -0.55, open: 0,  eye: 0.7,  blush: 0.25 },
    worried:   { browA: 20,  browY: -4, mouth: -0.35, open: 0.12, eye: 1.05, blush: 0.2 },
    hurt:      { browA: 22,  browY: 0,  mouth: -0.7, open: 0.15, eye: 0.62, blush: 0.2 },
    angry:     { browA: -20, browY: 4,  mouth: -0.5, open: 0.25, eye: 0.9,  blush: 0.5 },
    stern:     { browA: -12, browY: 3,  mouth: -0.2, open: 0,   eye: 0.9,  blush: 0.3 },
    surprised: { browA: 6,   browY: -9, mouth: 0,    open: 0.7, eye: 1.25, blush: 0.3 },
    relieved:  { browA: 8,   browY: -2, mouth: 0.55, open: 0,   eye: 0.25, blush: 0.5 },
    pray:      { browA: 8,   browY: 0,  mouth: 0.05, open: 0,   eye: 0.06, blush: 0.35 },
    thinking:  { browA: -6,  browY: -2, mouth: -0.1, open: 0,   eye: 0.9,  blush: 0.3, lookX: 3, lookY: -3 },
    compassion:{ browA: 14,  browY: -2, mouth: 0.35, open: 0,   eye: 0.8,  blush: 0.45 },
  };
  // shoulder/elbow angles (deg, 0 = arm hanging straight down, + = swing outward/up)
  S.POSE = {
    idle:      { ls: 8,   le: 6,   rs: 8,   re: 6,   lean: 0, tilt: 0 },
    relaxed:   { ls: 12,  le: 18,  rs: 12,  re: 18,  lean: 0, tilt: 2 },
    chest:     { ls: 8,   le: 6,   rs: -20, re: -128, lean: 0, tilt: -3 },
    phone:     { ls: 8,   le: 6,   rs: -18, re: -112, lean: 2, tilt: 8 },
    open:      { ls: 58,  le: 22,  rs: 58,  re: 22,  lean: 0, tilt: 0 },
    pray:      { ls: -14, le: -118, rs: -14, re: -118, lean: 0, tilt: 6 },
    headHands: { ls: -32, le: -150, rs: -32, re: -150, lean: 6, tilt: 10 },
    beg:       { ls: -48, le: -40, rs: -48, re: -40, lean: 10, tilt: -8 },
    grab:      { ls: 8,   le: 6,   rs: 86,  re: 4,   lean: 8, tilt: -4 },
    point:     { ls: 8,   le: 6,   rs: 96,  re: 6,   lean: 0, tilt: -2 },
    count:     { ls: 8,   le: 6,   rs: 30,  re: 108, lean: 0, tilt: 8 },
    write:     { ls: -10, le: -95, rs: -24, re: -100, lean: 10, tilt: 14 },
    offer:     { ls: -6,  le: -72, rs: -6,  re: -72, lean: 4, tilt: -10 },
    shrug:     { ls: 34,  le: 70,  rs: 34,  re: 70,  lean: 0, tilt: 6 },
    carry:     { ls: -18, le: -150, rs: -18, re: -150, lean: 12, tilt: 4 },
    wave:      { ls: 8,   le: 6,   rs: 140, re: 30,  lean: 0, tilt: -4 },
    scroll:    { ls: -10, le: -80, rs: -10, re: -80, lean: 0, tilt: 4 },
  };

  const HAIR = {
    bun(c, back, front) {
      el('circle', { cx: 0, cy: -62, r: 26, fill: c }, back);
      el('ellipse', { cx: 0, cy: -4, rx: 54, ry: 58, fill: c }, back);
      el('path', { d: 'M-50,-14 C-52,-60 -20,-70 6,-66 C34,-64 54,-44 50,-10 C40,-34 22,-42 -2,-40 C-24,-38 -40,-30 -50,-14Z', fill: c }, front);
    },
    long(c, back, front) {
      el('path', { d: 'M-56,-20 C-62,-70 62,-70 56,-20 L62,70 C40,84 -40,84 -62,70Z', fill: c }, back);
      el('path', { d: 'M-50,-10 C-54,-62 54,-66 50,-8 C30,-40 -14,-46 -50,-10Z', fill: c }, front);
    },
    short(c, back, front) {
      el('ellipse', { cx: 0, cy: -10, rx: 50, ry: 50, fill: c }, back);
      el('path', { d: 'M-49,-6 C-52,-58 46,-66 50,-8 C40,-30 20,-36 4,-30 C-18,-40 -38,-28 -49,-6Z', fill: c }, front);
    },
    curly(c, back, front) {
      for (let i = 0; i < 11; i++) { const a = Math.PI * (0.95 + i * 0.11); el('circle', { cx: Math.cos(a) * 46, cy: -6 + Math.sin(a) * 50, r: 20, fill: c }, back); }
      el('path', { d: 'M-48,-12 C-48,-58 48,-62 48,-12 C34,-36 -30,-38 -48,-12Z', fill: c }, front);
    },
    wrap(c, back, front, o) { // ancient head cloth
      el('path', { d: 'M-58,-10 C-62,-74 62,-74 58,-10 L66,80 C30,92 -30,92 -66,80Z', fill: c }, back);
      el('path', { d: 'M-54,-8 C-58,-66 58,-66 54,-8 C38,-34 -38,-34 -54,-8Z', fill: c }, front);
      el('path', { d: 'M-54,-26 C-20,-40 20,-40 54,-26', stroke: o.band || '#7a5a3a', 'stroke-width': 7, fill: 'none', 'stroke-linecap': 'round' }, front);
    },
    bald(c, back, front) {
      el('path', { d: 'M-50,4 C-56,-20 -46,-30 -40,-20 L-40,10Z M50,4 C56,-20 46,-30 40,-20 L40,10Z', fill: c }, back);
    },
  };

  S.person = function (parent, o = {}) {
    o = Object.assign({ skin: '#e8b48f', hair: 'short', hairColor: '#3b2a22', top: '#c8643b', bottom: '#2f3b5c',
      shoes: '#2a2020', era: 'modern', seed: 1, robe: null, mantle: null, beard: null, crown: false, back: false, kneel: false }, o);
    const shade = 'rgba(20,18,40,0.16)';
    const root = g(parent);
    const body = g(root);
    // ---- legs / lower body
    const legs = g(body);
    if (o.era === 'ancient') {
      el('path', { d: 'M-62,-170 C-70,-80 -78,-20 -82,-4 C-40,6 40,6 82,-4 C78,-20 70,-80 62,-170Z', fill: o.robe || o.top }, legs);
      el('path', { d: 'M0,-160 C4,-90 10,-40 14,0', stroke: shade, 'stroke-width': 5, fill: 'none' }, legs);
      el('ellipse', { cx: -26, cy: -2, rx: 22, ry: 9, fill: '#6b4a33' }, legs);
      el('ellipse', { cx: 26, cy: -2, rx: 22, ry: 9, fill: '#6b4a33' }, legs);
    } else {
      el('path', { d: 'M-50,-172 L-46,-8 L-10,-8 L-4,-120 L4,-120 L10,-8 L46,-8 L50,-172Z', fill: o.bottom }, legs);
      el('ellipse', { cx: -30, cy: -4, rx: 26, ry: 11, fill: o.shoes }, legs);
      el('ellipse', { cx: 30, cy: -4, rx: 26, ry: 11, fill: o.shoes }, legs);
    }
    // ---- kneeling lower body (shown instead of legs when kneeling)
    const kneelG = g(body);
    el('path', { d: 'M-64,-62 C-70,-30 -74,-8 -70,0 L70,0 C74,-8 70,-30 64,-62Z', fill: o.era === 'ancient' ? (o.robe || o.top) : o.bottom }, kneelG);
    el('path', { d: 'M-70,0 C-40,8 40,8 70,0', stroke: 'rgba(20,18,40,0.18)', 'stroke-width': 6, fill: 'none' }, kneelG);
    // ---- torso group (pivots at hips)
    const torso = g(body);
    const armBack = g(torso);
    const tor = g(torso);
    if (o.era === 'ancient') {
      el('path', { d: 'M-48,-318 C-66,-312 -70,-290 -68,-250 L-64,-160 C-30,-150 30,-150 64,-160 L68,-250 C70,-290 66,-312 48,-318Z', fill: o.robe || o.top }, tor);
      el('path', { d: 'M-18,-318 L0,-284 L18,-318', fill: 'none', stroke: shade, 'stroke-width': 5 }, tor);
      if (o.mantle) el('path', { d: 'M-50,-318 C-20,-300 30,-230 66,-176 L66,-210 C40,-250 0,-300 -24,-322Z', fill: o.mantle }, tor);
      el('rect', { x: -66, y: -196, width: 132, height: 14, rx: 7, fill: o.sash || '#8a5a3a' }, tor);
    } else {
      el('path', { d: 'M-46,-318 C-64,-312 -68,-292 -66,-254 L-60,-164 C-28,-156 28,-156 60,-164 L66,-254 C68,-292 64,-312 46,-318Z', fill: o.top }, tor);
      el('path', { d: 'M-20,-318 C-12,-300 12,-300 20,-318', fill: 'none', stroke: shade, 'stroke-width': 6 }, tor);
      el('path', { d: 'M-60,-172 C-28,-164 28,-164 60,-172', fill: 'none', stroke: shade, 'stroke-width': 6 }, tor);
    }
    if (o.crown) el('path', { d: 'M-50,-318 C-20,-300 20,-300 50,-318 L46,-300 C20,-284 -20,-284 -46,-300Z', fill: '#d9a93a' }, tor);
    const armFront = g(torso);
    // ---- arms
    function arm(parent, side) {
      const sh = g(parent); const up = g(sh);
      const sleeve = o.era === 'ancient' ? (o.robe || o.top) : o.top;
      el('rect', { x: -12, y: -4, width: 24, height: 72, rx: 12, fill: sleeve }, up);
      const fo = g(up); fo.setAttribute('transform', 'translate(0,64)');
      el('rect', { x: -11, y: -4, width: 22, height: 64, rx: 11, fill: o.era === 'ancient' ? sleeve : o.top }, fo);
      el('rect', { x: -10, y: 30, width: 20, height: 28, rx: 10, fill: o.skin }, fo);
      el('circle', { cx: 0, cy: 64, r: 12, fill: o.skin }, fo);
      const hand = g(fo); hand.setAttribute('transform', 'translate(0,70)');
      return { sh, up, fo, hand, side };
    }
    const L = arm(armBack, -1), R = arm(armFront, 1);
    // ---- head
    const neck = el('rect', { x: -14, y: -342, width: 28, height: 34, rx: 10, fill: o.skin }, torso);
    torso.insertBefore(neck, tor);
    const head = g(torso);
    const hb = g(head), face = g(head), hf = g(head);
    el('ellipse', { cx: -48, cy: 4, rx: 10, ry: 13, fill: o.skin }, face);
    el('ellipse', { cx: 48, cy: 4, rx: 10, ry: 13, fill: o.skin }, face);
    el('path', { d: 'M-46,-6 C-48,-50 48,-50 46,-6 C46,32 26,56 0,56 C-26,56 -46,32 -46,-6Z', fill: o.skin }, face);
    let feat;
    if (!o.back) {
      feat = g(face);
      const cheekL = el('ellipse', { cx: -26, cy: 20, rx: 10, ry: 6, fill: '#e0705f' }, feat);
      const cheekR = el('ellipse', { cx: 26, cy: 20, rx: 10, ry: 6, fill: '#e0705f' }, feat);
      const eyeL = g(feat), eyeR = g(feat);
      const pL = el('ellipse', { cx: 0, cy: 0, rx: 5.6, ry: 7.4, fill: '#1c1a28' }, eyeL);
      const pR = el('ellipse', { cx: 0, cy: 0, rx: 5.6, ry: 7.4, fill: '#1c1a28' }, eyeR);
      const hlL = el('circle', { cx: 1.8, cy: -2.6, r: 1.8, fill: '#fff' }, eyeL);
      const hlR = el('circle', { cx: 1.8, cy: -2.6, r: 1.8, fill: '#fff' }, eyeR);
      const browL = el('path', { d: 'M-9,0 Q0,-3 9,0', stroke: o.browColor || o.hairColor, 'stroke-width': 4.6, fill: 'none', 'stroke-linecap': 'round' }, feat);
      const browR = el('path', { d: 'M-9,0 Q0,-3 9,0', stroke: o.browColor || o.hairColor, 'stroke-width': 4.6, fill: 'none', 'stroke-linecap': 'round' }, feat);
      el('path', { d: 'M-3,10 Q0,15 4,11', stroke: 'rgba(120,60,40,0.45)', 'stroke-width': 3, fill: 'none', 'stroke-linecap': 'round' }, feat);
      const mouth = el('path', { d: '', stroke: '#6e2f2a', 'stroke-width': 3.6, fill: '#7a2f2c', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, feat);
      feat._ = { cheekL, cheekR, eyeL, eyeR, pL, pR, hlL, hlR, browL, browR, mouth };
    }
    if (o.beard) {
      el('path', { d: 'M-46,0 C-46,52 -22,78 0,80 C22,78 46,52 46,0 C40,26 26,34 0,36 C-26,34 -40,26 -46,0Z', fill: o.beard }, o.back ? hb : face);
      if (!o.back) el('path', { d: 'M-16,30 Q0,22 16,30', stroke: o.beard, 'stroke-width': 7, fill: 'none', 'stroke-linecap': 'round' }, face);
    }
    HAIR[o.hair](o.hairColor, hb, hf, o);
    if (o.back) el('ellipse', { cx: 0, cy: -2, rx: 52, ry: 56, fill: o.hairColor }, hf);
    if (o.crown) {
      el('path', { d: 'M-40,-40 L-44,-84 L-22,-60 L0,-92 L22,-60 L44,-84 L40,-40Z', fill: '#e2b13c' }, hf);
      el('circle', { cx: 0, cy: -58, r: 6, fill: '#b2343a' }, hf);
    }
    const rnd = S.rand(o.seed * 7919);
    const blinkOff = rnd() * 3, blinkEvery = 3.2 + rnd() * 1.6;

    function armSet(A, s, e) { A.sh.setAttribute('transform', `rotate(${A.side * s})`); A.fo.setAttribute('transform', `translate(0,64) rotate(${A.side * e})`); }

    const api = {
      root, L, R, head, o,
      update(t, st = {}) {
        const x = st.x || 0, y = st.y || 0, sc = st.scale || 1, flip = st.flip ? -1 : 1;
        const P = Object.assign({}, S.POSE.idle, st.pose || {});
        const E = Object.assign({ lookX: 0, lookY: 0 }, S.EXPR.neutral, st.expr || {});
        const breath = Math.sin(t * 2 * Math.PI / 4.2 + o.seed) * 0.012 * (st.breath === undefined ? 1 : st.breath);
        const sway = S.wobble(t, o.seed, 0.6) * (st.idle === undefined ? 1 : st.idle);
        root.setAttribute('transform', `translate(${x},${y}) scale(${sc * flip},${sc}) ${st.rot ? `rotate(${st.rot})` : ''}`);
        if (st.opacity !== undefined) root.setAttribute('opacity', st.opacity);
        const lean = P.lean + sway * 1.2;
        const kneelY = st.kneel ? 120 : 0;
        legs.setAttribute('opacity', st.kneel ? 0 : 1); kneelG.setAttribute('opacity', st.kneel ? 1 : 0);
        torso.setAttribute('transform', `translate(0,${kneelY}) rotate(${lean},0,-170) translate(0,-170) scale(1,${1 + breath}) translate(0,170)`);
        L.sh.parentNode.setAttribute('transform', '');
        // shoulders
        L.sh.setAttribute('transform', `translate(-52,-298) rotate(${P.ls + sway * 2})`);
        R.sh.setAttribute('transform', `translate(52,-298) rotate(${-(P.rs + sway * 2)})`);
        L.fo.setAttribute('transform', `translate(0,64) rotate(${P.le})`);
        R.fo.setAttribute('transform', `translate(0,64) rotate(${-P.re})`);
        const tilt = P.tilt + (st.tilt || 0) + sway * 2.2;
        head.setAttribute('transform', `translate(0,-386) rotate(${tilt},0,40)`);
        if (feat) {
          const f = feat._;
          const turn = st.turn || 0; // -1..1 three-quarter view
          feat.setAttribute('transform', `translate(${turn * 14},0)`);
          // blink
          const bt = (t + blinkOff) % blinkEvery;
          const blink = bt < 0.14 ? Math.sin(bt / 0.14 * Math.PI) : 0;
          const eo = Math.max(0.05, E.eye * (1 - blink * 0.95));
          const lx = E.lookX + (st.lookX || 0), ly = E.lookY + (st.lookY || 0);
          set(f.eyeL, { transform: `translate(${-17 + lx},${-2 + ly}) scale(1,${eo})` });
          set(f.eyeR, { transform: `translate(${17 + lx},${-2 + ly}) scale(1,${eo})` });
          f.hlL.setAttribute('opacity', eo > 0.4 ? 1 : 0); f.hlR.setAttribute('opacity', eo > 0.4 ? 1 : 0);
          const by = -18 + E.browY;
          set(f.browL, { transform: `translate(-17,${by}) rotate(${-E.browA})` });
          set(f.browR, { transform: `translate(17,${by}) rotate(${E.browA})` });
          const m = E.mouth, op = E.open + (st.talk ? Math.max(0, Math.sin(t * 17)) * 0.35 : 0);
          const w = 13 + m * 3, my = 31;
          const cy = my + m * 9, low = my + m * 9 + op * 16;
          f.mouth.setAttribute('d', op > 0.04
            ? `M${-w},${my} Q0,${cy} ${w},${my} Q0,${low + 6} ${-w},${my}Z`
            : `M${-w},${my} Q0,${cy + m * 3} ${w},${my}`);
          f.mouth.setAttribute('fill', op > 0.04 ? '#7a2f2c' : 'none');
          f.cheekL.setAttribute('opacity', E.blush); f.cheekR.setAttribute('opacity', E.blush);
        }
        return api;
      },
      // world position of right hand (approx, for attaching props)
      hold(side, builder) { const h = (side === 'L' ? L : R).hand; const gg = g(h); builder(gg); return gg; },
      handAnchor(side = 'R') { return (side === 'R' ? R : L).hand; },
    };
    return api;
  };

  // Simple background "crowd" figures (cheap, stylised, varied)
  S.crowdFigure = function (parent, seed, palette) {
    const r = S.rand(seed);
    const cols = palette || ['#c8643b', '#8fae8b', '#e9a46a', '#6b4a6e', '#5d8fb0', '#b9aa95', '#a9503a', '#d9c39a'];
    const skin = ['#e8b48f', '#c98b62', '#a86c47', '#f0c8a5', '#8a5636'][Math.floor(r() * 5)];
    const gg = g(parent);
    const c = cols[Math.floor(r() * cols.length)];
    el('path', { d: 'M-30,0 C-32,-50 -26,-88 -20,-96 C-8,-104 8,-104 20,-96 C26,-88 32,-50 30,0Z', fill: c }, gg);
    el('circle', { cx: 0, cy: -118, r: 20, fill: skin }, gg);
    if (r() < 0.6) el('path', { d: 'M-22,-112 C-24,-146 24,-146 22,-112 L24,-90 C10,-98 -10,-98 -24,-90Z', fill: cols[Math.floor(r() * cols.length)] }, gg);
    return gg;
  };
})();
