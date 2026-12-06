import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const W = 720, H = 1280;
const glc = document.getElementById('c');
const oc = document.getElementById('o');
const ctx = oc.getContext('2d');
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, canvas: glc });
renderer.setPixelRatio(1);
renderer.setSize(W, H, false);
renderer.outputColorSpace = THREE.SRGBColorSpace;

const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(55, W / H, 0.05, 200);
scene.add(new THREE.HemisphereLight(0xffffff, 0x8e9db0, 1.25));
const sun = new THREE.DirectionalLight(0xfff4e0, 1.6);
sun.position.set(3, 6, 5);
scene.add(sun);
const fill = new THREE.DirectionalLight(0xbfd8ff, 0.5);
fill.position.set(-4, 2, 3);
scene.add(fill);

// ---------- helpers ----------
const clamp01 = (x) => Math.max(0, Math.min(1, x));
const ease = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);
const lerp = (a, b, t) => a + (b - a) * t;
const mat = (c, r = 0.55, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
const rbox = (w, h, d, r, c, rough) => {
  const rr = Math.min(r, w / 2 - 0.001, h / 2 - 0.001, d / 2 - 0.001);
  return new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 4, rr), c && c.isMaterial ? c : mat(c, rough));
};
const cyl = (r1, r2, h, c, seg = 24) => new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, seg), c.isMaterial ? c : mat(c));
const sph = (r, c) => new THREE.Mesh(new THREE.SphereGeometry(r, 24, 18), c.isMaterial ? c : mat(c));
function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  return t;
}
function skyTex() {
  return canvasTex(8, 256, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, '#1f63c8'); gr.addColorStop(0.55, '#5ea9ee'); gr.addColorStop(1, '#cfe9fb');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
  });
}
function iconSprite(kind, size = 1) {
  const tex = canvasTex(256, 256, (g) => {
    g.lineCap = 'round'; g.lineJoin = 'round';
    if (kind === 'x') {
      g.fillStyle = '#e8362d'; g.beginPath(); g.arc(128, 128, 112, 0, 7); g.fill();
      g.strokeStyle = '#fff'; g.lineWidth = 34;
      g.beginPath(); g.moveTo(78, 78); g.lineTo(178, 178); g.moveTo(178, 78); g.lineTo(78, 178); g.stroke();
    } else if (kind === 'check') {
      g.fillStyle = '#2fbf5b'; g.beginPath(); g.arc(128, 128, 112, 0, 7); g.fill();
      g.strokeStyle = '#fff'; g.lineWidth = 32;
      g.beginPath(); g.moveTo(74, 132); g.lineTo(112, 170); g.lineTo(184, 88); g.stroke();
    } else if (kind === 'bell') {
      g.fillStyle = '#ffc928'; g.beginPath(); g.arc(128, 128, 112, 0, 7); g.fill();
      g.fillStyle = '#7a4a00'; g.beginPath(); g.moveTo(80, 160); g.quadraticCurveTo(84, 90, 128, 82);
      g.quadraticCurveTo(172, 90, 176, 160); g.lineTo(190, 172); g.lineTo(66, 172); g.closePath(); g.fill();
      g.beginPath(); g.arc(128, 188, 14, 0, 7); g.fill();
    }
  });
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false }));
  s.scale.set(size, size, 1); s.renderOrder = 10;
  return s;
}

