// Quick look: render a few still frames of a spec for visual QA.
// Usage: node engine/stills.js spec.json outDir t1 t2 ...
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
(async () => {
  const [spec, outDir, ...times] = process.argv.slice(2);
  fs.mkdirSync(outDir, { recursive: true });
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.error('page error:', e.message));
  p.on('console', m => console.log('console:', m.text()));
  await p.goto('file://' + path.resolve(__dirname, 'scene.html'));
  await p.evaluate(() => document.fonts.ready);
  const d = await p.evaluate(s => window.setup(JSON.parse(s)), fs.readFileSync(spec, 'utf8'));
  console.log('duration', d.duration.toFixed(1));
  for (const t of times) { const t0 = Date.now(); await p.evaluate(t => window.renderAt(t), Number(t));
    await p.screenshot({ path: `${outDir}/t${t}.jpg`, type: 'jpeg', quality: 85 }); console.log(t, Date.now() - t0, 'ms'); }
  await b.close();
})();
