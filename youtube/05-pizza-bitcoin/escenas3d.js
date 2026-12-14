// Short 05 — Las pizzas de 10.000 bitcoins (3D low-poly)
window.SHOTS = function (at) {
  const PI = Math.PI;
  const cast = {
    laszlo: () => L.person({ skin: '#efc39d', shirt: '#e67e22', pants: '#34495e', hair: '#3b2a20', hairStyle: 'short', glasses: true }),
    jeremy: () => L.person({ skin: '#f1c9a3', shirt: '#27a37a', pants: '#2c3558', hair: '#6b4226', cap: '#2c3e50', sleeves: 'long' }),
    delivery: () => L.person({ skin: '#c98b5e', shirt: '#c0392b', pants: '#2b2b33', hair: '#1b1410', cap: '#c0392b', sleeves: 'short' }),
    clerk: () => L.person({ skin: '#e3b48c', shirt: '#8e5bd1', pants: '#2b2b33', hair: '#a0522d', hairStyle: 'bun', sleeves: 'short' }),
  };
  const put = (P, x, z, ry = 0, s) => { P.root.position.set(x, 0, z); P.root.rotation.y = ry; s && s.add(P.root); return P; };
  const pack = (st, update) => ({ scene: st.scene, cam: st.cam, update });

  const foro = () => L.screenTex([{ t: 'Pago 10.000 bitcoins', s: 66 }, { t: 'a quien me traiga', s: 66 }, { t: '2 pizzas grandes 🍕', s: 66, c: '#c0392b' }], { title: 'Foro de Bitcoin · 2010', bar: '#f2a900' });
  function room(o = {}) {
    const st = L.stage({ sky: '#2a2f4a', ground: '#a8794f', fog: false, sunPos: [5, 14, 10], hemi: o.night ? 1.4 : 2.2, sun: o.night ? 1.2 : 2.3, shadowExtent: 12 });
    const s = st.scene;
    L.box(30, 12, .4, o.wall || '#d9e4ef', 0, 6, -4, s); L.box(.4, 12, 20, o.wall2 || '#cfdbe8', -7, 6, 4, s);
    const win = L.textTex('', { w: 512, h: 512, draw: (g, c) => { g.fillStyle = o.night ? '#1b2340' : '#8ec9f2'; g.fillRect(0, 0, 512, 512); if (o.night) { g.fillStyle = '#fff8d6'; g.beginPath(); g.arc(360, 140, 60, 0, 7); g.fill(); g.fillStyle = '#fff'; for (let i = 0; i < 30; i++) g.fillRect((i * 97) % 512, (i * 53) % 300, 4, 4); } else { g.fillStyle = '#3f9b45'; g.fillRect(0, 380, 512, 132); } } });
    L.plane(3.4, 3.4, win, 4.2, 5, -3.78, s, { glow: .4 }); L.box(3.8, .25, .3, '#fff', 4.2, 3.2, -3.7, s);
    const desk = L.desk(s, o.screen || foro()); desk.position.set(-1.4, 0, -1.8);
    L.box(4, .02, 3, o.rug || '#3e6db5', -1, .02, 1.6, s);
    return { st, s, desk };
  }
  function studio(bg = '#ffe6a6', floor = '#f4dcae') { const st = L.stage({ sky: bg, ground: floor, fog: false, sunPos: [-6, 14, 10], shadowExtent: 16 }); return { st, s: st.scene }; }
  function florida() {
    const st = L.stage({ sky: '#7fc6f5', ground: '#9bd16a', sunPos: [-10, 16, 12], shadowExtent: 24 }); const s = st.scene; L.seed(14); L.clouds(s, 6, 20, 70, -45);
    L.house(0, -2, s, '#f6e7c8', '#e07a3f'); L.palm(-6, 0, 1.1, s); L.palm(6.5, -1, 1.2, s); L.palm(-9, -6, 1, s); L.palm(10, -7, 1.1, s);
    L.box(4, .06, 12, '#d9cfbd', 0, .03, 6, s); L.box(40, .06, 4, '#5d636e', 0, .03, 12, s); L.car(-3, 12, '#4a90e2', s, PI / 2);
    return { st, s };
  }

  const T = {
    hoy: at('Hoy, esas'), loco: at('Y lo más'), llama: at('Se llama'), epoca: at('En esa época'), nadie: at('Casi nadie'), nada: at('comprar nada'),
    probar: at('Laszlo quería'), foro: at('Así que escribió'), pago: at('pago diez'), cuatro: at('Pasaron cuatro'), respondio: at('nadie respondió'),
    chico: at('Hasta que'), california: at('California'), acepto: at('aceptó el'), pidio: at('Pidió dos'), tarjeta: at('su tarjeta'), cuarenta: at('cuarenta dólares'), momento: at('En ese momento'),
    mayo: at('El 22'), puerta: at('la puerta'), primera: at('Fue la primera'), porEso: at('Por eso'), pizzaDay: at('Bitcoin Pizza Day'),
    subir: at('Pero el bitcoin'), sub2: at('Y a subir', 1), sub3: at('Y a subir', 2), cien: at('Cuando superó'), mil: at('mil millones'),
    elChico: at('¿Y el chico'), viajes: at('Los gastó'), dice: at('Laszlo dice'), aunque: at('Aunque, eso'), caras: at('más caras'),
  };
  const rel = (k, st) => T[k] - st;
  const shots = [];
  const S = (name, start, build, ov = [], sfx = [], flash = false) => shots.push({ name, at: start, build, ov, sfx, flash });

  // 1. gancho: compra con bitcoins
  S('gancho', 0, () => {
    const R = room({ night: true }); const { st, s, desk } = R; const lz = put(cast.laszlo(), -1.4, .2, 0, s);
    const box1 = L.pizzaBox(s, .7, '2 PIZZAS'); box1.position.set(1.6, 1.0, .4); const box2 = L.pizzaBox(s, .7, '2 PIZZAS'); box2.position.set(1.6, 1.26, .4);
    const tbl = L.table(1.6, .4, 2.2, 2.2, s, '#7a4e2d'); box1.position.y = 1.63; box2.position.y = 1.88;
    const coins = []; for (let i = 0; i < 7; i++) { const c = L.coin(s, .35); c.userData.i = i; coins.push(c); }
    return pack(st, lt => {
      L.camPath(st.cam, [[0, [1.2, 4.8, 11], [0, 2.8, -.4]], [4, [.8, 4.4, 9.2], [0, 2.8, -.4]]], lt);
      lz.update(lt, { mood: lt > 2.2 ? 'happy' : 'neutral', seed: 1 }); lz.pose({ rx: lt > 2.2 ? -1.1 : 0, rz: .1 });
      coins.forEach(c => { const k = L.clamp((lt - 2.6 - c.userData.i * .08) / .9); c.visible = k > 0 && k < 1; c.position.set(L.lerp(-.6, 1.6, k), 3.2 + Math.sin(k * PI) * 1.6, L.lerp(.6, .4, k)); c.rotation.y = lt * 6; });
    });
  }, [{ k: 'tag', t0: .1, y: 250, text: '2010' }, { k: 'card', t0: rel('hoy', 0) - 1.1, y: 470, text: '10.000 ₿', sub: 'POR 2 PIZZAS', rot: -3 }], [{ t: .1, type: 'pop' }, { t: 2.6, type: 'swish' }, { t: rel('hoy', 0) - 1.1, type: 'ding' }]);

  // 2. hoy valdrían cientos de millones
  S('hoy', T.hoy, () => {
    const { st, s } = studio('#d9f2c4', '#bfe3a0'); const pz = L.pizza(s, 1.1); pz.position.set(-2.2, .2, 1.5);
    const stacks = []; for (let i = 0; i < 60; i++) { const m = L.money(1.2 + ((i % 3) - 1) * 1.3, Math.floor(i / 3) * .36, -1 + ((i % 2) ? .3 : 0), s); m.userData.d = .2 + i * .035; m.visible = false; stacks.push(m); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 12], [0, 2.4, 0]], [2.9, [0, 6.5, 14], [0, 3.8, 0]]], lt); stacks.forEach(m => { const k = (lt - m.userData.d) / .15; m.visible = k > 0; m.scale.setScalar(L.back(k)); }); pz.rotation.y = lt * .6; });
  }, [{ k: 'card', t0: rel('hoy', T.hoy) + 1.3, y: 470, text: '$$$', sub: 'CIENTOS DE MILLONES' }], [{ t: 1.3, type: 'ding' }, { t: .4, type: 'tick' }, { t: .8, type: 'tick' }, { t: 1.2, type: 'tick' }]);

  // 3. no se arrepiente
  S('noArrep', T.loco, () => {
    const R = room({ night: true }); const { st, s } = R; const lz = put(cast.laszlo(), 0, 1.6, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.9, 8.5], [0, 3.2, 1.6]], [2, [0, 3.8, 7.2], [0, 3.3, 1.6]]], lt); const k = L.ease(lt / .4); lz.pose({ lz: .9 * k, rz: .9 * k, lf: -1.4 * k, rf: -1.4 * k }); lz.update(lt, { mood: 'proud', seed: 1 }); });
  }, [{ k: 'stamp', t0: rel('loco', T.loco) + 1.0, y: 330, text: 'NO SE ARREPIENTE', rot: -6, style: 'font-size:96px;color:#1f9d55;border-color:#1f9d55' }], [{ t: 1.0, type: 'thud' }]);

  // 4. Laszlo en Florida
  S('florida', T.llama, () => {
    const F = florida(); const { st, s } = F; const lz = put(cast.laszlo(), 0, 4.5, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 9, 26], [0, 3, 0]], [2.6, [0, 5, 15], [0, 3, 2]]], lt); lz.pose({ rx: lt > .3 ? -2.6 + Math.sin(lt * 10) * .3 : 0, rz: .2 }); lz.update(lt, { mood: 'happy', seed: 1 }); });
  }, [{ k: 'pill', t0: .25, y: 470, text: 'LASZLO HANYECZ' }, { k: 'tag', t0: rel('llama', T.llama) + 1.8, y: 250, text: 'FLORIDA 🌴' }], [{ t: .25, type: 'pop' }, { t: 1.8, type: 'pop' }]);

  // 5. experimento de internet
  S('bitcoin', T.epoca, () => {
    const { st, s } = studio('#1d2240', '#2a3157'); st.hemi.intensity = 1.6; const c = L.coin(s, 2.2); c.position.set(0, 4, 0);
    const dots = []; L.seed(3); for (let i = 0; i < 40; i++) { const d = L.box(.12, .12, .12, L.mat('#4f7cff', { emissive: '#4f7cff', emissiveIntensity: .8 }), (L.rnd() - .5) * 14, L.rnd() * 9, -3 - L.rnd() * 4, s); d.castShadow = false; dots.push(d); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 13], [0, 4, 0]], [3.3, [0, 4.2, 10], [0, 4, 0]]], lt); c.rotation.y = lt * 1.5; c.position.y = 4 + Math.sin(lt * 2) * .2; dots.forEach((d, i) => d.position.y = (d.position.y + .02) % 9); });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'UN EXPERIMENTO', style: 'background:#f2a900' }], [{ t: .2, type: 'pop' }, { t: 0, type: 'whoosh' }]);

  // 6. no servía para comprar nada
  S('tienda', T.nadie, () => {
    const st = L.stage({ sky: '#f2ede2', ground: '#d9cfbd', fog: false, sunPos: [4, 16, 10], shadowExtent: 12 }); const s = st.scene;
    L.box(30, 12, .4, '#f6d7a7', 0, 6, -6, s); L.seed(6); L.shelf(-3.5, -5, 5, s); L.shelf(3.5, -5, 5, s);
    const ct = L.group(0, 0, 0, s); L.box(5, 1.6, 1.4, '#8e5bd1', 0, .8, 0, ct); L.box(5.2, .14, 1.6, '#f2f2f2', 0, 1.67, 0, ct);
    const clerk = put(cast.clerk(), 0, -1.4, 0, s); const coin = L.coin(s, .45); coin.position.set(0, 2.2, .3);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 10], [0, 2.6, -1]], [2.6, [0, 3.9, 8.5], [0, 2.8, -1]]], lt); coin.rotation.y = lt * 3; clerk.update(lt, { mood: lt > rel('nada', T.nadie) ? 'angry' : 'side', shake: lt > rel('nada', T.nadie), seed: 4 }); clerk.pose({ lz: .3, rz: .3, lf: -1.3, rf: -1.3 }); });
  }, [{ k: 'stamp', t0: rel('nada', T.nadie), y: 330, text: 'NO', rot: -10 }], [{ t: rel('nada', T.nadie), type: 'thud' }]);

  // 7. quería probar
  S('probar', T.probar, () => {
    const R = room({ night: true }); const { st, s } = R; const lz = put(cast.laszlo(), 0, 1.4, 0, s); const c = L.coin(s, .6); const p = L.pizza(s, .5);
    return pack(st, lt => { L.camPath(st.cam, [[0, [2, 4.2, 9], [0, 3.4, 1.4]], [3.2, [-1, 4, 8], [0, 3.5, 1.4]]], lt); lz.pose({ rx: -2.4, rf: -1.2, rz: -.2 }); lz.update(lt, { mood: 'side', seed: 1, look: .2 }); c.position.set(-1.2, 5.2 + Math.sin(lt * 2) * .15, 1.4); c.rotation.y = lt * 2; p.position.set(1.3, 5.2 + Math.cos(lt * 2) * .15, 1.4); p.rotation.x = 1.2; p.visible = lt > 1.4; });
  }, [{ k: 'tag', t0: .2, y: 250, text: '¿FUNCIONARÁ?' }], [{ t: .2, type: 'pop' }, { t: 1.4, type: 'pop' }]);

  // 8. el post en el foro
  S('foro', T.foro, () => {
    const R = room({ night: true }); const { st, s, desk } = R;
    return pack(st, lt => { L.camPath(st.cam, [[0, [-1.4, 3.7, 3.5], [-1.4, 3.1, -2.2]], [3.8, [-1.4, 3.15, 1.2], [-1.4, 3.1, -2.2]]], lt); });
  }, [], [{ t: .3, type: 'tick' }, { t: .5, type: 'tick' }, { t: .7, type: 'tick' }, { t: .9, type: 'tick' }, { t: 1.1, type: 'tick' }]);

  // 9. cuatro días sin respuesta
  S('espera', T.cuatro, () => {
    const R = room({ night: true }); const { st, s } = R; const lz = put(cast.laszlo(), 0, 1.4, 0, s);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.4, 10], [0, 3, 1.4]], [2, [0, 4, 8.6], [0, 3.1, 1.4]]], lt); lz.pose({ lz: .05, rz: .05 }); lz.update(lt, { mood: 'sad', seed: 1, look: Math.sin(lt * 1.2) * .3 }); });
  }, [{ k: 'card', t0: .15, y: 380, text: '4 DÍAS', sub: 'SIN RESPUESTA', style: 'background:#dfe6ee' }], [{ t: .15, type: 'pop' }]);

  // 10. el chico de California
  S('jeremy', T.chico, () => {
    const R = room({ wall: '#f6e3c8', wall2: '#efd7b5', rug: '#c0392b', screen: L.screenTex([{ t: '¡Acepto el trato!', s: 74, c: '#1f9d55' }], { title: 'Foro de Bitcoin', bar: '#f2a900' }) }); const { st, s } = R; const jr = put(cast.jeremy(), -1.4, .4, 0, s); jr.root.scale.setScalar(.92);
    return pack(st, lt => { L.camPath(st.cam, [[0, [3, 4.4, 10], [-.6, 2.8, -.5]], [4, [1.5, 4, 8], [-.8, 2.9, -.5]]], lt); const ok = lt > rel('acepto', T.chico); jr.pose({ rx: ok ? -2.8 : 0, rz: .1 }); jr.update(lt, { mood: ok ? 'happy' : 'neutral', seed: 7 }); });
  }, [{ k: 'pill', t0: rel('chico', T.chico) + 1.2, y: 470, text: '19 AÑOS' }, { k: 'tag', t0: rel('california', T.chico), y: 250, text: 'CALIFORNIA' }], [{ t: 1.2, type: 'pop' }, { t: rel('california', T.chico), type: 'pop' }, { t: rel('acepto', T.chico), type: 'ding' }]);

  // 11. pide por teléfono y paga con su tarjeta
  S('telefono', T.pidio, () => {
    const R = room({ wall: '#f6e3c8', wall2: '#efd7b5', rug: '#c0392b' }); const { st, s } = R; const jr = put(cast.jeremy(), 0, 1.4, 0, s); jr.root.scale.setScalar(.92);
    const ph = L.box(.25, .5, .08, '#111', 0, -.85, .2, jr.arms[1].userData.fore);
    const card = L.box(.5, .32, .03, '#f2c230', 0, -.85, .2, jr.arms[0].userData.fore);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 8.5], [0, 3.2, 1.4]], [4.3, [0, 3.8, 7.2], [0, 3.3, 1.4]]], lt); const k = rel('tarjeta', T.pidio); jr.pose({ rx: -.2, rz: 2.6, rf: -2.2, lx: lt > k ? -1.3 : 0, lz: .1 }); card.visible = lt > k; jr.update(lt, { mood: 'happy', seed: 7, talk: true }); });
  }, [{ k: 'card', t0: rel('tarjeta', T.pidio), y: 470, text: '💳', sub: 'PAGÓ CON SU TARJETA' }], [{ t: .2, type: 'tick' }, { t: rel('tarjeta', T.pidio), type: 'pop' }]);

  // 12. valían unos 40 dólares
  S('40', T.momento, () => {
    const { st, s } = studio('#ffe6a6', '#f4dcae'); const coins = []; for (let i = 0; i < 10; i++) { const c = L.coin(s, .5); c.rotation.x = -PI / 2; c.position.set(((i % 5) - 2) * .4, .12 + Math.floor(i / 5) * .25 + (i % 5) * 0, 0); c.userData.d = i * .06; coins.push(c); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4.5, 7], [0, .4, 0]], [3.6, [0, 3.8, 6], [0, .5, 0]]], lt); coins.forEach((c, i) => { c.position.y = .12 + i * .23; c.position.x = Math.sin(i) * .08; c.visible = lt > c.userData.d; }); });
  }, [{ k: 'card', t0: rel('cuarenta', T.momento), y: 470, text: '$40', sub: 'LO QUE VALÍAN', rot: -3 }], [{ t: rel('cuarenta', T.momento), type: 'ding' }]);

  // 13. llegan las pizzas
  S('entrega', T.mayo, () => {
    const F = florida(); const { st, s } = F; const dv = put(cast.delivery(), 1.2, 5, PI, s); const lz = put(cast.laszlo(), -.6, 2.8, 0, s);
    const b1 = L.pizzaBox(dv.arms[1].userData.fore, .45, 'PIZZA'); b1.position.set(-.6, -.9, .6); const b2 = L.pizzaBox(dv.arms[1].userData.fore, .45, 'PIZZA'); b2.position.set(-.6, -.73, .6);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-6, 5, 14], [.5, 2.4, 3]], [4, [-4.5, 4.2, 10.5], [.5, 2.6, 3.5]]], lt); const k = L.ease(lt / 2); dv.root.position.set(L.lerp(6, 2.2, k), 0, L.lerp(9, 4.2, k)); dv.root.rotation.y = PI - .5; dv.pose({ rx: -1.3, lx: -1.3, rf: -.3, lf: -.3 }); dv.update(lt, { walk: lt < 2, seed: 9, mood: 'happy' }); lz.update(lt, { mood: lt > 2.2 ? 'happy' : 'neutral', seed: 1 }); });
  }, [{ k: 'tag', t0: .2, y: 250, text: '22 DE MAYO DE 2010' }], [{ t: .2, type: 'pop' }, { t: 2.5, type: 'tick' }]);

  // 14. primera compra
  S('primera', T.primera, () => {
    const R = room({ night: false }); const { st, s } = R; const lz = put(cast.laszlo(), 0, 1.4, 0, s);
    L.table(2.6, 1.4, 1.8, 1.8, s, '#7a4e2d'); const b = L.pizzaBox(s, .6, 'PIZZA'); b.position.set(2.6, 1.63, 1.4); const b2 = L.pizzaBox(s, .6, 'PIZZA'); b2.position.set(2.6, 1.85, 1.4);
    const conf = []; L.seed(21); for (let i = 0; i < 50; i++) { const c = L.box(.14, .02, .22, ['#f2a900', '#e3342f', '#ffffff', '#4f7cff'][i % 4], 0, 0, 0, s); c.castShadow = false; c.userData = { x: (L.rnd() - .5) * 8, z: (L.rnd() - .5) * 4 + 1, v: 2 + L.rnd() * 2, r: L.rnd() * 9 }; conf.push(c); }
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 4, 9.5], [0, 3, 1.4]], [2.6, [0, 4.3, 11], [0, 3.2, 1.4]]], lt); lz.pose({ lz: 2.6, rz: 2.6 }); lz.update(lt, { mood: 'proud', seed: 1 }); lz.body.position.y = Math.abs(Math.sin(lt * 6)) * .15; conf.forEach(c => { c.position.set(c.userData.x, 9 - lt * c.userData.v, c.userData.z); c.rotation.set(lt * c.userData.r, lt * 3, 0); }); });
  }, [{ k: 'card', t0: .3, y: 470, text: '1ª COMPRA', sub: 'CON BITCOIN EN LA HISTORIA' }], [{ t: .3, type: 'ding' }], true);

  // 15. Bitcoin Pizza Day
  S('pizzaDay', T.porEso, () => {
    const { st, s } = studio('#ffd9a8', '#f4c48c'); const pz = L.pizza(s, 2.2); pz.position.set(0, 1.2, 0); const c = L.coin(s, .9); c.position.set(0, 4.3, 0);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 10], [0, 1.8, 0]], [3.3, [0, 4.5, 8], [0, 2.4, 0]]], lt); pz.rotation.y = lt * .8; pz.rotation.x = .35; c.rotation.y = lt * 2; });
  }, [{ k: 'tag', t0: .2, y: 250, text: 'CADA 22 DE MAYO' }, { k: 'pill', t0: rel('pizzaDay', T.porEso), y: 470, text: '🍕 BITCOIN PIZZA DAY' }], [{ t: .2, type: 'pop' }, { t: rel('pizzaDay', T.porEso), type: 'ding' }]);

  // 16. sube, sube, sube
  S('sube', T.subir, () => {
    const { st, s } = studio('#dff5e3', '#c6ebcd'); const bars = []; const hs = [.6, 1.2, 2.2, 3.8, 6.2];
    hs.forEach((h, i) => { const b = L.box(1.1, 1, 1.1, '#2ecc71', -3 + i * 1.5, 0, -1, s); b.userData.h = h; bars.push(b); });
    const c = L.coin(s, .8);
    const times = [0, rel('sub2', T.subir), rel('sub3', T.subir), rel('sub3', T.subir) + .3, rel('sub3', T.subir) + .5];
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 3.4, 12], [0, 2.2, -1]], [2.9, [0, 6, 14], [0, 3.6, -1]]], lt); let top = 0; bars.forEach((b, i) => { const k = L.back((lt - times[i]) / .3); b.scale.y = Math.max(.01, b.userData.h * k); b.position.y = b.scale.y / 2; if (k > 0) top = i; }); c.position.set(-3 + top * 1.5, bars[top].scale.y + 1.2, -1); c.rotation.y = lt * 4; });
  }, [{ k: 'tag', t0: .1, y: 250, text: '📈 SUBE', style: 'background:#1f9d55' }], [{ t: .1, type: 'pop' }, { t: rel('sub2', T.subir), type: 'pop' }, { t: rel('sub3', T.subir), type: 'pop' }]);

  // 17. más de mil millones
  S('milMillones', T.cien, () => {
    const { st, s } = studio('#ffe6a6', '#f4dcae'); const pz = L.pizza(s, .8); pz.position.set(-2.4, .3, 2);
    const tower = []; for (let i = 0; i < 110; i++) { const m = L.money(1.4 + ((i % 2) - .5) * 1.25, Math.floor(i / 2) * .36, -1, s); m.userData.d = .8 + i * .02; m.visible = false; tower.push(m); }
    return pack(st, lt => { tower.forEach(m => { const k = (lt - m.userData.d) / .12; m.visible = k > 0; m.scale.setScalar(L.back(k)); }); const up = L.inout((lt - .6) / 3.2); st.cam.position.set(L.lerp(0, 7, up), L.lerp(3.2, 13, up), L.lerp(11, 24, up)); st.cam.lookAt(L.lerp(-1, 1, up), L.lerp(1.4, 9, up), 0); pz.rotation.y = lt; });
  }, [{ k: 'card', t0: .1, y: 380, text: '$100.000', sub: 'POR CADA BITCOIN', t1: rel('mil', T.cien) - .1 }, { k: 'card', t0: rel('mil', T.cien), y: 470, text: '+$1.000M', sub: 'POR 2 PIZZAS', style: 'background:#e3342f;border-color:#fff;color:#fff' }], [{ t: .1, type: 'ding' }, { t: rel('mil', T.cien), type: 'ding' }, { t: .8, type: 'whoosh' }]);

  // 18. el chico los gastó en viajes
  S('viajes', T.elChico, () => {
    const st = L.stage({ sky: '#8ec9f2', ground: '#8f98a6', sunPos: [-10, 16, 12], shadowExtent: 24 }); const s = st.scene; L.seed(17); L.clouds(s, 6, 18, 60, -40);
    const pl = L.plane3d(s); pl.scale.setScalar(1.6); pl.position.set(3, 2.2, -6); pl.rotation.y = -PI / 3;
    const jr = put(cast.jeremy(), -1, 2, .4, s); const sc = L.suitcase(s); sc.position.set(.4, 0, 2.4);
    return pack(st, lt => { L.camPath(st.cam, [[0, [-2, 4.4, 13], [0, 2.8, 0]], [4.9, [1, 4.2, 10], [0, 3, 0]]], lt); const k = rel('viajes', T.elChico); jr.pose({ rx: lt > k ? -2.6 : 0, rz: .15 }); jr.update(lt, { mood: lt > k ? 'happy' : 'neutral', seed: 7 }); if (lt > k) pl.position.y = 2.2 + (lt - k) * .6; });
  }, [{ k: 'tag', t0: rel('viajes', T.elChico), y: 250, text: 'VIAJES ✈️' }], [{ t: rel('viajes', T.elChico), type: 'whoosh' }]);

  // 19. Laszlo no se arrepiente
  S('orgullo', T.dice, () => {
    const R = room({ night: false }); const { st, s } = R; const lz = put(cast.laszlo(), 0, 1.4, 0, s); const c = L.coin(s, .5);
    return pack(st, lt => { L.camPath(st.cam, [[0, [1.5, 4, 9], [0, 3.2, 1.4]], [4.3, [-1, 3.9, 7.6], [0, 3.3, 1.4]]], lt); lz.pose({ rx: -1.2, rf: -1.3, rz: .1 }); lz.update(lt, { mood: 'proud', seed: 1, nod: lt < 1.2 }); c.position.set(.75, 3.3 + Math.sin(lt * 3) * .08, 2.6); c.rotation.y = lt * 3; });
  }, [{ k: 'pill', t0: .2, y: 470, text: '“NO ME ARREPIENTO”' }], [{ t: .2, type: 'pop' }]);

  // 20. las pizzas más caras de la historia
  S('final', T.aunque, () => {
    const st = L.stage({ sky: '#141826', ground: '#222838', fog: false, hemi: .7, sun: .4, sunPos: [0, 16, 4] }); const s = st.scene;
    const sp = new THREE.SpotLight('#fff1c9', 260, 30, .45, .4, 1.2); sp.position.set(0, 12, 2); sp.target.position.set(0, 2, 0); sp.castShadow = true; s.add(sp); s.add(sp.target);
    L.cyl(1.8, 2, 2, 16, '#d9d9e3', 0, 1, 0, s); const pz = L.pizza(s, 1.4); pz.position.set(0, 2.05, 0);
    return pack(st, lt => { L.camPath(st.cam, [[0, [0, 6, 11], [0, 2.2, 0]], [3.5, [0, 4.4, 7.5], [0, 2.4, 0]]], lt); pz.rotation.y = lt * .7; });
  }, [{ k: 'card', t0: rel('caras', T.aunque), y: 420, text: '🍕 $1.000M', sub: 'LAS PIZZAS MÁS CARAS' }], [{ t: rel('caras', T.aunque), type: 'ding' }]);

  return shots;
};
