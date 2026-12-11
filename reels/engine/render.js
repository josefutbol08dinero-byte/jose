// Render a reel spec (JSON) to a 1080x1920 MP4: shader visuals + narrator voice + generated music.
// Usage: node engine/render.js guiones/01.json salida/01.mp4 [--fps 30] [--preview seg]
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const crypto = require('crypto');
const fs = require('fs');
const path = require('path');

// Narrator: Fish Audio "Valentino Narración Bíblica" on the free model.
const VOICE_ID = process.env.VOICE_ID || '8d2c17a9b26d4d83888ea67a1ee565b2';
const TTS_MODEL = process.env.TTS_MODEL || 's2.1-pro-free';
const CACHE = path.resolve(__dirname, '..', '.cache', 'voz');

function probeDuration(file) {
  return Number(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', file]).toString().trim());
}

// curl honours the session's HTTPS proxy; Node's fetch does not.
function tts(text) {
  fs.mkdirSync(CACHE, { recursive: true });
  const key = crypto.createHash('sha1').update(`${VOICE_ID}|${TTS_MODEL}|${text}`).digest('hex');
  const file = path.join(CACHE, key + '.mp3');
  if (fs.existsSync(file) && fs.statSync(file).size > 1000) return file;
  for (let attempt = 1; attempt <= 3; attempt++) {
    const code = execFileSync('curl', ['-s', '-X', 'POST', 'https://api.fish.audio/v1/tts',
      '-H', 'Content-Type: application/json', '-H', `model: ${TTS_MODEL}`,
      '-d', JSON.stringify({ text, reference_id: VOICE_ID, format: 'mp3' }),
      '-o', file, '-w', '%{http_code}']).toString();
    if (code === '200') return file;
    const msg = fs.existsSync(file) ? fs.readFileSync(file, 'utf8').slice(0, 300) : '';
    fs.rmSync(file, { force: true });
    if (attempt === 3) throw new Error(`TTS falló (${code}): ${msg}`);
    execFileSync('sleep', [String(attempt * 3)]);
  }
}

async function main() {
  const args = process.argv.slice(2);
  const specPath = args[0], outPath = args[1];
  if (!specPath || !outPath) { console.error('uso: node engine/render.js spec.json out.mp4 [--fps 30] [--preview seg]'); process.exit(1); }
  const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? Number(args[i + 1]) : d; };
  const fps = opt('--fps', 30);
  const preview = opt('--preview', 0);
  const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
  fs.mkdirSync(path.dirname(outPath), { recursive: true });

  // 1) narration per beat ("say" overrides the on-screen text)
  const voice = spec.narrator === false ? [] : spec.beats.map(b => {
    const file = tts((b.say || b.text).replace(/\*/g, ''));
    b.audioDur = probeDuration(file);
    return file;
  });
  if (voice.length) console.log('  narración lista:', voice.length, 'frases');

  // 2) visuals
  const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('page error:', e.message));
  await page.goto('file://' + path.resolve(__dirname, 'scene.html'));
  await page.evaluate(() => document.fonts.ready);
  const { duration: fullDuration, starts } = await page.evaluate(s => window.setup(s), spec);
  await page.evaluate(() => document.fonts.ready);
  const duration = preview ? Math.min(fullDuration, preview) : fullDuration;
  const total = Math.ceil(duration * fps);

  const tmpVideo = outPath.replace(/\.mp4$/, '.video.mp4');
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    // full-res film grain + light sharpening on top of the upscaled shader
    '-vf', 'noise=alls=3:allf=t',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-maxrate', '16M', '-bufsize', '32M', '-profile:v', 'high', '-level', '4.2', '-pix_fmt', 'yuv420p', tmpVideo], { stdio: ['pipe', 'inherit', 'inherit'] });

  const t0 = Date.now();
  for (let f = 0; f < total; f++) {
    await page.evaluate(t => window.renderAt(t), f / fps);
    const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % fps === 0) process.stdout.write(`\r  frame ${f}/${total}  (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await browser.close();
  console.log(`\n  video listo en ${((Date.now() - t0) / 1000).toFixed(0)}s`);

  // 3) music bed + narration mix (music ducked under the voice)
  const wav = outPath.replace(/\.mp4$/, '.wav');
  execFileSync('python3', [path.resolve(__dirname, 'audio.py'), '--scene', spec.scene, '--duration', String(duration),
    '--seed', String(spec.seed ?? 1), '--out', wav], { stdio: 'inherit' });
  const inputs = ['-i', tmpVideo, '-i', wav];
  let filter = '';
  if (voice.length) {
    voice.forEach(v => inputs.push('-i', v));
    const parts = voice.map((_, i) => {
      const ms = Math.round((starts[i] + 0.1) * 1000);
      return `[${i + 2}:a]aresample=44100,pan=stereo|c0=c0|c1=c0,adelay=${ms}|${ms}[v${i}]`;
    });
    filter = parts.join(';') + ';' + voice.map((_, i) => `[v${i}]`).join('') +
      `amix=inputs=${voice.length}:normalize=0,highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=120,volume=1.6[vo];` +
      `[1:a]volume=0.22[mu];[mu][vo]amix=inputs=2:normalize=0,alimiter=limit=0.95[aout]`;
  } else {
    filter = '[1:a]anull[aout]';
  }
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', ...inputs, '-filter_complex', filter,
    '-map', '0:v', '-map', '[aout]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', String(duration),
    '-movflags', '+faststart', outPath]);
  fs.unlinkSync(tmpVideo); fs.unlinkSync(wav);

  // caption file ready to paste into TikTok
  if (spec.caption) {
    const tags = (spec.hashtags || []).map(h => '#' + h.replace(/^#/, '')).join(' ');
    fs.writeFileSync(outPath.replace(/\.mp4$/, '.txt'), `${spec.caption}\n\n${tags}\n`);
  }
  console.log('  ->', outPath);
}
main().catch(e => { console.error(e); process.exit(1); });
