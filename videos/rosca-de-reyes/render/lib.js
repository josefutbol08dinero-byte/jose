// Utilidades low-poly: materiales, primitivas, personajes y objetos.
import * as THREE from './node_modules/three/build/three.module.js';

export let seed = 12345;
export function rnd() { // mulberry32 determinista
  seed |= 0; seed = (seed + 0x6D2B79F5) | 0;
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
}
export const pick = (a) => a[Math.floor(rnd() * a.length)];

const matCache = {};
export function mat(color, opts = {}) {
  const k = color + JSON.stringify(opts);
  if (!matCache[k]) matCache[k] = new THREE.MeshStandardMaterial({ color, flatShading: true, roughness: 0.85, metalness: 0, ...opts });
  return matCache[k];
}
export function mesh(geo, color, opts) {
  const m = new THREE.Mesh(geo, typeof color === 'object' ? color : mat(color, opts));
  m.castShadow = true; m.receiveShadow = true; return m;
}
export function box(w, h, d, color, opts) { return mesh(new THREE.BoxGeometry(w, h, d), color, opts); }
export function cyl(rt, rb, h, seg, color, opts) { return mesh(new THREE.CylinderGeometry(rt, rb, h, seg), color, opts); }
export function cone(r, h, seg, color, opts) { return mesh(new THREE.ConeGeometry(r, h, seg), color, opts); }
export function ico(r, det, color, opts) { return mesh(new THREE.IcosahedronGeometry(r, det), color, opts); }
export function at(o, x, y, z) { o.position.set(x, y, z); return o; }
export function add(parent, ...objs) { objs.forEach(o => parent.add(o)); return objs[0]; }

export function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}

// ---------- caras ----------
const faceCache = {};
export function faceTex(skin, kind = 'happy', mustache = false, beard = null) {
  const k = skin + kind + mustache + beard;
  if (faceCache[k]) return faceCache[k];
  faceCache[k] = canvasTex(256, 256, (g) => {
    g.fillStyle = skin; g.fillRect(0, 0, 256, 256);
    if (beard) { g.fillStyle = beard; g.beginPath(); g.moveTo(30, 150); g.quadraticCurveTo(128, 300, 226, 150); g.lineTo(226, 256); g.lineTo(30, 256); g.fill(); }
    // mejillas
    g.fillStyle = 'rgba(240,110,110,0.55)';
    g.beginPath(); g.arc(62, 150, 24, 0, 7); g.fill(); g.beginPath(); g.arc(194, 150, 24, 0, 7); g.fill();
    // ojos
    const eyeR = kind === 'surprised' ? 30 : 26;
    for (const x of [86, 170]) {
      g.fillStyle = '#fff'; g.beginPath(); g.arc(x, 100, eyeR, 0, 7); g.fill();
      g.lineWidth = 5; g.strokeStyle = '#2a1a14'; g.stroke();
      g.fillStyle = '#1b120e'; g.beginPath(); g.arc(x + 3, 104, kind === 'surprised' ? 10 : 13, 0, 7); g.fill();
      g.fillStyle = '#fff'; g.beginPath(); g.arc(x + 8, 97, 4, 0, 7); g.fill();
    }
    // cejas
    g.strokeStyle = '#3a2418'; g.lineWidth = 9; g.lineCap = 'round';
    if (kind === 'angry') {
      g.beginPath(); g.moveTo(58, 58); g.lineTo(110, 76); g.stroke();
      g.beginPath(); g.moveTo(198, 58); g.lineTo(146, 76); g.stroke();
    } else {
      const y = kind === 'surprised' ? 52 : 62;
      g.beginPath(); g.moveTo(62, y + 6); g.quadraticCurveTo(86, y - 6, 110, y + 6); g.stroke();
      g.beginPath(); g.moveTo(146, y + 6); g.quadraticCurveTo(170, y - 6, 194, y + 6); g.stroke();
    }
    if (mustache) {
      g.fillStyle = '#2a1810';
      g.beginPath(); g.moveTo(128, 160); g.quadraticCurveTo(80, 150, 66, 184); g.quadraticCurveTo(100, 172, 128, 178);
      g.quadraticCurveTo(156, 172, 190, 184); g.quadraticCurveTo(176, 150, 128, 160); g.fill();
    }
    g.strokeStyle = '#b8282f'; g.lineWidth = 8;
    if (kind === 'surprised') { g.fillStyle = '#5a1418'; g.beginPath(); g.ellipse(128, 206, 16, 20, 0, 0, 7); g.fill(); }
    else if (kind === 'angry') { g.beginPath(); g.moveTo(96, 214); g.quadraticCurveTo(128, 196, 160, 214); g.stroke(); }
    else { g.beginPath(); g.moveTo(90, 196); g.quadraticCurveTo(128, 230, 166, 196); g.stroke(); }
  });
  return faceCache[k];
}

