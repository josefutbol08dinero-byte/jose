// Robo al Museo Isabella Stewart Gardner — estilo caricatura (words.js + ../motor2d/common.js + timeline.js)
const burst = (x, y, s, text, color = '#ffd166', tc = '#c8243a', rot = -8) => s <= 0 ? '' : G(x, y, s, `<polygon points="${R(24).map(i => { const a = i / 24 * Math.PI * 2, r = i % 2 ? 62 : 92; return `${Math.cos(a) * r * 1.3},${Math.sin(a) * r}`; }).join(' ')}" fill="${color}" stroke="#2b2d42" stroke-width="5"/><text y="12" text-anchor="middle" font-family="Pop" font-weight="800" font-size="34" fill="${tc}" stroke="#fff" stroke-width="1">${esc(text)}</text>`, rot);
const copHat = (x, y, s) => G(x, y, s, `<path d="M-34,0 Q-34,-34 0,-38 Q34,-34 34,0Z" fill="#1d3557" stroke="#0b1d3a" stroke-width="3"/><rect x="-42" y="-4" width="84" height="12" rx="5" fill="#0b1d3a"/><circle cy="-20" r="8" fill="#ffd166" stroke="#b7791f" stroke-width="2"/>`);
const HY = 392;
const cop = (t, e) => { const o = Object.assign({ x: 150, y: 930, s: 1.05 }, e); return person(Object.assign({ t, seed: 21, hairStyle: 'short', hair: '#222', skin: '#e0ac85', shirt: '#1d3557', pants: '#0b1d3a', tie: '#ffd166', look: 1 }, o)) + copHat(o.x, o.y - HY * o.s, o.s * 1.05); };
const guard = mk({ x: 450, seed: 22, hairStyle: 'short', hair: '#3a2a20', skin: '#f1c7a1', shirt: '#8d99ae', pants: '#2b2d42', look: -1 });
const isabella = mk({ x: 120, seed: 23, hairStyle: 'bun', hair: '#d9d9d9', skin: '#f1c7a1', shirt: '#7b2cbf', pants: '#4a1d7a', s: 1.0 });
const museum = (x, yb, s, lit = 1, day = 0) => G(x, yb, s, `<rect x="-190" y="-300" width="380" height="300" fill="#d9b99b" stroke="#a8825f" stroke-width="4"/><rect x="-200" y="-330" width="400" height="36" fill="#8a4b3a" stroke="#5a2f24" stroke-width="3"/><polygon points="-200,-330 0,-400 200,-330" fill="#a85a46" stroke="#5a2f24" stroke-width="3"/>${[-130, -45, 45, 130].map((wx, i) => R(2).map(r => `<path d="M${wx - 22},${-130 - r * 110} v-50 a22,22 0 0 1 44,0 v50z" fill="${(i + r) % 2 === 0 && lit ? (day ? '#bfe6ff' : '#ffe9a8') : (day ? '#bfe6ff' : '#2a3350')}" stroke="#6b4a2f" stroke-width="4"/>`).join('')).join('')}<path d="M-34,0 v-80 a34,34 0 0 1 68,0 v80z" fill="#5a3a1f" stroke="#3a2412" stroke-width="4"/>`);
const bgNight = () => `<rect x="-200" y="-200" width="976" height="1400" fill="#0d1230"/>${R(30).map(i => `<circle cx="${(i * 97) % 700 - 60}" cy="${(i * 53) % 500}" r="${1 + i % 2}" fill="#fff" opacity=".6"/>`).join('')}<circle cx="470" cy="300" r="42" fill="#fff6c9"/><rect x="-200" y="930" width="976" height="300" fill="#2a2f4a"/><rect x="-200" y="925" width="976" height="10" fill="#4a5070"/>`;
const bgDay = () => `<rect x="-200" y="-200" width="976" height="1400" fill="#8fd3ff"/><circle cx="90" cy="320" r="46" fill="#fff6c9"/><rect x="-200" y="930" width="976" height="300" fill="#8fbf8f"/><rect x="-200" y="925" width="976" height="10" fill="#6a9f6a"/>`;
const bgGallery = () => `<rect x="-200" y="-200" width="976" height="1300" fill="#7a2234"/>${R(14).map(i => `<rect x="${-200 + i * 80}" y="-200" width="40" height="1000" fill="#6a1c2c" opacity=".6"/>`).join('')}<rect x="-200" y="720" width="976" height="30" fill="#c9a24a"/><rect x="-200" y="750" width="976" height="60" fill="#3a1a1f"/><rect x="-200" y="810" width="976" height="500" fill="#7a5233"/>${R(8).map(i => `<line x1="-200" y1="${840 + i * 50}" x2="776" y2="${840 + i * 50}" stroke="#5e3e24" stroke-width="3"/>`).join('')}`;
const bgBasement = () => `<rect x="-200" y="-200" width="976" height="1400" fill="#4a4e5a"/>${R(6).map(i => `<rect x="-200" y="${360 + i * 90}" width="976" height="18" fill="#7a7f8c" stroke="#3a3d47" stroke-width="3"/>`).join('')}<rect x="-200" y="900" width="976" height="400" fill="#33363f"/><rect x="520" y="300" width="22" height="640" fill="#7a7f8c" stroke="#3a3d47" stroke-width="3"/><rect x="30" y="300" width="22" height="640" fill="#7a7f8c" stroke="#3a3d47" stroke-width="3"/>`;
const frame = (x, y, w, h, kind, o = {}) => { const a = o.a == null ? 1 : o.a; if (a <= 0) return ''; const iw = w - 22, ih = h - 22; let c = '';
  if (kind === 'concert') c = `<rect x="${-iw / 2}" y="${-ih / 2}" width="${iw}" height="${ih}" fill="#c9b79a"/>${R(6).map(i => R(8).map(j => (i + j) % 2 ? `<rect x="${-iw / 2 + j * iw / 8}" y="${ih / 2 - (i + 1) * ih / 12}" width="${iw / 8}" height="${ih / 12}" fill="#3a3a3a"/>` : '').join('')).join('')}<circle cx="-14" cy="-6" r="12" fill="#e9c9a8"/><circle cx="18" cy="2" r="12" fill="#e9c9a8"/><rect x="-26" y="6" width="24" height="44" fill="#2453b8"/><rect x="6" y="14" width="24" height="40" fill="#d9a72a"/>`;
  else if (kind === 'storm') c = `<rect x="${-iw / 2}" y="${-ih / 2}" width="${iw}" height="${ih}" fill="#3e5c6e"/><rect x="${-iw / 2}" y="${-ih / 2}" width="${iw}" height="${ih * .4}" fill="#8aa3b0"/><path d="M${-iw / 2},${ih * .1} q${iw / 8},-26 ${iw / 4},0 t${iw / 4},0 t${iw / 4},0 t${iw / 4},0 V${ih / 2} H${-iw / 2}Z" fill="#2b4a5c"/><polygon points="-30,10 30,10 20,30 -22,30" fill="#7a4b2a"/><polygon points="0,-30 0,10 28,10" fill="#f4eede"/>`;
  else if (kind === 'portrait') c = `<rect x="${-iw / 2}" y="${-ih / 2}" width="${iw}" height="${ih}" fill="#33261c"/><circle cx="0" cy="-10" r="${iw * .22}" fill="#e9c9a8"/><rect x="${-iw * .3}" y="${iw * .12}" width="${iw * .6}" height="${ih * .4}" fill="#1a1a1a"/><path d="M${-iw * .26},-24 Q0,${-iw * .5} ${iw * .26},-24Z" fill="#111"/>`;
  else if (kind === 'sketch') c = `<rect x="${-iw / 2}" y="${-ih / 2}" width="${iw}" height="${ih}" fill="#f4eede"/><path d="M-20,-30 q14,-20 28,0 t10,40 q-20,20 -30,-6 t-8,-34" stroke="#555" stroke-width="3" fill="none"/>`;
  else c = `<rect x="${-iw / 2}" y="${-ih / 2}" width="${iw}" height="${ih}" fill="#1e1618"/><path d="M${-iw / 2},${-ih / 2} l${iw * .15},12 l${iw * .15},-10 l${iw * .2},14 l${iw * .2},-8 l${iw * .3},10 V${ih / 2} H${-iw / 2}Z" fill="#2c2124"/><text y="22" text-anchor="middle" font-family="Pop" font-weight="800" font-size="${Math.min(70, ih * .35)}" fill="#c9a24a" opacity=".8">?</text>`;
  return G(x, y, a, `<rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="6" fill="#c9a24a" stroke="#7a5a1a" stroke-width="4"/><rect x="${-w / 2 + 8}" y="${-h / 2 + 8}" width="${w - 16}" height="${h - 16}" fill="#7a5a1a"/>${c}`); };
