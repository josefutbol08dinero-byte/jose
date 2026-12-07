import * as H from '/h3d.js';
const v = new URLSearchParams(location.search).get('v');
const mod = await import(`/videos3d/${v}/scene.js`);
const TL = await (await fetch(`/videos/${v}/timeline.json`)).json();
const lines = H.prepareLines(TL);
await document.fonts.load('900 60px Inter');
const vid = await mod.default(H, lines);
window.frame = (t) => {
  let idx = lines.findIndex((l) => t >= l.start && t < l.end); if (idx < 0) idx = lines.length - 1;
  const l = lines[idx];
  vid.scenes[idx](t - l.start, l.end - l.start, t);
  H.finishFrame(); H.drawSubs(lines, t);
  return H.oc.toDataURL('image/jpeg', 0.93);
};
window.__ready = true;
