import * as THREE from './node_modules/three/build/three.module.js';
import * as L from './lib.js';
const { box, cyl, cone, ico, at, add, person, pop, ease, clamp01 } = L;

const W = 1080, H = 1920;
const T = await (await fetch('/timing.json')).json();
const lines = T.lines, words = T.words;
// tiempo de inicio de una palabra (línea i, primera palabra que empieza con pref)
function w(i, pref) {
  const ws = words.filter(x => x.line === i);
  if (!pref) return ws[0].s;
  const f = ws.find(x => x.w.toLowerCase().replace(/[¿?¡!.,:]/g, '').startsWith(pref.toLowerCase()));
  if (!f) throw new Error('palabra no encontrada: ' + i + ' ' + pref);
  return f.s;
}
const ls = (i) => lines[i].s, le = (i) => lines[i].e;

const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
renderer.setSize(W, H, false); renderer.setPixelRatio(1);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(42, W / H, 0.1, 600);
const hemi = new THREE.HemisphereLight('#ffe9d6', '#7a4a6a', 1.3); scene.add(hemi);
const sun = new THREE.DirectionalLight('#fff1dc', 2.2); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02;
Object.assign(sun.shadow.camera, { left: -22, right: 22, top: 22, bottom: -22, near: 1, far: 120 });
scene.add(sun, sun.target);
const warm = new THREE.PointLight('#ffb870', 0, 30, 1.5); scene.add(warm);

// ---------------- SETS ----------------
const sets = {};
function mkSet(name, idx, cfg) { const g = new THREE.Group(); g.position.x = idx * 300; scene.add(g); sets[name] = { g, ox: idx * 300, ...cfg }; return sets[name]; }
const SKY = {
  dusk: L.sky('#2B2260', '#C2557A', '#F6A15A'),
  night: L.sky('#0B0F2E', '#232058', '#4A2E6A'),
  interior: L.sky('#3a2850', '#3a2850', '#3a2850'),
  sunset: L.sky('#5A3E8C', '#E46A6A', '#FFC07A'),
  day: L.sky('#6FB7E8', '#A9D6F0', '#FCE3B0'),
  palace: L.sky('#1a0f22', '#2a1430', '#2a1430'),
};

// ---- 1. Comedor ----
const D = mkSet('dining', 0, { sky: 'interior', hemi: 1.15, sun: 1.6, sunPos: [6, 14, 10], warm: 14, warmPos: [0, 5, 1.5] });
{
  const g = D.g;
  add(g, at(box(22, 0.2, 16, '#D9774B'), 0, -0.1, 0));
  for (let i = 0; i < 10; i++) add(g, at(box(0.06, 0.205, 16, '#C4643C'), -10 + i * 2.2, -0.09, 0));
  add(g, at(box(22, 9, 0.3, '#E8668C'), 0, 4.5, -6));
  add(g, at(box(22, 1.2, 0.32, '#F3C26B'), 0, 0.6, -5.98));
  add(g, at(box(0.3, 9, 16, '#F09A54'), -9, 4.5, 0));
  add(g, at(box(0.3, 9, 16, '#9A5BC4'), 9, 4.5, 0));
  const win = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 2.6), new THREE.MeshBasicMaterial({ map: SKY.night }));
  add(g, at(win, -4.5, 4.2, -5.83)); add(g, at(box(2.7, 0.2, 0.3, '#fff3dd'), -4.5, 2.85, -5.8));
  add(g, at(box(1.6, 2.2, 0.2, '#6E4630'), 4.8, 1.1, -5.85));
  for (const z of [-3.5, -1.2, 1.1]) { add(g, L.papelPicado(17, 13, 6.4, z)); add(g, L.lights(17, 24, 6.0, z + 0.3)); }
  const tb = add(g, L.table(4.2, 2.4)); D.table = tb;
  const r = L.rosca(1.05); r.position.set(0, 1.09, 0); add(g, r); D.rosca = r;
  const bb = L.baby(1.4); bb.position.set(0.2, 1.35, 1.05); add(g, bb); D.baby = bb; bb.visible = false;
  // tazas de chocolate
  for (const [x, z] of [[-1.6, 0.7], [1.6, 0.7], [-1.6, -0.7], [1.6, -0.7]]) { add(g, at(L.cyl(0.14, 0.12, 0.26, 8, '#F2EDE4'), x, 1.22, z)); add(g, at(L.cyl(0.12, 0.12, 0.02, 8, '#6B3A22'), x, 1.35, z)); }
  // familia
  D.dad = person({ shirt: '#D8343A', pants: '#2E4C8C', hair: '#2a1a12', mustache: true });
  D.mom = person({ shirt: '#8A4FC4', skirt: '#6a3aa0', pants: '#6a3aa0', hair: '#3a2014', long: true, skin: '#D9A178' });
  D.kid = person({ shirt: '#2FA3E0', pants: '#3a3a5a', hair: '#1f140e', skin: '#E2AE84' });
  D.abuela = person({ shirt: '#3DA07A', skirt: '#2c6f56', hair: '#cfcfcf', bun: true, skin: '#DDA77F' });
  D.kid.g.scale.setScalar(0.78); D.abuela.g.scale.setScalar(0.92);
  const place = (p, x, z, ry) => { p.g.position.set(x, 0, z); p.g.rotation.y = ry; add(g, p.g); };
  place(D.dad, 0.9, -2.1, 0); place(D.mom, -2.9, 0.2, Math.PI / 2); place(D.kid, 2.9, 0.4, -Math.PI / 2); place(D.abuela, -1.3, -2.1, 0);
  // tamales y atole (aparecen después)
  D.tamales = new THREE.Group(); add(g, D.tamales); D.tamales.position.set(1.55, 1.1, -0.55);
  for (let i = 0; i < 9; i++) { const t = L.tamal(); t.position.set((i % 3) * 0.34 - 0.34, 0.15 + Math.floor(i / 3) * 0.24, (i % 2) * 0.08); t.rotation.y = 0.3 * (i % 3); D.tamales.add(t); }
  D.tamales.userData.items = [...D.tamales.children];
  D.cal = new THREE.Group(); add(g, D.cal); D.cal.position.set(-1.9, 3.6, 0.6);
  const calTex = L.canvasTex(256, 300, (c) => { c.fillStyle = '#fff'; c.fillRect(0, 0, 256, 300); c.fillStyle = '#D7263D'; c.fillRect(0, 0, 256, 80); c.fillStyle = '#fff'; c.font = 'bold 54px Oswald'; c.textAlign = 'center'; c.fillText('FEBRERO', 128, 60); c.fillStyle = '#2a1a22'; c.font = 'bold 190px Oswald'; c.fillText('2', 128, 270); });
  const calM = new THREE.MeshStandardMaterial({ color: '#fff', roughness: 0.9 });
  const calB = new THREE.Mesh(new THREE.BoxGeometry(1.3, 1.5, 0.12), [calM, calM, calM, calM, new THREE.MeshStandardMaterial({ map: calTex, roughness: 0.9 }), calM]);
  calB.castShadow = true; D.cal.add(calB);
  D.crownGhost = L.crown('#F2C230', '#2FA3E0'); D.crownGhost.position.set(0, 2.1, 0); D.crownGhost.scale.setScalar(0); add(g, D.crownGhost);
}

