// Uso:  V=ascensor node render.js still out_dir t1 t2 ...   |   V=ascensor node render.js video out.mp4 [fps] [t_from] [t_to]
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const { chromium } = require('playwright');
const root = __dirname;
const mime = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.mjs': 'text/javascript' };
const server = http.createServer((req, res) => {
  const p = path.join(root, decodeURIComponent(req.url.split('?')[0]).replace(/^\/$/, '/index.html'));
  fs.readFile(p, (e, d) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': mime[path.extname(p)] || 'application/octet-stream' }); res.end(d); });
}).listen(0);
(async () => {
  const port = server.address().port;
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('console', (m) => console.log('[page]', m.text()));
  page.on('pageerror', (e) => console.log('[pageerror]', e.message));
  const V = process.env.V; await page.goto(`http://localhost:${port}/${({ '2d': 'index2d.html', h: 'index_h.html' })[process.env.ENGINE] ?? ''}?v=${V}`);
  await page.waitForFunction(() => window.__ready === true, null, { timeout: 60000 });
  const mode = process.argv[2];
  if (mode === 'still') {
    const dir = process.argv[3]; fs.mkdirSync(dir, { recursive: true });
    for (const t of process.argv.slice(4)) {
      const d = await page.evaluate((t) => window.frame(t), parseFloat(t));
      fs.writeFileSync(path.join(dir, `t${t}.jpg`), Buffer.from(d.split(',')[1], 'base64'));
    }
  } else {
    const out = process.argv[3], fps = parseInt(process.argv[4] || '24');
    const tl = JSON.parse(fs.readFileSync(path.join(root, 'videos', V, 'timeline.json')));
    const t0 = parseFloat(process.argv[5] || '0'), t1 = parseFloat(process.argv[6] || tl.total);
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'veryfast', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    const n = Math.floor((t1 - t0) * fps);
    for (let i = 0; i < n; i++) {
      const d = await page.evaluate((t) => window.frame(t), t0 + i / fps);
      if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise((r) => ff.stdin.once('drain', r));
      if (i % 60 === 0) console.log(`frame ${i}/${n}`);
    }
    ff.stdin.end(); await new Promise((r) => ff.on('close', r));
  }
  await browser.close(); server.close();
})();
