// Cómo se creó la PlayStation — todos los eventos anclados a palabras de la narración (requiere words.js)
const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]/g, '');
function wi(p, word, occ = 1) { let n = 0; for (let i = 0; i < WORDS.length; i++) if (WORDS[i].para === p && norm(WORDS[i].text) === norm(word) && ++n === occ) return i; throw new Error(`no encuentro "${word}" (${occ}) en la sección ${p}`); }
const at = (p, w, o = 1) => WORDS[wi(p, w, o)].start;
const P = PARAS, END = WORDS[WORDS.length - 1].end + 0.9;

// ---- piezas nuevas ----
const G = (x, y, s, inner, rot = 0) => s > 0 ? `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})">${inner}</g>` : '';
const consolePS = (x, y, s, o = {}) => G(x, y, s, `<rect x="-95" y="-52" width="190" height="52" rx="12" fill="#b9bcc6" stroke="#8a8d99" stroke-width="3"/><ellipse cx="0" cy="-52" rx="62" ry="15" fill="#9a9dab"/><ellipse cx="0" cy="-54" rx="40" ry="8" fill="#d9dbe3"/><circle cx="68" cy="-22" r="6" fill="${o.led || '#3ddc84'}"/><rect x="-80" y="-24" width="60" height="8" rx="4" fill="#8a8d99"/>`);
const snes = (x, y, s, o = {}) => G(x, y, s, `<rect x="-100" y="-56" width="200" height="56" rx="10" fill="#cfd0d6" stroke="#9a9ca6" stroke-width="3"/><rect x="-60" y="-56" width="120" height="14" rx="3" fill="#7b7d89"/><circle cx="-76" cy="-20" r="7" fill="#7a4fbf"/><circle cx="-56" cy="-20" r="7" fill="#d62839"/><rect x="30" y="-28" width="55" height="10" rx="3" fill="#9a9ca6"/>${o.drive ? `<rect x="-60" y="-100" width="120" height="44" rx="8" fill="#7b7d89" stroke="#5a5c68" stroke-width="3"/><ellipse cx="0" cy="-100" rx="44" ry="9" fill="#9a9dab"/>` : ''}`);
const cartridge = (x, y, s, c = '#6b6f7a', rot = 0) => G(x, y, s, `<rect x="-38" y="-46" width="76" height="92" rx="7" fill="${c}" stroke="#3a3c46" stroke-width="3"/><rect x="-26" y="-34" width="52" height="34" rx="3" fill="#e9e6da"/><rect x="-24" y="30" width="48" height="12" fill="#2b2d36"/>`, rot);
const disc = (x, y, s, rot = 0) => G(x, y, s, `<circle r="60" fill="#dfe3ee" stroke="#9aa0b4" stroke-width="3"/><circle r="52" fill="none" stroke="#7bd0ff" stroke-width="5" opacity=".7" stroke-dasharray="40 30"/><circle r="52" fill="none" stroke="#ff9ad5" stroke-width="5" opacity=".7" stroke-dasharray="30 40" stroke-dashoffset="35"/><circle r="14" fill="#8a8d99"/><circle r="7" fill="#fff"/>`, rot);
const pad = (x, y, s) => G(x, y, s, `<path d="M-60,-10 Q-70,40 -50,44 Q-30,46 -22,16 L22,16 Q30,46 50,44 Q70,40 60,-10 Q55,-30 30,-28 L-30,-28 Q-55,-30 -60,-10Z" fill="#4a4d5c" stroke="#2b2d38" stroke-width="3"/><rect x="-44" y="-16" width="22" height="7" fill="#d9dbe3"/><rect x="-37" y="-23" width="8" height="22" fill="#d9dbe3"/><circle cx="34" cy="-18" r="6" fill="#e63946"/><circle cx="46" cy="-8" r="6" fill="#3d7bf7"/><circle cx="22" cy="-8" r="6" fill="#3ddc84"/><circle cx="34" cy="2" r="6" fill="#ffd166"/>`);
const tv = (x, y, s, on = 0) => G(x, y, s, `<rect x="-120" y="-150" width="240" height="170" rx="14" fill="#2b2d36"/><rect x="-106" y="-136" width="212" height="142" rx="6" fill="${on > 0 ? '#2b7be4' : '#14161c'}"/>${on > 0 ? `<circle cx="-30" cy="-60" r="26" fill="#ffd166" opacity="${on}"/><rect x="10" y="-80" width="70" height="14" fill="#fff" opacity="${.7 * on}"/><rect x="10" y="-56" width="48" height="10" fill="#fff" opacity="${.5 * on}"/>` : ''}<rect x="-40" y="20" width="80" height="14" rx="4" fill="#3a3c46"/>`);
const cube = (x, y, s, rot) => G(x, y, s, `<polygon points="0,-60 52,-30 52,30 0,60 -52,30 -52,-30" fill="#3d7bf7" stroke="#fff" stroke-width="4"/><polygon points="0,-60 52,-30 0,0 -52,-30" fill="#7fb0ff" stroke="#fff" stroke-width="4"/><polygon points="0,0 52,-30 52,30 0,60" fill="#2453b8" stroke="#fff" stroke-width="4"/>`, rot);
const company = (x, y, s, c) => G(x, y, s, `<rect x="-70" y="-150" width="140" height="150" rx="6" fill="${c}"/><rect x="-80" y="-160" width="160" height="16" rx="4" fill="#fff" opacity=".35"/>${R(3).map(r => R(3).map(k => `<rect x="${-50 + k * 36}" y="${-125 + r * 36}" width="22" height="22" fill="#ffe9a8" opacity=".9"/>`).join('')).join('')}<rect x="-16" y="-34" width="32" height="34" fill="#2b2d36"/>`);
const poster = (x, y, s, t1, t2, c) => G(x, y, s, `<rect x="-76" y="-100" width="152" height="200" rx="10" fill="${c}" stroke="#fff" stroke-width="5"/><circle cx="0" cy="-30" r="34" fill="#fff" opacity=".25"/><rect x="-76" y="38" width="152" height="62" rx="0" fill="#000" opacity=".4"/><text y="68" text-anchor="middle" font-family="Pop" font-weight="800" font-size="${Math.min(24, 200 / Math.max(1, t1.length))}" fill="#fff">${esc(t1)}</text><text y="90" text-anchor="middle" font-family="Pop" font-weight="800" font-size="20" fill="#ffd166">${esc(t2 || '')}</text>`);
const x_ = (x, y, s) => G(x, y, s, `<path d="M-40,-40 L40,40 M40,-40 L-40,40" stroke="#e63946" stroke-width="14" stroke-linecap="round"/>`);
const notes = (x, y, lt) => [0, 1, 2].map(i => { const p = (lt * .8 + i / 3) % 1; return `<text x="${x + Math.sin(p * 6 + i) * 20 + i * 22}" y="${y - p * 90}" font-family="Pop" font-weight="800" font-size="34" fill="#ffd166" opacity="${1 - p}">♪</text>`; }).join('');
const stageBg = () => `<rect x="-200" y="-200" width="976" height="1424" fill="#3a1d5e"/>${R(9).map(i => `<rect x="${-200 + i * 120}" y="-200" width="60" height="900" fill="#4b2a7b" opacity=".6"/>`).join('')}<rect x="-200" y="800" width="976" height="500" fill="#7a4f2a"/><rect x="-200" y="790" width="976" height="14" fill="#c08a5c"/>`;
const mk = (o) => (t, e) => person(Object.assign({ y: 930, s: 1.05, t, look: 1 }, o, e));
const kuta = mk({ x: 150, seed: 1, hairStyle: 'short', hair: '#1b1b1b', skin: '#f1c7a1', shirt: '#f5f5f5', tie: '#2453b8', glasses: true, pants: '#2b2d42' });
const nin = mk({ x: 440, seed: 2, hairStyle: 'short', hair: '#4a2c1d', skin: '#e0ac85', shirt: '#d62839', pants: '#222', look: -1 });
const phil = mk({ x: 440, seed: 3, hairStyle: 'short', hair: '#c9a227', skin: '#f1c7a1', shirt: '#2e86ab', pants: '#222', look: -1 });
const ohga = mk({ x: 170, seed: 5, hairStyle: 'bald', skin: '#e3b48a', shirt: '#34495e', tie: '#c8243a', pants: '#1f2933' });
const sega = mk({ x: 170, seed: 6, hairStyle: 'short', hair: '#222', skin: '#e0ac85', shirt: '#1f4fd8', pants: '#222' });
const sony = mk({ x: 440, seed: 7, hairStyle: 'short', hair: '#2d2d3a', skin: '#f1c7a1', shirt: '#264653', tie: '#c8243a', pants: '#1f2933', look: -1 });
const kid = mk({ x: 120, seed: 8, hairStyle: 'short', hair: '#6b3e26', skin: '#f1c7a1', shirt: '#ffd166', pants: '#264653', s: 1.0 });
const drift = (lt, s0 = 1, s1 = 1.05, c0 = 540, c1 = 560) => ({ s: tw(lt, 0, 10, s0, s1, E.inOut), cx: 288, cy: tw(lt, 0, 10, c0, c1, E.inOut) });
const tick = t => t;