// ---- 2. Pueblo (atardecer / noche) ----
const P = mkSet('town', 1, { sky: 'dusk', hemi: 1.2, sun: 2.0, sunPos: [-18, 16, 10] });
{
  const g = P.g; L.seed;
  add(g, at(box(140, 0.2, 140, '#B85C54'), 0, -0.1, 0));
  add(g, at(box(5, 0.22, 140, '#8E5A7A'), 0, -0.09, 0)); add(g, at(box(140, 0.22, 5, '#8E5A7A'), 0, -0.09, 0));
  const walls = ['#F28AA6', '#F5A35C', '#F2D06B', '#7FC6D9', '#B48AE0', '#F06A6A', '#FFFFFF', '#E8C49A'];
  for (let ix = -6; ix <= 6; ix++) for (let iz = -6; iz <= 6; iz++) {
    if (Math.abs(ix) < 1 || Math.abs(iz) < 1) continue;
    if (Math.abs(ix) <= 2 && Math.abs(iz) <= 2 && L.rnd() < 0.15) continue;
    const ww = 3 + L.rnd() * 2.2, hh = 2.4 + L.rnd() * 2.6, dd = 3 + L.rnd() * 2;
    const h = L.house(ww, hh, dd, L.pick(walls)); h.position.set(ix * 6.2 + (L.rnd() - 0.5), 0, iz * 6.2 + (L.rnd() - 0.5)); h.rotation.y = Math.floor(L.rnd() * 4) * Math.PI / 2; add(g, h);
  }
  // iglesia del fondo con cúpulas a rayas
  const ch = new THREE.Group(); ch.position.set(0, 0, -34); add(g, ch);
  add(ch, at(box(9, 7, 7, '#F2C9A0'), 0, 3.5, 0));
  for (const x of [-3.8, 3.8]) { add(ch, at(box(2.4, 11, 2.4, '#F2C9A0'), x, 5.5, 3)); add(ch, at(L.dome(1.2, '#2F5FB3', '#F2C230'), x, 11, 3)); add(ch, at(box(0.15, 1, 0.15, '#fff'), x, 12.5, 3)); }
  add(ch, at(L.dome(3, '#2F5FB3', '#F2C230'), 0, 7, -0.5));
  for (const z of [-2, 2]) { add(g, L.papelPicado(10, 10, 5.4, z)); add(g, L.lights(10, 16, 5.1, z + 0.2)); }
  // Reyes Magos en la calle
  P.kings = [
    person({ robe: '#D8343A', shirt: '#D8343A', cape: '#F2C230', hat: 'crown', beard: '#e8e8e8', skin: '#EAB892' }),
    person({ robe: '#3DA07A', shirt: '#3DA07A', cape: '#8A4FC4', hat: 'crown', beard: '#6a3a1a', skin: '#E2A97E' }),
    person({ robe: '#2F5FB3', shirt: '#2F5FB3', cape: '#F28A2E', hat: 'crown', skin: '#8A5536' }),
  ];
  P.kings.forEach((k, i) => { k.g.position.set(-1.6 + i * 1.6, 0, 6); add(g, k.g); });
  // objetos gigantes del gancho
  P.tem = L.temple(5, 0.55); P.tem.position.set(-7, 4.8, -6); add(g, P.tem);
  P.hab = L.haba(3.2); P.hab.position.set(0, 7.5, -10); add(g, P.hab);
  P.cr = new THREE.Group(); P.cr.position.set(7.5, 5.5, -6); add(g, P.cr);
  add(P.cr, at(box(2.2, 0.5, 2.2, '#8C1C2E'), 0, 0, 0)); const c = L.crown('#9C7A2A', '#C0182A'); c.scale.setScalar(1.6); c.position.y = 0.25; add(P.cr, c);
  // fuegos artificiales 3D (esferas de chispas)
  P.fw = [];
  const fwc = ['#FFD34D', '#FF5C8A', '#5CE1FF', '#A2FF5C', '#FFFFFF'];
  for (let k = 0; k < 6; k++) {
    const grp = new THREE.Group(); const m = new THREE.MeshBasicMaterial({ color: fwc[k % 5], transparent: true });
    for (let i = 0; i < 40; i++) { const s = new THREE.Mesh(new THREE.IcosahedronGeometry(0.18, 0), m); const th = L.rnd() * Math.PI * 2, ph = Math.acos(2 * L.rnd() - 1); s.userData.d = new THREE.Vector3(Math.sin(ph) * Math.cos(th), Math.cos(ph), Math.sin(ph) * Math.sin(th)); grp.add(s); }
    grp.position.set((k - 2.5) * 6, 14 + (k % 3) * 3, -12 - (k % 2) * 8); grp.visible = false; add(g, grp); P.fw.push({ grp, m });
  }
}

// ---- 3. Roma ----
const R = mkSet('rome', 2, { sky: 'sunset', hemi: 1.25, sun: 2.3, sunPos: [10, 14, 12] });
{
  const g = R.g;
  add(g, at(box(80, 0.2, 80, '#E3CFA8'), 0, -0.1, 0));
  for (let i = -6; i <= 6; i++) add(g, at(box(0.05, 0.21, 80, '#CDB58C'), i * 3, -0.09, 0));
  const tp = L.temple(7, 1.0); tp.position.set(0, 0, -11); add(g, tp);
  for (const x of [-12, 12]) { const t2 = L.temple(4, 0.7); t2.position.set(x, 0, -9); t2.rotation.y = -Math.sign(x) * 0.6; add(g, t2); }
  for (const x of [-16, -10, 10, 16]) { add(g, at(cyl(0.9, 1.2, 4, 7, '#3C7A3A'), x, 2, -16)); add(g, at(cone(0.4, 5, 6, '#2E5E2E'), x * 1.2, 2.5, -20)); }
  const tb = L.table(6, 2.2, '#8C2E4A'); add(g, tb);
  for (let i = 0; i < 6; i++) { add(g, at(ico(0.22, 0, '#6B2E8C'), -2.4 + i * 0.95, 1.3, 0.5)); add(g, at(cyl(0.12, 0.08, 0.32, 6, '#C99A3A', { metalness: 0.4 }), -2.0 + i * 0.9, 1.25, -0.6)); }
  R.cake = new THREE.Group(); R.cake.position.set(0, 1.09, 0); add(g, R.cake);
  add(R.cake, at(cyl(0.7, 0.75, 0.5, 10, '#D9A35A'), 0, 0.25, 0), at(cyl(0.72, 0.72, 0.08, 10, '#F6E7C8'), 0, 0.52, 0));
  R.hab = L.haba(0.45); R.hab.position.set(0, 0.7, 0); R.cake.add(R.hab);
  R.amo = person({ shirt: '#F4F1EA', robe: '#F4F1EA', sash: '#7A2A8C', hair: '#2a1a12', hat: 'laurel' });
  R.amo2 = person({ shirt: '#F4F1EA', robe: '#F4F1EA', sash: '#C0303A', hair: '#5a3a1a', long: true, skin: '#EAC09A' });
  R.esc = person({ shirt: '#8A6A48', robe: '#7A5A3A', hair: '#1f140e', skin: '#C88B5E' });
  R.esc2 = person({ shirt: '#9A7A58', robe: '#86684A', hair: '#2a1a12', skin: '#B97E54' });
  R.flip = person({ shirt: '#F4F1EA', robe: '#F4F1EA', sash: '#2F8FE0', hair: '#3a2014' });
  [[R.amo, -1.4, 1.8, Math.PI], [R.esc, 0.0, 1.8, Math.PI], [R.amo2, 1.4, 1.8, Math.PI], [R.esc2, -0.8, -1.8, 0], [R.flip, 1.2, -1.8, 0]].forEach(([p, x, z, ry]) => { p.g.position.set(x, 0, z); p.g.rotation.y = ry; add(g, p.g); });
  R.laurel = L.crown('#F2C230', '#E0283C'); R.laurel.scale.setScalar(0.42); add(g, R.laurel);
  R.crowd = [];
  for (let i = 0; i < 8; i++) { const p = person({ shirt: L.pick(['#F4F1EA', '#C99A6A', '#E07A5A', '#7FA0C4']), robe: L.pick(['#F4F1EA', '#B98A5A', '#D0C4A8']), hair: '#2a1a12', skin: L.pick(['#E9B48A', '#C88B5E', '#D9A178']) }); p.g.position.set(-8 + i * 2.3, 0, -4.5 - (i % 2) * 1.5); p.g.rotation.y = (L.rnd() - 0.5) * 0.8; add(g, p.g); R.crowd.push(p); }
}

