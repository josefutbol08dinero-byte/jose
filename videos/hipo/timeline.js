// ¿Por qué te da hipo? (words.js + ../motor2d/common.js + timeline.js)
const spike = (t, t0, per = 1.3, w = .3) => t < t0 ? 0 : Math.max(0, 1 - ((t - t0) % per) / w);
const torso = (x, y, s, o = {}) => { const d = o.dia || 0, ctrl = lerp(-30, 70, d), lc = -35 + 14 * d, lr = 80 + 12 * d;
  const nerve = (p, c, a) => a > 0 ? `<path d="${p}" stroke="${c}" stroke-width="7" fill="none" stroke-linecap="round" stroke-dasharray="14 10" stroke-dashoffset="${-(o.lt || 0) * 40}" opacity="${a}"/>` : '';
  return G(x, y, s, `<rect x="-28" y="-250" width="56" height="90" rx="20" fill="#e9b88f"/>
  <path d="M-150,-170 Q-172,-60 -132,170 Q0,215 132,170 Q172,-60 150,-170 Q60,-198 0,-196 Q-60,-198 -150,-170Z" fill="#f1c7a1" stroke="#c99a6b" stroke-width="4"/>
  <rect x="-9" y="-240" width="18" height="130" rx="8" fill="#9ad0ff"/><path d="M0,-115 Q-30,-100 -50,-80 M0,-115 Q30,-100 50,-80" stroke="#9ad0ff" stroke-width="10" fill="none" stroke-linecap="round"/>
  <ellipse cx="-66" cy="${lc}" rx="52" ry="${lr}" fill="#f4a6b8" stroke="#d97a92" stroke-width="3"/><ellipse cx="66" cy="${lc}" rx="52" ry="${lr}" fill="#f4a6b8" stroke="#d97a92" stroke-width="3"/>
  <ellipse cx="45" cy="125" rx="62" ry="44" fill="#ffb86b" stroke="#d9873a" stroke-width="3" opacity="${o.hideStomach ? 0 : 1}"/>
  <path d="M-138,70 Q0,${ctrl} 138,70" stroke="${o.dglow ? '#ff4d4d' : '#c0392b'}" stroke-width="${o.dglow ? 20 : 14}" fill="none" stroke-linecap="round"/>
  ${nerve('M-18,-225 C-60,-150 -110,-60 -100,66', '#ffd166', o.phr || 0)}${nerve('M18,-225 C80,-120 110,40 70,100', '#7fd0ff', o.vag || 0)}
  ${o.zap ? `<text x="-110" y="40" font-size="46" opacity="${o.zap}">⚡</text><text x="62" y="60" font-size="46" opacity="${o.zap}">⚡</text>` : ''}`); };
const glottis = (x, y, s, closed = 0, lt = 0) => { const gap = 38 * (1 - closed); return G(x, y, s, `<rect x="-90" y="-130" width="180" height="260" rx="30" fill="#f4a6b8" stroke="#d97a92" stroke-width="4"/><rect x="-50" y="-130" width="100" height="260" fill="#bfe6ff"/>
  <polygon points="-50,-20 ${-gap / 2},4 -50,34" fill="#d9667f" stroke="#a8405a" stroke-width="3"/><polygon points="50,-20 ${gap / 2},4 50,34" fill="#d9667f" stroke="#a8405a" stroke-width="3"/>
  ${closed < .5 ? R(3).map(i => `<path d="M${-24 + i * 24},${-100 + ((lt * 90 + i * 40) % 100)} v26 m-8,-8 l8,8 l8,-8" stroke="#2453b8" stroke-width="5" fill="none"/>`).join('') : ''}`); };
