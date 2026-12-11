// Animación 2D: el mono con otra cabeza (1970). Se dibuja todo en SVG, cuadro por cuadro.
const W = 1080, H = 1920;
const T = await (await fetch('/timing.json')).json();
const words = T.words;

// ---------- utilidades ----------
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, p) => a + (b - a) * p;
const eio = (x) => { x = clamp(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const eout = (x) => { x = clamp(x); return 1 - Math.pow(1 - x, 3); };
const ein = (x) => { x = clamp(x); return x * x * x; };
const seg = (t, a, b) => clamp((t - a) / (b - a));
function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const f1 = (x) => x.toFixed(1);
const norm = (s) => s.toLowerCase().replace(/[¿?¡!.,:]/g, '');
function wt(line, pref) {
  const ws = words.filter(x => x.line === line);
  if (!pref) return ws[0].s;
  const f = ws.find(x => norm(x.w).startsWith(pref));
  if (!f) throw new Error('palabra no encontrada ' + line + ' ' + pref);
  return f.s;
}
const L = T.lines;

// ---------- definiciones fijas ----------
const defs = document.getElementById('defs');
function lin(id, stops, x2 = 1, y2 = 0) { return `<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}">${stops.map(([o, c, a = 1]) => `<stop offset="${o}" stop-color="${c}" stop-opacity="${a}"/>`).join('')}</linearGradient>`; }
function rad(id, stops, cx = .5, cy = .5, r = .5) { return `<radialGradient id="${id}" cx="${cx}" cy="${cy}" r="${r}">${stops.map(([o, c, a = 1]) => `<stop offset="${o}" stop-color="${c}" stop-opacity="${a}"/>`).join('')}</radialGradient>`; }

// pelo: trazos cortos que salen del centro
function furStrokes(seed, n, pick, pal) {
  const r = rng(seed); const out = [];
  for (let k = 0; k < n; k++) {
    const p = pick(r); if (!p) continue;
    const [x, y, ang, len, wd] = p; const c = pal[Math.floor(r() * pal.length)];
    out.push({ d: `M${f1(x)},${f1(y)}l${f1(Math.cos(ang) * len)},${f1(Math.sin(ang) * len)}`, c, wd, k: r() });
  }
  out.sort((a, b) => a.k - b.k);
  return out.map(s => `<path d="${s.d}" stroke="${s.c}" stroke-width="${s.wd.toFixed(1)}" stroke-linecap="round"/>`).join('');
}
const FUR = ['#A8834F', '#8F6C3E', '#7A5A33', '#C4A06A', '#5E4426', '#B8935C', '#D2B07A', '#9A7646'];
const FUR_D = ['#7A5A32', '#5E4426', '#8C6A3C'];
const headFur = (() => {
  const RX = 278, RY = 292, CY = -25;
  let s = `<ellipse cx="0" cy="${CY}" rx="${RX - 10}" ry="${RY - 10}" fill="url(#furBase)"/>`;
  s += furStrokes(11, 900, (r) => { const a = r() * Math.PI * 2, u = Math.sqrt(r()); return [Math.cos(a) * RX * u * .95, CY + Math.sin(a) * RY * u * .95, a + (r() - .5) * .6, 18 + 30 * u, 3 + r() * 2]; }, FUR_D);
  s += furStrokes(12, 3400, (r) => {
    const a = r() * Math.PI * 2, u = Math.pow(r(), .45); const out = u > .9;
    return [Math.cos(a) * RX * u, CY + Math.sin(a) * RY * u, a + (r() - .5) * (out ? .5 : .8) + (Math.sin(a) < -.3 ? 0 : 0), (out ? 26 + r() * 34 : 16 + r() * 26), 1.6 + r() * 2];
  }, FUR);
  return s;
})();
// flequillo que cae sobre la cara
const fringe = (() => furStrokes(13, 520, (r) => {
  const x = (r() - .5) * 430, top = -150 - 18 * Math.cos(x / 140);
  const edge = Math.abs(x) > 150 ? lerp(top, 40, (Math.abs(x) - 150) / 70) : top;
  const y = edge - r() * 40; const a = Math.PI / 2 + (r() - .5) * .9 - x / 600;
  return [x, y, a, 16 + r() * 26, 2 + r() * 2];
}, FUR))();
const cheekFur = (() => furStrokes(14, 500, (r) => {
  const side = r() < .5 ? -1 : 1; const y = -60 + r() * 260; const fx = 205 - Math.max(0, y - 40) * .32;
  const x = side * (fx + 10 + r() * 30); const a = side < 0 ? Math.PI - .2 + (r() - .5) * .8 : .2 + (r() - .5) * .8;
  return [x, y, side < 0 ? Math.PI + (Math.PI - a) - Math.PI : a, -(14 + r() * 20), 2 + r() * 2];
}, FUR))();
const shoulderFur = (() => {
  let s = `<path d="M-480,560 C-470,380 -320,300 -170,250 L170,250 C320,300 470,380 480,560 Z" fill="url(#furBody)"/>`;
  s += furStrokes(15, 1700, (r) => {
    const x = (r() - .5) * 960; const top = 250 + Math.pow(Math.abs(x) / 480, 1.6) * 170; const y = top + r() * (560 - top);
    if (Math.abs(x) < 165 && y < 300) return null;
    const a = Math.PI / 2 + Math.sign(x) * (-.9 + r() * .6) * (Math.abs(x) / 480) + (r() - .5) * .5;
    return [x, y - 10, a, 22 + r() * 30, 2.4 + r() * 2.4];
  }, FUR);
  return s;
})();
const armFur = (() => furStrokes(16, 700, (r) => {
  const p = r(); let x, y; if (p < .45) { const q = p / .45; x = lerp(360, 470, q); y = lerp(380, 640, q); } else { const q = (p - .45) / .55; x = lerp(470, 490, q); y = lerp(640, 960, q); }
  x += (r() - .5) * 70; y += (r() - .5) * 30; return [x, y, Math.PI / 2 + (r() - .5) * 1.2, 16 + r() * 22, 2.2 + r() * 2.2];
}, FUR))();

defs.innerHTML = [
  rad('furBase', [[0, '#B8925C'], [.75, '#9C784A'], [1, '#7E5E36']]),
  lin('furBody', [[0, '#9A774A'], [1, '#6E5230']], 0, 1),
  rad('faceG', [[0, '#F4CDBC'], [.55, '#E7B4A2'], [1, '#CF9282']], .5, .55, .6),
  rad('sockG', [[0, '#7A3A48', .55], [.6, '#8A4A55', .35], [1, '#9A5A60', 0]]),
  rad('irisG', [[0, '#3A1A05'], [.35, '#8A4A10'], [.75, '#C27A22'], [1, '#5A2C08']]),
  rad('earG', [[0, '#C47A6C'], [.6, '#DB9C8A'], [1, '#E8B2A0']]),
  lin('steelG', [[0, '#7E878B'], [.18, '#B9C1C4'], [.5, '#E3E7E8'], [.82, '#B4BCBF'], [1, '#737C80']]),
  lin('sheetG', [[0, '#2F8A76'], [.5, '#24705F'], [1, '#174B40']], 0, 1),
  rad('stumpG', [[0, '#FF8A78'], [.35, '#E2382E'], [1, '#8E1410']], .45, .35, .6),
  rad('sawG', [[0, '#FAFBFB'], [.55, '#C9CFD2'], [.85, '#A3ABAF'], [1, '#E5E9EA']]),
  lin('rodG', [[0, '#5A6266'], [.4, '#D5DADC'], [1, '#6B7377']], 0, 1),
  rad('vig', [[0, '#000', 0], [.65, '#000', .15], [1, '#000', .7]], .5, .45, .75),
  rad('redGlow', [[0, '#FF5A3A', .75], [.6, '#FF3A2A', .35], [1, '#FF2A1A', 0]]),
  rad('fleshBG', [[0, '#5A1C16'], [.7, '#32100C'], [1, '#160605']], .5, .5, .7),
  lin('wallG', [[0, '#D99482'], [.6, '#B86A5A'], [1, '#7A3A30']]),
  lin('artG', [[0, '#5E0E0A'], [.2, '#B0281F'], [.42, '#F06A55'], [.55, '#D8402F'], [1, '#5A0E0A']]),
  lin('veinG', [[0, '#1E0E30'], [.25, '#4E2A7A'], [.45, '#8A60C0'], [.6, '#5A3290'], [1, '#1A0C2A']]),
  rad('xrayBG', [[0, '#123A66'], [.6, '#08182E'], [1, '#030A14']], .5, .4, .8),
  rad('paperBG', [[0, '#4A3424'], [.7, '#22150D'], [1, '#0E0805']], .5, .45, .8),
  lin('paperG', [[0, '#F1EBDA'], [1, '#DDD3BC']], 0, 1),
  lin('gloveG', [[0, '#BFE3F0'], [1, '#86BED6']], 0, 1),
  lin('scrubG', [[0, '#3F9583'], [1, '#2A6E60']], 0, 1),
  lin('monG', [[0, '#D9DDDF'], [.5, '#A8AFB2'], [1, '#7D8588']], 0, 1),
  rad('lampG', [[0, '#FFFFFF'], [.6, '#F4F7F8'], [1, '#C9D2D6']]),
  `<pattern id="tiles" width="132" height="132" patternUnits="userSpaceOnUse"><rect width="132" height="132" fill="#2A4A45"/><rect x="5" y="5" width="122" height="122" fill="#2F524D"/><path d="M6,6 H126" stroke="#3A625C" stroke-width="3"/></pattern>`,
  `<pattern id="rings" width="20" height="16" patternUnits="userSpaceOnUse"><rect width="20" height="16" fill="none"/><path d="M0,8 H20" stroke="#000" stroke-opacity=".22" stroke-width="3"/></pattern>`,
  `<pattern id="brush" width="9" height="40" patternUnits="userSpaceOnUse"><path d="M3,0 V40" stroke="#fff" stroke-opacity=".08" stroke-width="2"/><path d="M7,0 V40" stroke="#000" stroke-opacity=".05" stroke-width="2"/></pattern>`,
  `<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>`,
  `<filter id="soft"><feGaussianBlur stdDeviation="14"/></filter>`,
  `<filter id="blur4"><feGaussianBlur stdDeviation="4"/></filter>`,
  `<filter id="shadow" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#000" flood-opacity=".55"/></filter>`,
  `<filter id="gray"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="linear" slope="1.1" intercept="-.05"/><feFuncG type="linear" slope="1.1" intercept="-.05"/><feFuncB type="linear" slope="1.1" intercept="-.05"/></feComponentTransfer></filter>`,
  `<clipPath id="eyeL"><ellipse cx="-95" cy="-40" rx="52" ry="40"/></clipPath><clipPath id="eyeR"><ellipse cx="95" cy="-40" rx="52" ry="40"/></clipPath>`,
  `<symbol id="headFur" overflow="visible">${headFur}</symbol>`,
  `<symbol id="fringe" overflow="visible">${fringe}${cheekFur}</symbol>`,
  `<symbol id="shoulderFur" overflow="visible">${shoulderFur}</symbol>`,
  `<symbol id="armFur" overflow="visible">${armFur}</symbol>`,
].join('');

// ---------- el mono ----------
// o: {open:0..1, lx,ly: mirada, mouth:0..1, ear:0..1, glow:0..1}
function eye(side, o) {
  const cx = side * 95, cy = -40, open = o.open ?? 0;
  let s = `<ellipse cx="${cx}" cy="${cy + 2}" rx="84" ry="68" fill="url(#sockG)"/>`;
  s += `<g clip-path="url(#${side < 0 ? 'eyeL' : 'eyeR'})"><ellipse cx="${cx}" cy="${cy}" rx="52" ry="40" fill="#1A0D06"/>`;
  const ix = cx + (o.lx || 0) * 17, iy = cy + (o.ly || 0) * 9;
  s += `<circle cx="${f1(ix)}" cy="${f1(iy)}" r="33" fill="url(#irisG)"/><circle cx="${f1(ix)}" cy="${f1(iy)}" r="14" fill="#060302"/>`;
  s += `<circle cx="${f1(ix + 11)}" cy="${f1(iy - 11)}" r="8" fill="#fff" opacity=".95"/><circle cx="${f1(ix - 9)}" cy="${f1(iy + 9)}" r="3.5" fill="#fff" opacity=".7"/>`;
  if (open < 1) { const h = 82 * (1 - open); s += `<rect x="${cx - 60}" y="${cy - 42}" width="120" height="${f1(h)}" fill="#DFA595"/><path d="M${cx - 54},${f1(cy - 42 + h)} Q${cx},${f1(cy - 34 + h)} ${cx + 54},${f1(cy - 42 + h)}" stroke="#5A2A26" stroke-width="5" fill="none"/>`; }
  s += `</g>`;
  if (open < 0.05) s += `<path d="M${cx - side * 48},${cy - 2} Q${cx},${cy + 10} ${cx + side * 48},${cy - 8}" stroke="#4A201C" stroke-width="6" stroke-linecap="round" fill="none"/>`;
  else s += `<path d="M${cx - 54},${cy - 4} Q${cx},${cy - 50} ${cx + 54},${cy - 4}" stroke="#7A3A36" stroke-width="3" fill="none" opacity=".5"/>`;
  return s;
}
function head(o = {}) {
  const ear = o.ear || 0;
  let s = '';
  for (const side of [-1, 1]) {
    const rot = side * ear * 8;
    s += `<g transform="rotate(${f1(rot)} ${side * 250} -20)"><circle cx="${side * 288}" cy="-18" r="80" fill="url(#earG)"/><ellipse cx="${side * 296}" cy="-14" rx="46" ry="52" fill="#C27464" opacity=".8"/></g>`;
  }
  s += `<use href="#headFur"/>`;
  s += `<path d="M0,-118 C60,-178 196,-162 210,-62 C220,10 178,60 158,100 C146,172 84,222 0,222 C-84,222 -146,172 -158,100 C-178,60 -220,10 -210,-62 C-196,-162 -60,-178 0,-118 Z" fill="url(#faceG)"/>`;
  s += `<ellipse cx="0" cy="150" rx="120" ry="70" fill="#C9877A" opacity=".25"/>`;
  s += eye(-1, o) + eye(1, o);
  s += `<ellipse cx="0" cy="52" rx="50" ry="36" fill="#C98276" opacity=".35"/><ellipse cx="-6" cy="40" rx="22" ry="10" fill="#fff" opacity=".18"/>`;
  s += `<ellipse cx="-20" cy="64" rx="12" ry="16" transform="rotate(-18 -20 64)" fill="#4A2020"/><ellipse cx="20" cy="64" rx="12" ry="16" transform="rotate(18 20 64)" fill="#4A2020"/>`;
  const m = o.mouth || 0;
  if (m > 0.02) {
    const ry = 8 + 52 * m;
    s += `<ellipse cx="0" cy="${f1(146 + ry * .35)}" rx="${f1(58 + 10 * m)}" ry="${f1(ry)}" fill="#3A0A0E"/>`;
    s += `<path d="M-52,${f1(146 + ry * .35 - ry * .8)} h104 v14 h-104 Z" fill="#F3EEE2"/>`;
    for (let k = -2; k <= 2; k++) s += `<path d="M${k * 20 - 8},${f1(146 + ry * .35 - ry * .8 + 13)} l8,12 l8,-12 Z" fill="#F3EEE2"/>`;
    s += `<path d="M-46,${f1(146 + ry * 1.2)} h92 v-12 h-92 Z" fill="#E9E2D2"/>`;
  } else s += `<path d="M-62,138 Q0,152 62,138" stroke="#7A3A36" stroke-width="5" stroke-linecap="round" fill="none"/>`;
  s += `<use href="#fringe"/>`;
  if (o.glow) s += `<ellipse cx="0" cy="40" rx="260" ry="250" fill="url(#redGlow)" opacity="${f1(o.glow)}"/>`;
  return s;
}
function collar(stitched) {
  let s = `<path d="M-190,250 Q0,300 190,250 L180,285 Q0,338 -180,285 Z" fill="#B3221C"/><path d="M-185,256 Q0,304 185,256" stroke="#E2463A" stroke-width="5" fill="none" opacity=".7"/>`;
  if (stitched) for (let k = -8; k <= 8; k++) { const x = k * 21, y = 268 + 44 * (1 - (k / 9) ** 2) * .55; s += `<path d="M${x - 6},${f1(y - 16)} L${x + 6},${f1(y + 16)}" stroke="#1A0A08" stroke-width="5" stroke-linecap="round"/>`; }
  return s;
}
function body(o = {}) {
  let s = '';
  s += `<use href="#shoulderFur"/>`;
  s += o.collar === false ? '' : o.stump ? `<ellipse cx="0" cy="258" rx="178" ry="58" fill="url(#stumpG)"/><ellipse cx="-45" cy="240" rx="55" ry="16" fill="#fff" opacity=".55"/>` : collar(o.stitched !== false);
  s += `<path d="M-500,505 Q-250,440 0,450 Q250,440 500,505 L560,1500 L-560,1500 Z" fill="url(#sheetG)"/>`;
  s += `<path d="M-500,505 Q-250,440 0,450 Q250,440 500,505" stroke="#3FA48E" stroke-width="6" fill="none"/>`;
  for (const x of [-300, -140, 60, 230, 380]) s += `<path d="M${x},${470 + Math.abs(x) * .05} q${x * .05},300 ${x * .12},900" stroke="#123E35" stroke-width="10" fill="none" opacity=".45"/>`;
  if (o.arm !== false) s += armSvg(o.armSway || 0);
  return s;
}
function armSvg(sway) {
  return `<g transform="rotate(${f1(sway)} 420 420)"><path d="M350,360 Q470,520 475,660 Q485,820 490,940" stroke="#7E5E36" stroke-width="92" stroke-linecap="round" fill="none"/><use href="#armFur"/><path d="M455,930 q-20,60 0,95 q15,20 30,0 q10,20 25,0 q14,10 20,-15 q14,-50 -10,-90 Z" fill="#B07A66"/></g>`;
}
const monkey = (o = {}) => `${body(o)}${o.noHead ? '' : `<g transform="translate(${f1(o.hx || 0)},${f1(o.hy || 0)}) rotate(${f1(o.hr || 0)})">${head(o)}</g>`}`;

// ---------- fondos y cámara ----------
const cam = (s, cx, cy, inner) => `<g transform="translate(540,960) scale(${s.toFixed(4)}) translate(${f1(-cx)},${f1(-cy)})">${inner}</g>`;
const tiles = () => `<rect x="-3000" y="-3000" width="6000" height="6000" fill="url(#tiles)"/>`;
const steel = () => `<rect x="-440" y="-560" width="880" height="2100" rx="46" fill="url(#steelG)"/><rect x="-440" y="-560" width="880" height="2100" rx="46" fill="url(#brush)"/><rect x="-440" y="-560" width="880" height="2100" rx="46" fill="none" stroke="#5E676B" stroke-width="6"/>`;
const vignette = () => `<rect width="${W}" height="${H}" fill="url(#vig)"/>`;
const room = (inner) => tiles() + steel() + inner;

// sierra
function saw(x, y, rot) {
  let pts = []; const N = 44;
  for (let j = 0; j < N; j++) { const a0 = j / N * Math.PI * 2, a1 = (j + .55) / N * Math.PI * 2; pts.push(`${f1(Math.cos(a0) * 188)},${f1(Math.sin(a0) * 188)}`, `${f1(Math.cos(a1) * 214)},${f1(Math.sin(a1) * 214)}`); }
  return `<g transform="translate(${f1(x)},${f1(y)})"><rect x="0" y="-26" width="900" height="52" fill="url(#rodG)"/><g transform="rotate(${f1(rot)})" filter="url(#shadow)"><polygon points="${pts.join(' ')}" fill="url(#sawG)" stroke="#8E979B" stroke-width="2"/>
  ${[0, 60, 120].map(a => `<path d="M${f1(Math.cos(a * Math.PI / 180) * 60)},${f1(Math.sin(a * Math.PI / 180) * 60)} L${f1(Math.cos(a * Math.PI / 180) * 165)},${f1(Math.sin(a * Math.PI / 180) * 165)}" stroke="#fff" stroke-opacity=".5" stroke-width="10"/>`).join('')}
  <circle r="150" fill="none" stroke="#000" stroke-opacity=".08" stroke-width="3"/><circle r="44" fill="#4A5054"/><circle r="26" fill="#D9DEE0"/><circle r="10" fill="#4A5054"/></g></g>`;
}
function spray(t, x0, y0, t0, t1, seed) {
  const r = rng(seed); let s = '';
  for (let k = 0; k < 170; k++) {
    const b = t0 + (t1 - t0) * (k / 170), age = t - b; const ang = Math.PI * (0.62 + r() * 0.75), sp = 500 + r() * 1300, kind = r(), sz = 4 + r() * 8;
    if (age < 0 || age > 0.55) continue;
    const x = x0 + Math.cos(ang) * sp * age, y = y0 - Math.abs(Math.sin(ang)) * sp * age * (r() < .5 ? 1 : -.5) + 1400 * age * age;
    if (kind < .62) s += `<ellipse cx="${f1(x)}" cy="${f1(y)}" rx="${f1(sz)}" ry="${f1(sz * .8)}" fill="#C0141A" opacity="${f1(1 - age / .55)}"/>`;
    else s += `<path d="M${f1(x)},${f1(y)} l${f1(Math.cos(ang) * 26)},${f1(-Math.abs(Math.sin(ang)) * 26)}" stroke="#fff" stroke-width="3" opacity="${f1(1 - age / .55)}"/>`;
  }
  return s;
}
function claw(side, x, y) {
  // brazo robótico verde con pinza beige que sujeta la cabeza por un lado
  const sx = side;
  return `<g transform="translate(${f1(x)},${f1(y)}) scale(${sx},1)"><rect x="0" y="-34" width="900" height="68" rx="20" fill="#2E6B5A"/><rect x="0" y="-34" width="900" height="20" rx="10" fill="#4C9A84" opacity=".7"/>
  <rect x="-20" y="-50" width="60" height="100" rx="12" fill="#9AA3A6"/><rect x="-14" y="-50" width="14" height="100" fill="#D2D8DA" opacity=".7"/>
  ${[-36, -12, 12, 36].map(dy => `<path d="M-14,${dy} q-60,${dy * .2} -78,${dy * .6 + 6}" stroke="#E4D6B4" stroke-width="20" stroke-linecap="round" fill="none"/><circle cx="-92" cy="${dy * .6 + 6}" r="9" fill="#C9B88E"/>`).join('')}</g>`;
}

// ---------- escenas ----------
const tCabeza = wt(0, 'cabeza'), tAUnMono = wt(0, 'a'), tCambio = wt(0, 'cambió'), tY1 = L[1].s, tDesperto = wt(1, 'despertó');
const tEra = L[2].s, tL3 = L[3].s, tVer = wt(3, 'ver'), tOir = wt(3, 'oír'), tMord = wt(3, 'morderle'), tL4 = L[4].s, tMedula = wt(4, 'médula'), tConectar = wt(4, 'conectar');
const tL5 = L[5].s, tPero5 = wt(5, 'pero'), tNada = wt(5, 'nada'), tL6 = L[6].s, tExito = wt(6, 'éxito'), tL7 = L[7].s, tNueve = wt(7, 'nueve'), tDias = wt(7, 'días'), tYTodo = wt(7, 'y');

function sceneSaw(t) {
  const s = lerp(1.68, 1.8, eio(t / tAUnMono));
  const sx = lerp(760, 300, eout(seg(t, 0, .45))), sy = 250;
  const glow = clamp(Math.sin(seg(t, tCabeza - .05, tAUnMono) * Math.PI)) * .9;
  const inner = room(monkey({ open: 0, glow, collar: false, arm: false }) + spray(t, 175, 250, .3, tAUnMono - .05, 7) + (t < tAUnMono - .1 ? saw(sx, sy, -t * 1300) : saw(lerp(300, 900, ein(seg(t, tCabeza + .2, tAUnMono))), sy, -t * 1300)));
  return cam(s, 0, 40, inner) + vignette();
}
function sceneSwap(t) {
  const s = 0.82, up = seg(t, tAUnMono, tAUnMono + .35);
  const down = eout(seg(t, tCambio - .25, tCambio + .55));
  let inner = tiles() + steel() + body({ stump: down < .999, stitched: false });
  if (up < 1 && t < tAUnMono + .02) inner = tiles() + steel() + body({ collar: false });
  if (up < 1) inner += `<g transform="translate(0,${f1(-Math.pow(up, 1.6) * 1900)}) rotate(${f1(up * 40)})">${head({ open: 0 })}</g>`;
  if (t > tCambio - .3) {
    const hy = lerp(-1500, 0, down), hr = lerp(-14, 0, down);
    const rel = eio(seg(t, L[0].e - .05, L[0].e + .35));
    inner += `<g transform="translate(0,${f1(hy)}) rotate(${f1(hr)})">${head({ open: 0 })}</g>`;
    inner += claw(-1, -300 - rel * 700, hy - 10) + claw(1, 300 + rel * 700, hy - 10);
    if (down > .999) inner += collar(true);
  }
  return cam(s, 0, 300, inner) + vignette();
}
function sceneWake(t) {
  const p = eio(seg(t, tY1 - .1, L[1].e + .3));
  const open = eout(seg(t, tDesperto - .05, tDesperto + .25)) * (1 - (t > tDesperto + .7 && t < tDesperto + .82 ? 1 : 0));
  return cam(lerp(1.0, 1.72, p), 0, lerp(260, 10, p), room(monkey({ open, ly: -.1 }))) + vignette();
}
function sceneVessels(t) {
  const N = 7, X = [150, 280, 415, 545, 670, 800, 930], kind = [1, 0, 1, 1, 0, 1, 0];
  const tj = X.map((_, i) => tEra + .9 + i * .64);
  const cur = clamp(Math.floor((t - tEra - .9) / .64), 0, N - 1);
  const s = lerp(1.0, 1.12, seg(t, tEra, L[2].e)), cx = lerp(540, X[cur], .25);
  let g = `<rect x="-500" y="-500" width="2100" height="2900" fill="url(#fleshBG)"/>`;
  const r = rng(5); for (let k = 0; k < 18; k++) g += `<circle cx="${f1(r() * 1080)}" cy="${f1(r() * 1920)}" r="${f1(14 + r() * 30)}" fill="#E8B04A" opacity=".18" filter="url(#blur4)"/>`;
  g += `<path d="M-200,-200 C40,300 -40,900 30,1200 C80,1500 0,1800 -200,2200 Z" fill="url(#wallG)"/><path d="M1280,-200 C1040,300 1120,900 1050,1200 C1000,1500 1080,1800 1280,2200 Z" fill="url(#wallG)" transform="scale(-1,1) translate(-1080,0) scale(-1,1) translate(-1080,0)"/>`;
  g += `<path d="M1280,-200 C1040,300 1120,900 1050,1200 C1000,1500 1080,1800 1280,2200 Z" fill="#B86A5A"/>`;
  const GY = 1060;
  X.forEach((x, i) => {
    const w = kind[i] ? 84 : 64, fill = kind[i] ? 'url(#artG)' : 'url(#veinG)';
    const half = 120 * (1 - eio(seg(t, tj[i], tj[i] + .42)));
    const top = GY - half, bot = GY + half;
    g += `<rect x="${x - w / 2}" y="-300" width="${w}" height="${f1(top + 300)}" fill="${fill}"/><rect x="${x - w / 2}" y="-300" width="${w}" height="${f1(top + 300)}" fill="url(#rings)"/>`;
    g += `<rect x="${x - w / 2}" y="${f1(bot)}" width="${w}" height="${f1(2300 - bot)}" fill="${fill}"/><rect x="${x - w / 2}" y="${f1(bot)}" width="${w}" height="${f1(2300 - bot)}" fill="url(#rings)"/>`;
    if (half > 3) g += `<ellipse cx="${x}" cy="${f1(top)}" rx="${w / 2}" ry="13" fill="#2A0606"/><ellipse cx="${x}" cy="${f1(bot)}" rx="${w / 2}" ry="13" fill="${kind[i] ? '#E05040' : '#7A50A8'}"/><ellipse cx="${x}" cy="${f1(bot + 3)}" rx="${w / 2 - 7}" ry="8" fill="#2A0606"/>`;
    else { g += `<path d="M${x - w / 2},${GY} H${x + w / 2}" stroke="#1A0606" stroke-width="5"/>`; for (let k = -1; k <= 1; k++) g += `<path d="M${x + k * w * .28 - 7},${GY - 13} l14,26" stroke="#111" stroke-width="5" stroke-linecap="round"/>`; }
  });
  // aguja curva y porta-agujas
  const nx = X[cur] + 30, ph = (t - tj[cur]) / .64, ny = GY + Math.sin(ph * Math.PI * 2) * 30;
  if (t > tEra + .5 && t < L[2].e + .2) {
    g += `<path d="M${f1(nx + 40)},${f1(ny - 30)} L${f1(nx + 700)},${f1(ny - 1100)}" stroke="#D8DEE0" stroke-width="14" stroke-linecap="round"/><path d="M${f1(nx + 40)},${f1(ny - 30)} L${f1(nx + 700)},${f1(ny - 1100)}" stroke="#7E878B" stroke-width="4"/>`;
    g += `<g transform="translate(${f1(nx)},${f1(ny)}) rotate(${f1(-30 + Math.sin(ph * Math.PI * 2) * 40)})"><path d="M-46,0 A46,46 0 1 1 0,46" stroke="#EEF2F3" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M0,46 q-120,40 -260,10" stroke="#222" stroke-width="3" fill="none"/></g>`;
  }
  return `<g transform="translate(540,960) scale(${s.toFixed(4)}) translate(${f1(-cx)},-960)">${g}</g>` + vignette();
}
function finger(x, y) {
  return `<g transform="translate(${f1(x)},${f1(y)})"><path d="M-900,-70 H-120 Q-40,-70 -10,-30 Q10,0 -10,30 Q-40,62 -120,62 H-900 Z" fill="url(#gloveG)"/><path d="M-260,-60 q14,60 0,118 M-420,-64 q14,64 0,124" stroke="#6FA8C0" stroke-width="4" fill="none"/><ellipse cx="-60" cy="-4" rx="34" ry="38" fill="#D8F0F8" opacity=".55"/>
  <path d="M-900,40 H-260 Q-200,40 -190,90 Q-180,150 -260,160 H-900 Z" fill="#9CCBDF"/></g>`;
}
function sceneSenses(t) {
  let lx = 0, ly = 0; const v = seg(t, tVer - .05, tVer + .7);
  if (v > 0 && v < 1) lx = Math.sin(v * Math.PI * 2) * -1;
  if (t > tOir - .1 && t < tMord - .5) { lx = .9; ly = -.3; }
  const fIn = eout(seg(t, tMord - .75, tMord - .05)), fOut = ein(seg(t, tMord + .12, tMord + .45));
  const fx = lerp(-700, -150, fIn) - fOut * 900;
  if (t > tMord - .75) { lx = -1; ly = .3; }
  const mouth = t > tMord - .05 ? Math.max(0, Math.sin(seg(t, tMord - .05, tMord + .45) * Math.PI)) : 0;
  const ear = t > tOir - .05 && t < tOir + .8 ? Math.sin((t - tOir) * 25) * .6 : 0;
  const jerk = mouth * -18;
  let inner = room(monkey({ open: 1, lx, ly, mouth, ear, hx: jerk }));
  if (t > tOir - .05 && t < tOir + .9) { const a = seg(t, tOir - .05, tOir + .9); for (let k = 0; k < 3; k++) { const rr = 60 + ((a * 3 + k / 3) % 1) * 160; inner += `<path d="M${f1(380 + rr * .2)},${f1(-20 - rr)} A${f1(rr)},${f1(rr)} 0 0 1 ${f1(380 + rr * .2)},${f1(-20 + rr)}" stroke="#fff" stroke-width="8" fill="none" opacity="${f1(.8 * (1 - ((a * 3 + k / 3) % 1)))}"/>`; } }
  if (fIn > 0 && fOut < 1) inner += finger(fx, 150);
  return cam(1.7, -20, 40, inner) + vignette();
}
function sceneXray(t) {
  const p = eio(seg(t, tL4, L[4].e + .3));
  const C = '#6CC4FF';
  let g = '';
  g += `<circle r="255" fill="#3C8CFF" fill-opacity=".12" stroke="${C}" stroke-width="16"/><circle r="215" fill="none" stroke="${C}" stroke-width="5" opacity=".45"/>`;
  for (const sd of [-1, 1]) g += `<path d="M${sd * 285},-120 A140,140 0 0 ${sd > 0 ? 1 : 0} ${sd * 285},120" stroke="${C}" stroke-width="12" fill="none" opacity=".8"/><path d="M${sd * 320},-160 A190,190 0 0 ${sd > 0 ? 1 : 0} ${sd * 320},160" stroke="${C}" stroke-width="5" fill="none" opacity=".4"/>`;
  g += `<ellipse cx="-88" cy="-20" rx="64" ry="54" fill="#061428" stroke="${C}" stroke-width="7"/><ellipse cx="88" cy="-20" rx="64" ry="54" fill="#061428" stroke="${C}" stroke-width="7"/><path d="M0,40 L-24,92 H24 Z" fill="#061428" stroke="${C}" stroke-width="6"/>`;
  g += `<path d="M-150,150 Q0,250 150,150" stroke="${C}" stroke-width="8" fill="none"/>${[-90, -45, 0, 45, 90].map(x => `<rect x="${x - 14}" y="${150 + (1 - (x / 150) ** 2) * 50 - 30}" width="28" height="34" rx="6" fill="none" stroke="${C}" stroke-width="5"/>`).join('')}`;
  for (let k = 0; k < 22; k++) { const y = 360 + k * 92; g += `<rect x="-78" y="${y}" width="156" height="62" rx="18" fill="#5AB4FF" fill-opacity=".22" stroke="${C}" stroke-width="6"/><path d="M-78,${y + 31} h-50 M78,${y + 31} h50" stroke="${C}" stroke-width="10" stroke-linecap="round"/>`; }
  for (let k = 0; k < 9; k++) { const y = 760 + k * 95; for (const sd of [-1, 1]) g += `<path d="M${sd * 120},${y} C${sd * 420},${y - 30} ${sd * 470},${y + 160} ${sd * 300},${y + 230}" stroke="${C}" stroke-width="9" fill="none" opacity=".75"/>`; }
  const fl = t > tConectar - .2 ? (0.6 + 0.4 * Math.sin(t * 22)) : 1;
  g += `<path d="M0,250 V275 M0,345 V2400" stroke="#E6F7FF" stroke-width="12" stroke-linecap="round" opacity="${f1(fl)}"/>`;
  const red = clamp(seg(t, tConectar - .1, tConectar + .3)) * (0.65 + 0.35 * Math.sin(t * 12));
  if (red > 0) g += `<ellipse cx="0" cy="310" rx="70" ry="44" fill="#FF3030" opacity="${f1(red)}" filter="url(#soft)"/><path d="M0,280 V340" stroke="#FF4A4A" stroke-width="8" stroke-dasharray="8 10" opacity="${f1(red)}"/>`;
  return `<rect width="${W}" height="${H}" fill="url(#xrayBG)"/>` + cam(lerp(1.15, .9, p), 0, lerp(120, 700, p), `<g filter="url(#glow)">${g}</g>`) + vignette();
}
function surgeon(x, y, s) {
  return `<g transform="translate(${f1(x)},${f1(y)}) scale(${s})"><path d="M-330,620 C-320,330 -200,260 0,250 C200,260 320,330 330,620 Z" fill="url(#scrubG)"/><path d="M-90,262 L0,370 L90,262" stroke="#1F5A4D" stroke-width="12" fill="none"/>
  <rect x="-60" y="150" width="120" height="120" fill="#E3B090"/><ellipse cx="0" cy="40" rx="150" ry="175" fill="#EDBE9C"/><circle cx="-150" cy="50" r="30" fill="#E3B090"/><circle cx="150" cy="50" r="30" fill="#E3B090"/>
  <path d="M-160,-10 C-170,-170 170,-170 160,-10 C120,-40 -120,-40 -160,-10 Z" fill="#3E8E7E"/><path d="M-160,-10 C-120,-40 120,-40 160,-10" stroke="#2C6E61" stroke-width="10" fill="none"/>
  <ellipse cx="-55" cy="20" rx="13" ry="16" fill="#2A1A12"/><ellipse cx="55" cy="20" rx="13" ry="16" fill="#2A1A12"/><path d="M-85,-12 q30,-14 60,0 M25,-12 q30,-14 60,0" stroke="#5A3A2A" stroke-width="9" stroke-linecap="round" fill="none"/>
  <path d="M-140,62 Q0,40 140,62 L130,170 Q0,215 -130,170 Z" fill="#A9D6E5"/><path d="M-120,95 Q0,80 120,95 M-120,125 Q0,112 120,125" stroke="#86B8CA" stroke-width="5" fill="none"/><path d="M-140,70 L-178,40 M140,70 L178,40" stroke="#DDEFF5" stroke-width="5"/></g>`;
}
function sceneRoom(t) {
  const sx = lerp(-1100, 1100, seg(t, tL5 - .1, tPero5 + .2));
  const lx = clamp(sx / 600, -1, 1);
  const tilt = eio(seg(t, tPero5 - .1, tNada));
  const sway = Math.sin(t * 2.1) * 1.4 * (1 - seg(t, tNada, L[5].e));
  let inner = room(monkey({ open: 1, lx: t < tPero5 + .2 ? lx : lerp(lx, 0, seg(t, tPero5 + .2, tPero5 + .6)), ly: .15, armSway: sway }));
  inner += `<circle cx="560" cy="-420" r="120" fill="url(#lampG)" opacity=".95"/><circle cx="560" cy="-420" r="230" fill="#fff" opacity=".12" filter="url(#soft)"/>`;
  let out = cam(lerp(.92, 1.08, tilt), lerp(40, 230, tilt), lerp(230, 600, tilt), inner);
  if (t < tPero5 + .4) out += surgeon(sx * .9 + 540, 1500, 1.25);
  return out + vignette();
}
function newspaper(t, e) {
  const photo = `<g filter="url(#gray)"><rect x="-190" y="-150" width="380" height="300" fill="#7E8486"/><g transform="translate(0,40) scale(.42)">${head({ open: 1 })}</g></g>`;
  let s = `<g filter="url(#shadow)"><rect x="-330" y="-450" width="660" height="900" fill="url(#paperG)"/></g>`;
  s += `<text x="0" y="-370" text-anchor="middle" font-family="DejaVu Serif, serif" font-weight="700" font-size="62" fill="#1A1714">EL DIARIO</text><path d="M-290,-345 H290 M-290,-335 H290" stroke="#1A1714" stroke-width="3"/>`;
  s += `<text x="0" y="-305" text-anchor="middle" font-family="DejaVu Serif, serif" font-size="22" fill="#3A342C">MARZO DE 1970</text>`;
  s += `<text x="0" y="-225" text-anchor="middle" font-family="DejaVu Serif, serif" font-weight="700" font-size="56" fill="#1A1714">UN MONO VIVE</text><text x="0" y="-160" text-anchor="middle" font-family="DejaVu Serif, serif" font-weight="700" font-size="56" fill="#1A1714">CON OTRA CABEZA</text>`;
  s += `<g transform="translate(0,40)">${photo}</g>`;
  for (let k = 0; k < 7; k++) { const y = 225 + k * 28; s += `<rect x="-290" y="${y}" width="${k === 6 ? 300 : 270}" height="10" fill="#9A9284"/><rect x="20" y="${y}" width="${k === 6 ? 180 : 270}" height="10" fill="#9A9284"/>`; }
  return `<g transform="rotate(${f1((1 - e) * 720 - 5)}) scale(${(0.05 + 0.95 * e).toFixed(3)})">${s}</g>`;
}
function scenePaper(t) {
  const e = eout(seg(t, tL6 - .1, tL6 + .55)); const z = lerp(1.0, 1.1, seg(t, tL6, L[6].e + .4));
  return `<rect width="${W}" height="${H}" fill="url(#paperBG)"/><g transform="translate(540,1000) scale(${z.toFixed(3)})">${newspaper(t, e)}</g>` + vignette();
}
function page(n) {
  return `<g filter="url(#shadow)"><rect x="-190" y="-215" width="380" height="430" fill="#EFE8D8"/></g><rect x="-190" y="-215" width="380" height="82" fill="#C3302B"/><text x="0" y="-160" text-anchor="middle" font-family="DejaVu Serif, serif" font-weight="700" font-size="38" fill="#fff">MARZO 1970</text>
  <text x="0" y="110" text-anchor="middle" font-family="DejaVu Serif, serif" font-weight="700" font-size="240" fill="#1A1A1A">${n}</text><text x="0" y="175" text-anchor="middle" font-family="DejaVu Serif, serif" font-weight="700" font-size="42" fill="#1A1A1A">DÍA</text>`;
}
function monitor(t, flatAt) {
  let pts = []; for (let i = 0; i <= 120; i++) {
    const x = -170 + i * (340 / 120); const tt = t - (120 - i) * .012; let y = 0;
    if (tt < flatAt) { const ph = (tt % .75) / .75; if (ph > .3 && ph < .34) y = -60 * Math.sin((ph - .3) / .04 * Math.PI); else if (ph > .34 && ph < .38) y = 30 * Math.sin((ph - .34) / .04 * Math.PI); else if (ph > .5 && ph < .6) y = -12 * Math.sin((ph - .5) / .1 * Math.PI); }
    pts.push(`${f1(x)},${f1(y)}`);
  }
  const led = Math.floor(t * 3) % 2 ? '#FF3A3A' : '#5A1A1A';
  return `<g filter="url(#shadow)"><rect x="-230" y="-125" width="460" height="250" rx="34" fill="url(#monG)"/></g><rect x="-200" y="-95" width="370" height="190" rx="20" fill="#06140E" stroke="#4E5558" stroke-width="6"/>
  <polyline points="${pts.join(' ')}" fill="none" stroke="#3CFF8A" stroke-width="5" filter="url(#glow)" transform="translate(-15,10)"/>
  ${[-55, 0, 55].map(y => `<circle cx="200" cy="${y}" r="13" fill="#3A4043"/><circle cx="198" cy="${y - 2}" r="6" fill="#9AA2A5"/>`).join('')}<circle cx="200" cy="100" r="7" fill="${led}"/>`;
}
function sceneCalendar(t) {
  const t0 = tL7 + .05, step = (tNueve - t0) / 8;
  const n = clamp(1 + Math.floor((t - t0) / step), 1, 9);
  const r = rng(21); let s = tiles();
  const rot = [], off = []; for (let k = 1; k <= 9; k++) { rot.push((r() - .5) * 50); off.push([(r() - .5) * 260, (r() - .5) * 160]); }
  let g = '';
  for (let k = 1; k <= n; k++) {
    const born = t0 + (k - 1) * step, e = eout(seg(t, born, born + .16));
    const final = k === 9; const rr = final ? lerp(rot[8], 0, eout(seg(t, born, born + .3))) : rot[k - 1];
    const [ox, oy] = final ? [lerp(off[8][0], 0, eout(seg(t, born, born + .3))), lerp(off[8][1], 0, eout(seg(t, born, born + .3)))] : off[k - 1];
    const sc = lerp(1.35, 1, e);
    g += `<g transform="translate(${f1(ox)},${f1(oy)}) rotate(${f1(rr)}) scale(${sc.toFixed(3)})" opacity="${f1(k < n ? .9 : e)}">${page(k)}</g>`;
  }
  if (n === 9) { const c = eio(seg(t, tNueve + .05, tNueve + .4)); g += `<ellipse cx="0" cy="40" rx="130" ry="118" fill="none" stroke="#C3302B" stroke-width="12" stroke-dasharray="${f1(c * 790)} 900" transform="rotate(-80 0 40)"/>`; }
  s += `<g transform="translate(540,800)">${g}</g><g transform="translate(540,1360)">${monitor(t, tDias + .1)}</g>`;
  return s + vignette();
}
function sceneEnd(t) {
  const p = eio(seg(t, tYTodo - .1, T.total));
  return cam(lerp(1.2, 1.66, p), 0, lerp(200, 45, p), room(monkey({ open: 0, arm: false }))) + vignette();
}

const SHOTS = [
  [0, sceneSaw], [tAUnMono - .02, sceneSwap], [tY1 - .05, sceneWake], [tEra - .1, sceneVessels], [tL3 - .1, sceneSenses],
  [tL4 - .1, sceneXray], [tL5 - .1, sceneRoom], [tL6 - .12, scenePaper], [tL7 - .05, sceneCalendar], [tYTodo - .05, sceneEnd],
];

// ---------- subtítulos ----------
const KEY = new Set(['cabeza@0', 'despertó@1', 'cosido@2', 'morderle@3', 'nada@5', 'éxito@6', 'nueve@7']);
const chunks = []; { let c = [];
  for (const wd of words) {
    const txt = c.map(x => x.w).join(' ');
    if (c.length && (/[.]$/.test(c[c.length - 1].w) || (txt + ' ' + wd.w).length > 27)) { chunks.push(c); c = []; }
    c.push(wd);
  }
  if (c.length) chunks.push(c); }
const sub = document.getElementById('sub');
function caption(t) {
  let ch = null; for (const c of chunks) if (t >= c[0].s - .02) ch = c;
  if (!ch) { sub.innerHTML = ''; return; }
  const shown = ch.filter(x => t >= x.s - .02);
  sub.innerHTML = shown.map((x, i) => {
    const key = KEY.has(norm(x.w) + '@' + x.line); const cur = i === shown.length - 1;
    return `<span class="${key ? 'b' : ''} ${cur ? 'c' : ''}">${x.w}</span>`;
  }).join('');
}

const root = document.getElementById('root');
window.renderFrame = (t) => {
  let f = SHOTS[0][1]; for (const [s0, fn] of SHOTS) if (t >= s0) f = fn;
  root.innerHTML = f(t); caption(t);
};
window.TOTAL = T.total;
window.ready = true;
