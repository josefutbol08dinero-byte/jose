export default function (L) {
  const { THREE, scene, mat, rbox, cyl, sph, cap, canvasTex, skyTex, spriteFrom, iconSprite, makeChar, setCam, clamp01, ease, lerp, blinkAt } = L;
  const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
  let seed = 7; const rnd = () => { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };

  // ---------- entorno ----------
  const env = new THREE.Group(); scene.add(env);
  {
    const sky = new THREE.Mesh(new THREE.PlaneGeometry(320, 140), new THREE.MeshBasicMaterial({ map: skyTex('#2a74d6', '#6db4f2', '#d6edfb') })); sky.position.set(0, 35, -70); env.add(sky);
    const ground = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), mat(0x86cf5e, 0.95)); ground.rotation.x = -Math.PI / 2; env.add(ground);
    const path = new THREE.Mesh(new THREE.PlaneGeometry(300, 2.6), mat(0xdcb67f, 0.95)); path.rotation.x = -Math.PI / 2; path.position.set(0, 0.01, 0.1); env.add(path);
    for (const [x, z, r, c] of [[-22, -38, 16, 0x6fbf55], [10, -42, 22, 0x5aae4a], [34, -36, 14, 0x76c75c], [-45, -30, 13, 0x5aae4a]]) {
      const h = sph(r, c, 32, 20); h.scale.y = 0.45; h.position.set(x, -r * 0.18, z); env.add(h);
    }
    const tree = (x, z, s) => {
      const g = new THREE.Group();
      const t = cyl(0.14 * s, 0.2 * s, 1.5 * s, 0x8a5a33, 12); t.position.y = 0.75 * s; g.add(t);
      for (const [dx, dy, r, c] of [[0, 1.9, 0.95, 0x3fa34d], [0.45, 1.55, 0.7, 0x58b857], [-0.45, 1.6, 0.72, 0x4bb050]]) { const f = sph(r * s, c); f.position.set(dx * s, dy * s, 0); g.add(f); }
      g.position.set(x, 0, z); env.add(g);
    };
    for (let i = 0; i < 26; i++) { const x = -16 + rnd() * 34, z = -4 - rnd() * 24; if (Math.abs(z) < 3 && Math.abs(x) < 3) continue; tree(x, z, 0.9 + rnd() * 0.8); }
    for (let i = 0; i < 6; i++) tree(-9 + i * 4 + rnd() * 2, -3.4 - rnd() * 1.5, 0.8 + rnd() * 0.4);
    for (let i = 0; i < 60; i++) {
      const x = -14 + rnd() * 28, z = -3 + rnd() * 5; if (Math.abs(z - 0.1) < 1.5) continue;
      const c = new THREE.Mesh(new THREE.ConeGeometry(0.06, 0.3 + rnd() * 0.2, 5), mat(rnd() > 0.5 ? 0x4aa84a : 0x62bd57, 0.9)); c.position.set(x, 0.15, z); c.rotation.z = (rnd() - 0.5) * 0.4; env.add(c);
    }
    for (let i = 0; i < 7; i++) { const r = sph(0.2 + rnd() * 0.25, 0x9aa3ad); r.scale.y = 0.65; r.position.set(-8 + rnd() * 16, 0.1, 1.5 + rnd() * 1.5); env.add(r); }
    for (const [x, y, s] of [[-16, 17, 2.2], [14, 21, 2.6], [-30, 24, 3], [30, 15, 2]]) {
      const cl = new THREE.Group();
      for (const [dx, dy, r] of [[0, 0, 1], [1.1, -0.2, 0.8], [-1.1, -0.2, 0.75], [0.4, 0.5, 0.7]]) { const b = sph(r, 0xffffff); b.position.set(dx, dy, 0); cl.add(b); }
      cl.position.set(x, y, -50); cl.scale.setScalar(s * 2); env.add(cl);
    }
  }

  // ---------- serpiente ----------
  function makeSnake(N = 42) {
    const g = new THREE.Group(); scene.add(g);
    const mA = mat(0x49b043, 0.5), mB = mat(0x2c8a3b, 0.5), mC = mat(0xf0e08a, 0.5);
    const segs = [];
    for (let i = 0; i < N; i++) {
      const u = i / (N - 1), r = u < 0.55 ? 0.1 : lerp(0.1, 0.022, (u - 0.55) / 0.45);
      const s = sph(r, i % 4 < 2 ? mA : mB, 14, 10); s.userData.r = r; g.add(s); segs.push(s);
    }
    const head = new THREE.Group(); g.add(head);
    const hm = sph(0.15, mA); hm.scale.set(1, 0.75, 1.4); head.add(hm);
    const sn = sph(0.085, mA); sn.position.set(0, -0.01, 0.2); sn.scale.set(1, 0.7, 1); head.add(sn);
    for (const s of [-1, 1]) {
      const e = sph(0.04, 0xfff3a0); e.position.set(s * 0.1, 0.07, 0.09); head.add(e);
      const p = sph(0.015, 0x111111); p.position.set(s * 0.115, 0.075, 0.115); p.scale.set(0.6, 1.3, 0.6); head.add(p);
    }
    const tongue = new THREE.Group(); tongue.position.set(0, -0.02, 0.27); head.add(tongue);
    for (const s of [-1, 1]) { const f = rbox(0.012, 0.006, 0.11, 0.003, 0xe0243a); f.position.set(s * 0.012, 0, 0.05); f.rotation.y = s * 0.28; tongue.add(f); }
    const api = {
      g, N, head, tongue,
      set(pts, t = 0) {
        segs.forEach((s, i) => { s.position.copy(pts[i]); const r = s.userData.r; s.scale.set(1, 1, 1.15); });
        head.position.copy(pts[0]);
        head.lookAt(pts[0].clone().add(pts[0].clone().sub(pts[2])));
        const f = Math.max(0, Math.sin(t * 9)) > 0.2 ? 1 : 0.001; tongue.scale.set(1, 1, f);
      },
      hide() { g.visible = false; }, show() { g.visible = true; },
    };
    return api;
  }
  function coilPts(N, cx, cz, H, rot = 0) {
    const pts = [];
    const coil = (j) => { const a = j * 0.34 + 0.3 + rot, r = 0.42 - j * 0.0085; return V3(cx + Math.cos(a) * r, 0.1 + j * 0.002, cz + Math.sin(a) * r * 0.85); };
    const P9 = coil(0), K = 11;
    for (let i = 0; i < N; i++) {
      if (i >= K) { pts.push(coil(i - K)); continue; }
      const u = (K - i) / K; const p = P9.clone().lerp(H, u);
      p.y += Math.sin(u * Math.PI) * 0.13; p.x += Math.sin(u * Math.PI * 2) * 0.04 * (1 - u); pts.push(p);
    }
    return pts;
  }
  function slitherPts(N, hx, hz, dx, dz, t) {
    const pts = []; const len = Math.hypot(dx, dz); dx /= len; dz /= len; const px = -dz, pz = dx;
    for (let i = 0; i < N; i++) {
      const off = Math.sin(t * 5 - i * 0.5) * 0.14 * Math.min(1, i / 4);
      pts.push(V3(hx - dx * i * 0.14 + px * off, 0.1 + (i === 0 ? 0.03 : 0), hz - dz * i * 0.14 + pz * off));
    }
    return pts;
  }
  const snake = makeSnake();

  // ---------- personajes ----------
  const hero = makeChar({ shirt: 0x2fb5a8, pants: 0xb9a47a, style: 'cap', shoes: 0x6b4a2b, collar: 0xe9f7f5 });
  scene.add(hero.g);
  const doctor = makeChar({ shirt: 0xffffff, pants: 0x6fa8dc, style: 'long', hair: 0x4a2a1a, skin: 0xe8b48c, shoes: 0xffffff, collar: 0x6fa8dc });
  scene.add(doctor.g);

  // brazo férula (en el brazo del héroe)
  const splint = cyl(0.035, 0.035, 0.7, 0x9a6b3a, 10); splint.position.set(0, -0.26, 0.11); hero.elbows[1].add(splint);
  const bands = [-0.12, -0.28, -0.44].map((y) => { const b = new THREE.Mesh(new THREE.TorusGeometry(0.095, 0.03, 10, 22), mat(0xffffff, 0.6)); b.rotation.x = Math.PI / 2; b.position.y = y; hero.elbows[1].add(b); return b; });
  const phoneMesh = rbox(0.13, 0.24, 0.02, 0.02, 0x20233a, 0.3); phoneMesh.position.set(0, -0.5, 0.09); hero.elbows[1].add(phoneMesh);

  const rock = sph(0.6, 0x9aa3ad, 24, 16); rock.scale.set(1.25, 0.62, 1.05); rock.position.set(0, 0.17, -0.1); scene.add(rock);

  // primer plano del brazo (escena 3)
  const closeArm = new THREE.Group(); scene.add(closeArm);
  const items = [];
  {
    const sk = mat(0xd99a72, 0.62);
    const fa = cap(0.19, 1.6, sk); fa.rotation.z = Math.PI / 2; fa.position.x = -0.8; closeArm.add(fa);
    const hand = sph(0.26, sk); hand.scale.set(1.2, 0.8, 1); hand.position.x = 0.5; closeArm.add(hand);
    for (let i = 0; i < 4; i++) { const f = cap(0.05, 0.26, sk); f.rotation.z = Math.PI / 2; f.position.set(0.88, -0.02 + (i - 1.5) * 0.095 * 1, 0.0); f.position.y = 0.06; f.position.z = (i - 1.5) * 0.1; closeArm.add(f); }
    const th = cap(0.055, 0.2, sk); th.rotation.z = 0.8; th.position.set(0.55, -0.1, 0.27); closeArm.add(th);
    for (const z of [-0.035, 0.035]) { const m = sph(0.018, 0xd01c2a); m.position.set(0.0, 0.185, z); closeArm.add(m); }
    const mk = (obj, key) => { obj.userData.key = key; closeArm.add(obj); items.push(obj); return obj; };
    const watch = new THREE.Group(); const strap = cyl(0.205, 0.205, 0.22, 0x232a38, 32); strap.rotation.z = Math.PI / 2; watch.add(strap);
    const face = rbox(0.2, 0.05, 0.2, 0.03, 0xdfe6ee, 0.3); face.position.y = 0.2; watch.add(face);
    const disp = new THREE.Mesh(new THREE.PlaneGeometry(0.15, 0.15), new THREE.MeshBasicMaterial({ color: 0x1b2a49 })); disp.rotation.x = -Math.PI / 2; disp.position.y = 0.226; watch.add(disp);
    watch.position.x = -0.55; mk(watch, 1);
    const br = new THREE.Mesh(new THREE.TorusGeometry(0.2, 0.04, 14, 36), mat(0xffc928, 0.3, 0.8)); br.rotation.y = Math.PI / 2; br.position.x = -1.0; mk(br, 2);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(0.056, 0.016, 12, 24), mat(0xffc928, 0.25, 0.9)); ring.rotation.y = Math.PI / 2; ring.position.set(0.8, 0.06, 0.1); mk(ring, 0);
  }
  closeArm.visible = false;

  // hospital + ambulancia
  const hosp = new THREE.Group(); scene.add(hosp);
  let amb;
  {
    const road = new THREE.Mesh(new THREE.PlaneGeometry(60, 3), mat(0x555d6b, 0.9)); road.rotation.x = -Math.PI / 2; road.position.set(0, 0.015, 1.8); hosp.add(road);
    for (let i = -12; i < 12; i++) { const d = new THREE.Mesh(new THREE.PlaneGeometry(0.8, 0.12), mat(0xf5f5f5)); d.rotation.x = -Math.PI / 2; d.position.set(i * 2.5, 0.02, 1.8); hosp.add(d); }
    const b = rbox(4.2, 3, 2.4, 0.1, 0xf4f6fa, 0.6); b.position.set(3.2, 1.5, -1.6); hosp.add(b);
    const roof = rbox(4.4, 0.2, 2.6, 0.06, 0x5aa0e0); roof.position.set(3.2, 3.05, -1.6); hosp.add(roof);
    const cr1 = rbox(0.9, 0.28, 0.06, 0.03, 0xe8362d); cr1.position.set(3.2, 2.45, -0.38); hosp.add(cr1);
    const cr2 = rbox(0.28, 0.9, 0.06, 0.03, 0xe8362d); cr2.position.set(3.2, 2.45, -0.38); hosp.add(cr2);
    const door = rbox(1.2, 1.7, 0.06, 0.05, new THREE.MeshStandardMaterial({ color: 0x9fd8ff, transparent: true, opacity: 0.7, roughness: 0.1 })); door.position.set(3.2, 0.9, -0.38); hosp.add(door);
    for (const x of [1.9, 4.5]) { const w = rbox(0.8, 0.9, 0.06, 0.05, 0x9fd8ff); w.position.set(x, 1.7, -0.38); hosp.add(w); }
    amb = new THREE.Group(); hosp.add(amb);
    const body = rbox(2.1, 1.1, 1.0, 0.12, 0xffffff, 0.5); body.position.set(0, 0.85, 0); amb.add(body);
    const cab = rbox(0.8, 0.85, 0.98, 0.12, 0xffffff, 0.5); cab.position.set(1.35, 0.72, 0); amb.add(cab);
    const win = rbox(0.5, 0.4, 0.99, 0.06, 0x9fd8ff, 0.2); win.position.set(1.42, 0.95, 0); amb.add(win);
    const st = rbox(2.12, 0.12, 1.02, 0.02, 0xe8362d); st.position.set(0, 0.8, 0); amb.add(st);
    const c1 = rbox(0.4, 0.12, 1.04, 0.02, 0xe8362d); c1.position.set(-0.3, 1.1, 0); amb.add(c1);
    const c2 = rbox(0.12, 0.4, 1.04, 0.02, 0xe8362d); c2.position.set(-0.3, 1.1, 0); amb.add(c2);
    for (const x of [-0.7, 1.2]) for (const z of [-0.5, 0.5]) { const w = cyl(0.26, 0.26, 0.2, 0x2a2f3a, 20); w.rotation.x = Math.PI / 2; w.position.set(x, 0.26, z); amb.add(w); }
    amb.userData.l1 = sph(0.12, new THREE.MeshBasicMaterial({ color: 0xff2a2a })); amb.userData.l1.position.set(0.2, 1.5, -0.25); amb.add(amb.userData.l1);
    amb.userData.l2 = sph(0.12, new THREE.MeshBasicMaterial({ color: 0x2a6bff })); amb.userData.l2.position.set(0.2, 1.5, 0.25); amb.add(amb.userData.l2);
    amb.rotation.y = 0;
  }
  hosp.visible = false;

  // tarjetas de mitos (escena 5)
  const cardGroup = new THREE.Group(); scene.add(cardGroup);
  const cards = [], xs = [];
  const cardDraw = (kind) => (g) => {
    g.fillStyle = '#ffffff'; g.beginPath(); g.roundRect(8, 8, 240, 240, 36); g.fill();
    g.lineWidth = 6; g.strokeStyle = '#d5dde8'; g.stroke();
    g.lineCap = 'round'; g.lineJoin = 'round';
    if (kind === 'mouth') {
      g.fillStyle = '#e8453c'; g.beginPath(); g.moveTo(52, 130); g.quadraticCurveTo(90, 80, 128, 104); g.quadraticCurveTo(166, 80, 204, 130); g.quadraticCurveTo(128, 200, 52, 130); g.fill();
      g.strokeStyle = '#a82820'; g.lineWidth = 6; g.beginPath(); g.moveTo(52, 130); g.quadraticCurveTo(128, 152, 204, 130); g.stroke();
      g.fillStyle = '#34b04a'; g.beginPath(); g.moveTo(128, 28); g.quadraticCurveTo(160, 66, 128, 80); g.quadraticCurveTo(96, 66, 128, 28); g.fill();
    } else if (kind === 'knife') {
      g.fillStyle = '#b9c4d1'; g.beginPath(); g.moveTo(48, 196); g.lineTo(168, 60); g.quadraticCurveTo(206, 46, 196, 92); g.lineTo(80, 208); g.closePath(); g.fill();
      g.fillStyle = '#8a5a33'; g.save(); g.translate(76, 196); g.rotate(-0.85); g.beginPath(); g.roundRect(-14, -8, 74, 40, 12); g.fill(); g.restore();
    } else if (kind === 'band') {
      g.fillStyle = '#d99a72'; g.beginPath(); g.roundRect(26, 92, 204, 72, 36); g.fill();
      g.fillStyle = '#e8362d'; g.fillRect(104, 82, 34, 92);
      g.strokeStyle = '#e8362d'; g.lineWidth = 12; g.beginPath(); g.moveTo(138, 128); g.lineTo(176, 70); g.moveTo(138, 128); g.lineTo(180, 184); g.stroke();
    }
  };
  ['mouth', 'knife', 'band'].forEach((k, i) => {
    const c = spriteFrom(cardDraw(k), 0.95); c.position.set(0, 1.95 - i * 1.05, 0); cardGroup.add(c); cards.push(c);
    const x = iconSprite('x', 0.46); x.position.set(0.5, 1.95 - i * 1.05 - 0.4, 0.1); cardGroup.add(x); xs.push(x);
  });
  cardGroup.visible = false;

  // iconos y fx
  const warn = iconSprite('warn', 0.55); scene.add(warn);
  const heart = iconSprite('heart', 0.5); scene.add(heart);
  const check = iconSprite('check', 0.55); scene.add(check);
  const flash = iconSprite('flash', 1); scene.add(flash);
  const arrow = new THREE.Group(); scene.add(arrow);
  { const sh = cyl(0.07, 0.07, 0.5, 0xffc928, 14); sh.position.y = 0.25; arrow.add(sh); const hd = new THREE.Mesh(new THREE.ConeGeometry(0.17, 0.3, 18), mat(0xffc928)); hd.rotation.x = Math.PI; hd.position.y = -0.1; arrow.add(hd); }
  const brackets = new THREE.Group(); scene.add(brackets);
  for (const [sx, sy] of [[-1, 1], [1, 1], [-1, -1], [1, -1]]) {
    const a = rbox(0.34, 0.045, 0.03, 0.01, 0xffffff); a.position.set(sx * 0.62, sy * 0.5, 0); const b = rbox(0.045, 0.34, 0.03, 0.01, 0xffffff); b.position.set(sx * 0.62 + (-sx) * 0.15 * 0 + sx * 0.0, sy * 0.5 - sy * 0.15, 0);
    a.position.x = sx * 0.62 - sx * 0.12 + 0; a.position.x = sx * 0.5; b.position.x = sx * 0.66; brackets.add(a, b);
  }

  function reset() {
    env.visible = true; scene.background = new THREE.Color(0xcfe9fb);
    hero.g.visible = true; hero.reset(); doctor.reset(); doctor.g.visible = false;
    splint.visible = false; bands.forEach((b) => (b.visible = false)); phoneMesh.visible = false; rock.visible = false;
    closeArm.visible = false; hosp.visible = false; cardGroup.visible = false;
    warn.visible = false; heart.visible = false; check.visible = false; flash.visible = false; arrow.visible = false; brackets.visible = false;
    snake.show();
  }
  const S = [];
  // 0 gancho: mordedura
  S.push((lt, d) => {
    const walkEnd = 2.0;
    const hx = lt < walkEnd ? lerp(-1.3, -0.05, ease(clamp01(lt / walkEnd))) : -0.05;
    hero.g.position.set(hx, 0, 0); hero.g.rotation.y = Math.PI / 2;
    if (lt < walkEnd) hero.walk(lt * 7, 0.55);
    else { hero.mood('worry'); const a = lt - walkEnd; hero.g.position.y = Math.max(0, Math.sin(a * 9)) * 0.12 * Math.exp(-a * 2); hero.arms.forEach((ar, i) => (ar.rotation.z = (i ? -1 : 1) * 1.1)); hero.blink(blinkAt(lt)); }
    const sway = Math.sin(lt * 1.7) * 0.03;
    let H = V3(0.62, 0.5 + sway, 0.18);
    if (lt > 1.85) { const k = clamp01((lt - 1.85) / 0.18); H = V3(lerp(0.62, hero.g.position.x + 0.14, ease(k)), lerp(0.5, 0.26, ease(k)), lerp(0.18, 0.04, ease(k))); if (lt > 2.2) { const r = clamp01((lt - 2.2) / 0.6); H = H.clone().lerp(V3(0.9, 0.5, 0.22), ease(r)); } }
    snake.set(coilPts(snake.N, 0.82, 0.15, H, lt * 0.04), lt);
    warn.visible = lt > 2.0; warn.position.set(hero.g.position.x, 2.35, 0.1); warn.scale.setScalar(0.55 + Math.sin(lt * 10) * 0.03);
    const sh = lt > 1.95 && lt < 2.3 ? 0.03 : 0;
    setCam([lerp(-0.4, -0.1, ease(clamp01(lt / d))) + Math.sin(lt * 80) * sh, 1.5, lerp(6.0, 5.2, ease(clamp01(lt / d)))], [0.0, 1.25, 0], 55);
  });
  // 1 alejarse
  S.push((lt, d) => {
    const k = ease(clamp01((lt - 0.5) / 2.8)); const x = lerp(-0.1, -2.5, k);
    hero.g.position.set(x, 0, 0); hero.g.rotation.y = Math.PI / 2; hero.mood(lt > 3.6 ? 'calm' : 'worry'); hero.blink(blinkAt(lt));
    if (lt > 0.5 && lt < 3.3) hero.walk(-lt * 6, 0.45);
    hero.arms.forEach((a, i) => { if (lt >= 3.3) a.rotation.z = (i ? -1 : 1) * 0.15; });
    const H = V3(0.62, 0.35 + Math.sin(lt * 1.5) * 0.03, 0.18);
    snake.set(coilPts(snake.N, 0.82, 0.15, H, lt * 0.05), lt);
    setCam([-0.8, 1.7, 7.6], [-0.8, 1.3, 0], 52);
    check.visible = lt > 4.2; check.position.set(-2.5, 2.4, 0); check.scale.setScalar(0.5 * clamp01((lt - 4.2) * 4));
  });
  // 2 calma + corazón
  S.push((lt, d) => {
    hero.g.position.set(0, 0, 0); hero.mood(lt > d * 0.45 ? 'calm' : 'worry'); hero.blink(blinkAt(lt));
    const br = Math.sin(lt * lerp(3.4, 1.4, clamp01(lt / d))) * 0.5 + 0.5;
    hero.torso.scale.set(1.08 * (1 + br * 0.05), 1 + br * 0.02, 0.8 * (1 + br * 0.05));
    hero.arms[1].rotation.set(-0.85, 0, -0.55); hero.elbows[1].rotation.x = -1.3;
    const f0 = 4.4, f1 = 1.2, T = d, ph = 2 * Math.PI * (f0 * lt + ((f1 - f0) * lt * lt) / (2 * T));
    const beat = Math.pow(Math.max(0, Math.sin(ph)), 3);
    heart.visible = true; heart.position.set(0.7, 2.35, 0.2); heart.scale.setScalar(0.42 + beat * 0.2);
    snake.hide();
    setCam([lerp(-0.4, 0.4, ease(clamp01(lt / d))), 1.45, lerp(4.0, 3.4, clamp01(lt / d))], [0.1, 1.35, 0], 50);
  });
  // 3 anillos y reloj
  S.push((lt, d) => {
    env.visible = false; scene.background = new THREE.Color(0xe6f3ff);
    hero.g.visible = false; snake.hide();
    closeArm.visible = true; closeArm.rotation.set(0, -0.3, 0.95); closeArm.position.set(-0.25, -0.5, 0);
    const times = [0.9, 2.0, 3.1];
    items.forEach((it) => {
      const t0 = times[it.userData.key], a = clamp01((lt - t0) / 0.6);
      if (it.userData.base === undefined) it.userData.base = it.position.clone();
      if (a <= 0) { it.visible = true; it.position.copy(it.userData.base); it.scale.setScalar(1); return; }
      it.visible = a < 1; const e = ease(a);
      it.position.set(it.userData.base.x + e * 0.4, it.userData.base.y + e * 1.3, it.userData.base.z + e * 1.4); it.scale.setScalar(1 - e * 0.9); it.rotation.z = e * 3;
    });
    check.visible = lt > 3.7; check.position.set(-0.9, 1.5, 0.5); check.scale.setScalar(0.5 * clamp01((lt - 3.7) * 4));
    setCam([lerp(-0.2, 0.2, ease(clamp01(lt / d))), 0.4, 5.2], [0, 0.2, 0], 50);
  });
  // 4 inmovilizar, por debajo del corazón
  S.push((lt, d) => {
    rock.visible = true; hero.g.position.set(0, 0.5, -0.1); hero.mood('calm'); hero.blink(blinkAt(lt));
    hero.legs.forEach((l) => (l.rotation.x = -1.5)); hero.knees.forEach((k) => (k.rotation.x = 1.5));
    hero.arms[0].rotation.z = 0.2; hero.arms[1].rotation.z = -0.12;
    splint.visible = lt > 0.5; bands.forEach((b, i) => (b.visible = lt > 1.2 + i * 0.8));
    heart.visible = true; heart.position.set(-0.45, 1.8, 0.4); heart.scale.setScalar(0.3 + Math.pow(Math.max(0, Math.sin(lt * 4)), 3) * 0.04);
    arrow.visible = lt > 4.2; arrow.position.set(-0.8, 1.35 + Math.sin(lt * 5) * 0.05, 0.5);
    snake.hide();
    setCam([lerp(1.2, 0.2, ease(clamp01(lt / d))), 1.3, 3.8], [0.05, 1.05, 0], 50);
  });
  // 5 mitos
  S.push((lt, d) => {
    env.visible = false; scene.background = new THREE.Color(0x1b3252); hero.g.visible = false; snake.hide();
    cardGroup.visible = true;
    const pop = (t0) => { const a = clamp01((lt - t0) / 0.35); return a <= 0 ? 0 : (1 + 0.15 * Math.sin(a * Math.PI)) * ease(a); };
    [0.08, 0.38, 0.66].forEach((f, i) => {
      const p = pop(d * f); cards[i].scale.set(0.95 * p + 0.0001, 0.95 * p + 0.0001, 1); cards[i].position.x = Math.sin(lt * 1.2 + i) * 0.03;
      const q = pop(d * f + 0.9); xs[i].scale.set(0.46 * q + 0.0001, 0.46 * q + 0.0001, 1);
    });
    setCam([0, 1.2, 4.0], [0, 1.2, 0], 50);
  });
  // 6 foto desde lejos
  S.push((lt, d) => {
    hero.g.position.set(-1.6, 0, 0.3); hero.g.rotation.y = Math.PI / 2 - 0.1; hero.mood('smile'); hero.blink(blinkAt(lt));
    hero.arms[1].rotation.set(-1.45, 0, -0.1); hero.elbows[1].rotation.x = -0.25; phoneMesh.visible = true; phoneMesh.rotation.x = Math.PI / 2 * 0;
    const H = V3(0.7, 0.45 + Math.sin(lt * 1.5) * 0.03, 0.3);
    snake.set(coilPts(snake.N, 1.0, 0.3, H, lt * 0.05), lt);
    const t0 = d * 0.55; brackets.visible = lt > d * 0.18; brackets.position.set(0.95, 0.45, 1.0); brackets.scale.setScalar(1 + Math.max(0, 0.15 - Math.abs(lt - t0)) * 0.5);
    const fl = lt - t0; flash.visible = fl > 0 && fl < 0.4; flash.position.set(-1.15, 1.3, 0.9); flash.scale.setScalar(0.4 + fl * 4);
    setCam([-0.3, 1.7, 7.6], [-0.3, 1.2, 0], 52);
    check.visible = lt > d * 0.7; check.position.set(0.95, 1.7, 0.3); check.scale.setScalar(0.5 * clamp01((lt - d * 0.7) * 4));
  });
  // 7 hospital
  S.push((lt, d) => {
    hosp.visible = true; snake.hide(); doctor.g.visible = true;
    const k = ease(clamp01(lt / 3.6)); amb.position.set(lerp(-7, -1.0, k), 0, 1.9);
    amb.userData.l1.visible = Math.floor(lt * 5) % 2 === 0; amb.userData.l2.visible = !amb.userData.l1.visible;
    doctor.g.position.set(2.2, 0, 0.05); doctor.g.rotation.y = -0.4; doctor.mood('smile'); doctor.blink(blinkAt(lt)); doctor.arms[0].rotation.set(-0.9, 0, 0.3);
    const arrive = clamp01((lt - 3.6) / 2.0); hero.g.position.set(lerp(-0.3, 1.4, ease(arrive)), 0, lerp(2.7, 0.4, ease(arrive))); hero.g.rotation.y = 0.6; hero.mood('smile'); hero.blink(blinkAt(lt));
    hero.g.visible = lt > 3.4; if (arrive > 0 && arrive < 1) hero.walk(lt * 6, 0.4);
    splint.visible = true; bands.forEach((b) => (b.visible = true));
    check.visible = lt > d * 0.8; check.position.set(1.8, 2.4, 0.3); check.scale.setScalar(0.5 * clamp01((lt - d * 0.8) * 4));
    const cx = lerp(-3.2, 0.7, ease(clamp01(lt / d)));
    setCam([cx, 1.6, 10.5], [cx, 1.0, 0], 52);
  });
  // 8 final
  S.push((lt, d) => {
    hero.g.position.set(0, 0, 0); hero.g.rotation.y = 0; hero.mood('smile'); hero.blink(blinkAt(lt));
    hero.g.position.y = Math.abs(Math.sin(lt * 3)) * 0.015;
    hero.arms[1].rotation.set(-2.1, 0, -0.2); hero.elbows[1].rotation.x = -0.6; hero.arms[0].rotation.z = 0.15;
    splint.visible = false;
    const sx = lerp(1.2, 7, clamp01(lt / (d * 0.95))); snake.set(slitherPts(snake.N, sx, -0.9, 1, -0.05, lt), lt);
    check.visible = lt > 0.6; check.position.set(0.8, 2.5, 0); check.scale.setScalar(0.5 * clamp01((lt - 0.6) * 3));
    const a = ease(clamp01(lt / d));
    setCam([lerp(-1.6, 1.6, a), 1.5, lerp(5.4, 4.8, a)], [0.4, 1.2, 0], 52);
  });
  return { scenes: S, reset };
}
