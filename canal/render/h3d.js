// Motor híbrido: personajes 2D (dibujados en canvas) dentro de mundos 3D (three.js) con cámara en movimiento continuo.
import * as THREE from 'three';
export { THREE };
export const W = 720, H = 1280, SS = 1.5;
export const glc = document.getElementById('c'), oc = document.getElementById('o'), ctx = oc.getContext('2d');
export const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, canvas: glc });
renderer.setPixelRatio(SS); renderer.setSize(W, H, false);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
export const scene = new THREE.Scene();
export const cam = new THREE.PerspectiveCamera(50, W / H, 0.1, 900);
export const hemi = new THREE.HemisphereLight(0xffffff, 0x8a7a66, 0.9); scene.add(hemi);
export const sun = new THREE.DirectionalLight(0xfff1d6, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
{ const s = sun.shadow.camera; s.left = -30; s.right = 30; s.top = 30; s.bottom = -30; s.near = 1; s.far = 200; sun.shadow.bias = -0.0005; sun.shadow.normalBias = 0.04; }
scene.add(sun, sun.target);

export const clamp01 = (x) => Math.max(0, Math.min(1, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const ease = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);
export const easeOut = (t) => 1 - Math.pow(1 - clamp01(t), 3);
export const easeBack = (t) => { t = clamp01(t); const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); };
export const vlerp = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)];
export const vadd = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
export const blinkAt = (t) => (t % 3.3 > 3.15 ? 0.08 : 1);

// ---------- texturas ----------
export function canvasTex(w, h, draw, rep = null) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); }
  return t;
}
let seed = 7; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
export const R = rnd;
export function noiseTex(base, vars, rep, size = 256, dots = 1800, dsz = 3) {
  return canvasTex(size, size, (g, w, h) => {
    g.fillStyle = base; g.fillRect(0, 0, w, h);
    for (let i = 0; i < dots; i++) { g.fillStyle = vars[Math.floor(rnd() * vars.length)]; g.globalAlpha = 0.25 + rnd() * 0.5; const s = 1 + rnd() * dsz; g.fillRect(rnd() * w, rnd() * h, s, s * (0.6 + rnd())); }
    g.globalAlpha = 1;
  }, rep);
}
export const mat = (c, r = 0.7, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
export const box = (w, h, d, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m.isMaterial ? m : mat(m)); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o; };
export const cylM = (r1, r2, h, m, seg = 20) => { const o = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, seg), m.isMaterial ? m : mat(m)); o.castShadow = o.receiveShadow = true; return o; };
export const sphM = (r, m, ws = 24, hs = 16) => { const o = new THREE.Mesh(new THREE.SphereGeometry(r, ws, hs), m.isMaterial ? m : mat(m)); o.castShadow = o.receiveShadow = true; return o; };

// ---------- cielo, sets, luces ----------
const skyC = document.createElement('canvas'); skyC.width = 8; skyC.height = 256;
const skyT = new THREE.CanvasTexture(skyC); skyT.colorSpace = THREE.SRGBColorSpace;
const dome = new THREE.Mesh(new THREE.SphereGeometry(500, 24, 16), new THREE.MeshBasicMaterial({ map: skyT, side: THREE.BackSide, fog: false, depthWrite: false, toneMapped: false }));
dome.renderOrder = -10; scene.add(dome);
let skyKey = '';
function paintSky(c) {
  const k = c.join(','); if (k === skyKey) return; skyKey = k; const g = skyC.getContext('2d');
  const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, c[0]); gr.addColorStop(0.5, c[1]); gr.addColorStop(0.58, c[2]); gr.addColorStop(1, c[2]); g.fillStyle = gr; g.fillRect(0, 0, 8, 256); skyT.needsUpdate = true;
}
const sets = {}; export let curSet = null;
export function defSet(name, cfg) { const g = new THREE.Group(); g.visible = false; scene.add(g); sets[name] = { g, cfg }; return g; }
export function useSet(name) {
  for (const k in sets) sets[k].g.visible = k === name; const c = sets[name].cfg; curSet = c;
  paintSky(c.sky); scene.fog = new THREE.Fog(c.fog[0], c.fog[1], c.fog[2]);
  hemi.color.set(c.hemi[0]); hemi.groundColor.set(c.hemi[1]); hemi.intensity = c.hemi[2];
  sun.color.set(c.sun[0]); sun.intensity = c.sun[1]; sunDir = c.sunDir; renderer.toneMappingExposure = c.exposure ?? 1;
}
let sunDir = [0.5, 0.8, 0.4];

