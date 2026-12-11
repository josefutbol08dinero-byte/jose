// ¿Por qué la ONU no hace nada por las mujeres de Afganistán? Animación 2D en SVG, cuadro por cuadro.
const W = 1080, H = 1920;
const T = await (await fetch('/timing.json')).json();
const words = T.words, L = T.lines;

const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, p) => a + (b - a) * p;
const eio = (x) => { x = clamp(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const eout = (x) => { x = clamp(x); return 1 - Math.pow(1 - x, 3); };
const back = (x) => { x = clamp(x); const c1 = 1.8, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const seg = (t, a, b) => clamp((t - a) / (b - a));
const pop = (t, t0, d = .32) => t < t0 ? 0 : back((t - t0) / d);
function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const f1 = (x) => (+x).toFixed(1);
const norm = (s) => s.toLowerCase().replace(/[¿?¡!.,:;…]/g, '');
function wt(line, pref, nth = 0) {
  const ws = words.filter(x => x.line === line);
  if (!pref) return ws[0].s;
  const f = ws.filter(x => norm(x.w).startsWith(pref))[nth];
  if (!f) throw new Error('palabra no encontrada ' + line + ' ' + pref);
  return f.s;
}
const ls = (i) => L[i].s, le = (i) => L[i].e;
const blink = (t, s = 0) => { const p = (t + s * 1.37) % 3.4; return p < 0.14 ? Math.sin(p / 0.14 * Math.PI) : 0; };
const O = '#2B1E2E';

// medidas de texto para etiquetas
const ctx = document.createElement('canvas').getContext('2d');
const tw = (s, size, wgt = 900) => { ctx.font = `${wgt} ${size}px M`; return ctx.measureText(s).width; };

// ---------- definiciones ----------
const lin = (id, stops, x2 = 0, y2 = 1) => `<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}">${stops.map(([o, c, a = 1]) => `<stop offset="${o}" stop-color="${c}" stop-opacity="${a}"/>`).join('')}</linearGradient>`;
const rad = (id, stops, cx = .5, cy = .5, r = .5) => `<radialGradient id="${id}" cx="${cx}" cy="${cy}" r="${r}">${stops.map(([o, c, a = 1]) => `<stop offset="${o}" stop-color="${c}" stop-opacity="${a}"/>`).join('')}</radialGradient>`;
document.getElementById('defs').innerHTML = [
  lin('sunset', [[0, '#4A2A72'], [.32, '#8E3F86'], [.55, '#D9637A'], [.72, '#F39A62'], [.85, '#F8C078']]),
  lin('night', [[0, '#0B1030'], [.6, '#1C2560'], [1, '#2E2A6A']]),
  lin('ground', [[0, '#C98A5A'], [1, '#A86A40']]),
  lin('wall', [[0, '#D9A672'], [1, '#B98250']]),
  lin('blueWall', [[0, '#1E3E7A'], [1, '#14295A']]),
  lin('wood', [[0, '#7A4A2A'], [1, '#4E2C16']]),
  lin('glass', [[0, '#4FA3C8'], [.5, '#8FD0E6'], [1, '#3A86AE']], 1, 0),
  lin('water', [[0, '#141C4A'], [1, '#0A0E28']]),
  rad('vig', [[0, '#000', 0], [.65, '#000', .12], [1, '#000', .55]], .5, .5, .75),
  rad('glow', [[0, '#FFE7A0', .9], [1, '#FFE7A0', 0]]),
  rad('moon', [[0, '#FFF6D8'], [1, '#F2D890']]),
  rad('council', [[0, '#2A3E8A'], [1, '#0E163A']], .5, .45, .7),
  `<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#000" flood-opacity=".35"/></filter>`,
  `<filter id="blurx" x="-20%" y="0" width="140%" height="100%"><feGaussianBlur stdDeviation="22 0"/></filter>`,
  `<filter id="soft"><feGaussianBlur stdDeviation="20"/></filter>`,
].join('');

// ---------- piezas de interfaz ----------
function label(text, x, y, p, o = {}) {
  if (p <= 0) return '';
  const size = o.size || 62, lines = text.split('\n'); const w = Math.max(...lines.map(l => tw(l, size))) + 64, h = lines.length * size * 1.08 + 34;
  const bg = o.red ? '#C8202E' : '#16111C', fg = o.red ? '#fff' : '#FFD93B', bd = o.red ? '#fff' : '#FFD93B';
  return `<g transform="translate(${f1(x)},${f1(y)}) rotate(${o.rot ?? -3}) scale(${p.toFixed(3)})" filter="url(#sh)"><rect x="${f1(-w / 2)}" y="${f1(-h / 2)}" width="${f1(w)}" height="${f1(h)}" rx="18" fill="${bg}" stroke="${bd}" stroke-width="7"/>
  ${lines.map((l, i) => `<text x="0" y="${f1(-h / 2 + 17 + size * .86 + i * size * 1.08)}" text-anchor="middle" font-family="M" font-weight="900" font-size="${size}" fill="${i && o.sub ? o.sub : fg}">${l}</text>`).join('')}</g>`;
}
function stamp(text, x, y, t0, t, o = {}) {
  if (t < t0) return '';
  const k = seg(t, t0, t0 + .16); const sc = lerp(2.4, 1, eout(k)); const size = o.size || 64; const w = tw(text, size) + 60;
  return `<g transform="translate(${x},${y}) rotate(${o.rot ?? -8}) scale(${sc.toFixed(3)})" opacity="${f1(clamp(k * 3))}"><rect x="${f1(-w / 2)}" y="${-size * .72}" width="${f1(w)}" height="${f1(size * 1.44)}" rx="12" fill="#FBE3E3" stroke="#D0202E" stroke-width="8"/><text x="0" y="${f1(size * .34)}" text-anchor="middle" font-family="M" font-weight="900" font-size="${size}" fill="#D0202E">${text}</text></g>`;
}
const shake = (t, t0, a = 18) => t > t0 && t < t0 + .3 ? Math.sin((t - t0) * 70) * a * (1 - (t - t0) / .3) : 0;
function xMark(x, y, s, p, w = 14) { if (p <= 0) return ''; const a = clamp(p * 2), b = clamp(p * 2 - 1); return `<g transform="translate(${x},${y})" stroke="#E0202E" stroke-width="${w}" stroke-linecap="round"><path d="M${-s},${-s} L${f1(-s + 2 * s * a)},${f1(-s + 2 * s * a)}"/>${b > 0 ? `<path d="M${s},${-s} L${f1(s - 2 * s * b)},${f1(-s + 2 * s * b)}"/>` : ''}</g>`; }
function card(icon, text, x, y, p, crossed = 0, rot = -4) {
  if (p <= 0) return ''; const w = tw(text, 44, 900) + 160;
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${p.toFixed(3)})" filter="url(#sh)"><rect x="${f1(-w / 2)}" y="-58" width="${f1(w)}" height="116" rx="20" fill="#FFF8EC" stroke="${O}" stroke-width="7"/><g transform="translate(${f1(-w / 2 + 62)},0)">${icon}</g><text x="${f1(-w / 2 + 120)}" y="16" font-family="M" font-weight="900" font-size="44" fill="${O}">${text}</text>${crossed > 0 ? `<path d="M${f1(-w / 2 + 10)},30 L${f1(-w / 2 + 10 + (w - 20) * clamp(crossed * 2))},${f1(30 - 60 * clamp(crossed * 2))}" stroke="#E0202E" stroke-width="12" stroke-linecap="round"/>${crossed > .5 ? `<path d="M${f1(-w / 2 + 10)},-30 L${f1(-w / 2 + 10 + (w - 20) * clamp(crossed * 2 - 1))},${f1(-30 + 60 * clamp(crossed * 2 - 1))}" stroke="#E0202E" stroke-width="12" stroke-linecap="round"/>` : ''}` : ''}</g>`;
}
const ICON = {
  cap: `<path d="M-40,-6 L0,-26 L40,-6 L0,14Z" fill="${O}"/><path d="M-24,4 V20 Q0,32 24,20 V4" fill="${O}"/>`,
  tree: `<circle cy="-12" r="24" fill="#3AA05A" stroke="${O}" stroke-width="5"/><rect x="-5" y="8" width="10" height="24" fill="#7A4A2A"/>`,
  dumbbell: `<rect x="-36" y="-5" width="72" height="10" fill="${O}"/><rect x="-40" y="-20" width="14" height="40" rx="4" fill="${O}"/><rect x="26" y="-20" width="14" height="40" rx="4" fill="${O}"/>`,
  tank: `<rect x="-36" y="-2" width="72" height="22" rx="8" fill="#5A7A3A" stroke="${O}" stroke-width="4"/><rect x="-18" y="-18" width="36" height="18" rx="6" fill="#6A8A4A" stroke="${O}" stroke-width="4"/><rect x="14" y="-14" width="34" height="7" fill="${O}"/>`,
  badge: `<path d="M0,-30 L26,-18 L22,14 L0,30 L-22,14 L-26,-18Z" fill="#2A5AC8" stroke="${O}" stroke-width="4"/><circle r="9" fill="#FFD93B"/>`,
  food: `<path d="M-30,-4 H30 Q28,26 0,28 Q-28,26 -30,-4Z" fill="#E8A040" stroke="${O}" stroke-width="4"/><circle cx="-8" cy="-12" r="10" fill="#E05A3A"/><circle cx="12" cy="-10" r="9" fill="#5AB04A"/>`,
  doc: `<rect x="-14" y="-30" width="28" height="60" fill="#E0202E"/><rect x="-30" y="-14" width="60" height="28" fill="#E0202E"/>`,
};

// ---------- personajes ----------
function girl(t, o = {}) {
  const br = Math.sin(t * 2.4 + (o.seed || 0)) * 5, bl = blink(t, o.seed || 0);
  const cry = o.cry, hijab = o.hijab || '#F6F2EA', dress = o.dress || '#26243E';
  let s = `<ellipse cx="0" cy="6" rx="150" ry="22" fill="#000" opacity=".18"/>`;
  s += `<rect x="-62" y="-250" width="44" height="240" fill="#22202E" stroke="${O}" stroke-width="5"/><rect x="18" y="-250" width="44" height="240" fill="#22202E" stroke="${O}" stroke-width="5"/>`;
  s += `<path d="M-74,-8 h62 v-26 q-30,-14 -62,4Z M12,-8 h62 v-22 q-32,-18 -62,0Z" fill="#5A3A2A" stroke="${O}" stroke-width="5"/>`;
  s += `<g transform="translate(0,${f1(br * .4)})">`;
  if (o.bag !== false) s += `<rect x="-150" y="-560" width="70" height="230" rx="24" fill="#C8303A" stroke="${O}" stroke-width="6"/>`;
  s += `<path d="M-118,-250 L-100,-560 Q0,-600 100,-560 L118,-250 Q0,-230 -118,-250Z" fill="${dress}" stroke="${O}" stroke-width="6"/>`;
  s += `<circle cx="70" cy="-420" r="22" fill="#F2C890" stroke="${O}" stroke-width="5"/>`;
  const wave = o.wave ? Math.sin(t * 9) * 18 : 0;
  s += o.wave ? `<g transform="rotate(${f1(-150 + wave)} 100 -540)"><rect x="90" y="-560" width="150" height="46" rx="22" fill="${dress}" stroke="${O}" stroke-width="5"/><circle cx="250" cy="-537" r="26" fill="#C98E62" stroke="${O}" stroke-width="5"/></g>` : `<path d="M100,-540 q30,120 10,200" stroke="${O}" stroke-width="54" stroke-linecap="round" fill="none"/><path d="M100,-540 q30,120 10,200" stroke="${dress}" stroke-width="42" stroke-linecap="round" fill="none"/><circle cx="110" cy="-330" r="24" fill="#C98E62" stroke="${O}" stroke-width="5"/>`;
  s += `<path d="M-100,-540 q-30,120 -10,200" stroke="${O}" stroke-width="54" stroke-linecap="round" fill="none"/><path d="M-100,-540 q-30,120 -10,200" stroke="${dress}" stroke-width="42" stroke-linecap="round" fill="none"/><circle cx="-110" cy="-330" r="24" fill="#C98E62" stroke="${O}" stroke-width="5"/>`;
  s += `</g><g transform="translate(0,${f1(br * .6)}) rotate(${f1(o.tilt || 0)} 0 -600)">`;
  s += `<path d="M-160,-530 C-170,-760 -130,-950 0,-955 C130,-950 170,-760 160,-530 Q0,-500 -160,-530Z" fill="${hijab}" stroke="${O}" stroke-width="7"/>`;
  s += `<path d="M-92,-760 C-96,-860 -50,-880 0,-880 C50,-880 96,-860 92,-760 C90,-690 60,-650 0,-648 C-60,-650 -90,-690 -92,-760Z" fill="#C98E62" stroke="${O}" stroke-width="6"/>`;
  s += `<path d="M-110,-760 C-110,-890 110,-890 110,-760 C100,-840 -100,-840 -110,-760Z" fill="${hijab}" stroke="${O}" stroke-width="5"/>`;
  s += `<ellipse cx="-56" cy="-718" rx="14" ry="9" fill="#E8826A" opacity=".55"/><ellipse cx="56" cy="-718" rx="14" ry="9" fill="#E8826A" opacity=".55"/>`;
  const lx = (o.look || 0) * 6;
  for (const sd of [-1, 1]) {
    const ex = sd * 36, ey = -770;
    s += `<ellipse cx="${ex}" cy="${ey}" rx="22" ry="${f1(25 * (1 - bl * .9))}" fill="#fff" stroke="${O}" stroke-width="5"/>`;
    if (bl < .6) s += `<circle cx="${f1(ex + lx + sd * 2)}" cy="${ey + 3}" r="10" fill="${O}"/><circle cx="${f1(ex + lx + sd * 2 + 3)}" cy="${ey - 1}" r="3.5" fill="#fff"/>`;
    s += cry ? `<path d="M${ex - sd * 26},${ey - 30} L${ex + sd * 18},${ey - 40}" stroke="${O}" stroke-width="7" stroke-linecap="round"/>` : `<path d="M${ex - 22},${ey - 36} Q${ex},${ey - 46} ${ex + 22},${ey - 36}" stroke="${O}" stroke-width="7" stroke-linecap="round" fill="none"/>`;
  }
  s += `<path d="M-8,-735 q-10,26 4,32 q10,2 14,-6" stroke="${O}" stroke-width="5" fill="#B87A52"/>`;
  const m = o.mouth || 0;
  s += m > .05 ? `<ellipse cx="0" cy="-684" rx="${f1(14 + m * 6)}" ry="${f1(6 + m * 12)}" fill="#6A1E22" stroke="${O}" stroke-width="5"/>` : cry ? `<path d="M-20,-678 Q0,-694 20,-678" stroke="${O}" stroke-width="6" fill="none" stroke-linecap="round"/>` : `<path d="M-18,-686 Q0,-674 18,-686" stroke="${O}" stroke-width="6" fill="none" stroke-linecap="round"/>`;
  if (cry) { const d = (t * 1.2) % 1; s += `<path d="M-40,${f1(-748 + d * 70)} q-10,18 0,24 q10,-6 0,-24Z" fill="#7AC8F0" stroke="${O}" stroke-width="3" opacity="${f1(1 - d)}"/>`; }
  s += `</g>`;
  return s;
}
function unman(t, o = {}) {
  const br = Math.sin(t * 2 + 1) * 4, bl = blink(t, 3), m = o.mouth || 0;
  let s = '';
  if (!o.seated) s += `<ellipse cx="0" cy="6" rx="160" ry="22" fill="#000" opacity=".18"/><rect x="-70" y="-300" width="58" height="300" fill="#1E2A4A" stroke="${O}" stroke-width="5"/><rect x="12" y="-300" width="58" height="300" fill="#1E2A4A" stroke="${O}" stroke-width="5"/><path d="M-86,-4 h74 v-24 h-60Z M12,-4 h74 l-14,-24 h-60Z" fill="#14100E" stroke="${O}" stroke-width="5"/>`;
  s += `<g transform="translate(0,${f1(br * .4)})"><path d="M-170,-290 L-150,-620 Q0,-670 150,-620 L170,-290Z" fill="#22305A" stroke="${O}" stroke-width="7"/>`;
  s += `<path d="M-60,-650 L0,-500 L60,-650Z" fill="#F4F4F4" stroke="${O}" stroke-width="5"/><path d="M0,-630 L-18,-600 L0,-460 L18,-600Z" fill="#3A7AD8" stroke="${O}" stroke-width="4"/><path d="M-60,-650 L-30,-470 L-95,-610Z M60,-650 L30,-470 L95,-610Z" fill="#2A3A6A" stroke="${O}" stroke-width="4"/>`;
  s += `<rect x="78" y="-560" width="46" height="34" rx="6" fill="#fff" stroke="${O}" stroke-width="4"/>`;
  const arm = o.arm || 'down';
  if (arm === 'point') s += `<path d="M150,-600 L330,-470" stroke="${O}" stroke-width="64" stroke-linecap="round"/><path d="M150,-600 L330,-470" stroke="#22305A" stroke-width="50" stroke-linecap="round"/><circle cx="345" cy="-458" r="28" fill="#E8B48A" stroke="${O}" stroke-width="5"/>`;
  else if (arm === 'shrug') { for (const sd of [-1, 1]) s += `<path d="M${sd * 150},-600 L${sd * 230},-460 L${sd * 300},-560" stroke="${O}" stroke-width="58" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M${sd * 150},-600 L${sd * 230},-460 L${sd * 300},-560" stroke="#22305A" stroke-width="44" stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="${sd * 310}" cy="-585" r="28" fill="#E8B48A" stroke="${O}" stroke-width="5"/>`; }
  else if (!o.seated) for (const sd of [-1, 1]) s += `<path d="M${sd * 150},-600 Q${sd * 175},-450 ${sd * 160},-320" stroke="${O}" stroke-width="58" stroke-linecap="round" fill="none"/><path d="M${sd * 150},-600 Q${sd * 175},-450 ${sd * 160},-320" stroke="#22305A" stroke-width="44" stroke-linecap="round" fill="none"/><circle cx="${sd * 160}" cy="-300" r="27" fill="#E8B48A" stroke="${O}" stroke-width="5"/>`;
  s += `</g><g transform="translate(0,${f1(br * .6)}) rotate(${f1(o.nod ? Math.sin(t * 10) * 4 : 0)} 0 -660)">`;
  s += `<rect x="-38" y="-700" width="76" height="70" fill="#D9A07A" stroke="${O}" stroke-width="5"/>`;
  s += `<ellipse cx="-118" cy="-820" rx="22" ry="32" fill="#E8B48A" stroke="${O}" stroke-width="5"/><ellipse cx="118" cy="-820" rx="22" ry="32" fill="#E8B48A" stroke="${O}" stroke-width="5"/>`;
  s += `<path d="M-115,-840 C-118,-960 -60,-990 0,-990 C60,-990 118,-960 115,-840 C112,-760 70,-690 0,-688 C-70,-690 -112,-760 -115,-840Z" fill="#E8B48A" stroke="${O}" stroke-width="6"/>`;
  s += `<path d="M-118,-850 C-120,-900 -100,-920 -84,-920 L-84,-860Z M118,-850 C120,-900 100,-920 84,-920 L84,-860Z" fill="#B8B8C0" stroke="${O}" stroke-width="4"/>`;
  for (const sd of [-1, 1]) {
    const ex = sd * 44, ey = -830;
    s += `<circle cx="${ex}" cy="${ey}" r="30" fill="#fff" fill-opacity=".35" stroke="${O}" stroke-width="6"/>`;
    s += bl > .5 ? `<path d="M${ex - 12},${ey} h24" stroke="${O}" stroke-width="5"/>` : `<circle cx="${ex}" cy="${ey}" r="8" fill="${O}"/>`;
    s += `<path d="M${ex - 24},${ey - 44} Q${ex},${ey - 52} ${ex + 24},${ey - 44}" stroke="#8A8A92" stroke-width="9" stroke-linecap="round" fill="none"/>`;
  }
  s += `<path d="M-14,-830 h28" stroke="${O}" stroke-width="5"/><path d="M-6,-810 q-8,26 6,30" stroke="${O}" stroke-width="5" fill="none"/>`;
  s += `<path d="M-40,-760 Q0,-748 40,-760 Q0,-772 -40,-760Z" fill="#D0D0D6" stroke="${O}" stroke-width="4"/>`;
  s += m > .05 ? `<ellipse cx="0" cy="-736" rx="18" ry="${f1(4 + m * 10)}" fill="#6A1E22" stroke="${O}" stroke-width="4"/>` : `<path d="M-20,-738 Q0,-730 20,-738" stroke="${O}" stroke-width="5" fill="none" stroke-linecap="round"/>`;
  s += `</g>`;
  return s;
}
function taliban(t, o = {}) {
  const br = Math.sin(t * 2.1 + (o.seed || 2)) * 4, bl = blink(t, (o.seed || 2) + 1);
  let s = '';
  if (!o.seated) s += `<ellipse cx="0" cy="6" rx="160" ry="22" fill="#000" opacity=".18"/><rect x="-70" y="-260" width="58" height="260" fill="#5A5A60" stroke="${O}" stroke-width="5"/><rect x="12" y="-260" width="58" height="260" fill="#5A5A60" stroke="${O}" stroke-width="5"/>`;
  s += `<g transform="translate(0,${f1(br * .4)})"><path d="M-160,-230 L-150,-620 Q0,-670 150,-620 L160,-230Z" fill="#D8D2C4" stroke="${O}" stroke-width="7"/><path d="M-150,-620 Q-60,-650 -50,-600 L-60,-300 L-140,-300Z M150,-620 Q60,-650 50,-600 L60,-300 L140,-300Z" fill="#6A6A72" stroke="${O}" stroke-width="5"/>`;
  if (o.block) s += `<path d="M140,-580 L360,-560" stroke="${O}" stroke-width="64" stroke-linecap="round"/><path d="M140,-580 L360,-560" stroke="#D8D2C4" stroke-width="50" stroke-linecap="round"/><circle cx="380" cy="-560" r="30" fill="#A8704A" stroke="${O}" stroke-width="5"/>`;
  s += `</g><g transform="translate(0,${f1(br * .6)})">`;
  s += `<path d="M-108,-850 C-110,-940 -60,-970 0,-970 C60,-970 110,-940 108,-850 C106,-770 70,-700 0,-698 C-70,-700 -106,-770 -108,-850Z" fill="#A8704A" stroke="${O}" stroke-width="6"/>`;
  s += `<path d="M-110,-820 C-120,-700 -60,-560 0,-555 C60,-560 120,-700 110,-820 C90,-760 60,-740 0,-742 C-60,-740 -90,-760 -110,-820Z" fill="#1A1414" stroke="${O}" stroke-width="5"/>`;
  s += `<path d="M-40,-760 Q0,-730 40,-760" stroke="#5A2A1A" stroke-width="7" fill="none"/>`;
  for (const sd of [-1, 1]) { const ex = sd * 40, ey = -850; s += `<ellipse cx="${ex}" cy="${ey}" rx="18" ry="${f1(20 * (1 - bl * .9))}" fill="#fff" stroke="${O}" stroke-width="5"/>${bl < .6 ? `<circle cx="${ex + 3}" cy="${ey + 2}" r="8" fill="${O}"/>` : ''}<path d="M${ex - sd * 24},${ey - 36} L${ex + sd * 20},${ey - 26}" stroke="${O}" stroke-width="9" stroke-linecap="round"/>`; }
  s += `<path d="M-6,-830 q-10,30 8,34" stroke="${O}" stroke-width="5" fill="none"/>`;
  s += `<path d="M-128,-880 C-140,-1010 140,-1010 128,-880 C90,-910 -90,-910 -128,-880Z" fill="#1E1A1E" stroke="${O}" stroke-width="7"/><path d="M-120,-930 Q0,-960 120,-930 M-110,-970 Q0,-1000 110,-970" stroke="#3A343A" stroke-width="6" fill="none"/><path d="M120,-890 q40,40 20,140" stroke="${O}" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M120,-890 q40,40 20,140" stroke="#1E1A1E" stroke-width="20" fill="none" stroke-linecap="round"/>`;
  s += `</g>`;
  return s;
}
const at = (x, y, s, inner) => `<g transform="translate(${f1(x)},${f1(y)}) scale(${s})">${inner}</g>`;

// ---------- fondos ----------
function sky(t) {
  let s = `<rect x="-200" y="-200" width="1480" height="2400" fill="url(#sunset)"/>`;
  const r = rng(2); for (let k = 0; k < 7; k++) { const y = 200 + r() * 700, w = 250 + r() * 300, x = ((r() * 1400 + t * (8 + r() * 10)) % 1700) - 300; s += `<ellipse cx="${f1(x)}" cy="${f1(y)}" rx="${f1(w)}" ry="${f1(22 + r() * 18)}" fill="#F7A9A0" opacity=".35"/>`; }
  for (let k = 0; k < 18; k++) s += `<circle cx="${f1(r() * W)}" cy="${f1(r() * 500)}" r="${f1(2 + r() * 2)}" fill="#fff" opacity="${f1(.3 + .4 * Math.abs(Math.sin(t + k)))}"/>`;
  return s;
}
function mountains(par = 0) {
  return `<g transform="translate(${f1(par)},0)"><path d="M-300,1100 L-60,860 L120,1000 L330,780 L560,1010 L760,820 L980,1000 L1180,840 L1400,1100Z" fill="#7A5AA0"/><path d="M-60,860 L0,920 L-30,915 L-90,890Z M330,780 L400,850 L360,840 L300,810Z M760,820 L830,885 L790,880 L730,850Z M1180,840 L1240,900 L1200,895 L1150,870Z" fill="#E8DDF2"/>
  <path d="M-300,1150 L-20,980 L220,1110 L480,950 L700,1100 L960,960 L1400,1150Z" fill="#9A6AA8" opacity=".9"/></g>`;
}
const hillHouses = (() => { const r = rng(5); let s = `<path d="M-300,1250 L-300,980 Q-100,900 140,960 Q280,1010 420,1250Z" fill="#B88A5E"/>`; for (let k = 0; k < 46; k++) { const x = -260 + r() * 620, y = 960 + r() * 260; if (y < 960 + Math.abs(x - 40) * .25) continue; s += `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(34 + r() * 26)}" height="${f1(24 + r() * 18)}" fill="${r() < .5 ? '#D9B07A' : '#C89A68'}" stroke="#7A5434" stroke-width="2"/>${r() < .55 ? `<rect x="${f1(x + 8)}" y="${f1(y + 8)}" width="8" height="8" fill="#FFD27A"/>` : ''}`; } return s; })();
function ground(y = 1250) { const r = rng(7); let s = `<rect x="-300" y="${y}" width="1680" height="${2200 - y}" fill="url(#ground)"/>`; for (let k = 0; k < 40; k++) s += `<ellipse cx="${f1(r() * 1080)}" cy="${f1(y + 40 + r() * (1900 - y))}" rx="${f1(5 + r() * 8)}" ry="${f1(3 + r() * 4)}" fill="#E8C8A0" opacity=".7"/>`; return s; }
function unFlag(x, y, t, s = 1) {
  const wv = (k) => Math.sin(t * 4 + k * .8) * 8;
  let p = `M0,${f1(wv(0))}`; for (let k = 1; k <= 6; k++) p += ` L${k * 40},${f1(wv(k))}`; for (let k = 6; k >= 0; k--) p += ` L${k * 40},${f1(150 + wv(k))}`;
  return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-8" y="-20" width="10" height="560" fill="#D8D8E0" stroke="${O}" stroke-width="3"/><circle cx="-3" cy="-24" r="12" fill="#F2C040" stroke="${O}" stroke-width="3"/><path d="${p}Z" fill="#4A8ADA" stroke="${O}" stroke-width="5"/><g transform="translate(120,${f1(75 + wv(3))})" stroke="#fff" stroke-width="5" fill="none"><circle r="34"/><circle r="18"/><path d="M-44,0 H44 M0,-44 V44"/><path d="M-50,10 Q-46,40 -20,52 M50,10 Q46,40 20,52" stroke-dasharray="6 6"/></g></g>`;
}
function unCompound(t, hl = 0) {
  let s = `<rect x="560" y="800" width="480" height="300" fill="#F4EEE4" stroke="${O}" stroke-width="7"/><rect x="545" y="785" width="510" height="26" fill="#E0D6C6" stroke="${O}" stroke-width="5"/>`;
  for (let r = 0; r < 2; r++) for (let q = 0; q < 5; q++) s += `<rect x="${600 + q * 88}" y="${835 + r * 105}" width="52" height="70" fill="${q === 1 && r === 0 ? '#5A7AC8' : '#FFD86A'}" stroke="${O}" stroke-width="5"/><path d="M${626 + q * 88},${835 + r * 105} v70" stroke="${O}" stroke-width="3"/>`;
  s += `<rect x="560" y="1010" width="520" height="170" fill="#BDB2A4" stroke="${O}" stroke-width="6"/>`; for (let k = 0; k < 9; k++) s += `<path d="M${575 + k * 60},1010 v170" stroke="#9A8E80" stroke-width="4"/>`;
  for (let k = 0; k < 16; k++) s += `<circle cx="${570 + k * 33}" cy="1000" r="16" fill="none" stroke="#6A6A72" stroke-width="3"/>`;
  s += `<rect x="690" y="1070" width="270" height="70" rx="10" fill="#3A7AD8" stroke="${O}" stroke-width="6"/><text x="825" y="1123" text-anchor="middle" font-family="M" font-weight="900" font-size="50" fill="#fff" letter-spacing="6">ONU</text>`;
  s += unFlag(1010, 520, t, .95);
  if (hl > 0) s += `<ellipse cx="800" cy="960" rx="${f1(280 * eout(hl))}" ry="${f1(220 * eout(hl))}" fill="none" stroke="#E0202E" stroke-width="10" stroke-dasharray="${f1(1600 * hl)} 1600" transform="rotate(-8 800 960)"/>`;
  return s;
}
function unCar(x, y) { return `<g transform="translate(${x},${y})"><path d="M-150,0 V-60 Q-150,-80 -120,-84 L-80,-150 H80 L120,-84 Q150,-80 150,-60 V0Z" fill="#fff" stroke="${O}" stroke-width="7"/><path d="M-66,-138 H-6 V-90 H-104Z M6,-138 H66 L104,-90 H6Z" fill="#5A8ADA" stroke="${O}" stroke-width="5"/><text x="0" y="-26" text-anchor="middle" font-family="M" font-weight="900" font-size="42" fill="${O}">UN</text><circle cx="-90" cy="0" r="32" fill="#3A3A42" stroke="${O}" stroke-width="6"/><circle cx="-90" cy="0" r="12" fill="#BDBDC6"/><circle cx="90" cy="0" r="32" fill="#3A3A42" stroke="${O}" stroke-width="6"/><circle cx="90" cy="0" r="12" fill="#BDBDC6"/></g>`; }
function schoolGate(x, y, t, close = 1, chain = 1) {
  let s = `<g transform="translate(${x},${y})"><rect x="-20" y="-500" width="480" height="110" fill="#F2ECDE" stroke="${O}" stroke-width="6"/><text x="220" y="-455" text-anchor="middle" font-family="M" font-weight="900" font-size="46" fill="#1E6A4A">ESCUELA</text><text x="220" y="-405" text-anchor="middle" font-family="M" font-weight="900" font-size="46" fill="#1E6A4A">DE NIÑAS</text>`;
  const gw = 220 * close;
  for (const [gx, dir] of [[0, 1], [440, -1]]) { const x0 = dir > 0 ? 0 : 440 - gw; s += `<rect x="${f1(x0)}" y="-390" width="${f1(gw)}" height="400" fill="#2E7A5A" stroke="${O}" stroke-width="6"/>`; for (let k = 1; k < 5; k++) s += `<path d="M${f1(x0 + gw * k / 5)},-380 v380" stroke="#1E5A40" stroke-width="7"/>`; }
  if (chain > 0 && close > .98) { s += `<path d="M30,-200 Q220,${f1(-140 - 30 * (1 - chain))} 410,-200" stroke="#A8A8B4" stroke-width="16" fill="none" stroke-dasharray="26 10"/><g transform="translate(220,${f1(-150 + (1 - eout(chain)) * -200)})"><path d="M-30,-20 V-50 Q0,-86 30,-50 V-20" stroke="#A8A8B4" stroke-width="12" fill="none"/><rect x="-46" y="-24" width="92" height="84" rx="12" fill="#F2C040" stroke="${O}" stroke-width="6"/><circle cx="0" cy="12" r="10" fill="${O}"/><rect x="-4" y="14" width="8" height="24" fill="${O}"/></g>`; }
  return s + `</g>`;
}
function kabulStreet(t, o = {}) { return sky(t) + mountains(Math.sin(t * .3) * 6) + hillHouses + ground() + (o.compound !== false ? unCompound(t, o.hl || 0) : ''); }
function classroom(t, y6 = 1) {
  let s = `<rect width="${W}" height="${H}" fill="url(#wall)"/>`; const r = rng(11); for (let k = 0; k < 40; k++) s += `<rect x="${f1(r() * W)}" y="${f1(r() * 1300)}" width="${f1(30 + r() * 60)}" height="6" fill="#C89060" opacity=".35"/>`;
  s += `<rect x="80" y="420" width="560" height="380" rx="10" fill="#2E5A3E" stroke="#6A3E1E" stroke-width="22"/><text x="360" y="600" text-anchor="middle" font-family="M" font-weight="900" font-size="120" fill="#F2F2E6">6°</text><text x="360" y="690" text-anchor="middle" font-family="M" font-weight="800" font-size="52" fill="#F2F2E6">PRIMARIA</text>`;
  s += `<path d="M760,800 V500 Q760,380 870,380 Q980,380 980,500 V800Z" fill="#FFE7A8" stroke="#6A3E1E" stroke-width="14"/><path d="M870,380 V800 M760,600 H980" stroke="#6A3E1E" stroke-width="10"/>`;
  s += `<rect x="0" y="1300" width="${W}" height="620" fill="#8A5A34"/><rect x="0" y="1290" width="${W}" height="20" fill="#6A3E1E"/>`;
  return s;
}
function desk(x, y) { return `<g transform="translate(${x},${y})"><rect x="-210" y="-30" width="420" height="40" rx="6" fill="#B07A44" stroke="${O}" stroke-width="6"/><rect x="-190" y="10" width="26" height="230" fill="#8A5A30" stroke="${O}" stroke-width="5"/><rect x="164" y="10" width="26" height="230" fill="#8A5A30" stroke="${O}" stroke-width="5"/><rect x="-200" y="10" width="400" height="80" fill="#9A6A38" stroke="${O}" stroke-width="5"/></g>`; }
function nightCity(t, moonX = 860) {
  let s = `<rect width="${W}" height="${H}" fill="url(#night)"/>`; const r = rng(13);
  for (let k = 0; k < 60; k++) s += `<circle cx="${f1(r() * W)}" cy="${f1(r() * 900)}" r="${f1(1.5 + r() * 2)}" fill="#fff" opacity="${f1(.3 + .6 * Math.abs(Math.sin(t * 1.5 + k)))}"/>`;
  s += `<circle cx="${moonX}" cy="560" r="70" fill="url(#moon)"/><circle cx="${moonX}" cy="560" r="150" fill="#FFF0C0" opacity=".1"/>`;
  let x = -20; while (x < W) { const w = 70 + r() * 90, h = 350 + r() * 650; s += `<rect x="${f1(x)}" y="${f1(1400 - h)}" width="${f1(w)}" height="${f1(h)}" fill="${r() < .5 ? '#1A2050' : '#232A62'}" stroke="#0E1230" stroke-width="3"/>`; if (r() < .4) s += `<path d="M${f1(x + w / 2)},${f1(1400 - h)} v-60" stroke="#3A4280" stroke-width="5"/>`; for (let yy = 1400 - h + 24; yy < 1390; yy += 36) for (let xx = x + 10; xx < x + w - 14; xx += 24) if (r() < .35) s += `<rect x="${f1(xx)}" y="${f1(yy)}" width="10" height="14" fill="#F2C860" opacity="${f1(.5 + r() * .5)}"/>`; x += w + 4; }
  s += `<rect x="0" y="1400" width="${W}" height="520" fill="url(#water)"/>`; for (let k = 0; k < 30; k++) s += `<rect x="${f1(r() * W)}" y="${f1(1420 + r() * 400)}" width="${f1(20 + r() * 60)}" height="4" fill="#F2C860" opacity="${f1(.15 + .25 * Math.abs(Math.sin(t * 2 + k)))}"/>`;
  return s;
}
function unOffice(t) {
  let s = nightCity(t, 950) + `<rect width="${W}" height="${H}" fill="#14295A" opacity=".55"/>`;
  s += `<g transform="translate(300,700)" stroke="#fff" stroke-opacity=".75" fill="none"><circle r="170" stroke-width="12"/><circle r="100" stroke-width="10"/><path d="M-210,0 H210 M0,-210 V210" stroke-width="10"/><circle r="230" stroke-width="10" stroke-dasharray="30 26" transform="rotate(${f1(t * 10)})"/></g>`;
  return s;
}
const officeDesk = () => `<rect x="-50" y="1360" width="1180" height="600" fill="url(#wood)" stroke="${O}" stroke-width="7"/><rect x="-50" y="1340" width="1180" height="40" fill="#8A5A34" stroke="${O}" stroke-width="6"/><rect x="420" y="1270" width="240" height="80" rx="8" fill="#fff" stroke="${O}" stroke-width="6"/><text x="540" y="1325" text-anchor="middle" font-family="M" font-weight="900" font-size="44" fill="#2A5AC8">ONU</text>`;
function meeting(t) {
  let s = `<rect width="${W}" height="${H}" fill="#5A3A3A"/>`; for (let x = 0; x < W; x += 120) s += `<rect x="${x}" y="0" width="114" height="1300" fill="#6A4440" stroke="#4A2A28" stroke-width="5"/>`;
  s += `<path d="M540,0 V260" stroke="#2A1A1A" stroke-width="4"/><path d="M470,260 H610 L580,300 H500Z" fill="#F2C860" stroke="${O}" stroke-width="5"/><ellipse cx="540" cy="330" rx="200" ry="60" fill="#FFE7A0" opacity=".25"/>`;
  s += `<rect x="0" y="1300" width="${W}" height="620" fill="#4A2E2A"/>`;
  return s;
}
const table = () => `<rect x="-40" y="1240" width="1160" height="130" fill="#F6F2EA" stroke="${O}" stroke-width="7"/><rect x="-40" y="1370" width="1160" height="40" fill="#D8D2C4" stroke="${O}" stroke-width="6"/>${[150, 540, 930].map(x => `<rect x="${x - 70}" y="1270" width="140" height="70" fill="#fff" stroke="${O}" stroke-width="4"/>`).join('')}`;
function chair(x, y) { return `<g transform="translate(${x},${y})"><rect x="-110" y="-420" width="220" height="380" rx="40" fill="#8A2A3A" stroke="${O}" stroke-width="7"/><rect x="-90" y="-400" width="180" height="340" rx="30" fill="#A8384A"/></g>`; }
function council(t, n = 15) {
  let s = `<rect width="${W}" height="${H}" fill="url(#council)"/>`;
  s += `<path d="M140,1460 A400,400 0 0 1 940,1460" stroke="#6A5A8A" stroke-width="80" fill="none"/><path d="M140,1460 A400,400 0 0 1 940,1460" stroke="#8A7AAE" stroke-width="56" fill="none"/>`;
  for (let k = 0; k < n; k++) { const a = Math.PI * (1 - k / (n - 1)); const x = 540 + Math.cos(a) * 400, y = 1460 - Math.sin(a) * 400; s += `<circle cx="${f1(x)}" cy="${f1(y)}" r="30" fill="${k === 2 ? '#E0303A' : '#3A3A5A'}" stroke="${O}" stroke-width="5"/>`; }
  s += `<g transform="translate(240,1110)"><rect x="-70" y="-30" width="140" height="60" fill="#fff" stroke="${O}" stroke-width="5"/><rect x="-70" y="-10" width="140" height="20" fill="#2A4AC8"/><rect x="-70" y="10" width="140" height="20" fill="#D0202A" stroke="${O}" stroke-width="0"/><text x="0" y="-48" text-anchor="middle" font-family="M" font-weight="900" font-size="40" fill="#fff">RUSIA</text></g>`;
  return s;
}
function hq(t) {
  let s = sky(t) + mountains(0);
  s += `<rect x="440" y="300" width="300" height="1100" fill="url(#glass)" stroke="${O}" stroke-width="7"/>`; for (let y = 330; y < 1400; y += 40) s += `<path d="M440,${y} H740" stroke="#2A6A8E" stroke-width="5"/>`;
  s += `<path d="M120,1400 Q300,1180 520,1400Z" fill="#E8E2D6" stroke="${O}" stroke-width="7"/><rect x="0" y="1390" width="${W}" height="530" fill="#A8A0A8"/>`;
  const cols = ['#E0303A', '#2A6AD8', '#2AA04A', '#F2C040', '#fff', '#8A3AC8'];
  for (let k = 0; k < 22; k++) { const x = 20 + k * 48; s += `<rect x="${x}" y="1300" width="5" height="110" fill="#666"/><rect x="${x + 5}" y="${f1(1300 + Math.sin(t * 4 + k) * 4)}" width="34" height="22" fill="${cols[k % 6]}" stroke="${O}" stroke-width="2"/>`; }
  return s;
}
function court(t) {
  let s = `<rect width="${W}" height="${H}" fill="#6A4022"/>`; for (let x = 0; x < W; x += 90) s += `<rect x="${x}" y="0" width="84" height="1500" fill="#7A4C2A"/>`;
  for (const x of [200, 540, 880]) s += `<path d="M${x - 70},700 V420 Q${x - 70},330 ${x},330 Q${x + 70},330 ${x + 70},420 V700Z" fill="#FFE2A0" stroke="#3A2010" stroke-width="10"/><path d="M${x},330 V700" stroke="#3A2010" stroke-width="6"/>`;
  s += `<rect x="0" y="1150" width="${W}" height="770" fill="#5A341A"/><rect x="0" y="1130" width="${W}" height="40" fill="#8A5A30"/>`;
  s += `<g transform="translate(540,1500)" stroke="#E8B530" stroke-width="8" fill="none"><circle r="90"/><path d="M0,-60 V60 M-50,-30 H50 M-50,-30 L-70,20 H-30Z M50,-30 L30,20 H70Z"/></g>`;
  return s;
}
function gavel(x, y, ang) { return `<g transform="translate(${x},${y}) rotate(${f1(ang)})"><rect x="-10" y="0" width="20" height="200" rx="8" fill="#8A5A30" stroke="${O}" stroke-width="5"/><rect x="-70" y="-50" width="140" height="64" rx="14" fill="#A0683A" stroke="${O}" stroke-width="6"/></g>`; }
function warrant(x, y, p, t, circ = 0) {
  if (p <= 0) return '';
  return `<g transform="translate(${x},${y}) rotate(-3) scale(${p.toFixed(3)})" filter="url(#sh)"><rect x="-200" y="-240" width="400" height="480" rx="14" fill="#fff" stroke="${O}" stroke-width="7"/><text x="0" y="-180" text-anchor="middle" font-family="M" font-weight="900" font-size="34" fill="${O}">ORDEN DE ARRESTO</text>
  <rect x="-110" y="-150" width="220" height="230" fill="#EDEDF2" stroke="${O}" stroke-width="5"/><circle cx="0" cy="-60" r="50" fill="#3A3A42"/><path d="M-80,80 Q0,-20 80,80Z" fill="#3A3A42"/><text x="0" y="-38" text-anchor="middle" font-family="M" font-weight="900" font-size="60" fill="#fff">?</text>
  <text x="0" y="140" text-anchor="middle" font-family="M" font-weight="900" font-size="32" fill="#D0202E">LÍDER TALIBÁN</text>${[0, 1].map(k => `<rect x="-150" y="${170 + k * 24}" width="300" height="10" fill="#C8C8D0"/>`).join('')}
  ${circ > 0 ? `<ellipse cx="0" cy="130" rx="140" ry="44" fill="none" stroke="#E0202E" stroke-width="8" stroke-dasharray="${f1(620 * circ)} 700"/>` : ''}</g>`;
}
function aidBoxes(p) { let s = ''; const pos = [[-180, 0], [-60, 0], [60, 0], [180, 0], [-120, -110], [0, -110], [120, -110], [-60, -220], [60, -220]]; pos.forEach(([x, y], k) => { const q = back(clamp(p * 9 - k)); if (q <= 0) return; s += `<g transform="translate(${x},${y}) scale(${q.toFixed(3)})"><rect x="-56" y="-50" width="112" height="100" fill="#3A7AD8" stroke="${O}" stroke-width="6"/><rect x="-36" y="-14" width="72" height="28" fill="#fff"/><text x="0" y="8" text-anchor="middle" font-family="M" font-weight="900" font-size="20" fill="#3A7AD8">ONU</text></g>`; }); return s; }
function truck(x, y) { return `<g transform="translate(${x},${y})"><rect x="-260" y="-230" width="340" height="200" fill="#F6F6F6" stroke="${O}" stroke-width="7"/><text x="-90" y="-110" text-anchor="middle" font-family="M" font-weight="900" font-size="60" fill="#3A7AD8">UN</text><path d="M80,-170 H170 L230,-100 V-30 H80Z" fill="#fff" stroke="${O}" stroke-width="7"/><path d="M100,-155 H160 L200,-105 H100Z" fill="#5A8ADA" stroke="${O}" stroke-width="5"/>${[-180, 0, 160].map(cx => `<circle cx="${cx}" cy="-20" r="38" fill="#3A3A42" stroke="${O}" stroke-width="6"/><circle cx="${cx}" cy="-20" r="14" fill="#BDBDC6"/>`).join('')}</g>`; }
function bubble(x, y, text, p, cross = 0) { if (p <= 0) return ''; const w = tw(text, 54) + 70; return `<g transform="translate(${x},${y}) scale(${p.toFixed(3)})" filter="url(#sh)"><rect x="${f1(-w / 2)}" y="-55" width="${f1(w)}" height="110" rx="40" fill="#fff" stroke="${O}" stroke-width="7"/><path d="M-50,50 L-90,110 L-10,52" fill="#fff" stroke="${O}" stroke-width="7" stroke-linejoin="round"/><rect x="-60" y="44" width="70" height="14" fill="#fff"/><text x="0" y="19" text-anchor="middle" font-family="M" font-weight="900" font-size="54" fill="${O}">${text}</text>${xMark(0, 0, 60, cross)}</g>`; }
function homeRoom(t) {
  let s = `<rect width="${W}" height="${H}" fill="#3A2E4A"/>`;
  s += `<rect x="560" y="420" width="380" height="460" rx="10" fill="url(#sunset)" stroke="#2A1E30" stroke-width="22"/><path d="M750,420 V880 M560,650 H940" stroke="#2A1E30" stroke-width="14"/>`;
  s += `<polygon points="560,880 940,880 1080,1500 380,1500" fill="#F8C078" opacity=".12"/>`;
  s += `<rect x="0" y="1380" width="${W}" height="540" fill="#2A2034"/><rect x="60" y="1300" width="400" height="90" rx="20" fill="#8A3A4A" stroke="${O}" stroke-width="6"/>`;
  return s;
}

// ---------- tomas ----------
const S = [];
const add = (t0, draw) => S.push({ t0, draw });
const zoom = (lt, a, b, d) => lerp(a, b, eio(lt / d));
const cam = (z, x = 0, y = 0, inner = '') => `<g transform="translate(${540 + x},${960 + y}) scale(${z.toFixed(4)}) translate(-540,-960)">${inner}</g>`;
const vig = () => `<rect width="${W}" height="${H}" fill="url(#vig)"/>`;

// 0 gancho
add(0, (t, lt) => cam(zoom(lt, 1.0, 1.08, 4.5), 0, 0, kabulStreet(t, { hl: seg(t, wt(0, 'kabul') - .1, wt(0, 'kabul') + .5) }) + schoolGate(-20, 1440, t) + unCar(900, 1330) + at(420, 1780, 1.0, girl(t, { cry: true }))) + label('¿Y LA ONU?', 540, 390, pop(t, .15)));
// 1 aula
add(ls(1) - .08, (t, lt) => { const d = pop(t, wt(1, 'termina') + .1); return cam(zoom(lt, 1.08, 1.0, 3), 0, 0, classroom(t) + at(540, 1700, 1.0, girl(t, { look: .4, mouth: 0 })) + at(540, 1420, 1.35, desk(0, 0)) + (d > 0 ? `<g transform="translate(820,1180) rotate(-8) scale(${d.toFixed(3)})" filter="url(#sh)"><rect x="-130" y="-80" width="260" height="160" rx="10" fill="#FFF8E0" stroke="${O}" stroke-width="6"/><text x="0" y="-20" text-anchor="middle" font-family="M" font-weight="900" font-size="36" fill="${O}">DIPLOMA</text><circle cx="0" cy="35" r="26" fill="#F2C040" stroke="${O}" stroke-width="5"/></g>` : '')) + label('12 AÑOS', 540, 330, pop(t, wt(1, '12') - .05)); });
add(wt(1, 'se') - .08, (t, lt) => { const c = eout(seg(lt, 0, .45)), ch = seg(lt, .4, .8); return cam(zoom(lt, 1.15, 1.0, 2.5), shake(t, wt(1, 'siempre')), 0, `<rect width="${W}" height="${H}" fill="#D9A672"/>` + at(320, 1500, 1.0, schoolGate(0, 0, t, c, ch)) ) + stamp('PARA SIEMPRE', 540, 1350, wt(1, 'siempre'), t); });
// 2 único país
add(ls(2) - .08, (t, lt) => { let s = `<rect width="${W}" height="${H}" fill="#2A1E3A"/>`; for (let r = 0; r < 26; r++) for (let q = 0; q < 14; q++) { const x = 40 + q * 74, y = 120 + r * 70; const isX = r === 15 && q === 9; const d = r * .02 + q * .01; const p = back(seg(lt, d, d + .25)); if (p <= 0) continue; s += isX ? '' : `<g transform="translate(${x},${y}) scale(${p.toFixed(3)})"><rect x="-26" y="-26" width="52" height="52" rx="10" fill="#2E8A5A"/><path d="M-12,0 L-3,10 L14,-10" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/></g>`; }
  const px = 40 + 9 * 74, py = 120 + 15 * 70, pp = pop(t, wt(2, 'prohíbe') - .1);
  s += `<g transform="translate(${px},${py}) scale(${(1 + pp * .8).toFixed(3)})"><circle r="34" fill="#E0202E" stroke="#fff" stroke-width="6"/><path d="M-13,-13 L13,13 M13,-13 L-13,13" stroke="#fff" stroke-width="8" stroke-linecap="round"/></g><circle cx="${px}" cy="${py}" r="${f1(70 + Math.sin(t * 6) * 8)}" fill="none" stroke="#FFD93B" stroke-width="6" opacity="${f1(pp)}"/>`;
  return cam(zoom(lt, 1.0, 1.12, 3), -60 * eio(lt / 3), -40 * eio(lt / 3), s) + label('EL ÚNICO PAÍS\nDEL MUNDO', 540, 330, pop(t, ls(2) + .05), { red: true }); });
// 3 tarjetas
add(ls(3) - .08, (t, lt) => cam(zoom(lt, 1.0, 1.05, 4), 0, 0, sky(t) + mountains(0) + ground(1250)) + card(ICON.cap, 'UNIVERSIDAD', 540, 900, pop(t, wt(3, 'universidad') - .15), seg(t, wt(3, 'universidad') + .3, wt(3, 'universidad') + .6), -4) + card(ICON.tree, 'PARQUES', 540, 1100, pop(t, wt(3, 'parques') - .15), seg(t, wt(3, 'parques') + .25, wt(3, 'parques') + .55), 3) + card(ICON.dumbbell, 'GIMNASIOS', 540, 1300, pop(t, wt(3, 'gimnasios') - .15), seg(t, wt(3, 'gimnasios') + .3, wt(3, 'gimnasios') + .6), -2));
// 4 voz prohibida
add(ls(4) - .08, (t, lt) => { const fade = seg(t, wt(4, 'calle'), wt(4, 'calle') + .5); return cam(zoom(lt, 1.0, 1.08, 3.5), 0, 0, kabulStreet(t) + `<g opacity="${f1(1 - fade * .6)}">` + at(440, 1780, 1.0, girl(t, { wave: t < wt(4, 'calle'), mouth: t < wt(4, 'calle') ? Math.abs(Math.sin(t * 12)) * .7 : 0 })) + `</g>` + bubble(760, 1000, '¡HOLA!', pop(t, ls(4) + .2), seg(t, wt(4, 'prohibieron'), wt(4, 'prohibieron') + .4))) + label('2024\nSU VOZ, PROHIBIDA', 540, 360, pop(t, ls(4) + .05), { red: true, size: 54 }) + stamp('EN LA CALLE', 540, 1420, wt(4, 'calle'), t, { size: 52 }); });
// 5 multitud
add(ls(5) - .08, (t, lt) => { let s = `<rect width="${W}" height="${H}" fill="#3A2A44"/>`; const n = Math.floor(clamp(lt / 1.6) * 150); let k = 0;
  for (let r = 0; r < 15; r++) for (let q = 0; q < 10; q++, k++) { if (k > n) break; s += at(54 + q * 108 + (r % 2) * 20, 330 + r * 112, .14, girl(t, { seed: k, bag: false, hijab: '#F6F2EA', dress: ['#26243E', '#3A2A5A', '#2A4A5A'][k % 3] })); }
  const cnt = Math.floor(lerp(0, 2000000, eout(seg(lt, 0, 2.2)))).toLocaleString('es-MX');
  return cam(zoom(lt, 1.12, 1.0, 3), 0, 0, s) + label(cnt, 540, 420, pop(t, ls(5)), { size: 80 }) + label('NIÑAS Y MUJERES · SIN ESCUELA', 540, 540, pop(t, wt(5, 'sin')), { size: 36, red: true, rot: 2 }); });
// 6 ¿y la ONU qué hace?
add(ls(6) - .08, (t, lt) => { let s = unOffice(t) + at(540, 1560, .9, unman(t, { seated: true, mouth: Math.abs(Math.sin(t * 9)) * .5 })) + officeDesk(); const lt2 = t - wt(6, 'escribe');
  if (lt2 > 0) for (let k = 0; k < 5; k++) { const q = clamp((lt2 - k * .25) / 1.2); if (q <= 0 || q >= 1) continue; s += `<g transform="translate(${f1(640 + q * 420)},${f1(1150 - q * 700 - Math.sin(q * 6) * 40)}) rotate(${f1(q * 200 - 20)})"><rect x="-50" y="-34" width="100" height="68" fill="#fff" stroke="${O}" stroke-width="5"/><path d="M-50,-34 L0,6 L50,-34" stroke="${O}" stroke-width="5" fill="none"/></g>`; }
  return cam(zoom(lt, 1.0, 1.06, 4), 0, 0, s) + label('¿Y LA ONU QUÉ HACE?', 540, 330, pop(t, ls(6) + .05)) + stamp('CONDENA', 800, 1050, wt(6, 'condena'), t) + bubble(760, 820, 'POR FAVOR...', pop(t, wt(6, 'pide'))); });
// 7 lo feo
add(ls(7) - .08, (t, lt) => cam(zoom(lt, 1.15, 1.0, 1.6), 0, 0, nightCity(t)) + label('AQUÍ VIENE LO FEO', 540, 760, pop(t, ls(7)), { red: true }));
// 8 Catar
add(ls(8) - .08, (t, lt) => cam(zoom(lt, 1.0, 1.1, 4.5), 0, 0, nightCity(t, 820)) + label('2024 · CATAR', 540, 330, pop(t, ls(8) + .05)) + label('1ª GRAN REUNIÓN\nONU + TALIBANES', 540, 1250, pop(t, wt(8, 'primera')), { size: 50, rot: 3 }));
// 9-10 mesa
add(ls(9) - .08, (t, lt) => { const xp = seg(t, wt(10, 'dijo'), wt(10, 'dijo') + .4);
  const s = meeting(t) + at(150, 1330, .62, taliban(t, { seated: true, seed: 1 })) + at(370, 1330, .62, taliban(t, { seated: true, seed: 5 })) + chair(620, 1300) + at(880, 1330, .62, unman(t, { seated: true, nod: t > wt(10, 'dijo') && t < wt(10, 'sí') + .5 })) + table() + xMark(620, 1080, 90, xp, 22);
  return cam(zoom(lt, 1.0, 1.08, 6), 0, 0, s) + label('CONDICIÓN:\nNADA DE MUJERES', 540, 400, pop(t, wt(9, 'condición')), { red: true, sub: '#FFD93B', size: 54 }) + stamp('ACEPTÓ', 760, 860, wt(10, 'sí'), t); });
// 11 no tiene ejército
add(ls(11) - .08, (t, lt) => cam(zoom(lt, 1.0, 1.05, 4), 0, 0, unOffice(t) + at(420, 1820, 1.0, unman(t, { arm: 'point' }))) + label('LA ONU NO TIENE', 540, 330, pop(t, wt(11, 'porque'))) + card(ICON.tank, 'EJÉRCITO', 760, 1000, pop(t, wt(11, 'ejército') - .1), seg(t, wt(11, 'ejército') + .2, wt(11, 'ejército') + .5), -6) + card(ICON.badge, 'POLICÍA', 780, 1200, pop(t, wt(11, 'policía') - .1), seg(t, wt(11, 'policía') + .2, wt(11, 'policía') + .5), 4));
// 12 193 países
add(ls(12) - .08, (t, lt) => { const n = Math.round(lerp(1, 193, eout(seg(t, wt(12, '193') - .3, wt(12, 'países') + .4)))); return cam(zoom(lt, 1.12, 1.0, 4), 0, 0, hq(t)) + label(`${n} PAÍSES`, 540, 330, pop(t, wt(12, '193') - .3), { size: 70 }) + label('DE ACUERDO EN TODO', 600, 1250, pop(t, wt(12, 'acuerdo') - .1), { size: 44, rot: 4 }); });
// 13 Rusia veto
add(ls(13) - .08, (t, lt) => { const rec = t > wt(13, 'reconoció') - .1; return cam(zoom(lt, 1.0, 1.08, 4.5), shake(t, wt(13, 'vetar')), 0, council(t)) + label('CONSEJO DE SEGURIDAD', 540, 330, pop(t, ls(13) + .05), { size: 48 }) + stamp('VETO', 560, 1250, wt(13, 'vetar'), t, { size: 90 }) + (rec ? label('RUSIA RECONOCE\nA LOS TALIBANES · 2025', 540, 900, pop(t, wt(13, 'reconoció') - .1), { red: true, size: 44, rot: 3 }) : ''); });
// 14 ayuda
add(ls(14) - .08, (t, lt) => cam(zoom(lt, 1.0, 1.06, 3), 0, 0, kabulStreet(t, { compound: false }) + at(540, 1560, 1.9, aidBoxes(seg(lt, .1, 1.4)))) + label('LO ÚNICO QUE TIENE', 540, 330, pop(t, ls(14) + .05)) + label('$ AYUDA', 540, 1660, pop(t, wt(14, 'dinero')), { size: 64, rot: -2 }));
// 15 comida y doctor
add(ls(15) - .08, (t, lt) => { let s = kabulStreet(t, { compound: false }) + `<rect x="600" y="1060" width="420" height="250" fill="#F6F6F6" stroke="${O}" stroke-width="7"/><path d="M580,1070 L810,940 L1040,1070Z" fill="#3A7AD8" stroke="${O}" stroke-width="7"/><text x="810" y="1220" text-anchor="middle" font-family="M" font-weight="900" font-size="56" fill="#3A7AD8">UN</text>`;
  for (let k = 0; k < 6; k++) s += at(110 + k * 172, 1720, .42, girl(t, { seed: k * 3, bag: false, dress: ['#26243E', '#3A2A5A', '#2A5A4A', '#5A2A4A'][k % 4] }));
  return cam(zoom(lt, 1.0, 1.06, 3.5), 0, 0, s) + card(ICON.food, 'COMIDA', 300, 1000, pop(t, wt(15, 'comida') - .1), 0, -5) + card(ICON.doc, 'DOCTOR', 780, 860, pop(t, wt(15, 'doctor') - .1), 0, 4); });
// 16 si la ONU se va
add(ls(16) - .08, (t, lt) => { const go = eio(seg(t, wt(16, 'va'), wt(16, 'nada') + .4)); let s = kabulStreet(t, { compound: false }) + truck(lerp(700, 1600, go), 1420);
  for (let k = 0; k < 4; k++) s += at(150 + k * 150, 1760, .45, girl(t, { seed: k * 2, bag: false, cry: t > wt(16, 'son') }));
  const z = lerp(1.0, 1.35, eio(seg(t, wt(16, 'son') - .3, wt(16, 'son') + .3)));
  return cam(z, lerp(0, 230, eio(seg(t, wt(16, 'son') - .3, wt(16, 'son') + .3))), lerp(0, -350, eio(seg(t, wt(16, 'son') - .3, wt(16, 'son') + .3))), s) + label('SI LA ONU SE VA...', 540, 330, pop(t, ls(16) + .05), { red: true }); });
add(wt(16, 'y', 0) - .08, (t, lt) => cam(zoom(lt, 1.15, 1.25, 2), 0, 0, kabulStreet(t, { compound: false }) + at(540, 2200, 1.4, taliban(t, {}))) + label('Y LO SABEN', 540, 330, pop(t, wt(16, 'saben') - .1), { red: true }));
// 17 trabajadoras
add(ls(17) - .08, (t, lt) => { let s = kabulStreet(t) + at(300, 1800, .95, girl(t, { dress: '#2A5AC8', bag: false, look: .6 })) + at(690, 1800, .95, taliban(t, { block: true }));
  return cam(zoom(lt, 1.0, 1.06, 5), 0, 0, s) + label('2025\nTRABAJADORAS DE LA ONU', 540, 360, pop(t, ls(17) + .05), { size: 46 }) + stamp('NO PUEDEN ENTRAR', 540, 1500, wt(17, 'entrar'), t, { size: 50 }) + label('...Y LA ONU SE QUEDÓ', 540, 1780, pop(t, wt(17, 'quedó') - .3), { red: true, size: 50 }); });
// 18 tribunal
add(ls(18) - .08, (t, lt) => { const g = t > wt(18, 'pidió') ? lerp(-60, 15, eout(seg(t, wt(18, 'pidió'), wt(18, 'pidió') + .15))) : -60; return cam(zoom(lt, 1.0, 1.05, 6), shake(t, wt(18, 'pidió') + .15, 12), 0, court(t) + gavel(860, 1080, g)) + label('TRIBUNAL INTERNACIONAL', 540, 330, pop(t, wt(18, 'tribunal') - .1), { size: 48 }) + warrant(540, 980, pop(t, wt(18, 'arrestar') - .1), t, seg(t, wt(18, 'líder'), wt(18, 'talibán') + .3)) + (t > wt(18, 'primera') - .1 ? label('1ª VEZ EN LA HISTORIA', 540, 1450, pop(t, wt(18, 'primera') - .1), { red: true, size: 50 }) : ''); });
// 19 nadie
add(ls(19) - .08, (t, lt) => cam(zoom(lt, 1.0, 1.08, 4), Math.sin(t * 1.4) * 10, 0, court(t)) + warrant(540, 980, 1, t) + label('¿QUIÉN LO ARRESTA?', 540, 330, pop(t, ls(19) + .05)) + stamp('NADIE', 540, 1000, wt(19, 'nadie'), t, { size: 110 }) + (t > wt(19, 'casi') - .1 ? label('CASI NUNCA SALE\nDE AFGANISTÁN', 540, 1480, pop(t, wt(19, 'casi') - .1), { size: 46, rot: 3 }) : ''));
// 20 solo puede pedir
add(ls(20) - .08, (t, lt) => cam(zoom(lt, 1.0, 1.06, 3.5), 0, 0, unOffice(t) + at(540, 1840, 1.0, unman(t, { arm: t > wt(20, 'es', 1) - .1 ? 'shrug' : 'down' }))) + label('SOLO PUEDE PEDIR', 540, 330, pop(t, wt(20, 'pedir') - .2), { red: true }));
// 21 niña en casa
add(ls(21) - .08, (t, lt) => cam(zoom(lt, 1.12, 1.0, 4), 0, 0, homeRoom(t) + at(330, 1560, .62, girl(t, { cry: true, bag: false, look: .8 }))) + label('12 AÑOS', 540, 330, pop(t, wt(21, '12') - .1)) + label('EN SU CASA', 540, 460, pop(t, wt(21, 'casa') - .1), { red: true, size: 52, rot: 2 }));
// 22 envíaselo
add(ls(22) - .08, (t, lt) => { const p = pop(t, ls(22) + .2); return cam(zoom(lt, 1.0, 1.05, 3), 0, 0, kabulStreet(t) + at(400, 1790, 1.0, girl(t, { wave: true }))) + (p > 0 ? `<g transform="translate(780,1200) scale(${(p * (1 + Math.sin(t * 6) * .04)).toFixed(3)})" filter="url(#sh)"><rect x="-180" y="-70" width="360" height="140" rx="70" fill="#FFD93B" stroke="${O}" stroke-width="8"/><text x="0" y="20" text-anchor="middle" font-family="M" font-weight="900" font-size="52" fill="${O}">ENVÍASELO</text><path d="M120,-110 l50,40 l-50,40 v-22 q-60,-4 -90,40 q10,-70 90,-76Z" fill="#fff" stroke="${O}" stroke-width="6"/></g>` : '') + label('¿LA ONU MANDA\nEN EL MUNDO?', 540, 360, pop(t, wt(22, 'onu') - .1), { size: 56 }); });

// ---------- subtítulos ----------
const chunks = []; { let c = [];
  for (const wd of words) {
    const txt = c.map(x => x.w).join(' ');
    if (c.length && (/[.?!…:]$/.test(c[c.length - 1].w) || (/,$/.test(c[c.length - 1].w) && txt.length > 10) || (txt + ' ' + wd.w).length > 22 || c[0].line !== wd.line)) { chunks.push(c); c = []; }
    c.push(wd);
  }
  if (c.length) chunks.push(c); }
const cap = document.getElementById('cap');
function caption(t) {
  let ch = null; for (const c of chunks) if (t >= c[0].s - .04) ch = c;
  if (!ch || t > ch[ch.length - 1].e + .5) { cap.innerHTML = ''; return; }
  const shown = ch.filter(x => t >= x.s - .04);
  cap.innerHTML = shown.map((x, i) => { const cur = i === shown.length - 1 && t < x.e + .15; const p = back(seg(t, x.s - .04, x.s + .14)); return `<span class="${cur ? 'c' : ''}" style="transform:scale(${(0.5 + 0.5 * p).toFixed(3)}) translateY(${f1((1 - p) * 20)}px)">${x.w}</span>`; }).join('');
}

const root = document.getElementById('root');
window.renderFrame = (t) => {
  let k = 0; for (let i = 0; i < S.length; i++) if (t >= S[i].t0) k = i;
  const sh = S[k], lt = t - sh.t0;
  const tr = k > 0 ? 1 - eout(seg(lt, 0, .22)) : 0;
  const body = sh.draw(t, lt);
  root.innerHTML = (tr > 0.02 ? `<g transform="translate(${f1(540 + tr * 220)},960) scale(${(1 + tr * .12).toFixed(3)}) translate(-540,-960)" filter="url(#blurx)">${body}</g>` : body) + vig();
  caption(t);
};
window.TOTAL = T.total;
window.ready = true;