// ---------- personaje de bloques ----------
// o: {skin, shirt, pants, hair, robe, hat, mustache, beard, face, sash, veil, cape, skirt}
export function person(o = {}) {
  const skin = o.skin || '#E9B48A';
  const g = new THREE.Group();
  const r = { g, face: o.face || 'happy' };
  if (o.robe) {
    add(g, at(box(0.82, 1.0, 0.5, o.robe), 0, 0.52, 0));
    add(g, at(box(0.3, 0.12, 0.34, '#3b2a20'), -0.2, 0.06, 0.06), at(box(0.3, 0.12, 0.34, '#3b2a20'), 0.2, 0.06, 0.06));
    r.legL = new THREE.Group(); r.legR = new THREE.Group();
  } else {
    r.legL = new THREE.Group(); r.legR = new THREE.Group();
    r.legL.position.set(-0.2, 0.82, 0); r.legR.position.set(0.2, 0.82, 0);
    add(r.legL, at(box(0.3, 0.78, 0.32, o.pants || '#2E4C8C'), 0, -0.4, 0), at(box(0.32, 0.12, 0.42, '#2b2b2b'), 0, -0.76, 0.05));
    add(r.legR, at(box(0.3, 0.78, 0.32, o.pants || '#2E4C8C'), 0, -0.4, 0), at(box(0.32, 0.12, 0.42, '#2b2b2b'), 0, -0.76, 0.05));
    add(g, r.legL, r.legR);
    if (o.skirt) add(g, at(box(0.86, 0.6, 0.5, o.skirt), 0, 0.62, 0));
  }
  add(g, at(box(0.82, 0.92, 0.46, o.shirt || '#D8343A'), 0, 1.28, 0));
  if (o.sash) { const s = box(0.2, 1.1, 0.5, o.sash); s.rotation.z = 0.7; add(g, at(s, 0, 1.28, 0.01)); }
  if (o.cape) { const c = box(0.9, 1.5, 0.08, o.cape); add(g, at(c, 0, 1.0, -0.28)); }
  const arm = (side) => {
    const p = new THREE.Group(); p.position.set(side * 0.53, 1.66, 0);
    add(p, at(box(0.24, 0.78, 0.28, o.sleeve || o.shirt || '#D8343A'), 0, -0.36, 0), at(box(0.22, 0.18, 0.24, skin), 0, -0.82, 0));
    add(g, p); return p;
  };
  r.armL = arm(-1); r.armR = arm(1);
  r.head = new THREE.Group(); r.head.position.set(0, 1.74, 0); add(g, r.head);
  const hm = mat(skin);
  const fm = new THREE.MeshStandardMaterial({ map: faceTex(skin, r.face, o.mustache, o.beard), flatShading: true, roughness: 0.9 });
  r.faceMat = fm; r.skin = skin; r.o = o;
  const head = new THREE.Mesh(new THREE.BoxGeometry(0.66, 0.66, 0.6), [hm, hm, hm, hm, fm, hm]);
  head.castShadow = true; head.position.y = 0.36; add(r.head, head);
  add(r.head, at(box(0.18, 0.12, 0.18, skin), 0, 0.0, 0));
  if (o.hair) {
    add(r.head, at(box(0.7, 0.16, 0.64, o.hair), 0, 0.72, -0.01), at(box(0.7, 0.5, 0.14, o.hair), 0, 0.44, -0.28));
    if (o.long) add(r.head, at(box(0.74, 0.8, 0.2, o.hair), 0, 0.2, -0.3));
    if (o.bun) add(r.head, at(box(0.3, 0.26, 0.26, o.hair), 0, 0.82, -0.2));
  }
  if (o.veil) { add(r.head, at(box(0.76, 0.2, 0.68, o.veil), 0, 0.74, -0.02), at(box(0.78, 1.0, 0.16, o.veil), 0, 0.3, -0.33), at(box(0.12, 0.9, 0.6, o.veil), -0.38, 0.3, -0.04), at(box(0.12, 0.9, 0.6, o.veil), 0.38, 0.3, -0.04)); }
  if (o.hat === 'sombrero') { add(r.head, at(cyl(1.0, 1.0, 0.06, 12, '#D9A441'), 0, 0.7, 0), at(cyl(0.3, 0.38, 0.42, 10, '#D9A441'), 0, 0.92, 0), at(cyl(0.385, 0.385, 0.08, 10, '#B8302A'), 0, 0.76, 0)); }
  if (o.hat === 'crown' || o.hat === 'darkcrown') {
    const cg = crown(o.hat === 'darkcrown' ? '#B08A2E' : '#F2C230', o.hat === 'darkcrown' ? '#C0182A' : '#2FA3E0');
    cg.scale.setScalar(0.42); cg.position.y = 0.72; add(r.head, cg);
  }
  if (o.hat === 'helmet') { add(r.head, at(box(0.74, 0.3, 0.68, '#8C8F99', { metalness: 0.3 }), 0, 0.76, 0), at(box(0.12, 0.3, 0.6, '#C0303A'), 0, 1.0, 0)); }
  if (o.hat === 'laurel') { add(r.head, at(mesh(new THREE.TorusGeometry(0.38, 0.07, 4, 12), '#5E9E3A'), 0, 0.72, 0)).rotation.x = Math.PI / 2; }
  if (o.hat === 'cap') { add(r.head, at(box(0.7, 0.18, 0.66, o.capColor || '#2F5FB3'), 0, 0.74, 0), at(box(0.66, 0.06, 0.36, o.capColor || '#2F5FB3'), 0, 0.68, 0.46)); }
  return r;
}

