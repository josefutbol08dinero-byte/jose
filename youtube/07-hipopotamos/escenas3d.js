// Short 07 — Los hipopótamos de Pablo Escobar (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const cast = {
    pablo: () => L.person({ skin: '#e3b48c', shirt: '#f2f2f2', pants: '#3a4a6b', hair: '#1c140f', hairStyle: 'short', mustache: '#1c140f', scale: 1.05 }),
    official: i => L.person({ skin: ['#efc39d', '#c98b5e', '#e3b48c'][i % 3], suit: ['#2c3e50', '#3b3b46', '#1e2945'][i % 3], tie: ['#f6c400', '#d63031', '#27ae60'][i % 3], pants: '#22252e', hair: ['#c9c9c9', '#2a1c14', '#111'][i % 3], hairStyle: i === 1 ? 'bald' : 'short' }),
    guest: i => L.person({ shirt: ['#f6c400', '#2f6fd6', '#d63031', '#27a37a', '#ef6aa0'][i % 5], skin: ['#f1c9a3', '#c98b5e', '#8d5a3b', '#e3b48c'][i % 4], hairStyle: ['short', 'long', 'bun', 'short'][i % 4], hair: ['#2a1c14', '#6b4226', '#111', '#a0522d'][i % 4], pants: '#2c3558' }),
  };
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });
  const hip = (s, x, z, ry = 0, sc = 1) => { const h = L.hippo(s, sc); h.position.set(x, 0, z); h.rotation.y = ry; return h; };

  // campo colombiano con río
  function field(o = {}) {
    const st = L.stage({ sky: o.sky || '#8fd0f5', ground: o.ground || '#79b85a', sunPos: [-10, 16, 12], shadowExtent: o.ext || 22, sun: o.sun || 2.6, hemi: o.hemi }); const s = st.scene;
    L.seed(o.seed || 7); if (!o.noClouds) L.clouds(s, 6, 22, 80, -50);
    if (o.river) { L.water(60, o.rw || 8, 0, o.rz || 0, s); for (let i = 0; i < 10; i++) L.reeds(-26 + i * 6 + L.rnd() * 2, (o.rz || 0) - (o.rw || 8) / 2 - .4, s, 5); }
    if (o.trees !== false) { for (let i = 0; i < 8; i++) L.palm(-24 + i * 7 + L.rnd() * 2, -16 - L.rnd() * 6, .9 + L.rnd() * .3, s); for (let i = 0; i < 5; i++) L.tree(-20 + i * 10, -24, 1.4, s, '#3f8f3a'); }
    return { st, s };
  }
  function gate(s, z = -4) {
    const g = L.group(0, 0, z, s);
    for (const k of [-1, 1]) { L.box(1.2, 6, 1.2, '#f2efe6', k * 4.2, 3, 0, g); L.box(1.5, .4, 1.5, '#d8d2c2', k * 4.2, 6.1, 0, g); }
    L.box(9.6, 1.4, .6, '#f2efe6', 0, 6.4, 0, g); L.plane(8.6, 1.1, L.textTex('HACIENDA NÁPOLES', { w: 1024, h: 140, fg: '#1d3a5f', bg: '#f2efe6' }), 0, 6.4, .31, g);
    const pl = L.plane3d(g, '#ffffff'); pl.scale.setScalar(.42); pl.position.set(0, 7.7, 0); pl.rotation.y = .3;
    L.box(30, 1.2, .3, '#e9e3d3', -19.5, .6, 0, g); L.box(30, 1.2, .3, '#e9e3d3', 19.5, .6, 0, g);
    return g;
  }
  function herd(s, n, o = {}) {
    L.seed(o.seed || 3); const hs = [];
    for (let i = 0; i < n; i++) { const h = hip(s, (L.rnd() - .5) * (o.w || 30), (o.z || 0) - L.rnd() * (o.d || 20), (L.rnd() - .5) * 2.4, (o.sc || 1) * (.7 + L.rnd() * .4)); h.userData.d = (o.t0 || 0) + i * (o.step || .03); h.userData.ph = L.rnd() * 6; hs.push(h); }
    return hs;
  }
  const popH = (hs, lt) => hs.forEach(h => { const k = (lt - h.userData.d) / .25; h.visible = k > 0; h.scale.setScalar(Math.max(.001, L.back(L.clamp(k)))); h.userData.update(lt + h.userData.ph, { open: Math.max(0, Math.sin(lt * 1.7 + h.userData.ph)) * .5 }); });

  const T = {
    hoy: at('Hoy son'), nadie: at('y nadie sabe'), principios: at('A principios'), hacienda: at('Hacienda Nápoles'), tenia: at('Tenía jirafas'), cebras: at('cebras'), elefantes: at('elefantes'), cuatro2: at('y cuatro hipopótamos'), macho: at('un macho'),
    murio: at('En 1993'), gobierno: at('y el gobierno'), pero: at('Pero los'), tonelada: at('una tonelada'), nadieSupo: at('y nadie supo'), asi: at('Así que'), paraiso: at('Y en Colombia'), rios: at('ríos tibios'), comida: at('comida todo'), ningun: at('ningún depredador'),
    crias: at('Empezaron a tener'), escaparon: at('y se escaparon'), magdalena: at('río Magdalena'), y2009: at('En 2009'), pepe: at('Pepe'), cazaron: at('Lo cazaron'), pais: at('y el país'), desde: at('Desde ese'), mientras: at('Mientras tanto'),
    y2022: at('En 2022'), calculo: at('unos ciento'), declaro: at('declaró especie'), hoy2: at('Hoy es'), todo: at('Y todo empezó'), solo: at('un solo hombre'),
  };
  const rel = (k, st) => T[k] - st;
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: Escobar + 4 hipopótamos frente a la hacienda
  S('gancho', 0, () => {
    const { st, s } = field({ trees: true }); gate(s, -6); const p = put(cast.pablo(), -.3, 2.2, .25, s);
    const hs = [[1.6, 1.2, -.5, 1.05], [3.6, -.6, -.3, .95], [5.4, 1.4, -.7, .9], [3.2, 3.2, -.2, .7]].map(([x, z, r, k], i) => { const h = hip(s, x, z, r, k); h.userData.d = .4 + i * .25; return h; });
    return pack(st, lt => { L.camPath(st.cam, [[0, [1, 4.6, 20], [1.6, 2.4, 0]], [2.7, [1.8, 4.2, 17], [1.8, 2.3, 0]]], lt); p.pose({ rx: lt > .4 ? -2.4 : 0, rz: .15 }); p.update(lt, { mood: 'smug', seed: 1 }); hs.forEach(h => { const k = L.clamp((lt - h.userData.d) / .3); h.visible = k > 0; h.scale.setScalar(Math.max(.001, L.back(k))); h.userData.update(lt, { open: Math.max(0, Math.sin(lt * 2 + h.userData.d * 3)) * .4 }); }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'PABLO ESCOBAR' }, { k: 'card', t0: .9, y: 540, text: '4 🦛', sub: 'HIPOPÓTAMOS' }], [{ t: .1, type: 'pop' }, { t: .4, type: 'pop' }, { t: .65, type: 'pop' }, { t: .9, type: 'ding' }]);

  // 2. HOY: +160
  S('hoy', T.hoy, () => {
    const { st, s } = field({ river: true, rw: 12, rz: -6, ext: 34 }); const hs = herd(s, 40, { w: 40, z: 4, d: 22, t0: .05, step: .025 });
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 14, 30], [0, 0, -4]], [1.7, [0, 11, 24], [0, 0, -4]]], lt); popH(hs, lt); });
  }, [{ k: 'tag', t0: .05, y: 250, text: 'HOY' }, { k: 'card', t0: .3, y: 540, text: '+160 🦛', sub: 'Y SIGUEN CRECIENDO' }], [{ t: .05, type: 'whoosh' }, { t: .3, type: 'ding' }]);

  // 3. nadie sabe cómo pararlos — manada de frente
  S('nadie', T.nadie, () => {
    const { st, s } = field({ trees: true }); const hs = [-3.5, 0, 3.5, -1.8, 1.8].map((x, i) => hip(s, x, i < 3 ? 0 : -3.5, 0, i < 3 ? 1.1 : 1));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 2.2, 12], [0, 1.8, 0]], [1.5, [0, 1.8, 9.5], [0, 1.8, 0]]], lt); hs.forEach((h, i) => { h.position.z = (i < 3 ? 0 : -3.5) + lt * .9; h.userData.update(lt + i, { walk: true, open: i === 1 ? Math.max(0, Math.sin(lt * 3)) * .8 : 0 }); }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '¿CÓMO PARARLOS?', style: 'background:#111' }], [{ t: .2, type: 'thud' }]);

  // 4. Hacienda Nápoles años 80
  S('hacienda', T.principios, () => {
    const { st, s } = field({ trees: true }); gate(s, -2); const p = put(cast.pablo(), 0, 3, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-6, 3, 18], [0, 5, -2]], [4.2, [3, 4.5, 15], [0, 4.8, -2]]], lt); p.update(lt, { mood: 'proud', seed: 2 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'AÑOS 80' }, { k: 'pill', t0: rel('hacienda', T.principios), y: 400, text: '🏛️ SU PROPIO ZOOLÓGICO' }], [{ t: .1, type: 'whoosh' }, { t: rel('hacienda', T.principios), type: 'pop' }]);

  // 5. Zoológico: jirafas, cebras, elefantes
  S('zoo', T.tenia, () => {
    const { st, s } = field({ trees: true });
    const g = L.giraffe(s, 1.1); g.position.set(-1.8, 0, -3.5); g.rotation.y = .4;
    const z = L.zebra(s, 1.1); z.position.set(.6, 0, 2.2); z.rotation.y = -.5;
    const e = L.elephant(s, 1); e.position.set(2.4, 0, -5); e.rotation.y = -.4;
    const an = [[g, .2], [z, rel('cebras', T.tenia)], [e, rel('elefantes', T.tenia)]];
    return pack(st, lt => { L.camPath(st.cam, [[0, [-2, 5, 19], [0, 2.8, -1]], [2.5, [2, 4.6, 17], [0, 2.7, -1]]], lt); an.forEach(([m, d]) => { const k = L.clamp((lt - d) / .3); m.visible = k > 0; m.scale.setScalar(Math.max(.001, L.back(k)) * 1.05); }); });
  }, [{ k: 'pill', t0: .2, y: 400, text: '🦒 JIRAFAS' }, { k: 'pill', t0: rel('cebras', T.tenia), y: 490, text: '🦓 CEBRAS' }, { k: 'pill', t0: rel('elefantes', T.tenia), y: 580, text: '🐘 ELEFANTES' }], [{ t: .2, type: 'pop' }, { t: rel('cebras', T.tenia), type: 'pop' }, { t: rel('elefantes', T.tenia), type: 'pop' }]);

  // 6. y cuatro hipopótamos de África: 1 macho + 3 hembras
  S('cuatro', T.cuatro2, () => {
    const { st, s } = field({ river: true, rw: 7, rz: -5 }); const hs = [[-3.6, 0, 1.25], [-1.1, .4, .95], [1.4, .2, .95], [3.8, 0, .95]].map(([x, z, k], i) => { const h = hip(s, x, z, -.15, k); h.userData.d = .1 + i * .22; return h; });
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 13], [0, 1.4, 0]], [3.2, [0, 3, 11], [0, 1.4, 0]]], lt); hs.forEach((h, i) => { const k = L.clamp((lt - h.userData.d) / .3); h.visible = k > 0; h.scale.setScalar(Math.max(.001, L.back(k))); h.userData.update(lt + i, { open: i === 0 && lt > 2 ? Math.max(0, Math.sin(lt * 2.5)) * .9 : 0 }); }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'TRAÍDOS DE ÁFRICA 🌍' }, { k: 'card', t0: rel('macho', T.cuatro2), y: 480, text: '1 ♂ + 3 ♀' }], [{ t: .1, type: 'pop' }, { t: .32, type: 'pop' }, { t: .54, type: 'pop' }, { t: .76, type: 'pop' }, { t: rel('macho', T.cuatro2), type: 'ding' }]);

  // 7. 1993: Escobar muere — la hacienda de noche
  S('1993', T.murio, () => {
    const { st, s } = field({ sky: '#1a2140', ground: '#2c4a32', sun: .7, hemi: .8, noClouds: true }); gate(s, -2);
    return pack(st, lt => L.camPath(st.cam, [[0, [0, 4, 20], [0, 5, -2]], [2.2, [0, 4.3, 16], [0, 5, -2]]], lt));
  }, [{ k: 'tag', t0: .1, y: 250, text: '1993', style: 'background:#111' }, { k: 'stamp', t0: rel('murio', T.murio) + 1.4, y: 1080, text: 'MUERE', rot: -8 }], [{ t: .1, type: 'whoosh' }, { t: 1.6, type: 'thud' }]);

  // 8. el gobierno se lleva a los animales
  S('gobierno', T.gobierno, () => {
    const { st, s } = field({ trees: true });
    const g = L.giraffe(s, 1); g.position.set(-4, 0, -1); const z = L.zebra(s, 1); z.position.set(-.5, 0, 1); const e = L.elephant(s, .9); e.position.set(3, 0, -1);
    const hs = [hip(s, -2.5, 4, .3, 1), hip(s, 1.6, 4.6, -.3, .9)]; const an = [g, z, e];
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5, 16], [0, 2, 0]], [2.5, [0, 5.4, 15], [0, 2, 0]]], lt); an.forEach((m, i) => { const k = L.clamp((lt - .8 - i * .35) / .35); m.scale.setScalar(Math.max(.001, 1 - L.ease(k))); m.position.y = L.ease(k) * 3; }); hs.forEach((h, i) => h.userData.update(lt + i, { look: Math.sin(lt * 2 + i) * .4 })); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'SE LOS LLEVAN' }], [{ t: .8, type: 'swish' }, { t: 1.15, type: 'swish' }, { t: 1.5, type: 'swish' }]);

  // 9. pero los hipopótamos pesaban +1 tonelada
  S('tonelada', T.pero, () => {
    const { st, s } = field({ trees: true }); const h = hip(s, 0, 0, .5, 1.5); const o = put(cast.official(0), -3.6, 1.2, .9, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-1, 3, 12], [0, 2, 0]], [2.4, [1, 2.6, 10], [0, 2, 0]]], lt); const k = rel('tonelada', T.pero); h.userData.update(lt, { open: lt > k ? Math.min(1, (lt - k) * 3) * .9 : 0 }); o.update(lt, { mood: lt > k ? 'shock' : 'worried', seed: 4 }); o.pose(lt > k ? { rx: -1.8, lx: -1.8 } : {}); });
  }, [{ k: 'card', t0: rel('tonelada', T.pero), y: 480, text: '1.000 KG', sub: 'O MÁS, CADA UNO', rot: -3 }], [{ t: rel('tonelada', T.pero), type: 'thud' }]);

  // 10. nadie supo qué hacer
  S('nadieSupo', T.nadieSupo, () => {
    const { st, s } = field({ trees: true }); const os = [0, 1, 2].map(i => put(cast.official(i), -2.6 + i * 2.6, 2, 0, s)); const h = hip(s, 0, -4, 0, 1.3);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.2, 10], [0, 2.4, 0]], [1.8, [0, 3, 8.5], [0, 2.4, 0]]], lt); os.forEach((o, i) => { o.pose({ rx: -2.6, rf: -1.6 }); o.update(lt, { mood: 'worried', seed: i, shake: true }); }); h.userData.update(lt, { open: Math.max(0, Math.sin(lt * 2)) * .4 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '¿Y AHORA QUÉ? 🤷' }], [{ t: .1, type: 'pop' }]);

  // 11. los dejaron ahí
  S('dejaron', T.asi, () => {
    const { st, s } = field({ trees: true }); gate(s, -8); const os = [0, 1].map(i => put(cast.official(i), -1 + i * 2, 4, PI, s)); const hs = [hip(s, -2.5, -1, .3, 1.1), hip(s, 1.5, -2, -.2, 1)];
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 16], [0, 2.5, -2]], [1.1, [0, 4.6, 17], [0, 2.6, -2]]], lt); os.forEach((o, i) => { o.root.position.z = 4 + lt * 2.4; o.update(lt, { walk: true, speed: 1.2, seed: i }); }); hs.forEach((h, i) => h.userData.update(lt + i, {})); });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'LOS DEJARON AHÍ' }], [{ t: .1, type: 'swish' }]);

  // 12. el paraíso
  S('paraiso', T.paraiso, () => {
    const { st, s } = field({ river: true, rw: 10, rz: 0 }); const hs = [hip(s, -2, .5, .4, 1.2), hip(s, 2.4, -1.2, -.5, 1)]; hs.forEach(h => h.position.y = -.9);
    const sun = L.ball(2.2, 1, L.mat('#ffd34d', { emissive: '#ffb300', emissiveIntensity: .8 }), 10, 14, -30, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-4, 4.5, 13], [0, 1, 0]], [5.6, [4, 3.6, 11], [0, 1, 0]]], lt); hs.forEach((h, i) => { h.position.y = -.9 + Math.sin(lt * 1.5 + i) * .08; h.userData.update(lt + i, { open: Math.max(0, Math.sin(lt * 1.2 + i * 2)) * .7 }); }); sun.rotation.y = lt * .3; });
  }, [{ k: 'tag', t0: .4, y: 250, text: 'EL PARAÍSO 🌴' }, { k: 'pill', t0: rel('rios', T.paraiso), y: 400, text: '🌡️ RÍOS TIBIOS' }, { k: 'pill', t0: rel('comida', T.paraiso), y: 490, text: '🌿 COMIDA TODO EL AÑO' }, { k: 'pill', t0: rel('ningun', T.paraiso), y: 580, text: '🚫 CERO DEPREDADORES' }], [{ t: .4, type: 'pop' }, { t: rel('rios', T.paraiso), type: 'pop' }, { t: rel('comida', T.paraiso), type: 'pop' }, { t: rel('ningun', T.paraiso), type: 'ding' }]);

  // 13. crías
  S('crias', T.crias, () => {
    const { st, s } = field({ trees: true }); const ad = [hip(s, -2.4, 0, .3, 1.2), hip(s, 2.4, -.5, -.3, 1.1)]; const kids = [[-.6, 2], [.8, 2.3], [3.9, 1.6], [-3.9, 1.8]].map(([x, z], i) => { const h = hip(s, x, z, (i - 1.5) * .3, .45); h.userData.d = .3 + i * .25; return h; });
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.5, 12], [0, 1.2, 0]], [1.2, [0, 3.2, 11], [0, 1.2, 0]]], lt); ad.forEach((h, i) => h.userData.update(lt + i, {})); kids.forEach((h, i) => { const k = L.clamp((lt - h.userData.d) / .25); h.visible = k > 0; h.scale.setScalar(Math.max(.001, L.back(k))); h.userData.update(lt * 1.6 + i, { open: Math.max(0, Math.sin(lt * 4 + i)) * .6 }); }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'CRÍAS 🍼' }], [{ t: .3, type: 'pop' }, { t: .55, type: 'pop' }, { t: .8, type: 'pop' }, { t: 1.05, type: 'pop' }]);

  // 14. escaparon al Magdalena
  S('escaparon', T.escaparon, () => {
    const { st, s } = field({ river: true, rw: 9, rz: -3 }); const hs = [0, 1, 2, 3, 4].map(i => hip(s, -6 - i * 3.2, 2.4 + (i % 2) * 1.4, PI / 2, .9 - (i % 3) * .08));
    return pack(st, lt => { L.camPath(st.cam, [[0, [-4, 4, 13], [-6, 1.4, 1]], [2, [2, 4.2, 13], [0, 1.4, 1]]], lt); hs.forEach((h, i) => { h.position.x = -6 - i * 3.2 + lt * 3.2; h.userData.update(lt + i * .3, { walk: true }); }); });
  }, [{ k: 'tag', t0: rel('magdalena', T.escaparon), y: 250, text: '🌊 RÍO MAGDALENA' }], [{ t: .1, type: 'whoosh' }, { t: rel('magdalena', T.escaparon), type: 'pop' }]);

  // 15. 2009: Pepe
  S('pepe', T.y2009, () => {
    const { st, s } = field({ trees: true, seed: 11 }); L.house(-9, -8, s); const h = hip(s, 0, 0, .6, 1.2);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 22], [0, 1.5, 0]], [4.3, [1.5, 3, 11], [0, 1.6, 0]]], lt); h.userData.update(lt, { walk: lt < 2.5, look: lt > 2.5 ? Math.sin(lt * 2) * .4 : 0 }); h.position.x = -3 + Math.min(lt, 2.5) * 1.2; });
  }, [{ k: 'tag', t0: .1, y: 250, text: '2009' }, { k: 'pill', t0: rel('pepe', T.y2009), y: 400, text: '🦛 PEPE' }], [{ t: .1, type: 'pop' }, { t: rel('pepe', T.y2009), type: 'ding' }]);

  // 16. lo cazaron
  S('cazaron', T.cazaron, () => {
    const { st, s } = field({ sky: '#5d6b80', ground: '#55744a', sun: 1.2, noClouds: true, seed: 11 }); L.house(-9, -8, s); const h = hip(s, 0, 0, .6, 1.2);
    return pack(st, lt => { L.camPath(st.cam, [[0, [1.5, 3, 11], [0, 1.6, 0]], [.6, [1.6, 3.2, 12], [0, 1.6, 0]]], lt); h.visible = lt < .25; });
  }, [{ k: 'stamp', t0: .25, y: 1080, text: 'CAZADO', rot: -8 }], [{ t: .25, type: 'crack' }], true);

  // 17. el país se indignó
  S('pais', T.pais, () => {
    const { st, s } = field({ trees: true }); const ps = []; for (let i = 0; i < 9; i++) ps.push(put(cast.guest(i), (i % 5 - 2) * 1.8 + (i > 4 ? .9 : 0), i > 4 ? -1.8 : 0, 0, s));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.2, 9], [0, 2.4, 0]], [2.1, [0, 3, 8], [0, 2.5, 0]]], lt); ps.forEach((p, i) => { p.pose({ rx: -2.6 + Math.sin(lt * 8 + i) * .3, lx: i % 2 ? -2.6 : 0 }); p.update(lt, { mood: 'angry', seed: i, talk: true }); }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇨🇴 INDIGNACIÓN' }], [{ t: .1, type: 'pop' }]);

  // 18. nadie se atrevió a tocarlos
  S('desde', T.desde, () => {
    const { st, s } = field({ trees: true }); const os = [0, 1, 2].map(i => put(cast.official(i), -2.4 + i * 2.4, 4.5, 0, s)); const h = hip(s, 0, -2, 0, 1.3);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-5, 3.8, 14], [0, 2, 0]], [2.2, [-3, 4, 15], [0, 2, 0]]], lt); os.forEach((o, i) => { o.root.rotation.y = PI; o.pose({ rx: -2.9, lx: -2.9 }); o.update(lt, { mood: 'worried', seed: i }); }); h.userData.update(lt, { open: Math.max(0, Math.sin(lt * 2)) * .6 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'NADIE LOS TOCÓ 🙅' }], [{ t: .1, type: 'pop' }]);

  // 19. siguieron multiplicándose
  S('mientras', T.mientras, () => {
    const { st, s } = field({ river: true, rw: 10, rz: -7, ext: 30 }); const hs = herd(s, 30, { w: 30, z: 6, d: 18, t0: .1, step: .06, seed: 5 });
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 8, 20], [0, 0, -2]], [2.1, [0, 12, 26], [0, 0, -3]]], lt); popH(hs, lt); });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'SE MULTIPLICAN 📈' }], [{ t: .1, type: 'pop' }, { t: .7, type: 'pop' }, { t: 1.3, type: 'pop' }]);

  // 20. 2022: 169 — especie invasora
  S('2022', T.y2022, () => {
    const { st, s } = field({ trees: true }); const os = [0, 1, 2].map(i => put(cast.official(i), -2.6 + i * 2.6, 0, 0, s)); const tb = L.table(0, 1.4, 7, 2.2, s, '#6b4128');
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 10], [0, 2.6, 0]], [5, [0, 3.1, 8.5], [0, 2.6, 0]]], lt); const k = rel('declaro', T.y2022); os.forEach((o, i) => { o.pose(i === 1 && lt > k ? { rx: -2.4 } : {}); o.update(lt, { mood: lt > k ? 'angry' : 'neutral', talk: i === 1, seed: i }); }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '2022' }, { k: 'card', t0: rel('calculo', T.y2022) + .3, y: 480, text: '169 🦛' }, { k: 'stamp', t0: rel('declaro', T.y2022) + .2, y: 1080, text: 'INVASORA', rot: -8 }], [{ t: .1, type: 'pop' }, { t: rel('calculo', T.y2022) + .3, type: 'ding' }, { t: rel('declaro', T.y2022) + .2, type: 'thud' }]);

  // 21. la manada más grande fuera de África
  S('hoy2', T.hoy2, () => {
    const { st, s } = field({ river: true, rw: 16, rz: -4, ext: 40 }); const hs = herd(s, 55, { w: 46, z: 8, d: 26, t0: 0, step: .015, seed: 9 }); hs.forEach(h => { if (h.position.z < 4 && h.position.z > -12) h.position.y = -.8; });
    return pack(st, lt => { L.camPath(st.cam, [[0, [-10, 20, 32], [0, 0, -4]], [2.7, [8, 18, 30], [0, 0, -4]]], lt); popH(hs, lt); });
  }, [{ k: 'card', t0: .4, y: 480, text: '#1 🌍', sub: 'MÁS GRANDE FUERA DE ÁFRICA' }], [{ t: .4, type: 'ding' }]);

  // 22. todo empezó con un solo hombre
  S('todo', T.todo, () => {
    const { st, s } = field({ sky: '#f2a65a', ground: '#7a9a4a', sun: 1.8, noClouds: true }); gate(s, -6); const p = put(cast.pablo(), 0, 1.5, 0, s); const hs = [[2.6, 0, -.4, 1], [-2.8, .3, .4, 1], [4.6, -1.5, -.4, .9], [-4.8, -1.2, .4, .9]].map(([x, z, r, k]) => hip(s, x, z, r, k));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 9], [0, 3, 0]], [3, [0, 4.5, 17], [0, 3, -1]]], lt); p.update(lt, { mood: 'smug', seed: 2 }); hs.forEach((h, i) => h.userData.update(lt + i, {})); });
  }, [{ k: 'pill', t0: rel('solo', T.todo), y: 680, text: 'UN SOLO HOMBRE' }], [{ t: rel('solo', T.todo), type: 'thud' }]);

  return shots;
};