// ---- 4. Iglesia medieval / Día de Reyes ----
const C = mkSet('church', 3, { sky: 'dusk', hemi: 1.2, sun: 2.0, sunPos: [12, 15, 10] });
{
  const g = C.g;
  add(g, at(box(80, 0.2, 80, '#9C8A7A'), 0, -0.1, 0));
  for (let i = -8; i <= 8; i++) for (let j = -8; j <= 8; j++) if ((i + j) % 2 === 0) add(g, at(box(1.9, 0.21, 1.9, '#8E7C6C'), i * 2, -0.09, j * 2));
  const ch = new THREE.Group(); ch.position.set(0, 0, -9); add(g, ch);
  add(ch, at(box(8, 8, 8, '#D8C7A8'), 0, 4, 0));
  const sh = new THREE.Shape(); sh.moveTo(-4.3, 0); sh.lineTo(4.3, 0); sh.lineTo(0, 3.2); sh.lineTo(-4.3, 0);
  const roof = L.mesh(new THREE.ExtrudeGeometry(sh, { depth: 8.4, bevelEnabled: false }), '#8A3A2E'); roof.position.set(0, 8, -4.2); add(ch, roof);
  add(ch, at(box(3, 14, 3, '#CDBB9A'), 5.6, 7, 2.5)); add(ch, at(cone(2.3, 4, 4, '#8A3A2E'), 5.6, 16, 2.5)).rotation.y = Math.PI / 4;
  add(ch, at(box(0.2, 1.6, 0.2, '#F2C230'), 5.6, 18.6, 2.5), at(box(0.9, 0.2, 0.2, '#F2C230'), 5.6, 18.9, 2.5));
  add(ch, at(box(2.4, 3.6, 0.2, '#5a3a24'), 0, 1.8, 4.05));
  const rose = L.mesh(new THREE.CircleGeometry(1.1, 10), L.mat('#5CC8FF', { emissive: '#3A7FD0', emissiveIntensity: 0.6 })); add(ch, at(rose, 0, 5.6, 4.06));
  C.star = ico(0.8, 0, '#FFE680', { emissive: '#FFD34D', emissiveIntensity: 1.2 }); C.star.position.set(-4, 13, -6); add(g, C.star);
  C.kings = [
    person({ robe: '#D8343A', shirt: '#D8343A', cape: '#F2C230', hat: 'crown', beard: '#e8e8e8', skin: '#EAB892' }),
    person({ robe: '#3DA07A', shirt: '#3DA07A', cape: '#8A4FC4', hat: 'crown', beard: '#6a3a1a', skin: '#E2A97E' }),
    person({ robe: '#2F5FB3', shirt: '#2F5FB3', cape: '#F28A2E', hat: 'crown', skin: '#8A5536' }),
  ];
  C.kings.forEach((k) => add(g, k.g));
  for (let i = 0; i < 4; i++) add(g, at(L.house(4, 4 + i % 2, 4, ['#E8D4B0', '#D4B890', '#EED9BC'][i % 3], '#8A3A2E'), -14 + i * 9.5 * (i < 2 ? 0.6 : 1.4), 0, -2 - (i % 2) * 6));
}

// ---- 5. Europa: Francia y España ----
const E = mkSet('europe', 4, { sky: 'day', hemi: 1.3, sun: 2.4, sunPos: [8, 16, 12] });
{
  const g = E.g;
  add(g, at(box(80, 0.2, 80, '#8CC45A'), 0, -0.1, 0));
  add(g, at(box(3, 0.22, 80, '#D9C9A0'), 0, -0.09, 0));
  const shop = (x, wall, awn, roof, fl) => {
    const s = new THREE.Group(); s.position.set(x, 0, -3); add(g, s);
    add(s, at(box(6, 5, 4, wall), 0, 2.5, 0), at(box(6.4, 0.4, 4.4, roof), 0, 5.2, 0));
    for (let i = 0; i < 6; i++) add(s, at(box(1.0, 0.12, 1.3, i % 2 ? '#fff' : awn), -2.5 + i, 3.4, 2.6)).rotation.x = 0.35;
    add(s, at(box(3.6, 1.6, 0.1, '#BFE3F2', { emissive: '#FFE7B0', emissiveIntensity: 0.25 }), 0, 1.8, 2.02));
    const f = L.flag(fl, 3.2); f.position.set(2.6, 5.4, 1.2); add(s, f); return f;
  };
  E.flagFR = shop(-7, '#F4EAD8', '#2B4BA0', '#4A5A7A', 'fr');
  E.flagES = shop(7, '#F2C98A', '#C8102E', '#B8552E', 'es');
  E.galette = new THREE.Group(); E.galette.position.set(-7, 0, 1.6); add(g, E.galette);
  add(E.galette, at(cyl(0.8, 0.9, 1.1, 8, '#E9E2D2'), 0, 0.55, 0), at(cyl(1.0, 1.0, 0.22, 16, '#E0A24A'), 0, 1.22, 0));
  for (let i = 0; i < 6; i++) { const l = box(0.04, 0.02, 1.9, '#B8742E'); l.rotation.y = i * Math.PI / 6; l.position.y = 1.34; E.galette.add(l); }
  const gc = L.crown('#F2C230', '#2FA3E0'); gc.scale.setScalar(0.45); gc.position.y = 1.34; E.galette.add(gc);
  E.roscon = new THREE.Group(); E.roscon.position.set(7, 0, 1.6); add(g, E.roscon);
  add(E.roscon, at(cyl(0.8, 0.9, 1.1, 8, '#E9E2D2'), 0, 0.55, 0)); const rr = L.rosca(0.8); rr.position.y = 1.1; E.roscon.add(rr);
  E.habaFR = L.haba(0.35); E.habaFR.position.set(-7, 2.4, 1.6); add(g, E.habaFR);
  E.habaES = L.haba(0.35); E.habaES.position.set(7, 2.4, 1.6); add(g, E.habaES);
  for (const x of [-18, -14, 14, 18]) { add(g, at(cyl(0.2, 0.25, 1.5, 6, '#7A4A2A'), x, 0.75, -6)); add(g, at(ico(1.4, 0, '#4F9A3A'), x, 2.4, -6)); }
}

// ---- 6. Océano / galeón ----
const O = mkSet('ocean', 5, { sky: 'sunset', hemi: 1.3, sun: 2.2, sunPos: [-10, 10, -14] });
{
  const g = O.g;
  const wg = new THREE.PlaneGeometry(160, 160, 60, 60); wg.rotateX(-Math.PI / 2);
  O.water = L.mesh(wg, '#2E8FC4', { roughness: 0.4 }); O.water.castShadow = false; add(g, O.water);
  O.wbase = Float32Array.from(wg.attributes.position.array);
  const ship = new THREE.Group(); add(g, ship); O.ship = ship;
  const hs = new THREE.Shape(); hs.moveTo(-3.4, 1.4); hs.lineTo(3.8, 1.4); hs.lineTo(2.8, 0); hs.lineTo(-2.6, 0); hs.lineTo(-3.4, 1.4);
  const hull = L.mesh(new THREE.ExtrudeGeometry(hs, { depth: 2.2, bevelEnabled: false }), '#7A4A2A'); hull.position.z = -1.1; ship.add(hull);
  add(ship, at(box(1.6, 1.2, 2.2, '#8A5A34'), -2.6, 2.0, 0), at(box(7.0, 0.12, 2.3, '#B8834E'), 0, 1.42, 0), at(box(7.2, 0.18, 2.36, '#F2C230'), 0.1, 1.1, 0));
  O.sails = [];
  for (const [x, h] of [[-1.4, 5], [0.8, 6], [2.8, 4.4]]) {
    add(ship, at(cyl(0.08, 0.1, h, 6, '#5a3a24'), x, 1.4 + h / 2, 0));
    for (const [y, sw] of [[1.4 + h * 0.45, 2.2], [1.4 + h * 0.8, 1.6]]) { const s = box(0.08, h * 0.3, sw, '#F6EFE0'); s.position.set(x + 0.12, y, 0); ship.add(s); O.sails.push(s); }
  }
  const fl = L.flag('burgundy', 1.2); fl.position.set(0.8, 7.2, 0); fl.rotation.y = Math.PI / 2; ship.add(fl); O.flag = fl;
  O.sunDisk = new THREE.Mesh(new THREE.CircleGeometry(6, 20), new THREE.MeshBasicMaterial({ color: '#FFD98A' })); O.sunDisk.position.set(-30, 6, -70); add(g, O.sunDisk);
  O.land = new THREE.Group(); O.land.position.set(30, 0, -40); add(g, O.land);
  for (let i = 0; i < 6; i++) add(O.land, at(cone(4 + L.rnd() * 3, 5 + L.rnd() * 6, 5, '#5E9E3A'), i * 5 - 10, 2, -i * 2));
  add(O.land, at(box(40, 1.2, 12, '#E8C07A'), 0, 0.3, 6));
}

