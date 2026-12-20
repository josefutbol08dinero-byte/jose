// Short 19 — Yahoo pudo comprar Google por 1 millón (3D, escenarios HQ)
window.HQ = { round: true, ao: true };
window.SHOTS = function (at) {
  const PI = Math.PI;
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });
  const pop = (o, lt, t0, d = .3, k = 1) => o.scale.setScalar(Math.max(.001, k * L.back(L.clamp((lt - t0) / d))));
  const PUR = '#6a1fd1';
  const exec = () => L.person({ skin: '#f1d2b0', suit: PUR, shirt: '#ffffff', pants: '#2b2140', tie: '#f2c94c', hairStyle: 'short', hair: '#5a4632', glasses: true });
  const ms = () => L.person({ skin: '#e3b48c', suit: '#1f5fa8', shirt: '#ffffff', pants: '#1c2a40', tie: '#c0392b', hairStyle: 'bald', hair: '#3a2a1a' });
  const stu = i => L.person({ skin: ['#f1d2b0', '#f4dcc0'][i], shirt: ['#3f8a5a', '#c0503a'][i], pants: '#3a4a6a', hairStyle: 'short', hair: ['#3a2a1a', '#1c140f'][i], sleeves: 'short' });
  const logoTex = (txt, cols, bg = '#ffffff') => L.textTex('', { w: 512, h: 200, draw: g => { g.fillStyle = bg; g.fillRect(0, 0, 512, 200); g.font = 'bold 120px Arial'; g.textBaseline = 'middle'; let x = 256 - g.measureText(txt).width / 2; [...txt].forEach((c, i) => { g.fillStyle = cols[i % cols.length]; g.fillText(c, x, 104); x += g.measureText(c).width; }); } });
  const YAHOO = logoTex('Yahoo!', ['#ffffff'], PUR);
  const GOOGLE = logoTex('Google', ['#4285f4', '#ea4335', '#fbbc05', '#4285f4', '#34a853', '#ea4335']);
  const PORTAL = L.screenTex([{ t: 'Yahoo!', s: 90 }, { t: 'Noticias · Correo · Chat', s: 40 }, { t: 'Deportes · Clima · Juegos', s: 40 }], { title: 'yahoo.com', bar: PUR });
  const SEARCH = L.screenTex([{ t: 'BackRub', s: 80 }, { t: '1. lo que buscas', s: 42 }, { t: '2. justo eso', s: 42 }], { title: 'BUSCADOR', bar: '#4285f4' });
  const FOUND = L.screenTex([{ t: '✔ ENCONTRADO', s: 64 }, { t: 'en un segundo', s: 44 }], { title: 'Google', bar: '#4285f4' });
  // sala de Yahoo: logo morado en la pared, mesa de reuniones
  const yroom = (o = {}) => { const r = L.room(Object.assign({ wall: '#efe9f7', wall2: '#e4dcf0', floor: 'carpet', floorColor: '#4b3f63', shelves: true, cabinet: true }, o)); L.frame(r.props, -5, 4.6, r.bz + .2, 2.6, 1.02, YAHOO); return r; };
  const meet = r => { const t = L.table(0, r.bz + 4.5, 2.4, 1.6, r.s, '#6b4426'); L.mug(t, -.7, 1.62, .4); L.papers(t, .6, 1.63, .1, 4); return t; };
  const stack = (p, n, x, y, z, k = .55) => { const g = L.group(x, y, z, p); for (let i = 0; i < n; i++) L.money((i % 3 - 1) * .7 * k / .55, .2 * k / .55 * Math.floor(i / 3), (i % 2) * .4 * k / .55, g, k); return g; };
  const close = (x, z, dx = 0) => [[x + dx, 3.45, z + 3.6], [x, 3.25, z]];

  const T = {
    dijo: at('dijo que no'), mil: at('Mil novecientos'), rey: at('Yahoo es el rey'), dos: at('Dos estudiantes'), larry: at('Larry Page'), inventan: at('inventan un buscador'),
    ofrecen: at('Y se lo ofrecen'), un: at('un millón de dólares', 2), dice: at('Yahoo dice que no'), razon: at('La razón'), dem: at('demasiado bueno'), gente: at('La gente encontraba'),
    quer: at('Y Yahoo quería'), asi: at('Así que'), llam: at('lo llamaron Google'), cuatro: at('Cuatro años'), ofr3: at('Ofreció tres'), pidio: at('Google pidió'), otra: at('otra vez'),
    m08: at('En dos mil ocho'), tamb: at('Yahoo también'), pens: at('Pensaba que'), nueve: at('Nueve años'), yG: at('Y Google, el buscador'), hoy: at('hoy vale más'),
  };
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: reunión — le ofrecen Google por 1 millón… y dice que no (primer plano)
  S('gancho', 0, () => {
    const r = yroom(); const z = r.bz + 4.5; meet(r); const e = put(exec(), -1.6, z, PI / 2 - .3, r.s); const a = put(stu(0), 1.6, z - .3, -PI / 2 + .3, r.s); const b = put(stu(1), 2.5, z + .9, -PI / 2 + .5, r.s);
    const box = L.crt(r.s, .6, 1.62, z, L.textTex('', { w: 512, h: 384, draw: g => { g.fillStyle = '#fff'; g.fillRect(0, 0, 512, 384); } }), .7); box.rotation.y = -PI / 2; L.plane(.7, .27, GOOGLE, 0, .42, .27, box, { glow: .4 }); const dt = T.dijo;
    return pack(r.st, lt => { const c = close(-1.6, z, 1.4); L.camPath(r.st.cam, [[0, [.3, 4.4, z + 10.5], [.3, 2.8, z]], [dt - .2, [-.2, 4, z + 8.5], [-.2, 2.9, z]], [dt + .2, c[0], c[1]], [4.6, [c[0][0] + .3, 3.45, z + 3.1], c[1]]], lt);
      e.update(lt, { mood: lt > dt ? 'smug' : 'neutral', shake: lt > dt + .1, seed: 1 }); a.update(lt, { mood: lt > dt ? 'shock' : 'happy', talk: lt < dt, seed: 2 }); b.update(lt, { mood: lt > dt ? 'sad' : 'happy', seed: 3 }); a.pose({ lx: lt < dt ? -1.1 : -.2, lf: -.3 }); });
  }, [{ k: 'card', t0: .3, t1: T.dijo, y: 520, text: '🔎 GOOGLE', sub: 'POR 1 MILLÓN DE DÓLARES' }, { k: 'stamp', t0: T.dijo + .25, y: 380, text: 'NO', rot: -10 }], [{ t: .3, type: 'pop' }, { t: T.dijo + .25, type: 'thud' }], true);

  // 2. 1998: Yahoo, el rey de internet (calle, sede morada, gente entrando)
  S('rey', T.mil, () => {
    const r = L.street({ seed: 3 }); const hq = L.group(0, 0, -3, r.s); L.texBox(12, 14, 8, L.windowsTex('#5b1ab8', '#d9c8ff', .3, 5, 9), 0, 7, -2, hq); L.plane(8, 3.1, YAHOO, 0, 11.5, 2.05, hq, { glow: .4 }); L.box(4, 3.4, .3, '#2b2140', 0, 1.7, 2.05, hq);
    const c = L.crowd(r.s, 8, { x0: -9, dx: 2.4, z: 3, ry: PI / 2 + .6, speed: 1.1 }); const rt = T.rey - T.mil;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [-10, 3, 20], [-4, 4, 0]], [rt, [0, 6, 24], [0, 8, -4]], [5.4, [2, 7, 27], [0, 9, -4]]], lt); c.update(lt); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '📅 1998' }, { k: 'pill', t0: T.rey - T.mil, y: 400, text: '👑 EL REY DE INTERNET' }], [{ t: .1, type: 'whoosh' }, { t: T.rey - T.mil, type: 'ding' }]);

  // 3. Dos estudiantes inventan un buscador (garaje)
  S('estudiantes', T.dos, () => {
    const r = L.garage(); const z = r.bz + 3.4; L.officeDesk(r.s, -1, z, { crt: true, screen: SEARCH }); L.chair(-1.6, z + 1.4, r.s, PI); const a = put(stu(0), -2.2, z + 1.5, .6, r.s); const b = put(stu(1), .2, z + 1.6, -.5, r.s); const it = T.inventan - T.dos, lt0 = T.larry - T.dos;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [-1, 4.6, z + 11], [-1, 2.8, z + .6]], [lt0, [-1, 4, z + 8.5], [-1, 3, z + 1]], [it + .4, [-1, 3.7, z + 7], [-1, 3, z + 1.2]], [6, [-.8, 3.6, z + 6.4], [-1, 3, z + 1.2]]], lt);
      a.update(lt, { mood: lt > it ? 'happy' : 'neutral', talk: lt < it, seed: 1 }); b.update(lt, { mood: lt > it ? 'laugh' : 'neutral', laugh: lt > it + .8, seed: 2 }); b.pose({ rx: lt > it ? -2.6 : 0 }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '🎓 2 ESTUDIANTES' }, { k: 'pill', t0: T.larry - T.dos, t1: T.inventan - T.dos + .3, y: 400, text: 'LARRY PAGE Y SERGEY BRIN', style: 'font-size:44px' }, { k: 'pill', t0: T.inventan - T.dos + .4, y: 400, text: '🔎 EL MEJOR BUSCADOR' }], [{ t: .2, type: 'pop' }, { t: T.larry - T.dos, type: 'swish' }, { t: T.inventan - T.dos + .4, type: 'ding' }]);

  // 4. Se lo ofrecen a Yahoo por 1 millón (sobre la mesa)
  S('oferta', T.ofrecen, () => {
    const r = yroom({ seed: 6 }); const z = r.bz + 4.5; meet(r); const e = put(exec(), -1.6, z, PI / 2 - .2, r.s); const a = put(stu(0), 1.6, z - .2, -PI / 2 + .2, r.s); const m = stack(r.s, 6, 0, 1.62, z, .4); const ut = T.un - T.ofrecen;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [1.2, 4, z + 9], [0, 2.6, z]], [2.4, [.8, 3.7, z + 7.6], [0, 2.7, z]]], lt); e.update(lt, { mood: 'neutral', seed: 1 }); a.update(lt, { mood: 'happy', talk: true, seed: 2 }); a.pose({ lx: -1.1, lf: -.4 }); pop(m, lt, ut, .35); });
  }, [{ k: 'card', t0: T.un - T.ofrecen, y: 520, text: '💵 US$1M', sub: 'POR EL BUSCADOR' }], [{ t: T.un - T.ofrecen, type: 'ding' }]);

  // 5. Yahoo dice que no (primer plano)
  S('no', T.dice, () => {
    const r = yroom({ seed: 6 }); const z = r.bz + 4.5; meet(r); const e = put(exec(), -1.6, z, .5, r.s);
    return pack(r.st, lt => { const c = close(-1.6, z, .8); L.camPath(r.st.cam, [[0, [c[0][0], 3.5, z + 4.4], c[1]], [1.1, c[0], c[1]]], lt); e.update(lt, { mood: 'smug', shake: true, seed: 1 }); e.pose({ rx: -1.6, rf: -.9 }); });
  }, [{ k: 'stamp', t0: .2, y: 380, text: 'NO', rot: -10 }], [{ t: .2, type: 'thud' }], true);

  // 6. ¿La razón? Era demasiado bueno: la gente encontraba todo y se iba
  S('razon', T.razon, () => {
    const r = L.room({ wall: '#f2e3cf', floor: 'wood', rug: '#2e6f8e', shelves: true, seed: 8 }); const z = r.bz + 3; L.officeDesk(r.s, 0, z, { crt: true, screen: FOUND, mug: '#2e86c1' }); L.chair(-.2, z + 1.4, r.s, PI, '#c0392b');
    const u = put(L.person({ shirt: '#e67e22', hairStyle: 'long', hair: '#6b4226', skin: '#e3b48c' }), -.2, z + 1.7, PI, r.s); const gt = T.gente - T.razon, dt = T.dem - T.razon;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [-1.5, 4.1, z - 2.7], [-.2, 3.2, z + 1.7]], [dt, [-.9, 3.7, z - 1.9], [-.2, 3.3, z + 1.7]], [gt + .6, [0, 4.4, z + 9], [0, 2.8, z + 2]], [5.6, [1, 4.4, z + 9.5], [1.5, 2.8, z + 2]]], lt);
      const k = L.ease(L.clamp((lt - gt - .8) / 1.6)); u.root.position.x = -.2 + k * 8; u.root.rotation.y = lt > gt + .8 ? PI / 2 : PI; u.update(lt, { walk: lt > gt + .8 && k < 1, mood: 'happy', seed: 1 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🤔 ¿LA RAZÓN?' }, { k: 'card', t0: T.dem - T.razon, t1: T.gente - T.razon + .6, y: 520, text: 'DEMASIADO', sub: 'BUENO' }, { k: 'pill', t0: T.gente - T.razon + .8, y: 400, text: '🏃 Y SE IBAN RÁPIDO' }], [{ t: .1, type: 'tick' }, { t: T.dem - T.razon, type: 'pop' }, { t: T.gente - T.razon + .8, type: 'whoosh' }]);

  // 7. Yahoo quería que te quedaras (señala su portal gigante)
  S('quedaras', T.quer, () => {
    const r = yroom({ seed: 2 }); const z = r.bz + 3; const scr = L.frame(r.s, 1, 4, r.bz + .3, 4.4, 2.75, PORTAL); scr.children[1].material.emissive = new THREE.Color('#ffffff'); scr.children[1].material.emissiveMap = PORTAL; scr.children[1].material.emissiveIntensity = .5;
    const e = put(exec(), -1.6, z, .4, r.s);
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [-1, 3.8, z + 7.5], [0, 3.4, r.bz]], [1.6, [-1.6, 3.6, z + 6], [-.6, 3.4, r.bz + 1]]], lt); e.update(lt, { mood: 'smug', seed: 1 }); e.pose({ rx: -1.6, rz: .5 }); });
  }, [{ k: 'pill', t0: .2, y: 400, text: '🧲 QUE TE QUEDARAS' }], [{ t: .2, type: 'swish' }]);

  // 8. Siguieron solos y lo llamaron Google (garaje, logo aparece)
  S('google', T.asi, () => {
    const r = L.garage(); const z = r.bz + 3.4; const g = L.plane(4.2, 1.64, GOOGLE, 3, 4.6, r.bz + .35, r.s, { glow: .3 }); const a = put(stu(0), 1.6, z + 1, .3, r.s); const b = put(stu(1), 4.2, z + 1, -.3, r.s); const lt0 = T.llam - T.asi;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [3, 3.8, z + 8], [3, 3.2, z + 1]], [lt0, [3, 4.2, z + 9.5], [3, 3.8, r.bz + 1]], [4, [3, 4.3, z + 9], [3, 3.9, r.bz + 1]]], lt); pop(g, lt, lt0, .35); a.update(lt, { mood: lt > lt0 ? 'laugh' : 'happy', laugh: lt > lt0, seed: 1 }); b.update(lt, { mood: lt > lt0 ? 'proud' : 'happy', seed: 2 }); a.pose({ rx: lt > lt0 ? -2.8 : 0, lx: lt > lt0 ? -2.8 : 0 }); });
  }, [{ k: 'tag', t0: T.llam - T.asi + .1, y: 250, text: '🔎 GOOGLE' }], [{ t: T.llam - T.asi, type: 'ding' }]);

  // 9. 2002: Yahoo se arrepiente, ofrece 3.000 millones
  S('arrepiente', T.cuatro, () => {
    const r = yroom({ seed: 6 }); const z = r.bz + 4.5; meet(r); const e = put(exec(), -1.6, z, PI / 2 - .3, r.s); const m = stack(r.s, 9, .3, 1.62, z, .4); const ot = T.ofr3 - T.cuatro;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [-.4, 4.2, z + 8.5], [-.4, 2.8, z]], [ot, [-.5, 3.8, z + 6.5], [-.5, 2.8, z]], [3.8, [-.6, 3.7, z + 6], [-.6, 2.9, z]]], lt); e.update(lt, { mood: lt > ot ? 'worried' : 'sad', talk: lt > ot, seed: 1 }); e.pose({ rx: -1, rf: -.4 }); pop(m, lt, ot, .35); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '⏳ 2002' }, { k: 'card', t0: T.ofr3 - T.cuatro, y: 520, text: '💵 3.000M', sub: 'DE DÓLARES' }], [{ t: .1, type: 'whoosh' }, { t: T.ofr3 - T.cuatro, type: 'ding' }]);

  // 10. Google pide 5.000 millones… y otra vez NO
  S('pide', T.pidio, () => {
    const r = yroom({ seed: 6 }); const z = r.bz + 4.5; meet(r); const e = put(exec(), -1.6, z, PI / 2 - .3, r.s); const a = put(stu(0), 1.6, z - .3, -PI / 2 + .3, r.s); const b = put(stu(1), 2.5, z + .9, -PI / 2 + .5, r.s); const otr = T.otra - T.pidio;
    return pack(r.st, lt => { const c = close(-1.6, z, 1.2); L.camPath(r.st.cam, [[0, [2.3, 3.8, z + 6.5], [2, 3, z]], [otr - .1, [2.2, 3.7, z + 5.8], [2, 3.1, z]], [otr + .1, c[0], c[1]], [3.8, [c[0][0] + .3, 3.45, z + 3.2], c[1]]], lt); a.update(lt, { mood: 'smug', talk: lt < otr, seed: 1 }); b.update(lt, { mood: 'proud', seed: 2 }); a.pose({ rx: -1.2 }); e.update(lt, { mood: lt > otr ? 'angry' : 'shock', shake: lt > otr, seed: 3 }); });
  }, [{ k: 'card', t0: .3, t1: T.otra - T.pidio, y: 520, text: '💵 5.000M', sub: 'PIDIÓ GOOGLE' }, { k: 'stamp', t0: T.otra - T.pidio + .3, y: 380, text: 'NO', rot: 8 }], [{ t: .3, type: 'pop' }, { t: T.otra - T.pidio + .3, type: 'thud' }]);

  // 11. 2008: Microsoft ofrece 44.600 millones
  S('microsoft', T.m08, () => {
    const r = L.room({ wall: '#e8f0f8', wall2: '#dfe9f3', floor: 'carpet', floorColor: '#34495e', shelves: true, cooler: true, seed: 12 }); const z = r.bz + 4.5; meet(r); const m = put(ms(), 1.6, z, -PI / 2 + .3, r.s); const e = put(exec(), -1.6, z, PI / 2 - .3, r.s); const big = stack(r.s, 12, 0, 1.62, z, .4);
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [0, 4.8, z + 11], [0, 2.7, z]], [1.4, [.2, 4.3, z + 9], [.1, 2.7, z]], [4.4, [.6, 3.9, z + 7], [.8, 2.9, z]]], lt); m.update(lt, { mood: 'happy', talk: true, seed: 1 }); m.pose({ lx: -1, lf: -.3 }); e.update(lt, { mood: 'smug', seed: 2 }); pop(big, lt, 1.2, .4); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '📅 2008 · MICROSOFT', style: 'font-size:52px' }, { k: 'card', t0: 1.2, y: 520, text: '💵 44.600M', sub: 'POR YAHOO' }], [{ t: .1, type: 'whoosh' }, { t: 1.2, type: 'ding' }]);

  // 12. Yahoo también dice que no: "valemos más"
  S('tambien', T.tamb, () => {
    const r = yroom({ seed: 6 }); const z = r.bz + 4.5; meet(r); const e = put(exec(), -1.6, z, .5, r.s); const pt = T.pens - T.tamb;
    return pack(r.st, lt => { const c = close(-1.6, z, .8); L.camPath(r.st.cam, [[0, c[0], c[1]], [pt, [c[0][0] + .6, 3.6, z + 4.8], [-1.6, 3.1, z]], [3, [c[0][0] + 1, 3.7, z + 5.4], [-1.6, 3, z]]], lt); e.update(lt, { mood: 'smug', shake: lt < pt, nod: lt > pt, seed: 1 }); e.pose(lt > pt ? { lz: .9, rz: .9, lf: -1.6, rf: -1.6, lx: -.3, rx: -.3 } : { rx: -1.6, rf: -.9 }); });
  }, [{ k: 'stamp', t0: .2, t1: T.pens - T.tamb, y: 380, text: 'NO', rot: -10 }, { k: 'pill', t0: T.pens - T.tamb, y: 400, text: '😏 "VALEMOS MÁS"' }], [{ t: .2, type: 'thud' }, { t: T.pens - T.tamb, type: 'swish' }], true);

  // 13. 2017: la venden por menos de 5.000 millones (oficina vacía, cajas)
  S('vendida', T.nueve, () => {
    const r = yroom({ seed: 6, hemi: .9, sun: .7, sky: '#5a6070', lamps: false }); const z = r.bz + 4; const e = put(exec(), 0, z, 0, r.s); for (let i = 0; i < 5; i++) L.box(1.1, .8, .9, '#b8925a', -3.2 + (i % 3) * 1.2, .4 + Math.floor(i / 3) * .8, z - 1.2, r.s); const m = stack(r.s, 2, 1.6, 0, z + 1, .45);
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [0, 4.4, z + 8.5], [0, 2.8, z]], [3, [0, 3.6, z + 5], [0, 3, z]]], lt); e.update(lt, { mood: 'sad', seed: 1 }); e.pose({ lz: .15, rz: .15 }); pop(m, lt, .8, .3); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '📉 2017' }, { k: 'card', t0: .8, y: 520, text: '💵 4.480M', sub: 'VENDIDA A VERIZON' }], [{ t: .1, type: 'thud' }, { t: .8, type: 'pop' }]);

  // 14. Final: Google hoy vale más de 2 billones (torre que crece)
  S('final', T.yG, () => {
    const r = L.street({ seed: 5, cars: true }); const tw = L.group(3, 0, -2, r.s); L.texBox(8, 24, 7, L.windowsTex('#f4f6fa', '#9fd0f0', .2, 5, 14), 0, 12, 0, tw); L.plane(6.4, 2.5, GOOGLE, 0, 20, 3.55, tw, { glow: .3 });
    const yb = L.group(-6, 0, 0, r.s); L.box(3.4, 3.2, 3, PUR, 0, 1.6, 0, yb); L.plane(3, 1.17, YAHOO, 0, 2.2, 1.52, yb); const c = L.crowd(r.s, 5, { x0: -12, dx: 3, z: 3.2, speed: 1 }); const ht = T.hoy - T.yG;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [-6, 4.2, 12], [-6, 2.2, 0]], [ht, [0, 8, 30], [1, 10, -2]], [6.4, [0, 9, 34], [1, 12, -2]]], lt); tw.scale.y = Math.max(.05, L.ease(L.clamp((lt - .6) / (ht + .4)))); c.update(lt); });
  }, [{ k: 'card', t0: T.hoy - T.yG, y: 520, text: '🚀 +2 BILL.', sub: 'DE DÓLARES HOY' }], [{ t: .6, type: 'whoosh' }, { t: T.hoy - T.yG, type: 'ding' }]);

  return shots;
};