const door = (x, y, s, open = 0) => G(x, y, s, `<rect x="-70" y="-190" width="140" height="190" fill="#3a2412" stroke="#1d1209" stroke-width="5"/>${open > 0 ? `<rect x="-60" y="-180" width="120" height="180" fill="#ffe9a8" opacity="${.5 * open}"/>` : ''}<g transform="translate(${-60},0) scale(${1 - open * .85},1)"><rect x="0" y="-180" width="120" height="180" fill="#6b4a2f" stroke="#3a2412" stroke-width="4"/><rect x="14" y="-160" width="92" height="64" fill="#8a6a45"/><circle cx="104" cy="-90" r="6" fill="#ffd166"/></g><rect x="80" y="-120" width="26" height="40" rx="6" fill="#d9dbe3" stroke="#8a8d99" stroke-width="3"/><circle cx="93" cy="-100" r="7" fill="#e63946"/><path d="M-30,-215 q30,-20 60,0" stroke="#ffd166" stroke-width="5" fill="none"/><circle cy="-206" r="12" fill="#ffe9a8" opacity=".9"/>`);
const cuffs = (x, y, s) => G(x, y, s, `<circle cx="-34" r="26" fill="none" stroke="#c9ced6" stroke-width="10"/><circle cx="34" r="26" fill="none" stroke="#c9ced6" stroke-width="10"/><line x1="-8" x2="8" stroke="#c9ced6" stroke-width="8"/>`);
const bag = (x, y, s) => G(x, y, s, `<path d="M-30,0 Q-40,-50 -14,-70 L14,-70 Q40,-50 30,0Z" fill="#33363f" stroke="#111" stroke-width="3"/><rect x="-14" y="-76" width="28" height="10" rx="4" fill="#555"/><text y="-22" text-anchor="middle" font-family="Pop" font-weight="800" font-size="30" fill="#ffd166">$</text>`);
const wanted = (x, y, s, t1, t2) => G(x, y, s, `<rect x="-130" y="-170" width="260" height="340" rx="8" fill="#f1dfae" stroke="#8a6a2a" stroke-width="6" transform="rotate(-3)"/><text y="-110" text-anchor="middle" font-family="Pop" font-weight="800" font-size="29" fill="#7a2234">${esc(t1)}</text><rect x="-90" y="-80" width="180" height="120" fill="#c9b27a" stroke="#8a6a2a" stroke-width="4"/><text y="86" text-anchor="middle" font-family="Pop" font-weight="800" font-size="34" fill="#1f7a47">${esc(t2)}</text>`);
const thief = (t, e) => cop(t, Object.assign({ seed: 24, shirt: '#1d3557' }, e));
const sneaks = (t) => Math.sin(t * 7);

