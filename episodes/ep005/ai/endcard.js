// ep005 "You pick the next story" end card: 2 thumbnails with numbers (1 Completely alone?, 2 Still waiting on God?; approval doc poll). node endcard.js long|short [background.png out.mp4] (the optional pair re-uses this card for another episode's extra Shorts)
const { chromium } = require(require('path').join(require('child_process').execSync('npm root -g').toString().trim(), 'playwright'));
const { spawn } = require('child_process'); const path = require('path'), fs = require('fs');
const R = path.resolve(__dirname, '../../..'); const mode = process.argv[2];
const [W, H, DUR] = mode === 'long' ? [1920, 1080, 7.6] : [1080, 1920, 6.4];
const tw = mode === 'long' ? 640 : 680, gap = mode === 'long' ? 40 : 34, th = tw * 9 / 16;
const top = mode === 'long' ? 330 : 560, headY = mode === 'long' ? 110 : 330, footY = mode === 'long' ? top + th + 110 : top + 2 * th + gap + 80;
const F = n => 'file://' + path.join(R, 'assets/fonts', n);
const thumbs = ['thumb_alone', 'thumb_waiting'].map(t => 'file://' + path.join(R, 'deliverables/thumbnails/v6', t + '.jpg'));
const html = `<html><head><style>
@font-face{font-family:N;src:url("${F('Nunito[wght].ttf')}")} @font-face{font-family:Fr;src:url("${F('Fraunces[SOFT,WONK,opsz,wght].ttf')}")}
body{margin:0;width:${W}px;height:${H}px;overflow:hidden;background:#0b1022}
.bg{position:absolute;inset:-40px;background:url("file://${process.argv[3] ? path.resolve(process.argv[3]) : path.join(__dirname, 'out', 'end_bg_' + mode + '.png')}") center/cover;filter:blur(18px) brightness(.45);animation:fi 1s ease both}
h1{position:absolute;top:${headY}px;width:100%;text-align:center;margin:0;font:800 ${mode === 'long' ? 78 : 84}px Fr;color:#fbf3e4;text-shadow:0 4px 18px rgba(0,0,0,.6);animation:up .8s .3s ease both;line-height:1.08}
h1 span{color:#f2c14e}
.g{position:absolute;left:${mode === 'long' ? (W - 2 * tw - gap) / 2 : (W - tw) / 2}px;top:${top}px;display:grid;grid-template-columns:${mode === 'long' ? `${tw}px ${tw}px` : `${tw}px`};gap:${gap}px}
.c{position:relative;width:${tw}px;height:${th}px;border-radius:18px;overflow:visible;animation:pop .7s ease both}
.c img{width:100%;height:100%;border-radius:18px;box-shadow:0 10px 30px rgba(0,0,0,.55);outline:4px solid rgba(251,243,228,.9);outline-offset:-2px}
.n{position:absolute;left:-18px;top:-18px;width:${mode === 'long' ? 78 : 84}px;height:${mode === 'long' ? 78 : 84}px;border-radius:50%;background:#f2c14e;color:#141a33;font:1000 ${mode === 'long' ? 50 : 54}px/${mode === 'long' ? 78 : 84}px N;text-align:center;box-shadow:0 6px 16px rgba(0,0,0,.5)}
p{position:absolute;top:${footY}px;width:100%;text-align:center;margin:0;font:900 ${mode === 'long' ? 54 : 62}px N;color:#fbf3e4;text-shadow:0 4px 14px rgba(0,0,0,.7);animation:up .8s 3.0s ease both}
p b{color:#f2c14e}
@keyframes fi{from{opacity:0}to{opacity:1}} @keyframes up{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
@keyframes pop{from{opacity:0;transform:scale(.9)}to{opacity:1;transform:none}}
</style></head><body><div class="bg"></div>
<h1>${mode === 'long' ? 'You pick the <span>next story</span>' : 'You pick the<br><span>next story</span>'}</h1>
<div class="g">${thumbs.map((t, i) => `<div class="c" style="animation-delay:${0.9 + i * 0.45}s"><img src="${t}"><div class="n">${i + 1}</div></div>`).join('')}</div>
<p>Comment <b>1 or 2</b> below</p></body></html>`;
(async () => {
  const f = process.argv[4] ? path.resolve(process.argv[4]) + '.html' : path.join(__dirname, 'out', `_end_${mode}.html`); fs.writeFileSync(f, html);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const out = process.argv[4] ? path.resolve(process.argv[4]) : path.join(__dirname, 'out', `endcard_${mode}.mp4`);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < Math.round(DUR * 30); i++) {
    await p.evaluate(t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }), i / 30 * 1000);
    ff.stdin.write(await p.screenshot({ type: 'jpeg', quality: 94 }));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log(out);
})();