// ---------- character ----------
function makeChar(o = {}) {
  const { shirt = 0xf26b4e, pants = 0x2f4c8f, skin = 0xd99a72, hair = 0x2a1a14, scale = 0.85 } = o;
  const g = new THREE.Group(); g.scale.setScalar(scale);
  const sk = mat(skin, 0.7);
  const torso = new THREE.Mesh(new THREE.CapsuleGeometry(0.3, 0.45, 8, 20), mat(shirt, 0.6)); torso.position.y = 1.2; g.add(torso);
  const hip = new THREE.Mesh(new THREE.CapsuleGeometry(0.28, 0.12, 8, 20), mat(pants, 0.6)); hip.position.y = 0.88; hip.rotation.z = Math.PI / 2; hip.scale.set(1, 1, 1); g.add(hip);
  const head = new THREE.Group(); head.position.y = 1.88; g.add(head);
  head.add(new THREE.Mesh(new THREE.SphereGeometry(0.31, 32, 24), sk));
  const hairM = new THREE.Mesh(new THREE.SphereGeometry(0.325, 32, 24, 0, Math.PI * 2, 0, Math.PI * 0.5), mat(hair, 0.8));
  hairM.rotation.x = -0.4; hairM.position.y = 0.03; head.add(hairM);
  const ear = (s) => { const e = sph(0.06, sk); e.position.set(s * 0.3, 0, 0); e.scale.set(0.6, 1, 0.8); head.add(e); };
  ear(-1); ear(1);
  const eyes = [];
  for (const s of [-1, 1]) {
    const e = new THREE.Group(); e.position.set(s * 0.12, 0.04, 0.27);
    const w = sph(0.065, 0xffffff); w.scale.z = 0.55; e.add(w);
    const p = sph(0.034, 0x1a1a1a); p.position.z = 0.03; e.add(p);
    const br = rbox(0.12, 0.022, 0.03, 0.01, hair); br.position.set(0, 0.1, 0.01); e.add(br); e.userData.brow = br;
    head.add(e); eyes.push(e);
  }
  const nose = sph(0.04, skin); nose.position.set(0, -0.03, 0.31); nose.scale.set(1, 0.9, 0.9); head.add(nose);
  const mouth = new THREE.Mesh(new THREE.TorusGeometry(0.07, 0.014, 8, 20, Math.PI), mat(0x6b2a22, 0.6));
  mouth.position.set(0, -0.12, 0.29); mouth.rotation.z = Math.PI; head.add(mouth);
  const arms = [], legs = [];
  for (const s of [-1, 1]) {
    const piv = new THREE.Group(); piv.position.set(s * 0.38, 1.45, 0);
    const a = new THREE.Mesh(new THREE.CapsuleGeometry(0.085, 0.42, 6, 14), mat(shirt, 0.6)); a.position.y = -0.3; piv.add(a);
    const h = sph(0.1, sk); h.position.y = -0.64; piv.add(h);
    g.add(piv); arms.push(piv);
    const lp = new THREE.Group(); lp.position.set(s * 0.14, 0.82, 0);
    const l = new THREE.Mesh(new THREE.CapsuleGeometry(0.11, 0.5, 6, 14), mat(pants, 0.6)); l.position.y = -0.38; lp.add(l);
    const sh = rbox(0.2, 0.12, 0.34, 0.05, 0xf4f4f4); sh.position.set(0, -0.78, 0.06); lp.add(sh);
    g.add(lp); legs.push(lp);
  }
  const shadow = new THREE.Mesh(new THREE.CircleGeometry(0.45, 24), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.22 }));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = 0.012; g.add(shadow);
  const api = {
    g, torso, head, eyes, arms, legs, mouth,
    mood(m) {
      mouth.rotation.z = m === 'worry' ? 0 : Math.PI;
      mouth.scale.set(1, m === 'calm' ? 0.55 : 1, 1);
      mouth.position.y = m === 'worry' ? -0.16 : -0.12;
      eyes.forEach((e, i) => { e.userData.brow.rotation.z = m === 'worry' ? (i ? -0.35 : 0.35) : 0; e.userData.brow.position.y = m === 'worry' ? 0.12 : 0.1; });
    },
    blink(v) { eyes.forEach((e) => (e.children[0].scale.y = e.children[1].scale.y = v)); },
    reset() { arms.forEach((a) => a.rotation.set(0, 0, 0)); legs.forEach((l) => l.rotation.set(0, 0, 0)); head.rotation.set(0, 0, 0); torso.scale.set(1, 1, 1); g.position.y = 0; this.blink(1); }
  };
  api.mood('smile');
  return api;
}

