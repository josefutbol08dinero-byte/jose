// Escenas: "Naces en Guadalajara". v3: varios planos por edad, cámara y sonidos.
(function () {
  const { person, bg, ground, sun, moon, stars, houses, bubble, table, plate, notes, papelPicado, lights, globe, countryMap,
    titleLines, pop, rise, clamp, lerp, easeOut, easeInOut, nameTag, st, C, OUT, frame, windowFrame, truck,
    jacaranda, petals, rain, water, tortaAhogada, tejuino, minerva, trumpet, guitar, books, laptop, lake, bench, bigDress, baby } = L;

  const GDL = [-103.35, 20.67];
  const SKIN = '#c98a5e', HAIR = '#3a2418';
  const lupita = (o) => person(Object.assign({ skin: SKIN, hc: HAIR, hair: 'long', dress: true, shirt: '#e46a9a' }, o));
  const mama = (o) => person(Object.assign({ skin: '#cf9268', hc: '#3b2418', hair: 'bun', dress: true, shirt: '#3f8f7a', earrings: true }, o));
  const papa = (o) => person(Object.assign({ skin: '#b97c55', hc: '#2a1d16', hair: 'short', mustache: true, shirt: '#e8dcb8', pants: '#5a4a3a' }, o));
  const abuelo = (o) => person(Object.assign({ skin: '#b98060', hc: '#dcdcdc', hair: 'bald', mustache: true, mc: '#e8e8e8', glasses: true, shirt: '#9bbf8f', pants: '#6b5a48' }, o));
  const abuela = (o) => person(Object.assign({ skin: '#c98d68', hc: '#d0d0d0', hair: 'bun', dress: true, shirt: '#7a5aa8', glasses: true }, o));
  const mariachi = (o) => person(Object.assign({ skin: '#b97c55', hc: '#2a1d16', hair: 'short', mustache: true, shirt: '#24201f', pants: '#24201f', hat: 'sombrero', charro: true, arms: 'hold' }, o));

  // Cámara: lista de planos [desde, {x, y, z}] -> el último cuyo "desde" ya pasó
  const W0 = { x: 540, y: 1100, z: 1 };
  const shot = (lt, list) => { let c = list[0][1], since = 0; for (const [t0, cc] of list) if (lt >= t0) { c = cc; since = t0; } return Object.assign({ sy: 1100 }, c, { since }); };
  const head = (x, s = 1.15, feet = 1800) => ({ x, y: feet - 292 * 1.25 * s, z: 1.9, sy: 1250 });

  function mix(a, b, p) { const pa = parseInt(a.slice(1), 16), pb = parseInt(b.slice(1), 16); return '#' + [16, 8, 0].map(s => Math.round(lerp((pa >> s) & 255, (pb >> s) & 255, clamp(p))).toString(16).padStart(2, '0')).join(''); }
  function catedral(x, y, s = 1) {
    const tower = (tx) => `<rect x="${tx - 50}" y="-420" width="100" height="420" ${st('#e8c45a')}/><path d="M${tx - 56},-420 L${tx},-640 L${tx + 56},-420 Z" ${st('#4f7fb8')}/><rect x="${tx - 22}" y="-360" width="44" height="70" rx="22" ${st('#7a5a34', 3)}/><path d="M${tx},-640 L${tx},-690 M${tx - 14},-672 L${tx + 14},-672" stroke="${OUT}" stroke-width="6"/>`;
    return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-200" y="-300" width="400" height="300" ${st('#efd27a')}/><path d="M-60,0 L-60,-120 Q0,-180 60,-120 L60,0 Z" ${st('#7a5a34')}/><circle cx="0" cy="-220" r="34" ${st('#f6efcf')}/>${tower(-200)}${tower(200)}</g>`;
  }
  function agave(x, y, s = 1) { let g = ''; for (let i = -4; i <= 4; i++) { const a = i * 0.32; g += `<path d="M0,0 Q${Math.sin(a) * 60},${-Math.cos(a) * 90} ${Math.sin(a) * 140},${-Math.cos(a) * 170} Q${Math.sin(a) * 50 + 14},${-Math.cos(a) * 70} 14,0 Z" fill="#7fa79a" stroke="${OUT}" stroke-width="3"/>`; } return `<g transform="translate(${x},${y}) scale(${s})">${g}</g>`; }
  function kitchen() { return bg('#f0d3a4') + `<rect x="-20" y="1280" width="1120" height="700" ${st('#d4ab76')}/><rect x="80" y="700" width="380" height="190" ${st('#c98d5a')}/><path d="M270,700 L270,890" stroke="${OUT}" stroke-width="4"/><rect x="640" y="660" width="300" height="250" ${st('#bcd9e6')}/><path d="M790,660 L790,910 M640,785 L940,785" stroke="#a8744a" stroke-width="10"/><rect x="640" y="660" width="300" height="250" fill="none" stroke="${OUT}" stroke-width="4"/>`; }
  function jerseyIcon(x, y, type, s = 1) {
    const fill = type === 'chivas' ? 'url(#rayasChivas)' : 'url(#rayasAtlas)';
    return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-90,-120 L-40,-150 Q0,-130 40,-150 L90,-120 L130,-60 L90,-40 L80,-70 L80,110 L-80,110 L-80,-70 L-90,-40 L-130,-60 Z" ${st(fill, 5)}/><path d="M-40,-150 Q0,-110 40,-150" fill="none" stroke="#1d3f8f" stroke-width="9"/></g>`;
  }
  const label = (x, y, text, lt, d) => pop(`<g transform="translate(${x},${y}) rotate(-3)"><rect x="${-text.length * 13 - 24}" y="-34" width="${text.length * 26 + 48}" height="60" rx="4" ${st('#fbf3e2', 3.5)}/><text x="0" y="10" text-anchor="middle" font-family="Hand" font-size="40" fill="${OUT}">${L.esc(text)}</text></g>`, x, y, lt, d);
  const street = (t, c1 = '#bcd9e6') => bg(c1) + houses(1420, [{ x: -10, w: 280, h: 330, c: '#e8a87c', door: true }, { x: 270, w: 250, h: 280, c: '#f0d27a' }, { x: 520, w: 290, h: 360, c: '#9fc7b8', door: true }, { x: 810, w: 290, h: 300, c: '#e9a0b4' }]) + ground(1420, '#cbb58e');

  window.ESCENAS = [
    { // 0. Gancho: la ruleta del globo
      at: '¿Dónde', zoom: false, noSubs: true,
      spin(lt, T) { const p = clamp(lt / T); return 103.35 - 1080 * Math.pow(1 - p, 3); },
      sfx(at) {
        const T = at('México.'), ev = [];
        let last = Math.floor(this.spin(0, T) / 24);
        for (let x = 0.005; x < T; x += 0.005) { const k = Math.floor(this.spin(x, T) / 24); if (k !== last) { ev.push({ t: x, type: 'tick', v: 0.5 + 0.5 * (x / T) }); last = k; } }
        ev.push({ t: T + 0.42, type: 'thud' });
        return ev;
      },
      draw(lt, t, at) {
        const T = at('México.');
        let g = bg(C.night) + stars(11, 90);
        g += titleLines('¿DÓNDE VAS A', 'NACER HOY?', 230, lt);
        g += globe([this.spin(lt, T), lerp(-5, -21, easeOut(lt / T))], { cy: 1130, r: 400, highlight: lt > T ? '484' : null, pin: GDL, pinP: clamp((lt - T) / 0.45) });
        if (lt > T + 0.3) g += pop(`<text x="540" y="1700" text-anchor="middle" font-family="Hand" font-size="110" fill="${C.yellow}">MÉXICO</text>`, 540, 1670, lt, T + 0.3, 0.3);
        return g;
      },
    },
    { // 1. Mapa
      at: 'Guadalajara.', trans: 'clouds',
      draw: (lt) => countryMap('484', GDL, 'GUADALAJARA', { lt: lt - 0.3, y: 700, h: 1000 }),
    },
    { // 2. Te llamas Lupita
      at: 'Eres niña.', banner: ['¡Te llamas Lupita!', ''],
      sfx: (at) => [{ t: 0.05, type: 'ding' }, { t: at('pero todos'), type: 'pop' }],
      cam: (lt, at) => shot(lt, [[0, W0], [at('pero todos'), { x: 330, y: 1520, z: 1.8, sy: 1200 }]]),
      draw(lt, t, at) {
        const tp = at('pero todos');
        let g = bg('#cfe0d2') + `<rect x="-20" y="1300" width="1120" height="700" ${st('#b9cbbd')}/><rect x="300" y="820" width="480" height="110" rx="8" ${st('#fbf7ee', 5)}/><text x="540" y="895" text-anchor="middle" font-family="Mont" font-weight="900" font-size="58" fill="#3f6fa8">HOSPITAL</text>`;
        g += mama({ x: 330, y: 1820, s: 1.15, t, arms: 'hold', mood: 'big' });
        g += baby(330, 1580, 1.3);
        g += papa({ x: 780, y: 1820, s: 1.15, t, ph: 1, mood: 'big' });
        const tag = lt < tp ? 'GUADALUPE' : 'LUPITA';
        g += nameTag(lt < tp ? 330 : 520, lt < tp ? 1470 : 1600, tag);
        if (lt >= tp) g += pop(`<path d="M190,1400 L470,1400" stroke="#c23a32" stroke-width="0"/>`, 330, 1470, lt, tp);
        return g;
      },
    },
    { // 3. Naces tapatía
      at: 'Naces tapatía,', banner: ['Naces tapatía', ''],
      cam: (lt, at) => shot(lt, [[0, { x: 540, y: 1050, z: 1 }], [at('la tierra'), { x: 540, y: 1350, z: 1.35, sy: 1250 }]]),
      draw(lt, t, at) {
        const tt = at('la tierra');
        let g = bg('#f2c98f') + sun(860, 700, 60, t) + catedral(540, 1420, 1.15) + ground(1420, '#cfb68a');
        g += agave(110, 1560, 1) + agave(980, 1580, 0.9);
        g += rise(mariachi({ x: 300, y: 1820, s: 1.1, t, hold: trumpet(1) }) + mariachi({ x: 780, y: 1820, s: 1.1, t, ph: 1, hold: guitar(1) }), lt, tt, 0.35);
        if (lt > tt) g += notes(470, 1250, t, 4);
        return g;
      },
    },
    { // 4. Torta ahogada (3 años)
      at: 'A los tres años', tag: '3 AÑOS', banner: ['Tu primera torta ahogada', ''],
      sfx: (at) => [{ t: at('bañado'), type: 'swish', v: 0.6 }, { t: at('Lloras.'), type: 'swish', v: 0.6 }, { t: at('Y tu papá'), type: 'swish', v: 0.6 }],
      cam: (lt, at) => shot(lt, [[0, W0], [at('bañado'), { x: 470, y: 1500, z: 2.1, sy: 1250 }], [at('Lloras.'), head(300, 0.7, 1760)], [at('Y tu papá'), { x: 700, y: 1450, z: 1.4, sy: 1200 }]]),
      draw(lt, t, at) {
        const tl = at('Lloras.'), tr = at('la próxima');
        let g = kitchen();
        g += lupita({ x: 300, y: 1760, s: 0.7, t, mood: lt > tl ? 'sad' : 'happy', tears: lt > tl, arms: 'down' });
        g += papa({ x: 820, y: 1820, s: 1.15, t, ph: 1, arms: lt > tr ? 'point' : 'hips', flip: true });
        g += table(500, 1540, 700) + tortaAhogada(470, 1520, 0.9);
        if (lt > at('bañado')) g += label(470, 1330, 'birote + salsa + chile', lt, at('bañado') + 0.2);
        if (lt > tr) g += bubble(620, 1140, '¡Pídela media ahogada!', lt, tr, { fs: 42, tail: 'right' });
        return g;
      },
    },
    { // 5. Jacarandas (5 años)
      at: 'A los cinco años', tag: '5 AÑOS', banner: ['La ciudad se pinta de morado', ''],
      cam: (lt, at) => shot(lt, [[0, W0], [at('se pinta'), { x: 540, y: 1050, z: 1.25 }]]),
      draw(lt, t, at) {
        let g = street(t, '#c9dcea') + jacaranda(140, 1440, 1.1, t) + jacaranda(560, 1430, 1.25, t) + jacaranda(960, 1440, 1.05, t);
        g += mama({ x: 420, y: 1830, s: 1.12, t, arms: 'hold' }) + lupita({ x: 640, y: 1840, s: 0.78, t, ph: 2, arms: 'up', mood: 'big' });
        g += petals(t + 3, Math.round(12 + 30 * clamp((lt - at('se pinta')) / 1)));
        return g;
      },
    },
    { // 6. Chivas o Atlas (7 años)
      at: 'A los siete años', tag: '7 AÑOS', banner: ['¿Chivas o Atlas?', ''],
      sfx: (at) => [{ t: 0.4, type: 'pop' }, { t: 0.7, type: 'pop' }, { t: at('Tu abuelo'), type: 'swish', v: 0.6 }, { t: at('Tú eliges'), type: 'pop' }],
      cam: (lt, at) => shot(lt, [[0, W0], [at('Tu abuelo'), { x: 720, y: 1420, z: 1.45, sy: 1200 }], [at('Tú eliges'), head(320, 0.85, 1810)]]),
      draw(lt, t, at) {
        const ta = at('Tu abuelo'), te = at('Tú eliges');
        let g = bg('#e7cfa8') + `<rect x="-20" y="1380" width="1120" height="600" ${st('#b98c5f')}/>`;
        if (lt < ta) {
          g += pop(jerseyIcon(290, 1080, 'chivas', 1.35), 290, 1080, lt, 0.4) + pop(jerseyIcon(790, 1080, 'atlas', 1.35), 790, 1080, lt, 0.7);
          g += pop(`<text x="540" y="1110" text-anchor="middle" font-family="Hand" font-size="100" fill="${OUT}">VS</text>`, 540, 1080, lt, 0.55);
          g += lupita({ x: 540, y: 1810, s: 0.85, t, mood: 'shock', dress: false, shirt: '#e46a9a', pants: '#3d4b6e' });
          return g;
        }
        g += abuelo({ x: 760, y: 1810, s: 1.15, t, jersey: 'atlas', mood: 'sad' });
        g += label(760, 1200, 'Último título: 1951', lt, ta + 0.6);
        g += lupita({ x: 320, y: 1810, s: 0.85, t, ph: 1, jersey: lt > te ? 'chivas' : null, dress: false, pants: '#3d4b6e', arms: lt > te ? 'cheer' : 'down', mood: lt > te ? 'big' : 'happy' });
        return g;
      },
    },
    { // 7. Temporal de lluvias (9 años)
      at: 'A los nueve años', tag: '9 AÑOS', banner: ['Temporal de lluvias', 'red'],
      sfx: (at) => [{ t: at('y un día'), type: 'swish' }],
      cam: (lt, at) => shot(lt, [[0, W0], [at('y un día'), { x: 560, y: 1450, z: 1.3, sy: 1200 }]]),
      draw(lt, t, at) {
        const td = at('Las avenidas'), tc = at('y un día');
        const lvl = lerp(1840, 1640, clamp((lt - td) / 1.5));
        let g = bg('#6f7f90') + `<g opacity="0.9">${[[180, 760], [560, 700], [900, 780]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="230" ry="80" fill="#9aa6b2" stroke="${OUT}" stroke-width="4"/>`).join('')}</g>`;
        g += houses(1460, [{ x: -10, w: 320, h: 360, c: '#c99a7c', door: true }, { x: 760, w: 340, h: 330, c: '#9fb7a8' }]) + ground(1460, '#8d8a80');
        if (lt > tc) { const cx = lerp(-260, 1300, (lt - tc) / 4.5); g += `<g transform="translate(0,${Math.sin(t * 3) * 8}) rotate(${Math.sin(t * 2) * 4},${cx},${lvl})">${truck(cx, lvl + 20, 0.85, 0, 0, '#3f6fa8')}</g>`; }
        g += water(lvl, t);
        g += lupita({ x: 160, y: 1520, s: 0.8, t, mood: lt > tc ? 'shock' : 'worry', dress: false, shirt: '#f2c94c', pants: '#3d4b6e' });
        g += rain(t);
        return g;
      },
    },
    { // 8. Tejuino (10 años)
      at: 'A los diez años', tag: '10 AÑOS', banner: ['El tejuino', ''],
      sfx: (at) => [{ t: at('maíz fermentado'), type: 'swish', v: 0.6 }, { t: at('Sabe raro.'), type: 'swish', v: 0.6 }, { t: at('Te encanta.'), type: 'ding', v: 0.6 }],
      cam: (lt, at) => shot(lt, [[0, W0], [at('maíz fermentado'), { x: 760, y: 1360, z: 1.9, sy: 1250 }], [at('Sabe raro.'), head(330, 0.9, 1820)]]),
      draw(lt, t, at) {
        const tm = at('maíz fermentado'), tr = at('Sabe raro.'), te = at('Te encanta.');
        let g = street(t);
        g += `<rect x="560" y="1460" width="420" height="200" ${st('#e9a24a')}/><rect x="540" y="1440" width="460" height="30" ${st('#c4202b')}/><text x="770" y="1580" text-anchor="middle" font-family="Mont" font-weight="900" font-size="64" fill="#fbf3e2">TEJUINO</text><circle cx="620" cy="1680" r="34" ${st('#3a3a3a')}/><circle cx="920" cy="1680" r="34" ${st('#3a3a3a')}/>`;
        g += person({ x: 1000, y: 1450, s: 0.9, t, hair: 'short', hc: '#2a1d16', skin: '#b97c55', mustache: true, shirt: '#fbf3e2', hat: 'cap', capColor: '#c4202b' });
        g += tejuino(760, 1430, 1);
        if (lt > tm) g += label(600, 1150, 'maíz', lt, tm + 0.1) + label(880, 1180, 'limón', lt, tm + 0.4) + label(590, 1270, 'sal', lt, tm + 0.7) + label(860, 1300, 'nieve', lt, tm + 1.0);
        g += lupita({ x: 330, y: 1820, s: 0.9, t, mood: lt > te ? 'big' : lt > tr ? 'worry' : 'happy', arms: 'hold', hold: lt > tr ? tejuino(0, -100, 0.45) : '' });
        return g;
      },
    },
    { // 9. Tlaquepaque (12 años)
      at: 'A los doce años', tag: '12 AÑOS', banner: ['Tlaquepaque', ''],
      cam: (lt, at) => shot(lt, [[0, W0], [at('te aprendes'), head(250, 0.95, 1830)]]),
      draw(lt, t, at) {
        let g = street(t, '#bcd9e6') + papelPicado(860, t);
        g += mariachi({ x: 560, y: 1800, s: 1.05, t, hold: trumpet(1) }) + mariachi({ x: 760, y: 1810, s: 1.05, t, ph: 1, hold: guitar(1) }) + mariachi({ x: 960, y: 1800, s: 1.05, t, ph: 2, hold: guitar(0.9) });
        g += notes(620, 1200, t, 4);
        g += abuela({ x: 120, y: 1840, s: 1.05, t }) + lupita({ x: 250, y: 1830, s: 0.95, t, ph: 1, mood: lt > at('te aprendes') ? 'big' : 'happy' });
        if (lt > at('te aprendes')) g += notes(150, 1300, t + 1, 3);
        return g;
      },
    },
    { // 10. Fiesta de XV (15 años)
      at: 'A los quince', tag: '15 AÑOS', banner: ['Tu fiesta de XV años', ''],
      cam: (lt, at) => shot(lt, [[0, W0], [at('y tus chambelanes'), { x: 540, y: 1450, z: 1.3, sy: 1200 }]]),
      draw(lt, t, at) {
        const tc = at('y tus chambelanes');
        let g = bg('#3a2f5a') + lights(-20, 1100, 820, 50, t) + lights(-20, 1100, 1000, 40, t + 1) + ground(1450, '#5a4a6a');
        g += mariachi({ x: 900, y: 1660, s: 0.85, t, hold: trumpet(1) });
        g += bigDress(540, 1830, 1.1, t, { skin: SKIN, hc: HAIR, hair: 'long', c: '#f2a3c0', mood: 'big' });
        const clumsy = lt > tc ? 1 : 0.2;
        g += `<g transform="rotate(${Math.sin(t * 7) * 9 * clumsy},230,1820)">${person({ x: 230, y: 1820, s: 1.05, t, ph: 1, skin: '#c98d68', hair: 'short', shirt: '#fbf3e2', jacket: '#2b2b38', tie: '#c23a32', arms: 'up', mood: 'big' })}</g>`;
        g += `<g transform="rotate(${Math.sin(t * 7 + 2) * 9 * clumsy},850,1830)">${person({ x: 850, y: 1830, s: 1.05, t, ph: 2, skin: '#d39b74', hair: 'curly', shirt: '#fbf3e2', jacket: '#2b2b38', tie: '#c23a32', arms: 'wave', mood: 'big' })}</g>`;
        return g;
      },
    },
    { // 11. FIL (18 años)
      at: 'A los dieciocho', tag: '18 AÑOS', banner: ['Feria Internacional del Libro', ''],
      cam: (lt, at) => shot(lt, [[0, W0], [at('y sales con'), { x: 470, y: 1350, z: 1.45, sy: 1200 }]]),
      draw(lt, t, at) {
        const ts = at('y sales con');
        let g = bg('#e9dcc0') + `<rect x="120" y="700" width="840" height="170" rx="10" ${st('#c23a32')}/><text x="540" y="815" text-anchor="middle" font-family="Mont" font-weight="900" font-size="86" fill="#fbf3e2">FIL</text>` + ground(1420, '#c8a87a');
        g += books(160, 1600, 7, 1.1) + books(900, 1620, 6, 1.1) + books(760, 1560, 4, 0.9);
        const n = lt > ts ? 10 : 2;
        g += lupita({ x: 470, y: 1830, s: 1.12, t, dress: false, shirt: '#5a9e6f', pants: '#3d4b6e', glasses: true, arms: lt > ts ? 'up' : 'hold', mood: lt > ts ? 'shock' : 'happy', sweat: lt > ts });
        g += `<g transform="rotate(${lt > ts ? Math.sin(t * 4) * 4 : 0},470,1300)">${books(470, lt > ts ? 1360 : 1680, n, 0.9)}</g>`;
        return g;
      },
    },
    { // 12. Atlas campeón (20 años)
      at: 'A los veinte,', tag: '20 AÑOS', banner: ['El Atlas, campeón', ''],
      sfx: (at) => [{ t: 0.3, type: 'ding', v: 0.7 }, { t: at('Tu abuelo llora'), type: 'swish', v: 0.6 }, { t: at('Y tú también'), type: 'swish', v: 0.6 }],
      cam: (lt, at) => shot(lt, [[0, W0], [at('Tu abuelo llora'), head(700, 1.12, 1830)], [at('Y tú también'), { x: 480, y: 1380, z: 1.35, sy: 1200 }]]),
      draw(lt, t, at) {
        let g = bg('#1f2848') + stars(4, 40, 1100) + minerva(540, 1440, 1.2) + ground(1440, '#4a4a5a');
        for (let i = 0; i < 40; i++) { const p = (t * 0.25 + i * 0.07) % 1; g += `<rect x="${(i * 137) % 1080}" y="${(-40 + p * 1900).toFixed(0)}" width="14" height="22" fill="${i % 2 ? '#b3262b' : '#1e1a1a'}" transform="rotate(${(t * 200 + i * 30) % 360},${(i * 137) % 1080},${(-40 + p * 1900).toFixed(0)})"/>`; }
        g += abuelo({ x: 700, y: 1830, s: 1.12, t, jersey: 'atlas', arms: 'up', mood: 'big', tears: true });
        g += lupita({ x: 300, y: 1830, s: 1.08, t, ph: 1, jersey: 'chivas', dress: false, pants: '#3d4b6e', arms: 'hold', mood: lt > at('Y tú también') ? 'sad' : 'happy', tears: lt > at('Y tú también') });
        return g;
      },
    },
    { // 13. Tecnología (25 años)
      at: 'A los veinticinco', tag: '25 AÑOS', banner: ['El Silicon Valley mexicano', ''],
      cam: (lt, at) => shot(lt, [[0, W0], [at('porque a'), { x: 420, y: 1400, z: 1.4, sy: 1200 }]]),
      draw(lt, t) {
        let g = bg('#dfe7ec') + `<rect x="100" y="700" width="880" height="340" rx="8" ${st('#bcd9e6')}/>` + Array.from({ length: 6 }, (_, i) => `<rect x="${140 + i * 140}" y="${1040 - (i % 3 + 2) * 70}" width="110" height="${(i % 3 + 2) * 70}" fill="#9fb2c2" stroke="${OUT}" stroke-width="3"/>`).join('') + ground(1460, '#c9c4ba');
        g += lupita({ x: 420, y: 1720, s: 1.1, t, dress: false, shirt: '#3f6fa8', pants: '#2b2b38', glasses: true, arms: 'hold', mood: 'happy' });
        g += table(420, 1560, 520) + laptop(420, 1555, 1);
        g += person({ x: 860, y: 1760, s: 1.05, t, ph: 1, hair: 'curly', hc: '#3a2a20', skin: '#d39b74', shirt: '#7a8794', arms: 'wave', mood: 'big' });
        return g;
      },
    },
    { // 14. Boda (30 años)
      at: 'A los treinta', tag: '30 AÑOS', banner: ['Birria, tequila y mariachi', ''],
      cam: (lt, at) => shot(lt, [[0, W0], [at('hasta las cinco'), { x: 540, y: 1350, z: 1.2, sy: 1150 }]]),
      draw(lt, t, at) {
        const tc = at('hasta las cinco');
        let g = bg(lt > tc ? '#7c6a8f' : '#3a2f5a') + papelPicado(800, t) + lights(-20, 1100, 980, 40, t) + ground(1460, '#5a4a6a');
        g += mariachi({ x: 880, y: 1720, s: 0.9, t, hold: trumpet(1) }) + notes(820, 1250, t, 3);
        g += table(800, 1640, 360) + `<ellipse cx="760" cy="1630" rx="70" ry="22" ${st('#b8362a')}/><rect x="850" y="1530" width="40" height="110" rx="8" ${st('#d9c27a')}/><rect x="860" y="1500" width="20" height="34" ${st('#5a3a22')}/>`;
        const dance = Math.sin(t * 6) * 12;
        g += `<g transform="translate(${dance},0)">${person({ x: 220, y: 1830, s: 1.12, t, skin: '#c98d68', hair: 'short', mustache: true, shirt: '#fbf3e2', jacket: '#2b2b38', tie: '#c23a32', arms: 'up', mood: 'big' })}</g>`;
        g += `<g transform="translate(${-dance},0)">${lupita({ x: 460, y: 1830, s: 1.1, t, ph: 1, shirt: '#ffffff', hat: 'veil', arms: 'up', mood: 'big' })}</g>`;
        if (lt > tc) g += label(540, 1060, '5:00 AM', lt, tc + 0.2);
        return g;
      },
    },
    { // 15. Callback torta (40 años)
      at: 'A los cuarenta', tag: '40 AÑOS', banner: ['Pídela media ahogada', ''],
      sfx: (at) => [{ t: at('Llora.'), type: 'swish', v: 0.6 }, { t: at('Y tú le'), type: 'swish', v: 0.6 }],
      cam: (lt, at) => shot(lt, [[0, W0], [at('Llora.'), head(300, 0.7, 1760)], [at('Y tú le'), { x: 700, y: 1450, z: 1.4, sy: 1200 }]]),
      draw(lt, t, at) {
        const tl = at('Llora.'), td = at('la próxima');
        let g = kitchen();
        g += person({ x: 300, y: 1760, s: 0.7, t, skin: SKIN, hc: HAIR, hair: 'curly', dress: true, shirt: '#f2c94c', mood: lt > tl ? 'sad' : 'happy', tears: lt > tl });
        g += lupita({ x: 820, y: 1820, s: 1.15, t, ph: 1, shirt: '#3f8f7a', arms: lt > td ? 'point' : 'hips', flip: true });
        g += table(500, 1540, 700) + tortaAhogada(470, 1520, 0.9);
        if (lt > td) g += bubble(620, 1140, '¡Pídela media ahogada!', lt, td, { fs: 42, tail: 'right' });
        return g;
      },
    },
    { // 16. Chapala (60 años)
      at: 'A los sesenta', tag: '60 AÑOS', banner: ['Lago de Chapala', ''],
      draw(lt, t) {
        let g = bg('#f3c98b') + sun(800, 980, 80, t, '#ffcf6a') + lake(1450, t) + `<rect x="-20" y="1450" width="1120" height="600" ${st('#d8c3a0')}/>`;
        g += bench(540, 1700, 1.2);
        g += lupita({ x: 380, y: 1840, s: 1.1, t, hair: 'bun', hc: '#d0d0d0', glasses: true, shirt: '#9a7bd6', mood: 'happy' });
        g += person({ x: 700, y: 1840, s: 1.1, t, ph: 1, skin: '#c98d68', hair: 'bald', hc: '#d8d8d8', mustache: true, mc: '#e8e8e8', shirt: '#fbf3e2', hat: 'cap', capColor: '#e9dcc0' });
        return g;
      },
    },
    { // 17. Despedida (85 años)
      at: 'A los ochenta y cinco', tag: '85 AÑOS', banner: ['Te despides', 'red'],
      sfx: (at) => [{ t: at('y las calles'), type: 'swish' }],
      draw(lt, t, at) {
        const tc = at('y las calles');
        if (lt < tc) {
          let g = bg('#3a3550') + `<rect x="-20" y="1380" width="1120" height="600" ${st('#5a4f63')}/>` + table(400, 1460, 480) + frame(400, 1330, 1.3);
          const fl = Math.sin(t * 14) * 4;
          g += `<rect x="600" y="1360" width="40" height="100" ${st('#fbf3e2', 4)}/><path d="M620,1360 q-${14 + fl},-30 0,-60 q${14 + fl},30 0,60 Z" fill="#ffb347" stroke="${OUT}" stroke-width="3"/>`;
          g += mariachi({ x: 860, y: 1830, s: 1.05, t, hold: guitar(1), mood: 'sad' });
          return g;
        }
        let g = street(t, '#f2a46b') + jacaranda(140, 1440, 1.1, t) + jacaranda(560, 1430, 1.25, t) + jacaranda(960, 1440, 1.05, t);
        g += mariachi({ x: 820, y: 1830, s: 1.05, t, hold: trumpet(1) });
        g += lupita({ x: 420, y: 1830, s: 1.1, t, shirt: '#3f8f7a', hair: 'long' }) + person({ x: 600, y: 1840, s: 0.75, t, ph: 2, skin: SKIN, hc: HAIR, hair: 'long', dress: true, shirt: '#e46a9a', mood: 'big' });
        g += petals(t, 60);
        return g;
      },
    },
    { // 18. Cierre
      at: '¿Te gustaría', zoom: false, noSubs: true,
      sfx: () => [{ t: 0.4, type: 'thud', v: 0.7 }],
      draw(lt, t) {
        let g = bg(C.night) + stars(11, 90);
        g += titleLines('¿TE GUSTARÍA NACER', 'EN GUADALAJARA?', 230, lt);
        g += globe([103.35 + lt * 6, -21], { cy: 1130, r: 400, highlight: '484', pin: GDL, pinP: clamp(lt / 0.45) });
        return g;
      },
    },
  ];
})();