const SC = [], SFX = [], fx = (t, k) => SFX.push([+t.toFixed(3), k]);
const sc = (cam, draw) => SC.push({ cam, draw });

// 0. Gancho
{ const a = at(0, 'traicion'), b = at(0, 'ingeniero'), c = at(0, 'espalda'), d = at(0, 'playstation');
  sc(lt => drift(lt), (lt, t) => { let s = bgRoom();
    s += tv(288, 760, 1.2, fade(t, d, .5)) + consolePS(288, 800, pop(t, d + .1) * .8) + pill(288, 840, 'PLAYSTATION', PILL.blue, pop(t, d));
    s += kuta(t, { x: tw(t, b - .2, .5, -120, 120, E.out), expr: t >= c ? 'worried' : 'neutral' }) + nin(t, { x: 460, expr: 'smile' });
    s += pill(460, 430, 'NINTENDO', PILL.red, pop(t, c - .3));
    s += t >= a ? stamp(288, 620, lerp(1.8, 1, E.out(clamp((t - a) / .18))), 'TRAICIÓN') : '';
    s += pill(120, 410, 'INGENIERO', PILL.purple, pop(t, b + .3));
    return s; });
  fx(a, 'thud'); fx(b, 'pop'); fx(c, 'error'); fx(d, 'shimmer'); }