// ---------- cabin ----------
function makeCabin() {
  const g = new THREE.Group();
  const wallM = mat(0xdcebf3, 0.5);
  const floor = rbox(2.6, 0.12, 2.6, 0.04, 0xc59a70, 0.6); floor.position.y = -0.06; g.add(floor);
  const rug = rbox(1.8, 0.02, 1.8, 0.01, 0x8d6a4a, 0.8); rug.position.y = 0.01; g.add(rug);
  const back = rbox(2.6, 2.7, 0.12, 0.03, wallM); back.position.set(0, 1.35, -1.28); g.add(back);
  const left = rbox(0.12, 2.7, 2.6, 0.03, mat(0xcfe1ec, 0.5)); left.position.set(-1.28, 1.35, 0); g.add(left);
  const right = rbox(0.12, 2.7, 2.6, 0.03, mat(0xcfe1ec, 0.5)); right.position.set(1.28, 1.35, 0); g.add(right);
  const ceil = rbox(2.7, 0.12, 2.7, 0.03, 0xe9f2f8); ceil.position.y = 2.72; g.add(ceil);
  const lamp = rbox(0.9, 0.04, 0.5, 0.02, new THREE.MeshStandardMaterial({ color: 0xfff6d8, emissive: 0xfff2c0, emissiveIntensity: 1.2 }));
  lamp.position.set(0, 2.64, 0.7); g.add(lamp);
  const hatch = rbox(0.85, 0.05, 0.85, 0.03, 0xaebbc7, 0.4); hatch.position.set(0, 2.63, -0.3); g.add(hatch);
  const hframe = rbox(1.0, 0.03, 1.0, 0.03, 0x3d6fa5); hframe.position.set(0, 2.645, -0.3); g.add(hframe);
  const lock = sph(0.07, 0xff3b3b); lock.position.set(0, 2.58, -0.3); g.add(lock);
  for (const s of [-1, 1]) { const rail = cyl(0.03, 0.03, 2.2, mat(0xb9c4cf, 0.25, 0.8)); rail.rotation.z = Math.PI / 2; rail.position.set(s * 0, 0.95, -1.18); if (s === 1) rail.visible = false; g.add(rail); }
  const stripe = rbox(2.4, 0.08, 0.02, 0.01, 0x3d6fa5); stripe.position.set(0, 0.55, -1.215); g.add(stripe);
  // doors
  const backdrop = rbox(1.2, 2.3, 0.06, 0.02, 0x1d2a36); backdrop.position.set(-0.25, 1.18, -1.36); g.add(backdrop);
  const doorMat = mat(0xb8c6d2, 0.3, 0.6);
  const doorL = rbox(0.58, 2.25, 0.07, 0.02, doorMat); doorL.position.set(-0.54, 1.18, -1.21); g.add(doorL);
  const doorR = rbox(0.58, 2.25, 0.07, 0.02, doorMat); doorR.position.set(0.04, 1.18, -1.21); g.add(doorR);
  const frame = rbox(1.32, 2.38, 0.04, 0.02, 0x3d6fa5); frame.position.set(-0.25, 1.18, -1.24); g.add(frame);
  // panel
  const ptex = canvasTex(256, 512, (c, w, h) => {
    c.fillStyle = '#2b3445'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#9fb3c8'; c.font = 'bold 30px Inter, sans-serif'; c.textAlign = 'center'; c.fillText('ALARMA', w / 2, 360);
    let n = 1;
    for (let r = 0; r < 3; r++) for (let q = 0; q < 2; q++) {
      const x = 80 + q * 96, y = 70 + r * 80;
      c.fillStyle = '#e8eef5'; c.beginPath(); c.arc(x, y, 30, 0, 7); c.fill();
      c.fillStyle = '#2b3445'; c.font = 'bold 34px Inter, sans-serif'; c.fillText(String(n++), x, y + 12);
    }
  });
  const panel = rbox(0.5, 1.0, 0.05, 0.04, 0x2b3445);
  panel.position.set(0.85, 1.25, -1.19); g.add(panel);
  const pface = new THREE.Mesh(new THREE.PlaneGeometry(0.46, 0.92), new THREE.MeshBasicMaterial({ map: ptex }));
  pface.position.set(0.85, 1.25, -1.16); g.add(pface);
  const button = cyl(0.075, 0.075, 0.05, new THREE.MeshStandardMaterial({ color: 0xff2d2d, emissive: 0xaa0000, emissiveIntensity: 0.7, roughness: 0.3 }));
  button.rotation.x = Math.PI / 2; button.position.set(0.85, 0.93, -1.12); g.add(button);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.095, 0.014, 12, 32), mat(0xdfe6ee, 0.3, 0.8));
  ring.position.set(0.85, 0.93, -1.14); g.add(ring);
  return { g, doorL, doorR, lamp, button, backdrop };
}

// ---------- scene objects ----------
const world = new THREE.Group(); scene.add(world);
const cabin = makeCabin(); world.add(cabin.g);
const hero = makeChar();
world.add(hero.g);

// exterior (scene 0)
const ext = new THREE.Group(); scene.add(ext);
{
  const slabM = mat(0xe6e0d6, 0.7);
  for (let i = 0; i < 7; i++) { const s = rbox(7, 0.35, 5, 0.05, slabM); s.position.set(0, i * 3.4, -0.2); ext.add(s); }
  const wall = rbox(9, 24, 0.4, 0.05, 0xe5b98a); wall.position.set(0, 9, -2.9); ext.add(wall);
  for (let i = 0; i < 7; i++) for (const x of [-3.2, 3.2]) {
    const w = rbox(1.4, 1.7, 0.1, 0.08, 0x2d62b5); w.position.set(x, i * 3.4 + 1.8, -2.65); ext.add(w);
  }
  const pm = mat(0x2b6cd6, 0.4);
  for (const x of [-1.5, 1.5]) for (const z of [-1.5, 1.5]) { const p = rbox(0.22, 24, 0.22, 0.05, pm); p.position.set(x, 9, z); ext.add(p); }
  const glassM = new THREE.MeshStandardMaterial({ color: 0x9fd8ff, transparent: true, opacity: 0.28, roughness: 0.1 });
  const carFrame = rbox(2.9, 2.9, 2.9, 0.1, glassM); carFrame.position.set(0, 8.7, 0); ext.add(carFrame);
  const carBase = rbox(2.9, 0.18, 2.9, 0.06, 0x2b6cd6); carBase.position.set(0, 7.2, 0); ext.add(carBase);
  const carTop = rbox(2.9, 0.18, 2.9, 0.06, 0x2b6cd6); carTop.position.set(0, 10.2, 0); ext.add(carTop);
  const sky = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.MeshBasicMaterial({ map: skyTex() })); sky.position.set(0, 10, -14); ext.add(sky);
  for (const [x, y, z, s] of [[-7, 13, -10, 1.6], [8, 9, -10, 2], [-9, 5, -10, 1.3], [6, 17, -10, 1.5]]) {
    const cl = new THREE.Group();
    for (const [dx, dy, r] of [[0, 0, 1], [1, -0.2, 0.8], [-1, -0.2, 0.75], [0.4, 0.5, 0.7]]) { const b = sph(r, 0xffffff); b.position.set(dx, dy, 0); cl.add(b); }
    cl.position.set(x, y, z); cl.scale.setScalar(s); ext.add(cl);
  }
}
const extHero = makeChar({ shirt: 0xf26b4e });
extHero.g.position.set(0, 7.3, 0); ext.add(extHero.g);
ext.visible = false;