// ---- 7. Noche: José y María ----
const N = mkSet('night', 6, { sky: 'night', hemi: 0.75, sun: 1.1, sunPos: [-8, 12, 8], sunColor: '#9fb4ff' });
{
  const g = N.g;
  add(g, at(box(120, 0.2, 120, '#5A4A6A'), 0, -0.1, 0));
  for (let i = 0; i < 14; i++) add(g, at(cone(3 + L.rnd() * 4, 3 + L.rnd() * 4, 5, '#3E3456'), -40 + i * 6.5, 1.5, -30 - L.rnd() * 10));
  for (let i = 0; i < 5; i++) add(g, at(L.house(3.2, 3, 3.2, '#B8A890', '#7a6a5a'), -14 + i * 4, 0, -12));
  N.star = ico(1.0, 0, '#FFF2B0', { emissive: '#FFE680', emissiveIntensity: 1.6 }); N.star.position.set(4, 15, -22); add(g, N.star);
  N.jose = person({ robe: '#8A5A34', shirt: '#8A5A34', hair: '#3a2014', beard: '#3a2014', veil: '#C9A27A' });
  N.maria = person({ robe: '#2F5FB3', shirt: '#2F5FB3', veil: '#DDE8F8', skin: '#E8B892' });
  N.burro = new THREE.Group();
  add(N.burro, at(box(1.8, 0.9, 0.8, '#8E8E96'), 0, 1.3, 0), at(box(0.6, 0.6, 0.55, '#8E8E96'), 1.1, 1.9, 0), at(box(0.12, 0.5, 0.12, '#6E6E76'), 1.0, 2.4, 0.15), at(box(0.12, 0.5, 0.12, '#6E6E76'), 1.0, 2.4, -0.15));
  N.blegs = [];
  for (const [x, z] of [[-0.7, 0.28], [0.7, 0.28], [-0.7, -0.28], [0.7, -0.28]]) { const l = new THREE.Group(); l.position.set(x, 0.85, z); add(l, at(box(0.2, 0.85, 0.2, '#6E6E76'), 0, -0.42, 0)); N.burro.add(l); N.blegs.push(l); }
  N.bebe = L.baby(1.2); N.bebe.rotation.x = -0.3;
  [N.jose.g, N.maria.g, N.burro].forEach(o => add(g, o));
  N.maria.g.add(N.bebe); N.bebe.position.set(0, 1.18, 0.42);
}

// ---- 8. Palacio de Herodes ----
const HP = mkSet('palace', 7, { sky: 'palace', hemi: 0.6, sun: 1.2, sunPos: [4, 14, 10], sunColor: '#ffb0a0', warm: 26, warmPos: [0, 4, 2] });
{
  const g = HP.g;
  add(g, at(box(30, 0.2, 30, '#3A2440'), 0, -0.1, 0));
  add(g, at(box(2.4, 0.22, 20, '#9C1C2E'), 0, -0.08, 2));
  add(g, at(box(30, 12, 0.4, '#4A2A54'), 0, 6, -7));
  for (const x of [-8, -4, 4, 8]) { add(g, at(cyl(0.5, 0.6, 9, 8, '#7A5A8A'), x, 4.5, -4)); add(g, at(box(0.8, 1.2, 0.4, '#C0182A'), x, 7.6, -3.5)); }
  HP.torches = [];
  for (const x of [-6, 6]) { add(g, at(cyl(0.12, 0.12, 1.6, 6, '#4a2a1a'), x, 3, -6.6)); const f = cone(0.3, 0.8, 5, '#FF9A2E', { emissive: '#FF6A00', emissiveIntensity: 1.5 }); f.position.set(x, 4.2, -6.6); add(g, f); HP.torches.push(f); }
  add(g, at(box(3.2, 0.8, 2.4, '#B08A2E', { metalness: 0.4 }), 0, 0.4, -4.5), at(box(2.6, 3.8, 0.5, '#B08A2E', { metalness: 0.4 }), 0, 2.7, -5.5), at(box(2.4, 0.3, 2, '#9C1C2E'), 0, 1.6, -4.4));
  HP.herod = person({ robe: '#5A2A7A', shirt: '#5A2A7A', cape: '#C0182A', hat: 'darkcrown', beard: '#2a1a12', face: 'angry', skin: '#D9A178' });
  HP.herod.g.position.set(0, 0.85, -4.3); add(g, HP.herod.g);
  HP.soldiers = [];
  for (let i = 0; i < 6; i++) { const s = person({ shirt: '#9C2A2E', pants: '#5a3a24', hat: 'helmet', skin: '#D9A178', face: 'angry' }); const sp = cyl(0.04, 0.04, 3, 5, '#7a5a3a'); sp.position.set(0.15, -0.2, 0.1); s.armR.add(sp); add(sp, at(cone(0.12, 0.4, 4, '#cfcfcf', { metalness: 0.6 }), 0, 1.6, 0)); s.g.position.set((i % 2 ? 1 : -1) * 2.2, 0, -1 + Math.floor(i / 2) * 2.6); s.g.rotation.y = i % 2 ? -0.3 : 0.3; add(g, s.g); HP.soldiers.push(s); }
}

// ---- 9. Desierto / biznaga ----
const Q = mkSet('desert', 8, { sky: 'day', hemi: 1.3, sun: 2.5, sunPos: [10, 16, 10] });
{
  const g = Q.g;
  add(g, at(box(120, 0.2, 120, '#E8C07A'), 0, -0.1, 0));
  for (let i = 0; i < 10; i++) add(g, at(cone(5 + L.rnd() * 5, 6 + L.rnd() * 8, 5, ['#D9895A', '#C9744A', '#B86A4A'][i % 3]), -45 + i * 10, 3, -40 - L.rnd() * 10));
  const bg = new THREE.CylinderGeometry(1.25, 1.35, 2.2, 16, 3);
  const pa = bg.attributes.position;
  for (let i = 0; i < pa.count; i++) { const x = pa.getX(i), z = pa.getZ(i), y = pa.getY(i); const a = Math.atan2(z, x); const k = 1 + 0.08 * Math.cos(a * 16) - (y > 0.8 ? 0.25 : 0); pa.setX(i, x * k); pa.setZ(i, z * k); }
  bg.computeVertexNormals();
  Q.biz = new THREE.Group(); add(g, Q.biz); add(Q.biz, at(L.mesh(bg, '#4E9A5A'), 0, 1.1, 0));
  add(Q.biz, at(ico(0.9, 0, '#5EAA62'), 0, 2.15, 0));
  for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI * 2; add(Q.biz, at(cone(0.18, 0.45, 5, '#F27AA6'), Math.cos(a) * 0.45, 2.85, Math.sin(a) * 0.45)); }
  for (let i = 0; i < 40; i++) { const a = L.rnd() * Math.PI * 2, y = 0.4 + L.rnd() * 1.6; add(Q.biz, at(box(0.03, 0.03, 0.22, '#F5E6B0'), Math.cos(a) * 1.3, y, Math.sin(a) * 1.3)).rotation.y = -a; }
  for (const [x, z] of [[-9, -10], [10, -12], [-15, -18], [16, -6]]) { add(g, at(cyl(0.5, 0.55, 6, 8, '#3E8A4A'), x, 3, z)); add(g, at(cyl(0.3, 0.3, 2, 8, '#3E8A4A'), x + 1, 3.6, z)); add(g, at(cyl(0.3, 0.3, 2, 8, '#3E8A4A'), x - 1, 4.2, z)); }
  Q.acitron = new THREE.Group(); Q.acitron.position.set(-2.6, 0, 1.4); add(g, Q.acitron);
  for (let i = 0; i < 4; i++) add(Q.acitron, at(box(0.6, 0.35, 0.6, '#E8D88A', { emissive: '#B8A030', emissiveIntensity: 0.15 }), (i % 2) * 0.7, 0.18 + Math.floor(i / 2) * 0.36, (i % 2) * 0.1));
  Q.ring = L.mesh(new THREE.TorusGeometry(2.4, 0.12, 6, 40), L.mat('#3DDC84', { emissive: '#3DDC84', emissiveIntensity: 0.6 })); Q.ring.rotation.x = Math.PI / 2; Q.ring.position.y = 0.15; add(g, Q.ring);
  Q.ate = at(box(1.0, 0.6, 0.7, '#9C2A2A'), 2.8, 0.3, 1.6); add(g, Q.ate);
  Q.higo = ico(0.45, 1, '#6E3B5E'); Q.higo.scale.set(1, 1.25, 1); Q.higo.position.set(3.9, 0.55, 1.0); add(g, Q.higo);
}

