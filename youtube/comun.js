// Piezas comunes de los Shorts de "Sabas esto" (window.S). Se carga antes de cada escenas.js.
(function () {
  const { person, bg, pop, clamp, lerp, easeOut, easeInOut, st, C, OUT, crossX, esc } = L;

  // Etiqueta roja/azul inclinada con texto grande
  function tag(x, y, text, color = C.red, size = 64, rot = -3) {
    const w = text.length * size * 0.56 + 60;
    return `<g transform="translate(${x},${y}) rotate(${rot})"><rect x="${-w / 2 + 8}" y="${-size * 0.75 + 8}" width="${w}" height="${size * 1.5}" fill="#000" opacity="0.15"/><rect x="${-w / 2}" y="${-size * 0.75}" width="${w}" height="${size * 1.5}" rx="8" ${st(color, 5)}/><text x="0" y="${size * 0.34}" text-anchor="middle" font-family="Mont" font-weight="900" font-size="${size}" fill="#fbf7ee">${esc(text)}</text></g>`;
  }
  const popTag = (x, y, text, lt, t0, color, size) => lt >= t0 ? pop(tag(x, y, text, color, size), x, y, lt, t0) : '';
  // Paso numerado arriba: (1) CINTURÓN
  function step(n, text, lt, size = 96) {
    const w = text.length * size * 0.6;
    const cx = 540 - w / 2 - 40;
    return pop(`<g><circle cx="${cx - 50}" cy="250" r="${size * 0.8}" ${st(C.yellow, 6)}/><text x="${cx - 50}" y="${250 + size * 0.32}" text-anchor="middle" font-family="Mont" font-weight="900" font-size="${size * 0.95}" fill="${OUT}">${n}</text><text x="${cx + 50}" y="${250 + size * 0.35}" font-family="Mont" font-weight="900" font-size="${size}" fill="#fbf7ee" stroke="${OUT}" stroke-width="14" paint-order="stroke">${esc(text)}</text></g>`, 540, 250, lt, 0, 0.3);
  }
  function timer(x, y, r, frac, label) {
    const a = -Math.PI / 2 + frac * Math.PI * 2, large = frac > 0.5 ? 1 : 0;
    const ex = x + r * Math.cos(a), ey = y + r * Math.sin(a);
    const col = frac < 0.3 ? C.red : C.yellow;
    return `<circle cx="${x}" cy="${y}" r="${r + 16}" ${st('#fbf7ee', 6)}/>` + (frac > 0.001 ? `<path d="M${x},${y} L${x},${y - r} A${r},${r} 0 ${large} 1 ${ex.toFixed(1)},${ey.toFixed(1)} Z" fill="${col}"/>` : '') +
      `<text x="${x}" y="${y + r * 0.27}" text-anchor="middle" font-family="Mont" font-weight="900" font-size="${r * 0.75}" fill="${OUT}">${label}</text>`;
  }
  function bookmark(x, y, s = 1) { return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-110,-150 L110,-150 L110,170 L0,80 L-110,170 Z" ${st(C.yellow, 8)}/></g>`; }
  function arrow(x, y, len, ang, color = '#2d5aa6', w = 34) {
    return `<g transform="translate(${x},${y}) rotate(${ang})"><path d="M0,${-w / 2} L${len - 60},${-w / 2} L${len - 60},${-w * 1.3} L${len},0 L${len - 60},${w * 1.3} L${len - 60},${w / 2} L0,${w / 2} Z" ${st(color, 5)}/></g>`;
  }
  function bars(items, lt, y0 = 900) { // [[label, value, max, color, t0]]
    let g = '';
    items.forEach(([label, val, max, color, t0], k) => {
      const y = y0 + k * 260, p = easeOut(clamp((lt - t0) / 0.6)), w = 760 * (val / max) * p;
      g += `<text x="160" y="${y - 30}" font-family="Mont" font-weight="900" font-size="64" fill="#fbf7ee" stroke="${OUT}" stroke-width="10" paint-order="stroke">${esc(label)}</text>`;
      g += `<rect x="160" y="${y}" width="${Math.max(1, w).toFixed(0)}" height="100" rx="14" ${st(color, 5)}/>`;
      if (p > 0.6) g += `<text x="${160 + w + 20}" y="${y + 70}" font-family="Mont" font-weight="900" font-size="60" fill="#fbf7ee" stroke="${OUT}" stroke-width="10" paint-order="stroke">${esc(String(Math.round(val * p)))}</text>`;
    });
    return g;
  }
  function thermo(x, y, level, lt) { // termómetro grande, level 0..1
    const h = 520, f = clamp(level);
    const col = f > 0.7 ? C.red : f > 0.4 ? '#ef8a3d' : '#5aa9d6';
    return `<g transform="translate(${x},${y})"><rect x="-50" y="${-h}" width="100" height="${h}" rx="50" ${st('#fbf7ee', 6)}/><rect x="-26" y="${-h * f - 10}" width="52" height="${h * f + 10}" rx="26" fill="${col}"/><circle cx="0" cy="40" r="90" ${st(col, 6)}/>${[0.25, 0.5, 0.75].map(k => `<path d="M50,${-h * k} L80,${-h * k}" stroke="${OUT}" stroke-width="5"/>`).join('')}</g>`;
  }
  function flame(x, y, s = 1, t = 0) {
    const f = Math.sin(t * 18) * 0.06 + 1;
    return `<g transform="translate(${x},${y}) scale(${s},${s * f})"><path d="M0,0 C-80,-20 -90,-120 -30,-200 C-30,-140 0,-130 10,-170 C40,-120 90,-80 70,-20 C60,0 30,8 0,0 Z" ${st('#ef7a2d', 5)}/><path d="M0,-10 C-36,-20 -40,-70 -10,-110 C0,-80 20,-80 26,-100 C44,-70 50,-30 30,-12 Z" fill="#ffd23f"/></g>`;
  }
  function spark(x, y, t) {
    if (Math.sin(t * 23) < 0.2) return '';
    let g = ''; for (let i = 0; i < 6; i++) { const a = i * 1.05 + t * 9; g += `<path d="M${x},${y} L${(x + Math.cos(a) * 55).toFixed(0)},${(y + Math.sin(a) * 55).toFixed(0)}" stroke="#ffd23f" stroke-width="7" stroke-linecap="round"/>`; }
    return g;
  }
  function eye(x, y, s = 1) { return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-160,0 Q0,-130 160,0 Q0,130 -160,0 Z" ${st('#fbf7ee', 7)}/><circle cx="0" cy="0" r="56" ${st('#6b4a2a', 5)}/><circle cx="0" cy="0" r="26" fill="${OUT}"/><circle cx="18" cy="-18" r="10" fill="#fff"/></g>`; }
  // Perro (de lado, mirando a la izquierda por defecto). mood: angry | calm | sit
  function dog(x, y, s = 1, o = {}) {
    const t = o.t || 0, run = o.run ? Math.sin(t * 16) : 0, mood = o.mood || 'calm', col = o.color || '#b07a46';
    const leg = (lx, ph) => { const a = o.run ? Math.sin(t * 16 + ph) * 28 : 0; return `<g transform="translate(${lx},-70) rotate(${a.toFixed(1)})"><rect x="-14" y="0" width="28" height="78" rx="12" ${st(col, 4)}/></g>`; };
    let g = `<ellipse cx="0" cy="4" rx="150" ry="14" fill="#000" opacity="0.13"/>`;
    if (mood === 'sit') {
      g += `<path d="M-60,0 Q-90,-120 -10,-170 Q70,-150 80,-40 L80,0 Z" ${st(col, 5)}/><rect x="-40" y="-80" width="30" height="80" rx="12" ${st(col, 4)}/>`;
      g += `<path d="M70,-20 Q140,-40 150,-90" fill="none" stroke="${OUT}" stroke-width="22" stroke-linecap="round"/><path d="M70,-20 Q140,-40 150,-90" fill="none" stroke="${col}" stroke-width="14" stroke-linecap="round"/>`;
      g += `<g transform="translate(-40,-190)">${head()}</g>`;
    } else {
      g += leg(90, 0) + leg(-90, 1.4);
      g += `<path d="M110,-120 Q170,${-170 + (o.run ? run * 20 : Math.sin(t * 10) * 10)} 190,-190" fill="none" stroke="${OUT}" stroke-width="22" stroke-linecap="round"/><path d="M110,-120 Q170,${-170 + (o.run ? run * 20 : Math.sin(t * 10) * 10)} 190,-190" fill="none" stroke="${col}" stroke-width="14" stroke-linecap="round"/>`;
      g += `<ellipse cx="0" cy="${-110 + run * 4}" rx="140" ry="62" ${st(col, 5)}/>`;
      g += leg(70, 2.8) + leg(-110, 4.2);
      g += `<g transform="translate(-140,${-170 + run * 6})">${head()}</g>`;
    }
    function head() {
      let h = `<ellipse cx="0" cy="0" rx="78" ry="66" ${st(col, 5)}/><ellipse cx="-66" cy="22" rx="46" ry="34" ${st('#d9a873', 4)}/><circle cx="-104" cy="12" r="13" fill="${OUT}"/>`;
      h += `<path d="M30,-40 Q70,-60 60,20 Q40,0 30,-40 Z" ${st('#7a4e2a', 4)}/>`;
      if (mood === 'angry') {
        h += `<circle cx="-24" cy="-14" r="11" fill="${OUT}"/><path d="M-50,-40 L-4,-26" stroke="${OUT}" stroke-width="8" stroke-linecap="round"/>`;
        h += `<path d="M-100,44 L-40,44" stroke="${OUT}" stroke-width="5"/><path d="M-92,44 l6,-12 l6,12 M-74,44 l6,-12 l6,12 M-56,44 l6,-12 l6,12" fill="#fff" stroke="${OUT}" stroke-width="3"/>`;
      } else {
        h += `<circle cx="-24" cy="-14" r="11" fill="${OUT}"/><circle cx="-20" cy="-18" r="4" fill="#fff"/><path d="M-96,44 Q-80,56 -60,44" fill="none" stroke="${OUT}" stroke-width="5"/>`;
      }
      return h;
    }
    return `<g transform="translate(${x},${y}) scale(${o.flip ? -s : s},${s})">${g}</g>`;
  }
  // Calle sencilla
  function street(t, sky = '#bcd9e6') {
    let g = bg(sky) + `<circle cx="860" cy="300" r="70" fill="#ffe9a8" opacity="0.9"/>`;
    g += `<rect x="-20" y="900" width="300" height="500" ${st('#e8a87c')}/><rect x="270" y="980" width="260" height="420" ${st('#f0d27a')}/><rect x="520" y="860" width="300" height="540" ${st('#9fc7b8')}/><rect x="810" y="950" width="290" height="450" ${st('#e9a0b4')}/>`;
    for (const [wx, wy] of [[80, 1000], [360, 1060], [620, 960], [900, 1040], [80, 1180], [620, 1150], [900, 1200]]) g += `<rect x="${wx}" y="${wy}" width="90" height="100" ${st('#fbf3e2', 4)}/>`;
    g += `<rect x="-20" y="1400" width="1120" height="560" ${st('#cbb58e')}/><rect x="-20" y="1400" width="1120" height="40" ${st('#b9a27a', 4)}/>`;
    return g;
  }
  // Recuadro de tres pasos al final
  function recap(items, lt, ats) {
    let g = bg(C.night);
    items.forEach((txt, k) => {
      const y = 860 + k * 220;
      g += pop(`<g transform="translate(540,${y})"><circle cx="-360" cy="0" r="78" ${st(C.yellow, 6)}/><text x="-360" y="32" text-anchor="middle" font-family="Mont" font-weight="900" font-size="88" fill="${OUT}">${k + 1}</text><text x="-250" y="34" font-family="Mont" font-weight="900" font-size="${txt.length > 10 ? 76 : 96}" fill="#fbf7ee">${esc(txt)}</text></g>`, 540, y, lt, ats[k] || 0);
    });
    return g;
  }
  function saveScene(lt, text = 'PUEDE SALVAR UNA VIDA') {
    return bg('#f2c98f') + pop(bookmark(540, 1120, 1.5), 540, 1120, lt, 0.05) + popTag(540, 1560, text, lt, 0.5, C.blue, 54);
  }
  const shake = (lt, t0, amp = 14, dur = 0.5) => { const k = clamp(1 - (lt - t0) / dur); return lt < t0 ? 0 : Math.sin(lt * 70) * amp * k; };

  window.S = { tag, popTag, step, timer, bookmark, arrow, bars, thermo, flame, spark, eye, dog, street, recap, saveScene, shake };
})();
