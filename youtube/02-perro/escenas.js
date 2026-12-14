// Short 02: "Si te persigue un perro, NO corras"
(function () {
  const { person, bg, pop, clamp, lerp, easeOut, easeInOut, st, C, OUT, crossX, esc } = L;
  const { tag, popTag, step, bars, eye, dog, street, recap, saveScene, shake } = S;
  const kid = (o) => person(Object.assign({ shirt: '#3f6fa8', hair: 'short', skin: '#c98a5e' }, o));

  function hook(lt, t, tNo) {
    const run = lt < tNo;
    const k = run ? lt : tNo;
    let g = street(t);
    const px = 420 + k * 120, dx = px - 470;
    g += dog(dx, 1700, 1.15, { t, run, mood: 'angry', flip: true });
    g += kid({ x: px, y: 1720, s: 1.0, t: run ? t * 3 : t, mood: 'shock', arms: 'up', sweat: true, flip: false });
    if (!run) {
      g += crossX(px, 1500, 150, lt, tNo);
      g += pop(tag(540, 1100, '¡NO CORRAS!', C.red, 80), 540, 1100, lt, tNo);
    }
    return g;
  }

  window.ESCENAS = [
    { at: 'Si te', zoom: false,
      sfx: (at) => [{ t: 0.05, type: 'whoosh' }, { t: at('no corras.'), type: 'thud', v: 0.9 }],
      cam: (lt, at) => ({ x: 540 + shake(lt, at('no corras.')), y: 1420, z: 1.25, sy: 1250 }),
      draw: (lt, t, at) => hook(lt, t, at('no corras.')),
    },
    { at: 'Correr despierta',
      sfx: (at) => [{ t: at('y un'), type: 'pop' }],
      draw(lt, t, at) {
        const ty = at('y un');
        let g = bg('#3f7ea6');
        if (lt < ty) {
          g += dog(560, 1500, 1.6, { t, mood: 'angry', flip: true });
          g += pop(tag(540, 1000, 'INSTINTO DE CAZADOR', C.red, 62), 540, 1000, lt, 0.3);
        } else {
          g += bars([['PERRO', 45, 50, C.red, ty], ['TÚ', 20, 50, '#5aa9d6', ty + 0.4]], lt, 980);
          g += `<text x="540" y="1640" text-anchor="middle" font-family="Mont" font-weight="900" font-size="54" fill="#fbf7ee" opacity="${clamp((lt - ty - 0.8) / 0.3)}">KM/H</text>`;
        }
        return g;
      },
    },
    { at: 'Haz esto:', zoom: false,
      draw(lt, t, at) {
        let g = bg('#9fc7b8') + `<rect x="-20" y="1700" width="1120" height="300" ${st('#cbb58e')}/>`;
        g += `<g transform="translate(250,1700)"><rect x="-30" y="-300" width="60" height="300" ${st('#8a5a34')}/><circle cx="0" cy="-380" r="150" ${st('#5a9e6f')}/><circle cx="-90" cy="-300" r="90" ${st('#5a9e6f')}/><circle cx="90" cy="-310" r="95" ${st('#5a9e6f')}/></g>`;
        g += kid({ x: 680, y: 1720, s: 1.25, t: 0, mood: 'flat', arms: 'down' });
        g += step(1, 'QUIETO', lt);
        return g;
      },
    },
    { at: 'No lo', zoom: false,
      sfx: (at) => [{ t: 0.3, type: 'thud', v: 0.6 }],
      draw(lt, t, at) {
        let g = bg('#f2c98f') + pop(eye(540, 1150, 1.6), 540, 1150, lt, 0) + crossX(540, 1150, 230, lt, 0.3);
        g += popTag(540, 1560, 'ES UN DESAFÍO', lt, at('Para él,'), C.red, 66);
        g += step(2, 'NO LO MIRES', lt, 84);
        return g;
      },
    },
    { at: 'Ponte de', zoom: false,
      draw(lt, t, at) {
        let g = street(t);
        g += dog(330, 1700, 1.05, { t, mood: 'angry', flip: true });
        g += kid({ x: 760, y: 1720, s: 1.1, t, mood: 'worry', arms: 'down', flip: true });
        const th = at('háblale');
        if (lt > th) g += pop(`<g transform="translate(760,1050)"><path d="M-230,-90 Q-230,-150 -170,-150 L170,-150 Q230,-150 230,-90 L230,20 Q230,80 170,80 L-40,80 L-100,150 L-90,80 L-170,80 Q-230,80 -230,20 Z" ${st('#fbf7ee', 5)}/><text x="0" y="-15" text-anchor="middle" font-family="Hand" font-size="74" fill="${OUT}">tranquilo...</text></g>`, 760, 1050, lt, th);
        g += step(3, 'DE LADO', lt);
        return g;
      },
    },
    { at: 'Si llevas', zoom: false,
      draw(lt, t, at) {
        const tp = at('ponla');
        let g = street(t);
        g += dog(300, 1700, 1.05, { t, mood: 'angry', flip: true });
        g += kid({ x: 760, y: 1720, s: 1.1, t, mood: 'worry', arms: 'hold', flip: true });
        const p = easeOut(clamp((lt - tp) / 0.5));
        g += `<g transform="translate(${lerp(820, 580, p)},${lerp(1640, 1600, p)}) scale(0.85)"><rect x="-90" y="-120" width="180" height="230" rx="40" ${st('#c94b3c', 6)}/><rect x="-60" y="-20" width="120" height="80" rx="14" ${st('#a83a2e', 4)}/><path d="M-50,-120 Q0,-190 50,-120" fill="none" stroke="${OUT}" stroke-width="10"/></g>`;
        g += step(4, 'ESCUDO', lt);
        return g;
      },
    },
    { at: 'Cuando pierda', zoom: false,
      draw(lt, t, at, dur) {
        const ta = at('aléjate');
        const p = easeInOut(clamp((lt - ta) / (dur - ta)));
        let g = street(t);
        g += dog(300, 1700, 1.05, { t, mood: lt > 0.4 ? 'sit' : 'calm', flip: true });
        g += kid({ x: lerp(700, 960, p), y: 1720, s: 1.1, t: t * 0.4, mood: 'flat', arms: 'down', flip: true });
        if (lt > ta) g += pop(S.arrow(620, 1150, 260, 0, '#5a9e6f', 30), 750, 1150, lt, ta);
        g += step(5, 'DESPACIO', lt);
        return g;
      },
    },
    { at: 'Y si', zoom: false,
      sfx: (at) => [{ t: at('hazte') , type: 'pop' }],
      draw(lt, t, at) {
        const th = at('hazte');
        let g = bg('#3f7ea6') + `<rect x="-20" y="1500" width="1120" height="500" ${st('#cbb58e')}/>`;
        if (lt < th) g += kid({ x: 540, y: 1520, s: 1.3, t, mood: 'shock', arms: 'up' });
        else {
          // bolita: cuerpo redondo + manos en la nuca
          g += pop(`<g transform="translate(540,1400)"><ellipse cx="0" cy="40" rx="230" ry="150" ${st('#3f6fa8', 6)}/><circle cx="-150" cy="-20" r="102" ${st('#3a2418', 5)}/><ellipse cx="-110" cy="-110" rx="70" ry="34" ${st('#c98a5e', 5)}/><ellipse cx="-190" cy="-100" rx="60" ry="30" ${st('#c98a5e', 5)}/></g>`, 540, 1400, lt, th);
          g += popTag(540, 1000, 'PROTEGE EL CUELLO', lt, th + 0.4, C.red, 62);
        }
        return g;
      },
    },
    { at: 'Guárdalo y', zoom: false,
      sfx: (at) => [{ t: 0.1, type: 'ding' }, { t: at('Y recuerda'), type: 'whoosh' }, { t: at('no corras.'), type: 'thud', v: 0.9 }],
      cam: (lt, at) => ({ x: 540 + shake(lt, at('no corras.')), y: 1150, z: 1, sy: 1150 }),
      draw(lt, t, at) {
        const tr = at('Y recuerda');
        if (lt < tr) return saveScene(lt, 'COMPÁRTELO');
        return hook(lt - tr, t, at('no corras.') - tr);
      },
    },
  ];
})();
