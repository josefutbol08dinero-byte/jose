import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export { THREE };

export const W = 720, H = 1280, SS = 1.5; // SS = supersampling interno
export const glc = document.getElementById('c');
export const oc = document.getElementById('o');
export const ctx = oc.getContext('2d');
export const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, canvas: glc });
renderer.setPixelRatio(SS);
renderer.setSize(W, H, false);
renderer.outputColorSpace = THREE.SRGBColorSpace;

export const scene = new THREE.Scene();
export const cam = new THREE.PerspectiveCamera(55, W / H, 0.05, 300);
scene.add(new THREE.HemisphereLight(0xffffff, 0x8e9db0, 1.2));
const sun = new THREE.DirectionalLight(0xfff4e0, 1.7); sun.position.set(3, 6, 5); scene.add(sun);
const fill = new THREE.DirectionalLight(0xbfd8ff, 0.55); fill.position.set(-4, 2, 3); scene.add(fill);
const rim = new THREE.DirectionalLight(0xffffff, 0.5); rim.position.set(0, 3, -5); scene.add(rim);

export const clamp01 = (x) => Math.max(0, Math.min(1, x));
export const ease = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);
export const lerp = (a, b, t) => a + (b - a) * t;
export const mat = (c, r = 0.55, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
export const rbox = (w, h, d, r, c, rough) => {
  const rr = Math.min(r, w / 2 - 0.001, h / 2 - 0.001, d / 2 - 0.001);
  return new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 4, rr), c && c.isMaterial ? c : mat(c, rough));
};
export const cyl = (r1, r2, h, c, seg = 24) => new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, seg), c.isMaterial ? c : mat(c));
export const sph = (r, c, ws = 28, hs = 20) => new THREE.Mesh(new THREE.SphereGeometry(r, ws, hs), c.isMaterial ? c : mat(c));
export const cap = (r, l, c) => new THREE.Mesh(new THREE.CapsuleGeometry(r, l, 8, 18), c.isMaterial ? c : mat(c));

export function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}
export function skyTex(top = '#1f63c8', mid = '#5ea9ee', bot = '#cfe9fb') {
  return canvasTex(8, 256, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, top); gr.addColorStop(0.55, mid); gr.addColorStop(1, bot);
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
  });
}
export function spriteFrom(draw, size = 1) {
  const tex = canvasTex(256, 256, draw);
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false }));
  s.scale.set(size, size, 1); s.renderOrder = 10; return s;
}
export function iconSprite(kind, size = 1) {
  return spriteFrom((g) => {
    g.lineCap = 'round'; g.lineJoin = 'round';
    const disc = (c) => { g.fillStyle = c; g.beginPath(); g.arc(128, 128, 112, 0, 7); g.fill(); };
    if (kind === 'x') {
      disc('#e8362d'); g.strokeStyle = '#fff'; g.lineWidth = 34;
      g.beginPath(); g.moveTo(78, 78); g.lineTo(178, 178); g.moveTo(178, 78); g.lineTo(78, 178); g.stroke();
    } else if (kind === 'check') {
      disc('#2fbf5b'); g.strokeStyle = '#fff'; g.lineWidth = 32;
      g.beginPath(); g.moveTo(74, 132); g.lineTo(112, 170); g.lineTo(184, 88); g.stroke();
    } else if (kind === 'bell') {
      disc('#ffc928'); g.fillStyle = '#7a4a00'; g.beginPath(); g.moveTo(80, 160); g.quadraticCurveTo(84, 90, 128, 82);
      g.quadraticCurveTo(172, 90, 176, 160); g.lineTo(190, 172); g.lineTo(66, 172); g.closePath(); g.fill();
      g.beginPath(); g.arc(128, 188, 14, 0, 7); g.fill();
    } else if (kind === 'warn') {
      g.fillStyle = '#ffc928'; g.beginPath(); g.moveTo(128, 18); g.lineTo(240, 224); g.lineTo(16, 224); g.closePath(); g.fill();
      g.fillStyle = '#5a3a00'; g.fillRect(116, 84, 24, 76); g.beginPath(); g.arc(128, 188, 14, 0, 7); g.fill();
    } else if (kind === 'heart') {
      g.fillStyle = '#ff3b5c'; g.beginPath(); g.moveTo(128, 222);
      g.bezierCurveTo(10, 140, 30, 40, 100, 52); g.bezierCurveTo(118, 56, 126, 70, 128, 80);
      g.bezierCurveTo(130, 70, 138, 56, 156, 52); g.bezierCurveTo(226, 40, 246, 140, 128, 222); g.fill();
      g.fillStyle = 'rgba(255,255,255,.4)'; g.beginPath(); g.ellipse(86, 88, 18, 11, -0.6, 0, 7); g.fill();
    } else if (kind === 'flash') {
      const gr = g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
      g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
    }
  }, size);
}