// shaft (scene 7)
const shaft = new THREE.Group(); scene.add(shaft);
const cables = [], brakes = [], sparks = [];
let carGroup, shaftHero;
{
  const bg = new THREE.Mesh(new THREE.PlaneGeometry(30, 60), new THREE.MeshBasicMaterial({ color: 0x22345a })); bg.position.set(0, 0, -2.2); shaft.add(bg);
  for (let i = -6; i <= 6; i++) { const l = rbox(30, 0.04, 0.02, 0.01, 0x2d4472); l.position.set(0, i * 2, -2.15); shaft.add(l); }
  for (const x of [-1.5, 1.5]) { const r = rbox(0.18, 40, 0.3, 0.04, 0x9fb0c4, 0.3); r.position.set(x, 0, -0.6); shaft.add(r); }
  carGroup = new THREE.Group(); shaft.add(carGroup);
  const shellM = new THREE.MeshStandardMaterial({ color: 0xdcebf3, roughness: 0.4 });
  const bk = rbox(2.2, 2.6, 0.1, 0.05, shellM); bk.position.set(0, 0, -1.1); carGroup.add(bk);
  for (const sx of [-1.05, 1.05]) { const sd = rbox(0.1, 2.6, 1.9, 0.04, shellM); sd.position.set(sx, 0, -0.2); carGroup.add(sd); }
  const fl = rbox(2.2, 0.12, 1.9, 0.04, 0xc59a70); fl.position.set(0, -1.28, -0.2); carGroup.add(fl);
  const roof = rbox(2.4, 0.2, 2.0, 0.08, 0x3d6fa5); roof.position.set(0, 1.4, -0.3); carGroup.add(roof);
  
  shaftHero = makeChar({ scale: 0.8 }); shaftHero.g.position.set(0, -1.22, -0.1); carGroup.add(shaftHero.g);
  const cm = new THREE.MeshStandardMaterial({ color: 0xaab6c5, roughness: 0.3, metalness: 0.8 });
  [-0.75, -0.25, 0.25, 0.75].forEach((x, i) => {
    const c = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.045, 30, 10), cm.clone()); c.position.set(x, 15 + 1.5, -0.3);
    c.userData.x = x; shaft.add(c); cables.push(c);
  });
  for (const s of [-1, 1]) {
    const b = rbox(0.34, 0.5, 0.42, 0.06, new THREE.MeshStandardMaterial({ color: 0xffc928, roughness: 0.4 }));
    b.userData.s = s; b.position.set(s * 1.4, -1.0, -0.6); shaft.add(b); brakes.push(b);
  }
  for (let i = 0; i < 16; i++) { const sp = sph(0.04, new THREE.MeshBasicMaterial({ color: 0xffa238 })); sp.visible = false; shaft.add(sp); sparks.push(sp); }
}
shaft.visible = false;