export function setFace(p, kind) {
  if (p.face === kind) return; p.face = kind;
  p.faceMat.map = faceTex(p.skin, kind, p.o.mustache, p.o.beard); p.faceMat.needsUpdate = true;
}

// poses
export function poseIdle(p, t, ph = 0) {
  p.g.children.forEach(() => { });
  p.armL.rotation.set(0, 0, 0.08); p.armR.rotation.set(0, 0, -0.08);
  p.legL.rotation.set(0, 0, 0); p.legR.rotation.set(0, 0, 0);
  p.head.rotation.set(0, Math.sin(t * 1.3 + ph) * 0.12, 0);
  p.g.position.y = p.baseY || 0;
  p.body && 0;
}
export function poseCheer(p, t, ph = 0) {
  const w = Math.sin(t * 9 + ph);
  p.armL.rotation.set(0, 0, 2.6 + w * 0.25); p.armR.rotation.set(0, 0, -2.6 + w * 0.25);
  p.head.rotation.set(0, 0, Math.sin(t * 9 + ph) * 0.08);
  p.g.position.y = (p.baseY || 0) + Math.abs(Math.sin(t * 6 + ph)) * 0.18;
}
export function poseWalk(p, t, ph = 0, amp = 0.6) {
  const s = Math.sin(t * 7 + ph);
  p.legL.rotation.x = s * amp; p.legR.rotation.x = -s * amp;
  p.armL.rotation.set(-s * amp * 0.8, 0, 0.05); p.armR.rotation.set(s * amp * 0.8, 0, -0.05);
  p.g.position.y = (p.baseY || 0) + Math.abs(Math.cos(t * 7 + ph)) * 0.06;
}
export function poseHold(p, t, ph = 0) { // brazos al frente sosteniendo algo
  p.armL.rotation.set(-1.2, 0, 0.25); p.armR.rotation.set(-1.2, 0, -0.25);
  p.head.rotation.set(0.1, Math.sin(t * 1.4 + ph) * 0.08, 0);
  p.g.position.y = p.baseY || 0;
}