// 0. Gancho
{ const bo = at(0, 'boston'), po = at(0, 'policias'), to = at(0, 'tocaron'), mi = at(0, 'millones'), en = at(0, 'encontrado');
  sc(lt => drift(lt, 1, 1.04, 600, 590), (lt, t) => { let x = bgNight() + museum(288, 930, 1.3, 1);
    x += cop(t, { x: tw(t, po, .8, -100, 190, E.out), y: 980, s: .85 }) + cop(t, { x: tw(t, po + .2, .8, -100, 390, E.out), y: 980, s: .85, seed: 25, look: -1 });
    x += burst(288, 650, pop(t, to) * (1 - fade(t, to + 1.2, .2)) * .8, '¡TOC TOC!') + pill(288, 440, 'BOSTON · 1990', PILL.blue, pop(t, bo));
    R(5).forEach(i => { const k = clamp((t - mi - i * .15) / 1.4); if (k > 0) x += (i % 2 ? coin(110 + i * 80, 700 - k * 200, 1, k * 400) : bill(110 + i * 80, 700 - k * 200, 1, k * 100)); });
    x += pill(288, 1010, '¿DÓNDE ESTÁN LAS OBRAS?', PILL.red, pop(t, en));
    return x; });
  fx(bo, 'pop'); fx(po, 'whoosh'); fx(to, 'thud'); fx(to + .35, 'thud'); fx(mi, 'coin'); fx(en, 'error'); }

