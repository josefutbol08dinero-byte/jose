// Short 10 — Hachikō (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const AKITA = '#e3a86b';
  const prof = () => L.person({ skin: '#e8c49a', suit: '#3a3f4a', shirt: '#3a3f4a', pants: '#2b2f38', tie: '#7a1f1f', hairStyle: 'short', hair: '#2a2a2a', glasses: true, mustache: '#2a2a2a' });
  const jp = i => L.person({ skin: ['#f1d2b0', '#e8c49a', '#f3d9bd', '#e3b48c'][i % 4], shirt: ['#3a4a6b', '#7a5a3a', '#c0392b', '#556b5a', '#8e6c8a'][i % 5], pants: ['#2b2f38', '#3a3328'][i % 2], hairStyle: ['short', 'bun', 'short', 'long'][i % 4], hair: '#151515' });
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const PY_ = .92; const onP = o => { (o.root || o).position.y = PY_; return o; };
  const dog = (s, x, z, ry = 0, sc = 1) => { const d = L.dog(s, sc, AKITA); d.position.set(x, 0, z); d.rotation.y = ry; return d; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });

  // andén de Shibuya; vía en z=4.2
  function shibuya(o = {}) {
    const st = L.stage({ sky: o.sky || '#f3c98b', ground: o.ground || '#8f8a80', sunPos: [-8, 16, 12], shadowExtent: 20, sun: o.sun ?? 2.4, hemi: o.hemi, fogColor: o.fog });
    const s = st.scene; L.station(s, o.sign || 'SHIBUYA 渋谷'); L.rails(s, 4.2);
    L.seed(o.seed || 4); for (let i = 0; i < 6; i++) { const b = L.box(5, 6 + L.rnd() * 8, 4, ['#c9b8a0', '#a89a88', '#d8cbb5'][i % 3], -18 + i * 7.5, 4, -14, s); }
    return { st, s };
  }
  function rain(s, n = 120, snow = false) { const ps = []; L.seed(9); for (let i = 0; i < n; i++) { const p = snow ? L.ball(.06, 0, '#ffffff', 0, 0, 0, s) : L.box(.03, .5, .03, L.mat('#cfe3ff', { emissive: '#9fc3ff', emissiveIntensity: .4 }), 0, 0, 0, s); p.castShadow = false; p.userData.o = [(L.rnd() - .5) * 14, L.rnd() * 10, (L.rnd() - .5) * 8 + 2]; ps.push(p); } return lt => ps.forEach(p => { const [x, y, z] = p.userData.o; const sp = snow ? 1.2 : 9; p.position.set(x + (snow ? Math.sin(lt + y) * .3 : 0), (y - lt * sp) % 10 + (y - lt * sp < 0 ? 10 : 0), z); }); }
  function plaza(o = {}) { const st = L.stage({ sky: o.sky || '#bfe2f7', ground: o.ground || '#b9b2a2', sunPos: [-8, 16, 12], shadowExtent: 18, sun: o.sun ?? 2.4, hemi: o.hemi }); const s = st.scene; const stn = L.group(0, 0, -12, s); L.station(stn, 'SHIBUYA 渋谷'); for (const x of [-10, 10]) L.tree(x, -4, 1, s, '#e9a6b8'); return { st, s }; }
  const statue = (s, x, z) => { const g = L.group(x, 0, z, s); L.box(1.8, 1.6, 2.4, '#8d9296', 0, .8, 0, g); const d = L.dog(g, 1, '#5f6a64', { belly: '#56605a' }); d.position.y = 1.6; d.userData.update(0, { sit: true }); return g; };

  const T = {
    ysu: at('Y su dueño'), japon: at('Japón, año'), prof: at('El profesor'), lePone: at('Le pone'), cadaM: at('Cada mañana'), cadaT: at('Y cada tarde'), espera: at('lo espera'),
    pero: at('Pero un'), tren: at('el tren llega'), noBaja: at('no se baja'), habia: at('Había muerto'), noSabia: at('Hachiko no lo'), asi: at('Así que al'), sig1: at('Y al siguiente', 1), sig2: at('Y al siguiente', 2),
    regalaron: at('Lo regalaron'), escapaba: at('se escapaba'), algunos: at('Algunos comerciantes'), otros: at('Otros le'), pasaron: at('Pasaron los'), llovia: at('Llovía'), nevaba: at('nevaba'), seguia: at('y él seguía'),
    hasta: at('Hasta que un'), todo: at('y todo Japón'), gente: at('La gente'), en1934: at('En 1934'), estatua: at('una estatua'), presente: at('y él estuvo'), unAno: at('Un año'), marzo: at('en marzo'), encontraron: at('lo encontraron'),
    esperado: at('Había esperado'), hoy: at('Hoy su'), punto: at('Y es el'),
  };
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: el perro sentado en el andén, esperando
  S('gancho', 0, () => {
    const { st, s } = shibuya(); const d = onP(dog(s, 1, 1.2, .25));
    return pack(st, lt => { L.camPath(st.cam, [[0, [1.6, 2.5, 6.4], [1, 1.8, 1.2]], [1.8, [1.9, 2.7, 7.6], [1, 1.8, 1.2]], [3.8, [-2, 4.5, 15], [0, 2, 0]]], lt); d.userData.update(lt, { sit: true, look: Math.sin(lt * .8) * .25 }); });
  }, [{ k: 'card', t0: .3, y: 1040, text: '~10 AÑOS', sub: 'ESPERANDO' }], [{ t: .3, type: 'thud' }, { t: 1.9, type: 'whoosh' }]);

  // 2. y su dueño nunca volvió
  S('nunca', T.ysu, () => {
    const { st, s } = shibuya({ sky: '#e6a970', seed: 5 }); const d = onP(dog(s, -1, 1.5, .4)); const tr = L.train(s); tr.position.set(0, 0, 4.2);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-4.8, 4, -3.2], [.5, 1.4, 4]], [1.7, [-4.4, 3.8, -2.6], [.5, 1.4, 4]]], lt); tr.rotation.y = PI / 2; tr.position.set(4 + lt * 9, 0, 4.2); d.userData.update(lt, { sit: true, look: .6 }); });
  }, [{ k: 'stamp', t0: .6, y: 330, text: 'NUNCA', rot: -8 }], [{ t: .6, type: 'thud' }]);

  // 3. Japón 1924: el profesor adopta un cachorro
  S('japon', T.japon, () => {
    const st = L.stage({ sky: '#bfe2f7', ground: '#9fbf6a', sunPos: [-6, 14, 10] }); const s = st.scene; L.house(-5, -6, s, '#efe6d2', '#3d4b5c'); L.house(6, -8, s, '#e8dcc0', '#5b3a26'); L.tree(-9, -2, 1, s, '#e9a6b8'); L.tree(9, -3, .9, s, '#e9a6b8');
    const p = put(prof(), 0, 0, 0, s); const pup = dog(s, .9, .9, -.3, .45);
    return pack(st, lt => { const pt = T.prof - T.japon; L.camPath(st.cam, [[0, [0, 6, 20], [0, 3, 0]], [pt, [0, 3.6, 9.5], [0, 2.6, 0]], [6.5, [1, 3, 6.5], [.4, 2.2, 0]]], lt); p.update(lt, { mood: lt > pt + 1.6 ? 'happy' : 'neutral', seed: 2, look: lt > pt + 1.6 ? -.4 : 0 }); p.pose({ rx: -.5, rf: -.6 }); pup.userData.update(lt, { wag: true, up: true, look: .3 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇯🇵 JAPÓN · 1924' }, { k: 'pill', t0: T.prof - T.japon + .1, y: 400, text: '🎓 PROFESOR UENO' }, { k: 'card', t0: T.lePone - T.japon + .2, y: 1040, text: 'HACHIKŌ 🐕' }], [{ t: .1, type: 'whoosh' }, { t: T.prof - T.japon + .1, type: 'pop' }, { t: T.lePone - T.japon + .2, type: 'ding' }]);

  // 4. Cada mañana lo acompaña a la estación
  S('mañana', T.cadaM, () => {
    const st = L.stage({ sky: '#bfe2f7', ground: '#b9b2a2', sunPos: [-6, 14, 10], shadowExtent: 20 }); const s = st.scene; const stn = L.group(0, 0, -10, s); L.station(stn); L.tree(-8, -3, 1, s, '#e9a6b8');
    const p = put(prof(), -6, 2, PI / 2, s); const d = dog(s, -5, 3.2, PI / 2);
    return pack(st, lt => { const x = -6 + lt * 1.6; L.camPath(st.cam, [[0, [-4, 3, 11], [-5, 2, 2]], [3.4, [1, 3, 11], [0, 2, 2]]], lt); p.root.position.set(x, 0, 2); d.position.set(x + .6, 0, 3.2); p.update(lt, { walk: true, seed: 1 }); d.userData.update(lt, { walk: true, wag: true, look: -.3 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '☀️ CADA MAÑANA' }], [{ t: .1, type: 'swish' }]);

  // 5. Cada tarde lo espera en la puerta; el profesor baja del tren
  S('tarde', T.cadaT, () => {
    const { st, s } = shibuya({ sky: '#f2b27a', seed: 6 }); const d = onP(dog(s, -2.2, 1.2, PI / 2.4)); const tr = L.train(s); tr.rotation.y = PI / 2; const p = put(prof(), -1, 3, 0, s); p.root.visible = false;
    return pack(st, lt => { L.camPath(st.cam, [[0, [-3, 4.4, -6.5], [-1, 1.8, 2.2]], [3.1, [-2.8, 4.2, -5.8], [-1, 1.8, 2.2]]], lt); tr.position.set(Math.max(-3, 20 - lt * 14), 0, 4.2); const off = lt > 1.7; p.root.visible = off; p.root.position.set(.4 - Math.max(0, lt - 1.7) * .9, .9, 3 - Math.max(0, lt - 1.7) * .8); p.root.rotation.y = -PI / 2.6; p.update(lt, { walk: off, mood: 'happy', seed: 3 }); d.userData.update(lt, { sit: !off, wag: off, look: off ? -.3 : 0, up: true }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🌇 CADA TARDE' }, { k: 'pill', t0: T.espera - T.cadaT, y: 400, text: '🕓 A LA MISMA HORA' }], [{ t: .1, type: 'swish' }, { t: 1.6, type: 'whoosh' }]);

  // 6. Mayo 1925: el tren llega… y el profesor no se baja
  S('mayo', T.pero, () => {
    const { st, s } = shibuya({ sky: '#e59a6a', seed: 7 }); const d = onP(dog(s, -2.2, 1.2, .3)); const tr = L.train(s); tr.rotation.y = PI / 2; const ps = [0, 1, 2].map(i => put(jp(i), -2 + i * 1.6, 2.6, PI * .9 + i * .1, s)); ps.forEach(p => p.root.visible = false);
    const arrive = T.tren - T.pero;
    return pack(st, lt => { L.camPath(st.cam, [[0, [-3.6, 4.4, -6.5], [-1.6, 1.8, 2.2]], [arrive + 1, [-3.4, 4.2, -5.8], [-1.8, 1.8, 2]], [5.1, [-2.8, 3.4, -3.6], [-2.2, 1.9, 1.4]]], lt); tr.position.set(Math.max(-3, 24 - (lt - arrive + 1.5) * 16), 0, 4.2); ps.forEach((p, i) => { const k = lt - arrive - .4 - i * .25; p.root.visible = k > 0; p.root.position.set(1 + i * 1.2 - Math.max(0, k) * 1.6, .9, 2.4); p.root.rotation.y = -PI / 2; p.update(lt, { walk: true, seed: i }); }); d.userData.update(lt, { sit: true, look: Math.sin(lt * 1.5) * .5 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'MAYO · 1925' }, { k: 'stamp', t0: T.noBaja - T.pero + .1, y: 1080, text: 'NO BAJA', rot: -6 }], [{ t: .1, type: 'tick' }, { t: T.tren - T.pero, type: 'whoosh' }, { t: T.noBaja - T.pero + .1, type: 'thud' }]);

  // 7. Había muerto en la universidad
  S('murio', T.habia, () => {
    const st = L.stage({ sky: '#2b3550', ground: '#3d4452', hemi: 1, sun: .9, sunPos: [4, 12, 8] }); const s = st.scene; L.desk(s, L.screenTex([], { bg: '#1c1c1c', bar: '#1c1c1c' })).userData.screen.visible = false; const ch = L.chair(0, 1.4, s, PI, '#5b3a26'); L.box(.5, .7, .14, '#7a4e2d', .9, 1.98, .2, s); const book = L.box(.9, .15, .7, '#7a1f1f', -.8, 1.7, .2, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5, 7.5], [0, 2, 0]], [1.9, [0, 4.6, 6.5], [0, 2, 0]]], lt); });
  }, [{ k: 'card', t0: .3, y: 520, text: 'NO VOLVIÓ', sub: 'MURIÓ EN EL TRABAJO' }], [{ t: .3, type: 'thud' }]);

  // 8. Hachikō no lo sabía
  S('nosabia', T.noSabia, () => {
    const { st, s } = shibuya({ sky: '#d68a62', seed: 8 }); const d = onP(dog(s, 0, 1.4, .15));
    return pack(st, lt => { L.camPath(st.cam, [[0, [.6, 2.6, 5.2], [0, 2.1, 1.4]], [1.4, [.4, 2.5, 4.6], [0, 2.1, 1.4]]], lt); d.userData.update(lt, { sit: true, look: Math.sin(lt * 2.4) * .4 }); d.userData.head.rotation.z = Math.sin(lt * 1.2) * .2; });
  }, [], [{ t: .2, type: 'tick' }]);

  // 9. volvió al día siguiente… y al siguiente
  S('volvio', T.asi, () => {
    const { st, s } = shibuya({ sky: '#bfe2f7', seed: 9 }); const d = onP(dog(s, -7, 1.4, PI / 2));
    const cnt = L.plane(2.4, 1.2, L.textTex('', { w: 512, h: 256, draw: g => { g.fillStyle = '#fff'; g.fillRect(0, 0, 512, 256); } }), 0, 0, 0, s); cnt.visible = false;
    return pack(st, lt => { L.camPath(st.cam, [[0, [-4, 3, 9], [-2, 1.5, 1]], [3.5, [1, 3, 9], [1, 1.5, 1]]], lt); const x = Math.min(1, -7 + lt * 4); d.position.x = x; const walking = x < 1; d.rotation.y = walking ? PI / 2 : .2; d.userData.update(lt, { walk: walking, sit: !walking, look: walking ? 0 : Math.sin(lt) * .3 }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'DÍA 2' }, { k: 'tag', t0: T.sig1 - T.asi, y: 250, text: 'DÍA 3' }, { k: 'tag', t0: T.sig2 - T.asi, y: 250, text: 'DÍA 4…' }], [{ t: .2, type: 'tick' }, { t: T.sig1 - T.asi, type: 'tick' }, { t: T.sig2 - T.asi, type: 'tick' }]);

  // 10. Lo regalaron; siempre se escapaba
  S('escapa', T.regalaron, () => {
    const st = L.stage({ sky: '#bfe2f7', ground: '#9fbf6a', sunPos: [-6, 14, 10] }); const s = st.scene; L.house(0, -4, s, '#efe6d2', '#3d4b5c'); const fam = [0, 1].map(i => put(jp(i + 2), -1.2 + i * 2.4, 1.2, 0, s)); const d = dog(s, 0, 2, 0);
    const esc = T.escapaba - T.regalaron;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 12], [0, 2, 0]], [esc, [2, 3.5, 11], [0, 2, 1]], [4.2, [6, 3, 10], [3, 1.5, 3]]], lt); const k = Math.max(0, lt - esc); d.position.set(k * 3.2, 0, 2 + k * 1.2); d.rotation.y = k > 0 ? PI / 2.6 : 0; d.userData.update(lt, { walk: k > 0, sit: k <= 0 }); fam.forEach((p, i) => { p.update(lt, { mood: k > 0 ? 'shock' : 'happy', seed: i }); if (k > 0) p.pose({ rx: -1.4 }); }); });
  }, [{ k: 'pill', t0: .2, y: 400, text: '🏠 OTRA FAMILIA' }, { k: 'stamp', t0: T.escapaba - T.regalaron, y: 330, text: '¡ESCAPA!', rot: -8 }], [{ t: .2, type: 'pop' }, { t: T.escapaba - T.regalaron, type: 'swish' }]);

  // 11. Unos lo echaban, otros le daban comida
  S('comerciantes', T.algunos, () => {
    const { st, s } = shibuya({ sky: '#e9c48f', seed: 10 }); const d = onP(dog(s, 0, 1.6, 0)); const m1 = onP(put(jp(1), -2.2, 1, .7, s)); const m2 = onP(put(jp(3), 2.2, 1, -.7, s)); const bowl = L.cyl(.4, .3, .2, 12, '#c0392b', .9, 1.02, 2.1, s); bowl.visible = false;
    const ot = T.otros - T.algunos;
    return pack(st, lt => { const k = lt > ot; L.camPath(st.cam, [[0, [-1.5, 3.2, 8], [-1, 2.4, 1]], [ot, [-1, 3.2, 7.4], [-1, 2.4, 1]], [ot + .01, [1.5, 3.2, 8], [1, 2.4, 1]], [3, [1.2, 3, 7.2], [1, 2.2, 1]]], lt); m1.update(lt, { mood: 'angry', talk: !k, seed: 1 }); m1.pose(k ? {} : { rx: -1.6 + Math.sin(lt * 10) * .4 }); m2.update(lt, { mood: k ? 'happy' : 'neutral', seed: 2 }); m2.pose(k ? { lx: -.8 } : {}); bowl.visible = k; d.rotation.y = k ? .7 : -.5; d.userData.update(lt, { sit: !k, wag: k, down: k }); });
  }, [{ k: 'pill', t0: .2, y: 400, text: '😠 LO ECHABAN' }, { k: 'pill', t0: T.otros - T.algunos, y: 490, text: '🍙 LE DABAN COMIDA' }], [{ t: .2, type: 'swish' }, { t: T.otros - T.algunos, type: 'pop' }]);

  // 12. Pasaron los años: lluvia, nieve… y él seguía ahí
  S('anos', T.pasaron, () => {
    const { st, s } = shibuya({ sky: '#6d7a8c', ground: '#6f6d68', sun: 1.2, hemi: 1.4, seed: 11 }); const d = onP(dog(s, 0, 1.4, .1)); const r = rain(s, 140); const snow = L.group(0, 0, 0, s); const sn = rain(snow, 110, true); snow.visible = false;
    const nv = T.nevaba - T.pasaron;
    return pack(st, lt => { L.camPath(st.cam, [[0, [-3, 3.4, 9], [0, 2, 1]], [4.4, [1.6, 2.8, 6], [0, 2, 1]]], lt); const isSnow = lt > nv; snow.visible = isSnow; r(lt); sn(lt); s.children.forEach(c => { if (c.geometry && c.geometry.type === 'BoxGeometry' && c.userData.o) c.visible = !isSnow; }); st.scene.background.set(isSnow ? '#c9d3de' : '#6d7a8c'); d.userData.update(lt, { sit: true, look: Math.sin(lt * .7) * .2 }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '⏳ 1926 · 1927 · 1928…', style: 'font-size:52px' }, { k: 'pill', t0: T.llovia - T.pasaron, y: 400, text: '🌧️ LLUVIA' }, { k: 'pill', t0: T.nevaba - T.pasaron, y: 490, text: '❄️ NIEVE' }], [{ t: .2, type: 'tick' }, { t: T.llovia - T.pasaron, type: 'swish' }, { t: T.nevaba - T.pasaron, type: 'swish' }]);

  // 13. Un periódico contó su historia
  S('periodico', T.hasta, () => {
    const st = L.stage({ sky: '#f1ead8', ground: '#f1ead8', fog: false, hemi: 2.4 }); const s = st.scene; const n = L.newspaper(s, 'ASAHI 1932', 'EL PERRO|QUE ESPERA|A SU DUEÑO'); n.position.set(0, 3, 0);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 9], [0, 3, 0]], [3.5, [0, 3, 4.4], [0, 3, 0]]], lt); n.rotation.z = Math.sin(lt * 1.3) * .05; n.rotation.y = Math.sin(lt) * .1; });
  }, [{ k: 'tag', t0: T.todo - T.hasta, y: 250, text: '🇯🇵 TODO JAPÓN' }], [{ t: .2, type: 'swish' }, { t: T.todo - T.hasta, type: 'ding' }]);

  // 14. La gente viajaba solo para verlo
  S('gente', T.gente, () => {
    const { st, s } = shibuya({ sky: '#f2c98a', seed: 12 }); const d = onP(dog(s, 0, 1.6, 0)); const ps = []; for (let i = 0; i < 7; i++) { const a = PI * (.1 + i * .133); const P = onP(put(jp(i), Math.cos(a) * 2.6, 1.6 - Math.sin(a) * 2.4, 0, s)); P.root.rotation.y = Math.atan2(-Math.cos(a) * 2.6, Math.sin(a) * 2.4); ps.push(P); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 7, 10], [0, 1.4, .5]], [2.2, [0, 6.2, 8.8], [0, 1.4, .6]]], lt); ps.forEach((p, i) => p.update(lt, { mood: 'happy', seed: i, talk: i % 2 === 0 })); d.userData.update(lt, { sit: true, wag: true }); });
  }, [{ k: 'tag', t0: .3, y: 250, text: 'FAMOSO 📸' }], [{ t: .3, type: 'pop' }]);

  // 15. 1934: le hacen una estatua… y él estuvo presente
  S('estatua', T.en1934, () => {
    const { st, s } = plaza(); statue(s, -1.2, 0); const d = dog(s, 1.4, 1.2, -.4); const ps = [0, 1, 2, 3].map(i => put(jp(i), [-5, -3.2, 3.6, 5.4][i], -1.5 + (i % 2), i < 2 ? .5 : -.5, s));
    const pr = T.presente - T.en1934;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5, 13], [0, 2, 0]], [pr, [1, 3.4, 8.5], [0, 1.8, .5]], [4.2, [1.4, 2.8, 6.5], [.6, 1.4, .8]]], lt); d.userData.update(lt, { sit: true, look: lt > pr ? .5 : 0 }); ps.forEach((p, i) => { p.update(lt, { mood: 'happy', seed: i }); p.pose({ rx: -.2, lx: -.2 }); }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '1934' }, { k: 'card', t0: T.estatua - T.en1934, y: 520, text: 'ESTATUA', sub: 'Y ÉL ESTABA AHÍ' }], [{ t: .1, type: 'tick' }, { t: T.estatua - T.en1934, type: 'ding' }]);

  // 16. marzo 1935: lo encontraron sin vida
  S('adios', T.unAno, () => {
    const st = L.stage({ sky: '#41506b', ground: '#5c5a57', hemi: 1.1, sun: 1, sunPos: [-5, 10, 10] }); const s = st.scene; L.house(-5, -4, s, '#b8ab94', '#3d4b5c'); L.house(5, -5, s, '#a89a88', '#5b3a26'); const lamp = new THREE.PointLight('#ffd9a0', 20, 10, 1.6); lamp.position.set(0, 4, 2); s.add(lamp); L.cyl(.08, .08, 4, 6, '#333', 1.6, 2, 1.4, s);
    const d = dog(s, 0, 1.4, .5); const U = d.userData; U.body.position.y = -.5; U.legs.forEach(l => { l.rotation.x = 1.4; }); U.head.rotation.x = .55; U.head.position.y -= .2; U.tail.rotation.x = -.2;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5.5, 12], [0, 1, 1]], [5.4, [0, 4, 8], [0, .9, 1.4]]], lt); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'MARZO · 1935' }, { k: 'pill', t0: T.encontraron - T.unAno, y: 400, text: '🕊️ SE FUE ESPERANDO' }], [{ t: .2, type: 'tick' }, { t: T.encontraron - T.unAno, type: 'swish' }]);

  // 17. 9 años, 9 meses y 15 días
  S('tiempo', T.esperado, () => {
    const st = L.stage({ sky: '#1d2438', ground: '#1d2438', fog: false, hemi: 1.6 }); const s = st.scene; const cal = L.plane(3, 3.4, L.textTex('', { w: 512, h: 580, draw: g => { g.fillStyle = '#fff'; g.fillRect(0, 0, 512, 580); g.fillStyle = '#d63031'; g.fillRect(0, 0, 512, 130); g.fillStyle = '#fff'; g.font = '900 64px Mont'; g.textAlign = 'center'; g.fillText('1925 → 1935', 256, 90); g.fillStyle = '#333'; g.font = '700 36px Mont'; for (let i = 0; i < 28; i++) g.fillText(String(i + 1), 50 + (i % 7) * 68, 200 + Math.floor(i / 7) * 95); } }), 0, 3, 0, s); const d = dog(s, 2.4, 1, -.5, .8);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 9], [0, 2.6, 0]], [3.2, [.5, 3, 7.5], [.4, 2.4, 0]]], lt); cal.rotation.y = Math.sin(lt) * .15; d.userData.update(lt, { sit: true }); });
  }, [{ k: 'card', t0: .3, y: 1040, text: '9 AÑOS', sub: '9 MESES Y 15 DÍAS' }], [{ t: .3, type: 'ding' }]);

  // 18. Hoy la estatua sigue ahí: el punto de encuentro de Tokio
  S('hoy', T.hoy, () => {
    const st = L.stage({ sky: '#0f1a33', ground: '#3a3d45', hemi: 1.5, sun: 1.2, sunPos: [-6, 14, 10], shadowExtent: 20 }); const s = st.scene; statue(s, 0, 0); L.plane(1.7, .45, L.textTex('ハチ公', { w: 600, h: 160, fg: '#fff', bg: '#5a5f63' }), 0, .9, 1.22, s);
    const colors = ['#ff3b6b', '#3bd1ff', '#ffd23b', '#7bff6b', '#c56bff']; for (let i = 0; i < 7; i++) { const h = 10 + (i * 7) % 12; L.box(5, h, 4, '#2a2f3d', -15 + i * 5, h / 2, -12 - (i % 2) * 3, s); L.plane(3.6, 1.6, L.textTex('', { w: 360, h: 160, draw: g => { g.fillStyle = colors[i % 5]; g.fillRect(0, 0, 360, 160); } }), -15 + i * 5, h * .6, -9.9 - (i % 2) * 3, s, { glow: .9 }); }
    const ps = []; for (let i = 0; i < 9; i++) { const sd = i % 2 ? 1 : -1; ps.push(put(jp(i), sd * (3 + (i % 4) * 1.6), -2 + (i % 3) * 2.2, sd * -.5, s)); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 2.8, 6], [0, 2.2, 0]], [5.4, [0, 7, 17], [0, 2.2, 0]]], lt); ps.forEach((p, i) => p.update(lt, { walk: i % 3 === 0, mood: 'happy', seed: i, talk: i % 2 === 1 })); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'HOY 🗿' }, { k: 'pill', t0: T.punto - T.hoy, y: 400, text: '📍 SHIBUYA, TOKIO' }], [{ t: .2, type: 'pop' }, { t: T.punto - T.hoy, type: 'ding' }]);

  return shots;
};