// 1. Kutaragi y el chip de sonido
{ const k = at(1, 'kutaragi'), o = at(1, 'ochenta'), c = at(1, 'chip'), n = at(1, 'nadie'), pn = at(1, 'pena');
  sc(lt => drift(lt, 1, 1.06, 560, 580), (lt, t) => { let s = bgOffice();
    s += kuta(t, { x: 210, armR: 20, armL: 20, expr: t >= n ? 'worried' : 'neutral' }) + desk();
    s += pill(210, 420, 'KEN KUTARAGI', PILL.red, pop(t, k));
    s += calendar(460, 450, pop(t, o) * .8, 'AÑOS', '80');
    s += chipBig(400, 640, pop(t, c) * .9, .6) + (t >= c ? notes(400, 600, t - c) : '') + pill(400, 720, 'CHIP DE SONIDO', PILL.purple, pop(t, c + .2));
    s += bubble(170, 500, '¿VIDEOJUEGOS? NO', pop(t, n), 'br');
    return s; });
  fx(k, 'pop'); fx(o, 'pop'); fx(c, 'shimmer'); fx(n, 'error'); }

// 2. Cartucho vs disco
{ const q = at(2, 'quedo'), l = at(2, 'lector'), d = at(2, 'disco'), m = at(2, 'muchisimo'), cs = at(2, 'costaba');
  sc(lt => drift(lt, 1, 1.04, 560, 570), (lt, t) => { let s = bgRed();
    if (t < d - .2) { s += snes(288, 760, 1.4 * pop(t, P[2] + .1), { drive: t >= l }) + cartridge(288, tw(t, P[2] + .3, .5, 450, 540, E.out), pop(t, q) * 1.2); if (t >= l) s += disc(288, 520, pop(t, l + .2) * .8, t * 60) + pill(288, 880, 'LECTOR DE DISCOS', PILL.purple, pop(t, l)); }
    else { const a = fade(t, d, .25);
      s += cartridge(150, 520, pop(t, d) * 1.2) + disc(426, 520, pop(t, d + .1) * 1.15, t * 40);
      s += pill(150, 620, 'CARTUCHO', PILL.red, a) + pill(426, 620, 'DISCO', PILL.green, a);
      const bw = tw(t, m, .7, 0, 1, E.out); s += `<rect x="70" y="670" width="160" height="22" rx="11" fill="#fff" opacity=".25"/><rect x="70" y="670" width="${160 * .2 * bw}" height="22" rx="11" fill="#e63946"/><rect x="346" y="670" width="160" height="22" rx="11" fill="#fff" opacity=".25"/><rect x="346" y="670" width="${160 * bw}" height="22" rx="11" fill="#3ddc84"/>`;
      s += pill(288, 740, 'MÁS ESPACIO', PILL.purple, pop(t, m));
      s += priceTag(150, 830, pop(t, cs), '$$$', '#c8243a') + priceTag(426, 830, pop(t, cs + .3), '$', '#1f7a47'); }
    return s; });
  fx(l, 'whoosh'); fx(d, 'pop'); fx(m, 'pop'); fx(cs, 'coin'); fx(cs + .3, 'coin'); }