// phone (scene 5)
const phone = new THREE.Group(); world.add(phone); phone.visible = false;
{
  const body = rbox(0.62, 1.2, 0.07, 0.07, 0x20233a, 0.3); phone.add(body);
  const tex = canvasTex(256, 512, (c, w, h) => {
    const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#3a5bd9'); gr.addColorStop(1, '#8a4bd8');
    c.fillStyle = gr; c.fillRect(0, 0, w, h);
    c.fillStyle = '#fff'; c.font = 'bold 22px Inter, sans-serif'; c.textAlign = 'left'; c.fillText('9:41', 18, 34);
    // 1 bar signal
    for (let i = 0; i < 4; i++) { c.fillStyle = i < 1 ? '#fff' : 'rgba(255,255,255,.3)'; c.fillRect(176 + i * 14, 34 - (i + 1) * 6, 9, (i + 1) * 6); }
    c.font = 'bold 20px Inter, sans-serif'; c.fillStyle = '#ffd7d7'; c.textAlign = 'right'; c.fillText('Sin cobertura', 160, 34);
    c.textAlign = 'center'; c.fillStyle = '#fff'; c.font = 'bold 76px Inter, sans-serif'; c.fillText('SMS', w / 2, 170);
    c.fillStyle = '#fff'; c.beginPath(); c.roundRect(22, 220, 212, 118, 22); c.fill();
    c.fillStyle = '#20233a'; c.font = 'bold 24px Inter, sans-serif'; c.textAlign = 'left';
    c.fillText('Estoy atrapado', 38, 262); c.fillText('en el ascensor', 38, 296);
    c.fillStyle = '#2fe07a'; c.beginPath(); c.roundRect(60, 380, 176, 54, 27); c.fill();
    c.fillStyle = '#0b3d1f'; c.font = 'bold 26px Inter, sans-serif'; c.textAlign = 'center'; c.fillText('Enviado', 148, 416);
  });
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(0.54, 1.1), new THREE.MeshBasicMaterial({ map: tex })); scr.position.z = 0.037; phone.add(scr);
}

// knock / ring fx
const fxRings = [];
for (let i = 0; i < 6; i++) {
  const r = new THREE.Mesh(new THREE.TorusGeometry(0.25, 0.03, 10, 40), new THREE.MeshBasicMaterial({ color: 0xffb020, transparent: true, opacity: 0 }));
  r.visible = false; world.add(r); fxRings.push(r);
}
const airPuffs = [];
for (let i = 0; i < 18; i++) {
  const p = sph(0.07, new THREE.MeshBasicMaterial({ color: 0xcdeeff, transparent: true, opacity: 0.6 }));
  p.visible = false; world.add(p); airPuffs.push(p);
}
const handG = new THREE.Group(); world.add(handG);
{
  const skm = mat(0xd99a72, 0.7);
  const palm = sph(0.1, skm); handG.add(palm);
  const fing = new THREE.Mesh(new THREE.CapsuleGeometry(0.03, 0.12, 6, 10), skm); fing.rotation.x = Math.PI / 2; fing.position.z = -0.13; handG.add(fing);
  const arm = new THREE.Mesh(new THREE.CapsuleGeometry(0.06, 1.2, 6, 12), mat(0xf26b4e, 0.6)); arm.rotation.x = Math.PI / 2; arm.position.z = 0.7; handG.add(arm);
}
handG.visible = false;
const iconX = iconSprite('x', 0.55); world.add(iconX); iconX.visible = false;
const iconCheck = iconSprite('check', 0.55); world.add(iconCheck); iconCheck.visible = false;
const iconBell = iconSprite('bell', 0.3); world.add(iconBell); iconBell.visible = false;

const bgInterior = new THREE.Color(0x1b3252);
const sceneDefs = [];
let curCam = { p: [0, 1.4, 3], t: [0, 1.3, -1], fov: 55 };
function setCam(p, t, fov = 55) { curCam = { p, t, fov }; }
function hideAll() {
  world.visible = false; ext.visible = false; shaft.visible = false;
  phone.visible = false; handG.visible = false; iconX.visible = false; iconCheck.visible = false; iconBell.visible = false;
  fxRings.forEach((r) => (r.visible = false)); airPuffs.forEach((p) => (p.visible = false));
  hero.g.visible = true; hero.reset(); extHero.reset(); shaftHero.reset();
  cabin.doorL.position.x = -0.54; cabin.doorR.position.x = 0.04; cabin.button.position.z = -1.12;
  cabin.lamp.material.emissiveIntensity = 1.2;
}
function useInterior() { world.visible = true; scene.background = bgInterior; }
function blinkAt(t) { const k = (t % 3.2); return k > 3.05 ? 0.1 : 1; }
function ringFx(i, age, x, y, z, max = 1.6) {
  const r = fxRings[i]; if (age < 0 || age > 0.8) { r.visible = false; return; }
  r.visible = true; const k = age / 0.8; r.position.set(x, y, z); r.scale.setScalar(0.3 + k * max); r.material.opacity = 0.9 * (1 - k);
}