// ---------- objetos ----------
export function crown(gold = '#F2C230', gem = '#E0283C') {
  const g = new THREE.Group();
  add(g, at(cyl(0.6, 0.6, 0.36, 10, gold, { metalness: 0.5, roughness: 0.4 }), 0, 0.18, 0));
  for (let i = 0; i < 6; i++) {
    const a = i / 6 * Math.PI * 2;
    add(g, at(cone(0.16, 0.42, 4, gold, { metalness: 0.5, roughness: 0.4 }), Math.cos(a) * 0.56, 0.56, Math.sin(a) * 0.56));
    add(g, at(ico(0.08, 0, gem, { emissive: gem, emissiveIntensity: 0.4 }), Math.cos(a + 0.52) * 0.6, 0.18, Math.sin(a + 0.52) * 0.6));
  }
  return g;
}

export function baby(scale = 1) {
  const g = new THREE.Group();
  const c = '#F7EDE6';
  add(g, at(box(0.22, 0.3, 0.16, c, { roughness: 0.3 }), 0, 0.15, 0));
  add(g, at(ico(0.13, 1, c, { roughness: 0.3 }), 0, 0.42, 0));
  add(g, at(box(0.06, 0.06, 0.02, '#3a2a22'), -0.05, 0.44, 0.12), at(box(0.06, 0.06, 0.02, '#3a2a22'), 0.05, 0.44, 0.12));
  add(g, at(box(0.28, 0.08, 0.2, '#F7EDE6'), 0, 0.02, 0));
  g.scale.setScalar(scale); return g;
}

export function rosca(R = 1.4) {
  const g = new THREE.Group();
  const ring = mesh(new THREE.TorusGeometry(R, R * 0.3, 7, 32), '#C97F38');
  ring.rotation.x = -Math.PI / 2; ring.scale.z = 0.7; ring.position.y = R * 0.21; add(g, ring);
  const top = mesh(new THREE.TorusGeometry(R, R * 0.24, 5, 32), '#A9621F'); top.rotation.x = -Math.PI / 2; top.scale.z = 0.45; top.position.y = R * 0.3; add(g, top);
  g.userData.ring = ring;
  const fruits = new THREE.Group(); add(g, fruits); g.userData.fruits = fruits;
  const fruitCols = ['#E0283C', '#5BBF55', '#F2C230', '#A0302A', '#7A3E5C'];
  const N = 10;
  for (let i = 0; i < N; i++) {
    const a = i / N * Math.PI * 2;
    const strip = box(R * 0.44, R * 0.05, R * 0.15, '#F6E7C8'); strip.rotation.y = -a; strip.position.set(Math.cos(a) * R, R * 0.43, Math.sin(a) * R); add(g, strip);
    const a2 = a + Math.PI / N;
    const c = fruitCols[i % fruitCols.length];
    const f = i % 2 ? box(R * 0.26, R * 0.08, R * 0.14, c, { emissive: c, emissiveIntensity: 0 }) : ico(R * 0.1, 0, c, { emissive: c, emissiveIntensity: 0 });
    f.position.set(Math.cos(a2) * R, R * 0.45, Math.sin(a2) * R); f.rotation.y = -a2; add(fruits, f);
  }
  return g;
}

