// Estilo "toon 3D" (referencia Ricks Clips): todo 3D con sombreado cel, tinta negra en bordes (post-proceso por
// profundidad + casco invertido en personajes), desenfoque de fondo (DOF), viñeta y gradación cálida.
// Personaje: cabeza esférica blanca con cara pintada (ojos entrecerrados), cuerpo de frijol con uniforme,
// brazos y piernas de palito negro, sombreros 3D.
(function () {
  const T = THREE, PI = Math.PI;
  const W = 1080, H = 1920;
  const r = L.renderer;

  // ================= POST: tinta + DOF + viñeta + grade =================
  let rt = null, quad = null, qscene = null, qcam = null, umat = null;
  const POST = window.POST = { focus: 8, aperture: 0, maxblur: 14, ink: 1, inkW: 2, vig: .3, sat: 1.2, contrast: 1.04, warm: .03, lift: .02 };
  L.focus = (f, ap = POST.aperture, mb = POST.maxblur) => { POST.focus = f; POST.aperture = ap; POST.maxblur = mb; };
  function setupPost() {
    rt = new T.WebGLRenderTarget(W, H, { type: T.HalfFloatType, samples: 4, depthTexture: new T.DepthTexture(W, H) });
    rt.depthTexture.type = T.UnsignedIntType;
    umat = new T.ShaderMaterial({
      uniforms: { tC: { value: rt.texture }, tD: { value: rt.depthTexture }, near: { value: .1 }, far: { value: 500 }, focus: { value: 8 }, aperture: { value: 0 }, maxblur: { value: 14 }, res: { value: new T.Vector2(W, H) }, ink: { value: 1 }, inkW: { value: 1.6 }, vig: { value: .38 }, sat: { value: 1.1 }, contrast: { value: 1.05 }, warm: { value: .03 }, lift: { value: 0 } },
      vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }',
      fragmentShader: `
        varying vec2 vUv; uniform sampler2D tC; uniform sampler2D tD; uniform float near, far, focus, aperture, maxblur, ink, inkW, vig, sat, contrast, warm, lift; uniform vec2 res;
        float dist(vec2 uv){ float d=texture2D(tD,uv).x; return (near*far)/(far-d*(far-near)); }
        float coc(float z){ return clamp(abs(z-focus)/max(z,.001)*aperture,0.,1.); }
        void main(){
          vec2 px=1./res; float z=dist(vUv);
          float c0=coc(z)*maxblur;
          vec3 col=texture2D(tC,vUv).rgb; float wsum=1.;
          if(c0>.6){
            for(int i=0;i<28;i++){ float fi=float(i)+.5; float rr=sqrt(fi/28.); float a=fi*2.39996;
              vec2 o=vec2(cos(a),sin(a))*rr*c0*px; float zs=dist(vUv+o); float cs=coc(zs)*maxblur;
              float w= (zs<z-.3) ? smoothstep(0.,1.,cs/max(c0,.001)) : 1.;
              col+=texture2D(tC,vUv+o).rgb*w; wsum+=w; }
            col/=wsum;
          }
          // tinta por discontinuidad de profundidad
          float e=0.; vec2 q=px*inkW;
          float z1=dist(vUv+vec2(q.x,0.)), z2=dist(vUv-vec2(q.x,0.)), z3=dist(vUv+vec2(0.,q.y)), z4=dist(vUv-vec2(0.,q.y));
          float lap=abs(z1+z2+z3+z4-4.*z)/z;
          e=smoothstep(.035,.09,lap);
          e*=1.-smoothstep(.3,1.,c0/max(maxblur,.001));
          e*=1.-smoothstep(far*.6,far*.95,z);
          col=mix(col,vec3(.07,.055,.05),e*ink);
          vec4 o4=vec4(col,1.);
          #include <tonemapping_fragment>
          #include <colorspace_fragment>
          vec3 c=gl_FragColor.rgb;
          float l=dot(c,vec3(.299,.587,.114)); c=mix(vec3(l),c,sat); c=(c-.5)*contrast+.5+lift;
          c.r+=warm; c.b-=warm*.6;
          vec2 d=vUv-.5; d.y*=1.25; c*=1.-vig*smoothstep(.25,.85,length(d)*1.25);
          gl_FragColor=vec4(clamp(c,0.,1.),1.);
        }`,
      depthTest: false, depthWrite: false
    });
    // los chunks usan gl_FragColor: inyectar
    umat.fragmentShader = umat.fragmentShader.replace('vec4 o4=vec4(col,1.);', 'gl_FragColor=vec4(col,1.);');
    umat.toneMapped = true;
    quad = new T.Mesh(new T.PlaneGeometry(2, 2), umat); quad.frustumCulled = false;
    qscene = new T.Scene(); qscene.add(quad); qcam = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  }
  // CAMK: aleja la cámara del objetivo (planos más abiertos, como la referencia)
  const baseCamPath = L.camPath;
  L.camPath = (cam, keys, t, shake = 0) => { const k = window.CAMK || 1; if (k === 1) return baseCamPath(cam, keys, t, shake); return baseCamPath(cam, keys.map(([tt, p, l]) => [tt, [l[0] + (p[0] - l[0]) * k, l[1] + (p[1] - l[1]) * k, l[2] + (p[2] - l[2]) * k], l]), t, shake); };
  const baseRender = L.render;
  L.render = (scene, cam) => {
    if (!(window.HQ || {}).toon) return baseRender(scene, cam);
    if (!rt) setupPost();
    if (!scene.userData.biasFix) { scene.userData.biasFix = 1; scene.traverse(o => { if (o.isDirectionalLight && o.shadow) { o.shadow.bias = -.0004; o.shadow.normalBias = .04; } }); }
    r.setRenderTarget(rt); r.render(scene, cam); r.setRenderTarget(null);
    const u = umat.uniforms; u.near.value = cam.near; u.far.value = cam.far;
    for (const k of ['focus', 'aperture', 'maxblur', 'ink', 'inkW', 'vig', 'sat', 'contrast', 'warm', 'lift']) u[k].value = POST[k];
    r.render(qscene, qcam);
  };

  // ================= materiales =================
  const gradTex = (stops) => { const c = document.createElement('canvas'); c.width = stops.length; c.height = 1; const g = c.getContext('2d'); stops.forEach((s, i) => { g.fillStyle = s; g.fillRect(i, 0, 1, 1); }); const t = new T.CanvasTexture(c); t.minFilter = t.magFilter = T.LinearFilter; t.generateMipmaps = false; return t; };
  const G = gradTex(['#8e8b9c', '#b9b7c6', '#e2e1e9', '#ffffff', '#ffffff']);
  const GC = gradTex(['#cfd1dc', '#e9eaf1', '#fbfbfd', '#ffffff', '#ffffff']); // personajes: casi planos, como dibujo
  const mc = {};
  L.tmat = (c, o = {}) => { const k = c + JSON.stringify(o); return mc[k] || (mc[k] = new T.MeshToonMaterial(Object.assign({ color: c, gradientMap: G }, o))); };
  const INK = new T.MeshBasicMaterial({ color: '#141210', side: T.BackSide });
  const hull = (m, w = .02) => { const o = new T.Mesh(m.geometry, INK); const bb = m.geometry.boundingBox || (m.geometry.computeBoundingBox(), m.geometry.boundingBox); const s = new T.Vector3(); bb.getSize(s); o.scale.set(1 + 2 * w / Math.max(s.x, .02), 1 + 2 * w / Math.max(s.y, .02), 1 + 2 * w / Math.max(s.z, .02)); o.castShadow = false; m.add(o); return m; };
  L.hull = hull;
  const sh = m => { m.castShadow = true; m.receiveShadow = true; return m; };
  const mesh = (geo, c, p, x = 0, y = 0, z = 0, line = .018) => { const m = sh(new T.Mesh(geo, typeof c === 'string' ? L.tmat(c) : c)); m.position.set(x, y, z); if (line) hull(m, line); p && p.add(m); return m; };
  L.tm = mesh;
  // primitivas toon (para escenarios)
  L.tb = (w, h, d, c, x, y, z, p, line = .02) => mesh(new T.BoxGeometry(w, h, d), c, p, x, y, z, line);
  L.tc = (rt_, rb, h, c, x, y, z, p, seg = 20, line = .02) => mesh(new T.CylinderGeometry(rt_, rb, h, seg), c, p, x, y, z, line);
  L.ts = (rad, c, x, y, z, p, line = .02) => mesh(new T.SphereGeometry(rad, 24, 16), c, p, x, y, z, line);

  // ================= personaje =================
  const BLACK = L.tmat('#1b1917');
  const canv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
  const rr = (g, x, y, w, h, rad) => { g.beginPath(); g.roundRect(x, y, w, h, rad); };

  // --- uniformes (textura del cuerpo: u=0.5 es el frente) ---
  const COST = {
    plain: (g, o) => { g.fillStyle = o.body || '#c0392b'; g.fillRect(0, 0, 1024, 512); },
    chef: (g) => { g.fillStyle = '#f7f7f5'; g.fillRect(0, 0, 1024, 512); g.fillStyle = '#ffffff'; rr(g, 380, 150, 264, 330, 30); g.fill(); g.strokeStyle = '#1b1917'; g.lineWidth = 7; g.stroke(); g.beginPath(); g.moveTo(400, 150); g.lineTo(330, 40); g.moveTo(624, 150); g.lineTo(694, 40); g.stroke(); g.fillStyle = '#d63a2f'; g.beginPath(); g.moveTo(470, 10); g.lineTo(554, 10); g.lineTo(512, 70); g.fill(); g.fillStyle = '#ddd'; g.fillRect(300, 0, 6, 512); },
    captain: (g, o) => { g.fillStyle = o.body || '#2747a3'; g.fillRect(0, 0, 1024, 512); g.fillStyle = '#d6a92b'; for (let i = 0; i < 4; i++) for (const x of [462, 562]) { g.beginPath(); g.arc(x, 120 + i * 80, 14, 0, 7); g.fill(); g.strokeStyle = '#1b1917'; g.lineWidth = 3; g.stroke(); } g.fillStyle = '#c23b2c'; g.fillRect(0, 440, 1024, 22); g.fillStyle = '#ffffff'; g.fillRect(490, 30, 44, 40); },
    pirate: (g, o) => { g.fillStyle = o.body || '#c22d2a'; g.fillRect(0, 0, 1024, 512); g.fillStyle = '#e8b43a'; for (const x of [430, 594]) g.fillRect(x - 14, 0, 28, 512); g.fillRect(0, 300, 1024, 26); g.fillStyle = '#e8b43a'; for (let i = 0; i < 4; i++) { g.beginPath(); g.arc(512, 90 + i * 80, 12, 0, 7); g.fill(); } },
    stripes: (g, o) => { g.fillStyle = o.body || '#e8e8e8'; g.fillRect(0, 0, 1024, 512); g.fillStyle = o.stripe || '#2a5bd7'; for (let y = 20; y < 512; y += 64) g.fillRect(0, y, 1024, 30); },
    vest: (g, o) => { g.fillStyle = o.body || '#efe6d2'; g.fillRect(0, 0, 1024, 512); g.fillStyle = o.vest || '#6b3f24'; g.fillRect(0, 0, 440, 512); g.fillRect(584, 0, 440, 512); g.fillStyle = '#d6a92b'; for (let i = 0; i < 3; i++) { g.beginPath(); g.arc(600, 180 + i * 80, 10, 0, 7); g.fill(); } if (o.scarf) { g.fillStyle = o.scarf; g.beginPath(); g.moveTo(430, 0); g.lineTo(594, 0); g.lineTo(512, 110); g.fill(); } },
    sheriff: (g, o) => { COST.vest(g, Object.assign({ vest: '#5a3a22', body: '#d9c9a6', scarf: '#b8302a' }, o)); g.fillStyle = '#e6b93a'; g.save(); g.translate(400, 220); g.beginPath(); for (let i = 0; i < 10; i++) { const a = i * PI / 5 - PI / 2, rd = i % 2 ? 16 : 36; g.lineTo(Math.cos(a) * rd, Math.sin(a) * rd); } g.fill(); g.strokeStyle = '#1b1917'; g.lineWidth = 4; g.stroke(); g.restore(); },
    knight: (g) => { g.fillStyle = '#a9b0b8'; g.fillRect(0, 0, 1024, 512); g.fillStyle = '#c7ccd2'; g.fillRect(380, 0, 264, 512); g.fillStyle = '#b8302a'; g.fillRect(470, 60, 84, 360); g.fillRect(400, 200, 224, 70); },
    robe: (g, o) => { g.fillStyle = o.body || '#5b3a8a'; g.fillRect(0, 0, 1024, 512); g.fillStyle = o.trim || '#e6b93a'; g.fillRect(500, 0, 24, 512); g.fillRect(0, 470, 1024, 30); },
    overalls: (g, o) => { g.fillStyle = o.shirt || '#c9473b'; g.fillRect(0, 0, 1024, 512); g.fillStyle = o.body || '#3d6fb6'; g.fillRect(360, 200, 304, 312); g.fillRect(0, 330, 1024, 182); g.fillRect(380, 0, 40, 220); g.fillRect(604, 0, 40, 220); },
    suit: (g, o) => { g.fillStyle = o.body || '#2b2f3a'; g.fillRect(0, 0, 1024, 512); g.fillStyle = '#ffffff'; g.beginPath(); g.moveTo(440, 0); g.lineTo(584, 0); g.lineTo(512, 200); g.fill(); g.fillStyle = o.tie || '#b8302a'; g.beginPath(); g.moveTo(500, 20); g.lineTo(524, 20); g.lineTo(532, 160); g.lineTo(512, 200); g.lineTo(492, 160); g.fill(); },
  };

  // --- cara (canvas que cubre el frente de la cabeza) ---
  function drawFace(g, s, o) {
    g.clearRect(0, 0, 512, 512); g.save(); g.translate(256, 280); g.scale(1.36, 1.36); g.translate(-256, -280);
    const k = '#161412'; g.strokeStyle = k; g.fillStyle = k; g.lineCap = 'round'; g.lineJoin = 'round';
    const lx = 192 + s.look * 26, rx = 320 + s.look * 26, ey = 238 + s.lookY * 14;
    const m = s.mood, blink = s.blink;
    const eye = (x, side) => {
      if (blink || m === 'happy' || m === 'laugh') { g.lineWidth = 9; g.beginPath(); if (m === 'happy' || m === 'laugh') g.arc(x, ey + 8, 20, PI * 1.15, PI * 1.85); else { g.moveTo(x - 20, ey); g.lineTo(x + 20, ey); } g.stroke(); return; }
      if (m === 'shock' || m === 'scared') { g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x, ey - 4, 30, 36, 0, 0, 7); g.fill(); g.lineWidth = 6; g.stroke(); g.fillStyle = k; g.beginPath(); g.arc(x + s.look * 8, ey - 2, 9, 0, 7); g.fill(); return; }
      // ojo base: pupila ovalada negra
      g.fillStyle = k; g.beginPath(); g.ellipse(x, ey, 14, 20, 0, 0, 7); g.fill();
      g.fillStyle = '#fff'; g.beginPath(); g.arc(x - 3, ey - 6, 3.5, 0, 7); g.fill();
      // párpado (la mirada "aburrida/segura" del estilo)
      const lid = m === 'smug' ? .55 : m === 'tired' ? .65 : m === 'angry' ? .18 : m === 'sad' || m === 'worried' ? .3 : .2;
      if (lid > 0) { g.fillStyle = o.skin || '#ffffff'; g.fillRect(x - 24, ey - 30, 48, 12 + 34 * lid); g.lineWidth = 7; g.beginPath(); const ly = ey - 18 + 34 * lid; const tilt = m === 'angry' ? (side * 8) : m === 'sad' || m === 'worried' ? (-side * 7) : 0; g.moveTo(x - 22, ly - tilt); g.lineTo(x + 22, ly + tilt); g.stroke(); }
    };
    eye(lx, 1); eye(rx, -1);
    // cejas
    g.lineWidth = 9;
    const by = ey - 46;
    if (m === 'angry' || m === 'yell') { g.beginPath(); g.moveTo(lx - 28, by - 10); g.lineTo(lx + 22, by + 10); g.moveTo(rx + 28, by - 10); g.lineTo(rx - 22, by + 10); g.stroke(); }
    else if (m === 'worried' || m === 'sad' || m === 'scared') { g.beginPath(); g.moveTo(lx - 24, by + 6); g.lineTo(lx + 20, by - 10); g.moveTo(rx + 24, by + 6); g.lineTo(rx - 20, by - 10); g.stroke(); }
    else if (m === 'shock') { g.beginPath(); g.arc(lx, by - 6, 22, PI * 1.2, PI * 1.8); g.stroke(); g.beginPath(); g.arc(rx, by - 6, 22, PI * 1.2, PI * 1.8); g.stroke(); }
    else if (m === 'smug') { g.beginPath(); g.moveTo(lx - 22, by + 4); g.lineTo(lx + 20, by + 2); g.moveTo(rx - 20, by - 6); g.quadraticCurveTo(rx, by - 14, rx + 24, by - 2); g.stroke(); }
    else if (o.brows !== false) { g.lineWidth = 7; g.beginPath(); g.moveTo(lx - 18, by); g.lineTo(lx + 18, by - 2); g.moveTo(rx - 18, by - 2); g.lineTo(rx + 18, by); g.stroke(); }
    // nariz pequeña
    if (o.nose) { g.lineWidth = 6; g.beginPath(); g.arc(256 + s.look * 26, ey + 50, 10, PI * .1, PI * .9); g.stroke(); }
    // boca
    const mx = 256 + s.look * 24, my = 326 + s.lookY * 10; const open = s.talkOpen;
    g.lineWidth = 8;
    if (m === 'yell' || m === 'laugh' || (open > .55 && m !== 'smug')) {
      const w = m === 'yell' ? 54 : 40, h = (m === 'yell' ? 50 : 30) * Math.max(.5, open);
      g.fillStyle = '#3a1614'; g.beginPath(); if (m === 'laugh') { g.moveTo(mx - w, my - 6); g.quadraticCurveTo(mx, my - 14, mx + w, my - 6); g.quadraticCurveTo(mx, my + h * 2.2, mx - w, my - 6); } else g.ellipse(mx, my + h * .3, w * .8, h, 0, 0, 7); g.fill(); g.stroke();
      g.save(); g.clip(); g.fillStyle = '#d9544d'; g.beginPath(); g.ellipse(mx, my + h * 1.1, w * .6, h * .55, 0, 0, 7); g.fill(); g.fillStyle = '#fff'; g.fillRect(mx - w, my - h - 8, w * 2, m === 'yell' ? 16 : 10); g.restore();
    } else if (open > .12) { g.fillStyle = '#3a1614'; g.beginPath(); g.ellipse(mx, my + 2, 18 + open * 10, 6 + open * 18, 0, 0, 7); g.fill(); g.stroke(); }
    else if (m === 'happy') { g.beginPath(); g.arc(mx, my - 14, 30, PI * .15, PI * .85); g.stroke(); }
    else if (m === 'sad' || m === 'worried' || m === 'scared') { g.beginPath(); g.arc(mx, my + 22, 24, PI * 1.2, PI * 1.8); g.stroke(); }
    else if (m === 'smug') { g.beginPath(); g.moveTo(mx - 26, my + 2); g.quadraticCurveTo(mx + 4, my + 8, mx + 28, my - 8); g.stroke(); }
    else if (m === 'angry') { g.beginPath(); g.moveTo(mx - 24, my + 6); g.lineTo(mx + 24, my + 6); g.stroke(); }
    else { g.beginPath(); g.moveTo(mx - 22, my); g.lineTo(mx + 22, my); g.stroke(); }
    // bigote / barba / pecas
    if (o.mustache) { g.fillStyle = o.hairColor || '#5a3a22'; g.strokeStyle = k; g.lineWidth = 5; const yy = my - 26; g.beginPath(); g.moveTo(mx, yy - 4); g.bezierCurveTo(mx - 30, yy - 22, mx - 64, yy - 8, mx - 70, yy + 12); g.bezierCurveTo(mx - 44, yy + 2, mx - 20, yy + 14, mx, yy + 6); g.bezierCurveTo(mx + 20, yy + 14, mx + 44, yy + 2, mx + 70, yy + 12); g.bezierCurveTo(mx + 64, yy - 8, mx + 30, yy - 22, mx, yy - 4); g.fill(); g.stroke(); }
    if (o.beard) { g.fillStyle = o.hairColor || '#5a3a22'; g.globalAlpha = .9; g.beginPath(); g.moveTo(120, 300); g.quadraticCurveTo(256, 520, 392, 300); g.quadraticCurveTo(256, 400, 120, 300); g.fill(); g.globalAlpha = 1; }
    if (o.stubble) { g.fillStyle = 'rgba(40,30,25,.25)'; for (let i = 0; i < 60; i++) { const a = (i * 2.4) % PI, rd = 90 + (i * 37 % 40); g.fillRect(256 + Math.cos(a) * rd * 1.2 - 2, 330 + Math.sin(a) * rd * .5, 4, 4); } }
    if (o.freckles) { g.fillStyle = '#d9a07a'; for (const [x, y] of [[180, 290], [196, 300], [168, 302], [332, 290], [316, 300], [344, 302]]) { g.beginPath(); g.arc(x, y, 4, 0, 7); g.fill(); } }
    if (o.glasses) { g.strokeStyle = k; g.lineWidth = 7; g.beginPath(); g.arc(lx, ey, 32, 0, 7); g.moveTo(rx + 32, ey); g.arc(rx, ey, 32, 0, 7); g.moveTo(lx + 32, ey); g.lineTo(rx - 32, ey); g.stroke(); }
    if (o.eyepatch) { g.fillStyle = k; g.beginPath(); g.ellipse(rx, ey, 30, 26, 0, 0, 7); g.fill(); g.lineWidth = 6; g.beginPath(); g.moveTo(40, ey - 70); g.lineTo(472, ey + 30); g.stroke(); }
    if (o.mask) { g.fillStyle = o.mask; g.strokeStyle = k; g.lineWidth = 6; g.beginPath(); g.moveTo(60, 290); g.quadraticCurveTo(256, 270, 452, 290); g.lineTo(256, 470); g.closePath(); g.fill(); g.stroke(); g.fillStyle = 'rgba(255,255,255,.5)'; for (const [x, y] of [[200, 330], [300, 340], [250, 400]]) { g.beginPath(); g.arc(x, y, 7, 0, 7); g.fill(); } }
    if (s.blush) { g.fillStyle = 'rgba(240,110,110,.35)'; g.beginPath(); g.ellipse(160, 300, 30, 16, 0, 0, 7); g.ellipse(352, 300, 30, 16, 0, 0, 7); g.fill(); }
    // gota de sudor
    g.restore();
    if (s.sweat) { g.fillStyle = '#7cc8f0'; g.strokeStyle = k; g.lineWidth = 5; const sx = 400, sy = 150 + (s.t * 60 % 40); g.beginPath(); g.moveTo(sx, sy - 34); g.quadraticCurveTo(sx + 26, sy + 2, sx, sy + 14); g.quadraticCurveTo(sx - 26, sy + 2, sx, sy - 34); g.fill(); g.stroke(); }
  }

  // --- sombreros ---
  function hat(kind, p, o) {
    const hg = new T.Group(); p.add(hg);
    const c = o.hatColor;
    if (kind === 'chef') {
      mesh(new T.CylinderGeometry(.42, .4, .42, 28), '#f7f7f5', hg, 0, .53, 0);
      const top = new T.Group(); top.position.y = .86; hg.add(top);
      for (let i = 0; i < 7; i++) { const a = i / 7 * PI * 2; mesh(new T.SphereGeometry(.26, 20, 14), '#ffffff', top, Math.cos(a) * .25, Math.sin(i * 1.7) * .03, Math.sin(a) * .25, .016); }
      mesh(new T.SphereGeometry(.32, 20, 14), '#ffffff', top, 0, .1, 0, .016);
      for (let i = 0; i < 5; i++) { const pl = mesh(new T.BoxGeometry(.012, .38, .012), '#cfcfcf', hg, Math.sin(i * .5 - 1) * .43, .55, Math.cos(i * .5 - 1) * .43, 0); }
    } else if (kind === 'captain') { // bicornio (media luna vista de frente)
      hg.scale.setScalar(.7); hg.position.y = .08;
      const g = new T.CylinderGeometry(.75, .75, .16, 40, 1, false, 0, PI); g.rotateX(PI / 2); g.rotateZ(PI / 2);
      const b = mesh(g, c || '#1f3170', hg, 0, .26, -.02, .022); b.scale.set(1.12, .62, 1);
      const tg = new T.TorusGeometry(.75, .04, 8, 48, PI); const rim = new T.Mesh(tg, L.tmat('#d6a92b')); rim.position.set(0, .26, .07); rim.scale.set(1.12, .62, 1); hg.add(rim);
      const ck = mesh(new T.CylinderGeometry(.12, .12, .05, 24), '#ffffff', hg, 0, .5, .1, .012); ck.rotation.x = PI / 2;
      const ck2 = mesh(new T.CylinderGeometry(.075, .075, .06, 24), '#2b55c9', hg, 0, .5, .11, 0); ck2.rotation.x = PI / 2;
      const ck3 = mesh(new T.CylinderGeometry(.032, .032, .07, 16), '#d63a2f', hg, 0, .5, .12, 0); ck3.rotation.x = PI / 2;
    } else if (kind === 'tricorn') {
      const crown = mesh(new T.SphereGeometry(.47, 28, 14, 0, PI * 2, 0, PI / 2), c || '#2a1d1a', hg, 0, .3, 0); crown.scale.y = .75;
      const brim = mesh(new T.CylinderGeometry(.72, .72, .06, 3), c || '#2a1d1a', hg, 0, .3, 0, .022); brim.rotation.y = PI / 2;
      const tr = new T.Mesh(new T.TorusGeometry(.6, .03, 6, 3), L.tmat('#d6a92b')); tr.rotation.x = PI / 2; tr.rotation.z = PI / 2 + PI; tr.position.y = .33; hg.add(tr);
      if (o.skull !== false) { const sk = mesh(new T.SphereGeometry(.08, 12, 8), '#ffffff', hg, 0, .52, .32, .01); }
      if (o.feather) { const f = mesh(new T.SphereGeometry(.4, 16, 10), o.feather === true ? '#f4f1e6' : o.feather, hg, .45, .7, -.05, .016); f.scale.set(.35, 1, .08); f.rotation.z = -.9; }
    } else if (kind === 'cowboy') {
      const brim = mesh(new T.CylinderGeometry(.82, .82, .05, 32), c || '#8a5a32', hg, 0, .34, 0, .02); brim.scale.z = .9;
      const cr = mesh(new T.CylinderGeometry(.36, .42, .42, 24), c || '#8a5a32', hg, 0, .55, 0); cr.scale.z = .85;
      L.tb(.86, .06, .8, '#3a2518', 0, .38, 0, hg, 0).scale.set(.98, 1, .98);
      const dent = mesh(new T.SphereGeometry(.36, 20, 10), c || '#8a5a32', hg, 0, .74, 0); dent.scale.set(1, .35, .8);
    } else if (kind === 'bandana') {
      const cap = mesh(new T.SphereGeometry(.53, 28, 14, 0, PI * 2, 0, PI * .36), c || '#2f6fd6', hg, 0, .03, 0);
      const tex = (() => { const [cv, g] = canv(256, 128); g.fillStyle = c || '#2f6fd6'; g.fillRect(0, 0, 256, 128); g.fillStyle = '#fff'; for (let y = 10; y < 128; y += 26) for (let x = 6; x < 256; x += 26) { g.beginPath(); g.arc(x + (y % 52 ? 13 : 0), y, 5, 0, 7); g.fill(); } const t = new T.CanvasTexture(cv); t.colorSpace = T.SRGBColorSpace; return t; })();
      cap.material = new T.MeshToonMaterial({ map: tex, gradientMap: G });
      const knot = mesh(new T.SphereGeometry(.1, 12, 8), c || '#2f6fd6', hg, .2, .2, -.45, .012);
    } else if (kind === 'cap') {
      const cap = mesh(new T.SphereGeometry(.53, 28, 14, 0, PI * 2, 0, PI * .37), c || '#c0392b', hg, 0, .04, 0);
      const bill = mesh(new T.CylinderGeometry(.34, .34, .04, 24, 1, false, -PI / 2, PI), c || '#c0392b', hg, 0, .26, .36, .016); bill.rotation.x = -.15; bill.scale.x = 1.1;
    } else if (kind === 'top') {
      mesh(new T.CylinderGeometry(.7, .7, .05, 32), c || '#1c1c1c', hg, 0, .38, 0, .02);
      mesh(new T.CylinderGeometry(.4, .38, .8, 28), c || '#1c1c1c', hg, 0, .78, 0);
      L.tc(.385, .385, .14, '#8a2a24', 0, .48, 0, hg, 28, 0);
    } else if (kind === 'beanie') {
      const b = mesh(new T.SphereGeometry(.55, 28, 14, 0, PI * 2, 0, PI * .36), c || '#d14b3d', hg, 0, .02, 0); b.scale.y = 1.1;
      mesh(new T.TorusGeometry(.48, .075, 10, 32), c || '#d14b3d', hg, 0, .26, 0, 0).rotation.x = PI / 2;
      mesh(new T.SphereGeometry(.13, 14, 10), '#ffffff', hg, 0, .66, 0, .012);
    } else if (kind === 'helmet') {
      const b = mesh(new T.SphereGeometry(.56, 28, 16, 0, PI * 2, 0, PI * .37), c || '#9aa3ad', hg, 0, .04, 0); b.scale.y = 1.08;
      mesh(new T.TorusGeometry(.51, .045, 8, 32), '#7c848d', hg, 0, .25, 0, 0).rotation.x = PI / 2;
      if (o.plume) { for (let i = 0; i < 5; i++) { const pl = mesh(new T.SphereGeometry(.13, 12, 8), o.plume, hg, 0, .55 + Math.sin(i / 4 * PI) * .12, .15 - i * .14, .012); pl.scale.set(.6, 1, 1); } }
      if (o.spike) mesh(new T.ConeGeometry(.12, .4, 12), c || '#9aa3ad', hg, 0, .68, 0, .012);
    } else if (kind === 'crown') {
      const cr = mesh(new T.CylinderGeometry(.38, .34, .3, 8, 1, true), '#e6b93a', hg, 0, .52, 0); cr.material = L.tmat('#e6b93a', { side: T.DoubleSide });
      for (let i = 0; i < 8; i++) { const a = i / 8 * PI * 2; mesh(new T.ConeGeometry(.07, .2, 6), '#e6b93a', hg, Math.cos(a) * .36, .76, Math.sin(a) * .36, .01); mesh(new T.SphereGeometry(.04, 8, 6), i % 2 ? '#d63a2f' : '#2b55c9', hg, Math.cos(a) * .37, .52, Math.sin(a) * .37, 0); }
    } else if (kind === 'hood') {
      const b = mesh(new T.SphereGeometry(.6, 28, 16, 0, PI * 2, 0, PI * .62), c || '#5b3a8a', hg, 0, -.08, -.04); b.scale.z = 1.05;
    } else if (kind === 'fur') {
      const b = mesh(new T.SphereGeometry(.56, 28, 16, 0, PI * 2, 0, PI * .36), c || '#7a5236', hg, 0, .06, 0); b.scale.y = 1.15; mesh(new T.TorusGeometry(.47, .12, 10, 32), '#efe6d2', hg, 0, .28, 0, 0).rotation.x = PI / 2;
    }
    return hg;
  }

  function hair(kind, p, o) {
    const c = o.hairColor || '#2a1d17';
    if (kind === 'tuft') { for (let i = 0; i < 3; i++) { const h = mesh(new T.ConeGeometry(.06, .22, 8), c, p, -.06 + i * .06, .55, .05, .01); h.rotation.z = (i - 1) * .4; } }
    if (kind === 'bun') { mesh(new T.SphereGeometry(.2, 14, 10), c, p, 0, .55, -.2); }
    if (kind === 'long') { const h = mesh(new T.SphereGeometry(.56, 28, 16, 0, PI * 2, 0, PI * .62), c, p, 0, 0, -.06); h.scale.set(1.02, 1.05, 1.05); h.rotation.x = -.35; }
    if (kind === 'bald') { }
  }

  // o: {costume:'chef'|'captain'|..., body, hat, hatColor, hair, hairColor, mustache, beard, skin, scale, belly}
  L.chibi = (o = {}) => {
    const root = new T.Group(); const rig = new T.Group(); root.add(rig);
    const S = o.scale || 1; rig.scale.setScalar(S);
    const skin = o.skin || '#ffffff';
    // piernas
    const legs = [];
    for (const sx of [-1, 1]) {
      const hip = new T.Group(); hip.position.set(sx * .14, .78, 0); rig.add(hip);
      const leg = new T.Mesh(new T.CylinderGeometry(.024, .024, .74, 8), BLACK); leg.position.y = -.37; leg.castShadow = true; hip.add(leg);
      const foot = new T.Mesh(new T.SphereGeometry(.075, 12, 8), BLACK); foot.scale.set(1, .6, 1.5); foot.position.set(0, -.74, .04); foot.castShadow = true; hip.add(foot);
      legs.push(hip);
    }
    // cuerpo frijol
    const [bc, bg] = canv(1024, 512); (COST[o.costume || 'plain'] || COST.plain)(bg, o);
    const btex = new T.CanvasTexture(bc); btex.colorSpace = T.SRGBColorSpace; btex.anisotropy = 8;
    const bgeo = new T.CapsuleGeometry(.37, .24, 8, 32); bgeo.rotateY(PI);
    const body = sh(new T.Mesh(bgeo, new T.MeshToonMaterial({ map: btex, gradientMap: GC }))); body.position.y = 1.13; body.scale.set(1, 1, .82 * (o.belly || 1)); hull(body, .03); rig.add(body);
    if (o.costume === 'captain' || o.epaulettes) for (const sx of [-1, 1]) { const ep = mesh(new T.CylinderGeometry(.11, .13, .05, 16), '#d6a92b', body, sx * .3, .33, 0, .012); ep.rotation.z = sx * .5; }
    if (o.scarf) { const sc = new T.Mesh(new T.TorusGeometry(.3, .09, 10, 28), L.tmat(o.scarf)); sc.rotation.x = PI / 2; sc.position.y = .37; sc.castShadow = true; hull(sc, .015); body.add(sc); const tail = mesh(new T.BoxGeometry(.14, .4, .06), o.scarf, body, .14, .22, .3, .012); tail.rotation.z = .15; }
    if (o.backpack) { const bp = mesh(new T.BoxGeometry(.56, .66, .3), o.backpack, body, 0, .05, -.4, .018); bp.rotation.x = -.08; mesh(new T.BoxGeometry(.4, .25, .1), o.backpack, bp, 0, -.12, -.18, .012); if (o.roll) { const rl = mesh(new T.CylinderGeometry(.13, .13, .62, 16), o.roll, bp, 0, .42, 0, .014); rl.rotation.z = PI / 2; } }
    if (o.cape) { const cp = mesh(new T.CylinderGeometry(.34, .52, 1.25, 20, 1, true, PI * .6, PI * .8), L.tmat(o.cape, { side: T.DoubleSide }), rig, 0, 1.1, -.04, 0); }
    if (o.puffy) { for (let i = 0; i < 3; i++) { const ring = new T.Mesh(new T.TorusGeometry(.37, .045, 8, 30), L.tmat(o.body || '#2f6fd6')); ring.rotation.x = PI / 2; ring.position.y = -.25 + i * .25; body.add(ring); } }
    if (o.belt) { const bl = new T.Mesh(new T.TorusGeometry(.36, .04, 8, 32), L.tmat(o.belt)); bl.rotation.x = PI / 2; bl.position.y = -.1; body.add(bl); }
    // brazos
    const arms = [];
    for (const sx of [-1, 1]) {
      const sho = new T.Group(); sho.position.set(sx * .33, 1.4, 0); rig.add(sho);
      const up = new T.Mesh(new T.CylinderGeometry(.021, .021, .4, 8), BLACK); up.position.y = -.2; up.castShadow = true; sho.add(up);
      const elb = new T.Group(); elb.position.y = -.4; sho.add(elb);
      const fo = new T.Mesh(new T.CylinderGeometry(.021, .021, .36, 8), BLACK); fo.position.y = -.18; fo.castShadow = true; elb.add(fo);
      const hand = new T.Group(); hand.position.y = -.37; elb.add(hand);
      const hb = new T.Mesh(new T.SphereGeometry(.05, 10, 8), BLACK); hand.add(hb);
      arms.push({ sho, elb, hand, sx });
    }
    // cabeza
    const neck = new T.Group(); neck.position.y = 1.6; rig.add(neck);
    const headG = new T.Group(); headG.position.y = .42; neck.add(headG);
    const head = sh(new T.Mesh(new T.SphereGeometry(.5, 40, 28), new T.MeshToonMaterial({ color: skin, gradientMap: GC }))); hull(head, .036); headG.add(head);
    head.scale.set(1, .96, .94);
    const [fc, fg] = canv(512, 512); const ftex = new T.CanvasTexture(fc); ftex.colorSpace = T.SRGBColorSpace; ftex.anisotropy = 8;
    const FW = 2.1, TS = .28 * PI, TL = .52 * PI;
    const face = new T.Mesh(new T.SphereGeometry(.503, 40, 28, PI / 2 - FW / 2 + PI, FW, TS, TL), new T.MeshToonMaterial({ map: ftex, gradientMap: GC, transparent: true, alphaTest: .02, polygonOffset: true, polygonOffsetFactor: -2 }));
    // SphereGeometry: frente (+Z) en phi = -PI/2 para x=-cos(phi)sin, z=sin(phi)sin -> usar phi=PI*1.5 con espejo; corregimos rotando
    face.rotation.y = PI; head.add(face);
    if (o.hat) hat(o.hat, headG, o);
    if (o.hair) hair(o.hair, headG, o);
    if (o.ears) for (const sx of [-1, 1]) mesh(new T.SphereGeometry(.1, 12, 8), skin, headG, sx * .49, -.02, 0, .012).scale.set(.5, 1, .8);
    // sombra suave de contacto
    const blob = new T.Mesh(new T.CircleGeometry(.5, 24), new T.MeshBasicMaterial({ color: '#000', transparent: true, opacity: .22, depthWrite: false })); blob.rotation.x = -PI / 2; blob.position.y = .012; blob.scale.set(1, .8, 1); root.add(blob);
    // props en mano
    const props = {};
    root.userData = { rig, head: headG, neck, body, arms, legs, face, props };

    const st = { t: 0, mood: 'neutral', look: 0, lookY: 0, talkOpen: 0, blink: false, sweat: false, blush: false };
    // poses de brazos: [hombroZ, hombroX, codoZ, codoX]
    const POSES = {
      idle: [[.12, 0, -.1, 0], [.12, 0, -.1, 0]],
      hips: [[.7, 0, -1.9, 0], [.7, 0, -1.9, 0]],
      point: [[.12, 0, -.1, 0], [.3, -1.45, 0, -.1]],
      pointL: [[.3, -1.45, 0, -.1], [.12, 0, -.1, 0]],
      up: [[2.6, 0, .2, 0], [2.6, 0, .2, 0]],
      shrug: [[.5, -.3, -1.6, -.4], [.5, -.3, -1.6, -.4]],
      hold: [[.25, -.6, -.2, -1.1], [.25, -.6, -.2, -1.1]],
      holdR: [[.12, 0, -.1, 0], [.25, -.6, -.2, -1.1]],
      pour: [[.3, -.9, -.2, -.6], [.5, -1.2, .4, -.3]],
      grab: [[.12, 0, -.1, 0], [.9, -1.2, -.3, -.2]],
      wave: [[.12, 0, -.1, 0], [2.4, 0, .8, 0]],
      cross: [[.3, -.8, -.2, -1.5], [.3, -.8, -.2, -1.5]],
      think: [[.12, 0, -.1, 0], [.2, -.4, -.4, -2.2]],
      panic: [[2.2, -.3, 1.2, 0], [2.2, -.3, 1.2, 0]],
      wheel: [[.4, -1.1, -.2, -.4], [.4, -1.1, -.2, -.4]],
      shout: [[.5, -.6, -1.4, -.5], [.5, -.6, -1.4, -.5]],
    };
    const curPose = [[.12, 0, -.1, 0], [.12, 0, -.1, 0]];
    root.userData.update = (t, s = {}, cam) => {
      st.t = t; st.mood = s.mood || 'neutral'; st.sweat = !!s.sweat; st.blush = !!s.blush;
      st.look = s.look || 0; st.lookY = s.lookY || 0;
      const seed = s.seed || 0;
      const bl = ((t + seed * 1.37) % 3.7); st.blink = s.blink !== undefined ? s.blink : bl < .12;
      const talk = s.talk ? (s.talk === true ? 1 : s.talk) : 0;
      st.talkOpen = talk ? Math.max(0, Math.sin(t * 17 + seed) * .5 + Math.sin(t * 7.3 + seed) * .5) * talk : 0;
      if (st.mood === 'yell') st.talkOpen = Math.max(.7, st.talkOpen);
      drawFace(fg, st, o); ftex.needsUpdate = true;
      // cuerpo: respiración / rebote al hablar
      const breath = Math.sin(t * 2.1 + seed) * .012;
      const tb = talk ? Math.abs(Math.sin(t * 8.5 + seed)) * .02 : 0;
      const walk = s.walk ? (t * (s.speed || 9) + seed) : null;
      const bounce = walk !== null ? Math.abs(Math.sin(walk)) * .06 : 0;
      body.scale.y = 1 + breath + tb; rig.position.y = bounce + (s.hop || 0);
      neck.position.y = 1.6 + breath * 2 + tb * 1.5;
      // cabeza mira a la cámara (parcialmente) + inclinaciones
      let yaw = s.headYaw || 0, pitch = s.headPitch || 0;
      if (cam && s.faceCam !== false) { const wp = new T.Vector3(); root.getWorldPosition(wp); const dx = cam.position.x - wp.x, dz = cam.position.z - wp.z; const a = Math.atan2(dx, dz) - root.rotation.y; let d = Math.atan2(Math.sin(a), Math.cos(a)); yaw += L.clamp(d, -.6, .6) * .55; }
      headG.rotation.set(pitch + (talk ? Math.sin(t * 5 + seed) * .03 : 0), yaw, (s.tilt || 0) + Math.sin(t * 1.3 + seed) * .025);
      rig.rotation.z = s.lean || 0; rig.rotation.x = s.leanX || 0;
      // piernas
      legs.forEach((h, i) => { h.rotation.x = walk !== null ? Math.sin(walk + i * PI) * .5 : 0; h.rotation.z = (s.spread || 0) * (i ? -1 : 1); });
      // brazos
      const pose = typeof s.pose === 'string' ? POSES[s.pose] : s.pose || POSES[talk && !s.pose ? 'idle' : 'idle'];
      const P = pose || POSES.idle;
      arms.forEach((a, i) => {
        const tg = P[i]; const k = s.poseK === undefined ? 1 : s.poseK;
        const g2 = (j) => L.lerp(POSES.idle[i][j], tg[j], k);
        const gest = talk && s.gesture !== false ? Math.sin(t * 4.2 + i * 1.7 + seed) * .12 : 0;
        a.sho.rotation.set(g2(1) + gest, 0, a.sx * (g2(0) + Math.sin(t * 2 + i) * .02));
        a.elb.rotation.set(g2(3) - gest * .6, 0, a.sx * g2(2));
        if (walk !== null && !s.pose) { a.sho.rotation.x = Math.sin(walk + i * PI + PI) * .45; }
      });
      if (s.flip !== undefined) rig.rotation.y = s.flip ? PI : 0;
    };
    // sujetar un objeto en la mano derecha (1) o izquierda (0)
    root.userData.holdIn = (obj, side = 1) => { arms[side].hand.add(obj); return obj; };
    root.traverse(m => { if (m.isMesh) m.receiveShadow = false; });
    root.userData.update(0, {});
    return root;
  };

  // ================= utilería =================
  L.prop = {
    shovel: () => { const g = new T.Group(); const h = mesh(new T.CylinderGeometry(.03, .03, 1.1, 8), '#8a5a32', g, 0, -.3, 0, .01); const bl = mesh(new T.BoxGeometry(.28, .32, .04), '#9aa3ad', g, 0, -.95, 0, .012); return g; },
    axe: () => { const g = new T.Group(); mesh(new T.CylinderGeometry(.03, .03, .9, 8), '#6b4226', g, 0, -.2, 0, .01); const hd = mesh(new T.BoxGeometry(.4, .07, .05), '#9aa3ad', g, .1, -.62, 0, .01); return g; },
    mallet: () => { const g = new T.Group(); mesh(new T.CylinderGeometry(.025, .025, .6, 8), '#8a5a32', g, 0, -.15, 0, .01); const hd = mesh(new T.CylinderGeometry(.09, .09, .25, 12), '#6b4226', g, 0, -.45, 0, .012); hd.rotation.z = PI / 2; return g; },
    candle: (p, x, y, z) => { const g = new T.Group(); g.position.set(x, y, z); p.add(g); mesh(new T.CylinderGeometry(.06, .06, .3, 14), '#f3ead2', g, 0, .15, 0, .01); const fl = new T.Mesh(new T.SphereGeometry(.045, 12, 8), new T.MeshBasicMaterial({ color: '#ffd36a' })); fl.scale.y = 2; fl.position.y = .36; g.add(fl); const gl = new T.Mesh(new T.SphereGeometry(.1, 12, 8), new T.MeshBasicMaterial({ color: '#ffb340', transparent: true, opacity: .35, depthWrite: false })); gl.position.y = .36; g.add(gl); const pl = new T.PointLight('#ffb35a', 3.5, 9, 1.4); pl.position.y = .5; g.add(pl); g.userData.light = pl; g.userData.flame = fl; return g; },
  };
  Object.assign(L.prop, {
    pick: () => { const g = new T.Group(); mesh(new T.CylinderGeometry(.025, .025, .8, 8), '#8a5a32', g, 0, -.2, 0, .01); const hd = mesh(new T.CylinderGeometry(.03, .012, .55, 8), '#8d949c', g, 0, -.58, 0, .01); hd.rotation.z = PI / 2; return g; },
    spear: () => { const g = new T.Group(); mesh(new T.CylinderGeometry(.02, .02, 1.8, 8), '#8a5a32', g, 0, .2, 0, .01); mesh(new T.ConeGeometry(.06, .25, 8), '#c9ced4', g, 0, 1.2, 0, .01); return g; },
    torch: () => { const g = new T.Group(); mesh(new T.CylinderGeometry(.035, .03, .6, 8), '#6b4226', g, 0, .1, 0, .01); const f = new T.Mesh(new T.ConeGeometry(.09, .28, 10), new T.MeshBasicMaterial({ color: '#ffb340' })); f.position.y = .5; g.add(f); const pl = new T.PointLight('#ff9a3a', 2.5, 6, 1.5); pl.position.y = .6; g.add(pl); g.userData.flame = f; return g; },
    shield: (c = '#c98a2e') => { const g = new T.Group(); const d = mesh(new T.CylinderGeometry(.5, .5, .06, 32), c, g, 0, 0, 0, .015); mesh(new T.CylinderGeometry(.14, .16, .1, 20), '#e0a640', g, 0, .05, 0, .01); const r = new T.Mesh(new T.TorusGeometry(.48, .03, 8, 36), L.tmat('#8a5a1e')); r.rotation.x = PI / 2; r.position.y = .03; g.add(r); return g; },
  });
  // caballo con galope. h.userData.update(t, {gallop, speed}); h.userData.saddle = grupo donde va el jinete
  L.horse = (col = '#8a5a32', mane = '#3a2418') => {
    const g = new T.Group(); const b = new T.Group(); g.add(b);
    const body = mesh(new T.CapsuleGeometry(.42, 1.1, 8, 20), col, b, 0, 1.45, 0, .02); body.rotation.x = PI / 2;
    const neck = new T.Group(); neck.position.set(0, 1.7, .75); b.add(neck);
    const nk = mesh(new T.CapsuleGeometry(.22, .6, 6, 14), col, neck, 0, .3, .1, .018); nk.rotation.x = .6;
    const head = mesh(new T.BoxGeometry(.32, .34, .7), col, neck, 0, .72, .42, .018); head.rotation.x = .35;
    mesh(new T.BoxGeometry(.3, .2, .25), '#2a1d17', head, 0, -.05, .32, .01);
    for (const sx of [-1, 1]) { mesh(new T.ConeGeometry(.06, .18, 6), col, neck, sx * .1, .98, .25, .01); const eye = new T.Mesh(new T.SphereGeometry(.045, 8, 6), BLACK); eye.position.set(sx * .165, .08, .05); head.add(eye); }
    const mn = mesh(new T.BoxGeometry(.08, .2, .7), mane, neck, 0, .55, -.02, .01); mn.rotation.x = .6;
    const tail = mesh(new T.CapsuleGeometry(.08, .6, 4, 8), mane, b, 0, 1.4, -1.05, .012); tail.rotation.x = -.6;
    const legs = []; for (const [x, z] of [[-.25, .55], [.25, .55], [-.25, -.55], [.25, -.55]]) { const hip = new T.Group(); hip.position.set(x, 1.2, z); b.add(hip); const up = mesh(new T.CylinderGeometry(.09, .07, .6, 8), col, hip, 0, -.3, 0, .012); const kn = new T.Group(); kn.position.y = -.6; hip.add(kn); mesh(new T.CylinderGeometry(.06, .06, .5, 8), col, kn, 0, -.25, 0, .012); mesh(new T.CylinderGeometry(.08, .09, .1, 8), '#2a1d17', kn, 0, -.52, 0, .01); legs.push({ hip, kn }); }
    const saddle = new T.Group(); saddle.position.set(0, 1.78, -.05); b.add(saddle);
    mesh(new T.BoxGeometry(.7, .12, .6), '#5a2e1a', saddle, 0, -.06, 0, .012);
    g.userData = { saddle, update: (t, o = {}) => { const sp = o.speed || 11, ph = t * sp + (o.seed || 0); if (o.gallop !== false) { b.position.y = Math.abs(Math.sin(ph)) * .12; b.rotation.x = Math.sin(ph) * .06; legs.forEach((l, i) => { const off = [0, .4, PI, PI + .4][i]; l.hip.rotation.x = Math.sin(ph + off) * .6; l.kn.rotation.x = Math.max(0, Math.sin(ph + off + 1.2)) * 1.1; }); neck.rotation.x = Math.sin(ph) * .1; tail.rotation.x = -.6 + Math.sin(ph * 1.3) * .2; } } };
    return g;
  };
  // fuego (fogata o antorcha grande)
  L.fire = (p, x, y, z, k = 1) => { const g = new T.Group(); g.position.set(x, y, z); g.scale.setScalar(k); p.add(g); for (let i = 0; i < 4; i++) { const lg = mesh(new T.CylinderGeometry(.06, .06, .8, 8), '#5a3a22', g, 0, .06, 0, .01); lg.rotation.z = PI / 2; lg.rotation.y = i * PI / 4; } const fl = []; for (let i = 0; i < 3; i++) { const f = new T.Mesh(new T.ConeGeometry(.28 - i * .07, .7 + i * .1, 10), new T.MeshBasicMaterial({ color: ['#ff7a1a', '#ffb340', '#ffe08a'][i] })); f.position.y = .4 + i * .05; g.add(f); fl.push(f); } const pl = new T.PointLight('#ff8a2a', 6 * k, 10 * k, 1.4); pl.position.y = .9; g.add(pl); g.userData.update = t => { fl.forEach((f, i) => { f.scale.set(1 + Math.sin(t * 13 + i) * .08, 1 + Math.sin(t * 9 + i * 2) * .15, 1); }); pl.intensity = 6 * k * (1 + Math.sin(t * 15) * .1); }; return g; };
  // partículas de nieve (sin escribir profundidad para que no saquen tinta)
  L.snow = (p, n = 1800, box = [30, 14, 30], center = [0, 6, 0], size = .09, color = '#ffffff') => {
    const pos = new Float32Array(n * 3), base = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { base[i * 3] = (L.rnd() - .5) * box[0]; base[i * 3 + 1] = L.rnd() * box[1]; base[i * 3 + 2] = (L.rnd() - .5) * box[2]; }
    const geo = new T.BufferGeometry(); geo.setAttribute('position', new T.BufferAttribute(pos, 3));
    const c = document.createElement('canvas'); c.width = c.height = 32; const g = c.getContext('2d'); const rg = g.createRadialGradient(16, 16, 1, 16, 16, 15); rg.addColorStop(0, 'rgba(255,255,255,1)'); rg.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = rg; g.fillRect(0, 0, 32, 32);
    const m = new T.PointsMaterial({ size, map: new T.CanvasTexture(c), color, transparent: true, depthWrite: false, sizeAttenuation: true });
    const pts = new T.Points(geo, m); pts.frustumCulled = false; pts.position.set(center[0] - 0, center[1] - box[1] / 2, center[2]); p.add(pts);
    pts.userData.update = (t, wind = 6, fall = 2.5) => { for (let i = 0; i < n; i++) { const ph = i * .37; let x = base[i * 3] + t * wind + Math.sin(t * 2 + ph) * .3, y = base[i * 3 + 1] - t * fall, z = base[i * 3 + 2] + Math.cos(t * 1.7 + ph) * .3; x = ((x + box[0] / 2) % box[0] + box[0]) % box[0] - box[0] / 2; y = ((y % box[1]) + box[1]) % box[1]; pos[i * 3] = x; pos[i * 3 + 1] = y; pos[i * 3 + 2] = z; } geo.attributes.position.needsUpdate = true; };
    return pts;
  };
  L.skyGrad = (top, bot, mid) => { const c = document.createElement('canvas'); c.width = 4; c.height = 256; const g = c.getContext('2d'); const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, top); if (mid) gr.addColorStop(.55, mid); gr.addColorStop(1, bot); g.fillStyle = gr; g.fillRect(0, 0, 4, 256); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t; };

  // ================= texturas dibujadas (líneas de tinta como en la referencia) =================
  L.inkTex = (kind, o = {}) => {
    const c = document.createElement('canvas'); c.width = c.height = 512; const g = c.getContext('2d');
    const base = o.color || '#e3a35c', ink = o.ink || 'rgba(40,24,12,.85)';
    g.fillStyle = base; g.fillRect(0, 0, 512, 512);
    if (kind === 'planks') { const n = o.n || 6, w = 512 / n; for (let i = 0; i < n; i++) { g.fillStyle = i % 2 ? 'rgba(255,255,255,.06)' : 'rgba(0,0,0,.05)'; g.fillRect(i * w, 0, w, 512); g.strokeStyle = 'rgba(120,70,30,.25)'; g.lineWidth = 2; for (let k = 0; k < 3; k++) { g.beginPath(); g.moveTo(i * w + 10 + k * w / 3, 0); g.bezierCurveTo(i * w + 20 + k * w / 3, 170, i * w + k * w / 3, 340, i * w + 14 + k * w / 3, 512); g.stroke(); } g.strokeStyle = ink; g.lineWidth = 5; g.beginPath(); g.moveTo(i * w, 0); g.lineTo(i * w, 512); g.stroke(); const y = ((i * 211) % 512); g.beginPath(); g.moveTo(i * w, y); g.lineTo(i * w + w, y); g.stroke(); } }
    if (kind === 'boards') { const n = o.n || 6, h = 512 / n; for (let i = 0; i < n; i++) { g.fillStyle = i % 2 ? 'rgba(255,255,255,.07)' : 'rgba(0,0,0,.04)'; g.fillRect(0, i * h, 512, h); g.strokeStyle = ink; g.lineWidth = 5; g.beginPath(); g.moveTo(0, i * h); g.lineTo(512, i * h); g.stroke(); } }
    if (kind === 'bricks') { const rows = o.n || 8, h = 512 / rows; for (let r = 0; r < rows; r++) { g.strokeStyle = ink; g.lineWidth = 5; g.beginPath(); g.moveTo(0, r * h); g.lineTo(512, r * h); g.stroke(); for (let x = (r % 2) * 64; x < 512; x += 128) { g.beginPath(); g.moveTo(x, r * h); g.lineTo(x, r * h + h); g.stroke(); } } }
    if (kind === 'plain') { g.strokeStyle = ink; g.lineWidth = 8; g.strokeRect(4, 4, 504, 504); }
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = 8; if (o.rep) t.repeat.set(...o.rep); return t;
  };
  L.inkMat = (kind, o = {}) => new T.MeshToonMaterial({ map: L.inkTex(kind, o), gradientMap: G });

  // ================= subtítulos estilo referencia =================
  // una palabra, MAYÚSCULA cursiva cómica blanca con borde negro, sobre franja oscura difusa
  const prevSubs = L.subs;
  L.subs = (t) => {
    if (window.SUBSTYLE !== 'rick') return prevSubs(t);
    const el = document.getElementById('sub');
    let w = null; for (let i = 0; i < (window.SUBS || []).length; i++) { const x = SUBS[i], nx = SUBS[i + 1]; if (t >= x.s - .03 && t < (nx ? Math.min(nx.s, x.e + .45) : x.e + .5)) { w = x; break; } }
    if (!w) { el.innerHTML = ''; return; }
    const k = L.clamp((t - w.s + .03) / .08); const sc = .86 + .14 * L.back(k);
    const word = w.w.replace(/[.,:;…"“”¡!¿?]+/g, '').toUpperCase();
    el.style.top = (window.SUBY || 1330) + 'px';
    el.innerHTML = `<div style="display:inline-block;position:relative;padding:10px 150px 16px;background:linear-gradient(90deg,rgba(12,10,16,0) 0%,rgba(12,10,16,.5) 22%,rgba(12,10,16,.55) 50%,rgba(12,10,16,.5) 78%,rgba(12,10,16,0) 100%)"><b style="display:inline-block;transform:scale(${sc.toFixed(3)}) skewX(-6deg);font-family:Bang,Mont;font-weight:400;font-size:92px;letter-spacing:3px;color:#fff;-webkit-text-stroke:10px #121010;paint-order:stroke fill;text-shadow:0 4px 0 rgba(0,0,0,.4)">${word}</b></div>`;
  };
})();
