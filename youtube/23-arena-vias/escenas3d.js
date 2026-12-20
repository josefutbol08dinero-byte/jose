// Short 23 — La arena en las vías (estilo toon 3D de referencia)
window.HQ = { toon: true };
window.SUBSTYLE = 'rick';
window.CAMK = 1.3;
window.SHOTS = function (at) {
  const PI = Math.PI, T = THREE;
  const shots = [];
  const S = (name, start, build, sfx = []) => shots.push({ name, at: start, build, ov: [], sfx });
  const pack = (st, u) => ({ scene: st.scene, cam: st.cam, update: u });
  const post = (o) => Object.assign(window.POST, { vig: .45, sat: 1.1, contrast: 1.06, warm: .03, lift: 0, ink: 1 }, o);
  const put = (c, x, z, ry, s) => { c.position.set(x, 0, z); c.rotation.y = ry || 0; s.add(c); return c; };
  const U = (c, lt, o, cam) => c.userData.update(lt, o, cam);

  // ---------- personajes ----------
  const fogonero = () => L.chibi({ costume: 'stripes', body: '#f2c230', stripe: '#e0a81e', hat: 'cap', hatColor: '#2f5bd0', scarf: '#d63a2f', freckles: true });
  const maquinista = () => L.chibi({ costume: 'vest', body: '#d9c9a6', vest: '#6b3f24', hat: 'cap', hatColor: '#1c1c1c', mustache: true, hairColor: '#9a9a9a', scale: 1.05 });
  const forajido = (i = 0) => L.chibi({ costume: 'plain', body: ['#6a3a9a', '#5a2f86', '#7a46ac'][i % 3], belt: '#2a1d17', hat: 'cowboy', hatColor: '#1e1a18', mask: ['#b8302a', '#2f5bd0', '#b8302a'][i % 3] });
  const jinete = (s, i, x, z) => { const h = L.horse(['#8a5a32', '#5a3a22', '#a8743e'][i % 3]); h.position.set(x, 0, z); s.add(h); const r = forajido(i); r.position.y = -.72; h.userData.saddle.add(r); return { h, r }; };
  const sack = () => { const g = new T.Group(); const b = L.tm(new T.SphereGeometry(.26, 14, 10), '#c9a36a', g, 0, -.15, .12, .015); b.scale.set(1, 1.2, .9); return g; };

  // ---------- texturas ----------
  const tex = (w, h, draw, rep = [1, 1]) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(...rep); t.anisotropy = 8; return t; };
  const sandT = (col) => tex(256, 256, (g) => { g.fillStyle = col; g.fillRect(0, 0, 256, 256); L.seed(2); for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(${L.rnd() > .5 ? '120,70,40' : '255,220,170'},.16)`; g.beginPath(); g.arc(L.rnd() * 256, L.rnd() * 256, 2 + L.rnd() * 5, 0, 7); g.fill(); } }, [30, 30]);

  // ---------- locomotora + vagones ----------
  const loco = (p) => {
    const g = L.group(0, 0, 0, p); const W = [];
    L.tb(1.6, .35, 6.2, '#2a2a2e', 0, .95, 0, g, .02);
    const boiler = L.tc(.72, .72, 3.6, '#2c2f36', 0, 1.85, .9, g, 28, .03); boiler.rotation.x = PI / 2;
    for (const z of [-.4, .7, 1.8]) { const r = L.tc(.75, .75, .12, '#c9a13a', 0, 1.85, z, g, 28, .01); r.rotation.x = PI / 2; }
    const fr = L.tc(.74, .74, .1, '#1c1c20', 0, 1.85, 2.72, g, 28, .02); fr.rotation.x = PI / 2;
    const lamp = L.tb(.4, .4, .4, '#c9a13a', 0, 2.75, 2.5, g, .015); const lg = new T.Mesh(new T.CircleGeometry(.14, 16), new T.MeshBasicMaterial({ color: '#fff2b0' })); lg.position.set(0, 2.75, 2.71); g.add(lg);
    const stack = L.tc(.42, .16, .8, '#1c1c20', 0, 3.05, 2.05, g, 20, .02); L.tc(.2, .2, .5, '#1c1c20', 0, 2.55, 2.05, g, 16, .02);
    const dome = L.ts(.32, '#c9a13a', 0, 2.62, .9, g, .015); dome.scale.y = .8;   // domo de arena
    L.ts(.25, '#2c2f36', 0, 2.62, -.2, g, .015);
    // cabina
    L.tb(1.7, .8, 1.6, '#8a2a24', 0, 1.52, -1.8, g, .03); L.tb(1.7, 1.6, .15, '#8a2a24', 0, 2.7, -1.05, g, .02); for (const [x, z] of [[-.8, -2.55], [.8, -2.55]]) L.tb(.12, 2, .12, '#6a1f1a', x, 2.9, z, g, .01); L.tb(1.95, .15, 1.95, '#2a2a2e', 0, 3.95, -1.8, g, .02);
    const win = L.tb(.6, .6, .05, '#bfe3f7', .5, 2.85, -.97, g, .01); win.material = L.tmat('#a9d6f0', { emissive: '#4a7a9a', emissiveIntensity: .3 });
    // quitapiedras rojo
    const cc = L.tm(new T.ConeGeometry(.9, .9, 4), '#c0392b', g, 0, .65, 3.2, .02); cc.rotation.set(PI / 2, PI / 4, 0); cc.scale.set(1, 1, .45);
    L.tb(1.5, .1, .6, '#5a3a22', 0, 1.1, 3.0, g, .015);
    // ruedas
    for (const [z, r] of [[1.9, .42], [.9, .7], [-.6, .7], [2.7, .35]]) for (const sx of [-1, 1]) { const w = L.tc(r, r, .14, '#b8302a', sx * .82, r, z, g, 24, .015); w.rotation.z = PI / 2; const hub = L.tc(r * .25, r * .25, .18, '#c9a13a', 0, 0, 0, w, 12, 0); W.push(w); }
    const rod = L.tb(.06, .08, 1.6, '#c9ced4', .92, .7, .15, g, .01);
    // tubos de arena a los rieles
    const pipes = []; for (const sx of [-1, 1]) { const pp = L.tc(.04, .04, 1.9, '#c9a13a', sx * .55, 1.6, .9, g, 8, .01); pp.rotation.z = sx * -.25; pipes.push(pp); }
    return { g, W, stack, dome, rod, pipes, win };
  };
  const vagon = (p, z) => { const g = L.group(0, 0, z, p); L.tb(1.7, 1.5, 3.6, '#9a6a3e', 0, 1.75, 0, g, .03); L.tb(1.9, .14, 3.9, '#5a3a22', 0, 2.56, 0, g, .02); for (let i = -1; i <= 1; i++) L.tb(.05, .5, .6, '#ffe3a0', .86, 1.95, i * 1.1, g, .01).material = new T.MeshBasicMaterial({ color: '#ffd98a' }); L.tb(1.6, .3, 3.8, '#2a2a2e', 0, .85, 0, g, .02); const rail = L.tb(1.5, .06, .06, '#1c1c1c', 0, 1.9, -1.95, g, .01); for (const x of [-.7, .7]) L.tb(.06, .6, .06, '#1c1c1c', x, 1.6, -1.95, g, .01); const W = []; for (const zz of [-1.2, 1.2]) for (const sx of [-1, 1]) { const w = L.tc(.38, .38, .12, '#2a2a2e', sx * .78, .38, zz, g, 18, .012); w.rotation.z = PI / 2; W.push(w); } return { g, W, rail }; };
  const humo = (p, n = 14) => { const ps = []; for (let i = 0; i < n; i++) { const m = new T.Mesh(new T.SphereGeometry(.35, 14, 10), L.tmat('#5a5a62')); L.hull(m, .02); p.add(m); ps.push(m); } return { ps, update: (t, src, wind = [0, 0, -3]) => ps.forEach((m, i) => { const ph = (t * .9 + i / n) % 1; m.position.set(src.x + wind[0] * ph, src.y + ph * 3.2, src.z + wind[2] * ph * 1.4 + Math.sin(i) * .3 * ph); m.scale.setScalar(.4 + ph * 2.2); m.visible = ph > .02; }) }; };

  // ---------- escenario: desierto con vías (el mundo se desplaza, el tren queda fijo) ----------
  const oeste = (o = {}) => {
    const rain = !!o.rain;
    const st = L.stage({ ground: false, fog: false, hemi: rain ? 2 : 1.6, sun: rain ? 1.7 : 2.6, sunColor: rain ? '#c9d4ea' : '#ffe2b0', sunPos: [10, 14, 6], hemiSky: rain ? '#8a9ab8' : '#bfd8ff', hemiGround: '#a86a3e', shadowExtent: 16 });
    const s = st.scene; s.background = rain ? L.skyGrad('#3a4258', '#9aa4b8', '#5f6880') : L.skyGrad('#2f7fd6', '#ffd9a0', '#8ec0ef'); s.fog = new T.Fog(rain ? '#8a94a8' : '#f2c79a', rain ? 35 : 25, 120);
    const world = L.group(0, 0, 0, s);
    const gnd = new T.Mesh(new T.PlaneGeometry(400, 400), new T.MeshToonMaterial({ map: sandT(rain ? '#a8744a' : '#d9a066') })); gnd.rotation.x = -PI / 2; gnd.receiveShadow = true; world.add(gnd);
    L.tb(2.6, .12, 400, '#8a7a6a', 0, .06, 0, world, 0);
    for (const x of [-.72, .72]) L.tb(.1, .12, 400, '#8d949c', x, .2, 0, world, 0);
    const ties = []; for (let i = 0; i < 70; i++) ties.push(L.tb(2.2, .1, .3, '#5a3a22', 0, .13, -60 + i * 1.7, world, .01));
    const props = []; L.seed(o.seed || 7);
    for (let i = 0; i < 26; i++) { const side = i % 2 ? 1 : -1; const x = side * (6 + L.rnd() * 30), z = -60 + L.rnd() * 120; let m; if (L.rnd() < .45) { m = L.group(x, 0, z, world); L.tc(.25, .3, 1.8, '#3f8a4a', 0, .9, 0, m, 10, .02); const a1 = L.tc(.16, .16, .7, '#3f8a4a', .35, 1.2, 0, m, 8, .015); a1.rotation.z = -1; L.tc(.16, .16, .5, '#3f8a4a', .6, 1.5, 0, m, 8, .015); } else { m = L.tm(new T.CylinderGeometry(1.2 + L.rnd() * 2, 1.8 + L.rnd() * 2.5, 2 + L.rnd() * 4, 7), rain ? '#8a4a32' : '#b5523a', world, x, 1.5, z, .03); m.position.y = m.geometry.parameters.height / 2; } props.push({ m, z }); }
    for (let i = 0; i < 6; i++) { const mz = L.tm(new T.CylinderGeometry(8 + i, 11 + i, 10 + (i % 3) * 4, 8), rain ? '#6a4a48' : '#c0684a', s, -60 + i * 24, 5, -90 - (i % 2) * 20, .1); }
    const rainP = rain ? L.snow(s, 2600, [26, 16, 26], [0, 8, 0], .05, '#cfe0ff') : null;
    const scroll = (t, speed = 14) => { const off = t * speed; ties.forEach((tt, i) => { tt.position.z = ((-60 + i * 1.7 - off) % 119 + 119) % 119 - 60; }); props.forEach(p => { p.m.position.z = ((p.z - off + 60) % 120 + 120) % 120 - 60; }); gnd.material.map.offset.y = off / 400 * 30; };
    return { st, s, world, scroll, rainP };
  };
  const tren = (s, z = 0) => { const lo = loco(s); lo.g.position.z = z; const v1 = vagon(s, z - 5.2); const v2 = vagon(s, z - 9.2); return { lo, v1, v2, spin: (t, sp = 14) => { [...lo.W, ...v1.W, ...v2.W].forEach(w => { w.rotation.x = -t * sp; }); lo.rod.position.y = .7 + Math.sin(t * sp) * .12; lo.rod.position.z = .15 + Math.cos(t * sp) * .15; } }; };
  const lightning = (s) => { const b = new T.Mesh(new T.PlaneGeometry(1.2, 22), new T.MeshBasicMaterial({ color: '#ffffff', transparent: true, depthWrite: false })); b.position.set(-8, 14, -60); s.add(b); return b; };

  // ======================= TOMAS =======================
  // 1 — colgado del frente tirando arena, forajidos detrás (dolly hacia atrás delante del tren)
  S('frente', 0, () => { const W = oeste(); const tr = tren(W.s); const f = put(fogonero(), 0, 0, 0, W.s); f.position.set(0, .95, 3.25); f.userData.holdIn(sack(), 1); const js = [jinete(W.s, 0, -3, -12), jinete(W.s, 1, 2.8, -14)]; const sm = humo(W.s);
    const grains = []; for (let i = 0; i < 30; i++) { const gr = new T.Mesh(new T.SphereGeometry(.03, 6, 4), L.tmat('#e0b878')); W.s.add(gr); grains.push(gr); }
    return pack(W.st, lt => { post({}); L.focus(6, .6, 10); W.scroll(lt); tr.spin(lt); sm.update(lt, { x: 0, y: 3.3, z: 2.05 }); const thr = Math.sin(lt * 6); grains.forEach((g, i) => { const ph = (lt * 1.5 + i / 30) % 1; g.position.set(.3 + ph * .6 * Math.sin(i), 1.7 - ph * 1.6, 3.6 + ph * .8); }); js.forEach((j, i) => { j.h.userData.update(lt, { seed: i }); U(j.r, lt, { mood: 'laugh', pose: 'holdR', spread: .6, seed: i, faceCam: false }, W.st.cam); }); L.camPath(W.st.cam, [[0, [1.2, 2.2, 8], [0, 1.9, 2]], [3.2, [2.2, 3, 11], [0, 1.8, 0]]], lt); U(f, lt, { mood: 'smug', pose: [[.12, 0, -.1, 0], [.5, -1.1 + thr * .5, -.3, -.4]], lookY: -.6, headPitch: .3, seed: 1 }, W.st.cam); }); }, [{ t: 0, type: 'whoosh' }]);
  // 2 — una banda de forajidos galopando detrás (travelling lateral)
  S('banda', at('con una banda'), () => { const W = oeste({ seed: 9 }); const js = [jinete(W.s, 0, 0, 0), jinete(W.s, 1, 2.2, -2.2), jinete(W.s, 2, -1.8, -3.4)];
    return pack(W.st, lt => { post({}); L.focus(6.5, .7, 12); W.scroll(lt, 12); js.forEach((j, i) => { j.h.userData.update(lt, { seed: i * 2 }); U(j.r, lt, { mood: i === 0 ? 'laugh' : 'angry', pose: i === 1 ? 'wave' : 'holdR', spread: .6, seed: i, faceCam: true }, W.st.cam); }); L.camPath(W.st.cam, [[0, [6.5, 2.6, 2.4], [0, 1.9, -.8]], [2.4, [6, 2.3, .8], [0, 1.9, -1.2]]], lt); }); }, [{ t: .1, type: 'thud' }, { t: .5, type: 'thud' }]);
  // 3 — el maquinista lo agarró del chaleco (plano de dos en la cabina)
  S('agarra', at('El maquinista lo'), () => { const W = oeste(); const tr = tren(W.s); const m = put(maquinista(), .2, -1.7, PI / 2 + .4, W.s); m.position.y = 1.12; const f = put(fogonero(), .95, -1.5, .6, W.s); f.position.y = 1.12;
    return pack(W.st, lt => { post({}); L.focus(4.8, .9, 12); W.scroll(lt); tr.spin(lt); L.camPath(W.st.cam, [[0, [4.4, 3.2, .8], [.6, 2.7, -1.5]], [2.4, [4.1, 3.1, .2], [.6, 2.75, -1.5]]], lt, .02); U(m, lt, { mood: 'angry', pose: 'grab', talk: .5, seed: 2, faceCam: false, headYaw: .4 }, W.st.cam); U(f, lt, { mood: 'smug', pose: 'holdR', seed: 1 }, W.st.cam); }); }, [{ t: 0, type: 'swish' }]);
  // 4 — "nos van a asaltar y tú estás jugando con arena"
  S('grita', at('nos van'), () => { const W = oeste(); const tr = tren(W.s); const m = put(maquinista(), .3, -1.7, PI / 2 + .5, W.s); m.position.y = 1.12;
    return pack(W.st, lt => { post({ vig: .5 }); L.focus(4.4, 1.3, 16); W.scroll(lt); tr.spin(lt); L.camPath(W.st.cam, [[0, [4.4, 3.4, -.6], [.3, 3.3, -1.7]], [2.6, [3.9, 3.35, -.8], [.3, 3.32, -1.7]]], lt, .015); U(m, lt, { mood: 'yell', talk: 1, pose: 'shout', sweat: true, seed: 2 }, W.st.cam); }); });
  // 5 — ni lo miró, solo señaló la montaña
  S('senala', at('Pero él ni'), () => { const W = oeste(); const tr = tren(W.s); const f = put(fogonero(), 0, 0, PI * .15, W.s); f.position.set(.1, .95, 3.25);
    return pack(W.st, lt => { post({}); L.focus(4.8, 1, 14); W.scroll(lt); tr.spin(lt); L.camPath(W.st.cam, [[0, [1.8, 2.7, 7.6], [0, 2.9, 3.2]], [1.6, [1.6, 2.6, 7.2], [0, 2.9, 3.2]], [2.8, [-.6, 3.3, 6], [-6, 5, 20]]], lt); U(f, lt, { mood: 'smug', pose: 'point', seed: 3, faceCam: lt < 1.6 }, W.st.cam); }); });
  // 6 — "Directo a la cuesta" (montaña, relámpago)
  S('cuesta', at('Directo'), () => { const W = oeste({ rain: true, seed: 3 }); W.world.rotation.x = 0; const hill = L.tm(new T.BoxGeometry(14, 30, 60), '#8a4a32', W.s, 0, -12, -40, .1); hill.rotation.x = .38; const rl = L.group(0, 0, 0, W.s); for (const x of [-.72, .72]) { const r = L.tb(.12, .12, 50, '#8d949c', x, 4.9, -30, rl, 0); r.rotation.x = .38; } const bolt = lightning(W.s);
    return pack(W.st, lt => { post({ vig: .5, sat: .9 }); L.focus(20, .2, 6); W.rainP.userData.update(lt, 3, 16); const fl = lt > .5 && lt < .7 || lt > .85 && lt < .95; bolt.visible = fl; window.POST.lift = fl ? .25 : 0; L.camPath(W.st.cam, [[0, [2, 2.4, 14], [0, 5, -20]], [1.3, [1.4, 2.2, 12], [0, 5.6, -20]]], lt); }); }, [{ t: .5, type: 'crack' }]);
  // 7 — el maquinista grita que con lluvia no subirían (lluvia)
  S('lluvia', at('El maquinista gritó'), () => { const W = oeste({ rain: true }); const tr = tren(W.s); const m = put(maquinista(), .3, -1.7, PI / 2 + .5, W.s); m.position.y = 1.12;
    return pack(W.st, lt => { post({ vig: .5, sat: .92 }); L.focus(4.6, 1.2, 16); W.scroll(lt, 8); tr.spin(lt, 8); W.rainP.userData.update(lt, 3, 16); L.camPath(W.st.cam, [[0, [4.6, 3.3, -.2], [.3, 3.2, -1.7]], [4.2, [4, 3.2, -.9], [.3, 3.25, -1.7]]], lt, .01); U(m, lt, { mood: lt < 2 ? 'angry' : 'yell', talk: 1, pose: lt < 1.2 ? [[.12, 0, -.1, 0], [.3, -1.2, -.4, -2.4]] : 'shout', sweat: true, seed: 2 }, W.st.cam); }); });
  // 8 — "la arena nos va a subir"
  S('subir', at('la arena nos'), () => { const W = oeste({ rain: true }); const tr = tren(W.s); const f = put(fogonero(), 0, 0, PI * .1, W.s); f.position.set(.1, .95, 3.25); f.userData.holdIn(sack(), 1);
    return pack(W.st, lt => { post({ vig: .5, sat: .95 }); L.focus(3.4, 1.4, 16); W.scroll(lt, 8); tr.spin(lt, 8); W.rainP.userData.update(lt, 3, 16); L.camPath(W.st.cam, [[0, [.9, 3.2, 6.6], [0, 3.05, 3.25]], [1.5, [.6, 3.15, 6.2], [0, 3.05, 3.25]]], lt); U(f, lt, { mood: 'smug', talk: .8, pose: 'holdR', seed: 4 }, W.st.cam); }); });
  // 9 — una bala rompió la ventanilla
  S('bala', at('Entonces una'), () => { const W = oeste({ rain: true }); const tr = tren(W.s); const m = put(maquinista(), .2, -1.7, PI / 2, W.s); m.position.y = 1.12; const shards = []; for (let i = 0; i < 14; i++) { const sh = new T.Mesh(new T.PlaneGeometry(.12, .16), new T.MeshBasicMaterial({ color: '#cfeeff', side: T.DoubleSide, transparent: true, opacity: .85 })); W.s.add(sh); shards.push(sh); }
    return pack(W.st, lt => { post({ vig: .5, sat: .95 }); L.focus(4, 1, 14); W.scroll(lt, 8); tr.spin(lt, 8); W.rainP.userData.update(lt, 3, 16); const k = L.clamp((lt - .3) / 1); tr.lo.win.visible = lt < .3; shards.forEach((sh, i) => { sh.visible = lt > .3; sh.position.set(.9 + k * (1 + (i % 4) * .6), 2.45 + Math.sin(i) * .3 - k * k * 1.5, -1.75 + (i % 5 - 2) * .25 * k); sh.rotation.set(lt * 8 + i, lt * 5, 0); }); L.camPath(W.st.cam, [[0, [4.2, 2.9, -.4], [.8, 2.6, -1.7]], [2.1, [3.6, 2.8, -.9], [.6, 2.6, -1.7]]], lt, lt > .3 && lt < .6 ? .05 : 0); U(m, lt, { mood: lt > .35 ? 'shock' : 'angry', pose: lt > .35 ? 'panic' : 'idle', seed: 2 }, W.st.cam); }); }, [{ t: .3, type: 'crack' }]);
  // 10 — abrió el vapor (humo a chorros) y los forajidos no creían su suerte
  S('vapor', at('el maquinista abrió'), () => { const W = oeste({ rain: true }); const tr = tren(W.s); const sm = humo(W.s, 18); const m = put(maquinista(), .2, -1.7, PI / 2 + .3, W.s); m.position.y = 1.12;
    return pack(W.st, lt => { post({ vig: .48, sat: .95 }); L.focus(6, .7, 12); W.scroll(lt, 14 + lt * 3); tr.spin(lt, 14 + lt * 3); W.rainP.userData.update(lt, 3, 16); sm.update(lt * 1.6, { x: 0, y: 3.3, z: 2.05 }); L.camPath(W.st.cam, [[0, [5, 1.2, 4], [0, 2.6, 1]], [3.5, [4.2, 1, 6], [0, 3.6, 1]]], lt); U(m, lt, { mood: 'angry', pose: [[.12, 0, -.1, 0], [.9 - Math.min(lt, 1) * .6, -1.4, -.3, -.2]], seed: 2 }, W.st.cam); }); }, [{ t: .2, type: 'whoosh' }]);
  // 11 — ¿para qué saltar a un tren si la montaña lo iba a frenar gratis? (forajidos se ríen, se encogen de hombros)
  S('gratis', at('Para qué'), () => { const W = oeste({ rain: true, seed: 12 }); const js = [jinete(W.s, 0, -.3, 0), jinete(W.s, 2, 1.9, -2)];
    return pack(W.st, lt => { post({ vig: .5, sat: .95 }); L.focus(5, .8, 12); W.scroll(lt, 6); W.rainP.userData.update(lt, 3, 16); js.forEach((j, i) => { j.h.userData.update(lt, { seed: i, speed: 6 }); U(j.r, lt, { mood: 'laugh', pose: i ? 'shrug' : 'hips', spread: .6, seed: i, hop: Math.abs(Math.sin(lt * 8)) * .03 }, W.st.cam); }); L.camPath(W.st.cam, [[0, [4.6, 3.2, 3.4], [0, 2.7, -.4]], [3.1, [4.2, 3, 1.8], [0, 2.7, -.8]]], lt); }); });
  // 12 — en la cuesta las ruedas patinaron (ras del riel, chispas)
  S('patina', at('En la cuesta'), () => { const W = oeste({ rain: true }); W.s.rotation.x = -.12; const tr = tren(W.s); const sp = []; for (let i = 0; i < 24; i++) { const s2 = new T.Mesh(new T.SphereGeometry(.025, 6, 4), new T.MeshBasicMaterial({ color: '#ffd36a' })); W.s.add(s2); sp.push(s2); }
    return pack(W.st, lt => { post({ vig: .5, sat: .95 }); L.focus(2.6, 1.2, 14); W.scroll(-lt * .6, 2); tr.lo.W.forEach(w => w.rotation.x = -lt * 30); [...tr.v1.W, ...tr.v2.W].forEach(w => w.rotation.x = lt * 2); W.rainP.userData.update(lt, 3, 16); sp.forEach((s2, i) => { const ph = (lt * 3 + i / 24) % 1; s2.position.set(.82 + ph * .4, .1 + Math.sin(ph * PI) * .4, .9 - ph * 1.2 + (i % 3) * .1); }); L.camPath(W.st.cam, [[0, [2.3, .45, 3.4], [.8, .6, .9]], [4.2, [2.1, .5, 2.6], [.8, .6, .6]]], lt, .01); }); }, [{ t: .2, type: 'crack' }, { t: 1.6, type: 'crack' }]);
  // 13 — directo a los caballos (general: el tren retrocede hacia los jinetes)
  S('retrocede', at('directo a los'), () => { const W = oeste({ rain: true }); const tr = tren(W.s); const js = [jinete(W.s, 0, -1.6, -16), jinete(W.s, 1, 1.8, -17.5)];
    return pack(W.st, lt => { post({ vig: .5, sat: .95 }); L.focus(12, .3, 8); W.rainP.userData.update(lt, 3, 16); const k = lt * 1.3; [tr.lo.g, tr.v1.g, tr.v2.g].forEach((g, i) => g.position.z = [0, -5.2, -9.2][i] - k); js.forEach((j, i) => { j.h.userData.update(lt, { seed: i }); U(j.r, lt, { mood: 'laugh', pose: 'wave', spread: .6, seed: i }, W.st.cam); }); L.camPath(W.st.cam, [[0, [-6, 6, 8], [0, 1.5, -6]], [1.2, [-5.6, 5.6, 7], [0, 1.5, -7]]], lt); }); });
  // 14 — seguía soltando arena, un poco a la vez (picado sobre el riel)
  S('arena', at('Pero él seguía'), () => { const W = oeste({ rain: true }); const tr = tren(W.s); const f = put(fogonero(), 0, 0, 0, W.s); f.position.set(.1, .95, 3.25); f.userData.holdIn(sack(), 1); const grains = []; for (let i = 0; i < 40; i++) { const gr = new T.Mesh(new T.SphereGeometry(.03, 6, 4), L.tmat('#e8c088')); W.s.add(gr); grains.push(gr); } const pile = []; for (let i = 0; i < 12; i++) { const p = L.ts(.06, '#e0b878', .72 + (i % 3 - 1) * .05, .26, 3.6 + i * .12, W.s, 0); p.scale.y = .5; pile.push(p); }
    return pack(W.st, lt => { post({ vig: .5, sat: .95 }); L.focus(3, 1, 14); W.rainP.userData.update(lt, 3, 16); grains.forEach((g, i) => { const ph = (lt * 1.8 + i / 40) % 1; g.position.set(.6 + Math.sin(i) * .08, 1.6 - ph * 1.4, 3.7 + ph * .2 + Math.cos(i) * .06); g.visible = (lt * 1.2 % 1) < .6; }); L.camPath(W.st.cam, [[0, [1.8, 4.8, 5.6], [.4, .8, 3.6]], [2.6, [1.4, 4.4, 5.2], [.4, .8, 3.7]]], lt); U(f, lt, { mood: 'smug', pose: [[.12, 0, -.1, 0], [.6, -1.2, -.2, -.2]], lookY: -.7, headPitch: .4, seed: 1 }, W.st.cam); }); });
  // 15 — el primer forajido se agarró del último vagón
  S('agarra2', at('Y el primer'), () => { const W = oeste({ rain: true }); const tr = tren(W.s); const j = jinete(W.s, 0, 1.4, -12.2);
    return pack(W.st, lt => { post({ vig: .55, sat: .95 }); L.focus(6, .9, 14); W.scroll(lt, 4); tr.spin(lt, 4); W.rainP.userData.update(lt, 3, 16); j.h.userData.update(lt, { speed: 8 }); const k = L.ease(L.clamp(lt / 1.5)); U(j.r, lt, { mood: lt > 1.5 ? 'smug' : 'angry', pose: [[.12, 0, -.1, 0], [.4 + k * 1.2, -1.3 * k, -.2, -.3]], spread: .6, seed: 2 }, W.st.cam); L.camPath(W.st.cam, [[0, [5.4, 3, -7.2], [.8, 2, -11.5]], [2.5, [4.8, 2.8, -8.2], [.8, 2, -11.5]]], lt); }); }, [{ t: 1.4, type: 'thud' }]);
  // 16 — Verás: las locomotoras cargaban un depósito de arena (órbita, domo brillando)
  S('domo', at('Verás'), () => { const W = oeste({ seed: 4 }); const tr = tren(W.s); tr.lo.dome.material = L.tmat('#ffd36a', { emissive: '#ffb340', emissiveIntensity: .7 }); tr.lo.pipes.forEach(p => p.material = L.tmat('#ffd36a', { emissive: '#ffb340', emissiveIntensity: .6 })); const gl = new T.PointLight('#ffc060', 6, 6, 1.5); gl.position.set(0, 3.2, .9); W.s.add(gl);
    return pack(W.st, lt => { post({ warm: .05 }); L.focus(6.5, .5, 10); const a = .9 + lt * .25; L.camPath(W.st.cam, [[0, [Math.sin(a) * 7.5, 3.6, Math.cos(a) * 7.5 + .6], [0, 2, .6]]], lt); }); }, [{ t: 0, type: 'whoosh' }, { t: .4, type: 'ding' }]);
  // 17 — hierro mojado contra hierro mojado resbala como jabón (macro rueda/riel)
  S('jabon', at('Hierro'), () => { const W = oeste({ rain: true }); const tr = tren(W.s); const bub = []; for (let i = 0; i < 14; i++) { const b = new T.Mesh(new T.SphereGeometry(.05 + (i % 3) * .03, 12, 8), new T.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .55 })); W.s.add(b); bub.push(b); }
    return pack(W.st, lt => { post({ vig: .5, sat: .95 }); L.focus(3.4, 1.2, 16); tr.lo.W.forEach(w => w.rotation.x = -lt * 25); W.rainP.userData.update(lt, 3, 16); bub.forEach((b, i) => { const ph = (lt * .6 + i / 14) % 1; b.position.set(.72 + Math.sin(i) * .1, .3 + ph * .8, .3 + (i % 5) * .25); }); L.camPath(W.st.cam, [[0, [3, 1, 3.2], [.8, .5, .6]], [3.3, [2.7, .9, 2.7], [.8, .5, .6]]], lt); }); }, [{ t: .1, type: 'splash' }]);
  // 18 — como un camino helado: le echas arena y dejas de patinar
  S('hielo', at('Es como'), () => { const st = L.stage({ ground: false, fog: false, hemi: 1.4, sun: 2, hemiSky: '#dfeaff', hemiGround: '#9ab0d0', sunPos: [6, 12, 8] }); const s = st.scene; s.background = L.skyGrad('#6f9ee0', '#e8f2ff'); const ice = new T.Mesh(new T.PlaneGeometry(60, 60), L.tmat('#cfe6fa', { emissive: '#ffffff', emissiveIntensity: .05 })); ice.rotation.x = -PI / 2; ice.receiveShadow = true; s.add(ice); for (let i = 0; i < 8; i++) { const p = L.tm(new T.ConeGeometry(1.2, 3, 8), '#2f5a4a', s, -6 + i * 1.8, 1.5, -6 - (i % 2) * 2, .02); }
    const f = put(fogonero(), 0, 0, PI / 2, s); const grains = []; for (let i = 0; i < 50; i++) { const gr = L.ts(.035, '#c9955a', 0, 0, 0, s, 0); grains.push(gr); }
    return pack(st, lt => { post({}); L.focus(4.5, .8, 12); const slip = lt < 2.3; const k = L.clamp((lt - 2.3) / .5); grains.forEach((g, i) => { const gx = -.6 + (i % 10) * .14, gz = -.3 + Math.floor(i / 10) * .15; g.position.set(gx, Math.max(.03, 3 - Math.max(0, lt - 2 - i * .006) * 9), gz); }); f.position.x = slip ? Math.sin(lt * 5) * .25 : 0; L.camPath(st.cam, [[0, [.4, 2, 5.6], [0, 1.3, 0]], [5.8, [-.3, 1.9, 4.8], [0, 1.3, 0]]], lt); U(f, lt, { mood: slip ? 'scared' : 'smug', pose: slip ? 'panic' : 'hips', lean: slip ? Math.sin(lt * 5) * .25 : 0, spread: slip ? Math.abs(Math.sin(lt * 5)) * .4 : .1, walk: !slip && lt > 3.2, speed: 8, seed: 2 }, st.cam); }); }, [{ t: 2.2, type: 'swish' }]);
  // 19 — las ruedas mordieron el riel y el tren subió dejando a los forajidos tragando humo
  S('final', at('Así que cuando'), () => { const W = oeste({ rain: true, seed: 13 }); const tr = tren(W.s); const sm = humo(W.s, 22); const js = [jinete(W.s, 0, -1.4, -14), jinete(W.s, 1, 1.6, -15.5)];
    return pack(W.st, lt => { post({ vig: .45, sat: 1 }); L.focus(9, .4, 10); W.rainP.userData.update(lt, 3, 16); const k = Math.max(0, lt - .8); const z = k * k * 2.2; [tr.lo.g, tr.v1.g, tr.v2.g].forEach((g, i) => g.position.z = [0, -5.2, -9.2][i] + z); tr.spin(lt, 16); sm.update(lt * 1.5, { x: 0, y: 3.3, z: 2.05 + z }, [0, 0, -9]); js.forEach((j, i) => { j.h.userData.update(lt, { gallop: lt < 1.5, seed: i }); U(j.r, lt, { mood: lt > 2 ? 'tired' : 'shock', pose: lt > 2 ? 'cross' : 'panic', spread: .6, seed: i, sweat: lt > 2 }, W.st.cam); }); L.camPath(W.st.cam, [[0, [4.5, 2.4, -3], [0, 2, -6]], [2, [5, 3, -6], [0, 2, -10]], [6.4, [5.6, 4.2, -9], [0, 2.2, -14]]], lt); }); }, [{ t: .8, type: 'whoosh' }, { t: 3, type: 'pop' }]);
  return shots;
};