export function tamal() {
  const g = new THREE.Group();
  const b = cyl(0.13, 0.2, 0.7, 6, '#E3CB8A'); b.rotation.z = Math.PI / 2; add(g, b);
  const e = cyl(0.1, 0.12, 0.08, 6, '#F4D35E'); e.rotation.z = Math.PI / 2; e.position.x = 0.38; add(g, e);
  return g;
}

export function haba(s = 1) {
  const m = ico(0.5, 1, '#8CC04A'); m.scale.set(1.3 * s, 0.75 * s, 0.85 * s); return m;
}

export function table(w = 3.6, d = 2.2, cloth = '#E84A5F') {
  const g = new THREE.Group();
  add(g, at(box(w, 0.12, d, '#8A5A3C'), 0, 1.0, 0));
  add(g, at(box(w + 0.1, 0.03, d + 0.1, cloth), 0, 1.075, 0));
  for (let i = 0; i < 7; i++) add(g, at(box(0.12, 0.031, d + 0.12, ['#F2C230', '#2FA3E0', '#5BBF55', '#fff'][i % 4]), -w / 2 + 0.25 + i * (w - 0.5) / 6, 1.08, 0));
  for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) add(g, at(box(0.14, 1.0, 0.14, '#6E4630'), x * (w / 2 - 0.2), 0.5, z * (d / 2 - 0.2)));
  return g;
}

export function papelPicado(len, n, y, z, x0 = 0) {
  const g = new THREE.Group();
  const cols = ['#E8365D', '#F2A33A', '#3DB8A0', '#7B4FC4', '#2F8FE0', '#F2D23A', '#5BBF55'];
  for (let i = 0; i < n; i++) {
    const x = x0 - len / 2 + (i + 0.5) * len / n;
    const sag = -Math.sin((i + 0.5) / n * Math.PI) * 0.35;
    const p = mesh(new THREE.PlaneGeometry(len / n * 0.8, 0.7), mat(cols[i % cols.length], { side: THREE.DoubleSide }));
    p.castShadow = false; p.position.set(x, y + sag - 0.35, z); p.rotation.x = 0.05; add(g, p);
  }
  return g;
}

export function lights(len, n, y, z, x0 = 0) {
  const g = new THREE.Group();
  const m = new THREE.MeshBasicMaterial({ color: '#FFE6A8' });
  for (let i = 0; i < n; i++) {
    const x = x0 - len / 2 + (i + 0.5) * len / n;
    const sag = -Math.sin((i + 0.5) / n * Math.PI) * 0.5;
    const b = new THREE.Mesh(new THREE.IcosahedronGeometry(0.07, 0), m); b.position.set(x, y + sag, z); add(g, b);
  }
  return g;
}

export function flagTex(kind) {
  return canvasTex(192, 128, (g, w, h) => {
    if (kind === 'fr') { ['#2B4BA0', '#ffffff', '#D7263D'].forEach((c, i) => { g.fillStyle = c; g.fillRect(i * w / 3, 0, w / 3 + 1, h); }); }
    if (kind === 'es') { g.fillStyle = '#C8102E'; g.fillRect(0, 0, w, h); g.fillStyle = '#F6C500'; g.fillRect(0, h / 4, w, h / 2); }
    if (kind === 'burgundy') { g.fillStyle = '#fff'; g.fillRect(0, 0, w, h); g.strokeStyle = '#C8102E'; g.lineWidth = 16; g.beginPath(); g.moveTo(10, 10); g.lineTo(w - 10, h - 10); g.moveTo(w - 10, 10); g.lineTo(10, h - 10); g.stroke(); }
  });
}
export function flag(kind, h = 3) {
  const g = new THREE.Group();
  add(g, at(cyl(0.05, 0.05, h, 6, '#d8d8d8'), 0, h / 2, 0));
  const f = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 0.93, 6, 1), new THREE.MeshStandardMaterial({ map: flagTex(kind), side: THREE.DoubleSide, roughness: 0.8 }));
  f.position.set(0.72, h - 0.5, 0); add(g, f); g.userData.cloth = f; return g;
}
export function waveFlag(fl, t) {
  const pos = fl.userData.cloth.geometry.attributes.position;
  if (!fl.userData.base) fl.userData.base = Float32Array.from(pos.array);
  const b = fl.userData.base;
  for (let i = 0; i < pos.count; i++) { const x = b[i * 3]; pos.array[i * 3 + 2] = Math.sin(x * 4 - t * 6) * 0.08 * (x + 0.7); }
  pos.needsUpdate = true;
}

