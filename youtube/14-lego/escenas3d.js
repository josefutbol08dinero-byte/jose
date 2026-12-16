// Short 14 — LEGO casi quiebra en 2003 (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const COLS = ['#d32f2f', '#f6c400', '#1e6fd9', '#27a37a', '#ffffff', '#ff7a1a'];
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });
  const pop = (o, lt, t0, d = .3, k = 1) => o.scale.setScalar(Math.max(.001, k * L.back(L.clamp((lt - t0) / d))));
  // ladrillo genérico con tetones: nx × nz tetones, u = tamaño de un tetón
  const brick = (p, nx = 2, nz = 4, c = '#d32f2f', u = .8) => {
    const g = L.group(0, 0, 0, p); const m = L.mat(c, { roughness: .35 }); const h = u * 1.2;
    L.box(nx * u, h, nz * u, m, 0, h / 2, 0, g);
    for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) L.cyl(u * .3, u * .3, u * .22, 14, m, (i - (nx - 1) / 2) * u, h + u * .11, (j - (nz - 1) / 2) * u, g);
    g.userData.h = h; return g;
  };
  const ole = () => L.person({ skin: '#f1d2b0', shirt: '#e8dcc0', pants: '#5b4a3a', hairStyle: 'short', hair: '#8a8a8a', mustache: '#8a8a8a' });
  const boss = () => L.person({ skin: '#f1d2b0', suit: '#2c3e50', shirt: '#ffffff', pants: '#2c3e50', tie: '#d32f2f', hairStyle: 'short', hair: '#c9a66b', glasses: true });
  const exec = i => L.person({ skin: ['#f1d2b0', '#e3b48c', '#d9a47c'][i % 3], suit: ['#3a3f4a', '#5d6470', '#2c3e50'][i % 3], shirt: '#3a3f4a', pants: '#2b2f38', tie: ['#c0392b', '#1d4e89', '#27a37a'][i % 3], hairStyle: ['bald', 'short', 'short', 'long'][i % 4], hair: ['#9a9a9a', '#2a1c14', '#6b4226', '#c9a66b'][i % 4] });
  const fan = i => L.person({ skin: ['#e3b48c', '#f1c9a3', '#c98b5e', '#d9a47c'][i % 4], shirt: ['#d63031', '#2f6fd6', '#f6c400', '#27a37a', '#8e44ad'][i % 5], pants: ['#2c3558', '#3a3f4a'][i % 2], hairStyle: ['short', 'long', 'bun', 'short'][i % 4], hair: ['#1c140f', '#6b4226', '#2a1c14', '#b5835a'][i % 4], beard: i === 0 ? '#3a2a1c' : undefined });
  const sign = (p, txt, x, y, z, w = 4, h = 1.4, bg = '#d32f2f', fg = '#fff') => L.plane(w, h, L.textTex(txt, { w: Math.round(w * 180), h: Math.round(h * 180), fg, bg }), x, y, z, p);
  const office = () => { const st = L.stage({ sky: '#e9e2d4', ground: '#a8a29a', fog: false, hemi: 2, sun: 1.6, sunPos: [3, 12, 8], shadowExtent: 12 }); L.box(30, 10, .4, '#ece6da', 0, 5, -5, st.scene); sign(st.scene, 'LEGO', 0, 6.6, -4.78, 2.6, 1.1); return st; };
  const playroom = (sky = '#bfe3f7', ground = '#f2e6c9') => { const st = L.stage({ sky, ground, fog: false, hemi: 2.2, sun: 1.6, sunPos: [3, 12, 8], shadowExtent: 12 }); return st; };
  // torre de ladrillos de colores
  const tower = (p, n = 10, x = 0, z = 0) => { const bs = []; for (let i = 0; i < n; i++) { const b = brick(p, 2, 2, COLS[i % COLS.length]); b.position.set(x, i * .96, z); b.rotation.y = (i % 2) * PI / 2; bs.push(b); } return bs; };

  const T = {
    din: at('Dinamarca'), carp: at('un carpintero'), les: at('Les pone'), juega: at('Juega'), en58: at('En 1958'), encaja: at('encaja'), durante: at('Y durante'),
    pero: at('pero a finales'), hizo: at('hizo ropa'), invento: at('inventó miles'), y03: at('Y en 2003'), perdio: at('perdió una'), debia: at('Debía'), quedaba: at('le quedaba'),
    entonces: at('Entonces llegó'), anos35: at('treinta y cinco'), tomo: at('y tomó'), elimino: at('Eliminó'), vendio: at('vendió los'), volvio: at('y volvió a lo'), ladrillo: at('el ladrillo'),
    ademas: at('Además'), escucho: at('Escuchó'), dejo: at('les dejó'), diez: at('Diez años'), lego: at('Lego era'), hasta: at('hasta tuvo'), yTodo: at('Y todo porque'), volvioE: at('volvió a empezar'),
  };
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: una torre de ladrillos que se tambalea… y se vuelve gigante
  S('gancho', 0, () => {
    const st = playroom('#2b2f45', '#3a3f5a'); const s = st.scene; const bs = tower(s, 8);
    const crown = L.group(0, 0, 0, s); for (let i = 0; i < 5; i++) { const b = brick(crown, 1, 1, '#f6c400', .6); const a = i / 5 * PI * 2; b.position.set(Math.cos(a) * .9, 0, Math.sin(a) * .9); }
    return pack(st, lt => {
      L.camPath(st.cam, [[0, [0, 5, 17], [0, 4.2, 0]], [2.8, [0, 6, 18], [0, 5, 0]], [4.8, [0, 7, 21], [0, 5.5, 0]]], lt, lt < 2.8 ? .05 : 0);
      bs.forEach((b, i) => { if (lt < 2.8) { b.position.x = Math.sin(lt * 9 + i * .3) * .02 * i * L.clamp(lt / 1.5); } else { b.position.x = 0; } b.position.y = i * .96 * (lt < 2.8 ? 1 : 1 + L.ease((lt - 2.8) / .8) * .0); });
      crown.position.y = 8 * .96 + .2; crown.rotation.y = lt; pop(crown, lt, 2.9, .35);
    });
  }, [{ k: 'card', t0: .3, t1: 2.8, y: 1060, text: '😱 A MESES', sub: 'DE DESAPARECER' }, { k: 'tag', t0: 2.9, y: 250, text: '…HOY ES LA #1 🌍' }], [{ t: .3, type: 'thud' }, { t: 2.9, type: 'ding' }]);

  // 2. Dinamarca 1932: carpintero Ole Kirk con juguetes de madera
  S('carpintero', T.din, () => {
    const st = L.stage({ sky: '#e9d8b8', ground: '#b98c5a', fog: false, hemi: 2, sun: 1.6, sunPos: [-3, 12, 8], shadowExtent: 12 }); const s = st.scene;
    L.box(24, 10, .4, '#d9b98a', 0, 5, -4, s); L.table(0, 0, 5, 2, s); const p = put(ole(), 0, -1.6, 0, s);
    const toys = []; for (let i = 0; i < 4; i++) { const g = L.group(-1.8 + i * 1.2, 1.63, .2, s); L.box(.7, .35, .35, ['#c98b5e', '#b5835a', '#d9a47c', '#a0703f'][i], 0, .3, 0, g); L.box(.3, .3, .3, '#c98b5e', .2, .6, 0, g); for (const x of [-.22, .22]) for (const z of [-.2, .2]) { const w = L.cyl(.1, .1, .06, 10, '#5b3a26', x, .1, z, g); w.rotation.x = PI / 2; } toys.push(g); }
    const ct = T.carp - T.din;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5, 12], [0, 3, -1]], [ct, [0, 4, 8], [0, 2.6, -.5]], [5.9, [0, 3.4, 6], [0, 2.4, 0]]], lt); p.update(lt, { mood: 'happy', seed: 1 }); p.pose({ rx: -1 + Math.sin(lt * 5) * .2, rf: -.4 }); toys.forEach((t, i) => pop(t, lt, ct + .3 + i * .2, .25)); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇩🇰 DINAMARCA · 1932', style: 'font-size:54px' }, { k: 'pill', t0: T.carp - T.din + .4, y: 400, text: '🪚 OLE KIRK' }], [{ t: .1, type: 'whoosh' }, { t: T.carp - T.din + .4, type: 'pop' }]);

  // 3. El nombre: LEGO = "juega bien"
  S('nombre', T.les, () => {
    const st = playroom('#f6c400', '#f6c400'); const s = st.scene; const sg = sign(s, 'LEGO', 0, 3.4, 0, 3.6, 1.7);
    const bs = []; for (let i = 0; i < 6; i++) { const b = brick(s, 2, 2, COLS[i % 6], .6); const a = i / 6 * PI * 2; b.position.set(Math.cos(a) * 4, 3 + Math.sin(a) * 3.4, -1.5); bs.push(b); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 14], [0, 3.4, 0]], [3.2, [0, 3.4, 12.5], [0, 3.4, 0]]], lt); pop(sg, lt, .3); bs.forEach((b, i) => { pop(b, lt, .5 + i * .08, .25); b.rotation.y = lt + i; }); });
  }, [{ k: 'card', t0: T.juega - T.les, y: 1060, text: '"JUEGA', sub: 'BIEN" EN DANÉS' }], [{ t: .3, type: 'ding' }, { t: T.juega - T.les, type: 'pop' }]);

  // 4. 1958: el ladrillo que encaja perfecto
  S('ladrillo58', T.en58, () => {
    const st = playroom('#1d2a44', '#2b3a5a'); const s = st.scene; const a = brick(s, 2, 4, '#d32f2f'); const b = brick(s, 2, 4, '#1e6fd9');
    const et = T.encaja - T.en58;
    return pack(st, lt => { L.camPath(st.cam, [[0, [3.5, 4.4, 9], [0, 1.4, 0]], [4.3, [-3, 4.2, 8.5], [0, 1.4, 0]]], lt); a.position.set(0, 0, 0); const k = L.ease((lt - (et - 1)) / 1); b.position.set(0, .96 + (1 - k) * 2.4, 0); b.rotation.y = (1 - k) * .6; });
  }, [{ k: 'tag', t0: .1, y: 250, text: '💡 1958' }, { k: 'card', t0: T.encaja - T.en58 + .1, y: 1060, text: '✅ ¡CLIC!', sub: 'ENCAJA PERFECTO' }], [{ t: .1, type: 'tick' }, { t: T.encaja - T.en58 + .05, type: 'pop' }]);

  // 5. 40 años creciendo: torres que suben
  S('crece', T.durante, () => {
    const st = playroom(); const s = st.scene; const cols = []; for (let c = 0; c < 5; c++) cols.push(tower(s, 3 + c * 2, (c - 2) * 2.2, 0));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 24], [0, 5, 0]], [2.9, [0, 7, 26], [0, 5.5, 0]]], lt); cols.forEach((bs, c) => bs.forEach((b, i) => { const t0 = i * .12 + c * .05; b.visible = lt > t0; b.position.y = i * .96 + Math.max(0, 1 - (lt - t0) / .2) * 1.5; })); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '📈 40 AÑOS CRECIENDO', style: 'font-size:52px' }], [{ t: .2, type: 'whoosh' }]);

  // 6. Finales de los 90: se volvió loca — ropa, relojes, videojuegos, parques
  S('loca', T.pero, () => {
    const st = office(); const s = st.scene; const ex = [0, 1, 2].map(i => put(exec(i), -2.4 + i * 2.4, -1.5, 0, s));
    const items = []; const mk = (f, x, y) => { const g = L.group(x, y, 0, s); f(g); items.push(g); return g; };
    mk(g => { L.box(1.4, 1.4, .2, '#d32f2f', 0, 0, 0, g); L.box(.5, .9, .2, '#d32f2f', -.9, .25, 0, g).rotation.z = .6; L.box(.5, .9, .2, '#d32f2f', .9, .25, 0, g).rotation.z = -.6; }, -2.6, 4.9);
    mk(g => { const c = L.cyl(.5, .5, .15, 20, '#f6c400', 0, 0, 0, g); c.rotation.x = PI / 2; L.box(.35, 1.8, .08, '#2b2b2b', 0, 0, -.1, g); }, -.9, 4.9);
    mk(g => { L.box(1.4, .6, .3, '#3a3f4a', 0, 0, 0, g); L.ball(.12, 1, '#d32f2f', .4, .05, .18, g); L.ball(.12, 1, '#27a37a', .6, -.1, .18, g); L.box(.3, .1, .1, '#fff', -.4, 0, .18, g); }, .9, 4.9);
    mk(g => { const r = L.cyl(1, 1, .1, 18, '#1e6fd9', 0, 0, 0, g); r.rotation.x = PI / 2; for (let i = 0; i < 6; i++) L.box(.25, .25, .25, COLS[i], Math.cos(i) * 1, Math.sin(i) * 1, .1, g); }, 2.6, 4.9);
    const ht = T.hizo - T.pero;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 13], [0, 3.4, 0]], [6.1, [0, 4.6, 12], [0, 3.6, 0]]], lt); ex.forEach((e, i) => e.update(lt, { mood: lt > ht ? 'laugh' : 'happy', laugh: lt > ht, seed: i })); items.forEach((it, i) => { pop(it, lt, ht + [0, .6, 1.2, 2][i], .3); it.rotation.z = Math.sin(lt * 3 + i) * .15; }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '🤪 SE VOLVIÓ LOCA' }, { k: 'pill', t0: T.hizo - T.pero, y: 1080, text: '👕 ⌚ 🎮 🎢' }], [{ t: .2, type: 'swish' }, { t: T.hizo - T.pero, type: 'pop' }, { t: T.hizo - T.pero + .6, type: 'pop' }, { t: T.hizo - T.pero + 1.2, type: 'pop' }, { t: T.hizo - T.pero + 2, type: 'pop' }]);

  // 7. Miles de piezas nuevas que nadie usaba
  S('piezas', T.invento, () => {
    const st = playroom('#efe6d6', '#d8ccb6'); const s = st.scene; const ps = []; L.seed(7);
    for (let i = 0; i < 60; i++) { const k = i % 4; const c = COLS[i % 6]; const g = L.group(0, 0, 0, s); if (k === 0) brick(g, 1, 3, c, .4); else if (k === 1) L.cyl(.25, .4, .5, 6, c, 0, .25, 0, g); else if (k === 2) L.ball(.3, 0, c, 0, .3, 0, g); else L.box(.9, .15, .3, c, 0, .08, 0, g); g.userData.x = (L.rnd() - .5) * 8; g.userData.z = (L.rnd() - .5) * 4; g.userData.t = L.rnd() * 1.6; g.userData.r = L.rnd() * 6; ps.push(g); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 9], [0, 1, 0]], [2.5, [0, 7, 10], [0, 1, 0]]], lt); ps.forEach(g => { const u = Math.max(0, lt - g.userData.t); g.position.set(g.userData.x, Math.max(0, 8 - u * u * 12), g.userData.z); g.rotation.set(g.userData.r, g.userData.r * 2, 0); g.visible = lt > g.userData.t; }); });
  }, [{ k: 'card', t0: .3, y: 520, text: '🧩 MILES', sub: 'DE PIEZAS NUEVAS' }, { k: 'stamp', t0: T.invento + 1.6 - T.invento, y: 1080, text: '¿PARA QUÉ?', rot: -8 }], [{ t: .3, type: 'pop' }, { t: 1.6, type: 'thud' }]);

  // 8. 2003: perdió una fortuna — la torre se derrumba
  S('derrumbe', T.y03, () => {
    const st = playroom('#2b2f45', '#3a3f5a'); const s = st.scene; const bs = tower(s, 12); const pt = T.perdio - T.y03;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6.5, 20], [0, 5, 0]], [3, [0, 5, 18], [0, 3.5, 0]]], lt, lt > pt && lt < pt + .8 ? .15 : 0); bs.forEach((b, i) => { const u = Math.max(0, lt - pt - (12 - i) * .03); const dir = i % 2 ? 1 : -1; b.position.set(dir * u * (1 + i * .15), Math.max(0, i * .96 - u * u * 9), u * (i % 3 - 1)); b.rotation.set(u * dir * 2, (i % 2) * PI / 2, u * dir * 3); }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '📉 2003' }, { k: 'card', t0: T.perdio - T.y03, y: 520, text: '💸 PERDIÓ', sub: 'UNA FORTUNA' }], [{ t: .1, type: 'tick' }, { t: T.perdio - T.y03, type: 'crack' }, { t: T.perdio - T.y03 + .5, type: 'thud' }]);

  // 9. Deuda de 800 millones; poco tiempo
  S('deuda', T.debia, () => {
    const st = office(); const s = st.scene; const ex = [0, 1, 2].map(i => put(exec(i), -2.4 + i * 2.4, -1.5, 0, s)); L.table(0, .8, 7, 1.6, s);
    const ms = []; for (let i = 0; i < 10; i++) { const m = L.money(0, 0, 0, s, .8); ms.push(m); }
    const qt = T.quedaba - T.debia;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 10], [0, 3, 0]], [4.3, [0, 4, 8.5], [0, 3, 0]]], lt); ex.forEach((e, i) => e.update(lt, { mood: lt > qt ? 'worried' : 'shock', seed: i })); ms.forEach((m, i) => { const u = (lt * .8 + i * .1) % 1.4; m.position.set(-3 + i * .7, 1.7 + u * 5, .8 - u * 2); m.rotation.z = u * 3; m.visible = lt > .2; }); });
  }, [{ k: 'pill', t0: .2, y: 400, text: '💰 DEBÍA $800 M' }, { k: 'tag', t0: T.quedaba - T.debia, y: 250, text: '⏳ CASI SIN DINERO' }], [{ t: .2, type: 'thud' }, { t: T.quedaba - T.debia, type: 'tick' }]);

  // 10. Llega un nuevo jefe de 35 años
  S('jefe', T.entonces, () => {
    const st = office(); const s = st.scene; const b = put(boss(), 7, 2, -PI / 2, s); const ex = [0, 1].map(i => put(exec(i), -2 + i * 1.6, -1.6, .3, s));
    const tt = T.tomo - T.entonces;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 12], [1, 3, 0]], [tt, [0, 3.8, 10], [0, 3, 0]], [5, [0, 3.6, 7.5], [0, 3.2, 1]]], lt); const k = L.ease(lt / 2); b.root.position.x = 7 - k * 7; b.root.rotation.y = lt < 2 ? -PI / 2 : 0; b.update(lt, { walk: lt < 2, mood: lt > tt ? 'smug' : 'happy', seed: 1 }); ex.forEach((e, i) => e.update(lt, { mood: lt > tt + 1 ? 'shock' : 'neutral', look: -.4, seed: i })); });
  }, [{ k: 'pill', t0: T.anos35 - T.entonces, y: 400, text: '👔 JEFE DE 35 AÑOS' }, { k: 'tag', t0: T.tomo - T.entonces + .6, y: 250, text: '😳 ¡SORPRESA!' }], [{ t: T.anos35 - T.entonces, type: 'pop' }, { t: T.tomo - T.entonces + .6, type: 'whoosh' }]);

  // 11. Eliminó la mitad de las piezas + vendió los parques
  S('recorte', T.elimino, () => {
    const st = playroom('#efe6d6', '#d8ccb6'); const s = st.scene; const ps = []; L.seed(11);
    for (let i = 0; i < 24; i++) { const g = L.group(((i % 8) - 3.5) * 1.1, 0, (Math.floor(i / 8) - 1) * 1.3, s); if (i % 2) brick(g, 2, 2, COLS[i % 6], .45); else if (i % 4 === 0) L.cyl(.25, .4, .5, 6, COLS[i % 6], 0, .25, 0, g); else L.ball(.3, 0, COLS[i % 6], 0, .3, 0, g); ps.push(g); }
    const vt = T.vendio - T.elimino;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6.5, 9], [0, .6, 0]], [3.9, [0, 7, 10], [0, .6, 0]]], lt); ps.forEach((g, i) => { if (i % 2 === 0) { const k = L.clamp((lt - .4 - (i / 2) * .05) / .25); g.scale.setScalar(Math.max(.001, 1 - k)); } }); });
  }, [{ k: 'card', t0: .3, y: 520, text: '✂️ MITAD', sub: 'DE LAS PIEZAS: FUERA' }, { k: 'pill', t0: T.vendio - T.elimino, y: 1080, text: '🎢 VENDIÓ LOS PARQUES' }], [{ t: .4, type: 'swish' }, { t: T.vendio - T.elimino, type: 'thud' }]);

  // 12. Volvió a lo que mejor hacía: el ladrillo
  S('volver', T.volvio, () => {
    const st = playroom('#151a2b', '#202842'); const s = st.scene; const b = brick(s, 2, 4, '#d32f2f', 1.1); const spot = L.cyl(2.2, 2.2, .05, 30, L.mat('#ffffff', { emissive: '#fff4c8', emissiveIntensity: .5 }), 0, .03, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [5, 6, 11], [0, 1.6, 0]], [3.3, [-4, 5.4, 10.5], [0, 1.6, 0]]], lt); b.rotation.y = lt * .3; pop(b, lt, .2, .4); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '🔙 A LO BÁSICO' }, { k: 'card', t0: T.ladrillo - T.volvio, y: 520, text: '🧱 EL', sub: 'LADRILLO' }], [{ t: .2, type: 'whoosh' }, { t: T.ladrillo - T.volvio, type: 'ding' }]);

  // 13. Escuchó a los fans adultos y les dejó proponer diseños
  S('fans', T.ademas, () => {
    const st = office(); const s = st.scene; L.table(0, 0, 6, 2, s, '#e0e0e0'); const fs = [0, 1, 2].map(i => put(fan(i), -2.2 + i * 2.2, -1.8, 0, s)); const b = put(boss(), 3.6, 1.6, -.6, s);
    const builds = []; for (let i = 0; i < 3; i++) { const g = L.group(-1.1 + i * 2.2, 1.63, .4, s); for (let j = 0; j < 3 + i; j++) { const k = brick(g, 2, 2, COLS[(i + j) % 6], .35); k.position.y = j * .42; k.rotation.y = j * .4; } builds.push(g); }
    const et = T.escucho - T.ademas, dt = T.dejo - T.ademas;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 10.5], [0, 2.4, -.5]], [et, [0, 5.8, 9.5], [0, 2.4, -.5]], [5.7, [0, 5.6, 8.5], [0, 2.4, -.5]]], lt); fs.forEach((f, i) => { f.update(lt, { mood: lt > dt ? 'proud' : 'happy', talk: lt > et && lt < dt, seed: i }); }); b.update(lt, { mood: 'happy', nod: lt > et, seed: 3 }); builds.forEach((g, i) => pop(g, lt, dt + i * .25, .3)); });
  }, [{ k: 'tag', t0: T.escucho - T.ademas, y: 250, text: '👂 FANS ADULTOS' }, { k: 'pill', t0: T.dejo - T.ademas + .3, y: 400, text: '💡 SUS DISEÑOS' }], [{ t: T.escucho - T.ademas, type: 'swish' }, { t: T.dejo - T.ademas + .3, type: 'pop' }]);

  // 14. 10 años después: la juguetera más grande del planeta
  S('top', T.diez, () => {
    const st = playroom('#1e6fd9', '#1857ad'); const s = st.scene; const pod = []; const hs = [2.2, 3.4, 1.6];
    for (let i = 0; i < 3; i++) { const g = L.group((i - 1) * 2.6, 0, 0, s); L.box(2.4, hs[i], 2, i === 1 ? '#f6c400' : '#dfe8ee', 0, hs[i] / 2, 0, g); pod.push(g); }
    const lg = sign(s, 'LEGO', 0, 4.4, .3, 2.2, 1.1); const conf = []; L.seed(3); for (let i = 0; i < 40; i++) { const c = L.box(.15, .15, .03, COLS[i % 6], 0, 0, 0, s); c.userData = { x: (L.rnd() - .5) * 10, t: L.rnd() * 2, r: L.rnd() * 6 }; conf.push(c); }
    const lt0 = T.lego - T.diez;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 16], [0, 3, 0]], [3.7, [0, 4.4, 13.5], [0, 3.4, 0]]], lt); pod.forEach((g, i) => { g.scale.y = Math.max(.001, L.ease((lt - i * .15) / .5)); }); pop(lg, lt, lt0, .4); conf.forEach(c => { const u = Math.max(0, lt - lt0 - c.userData.t * .5); c.position.set(c.userData.x, 9 - u * 3, 1 + c.userData.r * .2); c.rotation.set(u * 4 + c.userData.r, u * 3, 0); c.visible = lt > lt0; }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '⏩ 10 AÑOS DESPUÉS' }, { k: 'card', t0: T.lego - T.diez + .2, y: 1060, text: '🏆 N.º 1', sub: 'JUGUETERA DEL PLANETA' }], [{ t: .1, type: 'whoosh' }, { t: T.lego - T.diez + .2, type: 'ding' }]);

  // 15. Hasta tuvo su propia película
  S('peli', T.hasta, () => {
    const st = L.stage({ sky: '#120d14', ground: '#2a1a22', fog: false, hemi: 1.2, sun: .6 }); const s = st.scene;
    const scr = L.plane(10, 5.6, L.textTex('', { w: 1000, h: 560, draw: g => { g.fillStyle = '#ffd34d'; g.fillRect(0, 0, 1000, 560); const cs = ['#d32f2f', '#1e6fd9', '#27a37a', '#ff7a1a']; for (let i = 0; i < 4; i++) { g.fillStyle = cs[i]; g.fillRect(140 + i * 190, 260 - i * 30, 150, 300 + i * 30); } g.fillStyle = '#fff'; g.font = '900 110px Mont'; g.textAlign = 'center'; g.fillText('THE MOVIE', 500, 140); } }), 0, 4.6, -4, s); scr.material.emissive && scr.material.emissive.set('#555');
    const seats = []; for (let r = 0; r < 2; r++) for (let i = 0; i < 4; i++) { const p = put(fan(i + r), (i - 1.5) * 1.6, 2 + r * 1.8, PI, s); seats.push(p); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 7, 17], [0, 4.2, -3]], [1.9, [0, 6.8, 16], [0, 4.4, -3]]], lt); seats.forEach((p, i) => { p.root.rotation.y = PI; p.update(lt, { laugh: true, mood: 'laugh', seed: i }); }); });
  }, [{ k: 'pill', t0: .2, y: 1080, text: '🎬 ¡SU PROPIA PELÍCULA!' }], [{ t: .2, type: 'pop' }]);

  // 16. Final: de un simple ladrillo vuelve a crecer la torre
  S('final', T.yTodo, () => {
    const st = playroom('#2b2f45', '#3a3f5a'); const s = st.scene; const bs = tower(s, 14); const vt = T.volvioE - T.yTodo;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 2.4, 6], [0, .8, 0]], [vt, [0, 3, 8], [0, 1.4, 0]], [4.6, [0, 8, 25], [0, 6.5, 0]]], lt); bs.forEach((b, i) => { const t0 = i === 0 ? 0 : vt + (i - 1) * .1; b.visible = lt >= t0; b.position.y = i * .96 + (i ? Math.max(0, 1 - (lt - t0) / .2) * 1.5 : 0); }); });
  }, [{ k: 'tag', t0: .3, y: 250, text: '🧱 UN LADRILLO' }, { k: 'card', t0: T.volvioE - T.yTodo + .2, y: 520, text: '🔄 VOLVIÓ', sub: 'A EMPEZAR' }], [{ t: .3, type: 'tick' }, { t: T.volvioE - T.yTodo + .2, type: 'ding' }]);

  return shots;
};
