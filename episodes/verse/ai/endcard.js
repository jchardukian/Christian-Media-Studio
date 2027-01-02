// Verse in Context end card (adapted from ep004's endcard.js; no poll): the series tag (same place as in the Short),
// "Follow for more verses in context" (= the script's last spoken beat) and the channel name, over a slow-drifting blurred
// frame of the Short. usage: node endcard.js N "Reference" SECONDS   ->  out/endcard_v00N.mp4 (bg: out/end_bg_v00N.png)
const { chromium } = require(require('path').join(require('child_process').execSync('npm root -g').toString().trim(), 'playwright'));
const { spawn } = require('child_process'); const path = require('path'), fs = require('fs');
const R = path.resolve(__dirname, '../../..'); const [N, REF, DUR] = [process.argv[2], process.argv[3], +process.argv[4]];
const W = 1080, H = 1920;
// ENDCARD_ALPHA=1 (opt-in, v007/v008): no background, transparent PNG frames -> out/endcard_v00N_alpha.mov; finish.sh lays it
// over the live, blurred and darkened end of the track instead of a frozen frame.
const ALPHA = process.env.ENDCARD_ALPHA === '1';
// ENDCARD_NUM_NUNITO=1 (opt-in, skit s001 2026-12-17): the reference pill in Nunito, so every digit on screen is Nunito.
// Opt-in per-Short end card text (v012 2026-12-10): an "endcard" block in episodes/verse/v0NN.json, e.g.
// {"kicker": "ELIJAH & ELISHA · 1 of 3", "lines": ["Part 2:", "a general, a river,", "and seven dips"], "follow": "Follow for more"}
// (first line cream, the rest gold, then the follow line), so the card matches the Short's own last spoken line. Without the
// block the card is unchanged ("VERSE IN CONTEXT" / "Follow for more verses in context").
// ENDCARD_SPEC / ENDCARD_OUT (opt-in, ep006 spin-off Shorts 2026-12-14): read the "endcard" block from another script file
// and write the card to another path (ALPHA only); the verse Shorts are unchanged.
const SJ = process.env.ENDCARD_SPEC || path.join(R, 'episodes/verse', `v${N.padStart(3, '0')}.json`);
const EC = (fs.existsSync(SJ) && JSON.parse(fs.readFileSync(SJ, 'utf8')).endcard) || null;
const esc = t => t.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const KICK = EC && EC.kicker ? esc(EC.kicker) : 'VERSE IN CONTEXT';
const H1 = EC ? EC.lines.map((l, i) => i ? `<span>${esc(l)}</span>` : esc(l)).join('<br>') : 'Follow for more<br><span>verses in context</span>';
const H1CSS = EC ? `font-size:${EC.size || (EC.lines.length > 2 ? 92 : 104)}px;top:${EC.lines.length > 2 ? 700 : 760}px` : '';
const FOLLOW = EC && EC.follow ? `<div class="f">${esc(EC.follow)}</div>` : '';
const F = n => 'file://' + path.join(R, 'assets/fonts', n);
const html = `<html><head><meta charset="utf-8"><style>
@font-face{font-family:N;src:url("${F('Nunito[wght].ttf')}")} @font-face{font-family:Fr;src:url("${F('Fraunces[SOFT,WONK,opsz,wght].ttf')}")}
body{margin:0;width:${W}px;height:${H}px;overflow:hidden;background:${ALPHA ? 'transparent' : '#0b1022'}}
.bg{position:absolute;inset:-60px;background:url("file://${path.join(__dirname, 'out', 'end_bg_v' + N.padStart(3, '0') + '.png')}") center/cover;filter:blur(18px) brightness(.42);animation:drift ${DUR}s linear both}
.k{position:absolute;top:216px;width:100%;text-align:center;font:900 34px N;letter-spacing:7px;color:#f2c14e;text-shadow:0 2px 6px rgba(11,16,34,.6)}
.pill{position:absolute;top:258px;left:50%;transform:translateX(-50%);padding:0 38px;height:76px;line-height:76px;border-radius:38px;background:rgba(11,16,34,.74);border:3px solid #f2c14e;box-sizing:border-box;font:${process.env.ENDCARD_NUM_NUNITO === '1' ? '800 46px N' : '700 46px Fr'};color:#fbf3e4;white-space:nowrap}
h1{position:absolute;top:760px;width:100%;text-align:center;margin:0;font:800 104px/1.08 Fr;color:#fbf3e4;text-shadow:0 4px 18px rgba(0,0,0,.6);animation:up .8s .2s ease both}
h1 span{color:#f2c14e}
${EC ? `h1.ec{${H1CSS}} .f{position:absolute;top:1060px;width:100%;text-align:center;font:800 64px N;color:#fbf3e4;text-shadow:0 3px 12px rgba(0,0,0,.7);animation:up .8s .6s ease both}\n` : ''}p{position:absolute;top:${FOLLOW ? 1190 : 1130}px;width:100%;text-align:center;margin:0;font:800 46px N;letter-spacing:2px;color:rgba(251,243,228,.85);text-shadow:0 3px 12px rgba(0,0,0,.7);animation:up .8s .9s ease both}
@keyframes drift{from{transform:scale(1.0)}to{transform:scale(1.08)}} @keyframes up{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
</style></head><body>${ALPHA ? '' : '<div class="bg"></div>'}
<div class="k">${KICK}</div><div class="pill">${REF}</div>
<h1${EC ? ' class="ec"' : ''}>${H1}</h1>${FOLLOW}
<p>The Bible, Lived</p></body></html>`;
(async () => {
  const f = path.join(__dirname, 'out', `_end_v${N.padStart(3, '0')}.html`); fs.writeFileSync(f, html);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const out = process.env.ENDCARD_OUT || path.join(__dirname, 'out', ALPHA ? `endcard_v${N.padStart(3, '0')}_alpha.mov` : `endcard_v${N.padStart(3, '0')}.mp4`);
  const enc = ALPHA ? ['-c:v', 'png', '-i', '-', '-c:v', 'qtrle', '-pix_fmt', 'argb'] : ['-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p'];
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', ...enc, out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < Math.round(DUR * 30); i++) {
    await p.evaluate(t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }), i / 30 * 1000);
    ff.stdin.write(await p.screenshot(ALPHA ? { type: 'png', omitBackground: true } : { type: 'jpeg', quality: 94 }));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log(out);
})();
