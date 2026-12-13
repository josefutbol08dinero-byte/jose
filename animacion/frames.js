const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const root = __dirname; const [,, out, W, H, fps, t0, t1, list] = process.argv;
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: +W, height: +H } });
  p.on('pageerror', e => console.log('pageerror:', e.message)); p.on('console', m => m.type() === 'error' && console.log('console:', m.text()));
  await p.route('http://local/**', r => { const f = path.join(root, decodeURIComponent(new URL(r.request().url()).pathname));
    const ct = f.endsWith('.js') ? 'text/javascript' : f.endsWith('.json') ? 'application/json' : f.endsWith('.woff2') ? 'font/woff2' : 'text/html';
    r.fulfill({ status: fs.existsSync(f) ? 200 : 404, contentType: ct, body: fs.existsSync(f) ? fs.readFileSync(f) : '' }); });
  await p.goto(`http://local/anim.html?w=${W}&h=${H}`); await p.waitForFunction(() => window.__ready, null, { timeout: 120000 });
  fs.mkdirSync(out, { recursive: true });
  const times = list ? list.split(',').map(Number) : null;
  const N = times ? times.length : Math.round((+t1 - +t0) * +fps);
  const st = Date.now();
  for (let i = 0; i < N; i++) {
    const t = times ? times[i] : +t0 + i / +fps;
    await p.evaluate(t => window.renderAt(t), t);
    const name = times ? `k_${String(i).padStart(2, '0')}.png` : `f_${String(Math.round(t * +fps)).padStart(5, '0')}.png`;
    await p.screenshot({ path: path.join(out, name), type: 'png' });
    if (i % 50 === 0) console.log(i, '/', N, ((Date.now() - st) / 1000).toFixed(1) + 's');
  }
  await b.close();
})();