export function house(w, h, d, wall, roof = '#C9553A') {
  const g = new THREE.Group();
  add(g, at(box(w, h, d, wall), 0, h / 2, 0));
  add(g, at(box(w + 0.3, 0.25, d + 0.3, roof), 0, h + 0.12, 0));
  add(g, at(box(w * 0.98, 0.3, d * 0.98, '#F4E1C1'), 0, h - 0.18, 0));
  const win = mat('#FFD27A', { emissive: '#FFB347', emissiveIntensity: 0.5 });
  const nw = Math.max(1, Math.floor(w / 1.4));
  for (let i = 0; i < nw; i++) {
    const x = -w / 2 + (i + 0.5) * w / nw;
    const m = mesh(new THREE.BoxGeometry(0.5, 0.7, 0.05), win); m.position.set(x, h * 0.55, d / 2 + 0.02); add(g, m);
  }
  return g;
}

export function dome(r, c1, c2) {
  const tex = canvasTex(256, 64, (g, w, h) => { for (let i = 0; i < 12; i++) { g.fillStyle = i % 2 ? c1 : c2; g.fillRect(i * w / 12, 0, w / 12 + 1, h); } });
  const m = new THREE.Mesh(new THREE.SphereGeometry(r, 12, 6, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ map: tex, flatShading: true, roughness: 0.7 }));
  m.castShadow = true; return m;
}

export function temple(cols = 6, s = 1, col = '#EFE4CC') {
  const g = new THREE.Group();
  const W = cols * 1.2 * s, D = 4 * s;
  add(g, at(box(W + 1.2 * s, 0.3 * s, D + 1.2 * s, '#D9CBB0'), 0, 0.15 * s, 0));
  add(g, at(box(W + 0.6 * s, 0.3 * s, D + 0.6 * s, '#E3D6BC'), 0, 0.45 * s, 0));
  for (let i = 0; i < cols; i++) for (const z of [-1, 1]) add(g, at(cyl(0.26 * s, 0.3 * s, 3.4 * s, 8, col), -W / 2 + 0.6 * s + i * 1.2 * s, 2.3 * s, z * (D / 2 - 0.2 * s)));
  add(g, at(box(W + 0.4 * s, 0.4 * s, D + 0.4 * s, col), 0, 4.2 * s, 0));
  const sh = new THREE.Shape(); sh.moveTo(-(W + 0.4 * s) / 2, 0); sh.lineTo((W + 0.4 * s) / 2, 0); sh.lineTo(0, 1.3 * s); sh.lineTo(-(W + 0.4 * s) / 2, 0);
  const ped = mesh(new THREE.ExtrudeGeometry(sh, { depth: D + 0.4 * s, bevelEnabled: false }), '#E6D8BC');
  ped.position.set(0, 4.4 * s, -(D + 0.4 * s) / 2); add(g, ped);
  add(g, at(box(D * 0.5, 2.6 * s, 0.1, '#7a5a40'), 0, 1.9 * s, -D / 2 + 0.6 * s));
  return g;
}

export function sky(top, mid, bot) {
  return canvasTex(8, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, top); gr.addColorStop(0.55, mid); gr.addColorStop(1, bot); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
}

export const ease = {
  io: (x) => x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2,
  out: (x) => 1 - Math.pow(1 - x, 3),
  back: (x) => { const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); },
};
export const clamp01 = (x) => Math.max(0, Math.min(1, x));
export function pop(t, t0, d = 0.35) { if (t < t0) return 0; const x = clamp01((t - t0) / d); return ease.back(x); }