// ---------------- PLANOS (cámara) ----------------
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const shots = [
  // gancho
  { t0: 0, set: 'dining', cam: { p0: V(0, 6.5, 10.5), p1: V(0, 3.4, 4.2), l0: V(0, 1.8, 0), l1: V(0, 1.2, 0) } },
  { t0: w(1, 'y') - 0.05, set: 'dining', cam: { p0: V(1.4, 2.9, 2.4), p1: V(1.1, 2.7, 1.5), l0: V(1.0, 2.2, -1.6), l1: V(1.0, 2.3, -1.6) } },
  { t0: ls(2) - 0.1, set: 'dining', cam: { orbit: true, c: V(0, 1.2, 0), r: 3.6, h: 2.6, a0: 0.7, a1: 1.5 } },
  { t0: ls(3) - 0.1, set: 'town', cam: { p0: V(0, 1.8, 13), p1: V(0, 2.4, 11), l0: V(0, 1.8, 6), l1: V(0, 2, 6) } },
  { t0: ls(4) - 0.1, set: 'town', cam: { p0: V(0, 6, 16), p1: V(0, 15, 22), l0: V(0, 3, 0), l1: V(0, 5, -6) } },
  { t0: ls(5) - 0.15, set: 'town', cam: { p0: V(0, 15, 22), p1: V(0, 9, 2), l0: V(0, 5, -6), l1: V(0, 7, -10) } },
  // Roma
  { t0: ls(6) - 0.15, set: 'rome', cam: { p0: V(0, 12, 22), p1: V(0, 5, 11), l0: V(0, 4, -6), l1: V(0, 1.8, 0) } },
  { t0: w(6, 'donde'), set: 'rome', cam: { p0: V(4.5, 3.2, -6.5), p1: V(3.8, 2.8, -5.6), l0: V(1.2, 1.6, -1.8), l1: V(1.2, 1.4, -1.8) } },
  { t0: ls(7) - 0.1, set: 'rome', cam: { p0: V(-2.5, 3.6, 7), p1: V(-1.0, 3.0, 5.6), l0: V(-0.6, 1.8, 1.4), l1: V(0, 1.6, 1.0) } },
  { t0: w(7, 'dentro'), set: 'rome', cam: { orbit: true, c: V(0, 1.4, 0), r: 2.8, h: 1.6, a0: 1.2, a1: 1.9 } },
  { t0: ls(8) - 0.1, set: 'rome', cam: { p0: V(0.8, 3.2, 6.0), p1: V(0.3, 3.0, 4.6), l0: V(0, 2.6, 1.8), l1: V(0, 2.7, 1.8) } },
  // Día de Reyes
  { t0: ls(9) - 0.15, set: 'church', cam: { p0: V(-8, 3, 16), p1: V(-2, 5, 12), l0: V(0, 5, -6), l1: V(0, 6, -9) } },
  // Francia / España
  { t0: ls(10) - 0.1, set: 'europe', cam: { p0: V(-7, 3.2, 8), p1: V(-6.2, 2.8, 6.8), l0: V(-7, 2.2, 0), l1: V(-7, 1.8, 0) } },
  { t0: w(10, 'y') - 0.05, set: 'europe', cam: { p0: V(-3, 4, 10), p1: V(7, 3, 7), l0: V(-2, 2, 0), l1: V(7, 1.8, 0) } },
  { t0: w(10, 'con'), set: 'europe', cam: { p0: V(7, 3.0, 5.5), p1: V(7, 2.6, 4.4), l0: V(7, 1.8, 1.6), l1: V(7, 1.6, 1.6) } },
  // Nueva España
  { t0: ls(11) - 0.15, set: 'ocean', cam: { p0: V(-14, 6, 16), p1: V(-6, 4, 12), l0: V(0, 3, 0), l1: V(4, 3, 0) } },
  { t0: w(11, 'y') - 0.05, set: 'dining', cam: { p0: V(0.8, 2.3, 3.4), p1: V(0.5, 2.0, 2.6), l0: V(0, 1.6, 0.6), l1: V(0, 1.6, 0.6) } },
  { t0: ls(12) - 0.1, set: 'dining', cam: { orbit: true, c: V(0, 1.2, 0), r: 3.0, h: 2.4, a0: -0.6, a1: 0.2 } },
  // Herodes
  { t0: ls(13) - 0.1, set: 'night', cam: { p0: V(-3, 2.6, 9), p1: V(1, 2.8, 8), l0: V(-1, 1.8, 0), l1: V(1.5, 1.8, 0) } },
  { t0: w(13, 'del') - 0.05, set: 'palace', cam: { p0: V(0, 3, 9), p1: V(0, 3.4, 4.6), l0: V(0, 2.6, -4), l1: V(0, 3, -4.3) } },
  { t0: w(13, 'mandó') - 0.05, set: 'palace', cam: { p0: V(-6, 2, 8), p1: V(-3, 1.6, 10), l0: V(0, 1.8, 1), l1: V(0, 1.6, 4) } },
  // Corona / joyas
  { t0: ls(14) - 0.15, set: 'dining', cam: { orbit: true, c: V(0, 1.4, 0), r: 2.6, h: 3.4, a0: 0.2, a1: 1.0 } },
  { t0: ls(15) - 0.1, set: 'dining', cam: { orbit: true, c: V(0, 1.2, 0), r: 2.2, h: 1.9, a0: 1.2, a1: 1.8 } },
  // Biznaga
  { t0: ls(16) - 0.15, set: 'desert', cam: { p0: V(-6, 4, 12), p1: V(-2, 2.6, 7.5), l0: V(0, 1.6, 0), l1: V(-0.6, 1.4, 0.4) } },
  { t0: w(16, 'pero'), set: 'desert', cam: { orbit: true, c: V(0, 1.2, 0), r: 6.5, h: 5.0, a0: 1.3, a1: 2.0 } },
  { t0: w(16, 'así'), set: 'desert', cam: { p0: V(4, 2.6, 7), p1: V(3.4, 2.0, 5.6), l0: V(3.2, 0.6, 1.2), l1: V(3.3, 0.6, 1.3) } },
  // Muñeco escondido
  { t0: ls(17) - 0.15, set: 'dining', cam: { p0: V(-1.6, 1.9, 2.4), p1: V(-0.6, 1.7, 2.6), l0: V(0.2, 1.3, 0.8), l1: V(0.2, 1.3, 0.9) } },
  // Candelaria
  { t0: ls(18) - 0.15, set: 'dining', cam: { p0: V(-0.6, 3.6, 4.2), p1: V(0.2, 3.2, 3.0), l0: V(0, 2.4, -1.2), l1: V(0.4, 2.3, -1.2) } },
  // Cierre
  { t0: ls(19) - 0.15, set: 'dining', cam: { p0: V(0, 4.5, 7.5), p1: V(0, 7.5, 9.5), l0: V(0, 1.5, 0), l1: V(0, 1.8, 0) } },
  { t0: w(19, 'acuérdate') - 0.05, set: 'town', night: true, cam: { p0: V(0, 6, 18), p1: V(0, 13, 26), l0: V(0, 6, -4), l1: V(0, 10, -10) } },
  { t0: ls(20) - 0.1, set: 'dining', cam: { orbit: true, c: V(0.2, 1.7, 1.05), r: 1.7, h: 0.5, a0: -0.4, a1: 0.4 } },
];
shots.forEach((s, i) => s.t1 = i < shots.length - 1 ? shots[i + 1].t0 : T.total);