// 3. El trato Sony–Nintendo
{ const c = at(3, 'cerraron'), tr = at(3, 'trato'), ll = at(3, 'llamo'), j = at(3, 'junio'), v = at(3, 'vegas');
  sc(lt => drift(lt, 1, 1.05, 560, 570), (lt, t) => { let s = bgRed();
    s += kuta(t, { x: 110, expr: t >= tr ? 'happy' : 'neutral' }) + nin(t, { x: 466, expr: t >= tr ? 'happy' : 'neutral' });
    s += pill(110, 440, 'SONY', PILL.blue, pop(t, P[3] + .2)) + pill(466, 440, 'NINTENDO', PILL.red, pop(t, P[3] + .4));
    s += certDoc(288, 640, .8 * pop(t, c), tw(t, c, .7, 0, 1)) + (t >= tr ? stamp(330, 700, lerp(1.8, 1, E.out(clamp((t - tr) / .18))), 'TRATO', '#1f7a47') : '');
    s += pill(288, 830, 'PLAY STATION', PILL.purple, pop(t, ll));
    s += calendar(288, 360, pop(t, j) * .75, 'JUNIO', '1991') + pill(288, 905, 'LAS VEGAS', PILL.green, pop(t, v));
    return s; });
  fx(c, 'pop'); fx(tr, 'thud'); fx(ll, 'pop'); fx(j, 'pop'); fx(v, 'pop'); }

// 4. La traición
{ const p = at(4, 'philips'), tr = at(4, 'traicion'), f = at(4, 'furiosos');
  sc(lt => drift(lt, 1, 1.05, 560, 570), (lt, t) => { let s = bgRed();
    s += nin(t, { x: 120, look: 1, expr: 'smile', armR: t >= p ? 60 : 10 }) + phil(t, { x: 300, look: -1, expr: 'smile', armR: t >= p ? -40 : 10 }) + kuta(t, { x: 480, look: -1, expr: t >= tr ? 'worried' : 'surprised' });
    s += pill(120, 440, 'NINTENDO', PILL.red, pop(t, P[4] + .3)) + pill(300, 440, 'PHILIPS', PILL.blue, pop(t, p)) + pill(480, 440, 'SONY', PILL.purple, pop(t, P[4] + .5));
    s += t >= tr ? stamp(288, 640, lerp(1.8, 1, E.out(clamp((t - tr) / .18))), 'TRAICIÓN') : '';
    s += t >= f ? sparkles(480, 520, t - f, 1.2, '#ff5a5a') : '';
    return s; });
  fx(p, 'pop'); fx(tr, 'thud'); fx(tr + .1, 'error'); fx(f, 'zap'); }

// 5. Ohga apoya a Kutaragi
{ const o = at(5, 'ohga'), a = at(5, 'adelante'), pr = at(5, 'propia');
  sc(lt => drift(lt, 1, 1.05, 560, 570), (lt, t) => { let s = bgOffice();
    s += ohga(t, { x: 170, armR: t >= a ? 60 : 20, expr: t >= a ? 'smile' : 'neutral' }) + kuta(t, { x: 400, look: -1, expr: t >= a ? 'happy' : 'worried' }) + desk();
    s += pill(170, 440, 'NORIO OHGA', PILL.red, pop(t, o)) + pill(400, 440, 'KUTARAGI', PILL.blue, pop(t, o + .3));
    s += bubble(230, 400, '¡SIGAN ADELANTE!', pop(t, a), 'bl');
    s += desk() + consolePS(288, 800, pop(t, pr) * 1.3) + pill(288, 860, 'SU PROPIA CONSOLA', PILL.purple, pop(t, pr + .1));
    return s; });
  fx(o, 'pop'); fx(a, 'pop'); fx(pr, 'shimmer'); }

