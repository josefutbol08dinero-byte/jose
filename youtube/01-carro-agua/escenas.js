// Short 01: "Si tu carro cae al agua, NO abras la puerta"
(function () {
  const { person, bg, pop, rise, clamp, lerp, easeOut, easeInOut, backOut, st, C, OUT, crossX, esc, sun } = L;

  // ---------- piezas propias ----------
  let uid = 0;
  function sea(y, t, op = 0.9, color = '#4f8fb8') {
    let d = `M-40,${y}`;
    for (let x = -40; x <= 1120; x += 40) d += ` L${x},${(y + Math.sin(x / 70 + t * 2.6) * 12).toFixed(1)}`;
    return `<path d="${d} L1120,2100 L-40,2100 Z" fill="${color}" opacity="${op}" stroke="${OUT}" stroke-width="4"/>` +
      `<path d="${d.replace(/L/g, 'L').replace(/,(\d+(\.\d+)?)/g, (m, n) => ',' + (+n + 40).toFixed(1))}" fill="none" stroke="#a9d3e6" stroke-width="5" opacity="${op * 0.5}"/>`;
  }
  // Carro de lado (mirando a la derecha). Origen: suelo, centro.
  function car(x, y, s = 1, o = {}) {
    const id = 'w' + (uid++);
    const col = o.color || '#d9483b', win = clamp(o.win ?? 0), rot = o.rot || 0;
    const winBack = 'M-75,-268 L-10,-268 L-10,-195 L-130,-195 Z';
    const winFront = 'M10,-268 L118,-268 Q130,-268 138,-256 L182,-195 L10,-195 Z';
    let g = `<defs><clipPath id="${id}"><path d="${winFront}"/></clipPath></defs>`;
    if (o.driver) g += `<g clip-path="url(#${id})">${person({ x: 95, y: -60, s: 0.45, t: o.t || 0, mood: o.mood || 'worry', hair: 'short', shirt: '#3f6fa8', sweat: o.sweat })}</g>`;
    const body = 'M-280,-60 L-280,-150 Q-272,-176 -232,-180 L-150,-186 L-92,-280 Q-82,-292 -62,-292 L120,-292 Q140,-292 152,-280 L212,-192 L268,-178 Q292,-172 292,-142 L292,-60 Z';
    g += `<path d="${body} ${winBack} ${winFront}" fill-rule="evenodd" ${st(col, 5)}/>`;
    g += `<path d="${winBack}" fill="#a9d3e6" opacity="0.65" stroke="${OUT}" stroke-width="4"/>`;
    // vidrio delantero que baja
    g += `<g clip-path="url(#${id})"><path d="${winFront}" transform="translate(0,${(win * 78).toFixed(1)})" fill="#a9d3e6" opacity="0.6"/></g><path d="${winFront}" fill="none" stroke="${OUT}" stroke-width="5"/>`;
    if (o.crack) g += `<g stroke="#fbf7ee" stroke-width="4" fill="none" opacity="${o.crack}"><path d="M170,-200 L120,-230 L90,-215 M170,-200 L130,-260 M170,-200 L100,-205 L60,-240 M170,-200 L150,-250"/></g>`;
    // puerta y manija
    g += `<path d="M8,-192 L8,-66 L200,-66 L206,-188" fill="none" stroke="${OUT}" stroke-width="4"/><rect x="40" y="-160" width="54" height="14" rx="7" ${st('#f1e6d0', 3)}/>`;
    g += `<rect x="270" y="-150" width="22" height="26" rx="6" ${st('#ffe9a8', 3)}/><rect x="-282" y="-145" width="16" height="22" rx="5" ${st('#f08a6a', 3)}/>`;
    for (const wx of [-170, 182]) g += `<circle cx="${wx}" cy="-56" r="56" ${st('#2f2f33', 5)}/><circle cx="${wx}" cy="-56" r="22" ${st('#c9c9cf', 4)}/>`;
    return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})">${g}</g>`;
  }
  function arrow(x, y, len, ang, color = '#2d5aa6', w = 34) {
    return `<g transform="translate(${x},${y}) rotate(${ang})"><path d="M0,${-w / 2} L${len - 60},${-w / 2} L${len - 60},${-w * 1.3} L${len},0 L${len - 60},${w * 1.3} L${len - 60},${w / 2} L0,${w / 2} Z" ${st(color, 5)}/></g>`;
  }
  function tag(x, y, text, color = C.red, size = 64, rot = -3) {
    const w = text.length * size * 0.56 + 60;
    return `<g transform="translate(${x},${y}) rotate(${rot})"><rect x="${-w / 2 + 8}" y="${-size * 0.75 + 8}" width="${w}" height="${size * 1.5}" fill="#000" opacity="0.15"/><rect x="${-w / 2}" y="${-size * 0.75}" width="${w}" height="${size * 1.5}" rx="8" ${st(color, 5)}/><text x="0" y="${size * 0.34}" text-anchor="middle" font-family="Mont" font-weight="900" font-size="${size}" fill="#fbf7ee">${esc(text)}</text></g>`;
  }
  function step(n, text, lt) { // tarjeta "1. CINTURÓN" arriba
    return pop(`<g transform="translate(540,250)"><circle cx="-${text.length * 26 + 70}" cy="0" r="78" ${st(C.yellow, 6)}/><text x="-${text.length * 26 + 70}" y="30" text-anchor="middle" font-family="Mont" font-weight="900" font-size="92" fill="${OUT}">${n}</text><text x="${-text.length * 26 + 20}" y="34" font-family="Mont" font-weight="900" font-size="96" fill="#fbf7ee" stroke="${OUT}" stroke-width="14" paint-order="stroke">${esc(text)}</text></g>`, 540, 250, lt, 0, 0.3);
  }
  function timer(x, y, r, frac, label) {
    const a = -Math.PI / 2 + frac * Math.PI * 2, large = frac > 0.5 ? 1 : 0;
    const ex = x + r * Math.cos(a), ey = y + r * Math.sin(a);
    const col = frac < 0.3 ? C.red : C.yellow;
    return `<circle cx="${x}" cy="${y}" r="${r + 16}" ${st('#fbf7ee', 6)}/>` + (frac > 0.001 ? `<path d="M${x},${y} L${x},${y - r} A${r},${r} 0 ${large} 1 ${ex.toFixed(1)},${ey.toFixed(1)} Z" fill="${col}"/>` : '') +
      `<text x="${x}" y="${y + 40}" text-anchor="middle" font-family="Mont" font-weight="900" font-size="${r * 0.75}" fill="${OUT}">${label}</text>`;
  }
  function phone(x, y, s = 1, t = 0) {
    const ring = Math.sin(t * 40) * 4;
    return `<g transform="translate(${x + ring},${y}) scale(${s})"><rect x="-110" y="-200" width="220" height="400" rx="34" ${st('#2f2f33', 6)}/><rect x="-92" y="-170" width="184" height="320" rx="10" fill="#7fc3e8"/><text x="0" y="-40" text-anchor="middle" font-family="Mont" font-weight="900" font-size="64" fill="#1f4f75">911</text><circle cx="0" cy="70" r="42" ${st('#5ab55a', 4)}/><path d="M-18,60 q8,-14 18,0 q10,14 18,0" fill="none" stroke="#fff" stroke-width="7"/></g>`;
  }
  function hammer(x, y, ang, s = 1) {
    return `<g transform="translate(${x},${y}) rotate(${ang}) scale(${s})"><rect x="-14" y="0" width="28" height="200" rx="10" ${st('#c94b3c', 4)}/><path d="M-70,-30 L70,-30 L60,10 L-60,10 Z" ${st('#9aa0a8', 4)}/><path d="M70,-30 L100,-10 L60,10" ${st('#7a8088', 4)}/></g>`;
  }
  function seatBelt(lt, off) { // cinturón diagonal sobre el pecho, se retira con off 0..1
    const p = easeInOut(off);
    const x1 = lerp(330, 230, p), y1 = lerp(1500, 1420, p), x2 = lerp(560, 260, p), y2 = lerp(1740, 1470, p);
    return `<path d="M${x1},${y1} L${x2},${y2}" stroke="#3b3b40" stroke-width="44" stroke-linecap="round"/><path d="M${x1},${y1} L${x2},${y2}" stroke="#55555c" stroke-width="30" stroke-linecap="round"/>` +
      `<rect x="${x2 - 34}" y="${y2 - 22}" width="68" height="44" rx="8" ${st('#c9c9cf', 4)}/>`;
  }
  function bookmark(x, y, s = 1) { return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-110,-150 L110,-150 L110,170 L0,80 L-110,170 Z" ${st(C.yellow, 8)}/></g>`; }
  function splash(x, y, p) { // gotas que salen al caer
    if (p <= 0 || p >= 1) return '';
    let g = '';
    for (let i = 0; i < 16; i++) {
      const a = -Math.PI * (0.1 + 0.8 * (i / 15)), v = 380 + (i * 97) % 260;
      const px = x + Math.cos(a) * v * p * 1.4, py = y + Math.sin(a) * v * p * 1.6 + 900 * p * p;
      g += `<circle cx="${px.toFixed(0)}" cy="${py.toFixed(0)}" r="${(26 - 14 * p).toFixed(1)}" fill="#cfe7f3" stroke="${OUT}" stroke-width="3" opacity="${1 - p * 0.6}"/>`;
    }
    return g;
  }
  function bridge(y) {
    let g = `<rect x="-20" y="${y}" width="560" height="60" ${st('#9a8f84', 5)}/>`;
    for (let x = 20; x < 540; x += 70) g += `<rect x="${x}" y="${y - 70}" width="14" height="70" ${st('#9a8f84', 3)}/>`;
    g += `<rect x="-20" y="${y - 80}" width="560" height="16" ${st('#b5aba0', 3)}/><rect x="380" y="${y + 60}" width="80" height="700" ${st('#8a8077', 5)}/>`;
    return g;
  }
  const sky = (c1 = '#9fc8e0') => bg(c1) + `<circle cx="880" cy="260" r="70" fill="#ffe9a8" opacity="0.9"/>`;
  const shake = (lt, t0, amp = 14, dur = 0.5) => { const k = clamp(1 - (lt - t0) / dur); return lt < t0 ? 0 : Math.sin(lt * 70) * amp * k; };

  // Gancho (también se usa al final para cerrar el bucle)
  function hook(lt, t, tNo, fall = true) {
    const pf = fall ? clamp(lt / 0.9) : 1;
    const e = pf * pf;
    const cx = lerp(380, 560, pf), cy = lerp(700, 1300, e), rot = lerp(-8, 24, pf);
    let g = sky() + bridge(760);
    g += car(cx, cy, 1, { rot, driver: true, t, mood: 'shock' });
    g += sea(1230, t, 0.88);
    g += splash(560, 1230, fall ? (lt - 0.85) / 0.9 : 0);
    if (lt >= tNo) {
      g += crossX(600, 1180, 90, lt, tNo);
      g += pop(tag(540, 1560, '¡NO ABRAS LA PUERTA!', C.red, 66), 540, 1560, lt, tNo);
    }
    return g;
  }

  window.ESCENAS = [
    { // 0. Gancho: el carro cae al agua
      at: 'Si tu', zoom: false,
      sfx: (at) => [{ t: 0.05, type: 'whoosh' }, { t: 0.85, type: 'splash' }, { t: at('no abras'), type: 'thud', v: 0.8 }],
      cam: (lt) => ({ x: 540 + shake(lt, 0.85), y: 1100, z: 1, sy: 1100 }),
      draw: (lt, t, at) => hook(lt, t, at('no abras')),
    },
    { // 1. La presión del agua
      at: 'El agua empuja',
      sfx: (at) => [{ t: at('cientos'), type: 'pop' }, { t: at('No la'), type: 'thud', v: 0.7 }],
      cam: (lt, at) => lt < at('No la') ? { x: 540, y: 1150, z: 1.05, sy: 1150 } : { x: 600, y: 1100, z: 1.45, sy: 1150, since: at('No la') },
      draw(lt, t, at) {
        const tk = at('cientos'), tn = at('No la');
        let g = bg('#3f7ea6') + `<rect x="0" y="0" width="1080" height="700" fill="#9fc8e0"/>`;
        g += car(540, 1420, 1.25, { driver: true, t, mood: lt > tn ? 'shock' : 'worry', sweat: true });
        g += sea(820, t, 0.55);
        const push = Math.sin(t * 6) * 12;
        for (const [ay, k] of [[1100, 0], [1200, 1], [1300, 2]]) g += pop(arrow(1080 - push, ay, 210, 180, '#2d5aa6', 30), 980, ay, lt, 0.15 + k * 0.12);
        if (lt > tk) g += pop(tag(540, 560 + 330, 'CIENTOS DE KILOS', C.blue, 64), 540, 890, lt, tk);
        if (lt > tn) g += crossX(620, 1220, 70, lt, tn);
        return g;
      },
    },
    { // 2. Menos de un minuto
      at: 'Tienes menos',
      sfx: (at) => { const ev = []; for (let k = 0; k < 10; k++) ev.push({ t: 0.2 + k * 0.28, type: 'tick', v: 0.7 }); return ev; },
      draw(lt, t, at, dur) {
        const p = clamp(lt / dur);
        const sink = easeInOut(p) * 160;
        let g = bg('#9fc8e0') + `<circle cx="880" cy="260" r="70" fill="#ffe9a8" opacity="0.9"/>`;
        g += car(540, 1360 + sink + Math.sin(t * 2) * 8, 1.1, { rot: 4 + Math.sin(t * 1.7) * 2, driver: true, t, mood: 'worry' });
        g += sea(1180, t, 0.88);
        const secs = Math.max(0, Math.round(60 * (1 - p * 0.9)));
        g += pop(timer(540, 980, 120, 1 - p * 0.9, secs + 's'), 540, 980, lt, 0.05);
        g += pop(tag(540, 1620, 'MENOS DE 1 MINUTO', C.red, 60), 540, 1620, lt, 0.4);
        return g;
      },
    },
    { // 3. No llames a nadie
      at: 'No llames',
      sfx: (at) => [{ t: at('nadie.'), type: 'thud', v: 0.6 }],
      draw(lt, t, at) {
        const tn = at('nadie.'), tp = at('No pierdas');
        let g = bg('#f2c98f');
        if (lt < tp) {
          g += pop(phone(540, 1150, 1.3, lt < tn ? t : 0), 540, 1150, lt, 0);
          if (lt > tn) g += crossX(540, 1150, 220, lt, tn);
        } else {
          g += pop(timer(540, 1150, 200, 0.15, '¡YA!'), 540, 1150, lt, tp);
        }
        return g;
      },
    },
    { // 4. Uno: cinturón
      at: 'Uno:', zoom: false,
      sfx: (at) => [{ t: at('quítate') + 0.35, type: 'pop' }],
      draw(lt, t, at) {
        const tq = at('quítate');
        let g = bg('#3f7ea6') + `<rect x="200" y="900" width="420" height="900" rx="60" ${st('#6b5a4a', 6)}/><rect x="250" y="760" width="320" height="200" rx="50" ${st('#7d6a58', 6)}/>`;
        g += person({ x: 420, y: 1820, s: 1.35, t, mood: lt > tq + 0.5 ? 'happy' : 'worry', shirt: '#3f6fa8', arms: 'hold' });
        g += seatBelt(lt, clamp((lt - tq - 0.2) / 0.5));
        g += `<rect x="540" y="1730" width="90" height="70" rx="12" ${st('#2f2f33', 4)}/>`;
        g += step(1, 'CINTURÓN', lt);
        return g;
      },
    },
    { // 5. Dos: ventana (bajarla, o romper la esquina; nunca el parabrisas)
      at: 'Dos:', zoom: false,
      sfx: (at) => [{ t: at('rómpela') + 0.25, type: 'crack' }, { t: at('Nunca'), type: 'thud', v: 0.7 }],
      cam: (lt, at) => {
        const tr = at('Si no'), tn = at('Nunca');
        if (lt < tr) return { x: 600, y: 1080, z: 1.35, sy: 1150 };
        if (lt < tn) return { x: 700, y: 1060, z: 1.8, sy: 1150, since: tr };
        return { x: 540, y: 1150, z: 1, sy: 1150, since: tn };
      },
      draw(lt, t, at) {
        const tr = at('Si no'), tb = at('rómpela'), tn = at('Nunca');
        let g = bg('#3f7ea6') + `<rect x="0" y="0" width="1080" height="760" fill="#9fc8e0"/>`;
        if (lt < tn) {
          const win = lt < tr ? easeOut(lt / 1.2) * 0.35 : 0.0;
          g += car(540, 1420, 1.25, { driver: true, t, mood: 'worry', win, crack: lt > tb + 0.3 ? 1 : 0 });
          g += sea(1060, t, 0.55);
          if (lt >= tr) {
            const hit = clamp((lt - tb) / 0.3);
            g += hammer(860 - hit * 40, 1100 - hit * 30, lerp(40, 10, hit), 1.1);
            if (lt > tb + 0.25) g += pop(tag(780, 800, '¡EN LA ESQUINA!', C.red, 50), 780, 800, lt, tb + 0.25);
          }
        } else {
          // parabrisas visto de frente con X
          g += `<g transform="translate(540,1250)"><path d="M-380,180 L-300,-160 Q-290,-190 -250,-190 L250,-190 Q290,-190 300,-160 L380,180 Z" ${st('#d9483b', 6)}/><path d="M-300,40 L-240,-150 L240,-150 L300,40 Z" fill="#a9d3e6" opacity="0.75" stroke="${OUT}" stroke-width="5"/><rect x="-420" y="160" width="840" height="140" rx="30" ${st('#d9483b', 6)}/><circle cx="-290" cy="230" r="40" ${st('#ffe9a8', 4)}/><circle cx="290" cy="230" r="40" ${st('#ffe9a8', 4)}/></g>`;
          g += crossX(540, 1150, 170, lt, tn + 0.1);
          g += pop(tag(540, 1620, 'NO SE ROMPE', C.red, 66), 540, 1620, lt, tn + 0.3);
        }
        g += step(2, 'VENTANA', lt);
        return g;
      },
    },
    { // 6. Tres: los niños primero
      at: 'Tres:', zoom: false,
      sfx: (at) => [{ t: at('después'), type: 'pop' }],
      draw(lt, t, at) {
        const td = at('después');
        let g = bg('#9fc8e0') + `<circle cx="880" cy="260" r="70" fill="#ffe9a8" opacity="0.9"/>`;
        g += car(540, 1500, 1.1, { rot: 3, t });
        // niño sale primero, sube al techo
        const pk = easeOut(clamp((lt - 0.4) / 0.9));
        g += person({ x: lerp(620, 470, pk), y: lerp(1330, 1170, pk), s: 0.62, t, mood: 'happy', hair: 'curly', shirt: '#f0b43c', arms: 'up' });
        const pa = easeOut(clamp((lt - td) / 0.8));
        if (lt > td) g += person({ x: lerp(640, 640, pa), y: lerp(1360, 1180, pa), s: 0.8, t, mood: 'happy', shirt: '#3f6fa8', arms: 'wave' });
        g += sea(1290, t, 0.88);
        g += step(3, 'FUERA', lt);
        return g;
      },
    },
    { // 7. Resumen
      at: 'Cinturón, ventana,', zoom: false,
      draw(lt, t, at) {
        let g = bg(C.night);
        const items = [['CINTURÓN', 0], ['VENTANA', at('ventana,')], ['FUERA', at('fuera.')]];
        items.forEach(([txt, t0], k) => {
          const y = 900 + k * 230;
          g += pop(`<g transform="translate(540,${y})"><circle cx="-330" cy="0" r="80" ${st(C.yellow, 6)}/><text x="-330" y="32" text-anchor="middle" font-family="Mont" font-weight="900" font-size="90" fill="${OUT}">${k + 1}</text><text x="-210" y="36" font-family="Mont" font-weight="900" font-size="104" fill="#fbf7ee">${txt}</text></g>`, 540, y, lt, t0);
        });
        return g;
      },
      sfx: (at) => [{ t: 0, type: 'pop' }, { t: at('ventana,'), type: 'pop' }, { t: at('fuera.'), type: 'pop' }],
    },
    { // 8. Guarda + bucle al gancho
      at: 'Guarda este', zoom: false,
      sfx: (at) => [{ t: 0.1, type: 'ding' }, { t: at('Y recuerda'), type: 'whoosh' }, { t: at('no abras'), type: 'thud', v: 0.8 }],
      draw(lt, t, at) {
        const tr = at('Y recuerda');
        if (lt < tr) {
          let g = bg('#f2c98f') + pop(bookmark(540, 1120, 1.5), 540, 1120, lt, 0.05);
          g += pop(tag(540, 1560, 'PUEDE SALVAR UNA VIDA', C.blue, 54), 540, 1560, lt, 0.5);
          return g;
        }
        return hook(lt - tr, t, at('no abras') - tr);
      },
    },
  ];
})();