// 1. El museo
{ const i = at(1, 'isabella'), tr = at(1, 'tres'), ve = at(1, 'veneciano');
  sc(lt => drift(lt, 1, 1.04, 600, 590), (lt, t) => { let x = bgDay() + museum(340, 930, 1.15, 0, 1) + isabella(t, { x: 90, armR: 100, expr: 'smile' });
    x += pill(288, 440, 'ISABELLA STEWART GARDNER', PILL.purple, pop(t, i)) + calendar(480, 560, pop(t, tr) * .7, 'AÑO', '1903') + pill(340, 1010, 'PALACIO VENECIANO', PILL.gold, pop(t, ve));
    return x; });
  fx(i, 'pop'); fx(tr, 'pop'); fx(ve, 'shimmer'); }

// 2. El testamento
{ const te = at(2, 'testamento'), re = at(2, 'regla'), ca = at(2, 'cambiar'), ex = at(2, 'exactamente');
  sc(lt => drift(lt, 1, 1.04, 600, 590), (lt, t) => { let x = bgGallery() + frame(120, 560, 150, 190, 'concert') + frame(456, 560, 150, 190, 'storm');
    x += certDoc(288, 640, .8 * pop(t, te), tw(t, te, .8, 0, 1)) + isabella(t, { x: 90, y: 1010, s: .6, armR: 110, expr: "smile" });
    x += (t >= ca ? padlock(120, 690, pop(t, ca) * 1.0) + padlock(456, 690, pop(t, ca + .15) * 1.0) : '') + pill(288, 440, 'REGLA: NADA SE MUEVE', PILL.red, pop(t, re)) + pill(288, 1060, 'TODO EXACTAMENTE IGUAL', PILL.green, pop(t, ex));
    return x; });
  fx(te, 'pop'); fx(re, 'pop'); fx(ca, 'thud'); fx(ex, 'pop'); }

// 3. La madrugada
{ const di = at(3, 'dieciocho'), fi = at(3, 'fiesta'), gu = at(3, 'guardias');
  sc(lt => drift(lt, 1, 1.04, 600, 590), (lt, t) => { let x = bgNight() + museum(288, 930, 1.3, 1);
    x += calendar(110, 520, pop(t, di) * .8, 'MARZO', '18') + (t >= fi ? sparkles(450, 560, t - fi, 1.6, '#ff9ad5') + sparkles(120, 760, t - fi - .3, 1.4, '#7ae582') : '') + pill(450, 480, 'FIESTA EN LA CIUDAD', PILL.purple, pop(t, fi));
    x += guard(t, { x: 200, y: 970, s: .7, look: 1 }) + guard(t, { x: 380, y: 970, s: .7, seed: 26, look: -1 }) + pill(288, 1040, 'SOLO 2 GUARDIAS', PILL.red, pop(t, gu));
    return x; });
  fx(di, 'pop'); fx(fi, 'shimmer'); fx(gu, 'pop'); }

// 4. El timbre
{ const ve = at(4, 'veinticuatro'), ti = at(4, 'timbre'), un = at(4, 'uniformes'), di = at(4, 'disturbio');
  sc(lt => drift(lt, 1, 1.05, 620, 620), (lt, t) => { let x = bgNight() + `<rect x="-200" y="300" width="976" height="640" fill="#3a2f4a"/>` + door(400, 930, 1.5, 0);
    x += cop(t, { x: 110, y: 980, s: .95, expr: 'smile' }) + cop(t, { x: 240, y: 990, s: .9, seed: 25, expr: 'neutral' });
    x += burst(300, 560, pop(t, ti) * (1 - fade(t, ti + 1.3, .2)) * .75, '¡DING DONG!') + pill(288, 440, '1:24 DE LA MADRUGADA', PILL.blue, pop(t, ve)) + bubble(180, 500, '¡REPORTE DE DISTURBIO!', pop(t, di), 'br');
    return x; });
  fx(ve, 'pop'); fx(ti, 'beep'); fx(un, 'pop'); fx(di, 'pop'); }

