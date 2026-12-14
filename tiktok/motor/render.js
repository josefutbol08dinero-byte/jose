// Uso: node render.js <carpetaVideo> [--stills 1,5,10] [--from s --to s] [--fps 30]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const args = process.argv.slice(2); const dir = path.resolve(args[0]);
const opt = k => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : null; };
(async () => {
  const subs = JSON.parse(fs.readFileSync(path.join(dir, 'subs.json'), 'utf8'));
  const topo = JSON.parse(fs.readFileSync(require.resolve('world-atlas/countries-110m.json'), 'utf8'));
  const end = subs[subs.length - 1].e + 1.6;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => console.error('PAGE ERROR', e.message));
  await page.goto('file://' + path.join(__dirname, 'page.html'));
  for (const f of ['node_modules/d3-array/dist/d3-array.min.js', 'node_modules/d3-geo/dist/d3-geo.min.js', 'node_modules/topojson-client/dist/topojson-client.min.js', 'lib.js'])
    await page.addScriptTag({ path: path.join(__dirname, f) });
  const comun = path.join(dir, '..', 'comun.js');
  if (fs.existsSync(comun)) await page.addScriptTag({ path: comun });
  await page.addScriptTag({ path: path.join(dir, 'escenas.js') });
  await page.addScriptTag({ path: path.join(__dirname, 'motor.js') });
  await page.evaluate(() => document.fonts.ready);
  const starts = await page.evaluate(([s, tp, e]) => setup(s, tp, e), [subs, topo, end]);
  console.log('Escenas:', starts.map(x => x[1] + 's ' + x[0]).join(' | '));
  fs.writeFileSync(path.join(dir, 'sfx.json'), JSON.stringify(await page.evaluate(() => sfxEvents())));
  const el = await page.$('#wrap');
  if (opt('stills')) {
    fs.mkdirSync(path.join(dir, 'previews'), { recursive: true });
    for (const t of opt('stills').split(',').map(Number)) {
      await page.evaluate(t => renderAt(t), t);
      await el.screenshot({ path: path.join(dir, 'previews', `t${String(t).padStart(6, '0')}.jpg`), type: 'jpeg', quality: 80 });
    }
    await browser.close(); return;
  }
  const fps = +(opt('fps') || 30), from = +(opt('from') || 0), to = +(opt('to') || end);
  const out = path.join(dir, opt('out') || 'video_mudo.mp4');
  const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n = Math.round((to - from) * fps); const t0 = Date.now();
  for (let f = 0; f < n; f++) {
    await page.evaluate(t => renderAt(t), from + f / fps);
    const buf = await el.screenshot({ type: 'jpeg', quality: 93 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 300 === 0) console.log(`frame ${f}/${n} (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  await browser.close(); console.log('Listo:', out);
})();
