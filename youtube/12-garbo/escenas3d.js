// Short 12 — Garbo, el espía que engañó a Hitler (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const garbo = () => L.person({ skin: '#e3b48c', suit: '#3b3f47', shirt: '#3b3f47', pants: '#2b2f38', tie: '#8e2b2b', hairStyle: 'short', hair: '#1c140f', mustache: '#1c140f' });
  const brit = () => L.person({ skin: '#f1d2b0', suit: '#6b6a3a', shirt: '#6b6a3a', pants: '#4d4c2a', tie: '#2b3a2b', hairStyle: 'short', hair: '#b5835a', mustache: '#b5835a', cap: '#5a5930' });
  const ger = i => L.person({ skin: '#f1d2b0', suit: '#5f6a64', shirt: '#5f6a64', pants: '#4a524e', tie: '#2b2f2d', hairStyle: 'short', hair: ['#c9a66b', '#3a2a1c', '#6b4226'][i % 3], cap: '#4a524e' });
  const boss = () => L.person({ skin: '#f1d2b0', suit: '#7b7f6a', shirt: '#7b7f6a', pants: '#2b2f38', tie: '#2b2b2b', hairStyle: 'short', hair: '#1c140f', mustache: '#1c140f' });
  const soldier = i => L.person({ skin: ['#f1d2b0', '#e3b48c'][i % 2], shirt: '#5f6a64', pants: '#4a524e', cap: '#4a524e', hairStyle: 'short', hair: '#3a2a1c' });
  const ghost = i => { const P = L.person({ skin: '#9fc3ff', shirt: '#6f8fd0', pants: '#4f6fb0', hairStyle: ['short', 'long', 'bun'][i % 3], hair: '#3f5f9f' }); P.root.traverse(o => { if (o.material) { const m = (Array.isArray(o.material) ? o.material : [o.material]); m.forEach(q => { q.transparent = true; q.opacity = .55; }); } }); return P; };
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });
  const pop = (o, lt, t0, d = .3, k = 1) => o.scale.setScalar(Math.max(.001, k * L.back(L.clamp((lt - t0) / d))));

  function office(o = {}) {
    const st = L.stage({ sky: o.wall || '#5b4a3a', ground: o.floor || '#6b4a30', fog: false, hemi: o.hemi ?? 1.6, sun: o.sun ?? 1.6, sunPos: [3, 12, 8], shadowExtent: 10 }); const s = st.scene;
    L.box(24, 10, .4, o.wall || '#d9cbb0', 0, 5, -4, s); L.box(.4, 10, 14, o.wall || '#d9cbb0', -9, 5, 2, s);
    const lamp = new THREE.PointLight('#ffd9a0', o.lamp ?? 25, 12, 1.6); lamp.position.set(0, 6, 2); s.add(lamp);
    if (o.sign) L.plane(4, 1, L.textTex(o.sign, { w: 900, h: 220, fg: '#fff', bg: o.signBg || '#1d2b4a' }), 0, 6.8, -3.78, s);
    return { st, s };
  }
  const desk = (s, x = 0, z = 0) => { const g = L.group(x, 0, z, s); L.table(0, 0, 4, 2, g, '#5b3a26'); const tw = L.machine(g); tw.position.set(0, 1.62, .1); tw.scale.setScalar(.9); return g; };
  const paper = (s, txt, x, y, z, w = 1.2, h = 1.5) => L.plane(w, h, L.textTex('', { w: 300, h: 380, draw: g => { g.fillStyle = '#f6f0dc'; g.fillRect(0, 0, 300, 380); g.fillStyle = '#222'; g.font = '700 34px Mont'; g.textAlign = 'center'; txt.split('|').forEach((l, i) => g.fillText(l, 150, 60 + i * 42)); g.fillStyle = '#999'; for (let i = 0; i < 6; i++) g.fillRect(30, 200 + i * 26, i % 2 ? 180 : 240, 10); } }), x, y, z, s);
  const mapTex = (mark) => L.textTex('', { w: 900, h: 1100, draw: g => {
    g.fillStyle = '#4f86b8'; g.fillRect(0, 0, 900, 1100);
    g.fillStyle = '#8fbf5a'; g.beginPath(); g.moveTo(80, 0); g.lineTo(560, 0); g.lineTo(640, 220); g.lineTo(560, 420); g.lineTo(220, 470); g.lineTo(120, 380); g.lineTo(60, 200); g.closePath(); g.fill();
    g.beginPath(); g.moveTo(0, 820); g.lineTo(300, 700); g.lineTo(420, 780); g.lineTo(640, 640); g.lineTo(900, 560); g.lineTo(900, 1100); g.lineTo(0, 1100); g.closePath(); g.fill();
    g.fillStyle = '#1d2b4a'; g.font = '900 54px Mont'; g.textAlign = 'center'; g.fillText('INGLATERRA', 320, 240); g.fillText('FRANCIA', 520, 980);
    g.font = '800 40px Mont'; g.fillStyle = '#fff'; g.fillText('NORMANDÍA', 300, 820); g.fillText('CALAIS', 760, 540);
    if (mark) { g.strokeStyle = '#d63031'; g.lineWidth = 18; g.lineCap = 'round'; const [x0, y0, x1, y1] = mark === 'calais' ? [560, 330, 740, 560] : [330, 470, 310, 740]; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); g.beginPath(); const a = Math.atan2(y1 - y0, x1 - x0); g.moveTo(x1, y1); g.lineTo(x1 - 50 * Math.cos(a - .5), y1 - 50 * Math.sin(a - .5)); g.moveTo(x1, y1); g.lineTo(x1 - 50 * Math.cos(a + .5), y1 - 50 * Math.sin(a + .5)); g.stroke(); }
  } });
  const medal = (s, x, y, z, c, ribbon) => { const g = L.group(x, y, z, s); L.box(.7, .9, .05, ribbon, 0, .9, 0, g); const m = L.mat(c, { metalness: .4, roughness: .35 }); L.box(1, .32, .12, m, 0, 0, 0, g); L.box(.32, 1, .12, m, 0, 0, 0, g); L.box(.5, .5, .14, m, 0, 0, 0, g); return g; };

  const T = {
    yLos: at('Y los alemanes le'), seLlamaba: at('Se llamaba'), en: at('En plena'), seOfrecio: at('se ofreció como'), rech: at('Y lo rechazaron'), asi: at('Así que hizo'), alem: at('se ofreció a los alemanes'), aceptaron: at('lo aceptaron'), mandaron: at('Lo mandaron'),
    pero: at('Pero nunca'), lisboa: at('en Lisboa'), guias: at('guías de'), mapas: at('mapas y'), revistas: at('revistas'), losAl: at('Los alemanes le creían'), cuando: at('Cuando los'), clave: at('Garbo.', 1),
    desde: at('Desde Londres'), red: at('una red'), cada: at('Cada uno', 2), sueldo: at('y sueldo'), yEnt: at('Y entonces'), junio: at('Junio de'), diaD: at('El Día'), avisó: at('Garbo avisó'), distr: at('una distracción'),
    que: at('Que el ataque'), calais: at('en Calais', 1), hitler: at('Hitler le creyó'), miles: at('dejó miles'), nunca: at('que nunca llegó'), porEso: at('Por eso'), cruz: at('la Cruz'), yGran: at('Y Gran'), es: at('Es el único'), bandos: at('dos bandos'),
  };
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: Garbo en su escritorio y 27 espías fantasma alrededor
  S('gancho', 0, () => {
    const { st, s } = office({ wall: '#2b3550', lamp: 30 }); desk(s, 0, 0); const g = put(garbo(), 0, -1.6, 0, s); const gs = []; for (let i = 0; i < 12; i++) { const a = PI * (.08 + i * .077), r = 5 + (i % 2) * 1.6; gs.push(put(ghost(i), -Math.cos(a) * r, -Math.sin(a) * r * .55 + .5, 0, s)); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 7], [0, 2.8, 0]], [3.4, [0, 6, 14], [0, 2.6, -1]]], lt); g.update(lt, { mood: 'smug', seed: 1 }); g.pose({ rx: -1.2 + Math.sin(lt * 14) * .15, lx: -1.2 + Math.cos(lt * 14) * .15 }); gs.forEach((p, i) => { pop(p.root, lt, .4 + i * .1); p.root.rotation.y = Math.atan2(-p.root.position.x, -p.root.position.z + .5); }); });
  }, [{ k: 'card', t0: .4, y: 520, text: '27 ESPÍAS', sub: 'QUE NO EXISTÍAN' }], [{ t: .1, type: 'thud' }, { t: .4, type: 'pop' }, { t: 1.4, type: 'whoosh' }]);

  // 2. Los alemanes les pagaban sueldo
  S('sueldo', T.yLos, () => {
    const st = L.stage({ sky: '#1d2438', ground: '#1d2438', fog: false, hemi: 1.8 }); const s = st.scene; const gs = []; for (let i = 0; i < 5; i++) gs.push(put(ghost(i), (i - 2) * 2, 0, 0, s)); const ms = []; for (let i = 0; i < 5; i++) ms.push(L.money(0, 0, 0, s, .7));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 13], [0, 2.4, 0]], [2.6, [0, 3.2, 11.5], [0, 2.4, 0]]], lt); gs.forEach((p, i) => p.update(lt, { mood: 'happy', seed: i })); ms.forEach((m, i) => { const u = L.clamp((lt - .3 - i * .2) / .5); m.position.set((i - 2) * 2, 7 - u * 4.8, .6); m.rotation.y = lt * 3; m.visible = u > 0; }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '💰 CON SUELDO' }], [{ t: .3, type: 'ding' }, { t: .9, type: 'ding' }]);

  // 3. Juan Pujol, español que odiaba a los nazis
  S('pujol', T.seLlamaba, () => {
    const st = L.stage({ sky: '#f2c98a', ground: '#c9b38f', sunPos: [-8, 14, 10], shadowExtent: 16 }); const s = st.scene; L.house(-6, -6, s, '#f0dcc0', '#b5532d'); L.house(6, -7, s, '#e8d0a8', '#a0432a'); L.palm(-10, -1, 1, s); L.palm(10, -2, 1, s); const g = put(garbo(), 0, 0, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 16], [0, 2.6, -1]], [3.2, [0, 3.8, 8.5], [0, 2.8, 0]]], lt); g.update(lt, { mood: lt > 1.8 ? 'angry' : 'neutral', seed: 2 }); });
  }, [{ k: 'pill', t0: .3, y: 400, text: '🇪🇸 JUAN PUJOL' }, { k: 'tag', t0: 1.8, y: 250, text: '🚫 ODIABA A LOS NAZIS', style: 'font-size:54px' }], [{ t: .3, type: 'pop' }, { t: 1.8, type: 'swish' }]);

  // 4. Se ofrece a los británicos… y lo rechazan
  S('britanicos', T.en, () => {
    const { st, s } = office({ sign: 'LONDRES · OFICINA', signBg: '#1d2b4a' }); L.table(0, 0, 4, 2, s, '#5b3a26'); const b = put(brit(), 0, -1.8, 0, s); const g = put(garbo(), 0, 2.4, PI, s);
    const rt = T.rech - T.en;
    return pack(st, lt => { L.camPath(st.cam, [[0, [3, 4, 9], [0, 2.6, 0]], [rt, [2, 3.8, 7.5], [0, 2.8, -1]], [5.3, [1, 3.6, 6.5], [0, 3, -1.8]]], lt); b.update(lt, { mood: lt > rt ? 'angry' : 'neutral', seed: 1, shake: lt > rt && lt < rt + 1.2 }); g.update(lt, { mood: 'happy', seed: 2, talk: lt > T.seOfrecio - T.en && lt < rt }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '⚔️ 2ª GUERRA MUNDIAL' }, { k: 'pill', t0: T.seOfrecio - T.en, y: 400, text: '🇬🇧 A LOS BRITÁNICOS' }, { k: 'stamp', t0: T.rech - T.en + .3, y: 1080, text: 'NO', rot: -10 }], [{ t: .2, type: 'whoosh' }, { t: T.seOfrecio - T.en, type: 'pop' }, { t: T.rech - T.en + .3, type: 'thud' }]);

  // 5. Se ofrece a los alemanes… y sí lo aceptan
  S('alemanes', T.asi, () => {
    const { st, s } = office({ wall: '#8a8f86', sign: 'ABWEHR · MADRID', signBg: '#2b2f2d' }); L.table(0, 0, 4, 2, s, '#3a2a1c'); const o1 = put(ger(0), -1, -1.8, .2, s); const o2 = put(ger(1), 1.2, -1.8, -.2, s); const g = put(garbo(), 0, 2.4, PI, s);
    const ac = T.aceptaron - T.asi;
    return pack(st, lt => { L.camPath(st.cam, [[0, [-3, 4, 9], [0, 2.6, 0]], [ac, [-2, 3.8, 7.5], [0, 2.8, -1]], [4.4, [-1, 3.6, 6.6], [0, 3, -1.8]]], lt); [o1, o2].forEach((o, i) => { o.update(lt, { mood: lt > ac ? 'happy' : 'neutral', seed: i, nod: lt > ac && lt < ac + 1 }); }); g.update(lt, { mood: 'smug', seed: 3 }); });
  }, [{ k: 'pill', t0: T.alem - T.asi, y: 400, text: '🎭 A LOS ALEMANES' }, { k: 'stamp', t0: T.aceptaron - T.asi, y: 1080, text: '✅ SÍ', rot: -8 }], [{ t: T.alem - T.asi, type: 'pop' }, { t: T.aceptaron - T.asi, type: 'ding' }]);

  // 6. Lo mandaron a espiar Inglaterra
  S('mision', T.mandaron, () => {
    const st = L.stage({ sky: '#2c3e50', ground: '#2c3e50', fog: false, hemi: 2 }); const s = st.scene; const m = L.plane(4, 4.9, mapTex(), 0, 3, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 11], [0, 3, 0]], [1.5, [0, 3.8, 7], [0, 3.8, 0]]], lt); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🎯 A INGLATERRA' }], [{ t: .1, type: 'whoosh' }]);

  // 7. Nunca fue: en Lisboa inventaba informes con guías, mapas y revistas
  S('lisboa', T.pero, () => {
    const { st, s } = office({ wall: '#e8d8b8', sign: 'LISBOA', signBg: '#1f6f4f' }); desk(s, 0, 0); const g = put(garbo(), 0, -1.6, 0, s); const items = [paper(s, 'GUÍA DE|TURISMO|INGLATERRA', -1.4, 1.72, .4, 1, 1.25), paper(s, 'MAPA', 1.4, 1.72, .4, 1, 1.25), paper(s, 'REVISTA', 1.4, 1.74, -.3, 1, 1.25)]; items.forEach(p => p.rotation.x = -PI / 2);
    const ts = [T.guias, T.mapas, T.revistas].map(t => t - T.pero);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.6, 8], [0, 2.6, 0]], [5.2, [0, 5.4, 4.6], [0, 1.6, 0]]], lt); g.update(lt, { mood: 'smug', seed: 1 }); g.pose({ rx: -1.2 + Math.sin(lt * 14) * .15, lx: -1.2 + Math.cos(lt * 14) * .15 }); items.forEach((p, i) => pop(p, lt, ts[i])); });
  }, [{ k: 'stamp', t0: .2, y: 330, text: 'NUNCA FUE', rot: -8, t1: T.lisboa - T.pero }, { k: 'tag', t0: T.lisboa - T.pero, y: 250, text: '📍 LISBOA' }, { k: 'pill', t0: T.guias - T.pero, y: 400, text: '📖 GUÍAS DE TURISMO' }], [{ t: .2, type: 'thud' }, { t: T.lisboa - T.pero, type: 'whoosh' }, { t: T.guias - T.pero, type: 'pop' }, { t: T.mapas - T.pero, type: 'pop' }, { t: T.revistas - T.pero, type: 'pop' }]);

  // 8. Los alemanes le creían todo
  S('creian', T.losAl, () => {
    const { st, s } = office({ wall: '#8a8f86', sign: 'BERLÍN', signBg: '#2b2f2d' }); L.table(0, 0, 4, 2, s, '#3a2a1c'); const os = [ger(0), ger(1), ger(2)].map((p, i) => put(p, -1.6 + i * 1.6, -1.6, 0, s)); const pp = paper(s, 'INFORME|DE ARABEL', 0, 1.75, .2, 1.2, 1.5); pp.rotation.x = -PI / 2.4;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 8], [0, 2.8, -.5]], [1.4, [0, 3.8, 7.2], [0, 2.8, -.5]]], lt); os.forEach((o, i) => o.update(lt, { mood: 'laugh', laugh: true, seed: i })); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '😂 LE CREÍAN TODO' }], [{ t: .1, type: 'pop' }]);

  // 9. Los británicos por fin lo contratan: nombre en clave GARBO
  S('garbo', T.cuando, () => {
    const { st, s } = office({ sign: 'MI5 · LONDRES', signBg: '#1d2b4a' }); const b = put(brit(), -1.3, 0, .4, s); const g = put(garbo(), 1.3, 0, -.4, s);
    const ct = T.clave - T.cuando;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.8, 10], [0, 2.8, 0]], [5.8, [0, 3.4, 8], [0, 3, 0]]], lt); const sh = lt > 2.5 && lt < 3.6 ? Math.sin(lt * 10) * .12 : 0; b.pose(lt > 2.5 ? { rx: -1.3 + sh } : {}); g.pose(lt > 2.5 ? { rx: -1.3 - sh } : {}); b.update(lt, { mood: lt > 1.4 ? 'happy' : 'shock', seed: 1 }); g.update(lt, { mood: 'smug', seed: 2 }); });
  }, [{ k: 'pill', t0: .5, y: 400, text: '🇬🇧 LO CONTRATAN' }, { k: 'card', t0: T.clave - T.cuando, y: 520, text: 'GARBO', sub: 'NOMBRE EN CLAVE' }], [{ t: .5, type: 'pop' }, { t: T.clave - T.cuando, type: 'ding' }]);

  // 10. Desde Londres, una red de 27 agentes falsos
  S('red', T.desde, () => {
    const st = L.stage({ sky: '#1d2438', ground: '#2a3048', fog: false, hemi: 1.8, sunPos: [3, 14, 8], shadowExtent: 14 }); const s = st.scene; const g = put(garbo(), 0, 3, 0, s); const gs = []; for (let i = 0; i < 27; i++) gs.push(put(ghost(i), (i % 9 - 4) * 1.4, -1 - Math.floor(i / 9) * 2, 0, s));
    const rt = T.red - T.desde;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 9], [0, 2.8, 2]], [rt + 1, [0, 8, 15], [0, 2, -2]], [3.5, [0, 9, 16], [0, 2, -2.5]]], lt); g.update(lt, { mood: 'smug', seed: 1 }); gs.forEach((p, i) => pop(p.root, lt, rt + i * .05, .25)); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇬🇧 LONDRES' }, { k: 'card', t0: T.red - T.desde + 1, y: 520, text: '27 FALSOS' }], [{ t: .1, type: 'whoosh' }, { t: T.red - T.desde + 1, type: 'ding' }]);

  // 11. Cada uno con nombre, historia y sueldo de Hitler
  S('cadauno', T.cada, () => {
    const st = L.stage({ sky: '#f1ead8', ground: '#f1ead8', fog: false, hemi: 2.4 }); const s = st.scene; const cards = []; const names = ['AGENTE 1|MARINERO', 'AGENTE 2|PILOTO', 'AGENTE 3|SOLDADO']; names.forEach((n, i) => { const p = paper(s, n, (i - 1) * 1.9, 3, 0, 1.6, 2); cards.push(p); }); const m = L.money(0, 0, 0, s, 1);
    const sl = T.sueldo - T.cada;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 9], [0, 3, 0]], [3.2, [0, 3, 7.5], [0, 3, 0]]], lt); cards.forEach((c, i) => { pop(c, lt, i * .4); c.rotation.z = Math.sin(lt + i) * .05; }); m.visible = lt > sl; m.position.set(0, 1.2, 1); m.rotation.y = lt * 2; pop(m, lt, sl); });
  }, [{ k: 'pill', t0: T.sueldo - T.cada, y: 1080, text: '💵 LO PAGABA HITLER' }], [{ t: 0, type: 'pop' }, { t: .4, type: 'pop' }, { t: .8, type: 'pop' }, { t: T.sueldo - T.cada, type: 'ding' }]);

  // 12. Y entonces llegó su gran jugada
  S('jugada', T.yEnt, () => {
    const { st, s } = office({ wall: '#2b3550', lamp: 40 }); desk(s, 0, 0); const g = put(garbo(), 0, -1.6, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.2, 9], [0, 3.4, -1.6]], [2.2, [0, 4.4, 3.4], [0, 4.4, -1.6]]], lt); g.update(lt, { mood: 'smug', seed: 4 }); });
  }, [{ k: 'tag', t0: T.yEnt - T.yEnt + .6, y: 250, text: '♟️ SU GRAN JUGADA' }], [{ t: .6, type: 'whoosh' }]);

  // 13. Junio 1944: el Día D
  S('diaD', T.junio, () => {
    const st = L.stage({ sky: '#7c8a99', ground: '#3f6f8f', sunPos: [-8, 12, 10], shadowExtent: 30, hemi: 1.6, sun: 1.6 }); const s = st.scene; const ships = []; L.seed(12); for (let i = 0; i < 14; i++) { const g = L.group((L.rnd() - .5) * 30, 0, -L.rnd() * 30, s); L.box(1.4, .8, 4, '#4a525a', 0, .4, 0, g); L.box(.8, .9, 1, '#5a626a', 0, 1.2, -.6, g); ships.push(g); } L.clouds(s, 5, 14);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 14], [0, 1, -10]], [3.7, [0, 3, 10], [0, 1, -10]]], lt); ships.forEach((g, i) => { g.position.z += .02; g.rotation.z = Math.sin(lt * 2 + i) * .03; }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: 'JUNIO · 1944' }, { k: 'card', t0: T.diaD - T.junio, y: 520, text: 'DÍA D' }], [{ t: .1, type: 'tick' }, { t: T.diaD - T.junio, type: 'thud' }]);

  // 14. Normandía es "solo una distracción" — el ataque real, en Calais
  S('mapa', T.avisó, () => {
    const st = L.stage({ sky: '#2c3e50', ground: '#2c3e50', fog: false, hemi: 2 }); const s = st.scene; const m1 = L.plane(4, 4.9, mapTex('normandia'), 0, 3, 0, s); const m2 = L.plane(4, 4.9, mapTex('calais'), 0, 3, .01, s); m2.visible = false;
    const qt = T.que - T.avisó;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 11], [0, 3, 0]], [6, [0, 3, 9.5], [0, 3, 0]]], lt); m2.visible = lt > qt; m1.visible = !m2.visible; });
  }, [{ k: 'stamp', t0: T.distr - T.avisó, y: 1080, text: 'DISTRACCIÓN', rot: -8, t1: T.que - T.avisó - .1 }, { k: 'stamp', t0: T.calais - T.avisó, y: 330, text: '¡CALAIS!', rot: 8 }], [{ t: T.distr - T.avisó, type: 'thud' }, { t: T.calais - T.avisó, type: 'thud' }]);

  // 15. Hitler le creyó: soldados esperando en Calais
  S('calais', T.hitler, () => {
    const st = L.stage({ sky: '#9fb4c7', ground: '#d6c79f', sunPos: [-8, 12, 10], shadowExtent: 20 }); const s = st.scene; L.box(80, .1, 40, '#3f6f8f', 0, .02, -26, s); const h = put(boss(), 0, 4, 0, s); const ss = []; for (let i = 0; i < 12; i++) ss.push(put(soldier(i), (i % 6 - 2.5) * 1.6, -2 - Math.floor(i / 6) * 1.8, PI, s));
    const mt = T.miles - T.hitler;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.8, 13], [0, 3, 4]], [mt, [0, 3.6, 12], [0, 3, 4]], [mt + .01, [0, 5, -16], [0, 2.4, -2]], [4.4, [0, 4.4, -14], [0, 2.4, -2]]], lt); h.root.visible = lt < mt + .01; h.update(lt, { mood: 'smug', seed: 1, nod: true }); ss.forEach((p, i) => { p.update(lt, { mood: 'side', seed: i, look: Math.sin(lt + i) * .3 }); }); });
  }, [{ k: 'pill', t0: .2, y: 400, text: '👂 HITLER LE CREYÓ', t1: T.miles - T.hitler }, { k: 'tag', t0: T.miles - T.hitler, y: 250, text: '⏳ EN CALAIS' }, { k: 'stamp', t0: T.nunca - T.hitler, y: 1080, text: 'NADIE', rot: -8 }], [{ t: .2, type: 'pop' }, { t: T.miles - T.hitler, type: 'whoosh' }, { t: T.nunca - T.hitler, type: 'thud' }]);

  // 16. Condecorado por Alemania… y por Gran Bretaña
  S('medallas', T.porEso, () => {
    const st = L.stage({ sky: '#4a5f86', ground: '#4a5f86', fog: false, hemi: 2, sun: 2 }); const s = st.scene; const m1 = medal(s, -1.3, 3, 0, '#2b2b2b', '#c0392b'); const m2 = medal(s, 1.3, 3, 0, '#d4af37', '#8e44ad');
    const gt = T.yGran - T.porEso;
    return pack(st, lt => { L.camPath(st.cam, [[0, [-1.3, 3.2, 5], [-1.3, 3.2, 0]], [gt, [-1, 3.2, 5.5], [-1.1, 3.2, 0]], [gt + .4, [0, 3.2, 8], [0, 3.2, 0]], [4.4, [0, 3.2, 7.5], [0, 3.2, 0]]], lt); m1.rotation.y = Math.sin(lt * 1.5) * .4; m2.rotation.y = Math.sin(lt * 1.5 + 1) * .4; pop(m1, lt, 0); pop(m2, lt, gt); });
  }, [{ k: 'pill', t0: T.cruz - T.porEso, y: 400, text: '🇩🇪 CRUZ DE HIERRO' }, { k: 'pill', t0: T.yGran - T.porEso, y: 490, text: '🇬🇧 ORDEN BRITÁNICA' }], [{ t: T.cruz - T.porEso, type: 'ding' }, { t: T.yGran - T.porEso, type: 'ding' }]);

  // 17. El único condecorado por los dos bandos
  S('final', T.es, () => {
    const { st, s } = office({ wall: '#2b3550', lamp: 35 }); const g = put(garbo(), 0, 0, 0, s); medal(g.body, -.3, 2.2, .36, '#2b2b2b', '#c0392b').scale.setScalar(.25); medal(g.body, .3, 2.2, .36, '#d4af37', '#8e44ad').scale.setScalar(.25);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.2, 6], [0, 3, 0]], [3, [0, 3.6, 9], [0, 2.8, 0]]], lt); g.update(lt, { mood: 'smug', seed: 2 }); });
  }, [{ k: 'card', t0: T.bandos - T.es, y: 520, text: '2 BANDOS', sub: 'LO CONDECORARON' }], [{ t: T.bandos - T.es, type: 'ding' }]);

  return shots;
};
