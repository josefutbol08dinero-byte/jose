import * as L from '/lib2d.js';
const v = new URLSearchParams(location.search).get('v');
const mod = await import(`/videos2d/${v}/scene.js`);
const TL = await (await fetch(`/videos/${v}/timeline.json`)).json();
const lines = L.prepareLines(TL);
const vid = mod.default(L, lines);
await document.fonts.load('800 40px Inter');
window.frame = (t) => {
  let idx = lines.findIndex((l) => t >= l.start && t < l.end); if (idx < 0) idx = lines.length - 1;
  L.begin();
  const l = lines[idx];
  vid.scenes[idx](t - l.start, l.end - l.start, t);
  L.c.setTransform(L.S, 0, 0, L.S, 0, 0);
  L.drawSubs(lines, t);
  return L.canvas.toDataURL('image/jpeg', 0.93);
};
window.__ready = true;
