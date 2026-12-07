import * as E from '/h3d_env.js';
export default async function (H, LINES) {
  const { THREE, lerp, clamp01, ease, easeOut, easeBack, camS, place, makeChar, runShots, canvasTex } = H;
  const af = E.buildAirfield(), room = E.buildWarRoom(), sk = E.buildSky();
  const wt = (li, word, n = 0) => { const l = LINES[li]; for (const ch of l.chunks) for (const x of ch) if (x.w.replace(/[^\p{L}\p{N}]/gu, '') === word && n-- === 0) return Math.max(0.3, x.s - l.start - 0.12); throw new Error('palabra ' + word + ' en línea ' + li); };

  // ---- reparto ----
  const wald = makeChar({ skin: '#f6dfc2', torso: '#6b7fb5', hair: 'bush', hairCol: '#4a3a30', deco: 'bowtie', pants: '#3b3f55', boots: '#2c2a30', seed: 1, browW: 9 });
  const g1 = makeChar({ skin: '#fff1da', torso: '#5d6b3a', hat: 'peaked', stache: '#d8d8d8', deco: 'medals', pants: '#3a4a30', seed: 2 });
  const g2 = makeChar({ skin: '#f3d3b0', torso: '#3f5a7a', hat: 'peaked', hatCol: '#3f5a7a', hatBand: '#1f2f45', stache: '#7a5a3a', deco: 'medals', pants: '#2f3f55', seed: 3 });
  const g3 = makeChar({ skin: '#e2b48c', torso: '#6b5a3a', hat: 'peaked', hatCol: '#6b5a3a', hatBand: '#3a2f1f', stache: '#4a3a2a', deco: 'medals', pants: '#4a3f2a', seed: 5 });
  const pilot = makeChar({ skin: '#e8c29a', torso: '#8a5a33', hat: 'aviator', hatCol: '#8a5a33', deco: 'zip', pants: '#4a4f3a', seed: 4 });
  const talk = (T, a = 0.7) => Math.abs(Math.sin(T * 11.5)) * a;

  // ---- aviones ----
  const parked = E.bomber(); parked.g.position.set(0, 2.7, -22); af.g.add(parked.g); parked.showHoles(40);
  parked.holes.children.forEach((h) => h.scale.setScalar(1.45));
  const lander = E.bomber(); af.g.add(lander.g); lander.showHoles(40); lander.holes.children.forEach((h) => h.scale.setScalar(1.3)); lander.g.visible = false;
  const tabModel = room.model; tabModel.showHoles(40, 0xff2a2a); tabModel.holes.children.forEach((h) => h.scale.setScalar(4));
  const flyer = sk.plane; flyer.showHoles(40); flyer.holes.children.forEach((h) => h.scale.setScalar(1.3));
  const fl2 = sk.wing, fl3 = E.bomber(); sk.g.add(fl3.g); fl3.gearVisible(false); [fl2, fl3].forEach((p) => { p.showHoles(0); });

  // ---- marcadores / iconos 3D ----
  const ringT = canvasTex(128, 128, (g) => { g.lineWidth = 14; g.strokeStyle = '#3dff7a'; g.beginPath(); g.arc(64, 64, 52, 0, 7); g.stroke(); const gr = g.createRadialGradient(64, 64, 10, 64, 64, 56); gr.addColorStop(0, 'rgba(61,255,122,.0)'); gr.addColorStop(1, 'rgba(61,255,122,.28)'); g.fillStyle = gr; g.beginPath(); g.arc(64, 64, 56, 0, 7); g.fill(); });
  const mkRing = (parent, x, y, z, size) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: ringT, transparent: true, depthTest: false, toneMapped: false })); s.position.set(x, y, z); s.userData.size = size; s.renderOrder = 20; parent.add(s); return s; };
  const iconT = (kind) => canvasTex(128, 128, (g) => { g.lineCap = 'round'; g.fillStyle = kind === 'x' ? '#e8362d' : kind === 'check' ? '#2fbf5b' : '#ffd23f'; g.beginPath(); g.arc(64, 64, 58, 0, 7); g.fill(); g.lineWidth = 7; g.strokeStyle = '#1b1722'; g.stroke(); g.strokeStyle = kind === 'q' ? '#1b1722' : '#fff'; g.lineWidth = 14; g.beginPath(); if (kind === 'x') { g.moveTo(40, 40); g.lineTo(88, 88); g.moveTo(88, 40); g.lineTo(40, 88); } else if (kind === 'check') { g.moveTo(36, 66); g.lineTo(56, 86); g.lineTo(92, 44); } g.stroke(); if (kind === 'q') { g.fillStyle = '#1b1722'; g.font = '900 84px Inter, Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('?', 64, 70); } });
  const icons = {}; for (const k of ['x', 'check', 'q']) icons[k] = iconT(k);
  const mkIcon = (parent, kind, x, y, z, size) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: icons[kind], transparent: true, depthTest: false, toneMapped: false })); s.position.set(x, y, z); s.userData.size = size; s.renderOrder = 21; parent.add(s); return s; };
  const pulse = (s, T, a = 0) => { const k = 1 + Math.sin(T * 6) * 0.08; s.scale.setScalar(s.userData.size * k * a); s.visible = a > 0.01; };
  // zonas "sin agujeros": motores y cabina (coordenadas locales del bombardero)
  const zones = [[5.4, -0.35, 5.2, 3], [6.2, -0.35, 10.4, 3], [5.4, -0.35, -5.2, 3], [6.2, -0.35, -10.4, 3], [6.2, 1.3, 0, 3.6]];
  const bigRings = zones.map((z) => mkRing(parked.body, ...z)), modelRings = zones.map((z) => mkRing(tabModel.body, z[0], z[1], z[2], z[3] * 3.2));
  const bigIcons = [mkIcon(parked.body, 'x', 1.5, 0.2, 1.7, 2.4), mkIcon(parked.body, 'check', 2, 0.2, 1.7, 2.4)]; bigIcons.forEach((i) => (i.visible = false));
  const setRings = (rings, T, a) => rings.forEach((r) => pulse(r, T, a));
  setRings(bigRings, 0, 0); setRings(modelRings, 0, 0);
  // refuerzos de blindaje en motores
  const plates = []; for (const [x, y, z] of zones.slice(0, 4)) { const t = new THREE.Mesh(new THREE.TorusGeometry(0.85, 0.18, 10, 24), new THREE.MeshStandardMaterial({ color: 0x8e98a6, roughness: 0.3, metalness: 0.9 })); t.rotation.y = Math.PI / 2; t.position.set(x - 1.0, y, z); parked.body.add(t); t.visible = false; plates.push(t); }
  const plate2 = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.2, 1.6), new THREE.MeshStandardMaterial({ color: 0x8e98a6, roughness: 0.3, metalness: 0.9 })); plate2.position.set(6.0, 1.98, 0); parked.body.add(plate2); plate2.visible = false; plates.push(plate2);

  // ---- utilidades de cámara ----
  const orbit = (c, r0, r1, a0, a1, h0, h1, ly = 1.5, o = {}) => ({ orbit: { c, r0, r1, a0, a1, h0, h1, ly }, ...o });
  const land = (st, sd, k0 = 0) => { const k = clamp01(st / sd); const p = lander; p.g.visible = true; p.gearVisible(true); p.spin(st * 3); const kk = k; const x = lerp(-150, 28, 1 - Math.pow(1 - kk, 1.7)); const y = 2.7 + 26 * Math.pow(clamp01(1 - kk / 0.5), 2); p.g.position.set(x, y, 0.5); p.g.rotation.set(0, 0, 0.08 * clamp01(1 - kk / 0.5) + 0.03); p.g.rotation.order = 'YXZ'; return x; };
  const fly = (p, x, y, z, bank = 0, pitch = 0) => { p.g.visible = true; p.g.position.set(x, y, z); p.g.rotation.order = 'YXZ'; p.g.rotation.set(bank, 0, pitch); };
  const crash = new THREE.Sprite(new THREE.SpriteMaterial({ map: canvasTex(64, 64, (g) => { const r = g.createRadialGradient(32, 32, 2, 32, 32, 30); r.addColorStop(0, 'rgba(255,240,170,1)'); r.addColorStop(0.4, 'rgba(255,120,30,.9)'); r.addColorStop(1, 'rgba(60,40,30,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64); }), transparent: true, depthWrite: false, toneMapped: false })); crash.visible = false; af.g.add(crash);
  const S = [];

  // ===== L0: gancho =====
  const Z = 0; // escenario del aeródromo: personajes en z=0, avión de fondo en z=-22
  S.push((lt, d, T) => runShots(lt, d, [0, wt(0, 'aviones'), wt(0, 'balazos'), wt(0, 'matemático'), wt(0, 'error')], [
    { set: 'air', ...orbit([0, 0, 0], 7, 5.4, -0.7, -0.15, 1.7, 2.2, 2.0, { f0: 55 }), fn: (st) => { parked.spin(T); place(g1, -2.4, 0, 0, { t: T, mood: 'worry', armR: [1.45, 1.55], talk: talk(T) }); place(g2, 0, 0, -0.4, { t: T, mood: 'calm', flip: -1, armL: [-0.4, -0.3] }); place(g3, 2.4, 0, 0.2, { t: T, mood: 'smile', flip: -1 }); } },
    { set: 'air', p0: [-14, 2.8, -8], t0: [-4, 2.6, -20.5], p1: [14, 3.4, -8], t1: [6, 2.6, -20.5], f0: 52, fn: () => { parked.spin(T); } },
    { set: 'air', ...orbit([0.3, 0, 0], 4.4, 3.2, 0.35, -0.25, 1.5, 1.7, 1.6, { f0: 48 }), fn: (st) => { parked.spin(T); place(g1, -1.4, 0, 0, { t: T, mood: 'big', eyes: 'happy', armR: [2.4, 2.7], talk: talk(T, 0.5), bob: Math.abs(Math.sin(st * 6)) * -7 }); place(g2, 0.5, 0, -0.2, { t: T, mood: 'smile', flip: -1, bob: Math.abs(Math.sin(st * 6 + 1)) * -7 }); place(g3, 2.3, 0, 0, { t: T, mood: 'big', flip: -1, bob: Math.abs(Math.sin(st * 6 + 2)) * -7 }); } },
    { set: 'air', ...orbit([1.2, 0, 0], 3.8, 2.9, -0.45, 0.2, 1.4, 1.7, 1.65, { f0: 46 }), fn: (st) => { parked.spin(T); place(wald, 1.2, 0, 0, { t: T, mood: 'calm', brow: -2, armR: [2.5, 2.9], armL: [-0.2, -0.1], talk: talk(T, 0.5), emote: '!', emoteT: st / 0.3 }); place(g1, -1.6, 0, -0.5, { t: T, mood: 'worry' }); } },
    { set: 'air', ...orbit([0.5, 0, 0], 5.2, 3.7, 0.5, -0.3, 1.5, 1.7, 1.7, { f0: 50 }), fn: (st) => { parked.spin(T); const sq = Math.exp(-st * 6) * Math.sin(st * 26) * 0.05; place(g1, -1.4, 0, 0, { t: T, mood: 'o', eyes: 'wide', emote: 'q', emoteT: st / 0.3, squash: sq }); place(g2, 0.7, 0, -0.2, { t: T, mood: 'o', flip: -1, sweat: T, squash: sq }); place(g3, 2.6, 0, 0.1, { t: T, mood: 'mad', flip: -1 }); } },
  ], T));
  // ===== L1: aviones llenos de agujeros =====
  S.push((lt, d, T) => runShots(lt, d, [0, wt(1, 'alas'), wt(1, 'cola'), wt(1, 'fuselaje')], [
    { set: 'sky', p0: [0, 0, 0], t0: [0, 0, 0], f0: 50, fn: (st, sd) => { flyer.spin(T); const x = st * 34; fly(flyer, x, 0, 0, Math.sin(T * 0.9) * 0.07, 0.02); E.puffs(sk.smoke, [x + 4, -0.4, 5.2], [-1, 0.05, 0], T, 0.9); const a = lerp(0.9, 2.4, st / sd); camS.p = [x + Math.cos(a) * 24 + 6, 4 + st * 0.6, Math.sin(a) * 26 + 2]; camS.t = [x + 1, 0.4, 0]; } },
    { set: 'air', p0: [-3, 6.5, -8], t0: [-3, 2.7, -28], p1: [6, 5.8, -9], t1: [6, 2.7, -28], f0: 54, fn: () => { parked.spin(T); } },
    { set: 'air', p0: [-14, 6, -15], t0: [-10, 6.4, -22], p1: [-9, 7.6, -14.5], t1: [-10, 6, -22], f0: 52, fn: () => { parked.spin(T); } },
    { set: 'air', p0: [-9, 3.2, -15], t0: [-3, 2.9, -21], p1: [8, 3.4, -15.5], t1: [4, 2.9, -21], f0: 50, fn: () => { parked.spin(T); } },
  ], T));
  // ===== L2: reforzar donde hay agujeros =====
  S.push((lt, d, T) => runShots(lt, d, [0, wt(2, 'perfecto'), wt(2, 'reforzaremos'), wt(2, 'donde')], [
    { set: 'room', ...orbit([0, 1.1, -1.2], 7.4, 5.8, -0.5, 0.5, 3.4, 2.8, 1.3, { f0: 50 }), fn: (st) => { tabModel.g.rotation.y = 0.4 + T * 0.35; place(g1, -2.8, 0, 1.8, { t: T, mood: 'smile', armR: [1.1, 1.0], talk: talk(T, 0.5) }); place(g2, 2.8, 0, 1.4, { t: T, mood: 'calm', flip: -1 }); place(g3, -0.4, 0, 2.6, { t: T, mood: 'smile', flip: -1 }); } },
    { set: 'room', ...orbit([-1.5, 0, 1.8], 3.6, 2.8, 0.35, -0.15, 1.5, 1.8, 1.7, { f0: 46 }), fn: (st) => { tabModel.g.rotation.y = 0.4 + T * 0.35; place(g1, -1.5, 0, 1.8, { t: T, mood: 'big', eyes: 'happy', armR: [2.6, 2.9], armL: [-0.3, -0.2], talk: talk(T, 0.5), bob: Math.abs(Math.sin(st * 7)) * -8 }); } },
    { set: 'air', ...orbit([-1.6, 0, 0], 7, 5.2, -0.7, 0.2, 1.8, 2.6, 2.2, { f0: 50 }), fn: (st) => { parked.spin(T); place(g2, -2.6, 0, 0, { t: T, mood: 'smile', armR: [1.4, 1.5], armL: [-0.3, -0.2], talk: talk(T, 0.5) }); place(g1, -0.6, 0, 0.3, { t: T, mood: 'big', flip: -1 }); } },
    { set: 'room', ...orbit([0, 1.5, -1.2], 2.9, 1.9, 0.5, -0.5, 2.6, 2.3, 1.45, { f0: 46 }), fn: () => { tabModel.g.rotation.y = 0.4 + T * 0.35; } },
  ], T));
  // ===== L3: Wald =====
  S.push((lt, d, T) => runShots(lt, d, [0, wt(3, 'no'), wt(3, 'blindar'), wt(3, 'ningún')], [
    { set: 'room', ...orbit([-1.5, 0, 1.8], 4.6, 3.2, 0.5, 0, 0.9, 1.5, 1.7, { f0: 52 }), fn: (st) => { place(wald, -1.5, 0, 1.8, { t: T, mood: 'calm', armR: [2.5, 2.9], armL: [-0.2, -0.1], talk: talk(T, 0.5), bob: -Math.max(0, Math.sin(st * 4)) * 5 }); place(g1, 1.4, 0, 1.4, { t: T, mood: 'smile', flip: -1 }); place(g2, 3.2, 0, 2.0, { t: T, mood: 'smile', flip: -1 }); } },
    { set: 'room', ...orbit([-1.5, 0, 1.8], 3.2, 2.4, 0.2, -0.2, 1.7, 1.8, 1.8, { f0: 46 }), fn: (st) => { place(wald, -1.5, 0, 1.8, { t: T, mood: 'mad', brow: 2, tilt: Math.sin(st * 9) * 0.05, armR: [1.9, 2.2], armL: [-0.7, -0.5], talk: talk(T), squash: Math.exp(-st * 6) * Math.sin(st * 24) * 0.04 }); } },
    { set: 'room', ...orbit([0, 1.7, -1.2], 3.4, 2.2, 0.5, -0.5, 2.4, 2.2, 1.5, { f0: 48 }), fn: (st) => { tabModel.g.rotation.y = 0.4 + T * 0.3; setRings(modelRings, T, easeOut(st / 0.5)); } },
    { set: 'air', p0: [5, 2.2, -10], t0: [5.8, 2.7, -22], p1: [8.5, 2.9, -13.5], t1: [5.8, 2.6, -22], f0: 52, fn: (st) => { parked.spin(T); setRings(bigRings, T, easeOut(st / 0.4)); } },
  ], T));
  // ===== L4: nadie lo entendía =====
  S.push((lt, d, T) => runShots(lt, d, [0, wt(4, 'Proteger'), wt(4, 'Eso')], [
    { set: 'room', ...orbit([0.4, 0, 1.8], 6.2, 4.8, -0.5, 0.4, 1.7, 1.5, 1.6, { f0: 50 }), fn: (st) => { const l = (k) => Math.abs(Math.sin(st * 8 + k)) * -8; place(g1, -1.4, 0, 1.6, { t: T, mood: 'big', eyes: 'happy', bob: l(0) }); place(g2, 1.2, 0, 1.8, { t: T, mood: 'big', eyes: 'happy', bob: l(1), flip: -1 }); place(g3, -0.1, 0, 2.8, { t: T, mood: 'big', eyes: 'happy', bob: l(2), flip: -1 }); place(wald, 3.2, 0, 2.0, { t: T, mood: 'worry', flip: -1, s: 0.9 }); } },
    { set: 'room', ...orbit([-0.2, 0, 1.8], 3.6, 2.6, -0.3, 0.2, 1.6, 1.7, 1.7, { f0: 44 }), fn: (st) => { place(g1, -0.2, 0, 1.8, { t: T, mood: 'o', eyes: 'wide', emote: 'q', emoteT: st / 0.3, armR: [1.2, 1.1], armL: [-1.2, -1.1], talk: talk(T, 0.4) }); } },
    { set: 'room', ...orbit([-0.5, 0, 1.8], 3.8, 2.7, 0.35, -0.2, 1.6, 1.8, 1.75, { f0: 46 }), fn: (st) => { place(g2, -0.5, 0, 1.8, { t: T, mood: 'mad', brow: 3, tilt: Math.sin(T * 7) * 0.04, armR: [2.2, 2.0], armL: [-2.2, -2.0], talk: talk(T) }); place(g3, 1.7, 0, 1.6, { t: T, mood: 'mad', flip: -1, tilt: -0.05 }); } },
  ], T));
  // ===== L5: la pregunta =====
  S.push((lt, d, T) => runShots(lt, d, [0, wt(5, 'dónde')], [
    { set: 'room', ...orbit([-1.7, 0, 1.8], 3.8, 2.7, 0.4, 0, 1.4, 1.8, 1.75, { f0: 46 }), fn: (st) => { place(wald, -1.7, 0, 1.8, { t: T, mood: 'calm', brow: -3, armR: [2.7, 3.0], armL: [-0.2, -0.1], talk: talk(T, 0.5) }); } },
    { set: 'air', p0: [-60, 1.3, 0.5], t0: [60, 2.2, 0], p1: [-8, 1.5, 0.5], t1: [60, 2.4, 0], f0: 52, fn: () => { parked.g.visible = false; } },
  ], T));
  // ===== L6: los que no volvieron =====
  S.push((lt, d, T) => runShots(lt, d, [0, wt(6, 'disparo'), wt(6, 'estrellaban'), wt(6, 'jamás')], [
    { set: 'room', ...orbit([0, 1.5, -1.2], 3.0, 1.9, 0.5, -0.6, 2.3, 2.1, 1.5, { f0: 46 }), fn: (st) => { tabModel.g.rotation.y = 0.4 + T * 0.3; } },
    { set: 'sky', p0: [0, 0, 0], t0: [0, 0, 0], f0: 50, fn: (st, sd) => { flyer.spin(T); const k = st / sd; const x = st * 30, y = -k * k * 40; fly(flyer, x, y, 0, 0.1 + k * 0.5, -0.1 - k * 0.5); E.puffs(sk.smoke, [x + 5.4, y + 0.4, 5.2], [-1, 0.1, 0], T, 0.7); sk.smoke.forEach((q) => q.material.color.set(0x222226)); camS.p = [x - 16, y + 6, 24]; camS.t = [x + 2, y - 2, 0]; } },
    { set: 'air', p0: [-6, 1.6, 8], t0: [24, 6, -30], p1: [-4, 2.4, 6], t1: [28, 5, -34], f0: 50, fn: (st, sd) => { parked.g.visible = false; place(g1, -3.0, 0, 3.6, { t: T, mood: 'o', eyes: 'wide', flip: -1, s: 0.95 }); place(pilot, -1.8, 0, 3.0, { t: T, mood: 'o', flip: -1, armL: [-1.0, -2.0], armR: [1.0, 2.0] }); const k = clamp01(st / (sd * 0.7)); lander.g.visible = k < 1; lander.gearVisible(false); lander.g.position.set(lerp(-60, 34, k), lerp(26, 2.4, k * k), -34); lander.g.rotation.order = 'YXZ'; lander.g.rotation.set(0, 0, -0.5 * k); if (k >= 1) fxBoom(st - sd * 0.7); camS.t = [30, lerp(14, 4, k), -34]; } },
    { set: 'air', p0: [30, 1.6, 12], t0: [-30, 6, -62], p1: [16, 3.4, 3], t1: [-30, 6, -62], f0: 52, fn: () => { parked.g.visible = false; } },
  ], T));
  // ===== L7: los agujeros marcan los que volvieron =====
  S.push((lt, d, T) => runShots(lt, d, [0, wt(7, 'Marcaban'), wt(7, 'volver')], [
    { set: 'air', p0: [-14, 3.4, -11], t0: [-4, 3.2, -21], p1: [10, 3.6, -11.5], t1: [4, 3.2, -21], f0: 50, fn: (st) => { parked.spin(T); bigIcons[0].visible = true; pulse(bigIcons[0], T, easeBack(st / 0.5)); bigIcons[0].position.set(-2, 1.6, 1.5); } },
    { set: 'air', p0: [20, 1.6, 7], t0: [10, 4, 0], p1: [-8, 2.6, 8], t1: [8, 3, 0], f0: 50, fn: (st, sd) => { parked.g.visible = false; const x = land(st, sd); camS.t = [x + 6, 3.4, 0]; } },
    { set: 'air', ...orbit([0, 0, 0], 6, 4.4, 0.5, -0.5, 1.7, 1.9, 1.6, { f0: 48 }), fn: (st) => { parked.spin(T); place(pilot, 0, 0, 0, { t: T, mood: 'big', eyes: 'happy', armR: [2.6, 2.9], armL: [-2.6, -2.9], bob: -Math.abs(Math.sin(st * 8)) * 18, squash: 0.05 * Math.abs(Math.sin(st * 8)) }); place(g1, -2.2, 0, -0.3, { t: T, mood: 'big' }); place(wald, 2.0, 0, -0.1, { t: T, mood: 'big', flip: -1, armR: [2.4, 2.8] }); } },
  ], T));
  // ===== L8: cierre =====
  S.push((lt, d, T) => runShots(lt, d, [0, wt(8, 'muchos'), wt(8, 'desde'), wt(8, 'pregúntate')], [
    { set: 'air', p0: [28, 3.2, -4], t0: [5, 2.8, -22], p1: [20, 2.6, -8], t1: [5, 2.8, -22], f0: 52, fn: (st) => { parked.spin(T); parked.holes.children.forEach((h) => (h.visible = false)); plates.forEach((q, i) => { q.visible = st > 0.2 + i * 0.25; q.scale.setScalar(Math.max(0.01, Math.min(1, easeBack((st - 0.2 - i * 0.25) / 0.3)))); }); } },
    { set: 'sky', p0: [0, 0, 0], t0: [0, 0, 0], f0: 52, fn: (st, sd) => { flyer.showHoles(0); flyer.spin(T); fl2.spin(T); fl3.spin(T); sk.smoke.forEach((q) => (q.visible = false)); const x = st * 30; fly(flyer, x, 0, 0, 0.03); fly(fl2, x - 24, 3, -26, 0.04); fly(fl3, x - 22, -3, 26, -0.04); camS.p = [x + 8 - st * 2, 3 + st * 0.6, 48 - st * 5]; camS.t = [x - 6, 0.5, 0]; } },
    { set: 'room', ...orbit([0, 0, 1.8], 4.6, 3.2, -0.4, 0.3, 1.6, 1.7, 1.7, { f0: 46 }), fn: (st) => { place(wald, 1.0, 0, 1.8, { t: T, mood: 'big', eyes: 'happy', flip: -1, armR: [2.5, 2.9], talk: talk(T, 0.5) }); place(g1, -1.0, 0, 2.0, { t: T, mood: 'big', eyes: 'happy', armL: [-2.3, -2.8], bob: Math.abs(Math.sin(st * 5)) * -6 }); } },
    { set: 'room', ...orbit([0, 0, 1.8], 3.4, 2.4, 0.25, -0.1, 1.5, 1.7, 1.75, { f0: 44 }), fn: (st) => { place(wald, 0, 0, 1.8, { t: T, mood: 'calm', brow: -3, armR: [2.7, 3.0], armL: [-0.2, -0.1], talk: talk(T, 0.4), emote: 'q', emoteT: st / 0.3 }); } },
  ], T));
  const wrap = (f) => (lt, d, T) => { crash.visible = false; parked.g.visible = true; lander.g.visible = false; lander.gearVisible(true); parked.showHoles(40); flyer.showHoles(40); flyer.g.visible = true; fl2.g.visible = false; fl3.g.visible = false; sk.smoke.forEach((q) => { q.visible = true; q.material.color.set(0x8a8a90); }); plates.forEach((q) => (q.visible = false)); bigIcons.forEach((q) => (q.visible = false)); setRings(bigRings, T, 0); setRings(modelRings, T, 0); f(lt, d, T); };
  return { scenes: S.map(wrap) };

  function fxBoom(a) { /* explosión simple con humo sobre el suelo */ const ph = clamp01(a / 3); sk.smoke.forEach((s, i) => { s.visible = false; }); crash.visible = true; crash.position.set(34, 4 + ph * 9, -34); crash.scale.setScalar(4 + ph * 22); crash.material.opacity = (1 - ph) * 0.9; }
}
