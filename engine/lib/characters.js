// Layered, reusable characters. One parametric rig; identity comes from options
// (skin, hair, clothing, era), performance from interchangeable pose + expression presets.
// Origin = between the feet. Full height ~ 430 units at scale 1.
(function () {
  const { el, g, set } = S;

  // browA: + raises inner brow ends; lidTilt: + droops outer lids (sad), - lowers inner lids (angry);
  // squint: lower-lid lift (smiles); eye: lid openness (1 normal, >1 wide)
  S.EXPR = {
    neutral:   { browA: 0,   browY: 0,  mouth: 0.15, open: 0,    eye: 1,    blush: 0.3,  lidTilt: 0,    squint: 0.05 },
    smile:     { browA: -2,  browY: -3, mouth: 0.9,  open: 0.08, eye: 0.9,  blush: 0.55, lidTilt: 0,    squint: 0.45 },
    joy:       { browA: -4,  browY: -6, mouth: 1,    open: 0.65, eye: 0.8,  blush: 0.7,  lidTilt: 0,    squint: 0.65 },
    sad:       { browA: 18,  browY: 1,  mouth: -0.55, open: 0,   eye: 0.68, blush: 0.2,  lidTilt: 3.5,  squint: 0.1 },
    worried:   { browA: 22,  browY: -5, mouth: -0.35, open: 0.12, eye: 1.05, blush: 0.15, lidTilt: 1.5, squint: 0 },
    hurt:      { browA: 24,  browY: 0,  mouth: -0.7, open: 0.18, eye: 0.62, blush: 0.15, lidTilt: 4,    squint: 0.2 },
    angry:     { browA: -22, browY: 5,  mouth: -0.5, open: 0.3,  eye: 0.95, blush: 0.5,  lidTilt: -4.5, squint: 0.15 },
    stern:     { browA: -14, browY: 3,  mouth: -0.2, open: 0,    eye: 0.88, blush: 0.25, lidTilt: -2.5, squint: 0.1 },
    surprised: { browA: 6,   browY: -10, mouth: 0,   open: 0.75, eye: 1.3,  blush: 0.3,  lidTilt: 0,    squint: 0 },
    relieved:  { browA: 10,  browY: -2, mouth: 0.6,  open: 0,    eye: 0.2,  blush: 0.5,  lidTilt: 1,    squint: 0.3 },
    pray:      { browA: 10,  browY: 0,  mouth: 0.05, open: 0,    eye: 0.05, blush: 0.3,  lidTilt: 1,    squint: 0, lh: "open", rh: "open" },
    thinking:  { browA: -8,  browY: -2, mouth: -0.1, open: 0,    eye: 0.85, blush: 0.25, lidTilt: -1,   squint: 0.15, lookX: 3, lookY: -3 },
    compassion:{ browA: 16,  browY: -2, mouth: 0.4,  open: 0,    eye: 0.78, blush: 0.45, lidTilt: 2,    squint: 0.3 },
    tearful:   { browA: 26,  browY: -1, mouth: -0.5, open: 0.1,  eye: 0.72, blush: 0.55, lidTilt: 4,    squint: 0.25, tear: 1 },
    resolve:   { browA: 4,   browY: 0,  mouth: 0.1,  open: 0,    eye: 0.82, blush: 0.3,  lidTilt: 0.5,  squint: 0.2 },
  };
  // shoulder/elbow angles (deg, 0 = arm hanging straight down, + = swing outward/up)
  S.POSE = {
    idle:      { ls: 8,   le: 6,   rs: 8,   re: 6,   lean: 0, tilt: 0, lh: "relaxed", rh: "relaxed" },
    relaxed:   { ls: 12,  le: 18,  rs: 12,  re: 18,  lean: 0, tilt: 2, lh: "relaxed", rh: "relaxed" },
    chest:     { ls: 8,   le: 6,   rs: -20, re: -128, lean: 0, tilt: -3, lh: "relaxed", rh: "open" },
    phone:     { ls: 8,   le: 6,   rs: -18, re: -112, lean: 2, tilt: 8, lh: "relaxed", rh: "hold" },
    open:      { ls: 58,  le: 22,  rs: 58,  re: 22,  lean: 0, tilt: 0, lh: "open", rh: "open" },
    pray:      { ls: -14, le: -118, rs: -14, re: -118, lean: 0, tilt: 6 },
    headHands: { ls: -32, le: -150, rs: -32, re: -150, lean: 6, tilt: 10, lh: "open", rh: "open" },
    beg:       { ls: -48, le: -40, rs: -48, re: -40, lean: 10, tilt: -8, lh: "open", rh: "open" },
    grab:      { ls: 8,   le: 6,   rs: 86,  re: 4,   lean: 8, tilt: -4, lh: "fist", rh: "fist" },
    point:     { ls: 8,   le: 6,   rs: 96,  re: 6,   lean: 0, tilt: -2, lh: "relaxed", rh: "point" },
    count:     { ls: 8,   le: 6,   rs: 30,  re: 108, lean: 0, tilt: 8, lh: "relaxed", rh: "point" },
    write:     { ls: -10, le: -95, rs: -24, re: -100, lean: 10, tilt: 14, lh: "open", rh: "hold" },
    offer:     { ls: -6,  le: -72, rs: -6,  re: -72, lean: 4, tilt: -10, lh: "open", rh: "open" },
    shrug:     { ls: 34,  le: 70,  rs: 34,  re: 70,  lean: 0, tilt: 6, lh: "open", rh: "open" },
    carry:     { ls: -18, le: -150, rs: -18, re: -150, lean: 12, tilt: 4, lh: "fist", rh: "fist" },
    wave:      { ls: 8,   le: 6,   rs: 140, re: 30,  lean: 0, tilt: -4, lh: "relaxed", rh: "open" },
    scroll:    { ls: -10, le: -80, rs: -10, re: -80, lean: 0, tilt: 4, lh: "hold", rh: "hold" },
    fists:     { ls: 4,   le: 10,  rs: 4,   re: 10,  lean: 4, tilt: -2, lh: "fist", rh: "fist" },
    cover:     { ls: -20, le: -140, rs: 8,  re: 6,   lean: 4, tilt: 8, lh: "open", rh: "relaxed" },
    reach:     { ls: 8,   le: 6,   rs: 70,  re: 20,  lean: 6, tilt: -4, lh: "relaxed", rh: "open" },
    plead:     { ls: -30, le: -70, rs: -30, re: -70, lean: 12, tilt: -10, lh: "open", rh: "open" },
    decree:    { ls: 8,   le: 6,   rs: 120, re: 8,   lean: -4, tilt: -4, lh: "relaxed", rh: "point" },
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
    const tor = g(torso); let torD;
    if (o.era === 'ancient') {
      torD = 'M-48,-318 C-66,-312 -70,-290 -68,-250 L-64,-160 C-30,-150 30,-150 64,-160 L68,-250 C70,-290 66,-312 48,-318Z';
      el('path', { d: torD, fill: o.robe || o.top }, tor);
      el('path', { d: 'M-30,-300 C-34,-260 -36,-210 -40,-170 M24,-290 C30,-250 34,-210 38,-168', stroke: shade, 'stroke-width': 4, fill: 'none', 'stroke-linecap': 'round' }, tor);
      el('path', { d: 'M-18,-318 L0,-284 L18,-318', fill: 'none', stroke: shade, 'stroke-width': 5 }, tor);
      if (o.mantle) el('path', { d: 'M-50,-318 C-20,-300 30,-230 66,-176 L66,-210 C40,-250 0,-300 -24,-322Z', fill: o.mantle }, tor);
      el('rect', { x: -66, y: -196, width: 132, height: 14, rx: 7, fill: o.sash || '#8a5a3a' }, tor);
    } else {
      torD = 'M-46,-318 C-64,-312 -68,-292 -66,-254 L-60,-164 C-28,-156 28,-156 60,-164 L66,-254 C68,-292 64,-312 46,-318Z';
      el('path', { d: torD, fill: o.top }, tor);
      el('path', { d: 'M-34,-250 C-30,-226 -36,-200 -40,-180 M30,-262 C34,-236 30,-206 36,-182', stroke: shade, 'stroke-width': 3.5, fill: 'none', 'stroke-linecap': 'round' }, tor);
      el('path', { d: 'M-20,-318 C-12,-300 12,-300 20,-318', fill: 'none', stroke: shade, 'stroke-width': 6 }, tor);
      el('path', { d: 'M-60,-172 C-28,-164 28,-164 60,-172', fill: 'none', stroke: shade, 'stroke-width': 6 }, tor);
    }
    // ---- lighting overlays (clipped to torso); updated per frame from light direction
    const torClip = S.uid('tc'); { const cp = el('clipPath', { id: torClip }, S.defs); el('path', { d: torD }, cp); }
    const torLight = g(tor, { 'clip-path': `url(#${torClip})` });
    const torShade = el('ellipse', { cx: 0, cy: -240, rx: 60, ry: 130, fill: 'rgba(30,18,60,0.22)', filter: 'url(#blur6)' }, torLight);
    const torRim = el('ellipse', { cx: 0, cy: -240, rx: 14, ry: 110, fill: 'rgba(255,236,200,0.20)', filter: 'url(#blur6)' }, torLight);
    if (o.crown) el('path', { d: 'M-50,-318 C-20,-300 20,-300 50,-318 L46,-300 C20,-284 -20,-284 -46,-300Z', fill: '#d9a93a' }, tor);
    const armFront = g(torso);
    // ---- hands: five interchangeable shapes, fingers pointing down the forearm (+y)
    const line = 'rgba(90,40,30,0.38)';
    function handShapes(parent) {
      const H = {};
      const mk = name => (H[name] = g(parent));
      const palm = p => el('rect', { x: -12, y: -2, width: 24, height: 22, rx: 10, fill: o.skin }, p);
      // relaxed: fingers together, slightly curled
      let p = mk('relaxed'); palm(p);
      el('path', { d: 'M-12,12 C-12,30 -6,34 0,34 C7,34 12,30 12,12Z', fill: o.skin }, p);
      el('path', { d: 'M-4,20 L-4,31 M4,20 L4,31', stroke: line, 'stroke-width': 1.6, 'stroke-linecap': 'round' }, p);
      el('path', { d: 'M11,4 C18,8 19,16 15,20', stroke: o.skin, 'stroke-width': 7, fill: 'none', 'stroke-linecap': 'round' }, p);
      // open: spread fingers
      p = mk('open'); palm(p);
      [[-9, -8], [-3, -3], [3, 3], [9, 8]].forEach(([x, a], k) => el('rect', { x: x - 3.2, y: 10, width: 6.4, height: k === 0 ? 17 : 21, rx: 3.2, fill: o.skin, transform: `rotate(${a},${x},12)` }, p));
      el('rect', { x: 8, y: 0, width: 7, height: 18, rx: 3.5, fill: o.skin, transform: 'rotate(-48,11,4)' }, p);
      // fist
      p = mk('fist'); palm(p);
      el('rect', { x: -13, y: 10, width: 26, height: 18, rx: 8, fill: o.skin }, p);
      el('path', { d: 'M-6,12 L-6,26 M0,12 L0,27 M6,12 L6,26', stroke: line, 'stroke-width': 1.5, 'stroke-linecap': 'round' }, p);
      el('path', { d: 'M12,6 C6,10 -2,12 -6,10', stroke: o.skin, 'stroke-width': 7, fill: 'none', 'stroke-linecap': 'round' }, p);
      el('path', { d: 'M12,6 C6,10 -2,12 -6,10', stroke: line, 'stroke-width': 1.2, fill: 'none', transform: 'translate(0,3.5)' }, p);
      // point: fist + extended index finger
      p = mk('point'); palm(p);
      el('rect', { x: -13, y: 10, width: 26, height: 16, rx: 8, fill: o.skin }, p);
      el('rect', { x: -11, y: 14, width: 7, height: 30, rx: 3.5, fill: o.skin }, p);
      el('path', { d: 'M1,13 L1,24 M7,13 L7,23', stroke: line, 'stroke-width': 1.5, 'stroke-linecap': 'round' }, p);
      el('path', { d: 'M12,6 C8,10 4,12 0,11', stroke: o.skin, 'stroke-width': 7, fill: 'none', 'stroke-linecap': 'round' }, p);
      // hold: curled around an object, thumb over the top
      p = mk('hold'); palm(p);
      el('path', { d: 'M-13,10 C-14,26 -4,30 4,28 C10,26 13,20 13,10Z', fill: o.skin }, p);
      el('path', { d: 'M-5,16 L-3,26 M3,15 L4,25', stroke: line, 'stroke-width': 1.5, 'stroke-linecap': 'round' }, p);
      el('path', { d: 'M12,2 C18,6 16,14 10,16', stroke: o.skin, 'stroke-width': 7, fill: 'none', 'stroke-linecap': 'round' }, p);
      return H;
    }
    // ---- arms
    function arm(parent, side) {
      const sh = g(parent); const up = g(sh);
      const sleeve = o.era === 'ancient' ? (o.robe || o.top) : o.top;
      el('rect', { x: -12, y: -4, width: 24, height: 72, rx: 12, fill: sleeve }, up);
      const fo = g(up); fo.setAttribute('transform', 'translate(0,64)');
      el('rect', { x: -11, y: -4, width: 22, height: 64, rx: 11, fill: sleeve }, fo);
      el('rect', { x: -10, y: 30, width: 20, height: 28, rx: 10, fill: o.skin }, fo);
      if (o.era === 'ancient') el('path', { d: 'M-12,40 C-4,46 4,46 12,40', stroke: 'rgba(20,18,40,0.14)', 'stroke-width': 4, fill: 'none' }, fo);
      const hg = g(fo, { transform: 'translate(0,52)' });
      const shapes = handShapes(hg);
      const hand = g(fo); hand.setAttribute('transform', 'translate(0,70)');
      return { sh, up, fo, hand, side, shapes };
    }
    const L = arm(armBack, -1), R = arm(armFront, 1);
    function setHand(A, name) { for (const k in A.shapes) A.shapes[k].setAttribute('display', k === name ? 'inline' : 'none'); }
    // ---- head
    const neck = el('rect', { x: -14, y: -342, width: 28, height: 34, rx: 10, fill: o.skin }, torso);
    const neckShade = el('rect', { x: -14, y: -342, width: 28, height: 16, rx: 8, fill: 'rgba(40,20,40,0.22)' }, torso);
    torso.insertBefore(neck, tor); torso.insertBefore(neckShade, tor);
    const head = g(torso);
    const hb = g(head), face = g(head), hf = g(head);
    const earL = el('ellipse', { cx: -48, cy: 4, rx: 10, ry: 13, fill: o.skin }, face);
    const earR = el('ellipse', { cx: 48, cy: 4, rx: 10, ry: 13, fill: o.skin }, face);
    const faceD = 'M-46,-6 C-48,-50 48,-50 46,-6 C46,32 26,56 0,56 C-26,56 -46,32 -46,-6Z';
    el('path', { d: faceD, fill: o.skin }, face);
    const faceClip = S.uid('fc'); { const cp = el('clipPath', { id: faceClip }, S.defs); el('path', { d: faceD }, cp); }
    const faceLight = g(face, { 'clip-path': `url(#${faceClip})` });
    // warm skin-tone form shadow, kept to the upper cheek/temple: never over the jaw, mouth or chin (a cool grey there reads as stubble)
    const faceShade = el('ellipse', { cx: 40, cy: -18, rx: 20, ry: 30, fill: 'rgba(150,70,50,0.16)', filter: 'url(#blur6)' }, faceLight);
    const faceRim = el('ellipse', { cx: -48, cy: 0, rx: 8, ry: 60, fill: 'rgba(255,238,205,0.30)', filter: 'url(#blur6)' }, faceLight);
    let feat;
    const eyeColor = o.eyeColor || '#4a3226';
    if (!o.back) {
      feat = g(face);
      const cheekL = el('ellipse', { cx: -27, cy: 19, rx: 10, ry: 6, fill: '#e0705f' }, feat);
      const cheekR = el('ellipse', { cx: 27, cy: 19, rx: 10, ry: 6, fill: '#e0705f' }, feat);
      function eye(sign) {
        const eg = g(feat);
        const cid = S.uid('ec'); const cp = el('clipPath', { id: cid }, S.defs);
        el('ellipse', { cx: 0, cy: 0, rx: 9.5, ry: 10.5 }, cp);
        const inner = g(eg, { 'clip-path': `url(#${cid})` });
        el('ellipse', { cx: 0, cy: 0, rx: 9.5, ry: 10.5, fill: '#fffaf1' }, inner);
        const iris = g(inner);
        el('circle', { cx: 0, cy: 0, r: 6.6, fill: eyeColor }, iris);
        el('circle', { cx: 0, cy: 0, r: 3.4, fill: '#1a1420' }, iris);
        el('circle', { cx: 2.2, cy: -2.4, r: 1.9, fill: '#fff' }, iris);
        el('circle', { cx: -2, cy: 2.4, r: 0.9, fill: '#fff', opacity: 0.8 }, iris);
        const lid = el('path', { d: '', fill: o.skin }, inner);
        const low = el('path', { d: '', fill: o.skin }, inner);
        const lash = el('path', { d: '', stroke: '#2a1d1a', 'stroke-width': 2.4, fill: 'none', 'stroke-linecap': 'round' }, eg);
        const tear = el('path', { d: 'M4,9 C5,13 7,16 5,19 C3,21 1,18 2,15Z', fill: '#bfe3ff', opacity: 0 }, eg);
        return { eg, iris, lid, low, lash, tear, sign };
      }
      const eL = eye(-1), eR = eye(1);
      const brow = sign => el('path', { d: 'M-11,1.5 C-6,-2.5 4,-3.5 11,-1 L11,3.2 C4,1.2 -6,2.2 -11,4.2Z', fill: o.browColor || o.hairColor, transform: '' }, feat);
      const browL = brow(-1), browR = brow(1);
      const nose = el('path', { d: '', fill: 'none', stroke: 'rgba(120,55,40,0.5)', 'stroke-width': 2.8, 'stroke-linecap': 'round' }, feat);
      const noseTip = el('ellipse', { cx: 0, cy: 12, rx: 4.5, ry: 3, fill: 'rgba(200,100,80,0.25)' }, feat);
      const mClip = S.uid('mc'); const mcp = el('clipPath', { id: mClip }, S.defs); const mClipPath = el('path', { d: '' }, mcp);
      const mouthFill = el('path', { d: '', fill: '#5a1f24' }, feat);
      const mouthIn = g(feat, { 'clip-path': `url(#${mClip})` });
      const teeth = el('rect', { x: -14, y: 0, width: 28, height: 6, rx: 2, fill: '#fbf6ee' }, mouthIn);
      const tongue = el('ellipse', { cx: 0, cy: 0, rx: 9, ry: 5, fill: '#c9605e' }, mouthIn);
      const mouth = el('path', { d: '', stroke: '#6e2f2a', 'stroke-width': 3.2, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, feat);
      const dimL = el('path', { d: '', stroke: 'rgba(110,47,42,0.5)', 'stroke-width': 2, fill: 'none', 'stroke-linecap': 'round' }, feat);
      const dimR = el('path', { d: '', stroke: 'rgba(110,47,42,0.5)', 'stroke-width': 2, fill: 'none', 'stroke-linecap': 'round' }, feat);
      feat._ = { cheekL, cheekR, eL, eR, browL, browR, nose, noseTip, mouth, mouthFill, mClipPath, teeth, tongue, dimL, dimR };
    }
    if (o.beard) {
      el('path', { d: 'M-46,0 C-46,52 -22,78 0,80 C22,78 46,52 46,0 C40,26 26,34 0,36 C-26,34 -40,26 -46,0Z', fill: o.beard }, o.back ? hb : face);
      if (!o.back) el('path', { d: 'M-16,30 Q0,22 16,30', stroke: o.beard, 'stroke-width': 7, fill: 'none', 'stroke-linecap': 'round' }, face);
      if (!o.back && feat) face.appendChild(feat); // keep mouth above the beard
    }
    face.appendChild(faceLight); // light/shade over skin and features alike
    HAIR[o.hair](o.hairColor, hb, hf, o);
    if (o.back) el('ellipse', { cx: 0, cy: -2, rx: 52, ry: 56, fill: o.hairColor }, hf);
    if (!o.back && o.hair !== 'bald') el('path', { d: 'M-30,-40 C-14,-50 10,-52 26,-44', stroke: 'rgba(255,240,220,0.22)', 'stroke-width': 5, fill: 'none', 'stroke-linecap': 'round' }, hf);
    if (o.crown) {
      el('path', { d: 'M-40,-40 L-44,-84 L-22,-60 L0,-92 L22,-60 L44,-84 L40,-40Z', fill: '#e2b13c' }, hf);
      el('path', { d: 'M-40,-40 L-44,-84 L-22,-60 L-20,-44Z', fill: 'rgba(120,70,10,0.25)' }, hf);
      el('circle', { cx: 0, cy: -58, r: 6, fill: '#b2343a' }, hf);
    }
    // contact shadow (in root so it stays on the ground)
    const ground = el('ellipse', { cx: 0, cy: 0, rx: 90, ry: 14, fill: 'rgba(20,12,30,0.22)', filter: 'url(#blur6)' }, root);
    root.insertBefore(ground, body);
    const rnd = S.rand(o.seed * 7919);
    const blinkOff = rnd() * 3, blinkEvery = 3.2 + rnd() * 1.6;

    const api = {
      root, L, R, head, o,
      update(t, st = {}) {
        const x = st.x || 0, y = st.y || 0, sc = st.scale || 1, flip = st.flip ? -1 : 1;
        const P = Object.assign({}, S.POSE.idle, st.pose || {});
        const E = Object.assign({ lookX: 0, lookY: 0, lidTilt: 0, squint: 0, tear: 0 }, S.EXPR.neutral, st.expr || {});
        const breath = Math.sin(t * 2 * Math.PI / 4.2 + o.seed) * 0.012 * (st.breath === undefined ? 1 : st.breath);
        const sway = S.wobble(t, o.seed, 0.6) * (st.idle === undefined ? 1 : st.idle);
        root.setAttribute('transform', `translate(${x},${y}) scale(${sc * flip},${sc}) ${st.rot ? `rotate(${st.rot})` : ''}`);
        if (st.opacity !== undefined) root.setAttribute('opacity', st.opacity);
        const lean = P.lean + sway * 1.2 + (st.leanAdd || 0);
        const kneelY = st.kneel ? 120 : 0;
        legs.setAttribute('opacity', st.kneel ? 0 : 1); kneelG.setAttribute('opacity', st.kneel ? 1 : 0);
        ground.setAttribute('rx', st.kneel ? 110 : 90);
        ground.setAttribute('opacity', st.shadow === undefined ? 1 : st.shadow);
        torso.setAttribute('transform', `translate(0,${kneelY}) rotate(${lean},0,-170) translate(0,-170) scale(1,${1 + breath}) translate(0,170)`);
        L.sh.setAttribute('transform', `translate(-52,-298) rotate(${P.ls + sway * 2})`);
        R.sh.setAttribute('transform', `translate(52,-298) rotate(${-(P.rs + sway * 2)})`);
        L.fo.setAttribute('transform', `translate(0,64) rotate(${P.le})`);
        R.fo.setAttribute('transform', `translate(0,64) rotate(${-P.re})`);
        setHand(L, st.lh || P.lh || 'relaxed'); setHand(R, st.rh || P.rh || 'relaxed');
        const tilt = P.tilt + (st.tilt || 0) + sway * 2.2;
        const turn = S.clamp(st.turn || 0, -1, 1);
        const nod = st.nod || 0;
        head.setAttribute('transform', `translate(0,${-386 + nod * 6}) rotate(${tilt},0,40)`);
        hb.setAttribute('transform', `translate(${-turn * 7},0)`); hf.setAttribute('transform', `translate(${turn * 3},0)`);
        // lighting: dir = -1 light from screen-left, +1 from right (world space)
        const Lt = Object.assign({ dir: -0.6, shade: 0.2, rim: 0.3 }, S.LIGHT || {}, st.light || {});
        const ld = Lt.dir * flip; // into local space
        faceShade.setAttribute('cx', -ld * 52 + turn * 10); faceShade.setAttribute('opacity', Math.min(0.9, Lt.shade / 0.2 * Math.min(1, Math.abs(ld) + 0.3)));
        faceRim.setAttribute('cx', ld * 48); faceRim.setAttribute('opacity', Lt.rim / 0.3 * Math.min(1, Math.abs(ld) + 0.2));
        if (Lt.rimColor) faceRim.setAttribute('fill', Lt.rimColor);
        torShade.setAttribute('cx', -ld * 70); torShade.setAttribute('opacity', Lt.shade / 0.2 * Math.min(1, Math.abs(ld) + 0.3));
        torRim.setAttribute('cx', ld * 64); torRim.setAttribute('opacity', Lt.rim / 0.3 * Math.min(1, Math.abs(ld) + 0.2));
        if (Lt.rimColor) torRim.setAttribute('fill', Lt.rimColor);
        // three-quarter turn: far ear hides, features slide toward the turn
        earL.setAttribute('opacity', S.clamp(1 + turn * 1.4)); earR.setAttribute('opacity', S.clamp(1 - turn * 1.4));
        earL.setAttribute('cx', -48 + Math.max(0, -turn) * -2); earR.setAttribute('cx', 48 + Math.max(0, turn) * 2);
        if (feat) {
          const f = feat._;
          const fx = turn * 16;
          // blink
          const bt = (t + blinkOff) % blinkEvery;
          const blink = (st.blink === false) ? 0 : (bt < 0.15 ? Math.sin(bt / 0.15 * Math.PI) : 0);
          const open = Math.max(0, E.eye * (1 - blink));
          const lx = S.clamp(E.lookX + (st.lookX || 0), -6, 6), ly = S.clamp(E.lookY + (st.lookY || 0), -5, 5);
          [f.eL, f.eR].forEach(e => {
            const far = (e.sign < 0 && turn > 0) || (e.sign > 0 && turn < 0);
            const sx = 1 - (far ? Math.abs(turn) * 0.38 : -Math.abs(turn) * 0.06);
            const ex = e.sign * 17 + fx + (far ? -e.sign * Math.abs(turn) * 5 : 0);
            e.eg.setAttribute('transform', `translate(${ex},-2) scale(${sx},1)`);
            e.iris.setAttribute('transform', `translate(${lx * 0.9},${ly * 0.7})`);
            // upper lid edge from openness (1 -> above iris; 0 -> closed); tilt droops the outer corner (+) or inner (-)
            const edge = -10.5 + (1 - Math.min(open, 1.35)) * 19 - Math.max(0, open - 1) * 2;
            const tl = E.lidTilt * (open > 0.05 ? 1 : 0);
            const outer = e.sign * 10, inner = -e.sign * 10;
            const yO = edge + tl, yI = edge - tl * 0.6;
            const xa = Math.min(outer, inner), xb = Math.max(outer, inner), ya = xa === outer ? yO : yI, yb = xb === outer ? yO : yI;
            e.lid.setAttribute('d', `M-12,-14 L12,-14 L12,${yb} Q0,${(ya + yb) / 2 + 2.5} -12,${ya}Z`);
            e.lash.setAttribute('d', `M${xa},${ya} Q0,${(ya + yb) / 2 + 2.5} ${xb},${yb}`);
            e.lash.setAttribute('stroke-width', open < 0.12 ? 2.6 : 2.2);
            const lo = 10.5 - E.squint * 8 - blink * 3;
            e.low.setAttribute('d', `M-12,14 L12,14 L12,${lo} Q0,${lo - 3 * E.squint} -12,${lo}Z`);
            e.tear.setAttribute('opacity', E.tear ? 0.85 * E.tear : 0);
          });
          // brows (thicker at the inner end)
          const by = -20 + E.browY - (1 - Math.min(1, open)) * -1.5;
          f.browL.setAttribute('transform', `translate(${-17 + fx},${by}) rotate(${-E.browA})`);
          f.browR.setAttribute('transform', `translate(${17 + fx},${by}) rotate(${E.browA}) scale(-1,1)`);
          // nose (shifts further than the eyes on a turn, giving depth)
          const nx = fx * 1.35;
          f.nose.setAttribute('d', `M${nx + 1 + turn * 3},5 Q${nx + 4 + turn * 4},11 ${nx - 1},12.5`);
          f.noseTip.setAttribute('cx', nx + turn * 2);
          // mouth
          const m = E.mouth, op = Math.max(0, E.open + (st.talk ? Math.max(0, Math.sin(t * 15) * 0.6 + Math.sin(t * 23) * 0.25) * 0.4 : 0));
          const mx = fx * 1.1, w = 12 + Math.max(0, m) * 4 - Math.min(0, op) * 0, my = 31;
          const cy = my + m * 8, low = cy + op * 15 + 4;
          if (op > 0.06) {
            const d = `M${mx - w},${my - m * 2} Q${mx},${cy + m * 2} ${mx + w},${my - m * 2} Q${mx},${low + 4} ${mx - w},${my - m * 2}Z`;
            f.mouthFill.setAttribute('d', d); f.mClipPath.setAttribute('d', d); f.mouth.setAttribute('d', d);
            f.mouthFill.setAttribute('display', 'inline');
            f.teeth.setAttribute('x', mx - 13); f.teeth.setAttribute('y', my - m * 2 + Math.min(m, 0) * 4 - 1); f.teeth.setAttribute('opacity', m > 0.2 || op > 0.45 ? 1 : 0);
            f.tongue.setAttribute('cx', mx); f.tongue.setAttribute('cy', low + 2);
          } else {
            f.mouthFill.setAttribute('display', 'none'); f.mClipPath.setAttribute('d', '');
            f.mouth.setAttribute('d', `M${mx - w},${my - m * 2.5} Q${mx},${cy + m * 3} ${mx + w},${my - m * 2.5}`);
          }
          const dk = Math.abs(m) > 0.35 ? 1 : 0;
          f.dimL.setAttribute('d', dk ? `M${mx - w - 2},${my - m * 4} q-2,${m * 3} 0,${m * 6}` : '');
          f.dimR.setAttribute('d', dk ? `M${mx + w + 2},${my - m * 4} q2,${m * 3} 0,${m * 6}` : '');
          f.cheekL.setAttribute('opacity', E.blush); f.cheekR.setAttribute('opacity', E.blush);
          f.cheekL.setAttribute('cx', -27 + fx * 0.9); f.cheekR.setAttribute('cx', 27 + fx * 0.9);
        }
        return api;
      },
      hold(side, builder) { const h = (side === 'L' ? L : R).hand; const gg = g(h); builder(gg); return gg; },
      handAnchor(side = 'R') { return (side === 'R' ? R : L).hand; },
    };
    return api;
  };

  // ---- smooth acting helpers: blend between expression/pose presets over `dur` seconds after each key
  S.blendObj = function (a, b, u) {
    const o = {};
    for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) {
      const va = a[k], vb = b[k];
      if (typeof va === 'number' || typeof vb === 'number') o[k] = S.lerp(va || 0, vb || 0, u);
      else o[k] = u < 0.5 ? (va !== undefined ? va : vb) : (vb !== undefined ? vb : va);
    }
    return o;
  };
  function track(table) {
    return function (t, keys, dur = 0.6) {
      const val = v => (typeof v === 'string' ? Object.assign({}, table[v]) : v);
      let i = 0; while (i + 1 < keys.length && t >= keys[i + 1][0]) i++;
      const cur = val(keys[i][1]);
      if (i === 0 || t >= keys[i][0] + dur) return cur;
      return S.blendObj(val(keys[i - 1][1]), cur, S.ease.inOut(S.inv(keys[i][0], keys[i][0] + dur, t)));
    };
  }
  S.exprAt = track(S.EXPR);
  S.poseAt = track(S.POSE);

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
