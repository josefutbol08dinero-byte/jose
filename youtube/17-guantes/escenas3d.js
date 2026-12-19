// Short 17 — Los guantes sin relleno: Resto vs. Collins, 1983 (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });
  const pop = (o, lt, t0, d = .3, k = 1) => o.scale.setScalar(Math.max(.001, k * L.back(L.clamp((lt - t0) / d))));
  // boxeador: sin camisa (torso color piel), pantaloneta, guantes en las manos
  const boxer = (o) => { const P = L.person({ skin: o.skin, shirt: o.skin, pants: o.shorts, shoes: '#f2f2f2', sleeves: 'short', hairStyle: o.hairStyle || 'short', hair: o.hair, mustache: o.mustache }); P.gloves = P.arms.map(a => L.ball(.3, 1, L.mat(o.glove, { roughness: .35 }), 0, -.78, .05, a.userData.fore)); return P; };
  const billy = () => boxer({ skin: '#f1d2b0', shorts: '#2f6fd6', glove: '#c0392b', hair: '#c9a66b' });
  const resto = () => boxer({ skin: '#c98b5e', shorts: '#1a1a1a', glove: '#c0392b', hair: '#1c140f', mustache: '#1c140f' });
  const papa = () => L.person({ skin: '#efcfa8', shirt: '#ffffff', pants: '#2c3558', hairStyle: 'short', hair: '#8a8a8a' });
  const official = i => L.person({ skin: ['#f1d2b0', '#e3b48c'][i % 2], suit: '#2c3e50', shirt: '#ffffff', pants: '#2c3e50', tie: '#c0392b', hairStyle: ['bald', 'short'][i % 2], hair: '#555', glasses: i === 0 });
  const bruise = (P, k = 1) => { const b = L.box(.3, .22, .02, L.mat('#6a2c70', { transparent: true, opacity: .85 }), .2, .62, .43, P.head); b.scale.setScalar(k); L.box(.2, .16, .02, L.mat('#8e3b5a', { transparent: true, opacity: .7 }), -.24, .4, .43, P.head); return b; };
  // ring de boxeo
  const ring = () => {
    const st = L.stage({ sky: '#0c0e16', ground: '#151824', fog: false, hemi: 1.6, sun: 2, sunPos: [0, 16, 4], shadowExtent: 10 }); const s = st.scene;
    L.box(10, .8, 10, '#1f3b6b', 0, .4, 0, s); L.box(9.6, .05, 9.6, '#3f6fb5', 0, .82, 0, s);
    for (const x of [-4.7, 4.7]) for (const z of [-4.7, 4.7]) L.cyl(.15, .15, 2.4, 8, '#dddddd', x, 2, z, s);
    ['#c0392b', '#ffffff', '#2f6fd6'].forEach((c, i) => { const y = 1.4 + i * .55; for (const z of [-4.7, 4.7]) { const r = L.cyl(.05, .05, 9.4, 6, c, 0, y, z, s); r.rotation.z = PI / 2; } for (const x of [-4.7, 4.7]) { const r = L.cyl(.05, .05, 9.4, 6, c, x, y, 0, s); r.rotation.x = PI / 2; } });
    // público en sombra
    for (let i = 0; i < 18; i++) { const a = i / 18 * PI * 2; L.box(.8, 1.4 + (i % 3) * .2, .6, '#20232f', Math.cos(a) * 8, .7, Math.sin(a) * 8, s); L.ball(.32, 0, '#2a2d3a', Math.cos(a) * 8, 1.7 + (i % 3) * .2, Math.sin(a) * 8, s); }
    return { st, s };
  };
  const inRing = (P) => { P.root.position.y = .84; return P; };
  const punch = (P, lt, rate = 2.2, side = 0, ph = 0) => { const u = (lt * rate + ph) % 1; const k = u < .25 ? u / .25 : u < .5 ? 1 - (u - .25) / .25 : 0; const g = { rx: -1.3, rf: -1.4, lx: -1.3, lf: -1.4 }; if ((Math.floor(lt * rate + ph) % 2) === side) { g.rx = -1.3 - k * .3; g.rf = -1.4 + k * 1.4; } else { g.lx = -1.3 - k * .3; g.lf = -1.4 + k * 1.4; } P.pose(g); return k; };

  const T = {
    con: at('con unos guantes'), ny: at('Nueva York'), billy: at('Billy Collins'), nunca: at('nunca ha perdido'), esa: at('Esa noche'), luis: at('Luis Resto'), madison: at('Madison'), desde: at('Desde el primer'),
    cada: at('Cada golpe'), diez: at('Diez asaltos', 2), gana: at('Resto gana'), saludar: at('Y va a saludar'), padre: at('El padre'), siente: at('y siente'), los: at('Los guantes estaban'), empezo: at('Empezó'), falta: at('les falta'),
    revisaron: at('Los revisaron'), razon: at('tenía razón'), alguien: at('Alguien'), para: at('Para Billy'), ojo: at('Su ojo'), nunca2: at('Nunca volvió'), restoY: at('Resto y su'), expulsado: at('fue expulsado'),
    veinti: at('Veinticinco'), confeso: at('confesó'), yReveló: at('Y reveló'), yeso: at('con yeso'), todo: at('Todo para'),
  };
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: dos boxeadores; zoom al guante con un secreto
  S('gancho', 0, () => {
    const { st, s } = ring(); const r = inRing(put(resto(), -1.1, 0, PI / 2, s)); const b = inRing(put(billy(), 1.1, 0, -PI / 2, s)); bruise(b, 1);
    const ct = T.con;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.8, 11.5], [0, 4, 0]], [ct, [-.5, 4.5, 8], [-.4, 3.9, 0]], [5.6, [-.4, 4.3, 6], [-.5, 3.9, 0]]], lt, lt < ct ? .04 : 0); const k = punch(r, lt, 2.4, 0); punch(b, lt, 1.6, 1, .5); b.update(lt, { mood: 'shock', seed: 2 }); b.body.rotation.z = -k * .08; r.update(lt, { mood: 'angry', seed: 1 }); });
  }, [{ k: 'card', t0: .3, t1: T.con - .1, y: 1060, text: '🥊 10', sub: 'ASALTOS DE GOLPES' }, { k: 'tag', t0: T.con, y: 250, text: '🤫 UN SECRETO' }], [{ t: .4, type: 'thud' }, { t: .85, type: 'thud' }, { t: 1.3, type: 'thud' }, { t: T.con, type: 'whoosh' }]);

  // 2. Nueva York 1983 de noche
  S('ny', T.ny, () => {
    const st = L.stage({ sky: '#0f1430', ground: '#1a1d2a', fog: false, hemi: 1.4, sun: 1, sunPos: [-6, 12, 8], shadowExtent: 30 }); const s = st.scene; L.seed(9);
    for (let i = 0; i < 16; i++) { const h = 6 + L.rnd() * 14, x = -15 + i * 2, z = -10 - L.rnd() * 6; const g = L.group(x, 0, z, s); L.box(1.8, h, 1.8, ['#2c3550', '#343e5c', '#262d44'][i % 3], 0, h / 2, 0, g); for (let y = 1; y < h - 1; y += 1.2) if (L.rnd() > .35) L.box(.4, .4, .05, L.mat('#ffd36b', { emissive: '#ffb02e', emissiveIntensity: .8 }), (L.rnd() - .5) * 1.1, y, .92, g); }
    const sg = L.plane(5, 1.3, L.textTex('BOXEO ESTA NOCHE', { w: 900, h: 240, fg: '#fff', bg: '#c0392b' }), 0, 4, -2, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 14], [0, 5, -8]], [2.4, [0, 3.4, 10], [0, 4, -4]]], lt); pop(sg, lt, .6, .35); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🗽 NUEVA YORK · 1983', style: 'font-size:54px' }], [{ t: .1, type: 'whoosh' }, { t: .6, type: 'pop' }]);

  // 3. Billy Collins: 21 años, invicto
  S('billy', T.billy, () => {
    const { st, s } = ring(); const b = inRing(put(billy(), 0, 1, 0, s)); const nt = T.nunca - T.billy;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 9], [0, 3, 1]], [3.6, [0, 3.6, 6.5], [0, 3.4, 1]]], lt); b.update(lt, { mood: lt > nt ? 'proud' : 'happy', seed: 1 }); b.pose(lt > nt ? { rx: -2.8, lx: -2.8 } : { rx: -1.3, rf: -1.4, lx: -1.3, lf: -1.4 }); });
  }, [{ k: 'pill', t0: .1, y: 400, text: '🥊 BILLY COLLINS' }, { k: 'card', t0: T.nunca - T.billy, y: 1060, text: '🏆 INVICTO', sub: '21 AÑOS · 14-0' }], [{ t: .1, type: 'pop' }, { t: T.nunca - T.billy, type: 'ding' }]);

  // 4. Contra Luis Resto en el Madison Square Garden
  S('resto', T.esa, () => {
    const { st, s } = ring(); const r = inRing(put(resto(), -2, 0, PI / 2, s)); const b = inRing(put(billy(), 2, 0, -PI / 2, s)); const lt0 = T.luis - T.esa, mt = T.madison - T.esa;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 11], [0, 3.6, 0]], [lt0, [-1.4, 4.2, 7.5], [-1.8, 3.7, 0]], [mt, [0, 7, 14], [0, 2.4, 0]], [3.8, [0, 7.5, 15], [0, 2.4, 0]]], lt); r.update(lt, { mood: 'smug', seed: 1 }); b.update(lt, { mood: 'neutral', seed: 2 }); [r, b].forEach(P => P.pose({ rx: -1.3, rf: -1.4, lx: -1.3, lf: -1.4 })); });
  }, [{ k: 'pill', t0: T.luis - T.esa, y: 400, text: '🥊 LUIS RESTO' }, { k: 'tag', t0: T.madison - T.esa, y: 250, text: '🏟️ MADISON GARDEN' }], [{ t: T.luis - T.esa, type: 'pop' }, { t: T.madison - T.esa, type: 'whoosh' }]);

  // 5. Desde el primer asalto algo anda mal
  S('mal', T.desde, () => {
    const { st, s } = ring(); const r = inRing(put(resto(), -1.1, 0, PI / 2, s)); const b = inRing(put(billy(), 1.1, 0, -PI / 2, s)); const bell = L.cyl(.5, .7, .6, 16, L.mat('#f2b100', { metalness: .5, roughness: .3 }), 4.7, 3.6, 4.7, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [3.5, 4.6, 10], [0, 3.6, 0]], [2, [-2.5, 4.4, 9], [0, 3.7, 0]]], lt); punch(r, lt, 2, 0); punch(b, lt, 1.4, 1, .3); r.update(lt, { mood: 'angry', seed: 1 }); b.update(lt, { mood: lt > 1 ? 'worried' : 'neutral', seed: 2 }); bell.rotation.z = lt < .6 ? Math.sin(lt * 40) * .2 : 0; });
  }, [{ k: 'tag', t0: .9, y: 250, text: '⚠️ ALGO ANDA MAL' }], [{ t: .05, type: 'ding' }, { t: .9, type: 'thud' }, { t: 1.4, type: 'thud' }]);

  // 6. Cada golpe le destroza la cara
  S('golpes', T.cada, () => {
    const { st, s } = ring(); const r = inRing(put(resto(), -.9, 0, PI / 2, s)); const b = inRing(put(billy(), .9, 0, -PI / 2, s)); const br = bruise(b, .2);
    return pack(st, lt => { L.camPath(st.cam, [[0, [3.6, 4.3, 5.4], [.5, 3.9, 0]], [1.9, [3.2, 4.2, 4.8], [.5, 3.9, 0]]], lt, .06); const k = punch(r, lt, 3.2, 0); b.update(lt, { mood: 'shock', seed: 2 }); b.head.rotation.y = -k * .4; b.body.rotation.z = -k * .1; br.scale.setScalar(.2 + L.clamp(lt / 1.8) * 1); r.update(lt, { mood: 'angry', seed: 1 }); });
  }, [{ k: 'stamp', t0: .4, y: 330, text: '¡PUM!', rot: -8 }], [{ t: .1, type: 'thud' }, { t: .4, type: 'thud' }, { t: .7, type: 'thud' }, { t: 1, type: 'thud' }, { t: 1.3, type: 'thud' }, { t: 1.6, type: 'thud' }]);

  // 7. Diez asaltos después: Billy casi no puede ver
  S('diez', T.diez, () => {
    const { st, s } = ring(); const b = inRing(put(billy(), 0, 1, 0, s)); bruise(b, 1.3); L.box(1.2, .9, 1, '#2a2a2a', 0, 1.29, .1, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 7.5], [0, 3.6, 1]], [2.8, [0, 4, 5.8], [0, 3.8, 1]]], lt); b.update(lt, { mood: 'sad', seed: 3 }); b.body.rotation.z = Math.sin(lt * 1.5) * .05; b.pose({ rx: -.3, lx: -.3 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '⏱️ AL FINAL…' }, { k: 'pill', t0: T.diez + 1.4 - T.diez, y: 400, text: '😵 CASI NO VE' }], [{ t: .1, type: 'tick' }, { t: 1.4, type: 'swish' }]);

  // 8. Resto gana y va a saludar al rincón rival
  S('gana', T.gana, () => {
    const { st, s } = ring(); const r = inRing(put(resto(), -1, 0, 0, s)); const ref = inRing(put(L.person({ skin: '#e3b48c', shirt: '#ffffff', pants: '#1a1a1a', hairStyle: 'bald', hair: '#555', tie: '#1a1a1a' }), 1, -.5, -.3, s)); const st2 = T.saludar - T.gana;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 9], [0, 3.2, 0]], [3, [0, 4, 7.5], [0, 3.4, 0]]], lt); r.update(lt, { mood: 'smug', seed: 1 }); r.pose({ lx: -2.9 }); ref.pose({ rx: -2.9, rz: .5 }); ref.update(lt, { seed: 2 }); if (lt > st2) { const k = L.ease((lt - st2) / 1.5); r.root.position.x = -1 + k * 2.5; r.root.rotation.y = PI / 2; r.update(lt, { walk: k < 1, mood: 'smug', seed: 1 }); r.pose({}); } });
  }, [{ k: 'pill', t0: .2, y: 400, text: '🏆 GANA RESTO' }], [{ t: .2, type: 'ding' }]);

  // 9. El padre de Billy le da la mano… y siente algo raro
  S('padre', T.padre, () => {
    const { st, s } = ring(); const p = inRing(put(papa(), 1, 0, -PI / 2, s)); const r = inRing(put(resto(), -1, 0, PI / 2, s)); const sn = T.siente - T.padre;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.2, 9], [0, 3.6, 0]], [sn, [.6, 4.4, 6.8], [0, 3.9, 0]], [4.3, [.5, 4.3, 6], [0, 3.9, 0]]], lt); p.update(lt, { mood: lt > sn ? 'side' : 'neutral', seed: 1 }); p.pose({ rx: -1.2 }); r.update(lt, { mood: lt > sn ? 'worried' : 'smug', seed: 2 }); r.pose({ lx: -1.2, lf: -.2 }); });
  }, [{ k: 'pill', t0: .3, y: 400, text: '👨 EL PAPÁ DE BILLY' }, { k: 'tag', t0: T.siente - T.padre, y: 250, text: '🤨 ALGO RARO…' }], [{ t: .3, type: 'pop' }, { t: T.siente - T.padre, type: 'tick' }]);

  // 10. Los guantes estaban demasiado delgados
  S('delgados', T.los, () => {
    const st = L.stage({ sky: '#111420', ground: '#1c2030', fog: false, hemi: 1.8, sun: 2 }); const s = st.scene; const g = L.group(0, 2.4, 0, s); const glove = L.ball(1.1, 1, L.mat('#c0392b', { roughness: .35 }), 0, 0, 0, g); L.box(1.1, .9, .9, '#c0392b', 0, -1, 0, g); L.cyl(.6, .6, .5, 12, '#ffffff', 0, -1.6, 0, g);
    return pack(st, lt => { L.camPath(st.cam, [[0, [2.5, 3, 5.5], [0, 2, 0]], [2.5, [-2, 2.8, 5], [0, 2, 0]]], lt); const k = Math.abs(Math.sin(lt * 3)); glove.scale.set(1 + k * .1, 1 - k * .35, 1 - k * .1); });
  }, [{ k: 'card', t0: .3, y: 1060, text: 'DELGADOS', sub: 'DEMASIADO 😳' }], [{ t: .3, type: 'swish' }]);

  // 11. Le grita a los jueces: ¡les falta el relleno!
  S('grita', T.empezo, () => {
    const st = L.stage({ sky: '#141826', ground: '#232838', fog: false, hemi: 1.8, sun: 2 }); const s = st.scene; const p = put(papa(), -1.4, 0, .5, s); const os = [0, 1].map(i => put(official(i), .8 + i * 1.6, -.8 + i * .5, -.5, s)); const ft = T.falta - T.empezo;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 9], [0, 3, 0]], [3.2, [-.6, 3.6, 7], [-.4, 3.2, 0]]], lt, lt > ft ? .05 : 0); p.update(lt, { mood: 'angry', talk: true, seed: 1 }); p.pose({ rx: -1.6 + Math.sin(lt * 8) * .3, rf: -.3 }); os.forEach((o, i) => o.update(lt, { mood: lt > ft ? 'shock' : 'neutral', seed: i + 2 })); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '📢 ¡A LOS JUECES!' }, { k: 'pill', t0: T.falta - T.empezo, y: 400, text: '❗ ¡SIN RELLENO!' }], [{ t: .2, type: 'swish' }, { t: T.falta - T.empezo, type: 'thud' }]);

  // 12. Los revisaron… y tenía razón
  S('revisan', T.revisaron, () => {
    const st = L.stage({ sky: '#141826', ground: '#232838', fog: false, hemi: 1.8, sun: 2 }); const s = st.scene; L.table(0, 0, 3, 1.6, s, '#5b3a26'); const o = put(official(0), 0, -1.4, 0, s); const gl = L.ball(.5, 1, '#c0392b', 0, 2.1, .2, s); const rt = T.razon - T.revisaron;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.2, 6.5], [0, 2.8, 0]], [2.2, [0, 4, 5.5], [0, 2.8, 0]]], lt); o.update(lt, { mood: lt > rt ? 'shock' : 'side', seed: 1 }); o.pose({ rx: -1, rf: -.6, lx: -1, lf: -.6 }); gl.scale.y = .6 + Math.abs(Math.sin(lt * 4)) * .1; });
  }, [{ k: 'stamp', t0: T.razon - T.revisaron, y: 1080, text: '¡VERDAD!', rot: -8 }], [{ t: .2, type: 'tick' }, { t: T.razon - T.revisaron, type: 'thud' }]);

  // 13. Le sacaron el relleno por unos huequitos
  S('huecos', T.alguien, () => {
    const st = L.stage({ sky: '#111420', ground: '#1c2030', fog: false, hemi: 1.8, sun: 2 }); const s = st.scene; const g = L.group(0, 2.6, 0, s); L.ball(1.1, 1, L.mat('#c0392b', { roughness: .35 }), 0, 0, 0, g); const holes = []; for (let i = 0; i < 4; i++) { const h = L.cyl(.08, .08, .05, 8, '#111', -.5 + i * .33, .2 - (i % 2) * .25, 1.08, g); h.rotation.x = PI / 2; holes.push(h); }
    const bits = []; L.seed(2); for (let i = 0; i < 18; i++) { const b = L.ball(.09, 0, '#f2ead8', 0, 0, 0, s); b.userData = { x: -.5 + (i % 4) * .33, t: i * .1, d: L.rnd() * .6 }; bits.push(b); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 5], [0, 2.4, 0]], [2.6, [.5, 2.8, 4.4], [0, 2.2, 0]]], lt); holes.forEach((h, i) => pop(h, lt, .2 + i * .1, .2)); bits.forEach(b => { const u = Math.max(0, lt - .5 - b.userData.t); b.visible = u > 0; b.position.set(b.userData.x + u * .3, 2.6 + .1 - u * u * 3, 1.2 + u * (.5 + b.userData.d)); }); });
  }, [{ k: 'pill', t0: .4, y: 1080, text: '🕳️ POR UNOS HUEQUITOS' }], [{ t: .2, type: 'pop' }, { t: .4, type: 'swish' }]);

  // 14. Para Billy era tarde: ojo dañado, nunca volvió a pelear
  S('tarde', T.para, () => {
    const st = L.stage({ sky: '#dfe8ee', ground: '#c9d3da', fog: false, hemi: 2.2, sun: 1.4 }); const s = st.scene; L.box(24, 10, .4, '#e9eef2', 0, 5, -4, s); const b = put(billy(), 0, 0, 0, s); b.gloves.forEach(g => g.visible = false); bruise(b, 1.2); const patch = L.box(.36, .3, .03, '#ffffff', .2, .6, .45, b.head); const nt = T.nunca2 - T.para;
    const gl = L.group(2.2, 3.6, -3.7, s); L.ball(.45, 1, '#c0392b', 0, 0, 0, gl); L.ball(.45, 1, '#c0392b', .8, 0, 0, gl); L.cyl(.02, .02, 1, 4, '#333', .4, .7, 0, gl);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 7], [0, 3.2, 0]], [nt, [0, 3.6, 5.5], [0, 3.4, 0]], [4.8, [.8, 3.8, 7.5], [.8, 3.4, -1]]], lt); b.update(lt, { mood: 'sad', seed: 2 }); pop(patch, lt, .8, .25); });
  }, [{ k: 'tag', t0: T.ojo - T.para, y: 250, text: '👁️ OJO DAÑADO' }, { k: 'card', t0: T.nunca2 - T.para, y: 1060, text: '🥊 NUNCA', sub: 'VOLVIÓ A PELEAR' }], [{ t: T.ojo - T.para, type: 'tick' }, { t: T.nunca2 - T.para, type: 'thud' }]);

  // 15. Resto y su entrenador, a la cárcel; expulsado de por vida
  S('carcel', T.restoY, () => {
    const st = L.stage({ sky: '#2b2f3a', ground: '#3a3f4a', fog: false, hemi: 1.8, sun: 1.6 }); const s = st.scene; L.box(14, 8, .4, '#555b66', 0, 4, -2.5, s); const r = put(L.person({ skin: '#c98b5e', shirt: '#ff8c1a', pants: '#ff8c1a', hairStyle: 'short', hair: '#1c140f', mustache: '#1c140f' }), -1, -.8, 0, s); const t = put(L.person({ skin: '#c98b5e', shirt: '#ff8c1a', pants: '#ff8c1a', hairStyle: 'bald', hair: '#333' }), 1.1, -.8, 0, s);
    const bars = L.bars(s, 6, 6); bars.position.z = .8; const et = T.expulsado - T.restoY;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 9], [0, 3, 0]], [4.6, [0, 3.4, 7.5], [0, 3, 0]]], lt); r.update(lt, { mood: 'sad', seed: 1 }); t.update(lt, { mood: 'worried', seed: 2 }); });
  }, [{ k: 'pill', t0: .3, y: 400, text: '⛓️ A LA CÁRCEL' }, { k: 'stamp', t0: T.expulsado - T.restoY, y: 1080, text: 'VETADO', rot: -8 }], [{ t: .3, type: 'thud' }, { t: T.expulsado - T.restoY, type: 'thud' }]);

  // 16. 25 años después, Resto confiesa
  S('confiesa', T.veinti, () => {
    const st = L.stage({ sky: '#1a1d28', ground: '#262a36', fog: false, hemi: 1.8, sun: 1.8 }); const s = st.scene; L.chair(0, 0, s, 0, '#3a3f4a'); const r = put(L.person({ skin: '#c98b5e', shirt: '#3a3f4a', pants: '#2b2f38', hairStyle: 'short', hair: '#7a7a7a', mustache: '#9a9a9a' }), 0, .2, 0, s);
    const cam = L.camera(s, 1.2); cam.position.set(2.4, 3, 2); cam.rotation.y = -2.2; const ct = T.confeso - T.veinti;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 8], [0, 3, 0]], [2.6, [-.5, 3.4, 6], [0, 3.2, 0]]], lt); r.update(lt, { mood: lt > ct ? 'sad' : 'worried', talk: lt > ct, seed: 1 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '⏩ 25 AÑOS DESPUÉS' }, { k: 'pill', t0: T.confeso - T.veinti, y: 400, text: '🎤 CONFESÓ TODO' }], [{ t: .1, type: 'whoosh' }, { t: T.confeso - T.veinti, type: 'pop' }]);

  // 17. Algo peor: vendas endurecidas con yeso
  S('yeso', T.yReveló, () => {
    const st = L.stage({ sky: '#111420', ground: '#1c2030', fog: false, hemi: 1.8, sun: 2 }); const s = st.scene; const hand = L.group(0, 2.2, 0, s); L.box(1, 1.1, .5, '#c98b5e', 0, 0, 0, hand); const wrap = L.box(1.06, 1.16, .56, L.mat('#ffffff', { roughness: .9 }), 0, 0, 0, hand);
    const bucket = L.group(2, 0, -.5, s); L.cyl(.7, .55, 1.2, 16, '#9aa3ad', 0, .6, 0, bucket); L.cyl(.65, .65, .05, 16, '#eeeeee', 0, 1.18, 0, bucket); L.plane(1, .4, L.textTex('YESO', { w: 300, h: 120, fg: '#333', bg: '#eeeeee' }), 0, .7, .66, bucket);
    const yt = T.yeso - T.yReveló;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.2, 7.5], [.9, 1.8, 0]], [4.6, [-.6, 3.2, 6.5], [.9, 1.8, 0]]], lt); wrap.scale.setScalar(Math.max(.001, L.ease(lt / 1.6))); wrap.material.color.set(lt > yt ? '#dcdcdc' : '#ffffff'); hand.rotation.y = Math.sin(lt) * .3; pop(bucket, lt, yt - .2, .3); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '😨 ALGO PEOR…' }, { k: 'card', t0: T.yeso - T.yReveló, y: 1060, text: '🧱 YESO', sub: 'EN LAS VENDAS' }], [{ t: .2, type: 'tick' }, { t: T.yeso - T.yReveló, type: 'thud' }]);

  // 18. Final: todo para ganar una pelea
  S('final', T.todo, () => {
    const { st, s } = ring(); const gl = L.group(4.7, 3.4, 4.7, s); L.ball(.4, 1, '#c0392b', -.3, 0, 0, gl); L.ball(.4, 1, '#c0392b', .3, 0, 0, gl);
    return pack(st, lt => { L.camPath(st.cam, [[0, [2, 4, 9], [4.4, 3.2, 4.4]], [1.5, [3, 3.8, 7.5], [4.6, 3.3, 4.6]]], lt); gl.rotation.z = Math.sin(lt * 2) * .15; });
  }, [{ k: 'tag', t0: .1, y: 250, text: '😔 TODO POR GANAR' }], [{ t: .1, type: 'tick' }]);

  return shots;
};
