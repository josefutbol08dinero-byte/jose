// Short 20 — El Monopoly lo inventó una mujer (3D, escenarios HQ)
window.HQ = { round: true, ao: true };
window.SHOTS = function (at) {
  const PI = Math.PI;
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });
  const pop = (o, lt, t0, d = .3, k = 1) => o.scale.setScalar(Math.max(.001, k * L.back(L.clamp((lt - t0) / d))));
  const close = (x, z, dx = 0) => [[x + dx, 3.45, z + 3.6], [x, 3.25, z]];
  const lizzie = () => L.person({ skin: '#f1d2b0', shirt: '#7a4a6a', skirt: '#4a2a3a', pants: '#4a2a3a', hairStyle: 'bun', hair: '#5a3a24' });
  const darrow = (rich) => { const P = L.person({ skin: '#ecc9a5', shirt: rich ? '#ffffff' : '#a39a86', suit: rich ? '#2c2c34' : null, tie: rich ? '#c0392b' : null, pants: rich ? '#24242a' : '#5a5040', hairStyle: 'short', hair: '#3a2a1a', mustache: '#3a2a1a' }); if (!rich) L.box(1, .2, .95, '#4a4036', 0, 1.13, 0, P.head); return P; };
  const landlord = () => { const P = L.person({ skin: '#f0c8a0', suit: '#1c1c22', shirt: '#ffffff', tie: '#2c3e50', pants: '#1c1c22', hairStyle: 'bald', hair: '#888', mustache: '#888' }); P.body.scale.x = 1.15; L.cyl(.42, .42, .9, 12, '#111', 0, 1.55, 0, P.head); L.cyl(.65, .65, .06, 14, '#111', 0, 1.12, 0, P.head); return P; };
  const poor = i => L.person({ skin: ['#e3b48c', '#c68a5e'][i % 2], shirt: ['#8a7a5a', '#6b7a8a'][i % 2], pants: '#4a4036', hairStyle: ['short', 'long'][i % 2], hair: '#2a1c14' });
  const boss = () => L.person({ skin: '#f1d2b0', suit: '#3a2a20', shirt: '#ffffff', tie: '#d4a017', pants: '#2a1f18', hairStyle: 'bald', hair: '#bbb', glasses: true });
  const prof = () => L.person({ skin: '#e8c39e', suit: '#6b5a3a', shirt: '#f4f0e0', tie: '#2e6f8e', pants: '#4a3f2a', hairStyle: 'short', hair: '#9a9a9a', glasses: true, beard: '#9a9a9a' });
  // tablero (textura)
  const boardTex = (title) => L.textTex('', { w: 768, h: 768, draw: g => { g.fillStyle = '#d6ecd2'; g.fillRect(0, 0, 768, 768); const cs = ['#8b4513', '#87ceeb', '#d93a96', '#f7941d', '#ed1b24', '#fef200', '#1fb25a', '#0072bb']; const n = 9, c = 768 / (n + 2) ; g.strokeStyle = '#222'; g.lineWidth = 3;
    for (let side = 0; side < 4; side++) for (let i = 0; i <= n + 1; i++) { let x, y; if (side === 0) { x = i * c; y = 768 - c; } else if (side === 1) { x = 0; y = i * c; } else if (side === 2) { x = i * c; y = 0; } else { x = 768 - c; y = i * c; } g.fillStyle = '#f4f1e4'; g.fillRect(x, y, c, c); g.strokeRect(x, y, c, c); if (i > 0 && i <= n && i % 3 !== 0) { g.fillStyle = cs[(side * 2 + (i > 4 ? 1 : 0)) % 8]; if (side === 0) g.fillRect(x, y, c, c * .28); else if (side === 2) g.fillRect(x, y + c * .72, c, c * .28); else if (side === 1) g.fillRect(x + c * .72, y, c * .28, c); else g.fillRect(x, y, c * .28, c); } }
    g.fillStyle = '#ed1b24'; g.fillRect(0, 0, c, c); g.fillStyle = '#fff'; g.font = '900 30px Mont'; g.textAlign = 'center'; g.fillText('CÁRCEL', c / 2, c / 2 + 10); g.strokeRect(0, 0, c, c);
    g.save(); g.translate(384, 384); g.rotate(-.6); g.fillStyle = '#c0392b'; g.fillRect(-260, -60, 520, 120); g.fillStyle = '#fff'; g.font = `900 ${title.length > 10 ? 48 : 76}px Mont`; g.fillText(title, 0, 24); g.restore(); } });
  const MAGIE = boardTex("LANDLORD'S GAME"), MONO = boardTex('MONOPOLY');
  const board = (p, tex, x, y, z, s = 1) => { const g = L.group(x, y, z, p); L.box(2.4 * s, .06 * s, 2.4 * s, '#e8e2d0', 0, 0, 0, g); const pl = L.plane(2.3 * s, 2.3 * s, tex, 0, .035 * s, 0, g); pl.rotation.x = -PI / 2; for (let i = 0; i < 4; i++) L.box(.12 * s, .2 * s, .12 * s, ['#c0392b', '#2e86c1', '#27ae60', '#f39c12'][i], -.8 * s + i * .3 * s, .14 * s, .9 * s, g); for (let i = 0; i < 3; i++) L.box(.14 * s, .12 * s, .1 * s, '#1fb25a', .7 * s, .1 * s, -.4 * s + i * .25 * s, g); return g; };
  const gameBox = (p, x, y, z, s = 1, ry = 0) => { const g = L.group(x, y, z, p); g.rotation.y = ry; L.box(2 * s, .4 * s, 1 * s, '#c0392b', 0, .2 * s, 0, g); const t = L.plane(1.9 * s, .9 * s, L.textTex('MONOPOLY', { w: 512, h: 240, bg: '#ffffff', fg: '#c0392b' }), 0, .41 * s, 0, g); t.rotation.x = -PI / 2; return g; };
  const parlor = (o = {}) => L.room(Object.assign({ wall: '#e9d8c0', wall2: '#dcc8ac', floor: 'wood', floorColor: '#8a5a3b', shelves: true, rug: '#7a2e2e', sky: '#bcd8e8', city: false, seed: 5 }, o));
  const coins = (p, n, x, y, z) => { const g = L.group(x, y, z, p); for (let i = 0; i < n; i++) { const c = L.cyl(.18, .18, .06, 12, L.mat('#f2b600', { metalness: .4, roughness: .35 }), (i % 4) * .2 - .3, Math.floor(i / 4) * .07, (i % 2) * .15, g); } return g; };

  const T = {
    pero: at('pero otro'), est: at('Estados Unidos'), eliz: at('Elizabeth Magie'), patenta: at('patenta'), lo: at('Lo hizo'), duenos: at('los dueños'), demas: at('los demás'), quiebra: at('la quiebra'),
    tenia: at('Tenía calles'), carcel: at('una cárcel'), gente: at('La gente empezó'), treinta: at('Treinta años'), charles: at('Charles Darrow'), juega: at('juega una'),
    cambia: at('Le cambia'), vende: at('lo vende'), dic: at('diciendo que'), exito: at('El juego se vuelve'), dmill: at('Darrow se hace'), yE: at('Y Elizabeth'), fab: at('La fábrica le'), quin: at('quinientos'), sin: at('Sin un peso'),
    dur: at('Durante décadas'), verdad: at('La verdad salió'), prof: at('un profesor'), hoy: at('Hoy el Monopoly'), cien: at('cientos de millones'), yel: at('y el juego que'), term: at('terminó haciendo'),
  };
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: ella con su tablero… él con el dinero
  S('gancho', 0, () => {
    const r = parlor(); const z = r.bz + 4.5; L.table(0, z, 2.6, 1.8, r.s, '#6b4426'); board(r.s, MONO, 0, 1.66, z, .8); const e = put(lizzie(), -1.6, z, PI / 2 - .3, r.s); const d = put(darrow(true), 1.6, z, -PI / 2 + .3, r.s); const m = L.group(1.6, 0, z, r.s); for (let i = 0; i < 4; i++) L.money(0, 0, 0, d.arms[1].userData.fore, .4).position.set(0, -.5 - i * .15, .2); const pt = T.pero;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [1.2, 3.5, z + 1.8], [-1.6, 3.25, z]], [pt - .1, [1.5, 3.6, z + 2.1], [-1.6, 3.25, z]], [pt + .1, [0, 4.4, z + 9.5], [.4, 2.8, z]], [4.3, [.8, 3.8, z + 6.5], [1.2, 3, z]]], lt); e.update(lt, { mood: lt > pt ? 'sad' : 'proud', seed: 1 }); d.update(lt, { mood: 'smug', laugh: lt > pt + 1, seed: 2 }); d.pose({ rx: -1.4, rf: -.5 }); });
  }, [{ k: 'card', t0: .25, t1: T.pero, y: 400, text: 'MONOPOLY', sub: 'LO INVENTÓ UNA MUJER' }, { k: 'tag', t0: T.pero + .2, y: 250, text: '💰 ¿Y ÉL?' }], [{ t: .25, type: 'pop' }, { t: T.pero + .1, type: 'whoosh' }], true);

  // 2. 1904: Elizabeth Magie patenta su juego (calle antigua)
  S('patente', T.est, () => {
    const r = L.street({ seed: 7, cars: false, sky: '#cfe3ee' }); const e = put(lizzie(), 0, 1, 0, r.s); const doc = L.group(0, 0, 0, e.arms[1].userData.fore); L.box(.9, 1.2, .03, '#f4ecd0', .1, -.6, .3, doc); const c = L.crowd(r.s, 5, { x0: -12, dx: 4, z: -1.5, speed: .9 }); const pt = T.patenta - T.est;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [0, 9, 26], [0, 4, 0]], [T.eliz - T.est, [0, 4, 9], [0, 3, 1]], [4.8, [.4, 3.6, 6.5], [0, 3.1, 1]]], lt); e.update(lt, { mood: lt > pt ? 'proud' : 'happy', seed: 1 }); e.pose({ rx: lt > pt ? -1.3 : -.4, rf: -.4 }); c.update(lt); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇺🇸 1904' }, { k: 'pill', t0: T.eliz - T.est, t1: T.patenta - T.est, y: 400, text: 'ELIZABETH MAGIE' }, { k: 'pill', t0: T.patenta - T.est, y: 400, text: '📜 PATENTA UN JUEGO' }], [{ t: .1, type: 'whoosh' }, { t: T.patenta - T.est, type: 'ding' }]);

  // 3. Para enseñar: el terrateniente cobra renta… los demás quiebran
  S('rentas', T.lo, () => {
    const r = L.street({ seed: 11, cars: false, sky: '#d8d0c0' }); const ll = put(landlord(), -1.2, 2, .5, r.s); const ps = [0, 1].map(i => put(poor(i), 1 + i * 1.6, 2.6 + i * .5, -.6, r.s)); const cn = coins(r.s, 8, -1.2, 0, 2); const dt = T.duenos - T.lo, qt = T.quiebra - T.lo, mt = T.demas - T.lo;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [0, 4, 11], [0, 3, 2]], [dt, [-1, 3.7, 7], [-1, 3.1, 2]], [mt, [1.6, 3.6, 7.4], [1.6, 3, 2.6]], [5.6, [1.8, 3.6, 6.6], [1.8, 3, 2.6]]], lt); ll.update(lt, { mood: lt > dt ? 'laugh' : 'smug', laugh: lt > dt + .5 && lt < mt, seed: 1 }); ll.pose({ lx: -1.3, lf: -.4 }); ps.forEach((P, i) => { P.update(lt, { mood: lt > mt ? 'sad' : 'worried', seed: 2 + i }); P.pose({ lz: .2, rz: .2 }); }); cn.position.y = 1.9 + Math.sin(lt * 3) * .05; cn.position.x = -.4; cn.position.z = 2.5; pop(cn, lt, dt + .4, .3, 1); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '🏠 LAS RENTAS' }, { k: 'pill', t0: T.duenos - T.lo + .3, t1: T.demas - T.lo, y: 400, text: '🎩 DUEÑOS: MÁS RICOS' }, { k: 'stamp', t0: T.quiebra - T.lo, y: 560, text: 'QUIEBRA', rot: -8 }], [{ t: .2, type: 'pop' }, { t: T.duenos - T.lo + .4, type: 'ding' }, { t: T.quiebra - T.lo, type: 'thud' }]);

  // 4. Tenía calles, casillas para comprar… y hasta una cárcel
  S('tablero', T.tenia, () => {
    const r = parlor(); const z = r.bz + 4.5; L.table(0, z, 2.8, 2.4, r.s, '#6b4426'); const b = board(r.s, MAGIE, 0, 1.66, z, 1); const ct = T.carcel - T.tenia;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [.2, 5.4, z + 2.6], [0, 1.7, z]], [ct - .2, [-.3, 4.6, z + 1.6], [-.4, 1.7, z - .2]], [ct + .4, [-.9, 3.4, z - .2], [-1.05, 1.7, z - 1.05]], [3.4, [-.95, 3.1, z - .5], [-1.05, 1.7, z - 1.05]]], lt); b.rotation.y = 0; });
  }, [{ k: 'tag', t0: .2, y: 250, text: '🎲 CALLES Y CASILLAS' }, { k: 'stamp', t0: T.carcel - T.tenia, y: 560, text: 'CÁRCEL', rot: 6 }], [{ t: .2, type: 'tick' }, { t: T.carcel - T.tenia, type: 'crack' }]);

  // 5. La gente lo copiaba a mano y lo jugaba en casa
  S('copias', T.gente, () => {
    const r = parlor({ seed: 9, rug: '#2e5e4e' }); const z = r.bz + 4.5; L.table(0, z, 2.6, 2, r.s, '#6b4426'); board(r.s, MAGIE, 0, 1.66, z, .75);
    const fam = [put(poor(0), -1.6, z, PI / 2, r.s), put(poor(1), 1.6, z, -PI / 2, r.s), put(lizzie(), 0, z - 1.5, 0, r.s)]; const pen = L.group(0, 0, 0, fam[2].arms[1].userData.fore); L.box(.06, .5, .06, '#222', 0, -.6, .25, pen);
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [0, 5.4, z + 8.5], [0, 2.4, z]], [2.6, [.6, 4.6, z + 6.5], [0, 2.5, z]]], lt); fam.forEach((P, i) => P.update(lt + i, { mood: i === 2 ? 'happy' : 'laugh', laugh: i < 2 && Math.sin(lt * 2 + i) > .5, seed: i })); fam[0].pose({ rx: -1 + Math.sin(lt * 4) * .2 }); fam[2].pose({ rx: -1.1 + Math.sin(lt * 9) * .1, rf: -.5 }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '✍️ COPIAS A MANO' }], [{ t: .2, type: 'swish' }]);

  // 6. 1932: Charles Darrow, vendedor sin trabajo, juega una copia (en la crisis)
  S('darrow', T.treinta, () => {
    const r = parlor({ seed: 14, wall: '#cfc4b0', wall2: '#c2b6a0', sky: '#8a96a3', hemi: 1.2, rug: '#5a4a3a' }); const z = r.bz + 4.5; L.table(0, z, 2.6, 2, r.s, '#5b3a26'); board(r.s, MAGIE, 0, 1.66, z, .75); const d = put(darrow(false), 0, z + 1.6, PI, r.s); const f = put(poor(1), -1.6, z, PI / 2, r.s); const ct = T.charles - T.treinta, jt = T.juega - T.treinta;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [2.6, 4.6, z + 7.5], [0, 2.6, z]], [ct - .15, [2.2, 4.4, z + 6.8], [0, 2.7, z]], [ct, [.3, 3.8, z - 2.6], [0, 3.1, z + 1.6]], [jt + .3, [.5, 3.7, z - 2.3], [0, 3.1, z + 1.6]], [4.6, [1.6, 4.8, z + 2], [0, 1.8, z]]], lt); d.update(lt, { mood: lt > jt ? 'happy' : 'worried', seed: 1 }); f.update(lt, { mood: 'happy', talk: true, seed: 2 }); d.pose({ rx: lt > jt ? -1.1 : 0, lx: lt > jt ? -1.1 : 0 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '⏳ 1932 · CRISIS' }, { k: 'pill', t0: T.charles - T.treinta, y: 400, text: 'CHARLES DARROW' }], [{ t: .1, type: 'whoosh' }, { t: T.charles - T.treinta, type: 'swish' }]);

  // 7. Le cambia el dibujo y lo vende a una fábrica de juegos "diciendo que es suyo"
  S('vende', T.cambia, () => {
    const r = L.room({ wall: '#e6dccb', wall2: '#d9ceba', floor: 'carpet', floorColor: '#5a2e2e', shelves: true, cabinet: true, seed: 16 }); const z = r.bz + 4.2; L.officeDesk(r.s, 0, z - 1, { lamp: true }); const bo = put(boss(), 0, z - 2.2, 0, r.s); const d = put(darrow(false), 1.3, z + .6, -.5, r.s); const bx = gameBox(r.s, .3, 1.62, z - .7, .6); const vt = T.vende - T.cambia, dc = T.dic - T.cambia;
    for (let i = 0; i < 5; i++) gameBox(r.s, -5 + (i % 3) * 1.3, .2 + Math.floor(i / 3) * .4, r.bz + 1, .6);
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [.3, 4.2, z + 1.6], [.3, 1.7, z - .7]], [vt, [2.6, 4, z + 6.5], [.4, 2.8, z - 1]], [dc, [1.6, 3.5, z + 4.2], [1.3, 3.2, z + .6]], [4.4, [1.8, 3.5, z + 3.8], [1.3, 3.25, z + .6]]], lt); pop(bx, lt, .2, .3); bo.update(lt, { mood: lt > vt + .5 ? 'happy' : 'neutral', seed: 1 }); d.update(lt, { mood: lt > dc ? 'smug' : 'happy', talk: lt > dc, seed: 2 }); d.pose({ lx: lt > dc ? -2.2 : -.9, lf: lt > dc ? -1.4 : -.3 }); });
  }, [{ k: 'pill', t0: .3, t1: T.vende - T.cambia, y: 400, text: '✏️ LE CAMBIA EL DIBUJO' }, { k: 'tag', t0: T.vende - T.cambia + .1, y: 250, text: '🏭 LO VENDE' }, { k: 'stamp', t0: T.dic - T.cambia + .3, y: 560, text: '"ES MÍO"', rot: -6 }], [{ t: .2, type: 'pop' }, { t: T.vende - T.cambia + .1, type: 'swish' }, { t: T.dic - T.cambia + .3, type: 'thud' }]);

  // 8. Éxito enorme en plena crisis — Darrow millonario (lluvia de billetes)
  S('exito', T.exito, () => {
    const r = L.street({ seed: 21, cars: false }); const d = put(darrow(true), 0, 2.5, 0, r.s); const boxes = []; for (let i = 0; i < 14; i++) boxes.push(gameBox(r.s, -3.5 + (i % 5) * 1.75, .2 + Math.floor(i / 5) * .42, .2 + (i % 2) * .3, .8)); const bills = []; for (let i = 0; i < 14; i++) bills.push(L.money(0, 0, 0, r.s, .5)); const mt = T.dmill - T.exito;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [0, 6, 14], [0, 2, 0]], [mt, [0, 4, 9], [0, 3, 2.5]], [3.8, [0, 3.6, 7], [0, 3.2, 2.5]]], lt); boxes.forEach((b, i) => pop(b, lt, .1 + i * .08, .25, 1)); d.update(lt, { mood: lt > mt ? 'laugh' : 'proud', laugh: lt > mt, seed: 1 }); d.pose({ lx: lt > mt ? -2.8 : 0, rx: lt > mt ? -2.8 : 0 }); bills.forEach((b, i) => { const u = (lt * .6 + i * .071) % 1; b.position.set(-2.5 + (i % 7) * .8, 7 - u * 7, 2.6 + (i % 3) * .4); b.rotation.set(u * 6 + i, i, u * 4); b.visible = lt > mt; }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '📈 ÉXITO EN LA CRISIS' }, { k: 'card', t0: T.dmill - T.exito, y: 520, text: '💰 RICO', sub: 'DARROW, MILLONARIO' }], [{ t: .2, type: 'pop' }, { t: T.dmill - T.exito, type: 'ding' }]);

  // 9. ¿Y Elizabeth? 500 dólares por su patente. Sin un peso más.
  S('elizabeth', T.yE, () => {
    const r = parlor({ seed: 3, hemi: 1.2, sun: 1.2, sky: '#9aa8b5' }); const z = r.bz + 4.5; const e = put(lizzie(), 0, z, 0, r.s); const m = L.money(0, 0, 0, e.arms[1].userData.fore, .45); m.position.set(0, -.5, .25); m.rotation.x = PI / 2; const qt = T.quin - T.yE, st = T.sin - T.yE;
    return pack(r.st, lt => { const c = close(0, z, .6); L.camPath(r.st.cam, [[0, [0, 4.4, z + 8.5], [0, 2.8, z]], [qt, [.3, 3.8, z + 5.6], [0, 2.9, z]], [st, c[0], c[1]], [4.6, [.8, 3.45, z + 3.2], c[1]]], lt); e.update(lt, { mood: lt > st ? 'sad' : 'worried', seed: 1 }); e.pose({ rx: -1.2, rf: -.6 }); pop(m, lt, qt, .3, 1); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🤔 ¿Y ELIZABETH?' }, { k: 'card', t0: T.quin - T.yE, t1: T.sin - T.yE + 1.2, y: 520, text: '💵 US$500', sub: 'POR SU PATENTE' }, { k: 'pill', t0: T.sin - T.yE + 1.2, y: 400, text: '❌ SIN REGALÍAS' }], [{ t: .1, type: 'tick' }, { t: T.quin - T.yE, type: 'pop' }, { t: T.sin - T.yE, type: 'thud' }]);

  // 10. Durante décadas, todos creyeron que el inventor era Darrow (periódico)
  S('decadas', T.dur, () => {
    const r = L.room({ wall: '#efe6d6', floor: 'wood', floorColor: '#9a6a44', seed: 19, rug: '#2e4a6e' }); const z = r.bz + 4.5; const rd = put(poor(0), 0, z, 0, r.s); const np = L.group(0, 0, 0, rd.body); const pp = L.newspaper(np, 'EL DIARIO', 'DARROW,|EL INVENTOR|DEL MONOPOLY'); pp.position.set(0, 2.3, .9); pp.scale.setScalar(1.15);
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [0, 3.3, z + 4.2], [0, 2.6, z + .9]], [2.8, [0, 3.2, z + 3.4], [0, 2.6, z + .9]]], lt); rd.update(lt, { seed: 1 }); rd.pose({ lx: -1.3, rx: -1.3, lf: -.4, rf: -.4 }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '📰 DURANTE DÉCADAS' }], [{ t: .2, type: 'swish' }]);

  // 11. La verdad salió casi 40 años después: un profesor investigó
  S('verdad', T.verdad, () => {
    const r = L.room({ wall: '#e6dcc8', floor: 'wood', floorColor: '#7a4e2d', shelves: true, seed: 23, plants: true }); L.bookshelf(r.props, 3.6, r.bz + .6, 2.6, 4.2); const z = r.bz + 4; L.officeDesk(r.s, 0, z, { lamp: true }); board(r.s, MAGIE, -.4, 1.66, z + .2, .5); const p = put(prof(), 0, z + 1.6, PI, r.s); const pt = T.prof - T.verdad;
    const lens = L.group(0, 0, 0, p.arms[1].userData.fore); L.cyl(.2, .2, .04, 16, L.mat('#bfe6ff', { transparent: true, opacity: .6, roughness: .1 }), 0, -.75, .2, lens).rotation.x = PI / 2; L.box(.05, .3, .05, '#5b3a22', 0, -.5, .2, lens);
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [2.8, 4.4, z - 2.4], [0, 2.8, z + 1.2]], [pt - .15, [2.4, 4.2, z - 2.2], [0, 2.9, z + 1.2]], [pt, [.2, 3.8, z - 1.8], [0, 3.1, z + 1.6]], [4.8, [.4, 3.7, z - 1.4], [0, 3.1, z + 1.6]]], lt); p.update(lt, { mood: lt > pt + 1 ? 'shock' : 'neutral', seed: 1 }); p.pose({ rx: -1.2, rf: -.5 }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '🔍 LA VERDAD' }, { k: 'pill', t0: 1.4, t1: T.prof - T.verdad, y: 400, text: '⏳ CASI 40 AÑOS DESPUÉS', style: 'font-size:56px' }, { k: 'pill', t0: T.prof - T.verdad, y: 400, text: '👨‍🏫 UN PROFESOR' }], [{ t: .2, type: 'pop' }, { t: T.prof - T.verdad, type: 'swish' }]);

  // 12. Hoy: cientos de millones de copias
  S('hoy', T.hoy, () => {
    const st = L.stage({ sky: '#f3e3c8', ground: '#e0cba8', fog: false, hemi: 2.2, sunPos: [6, 14, 10], shadowExtent: 18 }); const s = st.scene; const bs = []; for (let i = 0; i < 60; i++) bs.push(gameBox(s, -4 + (i % 6) * 1.6, .2 + Math.floor(i / 12) * .42, -2 + (Math.floor(i / 6) % 2) * 1.1, .75, (i % 3 - 1) * .05)); const ct = T.cien - T.hoy;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 9], [0, 1.4, 0]], [2.6, [0, 6.5, 13], [0, 1.4, -1]]], lt); bs.forEach((b, i) => pop(b, lt, .1 + i * .03, .2)); });
  }, [{ k: 'card', t0: T.cien - T.hoy, y: 520, text: 'CIENTOS', sub: 'DE MILLONES DE COPIAS' }], [{ t: .1, type: 'whoosh' }, { t: T.cien - T.hoy, type: 'ding' }]);

  // 13. Final: el juego para criticar a los ricos hizo rico a otro
  S('final', T.yel, () => {
    const r = parlor({ seed: 2 }); const z = r.bz + 4.5; L.table(0, z, 2.6, 1.8, r.s, '#6b4426'); board(r.s, MONO, 0, 1.66, z, .8); const e = put(lizzie(), -1.6, z, PI / 2 - .3, r.s); const d = put(darrow(true), 1.6, z, -PI / 2 + .3, r.s); const cn = coins(r.s, 12, 1, 1.62, z); const tt = T.term - T.yel;
    return pack(r.st, lt => { L.camPath(r.st.cam, [[0, [1.2, 3.5, z + 1.8], [-1.6, 3.25, z]], [tt - .1, [1.5, 3.6, z + 2.1], [-1.6, 3.25, z]], [tt + .1, [-1.2, 3.5, z + 1.8], [1.6, 3.25, z]], [5, [1.2, 4, z + 6], [1.4, 3, z]]], lt); e.update(lt, { mood: 'sad', seed: 1 }); d.update(lt, { mood: 'laugh', laugh: lt > tt, seed: 2 }); d.pose({ rx: -1.5 + Math.sin(lt * 5) * .1, rf: -.5 }); });
  }, [{ k: 'tag', t0: .3, t1: T.term - T.yel, y: 250, text: '🎩 VS. LOS RICOS…' }, { k: 'tag', t0: T.term - T.yel + .1, y: 250, text: '💰 ¡RICO A OTRO!' }], [{ t: .3, type: 'swish' }, { t: T.term - T.yel + .1, type: 'ding' }]);

  return shots;
};