const brain = (x, y, s, glow = 0) => G(x, y, s, `<rect x="-14" y="30" width="28" height="90" rx="12" fill="${glow ? '#ff6b81' : '#e58aa0'}" stroke="#b85a73" stroke-width="3"/>${glow ? `<rect x="-24" y="26" width="48" height="104" rx="18" fill="none" stroke="#ffd166" stroke-width="5" opacity="${.5 + .5 * Math.sin(glow * 20)}"/>` : ''}
  <path d="M-110,0 Q-120,-70 -50,-80 Q0,-110 50,-80 Q120,-70 110,0 Q110,50 40,50 Q0,66 -40,50 Q-110,50 -110,0Z" fill="#f4a6b8" stroke="#d97a92" stroke-width="4"/><path d="M-70,-20 Q-40,-50 -10,-20 M10,-30 Q40,-60 70,-20 M-60,20 Q-30,0 0,20 M20,15 Q50,-5 80,20" stroke="#d97a92" stroke-width="4" fill="none"/>`);
const cup = (x, y, s, lt = 0) => G(x, y, s, `<path d="M-40,-70 L40,-70 L30,50 L-30,50Z" fill="#c8243a" stroke="#fff" stroke-width="4"/><rect x="-44" y="-80" width="88" height="14" rx="5" fill="#fff"/>${R(5).map(i => `<circle cx="${-18 + i * 9}" cy="${-130 - ((lt * 60 + i * 23) % 60)}" r="${4 + i % 2 * 3}" fill="#bfe6ff" opacity=".8"/>`).join('')}`);
const glass = (x, y, s, fill = '#ffb02e') => G(x, y, s, `<path d="M-38,-70 L38,-70 L28,50 L-28,50Z" fill="${fill}" fill-opacity=".85" stroke="#fff" stroke-width="4"/><rect x="-38" y="-70" width="76" height="10" fill="#fff" opacity=".5"/>`);
const thermo = (x, y, s, hot = 1) => G(x, y, s, `<rect x="-14" y="-90" width="28" height="140" rx="14" fill="#fff"/><circle cy="58" r="26" fill="#fff"/><rect x="-7" y="${-50 + 60 * (1 - hot)}" width="14" height="${100 - 60 * (1 - hot)}" fill="#e63946"/><circle cy="58" r="17" fill="#e63946"/>`);
const spoon = (x, y, s) => G(x, y, s, `<rect x="-6" y="-10" width="12" height="100" rx="6" fill="#d9dbe3" transform="rotate(-20)"/><ellipse cx="-22" cy="-30" rx="34" ry="24" fill="#d9dbe3" stroke="#8a8d99" stroke-width="3" transform="rotate(-20)"/><ellipse cx="-22" cy="-38" rx="26" ry="12" fill="#fff" transform="rotate(-20)"/>`);
const fetus = (x, y, s, b = 0) => G(x, y, s, `<ellipse cx="0" cy="0" rx="190" ry="170" fill="#f7c6a8" stroke="#d9987a" stroke-width="5"/><ellipse cx="0" cy="0" rx="150" ry="130" fill="#e8967f" opacity=".55"/><g transform="translate(0,${-6 * b}) scale(${1 + .06 * b})"><circle cx="-40" cy="-30" r="40" fill="#ffd9bd" stroke="#d9987a" stroke-width="3"/><path d="M-10,-10 Q60,-30 70,30 Q60,80 0,70 Q-40,60 -30,20Z" fill="#ffd9bd" stroke="#d9987a" stroke-width="3"/><circle cx="-52" cy="-34" r="4" fill="#333"/><circle cx="-30" cy="-34" r="4" fill="#333"/></g>`);
const frog = (x, y, s, b = 0) => G(x, y, s, `<ellipse cx="0" cy="30" rx="80" ry="${50 + 4 * b}" fill="#4cc15d" stroke="#2b8a3e" stroke-width="4"/><ellipse cx="-42" cy="-14" rx="22" ry="22" fill="#4cc15d" stroke="#2b8a3e" stroke-width="4"/><ellipse cx="42" cy="-14" rx="22" ry="22" fill="#4cc15d" stroke="#2b8a3e" stroke-width="4"/><circle cx="-42" cy="-16" r="11" fill="#fff"/><circle cx="42" cy="-16" r="11" fill="#fff"/><circle cx="-40" cy="-16" r="6" fill="#222"/><circle cx="44" cy="-16" r="6" fill="#222"/><path d="M-30,32 Q0,52 30,32" stroke="#2b8a3e" stroke-width="4" fill="none"/><ellipse cx="-86" cy="70" rx="30" ry="14" fill="#4cc15d" stroke="#2b8a3e" stroke-width="4"/><ellipse cx="86" cy="70" rx="30" ry="14" fill="#4cc15d" stroke="#2b8a3e" stroke-width="4"/>`);
const water = lt => `<rect x="-200" y="-200" width="976" height="1424" fill="#1d6f8f"/>${R(14).map(i => `<path d="M${-100 + i * 80},${520 + (i % 4) * 140} q20,-14 40,0 t40,0" stroke="#7fd0ff" stroke-width="4" fill="none" opacity=".5" transform="translate(${Math.sin(lt + i) * 6},0)"/>`).join('')}<ellipse cx="288" cy="800" rx="170" ry="40" fill="#2f9e5a"/>`;
const doctor = mk({ x: 150, seed: 11, hairStyle: 'short', hair: '#222', skin: '#e0ac85', shirt: '#ffffff', pants: '#2b2d42', glasses: true, s: .9 });
const osb = mk({ x: 150, seed: 12, hairStyle: 'bald', skin: '#e3b48a', shirt: '#8d99ae', pants: '#2b2d42', glasses: true });