// 0: hook — exterior glass elevator stuck between floors
sceneDefs.push((lt, d) => {
  ext.visible = true; scene.background = new THREE.Color(0x5ea9ee);
  const k = clamp01(lt / d);
  setCam([lerp(2.2, 6.5, ease(k)), lerp(8.6, 10.2, ease(k)), lerp(8.2, 14, ease(k))], [0, lerp(8.5, 8.8, k), 0], 50);
  extHero.mood(lt < 2.2 ? 'smile' : 'worry');
  extHero.g.position.y = 7.3 + (lt < 1.2 ? Math.sin(lt * 14) * 0.02 : 0);
  extHero.head.rotation.z = Math.sin(lt * 1.6) * 0.08 * (lt > 2.2 ? 1 : 0);
  extHero.arms[0].rotation.z = lt > 2.2 ? 0.25 : 0; extHero.arms[1].rotation.z = lt > 2.2 ? -0.25 : 0;
  extHero.blink(blinkAt(lt));
});
// 1: breathe — air enters
sceneDefs.push((lt, d) => {
  useInterior(); hero.g.position.set(-0.2, 0, -0.15);
  const br = Math.sin(lt * 2.2) * 0.5 + 0.5;
  hero.torso.scale.set(1 + br * 0.09, 1 + br * 0.04, 1 + br * 0.09);
  hero.head.rotation.x = -br * 0.18; hero.arms.forEach((a, i) => (a.rotation.z = (i ? -1 : 1) * br * 0.18));
  hero.blink(br > 0.6 ? 0.12 : blinkAt(lt)); hero.mood('smile');
  setCam([lerp(1.1, 0.3, ease(clamp01(lt / d))), 1.55, lerp(3.3, 2.7, clamp01(lt / d))], [-0.15, 1.5, -0.8], 52);
  airPuffs.forEach((p, i) => {
    const ph = ((lt * 0.5 + i / airPuffs.length) % 1);
    const sx = i % 2 ? 1.05 : -1.05;
    p.visible = true;
    p.position.set(lerp(sx, -0.2, ph * ph), lerp(2.55, 1.9, ph) + Math.sin(ph * 12 + i) * 0.05, lerp(-1.1 + (i % 3) * 0.3, 0.1, ph));
    p.scale.setScalar(0.7 + Math.sin(ph * Math.PI) * 0.8); p.material.opacity = 0.7 * Math.sin(ph * Math.PI);
  });
});
// 2: alarm button
sceneDefs.push((lt, d) => {
  useInterior(); hero.g.position.set(-0.5, 0, -0.1); hero.mood('worry'); hero.blink(blinkAt(lt));
  const k = clamp01(lt / 1.2), press = lt > 1.4 ? 1 : 0;
  handG.visible = true;
  handG.position.set(0.85, 0.96, lerp(0.7, -0.78, ease(k)) - press * 0.03);
  cabin.button.position.z = -1.12 + press * 0.04;
  setCam([lerp(0.2, 0.55, ease(clamp01(lt / d))), 1.3, 0.55], [0.85, 1.05, -1.2], 50);
  iconBell.visible = lt > 1.4; iconBell.position.set(0.85, 1.62, -1.0);
  iconBell.scale.setScalar(0.3 + Math.sin(lt * 18) * 0.02);
  for (let i = 0; i < 4; i++) ringFx(i, ((lt - 1.4 - i * 0.28) % 1.1 + 1.1) % 1.1 > 0.8 || lt < 1.4 ? -1 : ((lt - 1.4 - i * 0.28) % 1.1 + 1.1) % 1.1, 0.85, 0.93, -1.0, 1.4);
});
// 3: do not force the doors
sceneDefs.push((lt, d) => {
  useInterior(); hero.g.position.set(-0.25, 0, -0.45); hero.g.rotation.y = Math.PI;
  const pull = Math.sin(lt * 3) * 0.5 + 0.5;
  const gap = 0.05 + pull * 0.07;
  cabin.doorL.position.x = -0.54 - gap; cabin.doorR.position.x = 0.04 + gap;
  hero.arms.forEach((a, i) => (a.rotation.set(-1.25, 0, (i ? 1 : -1) * 0.5)));
  hero.torso.rotation.x = 0; hero.g.position.x = -0.25 + (pull - 0.5) * 0.04;
  setCam([0.5, 2.0, 2.3], [-0.25, 1.15, -1.2], 54);
  iconX.visible = lt > 1.2; iconX.position.set(-0.25, 2.1, -1.0); iconX.scale.setScalar(0.55 + Math.sin(lt * 8) * 0.03);
  hero.g.rotation.y = Math.PI;
});
// 4: roof hatch
sceneDefs.push((lt, d) => {
  useInterior(); hero.g.position.set(-0.1, 0, -0.1); hero.g.rotation.y = 0; hero.mood('worry'); hero.blink(blinkAt(lt));
  const reach = ease(clamp01(lt / 1.2));
  hero.arms.forEach((a, i) => a.rotation.set(0, 0, 0));
  hero.arms.forEach((a, i) => { a.rotation.x = -Math.PI * 0.95 * reach; a.rotation.z = (i ? -1 : 1) * 0.12 * reach; });
  hero.head.rotation.x = -0.45 * reach;
  hero.g.position.y = Math.abs(Math.sin(lt * 4)) * 0.03 * reach;
  setCam([0, 0.9, 2.4], [-0.1, 2.2, -0.2], 62);
  iconX.visible = lt > 1.6; iconX.position.set(-0.1, 2.35, 0.1); iconX.scale.setScalar(0.55 + Math.sin(lt * 8) * 0.03);
});
// 5: phone sms
sceneDefs.push((lt, d) => {
  useInterior(); hero.g.position.set(0, 0, -0.4); hero.mood('smile'); hero.blink(blinkAt(lt));
  phone.visible = true;
  const k = ease(clamp01(lt / 0.9));
  phone.position.set(0.0, lerp(0.3, 1.45, k), 0.9); phone.rotation.set(-0.1, Math.sin(lt * 1.5) * 0.18, Math.sin(lt * 1.2) * 0.04);
  phone.scale.setScalar(1.45);
  hero.arms[1].rotation.set(-1.4, 0, -0.3); hero.head.rotation.x = 0.1;
  setCam([0, 1.5, 3.1], [0, 1.45, 0.5], 50);
  iconCheck.visible = lt > d * 0.62; iconCheck.position.set(0.5, 2.0, 1.1);
  iconCheck.scale.setScalar(0.5 * clamp01((lt - d * 0.62) * 4));
});
// 6: knock three by three
sceneDefs.push((lt, d) => {
  useInterior(); hero.g.position.set(-0.25, 0, -0.55); hero.g.rotation.y = Math.PI; hero.blink(blinkAt(lt));
  const times = [0.5, 0.95, 1.4, 2.6, 3.05, 3.5];
  let sw = 0;
  times.forEach((t0, i) => { const a = lt - t0; if (a > -0.08 && a < 0.14) sw = Math.max(sw, 1 - Math.abs(a - 0.03) / 0.11); ringFx(i, a, -0.25, 1.35, -1.12, 1.5); });
  hero.arms[1].rotation.set(-1.45 - sw * 0.1, 0, 0.35); hero.arms[0].rotation.set(-0.1, 0, -0.1);
  hero.arms[1].position.z = sw * 0.12;
  cabin.doorL.position.x = -0.54 + sw * 0.006; cabin.doorR.position.x = 0.04 + sw * 0.006;
  setCam([0.5, 1.7, 1.9], [-0.25, 1.35, -1.1], 52);
});
// 7: cables and safety brake
sceneDefs.push((lt, d) => {
  shaft.visible = true; scene.background = new THREE.Color(0x1d2b45);
  const snap = 2.8, fall = 5.6;
  let y = 0, shake = 0;
  if (lt > fall) { const a = clamp01((lt - fall) / 0.9); y = -a * 2.2; if (lt > fall + 0.9) { const b = lt - fall - 0.9; y = -2.2 - Math.sin(Math.min(b, 0.6) * Math.PI / 0.6) * 0.0 + Math.exp(-b * 6) * Math.sin(b * 30) * 0.06; shake = Math.exp(-b * 4); } }
  carGroup.position.y = y;
  cables.forEach((c, i) => {
    c.position.y = 15 + 1.5 + (i === 0 && lt > snap ? 0 : 0);
    if (i === 0 && lt > snap) { const a = lt - snap; c.material.color.set(0xff4040); c.scale.y = Math.max(0.02, 1 - a * 0.9); c.position.y = 16.5 - a * a * 6; c.rotation.z = Math.min(0.6, a * 0.8); c.visible = a < 1.6; }
    else { c.material.color.set(i > 0 && lt > snap ? 0x7fe39a : 0xaab6c5); c.rotation.z = 0; c.visible = true; c.scale.y = 1; }
    if (y !== 0 || true) c.position.y = (i === 0 && lt > snap) ? c.position.y : 16.5 + (lt > fall ? 0 : 0);
  });
  brakes.forEach((b) => {
    const eng = lt > fall + 0.5 ? clamp01((lt - fall - 0.5) / 0.25) : 0;
    b.position.set(b.userData.s * lerp(1.6, 1.32, eng), y - 1.0 + (lt > fall + 0.9 ? 0 : 0), -0.6);
    b.position.y = y - 1.0;
  });
  sparks.forEach((s, i) => {
    const a = lt - (fall + 0.55); if (a < 0 || a > 0.7) { s.visible = false; return; }
    s.visible = true; const side = i % 2 ? 1 : -1;
    s.position.set(side * 1.5 + side * a * (0.6 + (i % 4) * 0.3), y - 0.9 - a * (1.4 + (i % 3)) + 0.4, -0.3 + (i % 3) * 0.1);
  });
  shaftHero.mood(lt < fall ? 'worry' : lt > fall + 1.2 ? 'smile' : 'worry'); shaftHero.blink(blinkAt(lt));
  shaftHero.arms.forEach((a, i) => (a.rotation.z = (i ? -1 : 1) * (lt < fall + 1.2 ? 0.7 : 0.1)));
  const sh = shake * 0.08;
  setCam([Math.sin(lt * 40) * sh, 0.6 + y * 0.35, 7.2], [0, 0.4 + y * 0.35, 0], 50);
  hero.g.visible = false;
});
// 8: calm ending — door opens
sceneDefs.push((lt, d) => {
  useInterior(); hero.g.position.set(-0.25, 0, 0.05); hero.mood('smile'); hero.blink(blinkAt(lt));
  const open = ease(clamp01((lt - 1.3) / 1.6));
  cabin.doorL.position.x = -0.54 - open * 0.5; cabin.doorR.position.x = 0.04 + open * 0.5;
  cabin.backdrop.material.color.set(open > 0.02 ? 0xfff0b8 : 0x1d2a36);
  cabin.backdrop.material.emissive = new THREE.Color(0xffe58a); cabin.backdrop.material.emissiveIntensity = open * 1.2;
  hero.arms[1].rotation.set(-0.5, 0, -0.5); hero.arms[0].rotation.set(0, 0, 0.15);
  hero.g.position.y = Math.abs(Math.sin(lt * 3)) * 0.015; hero.head.rotation.z = Math.sin(lt * 1.5) * 0.06;
  const a = lt / d;
  setCam([lerp(-1.1, 0.9, ease(a)), 1.5, lerp(3.0, 2.6, a)], [-0.2, 1.3, -0.7], 52);
  iconCheck.visible = lt > 0.5; iconCheck.position.set(0.55, 2.3, 0.2); iconCheck.scale.setScalar(0.5 * clamp01((lt - 0.5) * 3));
});

