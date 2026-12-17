// Short 15 — Nokia, el rey de los celulares que desapareció (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const BLUE = '#1d4ea8';
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });
  const pop = (o, lt, t0, d = .3, k = 1) => o.scale.setScalar(Math.max(.001, k * L.back(L.clamp((lt - t0) / d))));
  const sign = (p, txt, x, y, z, w = 4, h = 1.4, bg = BLUE, fg = '#fff') => L.plane(w, h, L.textTex(txt, { w: Math.round(w * 180), h: Math.round(h * 180), fg, bg }), x, y, z, p);
  // celular de teclas (genérico): cuerpo, pantallita verde, teclado
  const brick = (p, s = 1, c = '#2c3e66') => {
    const g = L.group(0, 0, 0, p); L.box(1 * s, 2.2 * s, .35 * s, L.mat(c, { roughness: .4 }), 0, 0, 0, g);
    L.box(.7 * s, .55 * s, .02 * s, L.mat('#9fd18a', { emissive: '#5f8f4a', emissiveIntensity: .5 }), 0, .55 * s, .18 * s, g);
    for (let r = 0; r < 4; r++) for (let c2 = 0; c2 < 3; c2++) L.box(.2 * s, .12 * s, .04 * s, '#d9dde6', (c2 - 1) * .26 * s, (-.15 - r * .22) * s, .18 * s, g);
    return g;
  };
  // teléfono táctil genérico: placa negra con pantalla de íconos
  const touchTex = L.textTex('', { w: 300, h: 600, draw: g => { const gr = g.createLinearGradient(0, 0, 0, 600); gr.addColorStop(0, '#3a7bd5'); gr.addColorStop(1, '#8e44ad'); g.fillStyle = gr; g.fillRect(0, 0, 300, 600); const cs = ['#ff5e57', '#ffd32a', '#0be881', '#ffffff', '#ff9f1a', '#18dcff']; for (let i = 0; i < 16; i++) { g.fillStyle = cs[i % 6]; const x = 30 + (i % 4) * 66, y = 70 + Math.floor(i / 4) * 90; g.beginPath(); g.roundRect ? g.roundRect(x, y, 48, 48, 12) : g.rect(x, y, 48, 48); g.fill(); } } });
  const touch = (p, s = 1) => { const g = L.group(0, 0, 0, p); L.box(1.1 * s, 2.2 * s, .12 * s, L.mat('#111', { roughness: .2 }), 0, 0, 0, g); L.plane(1 * s, 2 * s, touchTex, 0, 0, .065 * s, g); return g; };
  const exec = i => L.person({ skin: ['#f1d2b0', '#e3b48c', '#efcfa8'][i % 3], suit: ['#2c3e50', '#3a3f4a', '#5d6470'][i % 3], shirt: '#ffffff', pants: '#2b2f38', tie: ['#1d4ea8', '#c0392b', '#27a37a'][i % 3], hairStyle: ['short', 'bald', 'short'][i % 3], hair: ['#c9a66b', '#9a9a9a', '#2a1c14'][i % 3] });
  const ceo = () => L.person({ skin: '#f1d2b0', suit: '#2c3e50', shirt: '#ffffff', pants: '#2c3e50', tie: BLUE, hairStyle: 'bald', hair: '#9a9a9a', glasses: true });
  const crowd = i => L.person({ skin: ['#e3b48c', '#f1c9a3', '#c98b5e', '#d9a47c'][i % 4], shirt: ['#d63031', '#2f6fd6', '#f6c400', '#27a37a', '#8e44ad'][i % 5], pants: ['#2c3558', '#3a3f4a'][i % 2], hairStyle: ['short', 'long', 'bun', 'short'][i % 4], hair: ['#1c140f', '#6b4226', '#2a1c14', '#b5835a'][i % 4] });
  const office = (txt = 'NOKIA') => { const st = L.stage({ sky: '#e3e8ef', ground: '#9aa3ad', fog: false, hemi: 2, sun: 1.6, sunPos: [3, 12, 8], shadowExtent: 12 }); L.box(30, 10, .4, '#e9edf2', 0, 5, -5, st.scene); if (txt) sign(st.scene, txt, 0, 6.6, -4.78, 3, 1.1); return st; };
  const dark = (sky = '#14182a', ground = '#1f2540') => L.stage({ sky, ground, fog: false, hemi: 1.8, sun: 1.6, sunPos: [3, 12, 8], shadowExtent: 12 });
  const holdPhone = (P, ph, side = 1) => { P.pose(side > 0 ? { rx: -1.1, rf: -1 } : { lx: -1.1, lf: -1 }); return ph; };

  const T = {
    seis: at('y en solo'), desap: at('casi desapareció'), fin: at('Finlandia'), fab: at('fábrica de papel'), desp: at('Después hizo'), pero: at('Pero en los'), celus: at('los celulares', 1), salio: at('le salió'),
    saco: at('Sacó'), rompia: at('no se rompía'), y1100: at('Y el Nokia'), vendido: at('más vendido'), en07: at('En 2007'), cuatro: at('cuatro de cada', 2), peroA: at('Pero ese mismo'), sin: at('sin teclado'), iph: at('El iPhone'),
    enN: at('En Nokia muchos'), pensaban: at('Pensaban'), siguieron: at('Y siguieron'), mientras: at('Mientras tanto'), ventas: at('Las ventas'), en13: at('En 2013'), micro: at('a Microsoft'),
    sedice: at('Y se dice'), noHic: at('no hicimos'), perdimos: at('perdimos'), problema: at('El problema'), error: at('ya era'), yTodo: at('Y todo pasó'),
  };
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: un celular gigante con corona… que se apaga y se cae
  S('gancho', 0, () => {
    const st = dark(); const s = st.scene; const ph = brick(s, 2.2); ph.position.set(0, 2.8, 0);
    const crown = L.group(0, 5.6, 0, s); L.cyl(.9, .9, .5, 12, L.mat('#f6c400', { metalness: .4, roughness: .3 }), 0, 0, 0, crown); for (let i = 0; i < 5; i++) { const a = i / 5 * PI * 2; L.cyl(0, .22, .6, 6, '#f6c400', Math.cos(a) * .8, .5, Math.sin(a) * .8, crown); }
    const fall = T.seis;
    return pack(st, lt => {
      L.camPath(st.cam, [[0, [0, 4, 17], [0, 3.4, 0]], [fall, [0, 4, 16], [0, 3.4, 0]], [6, [0, 3.4, 17], [0, 2.4, 0]]], lt, lt > T.desap && lt < T.desap + .5 ? .12 : 0);
      ph.rotation.y = Math.sin(lt * 1.5) * .3; crown.rotation.y = lt;
      const u = Math.max(0, lt - T.desap); ph.rotation.z = -Math.min(PI / 2, u * u * 6); ph.position.y = Math.max(1.1, 2.8 - u * u * 6);
      crown.position.set(u * 3, Math.max(.3, 5.6 - u * u * 12), 0); crown.rotation.z = u * 4;
    });
  }, [{ k: 'card', t0: .3, t1: T.desap - .1, y: 1060, text: '📱 4 DE 10', sub: 'CELULARES DEL MUNDO' }, { k: 'tag', t0: T.seis, y: 250, text: '⏳ EN SOLO 6 AÑOS…' }, { k: 'stamp', t0: T.desap + .2, y: 1080, text: '¡CAYÓ!', rot: -8 }], [{ t: .3, type: 'ding' }, { t: T.seis, type: 'tick' }, { t: T.desap + .2, type: 'crack' }]);

  // 2. Finlandia 1865: fábrica de papel
  S('fabrica', T.fin, () => {
    const st = L.stage({ sky: '#bcd6ea', ground: '#dfe6ea', sunPos: [-8, 14, 10], shadowExtent: 20 }); const s = st.scene;
    const b = L.group(0, 0, -6, s); L.box(12, 6, 6, '#8a4b32', 0, 3, 0, b); L.cyl(.6, .8, 6, 10, '#6b3a26', 4, 8, -1, b); for (let i = -2; i <= 2; i++) L.box(1, 1.4, .1, '#f2d98a', i * 2.2, 3.6, 3.02, b); sign(b, 'NOKIA', 0, 5.2, 3.05, 3.4, 1, '#f2e6c9', '#3a2a1c');
    for (const x of [-11, -8, 8, 11]) L.pine(x, -3 + Math.abs(x) * .1, 1.2, s); L.water(30, 4, 0, 4, s, '#5a8fb8');
    const rolls = []; for (let i = 0; i < 3; i++) { const r = L.cyl(.6, .6, 1.6, 16, '#f6f0dc', -2 + i * 2, .6, 1.2, s); r.rotation.z = PI / 2; rolls.push(r); }
    const ft = T.fab - T.fin;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 9, 24], [0, 3, -4]], [ft, [0, 5, 15], [0, 3, -3]], [5, [0, 4, 11], [0, 2.4, -1]]], lt); rolls.forEach((r, i) => pop(r, lt, ft + .3 + i * .15, .25)); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇫🇮 FINLANDIA · 1865', style: 'font-size:56px' }, { k: 'pill', t0: T.fab - T.fin, y: 400, text: '📄 FÁBRICA DE PAPEL' }], [{ t: .1, type: 'whoosh' }, { t: T.fab - T.fin, type: 'pop' }]);

  // 3. Botas de caucho y cables
  S('botas', T.desp, () => {
    const st = L.stage({ sky: '#e9e2d4', ground: '#cfc6b6', fog: false, hemi: 2.2 }); const s = st.scene;
    const boots = []; for (let i = 0; i < 2; i++) { const g = L.group(-1.6 + i * 1, 0, 0, s); L.box(.6, 1.6, .7, '#1f1f1f', 0, .8, 0, g); L.box(.6, .4, 1.3, '#1f1f1f', 0, .2, .3, g); L.box(.62, .15, .72, '#c0392b', 0, 1.5, 0, g); boots.push(g); }
    const spool = L.group(2, 1.2, 0, s); const a = L.cyl(1.2, 1.2, .2, 20, '#8a5a3b', 0, 0, -.6, spool); a.rotation.x = PI / 2; const b2 = L.cyl(1.2, 1.2, .2, 20, '#8a5a3b', 0, 0, .6, spool); b2.rotation.x = PI / 2; const c = L.cyl(.8, .8, 1.1, 20, '#e67e22', 0, 0, 0, spool); c.rotation.x = PI / 2;
    return pack(st, lt => { L.camPath(st.cam, [[0, [.3, 4, 12], [.3, 1.2, 0]], [2.3, [.3, 3.6, 11], [.3, 1.2, 0]]], lt); boots.forEach((g, i) => pop(g, lt, .2 + i * .15)); pop(spool, lt, T.desp ? (12.4 - 11) : 1.3); spool.rotation.z = lt * 2; });
  }, [{ k: 'pill', t0: .2, y: 400, text: '👢 BOTAS · 🔌 CABLES' }], [{ t: .2, type: 'pop' }, { t: 1.4, type: 'pop' }]);

  // 4. Años 90: apuesta todo a los celulares → éxito
  S('apuesta', T.pero, () => {
    const st = office(); const s = st.scene; L.table(0, 0, 5, 2, s); const c = put(ceo(), 0, -1.8, 0, s); const ph = brick(s, .8); ph.position.set(0, 4.7, -1.6);
    const ex = [0, 1].map(i => put(exec(i), i ? 3 : -3, -1, i ? -.4 : .4, s)); const ct = T.celus - T.pero, st2 = T.salio - T.pero;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 10], [0, 3, 0]], [ct, [0, 3.8, 7.5], [0, 2.8, 0]], [5, [0, 4.2, 9], [0, 3, 0]]], lt); pop(ph, lt, ct - .2); ph.rotation.y = lt * 1.5; c.update(lt, { mood: lt > st2 ? 'proud' : 'smug', talk: lt < ct, seed: 1 }); c.pose(lt > ct ? { rx: -2.6, lx: -2.6 } : {}); ex.forEach((e, i) => e.update(lt, { mood: lt > st2 ? 'laugh' : 'neutral', laugh: lt > st2, seed: i })); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '📅 LOS AÑOS 90' }, { k: 'card', t0: T.celus - T.pero, y: 520, text: '📱 TODO', sub: 'A LOS CELULARES' }, { k: 'stamp', t0: T.salio - T.pero + .2, y: 1080, text: '¡ÉXITO!', rot: -8 }], [{ t: .1, type: 'tick' }, { t: T.celus - T.pero, type: 'ding' }, { t: T.salio - T.pero + .2, type: 'thud' }]);

  // 5. El 3310: se cae y no se rompe
  S('irrompible', T.saco, () => {
    const st = dark('#20304f', '#7a7f88'); const s = st.scene; const ph = brick(s, 1.6); const rt = T.rompia - T.saco;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 11], [0, 2, 0]], [rt, [1.5, 3.6, 6.5], [0, .4, 0]], [4, [-1.5, 3.6, 7], [0, .4, 0]]], lt, Math.abs(lt - rt) < .25 ? .15 : 0); const u = lt - (rt - .6); if (u < 0) { ph.position.set(0, 4, 0); ph.rotation.set(0, lt, 0); } else { const k = Math.max(0, .6 - u); const b = u > .6 ? Math.abs(Math.sin((u - .6) * 8)) * Math.max(0, .8 - (u - .6)) : 0; ph.position.set(0, .2 + k / .6 * 3.8 + b, 0); ph.rotation.set(-PI / 2 * Math.min(1, u / .6), 0, 0); } });
  }, [{ k: 'tag', t0: .2, y: 250, text: '📱 EL 3310' }, { k: 'pill', t0: T.rompia - T.saco, y: 1080, text: '💪 NO SE ROMPÍA' }], [{ t: .2, type: 'whoosh' }, { t: T.rompia - T.saco, type: 'thud' }]);

  // 6. El 1100: el más vendido de la historia — montaña de celulares
  S('vendido', T.y1100, () => {
    const st = dark('#1b2a4a', '#2a3a5f'); const s = st.scene; const ps = []; L.seed(5); for (let i = 0; i < 70; i++) { const p = brick(s, .5, ['#2c3e66', '#3a3f4a', '#1d4ea8', '#5d6470'][i % 4]); const a = L.rnd() * PI * 2, r = L.rnd() * 3.2; p.userData = { x: Math.cos(a) * r, z: Math.sin(a) * r, y: Math.max(.3, (3.4 - r) * 1.3) + L.rnd() * .4, t: i * .035, r: L.rnd() * 6 }; ps.push(p); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 11], [0, 2.4, 0]], [3.3, [0, 6, 13], [0, 2.8, 0]]], lt); ps.forEach(p => { const u = Math.max(0, lt - p.userData.t); p.visible = lt > p.userData.t; p.position.set(p.userData.x, Math.max(p.userData.y, 10 - u * u * 18), p.userData.z); p.rotation.set(p.userData.r, p.userData.r * 1.3, p.userData.r * .7); }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '📱 EL 1100' }, { k: 'card', t0: T.vendido - T.y1100, y: 520, text: '🏆 EL MÁS', sub: 'VENDIDO DE LA HISTORIA' }], [{ t: .2, type: 'pop' }, { t: T.vendido - T.y1100, type: 'ding' }]);

  // 7. 2007: rey absoluto — 4 de cada 10 personas con Nokia
  S('rey', T.en07, () => {
    const st = L.stage({ sky: '#bfe3f7', ground: '#d8d2c4', fog: false, hemi: 2.2, sun: 1.6 }); const s = st.scene; const ps = []; const phs = [];
    for (let i = 0; i < 10; i++) { const p = put(crowd(i), (i % 5 - 2) * 1.7, Math.floor(i / 5) * 2.2 - 1, 0, s); ps.push(p); if (i % 5 < 2 || i === 7 && false) { const ph = brick(p.body, .45, '#2f7bff'); ph.position.set(.5, 2.6, .6); phs.push(ph); } }
    const ct = T.cuatro - T.en07;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 14], [0, 2.6, 0]], [4.9, [0, 5.4, 12], [0, 2.6, .5]]], lt); ps.forEach((p, i) => { const has = i % 5 < 2; p.update(lt, { mood: has && lt > ct ? 'happy' : 'neutral', seed: i }); if (has) p.pose({ rx: -1.2, rf: -1 }); }); phs.forEach((ph, i) => pop(ph, lt, ct + i * .12, .25)); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '👑 2007: EL REY' }, { k: 'card', t0: T.cuatro - T.en07, y: 1060, text: '4 DE 10', sub: 'ERAN NOKIA' }], [{ t: .1, type: 'ding' }, { t: T.cuatro - T.en07, type: 'pop' }]);

  // 8. Ese mismo año: presentan un teléfono sin teclado
  S('iphone', T.peroA, () => {
    const st = dark('#0b0d14', '#151821'); const s = st.scene; const p = put(L.person({ skin: '#e3b48c', shirt: '#1a1a1a', pants: '#3a5a8a', hairStyle: 'bald', hair: '#555', glasses: true }), -1.2, 0, .3, s);
    const ph = touch(s, 1.5); ph.position.set(1.2, 3.4, 0); const spot = L.cyl(2.6, 2.6, .05, 30, L.mat('#ffffff', { emissive: '#ffffff', emissiveIntensity: .25 }), 0, .03, 0, s);
    const sn = T.sin - T.peroA;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 13], [0, 2.8, 0]], [sn, [0, 3.8, 10.5], [0, 3, 0]], [4, [.5, 3.6, 8], [.5, 3.2, 0]]], lt); p.update(lt, { mood: 'smug', talk: true, seed: 2 }); p.pose({ rx: -1.4, rf: -.5 }); pop(ph, lt, sn - .3, .4); ph.rotation.y = Math.sin(lt) * .3; });
  }, [{ k: 'pill', t0: T.sin - T.peroA, y: 400, text: '🚫 SIN TECLADO' }, { k: 'card', t0: T.iph - T.peroA, y: 1060, text: '📱 iPHONE' }], [{ t: T.sin - T.peroA, type: 'whoosh' }, { t: T.iph - T.peroA, type: 'ding' }]);

  // 9. En Nokia no lo tomaron en serio: se ríen
  S('burla', T.enN, () => {
    const st = office(); const s = st.scene; const ex = [0, 1, 2].map(i => put(exec(i), -2.4 + i * 2.4, -1.4, 0, s)); const ph = brick(ex[1].body, .3); ph.position.set(.55, 2.5, .5);
    const pt = T.pensaban - T.enN;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 11], [0, 3, 0]], [pt, [0, 4, 8.5], [0, 3.2, 0]], [6.5, [0, 3.8, 7.5], [0, 3.2, 0]]], lt); ex.forEach((e, i) => e.update(lt, { mood: 'laugh', laugh: true, seed: i })); ex[1].pose({ rx: -1.3, rf: -1 }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '😂 ¿EN SERIO?' }, { k: 'pill', t0: T.pensaban - T.enN, y: 400, text: '⌨️ ¿SIN TECLAS?' }, { k: 'stamp', t0: T.siguieron - T.enN + .3, y: 1080, text: 'LO MISMO', rot: -8 }], [{ t: .2, type: 'swish' }, { t: T.pensaban - T.enN, type: 'pop' }, { t: T.siguieron - T.enN + .3, type: 'thud' }]);

  // 10. Mientras tanto, todos pasan a pantallas táctiles
  S('tactil', T.mientras, () => {
    const st = L.stage({ sky: '#9fc9e6', ground: '#b8b8b8', sunPos: [-8, 14, 10], shadowExtent: 20 }); const s = st.scene; L.house(-9, -9, s); L.house(9, -10, s, '#dfe8ee', '#2c3e50');
    const ps = []; for (let i = 0; i < 6; i++) { const p = put(crowd(i + 1), (i % 3 - 1) * 2.6, (Math.floor(i / 3)) * 2.4 - 1, 0, s); const ph = touch(p.body, .3); ph.position.set(.55, 2.6, .5); ph.rotation.x = -.5; ps.push([p, ph]); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5, 13], [0, 2.6, 0]], [4.1, [0, 4.4, 10], [0, 2.8, 0]]], lt); ps.forEach(([p, ph], i) => { p.update(lt, { mood: 'happy', seed: i }); p.pose({ rx: -1.2, rf: -1 }); pop(ph, lt, .2 + i * .12, .25); }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '👆 TODOS A LO TÁCTIL', style: 'font-size:54px' }], [{ t: .2, type: 'whoosh' }, { t: .5, type: 'pop' }, { t: .8, type: 'pop' }]);

  // 11. Ventas se derrumban: barras que bajan
  S('ventas', T.ventas, () => {
    const st = dark('#1a1420', '#2a2030'); const s = st.scene; const hs = [6, 5.2, 4, 2.6, 1.4, .6]; const bs = hs.map((h, i) => L.box(1, 1, 1, i ? '#c0392b' : BLUE, (i - 2.5) * 1.4, 0, 0, s));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 13], [0, 3, 0]], [3.2, [0, 3.6, 11], [0, 2.6, 0]]], lt); bs.forEach((b, i) => { const k = L.ease((lt - i * .25) / .35); const h = Math.max(.01, hs[i] * k); b.scale.y = h; b.position.y = h / 2; }); });
  }, [{ k: 'card', t0: .4, y: 520, text: '📉 VENTAS', sub: 'SE DERRUMBARON' }], [{ t: .4, type: 'thud' }, { t: 1.2, type: 'tick' }, { t: 1.7, type: 'tick' }]);

  // 12. 2013: vende el negocio a Microsoft
  S('vende', T.en13, () => {
    const st = office(''); const s = st.scene; L.table(0, .6, 5, 1.6, s); const a = put(ceo(), -1.4, -.6, .5, s); const b = put(exec(2), 1.4, -.6, -.5, s); const doc = L.box(1, .05, 1.3, '#ffffff', 0, 1.67, .6, s);
    const mt = T.micro - T.en13;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.2, 10], [0, 2.8, 0]], [3.9, [0, 3.8, 8], [0, 2.8, 0]]], lt); a.update(lt, { mood: 'sad', seed: 1 }); b.update(lt, { mood: 'smug', seed: 2 }); const k = L.clamp((lt - mt) / .5); a.pose({ rx: -1.3 * k, rz: -.3 * k }); b.pose({ lx: -1.3 * k, lz: -.3 * k }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '📅 2013' }, { k: 'pill', t0: T.micro - T.en13, y: 400, text: '🤝 VENDIDO A MICROSOFT', style: 'font-size:44px' }], [{ t: .1, type: 'tick' }, { t: T.micro - T.en13, type: 'thud' }]);

  // 13. "No hicimos nada mal… pero perdimos"
  S('frase', T.sedice, () => {
    const st = dark('#10131d', '#1c2130'); const s = st.scene; const c = put(ceo(), 0, 0, 0, s); L.box(1.6, 2, .8, '#2c3e50', 0, 1, 1.1, s); L.cyl(.04, .04, .5, 6, '#333', .55, 2.2, 1.1, s); L.ball(.12, 1, '#222', .55, 2.5, 1.05, s);
    const pt = T.perdimos - T.sedice;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 8], [0, 3, 0]], [pt, [0, 3.6, 5.5], [0, 3.3, 0]], [5, [0, 3.6, 5], [0, 3.4, 0]]], lt); c.update(lt, { mood: lt > pt ? 'sad' : 'worried', talk: lt < pt + .8, seed: 3 }); });
  }, [{ k: 'tag', t0: T.noHic - T.sedice, y: 250, text: '🎤 "NADA MAL…"' }, { k: 'card', t0: T.perdimos - T.sedice, y: 1060, text: 'PERDIMOS', sub: '…DE ALGUNA FORMA' }], [{ t: T.noHic - T.sedice, type: 'swish' }, { t: T.perdimos - T.sedice, type: 'thud' }]);

  // 14. La lección: no hacer nada nuevo era el error
  S('leccion', T.problema, () => {
    const st = dark('#0d0f16', '#171a24'); const s = st.scene; const ph = brick(s, 1.4); ph.position.set(0, 1.6, 0); ph.rotation.x = -.15; const spot = L.cyl(1.8, 1.8, .05, 30, L.mat('#ffffff', { emissive: '#fff4c8', emissiveIntensity: .35 }), 0, .03, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [2.5, 3, 7], [0, 1.6, 0]], [2.6, [-2, 2.8, 6], [0, 1.6, 0]]], lt); ph.rotation.y = lt * .3; });
  }, [{ k: 'tag', t0: .2, y: 250, text: '💡 NO INNOVAR…' }, { k: 'stamp', t0: T.error - T.problema, y: 1080, text: 'EL ERROR', rot: -8 }], [{ t: .2, type: 'tick' }, { t: T.error - T.problema, type: 'thud' }]);

  // 15. Final: todo en 6 años, menos que una carrera — calendario 2007 → 2013
  S('final', T.yTodo, () => {
    const st = dark('#1b2a4a', '#2a3a5f'); const s = st.scene; const cal = L.group(0, 3, 0, s); L.box(3.4, 3.4, .3, '#ffffff', 0, 0, 0, cal); L.box(3.4, .8, .32, '#c0392b', 0, 1.3, 0, cal);
    const yrs = []; for (let y = 2007; y <= 2013; y++) { const pl = L.plane(3, 2, L.textTex(String(y), { w: 600, h: 400, fg: '#1a1a1a', bg: '#ffffff', size: 230 }), 0, -.3, .17, cal); yrs.push(pl); }
    const g = L.person({ skin: '#e3b48c', shirt: '#1a1a1a', pants: '#1a1a1a', hairStyle: 'long', hair: '#2a1c14' }); put(g, 3, 1, -.4, s); const cap = L.box(1, .1, 1, '#111', 0, 3.75, 0, g.root);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 13], [.8, 2.8, 0]], [2.6, [0, 3.6, 12], [.8, 2.8, 0]]], lt); const k = Math.min(6, Math.floor(lt / .32)); yrs.forEach((p, i) => p.visible = i === k); g.update(lt, { mood: 'shock', seed: 1 }); });
  }, [{ k: 'card', t0: 2.1, y: 1060, text: '⏳ 6 AÑOS', sub: 'MENOS QUE UNA CARRERA' }], [{ t: .3, type: 'tick' }, { t: .6, type: 'tick' }, { t: 1, type: 'tick' }, { t: 1.3, type: 'tick' }, { t: 1.6, type: 'tick' }, { t: 1.9, type: 'tick' }, { t: 2.1, type: 'ding' }]);

  return shots;
};