// ---------- cámara ----------
export const camS = { p: [0, 2, 8], t: [0, 1.5, 0], fov: 50, roll: 0 };
export function runShots(lt, d, cuts, defs, T) {
  let i = 0; for (let k = 0; k < cuts.length; k++) if (lt >= cuts[k]) i = k;
  const st = lt - cuts[i], sd = (i + 1 < cuts.length ? cuts[i + 1] : d) - cuts[i], def = defs[i];
  const k = clamp01(st / sd), kk = lerp(k, k * k * (3 - 2 * k), 0.4);
  useSet(def.set); let p, t;
  if (def.orbit) { const o = def.orbit, a = lerp(o.a0, o.a1, kk), r = lerp(o.r0, o.r1 ?? o.r0, kk), h = lerp(o.h0, o.h1 ?? o.h0, kk); p = [o.c[0] + Math.sin(a) * r, o.c[1] + h, o.c[2] + Math.cos(a) * r]; t = o.look ? vlerp(o.look, o.look2 ?? o.look, kk) : vadd(o.c, [0, o.ly ?? 1.5, 0]); }
  else { p = vlerp(def.p0, def.p1 ?? def.p0, kk); t = vlerp(def.t0, def.t1 ?? def.t0, kk); }
  let fov = lerp(def.f0 ?? 50, def.f1 ?? def.f0 ?? 50, kk);
  const punch = Math.max(0, 1 - st / 0.22); fov *= 1 - 0.1 * punch * punch;
  const hh = def.shake ?? 0.01;
  p = [p[0] + Math.sin(T * 1.3) * hh, p[1] + Math.sin(T * 1.7 + 1) * hh, p[2] + Math.sin(T * 1.1 + 2) * hh]; t = [t[0] + Math.sin(T * 1.9 + 3) * hh * 0.5, t[1] + Math.sin(T * 1.4) * hh * 0.5, t[2]];
  camS.p = p; camS.t = t; camS.fov = fov; camS.roll = (def.roll ?? 0) + Math.sin(T * 0.9) * 0.003;
  for (const c of chars) { c.group.visible = false; c.blob.visible = false; }
  def.fn(st, sd, kk);
}
export function finishFrame() {
  cam.fov = camS.fov; cam.updateProjectionMatrix(); cam.position.set(...camS.p); cam.lookAt(...camS.t); if (camS.roll) cam.rotateZ(camS.roll);
  dome.position.copy(cam.position);
  const tgt = new THREE.Vector3(...camS.t); sun.target.position.copy(tgt); sun.position.set(tgt.x + sunDir[0] * 70, tgt.y + sunDir[1] * 70, tgt.z + sunDir[2] * 70);
  for (const c of chars) if (c.group.visible) { c.group.rotation.y = Math.atan2(cam.position.x - c.group.position.x, cam.position.z - c.group.position.z); c.mat.color.set(curSet.tint ?? 0xffffff); }
  renderer.render(scene, cam);
  ctx.clearRect(0, 0, W, H); ctx.drawImage(glc, 0, 0, W, H);
}