// 6. Sony Computer Entertainment
{ const e = at(6, 'entertainment'), n = at(6, 'noventa'), d = at(6, 'dejar'), di = at(6, 'discos'), t3 = at(6, 'tres', 2);
  sc(lt => drift(lt, 1, 1.05, 560, 570), (lt, t) => { let s = bgRed();
    s += company(288, 960, pop(t, P[6] + .1) * 1.5, '#2453b8') + pill(288, 990, 'SONY COMPUTER ENTERTAINMENT', PILL.blue, pop(t, e));
    s += calendar(450, 420, pop(t, n) * .7, 'AÑO', '1993');
    s += cartridge(130, 560, pop(t, d) * 1.1) + (t >= d + .8 ? x_(130, 560, pop(t, d + .8, .25) * 1.2) : '');
    s += disc(288, 560, pop(t, di) * 1.0, t * 50) + cube(450, 600, pop(t, t3) * 1.1, t * 40);
    s += pill(450, 690, '3D', PILL.green, pop(t, t3));
    return s; });
  fx(e, 'pop'); fx(n, 'pop'); fx(d, 'whoosh'); fx(d + .8, 'thud'); fx(di, 'pop'); fx(t3, 'shimmer'); }

// 7. La competencia
{ const ni = at(7, 'nintendo'), m = at(7, 'mercado'), d = at(7, 'desconocida'), c = at(7, 'convencer'), h = at(7, 'herramientas'), b = at(7, 'baratas');
  sc(lt => drift(lt, 1, 1.05, 560, 570), (lt, t) => { let s = bgStreet();
    s += company(110, 760, pop(t, ni) * 1.2, '#d62839') + company(466, 760, pop(t, ni + .4) * 1.2, '#1f4fd8');
    s += pill(110, 800, 'NINTENDO', PILL.red, pop(t, ni)) + pill(466, 800, 'SEGA', PILL.blue, pop(t, ni + .4));
    s += consolePS(288, 760, pop(t, d - .6) * .9) + `<text x="288" y="600" text-anchor="middle" font-family="Pop" font-weight="800" font-size="90" fill="#fff" opacity="${fade(t, d, .3)}">?</text>`;
    R(3).forEach(i => { const k = clamp((t - c - i * .3) / .9); s += poster(lerp(130 + i * 160, 288, E.inOut(k)), lerp(470, 640, E.inOut(k)), pop(t, c + i * .3) * .38 * (1 - .5 * k), '', '', ['#e4572e', '#29a19c', '#a23b72'][i]); });
    s += pill(288, 880, 'HERRAMIENTAS FÁCILES', PILL.purple, pop(t, h)) + pill(288, 930, 'LICENCIAS BARATAS', PILL.green, pop(t, b));
    return s; });
  fx(ni, 'pop'); fx(d, 'pop'); fx(c, 'whoosh'); fx(h, 'pop'); fx(b, 'coin'); }

// 8. Lanzamiento en Japón
{ const di = at(8, 'diciembre'), v = at(8, 'venta'), j = at(8, 'japon'), a = at(8, 'agoto');
  sc(lt => drift(lt, 1, 1.05, 560, 570), (lt, t) => { let s = bgStreet();
    s += storeIcon(330, 700, pop(t, P[8] + .2) * 3) + calendar(460, 420, pop(t, di) * .8, 'DIC', '3');
    s += consolePS(330, 520, pop(t, v) * .9);
    R(3).forEach(i => { s += person({ x: 70 + i * 80, y: 960 - i * 8, s: .75, t, seed: 10 + i, hairStyle: ['short', 'bun', 'beanie'][i], hair: '#3a2a20', shirt: ['#e76f51', '#2a9d8f', '#8338ec'][i], pants: '#264653', expr: t >= a ? 'worried' : 'happy', look: 1 }); });
    s += pill(330, 850, 'JAPÓN · 1994', PILL.red, pop(t, j));
    s += t >= a ? stamp(300, 650, lerp(1.8, 1, E.out(clamp((t - a) / .18))), 'AGOTADO') : '';
    return s; });
  fx(di, 'pop'); fx(v, 'shimmer'); fx(j, 'pop'); fx(a, 'thud'); }

