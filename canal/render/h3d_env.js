import * as H from '/h3d.js';
const { THREE, mat, box, cylM, sphM, canvasTex, noiseTex, defSet, R } = H;

// ---------- bombardero ----------
const roundel = () => H.canvasTex(128, 128, (g) => { g.fillStyle = '#1d3f8a'; g.beginPath(); g.arc(64, 64, 60, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 22 : 50, a = -Math.PI / 2 + (i * Math.PI) / 5; g.lineTo(64 + Math.cos(a) * r, 64 + Math.sin(a) * r); } g.closePath(); g.fill(); });
const roundelT = roundel();
export function bomber(opts = {}) {
  const g = new THREE.Group(); const body = new THREE.Group(); g.add(body);
  const metal = new THREE.MeshStandardMaterial({ color: 0xb4bcc6, roughness: 0.38, metalness: 0.55 });
  const olive = new THREE.MeshStandardMaterial({ color: 0x5f6e45, roughness: 0.6, metalness: 0.15 });
  const prof = [[0.05, -11.5], [0.28, -10.6], [0.6, -8], [1.05, -4.5], [1.5, -1], [1.62, 3], [1.5, 7], [1.15, 9.6], [0.7, 10.8], [0.05, 11.4]].map((p) => new THREE.Vector2(p[0], p[1]));
  const fus = new THREE.Mesh(new THREE.LatheGeometry(prof, 28), metal); fus.rotation.z = -Math.PI / 2; fus.castShadow = fus.receiveShadow = true; body.add(fus);
  const top = new THREE.Mesh(new THREE.SphereGeometry(1.62, 28, 10, 0, Math.PI * 2, 0, Math.PI * 0.5), olive); top.scale.set(5.2, 0.58, 1); top.position.set(0.3, 0.1, 0); top.castShadow = true; body.add(top);
  const wingShape = new THREE.Shape(); wingShape.moveTo(-2.6, 0); wingShape.lineTo(2.6, 0); wingShape.lineTo(1.0, 15.6); wingShape.lineTo(-0.9, 15.6); wingShape.closePath();
  const wingGeo = new THREE.ExtrudeGeometry(wingShape, { depth: 0.5, bevelEnabled: false }); wingGeo.rotateX(Math.PI / 2);
  const wm = new THREE.MeshStandardMaterial({ color: 0xc3cad3, roughness: 0.42, metalness: 0.5, side: THREE.DoubleSide });
  const w1 = new THREE.Mesh(wingGeo, wm), w2 = new THREE.Mesh(wingGeo, wm); w2.scale.z = -1; for (const w of [w1, w2]) { w.position.set(1, -0.1, 0); w.castShadow = w.receiveShadow = true; body.add(w); }
  // cola
  const finS = new THREE.Shape(); finS.moveTo(-11.6, 0.5); finS.lineTo(-7.6, 0.5); finS.lineTo(-9.3, 5.6); finS.lineTo(-11.2, 5.6); finS.closePath(); const fin = new THREE.Mesh(new THREE.ExtrudeGeometry(finS, { depth: 0.3, bevelEnabled: false }), olive); fin.position.z = -0.15; fin.castShadow = true; body.add(fin);
  for (const s of [-1, 1]) { const st = box(2.4, 0.2, 5, metal, -10, 0.7, s * 2.8); st.rotation.y = s * -0.12; body.add(st); }
  // motores y hélices
  const props = []; const eng = [[2.2, 5.2], [3.0, 10.4], [2.2, -5.2], [3.0, -10.4]];
  for (const [ex, ez] of eng) {
    const n = cylM(0.62, 0.55, 3.2, metal, 18); n.rotation.z = Math.PI / 2; n.position.set(ex + 1.8, -0.35, ez); body.add(n);
    const sp = cylM(0.0, 0.38, 0.6, olive, 14); sp.rotation.z = -Math.PI / 2; sp.position.set(ex + 3.5, -0.35, ez); body.add(sp);
    const pr = new THREE.Group(); pr.position.set(ex + 3.2, -0.35, ez); for (let i = 0; i < 3; i++) { const b = box(0.1, 3.3, 0.38, 0x25262b); b.rotation.x = (i * Math.PI * 2) / 3; b.position.set(0, 0, 0); const pv = new THREE.Group(); pv.rotation.x = (i * Math.PI * 2) / 3; b.rotation.x = 0; b.position.y = 1.65; pv.add(b); pr.add(pv); }
    const disc = new THREE.Mesh(new THREE.CircleGeometry(1.75, 24), new THREE.MeshBasicMaterial({ color: 0xdde6f0, transparent: true, opacity: 0.0 })); disc.rotation.y = Math.PI / 2; pr.add(disc);
    body.add(pr); props.push(pr);
  }
  // cabina y ventanas
  const glass = new THREE.MeshStandardMaterial({ color: 0x1a3a63, roughness: 0.1, metalness: 0.7 });
  const nose = sphM(1.05, glass); nose.scale.set(1.3, 0.9, 0.95); nose.position.set(9.7, 0.2, 0); body.add(nose);
  const cock = sphM(1.0, glass); cock.scale.set(1.8, 0.55, 0.9); cock.position.set(5.9, 1.35, 0); body.add(cock);
  const tur = sphM(0.7, glass); tur.scale.set(1.2, 1, 1); tur.position.set(1.2, 1.55, 0); body.add(tur);
  for (const s of [-1, 1]) for (const wx of [-1, 1.6, 4.2]) { const wnd = box(0.7, 0.45, 0.05, 0x20324c, wx, 0.5, s * 1.58); body.add(wnd); }
  // rondeles
  for (const s of [-1, 1]) { const r = new THREE.Mesh(new THREE.PlaneGeometry(1.7, 1.7), new THREE.MeshBasicMaterial({ map: roundelT, transparent: true, polygonOffset: true, polygonOffsetFactor: -2 })); r.position.set(-4.5, 0.1, s * 1.1); r.rotation.y = s > 0 ? 0 : Math.PI; body.add(r); }
  // tren de aterrizaje
  const tire = mat(0x1b1b1f, 0.9); const gear = [];
  for (const s of [-1, 1]) { const gz = s * 5.2; const strut = box(0.22, 2.0, 0.22, 0x6a7078, 3.3, -1.25, gz); const wh = cylM(0.85, 0.85, 0.5, tire, 20); wh.rotation.x = Math.PI / 2; wh.position.set(3.3, -2.0, gz); const hub = cylM(0.4, 0.4, 0.52, 0xb8bec6, 12); hub.rotation.x = Math.PI / 2; hub.position.set(3.3, -2.0, gz); body.add(strut, wh, hub); gear.push(strut, wh, hub); }
  const tw = cylM(0.38, 0.38, 0.25, tire, 12); tw.rotation.x = Math.PI / 2; tw.position.set(-9.8, -1.1, 0); body.add(tw); gear.push(tw);
  // agujeros
  const holes = new THREE.Group(); body.add(holes); const holeM = new THREE.MeshBasicMaterial({ color: 0x0c0b0e, side: THREE.DoubleSide }); const ringM = new THREE.MeshBasicMaterial({ color: 0x6e7680, side: THREE.DoubleSide });
  const spots = [];
  const fusR = (x) => { const pr = [[-11.5, 0.05], [-10.6, 0.28], [-8, 0.6], [-4.5, 1.05], [-1, 1.5], [3, 1.62], [7, 1.5], [9.6, 1.15], [10.8, 0.7]]; for (let i = 1; i < pr.length; i++) if (x <= pr[i][0]) { const k = (x - pr[i - 1][0]) / (pr[i][0] - pr[i - 1][0]); return pr[i - 1][1] + (pr[i][1] - pr[i - 1][1]) * k; } return 0.3; };
  const add = (x, y, z, kind, r) => spots.push({ x, y, z, kind, r });
  for (let i = 0; i < 16; i++) { const sg = i % 2 ? 1 : -1, z = sg * (2.3 + R() * 12), lead = 3.6 - 1.6 * (Math.abs(z) / 15.6), trail = -1.6 + 1.7 * (Math.abs(z) / 15.6); add(trail + 0.5 + R() * (lead - trail - 1), 0, z, 'top', 0.22 + R() * 0.2); }
  for (let i = 0; i < 16; i++) { const x = -9 + R() * 10, y = (R() - 0.5) * 1.0, r = fusR(x), a = i % 2 ? 1 : -1; add(x, y, a * Math.sqrt(Math.max(0.01, r * r - y * y)) * 1.01, 'side', 0.2 + R() * 0.15); }
  for (let i = 0; i < 10; i++) { const x = -11 + R() * 2.2, y = 1.0 + R() * 3.9; const fx = -11.6 + (y - 0.5) / 5.1 * 2.4; add(Math.min(x + 1.5, -7.9 - (y - 0.5) * 0.35), y, (i % 2 ? 1 : -1) * 0.16, 'tail', 0.2 + R() * 0.18); }
  for (const s of spots) {
    const grp = new THREE.Group(); const hole = new THREE.Mesh(new THREE.CircleGeometry(s.r, 14), holeM), ring = new THREE.Mesh(new THREE.RingGeometry(s.r * 0.9, s.r * 1.45, 14), ringM); ring.position.z = -0.004; grp.add(ring, hole);
    if (s.kind === 'top') { grp.position.set(s.x, -0.085, s.z); grp.rotation.x = -Math.PI / 2; } else { grp.position.set(s.x, s.y, s.z); grp.rotation.y = s.z > 0 ? 0 : Math.PI; }
    holes.add(grp);
  }
  const api = { g, body, props, holes, gear };
  api.spin = (T) => { props.forEach((p, i) => (p.rotation.x = T * 38 + i)); };
  api.showHoles = (n, color) => { holes.children.forEach((h, i) => { h.visible = i < n; h.children.forEach((c) => (c.material.color.set(color ? (c.geometry.type === 'CircleGeometry' ? color : 0xffffff) : (c.geometry.type === 'CircleGeometry' ? 0x0c0b0e : 0x6e7680)))); }); };
  api.gearVisible = (v) => gear.forEach((o) => (o.visible = v));
  g.traverse((o) => { if (o.isMesh && o.material !== ringM && o.material !== holeM) { o.castShadow = o.castShadow; } });
  return api;
}

