// Librería de dibujo para videos "¿Dónde vas a nacer hoy?"
// Todo devuelve cadenas SVG en un lienzo de 1080x1920.
(function () {
  const W = 1080, H = 1920;
  const OUT = '#3b2a22';
  const SW = 4;
  const C = {
    ink: OUT, paper: '#efe3c8', paper2: '#e6d6b4', sky: '#bcd9e6', skyWarm: '#f3c98b',
    night: '#1d2846', yellow: '#ffd23f', red: '#c8433a', blue: '#2d5aa6', green: '#8fb36a',
    ground: '#d8c6a2', road: '#8b8681', white: '#fbf7ee',
  };
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const lerp = (a, b, p) => a + (b - a) * p;
  const easeOut = p => 1 - Math.pow(1 - clamp(p), 3);
  const easeInOut = p => { p = clamp(p); return p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2; };
  const backOut = p => { p = clamp(p); const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(p - 1, 3) + c1 * Math.pow(p - 1, 2); };
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const st = (fill, w = SW) => `fill="${fill}" stroke="${OUT}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;

  // Aparece con rebote: envuelve un grupo y lo escala desde (cx,cy)
  function pop(svg, cx, cy, lt, delay = 0, dur = 0.35) {
    const p = (lt - delay) / dur;
    if (p <= 0) return '';
    const s = p >= 1 ? 1 : backOut(p);
    return `<g transform="translate(${cx},${cy}) scale(${s.toFixed(3)}) translate(${-cx},${-cy})">${svg}</g>`;
  }
  // Aparece deslizándose desde abajo
  function rise(svg, lt, delay = 0, dur = 0.4, dist = 60) {
    const p = (lt - delay) / dur;
    if (p <= 0) return '';
    const dy = (1 - easeOut(p)) * dist;
    return `<g transform="translate(0,${dy.toFixed(1)})" opacity="${clamp(p * 2).toFixed(2)}">${svg}</g>`;
  }
  const moveX = (svg, x0, x1, lt, delay, dur) => {
    const p = easeInOut((lt - delay) / dur);
    return `<g transform="translate(${lerp(x0, x1, p).toFixed(1)},0)">${svg}</g>`;
  };

  // ---------- PERSONAJE (estilo cabezón: cabeza grande, ojos de punto, mejillas) ----------
  function person(o = {}) {
    const {
      x = 540, y = 1750, s = 1, skin = '#c98a5e', hair = 'short', hc = '#3a2418', shirt = '#8e2f2f',
      pants = '#3d4b6e', t = 0, ph = 0, arms = 'down', mood = 'happy', mustache = false, glasses = false,
      dress = false, jersey = null, hat = null, sweat = false, flip = false, tie = null, jacket = null, hold = null, earrings = false,
    } = o;
    const L2 = '#3b2a22', lw = 4;
    const so = (f, w = lw) => `fill="${f}" stroke="${L2}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
    const bob = Math.sin(t * 3.2 + ph) * 3;
    const blink = ((t + ph * 0.7) % 3.4) < 0.13;
    const torsoFill = jersey === 'rayados' ? 'url(#rayas)' : jersey === 'chivas' ? 'url(#rayasChivas)' : jersey === 'atlas' ? 'url(#rayasAtlas)' : jersey === 'tigres' ? '#e9ad12' : shirt;
    const HY = -292, R = 102; // centro y radio de la cabeza
    let g = `<ellipse cx="0" cy="2" rx="78" ry="13" fill="#000" opacity="0.13"/>`;
    // Pelo largo detrás
    if (hair === 'long') g += `<path d="M-110,${HY - 10} Q-118,${HY + 120} -96,${HY + 150} L96,${HY + 150} Q118,${HY + 120} 110,${HY - 10} Z" ${so(hc)}/>`;
    if (hat === 'veil') g += `<path d="M-90,${HY - 80} Q0,${HY - 130} 90,${HY - 80} L130,-60 Q0,-40 -130,-60 Z" fill="#ffffff" opacity="0.8" stroke="${L2}" stroke-width="3"/>`;
    // Piernas
    if (!dress) g += `<rect x="-36" y="-58" width="28" height="58" rx="10" ${so(pants)}/><rect x="8" y="-58" width="28" height="58" rx="10" ${so(pants)}/>`;
    g += `<ellipse cx="-24" cy="-3" rx="20" ry="9" ${so('#2f2520', 3)}/><ellipse cx="24" cy="-3" rx="20" ry="9" ${so('#2f2520', 3)}/>`;
    // Torso / vestido
    if (dress) g += `<path d="M-56,-196 Q0,-206 56,-196 L84,-14 Q0,-4 -84,-14 Z" ${so(torsoFill)}/><path d="M-80,-40 Q0,-30 80,-40" fill="none" stroke="#fbf3e2" stroke-width="6" opacity="0.7"/>`;
    else g += `<rect x="-62" y="-198" width="124" height="148" rx="30" ${so(torsoFill)}/>`;
    if (jersey) g += `<path d="M-24,-200 L0,-176 L24,-200" fill="none" stroke="#1d3f8f" stroke-width="8" stroke-linecap="round"/>`;
    if (jacket) g += `<path d="M-62,-60 L-62,-168 Q-62,-198 -30,-198 L-12,-198 L-8,-52 Z M62,-60 L62,-168 Q62,-198 30,-198 L12,-198 L8,-52 Z" ${so(jacket)}/>`;
    if (tie) g += `<path d="M0,-196 L-9,-180 L0,-120 L9,-180 Z" ${so(tie, 3)}/>`;
    if (hat === 'vest') g += `<path d="M-60,-56 L-60,-170 L-20,-196 L-16,-52 Z M60,-56 L60,-170 L20,-196 L16,-52 Z" ${so('#f08a24')}/><rect x="-60" y="-120" width="120" height="8" fill="#e8f0f2"/>`;
    // Brazos (tubos finos)
    const wave = Math.sin(t * 9 + ph) * 16;
    const A = {
      down: [[-74, -78], [74, -78]], up: [[-96, -330 + wave * 0.3], [96, -330 - wave * 0.3]],
      wave: [[-74, -78], [104, -312 + wave]], hold: [[-40, -112], [40, -112]], point: [[-74, -78], [138, -168]],
      hips: [[-92, -112], [92, -112]], cheer: [[-98, -318 + wave], [74, -78]],
    }[arms] || [[-74, -78], [74, -78]];
    const sleeve = jacket || (torsoFill.startsWith('url(') ? (jersey === 'atlas' ? '#b3262b' : jersey === 'chivas' ? '#f4f4f4' : '#f4f4f4') : torsoFill);
    const arm = (sx, hx, hy) => {
      const mx = (sx + hx) / 2 + (hx > sx ? 10 : -10), my = (-182 + hy) / 2;
      return `<path d="M${sx},-182 Q${mx},${my} ${hx},${hy}" fill="none" stroke="${L2}" stroke-width="26" stroke-linecap="round"/><path d="M${sx},-182 Q${mx},${my} ${hx},${hy}" fill="none" stroke="${sleeve}" stroke-width="18" stroke-linecap="round"/><circle cx="${hx}" cy="${hy}" r="12" ${so(skin, 3.5)}/>`;
    };
    g += arm(-52, A[0][0], A[0][1]) + arm(52, A[1][0], A[1][1]);
    if (hold) g += hold;
    // Cabeza
    g += `<circle cx="0" cy="${HY}" r="${R}" ${so(skin)}/>`;
    const bowl = `<path d="M-104,${HY + 28} C-122,${HY - 150} 122,${HY - 150} 104,${HY + 28} L94,${HY + 28} C90,${HY - 22} 52,${HY - 50} 0,${HY - 48} C-52,${HY - 50} -90,${HY - 22} -94,${HY + 28} Z" ${so(hc)}/>`;
    if (hair === 'short' || hair === 'long') g += bowl;
    if (hair === 'bun') g += `<circle cx="0" cy="${HY - 108}" r="34" ${so(hc)}/>` + bowl;
    if (hair === 'curly') { for (let i = -4; i <= 4; i++) g += `<circle cx="${i * 24}" cy="${HY - 70 - Math.cos(i / 2.4) * 22}" r="30" ${so(hc, 3.5)}/>`; }
    if (hair === 'bald') g += `<path d="M-100,${HY + 10} Q-110,${HY - 40} -84,${HY - 56} Q-92,${HY - 20} -92,${HY + 18} Z M100,${HY + 10} Q110,${HY - 40} 84,${HY - 56} Q92,${HY - 20} 92,${HY + 18} Z" ${so(hc, 3)}/>`;
    if (hat === 'helmet') g += `<path d="M-108,${HY - 20} Q-104,${HY - 140} 0,${HY - 142} Q104,${HY - 140} 108,${HY - 20} Z" ${so('#f2c01e')}/><rect x="-122" y="${HY - 30}" width="244" height="22" rx="10" ${so('#f2c01e')}/>`;
    if (hat === 'cap') g += `<path d="M-100,${HY - 30} Q-100,${HY - 130} 0,${HY - 130} Q100,${HY - 130} 100,${HY - 30} Z" ${so(o.capColor || '#1d3f8f')}/><path d="M60,${HY - 36} L160,${HY - 28} Q152,${HY - 10} 60,${HY - 16} Z" ${so(o.capColor || '#1d3f8f')}/>`;
    if (hat === 'sombrero') g += `<ellipse cx="0" cy="${HY - 60}" rx="190" ry="40" ${so(o.hatColor || '#2b2320')}/><path d="M-80,${HY - 62} Q-78,${HY - 190} 0,${HY - 192} Q78,${HY - 190} 80,${HY - 62} Z" ${so(o.hatColor || '#2b2320')}/><path d="M-80,${HY - 80} Q0,${HY - 64} 80,${HY - 80}" fill="none" stroke="#d9c27a" stroke-width="8"/><ellipse cx="0" cy="${HY - 60}" rx="172" ry="30" fill="none" stroke="#d9c27a" stroke-width="5"/>`;
    if (o.charro) g += `<path d="M-60,-150 L-60,-70 M60,-150 L60,-70" stroke="#d9d9d9" stroke-width="5" stroke-dasharray="2 14" stroke-linecap="round"/><path d="M-14,-196 Q0,-176 14,-196 L10,-168 L-10,-168 Z" fill="#c23a32" stroke="${L2}" stroke-width="3"/>`;
    // Cara
    const ey = HY + 12, ex = 34;
    const happyEyes = mood === 'big' || mood === 'laugh';
    if (blink) g += `<path d="M${-ex - 9},${ey} L${-ex + 9},${ey} M${ex - 9},${ey} L${ex + 9},${ey}" stroke="${L2}" stroke-width="4.5" stroke-linecap="round"/>`;
    else if (happyEyes) g += `<path d="M${-ex - 10},${ey + 3} Q${-ex},${ey - 9} ${-ex + 10},${ey + 3} M${ex - 10},${ey + 3} Q${ex},${ey - 9} ${ex + 10},${ey + 3}" fill="none" stroke="${L2}" stroke-width="4.5" stroke-linecap="round"/>`;
    else g += `<ellipse cx="${-ex}" cy="${ey}" rx="7.5" ry="9.5" fill="${L2}"/><ellipse cx="${ex}" cy="${ey}" rx="7.5" ry="9.5" fill="${L2}"/><circle cx="${-ex + 2.5}" cy="${ey - 3.5}" r="2.6" fill="#fff"/><circle cx="${ex + 2.5}" cy="${ey - 3.5}" r="2.6" fill="#fff"/>`;
    if (mood === 'sad' || mood === 'worry') g += `<path d="M${-ex - 12},${ey - 22} L${-ex + 8},${ey - 16} M${ex + 12},${ey - 22} L${ex - 8},${ey - 16}" stroke="${L2}" stroke-width="4" stroke-linecap="round"/>`;
    if (glasses) g += `<circle cx="${-ex}" cy="${ey}" r="22" fill="none" stroke="${L2}" stroke-width="4"/><circle cx="${ex}" cy="${ey}" r="22" fill="none" stroke="${L2}" stroke-width="4"/><path d="M${-ex + 22},${ey} L${ex - 22},${ey}" stroke="${L2}" stroke-width="4"/>`;
    g += `<ellipse cx="-60" cy="${HY + 40}" rx="20" ry="13" fill="url(#blush)"/><ellipse cx="60" cy="${HY + 40}" rx="20" ry="13" fill="url(#blush)"/>`;
    const my = HY + 48;
    const mouths = {
      happy: `<path d="M-14,${my} Q0,${my + 13} 14,${my}" fill="none" stroke="${L2}" stroke-width="4.5" stroke-linecap="round"/>`,
      big: `<path d="M-22,${my - 4} Q0,${my + 30} 22,${my - 4} Z" ${so('#7a2c2c', 3.5)}/><path d="M-10,${my + 12} Q0,${my + 6} 10,${my + 12} Q0,${my + 20} -10,${my + 12} Z" fill="#e07a7a"/>`,
      sad: `<path d="M-13,${my + 8} Q0,${my - 4} 13,${my + 8}" fill="none" stroke="${L2}" stroke-width="4.5" stroke-linecap="round"/>`,
      worry: `<path d="M-12,${my + 6} Q0,${my} 12,${my + 6}" fill="none" stroke="${L2}" stroke-width="4.5" stroke-linecap="round"/>`,
      shock: `<ellipse cx="0" cy="${my + 4}" rx="11" ry="14" ${so('#7a2c2c', 3.5)}/>`,
      flat: `<path d="M-12,${my + 4} L12,${my + 4}" stroke="${L2}" stroke-width="4.5" stroke-linecap="round"/>`,
    };
    g += mouths[mood] || mouths.happy;
    if (mustache) g += `<path d="M-30,${my - 6} Q-16,${my - 20} 0,${my - 10} Q16,${my - 20} 30,${my - 6} Q14,${my - 2} 0,${my - 6} Q-14,${my - 2} -30,${my - 6} Z" ${so(o.mc || hc, 3)}/>`;
    if (o.tears) { const d = (t * 1.4) % 1; g += `<path d="M${-ex - 4},${ey + 14} q-8,${20 + d * 30} 0,${30 + d * 30} q8,-10 0,${-30 - d * 30}" fill="#8fd0f5" stroke="${L2}" stroke-width="2.5" opacity="0.95"/><path d="M${ex + 4},${ey + 14} q8,${20 + d * 30} 0,${30 + d * 30} q-8,-10 0,${-30 - d * 30}" fill="#8fd0f5" stroke="${L2}" stroke-width="2.5" opacity="0.95"/>`; }
    if (earrings) g += `<circle cx="-100" cy="${HY + 40}" r="13" fill="none" stroke="#e2b23a" stroke-width="5"/><circle cx="100" cy="${HY + 40}" r="13" fill="none" stroke="#e2b23a" stroke-width="5"/>`;
    if (sweat) { const d = (t * 1.5 + ph) % 1; g += `<path d="M112,${HY - 40 + d * 70} q9,15 0,22 q-9,-7 0,-22 Z" fill="#7cc4ef" stroke="${L2}" stroke-width="3" opacity="${1 - d}"/><path d="M-114,${HY - 20 + ((d + .5) % 1) * 70} q9,15 0,22 q-9,-7 0,-22 Z" fill="#7cc4ef" stroke="${L2}" stroke-width="3" opacity="${1 - (d + .5) % 1}"/>`; }
    const S = s * 1.25;
    return `<g transform="translate(${x},${(y + bob).toFixed(1)}) scale(${flip ? -S : S},${S})">${g}</g>`;
  }
  function baby(x, y, s = 1, name = null) {
    let g = `<g transform="translate(${x},${y}) scale(${s})"><ellipse cx="0" cy="0" rx="62" ry="42" ${st('#9fd0e8')}/><circle cx="-38" cy="-8" r="34" ${st('#e8b48c')}/><path d="M-62,-14 Q-40,-52 -14,-20" ${st('#9fd0e8')}/><path d="M-48,-6 L-40,-6 M-32,-6 L-26,-6" stroke="${OUT}" stroke-width="4" stroke-linecap="round"/><path d="M-44,6 Q-38,12 -32,6" fill="none" stroke="${OUT}" stroke-width="3"/></g>`;
    if (name) g += nameTag(x - 150 * s, y - 70 * s, name);
    return g;
  }
  function nameTag(x, y, text) {
    const w = text.length * 24 + 50;
    return `<g transform="translate(${x},${y}) rotate(-4)"><rect x="${-w / 2}" y="-30" width="${w}" height="60" rx="4" ${st('#fbf7ee', 4)}/><text x="0" y="12" text-anchor="middle" font-family="Hand" font-size="40" fill="${OUT}">${esc(text)}</text></g>`;
  }

  // ---------- FONDOS Y OBJETOS ----------
  const bg = (color) => `<rect x="0" y="0" width="${W}" height="${H}" fill="${color}"/>`;
  const ground = (y, color = C.ground) => `<rect x="-20" y="${y}" width="${W + 40}" height="${H - y + 20}" ${st(color)}/>`;
  function cerro(x, y, w, color = '#7f9a8a', light = '#97b19f') {
    const s = w / 1000;
    return `<g transform="translate(${x},${y}) scale(${s})"><path d="M0,0 L60,-120 Q120,-240 210,-300 Q260,-330 300,-310 L360,-250 Q420,-180 470,-170 Q520,-175 560,-230 L610,-330 Q640,-390 680,-420 L700,-470 Q725,-500 745,-455 L780,-380 Q830,-300 880,-190 Q940,-80 1000,0 Z" ${st(color, 6)}/><path d="M300,-310 L330,-220 L360,-250 M680,-420 L700,-330 L745,-455 M560,-230 L600,-160 L610,-330" fill="none" stroke="${light}" stroke-width="10" stroke-linecap="round"/></g>`;
  }
  function sun(x, y, r, t = 0, color = '#ffc93c') {
    let rays = '';
    for (let i = 0; i < 12; i++) {
      const a = i * Math.PI / 6 + t * 0.4, r1 = r + 16, r2 = r + 46;
      rays += `<path d="M${x + Math.cos(a) * r1},${y + Math.sin(a) * r1} L${x + Math.cos(a) * r2},${y + Math.sin(a) * r2}" stroke="${OUT}" stroke-width="16" stroke-linecap="round"/><path d="M${x + Math.cos(a) * r1},${y + Math.sin(a) * r1} L${x + Math.cos(a) * r2},${y + Math.sin(a) * r2}" stroke="${color}" stroke-width="8" stroke-linecap="round"/>`;
    }
    return rays + `<circle cx="${x}" cy="${y}" r="${r}" ${st(color)}/>`;
  }
  function moon(x, y, r) { return `<circle cx="${x}" cy="${y}" r="${r}" ${st('#f6efcf')}/><circle cx="${x - r * .3}" cy="${y - r * .2}" r="${r * .18}" fill="#e2d8b0"/><circle cx="${x + r * .3}" cy="${y + r * .3}" r="${r * .12}" fill="#e2d8b0"/>`; }
  function stars(seed = 1, n = 60, maxY = H) {
    let s = '', r = seed;
    const rnd = () => (r = (r * 9301 + 49297) % 233280) / 233280;
    for (let i = 0; i < n; i++) s += `<circle cx="${(rnd() * W).toFixed(0)}" cy="${(rnd() * maxY).toFixed(0)}" r="${(1 + rnd() * 2.5).toFixed(1)}" fill="#f4ecd0" opacity="${(0.4 + rnd() * 0.6).toFixed(2)}"/>`;
    return s;
  }
  function thermometer(x, y, level, label) {
    const h = 300, fillH = h * clamp(level);
    return `<g transform="translate(${x},${y})"><rect x="-26" y="${-h}" width="52" height="${h}" rx="26" ${st('#fbf7ee')}/><rect x="-12" y="${-fillH}" width="24" height="${fillH}" fill="${C.red}"/><circle cx="0" cy="18" r="42" ${st(C.red)}/>${label ? `<text x="60" y="${-h + 40}" font-family="Hand" font-size="64" fill="${OUT}">${esc(label)}</text>` : ''}</g>`;
  }
  function houses(y, list, opts = {}) {
    // list: [{x,w,h,c}]
    return list.map(hh => {
      let g = `<rect x="${hh.x}" y="${y - hh.h}" width="${hh.w}" height="${hh.h}" ${st(hh.c)}/><rect x="${hh.x - 8}" y="${y - hh.h - 18}" width="${hh.w + 16}" height="22" ${st(shade(hh.c, -0.12))}/>`;
      const nw = Math.max(1, Math.floor(hh.w / 110));
      for (let i = 0; i < nw; i++) {
        const wx = hh.x + (hh.w / (nw + 1)) * (i + 1) - 26;
        g += `<rect x="${wx}" y="${y - hh.h + 40}" width="52" height="64" ${st(opts.night ? '#ffe28a' : '#9cc7dc', 4)}/>`;
      }
      if (hh.door) g += `<rect x="${hh.x + hh.w / 2 - 30}" y="${y - 120}" width="60" height="120" ${st('#8a5a3c', 4)}/>`;
      return g;
    }).join('');
  }
  function shade(hex, amt) {
    const n = parseInt(hex.slice(1), 16);
    let r = n >> 16, g = (n >> 8) & 255, b = n & 255;
    const f = v => Math.round(clamp(v + 255 * amt, 0, 255));
    return '#' + ((1 << 24) + (f(r) << 16) + (f(g) << 8) + f(b)).toString(16).slice(1);
  }
  function grill(x, y, t, s = 1) {
    let sm = '';
    for (let i = 0; i < 6; i++) {
      const p = ((t * 0.5 + i / 6) % 1);
      const sx = Math.sin(p * 6 + i) * 25 * p;
      sm += `<circle cx="${sx}" cy="${-170 - p * 380}" r="${22 + p * 40}" fill="#e9e4dc" opacity="${(0.75 * (1 - p)).toFixed(2)}"/>`;
    }
    const flames = [-50, -20, 10, 40].map((fx, i) => { const fh = 18 + Math.sin(t * 12 + i * 2) * 8; return `<path d="M${fx},-150 q10,-${fh} 18,0 Z" fill="#ff8a2a"/>`; }).join('');
    return `<g transform="translate(${x},${y}) scale(${s})">${sm}<path d="M-70,0 L-50,-110 M70,0 L50,-110" stroke="${OUT}" stroke-width="10"/><path d="M-110,-150 L110,-150 Q105,-80 0,-80 Q-105,-80 -110,-150 Z" ${st('#3a3a3a')}/>${flames}<path d="M-118,-150 L118,-150" stroke="${OUT}" stroke-width="10" stroke-linecap="round"/><path d="M-70,-158 q12,-12 30,-4 q-8,10 -30,4 Z M5,-160 q16,-12 36,-2 q-12,10 -36,2 Z" ${st('#8b3b2b', 3)}/></g>`;
  }
  const cooler = (x, y, s = 1) => `<g transform="translate(${x},${y}) scale(${s})"><rect x="-70" y="-90" width="140" height="90" rx="10" ${st('#d6463a')}/><rect x="-76" y="-108" width="152" height="26" rx="8" ${st('#fbf7ee')}/><rect x="-30" y="-60" width="60" height="16" rx="6" fill="#fbf7ee"/></g>`;
  function lights(x1, x2, y, sag, t) {
    let g = `<path d="M${x1},${y} Q${(x1 + x2) / 2},${y + sag * 2} ${x2},${y}" fill="none" stroke="${OUT}" stroke-width="4"/>`;
    const cols = ['#ffd23f', '#ff7b54', '#7ed3b2', '#f6a6c1'];
    for (let i = 1; i < 12; i++) {
      const p = i / 12, bx = lerp(x1, x2, p), by = y + 4 * sag * p * (1 - p) * 1;
      const on = Math.sin(t * 4 + i) > -0.3;
      g += `<circle cx="${bx}" cy="${by + 14}" r="11" fill="${on ? cols[i % 4] : '#c9b98f'}" stroke="${OUT}" stroke-width="3"/>`;
    }
    return g;
  }
  function papelPicado(y, t) {
    let g = `<path d="M-10,${y} Q540,${y + 60} 1090,${y}" fill="none" stroke="${OUT}" stroke-width="4"/>`;
    const cols = ['#e64b6e', '#ffd23f', '#4fb3d9', '#7bc96f', '#b07ce8', '#ff8a3d'];
    for (let i = 0; i < 11; i++) {
      const p = (i + .5) / 11, bx = lerp(0, 1080, p), by = y + 4 * 30 * p * (1 - p) * 2;
      const sw = Math.sin(t * 3 + i) * 4;
      g += `<path d="M${bx - 38},${by} L${bx + 38},${by} L${bx + 34 + sw},${by + 80} L${bx + 18 + sw},${by + 70} L${bx + sw},${by + 82} L${bx - 18 + sw},${by + 70} L${bx - 34 + sw},${by + 80} Z" fill="${cols[i % 6]}" stroke="${OUT}" stroke-width="3"/><circle cx="${bx + sw * 0.5}" cy="${by + 36}" r="9" fill="#fbf7ee" opacity=".8"/>`;
    }
    return g;
  }
  function truck(x, y, s = 1, boxes = 0, t = 0, color = '#c94b3c') {
    const wr = t * 8;
    let b = '';
    const bc = ['#c99a5b', '#b8864a', '#d7ac70'];
    let k = 0;
    for (let row = 0; row < boxes; row++) for (let i = 0; i < 3; i++) { const bw = 70; b += `<rect x="${-200 + i * 76 + (row % 2) * 14}" y="${-120 - row * 52}" width="${bw}" height="52" ${st(bc[k++ % 3], 4)}/><path d="M${-200 + i * 76 + (row % 2) * 14 + 25},${-120 - row * 52} l0,14 l20,0 l0,-14" fill="none" stroke="#8a6232" stroke-width="3"/>`; }
    const wheel = cx => `<g transform="translate(${cx},-20) rotate(${wr * 57})"><circle r="40" ${st('#2f2f2f')}/><circle r="16" fill="#c9c9c9"/><path d="M-16,0 L16,0" stroke="#777" stroke-width="4"/></g>`;
    return `<g transform="translate(${x},${y}) scale(${s})">${b}<path d="M-220,-30 L-220,-120 L20,-120 L40,-200 L170,-200 L210,-120 L250,-110 L250,-30 Z" ${st(color)}/><path d="M55,-188 L160,-188 L190,-126 L45,-126 Z" ${st('#a9d3e6', 4)}/>${wheel(-140)}${wheel(170)}<rect x="234" y="-96" width="20" height="18" fill="#ffe28a" stroke="${OUT}" stroke-width="3"/></g>`;
  }
  function roadSign(x, y, l1, l2) {
    return `<g transform="translate(${x},${y})"><rect x="-8" y="-260" width="16" height="260" ${st('#8f8f8f', 4)}/><rect x="-170" y="-380" width="340" height="140" rx="12" ${st('#2f7d4f')}/><rect x="-158" y="-368" width="316" height="116" rx="8" fill="none" stroke="#fbf7ee" stroke-width="4"/><text x="0" y="-312" text-anchor="middle" font-family="Mont" font-weight="900" font-size="46" fill="#fbf7ee">${esc(l1)}</text><text x="0" y="-266" text-anchor="middle" font-family="Mont" font-weight="800" font-size="30" fill="#fbf7ee">${esc(l2)}</text></g>`;
  }
  function bubble(x, y, text, lt = 1, delay = 0, opts = {}) {
    const fs = opts.fs || 46, w = Math.max(160, text.length * fs * 0.62 + 60), h = fs + 50;
    const tail = opts.tail === 'right' ? `<path d="M${w / 2 - 70},${h / 2 - 4} L${w / 2 - 20},${h / 2 + 50} L${w / 2 - 30},${h / 2 - 4} Z" ${st('#fbf7ee', 4)}/>` : `<path d="M${-w / 2 + 40},${h / 2 - 4} L${-w / 2 + 30},${h / 2 + 50} L${-w / 2 + 80},${h / 2 - 4} Z" ${st('#fbf7ee', 4)}/>`;
    const svg = `<g transform="translate(${x},${y})">${tail}<rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="${h / 2}" ${st('#fbf7ee', 4)}/><path d="M${-w / 2 + 40},${h / 2 - 6} L${-w / 2 + 80},${h / 2 - 6}" stroke="#fbf7ee" stroke-width="8"/><text x="0" y="${fs * 0.36}" text-anchor="middle" font-family="Hand" font-size="${fs}" fill="${OUT}">${esc(text)}</text></g>`;
    return pop(svg, x, y, lt, delay);
  }
  function table(x, y, w = 520) { return `<rect x="${x - w / 2}" y="${y}" width="${w}" height="34" rx="6" ${st('#a8744a')}/><path d="M${x - w / 2 + 40},${y + 34} L${x - w / 2 + 40},${y + 220} M${x + w / 2 - 40},${y + 34} L${x + w / 2 - 40},${y + 220}" stroke="${OUT}" stroke-width="14"/>`; }
  function plate(x, y, food = '') { return `<ellipse cx="${x}" cy="${y}" rx="110" ry="32" ${st('#fbf7ee')}/>${food}`; }
  function machacado(x, y) {
    let g = '';
    const cols = ['#f3cf4a', '#a5643b', '#f7dc6f', '#8b4e2d', '#e8b93b'];
    for (let i = 0; i < 16; i++) { const a = i * 2.39, r = 14 + (i % 5) * 12; g += `<circle cx="${x + Math.cos(a) * r * 1.4}" cy="${y - 14 + Math.sin(a) * r * 0.35}" r="${13 + (i % 3) * 3}" fill="${cols[i % 5]}" stroke="${OUT}" stroke-width="2.5"/>`; }
    return g;
  }
  function tortilla(x, y, maiz = false) { const c = maiz ? '#f0c64a' : '#f5e9cf'; return `<ellipse cx="${x}" cy="${y}" rx="78" ry="26" ${st(c)}/><circle cx="${x - 25}" cy="${y - 4}" r="6" fill="#c79a5a"/><circle cx="${x + 20}" cy="${y + 6}" r="5" fill="#c79a5a"/><circle cx="${x + 34}" cy="${y - 8}" r="4" fill="#c79a5a"/>`; }
  function factory(x, y, s = 1, t = 0) {
    let sm = '';
    for (let i = 0; i < 4; i++) { const p = (t * 0.35 + i / 4) % 1; sm += `<circle cx="${250 + p * 40}" cy="${-430 - p * 200}" r="${24 + p * 40}" fill="#e3ddd2" opacity="${(0.8 * (1 - p)).toFixed(2)}"/>`; }
    return `<g transform="translate(${x},${y}) scale(${s})">${sm}<rect x="220" y="-430" width="60" height="200" ${st('#b25b45')}/><path d="M-300,0 L-300,-220 L-220,-300 L-220,-220 L-140,-300 L-140,-220 L-60,-300 L-60,-220 L20,-300 L20,-220 L100,-300 L100,-220 L300,-220 L300,0 Z" ${st('#c9cfd6')}/>${[-260, -180, -100, -20, 60].map(wx => `<rect x="${wx}" y="-180" width="50" height="60" ${st('#9cc7dc', 4)}/>`).join('')}<rect x="140" y="-150" width="120" height="150" ${st('#8a9099', 4)}/></g>`;
  }
  function furnace(x, y, s = 1) {
    // Alto horno estilo industrial (genérico)
    return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-60,0 L-60,-420 L-30,-470 L30,-470 L60,-420 L60,0 Z" ${st('#b5603e')}/><rect x="-80" y="-300" width="160" height="40" ${st('#8f4a32')}/><rect x="-80" y="-160" width="160" height="40" ${st('#8f4a32')}/><path d="M60,-380 L200,-520 L230,-500 L90,-360 Z" ${st('#a2553a')}/><rect x="150" y="-640" width="40" height="640" ${st('#9a4f36')}/><rect x="-200" y="-560" width="34" height="560" ${st('#9a4f36')}/><path d="M-166,-460 L-60,-440 M-166,-300 L-60,-280" stroke="${OUT}" stroke-width="10"/><path d="M-60,-470 L60,-470 L40,-520 L-40,-520 Z" ${st('#7d4129')}/></g>`;
  }
  function stage(x, y, t) {
    let beams = '';
    [-260, 0, 260].forEach((bx, i) => { const a = Math.sin(t * 2 + i * 2) * 0.35; beams += `<path d="M${x + bx},${y - 600} L${x + bx + Math.sin(a) * 900 - 140},${y + 100} L${x + bx + Math.sin(a) * 900 + 140},${y + 100} Z" fill="${['#ffd23f', '#ff6ab0', '#6ad8ff'][i]}" opacity="0.28"/>`; });
    return `${beams}<rect x="${x - 420}" y="${y - 640}" width="840" height="40" ${st('#3a3a3a')}/><rect x="${x - 420}" y="${y - 620}" width="22" height="620" ${st('#3a3a3a')}/><rect x="${x + 398}" y="${y - 620}" width="22" height="620" ${st('#3a3a3a')}/>`;
  }
  function notes(x, y, t, n = 3) {
    let g = '';
    for (let i = 0; i < n; i++) { const p = (t * 0.6 + i / n) % 1; g += `<g transform="translate(${x + i * 60 + Math.sin(p * 6) * 20},${y - p * 220})" opacity="${(1 - p).toFixed(2)}"><path d="M0,0 L0,-50 L30,-60 L30,-10" fill="none" stroke="${OUT}" stroke-width="6"/><ellipse cx="-8" cy="2" rx="12" ry="9" fill="${OUT}"/><ellipse cx="22" cy="-8" rx="12" ry="9" fill="${OUT}"/></g>`; }
    return g;
  }
  function bucket(x, y, s = 1, color = '#4f8fd6') { return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-34,-70 L34,-70 L26,0 L-26,0 Z" ${st(color, 4)}/><path d="M-34,-70 Q0,-120 34,-70" fill="none" stroke="${OUT}" stroke-width="4"/></g>`; }
  function waterTruck(x, y, s = 1) { return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-260" y="-190" width="330" height="150" rx="70" ${st('#e9eef2')}/><text x="-95" y="-100" text-anchor="middle" font-family="Mont" font-weight="900" font-size="44" fill="#2d5aa6">AGUA</text><path d="M80,-40 L80,-170 L170,-170 L210,-100 L210,-40 Z" ${st('#2d5aa6')}/><path d="M95,-156 L160,-156 L188,-106 L95,-106 Z" ${st('#a9d3e6', 4)}/><circle cx="-170" cy="-30" r="36" ${st('#2f2f2f')}/><circle cx="140" cy="-30" r="36" ${st('#2f2f2f')}/></g>`; }
  function skyline(y, color = '#9fb2c2') {
    const b = [[60, 120, 380], [190, 90, 520], [290, 140, 450], [440, 80, 700], [530, 120, 560], [660, 100, 640], [770, 130, 420], [910, 110, 520]];
    return b.map(([x, w, h]) => `<rect x="${x}" y="${y - h}" width="${w}" height="${h}" ${st(color)}/>` + Array.from({ length: Math.floor(h / 70) }, (_, i) => `<rect x="${x + 18}" y="${y - h + 30 + i * 70}" width="${w - 36}" height="22" fill="${shade(color, 0.12)}"/>`).join('')).join('');
  }
  function flags(x, y, t) {
    const cols = [['#c8102e', '#fbf7ee', '#c8102e'], ['#002868', '#fbf7ee', '#bf0a30'], ['#000000', '#dd0000', '#ffce00'], ['#bc002d', '#fbf7ee', '#fbf7ee'], ['#de2910', '#ffde00', '#de2910']];
    return cols.map((c, i) => { const fx = x + i * 150, w = Math.sin(t * 4 + i) * 6; return `<path d="M${fx},${y} L${fx},${y - 260}" stroke="${OUT}" stroke-width="6"/><path d="M${fx},${y - 260} q50,${w} 100,0 l0,25 q-50,${-w} -100,0 Z" fill="${c[0]}" stroke="${OUT}" stroke-width="3"/><path d="M${fx},${y - 235} q50,${w} 100,0 l0,25 q-50,${-w} -100,0 Z" fill="${c[1]}" stroke="${OUT}" stroke-width="3"/><path d="M${fx},${y - 210} q50,${w} 100,0 l0,25 q-50,${-w} -100,0 Z" fill="${c[2]}" stroke="${OUT}" stroke-width="3"/>`; }).join('');
  }
  function piggy(x, y, s = 1) { return `<g transform="translate(${x},${y}) scale(${s})"><ellipse cx="0" cy="0" rx="62" ry="46" ${st('#f4a3b4')}/><circle cx="58" cy="-6" r="18" ${st('#f4a3b4', 4)}/><circle cx="20" cy="-14" r="5" fill="${OUT}"/><path d="M-20,-46 L0,-46" stroke="${OUT}" stroke-width="6"/><path d="M-30,40 L-30,58 M30,40 L30,58" stroke="${OUT}" stroke-width="12"/></g>`; }
  function frame(x, y, s = 1) { return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-80" y="-100" width="160" height="200" rx="6" ${st('#a8744a')}/><rect x="-62" y="-82" width="124" height="164" fill="#f3e6c8"/><circle cx="0" cy="-20" r="36" fill="#e3a878" stroke="${OUT}" stroke-width="3"/><path d="M-36,-26 Q-38,-62 0,-60 Q38,-62 36,-26 Q30,-44 0,-46 Q-30,-44 -36,-26 Z" fill="#cfcfcf" stroke="${OUT}" stroke-width="3"/><path d="M-14,-6 Q0,-14 14,-6" fill="#8a8a8a" stroke="${OUT}" stroke-width="2"/><path d="M-40,60 Q0,20 40,60 L40,82 L-40,82 Z" fill="#c8433a"/></g>`; }
  function bed(x, y, s = 1) { return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-260" y="-80" width="520" height="80" rx="10" ${st('#fbf7ee')}/><rect x="-280" y="-180" width="30" height="200" ${st('#a8744a')}/><rect x="-250" y="-120" width="140" height="44" rx="20" ${st('#ffffff', 4)}/><path d="M-100,-80 L250,-80 L250,-30 L-100,-30 Z" ${st('#9fd0e8', 4)}/></g>`; }
  function windowFrame(x, y, w, h, inner) {
    return `<defs><clipPath id="win${x}${y}"><rect x="${x}" y="${y}" width="${w}" height="${h}"/></clipPath></defs><g clip-path="url(#win${x}${y})">${inner}</g><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="${OUT}" stroke-width="10"/><path d="M${x + w / 2},${y} L${x + w / 2},${y + h} M${x},${y + h / 2} L${x + w},${y + h / 2}" stroke="#a8744a" stroke-width="12"/><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="#a8744a" stroke-width="16"/><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="${OUT}" stroke-width="4"/>`;
  }
  function crossX(x, y, r, lt, delay) { return pop(`<path d="M${x - r},${y - r} L${x + r},${y + r} M${x + r},${y - r} L${x - r},${y + r}" stroke="${C.red}" stroke-width="16" stroke-linecap="round"/>`, x, y, lt, delay); }
  const defs = () => `<defs><radialGradient id="blush"><stop offset="0" stop-color="#f08a8a" stop-opacity="0.75"/><stop offset="1" stop-color="#f08a8a" stop-opacity="0"/></radialGradient><filter id="wob" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter><pattern id="rayasChivas" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#f6f2ea"/><rect width="20" height="40" fill="#c4202b"/></pattern><pattern id="rayasAtlas" width="44" height="40" patternUnits="userSpaceOnUse"><rect width="44" height="40" fill="#1e1a1a"/><rect width="22" height="40" fill="#b3262b"/></pattern><pattern id="rayas" width="36" height="40" patternUnits="userSpaceOnUse"><rect width="36" height="40" fill="#fbf7ee"/><rect width="18" height="40" fill="#1d3f8f"/></pattern></defs>`;

  // ---------- CAPAS DE TEXTO ----------
  function ageTag(text, lt) {
    const w = Math.max(470, text.length * 52 + 120), h = 150;
    const svg = `<g transform="translate(540,190) rotate(-0.6)"><rect x="${-w / 2 + 7}" y="${-h / 2 + 8}" width="${w}" height="${h}" fill="#000" opacity="0.10"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="4" fill="#f6eedc" stroke="${OUT}" stroke-width="4"/><rect x="-62" y="${-h / 2 - 18}" width="124" height="38" fill="#e3c26e" opacity="0.88" transform="rotate(-2)"/><text x="0" y="34" text-anchor="middle" font-family="Hand" font-size="100" fill="#c23a32">${esc(text)}</text></g>`;
    return pop(svg, 540, 190, lt, 0, 0.3);
  }
  function banner(text, color, lt, delay = 0.25) {
    const fs = 40, w = Math.min(1020, text.length * fs * 0.5 + 80);
    const red = color === 'red', yel = color === 'yellow2';
    const fill = red ? '#c23a32' : yel ? '#f2c94c' : '#efe6d2', tc = red ? '#fbf3e2' : OUT;
    const svg = `<g transform="translate(540,400) rotate(${red ? -1.2 : 0})"><rect x="${-w / 2}" y="-34" width="${w}" height="68" rx="4" fill="${fill}" stroke="${OUT}" stroke-width="3.5"/><text x="0" y="14" text-anchor="middle" font-family="Hand" font-size="${fs}" fill="${tc}">${esc(text.toUpperCase())}</text></g>`;
    return pop(svg, 540, 400, lt, delay, 0.3);
  }
  function titleLines(l1, l2, y, lt, color2 = C.yellow) {
    const a1 = clamp(lt / 0.35), a2 = clamp((lt - 0.45) / 0.35);
    return `<text x="540" y="${y}" text-anchor="middle" font-family="Hand" font-size="104" fill="#efe7d6" opacity="${a1}">${esc(l1)}</text><text x="540" y="${y + 112}" text-anchor="middle" font-family="Hand" font-size="104" fill="${color2}" opacity="${a2}">${esc(l2)}</text>`;
  }
  // Subtítulos tipo karaoke (2-3 palabras, palabra actual en amarillo)
  function buildChunks(subs) {
    const chunks = []; let cur = [];
    subs.forEach((w, i) => {
      cur.push(i);
      const punct = /[.,?!:;]$/.test(w.w);
      if (cur.length >= 3 || punct || (cur.length >= 2 && w.w.length > 9)) { chunks.push(cur); cur = []; }
    });
    if (cur.length) chunks.push(cur);
    return chunks.map((idx, k) => ({ idx, s: subs[idx[0]].s, e: k + 1 < chunks.length ? Math.min(subs[chunks[k + 1][0]].s, subs[idx[idx.length - 1]].e + 0.6) : subs[idx[idx.length - 1]].e + 0.8 }));
  }
  function subtitles(subs, chunks, t, y = 640) {
    const ch = chunks.find(c => t >= c.s && t < c.e);
    if (!ch) return '';
    const words = ch.idx.map(i => subs[i]);
    const clean = w => w.w.replace(/[¿¡.,?!:;]/g, '').toUpperCase();
    const fs = 68;
    const sizes = words.map(w => clean(w).length * fs * 0.72 + 24);
    const total = sizes.reduce((a, b) => a + b, 0);
    const sc = Math.min(1, 980 / total);
    let x = 540 - total * sc / 2;
    const p = clamp((t - ch.s) / 0.12);
    const s = (0.85 + 0.15 * easeOut(p)) * sc;
    let g = '';
    words.forEach((w, k) => {
      const active = t >= w.s && t < (words[k + 1] ? words[k + 1].s : ch.e);
      const cx = x + sizes[k] * sc / 2; x += sizes[k] * sc;
      g += `<text x="${cx.toFixed(1)}" y="${y}" text-anchor="middle" font-family="Mont" font-weight="900" font-size="${fs * s / sc * sc}" fill="${active ? C.yellow : '#ffffff'}" stroke="${OUT}" stroke-width="14" paint-order="stroke" stroke-linejoin="round">${esc(clean(w))}</text>`;
    });
    return g;
  }

  // ---------- GLOBO Y MAPA (d3-geo + topojson) ----------
  let WORLD = null;
  function setWorld(topo) { WORLD = topojson.feature(topo, topo.objects.countries); }
  function globe(rot, opts = {}) {
    const { cx = 540, cy = 1130, r = 400, highlight = null, pin = null, pinP = 1 } = opts;
    const proj = d3.geoOrthographic().scale(r).translate([cx, cy]).rotate(rot).clipAngle(90);
    const path = d3.geoPath(proj);
    let g = `<defs><radialGradient id="atm"><stop offset="0.8" stop-color="#7d9ad8" stop-opacity="0.55"/><stop offset="1" stop-color="#7d9ad8" stop-opacity="0"/></radialGradient><radialGradient id="ocean" cx="0.4" cy="0.38" r="0.7"><stop offset="0" stop-color="#9dbccc"/><stop offset="0.75" stop-color="#6f93ab"/><stop offset="1" stop-color="#4f7189"/></radialGradient><radialGradient id="shade" cx="0.4" cy="0.38" r="0.68"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0a1530" stop-opacity="0.45"/></radialGradient></defs>`;
    g += `<circle cx="${cx}" cy="${cy}" r="${r * 1.13}" fill="url(#atm)"/>`;
    g += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="url(#ocean)"/>`;
    WORLD.features.forEach(f => { const d = path(f); if (d) g += `<path d="${d}" fill="${highlight && f.id === highlight ? '#e9c34a' : '#b9c68c'}" stroke="#7d8a58" stroke-width="1.4"/>`; });
    g += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="url(#shade)"/><circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${OUT}" stroke-width="6"/>`;
    if (pin) { const pp = proj(pin); if (pp) g += pinMark(pp[0], pp[1], pinP); }
    return g;
  }
  function pinMark(x, y, p) {
    if (p <= 0) return '';
    const drop = (1 - easeOut(p)) * -320;
    return `<g transform="translate(${x},${(y + drop).toFixed(1)})"><ellipse cx="0" cy="2" rx="10" ry="4" fill="#000" opacity="${(0.3 * p).toFixed(2)}"/><path d="M0,0 L-9,-92 L9,-92 Z" fill="#c23a32" stroke="${OUT}" stroke-width="3"/><circle cx="0" cy="-104" r="22" fill="#f3ede0" stroke="${OUT}" stroke-width="4"/><circle cx="0" cy="-104" r="10" fill="${OUT}"/><circle cx="4" cy="-108" r="3" fill="#fff"/></g>`;
  }
  function countryMap(id, pin, label, opts = {}) {
    const { x = 60, y = 520, w = 960, h = 1100, lt = 1 } = opts;
    const f = WORLD.features.find(ff => ff.id === id);
    const proj = d3.geoMercator().fitExtent([[x + 40, y + 40], [x + w - 40, y + h - 40]], f);
    const path = d3.geoPath(proj);
    let g = `<rect x="-10" y="-10" width="1100" height="1940" fill="#9cc4d8"/>`;
    // olas
    for (let i = 0; i < 26; i++) { const wx = (i * 211) % 1080, wy = 80 + (i * 337) % 1800; g += `<path d="M${wx},${wy} q15,-10 30,0 q15,10 30,0" fill="none" stroke="#c6e0ea" stroke-width="5" stroke-linecap="round"/>`; }
    WORLD.features.forEach(ff => { const d = path(ff); if (d && ff.id !== id) g += `<path d="${d}" fill="#e6dcc0" stroke="${OUT}" stroke-width="3"/>`; });
    const hp = clamp(lt / 0.5);
    g += `<path d="${path(f)}" fill="${C.yellow}" stroke="${OUT}" stroke-width="6" opacity="${(0.4 + 0.6 * hp).toFixed(2)}"/>`;
    const pp = proj(pin);
    g += pinMark(pp[0], pp[1], clamp((lt - 0.3) / 0.6));
    if (label) g += pop(`<g transform="translate(${pp[0]},${pp[1] - 150})"><rect x="${-label.length * 21 - 30}" y="-44" width="${label.length * 42 + 60}" height="78" rx="6" ${st('#fbf7ee', 4)}/><text x="0" y="16" text-anchor="middle" font-family="Hand" font-size="56" fill="${OUT}">${esc(label)}</text></g>`, pp[0], pp[1] - 150, lt, 0.8);
    return g;
  }
  // Transición de nubes (p: 0..1). Cubre la pantalla y se va hacia arriba.
  function clouds(p) {
    if (p <= 0 || p >= 1) return '';
    const off = lerp(2100, -2300, easeInOut(p));
    let g = `<g transform="translate(0,${off.toFixed(0)})">`;
    g += `<rect x="-20" y="120" width="1120" height="2100" fill="#efe6d4"/>`;
    for (let row = 0; row < 14; row++) for (let i = 0; i < 5; i++) {
      const cx = i * 260 + (row % 2) * 130 - 60, cy = 120 + row * 150;
      [[-70, 20, 70], [0, -10, 95], [80, 18, 75], [10, 40, 80]].forEach(([dx, dy, r]) => { g += `<circle cx="${cx + dx}" cy="${cy + dy}" r="${r}" fill="#f4ede0" stroke="#b9ab90" stroke-width="5"/>`; });
      g += `<ellipse cx="${cx + 5}" cy="${cy + 40}" rx="140" ry="55" fill="#f4ede0"/>`;
    }
    return g + `</g>`;
  }

  // ---------- OBJETOS EXTRA (v3) ----------
  function jacaranda(x, y, s = 1, t = 0) {
    let g = `<g transform="translate(${x},${y}) scale(${s})"><path d="M-14,0 L-10,-220 Q-60,-300 -110,-320 M-10,-220 Q40,-300 100,-330 M-10,-200 L-12,-340" fill="none" stroke="${OUT}" stroke-width="30" stroke-linecap="round"/><path d="M-14,0 L-10,-220 Q-60,-300 -110,-320 M-10,-220 Q40,-300 100,-330 M-10,-200 L-12,-340" fill="none" stroke="#7a5a44" stroke-width="22" stroke-linecap="round"/>`;
    const blobs = [[-120, -360, 95], [0, -420, 115], [120, -370, 100], [-60, -300, 85], [70, -300, 85], [-170, -290, 70], [170, -300, 70]];
    blobs.forEach(([bx, by, r], i) => { g += `<circle cx="${bx}" cy="${by + Math.sin(t * 2 + i) * 3}" r="${r}" fill="${['#9b7fd1', '#a98ad9', '#8f72c7'][i % 3]}" stroke="${OUT}" stroke-width="4"/>`; });
    for (let i = 0; i < 18; i++) g += `<circle cx="${-170 + (i * 47) % 340}" cy="${-450 + (i * 83) % 220}" r="10" fill="#c7b3ef" opacity="0.8"/>`;
    return g + `</g>`;
  }
  function petals(t, n = 26, color = '#a98ad9') {
    let g = '';
    for (let i = 0; i < n; i++) { const p = ((t * 0.12 + i * 0.137) % 1); const x = (i * 211) % 1080 + Math.sin(t * 1.5 + i) * 40, y = -40 + p * 2000; g += `<ellipse cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" rx="12" ry="7" transform="rotate(${(t * 90 + i * 40) % 360},${x.toFixed(0)},${y.toFixed(0)})" fill="${color}" stroke="${OUT}" stroke-width="2"/>`; }
    return g;
  }
  function rain(t, n = 70) {
    let g = '';
    for (let i = 0; i < n; i++) { const p = ((t * 1.6 + i * 0.173) % 1); const x = (i * 157) % 1100, y = -60 + p * 2000; g += `<path d="M${x},${y.toFixed(0)} l-14,46" stroke="#cfe3f0" stroke-width="5" stroke-linecap="round" opacity="0.8"/>`; }
    return g;
  }
  function water(y, t, color = '#7fa7bf') {
    let d = `M-20,${y}`;
    for (let x = -20; x <= 1100; x += 40) d += ` L${x},${(y + Math.sin(x / 60 + t * 3) * 10).toFixed(1)}`;
    return `<path d="${d} L1100,2000 L-20,2000 Z" fill="${color}" stroke="${OUT}" stroke-width="4" opacity="0.92"/>`;
  }
  function tortaAhogada(x, y, s = 1) {
    return `<g transform="translate(${x},${y}) scale(${s})"><ellipse cx="0" cy="20" rx="150" ry="44" ${st('#f3ede0')}/><ellipse cx="0" cy="10" rx="128" ry="32" fill="#b8362a" stroke="${OUT}" stroke-width="3"/><path d="M-100,4 Q-90,-70 0,-74 Q90,-70 100,4 Q0,24 -100,4 Z" ${st('#c98a3e')}/><path d="M-60,-40 q20,-10 40,0 M10,-46 q20,-10 40,0" fill="none" stroke="#8a5a26" stroke-width="5" stroke-linecap="round"/><path d="M-104,0 Q-40,-30 0,-10 Q50,-34 104,0 Q60,30 0,20 Q-60,30 -104,0 Z" fill="#c4362a" opacity="0.92"/><circle cx="-30" cy="-6" r="7" fill="#f3e3c3"/><circle cx="40" cy="0" r="6" fill="#f3e3c3"/></g>`;
  }
  function tejuino(x, y, s = 1) {
    return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-60,-170 L60,-170 L46,0 L-46,0 Z" fill="#c9905a" stroke="${OUT}" stroke-width="4" opacity="0.95"/><path d="M-58,-150 L58,-150" stroke="#fff" stroke-width="4" opacity="0.4"/><circle cx="0" cy="-178" r="40" fill="#f6f2dc" stroke="${OUT}" stroke-width="4"/><path d="M20,-150 L40,-260" stroke="#e4572e" stroke-width="10" stroke-linecap="round"/><circle cx="-40" cy="-176" r="22" fill="#9ccc5a" stroke="${OUT}" stroke-width="3"/></g>`;
  }
  function minerva(x, y, s = 1) {
    return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-150" y="-60" width="300" height="60" ${st('#d9cbb0')}/><rect x="-90" y="-420" width="180" height="360" ${st('#e4d7bd')}/><path d="M-90,-300 L90,-300 M-90,-180 L90,-180" stroke="${OUT}" stroke-width="3"/><circle cx="0" cy="-470" r="34" ${st('#7a8a6a')}/><path d="M-30,-436 L-50,-420 L50,-420 L30,-436 Z M0,-500 L60,-560" ${st('#7a8a6a')}/><path d="M-34,-436 Q0,-380 34,-436" ${st('#7a8a6a')}/></g>`;
  }
  function trumpet(s = 1) { return `<g transform="translate(40,-120) scale(${s})"><path d="M0,0 L120,-10" stroke="#e2b23a" stroke-width="12" stroke-linecap="round"/><path d="M110,-10 L160,-40 L160,22 Z" fill="#e2b23a" stroke="${OUT}" stroke-width="3"/></g>`; }
  function guitar(s = 1) { return `<g transform="translate(0,-110) scale(${s}) rotate(-25)"><ellipse cx="0" cy="20" rx="60" ry="70" ${st('#c98a3e')}/><circle cx="0" cy="10" r="16" fill="${OUT}"/><rect x="-10" y="-150" width="20" height="120" ${st('#7a4a22', 3)}/></g>`; }
  function books(x, y, n = 6, s = 1) { let g = ''; const c = ['#c23a32', '#3f6fa8', '#e9ad12', '#5a9e6f', '#9a7bd6', '#ef8a3d']; for (let i = 0; i < n; i++) g += `<rect x="${-80 + (i % 2) * 10}" y="${-i * 34 - 34}" width="${160 - (i % 3) * 14}" height="32" rx="3" ${st(c[i % 6], 3)}/>`; return `<g transform="translate(${x},${y}) scale(${s})">${g}</g>`; }
  function laptop(x, y, s = 1) { return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-110" y="-150" width="220" height="140" rx="8" ${st('#3a3f47')}/><rect x="-96" y="-138" width="192" height="114" fill="#7fc3e8"/><path d="M-80,-110 L20,-110 M-80,-90 L60,-90 M-80,-70 L0,-70" stroke="#1f4f75" stroke-width="7" stroke-linecap="round"/><path d="M-140,-10 L140,-10 L120,8 L-120,8 Z" ${st('#5a606a')}/></g>`; }
  function lake(y, t) { return `<path d="M-20,${y - 120} Q200,${y - 260} 420,${y - 140} Q640,${y - 300} 860,${y - 150} Q1000,${y - 220} 1100,${y - 160} L1100,${y} L-20,${y} Z" ${st('#8aa58a')}/>` + water(y, t, '#86aecb'); }
  function bench(x, y, s = 1) { return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-170" y="-110" width="340" height="24" rx="6" ${st('#a8744a')}/><rect x="-170" y="-180" width="340" height="22" rx="6" ${st('#a8744a')}/><path d="M-140,-86 L-140,0 M140,-86 L140,0" stroke="${OUT}" stroke-width="12"/></g>`; }
  function bigDress(x, y, s, t, o = {}) { // quinceañera
    return `<g transform="translate(${x},0)"><path d="M-170,${y} Q-140,${y - 200} -60,${y - 250} L60,${y - 250} Q140,${y - 200} 170,${y} Q0,${y + 30} -170,${y} Z" fill="${o.c || '#f2a3c0'}" stroke="${OUT}" stroke-width="4"/><path d="M-120,${y - 60} Q0,${y - 30} 120,${y - 60}" fill="none" stroke="#fff" stroke-width="5" opacity="0.6"/></g>` + person(Object.assign({ x, y: y - 120, s, t, dress: true, shirt: o.c || '#f2a3c0' }, o));
  }

  window.L = { W, H, C, OUT, st, clamp, lerp, easeOut, easeInOut, backOut, pop, rise, moveX, person, baby, nameTag, bg, ground, cerro, sun, moon, stars, thermometer, houses, shade, grill, cooler, lights, papelPicado, truck, roadSign, bubble, table, plate, machacado, tortilla, factory, furnace, stage, notes, bucket, waterTruck, skyline, flags, piggy, frame, bed, windowFrame, crossX, defs, ageTag, banner, titleLines, buildChunks, subtitles, setWorld, globe, pinMark, countryMap, clouds, esc, jacaranda, petals, rain, water, tortaAhogada, tejuino, minerva, trumpet, guitar, books, laptop, lake, bench, bigDress };
})();