// 5. La puerta se abre
{ const re = at(5, 'reglas'), nu = at(5, 'nunca'), de = at(5, 'dejo'), er = at(5, 'error');
  sc(lt => drift(lt, 1, 1.05, 620, 620), (lt, t) => { const o = E.inOut(clamp((t - de + .3) / .8)); let x = bgNight() + `<rect x="-200" y="300" width="976" height="640" fill="#3a2f4a"/>` + door(400, 930, 1.5, o);
    x += cop(t, { x: 130, y: 980, s: .95, expr: 'smile' }) + cop(t, { x: 250, y: 990, s: .9, seed: 25 }) + (o > 0 ? guard(t, { x: 470, y: 930, s: 1.0, expr: 'smile', armR: 20 }) : '');
    x += pill(288, 440, 'NUNCA SE ABRE DE NOCHE', PILL.red, pop(t, nu)) + (t >= er ? stamp(288, 700, lerp(1.8, 1, E.out(clamp((t - er) / .18))), '¡ERROR!') : '');
    return x; });
  fx(re, 'pop'); fx(nu, 'pop'); fx(de, 'whoosh'); fx(er, 'thud'); }

// 6. La orden de arresto
{ const or = at(6, 'orden'), es = at(6, 'escritorio'), co = at(6, 'confundido');
  sc(lt => drift(lt, 1, 1.05, 620, 620), (lt, t) => { let x = bgGallery() + guard(t, { x: 140, expr: t >= co ? 'worried' : 'neutral', look: 1 }) + `<rect x="60" y="760" width="190" height="150" fill="#6b4a2f" stroke="#3a2412" stroke-width="4"/><rect x="50" y="745" width="210" height="22" rx="6" fill="#8a6a45"/>`;
    x += cop(t, { x: 420, y: 930, s: 1.05, look: -1, expr: 'smile', armR: 80 }) + bubble(400, 450, '¿ORDEN DE ARRESTO?', pop(t, or), 'bl') + (t >= co ? bubble(160, 470, '¿YO?', pop(t, co), 'br') : '') + pill(288, 1010, 'LO SACAN DEL ESCRITORIO', PILL.purple, pop(t, es));
    return x; });
  fx(or, 'pop'); fx(es, 'whoosh'); fx(co, 'error'); }

// 7. Esposados en el sótano
{ const e = at(7, 'esposaron'), so = at(7, 'sotano'), tu = at(7, 'tuberias'), ci = at(7, 'cinta');
  sc(lt => drift(lt, 1, 1.04, 620, 620), (lt, t) => { let x;
    if (t < so - .2) x = bgGallery() + guard(t, { x: 190, expr: 'worried', armR: 0 }) + cop(t, { x: 400, y: 930, look: -1, s: 1.0 }) + cuffs(190, 640, pop(t, e) * 1.4) + burst(300, 520, pop(t, e) * (1 - fade(t, e + 1.2, .2)) * .6, '¡CLIC!');
    else { x = bgBasement(); [[100, 0], [470, 1]].forEach(([gx, k]) => { x += guard(t, { x: gx, y: 940, s: .95, seed: 22 + k, expr: 'worried', armR: 0, armL: 0, look: k ? -1 : 1 }); if (t >= ci) x += `<rect x="${gx - 38}" y="${540}" width="76" height="26" rx="6" fill="#bfc7d1" stroke="#666" stroke-width="3" opacity="${fade(t, ci, .2)}"/>`; }); }
    x += pill(288, 440, 'AL SÓTANO', PILL.red, pop(t, so)) + pill(288, 1010, 'ATADOS A LAS TUBERÍAS', PILL.purple, pop(t, tu)) + pill(288, 960, 'CINTA EN LA CABEZA', PILL.gold, pop(t, ci));
    return x; });
  fx(e, 'thud'); fx(e + .05, 'beep'); fx(so, 'whoosh'); fx(tu, 'pop'); fx(ci, 'pop'); }