// 0. Gancho
{ const h = at(0, 'hic'), p = at(0, 'por'), c = at(0, 'controlarlo');
  sc(lt => drift(lt, 1, 1.05, 560, 570), (lt, t) => { const sp = spike(t, h, 1.4, .4); let x = bgRoom();
    x += kid(t, { x: 288, y: 930 - 30 * sp, expr: sp > 0 ? 'surprised' : 'neutral', s: 1.2 });
    x += bubble(430, 470, '¡HIC!', sp > 0 ? 1 : 0, 'bl') + pill(288, 420, '¿POR QUÉ?', PILL.purple, pop(t, p)) + pill(288, 1000, 'NO LO CONTROLAS', PILL.red, pop(t, c));
    return x; });
  R(8).forEach(k => fx(h + k * 1.4, 'pop')); fx(p, 'pop'); fx(c, 'error'); }

// 1. El diafragma
{ const d = at(1, 'diafragma'), b = at(1, 'baja'), s = at(1, 'sube');
  sc(lt => drift(lt, 1, 1.04, 640, 650), (lt, t) => { const ph = .5 - .5 * Math.cos(t * 2 * Math.PI / 3.2); let x = bgOffice() ;
    x += torso(288, 650, 1.25, { dia: ph, lt, hideStomach: false });
    x += pill(288, 990, 'DIAFRAGMA', PILL.red, pop(t, d) * (1 - fade(t, b - .1, .1))) + pill(288, 990, 'BAJA: ENTRA AIRE', PILL.green, pop(t, b) * (1 - fade(t, s - .1, .1))) + pill(288, 990, 'SUBE: SALE AIRE', PILL.blue, pop(t, s));
    return x; });
  fx(d, 'pop'); fx(b, 'whoosh'); fx(s, 'whoosh'); }

// 2. El espasmo
{ const e = at(2, 'espasmo'), i = at(2, 'instante'), g = at(2, 'golpe');
  sc(lt => drift(lt, 1, 1.04, 640, 650), (lt, t) => { const sp = spike(t, g, 1.5, .35); let x = bgOffice();
    x += torso(288 + Math.sin(t * 90) * 4 * sp, 650, 1.25, { dia: Math.max(.1, sp), dglow: sp > 0, lt });
    x += pill(288, 990, 'ESPASMO', PILL.red, pop(t, e)) + pill(288, 440, 'EL AIRE ENTRA DE GOLPE', PILL.gold, pop(t, i));
    return x; });
  R(7).forEach(k => fx(g + k * 1.5, 'thud')); fx(e, 'pop'); fx(i, 'whoosh'); }

