// Short 08 — El hombre que vendió la Torre Eiffel… dos veces (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const cast = {
    lustig: () => L.person({ skin: '#efc39d', suit: '#2b2b33', tie: '#b8331f', pants: '#22222a', hair: '#1c140f', hairStyle: 'short', mustache: '#1c140f' }),
    poisson: () => L.person({ skin: '#f1c9a3', suit: '#6b4a2b', tie: '#f6c400', pants: '#3a2a1c', hair: '#8a8a8a', hairStyle: 'bald', glasses: true, scale: 1.05 }),
    biz: i => L.person({ skin: ['#efc39d', '#e3b48c', '#f1c9a3', '#c98b5e', '#efc39d'][i % 5], suit: ['#3b4a5c', '#5c3b3b', '#3b5c45', '#4a4a4a', '#5c5a3b'][i % 5], tie: ['#d63031', '#2f6fd6', '#f6c400', '#27ae60', '#8e5bd1'][i % 5], pants: '#22252e', hair: ['#2a1c14', '#c9c9c9', '#6b4226', '#111', '#a0522d'][i % 5], hairStyle: i % 3 === 1 ? 'bald' : 'short' }),
    cop: i => L.person({ skin: ['#efc39d', '#c98b5e'][i % 2], shirt: '#1e2f5c', pants: '#1e2f5c', cap: '#1e2f5c', hairStyle: 'short', hair: '#2a1c14' }),
    capone: () => L.person({ skin: '#e3b48c', suit: '#e8e1d2', tie: '#111', pants: '#e8e1d2', hair: '#111', hairStyle: 'short', cap: '#3a3a3a', scale: 1.08 }),
  };
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });

  function paris(o = {}) {
    const st = L.stage({ sky: o.sky || '#a9d3f0', ground: o.ground || '#c8b98f', sunPos: [-10, 18, 14], shadowExtent: o.ext || 26, sun: o.sun || 2.4, hemi: o.hemi }); const s = st.scene;
    L.seed(o.seed || 4); if (!o.noClouds) L.clouds(s, 6, 26, 90, -60);
    const tw = L.eiffel(s, o.ts || 1); tw.position.set(o.tx || 0, 0, o.tz || -14);
    L.box(80, .05, 6, '#6a6f78', 0, .03, 4, s);
    for (let i = 0; i < 6; i++) { const hx = -26 + i * 10 + (i > 2 ? 4 : -4); if (Math.abs(hx - (o.tx || 0)) > 7) { const h = L.box(5, 5 + (i % 3) * 1.5, 5, ['#e8dcc0', '#efe6d2', '#dccfae'][i % 3], hx, (5 + (i % 3) * 1.5) / 2, -6 - (i % 2) * 3, s); L.box(5.3, 1.4, 5.3, '#5d6a7a', hx, 5 + (i % 3) * 1.5 + .7, -6 - (i % 2) * 3, s); } }
    for (let i = 0; i < 6; i++) L.tree(-24 + i * 9.5, 1.2, .9, s, '#5a9a45');
    return { st, s, tw };
  }
  function lobby(o = {}) {
    const st = L.stage({ sky: '#e9dcc0', ground: '#8a2b2b', fog: false, sunPos: [4, 16, 10], hemi: 2.2, shadowExtent: 14 }); const s = st.scene;
    L.box(40, 14, .4, '#efe0bd', 0, 7, -6, s); for (let i = -3; i <= 3; i++) L.box(.6, 14, .6, '#d9c38e', i * 4, 7, -5.6, s);
    L.plane(5.2, 1.1, L.textTex('HÔTEL DE CRILLON', { w: 1024, h: 220, fg: '#c9a227', bg: '#3a2a1c' }), 0, 6.8, -5.75, s);
    const ch = L.cyl(1.2, .3, .9, 8, L.mat('#f6d37a', { emissive: '#f6c400', emissiveIntensity: .5 }), 0, 9.5, -1, s);
    if (o.table !== false) L.table(0, 0, 6.5, 2.4, s, '#5a3420');
    return { st, s };
  }
  function office(o = {}) {
    const st = L.stage({ sky: o.sky || '#dfe5ea', ground: '#7a6a5a', fog: false, sunPos: [5, 15, 10], hemi: 2.2, shadowExtent: 12 }); const s = st.scene;
    L.box(30, 12, .4, o.wall || '#e7e2d6', 0, 6, -5, s);
    return { st, s };
  }
  const moneyPile = (s, x, z, n, t0, step = .06) => { const ms = []; for (let i = 0; i < n; i++) { const m = L.money(x + (i % 3 - 1) * 1.25, Math.floor(i / 3) * .36, z, s); m.userData.d = t0 + i * step; ms.push(m); } return ms; };
  const popM = (ms, lt) => ms.forEach(m => { const k = (lt - m.userData.d) / .15; m.visible = k > 0; m.scale.setScalar(Math.max(.001, L.back(L.clamp(k)))); });

  const T = {
    yComo: at('Y como le'), otra: at('otra vez'), paris: at('París, 1925'), victor: at('Victor Lustig'), periodico: at('el periódico'), fortuna: at('una fortuna'), idea: at('Y se le'), hace: at('Se hace pasar'), papeles: at('papeles falsos'),
    reune: at('Reúne a'), seis: at('seis empresarios'), hotel: at('hotel de lujo'), dice: at('les dice'), desarmar: at('va a desarmar'), hierro: at('el hierro'), uno: at('Uno de ellos'), andre: at('André Poisson'), escoge: at('lo escoge'), soborno: at('un soborno'),
    paga: at('Poisson paga'), desaparece: at('Y Lustig desaparece'), maleta: at('una maleta'), pero: at('Pero lo increíble'), poisson2: at('Poisson sintió'), nunca: at('nunca lo denunció'), asi: at('Así que Lustig'), segunda: at('por segunda vez'),
    esta: at('Esta vez'), policia: at('la policía'), escapo: at('Lustig escapó'), alla: at('Allá le'), imprimia: at('imprimía billetes'), capone: at('Y hasta engañó'), atraparon: at('Lo atraparon'), alcatraz: at('en Alcatraz'), record: at('Pero nadie'), dos: at('dos veces'),
  };
  const rel = (k, st) => T[k] - st;
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: este hombre vendió la Torre Eiffel
  S('gancho', 0, () => {
    const { st, s } = paris({ tz: -16 }); const p = put(cast.lustig(), 0, 2.5, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 11], [0, 3.2, 0]], [2, [0, 6, 24], [0, 8, -10]]], lt); p.pose({ rx: -2.6, rz: -.2 }); p.update(lt, { mood: 'smug', seed: 1 }); });
  }, [{ k: 'stamp', t0: 1.1, y: 1080, text: 'VENDIDA', rot: -8 }], [{ t: 1.1, type: 'thud' }]);

  // 2. y la vendió otra vez
  S('otraVez', T.yComo, () => {
    const { st, s } = paris({ tz: -16 }); const p = put(cast.lustig(), 0, 2.5, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [2.5, 3.5, 9], [0, 3, 0]], [2.5, [-2, 3.2, 8], [0, 3, 0]]], lt); p.pose({ rx: -2.7, lx: lt > rel('otra', T.yComo) ? -2.7 : 0 }); p.update(lt, { mood: lt > rel('otra', T.yComo) ? 'laugh' : 'smug', seed: 2 }); });
  }, [{ k: 'card', t0: rel('otra', T.yComo) - .2, y: 520, text: 'x2 🗼', sub: 'DOS VECES' }], [{ t: rel('otra', T.yComo) - .2, type: 'ding' }]);

  // 3. París 1925
  S('paris', T.paris, () => {
    const { st, s } = paris({ tz: -10, sky: '#e8c9a0', seed: 8 }); const cars = [L.car(-14, 3, '#2b2b33', s, PI / 2), L.car(10, 5, '#6b2b2b', s, -PI / 2)];
    return pack(st, lt => { L.camPath(st.cam, [[0, [-6, 2, 16], [0, 10, -10]], [1.8, [4, 3, 18], [0, 9, -10]]], lt); cars[0].position.x = -14 + lt * 6; cars[1].position.x = 10 - lt * 5; });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'PARÍS, 1925 🇫🇷' }], [{ t: .1, type: 'whoosh' }]);

  // 4. Victor Lustig lee el periódico
  S('periodico', T.victor, () => {
    const { st, s } = office({ wall: '#e9d9bd' }); const p = put(cast.lustig(), 0, 0, 0, s); L.chair(0, -.8, s);
    const np = L.newspaper(s, 'LE JOURNAL', 'LA TOUR|EIFFEL|EN RUINAS'); np.position.set(0, 2.0, 1.1);
    return pack(st, lt => { L.camPath(st.cam, [[0, [2.5, 3.6, 7], [0, 3, 0]], [5.3, [-.6, 3.4, 5.2], [0, 3.1, .5]]], lt); p.pose({ rx: -1.4, lx: -1.4, rf: -.6, lf: -.6 }); p.update(lt, { mood: lt > rel('fortuna', T.victor) ? 'smug' : 'neutral', seed: 3 }); np.position.y = 2.0 + Math.sin(lt * 1.3) * .03; np.visible = lt < rel('fortuna', T.victor) + .6; });
  }, [{ k: 'pill', t0: .3, y: 400, text: 'VICTOR LUSTIG' }, { k: 'card', t0: rel('fortuna', T.victor), y: 540, text: '💸 CARÍSIMO', sub: 'ARREGLAR LA TORRE' }], [{ t: .3, type: 'pop' }, { t: rel('fortuna', T.victor), type: 'ding' }]);

  // 5. se le ocurre una idea
  S('idea', T.idea, () => {
    const { st, s } = office({ wall: '#e9d9bd' }); const p = put(cast.lustig(), 0, 0, 0, s);
    const bulb = L.ball(.5, 1, L.mat('#ffe066', { emissive: '#ffd000', emissiveIntensity: 1.2 }), 0, 5.3, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 7], [0, 3.3, 0]], [1.5, [0, 3.6, 5.8], [0, 3.5, 0]]], lt); const k = L.clamp((lt - .5) / .3); bulb.scale.setScalar(Math.max(.001, L.back(k))); p.update(lt, { mood: lt > .5 ? 'happy' : 'neutral', seed: 4 }); });
  }, [{ k: 'tag', t0: .5, y: 250, text: 'UNA IDEA 💡' }], [{ t: .5, type: 'ding' }]);

  // 6. se hace pasar por funcionario
  S('disfraz', T.hace, () => {
    const { st, s } = office({ wall: '#dfe5ea' }); const p = put(cast.lustig(), -1, 0, .3, s);
    L.table(1.6, .6, 3, 1.6, s, '#6b4128'); const docs = [0, 1, 2].map(i => { const d = L.plane(1, 1.3, L.textTex('', { w: 256, h: 330, draw: g => { g.fillStyle = '#fbf6e6'; g.fillRect(0, 0, 256, 330); g.fillStyle = '#1d3a5f'; g.font = '900 34px Mont'; g.textAlign = 'center'; g.fillText('RÉPUBLIQUE', 128, 50); g.fillText('FRANÇAISE', 128, 88); g.fillStyle = '#bbb'; for (let k = 0; k < 6; k++) g.fillRect(30, 120 + k * 26, 196, 10); g.strokeStyle = '#c0392b'; g.lineWidth = 8; g.beginPath(); g.arc(180, 280, 34, 0, 7); g.stroke(); } }), 1 + i * .65, 1.72, .6 + i * .1, s); d.rotation.x = -PI / 2; d.rotation.z = (i - 1) * .15; d.userData.d = rel('papeles', T.hace) + i * .2; return d; });
    return pack(st, lt => { L.camPath(st.cam, [[0, [-1, 4.5, 9], [0, 2.6, 0]], [3.9, [.6, 4.6, 8], [.3, 2.4, .3]]], lt); p.update(lt, { mood: 'smug', seed: 5 }); docs.forEach(d => { const k = L.clamp((lt - d.userData.d) / .2); d.visible = k > 0; d.scale.setScalar(Math.max(.001, L.back(k))); }); });
  }, [{ k: 'pill', t0: .3, y: 400, text: '🎩 “FUNCIONARIO”' }, { k: 'stamp', t0: rel('papeles', T.hace) + .3, y: 1080, text: 'FALSO', rot: -10 }], [{ t: .3, type: 'pop' }, { t: rel('papeles', T.hace) + .3, type: 'thud' }]);

  // 7. reúne a 6 empresarios en un hotel de lujo
  S('hotel', T.reune, () => {
    const { st, s } = lobby(); const bz = [0, 1, 2, 3, 4, 5].map(i => put(cast.biz(i), (i < 3 ? -1 : 1) * 2.4, -.6 + (i % 3) * 1.4, (i < 3 ? 1 : -1) * PI / 2, s)); const p = put(cast.lustig(), 0, -2.2, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6.5, 13], [0, 2.4, 0]], [4.2, [0, 5.5, 11], [0, 2.6, 0]]], lt); bz.forEach((b, i) => { const k = L.clamp((lt - .2 - i * .12) / .25); b.root.scale.setScalar(Math.max(.001, L.back(k))); b.update(lt, { seed: i, look: Math.sin(lt + i) * .2 }); }); p.update(lt, { talk: lt > 2.6, seed: 6 }); });
  }, [{ k: 'card', t0: rel('seis', T.reune), y: 1050, text: '6 🎩', sub: 'EMPRESARIOS DE CHATARRA' }, { k: 'tag', t0: rel('hotel', T.reune), y: 250, text: 'HOTEL DE LUJO' }], [{ t: rel('seis', T.reune), type: 'pop' }, { t: rel('hotel', T.reune), type: 'ding' }]);

  // 8. "en secreto": el gobierno va a desarmar la torre
  S('secreto', T.dice, () => {
    const { st, s } = lobby(); const p = put(cast.lustig(), 0, -2.2, 0, s); const bz = [put(cast.biz(0), -2.2, 2.4, PI, s), put(cast.biz(1), 2.2, 2.4, PI, s)];
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 6.5], [0, 3.1, -2.2]], [3.3, [0, 3.4, 5], [0, 3.1, -2.2]]], lt); p.pose(lt < 1 ? { rx: -2.2, rf: -1.2 } : { rx: -1.2 }); p.update(lt, { talk: true, mood: lt < 1 ? 'smug' : 'neutral', seed: 7 }); bz.forEach((b, i) => b.update(lt, { seed: i })); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🤫 EN SECRETO', style: 'background:#111' }], [{ t: .1, type: 'swish' }]);

  // 9. desarmar la torre y vender el hierro
  S('desarmar', T.desarmar, () => {
    const { st, s } = paris({ tz: -6, noClouds: false }); const tw = s.children.find(c => c.isGroup && c.children.length > 20);
    const scraps = []; for (let i = 0; i < 14; i++) { const b = L.box(.4, .4, 3, '#7a5a43', (i % 7 - 3) * .9, .2 + Math.floor(i / 7) * .42, 4, s); b.rotation.y = (i % 3 - 1) * .3; b.userData.d = 1 + i * .06; scraps.push(b); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 8, 30], [0, 8, -6]], [1.6, [0, 5.5, 22], [0, 4, -2]]], lt); scraps.forEach(b => { const k = L.clamp((lt - b.userData.d) / .25); b.visible = k > 0; b.position.y = (b.userData.y0 ?? (b.userData.y0 = b.position.y)) + (1 - k) * 6; }); });
  }, [{ k: 'card', t0: rel('hierro', T.desarmar), y: 540, text: '🔩 7.000 T', sub: 'DE HIERRO EN VENTA' }], [{ t: rel('hierro', T.desarmar), type: 'ding' }, { t: 1, type: 'crack' }]);

  // 10. André Poisson quería ser importante
  S('poisson', T.uno, () => {
    const { st, s } = lobby(); const po = put(cast.poisson(), 0, 0, 0, s); const crown = L.group(0, 0, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-2.5, 3.6, 8], [0, 3, 0]], [3.2, [1.5, 3.4, 6.5], [0, 3.1, 0]]], lt); po.pose(lt > rel('andre', T.uno) + .8 ? { rx: -.5, lx: -.5, rz: .6, lz: -.6 } : {}); po.update(lt, { mood: lt > rel('andre', T.uno) + .8 ? 'proud' : 'neutral', seed: 8 }); });
  }, [{ k: 'pill', t0: rel('andre', T.uno), y: 400, text: 'ANDRÉ POISSON' }, { k: 'tag', t0: rel('andre', T.uno) + .8, y: 250, text: '👑 IMPORTANTE' }], [{ t: rel('andre', T.uno), type: 'pop' }, { t: rel('andre', T.uno) + .8, type: 'swish' }]);

  // 11. Lustig lo escoge y le pide soborno
  S('soborno', T.escoge, () => {
    const { st, s } = lobby({ table: false }); const p = put(cast.lustig(), -1.3, 0, .5, s); const po = put(cast.poisson(), 1.3, 0, -.5, s); const env = L.box(.9, .55, .08, '#e9d9a6', .1, 2.1, .4, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 10.5], [0, 2.8, 0]], [3.3, [.5, 3.4, 9], [0, 2.7, 0]]], lt); const k = L.clamp((lt - rel('soborno', T.escoge)) / .6); env.visible = k > 0; env.position.x = L.lerp(1, -.4, L.ease(k)); p.pose({ rx: lt > rel('soborno', T.escoge) - .3 ? -1.2 : 0 }); po.pose({ lx: -1.2 }); p.update(lt, { mood: 'smug', talk: true, seed: 9 }); po.update(lt, { mood: 'happy', seed: 10 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '✅ EL ELEGIDO' }, { k: 'stamp', t0: rel('soborno', T.escoge) + .3, y: 1080, text: 'SOBORNO', rot: -10 }], [{ t: .1, type: 'ding' }, { t: rel('soborno', T.escoge) + .3, type: 'thud' }]);

  // 12. Poisson paga todo
  S('paga', T.paga, () => {
    const { st, s } = lobby(); const po = put(cast.poisson(), 0, -2.3, 0, s); const ms = moneyPile(s, 0, .2, 12, .3, .07);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.8, 11], [0, 2.4, 0]], [1.5, [0, 4.5, 10], [0, 2.4, 0]]], lt); popM(ms, lt); po.update(lt, { mood: 'happy', seed: 11 }); });
  }, [{ k: 'tag', t0: .4, y: 250, text: '💰 PAGÓ TODO' }], [{ t: .3, type: 'pop' }, { t: .7, type: 'pop' }, { t: 1, type: 'ding' }]);

  // 13. Lustig desaparece con el dinero en una maleta
  S('maleta', T.desaparece, () => {
    const { st, s } = paris({ tz: -18, seed: 12 }); const p = put(cast.lustig(), 0, 3, -PI / 2, s); const sc = L.suitcase(p.root, '#6b4128'); sc.position.set(-.1, 0, .9); sc.scale.setScalar(.8);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-4, 4.2, 13], [-4, 2.6, 0]], [2.6, [2, 4.2, 13], [2, 2.6, 0]]], lt); p.root.position.x = -4 + lt * 2.4; p.update(lt, { walk: true, speed: 1.5, mood: 'laugh', seed: 12 }); });
  }, [{ k: 'tag', t0: rel('maleta', T.desaparece) - .2, y: 250, text: 'DESAPARECE 💨' }], [{ t: .2, type: 'whoosh' }]);

  // 14. lo increíble viene después
  S('pero', T.pero, () => {
    const st = L.stage({ sky: '#141826', ground: '#222838', fog: false, hemi: .9, sun: .5 }); const s = st.scene; const q = L.plane(4, 4, L.textTex('?', { w: 512, h: 512, fg: '#f6c400', size: 420 }), 0, 3, 0, s, { transparent: true, glow: true });
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 10], [0, 3, 0]], [1.8, [0, 3, 8], [0, 3, 0]]], lt); q.rotation.y = Math.sin(lt * 2) * .3; q.scale.setScalar(L.back(L.clamp(lt / .4))); });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'LO INCREÍBLE…', style: 'background:#111' }], [{ t: .1, type: 'whoosh' }]);

  // 15. Poisson sintió vergüenza y nunca lo denunció
  S('verguenza', T.poisson2, () => {
    const { st, s } = office({ wall: '#d8cfc2' }); const po = put(cast.poisson(), 0, 0, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 6.5], [0, 3.1, 0]], [2.9, [0, 3.3, 5.2], [0, 3.2, 0]]], lt); po.pose({ rx: -2.9, lx: -2.9, rf: -1.4, lf: -1.4 }); po.update(lt, { mood: 'sad', seed: 13 }); });
  }, [{ k: 'tag', t0: .4, y: 250, text: 'VERGÜENZA 😳' }, { k: 'stamp', t0: rel('nunca', T.poisson2) + .3, y: 1080, text: '🤐 CALLÓ', rot: -8 }], [{ t: .4, type: 'pop' }, { t: rel('nunca', T.poisson2) + .3, type: 'thud' }]);

  // 16. volvió a París y la vendió otra vez
  S('segunda', T.asi, () => {
    const { st, s } = paris({ tz: -14, seed: 15 }); const p = put(cast.lustig(), -6, 3, PI / 2, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-2, 3.4, 13], [0, 4, -4]], [3.5, [1, 3.6, 12], [0, 5, -6]]], lt); const k = L.clamp(lt / 1.8); p.root.position.x = -6 + L.ease(k) * 6; p.root.rotation.y = k < 1 ? PI / 2 : 0; p.update(lt, { walk: k < 1, mood: 'smug', seed: 14 }); p.pose(k >= 1 ? { rx: -2.6 } : {}); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'VOLVIÓ A PARÍS' }, { k: 'card', t0: rel('segunda', T.asi), y: 540, text: '2ª VEZ 🗼' }], [{ t: .2, type: 'swish' }, { t: rel('segunda', T.asi), type: 'ding' }]);

  // 17. el comprador fue a la policía, Lustig escapó a EE.UU.
  S('policia', T.esta, () => {
    const { st, s } = paris({ tz: -18, seed: 16, sky: '#93b6d6' }); const p = put(cast.lustig(), 2, 3, PI / 2, s); const cs = [put(cast.cop(0), -4.5, 3.6, PI / 2, s), put(cast.cop(1), -6, 2.4, PI / 2, s)];
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 15], [0, 2.6, 2]], [4.3, [4, 4, 15], [4, 2.6, 2]]], lt); const go = rel('escapo', T.esta); p.root.position.x = 2 + Math.max(0, lt - go) * 5; p.update(lt, { walk: lt > go, speed: 2, mood: 'shock', seed: 15 }); cs.forEach((c, i) => { c.root.position.x = (i ? -6 : -4.5) + lt * 2.4; c.update(lt, { walk: true, speed: 1.6, mood: 'angry', seed: 16 + i }); }); });
  }, [{ k: 'tag', t0: rel('policia', T.esta) - .3, y: 250, text: '🚨 POLICÍA' }, { k: 'pill', t0: rel('escapo', T.esta) + .5, y: 400, text: '✈️ A EE. UU.' }], [{ t: rel('policia', T.esta) - .3, type: 'pop' }, { t: rel('escapo', T.esta), type: 'whoosh' }]);

  // 18. la máquina que "imprimía billetes"
  S('maquina', T.alla, () => {
    const { st, s } = office({ wall: '#e2d6c4' }); L.table(0, .8, 4, 2, s, '#5a3420'); const m = L.machine(s); m.position.set(0, 1.62, .8); const bills = []; for (let i = 0; i < 6; i++) { const b = L.box(.9, .03, .45, '#5cae5a', 0, 2.3, 1.4, s); b.userData.d = rel('imprimia', T.alla) + i * .25; bills.push(b); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [2.5, 4, 6], [0, 2, .8]], [3.1, [-1.5, 3.6, 5], [0, 2, .8]]], lt); m.children.forEach((c, i) => { if (c.geometry && c.geometry.type === 'CylinderGeometry') c.rotation.x = lt * 4; }); bills.forEach((b, i) => { const k = (lt - b.userData.d) / .5; b.visible = k > 0; b.position.set(0, 2 + Math.min(k, 1) * .4 + Math.max(0, k - 1) * -.3, 1.3 + Math.min(k, 1) * 1.1); b.rotation.y = i * .4; }); });
  }, [{ k: 'tag', t0: .3, y: 250, text: '“MÁQUINA MÁGICA”' }, { k: 'card', t0: rel('imprimia', T.alla), y: 540, text: '💵 = 💵💵', sub: 'SEGÚN ÉL' }], [{ t: .3, type: 'pop' }, { t: rel('imprimia', T.alla), type: 'ding' }]);

  // 19. engañó a Al Capone
  S('capone', T.capone, () => {
    const { st, s } = office({ wall: '#3b2e2a' }); const c = put(cast.capone(), .9, 0, -.4, s); const p = put(cast.lustig(), -1.4, .4, .5, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 8], [0, 3, 0]], [1.7, [.5, 3.2, 6.5], [.3, 3, 0]]], lt); c.update(lt, { mood: 'angry', seed: 17 }); p.update(lt, { mood: 'smug', talk: true, seed: 18 }); });
  }, [{ k: 'pill', t0: rel('capone', T.capone) + .9, y: 400, text: '😎 AL CAPONE' }], [{ t: rel('capone', T.capone) + .9, type: 'thud' }]);

  // 20. lo atraparon: Alcatraz
  S('alcatraz', T.atraparon, () => {
    const { st, s } = office({ wall: '#8a8f96', sky: '#6b7178' }); const p = put(cast.lustig(), 0, -1, 0, s); const b = L.bars(s, 6, 6); b.position.z = .8;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.2, 7], [0, 3, 0]], [2.6, [0, 3.1, 5.6], [0, 3, 0]]], lt); b.position.y = L.lerp(6, 0, L.ease(L.clamp((lt - .3) / .4))); p.update(lt, { mood: 'sad', seed: 19 }); });
  }, [{ k: 'tag', t0: rel('alcatraz', T.atraparon), y: 250, text: '🔒 ALCATRAZ' }], [{ t: .7, type: 'thud' }, { t: rel('alcatraz', T.atraparon), type: 'pop' }]);

  // 21. récord: la vendió dos veces
  S('record', T.record, () => {
    const { st, s } = paris({ tz: -12, sky: '#f2a65a', sun: 1.8, noClouds: true }); const p = put(cast.lustig(), 0, 3, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 8], [0, 3, 0]], [4.3, [0, 5, 18], [0, 8, -8]]], lt); p.pose({ rx: -2.6, rz: -.2 }); p.update(lt, { mood: 'smug', seed: 20 }); });
  }, [{ k: 'tag', t0: .3, y: 250, text: '🏆 RÉCORD' }, { k: 'card', t0: rel('dos', T.record), y: 540, text: 'x2 🗼', sub: 'LA VENDIÓ DOS VECES' }], [{ t: .3, type: 'pop' }, { t: rel('dos', T.record), type: 'ding' }]);

  return shots;
};
