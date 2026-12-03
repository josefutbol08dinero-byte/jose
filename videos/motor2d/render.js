// uso: node render.js <timeline.js> <salida.mp4|carpeta> <duración> [--stills t1,t2,...]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const [, , tl, out, durS, flag, list] = process.argv;
const FPS = 30, dur = parseFloat(durS);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 576, height: 1024 }, deviceScaleFactor: 1.875 });
  await p.goto('file://' + path.join(__dirname, 'page.html') + '?tl=file://' + path.resolve(tl));
  await p.waitForFunction(() => window.READY === true);
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => Promise.all(['400', '600', '700', '800'].map(w => document.fonts.load(`${w} 20px Pop`))));
  if (flag === '--stills') {
    for (const t of list.split(',').map(Number)) {
      await p.evaluate(t => renderAt(t), t);
      await p.screenshot({ path: path.join(out, `still_${t.toFixed(2)}.png`) });
    }
  } else {
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    const N = Math.round(dur * FPS), t0 = Date.now();
    for (let f = 0; f < N; f++) {
      await p.evaluate(t => renderAt(t), f / FPS);
      const buf = await p.screenshot({ type: 'jpeg', quality: 93 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (f % 150 === 0) console.log(`frame ${f}/${N} ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
    ff.stdin.end();
    await new Promise(r => ff.on('close', r));
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
