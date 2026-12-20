// Short 22 — El escudo que escuchaba túneles (estilo toon 3D de referencia)
window.HQ = { toon: true };
window.SUBSTYLE = 'rick';
window.CAMK = 1.3;
window.SHOTS = function (at) {
  const PI = Math.PI, T = THREE;
  const shots = [];
  const S = (name, start, build, sfx = []) => shots.push({ name, at: start, build, ov: [], sfx });
  const pack = (st, u) => ({ scene: st.scene, cam: st.cam, update: u });
  const post = (o) => Object.assign(window.POST, { vig: .45, sat: 1.1, contrast: 1.06, warm: .03, lift: 0, ink: 1 }, o);
  const put = (c, x, z, ry, s) => { c.position.set(x, 0, z); c.rotation.y = ry || 0; s.add(c); return c; };
  const U = (c, lt, o, cam) => c.userData.update(lt, o, cam);

  // ---------- personajes ----------
  const herrero = () => L.chibi({ costume: 'vest', body: '#8d949c', vest: '#6b3f24', hat: 'bandana', hatColor: '#7a4a2a', stubble: true });
  const coman = () => L.chibi({ costume: 'plain', body: '#2747a3', belt: '#5a3a22', hat: 'helmet', hatColor: '#a9b0b8', plume: '#d63a2f', cape: '#b8302a', mustache: true, hairColor: '#3a2618', scale: 1.06 });
  const enemigo = (i = 0) => L.chibi({ costume: 'plain', body: ['#b8302a', '#a8282a', '#c23b2c'][i % 3], belt: '#3a2518', hat: 'helmet', hatColor: '#8d8a7e', spike: true, beard: i % 2 === 1, hairColor: '#2a1d17' });
  const defensor = (i = 0) => L.chibi({ costume: 'plain', body: '#3a6fc0', belt: '#5a3a22', hat: 'helmet', hatColor: '#a9b0b8', stubble: i % 2 === 0 });

  // ---------- texturas ----------
  const tex = (w, h, draw, rep = [1, 1]) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(...rep); t.anisotropy = 8; return t; };
  const stone = (rep) => tex(512, 512, (g) => { g.fillStyle = '#7e8088'; g.fillRect(0, 0, 512, 512); for (let r = 0; r < 8; r++) for (let c = 0; c < 5; c++) { const x = c * 110 + (r % 2) * 55 - 30, y = r * 64; g.fillStyle = ['#8d8f97', '#868891', '#969aa2', '#7f8189'][(r * 3 + c) % 4]; g.fillRect(x + 4, y + 4, 102, 56); } g.strokeStyle = '#3a3a40'; g.lineWidth = 4; for (let r = 0; r < 8; r++) { g.beginPath(); g.moveTo(0, r * 64); g.lineTo(512, r * 64); g.stroke(); for (let c = 0; c < 6; c++) { const x = c * 110 + (r % 2) * 55 - 30; g.beginPath(); g.moveTo(x, r * 64); g.lineTo(x, r * 64 + 64); g.stroke(); } } }, rep);
  const dirt = (rep, col = '#8a6a48') => tex(256, 256, (g) => { g.fillStyle = col; g.fillRect(0, 0, 256, 256); L.seed(3); for (let i = 0; i < 300; i++) { g.fillStyle = `rgba(${L.rnd() > .5 ? '60,40,25' : '200,170,130'},.18)`; g.beginPath(); g.arc(L.rnd() * 256, L.rnd() * 256, 2 + L.rnd() * 6, 0, 7); g.fill(); } }, rep);
  const stoneM = (rep) => new T.MeshToonMaterial({ map: stone(rep) });

  // ---------- escenario A: patio del castillo de noche ----------
  const patio = (o = {}) => {
    const st = L.stage({ ground: false, fog: false, hemi: 2.3, sun: 2, sunColor: '#c8d6ff', sunPos: [-8, 14, 6], hemiSky: '#6f86d6', hemiGround: '#5a4030', shadowExtent: 14 });
    const s = st.scene; s.background = L.skyGrad('#15308a', '#5f86d8', '#2c4fb0'); s.fog = new T.Fog('#24305e', 18, 70);
    const gnd = new T.Mesh(new T.PlaneGeometry(80, 80), new T.MeshToonMaterial({ map: dirt([10, 10]) })); gnd.rotation.x = -PI / 2; gnd.receiveShadow = true; s.add(gnd);
    // muralla trasera con almenas
    L.tb(30, 5, 1.6, stoneM([6, 1]), 0, 2.5, -6, s, .03);
    for (let i = -14; i <= 14; i += 1.4) L.tb(.8, .8, 1.6, stoneM([.2, .2]), i, 5.4, -6, s, .02);
    // torre redonda
    const tw = L.tc(2.2, 2.4, 9, stoneM([4, 2]), o.towerX ?? 4.5, 4.5, -5.2, s, 28, .04);
    for (let i = 0; i < 10; i++) { const a = i / 10 * PI * 2; L.tb(.6, .8, .6, stoneM([.2, .2]), (o.towerX ?? 4.5) + Math.cos(a) * 2.1, 9.4, -5.2 + Math.sin(a) * 2.1, s, .02); }
    L.tb(.6, 1, .1, '#ffcf6a', (o.towerX ?? 4.5), 6, -2.95, s, .02).material = new T.MeshBasicMaterial({ color: '#ffcf6a' });
    // antorchas en la muralla
    const fires = [];
    for (const x of [-6, -1.5, 2]) { const g = L.group(x, 3, -5.1, s); L.tb(.12, .5, .12, '#5a3a22', 0, 0, 0, g, .01); const f = L.fire(g, 0, .2, .1, .35); fires.push(f); }
    // brillo de fogatas enemigas tras la muralla y estrellas
    for (let i = 0; i < 7; i++) { const gl = new T.Mesh(new T.CircleGeometry(2.5, 16), new T.MeshBasicMaterial({ color: '#ff8a3a', transparent: true, opacity: .22, depthWrite: false })); gl.position.set(-14 + i * 4.6, 5.5, -16); s.add(gl); }
    L.seed(9); for (let i = 0; i < 70; i++) { const sr = new T.Mesh(new T.SphereGeometry(.06 + L.rnd() * .06, 6, 4), new T.MeshBasicMaterial({ color: '#ffffff' })); sr.position.set((L.rnd() - .5) * 90, 14 + L.rnd() * 30, -45); s.add(sr); }
    const moon = new T.Mesh(new T.SphereGeometry(2.4, 24, 16), new T.MeshBasicMaterial({ color: '#f4f0d8' })); moon.position.set(-14, 22, -44); s.add(moon);
    // barriles / carretilla
    for (const [x, z] of [[-4.2, -4.3], [-3.3, -4.6]]) L.tc(.45, .4, 1, '#7a4e2d', x, .5, z, s, 16, .02);
    return { st, s, fires };
  };
  // ---------- escenario B: campamento enemigo ----------
  const campo = (o = {}) => {
    const st = L.stage({ ground: false, fog: false, hemi: 2.1, sun: 1.7, sunColor: '#c8d6ff', sunPos: [8, 14, 6], hemiSky: '#6f86d6', hemiGround: '#4a3020', shadowExtent: 14 });
    const s = st.scene; s.background = L.skyGrad('#15308a', '#5f86d8', '#2c4fb0'); s.fog = new T.Fog('#24305e', 18, 70);
    const gnd = new T.Mesh(new T.PlaneGeometry(90, 90), new T.MeshToonMaterial({ map: dirt([12, 12], '#5f6b3a') })); gnd.rotation.x = -PI / 2; gnd.receiveShadow = true; s.add(gnd);
    L.tb(40, 7, 2, stoneM([8, 1.4]), 0, 3.5, -16, s, .04); for (let i = -19; i <= 19; i += 1.6) L.tb(.9, .9, 2, stoneM([.2, .2]), i, 7.4, -16, s, .02);
    for (const [x, z] of [[-5, -6], [5.5, -7], [-9, -3], [9, -2.5]]) { const tn = L.tm(new T.ConeGeometry(1.7, 2.6, 6), '#b8302a', s, x, 1.3, z, .03); L.tm(new T.ConeGeometry(.15, .5, 6), '#e6b93a', s, x, 2.8, z, .01); }
    const fire = L.fire(s, 0, 0, 0, 1);
    for (let i = 0; i < 6; i++) { const a = i / 6 * PI * 2; L.tb(.6, .35, .35, '#6b4226', Math.cos(a) * 1.6, .18, Math.sin(a) * 1.6, s, .015).rotation.y = a; }
    return { st, s, fire };
  };
  // ---------- escenario C: túnel en corte (lateral) ----------
  const tunel = (o = {}) => {
    const st = L.stage({ ground: false, fog: false, hemi: 1.9, sun: .9, hemiSky: '#f0d8b8', hemiGround: '#3a2618', shadowExtent: 8 });
    const s = st.scene; s.background = new T.Color('#1a120c');
    const E = new T.MeshToonMaterial({ map: dirt([6, 3], '#7a5434') });
    L.tb(24, .6, 4, E, 0, -.3, 0, s, .03);          // piso
    L.tb(24, 4.4, .6, E, 0, 2, -1.6, s, .03);       // pared de fondo
    L.tb(24, 1.2, 4, E, 0, 3.6, 0, s, .04);         // tierra encima (techo)
    const surf = L.tb(24, .25, 4, new T.MeshToonMaterial({ map: dirt([10, 2]) }), 0, 4.32, 0, s, .02); // superficie (patio)
    const beams = []; for (let x = -10; x <= 10; x += 3) { const g = L.group(x, 0, 0, s); L.tb(.22, 3, .22, '#8a5a32', 0, 1.5, -1.2, g, .015); L.tb(.22, 3, .22, '#8a5a32', 0, 1.5, 1.2, g, .015).visible = false; L.tb(.22, .22, 2.8, '#8a5a32', 0, 3, 0, g, .015); beams.push(g); }
    const lamps = []; for (const x of [-7, -1, 5]) { const g = L.group(x, 2.6, -1.1, s); L.tb(.2, .3, .2, '#3a2a1a', 0, 0, 0, g, .01); const fl = new T.Mesh(new T.SphereGeometry(.09, 10, 8), new T.MeshBasicMaterial({ color: '#ffcf6a' })); g.add(fl); const pl = new T.PointLight('#ffae4a', 4, 8, 1.4); g.add(pl); lamps.push(g); }
    return { st, s, surf };
  };
  const anillos = (p, x, y, z, n = 3, col = '#ffd36a', axis = 'y') => { const rs = []; for (let i = 0; i < n; i++) { const r = new T.Mesh(new T.TorusGeometry(.5, .03, 8, 40), new T.MeshBasicMaterial({ color: col, transparent: true, depthWrite: false })); r.position.set(x, y, z); if (axis === 'y') r.rotation.x = PI / 2; p.add(r); rs.push(r); } return { rs, update: (t, sp = 1.4, max = 2.2) => rs.forEach((r, i) => { const ph = (t * sp + i / n) % 1; r.scale.setScalar(.3 + ph * max); r.material.opacity = (1 - ph) * .9; }) }; };
  const shieldOnGround = (s, x, z) => { const sh = L.prop.shield(); sh.position.set(x, .04, z); s.add(sh); return sh; };
  // herrero agachado con la oreja en el escudo
  const listen = { leanX: .3, headPitch: .5, tilt: .55, pose: [[.4, -.7, -.4, -.7], [.4, -.7, -.4, -.7]], spread: .3 };

  // ======================= TOMAS =======================
  // 1 — caminaba por el patio con un escudo de bronce (grúa que baja)
  S('camina', 0, () => { const { st, s, fires } = patio(); const h = put(herrero(), -2, 1, .5, s); const sh = L.prop.shield(); sh.rotation.set(PI / 2, 0, 0); sh.position.set(0, -.1, .15); h.userData.holdIn(sh, 1);
    return pack(st, lt => { post({}); L.focus(6, .6, 10); fires.forEach(f => f.userData.update(lt)); const k = lt / 2.1; h.position.set(-2 + k * 1.6, 0, 1 + k * .3); L.camPath(st.cam, [[0, [1.5, 6.5, 9], [-1, 1.4, 0]], [2.1, [1.2, 3, 6.5], [-.6, 1.6, .8]]], lt); U(h, lt, { mood: 'smug', walk: true, speed: 9, pose: 'holdR', seed: 1 }, st.cam); }); }, [{ t: 0, type: 'whoosh' }]);
  // 2 — lo ponía en el suelo y pegaba la oreja encima
  S('oreja', at('lo ponía'), () => { const { st, s, fires } = patio(); const sh = shieldOnGround(s, .45, .6); const h = put(herrero(), 0, 0, PI / 2 + .3, s);
    return pack(st, lt => { post({}); L.focus(4.3, 1, 16); fires.forEach(f => f.userData.update(lt)); const k = L.inout(L.clamp(lt / 1)); h.position.y = -.45 * k; L.camPath(st.cam, [[0, [4.6, 1.7, -.9], [.4, 1, .2]], [2.5, [4, 1.5, -1.2], [.4, 1, .2]]], lt); U(h, lt, Object.assign({}, listen, { mood: 'smug', leanX: listen.leanX * k, tilt: listen.tilt * k, poseK: k, faceCam: false, seed: 1 }), st.cam); }); }, [{ t: .8, type: 'thud' }]);
  // 3 — un ejército enorme rodeaba las murallas (desde la muralla, contrapicado de fogatas)
  S('ejercito', at('mientras un'), () => { const { st, s, fire } = campo(); const army = []; L.seed(4); for (let i = 0; i < 14; i++) { const e = put(enemigo(i), (L.rnd() - .5) * 16, -1 - L.rnd() * 10, 0, s); e.userData.holdIn(L.prop.spear(), 1); army.push(e); } for (const [x, z] of [[-6, -9], [6, -10], [-2, -12]]) L.fire(s, x, 0, z, .8);
    return pack(st, lt => { post({ vig: .5 }); L.focus(12, .4, 8); fire.userData.update(lt); L.camPath(st.cam, [[0, [0, 9, 14], [0, 1, -5]], [2.7, [2, 7.5, 11], [0, 1, -5]]], lt); army.forEach((e, i) => U(e, lt, { mood: i % 3 ? 'angry' : 'smug', pose: 'holdR', seed: i, faceCam: false }, st.cam)); }); });
  // 4 — el comandante lo agarró del brazo
  S('agarra', at('El comandante lo'), () => { const { st, s, fires } = patio(); const sh = shieldOnGround(s, .75, .5); const h = put(herrero(), .45, 0, -.4, s); h.position.y = -.45; const c = put(coman(), -.65, .3, .5, s);
    return pack(st, lt => { post({}); L.focus(4.4, 1, 14); fires.forEach(f => f.userData.update(lt)); L.camPath(st.cam, [[0, [.1, 2.1, 5], [0, 1.6, 0]], [2, [-.4, 2.3, 4.4], [0, 1.7, 0]]], lt, .015); U(c, lt, { mood: 'angry', pose: 'grab', talk: .5, faceCam: false, headYaw: .6, lean: -.1, seed: 2 }, st.cam); U(h, lt, Object.assign({}, listen, { mood: 'smug', faceCam: false, seed: 1 }), st.cam); }); }, [{ t: 0, type: 'swish' }]);
  // 5 — "nos están sitiando y tú estás escuchando el piso" (primer plano del comandante)
  S('grita', at('nos están'), () => { const { st, s, fires } = patio(); const c = put(coman(), 0, 0, .2, s);
    return pack(st, lt => { post({ vig: .5 }); L.focus(3.8, 1.4, 18); fires.forEach(f => f.userData.update(lt)); L.camPath(st.cam, [[0, [.6, 1.9, 4], [0, 2.1, 0]], [3.1, [.3, 1.8, 3.4], [0, 2.15, 0]]], lt, .015); U(c, lt, { mood: 'yell', talk: 1, pose: 'shout', sweat: true, seed: 2 }, st.cam); }); });
  // 6 — ni se levantó, solo movió el escudo un paso (a ras de suelo)
  S('mueve', at('Pero él ni'), () => { const { st, s, fires } = patio(); const sh = shieldOnGround(s, .5, .55); const h = put(herrero(), 0, 0, PI / 2 + .3, s); h.position.y = -.45;
    return pack(st, lt => { post({}); L.focus(4.6, 1, 16); fires.forEach(f => f.userData.update(lt)); const k = L.inout(L.clamp((lt - 1.5) / .6)); sh.position.x = .5 + k * .7; h.position.x = k * .7; L.camPath(st.cam, [[0, [5, .9, -1.4], [.8, .8, .3]], [2.8, [4.6, .8, -1.7], [1, .8, .3]]], lt); U(h, lt, Object.assign({}, listen, { mood: 'smug', faceCam: false, seed: 1 }), st.cam); }); }, [{ t: 2, type: 'thud' }]);
  // 7 — "Vigilen el suelo" (primer plano extremo)
  S('vigilen', at('Vigilen'), () => { const { st, s, fires } = patio(); const h = put(herrero(), 0, 0, 0, s);
    return pack(st, lt => { post({ vig: .55 }); L.focus(2.2, 1.6, 18); fires.forEach(f => f.userData.update(lt)); L.camPath(st.cam, [[0, [.15, 2.2, 2.6], [0, 2.12, 0]], [1.5, [.05, 2.18, 2.1], [0, 2.12, 0]]], lt); U(h, lt, { mood: 'smug', talk: .8, lookY: -.5, seed: 3, pose: 'point' }, st.cam); }); });
  // 8 — "el enemigo está afuera, no abajo" (comandante señala la muralla)
  S('afuera', at('El comandante le'), () => { const { st, s, fires } = patio(); const sh = shieldOnGround(s, 1.2, .9); const h = put(herrero(), 1, 1.4, -.3, s); const c = put(coman(), -1, .2, .4, s);
    return pack(st, lt => { post({}); L.focus(5, .9, 14); fires.forEach(f => f.userData.update(lt)); L.camPath(st.cam, [[0, [-.2, 2.3, 6.2], [0, 1.9, 0]], [4.8, [.6, 2.1, 5.4], [0, 2, 0]]], lt); const down = lt > 1.9 && lt < 3; U(c, lt, { mood: 'angry', talk: 1, pose: down ? [[.12, 0, -.1, 0], [.3, -.6, 0, -.2]] : [[.12, 0, -.1, 0], [2.0, -.6, 0, 0]], headPitch: down ? .4 : -.2, seed: 2, flip: false }, st.cam); U(h, lt, { mood: 'smug', pose: 'cross', look: -.6, seed: 1 }, st.cam); }); });
  // 9 — "el escudo va a cantar"
  S('cantar', at('el escudo va'), () => { const { st, s, fires } = patio(); const h = put(herrero(), 0, 0, -.2, s); const sh = L.prop.shield(); sh.rotation.set(PI / 2, 0, 0); sh.position.set(0, -.05, .15); h.userData.holdIn(sh, 1);
    return pack(st, lt => { post({ vig: .5 }); L.focus(3, 1.4, 18); fires.forEach(f => f.userData.update(lt)); L.camPath(st.cam, [[0, [-.4, 2.1, 3.3], [0, 2, 0]], [1.5, [-.2, 2.05, 2.9], [0, 2.02, 0]]], lt); U(h, lt, { mood: 'smug', talk: .8, pose: 'holdR', seed: 4 }, st.cam); }); });
  // 10 — afuera, los enemigos se reían (órbita alrededor de la fogata)
  S('rien', at('Afuera los enemigos'), () => { const { st, s, fire } = campo(); const es = []; for (let i = 0; i < 5; i++) { const a = i / 5 * PI * 2 + .3; es.push(put(enemigo(i), Math.cos(a) * 2.3, Math.sin(a) * 2.3, -a - PI / 2, s)); }
    return pack(st, lt => { post({ vig: .5, warm: .06 }); L.focus(5, .8, 12); fire.userData.update(lt); const a = .4 + lt * .18; L.camPath(st.cam, [[0, [Math.sin(a) * 6.5, 3, Math.cos(a) * 6.5], [0, 1.4, 0]]], lt); es.forEach((e, i) => U(e, lt, { mood: 'laugh', pose: i % 2 ? 'hips' : 'shrug', hop: Math.abs(Math.sin(lt * 8 + i)) * .04, seed: i, faceCam: false, headPitch: -.2 }, st.cam)); }); });
  // 11 — semanas sin disparar una flecha (escaleras y arcos con telarañas, un soldado bosteza)
  S('aburridos', at('Llevaban'), () => { const { st, s, fire } = campo(); const lad = L.group(-1.2, 0, 1, s); for (const x of [-.4, .4]) L.tb(.1, .1, 4, '#8a5a32', x, .06, 0, lad, .01); for (let z = -1.8; z <= 1.8; z += .45) L.tb(.9, .08, .08, '#8a5a32', 0, .06, z, lad, .01); lad.rotation.y = .3;
    for (let i = 0; i < 3; i++) { const b = L.tm(new T.TorusGeometry(.6, .04, 6, 20, PI), '#7a4e2d', s, .6 + i * .5, .1, 1.6 - i * .3, .01); b.rotation.x = -PI / 2; b.rotation.z = i * .3; }
    const web = new T.Mesh(new T.CircleGeometry(.5, 8), new T.MeshBasicMaterial({ color: '#e8eef8', wireframe: true, transparent: true, opacity: .6 })); web.position.set(-.8, .5, 1.6); web.rotation.y = .4; s.add(web);
    const e = put(enemigo(1), 1.6, -.6, -.5, s); e.userData.holdIn(L.prop.spear(), 1);
    return pack(st, lt => { post({ vig: .5, warm: .05 }); L.focus(4.5, .9, 12); fire.userData.update(lt); L.camPath(st.cam, [[0, [-2.5, 1.6, 4.2], [-.6, .4, 1.2]], [2.3, [1.2, 1.9, 4.8], [1.2, 1.4, -.4]]], lt); U(e, lt, { mood: 'tired', talk: lt > 1.2 ? .4 : 0, pose: lt > 1.2 ? [[.12, 0, -.1, 0], [2.6, 0, .2, 0]] : 'holdR', seed: 3, blink: lt > 1.4 }, st.cam); }); });
  // 12 — "¿Para qué romperse los dientes...?" (guiña y señala abajo)
  S('guino', at('Para qué'), () => { const { st, s, fire } = campo(); const e = put(enemigo(0), 0, 1.6, .2, s);
    return pack(st, lt => { post({ vig: .5, warm: .05 }); L.focus(3, 1.4, 16); fire.userData.update(lt); L.camPath(st.cam, [[0, [.4, 2.1, 5.2], [0, 2, 1.6]], [3.9, [.1, 2, 4.4], [0, 1.9, 1.6]]], lt); const dn = lt > 2.4; U(e, lt, { mood: dn ? 'smug' : 'happy', talk: .6, pose: dn ? [[.12, 0, -.1, 0], [.4, -.3, .3, 0]] : 'hips', headPitch: dn ? .15 : 0, seed: 2 }, st.cam); }); });
  // 13 — en secreto cavaban un túnel (corte lateral, travelling)
  S('tunel', at('Porque en'), () => { const { st, s } = tunel(); const es = []; for (let i = 0; i < 3; i++) { const e = put(enemigo(i), -2.4 + i * 1.1, (i % 2) * .4, PI / 2, s); e.userData.holdIn(L.prop.pick(), 1); es.push(e); }
    return pack(st, lt => { post({ vig: .5, warm: .06 }); L.focus(6, .5, 10); L.camPath(st.cam, [[0, [-2.2, 1.9, 8.4], [-1.4, 1.6, 0]], [2.5, [-1, 1.9, 7.8], [-.2, 1.6, 0]]], lt); es.forEach((e, i) => { const sw = Math.sin(lt * 7 + i * 1.3); U(e, lt, { mood: 'angry', pose: [[.12, 0, -.1, 0], [.4, -1.2 - sw * .9, -.2, -.5]], seed: i, faceCam: false }, st.cam); }); }); }, [{ t: .3, type: 'crack' }, { t: 1.2, type: 'crack' }]);
  // 14 — esa noche, junto a la torre, el escudo empezó a zumbar
  S('zumba', at('Esa noche'), () => { const { st, s, fires } = patio({ towerX: 1.5 }); const sh = shieldOnGround(s, 0, 0); const an = anillos(s, 0, .1, 0, 3);
    return pack(st, lt => { post({ vig: .55 }); L.focus(3.6, 1, 14); fires.forEach(f => f.userData.update(lt)); sh.position.y = .04 + Math.abs(Math.sin(lt * 40)) * .02 * L.clamp(lt - .8); an.update(lt, 1.2, 2.6); an.rs.forEach(r => r.visible = lt > 1); L.camPath(st.cam, [[0, [.8, 6, 6], [1, 4, -4]], [1, [.6, 1.4, 2.8], [0, .2, 0]], [4, [.4, 1.1, 2.4], [0, .2, 0]]], lt); }); }, [{ t: 1.3, type: 'ding' }, { t: 2.2, type: 'ding' }]);
  // 15 — bajo los pies del comandante, la tierra crujió
  S('cruje', at('Y bajo'), () => { const { st, s, fires } = patio(); const c = put(coman(), 0, 0, 0, s); const dust = []; for (let i = 0; i < 18; i++) { const d = L.ts(.04 + (i % 3) * .02, '#9a7a58', (i % 6 - 2.5) * .18, .05, (Math.floor(i / 6) - 1) * .2, s, 0); dust.push(d); }
    return pack(st, lt => { post({ vig: .55 }); L.focus(2.6, 1.2, 14); fires.forEach(f => f.userData.update(lt)); dust.forEach((d, i) => { d.position.y = .05 + Math.abs(Math.sin(lt * 25 + i)) * .12 * L.clamp(lt - .6); }); L.camPath(st.cam, [[0, [.8, .5, 2.4], [0, .5, 0]], [1.4, [.6, .9, 2.6], [0, 1.6, 0]], [2.6, [.5, 2.4, 4.6], [0, 2.25, 0]]], lt, lt > .8 ? .03 : 0); U(c, lt, { mood: lt > 1.2 ? 'shock' : 'neutral', pose: lt > 1.2 ? 'panic' : 'hips', lookY: -.8, headPitch: .35, seed: 2 }, st.cam); }); }, [{ t: 1.2, type: 'crack' }]);
  // 16 — Verás: pasó de verdad en Barca (pergamino)
  S('barca', at('Verás'), () => { const st = L.stage({ ground: false, fog: false, hemi: 1.6, sun: 1.6, hemiSky: '#fff2d8', hemiGround: '#6b4a2a', sunPos: [3, 8, 6] }); const s = st.scene; s.background = new T.Color('#3a2414');
    const mapT = tex(1024, 1400, (g, w, h) => { g.fillStyle = '#e8d3a2'; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(120,80,40,.15)'; for (let i = 0; i < 40; i++) { g.beginPath(); g.arc(Math.random() * w, Math.random() * h, 30 + Math.random() * 90, 0, 7); g.fill(); } g.fillStyle = '#7fa6c8'; g.fillRect(0, 0, w, 520); g.strokeStyle = '#4a3220'; g.lineWidth = 8; g.beginPath(); g.moveTo(0, 520); for (let x = 0; x <= w; x += 40) g.lineTo(x, 520 + Math.sin(x * .012) * 60 + Math.sin(x * .04) * 18); g.stroke(); g.fillStyle = '#b8302a'; g.beginPath(); g.arc(560, 760, 34, 0, 7); g.fill(); g.lineWidth = 6; g.stroke(); g.fillStyle = '#3a2414'; g.font = '110px Bang'; g.textAlign = 'center'; g.fillText('BARCA', 560, 920); g.font = '64px Bang'; g.fillText('HACE MÁS DE 2500 AÑOS', 512, 1180); g.strokeStyle = '#3a2414'; g.lineWidth = 6; g.setLineDash([22, 18]); g.beginPath(); g.moveTo(200, 1300); g.quadraticCurveTo(300, 950, 520, 790); g.stroke(); }, [1, 1]);
    const pm = new T.Mesh(new T.PlaneGeometry(3.6, 4.9), new T.MeshToonMaterial({ map: mapT, side: T.DoubleSide })); pm.rotation.x = -PI / 2; pm.receiveShadow = true; s.add(pm);
    const tbl = L.tb(8, .3, 9, '#6b4226', 0, -.16, 0, s, 0); const cdl = L.prop.candle(s, 2.1, 0, -1.6);
    return pack(st, lt => { post({ warm: .06, vig: .5 }); L.focus(7, .4, 10); L.camPath(st.cam, [[0, [0, 7.6, 1.2], [0, 0, 0]], [4.4, [.1, 6.4, .9], [.1, 0, 0]]], lt); }); }, [{ t: 0, type: 'whoosh' }]);
  // 17 — oreja en la mesa, golpecitos del otro lado
  S('mesa', at('Si pegas'), () => { const st = L.stage({ ground: false, fog: false, hemi: 1.5, sun: 1.4, hemiSky: '#fff2d8', hemiGround: '#6b4a2a', sunPos: [3, 8, 6] }); const s = st.scene; s.background = L.skyGrad('#2a1a10', '#5a3a22');
    const tb = L.tb(3.2, .2, 1.4, '#9a6a3e', 0, 1.3, 0, s, .03); for (const x of [-1.4, 1.4]) L.tb(.2, 1.3, 1, '#6b4226', x, .65, 0, s, .02);
    const a = put(herrero(), -1.75, 0, PI / 2, s); const b = put(defensor(0), 1.85, -.1, -PI / 2, s); const an = anillos(s, 1.3, 1.42, 0, 4, '#ffd36a');
    return pack(st, lt => { post({ warm: .05 }); L.focus(8.6, .4, 10); an.update(lt, 1.1, 1.2); an.rs.forEach((r, i) => r.position.x = 1.3 - ((lt * 1.1 + i / 4) % 1) * 2.6); L.camPath(st.cam, [[0, [0, 2.6, 9.2], [0, 1.7, 0]], [4.5, [.3, 2.4, 8.4], [0, 1.7, 0]]], lt); U(a, lt, { mood: lt % 1 < .5 ? 'shock' : 'happy', leanX: .55, tilt: .9, faceCam: false, pose: [[.5, -.8, -.3, -.4], [.5, -.8, -.3, -.4]], seed: 1 }, st.cam); const tap = Math.max(0, Math.sin(lt * 9)) ; U(b, lt, { mood: 'smug', pose: [[.12, 0, -.1, 0], [.3, -.9 - tap * .3, -.1, -.4]], seed: 3 }, st.cam); }); }, [{ t: .2, type: 'tick' }, { t: .9, type: 'tick' }, { t: 1.6, type: 'tick' }, { t: 2.3, type: 'tick' }]);
  // 18 — el metal sobre la tierra hace lo mismo (corte: pico abajo, ondas suben al escudo)
  S('ondas', at('El metal'), () => { const { st, s, surf } = tunel(); const e = put(enemigo(0), 0, 0, PI / 2, s); e.userData.holdIn(L.prop.pick(), 1); const sh = L.prop.shield(); sh.position.set(.6, 4.48, .5); s.add(sh); const an = anillos(s, .6, 2.4, .8, 4, '#ffd36a', 'z');
    return pack(st, lt => { post({ vig: .5, warm: .05 }); L.focus(7.5, .4, 8); an.update(lt, 1, 1.4); an.rs.forEach((r, i) => { const ph = (lt * 1 + i / 4) % 1; r.position.y = 2.2 + ph * 2.3; }); sh.position.y = 4.48 + Math.abs(Math.sin(lt * 40)) * .02; L.camPath(st.cam, [[0, [.4, 5.2, 9.8], [.4, 2.6, 0]], [3.4, [.8, 5.4, 9], [.5, 2.9, 0]]], lt); const sw = Math.sin(lt * 7); U(e, lt, { mood: 'angry', pose: [[.12, 0, -.1, 0], [.4, -1.6 - sw * .9, -.2, -.5]], faceCam: false, seed: 1 }, st.cam); }); }, [{ t: .3, type: 'crack' }, { t: 1.2, type: 'ding' }]);
  // 19 — los defensores cavaron justo donde cantaba el escudo
  S('cavan', at('Así que los'), () => { const { st, s, fires } = patio(); const sh = shieldOnGround(s, 0, -1); const h = put(herrero(), -1.7, -.2, .6, s); const ds = [put(defensor(0), -.6, -2.1, .2, s), put(defensor(1), .8, -2.3, -.2, s)]; ds.forEach(d => { const sv = L.prop.shovel(); sv.rotation.set(-.4, 0, .2); d.userData.holdIn(sv, 1); });
    return pack(st, lt => { post({}); L.focus(5, .8, 12); fires.forEach(f => f.userData.update(lt)); L.camPath(st.cam, [[0, [.6, 3, 6], [0, 1.2, -1]], [3, [-.3, 2.7, 5.2], [0, 1.2, -1]]], lt); U(h, lt, { mood: 'smug', pose: 'point', look: .6, seed: 1, talk: 0 }, st.cam); ds.forEach((d, i) => { const dg = Math.sin(lt * 8 + i * 2); U(d, lt, { mood: 'angry', pose: [[.3, -.5 + dg * .35, -.3, -1.0], [.35, -.9 + dg * .45, -.2, -.5]], faceCam: false, seed: i * 3 }, st.cam); }); }); }, [{ t: .4, type: 'thud' }, { t: 1.2, type: 'thud' }]);
  // 20 — salieron del túnel... y los estaban esperando
  S('sorpresa', at('y cuando'), () => { const { st, s } = tunel(); const es = [put(enemigo(0), -3.2, .3, PI / 2, s), put(enemigo(2), -4.6, -.3, PI / 2, s)]; es.forEach(e => e.userData.holdIn(L.prop.pick(), 1)); const ds = [put(defensor(0), .5, .4, -PI / 2, s), put(defensor(1), 1.3, -.4, -PI / 2, s), put(herrero(), 2.1, .3, -PI / 2, s)]; ds[0].userData.holdIn(L.prop.spear(), 1); ds[1].userData.holdIn(L.prop.torch(), 1); ds[2].userData.holdIn((() => { const sh = L.prop.shield(); sh.rotation.set(PI / 2, 0, 0); return sh; })(), 0);
    return pack(st, lt => { post({ vig: .5, warm: .06 }); L.focus(8.5, .4, 10); const k = L.clamp(lt / 1.5); es.forEach((e, i) => { e.position.x = -3.6 - i * 1 + k * 2.6; }); const shock = lt > 2.1; L.camPath(st.cam, [[0, [-2.4, 1.9, 7.4], [-1.6, 1.7, 0]], [2, [-.6, 2, 8.4], [0, 1.7, 0]], [4.3, [0, 2.3, 9.4], [0, 1.7, 0]]], lt); es.forEach((e, i) => U(e, lt, { mood: shock ? 'shock' : 'smug', walk: lt < 1.5, speed: 10, pose: shock ? 'panic' : 'holdR', seed: i, faceCam: false }, st.cam)); ds.forEach((d, i) => U(d, lt, { mood: i === 2 ? 'smug' : 'angry', pose: i === 2 ? [[.25, -.6, -.2, -1.1], [.7, 0, -1.9, 0]] : 'holdR', seed: i * 2 }, st.cam)); }); }, [{ t: 2.1, type: 'thud' }]);
  return shots;
};