// ---------- personaje 2D original ("pelucho": cabeza-cojín grande, torso píldora, brazos y piernas de fideo con manoplas y botas) ----------
const CW = 560, CH = 800, PX = 0.0032;
export const chars = [];
const blobTex = canvasTex(64, 64, (g) => { const r = g.createRadialGradient(32, 32, 2, 32, 32, 32); r.addColorStop(0, 'rgba(0,0,0,.55)'); r.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64); });
export function makeChar(style, parent = scene) {
  const cv = document.createElement('canvas'); cv.width = CW; cv.height = CH;
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const m = new THREE.MeshBasicMaterial({ map: tex, transparent: true, alphaTest: 0.04, toneMapped: false });
  const plane = new THREE.Mesh(new THREE.PlaneGeometry(CW * PX, CH * PX), m); plane.position.y = (CH / 2 - 740) * -PX;
  const group = new THREE.Group(); group.add(plane);
  const blob = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 0.55), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false, toneMapped: false })); blob.rotation.x = -Math.PI / 2; blob.position.y = 0.03;
  const c = { style, cv, tex, mat: m, group, blob, plane }; chars.push(c); scene.add(group); scene.add(blob); group.visible = false; return c;
}
export function place(ch, x, y, z, pose = {}) {
  ch.group.visible = true; ch.group.position.set(x, y, z); const s = pose.s ?? 1; ch.group.scale.setScalar(s); ch.blob.position.set(x, y + 0.03, z); ch.blob.scale.setScalar(s * (pose.blobS ?? 1)); ch.blob.visible = true;
  drawChar2D(ch.cv.getContext('2d'), ch.style, pose); ch.tex.needsUpdate = true;
}
export function hideBlobs() { for (const c of chars) c.blob.visible = c.group.visible; }

const BK = '#1b1722';
function path(g, pts, w, col, cap = 'round') { g.beginPath(); pts.forEach((p, i) => (i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]))); g.lineCap = cap; g.lineJoin = 'round'; g.lineWidth = w; g.strokeStyle = col; g.stroke(); }
function limb(g, jx, jy, a1, a2, l1, l2, w, col) {
  const e = [jx + Math.sin(a1) * l1, jy + Math.cos(a1) * l1], h = [e[0] + Math.sin(a2) * l2, e[1] + Math.cos(a2) * l2];
  path(g, [[jx, jy], e, h], w + 7, BK); path(g, [[jx, jy], e, h], w, col); return h;
}
function squircle(g, cx, cy, w, h, n = 2.9) { g.beginPath(); for (let i = 0; i <= 64; i++) { const a = (i / 64) * Math.PI * 2, c = Math.cos(a), s = Math.sin(a); g.lineTo(cx + Math.sign(c) * Math.pow(Math.abs(c), 2 / n) * w / 2, cy + Math.sign(s) * Math.pow(Math.abs(s), 2 / n) * h / 2); } g.closePath(); }
const OL = (g, fill, w = 9) => { g.fillStyle = fill; g.fill(); g.lineWidth = w; g.strokeStyle = BK; g.lineJoin = 'round'; g.stroke(); };

