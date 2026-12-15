// Short 11 — Ray Kroc y los hermanos McDonald (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const kroc = () => L.person({ skin: '#e8c49a', suit: '#5d6470', shirt: '#5d6470', pants: '#3d424b', tie: '#1d4e89', hairStyle: 'bald', hair: '#9a9a9a' });
  const dick = () => L.person({ skin: '#efcfa8', shirt: '#ffffff', pants: '#2b2f38', apron: '#ffffff', cap: '#ffffff', hairStyle: 'short', hair: '#4a3324', glasses: true });
  const mac = () => L.person({ skin: '#e8c49a', shirt: '#ffffff', pants: '#2b2f38', apron: '#ffffff', cap: '#ffffff', hairStyle: 'short', hair: '#3a2a1c', scale: 1.06 });
  const crowd = i => L.person({ skin: ['#e3b48c', '#f1c9a3', '#c98b5e', '#d9a47c'][i % 4], shirt: ['#d63031', '#2f6fd6', '#f6c400', '#27a37a', '#8e44ad'][i % 5], pants: ['#2c3558', '#3a3f4a'][i % 2], hairStyle: ['short', 'long', 'bun', 'short'][i % 4], hair: ['#1c140f', '#6b4226', '#2a1c14', '#b5835a'][i % 4] });
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });
  const pop = (o, lt, t0, d = .3) => o.scale.setScalar(Math.max(.001, L.back(L.clamp((lt - t0) / d))));

  function cali(o = {}) {
    const st = L.stage({ sky: o.sky || '#8ec9f2', ground: o.ground || '#c9c1ad', sunPos: [-8, 16, 12], shadowExtent: o.ext || 20, sun: o.sun ?? 2.6, hemi: o.hemi }); const s = st.scene; L.seed(o.seed || 2);
    L.box(60, .05, 6, '#3c3f45', 0, .03, 9, s); for (let i = -4; i <= 4; i++) L.box(2, .06, .2, '#f6c400', i * 6, .05, 9, s);
    for (const x of [-14, 14]) L.palm(x, -6, 1, s); L.clouds(s, 5);
    return { st, s };
  }
  const restaurant = (s, sign = "McDONALD'S", x = 0, z = 0, sc = 1) => { const g = L.mcd(s, sign); g.position.set(x, 0, z); g.scale.setScalar(sc); return g; };
  const globe = (s, x, y, z, r = 1.4) => { const g = L.group(x, y, z, s); L.ball(r, 2, '#2f6fd6', 0, 0, 0, g); L.seed(4); for (let i = 0; i < 9; i++) { const p = L.ball(r * .32, 0, '#4caf50', 0, 0, 0, g); const a = L.rnd() * PI * 2, b = (L.rnd() - .5) * 2.4; p.position.set(Math.cos(a) * Math.cos(b) * r * .82, Math.sin(b) * r * .82, Math.sin(a) * Math.cos(b) * r * .82); } return g; };
  const sale = (s, x, z, txt = 'SE VENDE') => { const g = L.group(x, 0, z, s); L.box(.15, 2.2, .15, '#7a4e2d', 0, 1.1, 0, g); L.plane(2, 1, L.textTex(txt, { w: 600, h: 300, fg: '#d63031', bg: '#ffffff' }), 0, 2.2, .1, g); return g; };

  const T = {
    yAl: at('Y al final'), cali: at('California, 1948'), dos: at('Dos hermanos'), yse: at('Y se les'), cocina: at('una cocina'), hamb: at('Hamburguesa lista'), en54: at('En 1954'), ray: at('Se llama Ray'), ve: at('Ve las'), mina: at('una mina'), les: at('Les convence'), pero: at('Pero los'), krocQ: at('Kroc quería'),
    entonces: at('Entonces descubrió'), noHamb: at('no las hamburguesas'), sino: at('sino los'), compraba: at('Compraba el'), alquilaba: at('se lo alquilaba'), en61: at('En 1961'), dosSiete: at('2,7 millones'), prometio: at('Y les prometió'), ese: at('Ese porcentaje'), hoy: at('Hoy serían'),
    peor: at('Y lo peor'), sinNombre: at('pero sin el'), tuvieron: at('Tuvieron que'), krocAbrio: at('Y Kroc abrió'), pocos: at('Pocos años'), cerro: at('cerró'), hoyHay: at('Hoy hay'), ninguno: at('y ninguno'),
  };
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. GANCHO: Kroc se lleva el letrero; los hermanos miran
  S('gancho', 0, () => {
    const { st, s } = cali(); restaurant(s, "McDONALD'S", 0, -7); const k = put(kroc(), 2.4, 1, -.3, s); const d = put(dick(), -1.6, 0, .3, s); const m = put(mac(), -3.4, -.4, .4, s); const mixer = L.machine(s); mixer.position.set(3.3, 2.2, 1.7); mixer.scale.setScalar(.6);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 14], [0, 3, -2]], [3.9, [1, 3.4, 10], [0, 2.6, 0]]], lt); k.update(lt, { mood: 'smug', seed: 1 }); k.pose({ rx: -.6, rf: -.8 }); d.update(lt, { mood: 'shock', seed: 2 }); m.update(lt, { mood: 'shock', seed: 3 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🥤 UN VENDEDOR' }, { k: 'card', t0: 1.5, y: 520, text: '😱 TODO', sub: 'SE LO QUITÓ' }], [{ t: .1, type: 'whoosh' }, { t: 1.5, type: 'thud' }]);

  // 2. ni su propio apellido
  S('apellido', T.yAl, () => {
    const st = L.stage({ sky: '#2c3e50', ground: '#2c3e50', fog: false, hemi: 2 }); const s = st.scene; const sign = L.plane(5, 1.4, L.textTex("McDONALD", { w: 1100, h: 300, fg: '#ffffff', bg: '#d32f2f' }), 0, 3, 0, s); const bar = L.box(5.8, .3, .1, '#111', 0, 3, .1, s); bar.rotation.z = -.25;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 14], [0, 3, 0]], [2.8, [0, 3, 12.5], [0, 3, 0]]], lt); bar.scale.x = Math.max(.001, L.ease(L.clamp((lt - 1.2) / .3))); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'NI SU APELLIDO' }], [{ t: 1.2, type: 'swish' }]);

  // 3. California 1948: los dos hermanos
  S('hermanos', T.cali, () => {
    const { st, s } = cali({ seed: 3 }); restaurant(s, "McDONALD'S", 0, -5); const d = put(dick(), -1.1, 1.5, .15, s); const m = put(mac(), 1.1, 1.5, -.15, s); L.car(-9, 9, '#5dade2', s, PI / 2);
    const dt = T.dos - T.cali;
    return pack(st, lt => { L.camPath(st.cam, [[0, [-6, 8, 24], [0, 3, -4]], [dt, [0, 4, 13], [0, 2.8, 0]], [6, [0, 3.4, 9.5], [0, 2.6, 1]]], lt); d.update(lt, { mood: 'happy', seed: 1, talk: lt > dt + .6 && lt < dt + 2 }); m.update(lt, { mood: 'happy', seed: 2 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '🇺🇸 CALIFORNIA · 1948' }, { k: 'pill', t0: T.dos - T.cali + .4, y: 400, text: '👨‍🍳 DICK Y MAC' }], [{ t: .1, type: 'whoosh' }, { t: T.dos - T.cali + .4, type: 'pop' }]);

  // 4. Una cocina como una fábrica
  S('fabrica', T.yse, () => {
    const st = L.stage({ sky: '#f4f1ea', ground: '#d9d2c3', fog: false, sunPos: [3, 12, 8], shadowExtent: 10, hemi: 2.2 }); const s = st.scene; L.box(20, 8, .4, '#ffffff', 0, 4, -3, s); const belt = L.box(10, .3, 1.4, '#555', 0, 1.6, 0, s); L.box(10, 1.4, 1.2, '#9aa3ad', 0, .75, 0, s);
    const bs = []; for (let i = 0; i < 6; i++) { const b = L.burger(s, .45); bs.push(b); } const cooks = [0, 1, 2].map(i => put(i % 2 ? mac() : dick(), -3 + i * 3, -1.4, 0, s));
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5, 10], [0, 2, 0]], [4.2, [1.5, 4, 8], [0, 2, 0]]], lt); bs.forEach((b, i) => { b.position.set(-5 + ((lt * 2.4 + i * 1.7) % 10), 1.78, 0); }); cooks.forEach((c, i) => { c.pose({ rx: -1 + Math.sin(lt * 8 + i) * .3, lx: -1 + Math.cos(lt * 8 + i) * .3 }); c.update(lt, { seed: i, mood: 'proud' }); }); });
  }, [{ k: 'tag', t0: T.cocina - T.yse, y: 250, text: '🏭 COMO UNA FÁBRICA', style: 'font-size:56px' }], [{ t: T.cocina - T.yse, type: 'pop' }]);

  // 5. Lista en 30 segundos
  S('treinta', T.hamb, () => {
    const st = L.stage({ sky: '#d32f2f', ground: '#d32f2f', fog: false, hemi: 2.2 }); const s = st.scene; const b = L.burger(s, 1.3); b.position.set(0, 2.2, 0);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.2, 7], [0, 2.6, 0]], [2, [0, 3.8, 6], [0, 2.6, 0]]], lt); b.rotation.y = lt * 1.5; pop(b, lt, 0); });
  }, [{ k: 'card', t0: .4, y: 1040, text: '⏱️ 30 SEG' }], [{ t: 0, type: 'pop' }, { t: .4, type: 'ding' }]);

  // 6. 1954: llega Ray Kroc, vendedor de batidoras, 52 años
  S('kroc', T.en54, () => {
    const { st, s } = cali({ seed: 5 }); restaurant(s, "McDONALD'S", 0, -7); const k = put(kroc(), -6, 2, PI / 2, s); const mixer = L.machine(s); mixer.scale.setScalar(.6); const car = L.car(-9, 6, '#8e44ad', s, 0);
    const rt = T.ray - T.en54;
    return pack(st, lt => { L.camPath(st.cam, [[0, [2, 4, 14], [-3, 2.6, 1]], [rt, [1, 3.6, 10], [-1, 2.6, 1]], [6, [1.2, 3.2, 7.5], [0, 2.6, 1]]], lt); const x = Math.min(0, -6 + lt * 2.2); k.root.position.x = x; k.root.rotation.y = x < 0 ? PI / 2 : 0; k.update(lt, { walk: x < 0, mood: x < 0 ? 'neutral' : 'smug', seed: 1 }); k.pose(x < 0 ? {} : { rx: -.7 }); mixer.position.set(x + .9, x < 0 ? 1.5 : 2.3, x < 0 ? 2.4 : 2.6); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '1954' }, { k: 'pill', t0: T.ray - T.en54, y: 400, text: '🥤 RAY KROC · 52 AÑOS' }], [{ t: .1, type: 'tick' }, { t: T.ray - T.en54, type: 'pop' }]);

  // 7. Ve las filas… una mina de oro
  S('filas', T.ve, () => {
    const { st, s } = cali({ seed: 6 }); restaurant(s, "McDONALD'S", 0, -7); const q = []; for (let i = 0; i < 9; i++) q.push(put(crowd(i), -1 + (i % 2) * .4, -3.4 + i * 1.3, PI, s)); const k = put(kroc(), 3.4, 4, -.35, s);
    const mt = T.mina - T.ve;
    return pack(st, lt => { L.camPath(st.cam, [[0, [8, 6, 16], [1, 2, -1]], [1.8, [5.5, 3.8, 11.5], [2.4, 2.8, 2]]], lt); q.forEach((p, i) => p.update(lt, { seed: i, talk: i % 3 === 0 })); k.update(lt, { mood: lt > mt ? 'smug' : 'shock', seed: 1, look: -.3 }); });
  }, [{ k: 'card', t0: T.mina - T.ve, y: 520, text: '💰 ORO' }], [{ t: T.mina - T.ve, type: 'ding' }]);

  // 8. Franquicias por todo el país
  S('franquicias', T.les, () => {
    const { st, s } = cali({ seed: 7, ground: '#9fd46a', ext: 40 }); const rs = []; L.seed(8); for (let i = 0; i < 9; i++) { const r = restaurant(s, "McDONALD'S", (i % 3 - 1) * 12, -(Math.floor(i / 3)) * 12 - 4, .7); rs.push(r); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 14, 22], [0, 0, -12]], [3.3, [0, 22, 26], [0, 0, -14]]], lt); rs.forEach((r, i) => { const k = L.back(L.clamp((lt - i * .15) / .3)); r.scale.setScalar(Math.max(.001, .7 * k)); }); });
  }, [{ k: 'pill', t0: .5, y: 400, text: '📍 FRANQUICIAS' }, { k: 'tag', t0: T.les - T.les + 1.8, y: 250, text: '🇺🇸 TODO EL PAÍS' }], [{ t: 0, type: 'pop' }, { t: .6, type: 'pop' }, { t: 1.2, type: 'pop' }]);

  // 9. Los hermanos: despacio / Kroc: el mundo
  S('mundo', T.pero, () => {
    const { st, s } = cali({ seed: 9 }); const d = put(dick(), -2.8, 0, .3, s); const m = put(mac(), -1.2, -.4, .2, s); const k = put(kroc(), 2.8, 0, -.3, s); const gl = globe(s, 2.8, 5.4, 0, 1.1);
    const kt = T.krocQ - T.pero;
    return pack(st, lt => { L.camPath(st.cam, [[0, [-2, 3.6, 8.5], [-2, 2.6, 0]], [kt - .01, [-2, 3.4, 8], [-2, 2.6, 0]], [kt, [2.8, 4, 9], [2.8, 3.4, 0]], [3.7, [2.8, 3.6, 8], [2.8, 3.4, 0]]], lt); d.update(lt, { mood: 'worried', seed: 1, shake: lt < kt }); m.update(lt, { mood: 'worried', seed: 2 }); k.update(lt, { mood: 'smug', seed: 3 }); k.pose({ rx: -2.6, lx: -2.6 }); gl.rotation.y = lt; pop(gl, lt, kt); });
  }, [{ k: 'pill', t0: .3, y: 400, text: '🐢 DESPACIO', t1: T.krocQ - T.pero }, { k: 'tag', t0: T.krocQ - T.pero, y: 250, text: '🌎 EL MUNDO' }], [{ t: .3, type: 'pop' }, { t: T.krocQ - T.pero, type: 'whoosh' }]);

  // 10. El verdadero negocio: no hamburguesas… terrenos
  S('terrenos', T.entonces, () => {
    const { st, s } = cali({ seed: 10, ground: '#b5a27a' }); const b = L.burger(s, 1.2); b.position.set(0, 2.4, 0); const lots = []; for (let i = 0; i < 4; i++) { const l = L.group((i % 2 - .5) * 6, 0, -Math.floor(i / 2) * 5, s); L.box(5, .1, 4, '#8fbf5a', 0, .06, 0, l); sale(l, 0, 0); lots.push(l); }
    const nt = T.noHamb - T.entonces, si = T.sino - T.entonces;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.6, 7], [0, 2.4, 0]], [si, [0, 4, 8], [0, 2.4, 0]], [si + .6, [0, 14, 17], [0, 0, -3]], [5, [0, 15, 18], [0, 0, -3]]], lt); b.visible = lt < si; b.rotation.y = lt; lots.forEach((l, i) => { l.visible = lt > si; pop(l, lt, si + i * .15); }); });
  }, [{ k: 'stamp', t0: T.noHamb - T.entonces, y: 1080, text: '🍔 NO', rot: -8, t1: T.sino - T.entonces }, { k: 'card', t0: T.sino - T.entonces + .3, y: 520, text: 'TERRENOS', y: 1040 }], [{ t: T.noHamb - T.entonces, type: 'thud' }, { t: T.sino - T.entonces + .3, type: 'ding' }]);

  // 11. Compraba el lote y se lo alquilaba
  S('alquiler', T.compraba, () => {
    const { st, s } = cali({ seed: 11 }); restaurant(s, "McDONALD'S", 0, -8, .8); const k = put(kroc(), -1.3, 1, .45, s); const f = put(crowd(2), 1.3, 1, -.45, s); const cash = []; for (let i = 0; i < 4; i++) { const c = L.money(0, 0, 0, s, .6); c.visible = false; cash.push(c); }
    const at2 = T.alquilaba - T.compraba;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.8, 11], [0, 2.6, 0]], [2.6, [0, 3.6, 10], [0, 2.6, 0]]], lt); k.update(lt, { mood: 'smug', seed: 1 }); f.update(lt, { mood: 'worried', seed: 2 }); f.pose(lt > at2 ? { lx: -1.2 } : {}); cash.forEach((c, i) => { const q = lt - at2 - i * .25; c.visible = q > 0; const u = L.clamp(q / .5); c.position.set(L.lerp(1, -1, u), 2.2 + Math.sin(u * PI) * .8, 1.8); }); });
  }, [{ k: 'pill', t0: .2, y: 400, text: '🏠 EL LOTE ES SUYO' }, { k: 'pill', t0: T.alquilaba - T.compraba, y: 490, text: '💵 ALQUILER' }], [{ t: .2, type: 'pop' }, { t: T.alquilaba - T.compraba, type: 'ding' }]);

  // 12. 1961: les compra todo por 2,7 millones
  S('compra', T.en61, () => {
    const { st, s } = cali({ seed: 12 }); L.table(0, 0, 4, 2, s, '#6b4226'); const k = put(kroc(), 0, -2, 0, s); const d = put(dick(), -2.8, 1, .6, s); const m = put(mac(), 2.8, 1, -.6, s); const ms = []; for (let i = 0; i < 9; i++) ms.push(L.money((i % 3 - 1) * .9, 1.65 + Math.floor(i / 3) * .36, .2, s, .6));
    const mt = T.dosSiete - T.en61;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5, 10], [0, 2.4, 0]], [4, [0, 4.4, 8], [0, 2.2, 0]]], lt); ms.forEach((c, i) => pop(c, lt, mt + i * .06, .2)); k.update(lt, { mood: 'smug', seed: 1 }); d.update(lt, { mood: 'neutral', seed: 2 }); m.update(lt, { mood: 'neutral', seed: 3 }); });
  }, [{ k: 'tag', t0: .1, y: 250, text: '1961' }, { k: 'card', t0: T.dosSiete - T.en61, y: 520, text: '$2,7 M', sub: 'POR TODO' }], [{ t: .1, type: 'tick' }, { t: T.dosSiete - T.en61, type: 'ding' }]);

  // 13. El 1% de palabra
  S('palabra', T.prometio, () => {
    const { st, s } = cali({ seed: 13 }); const k = put(kroc(), 1.2, 0, -PI / 2.2, s); const m = put(mac(), -1.2, 0, PI / 2.2, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 13], [0, 3, 0]], [3.9, [0, 4.2, 11.5], [0, 3, 0]]], lt); const sh = Math.sin(lt * 10) * .12; k.pose({ rx: -1.3 + sh }); m.pose({ rx: -1.3 - sh }); k.update(lt, { mood: 'smug', seed: 1, talk: lt < 1.5 }); m.update(lt, { mood: 'happy', seed: 2 }); });
  }, [{ k: 'card', t0: .7, y: 520, text: '1% 🤝', sub: 'DE PALABRA' }, { k: 'tag', t0: T.prometio - T.prometio + 2.8, y: 250, text: '♾️ PARA SIEMPRE' }], [{ t: .7, type: 'ding' }, { t: 2.8, type: 'pop' }]);

  // 14. Nunca se pagó; hoy serían cientos de millones al año
  S('nunca', T.ese, () => {
    const st = L.stage({ sky: '#1d2438', ground: '#1d2438', fog: false, hemi: 1.8 }); const s = st.scene; const ms = []; L.seed(14); for (let i = 0; i < 30; i++) { const c = L.money((L.rnd() - .5) * 6, 0, (L.rnd() - .5) * 3, s, .6); c.userData.y = 6 + L.rnd() * 6; c.userData.r = L.rnd() * 6; ms.push(c); }
    const ht = T.hoy - T.ese;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3, 10], [0, 3, 0]], [3.8, [0, 3, 8.5], [0, 3, 0]]], lt); ms.forEach(c => { c.visible = lt > ht; c.position.y = c.userData.y - Math.max(0, lt - ht) * 3 % 8; c.rotation.set(lt + c.userData.r, c.userData.r, lt * .7); }); });
  }, [{ k: 'stamp', t0: .3, y: 330, text: 'NUNCA', rot: -8 }, { k: 'card', t0: T.hoy - T.ese + .2, y: 1040, text: '$ CIENTOS', sub: 'DE MILLONES AL AÑO' }], [{ t: .3, type: 'thud' }, { t: T.hoy - T.ese + .2, type: 'ding' }]);

  // 15. Se quedaron el primer local… pero sin el nombre → THE BIG M
  S('bigm', T.peor, () => {
    const { st, s } = cali({ seed: 15 }); const r1 = restaurant(s, "McDONALD'S", 0, -4, .9); const r2 = restaurant(s, 'THE BIG M', 0, -4, .9); r2.visible = false; const d = put(dick(), -2.1, 4, .2, s); const m = put(mac(), 2.1, 4, -.2, s);
    const tt = T.tuvieron - T.peor;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 5, 18], [0, 3.4, -3]], [tt, [0, 4.6, 16], [0, 3.4, -3]], [6, [0, 4.8, 17], [0, 3.6, -3]]], lt); r1.visible = lt < tt + .3; r2.visible = !r1.visible; d.update(lt, { mood: 'sad', seed: 1 }); m.update(lt, { mood: 'sad', seed: 2 }); });
  }, [{ k: 'stamp', t0: T.sinNombre - T.peor, y: 330, text: 'SIN NOMBRE', rot: -8, t1: T.tuvieron - T.peor + .2 }, { k: 'tag', t0: T.tuvieron - T.peor + .3, y: 250, text: '“THE BIG M”' }], [{ t: T.sinNombre - T.peor, type: 'thud' }, { t: T.tuvieron - T.peor + .3, type: 'swish' }], false);

  // 16. Kroc abre un McDonald's a una cuadra; el de los hermanos cierra
  S('cuadra', T.krocAbrio, () => {
    const { st, s } = cali({ seed: 16, ext: 30 }); const small = restaurant(s, 'THE BIG M', -3.6, -4, .45); const big = restaurant(s, "McDONALD'S", 3.6, -8, .8); const q = []; for (let i = 0; i < 6; i++) q.push(put(crowd(i), 3.4 + (i % 2) * .5, -4 + i * 1.1, PI, s)); const k = put(kroc(), 1.6, 1, -.3, s); const closed = L.plane(2.4, .8, L.textTex('CERRADO', { w: 800, h: 250, fg: '#fff', bg: '#d32f2f' }), -3.6, 1.2, -2.7, s); closed.visible = false;
    const ct = T.cerro - T.krocAbrio;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 21], [0, 2.4, -3]], [5, [0, 5.4, 19], [0, 2.4, -3]]], lt); pop(big, lt, 0, .4); big.scale.multiplyScalar(.8); k.update(lt, { mood: 'smug', seed: 1 }); q.forEach((p, i) => p.update(lt, { seed: i })); closed.visible = lt > ct; small.position.y = lt > ct ? -Math.min(.6, (lt - ct) * .5) : 0; });
  }, [{ k: 'pill', t0: .3, y: 400, text: '📍 A UNA CUADRA' }, { k: 'stamp', t0: T.cerro - T.krocAbrio, y: 1080, text: 'CERRÓ', rot: -8 }], [{ t: .3, type: 'pop' }, { t: T.cerro - T.krocAbrio, type: 'thud' }]);

  // 17. Hoy: 40.000 McDonald's… ninguno de los McDonald
  S('final', T.hoyHay, () => {
    const { st, s } = cali({ seed: 17, ground: '#9fd46a', ext: 50 }); const rs = []; for (let i = 0; i < 16; i++) { const r = restaurant(s, "McDONALD'S", (i % 4 - 1.5) * 11, -Math.floor(i / 4) * 11, .55); rs.push(r); } const gl = globe(s, 0, 12, -16, 4);
    const nt = T.ninguno - T.hoyHay;
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 12, 22], [0, 2, -10]], [4.4, [0, 26, 34], [0, 4, -16]]], lt); rs.forEach((r, i) => { r.scale.setScalar(Math.max(.001, .55 * L.back(L.clamp((lt - i * .08) / .3)))); }); gl.rotation.y = lt * .5; });
  }, [{ k: 'card', t0: .3, y: 520, text: '+40.000' }, { k: 'tag', t0: T.ninguno - T.hoyHay, y: 250, text: '❌ NINGUNO ES SUYO' }], [{ t: .3, type: 'ding' }, { t: T.ninguno - T.hoyHay, type: 'thud' }]);

  return shots;
};
