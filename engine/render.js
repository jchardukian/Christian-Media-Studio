// Frame renderer: drives stage.html in headless Chromium, pipes JPEG frames to ffmpeg.
// node engine/render.js --scenes ../episodes/ep001/scenes.js --timings episodes/ep001/build/narration_timings.json
//   --out out.mp4 [--from 0 --to 30] [--fps 30] [--w 1920 --h 1080] [--workers 4] [--stills 5,20,40 --stillDir dir]
const { chromium } = require(require('path').join(require('child_process').execSync('npm root -g').toString().trim(), 'playwright'));
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
const A = {}; process.argv.slice(2).forEach((a, i, arr) => { if (a.startsWith('--')) A[a.slice(2)] = arr[i + 1]; });
const fps = +(A.fps || 30), W = +(A.w || 1920), H = +(A.h || 1080), workers = +(A.workers || 4);
const timings = JSON.parse(fs.readFileSync(A.timings, 'utf8'));
const extra = A.extra ? JSON.parse(fs.readFileSync(A.extra, 'utf8')) : {};
const ALPHA = !!A.alpha;  // --alpha 1: transparent background, no vignette/grain; output must be .mov (qtrle with alpha)
const stageUrl = 'file://' + path.resolve(__dirname, 'stage.html') + `?w=${W}&h=${H}` + (ALPHA ? '&alpha=1' : '');

async function openPage(browser) {
  const page = await browser.newPage({ viewport: { width: W, height: H } });
  page.on('pageerror', e => console.error('PAGE ERROR', e.message));
  page.on('console', m => { if (m.type() === 'error') console.error('console:', m.text()); });
  await page.goto(stageUrl);
  const info = await page.evaluate(([s, t, x]) => window.loadEpisode(s, t, x), [A.scenes, timings, extra]);
  return { page, info };
}

async function renderRange(browser, from, to, file, idx) {
  const { page } = await openPage(browser);
  const enc = ALPHA ? ['-c:v', 'qtrle', '-pix_fmt', 'argb'] : ['-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p'];
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', ALPHA ? 'png' : 'mjpeg', '-i', '-',
    ...enc, '-r', String(fps), file], { stdio: ['pipe', 'inherit', 'inherit'] });
  const f0 = Math.round(from * fps), f1 = Math.round(to * fps);
  const t0 = Date.now();
  for (let f = f0; f < f1; f++) {
    await page.evaluate(t => S.renderAt(t), f / fps);
    const buf = ALPHA ? await page.screenshot({ type: 'png', omitBackground: true }) : await page.screenshot({ type: 'jpeg', quality: 94 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if ((f - f0) % (fps * 20) === 0) console.log(`[w${idx}] ${(f / fps).toFixed(1)}s  (${((f - f0) / Math.max(1, (Date.now() - t0) / 1000)).toFixed(1)} fps)`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await page.close();
}

(async () => {
  const browser = await chromium.launch();
  if (A.stills) {
    const { page, info } = await openPage(browser);
    fs.mkdirSync(A.stillDir, { recursive: true });
    for (const t of A.stills.split(',').map(Number)) {
      await page.evaluate(t => S.renderAt(t), t);
      await page.screenshot({ path: path.join(A.stillDir, `still_${String(t).padStart(6, '0')}.png`), omitBackground: ALPHA });
    }
    console.log('stills done', info); await browser.close(); return;
  }
  const { info, page } = await openPage(browser); await page.close();
  const from = +(A.from || 0), to = +(A.to || info.duration);
  const n = Math.max(1, Math.min(workers, Math.ceil((to - from) / 10)));
  const seg = (to - from) / n; const parts = [];
  const tmp = A.out + '.parts'; fs.mkdirSync(tmp, { recursive: true });
  const t0 = Date.now();
  await Promise.all(Array.from({ length: n }, (_, i) => {
    const a = from + seg * i, b = i === n - 1 ? to : from + seg * (i + 1);
    const a2 = Math.round(a * fps) / fps, b2 = Math.round(b * fps) / fps;
    const file = path.join(tmp, `p${i}.${ALPHA ? 'mov' : 'mp4'}`); parts.push(file);
    return renderRange(browser, a2, b2, file, i);
  }));
  fs.writeFileSync(path.join(tmp, 'list.txt'), parts.map(p => `file '${path.resolve(p)}'`).join('\n'));
  await new Promise(r => spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'list.txt'), '-c', 'copy', A.out], { stdio: 'inherit' }).on('close', r));
  console.log(`rendered ${(to - from).toFixed(1)}s in ${((Date.now() - t0) / 1000).toFixed(0)}s -> ${A.out}`);
  await browser.close();
})();
