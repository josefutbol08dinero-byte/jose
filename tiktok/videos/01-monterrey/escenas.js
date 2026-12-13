// Escenas: "Naces en Monterrey". Cada escena empieza cuando la voz dice "at".
(function () {
  const { person, bg, ground, cerro, sun, moon, stars, thermometer, houses, grill, cooler, lights, papelPicado, truck, roadSign,
    bubble, table, plate, machacado, tortilla, factory, furnace, stage, notes, bucket, waterTruck, skyline, flags, piggy, frame,
    windowFrame, globe, countryMap, titleLines, pop, rise, clamp, lerp, easeInOut, easeOut, nameTag, st, C, OUT } = L;

  const MTY = [-100.31, 25.67];
  // Reparto (siempre los mismos colores para que el espectador los reconozca)
  const SKIN = '#d9a07a', HAIR = '#2e211a';
  const diego = (o) => person(Object.assign({ skin: SKIN, hc: HAIR, hair: 'short', shirt: '#3f7fbf', pants: '#3d4b6e' }, o));
  const mama = (o) => person(Object.assign({ skin: '#e0ab83', hc: '#3b2418', hair: 'long', dress: true, shirt: '#e0716b' }, o));
  const papa = (o) => person(Object.assign({ skin: '#cf9470', hc: '#2a1d16', hair: 'short', mustache: true, shirt: '#e8dcb8', pants: '#5a4a3a' }, o));
  const abuelo = (o) => person(Object.assign({ skin: '#c98d68', hc: '#d8d8d8', hair: 'bald', mustache: true, mc: '#e8e8e8', glasses: true, shirt: '#9bbf8f', pants: '#6b5a48' }, o));
  const tio = (o) => person(Object.assign({ skin: '#d39b74', hc: '#3a2a20', hair: 'short', shirt: '#c94b3c', pants: '#41506e' }, o));

  const sky = (c) => bg(c);
  function patio(t, night = 0, big = false) {
    const skyC = night > 0 ? mix('#bcd9e6', '#25315a', night) : '#bcd9e6';
    let g = sky(skyC);
    if (night > 0.5) g += `<g opacity="${(night - 0.5) * 2}">${stars(3, 50, 1300)}${moon(860, 520, 60)}</g>`;
    else if (!big) g += sun(880, 930, 55, t);
    g += cerro(big ? -120 : 40, 1380, big ? 1300 : 1000, night > 0.5 ? '#4e6a6a' : '#7f9a8a');
    g += `<rect x="-20" y="1250" width="1120" height="140" ${st(night > 0.5 ? '#8a7a66' : '#d8b98d')}/>`;
    g += ground(1380, night > 0.5 ? '#6f6a5a' : '#cdbb94');
    g += lights(-20, 1100, 820, 60, t);
    return g;
  }
  function mix(a, b, p) {
    const pa = parseInt(a.slice(1), 16), pb = parseInt(b.slice(1), 16);
    const c = [16, 8, 0].map(s => Math.round(lerp((pa >> s) & 255, (pb >> s) & 255, clamp(p))));
    return '#' + c.map(v => v.toString(16).padStart(2, '0')).join('');
  }
  function jerseyIcon(x, y, type, s = 1) {
    const fill = type === 'rayados' ? 'url(#rayas)' : '#f2b705';
    return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-90,-120 L-40,-150 Q0,-130 40,-150 L90,-120 L130,-60 L90,-40 L80,-70 L80,110 L-80,110 L-80,-70 L-90,-40 L-130,-60 Z" ${st(fill, 6)}/><path d="M-40,-150 Q0,-110 40,-150" fill="none" stroke="#1d3f8f" stroke-width="10"/></g>`;
  }
  function tv(x, y, t) {
    const blink = Math.sin(t * 8) > 0;
    return `<g transform="translate(${x},${y})"><rect x="-200" y="-150" width="400" height="260" rx="20" ${st('#3a3a3a')}/><rect x="-176" y="-128" width="352" height="200" rx="8" fill="#5fa35a" stroke="${OUT}" stroke-width="4"/><path d="M0,-128 L0,72" stroke="#e8f2e0" stroke-width="4"/><circle cx="0" cy="-28" r="40" fill="none" stroke="#e8f2e0" stroke-width="4"/><rect x="-150" y="-118" width="300" height="46" rx="6" fill="#1b1b1b"/><text x="0" y="-84" text-anchor="middle" font-family="Mont" font-weight="900" font-size="30" fill="#fff">RAY ${blink ? '1' : '1'} - 1 TIG</text><path d="M-60,110 L-90,160 M60,110 L90,160" stroke="${OUT}" stroke-width="10"/></g>`;
  }
  const kitchenWall = () => bg('#f1d6a8') + `<rect x="-20" y="1180" width="1120" height="760" ${st('#d9b47e')}/>` + `<rect x="60" y="760" width="420" height="200" ${st('#c98d5a')}/><path d="M270,760 L270,960" stroke="${OUT}" stroke-width="5"/><circle cx="250" cy="860" r="9" fill="${OUT}"/><circle cx="290" cy="860" r="9" fill="${OUT}"/><rect x="620" y="740" width="320" height="260" ${st('#bcd9e6')}/><path d="M780,740 L780,1000 M620,870 L940,870" stroke="#a8744a" stroke-width="12"/><rect x="620" y="740" width="320" height="260" fill="none" stroke="${OUT}" stroke-width="5"/>`;

  window.ESCENAS = [
    { // 0. Globo y gancho
      at: '¿Dónde', zoom: false, noSubs: true,
      draw: (lt, t, at) => {
        const tm = at('México.'), tc = at('Monterrey.');
        const p = easeInOut(lt / Math.max(0.6, tm));
        const rot = [lerp(-70, 100.3, p), lerp(-15, -24, p)];
        let g = bg(C.night) + stars(11, 90);
        g += titleLines('¿DÓNDE VAS A', 'NACER HOY?', 330, lt);
        g += globe(rot, { cy: 1180, r: 360, highlight: lt > tm ? '484' : null, pin: MTY, pinP: clamp((lt - tm) / 0.45) });
        if (lt > tm) g += pop(`<text x="540" y="1700" text-anchor="middle" font-family="Mont" font-weight="900" font-size="96" fill="${C.yellow}" stroke="${OUT}" stroke-width="14" paint-order="stroke">MÉXICO</text>`, 540, 1670, lt, tm, 0.3);
        return g;
      },
    },
    { // 1. Mapa de México
      at: 'Monterrey.', trans: 'clouds', zoom: true,
      draw: (lt, t, at) => countryMap('484', MTY, 'MONTERREY', { lt: lt - 0.3, y: 700, h: 1000 }),
    },
    { // 2. Te llamas Diego
      at: 'Te llamas Diego,', banner: ['¡Te llamas Diego!', 'yellow'],
      draw: (lt, t, at) => {
        const tm = at('la mitad');
        if (lt < tm) {
          let g = bg('#cfe0d2') + `<rect x="-20" y="1300" width="1120" height="700" ${st('#b9cbbd')}/>`;
          g += `<rect x="300" y="820" width="480" height="110" rx="8" ${st('#fbf7ee', 5)}/><text x="540" y="895" text-anchor="middle" font-family="Mont" font-weight="900" font-size="58" fill="#3f7fbf">HOSPITAL</text><rect x="80" y="860" width="90" height="90" ${st('#c8433a', 4)}/><path d="M125,875 L125,935 M95,905 L155,905" stroke="#fbf7ee" stroke-width="18"/>`;
          g += mama({ x: 300, y: 1800, s: 1.15, t, arms: 'hold', mood: 'happy' });
          g += L.baby(300, 1590, 1.25, 'DIEGO');
          g += rise(papa({ x: 620, y: 1800, s: 1.15, t, ph: 1 }) + nameTag(620, 1290, 'DIEGO'), lt, at('como tu papá'), 0.35);
          g += rise(abuelo({ x: 890, y: 1800, s: 1.1, t, ph: 2 }) + nameTag(890, 1310, 'DIEGO'), lt, at('como tu abuelo'), 0.35);
          return g;
        }
        // salón de clases: todos se llaman Diego
        let g = bg('#e9dcc0') + `<rect x="140" y="700" width="800" height="340" rx="8" ${st('#3f6b4f')}/><text x="540" y="890" text-anchor="middle" font-family="Hand" font-size="90" fill="#e8efe8">Lista: Diego x 6</text>` + ground(1450, '#c8a87a');
        const cols = ['#3f7fbf', '#e0716b', '#7bbf6a', '#f2b705', '#9a7bd6', '#ef8a3d'];
        for (let i = 0; i < 6; i++) {
          const x = 110 + i * 172, y = 1800 - (i % 2) * 40;
          g += pop(diego({ x, y, s: 0.72, t, ph: i, shirt: cols[i], mood: i % 2 ? 'big' : 'happy', hair: i === 2 ? 'curly' : 'short' }) + nameTag(x, y - 290, 'DIEGO'), x, y - 150, lt, tm + i * 0.08);
        }
        return g;
      },
    },
    { // 3. Naces regio a 40 grados
      at: 'Naces regio,', banner: ['Naces regio, a 40 °C', 'red'],
      draw: (lt, t, at) => {
        const tc = at('con el Cerro');
        let inner = bg('#f3c98b') + sun(820, 780, 70, t) + cerro(-40, 1320, 1150, '#7f9a8a') + `<rect x="-20" y="1300" width="1120" height="300" fill="#c9b48a"/>`;
        let g = bg('#cfe0d2') + windowFrame(120, 600, 840, 720, inner);
        if (lt > tc) g += pop(`<g transform="translate(540,1070)"><rect x="-230" y="-40" width="460" height="70" rx="6" ${st('#fbf7ee', 4)}/><text x="0" y="12" text-anchor="middle" font-family="Hand" font-size="48" fill="${OUT}">Cerro de la Silla</text></g>`, 540, 1070, lt, tc);
        g += `<rect x="-20" y="1330" width="1120" height="700" ${st('#b9cbbd')}/>`;
        g += thermometer(930, 1720, clamp(lt / 1.2) * 0.92, '40°');
        g += mama({ x: 430, y: 1820, s: 1.15, t, arms: 'hold', sweat: true });
        g += L.baby(430, 1610, 1.25);
        return g;
      },
    },
    { // 4. Machacado con huevo
      at: 'A los tres años', tag: '3 AÑOS', banner: ['Desayunas machacado con huevo', 'yellow'],
      draw: (lt, t, at) => {
        let g = kitchenWall();
        g += mama({ x: 830, y: 1650, s: 1.1, t, arms: 'hips' });
        g += diego({ x: 330, y: 1700, s: 0.66, t, mood: 'big', arms: 'up' });
        g += table(540, 1500, 860);
        g += pop(plate(440, 1490, machacado(440, 1490)), 440, 1480, lt, 0.2);
        g += pop(tortilla(680, 1484) + tortilla(684, 1468) + tortilla(678, 1452), 680, 1460, lt, at('en tortilla'));
        const tm = at('Aquí la');
        if (lt > tm) g += bubble(760, 1050, '¡La de maíz, pa\' los tacos!', lt, tm, { fs: 40, tail: 'right' }) + pop(tortilla(860, 1436, true), 860, 1436, lt, tm + 0.2);
        return g;
      },
    },
    { // 5. Carne asada del domingo
      at: 'A los cinco años', tag: '5 AÑOS', banner: ['La carne asada del domingo', 'yellow'],
      draw: (lt, t, at) => {
        const tn = at('y nadie se va');
        const night = clamp((lt - tn) / 0.8);
        let g = patio(t, night);
        g += grill(420, 1640, t, 1.1);
        g += papa({ x: 210, y: 1800, s: 1.15, t, arms: 'hold', hat: 'cap', capColor: '#c94b3c' });
        g += rise(tio({ x: 760, y: 1790, s: 1.1, t, ph: 1, arms: 'wave' }) + tio({ x: 950, y: 1810, s: 1.1, t, ph: 2, shirt: '#5a9e6f', hair: 'curly' }) + cooler(860, 1830, 1), lt, at('tus tíos'), 0.35);
        g += diego({ x: 590, y: 1840, s: 0.72, t, ph: 3, mood: 'big' });
        if (lt > tn + 0.3) g += pop(`<g transform="translate(540,1060)"><circle r="70" ${st('#fbf7ee', 5)}/><path d="M0,0 L0,-46 M0,0 L34,10" stroke="${OUT}" stroke-width="7" stroke-linecap="round"/><text x="0" y="120" text-anchor="middle" font-family="Hand" font-size="54" fill="#fbf7ee">10:00 PM</text></g>`, 540, 1060, lt, tn + 0.3);
        return g;
      },
    },
    { // 6. ¿Rayados o Tigres?
      at: 'A los siete años', tag: '7 AÑOS', banner: ['¿Rayados o Tigres?', 'yellow'],
      draw: (lt, t, at) => {
        const tp = at('Tu papá es'), te = at('Tú eliges'), tc = at('el Clásico');
        let g = bg('#e7cfa8') + `<rect x="-20" y="1380" width="1120" height="600" ${st('#b98c5f')}/>`;
        if (lt < tp) {
          g += pop(jerseyIcon(290, 1080, 'rayados', 1.3), 290, 1080, lt, 0.4) + pop(jerseyIcon(790, 1080, 'tigres', 1.3), 790, 1080, lt, 0.7);
          g += pop(`<text x="540" y="1110" text-anchor="middle" font-family="Mont" font-weight="900" font-size="80" fill="${OUT}">VS</text>`, 540, 1080, lt, 0.55);
          g += diego({ x: 540, y: 1800, s: 0.8, t, mood: 'shock' });
          return g;
        }
        if (lt > tc) g += tv(540, 1060, t);
        g += papa({ x: 790, y: 1810, s: 1.15, t, jersey: 'tigres', arms: lt > tc ? 'up' : 'hips', mood: lt > tc ? 'big' : 'happy' });
        g += rise(diego({ x: 300, y: 1810, s: 0.8, t, ph: 1, jersey: 'rayados', arms: 'cheer', mood: 'big' }), lt, te - tp > 0 ? te - 0.0 : 0, 0.3);
        if (lt > tc) g += bubble(820, 1280, '¡GOOOL!', lt, tc + 0.2, { tail: 'left' }) + bubble(300, 1360, '¡NOOO!', lt, tc + 0.5, { tail: 'left' });
        return g;
      },
    },
    { // 7. Dos climas
      at: 'A los nueve años', tag: '9 AÑOS', banner: ['Dos climas: calor y mucho calor', 'red'],
      draw: (lt, t, at) => {
        const tf = at('Un día'), tn = at('y al siguiente');
        const cold = lt > tf && lt < tn;
        let g;
        if (!cold) {
          g = bg('#f6c983') + sun(540, 1000, 120, t) + `<rect x="-20" y="1380" width="1120" height="600" ${st('#e0b77a')}/>`;
          g += houses(1380, [{ x: -10, w: 260, h: 260, c: '#e8a87c' }, { x: 840, w: 260, h: 300, c: '#f0d27a' }]);
          g += thermometer(880, 1760, lt > tn ? 0.92 : clamp(lt / 1) * 0.8, '40°');
          g += diego({ x: 430, y: 1820, s: 0.95, t, sweat: true, mood: 'shock', shirt: '#f2f2f2' });
        } else {
          g = bg('#aab6c0') + `<g opacity="0.9">${[[200, 820], [700, 900], [430, 760]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="190" ry="70" ${st('#e6eaee', 5)}/>`).join('')}</g>` + `<rect x="-20" y="1380" width="1120" height="600" ${st('#9aa39a')}/>`;
          g += thermometer(880, 1760, 0.2, '8°');
          g += diego({ x: 430, y: 1820, s: 0.95, t, jacket: '#c94b3c', mood: 'happy', arms: 'hold' });
        }
        return g;
      },
    },
    { // 8. McAllen
      at: 'A los diez años', tag: '10 AÑOS', banner: ['De compras en McAllen', 'yellow'],
      draw: (lt, t, at) => {
        const tr = at('y regresas');
        let g = bg('#bcd9e6') + sun(160, 760, 60, t) + `<rect x="-20" y="1420" width="1120" height="600" ${st('#e2c793')}/><rect x="-20" y="1600" width="1120" height="170" ${st('#8b8681')}/>` + Array.from({ length: 7 }, (_, i) => `<rect x="${(i * 180 - (lt * 300) % 180)}" y="1676" width="90" height="16" fill="#f4ecd8"/>`).join('');
        g += roadSign(800, 1440, 'McALLEN, TX', 'USA ➜');
        if (lt < tr) {
          const x = lerp(-300, 620, easeOut(lt / 2.2));
          g += truck(x, 1700, 1, 0, lt);
        } else {
          const x = lerp(1300, 420, easeOut((lt - tr) / 1.6));
          g += `<g transform="translate(${2 * x},0) scale(-1,1)">${truck(x, 1700, 1, 4, lt)}</g>`;
          g += bubble(540, 1100, '¡Hasta el techo!', lt, tr + 1.0);
        }
        return g;
      },
    },
    { // 9. Codo / ahorrativo
      at: 'A los doce años', tag: '12 AÑOS', banner: ['Fama de codo', 'yellow'],
      draw: (lt, t, at) => {
        const ta = at('Tú no eres');
        let g = bg('#e9dcc0') + `<rect x="-20" y="1000" width="1120" height="500" ${st('#d9a05b')}/><rect x="380" y="1120" width="320" height="380" ${st('#8a5a3c')}/><text x="540" y="1090" text-anchor="middle" font-family="Mont" font-weight="900" font-size="54" fill="${OUT}">SECUNDARIA</text>` + ground(1500, '#c8a87a');
        g += person({ x: 760, y: 1820, s: 0.9, t, arms: 'point', flip: true, shirt: '#7bbf6a', hc: '#3a2a20', hair: 'curly', mood: 'big' });
        g += person({ x: 940, y: 1840, s: 0.9, t, ph: 2, arms: 'point', flip: true, shirt: '#ef8a3d', hair: 'long', hc: '#5a3a22', mood: 'big' });
        g += diego({ x: 330, y: 1820, s: 0.9, t, arms: 'hold', mood: lt > ta ? 'happy' : 'flat', hold: piggy(0, -110, 0.8) });
        g += bubble(800, 1260, '¡CODO!', lt, 0.6, { tail: 'right' });
        if (lt > ta) g += bubble(300, 1240, '¡AHORRATIVO!', lt, at('Eres ahorrativo.'), { tail: 'left' });
        return g;
      },
    },
    { // 10. Parque Fundidora
      at: 'A los quince años', tag: '15 AÑOS', banner: ['Parque Fundidora', 'yellow'],
      draw: (lt, t, at) => {
        const tc = at('y hoy');
        const night = clamp((lt - tc) / 0.6);
        let g = bg(mix('#bcd9e6', '#1f2848', night));
        if (night > 0.5) g += stars(5, 40, 1200);
        g += furnace(780, 1450, 1.15);
        g += ground(1450, mix('#b9c79a', '#3e4a3a', night));
        if (night > 0) g += `<g opacity="${night}">${stage(540, 1450, t)}${notes(380, 1200, t, 4)}</g>`;
        const arms = night > 0.5 ? 'up' : 'down';
        g += diego({ x: 300, y: 1820, s: 1.0, t, arms, mood: 'big' });
        g += person({ x: 560, y: 1840, s: 0.98, t, ph: 1, arms, hair: 'long', hc: '#2a1a12', shirt: '#9a7bd6', mood: 'big' });
        g += person({ x: 810, y: 1830, s: 1.0, t, ph: 2, arms, hair: 'short', hc: '#5a3a22', shirt: '#5a9e6f', mood: 'big', glasses: true });
        return g;
      },
    },
    { // 11. Sin agua
      at: 'A los veinte años', tag: '20 AÑOS', banner: ['La ciudad se queda sin agua', 'red'],
      draw: (lt, t, at) => {
        const tr = at('en una de');
        let g = bg('#e9c78f');
        g += rise(skyline(1420, '#a7b6c4'), lt, tr, 0.5, 120);
        g += ground(1420, '#d2b98c');
        g += waterTruck(840, 1640, 1.05);
        const people = [['#3f7fbf', 'short', SKIN, true], ['#e0716b', 'long', '#e0ab83'], ['#7bbf6a', 'bald', '#c98d68'], ['#f2b705', 'curly', '#d39b74']];
        people.forEach(([c, h, sk, isD], i) => {
          const x = 120 + i * 150, y = 1840 - (i % 2) * 20;
          g += person({ x, y, s: 0.82, t, ph: i, shirt: c, hair: h, skin: sk, hc: h === 'bald' ? '#d8d8d8' : '#2e211a', arms: 'hold', mood: 'flat', hold: bucket(0, -96, 0.9, ['#4f8fd6', '#e64b6e', '#7bc96f', '#ff8a3d'][i]) });
        });
        return g;
      },
    },
    { // 12. Parque industrial
      at: 'A los veinticinco', tag: '25 AÑOS', banner: ['Parque industrial', 'yellow'],
      draw: (lt, t, at) => {
        let g = bg('#bcd9e6') + sun(900, 700, 55, t) + factory(560, 1440, 1.25, t) + ground(1440, '#bfc4bf');
        g += pop(flags(130, 1430, t), 400, 1300, lt, at('empresas de'));
        g += diego({ x: 300, y: 1830, s: 1.15, t, hat: 'helmet', mustache: false, shirt: '#3f7fbf', mood: 'happy', arms: 'hips' });
        g += person({ x: 760, y: 1830, s: 1.1, t, ph: 1, hat: 'helmet', shirt: '#7a8794', hair: 'short', hc: '#d7b97a', skin: '#f1c9a8', arms: 'down' });
        return g;
      },
    },
    { // 13. Boda
      at: 'A los treinta', tag: '30 AÑOS', banner: ['Cabrito y cumbia', 'yellow'],
      draw: (lt, t, at) => {
        const tm = at('y la cumbia');
        let g = bg(lt > tm ? '#3a2f5a' : '#f2d9b8') + papelPicado(860, t) + ground(1450, lt > tm ? '#5a4a6a' : '#d8b98d');
        if (lt > tm) g += lights(-20, 1100, 1000, 40, t) + notes(450, 1250, t, 4);
        g += table(820, 1560, 400) + pop(plate(820, 1550, `<path d="M760,1546 q60,-50 120,0 q-60,16 -120,0 Z" ${st('#a0582e', 3)}/>`), 820, 1540, lt, at('hay cabrito'));
        const dance = lt > tm ? Math.sin(t * 6) * 12 : 0;
        g += `<g transform="translate(${dance},0)">${diego({ x: 260, y: 1830, s: 1.15, t, mustache: true, shirt: '#ffffff', jacket: '#2b2b38', tie: '#c8433a', arms: lt > tm ? 'up' : 'down', mood: 'big' })}</g>`;
        g += `<g transform="translate(${-dance},0)">${person({ x: 500, y: 1830, s: 1.1, t, ph: 1, dress: true, shirt: '#ffffff', hat: 'veil', hair: 'long', hc: '#3b2418', skin: '#e3ae86', arms: lt > tm ? 'up' : 'down', mood: 'big' })}</g>`;
        return g;
      },
    },
    { // 14. Ahora tú eres el del asador
      at: 'A los cuarenta,', tag: '40 AÑOS', banner: ['Ahora tú eres el del asador', 'yellow'],
      draw: (lt, t, at) => {
        const tq = at('Y tu hijo');
        let g = patio(t, 0);
        g += grill(420, 1640, t, 1.1);
        g += diego({ x: 210, y: 1800, s: 1.15, t, arms: 'hold', mustache: true, hat: 'cap', capColor: '#c94b3c', shirt: '#3f7fbf' });
        g += person({ x: 700, y: 1830, s: 0.72, t, ph: 2, skin: SKIN, hc: HAIR, hair: 'short', shirt: '#f2b705', mood: 'big' });
        g += cooler(900, 1820, 1);
        if (lt > tq) g += bubble(720, 1140, '¿Rayados o Tigres?', lt, tq + 0.3, { tail: 'left' });
        return g;
      },
    },
    { // 15. La mejor carne de México
      at: 'A los sesenta', tag: '60 AÑOS', banner: ['La mejor carne asada de México', 'yellow'],
      draw: (lt, t, at) => {
        const tn = at('Y nadie');
        let g = patio(t, 0);
        g += table(560, 1560, 600) + plate(560, 1550, `<path d="M480,1546 q40,-36 80,-6 q40,-30 80,6 q-80,18 -160,0 Z" ${st('#8b3b2b', 3)}/>`);
        g += diego({ x: 220, y: 1820, s: 1.12, t, hair: 'bald', hc: '#dcdcdc', mustache: true, mc: '#e6e6e6', glasses: true, arms: 'up', mood: 'big', shirt: '#3f7fbf' });
        g += person({ x: 740, y: 1830, s: 1.08, t, ph: 1, hair: 'bald', hc: '#d0d0d0', skin: '#c98d68', shirt: '#c94b3c', mood: lt > tn ? 'flat' : 'happy' });
        g += person({ x: 930, y: 1840, s: 1.05, t, ph: 2, hair: 'bun', hc: '#cfcfcf', skin: '#e0ab83', dress: true, shirt: '#9a7bd6', mood: lt > tn ? 'flat' : 'happy' });
        g += bubble(300, 1150, '¡La mejor de México!', lt, 0.5, { tail: 'left' });
        if (lt > tn) g += bubble(820, 1290, '...', lt, tn + 0.2, { tail: 'right' });
        return g;
      },
    },
    { // 16. Te despides
      at: 'A los ochenta y cinco', tag: '85 AÑOS', banner: ['Te despides', 'red'],
      draw: (lt, t, at) => {
        const td = at('Y el domingo');
        if (lt < td) {
          let g = bg('#3a3550') + `<rect x="-20" y="1380" width="1120" height="600" ${st('#5a4f63')}/>`;
          g += table(540, 1460, 520) + frame(540, 1330, 1.3);
          const fl = Math.sin(t * 14) * 4;
          g += `<rect x="770" y="1360" width="40" height="100" ${st('#fbf3e2', 4)}/><path d="M790,1360 q-${14 + fl},-30 0,-60 q${14 + fl},30 0,60 Z" fill="#ffb347" stroke="${OUT}" stroke-width="3"/>`;
          return g;
        }
        const lt2 = lt - td;
        let g = bg('#f2a46b') + `<circle cx="820" cy="900" r="120" fill="#ffd27a" opacity="0.9"/>` + cerro(-140, 1400, 1360, '#6f7f86', '#8a9aa0') + ground(1400, '#b8956a') + lights(-20, 1100, 760, 50, t);
        g += grill(380, 1650, t, 1.1);
        g += table(820, 1560, 320) + frame(820, 1440, 0.9);
        g += person({ x: 190, y: 1820, s: 1.12, t, skin: SKIN, hc: HAIR, hair: 'short', mustache: true, shirt: '#f2b705', arms: 'hold', hat: 'cap', capColor: '#1d3f8f' });
        g += rise(person({ x: 600, y: 1850, s: 0.72, t, ph: 2, skin: SKIN, hc: HAIR, shirt: '#3f7fbf', mood: 'happy' }) + mama({ x: 960, y: 1840, s: 1.05, t, ph: 1, hc: '#cfcfcf', hair: 'bun' }), lt2, 0.3, 0.4);
        return g;
      },
    },
    { // 17. Cierre
      at: '¿Te gustaría', zoom: false, noSubs: true,
      draw: (lt, t) => {
        let g = bg(C.night) + stars(11, 90);
        g += titleLines('¿TE GUSTARÍA NACER', 'EN MONTERREY?', 330, lt);
        g += globe([100.3 + lt * 6, -24], { cy: 1180, r: 360, highlight: '484', pin: MTY, pinP: clamp((lt - 0.3) / 0.45) });
        return g;
      },
    },
  ];
})();
