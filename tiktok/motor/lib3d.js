// Motor 3D low-poly para Shorts. Se carga después de three (window.THREE).
// Cada video define SHOTS en escenas3d.js usando estas utilidades (window.L).
(function () {
  const T = THREE;
  const L = (window.L = {});
  const W = 1080, H = 1920;

  // ---------- easing / utilidades ----------
  L.clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  L.ease = x => { x = L.clamp(x); return 1 - Math.pow(1 - x, 3); };
  L.inout = x => { x = L.clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  L.back = x => { x = L.clamp(x); const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
  L.lerp = (a, b, k) => a + (b - a) * k;
  L.v3 = (a, b, k) => [L.lerp(a[0], b[0], k), L.lerp(a[1], b[1], k), L.lerp(a[2], b[2], k)];
  let seed = 7; L.rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  L.seed = s => { seed = s; };

  // ---------- renderer ----------
  const r = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  r.setSize(W, H); r.setPixelRatio(1);
  r.shadowMap.enabled = true; r.shadowMap.type = T.PCFSoftShadowMap;
  r.outputColorSpace = T.SRGBColorSpace; r.toneMapping = T.NeutralToneMapping; r.toneMappingExposure = 1.12;
  document.getElementById('wrap').prepend(r.domElement);
  L.renderer = r;
  // HQ: window.HQ = {ao:true, round:true} en escenas3d.js (antes de crear objetos)
  let comp = null, rp = null, ao = null;
  L.render = (scene, cam) => {
    const hq = window.HQ || {};
    if (!hq.ao) return r.render(scene, cam);
    if (!comp) { const P = window.PP; comp = new P.EffectComposer(r); rp = new P.RenderPass(scene, cam); comp.addPass(rp); ao = new P.GTAOPass(scene, cam, W / 2, H / 2); ao.updateGtaoMaterial({ radius: hq.aoRadius || .6, distanceFallOff: 1, thickness: 1, scale: 1 }); ao.blendIntensity = hq.aoStrength || 1; comp.addPass(ao); comp.addPass(new P.OutputPass()); }
    rp.scene = ao.scene = scene; rp.camera = ao.camera = cam; comp.render();
  };

  // ---------- materiales / primitivas ----------
  const mats = {};
  L.mat = (c, o = {}) => {
    const k = c + JSON.stringify(o);
    return mats[k] || (mats[k] = new T.MeshStandardMaterial(Object.assign({ color: c, flatShading: !(window.HQ || {}).round, roughness: .9, metalness: 0 }, o)));
  };
  const sh = m => { m.castShadow = true; m.receiveShadow = true; return m; };
  L.box = (w, h, d, c, x, y, z, p) => { const hq = window.HQ || {}; const m = sh(new T.Mesh(hq.round && Math.min(w, h, d) > .05 ? new window.PP.RoundedBoxGeometry(w, h, d, 2, Math.min(w, h, d) * (hq.round === true ? .12 : hq.round)) : new T.BoxGeometry(w, h, d), typeof c === 'string' ? L.mat(c) : c)); m.position.set(x, y, z); p && p.add(m); return m; };
  L.cyl = (rt, rb, h, seg, c, x, y, z, p) => { const m = sh(new T.Mesh(new T.CylinderGeometry(rt, rb, h, seg), typeof c === 'string' ? L.mat(c) : c)); m.position.set(x, y, z); p && p.add(m); return m; };
  L.ball = (rad, det, c, x, y, z, p) => { const m = sh(new T.Mesh(new T.IcosahedronGeometry(rad, det), typeof c === 'string' ? L.mat(c) : c)); m.position.set(x, y, z); p && p.add(m); return m; };
  L.group = (x = 0, y = 0, z = 0, p) => { const g = new T.Group(); g.position.set(x, y, z); p && p.add(g); return g; };

  // textura de texto (letreros)
  L.textTex = (text, o = {}) => {
    const c = document.createElement('canvas'); c.width = o.w || 1024; c.height = o.h || 256;
    const g = c.getContext('2d');
    if (o.bg) { g.fillStyle = o.bg; g.fillRect(0, 0, c.width, c.height); }
    if (o.draw) o.draw(g, c);
    g.fillStyle = o.fg || '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle';
    let fs = o.size || c.height * .62; g.font = `${o.weight || 900} ${fs}px Mont`;
    while (g.measureText(text).width > c.width * .9 && fs > 10) { fs -= 4; g.font = `${o.weight || 900} ${fs}px Mont`; }
    if (o.stroke) { g.lineWidth = o.stroke; g.strokeStyle = o.strokeColor || '#000'; g.strokeText(text, c.width / 2, c.height / 2 + fs * .04); }
    g.fillText(text, c.width / 2, c.height / 2 + fs * .04);
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; return t;
  };
  L.plane = (w, h, tex, x, y, z, p, o = {}) => {
    const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshStandardMaterial({ map: tex, transparent: !!o.transparent, roughness: 1, emissive: o.glow ? new T.Color('#ffffff') : new T.Color('#000'), emissiveMap: o.glow ? tex : null, emissiveIntensity: o.glow || 0 }));
    m.position.set(x, y, z); m.receiveShadow = !o.glow; p && p.add(m); return m;
  };

  // ---------- escena base ----------
  L.stage = (o = {}) => {
    const s = new T.Scene();
    s.background = new T.Color(o.sky || '#8ec9f2');
    if (o.fog !== false) s.fog = new T.Fog(o.fogColor || o.sky || '#bfe2f7', o.fogNear || 40, o.fogFar || 110);
    const hemi = new T.HemisphereLight(o.hemiSky || '#ffffff', o.hemiGround || '#d9c3a0', o.hemi ?? 2.1); s.add(hemi);
    const sun = new T.DirectionalLight(o.sunColor || '#fff3df', o.sun ?? 2.6);
    const sp = o.sunPos || [-8, 14, 9]; sun.position.set(...sp); sun.castShadow = true;
    sun.shadow.mapSize.set(2048, 2048); const e = o.shadowExtent || 16;
    Object.assign(sun.shadow.camera, { left: -e, right: e, top: e, bottom: -e, near: .5, far: 80 });
    sun.shadow.bias = -0.0004; sun.shadow.radius = 5; sun.shadow.normalBias = 0.02;
    if (o.sunTarget) sun.target.position.set(...o.sunTarget); s.add(sun); s.add(sun.target);
    const cam = new T.PerspectiveCamera(o.fov || 40, W / H, .1, 400);
    if (o.ground !== false) L.box(o.groundSize || 300, .2, o.groundSize || 300, o.ground || '#9fd46a', 0, -.1, 0, s);
    return { scene: s, cam, sun, hemi };
  };

  // movimiento de cámara: keys = [[t, pos, look], ...] en segundos locales
  L.camPath = (cam, keys, t, shake = 0) => {
    let i = 0; while (i < keys.length - 2 && t > keys[i + 1][0]) i++;
    const a = keys[i], b = keys[Math.min(i + 1, keys.length - 1)];
    const k = b[0] === a[0] ? 1 : L.inout((t - a[0]) / (b[0] - a[0]));
    const p = L.v3(a[1], b[1], k), l = L.v3(a[2], b[2], k);
    if (shake) { p[0] += Math.sin(t * 61) * shake; p[1] += Math.sin(t * 47 + 1) * shake; }
    cam.position.set(...p); cam.lookAt(...l);
    if (a[3] || b[3]) { cam.fov = L.lerp(a[3] || 40, b[3] || 40, k); cam.updateProjectionMatrix(); }
  };

  // ---------- caras ----------
  const faceCache = {};
  function drawFace(skin, mood, o) {
    const k = [skin, mood, o.glasses, o.beard, o.lips, o.mustache].join('|'); if (faceCache[k]) return faceCache[k];
    const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d');
    g.fillStyle = skin; g.fillRect(0, 0, 256, 256);
    const ink = '#1d1411'; g.lineCap = 'round'; g.lineJoin = 'round';
    const eye = (x, y, rx, ry, px, py, pr) => { g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill(); g.lineWidth = 5; g.strokeStyle = ink; g.stroke(); g.fillStyle = ink; g.beginPath(); g.ellipse(x + px, y + py, pr, pr * 1.25, 0, 0, 7); g.fill(); };
    const brow = (x1, y1, x2, y2, w = 9) => { g.lineWidth = w; g.strokeStyle = ink; g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2, y2); g.stroke(); };
    const L_ = 94, R_ = 162, EY = 118;
    // ojos
    if (mood === 'laugh' || mood === 'blink' || mood === 'proud') {
      g.lineWidth = 7; g.strokeStyle = ink;
      for (const x of [L_, R_]) { g.beginPath(); if (mood === 'blink') { g.moveTo(x - 18, EY + 4); g.lineTo(x + 18, EY + 4); } else g.arc(x, EY + 12, 18, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); }
    } else if (mood === 'shock') { eye(L_, EY, 24, 30, 0, 0, 7); eye(R_, EY, 24, 30, 0, 0, 7); }
    else if (mood === 'side') { eye(L_, EY, 20, 25, 8, 2, 10); eye(R_, EY, 20, 25, 8, 2, 10); }
    else { eye(L_, EY, 20, 25, 2, 4, 10); eye(R_, EY, 20, 25, 2, 4, 10); }
    // cejas
    const B = EY - 42;
    if (mood === 'angry') { brow(L_ - 24, B - 6, L_ + 20, B + 10); brow(R_ + 24, B - 6, R_ - 20, B + 10); }
    else if (mood === 'sad' || mood === 'worried') { brow(L_ - 22, B + 8, L_ + 20, B - 6); brow(R_ + 22, B + 8, R_ - 20, B - 6); }
    else if (mood === 'shock' || mood === 'laugh') { brow(L_ - 20, B - 12, L_ + 18, B - 16); brow(R_ - 18, B - 16, R_ + 20, B - 12); }
    else if (mood === 'smug') { brow(L_ - 20, B - 2, L_ + 18, B - 2); brow(R_ - 18, B - 16, R_ + 20, B - 8); }
    else { brow(L_ - 20, B, L_ + 18, B - 4); brow(R_ - 18, B - 4, R_ + 20, B); }
    // nariz
    g.lineWidth = 4; g.strokeStyle = 'rgba(60,30,20,.45)'; g.beginPath(); g.moveTo(128, 132); g.lineTo(124, 160); g.lineTo(134, 162); g.stroke();
    // boca
    const MY = 196; g.strokeStyle = '#5a2418'; g.fillStyle = '#5a1a14';
    if (mood === 'laugh') { g.beginPath(); g.moveTo(92, MY - 14); g.quadraticCurveTo(128, MY - 8, 164, MY - 14); g.quadraticCurveTo(160, MY + 36, 128, MY + 38); g.quadraticCurveTo(96, MY + 36, 92, MY - 14); g.fill(); g.fillStyle = '#fff'; g.fillRect(100, MY - 12, 56, 9); g.fillStyle = '#d9605a'; g.beginPath(); g.ellipse(128, MY + 26, 18, 9, 0, 0, 7); g.fill(); }
    else if (mood === 'happy' || mood === 'proud') { g.lineWidth = 7; g.beginPath(); g.arc(128, MY - 22, 30, Math.PI * .2, Math.PI * .8); g.stroke(); }
    else if (mood === 'smug') { g.lineWidth = 7; g.beginPath(); g.moveTo(104, MY); g.quadraticCurveTo(140, MY + 6, 158, MY - 12); g.stroke(); }
    else if (mood === 'shock') { g.beginPath(); g.ellipse(128, MY + 2, 15, 21, 0, 0, 7); g.fill(); }
    else if (mood === 'sad' || mood === 'worried') { g.lineWidth = 7; g.beginPath(); g.arc(128, MY + 22, 24, Math.PI * 1.2, Math.PI * 1.8); g.stroke(); }
    else if (mood === 'angry') { g.lineWidth = 7; g.beginPath(); g.moveTo(106, MY + 4); g.lineTo(150, MY + 4); g.stroke(); }
    else { g.lineWidth = 6; g.beginPath(); g.moveTo(112, MY); g.lineTo(144, MY); g.stroke(); }
    // mejillas
    g.fillStyle = 'rgba(235,110,100,.28)'; g.beginPath(); g.arc(62, 166, 16, 0, 7); g.fill(); g.beginPath(); g.arc(194, 166, 16, 0, 7); g.fill();
    if (o.glasses) { g.lineWidth = 6; g.strokeStyle = '#222'; g.strokeRect(L_ - 30, EY - 28, 60, 54); g.strokeRect(R_ - 30, EY - 28, 60, 54); g.beginPath(); g.moveTo(L_ + 30, EY - 8); g.lineTo(R_ - 30, EY - 8); g.stroke(); }
    if (o.beard) { g.fillStyle = o.beard; g.globalAlpha = .9; g.beginPath(); g.moveTo(40, 160); g.quadraticCurveTo(128, 280, 216, 160); g.lineTo(216, 256); g.lineTo(40, 256); g.fill(); g.globalAlpha = 1; if (mood === 'laugh') { g.fillStyle = '#5a1a14'; g.beginPath(); g.ellipse(128, MY + 12, 30, 20, 0, 0, 7); g.fill(); } }
    if (o.mustache) { g.fillStyle = o.mustache; g.beginPath(); g.moveTo(84, MY - 14); g.quadraticCurveTo(128, MY - 34, 172, MY - 14); g.lineTo(178, MY - 2); g.quadraticCurveTo(128, MY - 18, 78, MY - 2); g.fill(); }
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace;
    return (faceCache[k] = new T.MeshStandardMaterial({ map: t, flatShading: true, roughness: .9 }));
  }

  // ---------- personaje ----------
  // o: skin, shirt, pants, shoes, hair, hairStyle(short|long|bald|bun|none), suit(color), tie, glasses, beard, sleeves('short'|'long'|'puff'), skirt
  // ---- Short 10 / 11 ----
  L.dog = (p, s = 1, c = '#e3b07a', o = {}) => {
    const g = L.group(0, 0, 0, p); const b = L.group(0, 0, 0, g); b.scale.setScalar(s); const cream = o.belly || '#f6ead8';
    L.box(.9, .8, 1.7, c, 0, 1.05, 0, b); L.box(.8, .3, 1.4, cream, 0, .72, .05, b);
    const head = L.group(0, 1.55, .95, b); L.box(.8, .7, .7, c, 0, 0, 0, head); L.box(.5, .38, .45, cream, 0, -.12, .5, head); L.box(.18, .14, .1, '#1b1b1b', 0, -.02, .74, head);
    for (const k of [-1, 1]) { const e = new THREE.Mesh(new THREE.ConeGeometry(.17, .38, 4), L.mat(c)); e.position.set(k * .25, .48, -.05); e.rotation.y = Math.PI / 4; e.castShadow = true; head.add(e); }
    eyes(head, 0, .12, .36, .2, .07);
    const tail = L.group(0, 1.35, -.85, b); const tl = L.box(.2, .2, .6, c, 0, .2, -.1, tail); tail.rotation.x = -1.1;
    const lg = legs4(b, .3, .6, .7, .22, c);
    g.userData = { head, tail, legs: lg, body: b };
    g.userData.update = (t, q = {}) => { const w = q.walk ? Math.sin(t * 9) * .5 : 0; lg.forEach((l, i) => l.rotation.x = (i % 3 === 0 ? 1 : -1) * w); b.position.y = q.walk ? Math.abs(Math.sin(t * 9)) * .05 : Math.sin(t * 2) * .015; tail.rotation.z = q.wag ? Math.sin(t * 14) * .5 : 0; head.rotation.y = q.look || 0; head.rotation.x = q.down ? .35 : (q.up ? -.25 : 0); if (q.sit) { b.rotation.x = -.45; b.position.y -= .2; lg[0].rotation.x = lg[1].rotation.x = 1.2; } else b.rotation.x = 0; };
    return g;
  };
  L.train = (p, c = '#2e7d4f', cars = 2) => { const g = L.group(0, 0, 0, p); for (let i = 0; i < cars; i++) { const k = L.group(0, 0, -i * 9.2, g); L.box(3, 3.2, 9, c, 0, 2.1, 0, k); L.box(3.05, .5, 9.05, '#f2e6c9', 0, 3.1, 0, k); for (let j = -3; j <= 3; j++) L.box(.06, .8, 1, '#bfe3f7', 1.53, 2.7, j * 1.2, k); L.box(.06, 2, 1.1, '#1c3a2a', 1.53, 1.6, 3.6, k); for (const z of [-3, 3]) for (const x of [-1.1, 1.1]) { const w = L.cyl(.4, .4, .2, 10, '#222', x, .45, z, k); w.rotation.z = Math.PI / 2; } } return g; };
  L.station = (p, name = 'SHIBUYA') => { const g = L.group(0, 0, 0, p); L.box(16, .8, 5, '#9aa3ad', 0, .4, 0, g); L.box(16, .15, 5.2, '#d9d2c3', 0, .85, 0, g); for (const x of [-6, 0, 6]) L.box(.3, 4, .3, '#5b3a26', x, 2.9, -1.8, g); L.box(17, .3, 5.6, '#7a4e2d', 0, 5, -.4, g); const roof = L.box(17, .4, 6, '#3d4b5c', 0, 5.4, -.4, g); roof.rotation.x = .08; L.box(.15, 1.6, .15, '#333', 3, 3.7, 1.9, g); L.plane(3, .8, L.textTex(name, { w: 900, h: 240, fg: '#fff', bg: '#1d4e89' }), 3, 4.4, 1.95, g); return g; };
  L.rails = (p, z = 4, len = 80) => { for (const x of [-.75, .75]) L.box(.12, .12, len, '#6b6f78', x, .08, 0, L.group(0, 0, z, p)); const g = L.group(0, 0, z, p); for (let i = -len / 2; i < len / 2; i += 1.4) L.box(2.4, .08, .3, '#5b3a26', 0, .02, i, g); return g; };
  L.burger = (p, s = 1) => { const g = L.group(0, 0, 0, p); g.scale.setScalar(s); L.cyl(.9, .95, .3, 14, '#d9a14e', 0, .15, 0, g); L.cyl(1, 1, .25, 14, '#6b3a1f', 0, .42, 0, g); L.cyl(1.02, 1.02, .08, 14, '#f6c400', 0, .58, 0, g); L.cyl(1.05, 1.05, .06, 14, '#4caf50', 0, .65, 0, g); const top = L.ball(.95, 1, '#e0a24f', 0, .7, 0, g); top.scale.y = .55; return g; };
  L.mcd = (p, sign = "McDONALD'S") => { const g = L.group(0, 0, 0, p); L.box(8, 3.6, 5, '#f4f1ea', 0, 1.8, 0, g); L.box(8.2, .6, 5.2, '#d32f2f', 0, 3.9, 0, g); L.box(6.5, 1.8, .1, '#bfe3f7', 0, 1.9, 2.52, g); for (const k of [-1, 1]) { const a = new THREE.Mesh(new THREE.TorusGeometry(1.2, .22, 6, 12, Math.PI), L.mat('#f6c400', { emissive: '#f6c400', emissiveIntensity: .3 })); a.position.set(k * 4.6, 3.6, 0); a.scale.y = 2.2; a.castShadow = true; g.add(a); } L.plane(5, .8, L.textTex(sign, { w: 1100, h: 180, fg: '#fff', bg: '#d32f2f' }), 0, 3.9, 2.62, g); return g; };
  L.person = (o = {}) => {
    const skin = o.skin || '#e3b48c', shirt = o.shirt || '#e5533d', pants = o.pants || '#2c3558', shoes = o.shoes || '#2a2a2a', hair = o.hair || '#2a1c14';
    const jacket = o.suit || shirt;
    const root = new T.Group(); const body = L.group(0, 0, 0, root);
    const legs = [];
    for (const s of [-.24, .24]) {
      const lg = L.group(s, 1.3, 0, body);
      L.box(.36, 1.25, .38, o.skirt && false ? shirt : pants, 0, -.62, 0, lg);
      L.box(.4, .18, .55, shoes, 0, -1.2, .07, lg);
      legs.push(lg);
    }
    if (o.skirt) L.box(1.2, .7, .7, o.skirt, 0, 1.15, 0, body);
    const torso = L.box(1.12, 1.38, .64, jacket, 0, 1.98, 0, body);
    if (o.suit) { L.box(.36, 1.2, .02, '#f4f4f4', 0, 2.06, .33, body); L.box(.13, .9, .03, o.tie || '#c0392b', 0, 2.08, .345, body); }
    if (o.apron) L.box(.9, 1.0, .03, o.apron, 0, 1.8, .335, body);
    if (o.logo) { const p = L.plane(.62, .3, o.logo, .25, 2.35, .325, body); p.material.transparent = true; }
    const arms = [];
    for (const s of [-1, 1]) {
      const a = L.group(s * .72, 2.55, 0, body);
      if (o.sleeves === 'puff') L.ball(.34, 0, jacket, 0, -.08, 0, a);
      else L.box(.36, o.sleeves === 'short' ? .5 : .85, .38, jacket, 0, o.sleeves === 'short' ? -.2 : -.38, 0, a);
      const fore = L.group(0, o.sleeves === 'short' ? -.45 : -.75, 0, a);
      if (o.sleeves !== 'short' && o.sleeves !== 'puff') L.box(.28, .35, .3, skin, 0, -.15, 0, fore);
      else L.box(.27, .7, .29, skin, 0, -.32, 0, fore);
      L.box(.3, .3, .3, skin, 0, o.sleeves === 'short' || o.sleeves === 'puff' ? -.75 : -.42, 0, fore);
      a.userData.fore = fore; arms.push(a);
    }
    L.box(.34, .2, .34, skin, 0, 2.72, 0, body);
    const head = L.group(0, 2.78, 0, body);
    const fm = drawFace(skin, 'neutral', o);
    const hmats = [L.mat(skin), L.mat(skin), L.mat(skin), L.mat(skin), fm, L.mat(skin)];
    const hm = sh(new T.Mesh((window.HQ || {}).round ? new window.PP.RoundedBoxGeometry(.92, 1.02, .84, 3, .1) : new T.BoxGeometry(.92, 1.02, .84), hmats)); hm.position.y = .52; head.add(hm);
    const hs = o.hairStyle || 'short';
    if (hs !== 'none') {
      if (hs !== 'bald') L.box(.98, .22, .9, hair, 0, 1.1, -.01, head);
      if (hs === 'bald') { L.box(.1, .45, .5, hair, -.5, .72, -.1, head); L.box(.1, .45, .5, hair, .5, .72, -.1, head); L.box(.96, .4, .12, hair, 0, .7, -.45, head); }
      if (hs === 'short' || hs === 'bun') { L.box(.1, .5, .82, hair, -.5, .82, -.04, head); L.box(.1, .5, .82, hair, .5, .82, -.04, head); L.box(.96, .9, .12, hair, 0, .66, -.46, head); }
      if (hs === 'long') { L.box(.14, 1.3, .8, hair, -.52, .5, -.08, head); L.box(.14, 1.3, .8, hair, .52, .5, -.08, head); L.box(1.0, 1.4, .16, hair, 0, .45, -.48, head); }
      if (hs === 'bun') L.ball(.3, 0, hair, 0, 1.3, -.3, head);
      if (o.fringe !== false && hs !== 'bald') L.box(.92, .16, .1, hair, 0, .98, .43, head);
    }
    if (o.cap) { L.box(1.0, .25, .95, o.cap, 0, 1.12, 0, head); L.box(.9, .06, .45, o.cap, 0, 1.0, .6, head); }
    root.scale.setScalar(o.scale || 1);
    const P = { root, body, legs, arms, head, headMesh: hm, o, mood: 'neutral' };
    P.face = m => { if (P.mood !== m) { hmats[4] = drawFace(skin, m, o); hm.material = hmats; P.mood = m; } };
    // pose: valores en radianes; a = {lx,lz,rx,rz,lf,rf} (hombro x/z, antebrazo)
    P.pose = (a = {}) => {
      arms[0].rotation.set(a.lx || 0, 0, -(a.lz ?? .08)); arms[1].rotation.set(a.rx || 0, 0, (a.rz ?? .08));
      arms[0].userData.fore.rotation.x = a.lf || 0; arms[1].userData.fore.rotation.x = a.rf || 0;
    };
    // animación por tiempo: st = {walk, talk, laugh, blinkSeed, mood}
    P.update = (t, st = {}) => {
      const blink = ((t + (st.seed || 0) * 1.37) % 3.3) < .12;
      P.face(blink && !['laugh', 'proud'].includes(st.mood) ? 'blink' : (st.mood || 'neutral'));
      body.position.y = Math.sin(t * 2.2 + (st.seed || 0)) * .012; head.rotation.set(0, 0, 0);
      if (st.walk) {
        const w = t * (st.speed || 7);
        legs[0].rotation.x = Math.sin(w) * .55; legs[1].rotation.x = -Math.sin(w) * .55;
        arms[0].rotation.x = -Math.sin(w) * .45; arms[1].rotation.x = Math.sin(w) * .45;
        body.position.y = Math.abs(Math.cos(w)) * .08;
      } else { legs[0].rotation.x = legs[1].rotation.x = 0; }
      if (st.laugh) { body.position.y += Math.abs(Math.sin(t * 16)) * .06; head.rotation.x = -.18 + Math.sin(t * 16) * .06; body.rotation.z = Math.sin(t * 8) * .02; }
      if (st.talk) head.rotation.x = Math.sin(t * 9) * .035;
      if (st.look) head.rotation.y = st.look;
      if (st.nod) head.rotation.x = Math.sin(t * 6) * .1;
      if (st.shake) head.rotation.y = Math.sin(t * 10) * .25;
    };
    P.pose({});
    return P;
  };

  // ---------- props ----------
  L.tree = (x, z, s = 1, p, c = '#4f9d3a') => { const g = L.group(x, 0, z, p); L.box(.35 * s, 2.4 * s, .35 * s, '#7a4e2d', 0, 1.2 * s, 0, g); const b = L.ball(1.5 * s, 1, c, 0, 3.4 * s, 0, g); b.scale.y = 1.08; return g; };
  L.pine = (x, z, s = 1, p) => { const g = L.group(x, 0, z, p); L.box(.35 * s, 1.4 * s, .35 * s, '#6b4226', 0, .7 * s, 0, g); for (let i = 0; i < 3; i++) L.cyl(0, (1.5 - i * .35) * s, 1.8 * s, 7, i % 2 ? '#2f6b3b' : '#357a42', 0, (1.9 + i * 1.0) * s, 0, g); return g; };
  L.cloud = (x, y, z, s = 1, p) => { const g = L.group(x, y, z, p); const m = L.mat('#ffffff', { roughness: 1, emissive: '#ffffff', emissiveIntensity: .35 }); [[0, 0, 0, 1.6], [1.6, -.2, .2, 1.2], [-1.6, -.3, 0, 1.1], [.6, .7, -.2, 1.1]].forEach(([a, b, c, r]) => { const m2 = new T.Mesh(new T.IcosahedronGeometry(r * s, 1), m); m2.position.set(a * s, b * s, c * s); g.add(m2); }); g.scale.y = .6; return g; };
  L.clouds = (p, n = 6, y = 18, spread = 60, z = -40) => { for (let i = 0; i < n; i++) L.cloud((L.rnd() - .5) * spread, y + L.rnd() * 6, z - L.rnd() * 20, 1.4 + L.rnd() * 1.2, p); };
  L.car = (x, z, c, p, ry = 0) => { const g = L.group(x, 0, z, p); g.rotation.y = ry; L.box(2, .7, 4, c, 0, .65, 0, g); L.box(1.8, .6, 2.1, c, 0, 1.25, -.2, g); L.box(1.82, .45, 1.9, '#bfe3f7', 0, 1.25, -.2, g).material = L.mat('#a9d6f0', { roughness: .3 }); for (const [a, b] of [[-1, 1.3], [1, 1.3], [-1, -1.3], [1, -1.3]]) { const w = L.cyl(.38, .38, .3, 10, '#222', a * .95, .38, b, g); w.rotation.z = Math.PI / 2; } return g; };
  L.vhs = (x, y, z, c, p) => L.box(.42, .62, .12, c, x, y, z, p);
  L.shelf = (x, z, w, p, ry = 0, rows = 4) => { const g = L.group(x, 0, z, p); g.rotation.y = ry; L.box(w, 3.6, .5, '#e9e2d4', 0, 1.8, -.2, g); const cols = ['#e74c3c', '#f1c40f', '#3498db', '#2ecc71', '#9b59b6', '#e67e22', '#1abc9c', '#ecf0f1', '#34495e']; for (let r2 = 0; r2 < rows; r2++) { const y = .5 + r2 * .85; L.box(w, .08, .7, '#c9b99a', 0, y, 0, g); let xx = -w / 2 + .3; while (xx < w / 2 - .3) { L.vhs(xx, y + .36, .05, cols[(L.rnd() * cols.length) | 0], g); xx += .48; } } return g; };
  L.money = (x, y, z, p, s = 1) => { const g = L.group(x, y, z, p); L.box(1.2 * s, .35 * s, .6 * s, '#5cae5a', 0, .175 * s, 0, g); L.box(.25 * s, .37 * s, .62 * s, '#e8f3de', 0, .175 * s, 0, g); return g; };
  L.table = (x, z, w, d, p, c = '#8a5a3b') => { const g = L.group(x, 0, z, p); L.box(w, .15, d, c, 0, 1.55, 0, g); for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) L.box(.15, 1.5, .15, '#5b3a26', a * (w / 2 - .2), .75, b * (d / 2 - .2), g); return g; };
  L.chair = (x, z, p, ry = 0, c = '#2c3e50') => { const g = L.group(x, 0, z, p); g.rotation.y = ry; L.box(1, .15, 1, c, 0, 1, 0, g); L.box(1, 1.2, .15, c, 0, 1.65, -.45, g); for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) L.box(.1, 1, .1, '#222', a * .4, .5, b * .4, g); return g; };

  // tienda Blockbuster-like configurable
  L.store = (p, o = {}) => {
    const g = L.group(o.x || 0, 0, o.z || 0, p); const w = o.w || 16, h = o.h || 6, d = o.d || 10;
    L.box(w, h, d, o.wall || '#1f4fa8', 0, h / 2, -d / 2, g);
    L.box(w + .4, .5, d + .4, o.trim || '#173c82', 0, h + .25, -d / 2, g);
    // vitrina
    const glass = L.mat(o.lit ? '#ffe9a8' : '#2c3e50', { roughness: .25, emissive: o.lit ? '#ffcf6b' : '#000000', emissiveIntensity: o.lit ? .9 : 0 });
    L.box(w * .78, h * .5, .1, glass, 0, h * .3, .02, g);
    for (let i = -3; i <= 3; i++) L.box(.12, h * .5, .16, '#cfd8e3', i * w * .78 / 6, h * .3, .04, g);
    L.box(2.2, 3, .12, o.lit ? glass : L.mat('#1b2633'), 0, 1.5, .08, g);
    // letrero tipo boleto
    const sign = L.group(0, h * .78, .2, g);
    const tex = L.textTex(o.name || 'BLOCKBUSTER', { w: 1024, h: 220, fg: o.signFg || '#1f3f99', draw: (gg, c) => { gg.fillStyle = o.signBg || '#ffd200'; gg.beginPath(); gg.moveTo(30, 10); gg.lineTo(c.width - 10, 10); gg.lineTo(c.width - 50, c.height - 10); gg.lineTo(10, c.height - 10); gg.closePath(); gg.fill(); }, size: 120 });
    const sp = L.plane(w * .6, w * .6 * 220 / 1024, tex, 0, 0, 0, sign, { transparent: true, glow: o.lit ? .35 : 0 });
    g.userData.sign = sign; g.userData.signPlane = sp;
    return g;
  };
  L.house = (x, z, p, c = '#f2e6c9', roof = '#c0392b') => { const g = L.group(x, 0, z, p); L.box(6, 4, 5, c, 0, 2, 0, g); const r2 = new T.Mesh(new T.ConeGeometry(4.6, 2.6, 4), L.mat(roof)); r2.rotation.y = Math.PI / 4; r2.position.y = 5.3; r2.castShadow = true; r2.scale.z = .8; g.add(r2); L.box(1.2, 2.2, .1, '#7a4e2d', 0, 1.1, 2.5, g); L.box(1.2, 1, .1, '#bfe3f7', -1.9, 2.4, 2.5, g); L.box(1.2, 1, .1, '#bfe3f7', 1.9, 2.4, 2.5, g); return g; };
  L.plane3d = (p, c = '#ffffff') => { const g = L.group(0, 0, 0, p); const b = L.cyl(.55, .4, 6, 10, c, 0, 0, 0, g); b.rotation.x = Math.PI / 2; L.box(8, .12, 1.4, c, 0, 0, .2, g); L.box(2.8, .1, .8, c, 0, 0, -2.6, g); L.box(.1, 1.3, .9, '#d33', 0, .6, -2.6, g); const n = L.ball(.55, 1, c, 0, 0, 3, g); n.scale.z = 1.4; for (let i = -2; i <= 2; i++) if (i) L.box(.05, .2, .2, '#7fb8e6', .56, .1, i * .7, g); return g; };


  // --- props extra ---
  L.pizza = (p, s = 1) => { const g = L.group(0, 0, 0, p); L.cyl(1.2 * s, 1.2 * s, .14 * s, 16, '#e9b36a', 0, .07 * s, 0, g); L.cyl(1.05 * s, 1.05 * s, .16 * s, 16, '#d9472b', 0, .09 * s, 0, g); L.cyl(.98 * s, .98 * s, .18 * s, 16, '#f6d365', 0, .1 * s, 0, g); for (let i = 0; i < 8; i++) { const a = i * .785 + .3, r = (i % 2 ? .45 : .75) * s; L.cyl(.17 * s, .17 * s, .2 * s, 10, '#b5281c', Math.cos(a) * r, .12 * s, Math.sin(a) * r, g); } return g; };
  L.pizzaBox = (p, s = 1, label = 'PIZZA') => { const g = L.group(0, 0, 0, p); L.box(2.6 * s, .35 * s, 2.6 * s, '#f3efe6', 0, .175 * s, 0, g); const t = L.plane(1.8 * s, .6 * s, L.textTex(label, { w: 512, h: 170, fg: '#c0392b', bg: '#f3efe6' }), 0, .36 * s, 0, g); t.rotation.x = -Math.PI / 2; return g; };
  L.screenTex = (lines, o = {}) => L.textTex('', { w: 1024, h: 640, draw: (g, c) => { g.fillStyle = o.bg || '#f4f6fb'; g.fillRect(0, 0, c.width, c.height); g.fillStyle = o.bar || '#3b5998'; g.fillRect(0, 0, c.width, 80); g.fillStyle = '#fff'; g.font = '800 44px Mont'; g.textAlign = 'left'; g.fillText(o.title || '', 30, 54); g.fillStyle = o.fg || '#1d1d1f'; let y = 170; for (const ln of lines) { g.font = `${ln.w || 800} ${ln.s || 58}px Mont`; g.fillStyle = ln.c || o.fg || '#1d1d1f'; g.fillText(ln.t, 40, y); y += (ln.s || 58) * 1.35; } } });
  L.desk = (p, screenTex) => { const g = L.group(0, 0, 0, p); L.box(4.2, .15, 2, '#8a5a3b', 0, 1.55, 0, g); for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) L.box(.15, 1.5, .15, '#5b3a26', a * 1.9, .75, b * .8, g); L.box(.6, .1, .5, '#333', 0, 1.67, -.4, g); L.box(.15, .7, .15, '#333', 0, 2, -.5, g); L.box(2.9, 1.9, .14, '#222', 0, 3.1, -.45, g); const sc = L.plane(2.7, 1.7, screenTex, 0, 3.1, -.37, g, { glow: .55 }); L.box(1.8, .06, .6, '#444', 0, 1.65, .35, g); g.userData.screen = sc; return g; };
  L.coin = (p, s = 1) => { const g = L.group(0, 0, 0, p); const gold = L.mat('#f2a900', { metalness: .35, roughness: .35 }); const c = L.cyl(1 * s, 1 * s, .22 * s, 24, gold, 0, 0, 0, g); c.rotation.x = Math.PI / 2; const t = L.textTex('B', { w: 256, h: 256, fg: '#fff', bg: '#f2a900', size: 190, draw: (gg) => { gg.fillStyle = '#f2a900'; gg.fillRect(0, 0, 256, 256); gg.fillStyle = '#fff'; gg.fillRect(100, 22, 16, 212); gg.fillRect(140, 22, 16, 212); } }); for (const z of [.115, -.115]) { const f = L.plane(1.5 * s, 1.5 * s, t, 0, 0, z * s, g); if (z < 0) f.rotation.y = Math.PI; } return g; };
  L.palm = (x, z, s = 1, p) => { const g = L.group(x, 0, z, p); for (let i = 0; i < 6; i++) { const b = L.cyl(.22 * s, .26 * s, .9 * s, 7, '#9b6b43', Math.sin(i * .5) * .15 * s, (.45 + i * .85) * s, 0, g); b.rotation.z = .05 * i; } for (let i = 0; i < 6; i++) { const lf = L.box(.5 * s, .08 * s, 2.6 * s, '#3f9b45', 0, 5.3 * s, 0, g); lf.geometry.translate(0, 0, 1.2 * s); lf.rotation.set(.45, i * 1.05, 0); } return g; };
  L.suitcase = (p, c = '#c0392b') => { const g = L.group(0, 0, 0, p); L.box(1.1, 1.4, .5, c, 0, .75, 0, g); L.box(.5, .1, .1, '#333', 0, 1.55, 0, g); for (const x of [-.4, .4]) L.cyl(.1, .1, .08, 8, '#222', x, .05, 0, g).rotation.x = Math.PI / 2; return g; };

  L.camera = (p, s = 1, c = '#2b2b2b') => { const g = L.group(0, 0, 0, p); L.box(1.6 * s, 1 * s, .9 * s, c, 0, 0, 0, g); const lens = L.cyl(.32 * s, .36 * s, .5 * s, 12, '#111', 0, 0, .6 * s, g); lens.rotation.x = Math.PI / 2; L.box(.5 * s, .25 * s, .4 * s, c, -.4 * s, .6 * s, 0, g); L.box(.18 * s, .12 * s, .12 * s, '#e3342f', .55 * s, .56 * s, 0, g); return g; };
  L.film = (p, s = 1) => { const g = L.group(0, 0, 0, p); L.box(.8 * s, 1 * s, .5 * s, '#f6c400', 0, .5 * s, 0, g); L.plane(.7 * s, .3 * s, L.textTex('KODAK', { w: 256, h: 100, fg: '#d63031', bg: '#f6c400' }), 0, .6 * s, .26 * s, g); return g; };
  L.drawer = (p) => { const g = L.group(0, 0, 0, p); L.box(4, 2.6, 2.4, '#8a5a3b', 0, 1.3, 0, g); const d = L.group(0, 1.6, 0, g); L.box(3.4, .8, 2.2, '#9b6b43', 0, 0, .2, d); L.box(3.6, .9, .12, '#a87650', 0, 0, 1.3, d); L.box(.8, .12, .14, '#d4b483', 0, 0, 1.4, d); L.box(3.2, .05, 2, '#5b3a26', 0, -.35, .2, d); g.userData.d = d; return g; };


  // ---- animales (Short 07) ----
  const legs4 = (g, w, d, h, r, c) => { const L4 = []; for (const [x, z] of [[-w, -d], [w, -d], [-w, d], [w, d]]) { const lg = L.group(x, h, z, g); L.box(r, h, r, c, 0, -h / 2, 0, lg); L4.push(lg); } return L4; };
  const eyes = (g, x, y, z, sp, r = .09) => { for (const k of [-1, 1]) { L.box(r * 2, r * 2, r, '#ffffff', x + k * sp, y, z, g); L.box(r, r * 1.2, r * .5, '#111', x + k * sp, y, z + r * .6, g); } };
  L.hippo = (p, s = 1, c = '#8a7f8f') => {
    const g = L.group(0, 0, 0, p); const b = L.group(0, 0, 0, g); b.scale.setScalar(s);
    L.box(1.9, 1.25, 3, c, 0, 1.25, 0, b); L.box(1.7, .3, 2.6, '#a89cab', 0, .62, 0, b);
    const head = L.group(0, 1.55, 1.5, b); L.box(1.3, .9, 1, c, 0, 0, .3, head);
    const snout = L.box(1.45, .55, .9, c, 0, .05, 1.1, head);
    const jaw = L.group(0, -.25, .7, head); L.box(1.35, .3, 1.15, '#9a8f9f', 0, -.1, .45, jaw); L.box(1.1, .08, 1, '#d97a8a', 0, .06, .45, jaw);
    for (const k of [-1, 1]) { L.box(.12, .22, .12, '#fff', k * .5, .1, .95, jaw); L.box(.2, .2, .2, c, k * .45, .5, -.1, head); L.box(.12, .06, .1, '#3a3340', k * .35, .34, 1.56, head); }
    eyes(head, 0, .55, .42, .32, .1);
    const lg = legs4(b, .65, 1.05, .75, .5, c);
    g.userData = { head, jaw, legs: lg, body: b };
    g.userData.update = (t, o = {}) => { const w = o.walk ? Math.sin(t * 7) * .35 : 0; lg.forEach((l, i) => l.rotation.x = (i % 3 === 0 ? 1 : -1) * w); b.position.y = o.walk ? Math.abs(Math.sin(t * 7)) * .05 : Math.sin(t * 2) * .02; jaw.rotation.x = o.open != null ? o.open : 0; head.rotation.y = o.look || 0; };
    return g;
  };
  L.giraffe = (p, s = 1) => {
    const g = L.group(0, 0, 0, p); g.scale.setScalar(s); const c = '#e7b65a', sp = '#8a5a2b';
    L.box(1, 1, 1.8, c, 0, 2.2, 0, g); legs4(g, .35, .7, 1.8, .2, c);
    const n = L.group(0, 2.5, .7, g); n.rotation.x = -.25; L.box(.35, 2.6, .35, c, 0, 1.3, 0, n); const h = L.group(0, 2.7, .1, n); L.box(.45, .45, .8, c, 0, 0, .2, h); eyes(h, 0, .1, .4, .16, .06); L.box(.08, .3, .08, sp, -.12, .35, -.1, h); L.box(.08, .3, .08, sp, .12, .35, -.1, h);
    for (let i = 0; i < 6; i++) L.box(.26, .26, .05, sp, (i % 2 - .5) * .5, 1.95 + (i % 3) * .25, .91, g);
    return g;
  };
  L.zebra = (p, s = 1) => {
    const g = L.group(0, 0, 0, p); g.scale.setScalar(s); L.box(.8, .8, 1.6, '#f4f4f4', 0, 1.3, 0, g); legs4(g, .28, .6, 1, .18, '#f4f4f4');
    for (let i = 0; i < 5; i++) L.box(.84, .84, .12, '#1e1e1e', 0, 1.3, -.6 + i * .3, g);
    const h = L.group(0, 1.8, .9, g); L.box(.4, .5, .8, '#f4f4f4', 0, 0, .2, h); L.box(.42, .2, .1, '#1e1e1e', 0, 0, .2, h); L.box(.08, .4, .5, '#1e1e1e', 0, .3, -.1, h); eyes(h, 0, .1, .4, .14, .06);
    return g;
  };
  L.elephant = (p, s = 1) => {
    const g = L.group(0, 0, 0, p); g.scale.setScalar(s); const c = '#9aa3ad';
    L.box(1.8, 1.6, 2.6, c, 0, 2.1, 0, g); legs4(g, .55, .85, 1.4, .5, c);
    const h = L.group(0, 2.6, 1.4, g); L.box(1.2, 1.2, .8, c, 0, 0, 0, h); L.box(.3, 1.4, .3, c, 0, -.8, .4, h); for (const k of [-1, 1]) L.box(.1, 1.1, .9, '#8a939e', k * .75, 0, -.2, h); eyes(h, 0, .2, .41, .3, .08);
    return g;
  };
  L.water = (w, d, x, z, p, c = '#4f9fc9') => { const m = L.box(w, .1, d, L.mat(c, { roughness: .25 }), x, .02, z, p); m.receiveShadow = true; m.castShadow = false; return m; };
  L.reeds = (x, z, p, n = 6) => { const g = L.group(x, 0, z, p); for (let i = 0; i < n; i++) { const h = .8 + L.rnd() * 1; L.box(.08, h, .08, '#5e8f3a', (L.rnd() - .5) * 1.2, h / 2, (L.rnd() - .5) * 1.2, g); } return g; };


  // ---- Short 08 ----
  L.eiffel = (p, s = 1, c = '#8c6a4f') => {
    const g = L.group(0, 0, 0, p); g.scale.setScalar(s); const m = L.mat(c);
    const seg = (y0, y1, w0, w1, th) => { const h = y1 - y0; for (const [sx, sz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const x0 = sx * w0, z0 = sz * w0, x1 = sx * w1, z1 = sz * w1; const leg = L.box(th, Math.hypot(h, Math.hypot(x1 - x0, z1 - z0)), th, m, (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2, g); leg.rotation.z = Math.atan2(x0 - x1, h); leg.rotation.x = -Math.atan2(z0 - z1, h); } };
    seg(0, 5, 4.2, 2.4, .55); L.box(5.8, .5, 5.8, m, 0, 5, 0, g);
    for (const k of [-1, 1]) { const a = L.box(4.2, .35, .35, m, 0, 3.2, k * 3.1, g); const b = L.box(.35, .35, 4.2, m, k * 3.1, 3.2, 0, g); }
    seg(5, 10.5, 2.4, 1.2, .4); L.box(3, .4, 3, m, 0, 10.5, 0, g);
    seg(10.5, 19, 1.2, .3, .3); L.box(.9, .9, .9, m, 0, 19.2, 0, g); L.box(.15, 1.4, .15, m, 0, 20.2, 0, g);
    return g;
  };
  L.newspaper = (p, title = 'LE JOURNAL', head = '') => L.plane(1.6, 2.1, L.textTex('', { w: 512, h: 672, draw: g => { g.fillStyle = '#f1ead8'; g.fillRect(0, 0, 512, 672); g.fillStyle = '#222'; g.font = '900 58px Mont'; g.textAlign = 'center'; g.fillText(title, 256, 80); g.fillRect(30, 100, 452, 6); g.font = '900 46px Mont'; head.split('|').forEach((l, i) => g.fillText(l, 256, 180 + i * 56)); g.fillStyle = '#999'; for (let i = 0; i < 9; i++) g.fillRect(40, 340 + i * 34, i % 3 === 2 ? 300 : 432, 14); } }), 0, 0, 0, p);
  L.bars = (p, w = 6, h = 6) => { const g = L.group(0, 0, 0, p); for (let i = 0; i <= 8; i++) L.cyl(.08, .08, h, 6, '#6b6f78', -w / 2 + i * w / 8, h / 2, 0, g); L.box(w + .3, .25, .25, '#6b6f78', 0, h - .2, 0, g); L.box(w + .3, .25, .25, '#6b6f78', 0, h * .45, 0, g); return g; };
  L.machine = (p) => { const g = L.group(0, 0, 0, p); L.box(1.6, 1, 1, '#7b4a2a', 0, .5, 0, g); L.box(1.4, .08, .9, '#b78b5e', 0, 1.02, 0, g); for (const k of [-1, 1]) { const w = L.cyl(.22, .22, .12, 12, '#c9a227', k * .95, .6, 0, g); w.rotation.z = Math.PI / 2; } L.box(.9, .04, .5, '#2e8b57', 0, .55, .52, g); return g; };

  // ---------- capa 2D (letreros, sellos, tarjetas) ----------
  const ui = document.getElementById('ui');
  // item: {k:'tag'|'stamp'|'card'|'pill'|'html', t0, t1?, y, x?, text, sub?, rot?, color?}
  L.overlay = (items, t) => {
    let html = '';
    for (const it of items) {
      if (t < it.t0 || (it.t1 != null && t > it.t1)) continue;
      const lt = t - it.t0; let sc, op = 1;
      if (it.k === 'stamp') { const k = L.clamp(lt / .18); sc = 2.4 - 1.4 * L.ease(k); op = k; }
      else sc = L.back(lt / .32);
      const out = it.t1 != null ? L.clamp((it.t1 - t) / .15) : 1; op *= out;
      const x = it.x ?? 540, rot = it.rot || 0;
      const style = `top:${it.y}px;left:${x}px;transform:translate(-50%,-50%) rotate(${rot}deg) scale(${sc.toFixed(3)});opacity:${op.toFixed(3)};${it.style || ''}`;
      let inner;
      if (it.k === 'card') inner = `<b>${it.text}</b>${it.sub ? `<i>${it.sub}</i>` : ''}`;
      else inner = it.text;
      html += `<div class="el ${it.k}" style="${style}">${inner}</div>`;
    }
    ui.innerHTML = html;
  };
  L.flash = v => { document.getElementById('flash').style.opacity = v; };

  // ---------- subtítulos karaoke ----------
  let groups = [];
  L.setSubs = subs => {
    groups = []; let cur = [];
    subs.forEach((w, i) => {
      cur.push(w);
      const nx = subs[i + 1]; const endP = /[.,:;?!…]$/.test(w.w);
      if (cur.length >= 3 || endP || !nx || nx.s - w.e > .35) { groups.push(cur); cur = []; }
    });
  };
  L.subY = 1330;
  L.subs = t => {
    const el = document.getElementById('sub'); el.style.top = L.subY + 'px';
    if (window.SUBSTYLE === 'one') { // una palabra, blanca con borde negro grueso (estilo cartoon)
      let w = null; for (let i = 0; i < (window.SUBS || []).length; i++) { const x = SUBS[i], nx = SUBS[i + 1]; if (t >= x.s - .03 && t < (nx ? Math.min(nx.s, x.e + .5) : x.e + .6)) { w = x; break; } }
      if (!w) { el.innerHTML = ''; return; }
      const k = L.clamp((t - w.s + .03) / .09); const sc = .82 + .18 * L.back(k);
      el.innerHTML = `<b style="display:inline-block;transform:scale(${sc.toFixed(3)});font-family:Mont;font-weight:900;font-size:104px;color:#fff;-webkit-text-stroke:14px #111;paint-order:stroke fill;text-shadow:0 6px 0 rgba(0,0,0,.35);letter-spacing:1px">${w.w.replace(/[.,:;…"“”]+/g, '').toLowerCase()}</b>`;
      return;
    }
    let g = null; for (let i = 0; i < groups.length; i++) { const s = groups[i][0].s, e = groups[i + 1] ? groups[i + 1][0].s : groups[i][groups[i].length - 1].e + .6; if (t >= s - .02 && t < e) { g = groups[i]; break; } }
    if (!g) { el.innerHTML = ''; return; }
    let cur = 0; g.forEach((w, i) => { if (t >= w.s - .02) cur = i; });
    el.innerHTML = g.map((w, i) => `<span class="${i === cur ? 'now' : i > cur ? 'fut' : ''}">${w.w.replace(/[.,:;…]+$/, '')}</span>`).join('');
  };
})();
