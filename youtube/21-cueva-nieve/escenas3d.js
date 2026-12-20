// Short 21 — La cueva de nieve (estilo toon 3D de referencia)
window.HQ = { toon: true };
window.SUBSTYLE = 'rick';
window.CAMK = 1.3;
window.SHOTS = function (at) {
  const PI = Math.PI, T = THREE;
  const shots = [];
  const S = (name, start, build, sfx = []) => shots.push({ name, at: start, build, ov: [], sfx });
  const pack = (st, u) => ({ scene: st.scene, cam: st.cam, update: u });
  const post = (o) => Object.assign(window.POST, { vig: .4, sat: 1.1, contrast: 1.06, warm: .02, lift: 0, ink: 1 }, o);

  // ---------- personajes ----------
  const prota = () => L.chibi({ costume: 'plain', body: '#2f6fd6', puffy: true, hat: 'beanie', hatColor: '#d6392f', scarf: '#f2c230', backpack: '#7a5a3a', roll: '#f07a1e' });
  const guia = () => L.chibi({ costume: 'plain', body: '#e8792a', puffy: true, hat: 'fur', hatColor: '#6b4428', beard: true, hairColor: '#f4f4f4', scale: 1.05 });
  const exp1 = () => L.chibi({ costume: 'plain', body: '#8a8f99', hat: 'beanie', hatColor: '#3f9b4a', backpack: '#4a5a6a' });
  const exp2 = () => L.chibi({ costume: 'plain', body: '#3f8a5a', hat: 'beanie', hatColor: '#7a4bb8', backpack: '#6a4a3a' });
  const put = (c, x, z, ry, s) => { c.position.set(x, 0, z); c.rotation.y = ry || 0; s.add(c); return c; };
  const U = (c, lt, o, cam) => c.userData.update(lt, o, cam);
  const shovelIn = (c) => { const sv = L.prop.shovel(); sv.rotation.set(-.4, 0, .2); c.userData.holdIn(sv, 1); return sv; };
  const dig = (lt, sp = 7) => { const d = Math.sin(lt * sp); return [[.3, -.5 + d * .35, -.3, -1.0], [.35, -.9 + d * .45, -.2, -.5]]; };

  // ---------- escenario A: ladera nevada en tormenta ----------
  const slope = (o = {}) => {
    const night = !!o.night, dawn = !!o.dawn;
    const st = L.stage({ ground: false, fog: false, hemi: night ? 1.05 : dawn ? 1.2 : 1.25, sun: night ? 1.2 : dawn ? 2.4 : 1.1, sunColor: night ? '#8fa8ff' : dawn ? '#ffb070' : '#e9f0ff', sunPos: dawn ? [-14, 6, -10] : [6, 14, 8], hemiSky: night ? '#4a64b8' : dawn ? '#ffd0a8' : '#cfdcf2', hemiGround: night ? '#1e2a50' : '#9aa8c0', shadowExtent: 16 });
    const s = st.scene;
    s.background = night ? L.skyGrad('#070d24', '#2b3f78', '#16244c') : dawn ? L.skyGrad('#3b5aa8', '#ffb27a', '#e9a0a0') : L.skyGrad('#56657f', '#d4dce8', '#97a5bb');
    s.fog = new T.Fog(night ? '#22335f' : dawn ? '#f0c2a8' : '#c3ccda', o.fogNear || 14, o.fogFar || 60);
    const gnd = new T.Mesh(new T.PlaneGeometry(300, 300), L.tmat(night ? '#c8d6f0' : '#eef4fb')); gnd.rotation.x = -PI / 2; gnd.receiveShadow = true; s.add(gnd);
    L.seed(o.seed || 11);
    for (let i = 0; i < 26; i++) { const x = (L.rnd() - .5) * 60, z = -6 - L.rnd() * 40; const d = L.ts(1.5 + L.rnd() * 3, night ? '#c3d2ee' : '#e9f0f9', x, -.4, z, s, 0); d.scale.y = .35; }
    for (let i = 0; i < 12; i++) { const x = (L.rnd() - .5) * 40, z = -8 - L.rnd() * 30; const r = L.tm(new T.DodecahedronGeometry(.6 + L.rnd() * 1.2), '#6b7382', s, x, .2, z, .03); r.rotation.set(L.rnd(), L.rnd(), L.rnd()); const cap = L.ts(.55 + L.rnd() * .5, '#f4f8fc', x, .9, z, s, .02); cap.scale.y = .4; }
    for (let i = 0; i < 14; i++) { const x = (L.rnd() - .5) * 50, z = -12 - L.rnd() * 34; const g = L.group(x, 0, z, s); const k = .8 + L.rnd() * .8; for (let j = 0; j < 3; j++) { L.tm(new T.ConeGeometry((1.3 - j * .3) * k, 1.6 * k, 9), '#2f5a4a', g, 0, (1 + j * .9) * k, 0, .03); L.tm(new T.ConeGeometry((.9 - j * .22) * k, .7 * k, 9), '#f2f6fb', g, 0, (1.55 + j * .9) * k, 0, .02); } }
    for (let i = 0; i < 5; i++) { const m = L.tm(new T.ConeGeometry(14 + i * 3, 22 + i * 4, 7), night ? '#3a4f86' : dawn ? '#c9a0b8' : '#b3c0d4', s, -50 + i * 26, 8, -85 - (i % 2) * 15, .1); L.tm(new T.ConeGeometry(6 + i, 8, 7), night ? '#8ea2d0' : '#f2f5fa', s, -50 + i * 26, 15 + i * 2 + 2, -85 - (i % 2) * 15, 0); }
    const snow = L.snow(s, o.snowN || 2200, [34, 16, 26], [0, 8, 0], o.flake || .09, night ? '#dfe8ff' : '#ffffff');
    return { st, s, snow };
  };
  const tent = (s, x, z) => { const g = L.group(x, 0, z, s); const b = L.tm(new T.ConeGeometry(1.5, 1.9, 4), '#f07a1e', g, 0, .95, 0, .03); b.rotation.y = PI / 4; L.tm(new T.BoxGeometry(.5, .9, .05), '#3a2a1a', g, 0, .45, 1.07, 0).rotation.x = -.5; const stakes = []; for (const [a, c] of [[-1.3, 1.3], [1.3, 1.3], [-1.3, -1.3], [1.3, -1.3]]) { const sk = L.tc(.03, .03, .5, '#c9c9c9', a, .15, c, g, 8, .01); sk.rotation.z = a > 0 ? -.4 : .4; stakes.push(sk); } return { g, b, stakes }; };
  const mound = (s, x, z, glow) => { const g = L.group(x, 0, z, s); const m = L.ts(1.7, '#eef4fb', 0, 0, 0, g, .03); m.scale.set(1, .72, 1); const hole = new T.Mesh(new T.CircleGeometry(.42, 24), new T.MeshBasicMaterial({ color: glow ? '#ffb24a' : '#4b5d7a' })); hole.position.set(0, .45, 1.6); hole.rotation.x = -.25; hole.scale.y = .8; g.add(hole); if (glow) { const gl = new T.Mesh(new T.CircleGeometry(1.2, 24), new T.MeshBasicMaterial({ color: '#ffb24a', transparent: true, opacity: .25, depthWrite: false })); gl.position.set(0, .45, 1.65); g.add(gl); const pl = new T.PointLight('#ffae4a', 7, 9, 1.4); pl.position.set(0, .6, 2.3); g.add(pl); } return g; };
  const holeAt = (s, x, z) => { const g = L.group(x, 0, z, s); const h = new T.Mesh(new T.CircleGeometry(.75, 28), L.tmat('#7d93b4')); h.rotation.x = -PI / 2; h.position.y = .02; g.add(h); const rim = L.tm(new T.TorusGeometry(.8, .22, 10, 28), '#f2f6fb', g, 0, .05, 0, .02); rim.rotation.x = PI / 2; rim.scale.z = .6; for (let i = 0; i < 5; i++) { const p = L.ts(.25 + i * .04, '#f2f6fb', 1 + i * .12, .1, -.6 + i * .3, g, .015); p.scale.y = .6; } return g; };

  // ---------- escenario B: dentro de la cueva ----------
  const cave = (o = {}) => {
    const st = L.stage({ ground: false, fog: false, hemi: 1.5, sun: 0, hemiSky: '#b8cdf2', hemiGround: '#e8c09a', shadowExtent: 6 });
    const s = st.scene; s.background = new T.Color('#1c2440');
    const dome = new T.Mesh(new T.SphereGeometry(4.2, 40, 24, 0, PI * 2, 0, PI / 2), L.tmat('#d7e4f6', { side: T.BackSide })); dome.scale.y = .78; dome.receiveShadow = true; s.add(dome);
    const fl = new T.Mesh(new T.CircleGeometry(4.2, 40), L.tmat('#c9d8ee')); fl.rotation.x = -PI / 2; fl.receiveShadow = true; s.add(fl);
    for (let i = 0; i < 9; i++) { const a = i / 9 * PI * 2; const b = L.ts(.5, '#cddcf1', Math.cos(a) * 3.8, .2, Math.sin(a) * 3.8, s, 0); b.scale.y = .5; }
    const bench = L.tb(3.4, .7, 1, '#e3ecf8', 0, .35, -2.4, s, .03);
    const cd = L.prop.candle(s, o.cx ?? .9, .02, o.cz ?? -.4);
    L.tb(.9, .9, .3, '#e8f0fa', 0, .45, 3.5, s, .02);
    return { st, s, cd };
  };

  // ---------- inserto: cristales de nieve con aire ----------
  const crystals = () => {
    const st = L.stage({ ground: false, fog: false, hemi: 1.4, sun: 1.6, hemiSky: '#e8f2ff', hemiGround: '#7da0d6', sunPos: [4, 8, 10] });
    const s = st.scene; s.background = L.skyGrad('#1b3f86', '#5f9ae0'); s.fog = new T.Fog('#3d6fc0', 10, 30);
    const flakes = []; L.seed(5);
    for (let i = 0; i < 14; i++) {
      const g = L.group((L.rnd() - .5) * 7, (L.rnd() - .5) * 11, -L.rnd() * 10, s); const k = .5 + L.rnd() * .7; g.scale.setScalar(k);
      for (let j = 0; j < 6; j++) { const arm = L.tm(new T.BoxGeometry(.12, 1.6, .06), '#bfe3ff', g, 0, 0, 0, .02); arm.geometry = arm.geometry.clone(); arm.geometry.translate(0, .8, 0); arm.rotation.z = j * PI / 3; for (const yy of [.6, 1.1]) { const br = L.tm(new T.BoxGeometry(.08, .45, .05), '#d8efff', g, 0, 0, 0, .015); br.geometry = br.geometry.clone(); br.geometry.translate(0, .22, 0); br.position.set(-Math.sin(j * PI / 3) * yy, Math.cos(j * PI / 3) * yy, 0); br.rotation.z = j * PI / 3 + .7; const br2 = br.clone(); br2.rotation.z = j * PI / 3 - .7; g.add(br2); } }
      L.ts(.22, '#e8f6ff', 0, 0, 0, g, .015);
      flakes.push(g);
    }
    const bubbles = [];
    for (let i = 0; i < 40; i++) { const b = new T.Mesh(new T.SphereGeometry(.12 + L.rnd() * .25, 18, 12), new T.MeshToonMaterial({ color: '#ffffff', transparent: true, opacity: .35, gradientMap: null, depthWrite: false })); b.position.set((L.rnd() - .5) * 8, (L.rnd() - .5) * 12, -L.rnd() * 9); s.add(b); bubbles.push(b); }
    return { st, s, flakes, bubbles };
  };

  // ======================= TOMAS =======================
  // 1 — cavando en plena tormenta (general, dolly in)
  S('cava', 0, () => { const { st, s, snow } = slope(); const p = put(prota(), 0, 0, -.3, s); const sv = shovelIn(p); holeAt(s, .3, .9); const g = put(guia(), -2.6, -3.5, .5, s); const e = put(exp1(), 2.8, -4, -.4, s);
    return pack(st, lt => { post({ vig: .45, sat: .95 }); L.focus(7, .7, 12); snow.userData.update(lt, 7, 3); L.camPath(st.cam, [[0, [2.5, 3.6, 11], [0, 1.4, 0]], [2.5, [1.2, 2.6, 6.8], [0, 1.4, 0]]], lt); U(p, lt, { mood: 'smug', pose: dig(lt), lookY: -.6, headPitch: .25 }, st.cam); U(g, lt, { mood: 'worried', seed: 3, pose: 'cross' }, st.cam); U(e, lt, { mood: 'scared', seed: 5 }, st.cam); }); }, [{ t: 0, type: 'whoosh' }]);
  // 2 — la carpa enrollada en la mochila
  S('mochila', at('con la carpa'), () => { const { st, s, snow } = slope(); const p = put(prota(), 0, 0, .9, s); shovelIn(p); holeAt(s, .3, .9);
    return pack(st, lt => { post({ vig: .45, sat: .95 }); L.focus(4, 1.1, 16); snow.userData.update(lt + 3, 7, 3); L.camPath(st.cam, [[0, [-3.4, 2.6, 1.6], [0, 1.7, -.2]], [1.8, [-3.6, 2.4, 2.6], [0, 1.6, -.2]]], lt); U(p, lt, { mood: 'smug', pose: dig(lt), headPitch: .3 }, st.cam); }); });
  // 3 — el guía lo agarra del abrigo
  S('agarra', at('El guía lo'), () => { const { st, s, snow } = slope({ seed: 12 }); const p = put(prota(), .55, 0, -.5, s); shovelIn(p); const g = put(guia(), -.6, .2, .6, s);
    return pack(st, lt => { post({ vig: .45, sat: .98 }); L.focus(4.4, 1, 14); snow.userData.update(lt + 5, 7, 3); L.camPath(st.cam, [[0, [-.3, 2.3, 5.2], [0, 1.9, 0]], [1.9, [.3, 2.2, 4.5], [0, 1.95, 0]]], lt, .02); U(g, lt, { mood: 'angry', pose: 'grab', talk: .6, headYaw: .5, faceCam: false, lean: -.08, seed: 2 }, st.cam); U(p, lt, { mood: 'smug', pose: 'holdR', look: -.5, seed: 1 }, st.cam); }); }, [{ t: 0, type: 'swish' }]);
  // 4 — "nos estamos congelando..." (primer plano del guía gritando)
  S('grita', at('nos estamos'), () => { const { st, s, snow } = slope({ seed: 12 }); const p = put(prota(), .6, .6, -.6, s); const g = put(guia(), -.6, 0, .4, s);
    return pack(st, lt => { post({ vig: .5, sat: 1 }); L.focus(4, 1.3, 18); snow.userData.update(lt + 7, 8, 3); L.camPath(st.cam, [[0, [.2, 2.4, 4.3], [-.5, 2.05, 0]], [2.6, [0, 2.35, 3.8], [-.5, 2.1, 0]]], lt, .015); U(g, lt, { mood: 'yell', pose: 'shout', talk: 1, sweat: true, seed: 2 }, st.cam); U(p, lt, { mood: 'smug', seed: 1, look: -.5 }, st.cam); }); });
  // 5 — ni levantó la vista (picado sobre la pala)
  S('picado', at('Pero él ni'), () => { const { st, s, snow } = slope(); const p = put(prota(), 0, 0, 0, s); shovelIn(p); holeAt(s, .1, .9); p.position.y = -.35;
    return pack(st, lt => { post({ vig: .45, sat: .95 }); L.focus(3.6, 1, 14); snow.userData.update(lt + 9, 7, 3); L.camPath(st.cam, [[0, [.6, 5.6, 3.2], [0, 1, .4]], [1.6, [.2, 5.2, 2.6], [0, 1, .4]]], lt); U(p, lt, { mood: 'smug', pose: dig(lt, 8), lookY: -.8, headPitch: .35, faceCam: false }, st.cam); }); }, [{ t: .2, type: 'thud' }]);
  // 6 — "Armen la carpa si quieren, yo me quedo aquí abajo" (a nivel del hoyo)
  S('abajo', at('Armen la carpa'), () => { const { st, s, snow } = slope(); const p = put(prota(), 0, 0, 0, s); holeAt(s, 0, 0); p.position.y = -.95; const tn = tent(s, -3.5, -4);
    return pack(st, lt => { post({ vig: .45, sat: .97 }); L.focus(4.2, 1.2, 16); snow.userData.update(lt + 11, 7, 3); L.camPath(st.cam, [[0, [.8, 1.6, 4.6], [0, 1.05, 0]], [2.6, [.3, 1.5, 4], [0, 1.05, 0]]], lt); U(p, lt, { mood: 'smug', talk: lt < 1.4 || lt > 1.62 ? .8 : 0, pose: 'pointL', look: .2, seed: 4 }, st.cam); }); });
  // 7 — el guía grita que la nieve los está matando (contraplano)
  S('matando', at('El guía le'), () => { const { st, s, snow } = slope({ seed: 14 }); const g = put(guia(), 0, 0, .2, s); const hl = holeAt(s, 1.6, 1.4); const e1 = put(exp1(), -2, -2.5, .4, s); const e2 = put(exp2(), 2.2, -3.2, -.4, s);
    return pack(st, lt => { post({ vig: .45, sat: 1 }); L.focus(4.6, 1, 14); snow.userData.update(lt + 13, 8, 3); L.camPath(st.cam, [[0, [1.4, 1.7, 5], [0, 2, 0]], [3.8, [.4, 1.5, 4.2], [0, 2.1, 0]]], lt, .015); U(g, lt, { mood: 'yell', pose: lt % 1.2 < .6 ? 'panic' : 'shout', talk: 1, sweat: true, look: .5, seed: 2, hop: Math.abs(Math.sin(lt * 6)) * .05 }, st.cam); U(e1, lt, { mood: 'worried', seed: 3, pose: 'cross' }, st.cam); U(e2, lt, { mood: 'worried', seed: 6 }, st.cam); }); });
  // 8 — "la nieve nos va a abrigar"
  S('abrigar', at('la nieve nos'), () => { const { st, s, snow } = slope(); const p = put(prota(), 0, 0, 0, s); holeAt(s, 0, 0); p.position.y = -.95;
    return pack(st, lt => { post({ vig: .5, sat: .97 }); L.focus(3.4, 1.4, 18); snow.userData.update(lt + 15, 7, 3); L.camPath(st.cam, [[0, [-.5, 1.5, 3.6], [0, 1.1, 0]], [1.7, [-.2, 1.45, 3.2], [0, 1.1, 0]]], lt); U(p, lt, { mood: 'smug', talk: .8, look: -.2, seed: 4 }, st.cam); }); });
  // 9 — los demás clavan estacas y se ríen mientras él se hunde (órbita)
  S('rien', at('Los demás'), () => { const { st, s, snow } = slope({ seed: 15 }); const tn = tent(s, -1.4, -1.2); const e1 = put(exp1(), -3.2, -.4, .7, s); const e2 = put(exp2(), .6, -.1, -.3, s); const g = put(guia(), -1.2, 1.2, .3, s); const m1 = L.prop.mallet(); e1.userData.holdIn(m1, 1); const m2 = L.prop.mallet(); e2.userData.holdIn(m2, 1); const p = put(prota(), 3, 1, -.5, s); const hl = holeAt(s, 3, 1); const pile = L.ts(1.2, '#eef4fb', 3, -.2, .9, s, .03); pile.scale.y = .5;
    return pack(st, lt => { post({ vig: .42, sat: 1 }); L.focus(6.5, .7, 12); snow.userData.update(lt + 17, 7, 3); const a = .5 + lt * .1; L.camPath(st.cam, [[0, [Math.sin(a) * 9, 3.4, Math.cos(a) * 9], [.4, 1.3, 0]]], lt); const k = L.clamp(lt / 3.6); p.position.y = -.4 - k * 2.4; pile.scale.y = .5 + k * .45; const ham = (lt * 3) % 1 < .5; U(e1, lt, { mood: 'laugh', pose: [[.12, 0, -.1, 0], [.4, ham ? -1.9 : -.6, -.3, -.4]], seed: 3, look: .6 }, st.cam); U(e2, lt, { mood: 'laugh', pose: 'point', seed: 6, look: .8 }, st.cam); U(g, lt, { mood: 'laugh', pose: 'hips', seed: 1, look: .7 }, st.cam); U(p, lt, { mood: 'smug', pose: dig(lt, 9), seed: 2 }, st.cam); }); });
  // 10 — el viento arranca la primera estaca, luego la segunda (contrapicado)
  S('estaca', at('Pero entonces'), () => { const { st, s, snow } = slope({ seed: 15 }); const tn = tent(s, 0, 0); const e1 = put(exp1(), -2.2, 1.4, .5, s);
    return pack(st, lt => { post({ vig: .5, sat: 1 }); L.focus(5.5, .9, 14); snow.userData.update(lt + 19, 12, 2); const shake = Math.sin(lt * 30) * .04 * (1 + lt); tn.b.rotation.z = shake; tn.b.scale.x = 1 + Math.sin(lt * 18) * .04; tn.stakes.forEach((sk, i) => { const t0 = [.6, 2.5, 9, 9][i]; const k = L.clamp((lt - t0) / .6); sk.position.y = .15 + k * 3; sk.position.x += 0; sk.rotation.x = k * 6; sk.visible = k < .99; }); L.camPath(st.cam, [[0, [3, 1, 6.2], [0, 1.2, 0]], [3.1, [2.2, .8, 5.4], [0, 1.4, 0]]], lt, .02); U(e1, lt, { mood: 'shock', pose: 'panic', seed: 3, look: .5 }, st.cam); }); }, [{ t: .6, type: 'pop' }, { t: 2.45, type: 'pop' }]);
  // 11 — la carpa sale volando como una cometa
  S('vuela', at('y la carpa'), () => { const { st, s, snow } = slope({ seed: 16 }); const tn = tent(s, 0, 0); const e1 = put(exp1(), -1.9, 1.2, .2, s); const e2 = put(exp2(), 1.8, 1.4, -.3, s);
    return pack(st, lt => { post({ vig: .45, sat: 1 }); L.focus(6, .6, 10); snow.userData.update(lt + 21, 12, 2); const k = L.inout(L.clamp(lt / 2.2)); tn.g.position.set(k * 6, k * 9, -k * 10); tn.g.rotation.set(k * 2, k * 3, k * 1.5); L.camPath(st.cam, [[0, [0, 2, 8], [0, 1.6, 0]], [2.2, [0, 1.6, 8.5], [3, 6, -6]]], lt); U(e1, lt, { mood: 'shock', pose: 'up', lookY: .8, seed: 3, faceCam: false, headPitch: -.4 }, st.cam); U(e2, lt, { mood: 'shock', pose: 'panic', lookY: .8, seed: 6, faceCam: false, headPitch: -.4 }, st.cam); }); }, [{ t: 0, type: 'whoosh' }]);
  // 12 — los dedos dejaron de doler (noche, temblando)
  S('frio', at('Los dedos'), () => { const { st, s, snow } = slope({ night: true, seed: 17 }); const g = put(guia(), -.55, 0, .3, s); const e1 = put(exp1(), .55, .1, -.3, s); const e2 = put(exp2(), 0, -.7, 0, s);
    return pack(st, lt => { post({ vig: .55, sat: .9, warm: -.03 }); L.focus(5, 1.1, 16); snow.userData.update(lt + 23, 9, 3); L.camPath(st.cam, [[0, [.4, 2.4, 5.2], [0, 1.9, -.2]], [3.1, [-.1, 2.3, 4.6], [0, 1.9, -.2]]], lt); const sh = Math.sin(lt * 40) * .03; [g, e1, e2].forEach((c, i) => U(c, lt, { mood: 'scared', pose: 'cross', lean: sh * (i % 2 ? 1 : -1), seed: i * 2, look: (i - 1) * .3 }, st.cam)); }); });
  // 13 — la noche apenas empezaba (general nocturna)
  S('noche', at('y la noche'), () => { const { st, s, snow } = slope({ night: true, seed: 18 }); const md = mound(s, 2.5, -2, false); const g = put(guia(), -1.5, 1.5, .3, s); const e1 = put(exp1(), -.6, 1.7, .1, s); const e2 = put(exp2(), -2.3, 1.2, .5, s);
    return pack(st, lt => { post({ vig: .6, sat: .85, warm: -.04 }); L.focus(8, .5, 10); snow.userData.update(lt + 25, 9, 3); L.camPath(st.cam, [[0, [-1, 5, 12], [0, 1.2, 0]], [1.7, [-.6, 4.4, 10.5], [0, 1.2, 0]]], lt); [g, e1, e2].forEach((c, i) => U(c, lt, { mood: 'scared', pose: 'cross', lean: Math.sin(lt * 40 + i) * .03, seed: i }, st.cam)); }); });
  // 14 — vieron una lucecita saliendo del montón de nieve
  S('luz', at('Entonces vieron'), () => { const { st, s, snow } = slope({ night: true, seed: 19 }); const md = mound(s, 0, -3, true); const g = put(guia(), -.9, 1.6, PI, s); const e1 = put(exp1(), .8, 1.8, PI, s);
    return pack(st, lt => { post({ vig: .55, sat: .95, warm: 0 }); L.focus(4.8, .9, 14); snow.userData.update(lt + 27, 8, 3); L.camPath(st.cam, [[0, [.2, 2.6, 6.4], [0, 1.2, -3]], [2.8, [0, 2, 4.2], [0, .8, -3]]], lt); U(g, lt, { mood: 'shock', seed: 2, faceCam: false }, st.cam); U(e1, lt, { mood: 'shock', seed: 4, faceCam: false }, st.cam); }); }, [{ t: .2, type: 'ding' }]);
  // 15 — adentro, sentado junto a una vela que ni parpadeaba
  S('adentro', at('Adentro'), () => { const { st, s, cd } = cave(); const p = put(prota(), -.4, -2.1, .2, s); p.position.y = .45;
    return pack(st, lt => { post({ vig: .45, sat: 1.1, warm: .03 }); const k = L.inout(L.clamp((lt - .4) / 2.4)); L.focus(L.lerp(1.2, 4.2, k), 1.4, 16); cd.userData.flame.scale.y = 2; L.camPath(st.cam, [[0, [1.1, .7, .7], [.9, .45, -.4]], [.5, [1.1, .72, .7], [.9, .45, -.4]], [3, [1.2, 2.5, 2.2], [-.3, 2.3, -2.1]]], lt); U(p, lt, { mood: 'happy', pose: 'cross', seed: 3, spread: .15 }, st.cam); }); }, [{ t: 0, type: 'swish' }]);
  // 16 — Verás: la nieve es casi toda aire (macro de cristales)
  S('cristales', at('Verás'), () => { const { st, s, flakes, bubbles } = crystals();
    return pack(st, lt => { post({ vig: .4, sat: 1.15, warm: -.02 }); L.focus(5, .8, 14); flakes.forEach((f, i) => { f.rotation.z = lt * (.2 + i * .03) * (i % 2 ? 1 : -1); f.rotation.y = Math.sin(lt * .6 + i) * .4; }); bubbles.forEach((b, i) => { b.position.y += .004 * (1 + i % 3); }); L.camPath(st.cam, [[0, [0, 0, 11], [0, 0, 0]], [4, [.6, .3, 6], [0, 0, -2]]], lt); }); }, [{ t: 0, type: 'whoosh' }]);
  // 17 — como el relleno de una chaqueta de plumas
  S('chaqueta', at('Es como'), () => { const { st, s, cd } = cave({ cx: -1.2, cz: -1.6 }); const p = put(prota(), 0, -1.4, 0, s);
    const heat = []; for (let i = 0; i < 16; i++) { const h = new T.Mesh(new T.SphereGeometry(.06, 10, 8), new T.MeshBasicMaterial({ color: '#ff9a3a', transparent: true, opacity: .8, depthWrite: false })); s.add(h); heat.push(h); }
    return pack(st, lt => { post({ vig: .45, sat: 1.12, warm: .06 }); L.focus(3, 1.2, 14); L.camPath(st.cam, [[0, [.8, 2.1, 1.8], [0, 1.6, -1.4]], [4.6, [-.6, 2, 1.6], [0, 1.6, -1.4]]], lt); heat.forEach((h, i) => { const a = i / 16 * PI * 2 + lt * .5; const ph = (lt * .9 + i * .37) % 1; const r = .45 + Math.sin(ph * PI) * .35; h.position.set(Math.cos(a) * r, 1.25 + (i % 4) * .15, -1.4 + Math.sin(a) * r * .8); h.material.opacity = .8 * Math.sin(ph * PI); }); U(p, lt, { mood: lt > 2.3 ? 'smug' : 'happy', pose: 'cross', talk: 0, seed: 2, blush: true }, st.cam); }); });
  // 18 — una cueva cerrada no deja entrar el viento
  S('viento', at('Y una cueva'), () => { const { st, s, snow } = slope({ night: true, seed: 20, snowN: 2600 }); const md = mound(s, 0, 0, false); const blk = L.tb(.95, .95, .4, '#f4f8fc', 0, .5, 1.62, s, .02); blk.rotation.x = -.25;
    return pack(st, lt => { post({ vig: .55, sat: .9, warm: -.03 }); L.focus(4.5, .8, 12); snow.userData.update(lt + 29, 14, 2); L.camPath(st.cam, [[0, [2.2, 1.6, 6], [0, .8, .6]], [2.4, [1.6, 1.4, 5.2], [0, .8, .6]]], lt, .01); }); }, [{ t: .1, type: 'thud' }]);
  // 19 — afuera el frío mataba...
  S('afuera', at('Así que mientras'), () => { const { st, s, snow } = slope({ night: true, seed: 21 }); const md = mound(s, 0, -1.5, true); const e2 = put(exp2(), 1.6, 1.4, -.5, s);
    return pack(st, lt => { post({ vig: .6, sat: .85, warm: -.05 }); L.focus(4, .9, 12); snow.userData.update(lt + 31, 12, 3); const k = L.clamp(lt / 1.6); e2.position.set(L.lerp(1.6, .1, k), 0, L.lerp(1.4, .5, k)); L.camPath(st.cam, [[0, [-3.2, 2.4, 7], [0, 1.1, 0]], [1.9, [-2.6, 2.2, 6.2], [0, 1.1, 0]]], lt); U(e2, lt, { mood: 'scared', walk: lt < 1.6, speed: 12, seed: 6, faceCam: false }, st.cam); e2.rotation.y = -2.3; }); });
  // 20 — adentro, cerca de cero: todos juntos y felices (órbita)
  S('todos', at('adentro la'), () => { const { st, s, cd } = cave({ cx: 0, cz: .3 }); const p = put(prota(), -1.1, -1.9, .4, s); p.position.y = .45; const g = put(guia(), 0, -2.05, 0, s); g.position.y = .45; const e1 = put(exp1(), 1.1, -1.9, -.4, s); e1.position.y = .45; const e2 = put(exp2(), 1.5, -.3, -1.2, s);
    return pack(st, lt => { post({ vig: .45, sat: 1.1, warm: .05 }); L.focus(3.6, 1, 14); cd.userData.light.intensity = 1.6; const a = -.35 + lt * .12; L.camPath(st.cam, [[0, [Math.sin(a) * 3.2, 2.4, Math.cos(a) * 3.2 - .9], [0, 2.1, -1.9]]], lt); U(p, lt, { mood: 'smug', pose: 'cross', seed: 1 }, st.cam); U(g, lt, { mood: 'happy', pose: 'hips', seed: 3, blush: true }, st.cam); U(e1, lt, { mood: 'laugh', seed: 5, blush: true }, st.cam); U(e2, lt, { mood: 'happy', pose: 'hold', seed: 7, blush: true }, st.cam); }); });
  // 21 — llegar vivos al amanecer (general al amanecer, salen de la cueva)
  S('amanecer', at('y el calor'), () => { const { st, s, snow } = slope({ dawn: true, seed: 22, snowN: 400, flake: .06 }); const md = mound(s, 0, -1.6, false); const p = put(prota(), .2, .6, 0, s); const g = put(guia(), -1.1, .9, .3, s); const e1 = put(exp1(), 1.4, 1.1, -.3, s);
    const sun = L.ts(3, '#ffd28a', -12, 3, -60, s, 0); sun.material = new T.MeshBasicMaterial({ color: '#ffe0a0' });
    return pack(st, lt => { post({ vig: .4, sat: 1.15, warm: .08 }); L.focus(6, .5, 10); snow.userData.update(lt, 1, 1); L.camPath(st.cam, [[0, [2, 1.6, 6.5], [0, 1.6, 0]], [3.3, [3.2, 3.6, 10.5], [0, 1.8, -1]]], lt); const k = L.ease(L.clamp(lt / 1.2)); [p, g, e1].forEach((c, i) => { c.position.y = -1.2 * (1 - L.ease(L.clamp((lt - i * .25) / 1))); U(c, lt, { mood: i ? 'happy' : 'smug', pose: i === 1 ? 'up' : i === 2 ? 'wave' : 'hips', seed: i * 2 }, st.cam); }); }); }, [{ t: .3, type: 'ding' }]);
  return shots;
};
