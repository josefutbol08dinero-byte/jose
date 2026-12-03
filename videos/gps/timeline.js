// ¿Cómo funciona realmente un GPS? (se concatena: words.js + ../motor2d/common.js + timeline.js)
const einstein = mk({ x: 120, seed: 9, hairStyle: 'long', hair: '#e8e8e8', skin: '#f1c7a1', shirt: '#8d99ae', pants: '#2b2d42', s: .95 });
const phoneAt = (x, y, s, o) => phone(x, y, s, o);
const sky = () => spaceBg(0);

// 0. Gancho
{ const i = at(0, 'internet'), s = at(0, 'satelites'), v = at(0, 'veinte');
  sc(lt => drift(lt, 1, 1.04, 560, 580), (lt, t) => { let x = spaceBg(t) + earth(288, 1160, 540, t * 2);
    [[130, 400], [288, 330], [446, 400]].forEach(([a, b], k) => { x += beam(a, b + 30, 288, 800, t, pop(t, s + k * .2)) + sat(a, b + Math.sin(t * 1.5 + k) * 8, pop(t, s + k * .2) * .7, k === 0 ? -15 : k === 2 ? 15 : 0, .6); });
    x += phoneAt(288, 800, 1.1, { glow: .6 + .4 * Math.sin(t * 5) }) + pill(288, 920, 'SIN INTERNET', PILL.red, pop(t, i));
    x += dimension(530, 420, 620, fade(t, v, .3)) + pill(520, 520, '20 000 KM', PILL.purple, pop(t, v));
    return x; });
  fx(i, 'pop'); fx(s, 'shimmer'); fx(v, 'pop'); }

// 1. La constelación
{ const tr = at(1, 'treinta'), d = at(1, 'dos'), c = at(1, 'cielo');
  sc(lt => drift(lt, 1, 1.03, 600, 600), (lt, t) => { let x = spaceBg(t) + `<ellipse cx="288" cy="720" rx="330" ry="330" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="8 10" opacity=".4"/>` + earth(288, 720, 190, t * 6);
    R(6).forEach(k => { const a = t * .5 + k * Math.PI / 3; x += sat(288 + Math.cos(a) * 330, 720 + Math.sin(a) * 330, pop(t, tr + k * .12) * .45, 0, 0); });
    x += pill(288, 410, '≈ 30 SATÉLITES', PILL.blue, pop(t, tr)) + pill(288, 1010, '2 VUELTAS AL DÍA', PILL.purple, pop(t, d));
    return x; });
  fx(tr, 'pop'); fx(d, 'pop'); }

// 2. Relojes atómicos y el mensaje
{ const a = at(2, 'atomicos'), m = at(2, 'mensaje'), s2 = at(2, 'satelite', 2), l = at(2, 'lugar'), h = at(2, 'horas');
  sc(lt => drift(lt, 1, 1.05, 560, 580), (lt, t) => { let x = spaceBg(t) + sat(288, 480, 1.5, 0, .5) + rings(288, 480, t, '#ffd166', 3) + stopwatch(430, 380, pop(t, P[2] + .5) * .8, t) + pill(430, 450, 'RELOJ ATÓMICO', PILL.gold, pop(t, a));
    x += pill(288, 760, 'EL MENSAJE DICE:', PILL.red, pop(t, m)) + pill(288, 810, 'SOY EL SATÉLITE 7', PILL.blue, pop(t, s2)) + pill(288, 860, 'ESTOY EN ESTE LUGAR', PILL.green, pop(t, l)) + pill(288, 910, 'SON LAS 12:00:00', PILL.purple, pop(t, h));
    return x; });
  fx(a, 'pop'); fx(m, 'pop'); fx(s2, 'pop'); fx(l, 'pop'); fx(h, 'pop'); }

// 3. Solo escucha
{ const n = at(3, 'nada'), e = at(3, 'escucha'), g = at(3, 'gratis'), m = at(3, 'millones');
  sc(lt => drift(lt, 1, 1.04, 580, 590), (lt, t) => { let x = spaceBg(t) + earth(288, 1200, 600, t) + sat(288, 400, .9, 0, .5) + beam(288, 440, 288, 770, t, 1) + phoneAt(288, 830, 1.1, { glow: .8 });
    x += x_(288, 640, pop(t, n) * .8) + `<path d="M288,760 V690" stroke="#fff" stroke-width="6" opacity="${fade(t, n, .2)}"/>`;
    x += pill(288, 940, 'SOLO ESCUCHA', PILL.blue, pop(t, e)) + pill(130, 520, 'GRATIS', PILL.green, pop(t, g));
    [90, 170, 406, 486].forEach((px, k) => { x += phoneAt(px, 880 + (k % 2) * 30, .55 * pop(t, m + k * .15), { glow: .5 }); });
    return x; });
  fx(n, 'error'); fx(e, 'pop'); fx(g, 'coin'); fx(m, 'shimmer'); }