// 3. Las cuerdas vocales
{ const c = at(3, 'cierran'), v = at(3, 'vocales'), bl = at(3, 'bloquean'), h = at(3, 'hic');
  sc(lt => ({ s: 1, cx: 288, cy: 600 }), (lt, t) => { const cl = E.inOut(clamp((t - c) / .25)); let x = bgRoom();
    x += glottis(288, 640, 2.0, cl, t) + pill(288, 930, 'CUERDAS VOCALES', PILL.purple, pop(t, v)) + pill(288, 990, 'AIRE BLOQUEADO', PILL.red, pop(t, bl));
    x += bubble(430, 440, '¡HIC!', pop(t, h), 'bl');
    return x; });
  fx(c, 'thud'); fx(v, 'pop'); fx(bl, 'error'); fx(h, 'pop'); }

// 4. Los nervios
{ const co = at(4, 'cortocircuito'), f = at(4, 'frenico'), v = at(4, 'vago'), ir = at(4, 'irritan'), eq = at(4, 'equivocadas');
  sc(lt => drift(lt, 1, 1.04, 650, 660), (lt, t) => { let x = bgOffice();
    x += torso(288, 680, 1.15, { phr: fade(t, f, .3), vag: fade(t, v, .3), zap: t >= ir ? .5 + .5 * Math.sin(t * 25) : 0, lt, dia: .3 });
    x += pill(110, 520, 'NERVIO FRÉNICO', PILL.gold, pop(t, f)) + pill(470, 520, 'NERVIO VAGO', PILL.blue, pop(t, v)) + pill(288, 430, '¡CORTOCIRCUITO!', PILL.red, pop(t, co)) + pill(288, 985, 'ÓRDENES EQUIVOCADAS', PILL.red, pop(t, eq));
    return x; });
  fx(co, 'zap'); fx(f, 'pop'); fx(v, 'pop'); fx(ir, 'zap'); fx(eq, 'error'); }

// 5. El tronco encefálico
{ const pi = at(5, 'piensa'), t_ = at(5, 'tronco'), a = at(5, 'automaticas'), q = at(5, 'querer');
  sc(lt => drift(lt, 1, 1.05, 620, 630), (lt, t) => { let x = bgRoom();
    x += brain(288, 600, 2.2, t >= t_ ? t - t_ : 0) + pill(288, 440, 'NO PIENSA', PILL.purple, pop(t, pi)) + pill(288, 880, 'TRONCO ENCEFÁLICO', PILL.red, pop(t, t_)) + pill(288, 935, 'FUNCIONES AUTOMÁTICAS', PILL.blue, pop(t, a)) + pill(288, 990, 'NO LO CONTROLAS', PILL.red, pop(t, q));
    return x; });
  fx(pi, 'pop'); fx(t_, 'shimmer'); fx(a, 'pop'); fx(q, 'error'); }

// 6. Causas
{ const r = at(6, 'rapido'), g = at(6, 'gas'), al = at(6, 'alcohol'), te = at(6, 'temperatura'), e = at(6, 'estomago');
  sc(lt => drift(lt, 1, 1.04, 600, 610), (lt, t) => { let x = bgRed();
    x += stopwatch(150, 540, pop(t, r) * 1.1, t * 3) + pill(150, 640, 'COMER RÁPIDO', PILL.purple, pop(t, r)) + cup(426, 560, pop(t, g) * 1.1, t) + pill(426, 640, 'BEBIDAS CON GAS', PILL.blue, pop(t, g));
    x += glass(150, 800, pop(t, al) * 1.1) + pill(150, 890, 'ALCOHOL', PILL.gold, pop(t, al)) + thermo(426, 790, pop(t, te) * 1.0, .5 + .5 * Math.sin(t * 3)) + pill(426, 890, 'CAMBIO DE TEMPERATURA', PILL.green, pop(t, te));
    x += pill(288, 990, 'ESTIRA EL ESTÓMAGO', PILL.red, pop(t, e));
    return x; });
  fx(r, 'pop'); fx(g, 'pop'); fx(al, 'pop'); fx(te, 'pop'); fx(e, 'pop'); }

