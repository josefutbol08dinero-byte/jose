// Short 18 — La selfie del mono (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });
  const pop = (o, lt, t0, d = .3, k = 1) => o.scale.setScalar(Math.max(.001, k * L.back(L.clamp((lt - t0) / d))));
  const sign = (p, txt, x, y, z, w = 4, h = 1.4, bg = '#c0392b', fg = '#fff') => L.plane(w, h, L.textTex(txt, { w: Math.round(w * 180), h: Math.round(h * 180), fg, bg }), x, y, z, p);
  // cara del macaco: hocico gris, ojos ámbar, sonrisa enorme
  const monkeyFace = (grin) => L.textTex('', { w: 256, h: 256, draw: g => { g.fillStyle = '#34313a'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#7a6d74'; g.beginPath(); g.ellipse(128, 150, 92, 84, 0, 0, 7); g.fill(); g.fillStyle = '#d99a2b'; for (const x of [88, 168]) { g.beginPath(); g.arc(x, 110, 16, 0, 7); g.fill(); } g.fillStyle = '#111'; for (const x of [88, 168]) { g.beginPath(); g.arc(x, 110, 7, 0, 7); g.fill(); } g.fillStyle = '#111'; g.beginPath(); g.ellipse(116, 150, 6, 9, 0, 0, 7); g.ellipse(140, 150, 6, 9, 0, 0, 7); g.fill(); if (grin) { g.fillStyle = '#7a2a2a'; g.beginPath(); g.ellipse(128, 196, 58, 26, 0, 0, 7); g.fill(); g.fillStyle = '#f4ead2'; g.fillRect(76, 182, 104, 16); g.fillRect(84, 200, 88, 10); } else { g.strokeStyle = '#111'; g.lineWidth = 6; g.beginPath(); g.moveTo(100, 196); g.lineTo(156, 196); g.stroke(); } } });
  const FACE = [monkeyFace(false), monkeyFace(true)];
  const monkey = (p, s = 1) => {
    const root = L.group(0, 0, 0, p); const body = L.group(0, 0, 0, root); const blk = L.mat('#34313a', { roughness: .8 });
    L.box(.9 * s, 1 * s, .7 * s, blk, 0, 1.2 * s, 0, body);
    const legs = [-1, 1].map(k => { const l = L.group(k * .28 * s, .75 * s, 0, body); L.box(.28 * s, .75 * s, .3 * s, blk, 0, -.37 * s, 0, l); return l; });
    const arms = [-1, 1].map(k => { const a = L.group(k * .55 * s, 1.6 * s, 0, body); L.box(.24 * s, .95 * s, .26 * s, blk, 0, -.45 * s, 0, a); return a; });
    const head = L.group(0, 1.75 * s, 0, body); L.box(.85 * s, .8 * s, .75 * s, blk, 0, .4 * s, 0, head); const face = L.plane(.72 * s, .68 * s, FACE[0], 0, .38 * s, .38 * s, head);
    L.box(.16 * s, .3 * s, .5 * s, blk, 0, .9 * s, -.05 * s, head); // cresta
    const M = { root, body, head, arms, legs, grin: k => face.material.map = FACE[k ? 1 : 0] };
    M.update = (t, o = {}) => { M.grin(!!o.grin); body.position.y = o.walk ? Math.abs(Math.sin(t * 9)) * .06 : Math.sin(t * 2.5) * .02; legs[0].rotation.x = o.walk ? Math.sin(t * 9) * .5 : 0; legs[1].rotation.x = -legs[0].rotation.x; head.rotation.y = o.look || 0; head.rotation.z = o.tilt ? Math.sin(t * 3) * .15 : 0; };
    return M;
  };
  const tripod = (p, x, z) => { const g = L.group(x, 0, z, p); for (let i = 0; i < 3; i++) { const a = i / 3 * PI * 2; const l = L.cyl(.04, .04, 2.2, 6, '#333', Math.cos(a) * .35, 1.05, Math.sin(a) * .35, g); l.rotation.z = Math.cos(a) * .3; l.rotation.x = -Math.sin(a) * .3; } const c = L.camera(g, .7); c.position.y = 2.25; return g; };
  const slater = () => L.person({ skin: '#f1d2b0', shirt: '#7a8a5a', pants: '#5b4a3a', hairStyle: 'short', hair: '#6b4226', beard: '#6b4226', cap: '#5b6b3a' });
  const lawyer = i => L.person({ skin: ['#f1d2b0', '#e3b48c', '#d9a47c'][i % 3], suit: ['#2c3e50', '#3a3f4a', '#5d6470'][i % 3], shirt: '#ffffff', pants: '#2b2f38', tie: ['#27a37a', '#27a37a', '#27a37a'][i % 3], hairStyle: ['long', 'short', 'bun'][i % 3], hair: ['#2a1c14', '#6b4226', '#1c140f'][i % 3] });
  const jungle = (o = {}) => { const st = L.stage({ sky: '#bfe6c8', ground: '#5f8f3a', sunPos: [-6, 14, 8], shadowExtent: 16 }); const s = st.scene; L.seed(o.seed || 3); for (let i = 0; i < 12; i++) { const x = (L.rnd() - .5) * 26, z = -4 - L.rnd() * 10; (i % 2 ? L.palm : L.tree)(x, z, 1 + L.rnd() * .6, s, ...(i % 2 ? [] : ['#3f8a35'])); } return { st, s }; };
  const court = () => { const st = L.stage({ sky: '#d9cbb0', ground: '#8a6a4a', fog: false, hemi: 2, sun: 1.6, sunPos: [3, 12, 8], shadowExtent: 12 }); const s = st.scene; L.box(24, 10, .4, '#c9b48e', 0, 5, -5, s); L.box(5, 2.2, 1.4, '#5b3a26', 0, 1.1, -3.4, s); return { st, s }; };
  const photoTex = L.textTex('', { w: 300, h: 380, draw: g => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, 300, 380); g.fillStyle = '#5f8f3a'; g.fillRect(16, 16, 268, 290); g.fillStyle = '#1a1a1a'; g.beginPath(); g.ellipse(150, 170, 110, 120, 0, 0, 7); g.fill(); g.fillStyle = '#3a3438'; g.beginPath(); g.ellipse(150, 190, 80, 74, 0, 0, 7); g.fill(); g.fillStyle = '#d99a2b'; g.beginPath(); g.arc(115, 160, 13, 0, 7); g.arc(185, 160, 13, 0, 7); g.fill(); g.fillStyle = '#7a2a2a'; g.beginPath(); g.ellipse(150, 232, 52, 22, 0, 0, 7); g.fill(); g.fillStyle = '#f4ead2'; g.fillRect(104, 220, 92, 13); } });
  const photo = (p, s = 1) => { const g = L.group(0, 0, 0, p); L.box(1.6 * s, 2 * s, .05 * s, '#ffffff', 0, 0, 0, g); L.plane(1.55 * s, 1.95 * s, photoTex, 0, 0, .03 * s, g); return g; };

  const T = {
    casi: at('un fotógrafo casi'), indo: at('Indonesia'), david: at('David Slater'), deja: at('Deja su'), mono: at('y un mono'), empieza: at('Empieza a'), click: at('Y click'), se: at('Se toma'), con: at('Con una sonrisa'),
    la: at('La foto le dio'), pero: at('Pero entonces'), wiki: at('Wikipedia'), esta: at('esta foto'), yLuego: at('Y luego'), demando: at('Demandó'), decian: at('Decían'), le: at('Le pusieron'), naruto: at('Naruto'),
    caso: at('El caso'), unAnimal: at('un animal no'), peroLa: at('Pero la organización'), apelo: at('apeló'), anos: at('Años de abogados'), trato: at('aceptó un trato'), donaria: at('Donaría'), el: at('Él mismo'), todo: at('Todo por'),
  };
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: el mono sonríe con la cámara → el fotógrafo preocupado
  S('gancho', 0, () => {
    const { st, s } = jungle(); const m = monkey(s, 1.2); m.root.position.set(0, 0, 1); const cam = L.camera(m.body, .5); cam.position.set(0, 1.5, .55); cam.rotation.y = PI; m.arms.forEach(a => a.rotation.x = -1.1);
    const p = put(slater(), 2.4, -1.5, -.5, s); const ct = T.casi;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 2.6, 6.5], [0, 2.2, 1]], [ct, [.8, 3.4, 9.5], [.8, 2.6, 0]], [4.8, [1.4, 3.6, 8.5], [1.6, 3, -1]]], lt); m.update(lt, { grin: true, tilt: true }); p.update(lt, { mood: lt > ct ? 'worried' : 'neutral', seed: 1 }); });
  }, [{ k: 'card', t0: .3, t1: T.casi - .1, y: 520, text: '🤳 SELFIE', sub: 'DE UN MONO' }, { k: 'tag', t0: T.casi, y: 250, text: '😰 CASI EN LA RUINA' }], [{ t: .3, type: 'pop' }, { t: T.casi, type: 'thud' }], true);

  // 2. Indonesia 2011: David Slater
  S('indonesia', T.indo, () => {
    const st = L.stage({ sky: '#8fd0f0', ground: '#e8d9a8', sunPos: [-8, 14, 10], shadowExtent: 24 }); const s = st.scene; L.water(60, 30, 0, 10, s, '#3fa7c9'); const isl = L.group(0, 0, -6, s); for (let i = 0; i < 7; i++) L.palm(-8 + i * 2.6, -1 - (i % 2) * 2, 1.2, isl); const p = put(slater(), 0, 2, 0, s); const dt = T.david - T.indo;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 9, 26], [0, 3, -4]], [dt, [0, 4.4, 10], [0, 3, 1.5]], [8, [0, 3.8, 7.5], [0, 3, 2]]], lt); p.update(lt, { mood: 'happy', seed: 1 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇮🇩 INDONESIA · 2011', style: 'font-size:54px' }, { k: 'pill', t0: T.david - T.indo, y: 400, text: '📷 DAVID SLATER' }, { k: 'card', t0: 6.6, y: 1060, text: '🐒 MONOS', sub: 'EN PELIGRO DE EXTINCIÓN' }], [{ t: .1, type: 'whoosh' }, { t: T.david - T.indo, type: 'pop' }, { t: 6.6, type: 'ding' }]);

  // 3. Deja la cámara en un trípode… y un mono curioso se acerca
  S('tripode', T.deja, () => {
    const { st, s } = jungle({ seed: 5 }); const tp = tripod(s, 0, 0); const p = put(slater(), .9, .4, -.6, s); const m = monkey(s, 1); const mt = T.mono - T.deja;
    return pack(st, lt => { L.camPath(st.cam, [[0, [3.5, 3.4, 8.5], [0, 2.2, 0]], [3.6, [1, 3, 8], [-.8, 1.8, .4]]], lt); const k = L.ease((lt - .8) / 1.4); p.root.position.x = .9 + k * 5; p.root.rotation.y = lt > .8 ? PI / 2 : -.6; p.update(lt, { walk: lt > .8 && k < 1, mood: 'happy', seed: 1 }); const u = L.ease((lt - mt) / 1.8); m.root.position.set(-4 + u * 3.3, 0, .6); m.root.rotation.y = PI / 2 - u * 1.2; m.update(lt, { walk: lt > mt && u < 1, look: lt > mt + 1.8 ? .3 : 0 }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '📷 EN UN TRÍPODE' }, { k: 'pill', t0: T.mono - T.deja + .3, y: 400, text: '🐒 UN MONO CURIOSO' }], [{ t: .2, type: 'tick' }, { t: T.mono - T.deja + .3, type: 'pop' }]);

  // 4. Juega con los botones… y CLICK
  S('botones', T.empieza, () => {
    const { st, s } = jungle({ seed: 5 }); const tp = tripod(s, 0, 0); const m = monkey(s, 1); m.root.position.set(1.2, 0, .7); m.root.rotation.y = -PI / 2 + 1.15; const ct = T.click - T.empieza;
    return pack(st, lt => { L.camPath(st.cam, [[0, [3.4, 3.1, 7], [.5, 2, .3]], [2.5, [2.8, 2.9, 6.2], [.6, 2.1, .3]]], lt); m.update(lt, { tilt: true }); m.arms[0].rotation.x = -1.6 + Math.sin(lt * 10) * .2; m.arms[1].rotation.x = -1.3 + Math.sin(lt * 7) * .25; });
  }, [{ k: 'tag', t0: .2, y: 250, text: '🎛️ LOS BOTONES…' }, { k: 'stamp', t0: T.click - T.empieza, y: 560, text: '¡CLICK!', rot: -8 }], [{ t: .2, type: 'tick' }, { t: .7, type: 'tick' }, { t: T.click - T.empieza, type: 'pop' }], true);

  // 5. La selfie: sonrisa perfecta
  S('selfie', T.se, () => {
    const st = L.stage({ sky: '#f2f2f2', ground: '#e0e0e0', fog: false, hemi: 2.4 }); const s = st.scene; const ph = photo(s, 2); ph.position.set(0, 3, 0); const ct = T.con - T.se;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 9], [0, 3, 0]], [2.9, [0, 3, 7], [0, 3, 0]]], lt); pop(ph, lt, .05, .35); ph.rotation.z = Math.sin(lt * 1.5) * .05; });
  }, [{ k: 'tag', t0: T.con - T.se, y: 250, text: '😁 SONRISA PERFECTA' }], [{ t: .05, type: 'whoosh' }, { t: T.con - T.se, type: 'ding' }], true);

  // 6. Viral: la foto le dio la vuelta al mundo… y empezó el problema
  S('viral', T.la, () => {
    const st = L.stage({ sky: '#0f1a33', ground: '#0f1a33', fog: false, hemi: 1.8, sun: 2 }); const s = st.scene; const globe = L.ball(2.2, 2, L.mat('#2f7fc1', { roughness: .6 }), 0, 3.2, 0, s); for (let i = 0; i < 6; i++) { const c = L.ball(.7, 0, '#3fa35a', 0, 0, 0, globe); const a = i * 1.1; c.position.set(Math.cos(a) * 1.8, Math.sin(i * 2) * 1.2, Math.sin(a) * 1.8); c.scale.set(1, .4, 1); c.lookAt(0, 0, 0); }
    const phs = []; for (let i = 0; i < 6; i++) { const p = photo(s, .45); const a = i / 6 * PI * 2; p.position.set(Math.cos(a) * 3.2, 3.2 + Math.sin(a) * 3.4, .5); phs.push(p); } const pt = T.pero - T.la;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.2, 11], [0, 3.2, 0]], [2.7, [0, 3.2, 9.5], [0, 3.2, 0]]], lt); globe.rotation.y = lt * .8; phs.forEach((p, i) => pop(p, lt, .2 + i * .12, .25)); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '🌍 ¡VIRAL!' }, { k: 'stamp', t0: T.pero - T.la + .3, y: 1080, text: 'PROBLEMA', rot: -8 }], [{ t: .2, type: 'whoosh' }, { t: T.pero - T.la + .3, type: 'thud' }]);

  // 7. Wikipedia: "esta foto no es de nadie"
  S('wiki', T.wiki, () => {
    const st = L.stage({ sky: '#e3e8ef', ground: '#9aa3ad', fog: false, hemi: 2, sun: 1.6 }); const s = st.scene; L.box(24, 10, .4, '#eceff3', 0, 5, -4, s);
    const scr = L.screenTex([{ t: 'FOTO GRATIS', s: 64 }, { t: 'No es de nadie:', s: 44 }, { t: 'la tomó un animal', s: 44 }], { title: 'ENCICLOPEDIA', bar: '#555' }); L.desk(s, scr); const p = put(slater(), 2.2, .8, -.6, s); const et = T.esta - T.wiki;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 7.5], [0, 2.4, -.4]], [et, [.4, 3.4, 9], [.5, 2.6, 0]], [5.4, [.6, 3.6, 9.5], [.6, 2.8, 0]]], lt); p.update(lt, { mood: lt > et ? 'angry' : 'shock', seed: 1 }); });
  }, [{ k: 'pill', t0: .3, y: 400, text: '🌐 LA PUBLICAN GRATIS' }, { k: 'card', t0: T.esta - T.wiki, y: 1060, text: '"DE NADIE"', sub: 'LA TOMÓ UN ANIMAL' }], [{ t: .3, type: 'pop' }, { t: T.esta - T.wiki, type: 'thud' }]);

  // 8. Una organización demanda al fotógrafo… en nombre del mono
  S('demanda', T.yLuego, () => {
    const st = L.stage({ sky: '#e3e8ef', ground: '#9aa3ad', fog: false, hemi: 2, sun: 1.6 }); const s = st.scene; L.box(24, 10, .4, '#eceff3', 0, 5, -4, s); const ls = [0, 1, 2].map(i => put(lawyer(i), -2.2 + i * 2.2, -1, 0, s)); const doc = L.group(0, 0, 0, ls[1].body); L.box(.9, 1.2, .04, '#ffffff', .5, 2.3, .6, doc); const dt = T.demando - T.yLuego;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.2, 11], [0, 3, 0]], [dt, [0, 3.8, 8.5], [0, 3, 0]], [5.4, [0, 3.6, 7.5], [0, 3.1, 0]]], lt); ls.forEach((l, i) => l.update(lt, { mood: 'angry', seed: i })); ls[1].pose({ rx: -1.3, rf: -.6 }); pop(doc, lt, dt, .3); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '🐾 ACTIVISTAS' }, { k: 'card', t0: T.demando - T.yLuego, y: 1060, text: '⚖️ DEMANDA', sub: 'EN NOMBRE DEL MONO' }], [{ t: .2, type: 'swish' }, { t: T.demando - T.yLuego, type: 'thud' }]);

  // 9. El dueño de la foto sería el mono: le pusieron Naruto
  S('naruto', T.decian, () => {
    const { st, s } = court(); L.chair(0, 1, s, 0, '#5b3a26'); const m = monkey(s, 1.1); m.root.position.set(0, .2, 1); L.box(.12, .5, .05, '#c0392b', 0, 1.6, .4, m.body); const nt = T.naruto - T.decian;
    const ms = []; for (let i = 0; i < 6; i++) ms.push(L.money(0, 0, 0, s, .8));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 8], [0, 2.4, 1]], [nt, [0, 3, 5.5], [0, 2.6, 1]], [5.4, [0, 3, 5], [0, 2.8, 1]]], lt); m.update(lt, { grin: lt > 1, tilt: true }); ms.forEach((mm, i) => { const u = (lt * .6 + i * .17) % 1; mm.position.set(-2 + i * .8, 5 - u * 4.2, 1.6); mm.rotation.z = u * 3; mm.visible = lt > 1.5 && lt < nt; }); });
  }, [{ k: 'tag', t0: .3, y: 250, text: '💰 ¿PARA EL MONO?' }, { k: 'pill', t0: T.naruto - T.decian, y: 400, text: '🏷️ SE LLAMA "NARUTO"' }], [{ t: .3, type: 'pop' }, { t: T.naruto - T.decian, type: 'ding' }]);

  // 10. El juez: un animal no puede demandar por derechos de autor
  S('juez', T.caso, () => {
    const { st, s } = court(); const j = put(L.person({ skin: '#e3b48c', shirt: '#111', suit: '#111', pants: '#111', hairStyle: 'bald', hair: '#ddd', glasses: true }), 0, -4.2, 0, s); j.root.position.y = .8; const hammer = L.group(.9, 2.6, -2.7, s); L.box(.5, .2, .2, '#7a4e2d', 0, .2, 0, hammer); L.cyl(.04, .04, .5, 6, '#7a4e2d', .1, 0, 0, hammer); const ut = T.unAnimal - T.caso;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 7], [0, 3.4, -3]], [5.4, [0, 4.2, 5], [0, 3.8, -3.4]]], lt); j.update(lt, { mood: lt > ut ? 'smug' : 'neutral', talk: lt > ut - 1, seed: 1 }); hammer.rotation.z = lt > ut ? -Math.abs(Math.sin((lt - ut) * 6)) * .8 : 0; });
  }, [{ k: 'tag', t0: .2, y: 250, text: '👨‍⚖️ EL JUEZ' }, { k: 'card', t0: T.unAnimal - T.caso, y: 1060, text: '🚫 UN MONO', sub: 'NO PUEDE DEMANDAR' }], [{ t: .2, type: 'tick' }, { t: T.unAnimal - T.caso, type: 'thud' }, { t: T.unAnimal - T.caso + .5, type: 'thud' }]);

  // 11. La organización no se rinde: apela
  S('apela', T.peroLa, () => {
    const st = L.stage({ sky: '#e3e8ef', ground: '#9aa3ad', fog: false, hemi: 2, sun: 1.6 }); const s = st.scene; L.box(24, 10, .4, '#eceff3', 0, 5, -4, s); const ls = [0, 1, 2].map(i => put(lawyer(i), -2.2 + i * 2.2, -1, 0, s)); const at2 = T.apelo - T.peroLa;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 9], [0, 3, 0]], [2.6, [0, 3.8, 8], [0, 3.1, 0]]], lt, lt > at2 ? .04 : 0); ls.forEach((l, i) => { l.update(lt, { mood: 'angry', seed: i }); l.pose({ rx: -2.6 + Math.sin(lt * 8 + i) * .2 }); }); });
  }, [{ k: 'stamp', t0: T.apelo - T.peroLa, y: 1080, text: '¡APELA!', rot: -8 }], [{ t: T.apelo - T.peroLa, type: 'thud' }]);

  // 12. Años de abogados → un trato
  S('trato', T.anos, () => {
    const st = L.stage({ sky: '#e3e8ef', ground: '#9aa3ad', fog: false, hemi: 2, sun: 1.6 }); const s = st.scene; L.box(24, 10, .4, '#eceff3', 0, 5, -4, s); L.table(0, .4, 4, 1.6, s); const p = put(slater(), -1.4, -.6, .4, s); const l = put(lawyer(1), 1.4, -.6, -.4, s);
    const pile = []; for (let i = 0; i < 12; i++) pile.push(L.box(.9, .06, 1.2, '#ffffff', -.6 + (i % 2) * .1, 1.66 + i * .07, .6, s)); const tt = T.trato - T.anos;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 8.5], [0, 2.8, 0]], [3, [0, 3.8, 7.5], [0, 2.9, 0]]], lt); pile.forEach((b, i) => b.visible = lt > i * .12); p.update(lt, { mood: lt > tt ? 'sad' : 'worried', seed: 1 }); l.update(lt, { mood: 'smug', seed: 2 }); const k = L.clamp((lt - tt) / .5); p.pose({ rx: -1.3 * k, rz: -.3 * k }); l.pose({ lx: -1.3 * k, lz: -.3 * k }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '⏳ AÑOS DESPUÉS' }, { k: 'pill', t0: T.trato - T.anos, y: 400, text: '🤝 UN TRATO' }], [{ t: .2, type: 'tick' }, { t: T.trato - T.anos, type: 'pop' }]);

  // 13. Donaría parte de lo que ganara para proteger a esos monos
  S('dona', T.donaria, () => {
    const { st, s } = jungle({ seed: 8 }); const ms = [0, 1, 2].map(i => { const m = monkey(s, .9); m.root.position.set(-1.8 + i * 1.8, 0, .5 + (i % 2) * .6); return m; }); const coins = []; for (let i = 0; i < 8; i++) coins.push(L.money(0, 0, 0, s, .7));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 8], [0, 1.8, 0]], [3.8, [0, 3.2, 7], [0, 1.8, 0]]], lt); ms.forEach((m, i) => m.update(lt + i, { grin: lt > .8 })); coins.forEach((c, i) => { const u = (lt * .7 + i * .13) % 1; c.position.set(-2.5 + i * .7, 5 - u * 4.6, 1); c.rotation.z = u * 4; }); });
  }, [{ k: 'card', t0: .3, y: 520, text: '🐒 PARTE', sub: 'PARA PROTEGER A LOS MONOS' }], [{ t: .3, type: 'ding' }]);

  // 14. El pleito casi lo deja en la ruina
  S('ruina', T.el, () => {
    const st = L.stage({ sky: '#2b2f3a', ground: '#3a3f4a', fog: false, hemi: 1.8, sun: 1.6 }); const s = st.scene; const p = put(slater(), 0, 0, 0, s); const pockets = [-1, 1].map(k => L.box(.3, .35, .05, '#ffffff', k * .45, 1.3, .36, p.body));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 7.5], [0, 2.8, 0]], [2.9, [0, 3.4, 6], [0, 3, 0]]], lt); p.update(lt, { mood: 'sad', seed: 1 }); p.pose({ rz: .4, lz: .4, rx: -.3, lx: -.3 }); pockets.forEach((q, i) => pop(q, lt, .6 + i * .15, .25)); });
  }, [{ k: 'tag', t0: .4, y: 250, text: '📉 CASI EN LA RUINA' }], [{ t: .4, type: 'thud' }]);

  // 15. Final: todo por una selfie que él ni siquiera se tomó
  S('final', T.todo, () => {
    const st = L.stage({ sky: '#e9e2d4', ground: '#b8ad9a', fog: false, hemi: 2.2 }); const s = st.scene; L.box(24, 10, .4, '#efe8da', 0, 5, -3, s); const ph = photo(s, 1.4); ph.position.set(1.4, 4.4, -2.75); const p = put(slater(), -1.2, 0, .3, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.8, 9], [0, 3.4, -1]], [2.6, [0, 3.8, 7.5], [0, 3.6, -1]]], lt); p.update(lt, { mood: 'side', seed: 1 }); p.pose({ rx: -1, rz: .6, lx: -1, lz: .6, rf: -1, lf: -1 }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '🤳 ¡NI LA TOMÓ ÉL!' }], [{ t: .2, type: 'pop' }]);

  return shots;
};
