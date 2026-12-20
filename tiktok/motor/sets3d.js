// Escenarios ricos para Shorts 3D (se carga después de lib3d.js). Usa window.L y window.THREE.
(function () {
  const T = THREE, PI = Math.PI;
  const tex = {};
  const canvasTex = (key, w, h, draw, rep) => {
    if (tex[key]) return tex[key];
    const t = L.textTex('', { w, h, draw });
    if (rep) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(rep[0], rep[1]); }
    return (tex[key] = t);
  };
  const texMat = (t, o = {}) => new T.MeshStandardMaterial(Object.assign({ map: t, roughness: .85 }, o));
  L.texBox = (w, h, d, t, x, y, z, p, o) => L.box(w, h, d, texMat(t, o), x, y, z, p);

  // ---------- texturas ----------
  L.woodTex = (c1 = '#b07a4a', c2 = '#9a6638', rep = [6, 6]) => canvasTex('wood' + c1 + rep, 256, 256, g => {
    for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? c1 : c2; g.fillRect(0, i * 32, 256, 32); g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(0, i * 32 + 30, 256, 2); g.fillRect(((i * 97) % 200) + 20, i * 32, 2, 32); }
  }, rep);
  L.tileTex = (c1 = '#e9e4da', c2 = '#d8d1c4', rep = [10, 10]) => canvasTex('tile' + c1 + rep, 128, 128, g => {
    g.fillStyle = c1; g.fillRect(0, 0, 128, 128); g.fillStyle = c2; g.fillRect(0, 0, 64, 64); g.fillRect(64, 64, 64, 64); g.strokeStyle = 'rgba(0,0,0,.08)'; g.strokeRect(0, 0, 128, 128);
  }, rep);
  L.carpetTex = (c = '#5a6b8a', rep = [8, 8]) => canvasTex('carpet' + c + rep, 128, 128, g => {
    g.fillStyle = c; g.fillRect(0, 0, 128, 128); for (let i = 0; i < 400; i++) { g.fillStyle = `rgba(${i % 2 ? 255 : 0},${i % 2 ? 255 : 0},${i % 2 ? 255 : 0},.05)`; g.fillRect((i * 37) % 128, (i * 61) % 128, 2, 2); }
  }, rep);
  L.windowsTex = (wall = '#7f8c9a', glass = '#bfe3f5', lit = .25, cols = 4, rows = 8) => canvasTex('win' + wall + glass + cols + rows, 256, 512, g => {
    g.fillStyle = wall; g.fillRect(0, 0, 256, 512); const cw = 256 / cols, rh = 512 / rows;
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const k = ((r * 7 + c * 13) % 10) / 10; g.fillStyle = k < lit ? '#ffe9a8' : glass; g.fillRect(c * cw + cw * .18, r * rh + rh * .2, cw * .64, rh * .6); g.fillStyle = 'rgba(255,255,255,.25)'; g.fillRect(c * cw + cw * .18, r * rh + rh * .2, cw * .2, rh * .6); }
  });
  L.booksTex = () => canvasTex('books', 256, 64, g => {
    const cs = ['#c0392b', '#2e86c1', '#27ae60', '#f39c12', '#8e44ad', '#16a085', '#d35400', '#2c3e50', '#e8d8b0'];
    let x = 0, i = 0; while (x < 256) { const w = 12 + (i * 7) % 14, h = 44 + (i * 11) % 20; g.fillStyle = cs[i % cs.length]; g.fillRect(x, 64 - h, w - 2, h); g.fillStyle = 'rgba(255,255,255,.35)'; g.fillRect(x + 2, 64 - h + 8, w - 6, 3); x += w; i++; }
  });

  // ---------- muebles y props ----------
  L.plant = (p, x, z, s = 1) => { const g = L.group(x, 0, z, p); L.cyl(.32 * s, .25 * s, .6 * s, 10, '#c46b3c', 0, .3 * s, 0, g); for (let i = 0; i < 7; i++) { const a = i / 7 * PI * 2; const lf = L.ball(.32 * s, 0, i % 2 ? '#3f8f45' : '#5aab4f', Math.cos(a) * .22 * s, (.85 + (i % 3) * .22) * s, Math.sin(a) * .22 * s, g); lf.scale.set(1, 1.5, 1); } return g; };
  L.bookshelf = (p, x, z, w = 2.4, h = 4, ry = 0) => { const g = L.group(x, 0, z, p); g.rotation.y = ry; const wood = '#7a4e2d'; L.box(w, h, .1, '#5b3a22', 0, h / 2, -.35, g); L.box(.12, h, .8, wood, -w / 2, h / 2, 0, g); L.box(.12, h, .8, wood, w / 2, h / 2, 0, g); const n = Math.floor(h / .9); for (let i = 0; i <= n; i++) L.box(w, .1, .8, wood, 0, .05 + i * (h - .1) / n, 0, g); for (let i = 0; i < n; i++) L.plane(w - .3, .7, L.booksTex(), 0, .1 + i * (h - .1) / n + .36, .1, g); return g; };
  L.frame = (p, x, y, z, w, h, t, ry = 0) => { const g = L.group(x, y, z, p); g.rotation.y = ry; L.box(w + .16, h + .16, .08, '#2b2b2b', 0, 0, 0, g); L.plane(w, h, t, 0, 0, .05, g); return g; };
  L.pendant = (p, x, y, z, c = '#f2c94c') => { const g = L.group(x, y, z, p); L.cyl(.02, .02, 2, 4, '#333', 0, 1, 0, g); L.cyl(.18, .6, .5, 12, c, 0, -.2, 0, g); const b = L.ball(.16, 1, L.mat('#fff6d8', { emissive: '#fff1c0', emissiveIntensity: 2 }), 0, -.45, 0, g); b.castShadow = false; const lt = new T.PointLight('#ffdca0', 6, 9, 1.6); lt.position.y = -.7; g.add(lt); return g; };
  L.rug = (p, x, z, w, d, c = '#b0413e') => { const g = L.group(x, 0, z, p); L.box(w, .03, d, c, 0, .015, 0, g); L.box(w - .4, .035, d - .4, '#e8c07a', 0, .02, 0, g); L.box(w - .7, .04, d - .7, c, 0, .025, 0, g); return g; };
  L.cooler = (p, x, z) => { const g = L.group(x, 0, z, p); L.box(.7, 2, .6, '#e6e9ee', 0, 1, 0, g); L.cyl(.3, .3, .9, 12, L.mat('#7cc6f0', { transparent: true, opacity: .75, roughness: .1 }), 0, 2.45, 0, g); return g; };
  L.cabinet = (p, x, z, c = '#8a96a3') => { const g = L.group(x, 0, z, p); L.box(1, 2.4, .9, c, 0, 1.2, 0, g); for (let i = 0; i < 3; i++) { L.box(.9, .02, .02, '#555', 0, .8 * i + .8, .46, g); L.box(.3, .08, .06, '#ddd', 0, .8 * i + .45, .47, g); } return g; };
  L.mug = (p, x, y, z, c = '#ffffff') => { const g = L.group(x, y, z, p); L.cyl(.1, .09, .22, 10, c, 0, .11, 0, g); L.cyl(.085, .085, .02, 10, '#5b3a22', 0, .21, 0, g); return g; };
  L.papers = (p, x, y, z, n = 5) => { const g = L.group(x, y, z, p); for (let i = 0; i < n; i++) { const s = L.box(.6, .02, .8, '#fbfaf5', 0, i * .025, 0, g); s.rotation.y = (i * .37) % .3 - .15; } return g; };
  L.crt = (p, x, y, z, t, s = 1) => { const g = L.group(x, y, z, p); L.box(1.3 * s, 1.1 * s, 1.1 * s, '#e3ddcc', 0, .55 * s, -.25 * s, g); L.box(1.15 * s, .95 * s, .1 * s, '#d7d0bd', 0, .58 * s, .32 * s, g); if (t) L.plane(.95 * s, .72 * s, t, 0, .6 * s, .38 * s, g, { glow: .55 }); L.box(1.1 * s, .06 * s, .4 * s, '#d7d0bd', 0, .02 * s, .75 * s, g); return g; };
  L.officeDesk = (p, x, z, o = {}) => { const g = L.group(x, 0, z, p); g.rotation.y = o.ry || 0; const top = o.color || '#8a5a3b'; L.box(3.2, .14, 1.6, top, 0, 1.55, 0, g); L.box(3, 1.45, .08, '#6b4426', 0, .78, -.7, g); for (const a of [-1, 1]) L.box(.1, 1.48, 1.5, '#6b4426', a * 1.5, .74, 0, g); if (o.screen) { if (o.crt) L.crt(g, -.2, 1.62, -.15, o.screen, .9); else { L.box(.5, .08, .35, '#333', -.2, 1.66, -.4, g); L.box(.1, .55, .1, '#333', -.2, 1.95, -.45, g); L.box(1.9, 1.2, .1, '#1d1d1f', -.2, 2.75, -.42, g); L.plane(1.78, 1.08, o.screen, -.2, 2.75, -.36, g, { glow: .55 }); } } L.box(1, .05, .35, '#2b2b2b', -.2, 1.65, .35, g); L.mug(g, 1, 1.62, .3, o.mug || '#e3342f'); L.papers(g, -1.2, 1.63, .2, 4); if (o.lamp !== false) { L.cyl(.15, .2, .05, 10, '#333', 1.2, 1.65, -.4, g); const arm = L.box(.05, .7, .05, '#333', 1.2, 2, -.4, g); arm.rotation.z = .3; L.cyl(.08, .22, .25, 10, '#2e7d4f', 1.05, 2.3, -.4, g); } return g; };

  // ---------- habitación / oficina con ventana y ciudad ----------
  // o: {w, d, h, wall, wall2, floor:'wood'|'tile'|'carpet', floorColor, window:true, city:true, sky, shelves, plants, lamps, rug, frames:[tex...], cooler, cabinet}
  L.room = (o = {}) => {
    const st = L.stage({ sky: o.sky || '#9fd3f2', ground: false, fog: false, hemi: o.hemi ?? 1.6, sun: o.sun ?? 1.8, sunPos: o.sunPos || [6, 10, 12], shadowExtent: 14, sunColor: '#fff1dc' });
    const s = st.scene; const w = o.w || 16, d = o.d || 12, h = o.h || 7.5;
    const fl = o.floor || 'wood';
    const ft = fl === 'tile' ? L.tileTex(o.floorColor || '#e9e4da') : fl === 'carpet' ? L.carpetTex(o.floorColor || '#5a6b8a') : L.woodTex(o.floorColor || '#b07a4a');
    L.texBox(w + 10, .2, d + 10, ft, 0, -.1, 0, s);
    const wall = o.wall || '#efe6d6', wall2 = o.wall2 || wall;
    // pared fondo (con hueco de ventana)
    const bz = -d / 2 + 2;
    if (o.window !== false) {
      const ww = o.winW || 6, wh = o.winH || 3.4, wy = o.winY || 4.3, wx = o.winX || 0;
      L.box((w - ww) / 2 + 6 + wx, h, .3, wall, -(w + ww) / 4 - 1.5 + wx / 2, h / 2, bz, s);
      L.box((w - ww) / 2 + 6 - wx, h, .3, wall, (w + ww) / 4 + 1.5 + wx / 2, h / 2, bz, s);
      L.box(ww, wy - wh / 2, .3, wall, wx, (wy - wh / 2) / 2, bz, s);
      L.box(ww, h - wy - wh / 2, .3, wall, wx, h - (h - wy - wh / 2) / 2, bz, s);
      for (const k of [-1, 0, 1]) L.box(.12, wh, .2, '#f4f4f4', wx + k * ww / 2, wy, bz + .05, s);
      L.box(ww, .12, .2, '#f4f4f4', wx, wy + wh / 2, bz + .05, s); L.box(ww + .4, .16, .5, '#f4f4f4', wx, wy - wh / 2, bz + .15, s);
      if (o.city !== false) { L.seed(o.seed || 4); for (let i = 0; i < 14; i++) { const bh = 6 + L.rnd() * 14, bw = 2.5 + L.rnd() * 3; const b = L.texBox(bw, bh, 3, L.windowsTex(['#8090a0', '#a08f7a', '#6f7f8f', '#9aa6b2'][i % 4], '#cfe9f7', .2, 4, Math.round(bh / 1.6)), -22 + i * 3.4 + L.rnd(), bh / 2 - 2, bz - 10 - L.rnd() * 10, s); b.castShadow = false; } }
    } else L.box(w + 12, h, .3, wall, 0, h / 2, bz, s);
    L.box(w + 12, .3, .1, '#d9ccb6', 0, .15, bz + .2, s); // zócalo
    if (o.side !== false) { L.box(.3, h, d, wall2, -w / 2, h / 2, bz + d / 2, s); L.box(.1, .3, d, '#d9ccb6', -w / 2 + .2, .15, bz + d / 2, s); }
    const props = L.group(0, 0, 0, s);
    if (o.shelves) L.bookshelf(props, -w / 2 + 2.2, bz + .6, 2.6, 4.2);
    if (o.plants !== false) { L.plant(props, (o.plantX ?? w / 2 - 1.5), bz + 1, 1.3); L.plant(props, -w / 2 + .9, bz + 4.5, 1.1); }
    if (o.cabinet) L.cabinet(props, w / 2 - 3, bz + .7);
    if (o.cooler) L.cooler(props, -w / 2 + 4.6, bz + .6);
    (o.frames || []).forEach((t, i) => L.frame(props, -w / 2 + .2, 4.3, bz + 3 + i * 2.6, 1.8, 1.3, t, PI / 2));
    if (o.lamps !== false) { L.pendant(props, -3, h - .2, bz + 4); L.pendant(props, 3, h - .2, bz + 4); }
    if (o.rug) L.rug(props, 0, bz + 5, 6, 4, o.rug === true ? '#b0413e' : o.rug);
    return { st, s, bz, props };
  };

  // ---------- calle de ciudad ----------
  L.street = (o = {}) => {
    const st = L.stage({ sky: o.sky || '#9fd3f2', ground: '#7d8a5a', sunPos: o.sunPos || [-8, 16, 10], shadowExtent: 26, hemi: o.hemi ?? 2 }); const s = st.scene;
    L.box(200, .2, 10, '#4a4f57', 0, 0, 6, s); for (let i = -12; i <= 12; i++) L.box(2, .03, .25, '#f2f2f2', i * 5, .11, 6, s);
    L.box(200, .3, 5, '#c9c2b5', 0, .15, 0, s); L.box(200, .3, 5, '#c9c2b5', 0, .15, 13, s);
    L.seed(o.seed || 9); const cols = ['#c97b5a', '#e0c28c', '#8fa7b5', '#b5836b', '#d9d2c2', '#9b8fb0'];
    for (let i = 0; i < 12; i++) { const bh = 8 + L.rnd() * 12, bw = 5 + L.rnd() * 2; const c = cols[i % cols.length]; const b = L.texBox(bw, bh, 6, L.windowsTex(c, '#bfe3f5', .15, 3, Math.round(bh / 2)), -33 + i * 6.2, bh / 2, -6, s); L.box(bw + .3, .4, 6.3, '#5b5b5b', -33 + i * 6.2, bh + .2, -6, s); }
    for (let i = -4; i <= 4; i++) { L.tree(i * 7 + 2, 1.6, .8, s); const lp = L.group(i * 7 - 1.5, 0, 2.2, s); L.cyl(.08, .1, 4.4, 6, '#333', 0, 2.2, 0, lp); L.box(.7, .2, .35, '#333', .3, 4.4, 0, lp); }
    if (o.cars !== false) { L.car(-8, 5, '#c0392b', s, PI / 2); L.car(9, 7.4, '#2e86c1', s, -PI / 2); }
    L.clouds(s, 6, 26, 60, -40);
    return { st, s };
  };

  // ---------- garaje / cuarto de estudiantes ----------
  L.garage = (o = {}) => {
    const r = L.room({ wall: '#c9b79a', wall2: '#bba78a', floor: 'tile', floorColor: '#a9a39a', window: false, lamps: false, plants: false, sky: '#2c3440', hemi: 1.5, sun: 1.2 });
    const { s, bz, props } = r;
    // puerta de garaje con lamas
    for (let i = 0; i < 8; i++) L.box(7, .5, .1, '#e8e2d6', 3, .3 + i * .55, bz + .2, s);
    for (let i = 0; i < 6; i++) L.box(1.2, .9, 1, ['#b8925a', '#a8824a'][i % 2], -6 + (i % 3) * 1.25, .45 + Math.floor(i / 3) * .9, bz + 1.2, props);
    L.pendant(props, 0, 7.2, bz + 4, '#3a3a3a');
    L.frame(props, -2.5, 4.5, bz + .2, 2, 1.4, L.textTex('STANFORD', { w: 400, h: 280, bg: '#8c1515', fg: '#fff' }));
    return r;
  };

  // ---------- multitud que camina ----------
  L.crowd = (p, n = 8, o = {}) => {
    const shirts = ['#c0392b', '#2e86c1', '#27ae60', '#f39c12', '#8e44ad', '#16a085', '#d35400', '#e84393'];
    const hairs = ['#2a1c14', '#6b4226', '#1c140f', '#c9a15a', '#8a5a2b'];
    const skins = ['#f1d2b0', '#e3b48c', '#c68a5e', '#8d5a3b', '#f4dcc0'];
    const ps = []; for (let i = 0; i < n; i++) { const P = L.person({ shirt: shirts[i % 8], hair: hairs[i % 5], skin: skins[(i * 3) % 5], hairStyle: ['short', 'long', 'bun', 'short'][i % 4], pants: ['#2b3a55', '#3b3b3b', '#5a4a3a'][i % 3] }); P.root.position.set((o.x0 ?? -10) + i * (o.dx ?? 2.6), 0, (o.z ?? 0) + (i % 3) * (o.dz ?? .9)); P.root.rotation.y = o.ry ?? PI / 2; p.add(P.root); ps.push(P); }
    return { ps, update: (lt) => ps.forEach((P, i) => { if (o.walk !== false) { P.root.position.x += 0; P.root.position.x = (o.x0 ?? -10) + i * (o.dx ?? 2.6) + lt * (o.speed ?? 1.2); } P.update(lt + i * .7, { walk: o.walk !== false, mood: o.mood || 'happy', seed: i }); }) };
  };
})();
