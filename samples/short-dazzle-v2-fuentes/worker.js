// usage: node worker.js <base> <data.json> <fps> <frames "a-b" or "f1,f2,..."> <out.mp4 | out.png>
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
(async () => {
  const [base, dataPath, fpsS, spec, out] = process.argv.slice(2); const fps = +fpsS;
  const frames = spec.includes('-') ? (() => { const [a, b] = spec.split('-').map(Number); return Array.from({ length: b - a }, (_, i) => a + i); })() : spec.split(',').map(Number);
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  pg.on('pageerror', e => console.error('PAGEERR', e.message));
  await pg.goto('file://' + base + '/scene.html');
  await pg.evaluate(async () => { await document.fonts.load('100px IB'); await document.fonts.load('60px IBo'); }); await pg.waitForTimeout(300);
  await pg.evaluate(d => setData(d), JSON.parse(fs.readFileSync(dataPath)));
  if (out.endsWith('.png')) {
    for (const f of frames) { await pg.evaluate(t => render(t), f / fps); await pg.screenshot({ path: out.replace('.png', `_${f}.png`) }); }
    await b.close(); return;
  }
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', String(fps), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  let j = 0;
  for (const f of frames) {
    await pg.evaluate(t => render(t), f / fps);
    const buf = await pg.screenshot({ type: 'jpeg', quality: 94 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (++j % 150 === 0) console.log(out, j, '/', frames.length);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
})();
