// Paintings Explained end card (adapted from episodes/verse/ai/endcard.js, alpha version only): the series tag (kicker +
// reference pill, same place as in the Short), the follow line (= the script's last spoken beat) and the channel name, as
// transparent frames; finish.sh lays them over the live, blurred, darkened and slowly pushing-in end of the track.
// usage: node endcard.js OUT.mov "PILL" SECONDS "KICKER" "Follow for more" "paintings explained"
const { chromium } = require(require('path').join(require('child_process').execSync('npm root -g').toString().trim(), 'playwright'));
const { spawn } = require('child_process'); const path = require('path'), fs = require('fs');
const R = path.resolve(__dirname, '../..'); const [OUT, REF, DUR, KICK, L1, L2] = [process.argv[2], process.argv[3], +process.argv[4], process.argv[5], process.argv[6], process.argv[7]];
const W = 1080, H = 1920, esc = t => t.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const F = n => 'file://' + path.join(R, 'assets/fonts', n);
const html = `<html><head><meta charset="utf-8"><style>
@font-face{font-family:N;src:url("${F('Nunito[wght].ttf')}")} @font-face{font-family:Fr;src:url("${F('Fraunces[SOFT,WONK,opsz,wght].ttf')}")}
body{margin:0;width:${W}px;height:${H}px;overflow:hidden;background:transparent}
.k{position:absolute;top:216px;width:100%;text-align:center;font:900 34px N;letter-spacing:7px;color:#f2c14e;text-shadow:0 2px 6px rgba(11,16,34,.6)}
.pill{position:absolute;top:258px;left:50%;transform:translateX(-50%);padding:0 38px;height:76px;line-height:76px;border-radius:38px;background:rgba(11,16,34,.74);border:3px solid #f2c14e;box-sizing:border-box;font:700 46px Fr;color:#fbf3e4;white-space:nowrap}
h1{position:absolute;top:760px;width:100%;text-align:center;margin:0;font:800 104px/1.08 Fr;color:#fbf3e4;text-shadow:0 4px 18px rgba(0,0,0,.6);animation:up .8s .2s ease both}
h1 span{color:#f2c14e}
p{position:absolute;top:1130px;width:100%;text-align:center;margin:0;font:800 46px N;letter-spacing:2px;color:rgba(251,243,228,.85);text-shadow:0 3px 12px rgba(0,0,0,.7);animation:up .8s .9s ease both}
@keyframes up{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
</style></head><body>
<div class="k">${esc(KICK)}</div><div class="pill">${esc(REF)}</div>
<h1>${esc(L1)}<br><span>${esc(L2)}</span></h1>
<p>The Bible, Lived</p></body></html>`;
(async () => {
  const f = OUT.replace(/\.mov$/, '.html'); fs.writeFileSync(f, html);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'png', '-i', '-', '-c:v', 'qtrle', '-pix_fmt', 'argb', OUT], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < Math.round(DUR * 30); i++) {
    await p.evaluate(t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }), i / 30 * 1000);
    ff.stdin.write(await p.screenshot({ type: 'png', omitBackground: true }));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log(OUT);
})();
