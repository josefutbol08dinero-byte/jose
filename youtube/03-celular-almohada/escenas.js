// Short 03: "Nunca cargues el celular debajo de la almohada"
(function () {
  const { person, bg, pop, clamp, lerp, easeOut, easeInOut, st, C, OUT, crossX, esc } = L;
  const { tag, popTag, step, thermo, flame, spark, bookmark, saveScene, shake } = S;

  function room(t, win = true) {
    let g = bg('#26304f') + (win ? `<rect x="700" y="760" width="260" height="300" ${st('#1b2340', 6)}/><path d="M830,760 L830,1060 M700,910 L960,910" stroke="#4a5680" stroke-width="10"/><circle cx="770" cy="830" r="30" fill="#f6efcf" opacity="0.85"/>` : '');
    g += `<rect x="-20" y="1560" width="1120" height="420" fill="#3a3550" stroke="${OUT}" stroke-width="4"/>`;
    return g;
  }
  function phone(x, y, s = 1, o = {}) {
    const glow = o.glow || 0, sc = o.screen || '#7fc3e8';
    let g = '';
    if (glow) g += `<circle cx="0" cy="0" r="${220 + Math.sin((o.t || 0) * 8) * 15}" fill="#ff5a3a" opacity="${0.35 * glow}"/>`;
    g += `<rect x="-90" y="-170" width="180" height="340" rx="30" ${st('#2f2f33', 6)}/><rect x="-74" y="-146" width="148" height="280" rx="10" fill="${sc}"/>`;
    if (o.batt != null) {
      const b = clamp(o.batt), bc = o.battColor || '#5ab55a';
      g += `<rect x="-44" y="-50" width="88" height="140" rx="10" fill="none" stroke="${OUT}" stroke-width="6"/><rect x="-16" y="-64" width="32" height="16" rx="4" fill="${OUT}"/><rect x="-34" y="${80 - 120 * b}" width="68" height="${120 * b}" rx="6" fill="${bc}"/>`;
    }
    if (o.cable) g += `<path d="M0,170 Q0,260 ${o.cable},320" fill="none" stroke="#e8e8e8" stroke-width="12"/><path d="M0,170 Q0,260 ${o.cable},320" fill="none" stroke="${OUT}" stroke-width="3" opacity="0.4"/>`;
    return `<g transform="translate(${x},${y}) rotate(${o.rot || 0}) scale(${s})">${g}</g>`;
  }
  function bed(lift, t) {
    let g = `<rect x="80" y="1250" width="920" height="300" rx="30" ${st('#7a5a9a', 6)}/><rect x="60" y="1100" width="60" height="460" rx="14" ${st('#8a5a34', 5)}/>`;
    g += `<path d="M120,1250 L1000,1250 L1000,1420 L120,1420 Z" ${st('#9fb8e6', 5)}/>`;
    g += phone(380, 1225, 0.62, { rot: 90, glow: lift > 0 ? 1.6 : 0.8, t, screen: lift > 0 ? '#ff8a6a' : '#7fc3e8' });
    g += `<g transform="translate(380,${1190 - lift * 300}) rotate(${-lift * 8})"><ellipse cx="0" cy="0" rx="230" ry="80" ${st('#fbf7ee', 6)}/><path d="M-150,-10 Q0,30 150,-10" fill="none" stroke="#d9d0bd" stroke-width="5"/></g>`;
    return g;
  }
  function heatWaves(x, y, t, n = 3) {
    let g = '';
    for (let i = 0; i < n; i++) { const dx = (i - 1) * 80, ph = (t * 1.5 + i * 0.33) % 1; g += `<path d="M${x + dx},${y - ph * 160} q20,-30 0,-60 q-20,-30 0,-60" fill="none" stroke="#ff7a4a" stroke-width="9" stroke-linecap="round" opacity="${1 - ph}"/>`; }
    return g;
  }
  function hook(lt, t, tAl) {
    const lift = easeOut(clamp((lt - tAl) / 0.4));
    let g = room(t) + bed(lift, t);
    if (lift > 0.5) g += heatWaves(380, 1150, t);
    if (lt >= 0.1) g += pop(tag(700, 1660, '¡NUNCA!', C.red, 100), 700, 1660, lt, 0.1);
    if (lt >= tAl) g += crossX(380, 1225, 140, lt, tAl + 0.15);
    return g;
  }

  window.ESCENAS = [
    { at: 'Nunca cargues', zoom: false,
      sfx: (at) => [{ t: 0.1, type: 'thud', v: 0.8 }, { t: at('almohada.'), type: 'whoosh' }],
      cam: (lt, at) => ({ x: 540 + shake(lt, 0.1, 10), y: 1150, z: 1, sy: 1150 }),
      draw: (lt, t, at) => hook(lt, t, at('almohada.')),
    },
    { at: 'Mientras carga,',
      sfx: (at) => [{ t: at('la almohada'), type: 'pop' }],
      draw(lt, t, at) {
        const ta = at('la almohada'), dur = 3;
        const lvl = lt < ta ? lerp(0.2, 0.45, clamp(lt / ta)) : lerp(0.45, 0.9, clamp((lt - ta) / 1.2));
        let g = bg('#3f7ea6');
        g += phone(380, 1250, 1.3, { batt: 0.6, t, cable: 60 }) + heatWaves(380, 1000, t, lt > ta ? 3 : 2);
        if (lt > ta) g += pop(`<g transform="translate(380,${1250})"><ellipse cx="0" cy="0" rx="300" ry="130" ${st('#fbf7ee', 6)}/><path d="M-200,-20 Q0,30 200,-20" fill="none" stroke="#d9d0bd" stroke-width="6"/></g>`, 380, 1250, lt, ta);
        g += thermo(850, 1480, lvl, lt);
        if (lt > ta + 0.6) g += popTag(540, 1720, 'ATRAPA EL CALOR', lt, ta + 0.6, C.red, 60);
        return g;
      },
    },
    { at: 'Con demasiado',
      sfx: (at) => [{ t: at('hinchar,') , type: 'pop' }, { t: at('incendiarse.'), type: 'crack' }],
      draw(lt, t, at) {
        const th = at('hinchar,'), ti = at('incendiarse.');
        const sw = easeOut(clamp((lt - th) / 0.8));
        let g = bg('#26304f');
        g += `<g transform="translate(540,1250)"><rect x="${-200 - sw * 40}" y="${-300 - sw * 10}" width="${400 + sw * 80}" height="${600 + sw * 20}" rx="${40 + sw * 160}" ${st('#c9c9cf', 7)}/><text x="0" y="20" text-anchor="middle" font-family="Mont" font-weight="900" font-size="80" fill="${OUT}">BATERÍA</text></g>`;
        if (lt > th) g += popTag(540, 830, 'SE HINCHA', lt, th, '#ef8a3d', 66);
        if (lt > ti) { g += flame(420, 1000, 1.3, t) + flame(660, 980, 1.1, t + 1); g += popTag(540, 1720, 'CASOS RAROS', lt, ti + 0.2, C.red, 56); }
        return g;
      },
    },
    { at: 'Por eso',
      draw(lt, t, at) {
        let g = bg('#f2c98f');
        g += pop(`<g transform="translate(540,1200) rotate(-4)"><rect x="-300" y="-380" width="600" height="760" rx="16" ${st('#fbf7ee', 7)}/><rect x="-300" y="-380" width="600" height="130" rx="16" ${st('#2d5aa6', 7)}/><text x="0" y="-292" text-anchor="middle" font-family="Mont" font-weight="900" font-size="64" fill="#fbf7ee">MANUAL</text><path d="M0,-180 L110,10 L-110,10 Z" ${st(C.yellow, 7)}/><text x="0" y="-20" text-anchor="middle" font-family="Mont" font-weight="900" font-size="110" fill="${OUT}">!</text><text x="0" y="120" text-anchor="middle" font-family="Mont" font-weight="900" font-size="44" fill="${OUT}">NO LO CUBRAS</text><text x="0" y="180" text-anchor="middle" font-family="Mont" font-weight="900" font-size="44" fill="${OUT}">MIENTRAS CARGA</text><path d="M-220,260 L220,260 M-220,310 L140,310" stroke="#c9c0ad" stroke-width="12" stroke-linecap="round"/></g>`, 540, 1200, lt, 0.1);
        return g;
      },
    },
    { at: 'Y si',
      sfx: (at) => [{ t: at('pelado,'), type: 'crack' }],
      draw(lt, t, at) {
        const tp = at('pelado,');
        let g = bg('#3f7ea6');
        g += `<g transform="translate(330,1150)"><rect x="-110" y="-130" width="220" height="200" rx="26" ${st('#fbf7ee', 6)}/><rect x="-60" y="-200" width="22" height="80" ${st('#c9c9cf', 4)}/><rect x="38" y="-200" width="22" height="80" ${st('#c9c9cf', 4)}/><text x="0" y="-10" text-anchor="middle" font-family="Mont" font-weight="900" font-size="40" fill="#aaa">???</text></g>`;
        g += `<path d="M330,1220 Q330,1420 600,1420 Q820,1420 820,1300" fill="none" stroke="${OUT}" stroke-width="22"/><path d="M330,1220 Q330,1420 600,1420 Q820,1420 820,1300" fill="none" stroke="#e8e8e8" stroke-width="14"/>`;
        if (lt > tp) { g += `<path d="M580,1410 L600,1395 L620,1425 L640,1405" stroke="#c94b3c" stroke-width="8" fill="none"/>` + spark(610, 1410, t); }
        g += phone(820, 1150, 0.8, { batt: 0.4, t });
        g += popTag(540, 1720, 'MÁS RIESGO', lt, tp + 0.2, C.red, 66);
        return g;
      },
    },
    { at: 'Haz esto:', zoom: false,
      cam: () => ({ x: 600, y: 1300, z: 1.35, sy: 1250 }),
      sfx: (at) => [{ t: 0.3, type: 'ding' }],
      draw(lt, t, at) {
        let g = room(t, false);
        g += `<rect x="80" y="1400" width="420" height="160" rx="20" ${st('#7a5a9a', 5)}/><ellipse cx="290" cy="1395" rx="140" ry="45" ${st('#fbf7ee', 5)}/>`;
        g += `<rect x="620" y="1340" width="360" height="40" rx="8" ${st('#a8744a', 5)}/><path d="M660,1380 L660,1560 M940,1380 L940,1560" stroke="${OUT}" stroke-width="16"/>`;
        g += phone(800, 1275, 0.35, { rot: 90, batt: null, t, screen: '#7fe39a' });
        g += pop(`<g transform="translate(800,1050)"><circle r="90" ${st('#5ab55a', 7)}/><path d="M-40,0 L-10,32 L44,-30" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></g>`, 800, 1050, lt, 0.5);
        g += step('✓', 'EN LA MESA', lt, 84);
        return g;
      },
    },
    { at: 'Mándale este', zoom: false,
      sfx: (at) => [{ t: 0.1, type: 'ding' }, { t: at('Y recuerda'), type: 'whoosh' }, { t: at('almohada.'), type: 'whoosh' }],
      draw(lt, t, at) {
        const tr = at('Y recuerda');
        if (lt < tr) return saveScene(lt, 'MÁNDASELO');
        return hook(lt - tr, t, at('almohada.') - tr);
      },
    },
  ];
})();