// 9. E3: 299 dólares
{ const c = at(9, 'costaba'), s_ = at(9, 'subio'), d = at(9, 'doscientos'), b = at(9, 'bajo'), e = at(9, 'estallo');
  sc(lt => drift(lt, 1, 1.05, 560, 570), (lt, t) => { let s = stageBg();
    s += `<rect x="90" y="700" width="150" height="230" rx="8" fill="#2b2d36"/>` + sega(t, { x: 165, expr: t >= d ? 'worried' : 'smile', armR: 20 });
    s += pill(165, 440, 'SEGA SATURN', PILL.blue, pop(t, P[9] + .3)) + priceTag(300, 520, pop(t, c), '$399', '#c8243a');
    const x = t < b ? tw(t, s_, .8, 700, 420, E.out) : tw(t, b, .7, 420, 700, E.inOut);
    s += sony(t, { x, expr: t >= e ? 'happy' : 'smile', armR: t >= d && t < b ? 125 : 20 });
    s += pill(Math.min(x, 430), 440, 'SONY', PILL.purple, pop(t, s_)) + priceTag(440, 560, pop(t, d), '$299', '#1f7a47');
    if (t >= e) R(3).forEach(i => { s += person({ x: 90 + i * 190, y: 1010, s: .7, t, seed: 20 + i, hairStyle: 'short', hair: '#2a1b14', shirt: ['#e76f51', '#2a9d8f', '#ffd166'][i], pants: '#264653', expr: 'happy', armL: 130, armR: 130, look: 1 }); }) , s += sparkles(288, 700, t - e, 2);
    return s; });
  fx(c, 'coin'); fx(s_, 'whoosh'); fx(d, 'pop'); fx(b, 'whoosh'); fx(e, 'shimmer'); fx(e, 'coin'); }

// 10. Los juegos
{ const g = ['tekken', 'crash', 'resident', 'metal'].map((w, i) => at(10, w)), eu = at(10, 'europa');
  const G4 = [['TEKKEN', '', '#b5179e'], ['CRASH', 'BANDICOOT', '#f77f00'], ['RESIDENT', 'EVIL', '#4d4d4d'], ['METAL GEAR', 'SOLID', '#2a9d8f']];
  sc(lt => drift(lt, 1, 1.05, 560, 570), (lt, t) => { let s = bgRed();
    if (t < g[0]) s += consolePS(288, 800, pop(t, P[10] + .2) * 1.5) + pill(288, 860, 'LLEGA A AMÉRICA Y EUROPA', PILL.blue, pop(t, P[10] + .4) * (1 - fade(t, g[0] - .2, .15)));
    G4.forEach((q, i) => { s += poster(170 + (i % 2) * 236, 470 + Math.floor(i / 2) * 270, pop(t, g[i]) * 1.0, q[0], q[1], q[2]); });
    s += pill(288, 610, 'AMÉRICA Y EUROPA', PILL.purple, pop(t, eu)); s += pill(288, 900, 'UNA GENERACIÓN', PILL.gold, pop(t, at(10, 'generacion')));
    return s; });
  g.forEach(t => fx(t, 'pop')); fx(eu, 'whoosh'); }

// 11. Final Fantasy VII
{ const f = at(11, 'siete'), en = at(11, 'enorme'), d = at(11, 'dejo'), p = at(11, 'paso'), di = at(11, 'discos');
  sc(lt => drift(lt, 1, 1.05, 560, 570), (lt, t) => { let s = bgRed();
    s += company(110, 900, pop(t, P[11] + .2) * 1.2, '#d62839') + pill(110, 940, 'NINTENDO', PILL.red, pop(t, P[11] + .2));
    s += company(466, 900, pop(t, P[11] + .4) * 1.2, '#2453b8') + pill(466, 940, 'PLAYSTATION', PILL.blue, pop(t, P[11] + .4));
    s += poster(288, 520, pop(t, f) * 1.15, 'FINAL FANTASY', 'VII', '#3a0ca3');
    const k = E.inOut(clamp((t - d) / Math.max(.6, p - d + .4)));
    s += pill(lerp(110, 466, k), lerp(760, 760, k) - Math.sin(Math.PI * k) * 60, 'SQUARE', PILL.green, pop(t, d - .3));
    s += disc(288, 760, pop(t, di) * .9, t * 50) + pill(288, 840, 'ESPACIO SUFICIENTE', PILL.purple, pop(t, at(11, 'suficiente')));
    return s; });
  fx(f, 'shimmer'); fx(d, 'whoosh'); fx(p, 'pop'); fx(di, 'pop'); }

