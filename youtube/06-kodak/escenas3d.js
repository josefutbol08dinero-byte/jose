// Short 06 — Kodak inventó la cámara digital y la escondió (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const cast = {
    steve: () => L.person({ skin: '#f1c9a3', shirt: '#f4f4f4', pants: '#4b3b2f', hair: '#6b4226', hairStyle: 'short', glasses: true, tie: '#2c3e50' }),
    exec: i => L.person({ skin: ['#efc39d', '#e3b48c', '#f1c9a3'][i % 3], suit: ['#2c3e50', '#3b3b46', '#1e2945'][i % 3], tie: ['#d63031', '#f6c400', '#27ae60'][i % 3], pants: '#22252e', hair: ['#c9c9c9', '#2a1c14', '#7a4a26'][i % 3], hairStyle: i === 1 ? 'bald' : 'short' }),
    guest: i => L.person({ shirt: ['#e5533d', '#8e5bd1', '#27a37a', '#ef6aa0', '#4a90e2'][i % 5], skin: ['#f1c9a3', '#c98b5e', '#8d5a3b', '#e3b48c'][i % 4], hairStyle: ['short', 'long', 'bun', 'short'][i % 4], hair: ['#2a1c14', '#6b4226', '#111', '#a0522d'][i % 4], pants: '#2c3558' }),
    clerk: () => L.person({ skin: '#e3b48c', shirt: '#f6c400', pants: '#2b2b33', hair: '#2a1c14', hairStyle: 'long', sleeves: 'short' }),
  };
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });
  function studio(bg = '#ffe6a6', floor = '#f4dcae') { const st = L.stage({ sky: bg, ground: floor, fog: false, sunPos: [-6, 14, 10], shadowExtent: 16 }); return { st, s: st.scene }; }
  function lab() {
    const st = L.stage({ sky: '#dfe7ee', ground: '#9aa6b2', fog: false, sunPos: [5, 15, 10], hemi: 2.3, shadowExtent: 12 }); const s = st.scene;
    L.box(30, 12, .4, '#e8eef3', 0, 6, -5, s); L.box(30, .3, .5, '#f6c400', 0, 7.5, -4.7, s);
    const bench = L.group(0, 0, -1.5, s); L.box(7, .2, 2.2, '#b8c2cc', 0, 1.6, 0, bench); L.box(6.8, 1.5, 2, '#6f7b87', 0, .75, 0, bench);
    for (let i = 0; i < 5; i++) L.box(.5, .4 + (i % 3) * .3, .5, ['#e3342f', '#2c3e50', '#27ae60'][i % 3], -3 + i * .5, 1.9 + (i % 3) * .15, -.6, bench);
    const scr = L.group(2.4, 1.7, -1.9, s); L.box(1.6, 1.2, 1, '#cfc7b8', 0, .6, 0, scr); L.box(1.2, .8, .05, '#1c2b1c', 0, .7, .52, scr);
    L.plane(3.6, .9, L.textTex('KODAK · LABORATORIO', { w: 1024, h: 256, fg: '#d63031', bg: '#f6c400' }), 0, 6.2, -4.78, s);
    const cam = L.camera(s, .9, '#7f8c8d'); cam.position.set(-.6, 2.2, -1.3);
    return { st, s, cam };
  }
  function kodakExt(o = {}) {
    const st = L.stage({ sky: '#8ec9f2', ground: '#8bc46a', sunPos: [-10, 14, 12], shadowExtent: 22, sun: o.dark ? 1.6 : 2.6 }); const s = st.scene; L.seed(19); L.clouds(s, 6, 20, 70, -45);
    L.box(34, .06, 16, '#5d636e', 0, .03, 7, s); L.box(34, .25, 2.2, '#cfcac0', 0, .12, .6, s);
    const store = L.store(s, { w: 16, h: 7, d: 10, wall: '#c9a227', trim: '#b8331f', name: 'KODAK', signBg: '#d63031', signFg: '#f6c400' });
    if (o.boards) for (const [a, y] of [[.5, 1.0], [-.45, 1.9]]) { const b = L.box(2.6, .3, .12, '#a2784d', 0, y, .2, s); b.rotation.z = a; }
    L.tree(-11, 1.5, 1.1, s); L.tree(11.5, 2, 1, s);
    return { st, s, store };
  }
  function boardroom() {
    const st = L.stage({ sky: '#e9dcc6', ground: '#7c879a', fog: false, sunPos: [6, 16, 12], hemi: 2.3, shadowExtent: 14 }); const s = st.scene;
    L.box(40, 14, .4, '#efe3cc', 0, 7, -7, s); L.plane(6, 1.5, L.textTex('KODAK', { w: 1024, h: 256, fg: '#f6c400', bg: '#d63031' }), 0, 6.5, -6.78, s);
    L.table(0, 0, 7, 3, s, '#6b4128');
    const ex = [0, 1, 2].map(i => put(cast.exec(i), -2.2 + i * 2.2, -2.4, 0, s));
    return { st, s, ex };
  }
  function pixelTex() { return L.textTex('', { w: 512, h: 512, draw: (g) => { L.seed(8); for (let y = 0; y < 10; y++) for (let x = 0; x < 10; x++) { const dx = x - 4.5, dy = y - 4.2; const face = dx * dx / 10 + dy * dy / 14 < 1; const v = face ? 150 + L.rnd() * 60 : 40 + L.rnd() * 50; const e = (y === 3 && (x === 3 || x === 6)) || (y === 6 && x > 2 && x < 7) ? 30 : v; g.fillStyle = `rgb(${e},${e},${e})`; g.fillRect(x * 51.2, y * 51.2, 52, 52); } } }); }

  const T = {
    escondio: at('Y Kodak la'), treinta: at('Treinta y'), quiebra1: at('quiebra', 1), entender: at('Para entender'), noEra: at('No era'), rollos: at('los rollos'), cada: at('Cada foto'), fortuna: at('una fortuna'),
    eeuu: at('En Estados'), nueve: at('nueve de cada'), llego: at('Entonces llegó'), steve: at('Steve Sasson'), armo: at('Armó una'), kilos: at('cuatro kilos'), tomaba: at('Tomaba fotos'), cien: at('cien por cien'),
    tardaba: at('Y tardaba'), casete: at('un casete'), mostro: at('Se la mostró'), segun: at('Y según'), bonita: at('es bonita'), porque: at('¿Por qué?', 2), siguio: at('Kodak siguió'), otras: at('Pero otras'),
    pasaron: at('Las fotos pasaron'), celulares: at('los celulares'), nadie: at('y casi nadie'), enero: at('En enero'), quiebra2: at('quiebra', 2), mismo: at('Y ese mismo'), trece: at('trece empleados'), milM: at('por mil millones'), final: at('Kodak tuvo'), cajon: at('un cajón'),
  };
  const rel = (k, st) => T[k] - st;
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  S('invento', 0, () => {
    const B = lab(); const { st, s, cam } = B; const sv = put(cast.steve(), -.6, 1.2, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [3, 5, 11], [-.4, 2.6, -.5]], [4.6, [1.6, 4.4, 8.4], [-.4, 2.8, -.5]]], lt); cam.rotation.y = Math.sin(lt) * .3; sv.pose({ rx: lt > 2.3 ? -2.7 : 0, rz: .1 }); sv.update(lt, { mood: lt > 2.3 ? 'happy' : 'neutral', seed: 1 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '1975' }, { k: 'pill', t0: rel('escondio', 0) - 1.2, y: 470, text: '📷 CÁMARA DIGITAL' }], [{ t: .1, type: 'pop' }, { t: rel('escondio', 0) - 1.2, type: 'ding' }]);

  S('escondio', T.escondio, () => {
    const { st, s } = studio('#2a2f4a', '#3b4366'); st.hemi.intensity = 1.4; const dr = L.drawer(s); const cam = L.camera(dr.userData.d, .7, '#7f8c8d'); cam.position.set(0, .05, .2);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 7], [0, 1.6, 0]], [1.4, [0, 5.4, 6], [0, 1.6, .4]]], lt); dr.userData.d.position.z = L.lerp(1.8, 0, L.ease((lt - .3) / .6)); });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'LA ESCONDIÓ', style: 'background:#111' }], [{ t: .3, type: 'swish' }, { t: .9, type: 'thud' }]);

  S('quiebra1', T.treinta, () => {
    const E = kodakExt({ boards: true }); const { st } = E;
    return pack(st, lt => L.camPath(st.cam, [[0, [0, 7, 38], [0, 4.5, 0]], [3, [0, 6, 32], [0, 4.5, 0]]], lt));
  }, [{ k: 'tag', t0: .1, y: 250, text: '37 AÑOS DESPUÉS' }, { k: 'stamp', t0: rel('quiebra1', T.treinta), y: 1150, text: 'QUIEBRA', rot: -10 }], [{ t: .1, type: 'whoosh' }, { t: rel('quiebra1', T.treinta), type: 'thud' }]);

  S('negocio', T.entender, () => {
    const { st, s } = studio('#ffe9a8', '#f6d37a'); const f = L.film(s, 3); f.position.set(0, 0, 0);
    const stacks = []; for (let i = 0; i < 24; i++) { const m = L.money((i % 2 ? 1 : -1) * (3 + Math.floor(i / 8) * .2), Math.floor((i % 8) / 2) * .36, (i % 4 < 2 ? 0 : 1), s); m.userData.d = .3 + i * .06; m.visible = false; stacks.push(m); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 13], [0, 1.8, 0]], [3.1, [0, 4.5, 11], [0, 2, 0]]], lt); f.rotation.y = Math.sin(lt * 1.2) * .5; stacks.forEach(m => { const k = (lt - m.userData.d) / .15; m.visible = k > 0; m.scale.setScalar(L.back(k)); }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '¿SU NEGOCIO?' }], [{ t: .2, type: 'pop' }]);

  S('rollos', T.noEra, () => {
    const { st, s } = studio('#ffe9a8', '#f6d37a'); const cam = L.camera(s, 1.3, '#2b2b2b'); cam.position.set(-1.6, 1.2, 0);
    const films = []; for (let i = 0; i < 12; i++) { const f = L.film(s, .9); f.position.set(1.2 + (i % 3) * .9, Math.floor(i / 3) * .95, (i % 2) * .2); f.userData.d = rel('rollos', T.noEra) + i * .05; films.push(f); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [-1.6, 3, 7.5], [-1.6, 1.4, 0]], [3.1, [1.3, 4, 10], [1.3, 1.9, 0]]], lt); cam.rotation.y = lt * .4; films.forEach(f => f.scale.setScalar(L.back((lt - f.userData.d) / .3))); });
  }, [{ k: 'stamp', t0: rel('noEra', T.noEra) + .55, y: 330, text: 'NO', rot: -10, t1: rel('rollos', T.noEra) - .2 }, { k: 'card', t0: rel('rollos', T.noEra), y: 420, text: '🎞️ ROLLOS', sub: 'AHÍ ESTABA EL DINERO' }], [{ t: .55, type: 'thud' }, { t: rel('rollos', T.noEra), type: 'ding' }]);

  S('revelado', T.cada, () => {
    const st = L.stage({ sky: '#f2ede2', ground: '#d9cfbd', fog: false, sunPos: [4, 16, 10], shadowExtent: 12 }); const s = st.scene;
    L.box(30, 12, .4, '#d63031', 0, 6, -5, s); L.plane(4.2, 1.1, L.textTex('REVELADO', { w: 1024, h: 200, fg: '#d63031', bg: '#f6c400' }), 0, 6.2, -4.78, s);
    const ct = L.group(0, 0, 0, s); L.box(6, 1.6, 1.4, '#f6c400', 0, .8, 0, ct); L.box(6.2, .14, 1.6, '#f2f2f2', 0, 1.67, 0, ct);
    const ph = []; for (let i = 0; i < 6; i++) { const p = L.box(.9, 1.1, .03, '#fdfdfd', -2.5 + i, 4.2, -4.6, s); ph.push(p); } L.box(7, .03, .03, '#333', 0, 4.8, -4.6, s);
    const clerk = put(cast.clerk(), 1.2, -1.4, 0, s); const cu = put(cast.guest(2), -1.4, 2.6, PI, s);
    const cash = []; for (let i = 0; i < 10; i++) { const m = L.money(2.3 - (i % 2) * .5, 1.74 + Math.floor(i / 2) * .36, .1, s, .7); m.userData.d = rel('fortuna', T.cada) + i * .05; m.visible = false; cash.push(m); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [-3, 4.5, 11], [0, 2.4, 0]], [3.8, [-1.5, 4.2, 9], [.6, 2.6, 0]]], lt); clerk.update(lt, { mood: 'happy', seed: 4 }); cu.update(lt, { seed: 5 }); cu.pose({ rx: -1.3 }); ph.forEach((p, i) => p.rotation.z = Math.sin(lt * 2 + i) * .08); cash.forEach(m => { const k = (lt - m.userData.d) / .15; m.visible = k > 0; m.scale.setScalar(.7 * L.back(k)); }); });
  }, [{ k: 'card', t0: rel('fortuna', T.cada), y: 420, text: '$$$', sub: 'CON CADA FOTO' }], [{ t: rel('fortuna', T.cada), type: 'ding' }]);

  S('9de10', T.eeuu, () => {
    const { st, s } = studio('#dff0ff', '#c4def5'); const fs = [];
    for (let i = 0; i < 10; i++) { const f = i === 9 ? L.box(.8 * 1.1, 1.1, .55, '#95a5a6', 0, .55, 0) : L.film(null, 1.1); s.add(f); f.position.set(((i % 5) - 2) * 1.25, i === 9 ? .55 : 0, Math.floor(i / 5) * 1.6 - .8); f.userData.d = rel('nueve', T.eeuu) - .4 + i * .08; fs.push(f); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 7, 9], [0, .5, 0]], [3.7, [0, 6.2, 8], [0, .6, 0]]], lt); fs.forEach(f => f.scale.setScalar(L.back((lt - f.userData.d) / .3))); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇺🇸 ESTADOS UNIDOS' }, { k: 'card', t0: rel('nueve', T.eeuu) + .6, y: 1080, text: '9 DE 10', sub: 'ROLLOS ERAN KODAK' }], [{ t: .1, type: 'pop' }, { t: rel('nueve', T.eeuu) + .6, type: 'ding' }]);

  S('steve', T.llego, () => {
    const B = lab(); const { st, s } = B; const sv = put(cast.steve(), 0, 1.4, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-1, 3.8, 12], [0, 2.6, 0]], [3.3, [-.4, 3.8, 8.4], [0, 3, 1]]], lt); sv.root.position.x = L.lerp(-6, 0, L.ease(lt / 1.4)); sv.root.rotation.y = lt < 1.4 ? PI / 2 : L.lerp(PI / 2, 0, L.ease((lt - 1.4) / .4)); sv.update(lt, { walk: lt < 1.4, seed: 1, mood: 'happy' }); });
  }, [{ k: 'pill', t0: rel('steve', T.llego), y: 470, text: 'STEVE SASSON' }], [{ t: rel('steve', T.llego), type: 'pop' }]);

  S('tostadora', T.armo, () => {
    const B = lab(); const { st, s, cam } = B; cam.visible = false; const big = L.camera(s, 1.5, '#7f8c8d'); big.position.set(-.5, 2.5, -1.1); const sv = put(cast.steve(), 2, .9, -.4, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [1, 4.4, 8], [-.2, 2.6, -1]], [4.5, [2, 4, 6.5], [0, 2.7, -1]]], lt); sv.pose({ rx: -1.2, rz: .1 }); sv.update(lt, { mood: 'proud', seed: 1 }); big.rotation.y = Math.sin(lt * .8) * .25; });
  }, [{ k: 'tag', t0: .3, y: 250, text: 'UNA TOSTADORA' }, { k: 'card', t0: rel('kilos', T.armo), y: 470, text: '3,6 KG', rot: -3 }], [{ t: .3, type: 'pop' }, { t: rel('kilos', T.armo), type: 'thud' }]);

  S('pixeles', T.tomaba, () => {
    const B = lab(); const { st, s } = B; const tv = L.group(0, 0, 0, s); L.box(3.4, 2.8, 1.6, '#cfc7b8', 0, 3.3, -1.6, tv); L.plane(2.8, 2.2, pixelTex(), 0, 3.3, -.79, tv, { glow: .3 });
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.8, 8], [0, 3.3, -1]], [3.6, [0, 3.4, 4.6], [0, 3.3, -1]]], lt); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'BLANCO Y NEGRO', style: 'background:#333' }, { k: 'card', t0: rel('cien', T.tomaba), y: 1080, text: '100×100', sub: 'PÍXELES' }], [{ t: .2, type: 'pop' }, { t: rel('cien', T.tomaba), type: 'ding' }]);

  S('casete', T.tardaba, () => {
    const { st, s } = studio('#e6e1f5', '#cfc6ec'); const cs = L.group(0, 2, 0, s); L.box(3.2, 2, .4, '#2c2c2c', 0, 0, 0, cs); L.box(2.4, .8, .05, '#f4f4f4', 0, .4, .22, cs);
    const reels = [-.7, .7].map(x => { const r = L.cyl(.32, .32, .1, 12, '#888', x, -.3, .22, cs); r.rotation.x = PI / 2; return r; });
    const bar = L.box(.01, .25, .1, '#e3342f', -1.5, -1.3, 0, cs); L.box(3.1, .3, .08, '#ddd', 0, -1.3, -.03, cs);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 7], [0, 1.8, 0]], [3.9, [0, 2.6, 5.6], [0, 1.8, 0]]], lt); reels.forEach(r => r.rotation.y = lt * 5); const k = L.clamp(lt / 3.6); bar.scale.x = 300 * k; bar.position.x = -1.5 + 1.5 * k; });
  }, [{ k: 'card', t0: .4, y: 420, text: '23 SEG', sub: 'POR CADA FOTO' }, { k: 'pill', t0: rel('casete', T.tardaba), y: 1080, text: '📼 EN UN CASETE' }], [{ t: .4, type: 'tick' }, { t: .9, type: 'tick' }, { t: 1.4, type: 'tick' }, { t: 1.9, type: 'tick' }, { t: rel('casete', T.tardaba), type: 'pop' }]);

  S('jefes', T.mostro, () => {
    const B = boardroom(); const { st, s, ex } = B; const sv = put(cast.steve(), 0, 2.6, PI, s); const cam = L.camera(s, .8, '#7f8c8d'); cam.position.set(0, 2.05, .2);
    return pack(st, lt => { L.camPath(st.cam, [[0, [3, 5.4, 9], [0, 2.6, -1]], [1.3, [2.4, 5, 8], [0, 2.6, -1.2]]], lt); ex.forEach((e, i) => e.update(lt, { seed: i, look: (1 - i) * .2 })); sv.update(lt, { seed: 1 }); sv.pose({ rx: -1.1 }); });
  }, [{ k: 'pill', t0: .1, y: 470, text: 'LOS JEFES' }], [{ t: .1, type: 'pop' }]);

  S('secreto', T.segun, () => {
    const B = boardroom(); const { st, ex } = B; const boss = ex[1];
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.3, 2.2], [0, 3.3, -2.4], 38], [4.1, [0, 4.1, .6], [0, 3.4, -2.4], 38]], lt); const b = rel('bonita', T.segun); const shh = lt > b + .8; boss.pose(shh ? { rx: -2.3, rf: -1.9, rz: -.25 } : {}); boss.update(lt, { mood: lt < b + .8 ? 'happy' : 'smug', seed: 2 }); ex[0].update(lt, { seed: 0 }); ex[2].update(lt, { seed: 3 }); });
  }, [{ k: 'pill', t0: rel('bonita', T.segun), y: 470, text: '“ES BONITA…”', t1: rel('bonita', T.segun) + .8 }, { k: 'tag', t0: rel('bonita', T.segun) + .8, y: 250, text: '🤫 NO SE LO CUENTES A NADIE', style: 'font-size:56px' }], [{ t: rel('bonita', T.segun), type: 'pop' }, { t: rel('bonita', T.segun) + .8, type: 'swish' }]);

  S('porque', T.porque, () => {
    const { st, s } = studio('#fde2dc', '#f6c9be'); const films = []; for (let i = 0; i < 12; i++) { const f = L.film(s, .9); f.position.set(((i % 4) - 1.5) * .95, Math.floor(i / 4) * 1.0, -1); films.push(f); }
    const cam = L.camera(s, 1.1, '#2b2b2b'); cam.position.set(-4, 1, 2);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 11], [0, 1.6, 0]], [4.2, [0, 3.6, 9.5], [0, 1.6, 0]]], lt); const k = L.clamp((lt - 1.4) / 1.2); cam.position.x = L.lerp(-6, -.2, L.ease(k)); films.forEach((f, i) => { const kk = L.clamp((lt - 2.2 - i * .04) / .6); f.rotation.z = kk * (i % 2 ? 1.2 : -1.2); f.position.y = Math.max(0, Math.floor(i / 4) * 1.0 - kk * kk * 3); }); });
  }, [{ k: 'card', t0: rel('porque', T.porque) + .8, y: 420, text: 'SIN ROLLO', sub: '= SIN NEGOCIO KODAK' }], [{ t: .8, type: 'pop' }, { t: 2.3, type: 'crack' }]);

  S('fabrica', T.siguio, () => {
    const st = L.stage({ sky: '#d9dde3', ground: '#7d848d', fog: false, sunPos: [5, 15, 10], shadowExtent: 14 }); const s = st.scene; L.box(40, 12, .4, '#c9ced6', 0, 6, -5, s);
    L.box(14, .3, 1.6, '#333', 0, 1.4, 0, s); for (let x = -7; x <= 7; x += 1.4) L.box(.15, 1.3, .15, '#555', x, .65, .7, s);
    const fs = []; for (let i = 0; i < 12; i++) { const f = L.film(s, .7); f.userData.o = i * 1.4; fs.push(f); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [4, 4.5, 9], [0, 1.8, 0]], [1.7, [3, 4.2, 8], [0, 1.8, 0]]], lt); fs.forEach(f => f.position.set(((f.userData.o + lt * 2.5) % 16.8) - 8.4, 1.55, 0)); });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'MÁS ROLLOS' }], [{ t: .1, type: 'pop' }]);

  S('digital', T.otras, () => {
    const st = L.stage({ sky: '#eef3f8', ground: '#cfd6de', fog: false, sunPos: [4, 16, 10], shadowExtent: 12 }); const s = st.scene; L.box(30, 12, .4, '#4a90e2', 0, 6, -5, s);
    const sh = L.group(0, 0, -3.5, s); L.box(8, .15, 1.2, '#eee', 0, 1.6, 0, sh); L.box(8, .15, 1.2, '#eee', 0, 3, 0, sh);
    for (let i = 0; i < 7; i++) for (const y of [1.95, 3.35]) { const c = L.camera(sh, .4, '#111'); c.position.set(-3.3 + i * 1.1, y, 0); }
    const cu = [0, 1, 2].map(i => put(cast.guest(i), -2 + i * 2, 1, PI, s));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5, 10], [0, 2.4, -2]], [2, [0, 4.6, 9], [0, 2.5, -2]]], lt); cu.forEach((c, i) => c.update(lt, { seed: i })); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'LO DIGITAL', style: 'background:#4a90e2' }], [{ t: .2, type: 'pop' }]);

  S('celulares', T.pasaron, () => {
    const st = L.stage({ sky: '#8ec9f2', ground: '#8bc46a', sunPos: [-8, 14, 10], shadowExtent: 18 }); const s = st.scene; L.seed(23); L.clouds(s, 5, 18, 60, -40); L.tree(-5, -4, 1.2, s); L.tree(5, -6, 1.3, s);
    const p = put(cast.guest(3), 0, 1, 0, s); const ph = L.box(.3, .55, .06, '#111', 0, -.9, .2, p.arms[1].userData.fore);
    return pack(st, lt => { L.camPath(st.cam, [[0, [2, 4, 9], [0, 3, 0]], [3.6, [-1.5, 3.8, 7.5], [0, 3.1, 0]]], lt); p.pose({ rx: -2.4, rf: -1.4, rz: .5 }); p.update(lt, { mood: 'happy', seed: 3 }); L.flash(((lt * 2) % 2) < .06 && lt > 1 ? .6 : 0); });
  }, [{ k: 'tag', t0: rel('celulares', T.pasaron), y: 250, text: '📱 CELULARES' }], [{ t: rel('celulares', T.pasaron), type: 'pop' }]);

  S('nadie', T.nadie, () => {
    const st = L.stage({ sky: '#e9e2d4', ground: '#cbbfa8', fog: false, sunPos: [4, 16, 10], hemi: 1.1, sun: 1.2, shadowExtent: 12 }); const s = st.scene; L.box(30, 12, .4, '#d9d2c4', 0, 6, -5, s);
    const sh = L.group(0, 0, -3.5, s); L.box(7, .15, 1.2, '#bbb', 0, 1.6, 0, sh); for (let i = 0; i < 6; i++) { const f = L.film(sh, .8); f.position.set(-2.8 + i * 1.1, 1.68, 0); }
    const cl = put(cast.clerk(), 2.4, -1.2, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-2, 4.5, 10], [0, 2.2, -2]], [2.5, [-1, 4.2, 8.5], [.5, 2.4, -2]]], lt); cl.update(lt, { mood: 'sad', seed: 4, look: -.3 }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'NADIE COMPRA', style: 'background:#555' }], [{ t: .2, type: 'pop' }]);

  S('quiebra2', T.enero, () => {
    const E = kodakExt({ boards: true }); const { st, store } = E; const sign = store.userData.sign; const t0 = rel('quiebra2', T.enero) - .5;
    return pack(st, lt => { L.camPath(st.cam, [[0, [6, 4.6, 26], [0, 4, 0]], [2.9, [2, 4.2, 21], [0, 4, 0]]], lt, lt > t0 + .55 && lt < t0 + .8 ? .06 : 0); const k = L.clamp((lt - t0) / .55); sign.rotation.z = -k * k * .5; sign.position.y = 7 * .78 - k * k * 4.6; sign.position.z = .2 + k * .8; });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'ENERO 2012' }, { k: 'stamp', t0: rel('quiebra2', T.enero) + .1, y: 1150, text: 'QUIEBRA', rot: -10 }], [{ t: .1, type: 'pop' }, { t: rel('quiebra2', T.enero) - .5, type: 'crack' }, { t: rel('quiebra2', T.enero) + .05, type: 'thud' }]);

  S('instagram', T.mismo, () => {
    const st = L.stage({ sky: '#f3e9f7', ground: '#d6c9e0', fog: false, sunPos: [5, 15, 10], shadowExtent: 14 }); const s = st.scene; L.box(40, 14, .4, '#f3e9f7', 0, 7, -6, s);
    const logo = L.textTex('', { w: 512, h: 512, draw: (g) => { const gr = g.createLinearGradient(0, 512, 512, 0); gr.addColorStop(0, '#f9ce34'); gr.addColorStop(.5, '#ee2a7b'); gr.addColorStop(1, '#6228d7'); g.fillStyle = gr; g.beginPath(); g.roundRect(20, 20, 472, 472, 110); g.fill(); g.strokeStyle = '#fff'; g.lineWidth = 36; g.beginPath(); g.roundRect(110, 110, 292, 292, 80); g.stroke(); g.beginPath(); g.arc(256, 256, 70, 0, 7); g.stroke(); g.fillStyle = '#fff'; g.beginPath(); g.arc(352, 160, 18, 0, 7); g.fill(); } });
    L.plane(4, 4, logo, 0, 6.6, -5.75, s, { transparent: true, glow: .5 });
    const team = []; for (let i = 0; i < 13; i++) { const p = put(cast.guest(i), ((i % 5) - 2) * 1.6 + (Math.floor(i / 5) % 2) * .8, -2 + Math.floor(i / 5) * 1.8, 0, s); p.root.scale.setScalar(.8); team.push(p); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6.5, 16], [0, 3.8, -2]], [4.7, [0, 6, 13.5], [0, 4, -2]]], lt); team.forEach((p, i) => { p.pose({ lz: lt > rel('milM', T.mismo) ? 2.6 : .08, rz: lt > rel('milM', T.mismo) ? 2.6 : .08 }); p.update(lt, { seed: i, mood: lt > rel('milM', T.mismo) ? 'happy' : 'neutral' }); }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'ESE MISMO AÑO' }, { k: 'pill', t0: rel('trece', T.mismo), y: 470, text: '13 EMPLEADOS', t1: rel('milM', T.mismo) }, { k: 'card', t0: rel('milM', T.mismo), y: 470, text: '$1.000M', sub: 'FACEBOOK COMPRÓ INSTAGRAM' }], [{ t: .2, type: 'pop' }, { t: rel('trece', T.mismo), type: 'pop' }, { t: rel('milM', T.mismo), type: 'ding' }]);

  S('cajon', T.final, () => {
    const st = L.stage({ sky: '#141826', ground: '#222838', fog: false, hemi: .7, sun: .4, sunPos: [0, 16, 4] }); const s = st.scene;
    const sp = new THREE.SpotLight('#fff1c9', 260, 30, .45, .4, 1.2); sp.position.set(0, 12, 3); sp.target.position.set(0, 1.5, 0); sp.castShadow = true; s.add(sp); s.add(sp.target);
    const dr = L.drawer(s); const cam = L.camera(dr.userData.d, .7, '#7f8c8d'); cam.position.set(0, .05, .2);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5.5, 8], [0, 1.6, 0]], [3, [0, 4.6, 6], [0, 1.6, .5]]], lt); dr.userData.d.position.z = L.lerp(1.8, 0, L.ease((lt - rel('cajon', T.final) + .3) / .5)); });
  }, [{ k: 'pill', t0: .3, y: 470, text: 'TENÍAN EL FUTURO…' }], [{ t: .3, type: 'pop' }, { t: rel('cajon', T.final) + .2, type: 'thud' }]);

  return shots;
};