// 4. El tiempo de viaje
{ const v = at(4, 'velocidad'), l = at(4, 'luz'), s = at(4, 'setenta'), m = at(4, 'mano');
  sc(lt => drift(lt, 1, 1.04, 580, 590), (lt, t) => { let x = spaceBg(t) + sat(288, 420, .9, 0, .5) + earth(288, 1200, 600, 0) + phoneAt(288, 840, 1.1, { glow: .5 });
    x += `<line x1="288" y1="450" x2="288" y2="790" stroke="#fff" stroke-width="3" stroke-dasharray="6 8" opacity=".4"/>`;
    const k = ((t - v) % 1.6) / 1.6; if (t >= v) x += dot(288, lerp(450, 790, E.lin(k)), 14, '#ffd166');
    x += pill(288, 640, 'VELOCIDAD DE LA LUZ', PILL.gold, pop(t, l)) + stopwatch(450, 560, pop(t, s) * .9, t - s) + pill(450, 650, '≈ 70 ms', PILL.purple, pop(t, s + .1));
    return x; });
  fx(l, 'pop'); fx(s, 'pop'); fx(s + .1, 'tick'); }

// 5. Diferencia de tiempo = distancia
{ const d = at(5, 'diferencia'), l = at(5, 'luz'), di = at(5, 'distancia');
  sc(lt => drift(lt, 1, 1.04, 560, 570), (lt, t) => { let x = bgRed() + stopwatch(130, 560, pop(t, P[5] + .3) * 1.1, t) + stopwatch(446, 560, pop(t, P[5] + 1.0) * 1.1, t - .07);
    x += pill(130, 650, 'HORA DEL MENSAJE', PILL.blue, pop(t, P[5] + .4)) + pill(446, 650, 'HORA DE LLEGADA', PILL.green, pop(t, P[5] + 1.1));
    x += `<path d="M150,720 Q288,780 426,720" stroke="#fff" stroke-width="5" fill="none" opacity="${fade(t, d, .3)}"/>`;
    x += pill(288, 810, 'DIFERENCIA DE TIEMPO', PILL.purple, pop(t, d)) + pill(288, 860, '× VELOCIDAD DE LA LUZ', PILL.gold, pop(t, l)) + pill(288, 920, '= DISTANCIA', PILL.green, pop(t, di));
    return x; });
  fx(d, 'pop'); fx(l, 'pop'); fx(di, 'coin'); }

// 6. Esferas que se cruzan
{ const e = at(6, 'esfera'), d = at(6, 'dos'), c = at(6, 'circulo'), t3 = at(6, 'tres'), p = at(6, 'puntos'), es = at(6, 'espacio');
  sc(lt => ({ s: 1, cx: 288, cy: 600 }), (lt, t) => { let x = spaceBg(t);
    x += sphere(200, 560, 190, pop(t, e), '#7fd0ff') + sphere(376, 560, 190, pop(t, d), '#ffd166') + sphere(288, 880, 152, pop(t, t3), '#ff9ad5');
    x += sat(200, 560, pop(t, e) * .5) + sat(376, 560, pop(t, d) * .5) + sat(288, 880, pop(t, t3) * .5);
    x += pill(288, 1000, t < d ? '1 SATÉLITE = UNA ESFERA' : t < t3 ? '2 SATÉLITES = UN CÍRCULO' : '3 SATÉLITES = DOS PUNTOS', PILL.purple, pop(t, e));
    if (t >= p) x += dot(288, 392, 14, '#e63946') + dot(288, 728, 16, '#3ddc84');
    if (t >= es) x += x_(288, 392, pop(t, es) * .8) + pill(288, 440, 'ESPACIO', PILL.red, pop(t, es));
    if (t >= es + .6) x += target(288, 728, pop(t, es + .6) * 1.1) + pill(430, 728, 'TÚ ESTÁS AQUÍ', PILL.green, pop(t, es + .6));
    return x; });
  fx(e, 'pop'); fx(d, 'pop'); fx(t3, 'pop'); fx(p, 'pop'); fx(es, 'error'); fx(es + .6, 'shimmer'); }

