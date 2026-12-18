// Short 16 — Nintendo empezó vendiendo cartas en 1889 (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const RED = '#e60012';
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });
  const pop = (o, lt, t0, d = .3, k = 1) => o.scale.setScalar(Math.max(.001, k * L.back(L.clamp((lt - t0) / d))));
  const sign = (p, txt, x, y, z, w = 4, h = 1.4, bg = RED, fg = '#fff') => L.plane(w, h, L.textTex(txt, { w: Math.round(w * 180), h: Math.round(h * 180), fg, bg }), x, y, z, p);
  // carta hanafuda genérica (flor/luna pintada)
  const cardTex = k => L.textTex('', { w: 200, h: 320, draw: g => { g.fillStyle = '#fbf3e0'; g.fillRect(0, 0, 200, 320); g.strokeStyle = '#1a1a1a'; g.lineWidth = 10; g.strokeRect(5, 5, 190, 310); const bg = ['#d32f2f', '#1d4e89', '#2e7d4f', '#6a1b9a'][k % 4]; g.fillStyle = bg; g.fillRect(16, 200, 168, 104); if (k % 2) { g.fillStyle = '#f6c400'; g.beginPath(); g.arc(100, 110, 50, 0, 7); g.fill(); } else { g.fillStyle = '#e91e63'; for (let i = 0; i < 5; i++) { g.beginPath(); g.arc(100 + Math.cos(i * 1.26) * 30, 110 + Math.sin(i * 1.26) * 30, 22, 0, 7); g.fill(); } g.fillStyle = '#f6c400'; g.beginPath(); g.arc(100, 110, 14, 0, 7); g.fill(); } } });
  const TEX = [0, 1, 2, 3].map(cardTex);
  const card = (p, k = 0, s = 1) => { const g = L.group(0, 0, 0, p); L.box(1 * s, 1.6 * s, .03 * s, '#1a1a1a', 0, 0, 0, g); L.plane(.98 * s, 1.58 * s, TEX[k % 4], 0, 0, .02 * s, g); return g; };
  const disneyCard = (p, s = 1) => { const g = L.group(0, 0, 0, p); L.box(1 * s, 1.6 * s, .03 * s, '#1a1a1a', 0, 0, 0, g); L.plane(.98 * s, 1.58 * s, L.textTex('DISNEY', { w: 200, h: 320, fg: '#1d4e89', bg: '#ffffff', size: 44 }), 0, 0, .02 * s, g); return g; };
  const fusa = () => L.person({ skin: '#efd2a8', shirt: '#3a2a1c', pants: '#3a2a1c', hairStyle: 'short', hair: '#2a2a2a', mustache: '#2a2a2a' });
  const nieto = () => L.person({ skin: '#efd2a8', suit: '#2c3e50', shirt: '#ffffff', pants: '#2c3e50', tie: RED, hairStyle: 'short', hair: '#1c140f', glasses: true });
  const worker = () => L.person({ skin: '#efd2a8', shirt: '#4f7fb8', pants: '#2c4a7a', hairStyle: 'short', hair: '#1c140f' });
  const crowd = i => L.person({ skin: ['#efd2a8', '#e3b48c', '#f1c9a3'][i % 3], shirt: ['#d63031', '#2f6fd6', '#f6c400', '#27a37a'][i % 4], pants: '#2c3558', hairStyle: ['short', 'long', 'bun'][i % 3], hair: '#1c140f' });
  const room = (sky = '#e9dcc0', ground = '#b98c5a') => { const st = L.stage({ sky, ground, fog: false, hemi: 2, sun: 1.6, sunPos: [-3, 12, 8], shadowExtent: 12 }); L.box(24, 10, .4, '#efe3c8', 0, 5, -4, st.scene); return st; };
  const office = () => { const st = L.stage({ sky: '#e3e8ef', ground: '#9aa3ad', fog: false, hemi: 2, sun: 1.6, sunPos: [3, 12, 8], shadowExtent: 12 }); L.box(30, 10, .4, '#eceff3', 0, 5, -5, st.scene); sign(st.scene, 'NINTENDO', 0, 6.6, -4.78, 3.4, 1, '#ffffff', RED); return st; };
  const dark = (sky = '#14182a', ground = '#1f2540') => L.stage({ sky, ground, fog: false, hemi: 1.8, sun: 1.6, sunPos: [3, 12, 8], shadowExtent: 12 });
  const handheld = (p, s = 1) => { const g = L.group(0, 0, 0, p); L.box(2.2 * s, 1.2 * s, .25 * s, '#d9dde6', 0, 0, 0, g); L.plane(1.1 * s, .8 * s, L.textTex('', { w: 220, h: 160, draw: c => { c.fillStyle = '#9fd18a'; c.fillRect(0, 0, 220, 160); c.fillStyle = '#2e4a2a'; for (let i = 0; i < 6; i++) c.fillRect(20 + i * 32, 110 - (i % 3) * 18, 24, 24); c.fillRect(30, 40, 20, 30); } }), 0, .05 * s, .13 * s, g); L.box(.35 * s, .1 * s, .06 * s, '#333', -.8 * s, 0, .14 * s, g); L.box(.1 * s, .35 * s, .06 * s, '#333', -.8 * s, 0, .14 * s, g); L.ball(.1 * s, 1, RED, .75 * s, .08 * s, .14 * s, g); L.ball(.1 * s, 1, RED, .9 * s, -.1 * s, .14 * s, g); return g; };

  const T = {
    empezo: at('y empezó'), japon: at('Japón'), fusa: at('Fusajiro', 1), su: at('Su producto'), mano: at('pintadas a mano', 1), elT: at('El taller'), nin: at('Nintendo.', 1), durante: at('Durante setenta'),
    hasta: at('Hasta que'), quiso: at('quiso crecer'), primero: at('Primero firmó'), mickey: at('puso a Mickey'), exito: at('Fue un éxito'), pero: at('Pero luego'), taxis: at('Abrió una'), arroz: at('Vendió arroz'), hoteles: at('Hasta abrió'),
    yCasi: at('Y casi todo'), prob: at('Nintendo estaba'), peroUn: at('Pero un día'), mant: at('mantenimiento'), era: at('Era un brazo'), enVez: at('En vez'), conv: at('conviértelo'), vendieron: at('Vendieron más'), ese: at('Ese empleado'),
    yDe: at('Y de los juguetes'), hoy: at('Hoy Nintendo'), yTodo: at('Y todo empezó'),
  };
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: una consola que gira… y se convierte en una carta de papel
  S('gancho', 0, () => {
    const st = dark(); const s = st.scene; const h = handheld(s, 1.6); h.position.set(0, 3, 0); const c = card(s, 1, 2.2); c.position.set(0, 3, 0);
    const et = T.empezo;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.2, 11], [0, 3, 0]], [5, [0, 3.2, 9.5], [0, 3, 0]]], lt); const k = L.clamp((lt - et) / .35); h.scale.setScalar(Math.max(.001, 1 - k)); c.scale.setScalar(Math.max(.001, L.back(k))); h.rotation.y = Math.sin(lt * 1.5) * .5; c.rotation.y = Math.sin(lt * 2) * .4; });
  }, [{ k: 'card', t0: .3, t1: T.empezo - .1, y: 520, text: '🎮 +130', sub: 'AÑOS DE HISTORIA' }, { k: 'pill', t0: T.empezo + .3, y: 1080, text: '🃏 CARTAS DE PAPEL' }], [{ t: .3, type: 'ding' }, { t: T.empezo, type: 'whoosh' }, { t: T.empezo + .3, type: 'pop' }]);

  // 2. Kioto 1889: pueblo japonés y un pequeño taller
  S('kioto', T.japon, () => {
    const st = L.stage({ sky: '#f4c9a8', ground: '#cdbb98', sunPos: [-8, 10, 10], shadowExtent: 20 }); const s = st.scene;
    const torii = L.group(0, 0, -6, s); for (const x of [-2.4, 2.4]) L.cyl(.25, .3, 6, 10, '#c0392b', x, 3, 0, torii); L.box(7, .5, .6, '#c0392b', 0, 6.1, 0, torii); L.box(6, .35, .4, '#c0392b', 0, 5, 0, torii); L.box(7.6, .25, .7, '#1a1a1a', 0, 6.45, 0, torii);
    for (const x of [-9, 9]) L.house(x, -8, s, '#f2e6c9', '#3a3a3a'); const f = put(fusa(), 0, 2, 0, s); L.clouds(s, 3);
    const ft = T.fusa - T.japon;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 8, 24], [0, 3.5, -4]], [ft, [0, 4.6, 12], [0, 3, 0]], [6.7, [0, 3.8, 8], [0, 2.8, 1.5]]], lt); f.update(lt, { mood: 'happy', seed: 1 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇯🇵 JAPÓN · 1889' }, { k: 'pill', t0: T.fusa - T.japon, y: 400, text: '👴 FUSAJIRO' }], [{ t: .1, type: 'whoosh' }, { t: T.fusa - T.japon, type: 'pop' }]);

  // 3. Taller: cartas pintadas a mano → "Nintendo"
  S('taller', T.su, () => {
    const st = room(); const s = st.scene; L.table(0, 0, 5, 2, s); const f = put(fusa(), 0, -1.6, 0, s); const cs = []; for (let i = 0; i < 6; i++) { const c = card(s, i, .55); c.position.set(-1.9 + i * .75, 1.64, .3); c.rotation.x = -PI / 2; cs.push(c); }
    const sg = sign(s, 'NINTENDO', 0, 6.4, -3.78, 3.6, 1.1, '#fbf3e0', RED); const nt = T.elT - T.su;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 8], [0, 2.2, 0]], [nt, [0, 4.4, 7], [0, 2, .2]], [5.9, [0, 5.6, 14], [0, 4.2, -1]]], lt); f.update(lt, { mood: 'happy', seed: 1 }); f.pose({ rx: -1 + Math.sin(lt * 6) * .15, rf: -.5 }); cs.forEach((c, i) => pop(c, lt, .4 + i * .35, .25)); pop(sg, lt, nt + .3, .35); });
  }, [{ k: 'tag', t0: T.mano - T.su, y: 250, text: '🖌️ PINTADAS A MANO' }, { k: 'card', t0: T.nin - T.su, y: 520, text: 'NINTENDO' }], [{ t: .4, type: 'pop' }, { t: .75, type: 'pop' }, { t: 1.1, type: 'pop' }, { t: T.nin - T.su, type: 'ding' }]);

  // 4. 70 años solo cartas: pilas que crecen
  S('setenta', T.durante, () => {
    const st = room(); const s = st.scene; const stacks = []; for (let i = 0; i < 5; i++) { const g = L.group((i - 2) * 1.6, 0, 0, s); for (let j = 0; j < 8; j++) L.box(1, .4, .7, j % 2 ? '#c0392b' : '#fbf3e0', 0, .2 + j * .42, 0, g); stacks.push(g); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.5, 15], [0, 2, 0]], [3, [0, 5.5, 16], [0, 2.4, 0]]], lt); stacks.forEach((g, i) => { g.scale.y = Math.max(.001, L.ease((lt - i * .2) / .8)); }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '⏳ 70 AÑOS DE CARTAS' }], [{ t: .2, type: 'whoosh' }]);

  // 5. El nieto toma el control y quiere crecer
  S('nieto', T.hasta, () => {
    const st = office(); const s = st.scene; const n = put(nieto(), 6, 1.5, -PI / 2, s); const qt = T.quiso - T.hasta;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 11], [1, 3, 0]], [3.4, [0, 3.8, 8], [0, 3, 0]]], lt); const k = L.ease(lt / 1.8); n.root.position.x = 6 - k * 6; n.root.rotation.y = lt < 1.8 ? -PI / 2 : 0; n.update(lt, { walk: lt < 1.8, mood: lt > qt ? 'smug' : 'happy', seed: 1 }); if (lt > qt) n.pose({ rx: -2.6, lx: -2.6 }); });
  }, [{ k: 'pill', t0: .4, y: 400, text: '👔 EL NIETO' }, { k: 'tag', t0: T.quiso - T.hasta, y: 250, text: '📈 QUIERE CRECER' }], [{ t: .4, type: 'pop' }, { t: T.quiso - T.hasta, type: 'swish' }]);

  // 6. Disney en sus cartas: éxito
  S('disney', T.primero, () => {
    const st = dark('#1d4e89', '#163d6b'); const s = st.scene; const cs = []; for (let i = 0; i < 7; i++) { const c = disneyCard(s, 1.1); const a = (i - 3) * .28; c.position.set(Math.sin(a) * 4, 2.6 + Math.cos(a) * .6, -Math.cos(a) * .5); c.rotation.z = -a; cs.push(c); }
    const mt = T.mickey - T.primero;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.2, 10], [0, 3, 0]], [4, [0, 3.2, 8.5], [0, 3, 0]]], lt); cs.forEach((c, i) => pop(c, lt, .5 + Math.abs(i - 3) * .15, .3)); });
  }, [{ k: 'tag', t0: .3, y: 250, text: '🤝 FIRMA CON DISNEY' }, { k: 'card', t0: T.exito - T.primero, y: 1060, text: '✨ ÉXITO' }], [{ t: .3, type: 'swish' }, { t: .6, type: 'pop' }, { t: T.exito - T.primero, type: 'ding' }]);

  // 7. Se volvió loco: taxis, arroz instantáneo, hoteles por horas
  S('loco', T.pero, () => {
    const st = L.stage({ sky: '#9fc9e6', ground: '#9a9a9a', sunPos: [-8, 14, 10], shadowExtent: 20 }); const s = st.scene;
    const taxi = L.car(-1.8, 0, '#f6c400', s, PI / 2); const bowl = L.group(.4, 0, 1.6, s); L.cyl(.9, .5, .7, 16, '#fbf3e0', 0, .35, 0, bowl); L.ball(.75, 1, '#ffffff', 0, .7, 0, bowl).scale.y = .4;
    const hotel = L.group(2, 0, -2.5, s); hotel.userData.k = .7; L.box(2.6, 5, 2.4, '#8e44ad', 0, 2.5, 0, hotel); for (let r = 0; r < 3; r++) for (let c = 0; c < 2; c++) L.box(.6, .6, .1, '#f9d27a', -.55 + c * 1.1, 1.2 + r * 1.3, 1.22, hotel); sign(hotel, 'HOTEL', 0, 4.4, 1.25, 2, .6, '#ff4fa3');
    const tt = T.taxis - T.pero, at2 = T.arroz - T.pero, ht = T.hoteles - T.pero;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 16], [0, 1.6, -.5]], [6.8, [0, 6, 15], [0, 1.8, -.5]]], lt); pop(taxi, lt, tt, .35); pop(bowl, lt, at2, .35); pop(hotel, lt, ht, .35, .7); });
  }, [{ k: 'stamp', t0: .1, t1: T.taxis - T.pero - .1, y: 330, text: '¡LOCURA!', rot: -8 }, { k: 'pill', t0: T.taxis - T.pero, t1: T.arroz - T.pero, y: 400, text: '🚕 TAXIS' }, { k: 'pill', t0: T.arroz - T.pero, t1: T.hoteles - T.pero, y: 400, text: '🍚 ARROZ INSTANTÁNEO' }, { k: 'pill', t0: T.hoteles - T.pero, y: 400, text: '🏨 HOTELES POR HORAS' }],
    [{ t: .1, type: 'thud' }, { t: T.taxis - T.pero, type: 'pop' }, { t: T.arroz - T.pero, type: 'pop' }, { t: T.hoteles - T.pero, type: 'pop' }]);

  // 8. Casi todo fracasó: Nintendo en problemas
  S('fracaso', T.yCasi, () => {
    const st = office(); const s = st.scene; const n = put(nieto(), 0, 0, 0, s); L.table(0, 1.4, 4, 1.4, s); const pt = T.prob - T.yCasi;
    const papers = []; for (let i = 0; i < 6; i++) { const p = L.box(.7, .02, .9, '#ffffff', 0, 0, 0, s); papers.push(p); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 9.5], [0, 3, 0]], [3, [0, 3.6, 7.5], [0, 3, 0]]], lt); n.update(lt, { mood: lt > pt ? 'worried' : 'sad', seed: 2 }); n.pose({ rx: -2.4, lx: -2.4, rf: -1.6, lf: -1.6 }); papers.forEach((p, i) => { const u = (lt * .7 + i * .17) % 1; p.position.set(-1.5 + i * .6, 6 - u * 4.3, 1.4); p.rotation.set(u * 4, i, u * 3); }); });
  }, [{ k: 'stamp', t0: .4, t1: T.prob - T.yCasi - .1, y: 330, text: 'FRACASO', rot: -8 }, { k: 'tag', t0: T.prob - T.yCasi, y: 250, text: '😰 EN PROBLEMAS' }], [{ t: .4, type: 'thud' }, { t: T.prob - T.yCasi, type: 'tick' }]);

  // 9. El jefe ve a un empleado de mantenimiento jugando con un invento
  S('empleado', T.peroUn, () => {
    const st = room('#d9dde6', '#8f8a80'); const s = st.scene; const w = put(worker(), -1.4, 0, .4, s); const n = put(nieto(), 4, 1.5, -PI / 2, s);
    const mt = T.mant - T.peroUn;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 11], [0, 3, 0]], [mt, [0, 4, 9], [0, 3, 0]], [5.4, [-.6, 3.6, 7.5], [-.6, 3, 0]]], lt); w.update(lt, { mood: 'happy', laugh: lt > mt + 1, seed: 1 }); w.pose({ rx: -1.4 + Math.sin(lt * 5) * .5, rf: -.3 }); const k = L.ease(lt / 1.5); n.root.position.x = 4 - k * 2; n.root.rotation.y = lt < 1.5 ? -PI / 2 : -PI / 3; n.update(lt, { walk: lt < 1.5, mood: lt > 2 ? 'shock' : 'neutral', seed: 2 }); });
  }, [{ k: 'pill', t0: T.mant - T.peroUn, y: 400, text: '🔧 MANTENIMIENTO' }, { k: 'tag', t0: T.mant - T.peroUn + 1.2, y: 250, text: '🤔 ¿QUÉ ES ESO?' }], [{ t: T.mant - T.peroUn, type: 'pop' }, { t: T.mant - T.peroUn + 1.2, type: 'tick' }]);

  // 10. Un brazo extensible para agarrar cosas
  S('brazo', T.era, () => {
    const st = room('#d9dde6', '#8f8a80'); const s = st.scene; const arm = L.group(-3, 2.4, 0, s); const bars = []; for (let i = 0; i < 8; i++) { const a = L.box(1, .12, .1, i % 2 ? '#f6c400' : '#e67e22', 0, 0, 0, arm); bars.push(a); }
    const claw = L.group(0, 0, 0, arm); L.box(.3, .5, .1, RED, 0, .2, 0, claw); L.box(.3, .5, .1, RED, 0, -.2, 0, claw); const ball = L.ball(.3, 1, '#2f6fd6', 3.6, 2.4, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-1, 3.4, 8], [-1, 2.4, 0]], [2.6, [-.6, 3.2, 7], [-.6, 2.4, 0]]], lt); const e = L.clamp(.25 + Math.abs(Math.sin(lt * 1.6)) * .75); const ang = .9 - e * .6; const seg = Math.cos(ang) * 1; bars.forEach((b, i) => { const j = Math.floor(i / 2); b.position.set(seg * (j + .5), 0, i % 2 ? .06 : -.06); b.rotation.z = i % 2 ? ang : -ang; }); claw.position.set(seg * 4 + .2, 0, 0); });
  }, [{ k: 'card', t0: .2, y: 520, text: '🦾 BRAZO', sub: 'EXTENSIBLE' }], [{ t: .2, type: 'pop' }, { t: 1, type: 'swish' }]);

  // 11. "Conviértelo en un juguete"
  S('juguete', T.enVez, () => {
    const st = room('#d9dde6', '#8f8a80'); const s = st.scene; const w = put(worker(), -1.4, 0, .4, s); const n = put(nieto(), 1.4, 0, -.4, s); const ct = T.conv - T.enVez;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.8, 8.5], [0, 3, 0]], [3.4, [0, 3.6, 7.5], [0, 3.1, 0]]], lt); w.update(lt, { mood: lt > ct ? 'laugh' : 'worried', laugh: lt > ct + .5, seed: 1 }); n.update(lt, { mood: lt > ct ? 'happy' : 'neutral', talk: lt > ct - .6, seed: 2 }); n.pose(lt > ct ? { lx: -1.5 } : {}); });
  }, [{ k: 'stamp', t0: .3, t1: T.conv - T.enVez - .2, y: 330, text: '¿REGAÑO?', rot: -8 }, { k: 'tag', t0: T.conv - T.enVez, y: 250, text: '🧸 ¡HAZLO JUGUETE!' }], [{ t: .3, type: 'thud' }, { t: T.conv - T.enVez, type: 'ding' }]);

  // 12. Más de un millón vendidos
  S('millon', T.vendieron, () => {
    const st = dark('#f6c400', '#e0a800'); const s = st.scene; const bx = []; L.seed(4); for (let i = 0; i < 40; i++) { const b = L.box(1, .7, .7, i % 2 ? RED : '#ffffff', 0, 0, 0, s); b.userData = { x: (L.rnd() - .5) * 7, z: (L.rnd() - .5) * 3, y: .35 + Math.floor(L.rnd() * 4) * .72, t: i * .03, r: L.rnd() }; bx.push(b); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5, 12], [0, 1.6, 0]], [1.5, [0, 5.4, 13], [0, 1.8, 0]]], lt); bx.forEach(b => { const u = Math.max(0, lt - b.userData.t); b.visible = lt > b.userData.t; b.position.set(b.userData.x, Math.max(b.userData.y, 9 - u * u * 20), b.userData.z); b.rotation.y = b.userData.r; }); });
  }, [{ k: 'card', t0: .3, y: 520, text: '+1 MILLÓN', sub: 'DE JUGUETES VENDIDOS' }], [{ t: .3, type: 'ding' }]);

  // 13. Inventor estrella
  S('estrella', T.ese, () => {
    const st = dark('#1b2a4a', '#2a3a5f'); const s = st.scene; L.box(2.4, 1.4, 2, '#f6c400', 0, .7, 0, s); const w = put(worker(), 0, 0, 0, s); w.root.position.y = 1.4;
    const star = L.group(0, 5.6, 0, s); for (let i = 0; i < 5; i++) { const b = L.box(.35, 1.1, .2, '#f6c400', 0, 0, 0, star); b.rotation.z = i * PI / 5 * 2; b.position.set(Math.sin(i * PI / 5 * 2) * .45, Math.cos(i * PI / 5 * 2) * .45, 0); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 10], [0, 3.4, 0]], [2.6, [0, 4, 8.5], [0, 3.6, 0]]], lt); w.update(lt, { mood: 'proud', seed: 1 }); w.pose({ rx: -2.8, lx: -2.8 }); pop(star, lt, .5, .35); star.rotation.y = lt * 1.5; });
  }, [{ k: 'pill', t0: .3, y: 1080, text: '⭐ INVENTOR ESTRELLA' }], [{ t: .3, type: 'pop' }, { t: .5, type: 'ding' }]);

  // 14. De los juguetes a los videojuegos
  S('videojuegos', T.yDe, () => {
    const st = dark(); const s = st.scene; const h = handheld(s, 2); h.position.set(0, 3, 0);
    return pack(st, lt => { L.camPath(st.cam, [[0, [2, 3.4, 8], [0, 3, 0]], [2.1, [-1.5, 3.2, 7], [0, 3, 0]]], lt); pop(h, lt, .1, .35); h.rotation.y = Math.sin(lt * 1.5) * .35; });
  }, [{ k: 'tag', t0: .3, y: 250, text: '🎮 VIDEOJUEGOS' }], [{ t: .1, type: 'whoosh' }]);

  // 15. Hoy vale miles de millones
  S('hoy', T.hoy, () => {
    const st = L.stage({ sky: '#8ec9f2', ground: '#c9c9c9', sunPos: [-8, 14, 10], shadowExtent: 24 }); const s = st.scene; const b = L.group(0, 0, -6, s); L.box(14, 8, 8, '#ffffff', 0, 4, 0, b); for (let i = -3; i <= 3; i++) for (let r = 0; r < 2; r++) L.box(1.4, 1.1, .1, '#7fb8e6', i * 1.9, 2.5 + r * 2.4, 4.02, b); sign(b, 'NINTENDO', 0, 7, 4.05, 6, 1.4, '#ffffff', RED);
    const ms = []; for (let i = 0; i < 12; i++) ms.push(L.money(0, 0, 0, s, 1));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 22], [0, 4, -4]], [2.3, [0, 5, 18], [0, 4, -4]]], lt); ms.forEach((m, i) => { const u = (lt * .7 + i * .09) % 1.2; m.position.set(-5 + i * .9, 9 - u * 9, 2); m.rotation.z = u * 4 + i; }); });
  }, [{ k: 'card', t0: .3, y: 1060, text: '💰 MILES', sub: 'DE MILLONES DE DÓLARES' }], [{ t: .3, type: 'ding' }]);

  // 16. Final: todo empezó con cartas pintadas a mano
  S('final', T.yTodo, () => {
    const st = room(); const s = st.scene; L.table(0, 0, 4, 2, s); const cs = []; for (let i = 0; i < 4; i++) { const c = card(s, i, .9); c.position.set(-1.35 + i * .9, 1.64, .2); c.rotation.x = -PI / 2; c.rotation.z = (i - 1.5) * .1; cs.push(c); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 7], [0, 1.6, 0]], [2.8, [0, 4.4, 5], [0, 1.6, .2]]], lt); cs.forEach((c, i) => pop(c, lt, .1 + i * .15, .3)); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '🃏 TODO EMPEZÓ AQUÍ' }], [{ t: .2, type: 'pop' }, { t: .4, type: 'pop' }]);

  return shots;
};