// 8. Ochenta y un minutos
{ const oc = at(8, 'ochenta'), mi = at(8, 'minutos'), pr = at(8, 'prisa');
  sc(lt => drift(lt, 1, 1.05, 600, 600), (lt, t) => { const n = cnt_(t, oc, P[9] - .8, 0, 81); let x = bgGallery() + frame(110, 560, 130, 170, 'portrait') + frame(300, 540, 150, 190, 'storm') + frame(480, 560, 130, 170, 'sketch');
    const tx = lerp(-60, 640, E.lin(clamp(lt / 10))); x += thief(t, { x: tx, y: 960, s: .9, look: 1, hold: bag(24, -40, .8) }) + thief(t, { x: tx - 150, y: 975, s: .85, seed: 25, look: 1 });
    x += stopwatch(480, 400, pop(t, oc) * 1.3, t * 4) + pill(480, 480, `${n} MIN`, PILL.red, pop(t, oc)) + pill(288, 1040, 'SIN PRISA, SALA POR SALA', PILL.purple, pop(t, pr)) + bubble(150, 780, '¡CON CALMA!', pop(t, pr), 'br');
    return x; });
  fx(oc, 'pop'); fx(mi, 'tick'); R(8).forEach(i => fx(oc + 1 + i * 1.1, 'tick')); fx(pr, 'pop'); }

// 9. Las trece obras
{ const tr = at(9, 'trece'), ve = at(9, 'vermeer'), co = at(9, 'concierto'), re = at(9, 'rembrandt'), to = at(9, 'tormenta'), ma = at(9, 'marino');
  sc(lt => drift(lt, 1, 1.04, 600, 590), (lt, t) => { let x = bgGallery();
    x += frame(150, 600, 190, 230, 'concert', { a: pop(t, ve) }) + frame(426, 600, 230, 190, 'storm', { a: pop(t, to) });
    x += pill(288, 440, '13 OBRAS ROBADAS', PILL.red, pop(t, tr)) + pill(150, 760, 'VERMEER', PILL.blue, pop(t, ve)) + pill(150, 810, 'EL CONCIERTO', PILL.purple, pop(t, co)) + pill(426, 760, 'REMBRANDT × 3', PILL.gold, pop(t, re)) + pill(426, 810, 'ÚNICO PAISAJE MARINO', PILL.green, pop(t, ma));
    return x; });
  fx(tr, 'pop'); fx(ve, 'pop'); fx(re, 'pop'); fx(to, 'pop'); fx(ma, 'pop'); }

// 10. Manet, Degas, el águila
{ const ma = at(10, 'manet'), de = at(10, 'degas'), ag = at(10, 'aguila'), na = at(10, 'napoleon');
  sc(lt => drift(lt, 1, 1.04, 600, 590), (lt, t) => { let x = bgGallery();
    x += frame(130, 600, 170, 210, 'portrait', { a: pop(t, ma) }) + frame(300, 600, 150, 190, 'sketch', { a: pop(t, de) });
    x += G(470, 620, pop(t, ag), `<path d="M-60,30 Q-70,-30 -20,-40 L-24,-70 L10,-48 Q50,-60 62,-20 Q40,-10 30,30Z" fill="#c9a24a" stroke="#7a5a1a" stroke-width="4"/><circle cx="-20" cy="-48" r="4" fill="#222"/><polygon points="-24,-62 -50,-54 -26,-52" fill="#ffd166"/><rect x="-6" y="30" width="12" height="80" fill="#7a5a1a"/>`);
    x += pill(130, 750, 'MANET', PILL.blue, pop(t, ma)) + pill(300, 750, 'DEGAS', PILL.purple, pop(t, de)) + pill(470, 750, 'ÁGUILA', PILL.gold, pop(t, ag)) + pill(288, 440, 'BANDERA DE NAPOLEÓN', PILL.red, pop(t, na));
    return x; });
  fx(ma, 'pop'); fx(de, 'pop'); fx(ag, 'pop'); fx(na, 'pop'); }