// ---------------- OVERLAY: subtítulos, etiquetas, destellos ----------------
const PILL = { red: '#E0322F', orange: '#F07A1A', dark: 'rgba(40,28,48,0.88)', gold: '#B98A2A', purple: '#5B4AA8', green: '#2F8F4E', blue: '#2B57B0' };
const pills = [
  { t: w(0, '6'), e: w(0, 'parten'), txt: '6 DE ENERO', c: 'red' },
  { t: w(0, 'bebé'), e: le(0) + 0.2, txt: 'UN BEBÉ ESCONDIDO', c: 'dark' },
  { t: w(1, 'tiene'), e: le(1) + 0.15, txt: '¡PAGA LOS TAMALES!', c: 'orange' },
  { t: w(2, 'por'), e: le(2) + 0.15, txt: '¿POR QUÉ ESTÁ AHÍ?', c: 'red' },
  { t: w(3, 'no'), e: le(3) + 0.15, txt: 'NO EMPEZÓ CON LOS REYES MAGOS', c: 'dark', size: 44 },
  { t: w(4, 'fiesta'), e: le(5), txt: 'FIESTA ROMANA', c: 'red', pos: 'left', y: 0.70 },
  { t: w(4, 'haba'), e: le(5), txt: 'UN HABA', c: 'dark', pos: 'center', y: 0.77 },
  { t: w(4, 'rey'), e: le(5), txt: 'UN REY ASESINO', c: 'dark', pos: 'right', y: 0.84 },
  { t: w(6, 'saturnales'), e: w(6, 'donde'), txt: 'SATURNALES', c: 'red' },
  { t: w(6, 'cabeza'), e: le(6) + 0.2, txt: 'EL MUNDO AL REVÉS', c: 'purple' },
  { t: w(7, 'esclavos'), e: w(7, 'dentro'), txt: 'ESCLAVOS = AMOS', c: 'dark' },
  { t: w(7, 'haba'), e: le(7) + 0.2, txt: 'UN HABA ESCONDIDA', c: 'green' },
  { t: w(8, 'coronado'), e: le(8) + 0.2, txt: 'REY POR UN DÍA', c: 'gold' },
  { t: w(9, 'cristiana'), e: w(9, 'juntó'), txt: 'SE VOLVIÓ CRISTIANA', c: 'dark' },
  { t: w(9, 'día'), e: le(9) + 0.2, txt: 'DÍA DE REYES', c: 'red' },
  { t: w(10, 'galette'), e: w(10, 'y') + 0.1, txt: 'FRANCIA · GALETTE DES ROIS', c: 'blue', size: 46 },
  { t: w(10, 'roscón'), e: w(10, 'con'), txt: 'ESPAÑA · ROSCÓN', c: 'red' },
  { t: w(10, 'escondida'), e: le(10) + 0.2, txt: 'EL HABA SIGUE ADENTRO', c: 'green' },
  { t: w(11, 'nueva'), e: w(11, 'y'), txt: 'NUEVA ESPAÑA', c: 'gold' },
  { t: w(11, 'niño'), e: le(11) + 0.2, txt: 'HABA → NIÑO DIOS', c: 'red' },
  { t: ls(12), e: le(12) + 0.15, txt: '¿POR QUÉ ESCONDIDO?', c: 'red' },
  { t: w(13, 'josé'), e: w(13, 'del'), txt: 'JOSÉ Y MARÍA', c: 'blue' },
  { t: w(13, 'herodes'), e: w(13, 'mandó'), txt: 'REY HERODES', c: 'red' },
  { t: w(13, 'belén'), e: le(13) + 0.2, txt: 'BELÉN', c: 'dark' },
  { t: w(14, 'corona'), e: le(14) + 0.2, txt: 'CORONA', c: 'gold' },
  { t: w(15, 'joyas'), e: le(15) + 0.2, txt: 'JOYAS', c: 'purple' },
  { t: w(16, 'acitrón'), e: w(16, 'pero'), txt: 'ACITRÓN', c: 'orange' },
  { t: w(16, 'protegido'), e: w(16, 'así'), txt: 'ESPECIE PROTEGIDA', c: 'green' },
  { t: w(16, 'ate'), e: le(16) + 0.2, txt: 'ATE E HIGO', c: 'red' },
  { t: w(17, 'nadie'), e: le(17) + 0.2, txt: 'NADIE DEBÍA ENCONTRARLO', c: 'dark', size: 46 },
  { t: w(18, '2'), e: w(18, 'te'), txt: '2 DE FEBRERO · CANDELARIA', c: 'red', size: 46 },
  { t: w(18, 'tamales'), e: le(18) + 0.2, txt: '¡TE TOCAN LOS TAMALES!', c: 'orange' },
  { t: w(19, 'dos'), e: le(19) + 0.3, txt: '+2,000 AÑOS', c: 'gold' },
  { t: ls(20), e: T.total, txt: '¿CUÁNTAS VECES? COMENTA', c: 'red' },
];
// destellos radiales (como la referencia) y signos de pregunta
const bursts = [
  { t: w(0, 'bebé'), x: 0.5, y: 0.5 },
  { t: ls(5), x: 0.5, y: 0.42 }, { t: w(8, 'coronado'), x: 0.52, y: 0.4 }, { t: w(11, 'niño'), x: 0.5, y: 0.5 },
  { t: w(14, 'corona'), x: 0.5, y: 0.38 }, { t: w(15, 'joyas'), x: 0.35, y: 0.55 }, { t: w(15, 'joyas') + 0.2, x: 0.65, y: 0.5 },
  { t: w(19, 'dos'), x: 0.3, y: 0.3 }, { t: w(19, 'dos') + 0.35, x: 0.72, y: 0.25 }, { t: w(19, 'mil'), x: 0.5, y: 0.35 },
  { t: ls(20) + 0.2, x: 0.5, y: 0.5 }, { t: w(6, 'cabeza'), x: 0.6, y: 0.45 },
];
const qmarks = [
  ...[[0.25, 0.42], [0.72, 0.38], [0.36, 0.6], [0.66, 0.58], [0.5, 0.33]].map(([x, y], i) => ({ t: w(2, 'nadie') + i * 0.12, e: le(2) + 0.2, x, y })),
  ...[[0.28, 0.45], [0.7, 0.4], [0.5, 0.62]].map(([x, y], i) => ({ t: ls(12) + i * 0.12, e: le(12) + 0.2, x, y })),
];

// páginas de subtítulos
const pages = [];
{
  let cur = null;
  words.forEach((wd, i) => {
    if (!cur || cur.line !== wd.line || cur.w.length >= 5) { cur = { line: wd.line, w: [] }; pages.push(cur); }
    cur.w.push(wd);
    if (/[.,:?!]$/.test(wd.w) && cur.w.length >= 2) cur = null;
  });
  pages.forEach((p, i) => { p.s = p.w[0].s; const nx = pages[i + 1]; p.e = nx && nx.s - p.w[p.w.length - 1].e < 0.6 ? nx.s : p.w[p.w.length - 1].e + 0.35; });
}
const subEl = document.getElementById('sub'), pillEl = document.getElementById('pills');
const ov = document.getElementById('ov'), og = ov.getContext('2d');
let lastPage = null;
function drawOverlay(t) {
  // subtítulos
  const pg = pages.find(p => t >= p.s && t < p.e);
  if (pg !== lastPage) { subEl.innerHTML = pg ? pg.w.map(x => `<span>${x.w}</span>`).join(' ') : ''; lastPage = pg; }
  if (pg) [...subEl.children].forEach((sp, i) => {
    const wd = pg.w[i];
    if (t < wd.s) { sp.style.opacity = 0; return; }
    const k = clamp01((t - wd.s) / 0.12);
    const active = t < wd.e + 0.05 || (i === pg.w.length - 1);
    const fade = active ? 1 : Math.max(0.38, 1 - (t - wd.e - 0.05) / 0.18 * 0.62);
    sp.style.opacity = (k * fade).toFixed(3);
    sp.style.filter = k < 1 ? `blur(${((1 - k) * 6).toFixed(1)}px)` : 'none';
    sp.style.transform = `translateY(${((1 - ease.out(k)) * 10).toFixed(1)}px)`;
  });
  // etiquetas
  const act = pills.filter(p => t >= p.t && t < p.e + 0.25);
  pillEl.innerHTML = act.map(p => {
    const inK = clamp01((t - p.t) / 0.32), outK = clamp01((t - p.e) / 0.25);
    const sc = ease.back(inK) * (1 - outK * 0.3);
    const op = Math.min(1, inK * 3) * (1 - outK);
    let x = '50%', tx = '-50%', slide = 0;
    if (p.pos === 'left') { x = '6%'; tx = '0%'; slide = (1 - ease.out(inK)) * -400; }
    if (p.pos === 'right') { x = '94%'; tx = '-100%'; slide = (1 - ease.out(inK)) * 400; }
    const y = (p.y || 0.745) * 100;
    return `<div class="pill" style="left:${x};top:${y}%;background:${PILL[p.c]};font-size:${p.size || 54}px;opacity:${op.toFixed(3)};transform:translate(calc(${tx} + ${slide.toFixed(0)}px),-50%) scale(${(p.pos ? 1 : sc).toFixed(3)})">${p.txt}</div>`;
  }).join('');
  // destellos y signos
  og.clearRect(0, 0, W, H);
  for (const b of bursts) {
    const k = (t - b.t) / 0.7; if (k < 0 || k > 1) continue;
    og.save(); og.translate(b.x * W, b.y * H); og.strokeStyle = `rgba(255,255,255,${(1 - k) * 0.95})`; og.lineCap = 'round';
    for (let i = 0; i < 28; i++) {
      const a = i / 28 * Math.PI * 2 + (i % 2) * 0.06; const r0 = 60 + k * 170 + (i % 3) * 14, r1 = r0 + 40 + (1 - k) * 70;
      og.lineWidth = 5 * (1 - k) + 1.5; og.beginPath(); og.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); og.lineTo(Math.cos(a) * r1, Math.sin(a) * r1); og.stroke();
    }
    og.restore();
  }
  for (const q of qmarks) {
    if (t < q.t || t > q.e + 0.2) continue;
    const s = ease.back(clamp01((t - q.t) / 0.3)) * (1 - clamp01((t - q.e) / 0.2));
    og.save(); og.translate(q.x * W, q.y * H + Math.sin(t * 5 + q.x * 9) * 10); og.rotate(Math.sin(t * 3 + q.y * 7) * 0.2); og.scale(s, s);
    og.font = '800 120px Poppins'; og.textAlign = 'center'; og.textBaseline = 'middle';
    og.lineWidth = 14; og.strokeStyle = '#3a1f0a'; og.strokeText('?', 0, 0); og.fillStyle = '#FFD23F'; og.fillText('?', 0, 0);
    og.restore();
  }
  // destello blanco en "Empecemos"
  const fk = (t - ls(5) - 0.55) / 0.35;
  ov.style.background = fk > 0 && fk < 1 ? `rgba(255,255,255,${(1 - Math.abs(fk * 2 - 1)) * 0.85})` : 'transparent';
}