// 7. El cuarto satélite
{ const c = at(7, 'cuarto'), co = at(7, 'corregir'), r = at(7, 'reloj'), eq = at(7, 'equivoca'), f = at(7, 'fijada'), m = at(7, 'metros');
  sc(lt => drift(lt, 1, 1.04, 580, 590), (lt, t) => { let x = spaceBg(t) + earth(288, 1250, 600, 0);
    [[110, 380], [466, 380], [110, 600], [466, 600]].forEach(([a, b], k) => { const pp = k === 3 ? pop(t, c) : pop(t, P[7] + .2 + k * .15); x += beam(a, b + 30, 288, 800, t, pp * .7, k === 3 ? '#ff9ad5' : '#ffd166') + sat(a, b, pp * .55, 0, k === 3 ? .8 : 0); });
    x += phoneAt(288, 830, 1.1, { glow: .6 });
    x += stopwatch(288, 600, pop(t, r) * .9, t) + (t >= eq ? x_(288, 600, pop(t, eq) * .7) : '') + pill(288, 690, 'RELOJ DEL CELULAR', PILL.red, pop(t, r + .1)) + pill(288, 990, 'CUARTO SATÉLITE = CORRIGE EL RELOJ', PILL.purple, pop(t, co));
    x += t >= f ? target(440, 830, pop(t, f) * 1.1) + pill(288, 940, 'ERROR: UNOS METROS', PILL.green, pop(t, m)) : '';
    return x; });
  fx(c, 'pop'); fx(r, 'pop'); fx(eq, 'error'); fx(f, 'shimmer'); fx(m, 'pop'); }

// 8. Relatividad
{ const e = at(8, 'einstein'), r = at(8, 'relatividad'), re = at(8, 'relojes'), c = at(8, 'cuarenta');
  sc(lt => drift(lt, 1, 1.05, 580, 590), (lt, t) => { let x = bgRoom();
    x += einstein(t, { x: 130, expr: t >= c ? 'surprised' : 'smile', armR: 60 }) + pill(130, 480, 'EINSTEIN', PILL.purple, pop(t, e)) + pill(288, 410, 'TEORÍA DE LA RELATIVIDAD', PILL.blue, pop(t, r));
    x += stopwatch(400, 560, pop(t, re) * 1, t) + pill(400, 650, 'EN LA TIERRA', PILL.green, pop(t, re)) + stopwatch(400, 770, pop(t, re + .3) * 1, t * 1.0003 + (t >= c ? 0 : 0)) + pill(400, 860, 'EN EL SATÉLITE', PILL.blue, pop(t, re + .3));
    x += pill(400, 930, '+38 µs CADA DÍA', PILL.red, pop(t, c));
    return x; });
  fx(e, 'pop'); fx(r, 'pop'); fx(re, 'pop'); fx(c, 'zap'); }

// 9. El error crece y se corrige
{ const co = at(9, 'corrigiera'), d = at(9, 'diez'), a = at(9, 'ajustan'), l = at(9, 'lanzarlos');
  sc(lt => drift(lt, 1, 1.04, 560, 570), (lt, t) => { let x = bgMap(t);
    const k = E.inOut(clamp((t - co) / Math.max(.6, d - co + .6)));
    x += target(180, 640, 1.2) + pill(180, 720, 'POSICIÓN REAL', PILL.green, 1);
    x += `<line x1="180" y1="640" x2="${180 + 230 * k}" y2="640" stroke="#e63946" stroke-width="5" stroke-dasharray="10 8"/>` + pin(180 + 230 * k, 640, 1.1) + pill(180 + 230 * k, 720, 'POSICIÓN DEL CELULAR', PILL.red, pop(t, co));
    x += pill(300, 580, '10 KM POR DÍA', PILL.purple, pop(t, d));
    x += sat(288, 880, pop(t, a) * .9, 0, .6) + badge2(288, 940, pop(t, l)) + pill(288, 990, 'SE AJUSTAN ANTES DE LANZARLOS', PILL.blue, pop(t, a));
    return x; });
  fx(co, 'whoosh'); fx(d, 'pop'); fx(a, 'pop'); fx(l, 'shimmer'); }
function badge2(x, y, s) { return s > 0 ? `<g transform="translate(${x + 60},${y - 70}) scale(${s})"><circle r="22" fill="#1f9d55" stroke="#fff" stroke-width="4"/><path d="M-9,0 L-2,8 L10,-7" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>` : ''; }

// 10. Rebotes, túneles y ayudas
{ const ed = at(10, 'edificios'), tu = at(10, 'tunel'), re = at(10, 'rebota'), te = at(10, 'telefonia'), w = at(10, 'wifi');
  sc(lt => drift(lt, 1, 1.04, 580, 590), (lt, t) => { let x = bgStreet() + company(90, 800, pop(t, ed) * 1.4, '#34495e') + company(486, 800, pop(t, ed + .2) * 1.4, '#5c6b80') + sat(288, 360, .8, 0, .5);
    x += beam(288, 400, 140, 640, t, fade(t, re, .3)) + beam(140, 640, 288, 790, t, fade(t, re + .3, .3), '#ff9ad5') + beam(288, 400, 288, 790, t, .3);
    x += phoneAt(288, 830, 1.0, { glow: .4 }) + pill(288, 920, 'LA SEÑAL REBOTA', PILL.red, pop(t, re)) + pill(288, 1000, 'EDIFICIOS Y TÚNELES', PILL.purple, pop(t, tu));
    x += tower(110, 600, pop(t, te) * 1) + pill(110, 640, 'ANTENAS', PILL.blue, pop(t, te)) + wifi(466, 560, pop(t, w) * 1.2) + pill(466, 640, 'WI-FI', PILL.green, pop(t, w));
    return x; });
  fx(ed, 'pop'); fx(re, 'error'); fx(te, 'pop'); fx(w, 'pop'); }

