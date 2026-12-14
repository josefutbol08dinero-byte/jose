// Short 04 — Netflix vs Blockbuster (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  // ---------- reparto ----------
  const cast = {
    reed: () => L.person({ skin: '#eab995', shirt: '#2f6fc0', pants: '#3a3d4a', hair: '#5b4a40', hairStyle: 'short' }),
    marc: () => L.person({ skin: '#f1c9a3', shirt: '#4f8f4a', pants: '#2c3558', hair: '#7a4a26', glasses: true, beard: '#7a4a26' }),
    ceo: () => L.person({ skin: '#efc39d', suit: '#1e2945', tie: '#d03a2f', pants: '#1e2945', hair: '#c9c9c9', hairStyle: 'short' }),
    clerk: () => L.person({ skin: '#c98b5e', shirt: '#1f4fa8', pants: '#2b2b33', hair: '#1b1410', hairStyle: 'long', sleeves: 'short' }),
    guest: i => {
      const sh = ['#e5533d', '#f2c230', '#8e5bd1', '#27a37a', '#ef6aa0', '#f08a24', '#4a90e2', '#c0392b'], sk = ['#f1c9a3', '#c98b5e', '#8d5a3b', '#e3b48c', '#f6d2b5'];
      const hs = ['short', 'long', 'bald', 'bun', 'short'], hc = ['#2a1c14', '#6b4226', '#111', '#a0522d', '#d9b26f'];
      return L.person({ shirt: sh[i % sh.length], skin: sk[(i * 3) % sk.length], hairStyle: hs[(i * 2) % hs.length], hair: hc[(i * 7) % hc.length], pants: i % 2 ? '#2c3558' : '#4b3b2f', sleeves: i % 3 ? 'long' : 'short' });
    },
  };
  const face = (P, x, z, ry = 0) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; return P; };

  // ---------- escenarios ----------
  function skyline() {
    return L.textTex('', { w: 1024, h: 512, draw: (g, c) => {
      const gr = g.createLinearGradient(0, 0, 0, c.height); gr.addColorStop(0, '#7fc0ef'); gr.addColorStop(1, '#d6ecfa'); g.fillStyle = gr; g.fillRect(0, 0, c.width, c.height);
      L.seed(3); for (let x = 0; x < c.width; x += 70 + L.rnd() * 40) { const h = 140 + L.rnd() * 300, w = 60 + L.rnd() * 50; g.fillStyle = ['#8aa0b8', '#9fb3c8', '#7890a8'][(L.rnd() * 3) | 0]; g.fillRect(x, c.height - h, w, h); g.fillStyle = 'rgba(255,255,255,.5)'; for (let yy = c.height - h + 16; yy < c.height - 10; yy += 26) for (let xx = x + 8; xx < x + w - 10; xx += 18) g.fillRect(xx, yy, 9, 12); }
    } });
  }
  function boardroom() {
    const st = L.stage({ sky: '#e9dcc6', ground: '#7c879a', fog: false, sunPos: [6, 16, 12], hemi: 2.3, shadowExtent: 14 });
    const s = st.scene;
    L.box(40, 14, .4, '#efe3cc', 0, 7, -9, s); L.box(.4, 14, 30, '#e6d7bc', -9, 7, 0, s); L.box(.4, 14, 30, '#e6d7bc', 9, 7, 0, s);
    L.plane(12, 6, skyline(), 0, 5.2, -8.75, s, { glow: .5 }); L.box(12.4, .3, .4, '#fff', 0, 2.1, -8.7, s); L.box(12.4, .3, .4, '#fff', 0, 8.3, -8.7, s);
    const tbl = L.table(0, -.5, 3.4, 10, s, '#6b4128');
    for (const z of [-3.5, -1, 1.5]) { L.chair(-2.4, z, s, PI / 2); L.chair(2.4, z, s, -PI / 2); }
    const pot = L.group(-7.5, 0, -7.5, s); L.cyl(.6, .45, 1.2, 8, '#b85c38', 0, .6, 0, pot); L.ball(1.2, 0, '#3f8f3a', 0, 2.1, 0, pot);
    const folder = L.group(0, 1.64, 3.2, s); L.box(1.2, .06, 1.6, '#d81f26', 0, 0, 0, folder); const lbl = L.plane(1.1, .3, L.textTex('NETFLIX', { w: 512, h: 128, fg: '#fff', bg: '#d81f26' }), 0, .04, 0, folder); lbl.rotation.x = -PI / 2;
    const ceo = face(cast.ceo(), 0, -6.4, 0); s.add(ceo.root);
    const reed = face(cast.reed(), -.9, 5.6, PI); s.add(reed.root);
    const marc = face(cast.marc(), .95, 5.9, PI); s.add(marc.root);
    return { st, s, ceo, reed, marc, folder };
  }
  function storeExt(o = {}) {
    const night = o.night, dusk = o.dusk;
    const st = L.stage({ sky: night ? '#16203d' : dusk ? '#f4a77a' : '#8ec9f2', fogColor: night ? '#16203d' : dusk ? '#f6c39e' : '#c4e4f8', ground: o.forest ? '#5f8f4a' : '#8bc46a', hemi: night ? .55 : 2.0, hemiSky: night ? '#6d7fc4' : '#ffffff', sun: night ? .35 : dusk ? 1.8 : 2.6, sunColor: dusk ? '#ffb37a' : night ? '#8ea2ff' : '#fff3df', sunPos: [-10, 14, 12], shadowExtent: 22 });
    const s = st.scene;
    L.box(34, .06, 16, night ? '#3b3f48' : '#5d636e', 0, .03, 7, s);
    for (let i = -6; i <= 6; i++) if (i) L.box(.15, .02, 4, '#f4f4f4', i * 2.6, .07, 8.5, s);
    L.box(34, .25, 2.2, '#cfcac0', 0, .12, .6, s);
    const store = L.store(s, { lit: o.lit, w: 16, h: 6.5, d: 10 });
    if (o.lit && night) { const pl = new THREE.PointLight('#ffcf80', 60, 30, 1.6); pl.position.set(0, 4, 4); s.add(pl); }
    if (o.boards) { for (const [a, y] of [[.5, 1.0], [-.45, 1.9], [.3, 2.6]]) { const b = L.box(2.6, .3, .12, '#a2784d', 0, y, .2, s); b.rotation.z = a; } }
    if (o.forest) { L.seed(5); for (let i = 0; i < 26; i++) { const x = (L.rnd() - .5) * 60, z = -6 - L.rnd() * 30; if (Math.abs(x) > 9 || z < -14) L.pine(x, z, 1.2 + L.rnd() * .8, s); } for (const x of [-12, -15, 12, 15]) L.pine(x, 2, 1.4, s); }
    else { L.tree(-11, 1.5, 1.1, s); L.tree(11.5, 2, 1, s); L.tree(-15, -3, 1.3, s); L.tree(16, -4, 1.2, s); }
    if (!night) { L.seed(9); L.clouds(s, 6, 20, 70, -45); }
    if (o.cars !== false) { L.car(-6, 8.5, '#e74c3c', s); L.car(6.8, 8.6, '#f2c230', s); if (!o.empty) L.car(-1.2, 8.4, '#8fd0f0', s); }
    return { st, s, store };
  }
  function interior(o = {}) {
    const st = L.stage({ sky: '#f2ede2', ground: '#d9cfbd', fog: false, sunPos: [4, 16, 10], hemi: o.dim ? 1.0 : 2.3, sun: o.dim ? 1.0 : 2.2, shadowExtent: 14 });
    const s = st.scene;
    for (let x = -10; x <= 10; x += 2) for (let z = -8; z <= 10; z += 2) if (((x + z) / 2) % 2 === 0) L.box(2, .02, 2, '#cbbfa8', x + 1, .01, z + 1, s);
    L.box(40, 12, .4, '#2a5bb8', 0, 6, -8, s); L.box(40, 1.2, .5, '#ffd200', 0, 7.2, -7.7, s);
    L.seed(o.seed || 4);
    L.shelf(-4.5, -6.9, 7, s); L.shelf(4.5, -6.9, 7, s);
    L.shelf(-8.6, -2, 6, s, PI / 2, 4);
    const counter = L.group(3.2, 0, 1.2, s); L.box(5, 1.6, 1.4, '#1f4fa8', 0, .8, 0, counter); L.box(5.2, .14, 1.6, '#f2f2f2', 0, 1.67, 0, counter); L.box(.8, .5, .6, '#333', 1.2, 2, -.1, counter); L.box(.7, .35, .05, '#9be39b', 1.2, 2.15, .21, counter);
    const signT = L.textTex('BLOCKBUSTER', { w: 1024, h: 200, fg: '#1f3f99', bg: '#ffd200' }); L.plane(6, 1.17, signT, 0, 7.2, -7.43, s);
    return { st, s, counter };
  }
  function studio(bg = '#ffe6a6', floor = '#f4dcae') { const st = L.stage({ sky: bg, ground: floor, fog: false, sunPos: [-6, 14, 10], shadowExtent: 16 }); return { st, s: st.scene }; }
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });

  // ---------- tiempos ----------
  const T = {
    hook: 0, por50: at('por 50 millones'), rio: at('Y Blockbuster se'), diez: at('Diez años'), quiebra1: at('quiebra'),
    noventa: at('Para entender'), viernes: at('Cada viernes'), nueve: at('Tenía más'), truco: at('Pero su negocio'), devolv: at('si devolvías'), multa1: at('una multa', 1),
    cientos: at('Y solo con'), cientosW: at('cientos de millones'), dia: at('Un día'), reedW: at('Reed Hastings'), cobr: at('le cobraron'), cuarenta: at('cuarenta dólares'), cuenta: at('Eso, al menos'),
    penso: at('Y pensó'), gimnasio: at('gimnasio'), pagas: at('Pagas cada'), nunca: at('nunca más'), nacio: at('Así nació'), mandaban: at('mandaban el'), sobre: at('sobre rojo'),
    perdian: at('Pero perdían'), mucho: at('Mucho'), volaron: at('Así que volaron'), dallas: at('Dallas'), oficina: at('a la oficina'), cincuenta1: at('cincuenta millones', 1),
    jefe: at('El jefe'), dijo: at('Les dijo'), noW: at('que no'), grave: at('Grave error'), internet: at('Netflix empezó'), gente: at('La gente'), y2010: at('Y en 2010'), quiebra2: at('quiebra', 2),
    hoy: at('Hoy solo'), oregon: at('Oregón'), empresa: at('Y la empresa'), cincuenta2: at('cincuenta millones', 2), miles: at('miles de veces'),
  };
  const rel = (k, start) => T[k] - start;
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov: ov.map(o => Object.assign({}, o, { t0: o.t0, t1: o.t1 })), sfx, flash });

  // 1. Gancho: la oferta en la sala de juntas
  S('oferta', T.hook, () => {
    const B = boardroom(); const { st, ceo, reed, marc, folder } = B;
    reed.pose({ rx: -.5, rz: .1 }); marc.pose({});
    return pack(st, lt => {
      L.camPath(st.cam, [[0, [4.2, 9.5, 17], [0, 2.2, -2.5]], [3.8, [3, 8.2, 14.5], [0, 2.4, -2.5]]], lt);
      folder.position.z = L.lerp(4.4, 1.2, L.ease((lt - .6) / 1.6));
      reed.update(lt, { seed: 1 }); marc.update(lt, { seed: 2 }); ceo.update(lt, { seed: 3, mood: 'smug' });
    });
  }, [{ k: 'tag', t0: .15, y: 250, text: 'AÑO 2000' }, { k: 'pill', t0: rel('hook', 0) + 2.6, y: 470, text: 'LA OFERTA' }], [{ t: .1, type: 'whoosh' }, { t: .15, type: 'pop' }, { t: 2.6, type: 'pop' }]);

  // 2. por 50 millones
  S('50M', T.por50, () => {
    const B = boardroom(); const { st, ceo, folder } = B; folder.position.z = 1.2;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.2, 3.6], [0, 1.7, .4], 34], [1.7, [0, 3.7, 2.8], [0, 1.8, .2], 34]], lt); ceo.update(lt, { mood: 'smug', seed: 3 }); });
  }, [{ k: 'card', t0: .15, y: 560, text: '$50', sub: 'MILLONES DE DÓLARES', rot: -3 }], [{ t: .15, type: 'ding' }]);

  // 3. se rió en la cara
  S('risa', T.rio, () => {
    const B = boardroom(); const { st, ceo } = B; ceo.pose({ lz: .3, rz: .3, lf: -.4, rf: -.4 });
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.3, -1.2], [0, 3.3, -6.4], 38], [2, [0, 4.1, -2.4], [0, 3.4, -6.4], 38]], lt, .015); ceo.update(lt, { mood: 'laugh', laugh: true, seed: 3 }); });
  }, [{ k: 'tag', t0: .5, y: 260, text: 'JAJAJAJA', rot: -4 }], [{ t: .5, type: 'pop' }]);

  // 4. diez años después: en quiebra
  S('quiebra1', T.diez, () => {
    const E = storeExt({ boards: true, empty: true, cars: false }); const { st } = E;
    return pack(st, lt => L.camPath(st.cam, [[0, [0, 7, 38], [0, 4.5, 0]], [2.8, [0, 6, 33], [0, 4.5, 0]]], lt));
  }, [{ k: 'tag', t0: .1, y: 250, text: '10 AÑOS DESPUÉS' }, { k: 'stamp', t0: rel('quiebra1', T.diez), y: 1150, text: 'QUIEBRA', rot: -10 }], [{ t: .1, type: 'whoosh' }, { t: rel('quiebra1', T.diez), type: 'thud' }]);

  // 5. vámonos a los noventa (noche, tienda llena de luz)
  S('noventa', T.noventa, () => {
    const E = storeExt({ night: true, lit: true }); const { st, s } = E;
    const ppl = [0, 1, 2].map(i => { const p = face(cast.guest(i), -3 + i * 2.6, 3.5 + (i % 2), 0); s.add(p.root); return p; });
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 9, 34], [0, 4, 0]], [2.9, [0, 4.5, 20], [0, 4, 0]]], lt); ppl.forEach((p, i) => { p.root.position.z = 6 - lt * .9 - i * .3; p.root.rotation.y = PI; p.update(lt, { walk: true, seed: i }); }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'AÑOS 90', style: 'background:#7b2ff7' }], [{ t: 0, type: 'whoosh' }, { t: .2, type: 'pop' }], true);

  // 6. fila de viernes
  S('fila', T.viernes, () => {
    const E = storeExt({ night: true, lit: true }); const { st, s } = E; const ppl = [];
    for (let i = 0; i < 9; i++) { const p = face(cast.guest(i + 2), 1.6 + i * 1.5 + (i % 2) * .3, 1.9 + i * .55, -PI / 2.6); s.add(p.root); ppl.push(p); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [-3.5, 4.4, 12], [7, 2.6, 4]], [3.3, [-2.5, 4.2, 10.5], [7, 2.8, 4]]], lt); ppl.forEach((p, i) => p.update(lt, { seed: i, look: Math.sin(lt * .8 + i) * .3, mood: i % 3 ? 'happy' : 'neutral' })); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'VIERNES 🍿' }], [{ t: .2, type: 'pop' }]);

  // 7. más de 9.000 tiendas
  S('9000', T.nueve, () => {
    const { st, s } = studio('#9fd8ff', '#8bc46a'); L.seed(11); L.clouds(s, 5, 26, 80, -50); const minis = [];
    for (let i = 0; i < 9; i++) for (let j = 0; j < 9; j++) {
      const g = L.group((i - 4) * 4.2, 0, (j - 6) * 4.2, s); L.box(2.6, 1.3, 1.8, '#1f4fa8', 0, .65, 0, g); L.box(2.2, .5, .1, '#ffd200', 0, 1.05, .92, g); g.userData.d = (Math.abs(i - 4) + Math.abs(j - 4)) * .06; g.scale.setScalar(0); minis.push(g);
    }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 18, 22], [0, 0, -6], 45], [1.7, [0, 26, 26], [0, 0, -8], 45]], lt); minis.forEach(g => g.scale.setScalar(L.back((lt - g.userData.d) / .35))); });
  }, [{ k: 'card', t0: rel('nueve', T.nueve) + .9, y: 470, text: '+9.000', sub: 'TIENDAS', rot: 2 }], [{ t: .1, type: 'pop' }, { t: .35, type: 'pop' }, { t: .6, type: 'pop' }, { t: 1.0, type: 'ding' }]);

  // 8. el truco
  S('truco', T.truco, () => {
    const I = interior(); const { st, s } = I; const clerk = face(cast.clerk(), 3.2, -.2, 0); s.add(clerk.root); clerk.pose({ lz: .15, rz: .15, lf: -.9, rf: -.9 });
    return pack(st, lt => { L.camPath(st.cam, [[0, [3.2, 3.8, 9], [3.2, 2.9, 0]], [2, [3.2, 3.7, 7], [3.2, 3.1, 0]]], lt); clerk.update(lt, { mood: 'smug', seed: 4 }); });
  }, [{ k: 'tag', t0: rel('truco', T.truco) + 1.2, y: 250, text: 'EL TRUCO' }], [{ t: 1.2, type: 'pop' }]);

  // 9. devolver tarde = multa
  S('multa', T.devolv, () => {
    const I = interior(); const { st, s } = I; const clerk = face(cast.clerk(), 3.2, -.2, 0); s.add(clerk.root);
    const cust = face(cast.guest(3), 1.2, 4.2, PI); s.add(cust.root); const tape = L.vhs(0, 0, 0, '#222'); s.add(tape);
    return pack(st, lt => {
      L.camPath(st.cam, [[0, [10.5, 6, 11], [2.2, 2.4, 1]], [3, [9.5, 5.5, 10], [2.4, 2.5, 1]]], lt);
      const k = L.ease(lt / 1.1); cust.root.position.set(L.lerp(-1.5, 2.2, k), 0, 2.7); cust.root.rotation.y = PI;
      tape.position.set(cust.root.position.x + .3, L.lerp(2.3, 1.98, L.ease((lt - 1) / .4)), L.lerp(2.1, 1.5, L.ease((lt - 1) / .4))); tape.rotation.x = -PI / 2;
      cust.pose({ rx: lt < 1.2 ? -1.2 : -.6 }); cust.update(lt, { walk: lt < 1.1, mood: lt > 1.9 ? 'shock' : 'neutral', seed: 5 });
      clerk.pose({ rx: lt > 1.9 ? -1.4 : 0, rz: .1 }); clerk.update(lt, { mood: lt > 1.9 ? 'smug' : 'neutral', seed: 6 });
    });
  }, [{ k: 'tag', t0: .3, y: 250, text: '¿TARDE?' }, { k: 'stamp', t0: rel('multa1', T.devolv), y: 760, text: 'MULTA', rot: -8 }], [{ t: .3, type: 'pop' }, { t: rel('multa1', T.devolv), type: 'thud' }]);

  // 10. cientos de millones al año
  S('plata', T.cientos, () => {
    const { st, s } = studio('#d9f2c4', '#bfe3a0'); const stacks = [];
    for (let i = 0; i < 46; i++) { const lvl = Math.floor(i / 9), k = i % 9; const m = L.money(((k % 3) - 1) * 1.4 + (lvl % 2) * .3, lvl * .36, (Math.floor(k / 3) - 1) * .7, s); m.rotation.y = (i * .7) % .3; m.userData.d = i * .045; m.visible = false; stacks.push(m); }
    const coins = []; for (let i = 0; i < 14; i++) { const c = L.cyl(.32, .32, .1, 12, L.mat('#f5c518', { metalness: .4, roughness: .4 }), 0, 0, 0, s); c.userData = { x: (L.rnd() - .5) * 6, z: (L.rnd() - .5) * 3, d: .5 + L.rnd() * 2 }; coins.push(c); }
    return pack(st, lt => {
      L.camPath(st.cam, [[0, [0, 3.6, 10.5], [0, 1.4, 0]], [2.9, [0, 5, 9], [0, 2.3, 0]]], lt);
      stacks.forEach(m => { const k = (lt - m.userData.d) / .18; m.visible = k > 0; m.scale.setScalar(L.back(k)); });
      coins.forEach(c => { const y = 9 - (lt - c.userData.d) * 9; c.position.set(c.userData.x, Math.max(.06, y), c.userData.z); c.rotation.x = lt * 6; });
    });
  }, [{ k: 'card', t0: rel('cientosW', T.cientos), y: 520, text: '$$$', sub: 'CIENTOS DE MILLONES AL AÑO' }], [{ t: rel('cientosW', T.cientos), type: 'ding' }, { t: .3, type: 'tick' }, { t: .6, type: 'tick' }, { t: .9, type: 'tick' }, { t: 1.2, type: 'tick' }]);

  // 11. Reed Hastings
  S('reed', T.dia, () => {
    const I = interior({ seed: 8 }); const { st, s } = I; const reed = face(cast.reed(), 0, 0, 0); s.add(reed.root); const clerk = face(cast.clerk(), 3.2, -.2, 0); s.add(clerk.root);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-1, 3.6, 13], [0, 2.4, 0]], [3, [-.4, 3.6, 8.5], [0, 2.9, 0]]], lt); reed.root.position.set(L.lerp(-6, -.2, L.ease(lt / 1.6)), 0, 2.6); reed.root.rotation.y = lt < 1.6 ? PI / 2 : L.lerp(PI / 2, 0, L.ease((lt - 1.6) / .4)); reed.update(lt, { walk: lt < 1.6, seed: 1 }); clerk.update(lt, { seed: 6 }); });
  }, [{ k: 'pill', t0: rel('reedW', T.dia), y: 520, text: 'REED HASTINGS' }], [{ t: rel('reedW', T.dia), type: 'pop' }]);

  // 12. 40 dólares
  S('40', T.cobr, () => {
    const I = interior({ seed: 8 }); const { st, s } = I; const reed = face(cast.reed(), 1.4, 3.2, 0); s.add(reed.root); reed.pose({ lz: .6, rz: .6, lf: -1.2, rf: -1.2 });
    return pack(st, lt => { L.camPath(st.cam, [[0, [1.4, 4.2, 12], [1.4, 3.2, 3]], [.5, [1.4, 3.9, 9.4], [1.4, 3.2, 3]], [3.2, [1.4, 3.9, 8.8], [1.4, 3.2, 3]]], lt, lt > rel('cuarenta', T.cobr) && lt < rel('cuarenta', T.cobr) + .3 ? .04 : 0); reed.update(lt, { mood: lt > rel('cuarenta', T.cobr) ? 'shock' : 'neutral', seed: 1 }); });
  }, [{ k: 'card', t0: rel('cuarenta', T.cobr), y: 420, text: '$40', sub: 'DE MULTA', rot: -4 }], [{ t: rel('cuarenta', T.cobr), type: 'thud' }]);

  // 13. según él
  S('segun', T.cuenta, () => {
    const I = interior({ seed: 8 }); const { st, s } = I; const reed = face(cast.reed(), 1.4, 3.2, 0); s.add(reed.root);
    return pack(st, lt => { L.camPath(st.cam, [[0, [1.4, 3.6, 8.5], [1.4, 3, 3]], [1.7, [1.4, 3.6, 8], [1.4, 3, 3]]], lt); const k = L.ease(lt / .4); reed.pose({ lz: .9 * k, rz: .9 * k, lf: -1.4 * k, rf: -1.4 * k }); reed.update(lt, { mood: 'smug', seed: 1, nod: lt < .8 }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'SEGÚN ÉL 🤷', style: 'background:#151a33' }], [{ t: .2, type: 'pop' }]);

  // gimnasio
  function gym() {
    const st = L.stage({ sky: '#e9e3d6', ground: '#4d525c', fog: false, sunPos: [5, 16, 10], hemi: 2.3, shadowExtent: 14 }); const s = st.scene;
    L.box(40, 12, .4, '#e9e3d6', 0, 6, -7, s); L.box(14, 5, .1, L.mat('#cfe3f0', { roughness: .15, metalness: .3 }), 0, 4, -6.75, s);
    const rack = L.group(-4.5, 0, -5, s); L.box(5, .15, 1, '#333', 0, 1.2, 0, rack); for (let i = 0; i < 6; i++) { const d = L.group(-2 + i * .8, 1.45, 0, rack); L.box(.12, .12, .7, '#777', 0, 0, 0, d); L.box(.3, .3, .2, '#222', 0, 0, .3, d); L.box(.3, .3, .2, '#222', 0, 0, -.3, d); }
    const tm = L.group(4.5, 0, -4, s); L.box(2, .4, 4, '#2d2d2d', 0, .2, 0, tm); L.box(1.6, .05, 3.4, '#555', 0, .43, 0, tm); L.box(.12, 2.6, .12, '#2d2d2d', -.8, 1.5, -1.8, tm); L.box(.12, 2.6, .12, '#2d2d2d', .8, 1.5, -1.8, tm); L.box(1.8, .6, .3, '#2d2d2d', 0, 2.8, -1.8, tm);
    const banner = L.textTex('GYM', { w: 512, h: 160, fg: '#fff', bg: '#e3342f' }); L.plane(4, 1.25, banner, 0, 8, -6.7, s);
    const reed = face(cast.reed(), 0, 1.5, 0); s.add(reed.root);
    const db = L.group(0, 0, 0, reed.arms[1].userData.fore); L.box(.12, .12, .9, '#777', 0, -.8, .1, db); L.box(.32, .32, .22, '#222', 0, -.8, .5, db); L.box(.32, .32, .22, '#222', 0, -.8, -.3, db);
    return { st, s, reed };
  }
  S('gimnasio', T.penso, () => {
    const G = gym(); const { st, reed } = G;
    return pack(st, lt => { L.camPath(st.cam, [[0, [3.5, 4, 10], [0, 2.8, 1]], [3.6, [-2.5, 3.8, 8.5], [0, 3, 1]]], lt); const g = rel('gimnasio', T.penso); const curl = lt > g - .6 ? (Math.sin((lt - g) * 5) * .5 + .5) : 0; reed.pose({ rz: .12, rf: -.3 - curl * 1.8, lz: .1 }); reed.update(lt, { mood: lt < g - .6 ? 'side' : 'happy', seed: 1, look: lt < g - .6 ? .3 : 0 }); });
  }, [{ k: 'tag', t0: .4, y: 250, text: '¿Y SI…?' }, { k: 'pill', t0: rel('gimnasio', T.penso), y: 470, text: 'COMO UN GIMNASIO' }], [{ t: .4, type: 'pop' }, { t: rel('gimnasio', T.penso), type: 'swish' }]);

  S('suscripcion', T.pagas, () => {
    const G = gym(); const { st, reed } = G;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 12], [0, 2.7, 1]], [2.7, [0, 4.2, 11], [0, 2.8, 1]]], lt); reed.pose({ rx: -1.3, rz: .2, rf: -.6 }); reed.update(lt, { mood: 'proud', seed: 1 }); });
  }, [{ k: 'card', t0: .15, y: 380, text: 'PAGO', sub: 'CADA MES' }, { k: 'stamp', t0: rel('nunca', T.pagas), y: 1080, text: 'SIN MULTAS', rot: -7, style: 'font-size:120px;color:#1f9d55;border-color:#1f9d55' }], [{ t: .15, type: 'ding' }, { t: rel('nunca', T.pagas), type: 'thud' }]);

  // 16. nace Netflix
  S('netflix', T.nacio, () => {
    const st = L.stage({ sky: '#141414', ground: '#2a2a2a', fog: false, hemi: 1.6, sunPos: [3, 14, 10] }); const s = st.scene;
    L.box(40, 14, .4, '#1b1b1b', 0, 7, -5, s); L.plane(8, 2, L.textTex('NETFLIX', { w: 1024, h: 256, fg: '#e50914' }), 0, 6.2, -4.75, s, { transparent: true, glow: .9 });
    const reed = face(cast.reed(), -1.1, 0, 0), marc = face(cast.marc(), 1.1, 0, 0); s.add(reed.root); s.add(marc.root);
    const conf = []; L.seed(21); for (let i = 0; i < 60; i++) { const c = L.box(.15, .02, .25, ['#e50914', '#ffd200', '#ffffff', '#4f7cff'][i % 4], 0, 0, 0, s); c.castShadow = false; c.userData = { x: (L.rnd() - .5) * 9, z: (L.rnd() - .5) * 4, v: 2 + L.rnd() * 2, r: L.rnd() * 9 }; conf.push(c); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 15], [0, 4, 0]], [1.6, [0, 4.6, 17.5], [0, 4.2, 0]]], lt); for (const P of [reed, marc]) { P.pose({ lz: 2.6, rz: 2.6 }); P.update(lt, { mood: 'happy', seed: P === reed ? 1 : 2 }); P.body.position.y = Math.abs(Math.sin(lt * 7)) * .25; } conf.forEach(c => { c.position.set(c.userData.x, 9 - lt * c.userData.v, c.userData.z); c.rotation.set(lt * c.userData.r, lt * 3, 0); }); });
  }, [], [{ t: 0, type: 'ding' }, { t: 0, type: 'whoosh' }], true);

  // 17. sobre rojo por correo
  S('correo', T.mandaban, () => {
    const E = storeExt({ cars: false }); const { st, s, store } = E; store.visible = false; L.house(0, -3, s); L.tree(-6, -2, 1, s); L.tree(6.5, -4, 1.2, s);
    const mb = L.group(2.6, 0, 3, s); L.box(.15, 1.6, .15, '#6b4226', 0, .8, 0, mb); L.box(.7, .55, 1, '#3d5a80', 0, 1.8, 0, mb); L.box(.06, .4, .06, '#e3342f', .38, 2.1, .2, mb);
    const env = L.group(0, 0, 0, s); L.box(.9, .04, .6, '#d81f26', 0, 0, 0, env); L.plane(.6, .2, L.textTex('NETFLIX', { w: 512, h: 160, fg: '#fff', bg: '#d81f26' }), 0, .03, 0, env).rotation.x = -PI / 2;
    return pack(st, lt => { L.camPath(st.cam, [[0, [12, 7, 20], [1, 3, -1]], [2.8, [8, 4.6, 13], [2, 2.2, 2]]], lt); const k = L.clamp((lt - .3) / 1.5); env.position.set(L.lerp(-8, 2.6, k), 1.85 + Math.sin(k * PI) * 3, L.lerp(8, 3.3, k)); env.rotation.set(0, k * PI * 2, Math.sin(k * PI) * .5); });
  }, [{ k: 'pill', t0: rel('sobre', T.mandaban), y: 470, text: 'DVD POR CORREO 📮' }], [{ t: .3, type: 'swish' }, { t: 1.8, type: 'pop' }]);

  // 18. perdían dinero
  S('perdidas', T.perdian, () => {
    const { st, s } = studio('#fde2dc', '#f6c9be'); const bars = [];
    [4.5, 3.8, 3.1, 2.2, 1.3].forEach((h, i) => { const b = L.box(1.1, 1, 1.1, i < 2 ? '#7bc67b' : '#e3342f', -3 + i * 1.5, 0, -3, s); b.userData.h = h; bars.push(b); });
    const reed = face(cast.reed(), -1.6, 1.5, 0), marc = face(cast.marc(), 1.6, 1.5, 0); s.add(reed.root); s.add(marc.root);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5.5, 17], [0, 2.4, -1.5]], [1.8, [0, 5.2, 15.5], [0, 2.4, -1.5]]], lt); bars.forEach((b, i) => { const k = L.back((lt - i * .12) / .35); b.scale.y = Math.max(.01, b.userData.h * k); b.position.y = b.scale.y / 2; }); reed.update(lt, { mood: 'worried', seed: 1 }); marc.update(lt, { mood: 'worried', seed: 2, shake: lt > rel('mucho', T.perdian) }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'PERDÍAN DINERO', style: 'background:#151a33' }, { k: 'stamp', t0: rel('mucho', T.perdian), y: 560, text: 'MUCHO', rot: 8 }], [{ t: .2, type: 'pop' }, { t: rel('mucho', T.perdian), type: 'thud' }]);

  // 19. vuelo a Dallas
  S('dallas', T.volaron, () => {
    const st = L.stage({ sky: '#8ec9f2', ground: '#b9d98a', fogNear: 30, fogFar: 160, sunPos: [-10, 20, 8], shadowExtent: 30 }); const s = st.scene; L.seed(31);
    for (let i = 0; i < 40; i++) L.box(6 + L.rnd() * 8, .1, 6 + L.rnd() * 8, ['#a6cf78', '#d8c48a', '#8fbf66', '#c7d98f'][i % 4], (L.rnd() - .5) * 120, .05, -L.rnd() * 120 + 20, s);
    for (let i = 0; i < 10; i++) L.cloud((L.rnd() - .5) * 60, 12 + L.rnd() * 6, -L.rnd() * 60, 1.5 + L.rnd(), s);
    const pl = L.plane3d(s);
    return pack(st, lt => { pl.position.set(L.lerp(-14, 14, lt / 1.6), 14, -4); pl.rotation.set(0, PI / 2, Math.sin(lt * 2) * .08); L.camPath(st.cam, [[0, [-4, 17, 12], [pl.position.x, 14, -4]], [1.6, [4, 16, 12], [pl.position.x, 14, -4]]], lt); });
  }, [{ k: 'tag', t0: rel('dallas', T.volaron), y: 250, text: 'DALLAS ✈️' }], [{ t: 0, type: 'whoosh' }, { t: rel('dallas', T.volaron), type: 'pop' }]);

  // 20. la oferta (contraplano)
  S('oferta2', T.oficina, () => {
    const B = boardroom(); const { st, ceo, reed, marc, folder } = B; ceo.root.position.z = -4.4; ceo.root.rotation.y = 0;
    reed.root.position.set(-.9, 0, 3.6); reed.root.rotation.y = 0; marc.root.position.set(.95, 0, 3.9); marc.root.rotation.y = 0;
    // giramos: cámara detrás del jefe mirando a los visitantes
    reed.root.rotation.y = PI; marc.root.rotation.y = PI; folder.position.z = 1.5; folder.rotation.y = PI;
    return pack(st, lt => { L.camPath(st.cam, [[0, [1.8, 6.2, -8.3], [0, 2.6, 3]], [3.8, [1.2, 5.6, -7.6], [0, 2.8, 3]]], lt); reed.pose({ rx: -.6 }); reed.update(lt, { mood: 'happy', seed: 1, talk: true }); marc.update(lt, { mood: 'happy', seed: 2 }); ceo.update(lt, { seed: 3 }); });
  }, [{ k: 'card', t0: rel('cincuenta1', T.oficina), y: 470, text: '$50', sub: 'MILLONES', rot: 3 }], [{ t: rel('cincuenta1', T.oficina), type: 'ding' }]);

  // 21. el jefe casi no aguanta la risa
  S('jefe', T.jefe, () => {
    const B = boardroom(); const { st, ceo } = B;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, -.5], [0, 3.4, -6.4], 36], [2.7, [0, 4.2, -2], [0, 3.5, -6.4], 36]], lt); ceo.pose({ rx: -2.2, rf: -1.6, rz: -.3 }); ceo.update(lt, { mood: lt > .9 ? 'laugh' : 'smug', laugh: lt > .9, seed: 3 }); });
  }, [{ k: 'pill', t0: .2, y: 470, text: 'JEFE DE BLOCKBUSTER' }], [{ t: .2, type: 'pop' }]);

  // 22. les dijo que no
  S('no', T.dijo, () => {
    const B = boardroom(); const { st, ceo } = B;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.3, -1.6], [0, 3.3, -6.4], 38], [.8, [0, 4.3, -1.8], [0, 3.3, -6.4], 38]], lt); ceo.pose({ lz: .2, rz: .2, lf: -1.5, rf: -1.5 }); ceo.update(lt, { mood: 'smug', shake: true, seed: 3 }); });
  }, [{ k: 'stamp', t0: rel('noW', T.dijo), y: 330, text: 'NO', rot: -10 }], [{ t: rel('noW', T.dijo), type: 'thud' }]);

  // 23. grave error
  S('grave', T.grave, () => {
    const B = boardroom(); const { st, ceo } = B; st.scene.background = new THREE.Color('#5a1010');
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.2, -1.6], [0, 3.4, -6.4], 40], [.9, [0, 3.9, -3.0], [0, 3.6, -6.4], 40]], lt); ceo.update(lt, { mood: 'smug', seed: 3 }); });
  }, [{ k: 'html', t0: 0, y: 960, text: '', style: 'width:1080px;height:1920px;background:radial-gradient(ellipse at center,rgba(0,0,0,0) 35%,rgba(150,0,0,.55) 100%)' }, { k: 'tag', t0: .05, y: 300, text: 'GRAVE ERROR', style: 'background:#111' }], [{ t: 0, type: 'crack' }]);

  // 24. streaming
  S('internet', T.internet, () => {
    const st = L.stage({ sky: '#f3e6d0', ground: '#c9a27a', fog: false, sunPos: [6, 14, 10], hemi: 2.2 }); const s = st.scene;
    L.box(40, 14, .4, '#f3e6d0', 0, 7, -6, s); L.box(9, .1, 5, '#d9534f', 0, .05, 1, s);
    const tv = L.group(0, 0, -5.2, s); L.box(3, 2.4, .6, '#7a5232', 0, 1.2, 0, tv); L.box(5.6, 3.2, .2, '#111', 0, 4.4, 0, tv); L.plane(5.2, 2.9, L.textTex('NETFLIX', { w: 1024, h: 576, fg: '#e50914', bg: '#0b0b0b', size: 230 }), 0, 4.4, .12, tv, { glow: .9 });
    const couch = L.group(0, 0, 3.2, s); L.box(6, 1, 2, '#3e6db5', 0, .5, 0, couch); L.box(6, 1.6, .5, '#355f9e', 0, 1.6, .9, couch); L.box(.5, 1.3, 2, '#355f9e', -3, .9, 0, couch); L.box(.5, 1.3, 2, '#355f9e', 3, .9, 0, couch);
    const fam = [cast.guest(1), cast.guest(4), cast.guest(6)].map((p, i) => { face(p, -1.8 + i * 1.8, 2.9, PI); p.root.scale.setScalar(i === 1 ? .8 : 1); p.legs.forEach(l => l.rotation.x = PI / 2); p.body.position.y = -.25; s.add(p.root); return p; });
    const wifi = []; for (let i = 0; i < 3; i++) { const m = new THREE.Mesh(new THREE.TorusGeometry(.6 + i * .5, .1, 6, 24, PI / 2), L.mat('#e50914', { emissive: '#e50914', emissiveIntensity: .6 })); m.rotation.z = PI / 4; m.position.set(0, 6.6, -5); s.add(m); wifi.push(m); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 9, 17], [0, 2.8, -2]], [2.8, [0, 8, 15], [0, 3, -2]]], lt); fam.forEach((p, i) => { p.update(lt, { seed: i }); p.legs.forEach(l => l.rotation.x = -PI / 2); p.body.position.y = -.22; p.body.position.z = -.35; }); wifi.forEach((w, i) => w.visible = ((lt * 3 - i) % 3) > 0); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'POR INTERNET' }], [{ t: .2, type: 'pop' }]);

  // 25. la gente dejó de ir
  S('vacia', T.gente, () => {
    const I = interior({ dim: true, seed: 12 }); const { st, s } = I; const clerk = face(cast.clerk(), 3.2, -.2, 0); s.add(clerk.root); clerk.pose({ lz: .05, rz: .05 });
    return pack(st, lt => { L.camPath(st.cam, [[0, [-4, 5, 13], [1.5, 2.5, -1]], [1.6, [-3, 4.6, 11.5], [1.8, 2.6, -1]]], lt); clerk.update(lt, { mood: 'sad', seed: 6, look: Math.sin(lt * 1.5) * .4 }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'VACÍO', style: 'background:#555' }], [{ t: .2, type: 'pop' }]);

  // 26. 2010: quiebra (cae el letrero)
  S('quiebra2', T.y2010, () => {
    const E = storeExt({ boards: true, empty: true, cars: false }); const { st, store } = E; const sign = store.userData.sign; const t0 = rel('quiebra2', T.y2010) - .5;
    return pack(st, lt => { L.camPath(st.cam, [[0, [6, 4.2, 22], [0, 3.6, 0]], [2.9, [2, 3.8, 18], [0, 3.6, 0]]], lt, lt > t0 + .55 && lt < t0 + .8 ? .06 : 0); const k = L.clamp((lt - t0) / .55); sign.rotation.z = -k * k * .5; sign.position.y = 6.5 * .78 - k * k * 4.4; sign.position.z = .2 + k * .8; });
  }, [{ k: 'tag', t0: .1, y: 250, text: '2010' }, { k: 'stamp', t0: rel('quiebra2', T.y2010) + .1, y: 900, text: 'QUIEBRA', rot: -10 }], [{ t: .1, type: 'pop' }, { t: rel('quiebra2', T.y2010) - .5, type: 'crack' }, { t: rel('quiebra2', T.y2010) + .05, type: 'thud' }]);

  // 27. la última tienda, en Oregón
  S('oregon', T.hoy, () => {
    const E = storeExt({ forest: true, lit: true, dusk: true, cars: true }); const { st } = E;
    return pack(st, lt => L.camPath(st.cam, [[0, [0, 16, 46], [0, 3, 0]], [3.6, [0, 7, 31], [0, 4, 0]]], lt));
  }, [{ k: 'tag', t0: .2, y: 250, text: 'LA ÚLTIMA' }, { k: 'pill', t0: rel('oregon', T.hoy), y: 470, text: '📍 BEND, OREGÓN' }], [{ t: .2, type: 'pop' }, { t: rel('oregon', T.hoy), type: 'pop' }]);

  // 28. final: 50 millones vs lo que vale hoy
  S('final', T.empresa, () => {
    const { st, s } = studio('#ffe6a6', '#f4dcae'); const case_ = L.group(-2.2, 0, 2, s); L.box(1.6, 1.1, .5, '#6b4226', 0, .55, 0, case_); L.box(.6, .15, .1, '#3d2614', 0, 1.18, 0, case_);
    L.plane(1.2, .4, L.textTex('$50M', { w: 512, h: 170, fg: '#fff', bg: '#6b4226' }), 0, .6, .26, case_);
    const tower = []; for (let i = 0; i < 120; i++) { const m = L.money(1.5 + ((i % 2) - .5) * 1.25, Math.floor(i / 2) * .36, -1, s, 1); m.userData.d = 2.6 + i * .014; m.visible = false; tower.push(m); }
    const flag = L.group(1.5, 0, -1, s); L.box(.08, 2.4, .08, '#ddd', 0, 1.2, 0, flag); L.plane(1.6, .8, L.textTex('NETFLIX', { w: 512, h: 256, fg: '#e50914', bg: '#000' }), .84, 2, 0, flag);
    const ceo = face(cast.ceo(), -3.6, 2.6, .3); s.add(ceo.root);
    return pack(st, lt => {
      const top = 60 * .36; tower.forEach(m => { const k = (lt - m.userData.d) / .12; m.visible = k > 0; m.scale.setScalar(L.back(k)); });
      const vis = tower.filter(m => m.visible).length; flag.position.y = Math.ceil(vis / 2) * .36;
      const up = L.inout((lt - 2.6) / 3.6); L.camPath(st.cam, [[0, [0, 3.2, 11], [-1.4, 1.6, 1]], [2.6, [0, 3.2, 10], [-.8, 1.8, 1]]], lt);
      if (lt > 2.6) { st.cam.position.set(L.lerp(0, 9, up), L.lerp(3.2, top * .62, up), L.lerp(10, 26, up)); st.cam.lookAt(L.lerp(-.8, 1, up), L.lerp(1.8, top * .5, up), L.lerp(1, -1, up)); }
      ceo.update(lt, { mood: lt > rel('miles', T.empresa) ? 'shock' : 'smug', seed: 3, look: lt > 3 ? -.5 : 0 });
    });
  }, [{ k: 'card', t0: rel('cincuenta2', T.empresa), y: 470, text: '$50M', sub: 'LO QUE PEDÍAN', t1: rel('miles', T.empresa) - .1 }, { k: 'card', t0: rel('miles', T.empresa), y: 470, text: 'x1.000+', sub: 'LO QUE VALE HOY', style: 'background:#e50914;border-color:#fff;color:#fff' }], [{ t: 2.6, type: 'whoosh' }, { t: rel('miles', T.empresa), type: 'ding' }]);

  return shots;
};