// ---------- personaje v2 ----------
export function makeChar(o = {}) {
  const { shirt = 0xf26b4e, pants = 0x2f4c8f, skin = 0xd99a72, hair = 0x2a1a14, scale = 0.85, style = 'short', shoes = 0xf4f4f4, collar = 0xffffff } = o;
  const g = new THREE.Group(); g.scale.setScalar(scale);
  const sk = mat(skin, 0.62), shM = mat(shirt, 0.6), pnM = mat(pants, 0.65), hrM = mat(hair, 0.75);
  // torso afinado (lathe)
  const prof = [[0.001, 0], [0.24, 0], [0.285, 0.1], [0.3, 0.36], [0.335, 0.6], [0.3, 0.74], [0.16, 0.82], [0.001, 0.84]].map((p) => new THREE.Vector2(p[0], p[1]));
  const tm = shM.clone(); tm.side = THREE.DoubleSide;
  const torso = new THREE.Mesh(new THREE.LatheGeometry(prof, 36), tm); torso.position.y = 0.82; torso.scale.set(1.08, 1, 0.8); g.add(torso);
  const hipM = rbox(0.6, 0.3, 0.38, 0.13, pnM); hipM.position.y = 0.82; g.add(hipM);
  const belt = rbox(0.62, 0.05, 0.4, 0.02, 0x232a38); belt.position.y = 0.94; g.add(belt);
  const neck = cyl(0.085, 0.1, 0.16, sk, 20); neck.position.y = 1.68; g.add(neck);
  const col = new THREE.Mesh(new THREE.TorusGeometry(0.12, 0.035, 12, 28), mat(collar, 0.6)); col.rotation.x = Math.PI / 2; col.position.y = 1.63; col.scale.set(1.05, 1, 0.9); g.add(col);
  // cabeza
  const head = new THREE.Group(); head.position.y = 1.92; g.add(head);
  const skull = sph(0.31, sk, 36, 28); skull.scale.set(1.02, 1.06, 1); head.add(skull);
  const jaw = sph(0.22, sk, 28, 20); jaw.position.set(0, -0.12, 0.05); jaw.scale.set(1.1, 0.95, 0.95); head.add(jaw);
  const ear = (s) => { const e = sph(0.06, sk); e.position.set(s * 0.31, -0.01, 0); e.scale.set(0.55, 1, 0.8); head.add(e); };
  ear(-1); ear(1);
  if (style === 'cap') {
    const dome = new THREE.Mesh(new THREE.SphereGeometry(0.335, 32, 20, 0, Math.PI * 2, 0, Math.PI * 0.5), shM); dome.rotation.x = -0.25; dome.position.y = 0.05; head.add(dome);
    const visor = rbox(0.4, 0.035, 0.28, 0.02, shM); visor.position.set(0, 0.1, 0.36); visor.rotation.x = 0.12; head.add(visor);
    const tuft = sph(0.12, hrM); tuft.position.set(0, -0.02, -0.3); tuft.scale.set(1.1, 0.9, 0.7); head.add(tuft);
  } else {
    const dome = new THREE.Mesh(new THREE.SphereGeometry(0.335, 36, 22, 0, Math.PI * 2, 0, Math.PI * 0.52), hrM); dome.rotation.x = -0.42; dome.position.y = 0.045; head.add(dome);
    const back = sph(0.3, hrM); back.position.set(0, 0.0, -0.1); back.scale.set(1.05, 1.05, 0.9); head.add(back);
    for (const x of [-0.12, 0.02, 0.15]) { const f = sph(0.075, hrM); f.position.set(x, 0.285, 0.18); f.scale.set(1.2, 0.8, 0.8); head.add(f); }
    if (style === 'long') {
      const lg = cap(0.26, 0.5, hrM); lg.position.set(0, -0.42, -0.16); lg.scale.set(1.15, 1, 0.75); head.add(lg);
      for (const s of [-1, 1]) { const lk = cap(0.07, 0.3, hrM); lk.position.set(s * 0.29, -0.16, 0.05); head.add(lk); }
    }
  }
  const eyes = [], eyeParts = [];
  for (const s of [-1, 1]) {
    const e = new THREE.Group(); e.position.set(s * 0.125, 0.03, 0.27);
    const w = sph(0.078, 0xffffff); w.scale.z = 0.5; e.add(w);
    const p = sph(0.044, 0x2a1810); p.position.set(0, 0, 0.026); e.add(p);
    const hl = sph(0.016, 0xffffff); hl.position.set(0.015, 0.018, 0.05); e.add(hl);
    const br = rbox(0.13, 0.026, 0.03, 0.012, hrM); br.position.set(0, 0.115, 0.01); e.add(br); e.userData.brow = br;
    head.add(e); eyes.push(e); eyeParts.push(w, p, hl);
  }
  const nose = sph(0.04, sk); nose.position.set(0, -0.035, 0.31); nose.scale.set(1, 0.9, 0.9); head.add(nose);
  for (const s of [-1, 1]) { const ch = sph(0.055, new THREE.MeshBasicMaterial({ color: 0xf0707a, transparent: true, opacity: 0.35 })); ch.position.set(s * 0.19, -0.08, 0.235); ch.scale.set(1, 0.7, 0.3); head.add(ch); }
  const mouth = new THREE.Mesh(new THREE.TorusGeometry(0.07, 0.014, 10, 24, Math.PI), mat(0x6b2a22, 0.6));
  mouth.position.set(0, -0.125, 0.285); mouth.rotation.z = Math.PI; head.add(mouth);
  // brazos con codo, piernas con rodilla
  const arms = [], legs = [], elbows = [], knees = [];
  for (const s of [-1, 1]) {
    const piv = new THREE.Group(); piv.position.set(s * 0.41, 1.5, 0);
    const sh = sph(0.125, shM); piv.add(sh);
    const up = cap(0.088, 0.22, shM); up.position.y = -0.22; piv.add(up);
    const el = new THREE.Group(); el.position.y = -0.42; piv.add(el);
    const fa = cap(0.075, 0.22, sk); fa.position.y = -0.2; el.add(fa);
    const hd = sph(0.1, sk); hd.position.y = -0.46; hd.scale.set(0.95, 1.1, 0.8); el.add(hd);
    const th = sph(0.04, sk); th.position.set(s * -0.07, -0.43, 0.04); el.add(th);
    el.rotation.x = -0.12; el.userData.base = -0.12;
    g.add(piv); arms.push(piv); elbows.push(el);
    const lp = new THREE.Group(); lp.position.set(s * 0.15, 0.8, 0);
    const th2 = cap(0.118, 0.26, pnM); th2.position.y = -0.27; lp.add(th2);
    const kn = new THREE.Group(); kn.position.y = -0.52; lp.add(kn);
    const sh2 = cap(0.1, 0.26, pnM); sh2.position.y = -0.22; kn.add(sh2);
    const shoe = rbox(0.21, 0.13, 0.38, 0.06, mat(shoes, 0.5)); shoe.position.set(0, -0.54, 0.07); kn.add(shoe);
    const sole = rbox(0.215, 0.04, 0.39, 0.02, 0x2a2a2a); sole.position.set(0, -0.6, 0.07); kn.add(sole);
    g.add(lp); legs.push(lp); knees.push(kn);
  }
  const shadow = new THREE.Mesh(new THREE.CircleGeometry(0.5, 32), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.2 }));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = 0.012; g.add(shadow);
  const api = {
    g, torso, head, eyes, arms, legs, elbows, knees, mouth, shadow,
    mood(m) {
      mouth.rotation.z = m === 'worry' ? 0 : Math.PI;
      mouth.scale.set(m === 'open' ? 0.8 : 1, m === 'calm' ? 0.55 : m === 'open' ? 1.5 : 1, 1);
      mouth.position.y = m === 'worry' ? -0.17 : -0.125;
      eyes.forEach((e, i) => { e.userData.brow.rotation.z = m === 'worry' ? (i ? -0.35 : 0.35) : 0; e.userData.brow.position.y = m === 'worry' ? 0.135 : 0.115; });
    },
    blink(v) { eyeParts.forEach((p) => (p.scale.y = v)); },
    walk(ph, amp = 0.6) {
      legs[0].rotation.x = Math.sin(ph) * amp; legs[1].rotation.x = -Math.sin(ph) * amp;
      knees[0].rotation.x = Math.max(0, -Math.sin(ph)) * amp * 1.1; knees[1].rotation.x = Math.max(0, Math.sin(ph)) * amp * 1.1;
      arms[0].rotation.x = -Math.sin(ph) * amp * 0.6; arms[1].rotation.x = Math.sin(ph) * amp * 0.6;
      g.position.y = Math.abs(Math.sin(ph)) * 0.04;
    },
    reset() {
      arms.forEach((a) => { a.rotation.set(0, 0, 0); a.position.z = 0; });
      elbows.forEach((e) => e.rotation.set(e.userData.base, 0, 0));
      legs.forEach((l) => l.rotation.set(0, 0, 0)); knees.forEach((k) => k.rotation.set(0, 0, 0));
      head.rotation.set(0, 0, 0); torso.scale.set(1.08, 1, 0.8); torso.rotation.set(0, 0, 0);
      g.position.set(0, 0, 0); g.rotation.set(0, 0, 0); this.blink(1); this.mood('smile');
    },
  };
  api.mood('smile');
  return api;
}