// 11. Marcos vacíos
{ const co = at(11, 'cortaron'), li = at(11, 'lienzos'), ma = at(11, 'marcos'), mo = at(11, 'mover');
  sc(lt => drift(lt, 1, 1.04, 600, 590), (lt, t) => { const e = t >= li; let x = bgGallery();
    [[130, 'concert', 150, 190], [300, 'portrait', 150, 190], [470, 'storm', 170, 150]].forEach(([fx_, k, w, h], i) => { x += frame(fx_, 580, w, h, e ? 'empty' : k); if (t >= co && t < li) x += `<line x1="${fx_ - w / 2}" y1="${580 - h / 2}" x2="${fx_ + w / 2}" y2="${580 + h / 2}" stroke="#fff" stroke-width="6" opacity="${1 - fade(t, li - .2, .2)}"/>`; });
    x += pill(288, 440, 'MARCOS VACÍOS', PILL.red, pop(t, ma)) + (t >= mo ? padlock(288, 860, pop(t, mo) * 1.2) + pill(288, 980, 'NADA SE PUEDE MOVER', PILL.purple, pop(t, mo)) : '') + (t >= ma ? isabella(t, { x: 90, y: 1010, s: .55, armR: 100 }) : '');
    return x; });
  fx(co, 'whoosh'); fx(li, 'thud'); fx(ma, 'pop'); fx(mo, 'error'); }

// 12. Quinientos millones
{ const qu = at(12, 'quinientos'), ma = at(12, 'mayor'), pr = at(12, 'privada');
  sc(lt => drift(lt, 1, 1.04, 600, 590), (lt, t) => { const n = cnt_(t, qu - .5, qu + 1.5, 0, 500); let x = bgGallery() + `<rect x="-200" y="-200" width="976" height="1300" fill="#0d1230" opacity=".78"/>`;
    R(14).forEach(i => { const k = clamp((t - qu + .5 - i * .1) / 1.2); if (k > 0) x += (i % 3 ? bill(100 + (i * 37) % 380, 960 - k * (260 + (i % 4) * 40), 1.3, i * 30 + k * 60) : coin(100 + (i * 51) % 380, 960 - k * 300, 1.2, k * 360)); });
    x += pill(288, 640, `$${n} 000 000`, PILL.gold, pop(t, qu) * 1.3) + pill(288, 440, 'VALOR DEL ROBO', PILL.blue, pop(t, qu - .3)) + pill(288, 1020, 'EL MAYOR ROBO DE ARTE PRIVADO', PILL.red, pop(t, ma));
    return x; });
  fx(qu, 'coin'); R(5).forEach(i => fx(qu + i * .2, 'coin')); fx(ma, 'shimmer'); }

// 13. Recompensa y marcos vacíos
{ const re = at(13, 'recompensa'), di = at(13, 'diez'), ap = at(13, 'aparecido'), ca = at(13, 'casa');
  sc(lt => ({ s: tw(lt, 0, 12, 1.05, 1.0, E.inOut), cx: 288, cy: 590 }), (lt, t) => { let x = bgGallery() + frame(110, 640, 130, 170, 'empty') + frame(470, 640, 130, 170, 'empty');
    x += wanted(288, 640, pop(t, re) * 1.0, 'RECOMPENSA', '$10 000 000') + pill(288, 440, 'SE BUSCAN 13 OBRAS', PILL.red, pop(t, di)) + pill(288, 960, 'NUNCA HAN APARECIDO', PILL.red, pop(t, ap)) + pill(288, 1020, 'QUE VUELVAN A CASA', PILL.green, pop(t, ca));
    if (t >= ca) x += sparkles(110, 640, t - ca, 1.6) + sparkles(470, 640, t - ca - .3, 1.6);
    return x; });
  fx(re, 'pop'); fx(di, 'coin'); fx(ap, 'error'); fx(ca, 'shimmer'); }

finish([[0, 'millones'], [0, 'encontrado'], [1, 'isabella'], [2, 'testamento'], [2, 'regla'], [3, 'guardias'], [4, 'timbre'], [4, 'uniformes'], [5, 'error'], [6, 'orden'], [7, 'esposaron'], [7, 'sotano'], [8, 'ochenta'], [8, 'prisa'], [9, 'trece'], [9, 'vermeer'], [9, 'rembrandt'], [10, 'manet'], [10, 'aguila'], [11, 'marcos'], [11, 'mover'], [12, 'quinientos'], [13, 'diez'], [13, 'casa']]);
