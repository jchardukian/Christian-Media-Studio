// Render painted thumbnails with title text (Nunito 1000, dark stroke), 1280x720 JPEG.
const { chromium } = require(require('path').join(require('child_process').execSync('npm root -g').toString().trim(), 'playwright'));
const path = require('path'), fs = require('fs');
const R = path.resolve(__dirname, '../../..');
const T = [
  ['thumb_ep001', ['STILL', 'HURTING?'], 'right'],
  ['thumb_worry', ['CAN’T STOP', 'WORRYING?'], 'right'],
  ['thumb_prayer', ['GOD, ARE', 'YOU THERE?'], 'right'],
  ['thumb_alone', ['COMPLETELY', 'ALONE?'], 'right'],
  ['thumb_doubt', ['IS DOUBT', 'A SIN?'], 'right'],
];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  for (const [id, lines, side] of T) {
    const img = 'file://' + path.join(__dirname, 'img/thumbs', id + '.png');
    const font = 'file://' + path.join(R, 'assets/fonts/Nunito[wght].ttf');
    const W = side === 'left' ? 560 : 640;
    const grad = side === 'right' ? 'to left' : 'to right';
    const html = `<html><head><style>
      @font-face{font-family:N;src:url("${font}")}
      body{margin:0;width:1280px;height:720px;overflow:hidden;background:url("${img}") center/cover}
      .s{position:absolute;inset:0;background:linear-gradient(${grad},rgba(11,16,34,.62) 0%,rgba(11,16,34,.35) 45%,rgba(11,16,34,0) 62%)}
      .t{position:absolute;top:50%;transform:translateY(-50%);${side}:56px;width:${W}px;text-align:center;font-family:N;font-weight:1000;line-height:.98;
         white-space:nowrap;letter-spacing:1px;filter:drop-shadow(0 6px 10px rgba(0,0,0,.55));text-shadow:0 0 2px #141a33,4px 0 0 #141a33,-4px 0 0 #141a33,0 4px 0 #141a33,0 -4px 0 #141a33,3px 3px 0 #141a33,-3px 3px 0 #141a33,3px -3px 0 #141a33,-3px -3px 0 #141a33,6px 0 0 #141a33,-6px 0 0 #141a33,0 6px 0 #141a33,0 -6px 0 #141a33,5px 5px 0 #141a33,-5px 5px 0 #141a33,5px -5px 0 #141a33,-5px -5px 0 #141a33}
      .t div{font-size:112px} .t div:first-child{color:#fbf3e4} .t div:last-child{color:#f2c14e}
    </style></head><body><div class="s"></div><div class="t">${lines.map(l => `<div>${l}</div>`).join('')}</div></body></html>`;
    const f = path.join(__dirname, 'out', '_thumb.html'); fs.writeFileSync(f, html); await p.goto('file://' + f);
    await p.evaluate(() => document.fonts.ready);
    // shrink to fit width
    await p.evaluate((W) => { for (const d of document.querySelectorAll('.t div')) { let s = 112; while (d.scrollWidth > W && s > 60) { s -= 4; d.style.fontSize = s + 'px'; } } }, W);
    await p.screenshot({ path: path.join(R, 'deliverables/thumbnails/v6', id + '.jpg'), type: 'jpeg', quality: 92 });
    console.log(id);
  }
  await b.close();
})();