// ---------- cámara y subtítulos ----------
export const camState = { p: [0, 1.4, 3], t: [0, 1.3, -1], fov: 55 };
export function setCam(p, t, fov = 55) { camState.p = p; camState.t = t; camState.fov = fov; }
export const blinkAt = (t) => (t % 3.2 > 3.05 ? 0.1 : 1);
export const subStyle = { size: 46, y: 190, gap: 13 };

function buildChunks(line) {
  const ws = line.text.split(/\s+/);
  const weights = ws.map((w) => w.replace(/[^\p{L}\p{N}]/g, '').length + 1.5 + (/[,.;:?!]$/.test(w) ? 2.5 : 0));
  const tot = weights.reduce((a, b) => a + b, 0);
  let acc = 0; const out = [];
  ws.forEach((w, i) => { out.push({ w, s: line.start + (acc / tot) * line.dur }); acc += weights[i]; });
  const chunks = []; let cur = [];
  out.forEach((o) => {
    cur.push(o);
    const len = cur.map((c) => c.w).join(' ').length;
    if (cur.length >= 4 || /[,.;:?!]$/.test(o.w) || len > 22) { chunks.push(cur); cur = []; }
  });
  if (cur.length) chunks.push(cur);
  return chunks;
}
export function prepareLines(TL) {
  const lines = TL.lines;
  lines.forEach((l, i) => { l.end = i + 1 < lines.length ? lines[i + 1].start : TL.total; l.chunks = buildChunks(l); });
  return lines;
}
export function drawSubs(lines, t) {
  let chunk = null;
  for (const l of lines) for (const c of l.chunks) if (t >= c[0].s - 0.02) chunk = c;
  if (!chunk) return;
  const shown = chunk.filter((c) => t >= c.s - 0.02), cur = shown.length - 1;
  ctx.font = `800 ${subStyle.size}px Inter, sans-serif`; ctx.textBaseline = 'alphabetic';
  const widths = shown.map((s) => ctx.measureText(s.w).width);
  const full = chunk.map((s) => ctx.measureText(s.w).width);
  const total = full.reduce((a, b) => a + b, 0) + subStyle.gap * (chunk.length - 1);
  let x = (W - total) / 2; const y = subStyle.y;
  ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 12; ctx.shadowOffsetY = 2;
  shown.forEach((s, i) => {
    const age = t - s.s, pop = i === cur ? 1 + 0.1 * Math.max(0, 1 - age * 7) : 1;
    ctx.save(); ctx.translate(x + widths[i] / 2, y - 16); ctx.scale(pop, pop);
    ctx.fillStyle = i === cur ? '#ffffff' : 'rgba(255,255,255,0.42)'; ctx.textAlign = 'center';
    ctx.fillText(s.w, 0, 16); ctx.restore();
    x += widths[i] + subStyle.gap;
  });
  ctx.shadowColor = 'transparent';
}
