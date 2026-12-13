const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const root = __dirname;
const out = process.argv[2];
const jobs = JSON.parse(process.argv[3]);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('console', m => m.type() === 'error' && console.log('console:', m.text()));
  p.on('pageerror', e => console.log('pageerror:', e.message));
  await p.route('http://local/**', r => {
    const f = path.join(root, decodeURIComponent(new URL(r.request().url()).pathname));
    const ct = f.endsWith('.js') ? 'text/javascript' : 'text/html';
    r.fulfill({ status: fs.existsSync(f) ? 200 : 404, contentType: ct, body: fs.existsSync(f) ? fs.readFileSync(f) : '' });
  });
  for (const [name, q, w, h] of jobs) {
    await p.setViewportSize({ width: w, height: h });
    await p.goto(`http://local/index.html?${q}&w=${w}&h=${h}`);
    await p.waitForFunction(() => window.__done, null, { timeout: 120000 });
    await p.locator('canvas').screenshot({ path: path.join(out, name) });
    console.log('ok', name);
  }
  await b.close();
})();