// 12. Ventas
{ const c = at(12, 'cien'), d = at(12, 'dos', 2), ci = at(12, 'ciento'), h = at(12, 'historia');
  sc(lt => drift(lt, 1, 1.04, 560, 570), (lt, t) => { let s = bgRed();
    const b1 = tw(t, c, 1.1, 0, 1, E.out), b2 = tw(t, ci - .3, 1.2, 0, 1, E.out);
    s += `<rect x="80" y="${880 - 220 * b1}" width="170" height="${220 * b1}" rx="10" fill="#3d7bf7" stroke="#fff" stroke-width="4"/><rect x="326" y="${880 - 330 * b2}" width="170" height="${330 * b2}" rx="10" fill="#7a4fbf" stroke="#fff" stroke-width="4"/>`;
    s += pill(165, 925, 'PLAYSTATION', PILL.blue, 1) + pill(411, 925, 'PLAYSTATION 2', PILL.purple, pop(t, d));
    s += pill(165, 880 - 220 * b1 - 30, '+100 MILLONES', PILL.green, pop(t, c + .8)) + pill(411, 880 - 330 * b2 - 30, '+150 MILLONES', PILL.green, pop(t, ci + 1.0));
    s += pill(288, 420, 'LA MÁS VENDIDA', PILL.gold, pop(t, h)) + (t >= h ? sparkles(288, 440, t - h, 1.6) : '');
    return s; });
  fx(c, 'coin'); fx(d, 'pop'); fx(ci, 'coin'); fx(h, 'shimmer'); }

// 13. Cierre
{ const e = at(13, 'enciendas'), pu = at(13, 'puerta'), ce = at(13, 'cerro'), su = at(13, 'suya');
  sc(lt => ({ s: tw(lt, 0, 12, 1.08, 1.0, E.inOut), cx: 288, cy: 580 }), (lt, t) => { let s = bgRoom();
    s += table(420, 760, 230) + tv(420, 690, 1.0, fade(t, e, .5)) + consolePS(420, 770, pop(t, P[13] + .1) * .8, { led: t >= e ? '#3ddc84' : '#e63946' });
    s += kid(t, { x: 130, expr: t >= e ? 'happy' : 'neutral', armR: 100, hold: pad(24, -40, .8) });
    s += t >= pu ? pill(288, 330, 'UNA PUERTA SE CERRÓ', PILL.red, pop(t, pu)) : '';
    s += t >= su ? pill(288, 390, 'SONY CONSTRUYÓ LA SUYA', PILL.green, pop(t, su)) + sparkles(420, 640, t - su, 1.5) : '';
    return s; });
  fx(e, 'shimmer'); fx(e, 'beep'); fx(pu, 'pop'); fx(ce, 'thud'); fx(su, 'pop'); fx(su, 'shimmer'); }

SC.forEach((s, i) => { s.t0 = P[i]; s.t1 = i + 1 < P.length ? P[i + 1] : 999; });
P.slice(1).forEach(p => fx(p - .2, 'whoosh'));

const EMPH = new Set([[0, 'traicion'], [0, 'playstation'], [1, 'sonido'], [1, 'secreto'], [2, 'disco'], [2, 'muchisimo'], [3, 'trato'], [4, 'traicion'], [4, 'furiosos'], [5, 'adelante'], [6, 'discos'], [6, 'dimensiones'], [7, 'brutal'], [7, 'baratas'], [8, 'agoto'], [9, 'doscientos'], [9, 'estallo'], [10, 'generacion'], [11, 'siete'], [11, 'discos'], [12, 'cien'], [12, 'historia'], [13, 'puerta'], [13, 'suya']].map(([p, w]) => wi(p, w)));
window.TIMELINE = { words: WORDS, emph: EMPH, scenes: SC, sfx: SFX, end: END };