// 7. Emoción, risa, aire
{ const em = at(7, 'emocion'), ri = at(7, 'risa'), ai = at(7, 'aire'), mi = at(7, 'minutos');
  sc(lt => drift(lt, 1, 1.05, 580, 590), (lt, t) => { let x = bgRoom();
    x += kid(t, { x: 190, y: 930 - 10 * Math.abs(Math.sin(t * 6)) * (t >= ri ? 1 : 0), expr: t >= ri ? 'happy' : 'surprised' }) + pill(190, 440, 'EMOCIÓN', PILL.purple, pop(t, em)) + bubble(330, 480, '¡JA JA JA!', pop(t, ri), 'bl') + pill(190, 990, 'TRAGAR AIRE', PILL.blue, pop(t, ai));
    x += stopwatch(440, 640, pop(t, mi) * 1.2, t * 2) + pill(440, 730, 'UNOS MINUTOS', PILL.green, pop(t, mi));
    return x; });
  fx(em, 'pop'); fx(ri, 'pop'); fx(ai, 'pop'); fx(mi, 'pop'); }

// 8. Charles Osborne
{ const o = at(8, 'osborne'), s = at(8, 'sesenta'), v = at(8, 'veintidos'), n = at(8, 'noventa');
  sc(lt => drift(lt, 1, 1.04, 580, 590), (lt, t) => { const sp = spike(t, o, 1.3, .35); let x = bgOffice();
    x += osb(t, { y: 930 - 12 * sp, expr: 'worried' }) + pill(150, 440, 'CHARLES OSBORNE', PILL.red, pop(t, o)) + bubble(260, 490, '¡HIC!', sp > 0 ? 1 : 0, 'bl');
    x += calendar(420, 500, pop(t, v) * .8, 'AÑO', '1922') + calendar(420, 700, pop(t, n) * .8, 'AÑO', '1990');
    const k = tw(t, v, Math.max(1, n - v + .5), 0, 1, E.lin);
    x += `<rect x="60" y="925" width="456" height="22" rx="11" fill="#fff" opacity=".35"/><rect x="60" y="925" width="${456 * k}" height="22" rx="11" fill="#e63946"/>` + pill(288, 985, '68 AÑOS SEGUIDOS', PILL.gold, pop(t, s));
    return x; });
  R(10).forEach(k => fx(o + k * 1.3, 'pop')); fx(s, 'coin'); fx(v, 'pop'); fx(n, 'pop'); }

// 9. Hipo persistente
{ const c = at(9, 'cuarenta'), p = at(9, 'persistente'), m = at(9, 'medico');
  sc(lt => drift(lt, 1, 1.04, 580, 590), (lt, t) => { let x = bgRed();
    x += stopwatch(288, 560, pop(t, P[9] + .2) * 1.7, t * 4) + pill(288, 700, '48 HORAS', PILL.purple, pop(t, c)) + pill(288, 760, 'HIPO PERSISTENTE', PILL.red, pop(t, p));
    x += doctor(t, { x: 140, expr: 'smile' }) + `<g transform="translate(400,860) scale(${pop(t, m)})"><rect x="-60" y="-60" width="120" height="120" rx="18" fill="#fff" stroke="#1f7a47" stroke-width="6"/><rect x="-12" y="-40" width="24" height="80" fill="#1f9d55"/><rect x="-40" y="-12" width="80" height="24" fill="#1f9d55"/></g>` + pill(400, 960, 'AL MÉDICO', PILL.green, pop(t, m));
    return x; });
  fx(c, 'pop'); fx(p, 'error'); fx(m, 'pop'); }

// 10. Hipo antes de nacer
{ const n = at(10, 'nacer'), h = at(10, 'hipo'), t_ = at(10, 'teoria'), e = at(10, 'entrenar');
  sc(lt => drift(lt, 1, 1.04, 600, 610), (lt, t) => { const sp = spike(t, h, 1.3, .3); let x = bgRoom();
    x += fetus(288, 700, 1.3, sp) + bubble(470, 560, '¡HIC!', sp > 0 ? 1 : 0, 'bl') + pill(288, 440, 'ANTES DE NACER', PILL.purple, pop(t, n)) + pill(130, 960, 'TEORÍA', PILL.gold, pop(t, t_)) + pill(380, 960, 'ENTRENA MÚSCULOS', PILL.green, pop(t, e));
    return x; });
  R(7).forEach(k => fx(h + k * 1.3, 'pop')); fx(n, 'pop'); fx(t_, 'pop'); fx(e, 'pop'); }