export function drawChar2D(g, o, p) {
  const { x = 0, flip = 1, bob = 0, lean = 0, tilt = 0, look = 0, mood = 'smile', talk = 0, t = 0, squash = 0, blink = null, brow = 0, emote = null, emoteT = 1, held = null } = p;
  const armL = p.armL ?? [-0.22, -0.12], armR = p.armR ?? [0.22, 0.12], legL = p.legL ?? [-0.06, -0.04], legR = p.legR ?? [0.06, 0.04];
  const sw = Math.sin(t * 1.9) * 0.04, br = Math.sin(t * 2.6) * 2.2, bl = blink ?? blinkAt(t + (o.seed ?? 0));
  g.clearRect(0, 0, CW, CH); g.save(); g.translate(CW / 2 + x, 740); g.scale(flip, 1);
  // squash / estirar desde los pies
  g.scale(1 - squash * 0.5, 1 + squash); g.translate(0, bob);
  const hipY = -245, shY = -352, headY = -452;
  // piernas
  const leg = (side, a) => { const h = limb(g, side * 24, hipY, a[0], a[1], 122, 118, 9, o.pants ?? '#3b4a6b'); g.save(); g.translate(h[0] + 12, h[1] - 6); g.rotate(a[1] * 0.4); g.beginPath(); g.ellipse(0, 0, 34, 17, 0, 0, 7); OL(g, o.boots ?? '#7a3b22', 8); g.beginPath(); g.ellipse(-4, -4, 13, 5, 0, 0, 7); g.fillStyle = 'rgba(255,255,255,.25)'; g.fill(); g.restore(); };
  leg(-1, legL); leg(1, legR);
  // cuerpo con inclinación
  g.save(); g.translate(0, hipY); g.rotate(lean); g.translate(0, -hipY + br * 0.4);
  if (o.coat) { g.beginPath(); g.moveTo(-50, shY - 10); g.lineTo(-62, hipY + 90); g.lineTo(62, hipY + 90); g.lineTo(50, shY - 10); g.closePath(); OL(g, o.coatCol ?? '#e9eef3', 9); }
  g.beginPath(); g.roundRect(-50, shY - 14, 100, 128, 44); OL(g, o.torso ?? '#e2506a', 9);
  g.beginPath(); g.roundRect(-36, shY + 70, 72, 38, 18); g.fillStyle = o.torsoD ?? 'rgba(0,0,0,.14)'; g.fill();
  const dec = o.deco;
  if (dec === 'medals') { for (let i = 0; i < 4; i++) { g.beginPath(); g.arc(14 + (i % 2) * 18, shY + 16 + Math.floor(i / 2) * 20, 7, 0, 7); OL(g, i % 2 ? '#e8c14a' : '#d9553f', 3.5); } path(g, [[-30, shY + 6], [30, shY + 6]], 5, 'rgba(0,0,0,.35)'); }
  if (dec === 'bowtie') { g.beginPath(); g.moveTo(0, shY - 2); g.lineTo(-26, shY - 14); g.lineTo(-26, shY + 10); g.closePath(); OL(g, '#d9382d', 5); g.beginPath(); g.moveTo(0, shY - 2); g.lineTo(26, shY - 14); g.lineTo(26, shY + 10); g.closePath(); OL(g, '#d9382d', 5); g.beginPath(); g.arc(0, shY - 2, 6, 0, 7); OL(g, '#a6241b', 4); }
  if (dec === 'scarf') { g.beginPath(); g.roundRect(-52, shY - 18, 104, 26, 13); OL(g, o.scarf ?? '#f2b134', 7); g.beginPath(); g.roundRect(14, shY + 2, 26, 70, 12); OL(g, o.scarf ?? '#f2b134', 7); }
  if (dec === 'zip') { path(g, [[0, shY - 10], [0, shY + 100]], 5, 'rgba(0,0,0,.45)'); g.beginPath(); g.roundRect(-36, shY + 30, 22, 26, 6); g.fillStyle = 'rgba(0,0,0,.18)'; g.fill(); }
  if (dec === 'stripe') { path(g, [[-48, shY + 50], [48, shY + 50]], 14, 'rgba(255,255,255,.7)'); }
  if (dec === 'tie') { g.beginPath(); g.moveTo(-9, shY - 12); g.lineTo(9, shY - 12); g.lineTo(13, shY + 54); g.lineTo(0, shY + 70); g.lineTo(-13, shY + 54); g.closePath(); OL(g, '#3b5fc0', 5); }
  g.restore();
  // brazos
  const arm = (side, a, back) => {
    g.save(); g.translate(0, hipY); g.rotate(lean); g.translate(0, -hipY + br * 0.4);
    const a1 = a[0] + sw * side, a2 = a[1] + sw * side * 1.4, h = limb(g, side * 46, shY, a1, a2, 62, 58, 8, o.sleeve ?? o.torso ?? '#e2506a');
    g.beginPath(); g.arc(h[0], h[1], 17, 0, 7); OL(g, o.mitt ?? '#fff7ea', 7); g.beginPath(); g.arc(h[0] + 5 * side, h[1] - 5, 4.5, 0, 7); g.fillStyle = 'rgba(0,0,0,.15)'; g.fill();
    if (held) held(g, h, side, a2); g.restore();
  };
  arm(-1, armL); arm(1, armR);
  // cabeza
  g.save(); g.translate(0, hipY); g.rotate(lean); g.translate(0, -hipY + br * 0.4); g.translate(0, headY + Math.sin(t * 2.6 + 1) * 1.5); g.rotate(tilt + Math.sin(t * 1.3 + (o.seed ?? 0)) * 0.03);
  const hw = o.headW ?? 200, hh = o.headH ?? 178;
  if (o.hairBack) { g.beginPath(); g.ellipse(0, 6, hw / 2 + 12, hh / 2 + 10, 0, 0, 7); OL(g, o.hairCol ?? '#3a2a22', 8); }
  if (o.hair === 'bush') { for (const [dx, dy, r] of [[-76, -6, 34], [-62, -52, 38], [-24, -80, 42], [22, -82, 42], [62, -52, 38], [78, -6, 34], [0, -66, 46]]) { g.beginPath(); g.arc(dx, dy, r, 0, 7); OL(g, o.hairCol ?? '#3a2a22', 8); } }
  squircle(g, 0, 0, hw, hh); OL(g, o.skin ?? '#fff1da', 9);
  g.save(); squircle(g, 0, 0, hw, hh); g.clip(); g.fillStyle = 'rgba(180,120,90,.18)'; g.beginPath(); g.ellipse(34, 40, 110, 70, 0, 0, 7); g.fill(); g.restore();
  g.beginPath(); g.ellipse(-62, 26, 15, 9, 0, 0, 7); g.fillStyle = 'rgba(240,110,110,.45)'; g.fill(); g.beginPath(); g.ellipse(62, 26, 15, 9, 0, 0, 7); g.fill();
  const lx = look * 9;
  // cejas y ojos
  for (const s of [-1, 1]) {
    const ex = s * 36 + lx, ey = 0;
    g.save(); g.translate(ex, ey);
    if (mood === 'happy' || mood === 'big') { path(g, [[-13, 4], [0, -9], [13, 4]], 7, BK); }
    else if (mood === 'closed') { path(g, [[-13, 0], [0, 8], [13, 0]], 7, BK); }
    else { g.scale(1, bl); g.beginPath(); g.ellipse(0, 0, mood === 'o' ? 15 : 13, mood === 'o' ? 24 : 21, 0, 0, 7); g.fillStyle = BK; g.fill(); g.beginPath(); g.arc(4, -7, 5, 0, 7); g.fillStyle = '#fff'; g.fill(); }
    g.restore();
    const sl = mood === 'worry' ? -s * 0.35 : mood === 'mad' ? s * 0.38 : 0, by = -34 - brow;
    g.save(); g.translate(ex, by); g.rotate(sl); path(g, [[-15, 2], [0, -3], [15, 2]], o.browW ?? 8, o.browCol ?? BK); g.restore();
  }
  // nariz
  path(g, [[lx * 1.2 - 4, 22], [lx * 1.2 + 4, 24]], 5, 'rgba(120,70,50,.6)');
  // bigote
  if (o.stache) { g.beginPath(); g.moveTo(lx, 36); g.quadraticCurveTo(-34, 22, -52, 42); g.quadraticCurveTo(-24, 54, lx, 44); g.quadraticCurveTo(24, 54, 52, 42); g.quadraticCurveTo(34, 22, lx, 36); g.closePath(); OL(g, o.stache, 5); }
  // boca
  const mx = lx * 1.1, my = o.stache ? 62 : 54; const op = clamp01(talk);
  g.lineCap = 'round';
  if (mood === 'big' || op > 0.05 || mood === 'o') {
    const mw = mood === 'o' ? 11 : 18 + op * 4, mh = mood === 'o' ? 14 + op * 10 : 4 + (mood === 'big' ? 18 : 0) + op * 18;
    g.beginPath(); g.moveTo(mx - mw, my - 4); g.quadraticCurveTo(mx, my - 4 + mh * 2, mx + mw, my - 4); g.closePath(); if (mood === 'o') { g.beginPath(); g.ellipse(mx, my + 4, mw, mh, 0, 0, 7); } g.fillStyle = '#6b1f2a'; g.fill(); g.lineWidth = 6; g.strokeStyle = BK; g.stroke();
    g.save(); g.clip(); g.beginPath(); g.ellipse(mx, my + mh + 2, mw * 0.8, mh * 0.55, 0, 0, 7); g.fillStyle = '#e8727c'; g.fill(); g.restore();
  } else if (mood === 'worry') path(g, [[mx - 16, my + 10], [mx, my], [mx + 16, my + 10]], 6, BK);
  else if (mood === 'flat') path(g, [[mx - 14, my + 2], [mx + 14, my + 2]], 6, BK);
  else path(g, [[mx - 18, my - 2], [mx, my + 11], [mx + 18, my - 2]], 6, BK);
  if (p.sweat) { g.save(); g.translate(hw / 2 - 10, -40 + Math.sin(t * 6) * 3); g.beginPath(); g.moveTo(0, -20); g.quadraticCurveTo(15, 4, 0, 14); g.quadraticCurveTo(-15, 4, 0, -20); OL(g, '#8fd4ff', 4); g.restore(); }
  // peinado / sombrero
  const hc = o.hairCol ?? '#3a2a22', top = -hh / 2;
  if (o.hair === 'tuft') { for (const [dx, a, l] of [[-18, -0.5, 52], [4, 0, 62], [26, 0.5, 50]]) { g.save(); g.translate(dx, top + 6); g.rotate(a); g.beginPath(); g.moveTo(-14, 6); g.quadraticCurveTo(-8, -l, 6, -l - 6); g.quadraticCurveTo(14, -l * 0.4, 14, 6); g.closePath(); OL(g, hc, 7); g.restore(); } }
  if (o.hair === 'bush') { g.save(); squircle(g, 0, 0, hw, hh); g.clip(); g.fillStyle = hc; g.beginPath(); g.moveTo(-hw / 2 - 4, top + 52); for (let i = 0; i <= 6; i++) g.lineTo(-hw / 2 + (i / 6) * hw + (i % 2 ? 0 : 0), top + 40 + (i % 2 ? 14 : 0)); g.lineTo(hw / 2 + 4, top + 52); g.lineTo(hw / 2 + 4, top - 20); g.lineTo(-hw / 2 - 4, top - 20); g.closePath(); g.fill(); g.restore(); squircle(g, 0, 0, hw, hh); g.lineWidth = 9; g.strokeStyle = BK; g.stroke(); }
  if (o.hat === 'peaked') { g.beginPath(); g.moveTo(-hw / 2 - 6, top + 22); g.quadraticCurveTo(-hw / 2 - 10, top - 56, 0, top - 62); g.quadraticCurveTo(hw / 2 + 10, top - 56, hw / 2 + 6, top + 22); g.closePath(); OL(g, o.hatCol ?? '#5d6b3a', 9); g.beginPath(); g.roundRect(-hw / 2 - 8, top + 4, hw + 16, 26, 8); OL(g, o.hatBand ?? '#2c3320', 7); g.beginPath(); g.ellipse(0, top + 30, hw / 2 + 12, 13, 0, 0, 7); OL(g, '#1b1722', 6); g.beginPath(); g.arc(0, top + 14, 9, 0, 7); OL(g, '#e8c14a', 4); }
  if (o.hat === 'aviator') { g.beginPath(); g.moveTo(-hw / 2 - 8, top + 70); g.quadraticCurveTo(-hw / 2 - 14, top - 40, 0, top - 42); g.quadraticCurveTo(hw / 2 + 14, top - 40, hw / 2 + 8, top + 70); g.lineTo(hw / 2 - 12, top + 70); g.quadraticCurveTo(0, top + 6, -hw / 2 + 12, top + 70); g.closePath(); OL(g, o.hatCol ?? '#8a5a33', 9);
    path(g, [[-hw / 2 - 6, top + 26], [hw / 2 + 6, top + 26]], 9, '#3a2a22'); for (const s of [-1, 1]) { g.beginPath(); g.arc(s * 30, top + 22, 25, 0, 7); OL(g, '#9fd8ff', 6); g.beginPath(); g.arc(s * 30, top + 22, 25, 0, 7); g.lineWidth = 8; g.strokeStyle = '#6b5a3a'; g.stroke(); g.beginPath(); g.arc(s * 30 - 7, top + 15, 7, 0, 7); g.fillStyle = 'rgba(255,255,255,.6)'; g.fill(); } }
  if (o.hat === 'cap') { g.beginPath(); g.moveTo(-hw / 2 - 2, top + 44); g.quadraticCurveTo(-hw / 2, top - 44, 0, top - 46); g.quadraticCurveTo(hw / 2, top - 44, hw / 2 + 2, top + 44); g.closePath(); OL(g, o.hatCol ?? '#2fb5a8', 9); g.beginPath(); g.ellipse(hw / 2 + 4, top + 40, 52, 11, 0.08, 0, 7); OL(g, o.hatBand ?? '#23958a', 7); }
  if (o.hat === 'beanie') { g.beginPath(); g.moveTo(-hw / 2 - 2, top + 50); g.quadraticCurveTo(-hw / 2 - 6, top - 46, 0, top - 50); g.quadraticCurveTo(hw / 2 + 6, top - 46, hw / 2 + 2, top + 50); g.closePath(); OL(g, o.hatCol ?? '#d9553f', 9); g.beginPath(); g.roundRect(-hw / 2 - 6, top + 32, hw + 12, 28, 12); OL(g, o.hatBand ?? '#f2b134', 7); g.beginPath(); g.arc(0, top - 52, 16, 0, 7); OL(g, '#fff', 6); }
  g.restore();
  // exclamación / interrogación
  if (emote) { const k = easeBack(emoteT); g.save(); g.translate(96, -600 + 0); g.scale(k, k); g.beginPath(); g.arc(0, 0, 40, 0, 7); OL(g, emote === '!' ? '#ffd23f' : emote === 'x' ? '#e8362d' : '#7fd1ff', 7); g.fillStyle = emote === 'x' ? '#fff' : BK; g.font = '900 56px Inter, Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(emote === 'x' ? '✕' : emote === 'q' ? '?' : emote, 0, 4); g.restore(); }
  g.restore();
}

// ---------- subtítulos grandes al centro ----------
function buildChunks(line) {
  const ws = line.text.split(/\s+/);
  let tot = 0, acc = 0; const out = [];
  const weights = ws.map((w) => w.replace(/[^\p{L}\p{N}]/gu, '').length + 1.5 + (/[,.;:?!]$/.test(w) ? 3 : 0)); tot = weights.reduce((a, b) => a + b, 0);
  ws.forEach((w, i) => { out.push({ w, s: line.start + (acc / tot) * line.dur }); acc += weights[i]; });
  const chunks = []; let cur = [];
  out.forEach((o) => { cur.push(o); const len = cur.map((x) => x.w).join(' ').length; if (cur.length >= 2 || /[,.;:?!]$/.test(o.w) || len > 13) { chunks.push(cur); cur = []; } });
  if (cur.length) chunks.push(cur); return chunks;
}
export function prepareLines(TL) { const lines = TL.lines; lines.forEach((l, i) => { l.end = i + 1 < lines.length ? lines[i + 1].start : TL.total; l.chunks = l.words ? l.words : buildChunks(l); }); return lines; }
export const subStyle = { size: 62, y: 0.66 };
export function drawSubs(lines, t) {
  let chunk = null; for (const l of lines) for (const ch of l.chunks) if (t >= ch[0].s - 0.02) chunk = ch; if (!chunk) return;
  const txt = chunk.map((x) => x.w).join(' ').replace(/[,;:]$/, ''), age = t - chunk[0].s, pop = 1 + 0.13 * Math.max(0, 1 - age * 8);
  ctx.save(); ctx.translate(W / 2, H * subStyle.y); ctx.scale(pop, pop); ctx.font = `900 ${subStyle.size}px Inter, Arial Black, sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  ctx.lineWidth = 16; ctx.strokeStyle = '#000'; ctx.strokeText(txt, 0, 0); ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 10; ctx.shadowOffsetY = 4; ctx.strokeText(txt, 0, 0); ctx.shadowColor = 'transparent'; ctx.fillStyle = '#fff'; ctx.fillText(txt, 0, 0); ctx.restore();
}