// ---------- aeródromo ----------
function tree(x, z, s = 1, col = 0x4f8f3a) { const g = new THREE.Group(); const tr = cylM(0.18 * s, 0.26 * s, 2 * s, 0x6a4a2c, 7); tr.position.y = s; const c1 = new THREE.Mesh(new THREE.IcosahedronGeometry(1.6 * s, 1), new THREE.MeshStandardMaterial({ color: col, roughness: 0.9, flatShading: true })); c1.position.y = 2.8 * s; c1.castShadow = true; const c2 = c1.clone(); c2.scale.setScalar(0.7); c2.position.set(0.6 * s, 3.9 * s, 0.2 * s); g.add(tr, c1, c2); g.position.set(x, 0, z); return g; }
export function buildAirfield() {
  const g = defSet('air', { sky: ['#2f78d8', '#7db9ee', '#d9edfa'], fog: ['#cfe6f6', 110, 640], hemi: ['#cfe3ff', '#7a8f5a', 1.0], sun: ['#fff0d2', 2.6], sunDir: [0.55, 0.75, 0.35], exposure: 1.0 });
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(1600, 1600), new THREE.MeshStandardMaterial({ map: noiseTex('#6d9a4a', ['#5e8a3e', '#7cab57', '#527a37', '#86b35e'], [120, 120], 256, 2500, 3), roughness: 1 })); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; g.add(ground);
  const rwT = noiseTex('#4a4d55', ['#3e4048', '#585b64', '#34363d'], [20, 1], 256, 1500, 2); const rw = new THREE.Mesh(new THREE.PlaneGeometry(400, 18), new THREE.MeshStandardMaterial({ map: rwT, roughness: 0.95 })); rw.rotation.x = -Math.PI / 2; rw.position.y = 0.02; rw.receiveShadow = true; g.add(rw);
  for (let i = -18; i <= 18; i++) { const d = box(5, 0.02, 0.5, 0xf2f2ee, i * 11, 0.04, 0); d.castShadow = false; g.add(d); }
  for (const z of [-8.3, 8.3]) { const e = box(400, 0.02, 0.35, 0xf2f2ee, 0, 0.04, z); e.castShadow = false; g.add(e); }
  const apron = new THREE.Mesh(new THREE.PlaneGeometry(110, 50), new THREE.MeshStandardMaterial({ map: noiseTex('#8e8f90', ['#7d7e80', '#9b9c9d'], [8, 4], 256, 800, 3), roughness: 1 })); apron.rotation.x = -Math.PI / 2; apron.position.set(0, 0.015, -30); apron.receiveShadow = true; g.add(apron);
  // hangar (semicilindro con eje en z)
  const hg = new THREE.Group(); hg.position.set(-38, 0, -66);
  const roofMat = new THREE.MeshStandardMaterial({ map: canvasTex(128, 128, (c, w, h) => { for (let i = 0; i < 16; i++) { c.fillStyle = i % 2 ? '#aab3bc' : '#8f98a2'; c.fillRect(i * 8, 0, 8, h); } }, [10, 1]), roughness: 0.5, metalness: 0.35, side: THREE.DoubleSide });
  const roofM = new THREE.Mesh(new THREE.CylinderGeometry(16, 16, 50, 36, 1, true, Math.PI / 2, Math.PI), roofMat); roofM.rotation.x = Math.PI / 2; roofM.castShadow = roofM.receiveShadow = true; hg.add(roofM);
  for (const z of [25, -25]) { const e = new THREE.Mesh(new THREE.CircleGeometry(16, 36, 0, Math.PI), new THREE.MeshStandardMaterial({ color: z > 0 ? 0x1b222d : 0x9aa3ad, roughness: 0.9, side: THREE.DoubleSide })); e.position.z = z; hg.add(e); }
  const door = box(22, 11, 0.4, 0x2a3442, 0, 5.5, 25.1); hg.add(door);
  g.add(hg);
  // torre de control
  const tw = new THREE.Group(); tw.position.set(34, 0, -48); tw.add(box(7, 9, 7, 0xe8e2d4, 0, 4.5, 0), box(9.5, 0.6, 9.5, 0xb9b3a4, 0, 9.2, 0), box(8, 3.2, 8, 0x4a7aa8, 0, 11, 0), box(9.5, 0.5, 9.5, 0xc84a3a, 0, 12.9, 0)); g.add(tw);
  // manga de viento
  const wsk = new THREE.Group(); wsk.position.set(58, 0, 20); wsk.add(cylM(0.12, 0.16, 8, 0xd4d4d4, 8)); wsk.children[0].position.y = 4; const sock = cylM(0.9, 0.35, 3.6, 0xff6a2a, 14); sock.rotation.z = -Math.PI / 2 + 0.2; sock.position.set(1.8, 7.7, 0); wsk.add(sock); g.add(wsk);
  // árboles y colinas
  for (let i = 0; i < 70; i++) { const side = i % 2 ? 1 : -1; const z = side > 0 ? 60 + R() * 140 : -130 - R() * 120; g.add(tree(-250 + R() * 520, z, 0.9 + R() * 1.4, [0x4f8f3a, 0x3f7a34, 0x5c9a40, 0x6aa648][i % 4])); }
  for (let i = 0; i < 9; i++) { const h = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshStandardMaterial({ color: [0x7da46a, 0x6c9460, 0x8bb078][i % 3], roughness: 1, flatShading: true })); h.scale.set(110 + R() * 90, 40 + R() * 60, 90 + R() * 60); h.position.set(-420 + i * 105, 0, -330 - R() * 70); g.add(h); }
  for (let i = 0; i < 22; i++) { const p = box(0.25, 2, 0.25, 0x6a4a2c, -60 + i * 6, 1, 14); g.add(p); } g.add(box(132, 0.15, 0.1, 0x7a5a36, 3, 1.5, 14), box(132, 0.15, 0.1, 0x7a5a36, 3, 0.9, 14));
  // barriles y cajas en la plataforma
  for (let i = 0; i < 6; i++) g.add(cylM(0.5, 0.5, 1.2, i % 2 ? 0xc84a3a : 0x3a5fa8, 14), Object.assign(cylM(0.5, 0.5, 1.2, 0x3a5fa8, 14), {}));
  g.children.slice(-12).forEach((o, i) => o.position.set(-12 + (i % 6) * 1.2, 0.6, -52 - Math.floor(i / 6) * 1.2));
  return { g };
}

