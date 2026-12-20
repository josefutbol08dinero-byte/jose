// Estilo "cartoon 2.5D": personajes 2D dibujados (cabeza redonda, cuerpo de frijol, extremidades de palito,
// contorno negro grueso) como billboards dentro de escenarios 3D con sombreado toon y contornos.
(function () {
  const T = THREE, PI = Math.PI;

  // ---------- materiales toon + contorno (casco invertido) ----------
  const grad = (() => { const c = document.createElement('canvas'); c.width = 4; c.height = 1; const g = c.getContext('2d'); ['#6a6a6a', '#a8a8a8', '#e2e2e2', '#ffffff'].forEach((col, i) => { g.fillStyle = col; g.fillRect(i, 0, 1, 1); }); const t = new T.CanvasTexture(c); t.minFilter = t.magFilter = T.NearestFilter; return t; })();
  const tm = {};
  L.toonMat = (c, o = {}) => { const k = c + JSON.stringify(o); return tm[k] || (tm[k] = new T.MeshToonMaterial(Object.assign({ color: c, gradientMap: grad }, o))); };
  const lineMat = new T.MeshBasicMaterial({ color: '#141414', side: T.BackSide });
  L.outline = (m, w = .035) => { const o = new T.Mesh(m.geometry, lineMat); o.scale.setScalar(1); o.userData.isOutline = true; const s = m.geometry.boundingBox || (m.geometry.computeBoundingBox(), m.geometry.boundingBox); const size = new T.Vector3(); s.getSize(size); o.scale.set(1 + 2 * w / Math.max(size.x, .01), 1 + 2 * w / Math.max(size.y, .01), 1 + 2 * w / Math.max(size.z, .01)); m.add(o); return m; };
  const sh = m => { m.castShadow = true; m.receiveShadow = true; return m; };
  L.tbox = (w, h, d, c, x, y, z, p, o = {}) => { const m = sh(new T.Mesh(new T.BoxGeometry(w, h, d), typeof c === 'string' ? L.toonMat(c) : c)); m.position.set(x, y, z); if (o.line !== false) L.outline(m, o.lw || .03); p && p.add(m); return m; };
  L.tcyl = (rt, rb, h, seg, c, x, y, z, p, o = {}) => { const m = sh(new T.Mesh(new T.CylinderGeometry(rt, rb, h, seg), typeof c === 'string' ? L.toonMat(c) : c)); m.position.set(x, y, z); if (o.line !== false) L.outline(m, o.lw || .03); p && p.add(m); return m; };
  L.tball = (r, c, x, y, z, p, o = {}) => { const m = sh(new T.Mesh(new T.SphereGeometry(r, 18, 12), typeof c === 'string' ? L.toonMat(c) : c)); m.position.set(x, y, z); if (o.line !== false) L.outline(m, o.lw || .03); p && p.add(m); return m; };

  // ---------- sombra suave bajo los personajes ----------
  const blobTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); const r = g.createRadialGradient(64, 64, 4, 64, 64, 62); r.addColorStop(0, 'rgba(0,0,0,.55)'); r.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); return new T.CanvasTexture(c); })();

  // ---------- personaje ----------
  // o: {skin, body, bodyStripe, hat:'cowboy'|'beanie'|'helmet'|'cap'|'top'|null, hatColor, hair:'tuft'|'spiky'|'bowl'|'bun'|'long'|null, hairColor,
  //     mustache, beard, glasses, freckles, height (unidades, def 4.2), pattern:'stripes'|'dots'|null, tie}
  L.toon = (o = {}) => {
    const Wc = 512, Hc = 1024; const cv = document.createElement('canvas'); cv.width = Wc; cv.height = Hc; const g = cv.getContext('2d');
    const tex = new T.CanvasTexture(cv); tex.colorSpace = T.SRGBColorSpace; tex.anisotropy = 8;
    const H = o.height || 4.2, Wd = H / 2;
    const root = new T.Group(); const holder = new T.Group(); root.add(holder);
    const mat = new T.MeshBasicMaterial({ map: tex, transparent: true, alphaTest: .05, side: T.DoubleSide });
    const plane = new T.Mesh(new T.PlaneGeometry(Wd, H), mat); plane.position.y = H / 2; holder.add(plane);
    // sombra proyectada real (silueta) + mancha suave
    const shadowCaster = new T.Mesh(new T.PlaneGeometry(Wd, H), new T.MeshBasicMaterial({ map: tex, alphaTest: .5, side: T.DoubleSide, colorWrite: false, depthWrite: false })); shadowCaster.position.y = H / 2; shadowCaster.castShadow = true; holder.add(shadowCaster);
    const blob = new T.Mesh(new T.PlaneGeometry(Wd * 1.1, Wd * .45), new T.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false })); blob.rotation.x = -PI / 2; blob.position.y = .02; root.add(blob);
    const LW = 10, INK = '#151515';
    const st = { mood: 'neutral', talk: 0, walk: 0, walking: false, armL: .15, armR: .15, foreL: 0, foreR: 0, look: 0, lookY: 0, sweat: false, blink: false, flip: false, bob: 0, squash: 0, prop: null };
    const line = (pts, w = LW + 6, c = INK) => { g.strokeStyle = c; g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round'; g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) g.lineTo(pts[i][0], pts[i][1]); g.stroke(); };
    const ell = (x, y, rx, ry, fill, rot = 0, w = LW) => { g.beginPath(); g.ellipse(x, y, rx, ry, rot, 0, PI * 2); if (fill) { g.fillStyle = fill; g.fill(); } if (w) { g.lineWidth = w; g.strokeStyle = INK; g.stroke(); } };
    const limb = (x, y, ang, len, fore = 0) => { const ex = x + Math.sin(ang) * len * .55, ey = y + Math.cos(ang) * len * .55; const a2 = ang + fore; const hx = ex + Math.sin(a2) * len * .45, hy = ey + Math.cos(a2) * len * .45; line([[x, y], [ex, ey], [hx, hy]], 14); return [hx, hy]; };
    const draw = () => {
      g.clearRect(0, 0, Wc, Hc);
      const by = 590 + st.bob, hy = 250 + st.bob * 1.1; const sq = 1 + st.squash;
      // piernas
      const wp = st.walking ? Math.sin(st.walk) * .45 : 0;
      limb(225, by + 150, -wp - .05, 270); limb(287, by + 150, wp + .05, 270);
      g.lineWidth = 12; line([[205 - Math.sin(-wp) * 120, by + 418], [178 - Math.sin(-wp) * 120, by + 420]], 16); line([[307 + Math.sin(wp) * 120, by + 418], [334 + Math.sin(wp) * 120, by + 420]], 16);
      // brazo de atrás
      const handR = limb(352, by - 110, -(st.armR) - .1, 250, -st.foreR);
      // cuerpo frijol
      g.save(); g.translate(256, by); g.scale(1 / sq, sq);
      g.beginPath(); g.moveTo(0, -175); g.bezierCurveTo(120, -178, 125, 40, 112, 120); g.bezierCurveTo(100, 185, -100, 185, -112, 120); g.bezierCurveTo(-125, 40, -120, -178, 0, -175); g.closePath();
      g.fillStyle = o.body || '#c0392b'; g.fill();
      g.save(); g.clip();
      if (o.pattern === 'stripes') { g.strokeStyle = o.bodyStripe || 'rgba(255,255,255,.55)'; g.lineWidth = 5; for (let x = -110; x < 120; x += 26) { g.beginPath(); g.moveTo(x, -180); g.lineTo(x, 190); g.stroke(); } }
      if (o.pattern === 'dots') { g.fillStyle = o.bodyStripe || 'rgba(255,255,255,.6)'; for (let y = -150; y < 170; y += 40) for (let x = -100; x < 110; x += 40) { g.beginPath(); g.arc(x + (y % 80 ? 20 : 0), y, 6, 0, 7); g.fill(); } }
      if (o.vest) { g.fillStyle = o.vest; g.fillRect(-130, -190, 70, 400); g.fillRect(60, -190, 70, 400); }
      if (o.tie) { g.fillStyle = o.tie; g.beginPath(); g.moveTo(-14, -170); g.lineTo(14, -170); g.lineTo(20, 40); g.lineTo(0, 70); g.lineTo(-20, 40); g.closePath(); g.fill(); g.lineWidth = 5; g.strokeStyle = INK; g.stroke(); }
      g.fillStyle = 'rgba(0,0,0,.16)'; g.beginPath(); g.ellipse(70, 30, 60, 170, 0, 0, 7); g.fill(); // sombreado lateral
      g.fillStyle = 'rgba(255,255,255,.18)'; g.beginPath(); g.ellipse(-60, -60, 26, 90, 0, 0, 7); g.fill();
      g.restore();
      g.lineWidth = LW; g.strokeStyle = INK; g.stroke(); g.restore();
      // brazo de adelante
      const handL = limb(160, by - 110, st.armL + .1, 250, st.foreL);
      if (st.prop) st.prop(g, handL, handR);
      // cabeza
      g.save(); g.translate(256, hy);
      if (o.hair === 'long') { g.fillStyle = o.hairColor || '#4a2c1a'; g.beginPath(); g.ellipse(0, 40, 170, 190, 0, 0, 7); g.fill(); g.lineWidth = LW; g.strokeStyle = INK; g.stroke(); }
      ell(0, 0, 160, 152, o.skin || '#f6efe2');
      g.save(); g.beginPath(); g.ellipse(0, 0, 155, 147, 0, 0, 7); g.clip(); g.fillStyle = 'rgba(0,0,0,.08)'; g.beginPath(); g.ellipse(60, 40, 120, 140, 0, 0, 7); g.fill(); g.restore();
      const lx = st.look * 26, ly = st.lookY * 14;
      // pelo / sombrero
      const hc = o.hairColor || '#3a2314';
      if (o.hair === 'tuft') { g.fillStyle = hc; g.beginPath(); g.moveTo(-150, -40); g.bezierCurveTo(-170, -170, 120, -210, 158, -50); g.bezierCurveTo(90, -110, -40, -120, -150, -40); g.fill(); g.lineWidth = LW; g.strokeStyle = INK; g.stroke(); for (let i = 0; i < 5; i++) line([[-100 + i * 45, -120], [-80 + i * 45, -88]], 5, 'rgba(0,0,0,.35)'); }
      if (o.hair === 'spiky') { g.fillStyle = hc; g.beginPath(); g.moveTo(-150, -50); for (let i = 0; i <= 6; i++) { const x = -150 + i * 50; g.lineTo(x - 10, -150 - (i % 2) * 40 - 20); g.lineTo(x + 25, -80); } g.lineTo(155, -50); g.bezierCurveTo(60, -100, -60, -100, -150, -50); g.fill(); g.lineWidth = LW; g.strokeStyle = INK; g.stroke(); }
      if (o.hair === 'bowl') { g.fillStyle = hc; g.beginPath(); g.ellipse(0, -60, 165, 110, 0, PI, 0); g.lineTo(165, -20); g.bezierCurveTo(60, -70, -60, -70, -165, -20); g.closePath(); g.fill(); g.lineWidth = LW; g.strokeStyle = INK; g.stroke(); }
      if (o.hair === 'bun') { ell(0, -170, 55, 50, hc); g.fillStyle = hc; g.beginPath(); g.ellipse(0, -55, 160, 105, 0, PI, 0); g.bezierCurveTo(60, -80, -60, -80, -160, -55); g.fill(); g.lineWidth = LW; g.strokeStyle = INK; g.stroke(); }
      if (o.hair === 'long') { g.fillStyle = hc; g.beginPath(); g.ellipse(0, -60, 165, 105, 0, PI, 0); g.bezierCurveTo(60, -70, -60, -70, -165, -60); g.fill(); g.lineWidth = LW; g.strokeStyle = INK; g.stroke(); }
      const hat = o.hat, hcol = o.hatColor || '#c89a5a';
      if (hat === 'cowboy') { g.fillStyle = hcol; g.beginPath(); g.ellipse(0, -105, 250, 40, -.05, 0, 7); g.fill(); g.lineWidth = LW; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.moveTo(-105, -110); g.bezierCurveTo(-110, -230, -40, -250, 0, -215); g.bezierCurveTo(40, -250, 110, -230, 105, -110); g.closePath(); g.fill(); g.stroke(); g.fillStyle = '#5a3a20'; g.fillRect(-104, -140, 208, 26); g.strokeRect(-104, -140, 208, 26); }
      if (hat === 'beanie') { g.fillStyle = hcol; g.beginPath(); g.ellipse(0, -80, 165, 120, 0, PI, 0); g.closePath(); g.fill(); g.lineWidth = LW; g.strokeStyle = INK; g.stroke(); g.fillRect(-168, -95, 336, 48); g.strokeRect(-168, -95, 336, 48); for (let x = -150; x < 160; x += 28) line([[x, -90], [x, -52]], 4, 'rgba(0,0,0,.3)'); }
      if (hat === 'helmet') { g.fillStyle = hcol; g.beginPath(); g.ellipse(0, -55, 168, 125, 0, PI, 0); g.closePath(); g.fill(); g.lineWidth = LW; g.strokeStyle = INK; g.stroke(); for (const x of [-80, 0, 80]) { g.beginPath(); g.ellipse(x, -120, 18, 34, 0, 0, 7); g.fillStyle = 'rgba(0,0,0,.35)'; g.fill(); } }
      if (hat === 'cap') { g.fillStyle = hcol; g.beginPath(); g.ellipse(0, -60, 162, 110, 0, PI, 0); g.closePath(); g.fill(); g.lineWidth = LW; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.ellipse(110, -62, 120, 24, 0, 0, 7); g.fill(); g.stroke(); }
      if (hat === 'top') { g.fillStyle = hcol || '#1b1b1b'; g.fillRect(-100, -330, 200, 230); g.strokeRect(-100, -330, 200, 230); g.beginPath(); g.ellipse(0, -100, 190, 32, 0, 0, 7); g.fill(); g.stroke(); g.fillStyle = '#8b1a1a'; g.fillRect(-100, -150, 200, 30); }
      // cejas, ojos, boca
      const m = st.mood;
      const brow = { neutral: [0, 0], happy: [-.15, .15], laugh: [-.2, .2], sad: [.35, -.35], worried: [.4, -.4], angry: [-.45, .45], shock: [-.05, .05], smug: [-.25, -.05], side: [.1, -.25], proud: [-.2, .2] }[m] || [0, 0];
      const browY = m === 'shock' ? -95 : -70;
      const eye = (x, k) => {
        if (st.blink || m === 'laugh') { line([[x - 26, -20], [x, m === 'laugh' ? -38 : -20], [x + 26, -20]], 9); return; }
        const big = m === 'shock' ? 1.35 : m === 'worried' ? 1.1 : 1;
        ell(x, -18, 30 * big, 38 * big, '#ffffff', 0, 8);
        if (m === 'smug' || m === 'side') { g.fillStyle = (o.skin || '#f6efe2'); g.fillRect(x - 34, -62, 68, 36); line([[x - 32, -26], [x + 32, -26]], 8); }
        g.fillStyle = INK; g.beginPath(); g.arc(x + lx + (m === 'side' ? 12 : 0), -12 + ly, 13 * (m === 'shock' ? .8 : 1), 0, 7); g.fill();
        g.fillStyle = '#fff'; g.beginPath(); g.arc(x + lx + 4, -18 + ly, 4, 0, 7); g.fill();
        line([[x - 30, browY + brow[k] * 40 * (k ? 1 : -1) + (k ? 0 : 0)], [x + 30, browY - brow[k] * 40 * (k ? 1 : -1)]], 9);
      };
      eye(-62, 0); eye(62, 1);
      if (o.glasses) { g.lineWidth = 7; g.strokeStyle = INK; g.strokeRect(-110, -60, 92, 80); g.strokeRect(18, -60, 92, 80); line([[-18, -30], [18, -30]], 7); }
      if (o.freckles) { g.fillStyle = 'rgba(160,90,50,.6)'; for (const [x, y] of [[-90, 40], [-75, 55], [-100, 58], [90, 40], [75, 55], [100, 58]]) { g.beginPath(); g.arc(x, y, 5, 0, 7); g.fill(); } }
      g.fillStyle = 'rgba(240,120,110,.35)'; g.beginPath(); g.ellipse(-100, 45, 26, 15, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(100, 45, 26, 15, 0, 0, 7); g.fill();
      line([[-6, 10], [-12, 38], [4, 40]], 7); // nariz
      const mo = st.talk;
      if (o.mustache) { g.fillStyle = o.mustache; g.beginPath(); g.moveTo(0, 58); g.bezierCurveTo(-30, 40, -85, 55, -80, 80); g.bezierCurveTo(-50, 70, -20, 75, 0, 68); g.bezierCurveTo(20, 75, 50, 70, 80, 80); g.bezierCurveTo(85, 55, 30, 40, 0, 58); g.fill(); }
      const my = o.mustache ? 92 : 80;
      if (m === 'shock') ell(0, my + 8, 20 + mo * 6, 26 + mo * 10, '#5a1a1a', 0, 7);
      else if (mo > .15 || m === 'laugh') { g.fillStyle = '#5a1a1a'; g.beginPath(); g.ellipse(0, my, 40, 12 + mo * 26 + (m === 'laugh' ? 18 : 0), 0, 0, PI); g.closePath(); g.fill(); g.lineWidth = 7; g.strokeStyle = INK; g.stroke(); g.fillStyle = '#fff'; g.fillRect(-28, my, 56, 8); }
      else if (m === 'sad' || m === 'worried') { g.lineWidth = 8; g.strokeStyle = INK; g.beginPath(); g.arc(0, my + 30, 30, -PI * .8, -PI * .2); g.stroke(); }
      else if (m === 'angry') line([[-34, my + 8], [34, my + 2]], 8);
      else if (m === 'smug' || m === 'side') { g.lineWidth = 8; g.strokeStyle = INK; g.beginPath(); g.arc(14, my - 14, 30, PI * .15, PI * .7); g.stroke(); }
      else if (m === 'happy' || m === 'proud') { g.lineWidth = 8; g.strokeStyle = INK; g.beginPath(); g.arc(0, my - 22, 38, PI * .18, PI * .82); g.stroke(); }
      else line([[-22, my], [22, my]], 8);
      if (o.beard) { g.fillStyle = o.beard; g.beginPath(); g.moveTo(-120, 60); g.bezierCurveTo(-100, 190, 100, 190, 120, 60); g.bezierCurveTo(60, 120, -60, 120, -120, 60); g.fill(); }
      if (st.sweat) { g.fillStyle = '#7fd0ff'; g.beginPath(); g.moveTo(150, -110); g.bezierCurveTo(175, -70, 172, -45, 150, -45); g.bezierCurveTo(128, -45, 125, -70, 150, -110); g.fill(); g.lineWidth = 5; g.strokeStyle = INK; g.stroke(); }
      g.restore();
      tex.needsUpdate = true;
    };
    const C = { root, holder, plane, st, H, o };
    C.set = (k) => { Object.assign(st, k); };
    // update: t = tiempo local, q = {mood, talk:bool, walk:bool, look, sweat, ...}, cam = cámara para mirar
    C.update = (t, q = {}, cam) => {
      const seed = q.seed || 0;
      st.mood = q.mood || 'neutral'; st.look = q.look || 0; st.lookY = q.lookY || 0; st.sweat = !!q.sweat;
      st.blink = ((t + seed * 1.37) % 3.4) < .1 && !q.noBlink;
      st.talk = q.talk ? Math.max(0, Math.sin(t * 18 + seed)) * .8 : 0;
      st.walking = !!q.walk; st.walk = t * (q.speed || 9);
      st.bob = q.walk ? -Math.abs(Math.sin(t * (q.speed || 9))) * 18 : Math.sin(t * 2.2 + seed) * 4;
      st.squash = q.laugh ? Math.abs(Math.sin(t * 14)) * .05 : (q.walk ? 0 : Math.sin(t * 2.2 + seed) * .012);
      st.armL = q.armL ?? (q.walk ? .15 + Math.sin(st.walk) * .35 : .18 + Math.sin(t * 1.7 + seed) * .04); st.armR = q.armR ?? (q.walk ? .15 - Math.sin(st.walk) * .35 : .18 + Math.sin(t * 1.9 + seed) * .04);
      st.foreL = q.foreL || 0; st.foreR = q.foreR || 0; st.prop = q.prop || null;
      if (q.gesture && q.talk) { st.armL = .6 + Math.sin(t * 5 + seed) * .35; st.foreL = .9; }
      draw();
      if (cam) { const p = new T.Vector3(); root.getWorldPosition(p); holder.rotation.y = Math.atan2(cam.position.x - p.x, cam.position.z - p.z) - root.rotation.y; }
      holder.scale.x = q.flip ? -1 : 1;
    };
    C.update(0);
    return C;
  };

  // ---------- subtítulos de una palabra (estilo referencia) ----------
  L.oneWordSubs = true;
})();