// 11. Anfibios
{ const a = at(11, 'anfibios'), ag = at(11, 'agua'), c = at(11, 'confirmado'), r = at(11, 'reflejo');
  sc(lt => drift(lt, 1, 1.04, 600, 610), (lt, t) => { const sp = spike(t, P[11] + 1.5, 1.4, .3); let x = water(t);
    x += frog(288, 740 - 16 * sp, 2.0, sp) + pill(288, 440, 'ANTEPASADOS ANFIBIOS', PILL.green, pop(t, a)) + pill(288, 960, 'RESPIRAR EN EL AGUA', PILL.blue, pop(t, ag)) + pill(288, 1010, 'SIN CONFIRMAR', PILL.red, pop(t, c));
    return x; });
  fx(a, 'pop'); fx(ag, 'pop'); fx(c, 'error'); }

// 12. Remedios
{ const r = at(12, 'respiracion'), d = at(12, 'dioxido'), ag = at(12, 'agua'), az = at(12, 'azucar'), v = at(12, 'vago');
  sc(lt => drift(lt, 1, 1.04, 600, 610), (lt, t) => { let x = bgRed();
    x += `<circle cx="90" cy="520" r="52" fill="#fff" opacity="${pop(t, r)}"/><text x="90" y="532" text-anchor="middle" font-family="Pop" font-weight="800" font-size="30" fill="#1f6fd1" opacity="${pop(t, r)}">CO₂</text>` + pill(340, 520, 'CONTENER LA RESPIRACIÓN', PILL.purple, pop(t, r)) + pill(340, 575, '↑ CO₂ EN LA SANGRE', PILL.green, pop(t, d));
    x += glass(90, 730, pop(t, ag), '#7fd0ff') + pill(340, 730, 'AGUA DESPACIO', PILL.blue, pop(t, ag));
    x += spoon(90, 900, pop(t, az) * 1.1) + pill(340, 900, 'CUCHARADA DE AZÚCAR', PILL.gold, pop(t, az));
    x += pill(288, 1010, 'ESTIMULA EL NERVIO VAGO', PILL.red, pop(t, v));
    return x; });
  fx(r, 'pop'); fx(d, 'pop'); fx(ag, 'pop'); fx(az, 'pop'); fx(v, 'shimmer'); }

// 13. Cierre
{ const s = at(13, 'susto'), p = at(13, 'pruebas'), m = at(13, 'musculo'), so = at(13, 'solo');
  sc(lt => drift(lt, 1, 1.05, 580, 590), (lt, t) => { let x = bgRoom();
    const sp = spike(t, P[13] + 6, 1.6, .35);
    x += kid(t, { x: 150, y: 930 - 14 * sp, expr: t >= s ? 'surprised' : 'smile' }) + nin(t, { x: 440, expr: 'smile', armR: 20 }) + bubble(440, 450, '¡BU!', pop(t, s), 'bl') + (t >= p ? x_(440, 380, pop(t, p) * 1.1) : '');
    x += pill(288, 1000, 'ES SOLO UN MÚSCULO CON UN CORTOCIRCUITO', PILL.green, pop(t, m)) + pill(288, 940, 'SIN PRUEBAS CIENTÍFICAS', PILL.red, pop(t, p));
    return x; });
  fx(s, 'pop'); fx(p, 'error'); fx(m, 'shimmer'); }

finish([[0, 'hic'], [0, 'controlarlo'], [1, 'diafragma'], [2, 'espasmo'], [3, 'vocales'], [3, 'hic'], [4, 'cortocircuito'], [4, 'frenico'], [5, 'tronco'], [6, 'rapido'], [7, 'risa'], [8, 'osborne'], [9, 'persistente'], [10, 'nacer'], [11, 'anfibios'], [12, 'dioxido'], [12, 'vago'], [13, 'susto'], [13, 'musculo']]);
