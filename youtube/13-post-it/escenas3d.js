// Short 13 — El Post-it nació de un pegamento que "falló" (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const YEL = '#ffe14d';
  const silver = () => L.person({ skin: '#f1d2b0', shirt: '#ffffff', pants: '#3a3f4a', hairStyle: 'short', hair: '#6b4226', glasses: true });
  const fry = () => L.person({ skin: '#efcfa8', shirt: '#2f6fd6', suit: undefined, pants: '#2c3558', hairStyle: 'short', hair: '#c9a66b' });
  const worker = i => L.person({ skin: ['#f1d2b0', '#e3b48c', '#d9a47c'][i % 3], suit: ['#3a3f4a', '#5d6470', '#2c3e50'][i % 3], shirt: '#3a3f4a', pants: '#2b2f38', tie: ['#c0392b', '#1d4e89', '#27a37a'][i % 3], hairStyle: ['short', 'bald', 'short', 'long'][i % 4], hair: ['#2a1c14', '#9a9a9a', '#6b4226', '#c9a66b'][i % 4] });
  const crowd = i => L.person({ skin: ['#e3b48c', '#f1c9a3', '#c98b5e', '#d9a47c'][i % 4], shirt: ['#d63031', '#2f6fd6', '#f6c400', '#27a37a', '#8e44ad'][i % 5], pants: ['#2c3558', '#3a3f4a'][i % 2], hairStyle: ['short', 'long', 'bun', 'short'][i % 4], hair: ['#1c140f', '#6b4226', '#2a1c14', '#b5835a'][i % 4] });
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });
  const pop = (o, lt, t0, d = .3, k = 1) => o.scale.setScalar(Math.max(.001, k * L.back(L.clamp((lt - t0) / d))));
  const note = (p, txt = '', c = YEL, s = 1) => L.plane(s, s, L.textTex('', { w: 256, h: 256, draw: g => { g.fillStyle = c; g.fillRect(0, 0, 256, 256); g.fillStyle = 'rgba(0,0,0,.08)'; g.fillRect(0, 0, 256, 40); g.fillStyle = '#333'; g.font = '700 44px Mont'; g.textAlign = 'center'; txt.split('|').forEach((l, i) => g.fillText(l, 128, 120 + i * 52)); } }), 0, 0, 0, p);

  function lab(o = {}) {
    const st = L.stage({ sky: '#dfe8ee', ground: '#c9d3da', fog: false, hemi: 2, sun: 1.8, sunPos: [3, 12, 8], shadowExtent: 10 }); const s = st.scene;
    L.box(24, 10, .4, '#eef2f4', 0, 5, -4, s); if (o.sign) L.plane(3, 1, L.textTex(o.sign, { w: 700, h: 230, fg: '#fff', bg: '#d32f2f' }), 3.5, 6.5, -3.78, s);
    L.table(0, 0, 5, 2, s, '#e0e0e0'); const fl = []; for (let i = 0; i < 4; i++) { const f = L.cyl(.15, .4, .8, 10, L.mat(['#9fe3ff', '#bff5a8', '#ffd0a8', '#e7c4ff'][i], { roughness: .2 }), -1.8 + i * 1.2, 1.98, -.5, s); fl.push(f); }
    return { st, s, fl };
  }
  function office(o = {}) {
    const st = L.stage({ sky: '#e9e2d4', ground: '#a8a29a', fog: false, hemi: 2, sun: 1.6, sunPos: [3, 12, 8], shadowExtent: 12 }); const s = st.scene;
    L.box(30, 10, .4, '#e9e2d4', 0, 5, -5, s); if (o.sign) L.plane(2.6, 1, L.textTex(o.sign, { w: 600, h: 230, fg: '#fff', bg: '#d32f2f' }), 0, 6.5, -4.78, s);
    return { st, s };
  }
  function church() {
    const st = L.stage({ sky: '#3b2c2a', ground: '#7a5a3a', fog: false, hemi: 1.4, sun: 1.6, sunPos: [-3, 12, 8], shadowExtent: 12 }); const s = st.scene;
    L.box(24, 12, .4, '#d9cbb0', 0, 6, -5, s); for (const x of [-4, 0, 4]) { L.box(1.6, 4, .1, L.mat('#7fb8e6', { emissive: '#4f88c0', emissiveIntensity: .6 }), x, 6.5, -4.75, s); L.box(1.6, .2, .12, '#5b3a26', x, 4.5, -4.74, s); }
    for (let r = 0; r < 2; r++) L.box(10, .9, .8, '#5b3a26', 0, .45, 2 + r * 2.4, s);
    return { st, s };
  }
  const book = (p, open = 0) => { const g = L.group(0, 0, 0, p); const a = L.group(0, 0, 0, g), b = L.group(0, 0, 0, g); L.box(1.2, .08, 1.6, '#7a1f1f', -.6, 0, 0, a); L.box(1.15, .06, 1.55, '#f6f0dc', -.6, .07, 0, a); L.box(1.2, .08, 1.6, '#7a1f1f', .6, 0, 0, b); L.box(1.15, .06, 1.55, '#f6f0dc', .6, .07, 0, b); g.userData.set = k => { a.rotation.z = -k * 1.2; b.rotation.z = k * 1.2; }; g.userData.set(open); return g; };

  const T = {
    minn: at('Minnesota'), spencer: at('Spencer Silver'), mision: at('Su misión'), pero: at('Pero le sale'), un: at('Un pegamento tan'), dedo: at('con un dedo'), para: at('Para cualquiera'), peroS: at('Pero Silver'), pegar: at('se podía pegar'),
    durante: at('Durante cinco'), nadie: at('Y nadie'), hasta: at('Hasta que'), art: at('Art Fry'), el: at('Él cantaba'), peroC: at('Pero cada vez'), caian: at('se caían', 1), entonces: at('Entonces recordó'), le: at('Le puso'), funciono: at('y funcionó'), noSe: at('No se caían'),
    tresM: at('3M lo lanzó'), casi: at('casi nadie'), laGente: at('La gente'), asi: at('Así que hicieron'), regalaron: at('lo regalaron'), repartieron: at('Repartieron'), idaho: at('de Idaho'), yCasi: at('Y casi todos'), en80: at('En 1980'), postit: at('Post-it.'), hoy: at('Hoy se'), yTodo: at('Y todo empezó'), noPegaba: at('no pegaba'),
  };
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: el peor pegamento del mundo → un escritorio lleno de Post-its
  S('gancho', 0, () => {
    const { st, s, fl } = lab(); const p = put(silver(), 0, -1.6, 0, s); const ns = []; for (let i = 0; i < 9; i++) { const n = note(s, '', [YEL, '#ff9ec7', '#9fe3a8', '#8fd3ff'][i % 4], .7); n.position.set((i % 3 - 1) * .9, 3 + Math.floor(i / 3) * .9, -3.75); n.rotation.z = (i % 2 - .5) * .15; ns.push(n); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.8, 8], [0, 2.8, 0]], [2.4, [0, 4, 7], [0, 3, -1]], [5.1, [0, 4.4, 4], [0, 4, -3.7]]], lt); p.update(lt, { mood: lt < 2.4 ? 'shock' : 'proud', seed: 1 }); ns.forEach((n, i) => pop(n, lt, 2.6 + i * .12, .25)); });
  }, [{ k: 'card', t0: .3, y: 520, text: '😖 EL PEOR', sub: 'PEGAMENTO DEL MUNDO' }, { k: 'tag', t0: 2.6, y: 250, text: '…Y LO TIENES TÚ 📝' }], [{ t: .3, type: 'thud' }, { t: 2.6, type: 'pop' }, { t: 3, type: 'pop' }]);

  // 2. Minnesota 1968: Spencer Silver en 3M
  S('minn', T.minn, () => {
    const st = L.stage({ sky: '#9fc9e6', ground: '#e8eef2', sunPos: [-8, 14, 10], shadowExtent: 20 }); const s = st.scene; const b = L.group(0, 0, -8, s); L.box(16, 7, 8, '#c9ced4', 0, 3.5, 0, b); for (let i = -3; i <= 3; i++) L.box(1.4, 1.2, .1, '#7fb8e6', i * 2, 4.5, 4.02, b); L.plane(3.6, 1.6, L.textTex('3M', { w: 600, h: 260, fg: '#fff', bg: '#d32f2f' }), 0, 6.2, 4.05, b); for (const x of [-12, 12]) L.pine(x, -4, 1, s); const p = put(silver(), 0, 2, 0, s);
    const sp = T.spencer - T.minn;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 8, 24], [0, 3.5, -6]], [sp, [0, 4.6, 14], [0, 3, -1]], [5.5, [0, 3.6, 9], [0, 2.8, 2]]], lt); p.update(lt, { mood: 'happy', seed: 1 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇺🇸 MINNESOTA · 1968', style: 'font-size:56px' }, { k: 'pill', t0: T.spencer - T.minn, y: 400, text: '🧪 SPENCER SILVER' }], [{ t: .1, type: 'whoosh' }, { t: T.spencer - T.minn, type: 'pop' }]);

  // 3. Misión: pegamento súper fuerte para aviones
  S('mision', T.mision, () => {
    const st = L.stage({ sky: '#8ec9f2', ground: '#9aa3ad', sunPos: [-8, 14, 10], shadowExtent: 20 }); const s = st.scene; const pl = L.plane3d(s, '#ffffff'); pl.position.set(0, 4, 0); pl.rotation.y = PI / 2; L.clouds(s, 5, 12);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-6, 7, 24], [0, 4, 0]], [3.6, [5, 6.5, 21], [0, 4, 0]]], lt); pl.rotation.z = Math.sin(lt) * .08; pl.position.y = 4 + Math.sin(lt * 1.5) * .2; });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🎯 SU MISIÓN' }, { k: 'card', t0: 1.4, y: 520, text: '💪 SÚPER', sub: 'PEGAMENTO PARA AVIONES' }], [{ t: .1, type: 'whoosh' }, { t: 1.4, type: 'ding' }]);

  // 4. Le sale todo lo contrario: tan débil que se despega con un dedo
  S('debil', T.pero, () => {
    const { st, s } = lab({ sign: '3M' }); const p = put(silver(), 0, -1.6, 0, s); const pa = L.box(1.6, .05, 1.2, '#ffffff', 0, 1.72, .5, s); const n = note(s, '', YEL, .9); n.rotation.x = -PI / 2;
    const dt = T.dedo - T.pero;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.6, 7.5], [0, 2.6, 0]], [dt, [0, 4.2, 4.6], [0, 1.8, .5]], [5.6, [0, 3.6, 3.8], [0, 1.8, .5]]], lt); const k = L.clamp((lt - dt) / .6); n.position.set(0, 1.76 + k * .9, .5); n.rotation.x = -PI / 2 + k * .8; p.update(lt, { mood: lt > dt ? 'shock' : 'neutral', seed: 1 }); p.pose(lt > dt - .4 ? { rx: -1.4, rf: -.6 } : {}); });
  }, [{ k: 'stamp', t0: .6, y: 330, text: 'AL REVÉS', rot: -8 }, { k: 'pill', t0: T.un - T.pero, y: 1080, text: '🥴 SÚPER DÉBIL' }], [{ t: .6, type: 'thud' }, { t: T.un - T.pero, type: 'pop' }, { t: T.dedo - T.pero, type: 'swish' }]);

  // 5. Un fracaso
  S('fracaso', T.para, () => {
    const { st, s } = office({ sign: '3M' }); const ws = [0, 1, 2].map(i => put(worker(i), -2.2 + i * 2.2, -1, 0, s)); const p = put(silver(), -3.4, 2.4, PI * .8, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 10.5], [0, 2.8, 0]], [1.8, [0, 3.8, 9.5], [0, 2.8, 0]]], lt); ws.forEach((w, i) => { w.update(lt, { mood: 'laugh', laugh: true, seed: i }); }); });
  }, [{ k: 'stamp', t0: .4, y: 330, text: 'FRACASO', rot: -8 }], [{ t: .4, type: 'thud' }]);

  // 6. Pero se podía pegar y despegar una y otra vez
  S('despegar', T.peroS, () => {
    const st = L.stage({ sky: '#f6f0dc', ground: '#e8dcc0', fog: false, hemi: 2.2 }); const s = st.scene; L.box(6, .1, 4, '#ffffff', 0, 1.5, 0, s); const n = note(s, '', YEL, 1.4); n.rotation.x = -PI / 2;
    const pt = T.pegar - T.peroS;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5, 5], [0, 1.6, 0]], [4.2, [1, 4.4, 4], [0, 1.6, 0]]], lt); const u = Math.max(0, lt - pt); const k = Math.abs(Math.sin(u * 3)); n.position.set(0, 1.57 + k * .8, 0); n.rotation.x = -PI / 2 + k * .6; });
  }, [{ k: 'tag', t0: .2, y: 250, text: '🤔 ALGO RARO' }, { k: 'pill', t0: T.pegar - T.peroS, y: 400, text: '🔁 PEGA Y DESPEGA' }], [{ t: .2, type: 'tick' }, { t: T.pegar - T.peroS, type: 'pop' }, { t: T.pegar - T.peroS + 1, type: 'pop' }, { t: T.pegar - T.peroS + 2, type: 'pop' }]);

  // 7. 5 años mostrándolo… nadie le encontró uso
  S('nadie', T.durante, () => {
    const { st, s } = office({ sign: '3M' }); const p = put(silver(), -2.2, 1, .5, s); const ws = [0, 1, 2].map(i => put(worker(i + 1), .8 + i * 1.6, -.4 + (i % 2) * .6, -.4, s));
    const nt = T.nadie - T.durante;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 11], [0, 2.8, 0]], [5.2, [0, 3.6, 9], [0, 2.8, 0]]], lt); p.update(lt, { mood: lt > nt ? 'sad' : 'happy', talk: lt < nt, seed: 1 }); p.pose(lt < nt ? { rx: -1.2 } : {}); ws.forEach((w, i) => w.update(lt, { mood: lt > nt ? 'side' : 'neutral', shake: lt > nt, seed: i })); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '⏳ 5 AÑOS' }, { k: 'stamp', t0: T.nadie - T.durante + .3, y: 1080, text: '¿USO?', rot: -8 }], [{ t: .2, type: 'tick' }, { t: T.nadie - T.durante + .3, type: 'thud' }]);

  // 8. Art Fry y su problema en la iglesia: el coro
  S('iglesia', T.hasta, () => {
    const { st, s } = church(); const f = put(fry(), 0, 0, 0, s); const cs = [crowd(0), crowd(3)].map((p, i) => put(p, i ? 1.8 : -1.8, -.4, 0, s));
    const at2 = T.art - T.hasta;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.2, 12], [0, 3, -1]], [at2, [0, 3.8, 9.5], [0, 3, 0]], [6, [0, 3.6, 7.5], [0, 3.2, 0]]], lt); [f, ...cs].forEach((p, i) => p.update(lt, { mood: 'happy', talk: lt > T.el - T.hasta, seed: i })); });
  }, [{ k: 'pill', t0: T.art - T.hasta, y: 400, text: '⛪ ART FRY' }, { k: 'tag', t0: T.el - T.hasta, y: 250, text: '🎶 EN EL CORO' }], [{ t: T.art - T.hasta, type: 'pop' }, { t: T.el - T.hasta, type: 'swish' }]);

  // 9. Los papelitos se caían
  S('caian', T.peroC, () => {
    const st = L.stage({ sky: '#3b2c2a', ground: '#7a5a3a', fog: false, hemi: 2, sun: 1.6 }); const s = st.scene; const b = book(s, 0); b.position.set(0, 3, 0); b.rotation.x = .9; const ps = []; for (let i = 0; i < 4; i++) { const p = L.box(.25, .9, .02, '#ffffff', -.4 + i * .3, 3.6, 0, s); ps.push(p); }
    const ct = T.caian - T.peroC;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 4.5], [0, 2.8, 0]], [3.1, [0, 3.2, 5.5], [0, 2.6, 0]]], lt); const o = L.clamp((lt - .4) / .6); b.userData.set(o); ps.forEach((p, i) => { const k = Math.max(0, lt - ct + .8 - i * .12); p.position.y = 3.6 - k * k * 6; p.rotation.z = k * (i % 2 ? 3 : -3); p.position.x = -.4 + i * .3 + k * (i - 1.5) * .6; }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '📖 CADA VEZ…' }, { k: 'stamp', t0: T.caian - T.peroC, y: 1080, text: '¡SE CAEN!', rot: -8 }], [{ t: .2, type: 'swish' }, { t: T.caian - T.peroC, type: 'swish' }]);

  // 10. Recordó el pegamento de Silver: idea
  S('idea', T.entonces, () => {
    const { st, s } = church(); const f = put(fry(), 0, 0, 0, s); const bulb = L.ball(.45, 1, L.mat('#ffe14d', { emissive: '#ffd000', emissiveIntensity: 1.2 }), 0, 4.6, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 8], [0, 3.2, 0]], [2.1, [0, 3.8, 6.5], [0, 3.6, 0]]], lt); f.update(lt, { mood: lt > .5 ? 'shock' : 'neutral', seed: 2 }); pop(bulb, lt, .5); });
  }, [{ k: 'pill', t0: .6, y: 400, text: '💡 ¡EL PEGAMENTO!' }], [{ t: .5, type: 'ding' }]);

  // 11. Le pone un poquito… y funciona
  S('funciona', T.le, () => {
    const st = L.stage({ sky: '#3b2c2a', ground: '#7a5a3a', fog: false, hemi: 2, sun: 1.6 }); const s = st.scene; const b = book(s, 1); b.position.set(0, 3, 0); b.rotation.x = .9; const ps = []; for (let i = 0; i < 3; i++) { const n = note(s, '', YEL, .5); n.position.set(-.8 + i * .4, 3.7, .45); n.rotation.x = -.68; ps.push(n); }
    const ft = T.funciono - T.le;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.8, 4.5], [0, 3, 0]], [4.8, [.6, 3.6, 5.2], [0, 3, 0]]], lt); ps.forEach((n, i) => pop(n, lt, .5 + i * .3, .25)); b.rotation.z = lt > ft ? Math.sin((lt - ft) * 6) * .25 : 0; });
  }, [{ k: 'card', t0: T.funciono - T.le + .2, y: 520, text: '✅ ¡SIRVE!' }, { k: 'pill', t0: T.noSe - T.le, y: 1080, text: 'NO SE CAEN · NO DAÑAN' }], [{ t: .5, type: 'pop' }, { t: .8, type: 'pop' }, { t: 1.1, type: 'pop' }, { t: T.funciono - T.le + .2, type: 'ding' }]);

  // 12. 1977: lo lanzan… y casi nadie lo compra
  S('lanzan', T.tresM, () => {
    const st = L.stage({ sky: '#8ec9f2', ground: '#c9c1ad', sunPos: [-8, 14, 10], shadowExtent: 16 }); const s = st.scene; const sto = L.store(s, { name: 'PRESS ’N PEEL', wall: '#f0e6d0', trim: '#c0392b', signBg: YEL, signFg: '#c0392b', w: 12, z: -2 }); const clerk = put(worker(0), 3, 1, -.3, s); const pass = [0, 1].map(i => put(crowd(i + 2), -7 + i * 2, 3, PI / 2, s));
    const ct = T.casi - T.tresM;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5, 16], [0, 3, -2]], [5.6, [1, 4, 12], [1, 2.8, 0]]], lt); clerk.update(lt, { mood: lt > ct ? 'sad' : 'happy', seed: 1 }); pass.forEach((p, i) => { p.root.position.x = -7 + i * 2 + lt * 2.4; p.update(lt, { walk: true, seed: i }); }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '1977' }, { k: 'stamp', t0: T.casi - T.tresM, y: 1080, text: 'NO VENDE', rot: -8 }, { k: 'pill', t0: T.laGente - T.tresM, y: 400, text: '🤷 ¿PARA QUÉ SIRVE?' }], [{ t: .1, type: 'tick' }, { t: T.casi - T.tresM, type: 'thud' }, { t: T.laGente - T.tresM, type: 'pop' }]);

  // 13. Algo arriesgado: lo regalaron en Idaho
  S('regalan', T.asi, () => {
    const st = L.stage({ sky: '#8ec9f2', ground: '#c9c1ad', sunPos: [-8, 14, 10], shadowExtent: 20 }); const s = st.scene; L.house(-8, -8, s); L.house(8, -9, s, '#dfe8ee', '#2c3e50'); L.pine(-13, -3, 1, s); L.pine(13, -3, 1, s); L.clouds(s, 4);
    const rep = put(worker(2), 0, 0, 0, s); const ps = []; for (let i = 0; i < 6; i++) ps.push(put(crowd(i), (i % 3 - 1) * 2.6, 3 + Math.floor(i / 3) * 2, PI, s)); const ns = ps.map(p => { const n = note(p.body, '', YEL, .5); n.position.set(.45, 2.1, .4); n.rotation.y = -.3; return n; });
    const rt = T.regalaron - T.asi, it = T.idaho - T.asi;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 10], [0, 2.8, 1]], [rt, [0, 4.4, 11], [0, 2.8, 1]], [8, [0, 7, 17], [0, 2.4, 2]]], lt); rep.update(lt, { mood: 'happy', seed: 1, talk: true }); rep.pose({ rx: -1.3 + Math.sin(lt * 4) * .3 }); ps.forEach((p, i) => { p.root.rotation.y = 0; p.update(lt, { mood: lt > rt + 1 + i * .2 ? 'happy' : 'neutral', seed: i }); }); ns.forEach((n, i) => pop(n, lt, rt + .6 + i * .2, .25)); });
  }, [{ k: 'pill', t0: T.regalaron - T.asi, y: 400, text: '🎁 GRATIS' }, { k: 'tag', t0: T.idaho - T.asi, y: 250, text: '📍 IDAHO' }, { k: 'card', t0: T.yCasi - T.asi + .3, y: 520, text: '👍 SÍ', sub: 'LO COMPRARÍAN' }], [{ t: T.regalaron - T.asi, type: 'pop' }, { t: T.idaho - T.asi, type: 'whoosh' }, { t: T.yCasi - T.asi + .3, type: 'ding' }]);

  // 14. 1980: nombre nuevo, Post-it
  S('postit', T.en80, () => {
    const st = L.stage({ sky: YEL, ground: YEL, fog: false, hemi: 2.4 }); const s = st.scene; const n = note(s, 'Post-it', YEL, 3.2); n.position.set(0, 3, 0); const ns = []; for (let i = 0; i < 8; i++) { const m = note(s, '', ['#ff9ec7', '#9fe3a8', '#8fd3ff', '#ffb34d'][i % 4], 1.2); const a = i / 8 * PI * 2; m.position.set(Math.cos(a) * 3.2, 3 + Math.sin(a) * 3.8, -1); m.rotation.z = a; ns.push(m); }
    const pt = T.postit - T.en80;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 11], [0, 3, 0]], [3.9, [0, 3, 9.5], [0, 3, 0]]], lt); pop(n, lt, 0); n.rotation.z = Math.sin(lt * 2) * .05; ns.forEach((m, i) => pop(m, lt, .2 + i * .08, .25)); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇺🇸 1980' }, { k: 'card', t0: T.postit - T.en80, y: 1080, text: 'POST-IT' }], [{ t: .1, type: 'whoosh' }, { t: T.postit - T.en80, type: 'ding' }]);

  // 15. Hoy: miles de millones al año… de un pegamento que no pegaba
  S('final', T.hoy, () => {
    const { st, s } = office(); const p = put(worker(1), 2.8, 1, -.5, s); L.desk(s, L.screenTex([{ t: 'TAREAS', s: 70 }], { title: '' })); const ns = []; L.seed(15); for (let i = 0; i < 24; i++) { const n = note(s, '', ['#ffe14d', '#ff9ec7', '#9fe3a8', '#8fd3ff'][i % 4], .55); n.position.set((L.rnd() - .5) * 9, 1.5 + L.rnd() * 6, -4.75); n.rotation.z = (L.rnd() - .5) * .4; ns.push(n); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.6, 9], [0, 3.4, -2]], [4.9, [0, 5, 14], [0, 3.6, -3]]], lt); ns.forEach((n, i) => pop(n, lt, i * .06, .2)); p.update(lt, { mood: 'happy', seed: 1 }); });
  }, [{ k: 'card', t0: .3, y: 520, text: '📝 MILES', sub: 'DE MILLONES AL AÑO' }, { k: 'tag', t0: T.noPegaba - T.hoy, y: 250, text: '😄 …QUE NO PEGABA' }], [{ t: .3, type: 'ding' }, { t: T.noPegaba - T.hoy, type: 'pop' }]);

  return shots;
};