// ---------------- ANIMACIÓN POR FRAME ----------------
function animate(t) {
  // Comedor
  const babyT = w(0, 'bebé');
  [D.dad, D.mom, D.kid, D.abuela].forEach((p, i) => L.poseIdle(p, t, i));
  D.baby.visible = t >= babyT - 0.1;
  const bk = pop(t, babyT - 0.1, 0.45); D.baby.scale.setScalar(1.4 * bk); D.baby.rotation.y = t * 1.5;
  D.baby.position.set(0.2, 1.35 + (t < ls(1) ? 0.25 * bk : 0), 1.05);
  if (t >= w(1, 'y') - 0.1 && t < ls(3)) { L.poseHold(D.dad, t); D.baby.position.set(0.9, 1.95, -1.25); D.baby.rotation.y = Math.sin(t * 2) * 0.3; L.setFace(D.dad, 'surprised'); }
  else L.setFace(D.dad, 'happy');
  // tamales
  const tamT = w(1, 'tamales'), tam2 = w(18, 'tamales');
  D.tamales.userData.items.forEach((it, i) => { const k = Math.max(t < ls(2) - 0.1 ? pop(t, tamT + i * 0.05, 0.3) : 0, t > ls(18) ? pop(t, tam2 + i * 0.05, 0.3) : 0, t > ls(19) ? 1 : 0); it.scale.setScalar(k); });
  // haba -> niño Dios (línea 11)
  if (t >= w(11, 'y') - 0.1 && t < ls(12)) {
    const mt = w(11, 'niño'); D.baby.visible = true;
    D.baby.position.set(0, 1.9, 0.6); D.baby.rotation.y = t * 2;
    D.baby.scale.setScalar(1.6 * pop(t, mt - 0.05, 0.4));
    D.habaM = D.habaM || (() => { const h = L.haba(0.35); D.g.add(h); return h; })();
    D.habaM.visible = true; D.habaM.position.set(0, 2.1, 0.6); D.habaM.rotation.y = t * 2;
    const hk = t < mt - 0.05 ? pop(t, w(11, 'y'), 0.3) : 1 - clamp01((t - mt + 0.05) / 0.15);
    D.habaM.scale.setScalar(Math.max(0.0001, hk));
  } else if (D.habaM) D.habaM.visible = false;
  // corona fantasma (línea 14) y joyas (15)
  const ck = t >= ls(14) && t < ls(15) + 0.4 ? pop(t, w(14, 'corona') - 0.1, 0.5) : 0;
  D.crownGhost.scale.setScalar(ck * 2.1); D.crownGhost.position.y = 1.0 + ck * 0.15; D.crownGhost.rotation.y = t * 0.8;
  const jk = t >= w(15, 'frutas') - 0.1 && t < le(15) + 0.3 ? 0.6 + 0.4 * Math.sin(t * 10) : 0;
  D.rosca.userData.fruits.children.forEach((f, i) => { f.material.emissiveIntensity = jk; f.scale.setScalar(1 + jk * 0.5); });
  // muñeco escondido (17): sale desde dentro de la rosca
  if (t >= ls(17) - 0.15 && t < ls(18) - 0.15) {
    D.baby.visible = true; D.baby.rotation.y = 0.4; D.baby.scale.setScalar(1.4);
    D.baby.position.set(0.2, 1.0 + 0.55 * ease.out(clamp01((t - w(17, 'niño')) / 0.6)), 1.05);
  }
  // Candelaria (18)
  D.cal.visible = t >= ls(18) - 0.15 && t < ls(19) - 0.15;
  D.cal.scale.setScalar(pop(t, w(18, '2') - 0.05, 0.4)); D.cal.rotation.y = Math.sin(t * 2) * 0.2;
  if (t >= ls(18) - 0.15 && t < ls(19) - 0.15) { L.poseHold(D.dad, t); D.baby.visible = true; D.baby.position.set(0.9, 1.95, -1.25); D.baby.scale.setScalar(1.4); D.baby.rotation.y = 0; L.setFace(D.dad, t > w(18, 'te') ? 'surprised' : 'happy'); }
  // cierre: familia celebra
  if (t >= ls(19) - 0.15) { [D.dad, D.mom, D.kid, D.abuela].forEach((p, i) => L.poseCheer(p, t, i * 1.3)); }
  if (t >= ls(20) - 0.15) { D.baby.visible = true; D.baby.position.set(0.2, 1.7, 1.05); D.baby.rotation.y = t * 1.6; D.baby.scale.setScalar(1.4 * (1 + 0.06 * Math.sin(t * 8))); }

  // Pueblo
  P.kings.forEach((k, i) => { L.poseWalk(k, t, i); k.g.position.z = 6 - (t - ls(3)) * 0.8; });
  const hk = (x) => pop(t, x, 0.45);
  P.tem.scale.setScalar(t < ls(19) ? hk(w(4, 'fiesta')) : 0); P.hab.scale.setScalar(t < ls(19) ? hk(w(4, 'haba')) : 0); P.cr.scale.setScalar(t < ls(19) ? hk(w(4, 'rey')) : 0);
  P.hab.rotation.y = t * 0.8; P.cr.rotation.y = -t * 0.6; P.tem.rotation.y = Math.sin(t) * 0.15;
  P.kings.forEach(k => k.g.visible = t < ls(4) + 1);
  P.fw.forEach((f, i) => {
    const t0 = w(19, 'acuérdate') + i * 0.55; const k = (t - t0) / 1.4;
    f.grp.visible = k > 0 && k < 1;
    if (f.grp.visible) { f.m.opacity = 1 - k; f.grp.children.forEach(s => { s.position.copy(s.userData.d).multiplyScalar(ease.out(k) * 5); s.position.y -= k * k * 2; }); }
  });

  // Roma
  [R.amo, R.amo2, R.esc, R.esc2].forEach((p, i) => L.poseIdle(p, t, i));
  R.crowd.forEach((p, i) => (t > w(8, 'coronado') ? L.poseCheer : L.poseIdle)(p, t, i));
  const fl = clamp01((t - w(6, 'cabeza') + 0.15) / 0.5);
  R.flip.g.rotation.set(0, 0, Math.PI * ease.io(fl)); R.flip.g.position.y = fl > 0 ? 2.4 * ease.io(fl) + Math.sin(fl * Math.PI) * 0.6 : 0;
  L.setFace(R.flip, fl > 0 ? 'surprised' : 'happy');
  const hb = t >= w(7, 'haba') - 0.1 ? pop(t, w(7, 'haba') - 0.1, 0.4) : 0; R.hab.scale.set(0.45 * 1.3 * hb + 1e-4, 0.45 * 0.75 * hb + 1e-4, 0.45 * 0.85 * hb + 1e-4); R.hab.position.y = 0.6 + hb * 0.35; R.hab.rotation.y = t * 1.5;
  const crT = w(8, 'coronado') - 0.1; const ck2 = clamp01((t - crT) / 0.5);
  R.laurel.position.set(0, 1.8 + 2.8 - 2.3 * ease.out(ck2) + 0.13 + 0.62 - 0.62, 1.8); R.laurel.visible = t >= crT - 0.3; R.laurel.rotation.y = t * 2 * (1 - ck2);
  R.laurel.position.y = 3.3 + (1 - ease.out(ck2)) * 2.2;
  if (t > crT + 0.3) { L.poseCheer(R.esc, t, 0); L.setFace(R.esc, 'happy'); } else L.setFace(R.esc, t > w(7, 'esclavos') ? 'happy' : 'happy');
  if (t > crT && t < crT + 0.3) L.setFace(R.esc, 'surprised');
  if (t > crT + 0.3) { R.laurel.position.y = 3.3 + R.esc.g.position.y; }

  // Iglesia
  C.kings.forEach((k, i) => { L.poseWalk(k, t, i * 1.1); k.g.position.set(-3 + i * 2, 0, 6 - (t - ls(9)) * 1.1 + i * 0.6); k.g.rotation.y = Math.PI; });
  C.star.rotation.y = t; C.star.scale.setScalar(1 + 0.1 * Math.sin(t * 6));
  // Europa
  L.waveFlag(E.flagFR, t); L.waveFlag(E.flagES, t);
  E.habaFR.scale.setScalar(0.35 * pop(t, w(10, 'galette'), 0.4) + 1e-4); E.habaFR.position.y = 2.6 + Math.sin(t * 3) * 0.1; E.habaFR.rotation.y = t;
  E.habaES.scale.setScalar(0.35 * pop(t, w(10, 'escondida'), 0.4) + 1e-4); E.habaES.position.y = 2.4 + Math.sin(t * 3) * 0.1; E.habaES.rotation.y = t;
  E.galette.rotation.y = t * 0.4; E.roscon.rotation.y = -t * 0.4;
  // Océano
  { const pa = O.water.geometry.attributes.position, b = O.wbase; for (let i = 0; i < pa.count; i++) { const x = b[i * 3], z = b[i * 3 + 2]; pa.array[i * 3 + 1] = Math.sin(x * 0.35 + t * 1.6) * 0.35 + Math.cos(z * 0.3 + t * 1.2) * 0.3; } pa.needsUpdate = true; O.water.geometry.computeVertexNormals(); }
  const sx = (t - ls(11)) * 1.6; O.ship.position.set(sx - 2, Math.sin(t * 1.6) * 0.2 - 0.2, 0); O.ship.rotation.set(Math.sin(t * 1.3) * 0.05, 0, Math.sin(t * 1.6) * 0.04); L.waveFlag(O.flag, t);
  // Noche
  const nt = t - ls(13);
  [N.jose, N.maria].forEach((p, i) => { L.poseWalk(p, t, i); p.g.rotation.y = Math.PI / 2; p.g.position.set(-4 + nt * 1.1 + (i ? -1.6 : 0.6), 0, i ? 0.6 : -0.2); });
  N.maria.armL.rotation.set(-1.1, 0, 0.3); N.maria.armR.rotation.set(-1.1, 0, -0.3);
  N.burro.position.set(-6.4 + nt * 1.1, 0, -1.4); N.blegs.forEach((l, i) => l.rotation.z = Math.sin(t * 7 + i * Math.PI / 2) * 0.4);
  N.jose.armR.rotation.set(-0.6, 0, 0); N.star.rotation.y = t; N.star.scale.setScalar(1 + 0.12 * Math.sin(t * 5));
  // Palacio
  L.poseIdle(HP.herod, t); HP.herod.armR.rotation.set(t > w(13, 'mandó') - 0.2 ? -1.6 : -0.2, 0, -0.2); HP.herod.g.position.y = 0.85;
  HP.torches.forEach((f, i) => f.scale.set(1, 1 + 0.15 * Math.sin(t * 13 + i * 2), 1));
  HP.soldiers.forEach((s, i) => { if (t > w(13, 'mandó') - 0.1) { L.poseWalk(s, t, i); s.armR.rotation.x = -0.3; s.g.rotation.y = 0; s.g.position.z = -1 + Math.floor(i / 2) * 2.6 + (t - w(13, 'mandó')) * 2.2; } else L.poseIdle(s, t, i); });
  // Desierto
  Q.biz.rotation.y = t * 0.15;
  Q.acitron.scale.setScalar(pop(t, w(16, 'acitrón') - 0.05, 0.4) * (t > w(16, 'así') ? 1 - clamp01((t - w(16, 'así')) / 0.3) : 1) + 1e-4);
  Q.ring.scale.setScalar(pop(t, w(16, 'protegido') - 0.05, 0.4) + 1e-4); Q.ring.visible = t < w(16, 'así');
  Q.ate.scale.setScalar(pop(t, w(16, 'ate'), 0.35) + 1e-4); Q.higo.scale.set(pop(t, w(16, 'higo'), 0.35) + 1e-4, 1.25 * pop(t, w(16, 'higo'), 0.35) + 1e-4, pop(t, w(16, 'higo'), 0.35) + 1e-4);
}