// ---------- sala de guerra ----------
export function buildWarRoom() {
  const g = defSet('room', { sky: ['#bcd7ee', '#cfe3f3', '#e6f0f7'], fog: ['#d8c9ae', 18, 60], hemi: ['#fff4e0', '#8a6a4a', 0.75], sun: ['#ffe2b0', 2.2], sunDir: [-0.7, 0.55, 0.5], exposure: 1.0 });
  const planks = noiseTex('#a8743f', ['#946334', '#bb8550', '#7f5429'], [6, 6], 256, 900, 2);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(26, 20), new THREE.MeshStandardMaterial({ map: planks, roughness: 0.7 })); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; g.add(floor);
  const wallM = new THREE.MeshStandardMaterial({ map: noiseTex('#e8d9b8', ['#dccaa4', '#f1e5c8'], [3, 1], 128, 300, 2), roughness: 0.95 });
  const back = new THREE.Mesh(new THREE.PlaneGeometry(26, 7), wallM); back.position.set(0, 3.5, -8); back.receiveShadow = true; g.add(back);
  const left = back.clone(); left.rotation.y = Math.PI / 2; left.position.set(-9, 3.5, 0); g.add(left);
  const right = back.clone(); right.rotation.y = -Math.PI / 2; right.position.set(9, 3.5, 0); g.add(right);
  const wain = (w, x, y, z, ry) => { const m = box(w, 1.3, 0.12, 0x6b4a2c, x, y, z); m.rotation.y = ry; g.add(m); };
  wain(26, 0, 0.65, -7.95, 0); wain(20, -8.95, 0.65, 0, Math.PI / 2); wain(20, 8.95, 0.65, 0, Math.PI / 2);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(26, 20), new THREE.MeshStandardMaterial({ color: 0xece3cf, roughness: 1 })); ceil.rotation.x = Math.PI / 2; ceil.position.y = 7; g.add(ceil);
  // ventanal
  const win = new THREE.Group(); win.position.set(-3.5, 3.6, -7.9);
  const sky = new THREE.Mesh(new THREE.PlaneGeometry(4.6, 3.6), new THREE.MeshBasicMaterial({ map: canvasTex(8, 128, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#5fa6e8'); gr.addColorStop(0.7, '#cfe8fa'); gr.addColorStop(1, '#8fbf6a'); c.fillStyle = gr; c.fillRect(0, 0, w, h); }), toneMapped: false })); sky.position.z = 0.02; win.add(sky);
  win.add(box(4.9, 0.2, 0.25, 0xf4f0e6, 0, 1.9, 0.05), box(4.9, 0.2, 0.25, 0xf4f0e6, 0, -1.9, 0.05), box(0.2, 3.9, 0.25, 0xf4f0e6, -2.4, 0, 0.05), box(0.2, 3.9, 0.25, 0xf4f0e6, 2.4, 0, 0.05), box(0.12, 3.6, 0.2, 0xf4f0e6, 0, 0, 0.05), box(4.6, 0.12, 0.2, 0xf4f0e6, 0, 0, 0.05)); g.add(win);
  for (const sx of [-6.3, -0.7]) { const cur = box(0.9, 4.6, 0.15, 0x9c3b3b, sx, 3.2, -7.8); g.add(cur); }
  // mapa de pared y pizarra
  const map = new THREE.Mesh(new THREE.PlaneGeometry(4.4, 3), new THREE.MeshStandardMaterial({ map: canvasTex(256, 176, (c, w, h) => { c.fillStyle = '#e9d9a8'; c.fillRect(0, 0, w, h); c.fillStyle = '#9fc2a2'; for (let i = 0; i < 7; i++) { c.beginPath(); c.ellipse(30 + R() * 200, 20 + R() * 130, 20 + R() * 40, 14 + R() * 26, R() * 3, 0, 7); c.fill(); } c.strokeStyle = '#c0392b'; c.lineWidth = 2; c.setLineDash([6, 4]); c.beginPath(); c.moveTo(20, 140); c.quadraticCurveTo(100, 40, 230, 90); c.stroke(); c.setLineDash([]); c.strokeStyle = '#6b4a2c'; c.lineWidth = 5; c.strokeRect(2, 2, w - 4, h - 4); }), roughness: 0.9 })); map.position.set(3.2, 3.8, -7.88); g.add(map);
  const board = new THREE.Mesh(new THREE.PlaneGeometry(4.6, 3.1), new THREE.MeshStandardMaterial({ map: canvasTex(256, 172, (c, w, h) => { c.fillStyle = '#2d4a3a'; c.fillRect(0, 0, w, h); c.strokeStyle = '#8a6a3a'; c.lineWidth = 8; c.strokeRect(2, 2, w - 4, h - 4); c.strokeStyle = '#f2f2ec'; c.lineWidth = 3; c.lineCap = 'round'; const cx = 128, cy = 88; c.beginPath(); c.moveTo(cx - 80, cy); c.lineTo(cx + 72, cy); c.moveTo(cx - 20, cy); c.lineTo(cx - 10, cy - 52); c.moveTo(cx - 20, cy); c.lineTo(cx - 10, cy + 52); c.moveTo(cx - 75, cy); c.lineTo(cx - 82, cy - 18); c.moveTo(cx + 60, cy - 4); c.quadraticCurveTo(cx + 84, cy, cx + 60, cy + 4); c.stroke(); c.fillStyle = '#ff7a6a'; for (let i = 0; i < 18; i++) { c.beginPath(); c.arc(cx - 70 + R() * 130, cy - 40 + R() * 80, 3.2, 0, 7); c.fill(); } }), roughness: 0.9 })); board.position.set(8.85, 3.6, -2.5); board.rotation.y = -Math.PI / 2; g.add(board);
  // mesa larga y sillas
  const table = new THREE.Group(); table.position.set(0, 0, -1.2);
  table.add(box(9, 0.18, 3.2, 0x7a4f2a, 0, 1.05, 0), box(8.5, 0.04, 2.8, 0x2f6b4a, 0, 1.15, 0)); for (const [x, z] of [[-4.2, -1.4], [4.2, -1.4], [-4.2, 1.4], [4.2, 1.4]]) table.add(box(0.3, 1.05, 0.3, 0x5d3b1f, x, 0.52, z)); g.add(table);
  const chair = (x, z, ry) => { const c = new THREE.Group(); c.position.set(x, 0, z); c.rotation.y = ry; c.add(box(0.9, 0.12, 0.9, 0x8a5a33, 0, 0.55, 0), box(0.9, 1.1, 0.12, 0x8a5a33, 0, 1.15, -0.4)); for (const [dx, dz] of [[-0.38, -0.38], [0.38, -0.38], [-0.38, 0.38], [0.38, 0.38]]) c.add(box(0.1, 0.55, 0.1, 0x5d3b1f, dx, 0.27, dz)); g.add(c); };
  for (const x of [-3, -1, 1, 3]) { chair(x, -3.5, 0); chair(x, 1.2, Math.PI); } chair(-5.6, -1.2, Math.PI / 2); chair(5.6, -1.2, -Math.PI / 2);
  // lámpara
  const lamp = new THREE.Group(); lamp.position.set(0, 5.7, -1.2); lamp.add(cylM(0.02, 0.02, 2.4, 0x222222, 6)); lamp.children[0].position.y = 1.2; const sh = cylM(0.3, 1.1, 0.7, 0x2f6b4a, 20); sh.position.y = -0.1; lamp.add(sh); const bulb = sphM(0.22, new THREE.MeshBasicMaterial({ color: 0xfff1c2 })); bulb.position.y = -0.3; lamp.add(bulb); g.add(lamp);
  const pl = new THREE.PointLight(0xffe2a8, 26, 16, 1.6); pl.position.set(0, 5.3, -1.2); g.add(pl);
  // archivador, bandera, globo
  g.add(box(1.3, 2.2, 0.8, 0x6e7a82, -8.3, 1.1, -6.3), box(1.3, 0.1, 0.9, 0x58636a, -8.3, 2.25, -6.3));
  const flag = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 1.1), new THREE.MeshStandardMaterial({ map: canvasTex(64, 44, (c) => { c.fillStyle = '#fff'; c.fillRect(0, 0, 64, 44); c.fillStyle = '#b22a3a'; for (let i = 0; i < 6; i += 2) c.fillRect(0, i * 7.3, 64, 7.3); c.fillStyle = '#233f87'; c.fillRect(0, 0, 28, 24); }), side: THREE.DoubleSide })); flag.position.set(7.3, 4.2, -7.5); g.add(flag, box(0.06, 3.6, 0.06, 0x6b4a2c, 6.4, 2.4, -7.5));
  // maqueta del avión sobre la mesa
  const model = bomber(); model.g.scale.setScalar(0.085); model.g.position.set(0, 1.52, -1.2); model.g.rotation.y = 0.4; model.gearVisible(false); g.add(model.g);
  return { g, model };
}

// ---------- cielo con nubes ----------
const cloudT = canvasTex(256, 128, (c, w, h) => { for (let i = 0; i < 26; i++) { const x = 40 + R() * 176, y = 50 + R() * 30, r = 14 + R() * 26; const gr = c.createRadialGradient(x, y, 1, x, y, r); gr.addColorStop(0, 'rgba(255,255,255,.95)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = gr; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); } });
export function cloud(x, y, z, s) { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: cloudT, transparent: true, depthWrite: false, opacity: 0.95, fog: true })); m.position.set(x, y, z); m.scale.set(s * 2, s, 1); return m; }
const puffT = canvasTex(64, 64, (c) => { const gr = c.createRadialGradient(32, 32, 2, 32, 32, 30); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = gr; c.fillRect(0, 0, 64, 64); });
export function buildSky() {
  const g = defSet('sky', { sky: ['#1f64c9', '#69aff0', '#dcefff'], fog: ['#bfdcf7', 700, 2600], hemi: ['#dff0ff', '#9fb7d0', 1.15], sun: ['#fff4dc', 2.4], sunDir: [0.4, 0.85, 0.3], exposure: 1.0 });
  const clouds = []; for (let i = 0; i < 60; i++) { const sg = i % 2 ? 1 : -1, c = cloud(-250 + R() * 800, -60 + R() * 130, sg * (110 + R() * 280), 70 + R() * 90); g.add(c); clouds.push(c); }
  const plane = bomber(); plane.gearVisible(false); g.add(plane.g);
  const smoke = []; for (let i = 0; i < 22; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: puffT, transparent: true, depthWrite: false, color: 0x2a2a2e })); g.add(s); smoke.push(s); }
  const wing = bomber(); wing.gearVisible(false); wing.g.visible = false; g.add(wing.g);
  return { g, plane, smoke, clouds, wing };
}
export const puffs = (smoke, origin, dir, T, age = 1.2) => smoke.forEach((s, i) => { const a = (T / age + i / smoke.length) % 1; s.position.set(origin[0] + dir[0] * a * 26, origin[1] + dir[1] * a * 26 + a * 3, origin[2] + dir[2] * a * 26); const sc = 1.4 + a * 7; s.scale.set(sc, sc, 1); s.material.opacity = (1 - a) * 0.85; });
