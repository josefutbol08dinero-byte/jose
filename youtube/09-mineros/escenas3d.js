// Short 09 — Los 33 mineros de Chile (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const miner = i => { const P = L.person({ skin: ['#e3b48c', '#c98b5e', '#d9a47c', '#b07a52'][i % 4], shirt: ['#e67e22', '#2f6fd6', '#7f8c8d', '#d35400'][i % 4], pants: '#3a3f4a', cap: '#f6c400', hairStyle: 'short', hair: '#1c140f', beard: i % 3 === 0 ? 'rgba(40,30,20,.55)' : undefined }); L.box(.22, .16, .1, L.mat('#fff6c2', { emissive: '#fff2a0', emissiveIntensity: 1.5 }), 0, 1.15, .5, P.head); return P; };
  const urzua = () => { const P = L.person({ skin: '#d9a47c', shirt: '#2c3e50', pants: '#3a3f4a', cap: '#ffffff', hairStyle: 'short', hair: '#c9c9c9', mustache: '#9a9a9a' }); L.box(.22, .16, .1, L.mat('#fff6c2', { emissive: '#fff2a0', emissiveIntensity: 1.5 }), 0, 1.15, .5, P.head); return P; };
  const fam = i => L.person({ shirt: ['#d63031', '#2f6fd6', '#ffffff', '#f6c400', '#27a37a'][i % 5], skin: ['#e3b48c', '#c98b5e', '#d9a47c', '#f1c9a3'][i % 4], hairStyle: ['long', 'short', 'bun', 'short'][i % 4], hair: ['#1c140f', '#2a1c14', '#6b4226', '#111'][i % 4], pants: '#2c3558' });
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });

  function desert(o = {}) {
    const st = L.stage({ sky: o.sky || '#9fd3f2', ground: '#c9955f', sunPos: [-10, 18, 12], shadowExtent: o.ext || 26, sun: o.sun || 2.7, hemi: o.hemi }); const s = st.scene; L.seed(o.seed || 3);
    for (let i = 0; i < 7; i++) { const m = new THREE.Mesh(new THREE.ConeGeometry(8 + L.rnd() * 6, 6 + L.rnd() * 6, 5), L.mat(['#b5794a', '#a56a3f', '#c08657'][i % 3])); m.position.set(-40 + i * 13, 3, -40 - L.rnd() * 10); s.add(m); }
    return { st, s };
  }
  function mineEntrance(s, z = -6) { const g = L.group(0, 0, z, s); const hill = new THREE.Mesh(new THREE.ConeGeometry(14, 10, 6), L.mat('#a8703f')); hill.position.set(0, 4, -5); hill.castShadow = true; g.add(hill); L.box(4, 4, 1, '#3a2a1c', 0, 2, 1.8, g); L.box(3, 3.2, 1.2, '#0b0b0b', 0, 1.6, 2, g); L.box(4.6, .5, .6, '#7a5a3a', 0, 4.1, 2.2, g); L.plane(4, .8, L.textTex('MINA SAN JOSÉ', { w: 1024, h: 200, fg: '#fff', bg: '#7a5a3a' }), 0, 4.1, 2.52, g); return g; }
  function cave(o = {}) {
    const st = L.stage({ sky: '#120d0a', ground: '#4a3a2c', fog: false, hemi: o.hemi || .55, sun: o.sun || .45, sunPos: [2, 14, 6], shadowExtent: 12 }); const s = st.scene;
    L.box(30, 12, .5, '#3b2d22', 0, 6, -4, s); L.box(.5, 12, 20, '#33271d', -6, 6, 0, s); L.box(.5, 12, 20, '#33271d', 6, 6, 0, s); L.box(14, .5, 20, '#2c2118', 0, 6.5, 0, s);
    L.seed(o.seed || 5); for (let i = 0; i < 12; i++) L.box(.6 + L.rnd() * .8, .5 + L.rnd() * .6, .6 + L.rnd(), '#4d3c2e', (L.rnd() - .5) * 10, .3, -3 + L.rnd() * 2, s);
    const lamp = new THREE.PointLight('#ffd27a', 40, 14, 1.6); lamp.position.set(0, 4.5, 2); s.add(lamp);
    return { st, s, lamp };
  }
  // corte transversal: superficie arriba, refugio abajo
  function section(o = {}) {
    const st = L.stage({ sky: '#9fd3f2', ground: '#c9955f', fog: false, sunPos: [-6, 30, 14], shadowExtent: 30, sun: 2.4 }); const s = st.scene;
    st.scene.children.filter(c => c.isMesh && c.geometry && c.geometry.type === 'PlaneGeometry' && c.rotation.x !== 0).forEach(c => c.visible = false);
    const earth = L.box(26, 40, 4, '#8a5a35', 0, -20, 0, s); for (let i = 0; i < 6; i++) L.box(26.1, .25, 4.05, '#a06a40', 0, -3 - i * 6, 0, s);
    L.box(26, .4, 8, '#c9955f', 0, -.2, -2, s);
    const room = L.box(5, 2.4, 3, '#1c140f', 0, -32, .6, s); const glow = new THREE.PointLight('#ffd27a', 30, 8, 1.5); glow.position.set(0, -31.5, 3); s.add(glow);
    const dots = []; for (let i = 0; i < 12; i++) { const d = L.box(.3, .5, .2, '#f6c400', -2 + (i % 6) * .8, -32.6 + Math.floor(i / 6) * .7, 2.2, s); dots.push(d); }
    return { st, s, dots, room };
  }

  const T = {
    durante: at('Y durante'), chile: at('Chile, agosto'), mina: at('Mina San'), roca: at('Una roca'), sella: at('y sella'), abajo: at('Abajo,'), tienen: at('Tienen comida'), noSaben: at('y no saben'), asi: at('Así que el'), urzua: at('Luis Urzúa', 1), reparte: at('Reparte la'), atun: at('dos cucharaditas'), leche: at('un sorbo'), cada: at('cada cuarenta'),
    arriba: at('Arriba,'), campamento: at('Campamento Esperanza'), maquinas: at('Las máquinas'), fallan: at('y fallan'), hasta: at('Hasta que'), sonda: at('una sonda'), cuando: at('Cuando la'), papelito: at('un papelito'), dice: at('Dice:'), chileEntero: at('Chile entero'), pero: at('Pero sacarlos'),
    capsula: at('Construyeron una'), fenix: at('La llamaron'), octubre: at('El 13'), cientos: at('Cientos de'), ultimo: at('Y el último'), urzua2: at('Luis Urzúa', 2), sesenta: at('Sesenta y'), salieron: at('salieron los'),
  };
  const rel = (k, st) => T[k] - st;
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: corte de la tierra, 33 puntitos a 700 m
  S('gancho', 0, () => {
    const { st, s, dots } = section(); const sm = L.group(0, 0, 0, s); for (let i = 0; i < 3; i++) put(fam(i), -3 + i * 2.5, -1, 0, sm).root.scale.setScalar(.6);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, -30.5, 8], [0, -32, 0], 40], [1.9, [0, -30.8, 9.5], [0, -32, 0], 40], [3.6, [0, -14, 34], [0, -16, 0], 55]], lt); dots.forEach((d, i) => d.position.y = -32.6 + Math.floor(i / 6) * .7 + Math.abs(Math.sin(lt * 3 + i)) * .1); });
  }, [{ k: 'card', t0: .2, y: 520, text: '33 ⛏️', sub: 'ATRAPADOS' }, { k: 'tag', t0: 2.1, y: 250, text: '700 METROS ⬇️' }], [{ t: .2, type: 'thud' }, { t: 2.1, type: 'whoosh' }]);

  // 2. 17 días dados por muertos
  S('muertos', T.durante, () => {
    const { st, s } = desert(); mineEntrance(s, -8); const ps = [0, 1, 2, 3, 4].map(i => put(fam(i), -4 + i * 2, 3 + (i % 2), 0, s));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 13], [0, 3, 0]], [3, [0, 3.4, 11], [0, 3, 0]]], lt); ps.forEach((p, i) => { p.update(lt, { mood: 'sad', seed: i }); p.pose({ rx: i % 2 ? -.3 : 0 }); }); });
  }, [{ k: 'card', t0: .4, y: 520, text: '17 DÍAS', sub: 'SIN SEÑALES DE VIDA' }], [{ t: .4, type: 'ding' }]);

  // 3. Chile 2010, Mina San José, Atacama
  S('atacama', T.chile, () => {
    const { st, s } = desert({ seed: 6 }); mineEntrance(s, -4); const tr = L.car(-10, 6, '#f6c400', s, PI / 2);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-8, 8, 26], [0, 4, -4]], [4.7, [6, 5, 18], [0, 3.5, -4]]], lt); tr.position.x = -10 + lt * 3; });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇨🇱 CHILE · 2010' }, { k: 'pill', t0: rel('mina', T.chile), y: 400, text: 'DESIERTO DE ATACAMA' }], [{ t: .1, type: 'whoosh' }, { t: rel('mina', T.chile), type: 'pop' }]);

  // 4. Una roca gigante sella la salida
  S('roca', T.roca, () => {
    const { st, s } = cave({ hemi: .8, sun: .7 }); const rock = L.ball(3.2, 0, '#5a4636', 0, 14, -1, s); const dust = []; for (let i = 0; i < 16; i++) { const d = L.box(.4, .4, .4, '#6b5644', 0, 0, 0, s); d.userData.v = [(L.rnd() - .5) * 8, 3 + L.rnd() * 4, (L.rnd() - .3) * 5]; d.visible = false; dust.push(d); }
    const hit = rel('sella', T.roca) - .3;
    return pack(st, lt => { const sh = lt > hit && lt < hit + .6 ? .25 : 0; L.camPath(st.cam, [[0, [0, 3, 11], [0, 3, -1]], [3.5, [0, 2.6, 10], [0, 2.6, -1]]], lt, sh); rock.position.y = Math.max(3, 14 - Math.max(0, lt - (hit - .6)) ** 2 * 30); rock.rotation.x = lt; dust.forEach(d => { const k = lt - hit; d.visible = k > 0 && k < 1.2; if (k > 0) d.position.set(d.userData.v[0] * k, 1 + d.userData.v[1] * k - 6 * k * k, -1 + d.userData.v[2] * k); }); });
  }, [{ k: 'stamp', t0: rel('sella', T.roca), y: 330, text: 'SELLADA', rot: -8 }], [{ t: rel('sella', T.roca) - .3, type: 'crack' }, { t: rel('sella', T.roca), type: 'thud' }], true);

  // 5. Abajo, 33 en un cuarto diminuto
  S('refugio', T.abajo, () => {
    const { st, s } = cave(); const ms = []; for (let i = 0; i < 9; i++) ms.push(put(miner(i), (i % 3 - 1) * 2, -1.8 + Math.floor(i / 3) * 1.6, 0, s));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 12], [0, 2.2, 0]], [3.6, [0, 4.5, 9.5], [0, 2.4, 0]]], lt); ms.forEach((m, i) => { m.update(lt, { mood: i % 3 ? 'worried' : 'sad', seed: i }); m.root.scale.setScalar(.9); }); });
  }, [{ k: 'card', t0: .5, y: 520, text: '33 👷', sub: 'EN UN CUARTO DIMINUTO' }], [{ t: .5, type: 'pop' }]);

  // 6. Comida para dos días
  S('comida', T.tienen, () => {
    const { st, s } = cave({ seed: 7 }); L.table(0, .5, 3, 1.4, s, '#5a4636'); const cans = []; for (let i = 0; i < 4; i++) { const c = L.cyl(.25, .25, .35, 10, '#c0c6cc', -.9 + i * .6, 1.8, .5, s); cans.push(c); } const m = put(miner(1), 0, -1.3, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 6], [0, 2.2, 0]], [3.5, [0, 3.2, 5.3], [0, 2.4, 0]]], lt); m.update(lt, { mood: lt > rel('noSaben', T.tienen) ? 'worried' : 'neutral', look: lt > rel('noSaben', T.tienen) ? Math.sin(lt * 2) * .5 : 0, seed: 3 }); });
  }, [{ k: 'card', t0: .3, y: 1040, text: '🥫 2 DÍAS', sub: 'DE COMIDA' }, { k: 'tag', t0: rel('noSaben', T.tienen) + .3, y: 250, text: '¿NOS BUSCAN?', style: 'background:#111' }], [{ t: .3, type: 'pop' }, { t: rel('noSaben', T.tienen) + .3, type: 'swish' }]);

  // 7. Luis Urzúa toma el control
  S('urzua', T.asi, () => {
    const { st, s } = cave({ seed: 8 }); const u = put(urzua(), 0, 0, 0, s); const ms = [put(miner(0), -2.4, -1.5, .3, s), put(miner(2), 2.4, -1.5, -.3, s)];
    return pack(st, lt => { L.camPath(st.cam, [[0, [-2, 3.3, 8], [0, 3, 0]], [3, [.5, 3.3, 6.5], [0, 3.1, 0]]], lt); u.pose(lt > 1.8 ? { rx: -2.4, rz: .2 } : {}); u.update(lt, { mood: 'proud', talk: lt > 1.8, seed: 10 }); ms.forEach((m, i) => m.update(lt, { seed: i, look: (i ? 1 : -1) * .4 })); });
  }, [{ k: 'pill', t0: rel('urzua', T.asi), y: 400, text: '👷 LUIS URZÚA, EL JEFE' }], [{ t: rel('urzua', T.asi), type: 'pop' }]);

  // 8. Ración: 2 cucharaditas de atún + sorbo de leche cada 48 h
  S('racion', T.reparte, () => {
    const { st, s } = cave({ seed: 9 }); L.table(0, 0, 4, 1.8, s, '#5a4636'); const can = L.cyl(.4, .4, .4, 12, '#c0c6cc', -.8, 1.8, 0, s); const sp = L.box(.12, .05, .9, '#d0d0d0', .2, 1.75, .2, s); sp.rotation.y = .5; const milk = L.box(.4, .7, .4, '#ffffff', 1, 1.95, 0, s); const tuna = L.ball(.12, 0, '#d9b38c', .3, 1.82, .5, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 4.5], [0, 1.7, 0]], [4.4, [.8, 3.4, 3.6], [0, 1.7, 0]]], lt); tuna.visible = lt > rel('atun', T.reparte); });
  }, [{ k: 'pill', t0: rel('atun', T.reparte), y: 400, text: '🥄 2 CUCHARADITAS' }, { k: 'pill', t0: rel('leche', T.reparte), y: 490, text: '🥛 1 SORBO DE LECHE' }, { k: 'card', t0: rel('cada', T.reparte) + .3, y: 1040, text: '⏱️ CADA 48 H' }], [{ t: rel('atun', T.reparte), type: 'pop' }, { t: rel('leche', T.reparte), type: 'pop' }, { t: rel('cada', T.reparte) + .3, type: 'ding' }]);

  // 9. Campamento Esperanza
  S('campamento', T.arriba, () => {
    const { st, s } = desert({ seed: 9, sky: '#f0b26b', sun: 2 }); mineEntrance(s, -12); const tents = []; for (let i = 0; i < 5; i++) { const t = new THREE.Mesh(new THREE.ConeGeometry(1.6, 2, 4), L.mat(['#2f6fd6', '#d63031', '#f6c400', '#27a37a', '#ffffff'][i])); t.position.set(-8 + i * 4, 1, -2 - (i % 2) * 2); t.rotation.y = PI / 4; t.castShadow = true; s.add(t); }
    const fl = []; for (let i = 0; i < 6; i++) fl.push(put(fam(i), -5 + i * 2, 2.5 + (i % 2), 0, s));
    const flag = L.plane(1.6, 1, L.textTex('', { w: 300, h: 200, draw: g => { g.fillStyle = '#fff'; g.fillRect(0, 0, 300, 100); g.fillStyle = '#d52b1e'; g.fillRect(0, 100, 300, 100); g.fillStyle = '#0039a6'; g.fillRect(0, 0, 100, 100); g.fillStyle = '#fff'; g.font = '80px Mont'; g.fillText('★', 18, 80); } }), 0, 0, 0, s); L.cyl(.05, .05, 3.5, 6, '#ddd', -1, 1.75, 3.5, s); flag.position.set(-.2, 3.1, 3.5);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-3, 4, 15], [0, 2.4, 0]], [4.4, [3, 3.8, 13], [0, 2.4, 0]]], lt); fl.forEach((p, i) => p.update(lt, { mood: 'worried', seed: i, talk: i % 2 === 0 })); flag.rotation.y = Math.sin(lt * 3) * .2; });
  }, [{ k: 'tag', t0: rel('campamento', T.arriba), y: 250, text: '⛺ CAMPAMENTO ESPERANZA' , style: 'font-size:54px' }], [{ t: rel('campamento', T.arriba), type: 'pop' }]);

  // 10. Las máquinas perforan y fallan
  S('perforan', T.maquinas, () => {
    const { st, s } = desert({ seed: 10 }); const rig = L.group(0, 0, 0, s); L.box(3, 1, 3, '#d35400', 0, .5, 0, rig); L.box(.5, 8, .5, '#f6c400', 0, 5, 0, rig); L.box(1.6, .4, 1.6, '#f6c400', 0, 9, 0, rig); const bit = L.cyl(.18, .05, 3, 8, '#9aa3ad', 0, 2.5, 1.6, rig);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-4, 4, 13], [0, 4, 0]], [2.5, [3, 3.5, 12], [0, 4, 0]]], lt, .05); bit.rotation.y = lt * 20; bit.position.y = 2.5 - (lt % 1.2) * 1.5; });
  }, [{ k: 'stamp', t0: rel('fallan', T.maquinas), y: 330, text: 'FALLA', rot: -10, t1: rel('fallan', T.maquinas) + .7 }, { k: 'stamp', t0: rel('fallan', T.maquinas) + .8, y: 560, text: 'FALLA', rot: 8 }], [{ t: rel('fallan', T.maquinas), type: 'thud' }, { t: rel('fallan', T.maquinas) + .8, type: 'thud' }]);

  // 11. Día 17: la sonda llega
  S('sonda', T.hasta, () => {
    const { st, s } = cave({ seed: 11, hemi: 1.3, sun: .8 }); const bit = L.cyl(.3, .1, 6, 8, '#9aa3ad', 0, 9, 0, s); const ms = [put(miner(0), -1.5, 1.5, .5, s), put(miner(3), 1.5, 1.5, -.5, s)]; const arrive = rel('sonda', T.hasta) + .6;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 10], [0, 3.5, 0]], [2.9, [0, 2.8, 8], [0, 3.6, 0]]], lt, lt > arrive && lt < arrive + .4 ? .12 : 0); bit.position.y = Math.max(5.4, 9 - Math.max(0, lt - arrive + .5) * 7); bit.rotation.y = lt * 15; ms.forEach((m, i) => { const ok = lt > arrive; m.pose(ok ? { rx: -2.8, lx: -2.8 } : {}); m.update(lt, { mood: ok ? 'laugh' : 'worried', seed: i + 2 }); }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'DÍA 17' }, { k: 'card', t0: rel('sonda', T.hasta) + .6, y: 520, text: '¡LLEGÓ! 🔩' }], [{ t: .2, type: 'pop' }, { t: rel('sonda', T.hasta) + .6, type: 'crack' }], true);

  // 12. el papelito
  S('papelito', T.cuando, () => {
    const st = L.stage({ sky: '#f0e0c0', ground: '#c9955f', fog: false, sunPos: [3, 12, 8], shadowExtent: 8 }); const s = st.scene; const bit = L.cyl(.3, .1, 4, 8, '#9aa3ad', 0, 2, 0, s);
    const note = L.plane(2.6, 1.4, L.textTex('', { w: 640, h: 340, draw: g => { g.fillStyle = '#fffbe9'; g.fillRect(0, 0, 640, 340); g.fillStyle = '#c0392b'; g.font = '700 54px Mont'; g.textAlign = 'center'; g.fillText('ESTAMOS BIEN', 320, 120); g.fillText('EN EL REFUGIO', 320, 190); g.fillText('LOS 33', 320, 260); } }), 0, 3.4, .35, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 9], [0, 2.6, 0]], [3.4, [0, 3.4, 4.3], [0, 3.4, 0]]], lt); const k = L.clamp((lt - rel('papelito', T.cuando)) / .4); note.scale.setScalar(Math.max(.001, L.back(k))); note.rotation.z = Math.sin(lt * 2) * .05; });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'UN PAPELITO 📝' }], [{ t: rel('papelito', T.cuando), type: 'swish' }]);

  // 13. "Estamos bien en el refugio los 33" — gran letrero
  S('mensaje', T.dice, () => {
    const st = L.stage({ sky: '#fffbe9', ground: '#fffbe9', fog: false }); const s = st.scene;
    const note = L.plane(4.4, 2.4, L.textTex('', { w: 880, h: 480, draw: g => { g.fillStyle = '#fffbe9'; g.fillRect(0, 0, 880, 480); g.fillStyle = '#c0392b'; g.font = '700 78px Mont'; g.textAlign = 'center'; g.fillText('ESTAMOS BIEN', 440, 150); g.fillText('EN EL REFUGIO', 440, 260); g.font = '900 120px Mont'; g.fillText('LOS 33', 440, 400); } }), 0, 3, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 10], [0, 3, 0]], [2.6, [0, 3, 8.6], [0, 3, 0]]], lt); note.rotation.z = Math.sin(lt * 1.5) * .03; });
  }, [], [{ t: .2, type: 'ding' }]);

  // 14. Chile explota de alegría
  S('alegria', T.chileEntero, () => {
    const { st, s } = desert({ seed: 12 }); const ps = []; for (let i = 0; i < 9; i++) ps.push(put(fam(i), (i % 5 - 2) * 1.8 + (i > 4 ? .9 : 0), i > 4 ? -1.6 : .4, 0, s));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.2, 10], [0, 2.6, 0]], [1.8, [0, 3, 9], [0, 2.6, 0]]], lt); ps.forEach((p, i) => { p.pose({ rx: -2.8 + Math.sin(lt * 9 + i) * .2, lx: -2.8 + Math.cos(lt * 9 + i) * .2 }); p.update(lt, { mood: 'laugh', seed: i }); p.root.position.y = Math.abs(Math.sin(lt * 7 + i)) * .3; }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇨🇱 ¡ESTÁN VIVOS!' }], [{ t: .1, type: 'ding' }]);

  // 15. casi dos meses más
  S('meses', T.pero, () => {
    const st = L.stage({ sky: '#1d2438', ground: '#1d2438', fog: false, hemi: 1.4 }); const s = st.scene; const cal = L.plane(3, 3.4, L.textTex('', { w: 512, h: 580, draw: g => { g.fillStyle = '#fff'; g.fillRect(0, 0, 512, 580); g.fillStyle = '#d63031'; g.fillRect(0, 0, 512, 130); g.fillStyle = '#fff'; g.font = '900 70px Mont'; g.textAlign = 'center'; g.fillText('+ 52 DÍAS', 256, 92); g.fillStyle = '#333'; g.font = '700 36px Mont'; for (let i = 0; i < 28; i++) g.fillText(String(i + 1), 50 + (i % 7) * 68, 200 + Math.floor(i / 7) * 95); } }), 0, 3, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 8], [0, 3, 0]], [2.2, [0, 3, 6.5], [0, 3, 0]]], lt); cal.rotation.y = Math.sin(lt) * .2; });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'CASI 2 MESES MÁS', style: 'background:#111' }], [{ t: .2, type: 'tick' }, { t: .6, type: 'tick' }, { t: 1, type: 'tick' }]);

  // 16. cápsula Fénix
  S('fenix', T.capsula, () => {
    const { st, s } = desert({ seed: 13 }); const cap = L.group(0, 0, 0, s); L.cyl(.55, .55, 3.4, 12, '#ffffff', 0, 2, 0, cap); L.cyl(.57, .57, .35, 12, '#d52b1e', 0, 1.1, 0, cap); L.cyl(.57, .57, .35, 12, '#0039a6', 0, 2.9, 0, cap); L.cyl(.25, .55, .5, 12, '#9aa3ad', 0, 3.95, 0, cap); L.cyl(.05, .05, 3, 6, '#555', 0, 5.6, 0, cap);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-3, 3, 9], [0, 2.4, 0]], [4.5, [2.5, 2.6, 7], [0, 2.4, 0]]], lt); cap.rotation.y = lt * .6; });
  }, [{ k: 'tag', t0: .3, y: 250, text: 'CABÍA 1 HOMBRE' }, { k: 'pill', t0: rel('fenix', T.capsula), y: 400, text: '🔥 FÉNIX' }], [{ t: .3, type: 'pop' }, { t: rel('fenix', T.capsula), type: 'ding' }]);

  // 17. 13 de octubre: suben uno por uno (corte)
  S('suben', T.octubre, () => {
    const { st, s } = section(); const shaft = L.box(.8, 32, 4.1, '#2a1c14', 0, -16, .05, s); const cap = L.cyl(.4, .4, 1.6, 10, '#ffffff', 0, -31, 2.2, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, -18, 40], [0, -16, 0], 55], [2.5, [0, -14, 38], [0, -15, 0], 55]], lt); cap.position.y = -31 + ((lt * 18) % 31); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '13 DE OCTUBRE' }, { k: 'card', t0: rel('octubre', T.octubre) + 1.2, y: 520, text: '1 X 1 ⬆️' }], [{ t: .2, type: 'pop' }, { t: 1.4, type: 'whoosh' }]);

  // 18. cientos de millones lo vieron en vivo
  S('tv', T.cientos, () => {
    const st = L.stage({ sky: '#2c2f3a', ground: '#5a4a3a', fog: false, sunPos: [3, 12, 8], hemi: 1.6 }); const s = st.scene; L.box(30, 12, .4, '#e0d6c4', 0, 6, -4, s);
    const tvs = []; for (let i = 0; i < 6; i++) { const g = L.group((i % 3 - 1) * 3, 2 + Math.floor(i / 3) * 2.4, -2, s); L.box(2.6, 1.8, .4, '#222', 0, 0, 0, g); L.plane(2.3, 1.5, L.textTex('', { w: 400, h: 260, draw: q => { q.fillStyle = '#c9955f'; q.fillRect(0, 0, 400, 260); q.fillStyle = '#fff'; q.fillRect(170, 40, 60, 160); q.fillStyle = '#d52b1e'; q.fillRect(170, 150, 60, 20); q.fillStyle = '#d00'; q.font = '900 30px Mont'; q.fillText('● EN VIVO', 14, 36); } }), 0, 0, .21, g); tvs.push(g); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.2, 9], [0, 3.2, 0]], [3, [0, 3.2, 11], [0, 3.2, 0]]], lt); tvs.forEach((g, i) => g.scale.setScalar(Math.max(.001, L.back(L.clamp((lt - i * .12) / .25))))); });
  }, [{ k: 'card', t0: .5, y: 1040, text: '📺 EN VIVO', sub: 'CIENTOS DE MILLONES' }], [{ t: .2, type: 'pop' }, { t: .5, type: 'ding' }]);

  // 19. el último en salir: el jefe
  S('ultimo', T.ultimo, () => {
    const { st, s } = desert({ seed: 14, sky: '#1d2b4a', sun: 1.3, hemi: 1.2 }); const cap = L.group(0, 0, 0, s); L.cyl(.55, .55, 3.4, 12, '#ffffff', 0, 2, -1.5, cap); const u = put(urzua(), 0, .8, 0, s); const ps = [0, 1, 2, 3].map(i => put(fam(i), (i < 2 ? -1 : 1) * (2.2 + (i % 2) * 1.6), 1.6, (i < 2 ? .6 : -.6), s));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.2, 9], [0, 2.8, 0]], [2.8, [0, 3.1, 7.5], [0, 3, 0]]], lt); u.pose({ rx: -2.7, lx: -2.7 }); u.update(lt, { mood: 'happy', seed: 20 }); ps.forEach((p, i) => { p.pose({ rx: -2.6 + Math.sin(lt * 8 + i) * .2 }); p.update(lt, { mood: 'laugh', seed: i }); }); });
  }, [{ k: 'pill', t0: rel('urzua2', T.ultimo), y: 400, text: '👷 LUIS URZÚA · EL ÚLTIMO' }], [{ t: rel('urzua2', T.ultimo), type: 'ding' }]);

  // 20. 69 días después: los 33
  S('final', T.sesenta, () => {
    const { st, s } = desert({ seed: 15, sky: '#f2a65a', sun: 1.9 }); const ms = []; for (let i = 0; i < 11; i++) ms.push(put(miner(i), (i % 6 - 2.5) * 1.5 + (i > 5 ? .75 : 0), i > 5 ? -1.6 : .4, 0, s));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 9], [0, 2.8, 0]], [3.4, [0, 6, 17], [0, 2.4, 0]]], lt); ms.forEach((m, i) => { m.pose({ rx: -2.6 + Math.sin(lt * 6 + i) * .2 }); m.update(lt, { mood: 'laugh', seed: i }); }); });
  }, [{ k: 'card', t0: .3, y: 520, text: '69 DÍAS' }, { k: 'tag', t0: rel('salieron', T.sesenta), y: 250, text: '✅ LOS 33 VIVOS' }], [{ t: .3, type: 'ding' }, { t: rel('salieron', T.sesenta), type: 'ding' }]);

  return shots;
};
