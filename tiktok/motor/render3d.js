// Uso: node render3d.js <carpetaVideo> [--stills 1,5,10] [--from s --to s] [--fps 30]
// La carpeta debe tener subs.json y escenas3d.js (define window.SHOTS = function(at){ return [...] }).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const args = process.argv.slice(2); const dir = path.resolve(args[0]);
const opt = k => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : null; };
const M = __dirname;
const files = {
  '/': path.join(M, 'page3d.html'),
  '/three.js': path.join(M, 'node_modules/three/build/three.module.min.js'),
  '/lib3d.js': path.join(M, 'lib3d.js'),
  '/sets3d.js': path.join(M, 'sets3d.js'),
  '/cartoon.js': path.join(M, 'cartoon.js'),
  '/toon3d.js': path.join(M, 'toon3d.js'),
  '/escenas3d.js': path.join(dir, 'escenas3d.js'),
};
const types = { '.html': 'text/html', '.js': 'text/javascript', '.woff2': 'font/woff2' };

const ENGINE = `
window.setup3d = function (subs, end) {
  window.SUBS = subs; L.setSubs(subs);
  const norm = s => s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]/g, '');
  const at = (phrase, n = 1) => {
    const p = phrase.split(/\\s+/).map(norm).filter(Boolean); let hit = 0;
    for (let i = 0; i < subs.length; i++) {
      let ok = true; for (let k = 0; k < p.length; k++) if (!subs[i + k] || norm(subs[i + k].w) !== p[k]) { ok = false; break; }
      if (ok && ++hit === n) return subs[i].s;
    }
    throw new Error('Frase no encontrada: ' + phrase);
  };
  window.at = at;
  const list = window.SHOTS(at);
  list.forEach((s, i) => { s.start = i === 0 ? 0 : s.at; s.end = list[i + 1] ? list[i + 1].at : end; s.built = s.build(); });
  window.SHOTLIST = list;
  return list.map(s => [s.name, s.start.toFixed(2)]);
};
window.sfx3d = () => { const ev = []; SHOTLIST.forEach(s => (s.sfx || []).forEach(e => ev.push({ t: s.start + e.t, type: e.type, v: e.v }))); return ev; };
window.renderAt = function (t) {
  let s = SHOTLIST[0]; for (const x of SHOTLIST) if (t >= x.start) s = x;
  const lt = t - s.start, b = s.built;
  b.update(lt, t, s.end - s.start);
  L.overlay(s.ov || [], lt);
  L.flash(lt < .08 && s.flash ? 1 - lt / .08 : 0);
  L.subs(t);
  L.render(b.scene, b.cam);
};`;

(async () => {
  const subs = JSON.parse(fs.readFileSync(path.join(dir, 'subs.json'), 'utf8'));
  const end = subs[subs.length - 1].e + 1.6;
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => console.error('PAGE ERROR', e.message));
  page.on('console', m => { if (m.type() === 'error') console.error('CONSOLE', m.text()); });
  await page.route('http://app/**', route => {
    const u = new URL(route.request().url()).pathname;
    const f = u.startsWith('/addons/') ? path.join(M, 'node_modules/three/examples/jsm', u.slice(8)) : u.startsWith('/fonts/') ? path.join(M, 'node_modules/@fontsource/' + (path.basename(u).startsWith('bangers') ? 'bangers' : 'montserrat') + '/files', path.basename(u)) : files[u];
    if (!f || !fs.existsSync(f)) return route.fulfill({ status: 404, body: 'no' });
    route.fulfill({ status: 200, contentType: types[path.extname(f)] || 'text/html', body: fs.readFileSync(f) });
  });
  await page.goto('http://app/');
  await page.waitForFunction('window.threeReady === true', null, { timeout: 60000 });
  await page.addScriptTag({ url: 'http://app/lib3d.js' });
  await page.addScriptTag({ url: 'http://app/sets3d.js' });
  await page.addScriptTag({ url: 'http://app/cartoon.js' });
  await page.addScriptTag({ url: 'http://app/toon3d.js' });
  await page.addScriptTag({ url: 'http://app/escenas3d.js' });
  await page.addScriptTag({ content: ENGINE });
  const starts = await page.evaluate(([s, e]) => setup3d(s, e), [subs, end]);
  console.log('Escenas:', starts.map(x => x[1] + 's ' + x[0]).join(' | '));
  fs.writeFileSync(path.join(dir, 'sfx.json'), JSON.stringify(await page.evaluate(() => sfx3d())));
  const el = await page.$('#wrap');
  if (opt('stills')) {
    fs.mkdirSync(path.join(dir, 'previews'), { recursive: true });
    for (const t of opt('stills').split(',').map(Number)) {
      await page.evaluate(t => renderAt(t), t);
      await el.screenshot({ path: path.join(dir, 'previews', `t${t.toFixed(1).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 80 });
    }
    await browser.close(); return;
  }
  const fps = +(opt('fps') || 30), from = +(opt('from') || 0), to = +(opt('to') || end);
  const out = path.join(dir, opt('out') || 'video_mudo.mp4');
  const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n = Math.round((to - from) * fps); const t0 = Date.now();
  for (let f = 0; f < n; f++) {
    await page.evaluate(t => renderAt(t), from + f / fps);
    const buf = await el.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 300 === 0) console.log(`frame ${f}/${n} (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  await browser.close(); console.log('Listo:', out);
})();
