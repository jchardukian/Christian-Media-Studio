// Bounded hero-scene comparison (R5): Anna's night close-up redrawn as a "premium" illustrated plate
// (hand-authored layered vector painting, original, $0) and animated with hybrid motion
// (parallax plates + puppet animation of eyes, lids, brows, mouth, tear, breath, hair).
// Render: node engine/render.js --scenes ../episodes/_lab/hero_premium.js --timings <{duration:12,beats:[]}> --out ...
(function () {
  const { el, g, kf, ramp, inv, clamp, lerp } = S;
  const D = 12;
  window.EPISODE_DURATION = D;
  const LG = (stops, x1, y1, x2, y2) => S.linGrad(stops, x1, y1, x2, y2);
  const RG = (stops, cx, cy, r) => S.radGrad(stops, cx, cy, r);

  S.addScene({ start: 0, dur: D, fadeIn: 0, fadeOut: 0, build(root) {
    // ---------------------------------------------------------------- filters
    const fBlur = (id, sd) => { const f = el('filter', { id, x: '-30%', y: '-30%', width: '160%', height: '160%' }, S.defs); el('feGaussianBlur', { stdDeviation: sd }, f); };
    fBlur('hpB3', 3); fBlur('hpB10', 10); fBlur('hpB24', 24); fBlur('hpB1', 1.2);
    const L = d => g(root, { 'data-depth': d });
    const far = L(0.2), back = L(0.45), mid = L(0.8), fig = L(1), fgL = L(1.35), light = L(1);

    // ---------------------------------------------------------------- far: wall + window night
    el('rect', { x: -300, y: -300, width: 2600, height: 1700, fill: LG([[0, '#141a35'], [0.55, '#1d2650'], [1, '#121730']]) }, far);
    // window
    const win = g(far, { transform: 'translate(1260,120)' });
    el('rect', { x: 0, y: 0, width: 520, height: 600, rx: 10, fill: LG([[0, '#0d1433'], [0.6, '#22336b'], [1, '#3b4f8c']]) }, win);
    el('circle', { cx: 360, cy: 150, r: 46, fill: '#f6efd6' }, win);
    el('circle', { cx: 360, cy: 150, r: 140, fill: RG([[0, '#cfd9ff', 0.45], [1, '#cfd9ff', 0]]) }, win);
    const r = S.rand(5);
    for (let i = 0; i < 70; i++) el('circle', { cx: r() * 520, cy: r() * 330, r: 0.8 + r() * 1.6, fill: '#fff', opacity: 0.3 + r() * 0.6 }, win);
    // distant rooftops and lit windows
    el('path', { d: 'M0,600 L0,440 L60,440 L60,400 L140,400 L140,455 L210,455 L210,380 L250,360 L290,380 L290,470 L380,470 L380,420 L450,420 L450,460 L520,460 L520,600Z', fill: '#0b1029' }, win);
    for (let i = 0; i < 22; i++) el('rect', { x: 10 + r() * 490, y: 410 + r() * 150, width: 7, height: 9, fill: '#ffcf73', opacity: 0.25 + r() * 0.6 }, win);
    // frame + mullions
    el('rect', { x: -14, y: -14, width: 548, height: 628, rx: 14, fill: 'none', stroke: '#2b2f4f', 'stroke-width': 28 }, win);
    el('rect', { x: 252, y: 0, width: 16, height: 600, fill: '#2b2f4f' }, win); el('rect', { x: 0, y: 292, width: 520, height: 16, fill: '#2b2f4f' }, win);
    el('rect', { x: -30, y: 600, width: 580, height: 34, rx: 6, fill: '#363a5e' }, win);
    // moonbeam across the room
    el('path', { d: 'M1290,140 L1760,140 L1300,1100 L420,1100Z', fill: LG([[0, '#b8c8ff', 0.22], [1, '#b8c8ff', 0]]), filter: 'url(#hpB10)', style: 'mix-blend-mode:screen' }, far);
    // curtain (folds as gradient strips)
    const cur = g(far, { transform: 'translate(1110,60)' });
    for (let i = 0; i < 6; i++) el('path', { d: `M${i * 34},0 C${i * 34 + 10},300 ${i * 30 - 10},520 ${i * 30 + 6},760 L${i * 30 + 40},760 C${i * 34 + 30},520 ${i * 34 + 46},300 ${i * 34 + 34},0Z`, fill: LG([[0, i % 2 ? '#5a2f45' : '#6e3a54'], [1, '#3d2033']], 0, 0, 1, 0) }, cur);
    el('rect', { x: -20, y: -20, width: 760, height: 16, rx: 8, fill: '#3b3150' }, cur);

    // ---------------------------------------------------------------- back: shelf, frames, lamp (soft focus)
    const shelf = g(back, { filter: 'url(#hpB3)' });
    el('rect', { x: 120, y: 300, width: 420, height: 18, rx: 4, fill: '#3a2c3c' }, shelf);
    const bc = ['#8a4b3c', '#3f5d6a', '#c29a4a', '#5e4a6e', '#6d7f5a', '#a9503a', '#2f4a6a'];
    let bx = 140; for (let i = 0; i < 11; i++) { const w = 18 + r() * 16, h = 70 + r() * 50; el('rect', { x: bx, y: 300 - h, width: w, height: h, rx: 3, fill: bc[i % bc.length], opacity: 0.85 }, shelf); bx += w + 3; }
    el('rect', { x: 180, y: 430, width: 150, height: 120, rx: 6, fill: '#2a2440', stroke: '#6a5a4a', 'stroke-width': 8 }, shelf);
    el('path', { d: 'M195,535 L240,480 L270,510 L300,470 L318,535Z', fill: '#3d4a74' }, shelf);
    // warm bedside lamp glow (off, faint)
    el('ellipse', { cx: 170, cy: 760, rx: 260, ry: 200, fill: RG([[0, '#ffb86b', 0.1], [1, '#ffb86b', 0]]) }, back);

    // ---------------------------------------------------------------- mid: headboard + pillow
    el('path', { d: 'M300,1100 L300,560 C300,520 330,500 370,500 L1350,500 C1390,500 1420,520 1420,560 L1420,1100Z', fill: LG([[0, '#3b2e4a'], [1, '#231c33']]) }, mid);
    for (let i = 0; i < 6; i++) el('rect', { x: 380 + i * 170, y: 540, width: 120, height: 300, rx: 50, fill: '#2c2340', opacity: 0.7 }, mid);
    el('path', { d: 'M420,880 C460,760 700,740 900,760 C1080,778 1250,770 1300,860 C1320,940 1250,1000 900,1000 C560,1000 400,960 420,880Z', fill: LG([[0, '#c9cbe0'], [1, '#8d90b4']]) }, mid);

    // ---------------------------------------------------------------- figure: Anna, premium bust
    const body = g(fig);       // breath / sway transform
    const SKIN = '#e9b48c', SKIN_D = '#c98a68', SKIN_L = '#f7d2b2', HAIR = '#3a241c', HAIR_L = '#6b4434';
    // back hair mass
    const hairBack = el('path', { d: 'M-205,-60 C-250,-300 -60,-380 40,-360 C210,-340 270,-200 240,-40 C232,80 250,200 215,300 C160,260 120,180 120,100 L-130,100 C-130,200 -160,270 -220,300 C-250,200 -215,90 -205,-60Z', fill: LG([[0, '#4a2e24'], [1, '#2a1a14']]) }, body);
    // sweater / shoulders
    const torso = g(body);
    el('path', { d: 'M-430,560 C-420,430 -330,360 -170,330 C-110,320 -70,300 -60,270 L70,270 C80,300 120,320 180,330 C340,360 440,430 450,560 L450,900 L-430,900Z', fill: LG([[0, '#d06e43'], [0.5, '#b9572f'], [1, '#8c3f22']]) }, torso);
    for (let i = -8; i <= 8; i++) el('path', { d: `M${i * 50},380 C${i * 52},520 ${i * 55},700 ${i * 56},900`, stroke: '#9c4a28', 'stroke-width': 3, opacity: 0.35, fill: 'none' }, torso);
    el('path', { d: 'M-110,300 C-60,350 70,350 120,300 C110,340 60,372 5,372 C-50,372 -100,340 -110,300Z', fill: '#a64d2a' }, torso);
    // neck with jaw shadow
    el('path', { d: 'M-68,150 L-70,310 C-30,345 40,345 78,310 L76,150Z', fill: LG([[0, SKIN_D], [0.55, SKIN], [1, SKIN]]) }, body);
    el('path', { d: 'M-70,160 C-30,230 40,232 78,160 L78,215 C40,255 -30,255 -70,215Z', fill: '#a8694f', opacity: 0.55, filter: 'url(#hpB3)' }, body);

    const head = g(body);       // head tilt / nod
    // ear (near side)
    el('path', { d: 'M-178,-20 C-215,-40 -222,40 -190,70 C-178,80 -168,60 -168,40Z', fill: SKIN_D }, head);
    // face shape
    const faceD = 'M-176,-120 C-186,-20 -178,80 -146,150 C-112,214 -52,252 4,254 C58,252 116,212 146,150 C176,80 184,-20 174,-120 C162,-232 92,-282 0,-282 C-92,-282 -164,-232 -176,-120Z';
    const fcid = S.uid('hpface'); { const cp = el('clipPath', { id: fcid }, S.defs); el('path', { d: faceD }, cp); }
    el('path', { d: faceD, fill: RG([[0, SKIN_L], [0.55, SKIN], [1, SKIN_D]], 0.55, 0.45, 0.7) }, head);
    const faceShade = g(head, { 'clip-path': `url(#${fcid})` });
    // form shading: shadow side (left, away from phone), cheek blush, jaw underplane, eye sockets
    el('ellipse', { cx: -175, cy: 10, rx: 90, ry: 260, fill: '#9c5e46', opacity: 0.38, filter: 'url(#hpB24)' }, faceShade);
    el('ellipse', { cx: 0, cy: 260, rx: 190, ry: 60, fill: '#9c5e46', opacity: 0.35, filter: 'url(#hpB10)' }, faceShade);
    const blushL = el('ellipse', { cx: -95, cy: 95, rx: 52, ry: 30, fill: '#e77f74', opacity: 0.35, filter: 'url(#hpB10)' }, faceShade);
    const blushR = el('ellipse', { cx: 105, cy: 95, rx: 52, ry: 30, fill: '#e77f74', opacity: 0.35, filter: 'url(#hpB10)' }, faceShade);
    el('ellipse', { cx: -78, cy: -10, rx: 70, ry: 40, fill: '#b2715a', opacity: 0.28, filter: 'url(#hpB10)' }, faceShade);
    el('ellipse', { cx: 88, cy: -10, rx: 70, ry: 40, fill: '#b2715a', opacity: 0.22, filter: 'url(#hpB10)' }, faceShade);

    // eyes
    const eyes = [];
    const mkEye = (cx, sign) => {
      const eg = g(head, { transform: `translate(${cx},-6)` });
      const cid = S.uid('hpeye'); const cp = el('clipPath', { id: cid }, S.defs); const clipP = el('path', {}, cp);
      const white = el('path', { fill: '#f3ece6' }, eg);
      const inner = g(eg, { 'clip-path': `url(#${cid})` });
      el('path', { d: 'M-50,-30 L50,-30 L50,-10 L-50,-10Z', fill: '#c9b8b4', opacity: 0.6, filter: 'url(#hpB3)' }, inner); // lid shadow on eyeball
      const iris = g(inner);
      el('circle', { r: 21, fill: RG([[0, '#8a5a32'], [0.6, '#5a361d'], [1, '#2d1b10']]) }, iris);
      for (let k = 0; k < 12; k++) { const a = k / 12 * Math.PI * 2; el('line', { x1: Math.cos(a) * 9, y1: Math.sin(a) * 9, x2: Math.cos(a) * 19, y2: Math.sin(a) * 19, stroke: '#a7774a', 'stroke-width': 1.2, opacity: 0.5 }, iris); }
      el('circle', { r: 8.5, fill: '#120b08' }, iris);
      const glint = el('circle', { cx: 7, cy: 6, r: 5, fill: '#e9f1ff' }, iris); // phone catchlight (below-right)
      el('circle', { cx: -7, cy: -8, r: 2.4, fill: '#fff', opacity: 0.9 }, iris);
      const wet = el('path', { fill: '#dbe8ff', opacity: 0 }, inner); // welling tear along lower lid
      const crease = el('path', { fill: 'none', stroke: '#a8694f', 'stroke-width': 3, 'stroke-linecap': 'round', opacity: 0.7 }, eg);
      const lidLine = el('path', { fill: 'none', stroke: '#24150f', 'stroke-width': 6, 'stroke-linecap': 'round' }, eg);
      const lashes = el('path', { fill: 'none', stroke: '#24150f', 'stroke-width': 3.2, 'stroke-linecap': 'round' }, eg);
      const lower = el('path', { fill: 'none', stroke: '#8a5040', 'stroke-width': 2.2, 'stroke-linecap': 'round', opacity: 0.8 }, eg);
      const bag = el('path', { fill: 'none', stroke: '#b97a62', 'stroke-width': 2, opacity: 0.45 }, eg);
      eyes.push({ eg, sign, clipP, white, iris, glint, wet, crease, lidLine, lashes, lower, bag });
    };
    mkEye(-80, -1); mkEye(88, 1);

    // brows (filled, tapered, hair strokes)
    const brows = [-1, 1].map(sign => {
      const bgp = g(head);
      const fill = el('path', { fill: '#3a241c' }, bgp);
      const strands = el('path', { fill: 'none', stroke: '#5a3a2c', 'stroke-width': 1.4, opacity: 0.7 }, bgp);
      return { sign, bgp, fill, strands };
    });

    // nose
    el('path', { d: 'M8,-30 C14,20 22,58 28,82', stroke: '#c48466', 'stroke-width': 4, fill: 'none', opacity: 0.55, filter: 'url(#hpB1)' }, head);
    el('ellipse', { cx: 10, cy: 92, rx: 34, ry: 18, fill: '#d3906f', opacity: 0.45, filter: 'url(#hpB3)' }, head);
    el('path', { d: 'M-20,96 C-12,110 0,108 8,102 C16,108 30,110 38,96', stroke: '#9a5c45', 'stroke-width': 3.4, fill: 'none', 'stroke-linecap': 'round' }, head);
    el('ellipse', { cx: 14, cy: 78, rx: 9, ry: 6, fill: '#fbe0c8', opacity: 0.8 }, head);

    // mouth
    const mouth = g(head, { transform: 'translate(8,162)' });
    const upLip = el('path', { fill: '#b9645a' }, mouth);
    const loLip = el('path', { fill: '#cc7a6c' }, mouth);
    const mLine = el('path', { fill: 'none', stroke: '#6e2f2c', 'stroke-width': 3.2, 'stroke-linecap': 'round' }, mouth);
    const lipHi = el('path', { fill: 'none', stroke: '#f2b2a2', 'stroke-width': 3, 'stroke-linecap': 'round', opacity: 0.7 }, mouth);

    // tear (rolls from the near eye down the cheek)
    const tearG = g(head);
    const streak = el('path', { fill: 'none', stroke: '#cfe0ff', 'stroke-width': 4, 'stroke-linecap': 'round', opacity: 0 }, tearG);
    const drop = el('path', { fill: RG([[0, '#ffffff'], [1, '#a9c4f2']], 0.35, 0.3, 0.8), opacity: 0 }, tearG);

    const faceLightG = g(head);
    // hair front: fringe, side locks, bun, rim light strands
    const hairFront = g(head);
    el('path', { d: 'M-186,-110 C-196,-250 -80,-320 20,-312 C150,-302 214,-210 186,-96 C150,-170 80,-200 30,-196 C-30,-150 -110,-140 -186,-110Z', fill: LG([[0, '#4f3127'], [1, '#2e1c15']]) }, hairFront);
    const lockL = el('path', { fill: HAIR }, hairFront);
    const lockR = el('path', { fill: HAIR }, hairFront);
    const bun = g(hairFront, { transform: 'translate(30,-322)' });
    el('ellipse', { rx: 92, ry: 74, fill: LG([[0, '#55352a'], [1, '#2f1d16']]) }, bun);
    for (let k = 0; k < 6; k++) el('path', { d: `M${-70 + k * 22},${-30 + (k % 2) * 8} C${-40 + k * 18},-70 ${20 + k * 10},-60 ${50 + k * 6},${-10 + k * 4}`, fill: 'none', stroke: HAIR_L, 'stroke-width': 2.4, opacity: 0.55 }, bun);
    for (let k = 0; k < 9; k++) el('path', { d: `M${-150 + k * 34},${-262 + Math.abs(k - 4) * 6} C${-120 + k * 30},-292 ${-60 + k * 26},-284 ${-20 + k * 24},${-246 + (k % 3) * 6}`, fill: 'none', stroke: HAIR_L, 'stroke-width': 2.2, opacity: 0.5 }, hairFront);
    const rimHair = el('path', { d: 'M150,-250 C210,-200 222,-120 205,-40', fill: 'none', stroke: '#c7d4ff', 'stroke-width': 6, opacity: 0.55, filter: 'url(#hpB3)' }, hairFront);
    const strayHairs = el('path', { fill: 'none', stroke: '#4a2e24', 'stroke-width': 1.6, opacity: 0.8 }, hairFront);

    // face light from the phone (cool, from below right) + moon rim on the left cheek edge
    const phoneLight = el('ellipse', { cx: 150, cy: 120, rx: 260, ry: 220, fill: '#bcd2ff', opacity: 0.18, filter: 'url(#hpB24)', 'clip-path': `url(#${fcid})` }, faceLightG);
    el('path', { d: faceD, fill: 'none', stroke: '#c9d6ff', 'stroke-width': 7, opacity: 0.35, filter: 'url(#hpB3)', 'clip-path': `url(#${fcid})` }, faceLightG);

    // ---------------------------------------------------------------- hand + phone (foreground of the figure)
    const handG = g(body);
    const phone = g(handG, { transform: 'translate(250,520) rotate(-14)' });
    el('rect', { x: -70, y: -130, width: 140, height: 260, rx: 22, fill: '#16171f' }, phone);
    const scr = el('rect', { x: -60, y: -118, width: 120, height: 236, rx: 14, fill: LG([[0, '#dfe9ff'], [1, '#a9bde8']]) }, phone);
    const note = g(phone, { transform: 'translate(0,-60)' });
    el('rect', { x: -52, y: -24, width: 104, height: 48, rx: 10, fill: '#fff' }, note);
    el('circle', { cx: -32, cy: 0, r: 12, fill: '#e58f86' }, note);
    el('text', { x: -32, y: 5, 'text-anchor': 'middle', 'font-family': 'Nunito', 'font-weight': 800, 'font-size': 14, fill: '#fff', text: 'L' }, note);
    el('text', { x: -14, y: -2, 'font-family': 'Nunito', 'font-weight': 800, 'font-size': 14, fill: '#2a2438', text: 'Leah' }, note);
    el('rect', { x: -14, y: 6, width: 54, height: 5, rx: 2.5, fill: '#c7c7d6' }, note);
    // fingers wrapping the phone
    el('path', { d: 'M170,660 C150,600 160,540 180,520 C190,560 200,600 215,640Z', fill: SKIN_D }, handG);
    el('path', { d: 'M310,470 C345,480 352,500 335,512 C318,515 305,505 300,492Z', fill: SKIN }, handG);
    el('path', { d: 'M316,520 C352,528 356,552 336,560 C318,562 306,550 304,538Z', fill: SKIN }, handG);
    el('path', { d: 'M150,700 C170,640 230,610 280,630 C300,680 270,760 220,790 C180,800 150,760 150,700Z', fill: LG([[0, SKIN], [1, SKIN_D]]) }, handG);
    el('path', { d: 'M140,900 C140,820 150,740 180,700 L260,740 C240,800 230,860 230,900Z', fill: LG([[0, '#c25f37'], [1, '#8c3f22']]) }, handG); // sleeve
    const screenGlow = el('ellipse', { cx: 250, cy: 470, rx: 300, ry: 260, fill: RG([[0, '#cfe0ff', 0.5], [1, '#cfe0ff', 0]]), style: 'mix-blend-mode:screen' }, handG);

    // ---------------------------------------------------------------- foreground: blurred blanket edge + dust motes
    el('path', { d: 'M-300,1120 C200,1010 700,1060 1100,1030 C1500,1000 1900,1060 2300,1020 L2300,1300 L-300,1300Z', fill: '#3a3d6a', filter: 'url(#hpB10)' }, fgL);
    const motes = []; const mr = S.rand(21);
    for (let i = 0; i < 28; i++) motes.push([el('circle', { r: 1.5 + mr() * 3, fill: '#dfe6ff', filter: 'url(#hpB1)' }, light), mr(), mr(), mr()]);

    // ---------------------------------------------------------------- animation
    const EX = (u) => {
      // timeline: 0-3 reading; 3.2 blink; 4-6 brows knit, eyes glisten; 5.5-7.5 tear wells; 7.5-10 tear rolls; 9.6-11 eyes close, exhale
      const sad = ramp(u, 3.8, 6.0);
      const close = ramp(u, 9.6, 10.6) * (1 - ramp(u, 11.4, 12));
      let open = lerp(0.78, 0.66, sad) * (1 - close * 0.97);
      const bl = Math.max(0, 1 - Math.abs(u - 3.25) / 0.12); open *= 1 - bl;
      const bl2 = Math.max(0, 1 - Math.abs(u - 7.1) / 0.12); open *= 1 - bl2;
      return { open, sad, close, lookX: lerp(6, 3, sad) + Math.sin(u * 0.9) * 1.2 + (u > 1.6 && u < 2.2 ? -4 : 0), lookY: 7, well: ramp(u, 5.4, 7.4), roll: inv(7.6, 10.2, u) };
    };
    return (u) => {
      const e = EX(u);
      // camera: slow push in and slight drift; parallax per layer
      const cam = { x: lerp(-40, 30, ramp(u, 0, D, 'sine')), y: lerp(10, -30, ramp(u, 0, D, 'sine')), z: lerp(1.0, 1.14, ramp(u, 0, D, 'sine')) };
      [[far, 0.2], [back, 0.45], [mid, 0.8], [fig, 1], [fgL, 1.35], [light, 1.1]].forEach(([l, d]) => {
        const z = 1 + (cam.z - 1) * d;
        l.setAttribute('transform', `translate(960,540) scale(${z}) translate(${-960 - cam.x * d},${-540 - cam.y * d})`);
      });
      // body: breath, exhale at the end, slight sway
      const breath = Math.sin(u * 1.9) * 4 + ramp(u, 9.8, 11) * 10 - ramp(u, 11, 12) * 6;
      body.setAttribute('transform', `translate(${830 + Math.sin(u * 0.5) * 4},${420 - breath * 0.4})`);
      head.setAttribute('transform', `rotate(${4 + e.sad * 3 + Math.sin(u * 0.7) * 1.2 - e.close * 2},0,160) translate(0,${e.sad * 6 + e.close * 8})`);
      torso.setAttribute('transform', `translate(0,${-breath * 0.3}) scale(1,${1 + breath * 0.002})`);
      handG.setAttribute('transform', `translate(0,${ramp(u, 9.8, 11) * 40}) rotate(${ramp(u, 9.8, 11) * 4},250,700)`);
      // eyes
      eyes.forEach(E => {
        const o = e.open, w = 50, top = -30 * o - 4, bot = 16 * Math.max(o, 0.15);
        const shape = `M${-w},2 C${-w * 0.55},${top} ${w * 0.5},${top - 2} ${w},-2 C${w * 0.55},${bot} ${-w * 0.5},${bot + 2} ${-w},2Z`;
        E.clipP.setAttribute('d', shape); E.white.setAttribute('d', shape);
        E.iris.setAttribute('transform', `translate(${e.lookX},${e.lookY * 0.8 + (1 - o) * 4})`);
        E.glint.setAttribute('r', 4 + e.sad * 2.5 + e.well * 1.5);
        E.wet.setAttribute('d', `M${-w + 6},${bot - 2} C${-w * 0.4},${bot + 4} ${w * 0.4},${bot + 4} ${w - 6},${bot - 4} L${w - 6},${bot + 6} L${-w + 6},${bot + 6}Z`);
        E.wet.setAttribute('opacity', 0.55 * Math.max(e.sad * 0.4, e.well) * (E.sign > 0 ? 1 : 0.7));
        // upper lid follows the opening; sad lids tilt (inner corners lifted)
        const tilt = e.sad * 6 * E.sign;
        const lidTop = `M${-w - 4},${2 + tilt * -0.4} C${-w * 0.55},${top - 2} ${w * 0.5},${top - 4} ${w + 4},${-2 + tilt * 0.4}`;
        E.lidLine.setAttribute('d', lidTop);
        E.crease.setAttribute('d', `M${-w + 4},${top - 16} C${-w * 0.3},${top - 30} ${w * 0.4},${top - 30} ${w - 2},${top - 14}`);
        E.crease.setAttribute('opacity', 0.7 * o + 0.1);
        const ox = E.sign > 0 ? 1 : -1;
        E.lashes.setAttribute('d', [0, 1, 2].map(k => { const x = ox * (w - 4 - k * 12), y = top * (0.25 + k * 0.25) - 2; return `M${x},${y} q${ox * 10},${-6 - k} ${ox * 16},${-12 - k * 2}`; }).join(' '));
        E.lower.setAttribute('d', `M${-w * 0.8},${bot - 1} C${-w * 0.3},${bot + 4} ${w * 0.3},${bot + 4} ${w * 0.85},${bot - 3}`);
        E.bag.setAttribute('d', `M${-w * 0.6},${bot + 14} C${-w * 0.2},${bot + 20} ${w * 0.3},${bot + 20} ${w * 0.7},${bot + 12}`);
      });
      // brows: inner ends lift and pinch with sadness
      brows.forEach(B => {
        const s = B.sign, cx = s > 0 ? 88 : -80, y = -78 - e.sad * 4, inner = -e.sad * 22;
        const xi = cx - s * 52, xo = cx + s * 58;
        B.fill.setAttribute('d', `M${xi},${y + inner + 4} C${cx - s * 20},${y - 14 + inner * 0.5} ${cx + s * 30},${y - 18} ${xo},${y - 2} C${cx + s * 30},${y - 8} ${cx - s * 20},${y - 2 + inner * 0.4} ${xi},${y + inner + 14}Z`);
        B.strands.setAttribute('d', [0, 1, 2, 3].map(k => `M${xi + s * (10 + k * 22)},${y + inner * (1 - k * 0.3) + 8} l${s * 14},-8`).join(' '));
      });
      // mouth: lips press, corners down, slight tremble, part on the exhale
      const sad = e.sad, part = ramp(u, 9.9, 10.6) * (1 - ramp(u, 11.2, 12)) * 7, tr = sad * Math.sin(u * 23) * 0.8;
      const cy = sad * 6, w = 46 - sad * 6;
      upLip.setAttribute('d', `M${-w},${cy} C${-w * 0.6},-8 ${-12},-14 0,-8 C${12},-14 ${w * 0.6},-8 ${w},${cy} C${w * 0.5},${2 + tr} ${-w * 0.5},${2 + tr} ${-w},${cy}Z`);
      loLip.setAttribute('d', `M${-w},${cy} C${-w * 0.5},${4 + part} ${w * 0.5},${4 + part} ${w},${cy} C${w * 0.6},${20 + part} ${-w * 0.6},${20 + part} ${-w},${cy}Z`);
      mLine.setAttribute('d', `M${-w},${cy} C${-w * 0.5},${2 + tr + part * 0.4} ${w * 0.5},${2 + tr + part * 0.4} ${w},${cy}`);
      lipHi.setAttribute('d', `M${-w * 0.35},${12 + part} C${-w * 0.1},${15 + part} ${w * 0.2},${15 + part} ${w * 0.4},${11 + part}`);
      blushL.setAttribute('opacity', 0.32 + sad * 0.2); blushR.setAttribute('opacity', 0.32 + sad * 0.2);
      // tear: wells on the near (right) eye's lower lid, then rolls along the cheek
      const tx = 88 + 30, ty0 = 14;
      const p = ease(e.roll), ty = ty0 + p * 200, tx2 = tx + Math.sin(p * 2.2) * 14;
      const dr = 7 + e.well * 4 - p * 2;
      drop.setAttribute('d', `M${tx2},${ty - dr * 1.8} C${tx2 + dr},${ty - dr * 0.3} ${tx2 + dr},${ty + dr} ${tx2},${ty + dr} C${tx2 - dr},${ty + dr} ${tx2 - dr},${ty - dr * 0.3} ${tx2},${ty - dr * 1.8}Z`);
      drop.setAttribute('opacity', e.well > 0.6 ? clamp((e.well - 0.6) * 3) * (1 - ramp(u, 10.4, 11)) : 0);
      streak.setAttribute('d', `M${tx},${ty0} C${tx + 8},${ty0 + p * 70} ${tx2 + 4},${ty - 60 * p} ${tx2},${ty}`);
      streak.setAttribute('opacity', e.roll > 0 ? 0.45 * (1 - ramp(u, 11, 12) * 0.5) : 0);
      // hair: side locks sway; stray hairs drift
      const sw = Math.sin(u * 1.1) * 4;
      lockL.setAttribute('d', `M-186,-120 C-200,-20 ${-196 + sw},120 ${-168 + sw},220 C-150,150 -150,40 -150,-60Z`);
      lockR.setAttribute('d', `M176,-120 C200,-10 ${196 + sw},110 ${172 + sw},210 C150,140 150,30 140,-70Z`);
      strayHairs.setAttribute('d', `M-60,-200 C-40,${-250 + sw} 10,${-260 + sw} 40,-215 M100,-205 C120,${-240 + sw * 0.6} 150,${-235 + sw} 160,-200`);
      rimHair.setAttribute('opacity', 0.45 + Math.sin(u * 0.8) * 0.08);
      // phone glow flickers with scrolling, fades as she lowers it
      const fl = 0.9 + Math.sin(u * 7.3) * 0.04 + (u > 1.5 && u < 2.3 ? 0.12 : 0);
      const dim = 1 - ramp(u, 10, 11.2) * 0.5;
      phoneLight.setAttribute('opacity', 0.2 * fl * dim + e.sad * 0.03);
      screenGlow.setAttribute('opacity', fl * dim);
      scr.setAttribute('opacity', 0.85 + fl * 0.1);
      note.setAttribute('transform', `translate(0,${-60 - (u > 1.5 && u < 2.3 ? (u - 1.5) * 30 : u >= 2.3 ? 24 : 0)})`);
      motes.forEach(([m, a, b, c], i) => { const x = 1300 - ((u * (12 + c * 20) + a * 900) % 900), y = 300 + b * 700 + Math.sin(u * 0.8 + i) * 20; S.set(m, { cx: x, cy: y, opacity: 0.25 + 0.35 * Math.sin(u * 1.3 + i) ** 2 }); });
    };
    function ease(t) { return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }
  } });
})();
