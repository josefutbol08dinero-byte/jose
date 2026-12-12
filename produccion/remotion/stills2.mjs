import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import path from 'path';
const [,, entry, out, ...frames] = process.argv;
const serveUrl = await bundle({entryPoint: path.resolve(entry), onProgress: () => {}});
const comp = await selectComposition({serveUrl, id: process.env.COMP || 'Short02', browserExecutable: '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell', chromiumOptions: {gl: 'angle'}});
for (const fr of frames) {
  const t = Date.now();
  try {
    await renderStill({serveUrl, composition: comp, frame: Number(fr), output: `${out}/s${String(fr).padStart(4, '0')}.png`, scale: 0.5, browserExecutable: '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell', chromiumOptions: {gl: 'angle'}});
    console.log(fr, Date.now() - t, 'ms');
  } catch (e) { console.log('FAIL', fr, String(e).slice(0, 600)); }
}
