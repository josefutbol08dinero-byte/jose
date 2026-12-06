// Uso: node stills.js 0.5 5 9 14 18   -> guarda PNGs en $OUT (por defecto ./stills)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const out = process.env.OUT || path.join(__dirname, 'stills');
  require('fs').mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const errs = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type() === 'error' && errs.push(m.text()));
  await p.goto('file://' + path.resolve(__dirname, '../escena-david/index.html') + '?render=1');
  for (const t of process.argv.slice(2).map(Number)) {
    await p.evaluate(t => window.render(t), t);
    await p.screenshot({ path: path.join(out, `t${String(t).replace('.', '_')}.png`) });
  }
  if (errs.length) console.log('ERRORES:', errs.join('\n'));
  await b.close();
})();