// ---------------- RENDER ----------------
let curSet = null;
function applySet(sh) {
  const s = sets[sh.set];
  for (const k in sets) sets[k].g.visible = k === sh.set;
  const skyKey = sh.night ? 'night' : s.sky;
  scene.background = SKY[skyKey];
  hemi.intensity = sh.night ? 0.7 : s.hemi;
  sun.intensity = sh.night ? 0.9 : s.sun; sun.color.set(sh.night ? '#9fb4ff' : (s.sunColor || '#fff1dc'));
  sun.position.set(s.ox + s.sunPos[0], s.sunPos[1], s.sunPos[2]); sun.target.position.set(s.ox, 0, 0);
  warm.intensity = s.warm || (sh.night ? 0 : 0); if (s.warmPos) warm.position.set(s.ox + s.warmPos[0], s.warmPos[1], s.warmPos[2]);
  scene.fog = sh.set === 'town' || sh.set === 'ocean' || sh.set === 'desert' ? new THREE.Fog(sh.night ? '#2a2050' : (sh.set === 'desert' ? '#F6D9A8' : '#E88A80'), 40, 130) : null;
}
window.renderFrame = (t) => {
  const sh = shots.find(s => t >= s.t0 && t < s.t1) || shots[shots.length - 1];
  if (sh !== curSet) { applySet(sh); curSet = sh; }
  const ox = sets[sh.set].ox;
  const k = ease.io(clamp01((t - sh.t0) / (sh.t1 - sh.t0)));
  const c = sh.cam;
  if (c.orbit) {
    const a = c.a0 + (c.a1 - c.a0) * k;
    camera.position.set(ox + c.c.x + Math.sin(a) * c.r, c.c.y + c.h, c.c.z + Math.cos(a) * c.r);
    camera.lookAt(ox + c.c.x, c.c.y, c.c.z);
  } else {
    const p = c.p0.clone().lerp(c.p1, k), l = c.l0.clone().lerp(c.l1, k);
    camera.position.set(ox + p.x, p.y, p.z); camera.lookAt(ox + l.x, l.y, l.z);
  }
  // pequeño temblor/respiración de cámara
  camera.position.y += Math.sin(t * 1.7) * 0.03;
  animate(t);
  renderer.render(scene, camera);
  drawOverlay(t);
  return true;
};
window.TOTAL = T.total;
window.SHOTS = shots.map(s => s.t0);
window.ready = true;