// ---------- timeline + subtitles ----------
const TL = await (await fetch('/timeline.json')).json();
const lines = TL.lines;
lines.forEach((l, i) => { l.end = i + 1 < lines.length ? lines[i + 1].start : TL.total; });
function buildWords(line) {
  const ws = line.text.split(/\s+/);
  const weights = ws.map((w) => w.replace(/[^\p{L}\p{N}]/g, '').length + 1.5 + (/[,.;:?!]$/.test(w) ? 2.5 : 0));
  const tot = weights.reduce((a, b) => a + b, 0);
  let acc = 0; const out = [];
  ws.forEach((w, i) => { out.push({ w, s: line.start + (acc / tot) * line.dur }); acc += weights[i]; });
  // chunks
  const chunks = []; let cur = [];
  out.forEach((o) => {
    cur.push(o);
    const len = cur.map((c) => c.w).join(' ').length;
    if (cur.length >= 3 || /[,.;:?!]$/.test(o.w) || len > 17) { chunks.push(cur); cur = []; }
  });
  if (cur.length) chunks.push(cur);
  return chunks;
}
lines.forEach((l) => (l.chunks = buildWords(l)));

function drawSubs(t) {
  let chunk = null;
  for (const l of lines) for (const c of l.chunks) if (t >= c[0].s - 0.02) chunk = c;
  if (!chunk) return;
  const shown = chunk.filter((c) => t >= c.s - 0.02);
  const cur = shown.length - 1;
  ctx.font = '800 64px Inter, sans-serif'; ctx.textBaseline = 'alphabetic';
  const gap = 16;
  const widths = shown.map((s) => ctx.measureText(s.w).width);
  const full = chunk.map((s) => ctx.measureText(s.w).width);
  const total = full.reduce((a, b) => a + b, 0) + gap * (chunk.length - 1);
  let x = (W - total) / 2; const y = 205;
  ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 3;
  shown.forEach((s, i) => {
    const age = t - s.s; const pop = i === cur ? 1 + 0.12 * Math.max(0, 1 - age * 7) : 1;
    ctx.save(); ctx.translate(x + widths[i] / 2, y - 20); ctx.scale(pop, pop);
    ctx.fillStyle = i === cur ? '#ffffff' : 'rgba(255,255,255,0.42)'; ctx.textAlign = 'center';
    ctx.fillText(s.w, 0, 20); ctx.restore();
    x += widths[i] + gap;
  });
  ctx.shadowColor = 'transparent';
}

window.frame = (t) => {
  let idx = lines.findIndex((l) => t >= l.start && t < l.end); if (idx < 0) idx = lines.length - 1;
  hideAll();
  const l = lines[idx]; const lt = t - l.start, dd = l.end - l.start;
  sceneDefs[idx](lt, dd);
  cam.fov = curCam.fov; cam.updateProjectionMatrix();
  cam.position.set(...curCam.p); cam.lookAt(...curCam.t);
  renderer.render(scene, cam);
  ctx.clearRect(0, 0, W, H); ctx.drawImage(glc, 0, 0);
  // fade in/out
  drawSubs(t);
  return oc.toDataURL('image/jpeg', 0.92);
};
window.__ready = true;