// 11. Varios sistemas
{ const g = at(11, 'gps'), r = at(11, 'glonass'), ga = at(11, 'galileo'), b = at(11, 'beidou'), a = at(11, 'todos');
  const S4 = [[140, 430, 'GPS · EE. UU.', g, PILL.blue], [436, 430, 'GLONASS · RUSIA', r, PILL.red], [140, 640, 'GALILEO · EUROPA', ga, PILL.purple], [436, 640, 'BEIDOU · CHINA', b, PILL.gold]];
  sc(lt => drift(lt, 1, 1.04, 600, 610), (lt, t) => { let x = spaceBg(t) + earth(288, 1250, 560, t);
    S4.forEach(([px, py, txt, tt, col]) => { x += beam(px, py + 30, 288, 800, t, fade(t, a, .3) * .8) + sat(px, py, pop(t, tt) * .8, 0, .4) + pill(px, py + 70, txt, col, pop(t, tt)); });
    x += phoneAt(288, 830, 1.1, { glow: .5 + .5 * fade(t, a, .3) });
    return x; });
  fx(g, 'pop'); fx(r, 'pop'); fx(ga, 'pop'); fx(b, 'pop'); fx(a, 'shimmer'); }

// 12. Origen y usos
{ const e = at(12, 'ejercito'), o = at(12, 'ochenta'), m = at(12, 'mapas'), av = at(12, 'aviones'), c = at(12, 'comida'), tr = at(12, 'tractores');
  sc(lt => drift(lt, 1, 1.04, 580, 590), (lt, t) => { let x = bgRed() + company(140, 480, pop(t, e) * .9, '#4d5d3a') + pill(140, 510, 'USO MILITAR', PILL.red, pop(t, e));
    x += calendar(466, 400, pop(t, o) * .8, 'AÑOS', '80') + pill(466, 475, 'PARA TODOS', PILL.green, pop(t, o));
    [['MAPAS', '', '#2a9d8f', m], ['AVIONES', '', '#3d7bf7', av], ['COMIDA', 'APPS', '#f77f00', c], ['TRACTORES', '', '#76b041', tr]].forEach(([a, b, col, tt], i) => { x += poster(150 + (i % 2) * 276, 690 + Math.floor(i / 2) * 240, pop(t, tt) * .9, a, b, col); });
    return x; });
  fx(e, 'pop'); fx(o, 'pop'); fx(m, 'pop'); fx(av, 'pop'); fx(c, 'pop'); fx(tr, 'pop'); }

// 13. Cierre
{ const m = at(13, 'mapa'), re = at(13, 'recuerda'), e = at(13, 'escucha'), es = at(13, 'espacio');
  sc(lt => ({ s: tw(lt, 0, 12, 1.08, 1, E.inOut), cx: 288, cy: 580 }), (lt, t) => { let x = spaceBg(t) + earth(288, 1250, 560, t) + sat(288, 380, pop(t, e) * .9, 0, .6) + beam(288, 420, 288, 640, t, fade(t, e, .3));
    x += kid(t, { x: 288, expr: 'happy', armR: 125, hold: phone(24, -46, .9, { glow: .7 }) }) + pin(450, 640, pop(t, m) * 1.2) + pill(450, 680, 'ESTÁS AQUÍ', PILL.green, pop(t, m));
    x += pill(288, 1000, 'LA HORA LLEGA DESDE EL ESPACIO', PILL.blue, pop(t, es));
    return x; });
  fx(m, 'pop'); fx(e, 'shimmer'); fx(es, 'pop'); }

finish([[0, 'satelites'], [0, 'internet'], [1, 'satelites'], [2, 'atomicos'], [2, 'mensaje'], [3, 'escucha'], [3, 'gratis'], [4, 'luz'], [4, 'setenta'], [5, 'distancia'], [6, 'esfera'], [6, 'espacio'], [7, 'cuarto'], [7, 'metros'], [8, 'relatividad'], [8, 'cuarenta'], [9, 'diez'], [9, 'lanzarlos'], [10, 'rebota'], [11, 'todos'], [12, 'militar'], [12, 'tractores'], [13, 'escucha'], [13, 'espacio']]);
