// Animación 2D estilo noticia caricatura: Lil Naay. Todo en SVG, cuadro por cuadro.
const W = 1080, H = 1920;
const T = await (await fetch('/timing.json')).json();
const words = T.words, L = T.lines;

const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, p) => a + (b - a) * p;
const eio = (x) => { x = clamp(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const eout = (x) => { x = clamp(x); return 1 - Math.pow(1 - x, 3); };
const back = (x) => { x = clamp(x); const c1 = 1.7, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const seg = (t, a, b) => clamp((t - a) / (b - a));
function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const f1 = (x) => x.toFixed(1);
const norm = (s) => s.toLowerCase().replace(/[¿?¡!.,:«»]/g, '');
function wt(line, pref) {
  const ws = words.filter(x => x.line === line);
  if (!pref) return ws[0].s;
  const f = ws.find(x => norm(x.w).startsWith(pref));
  if (!f) throw new Error('palabra no encontrada ' + line + ' ' + pref);
  return f.s;
}
const blink = (t, s = 0) => { const p = (t + s * 1.37) % 3.3; return p < 0.13 ? Math.sin(p / 0.13 * Math.PI) : 0; };

// ---------- definiciones ----------
const lin = (id, stops, x2 = 0, y2 = 1) => `<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}">${stops.map(([o, c, a = 1]) => `<stop offset="${o}" stop-color="${c}" stop-opacity="${a}"/>`).join('')}</linearGradient>`;
const rad = (id, stops, cx = .5, cy = .5, r = .5) => `<radialGradient id="${id}" cx="${cx}" cy="${cy}" r="${r}">${stops.map(([o, c, a = 1]) => `<stop offset="${o}" stop-color="${c}" stop-opacity="${a}"/>`).join('')}</radialGradient>`;
document.getElementById('defs').innerHTML = [
  rad('vig', [[0, '#000', 0], [.6, '#000', .1], [1, '#000', .75]], .5, .45, .78),
  rad('skin', [[0, '#8E5634'], [.7, '#764328'], [1, '#56301C']], .5, .4, .65),
  rad('skin2', [[0, '#7E4A2C'], [.7, '#683C22'], [1, '#4A2814']], .5, .4, .65),
  lin('jacket', [[0, '#E2403F'], [.6, '#CC2E35'], [1, '#9A1C26']]),
  lin('jacketSide', [[0, '#B0222C'], [1, '#7A121C']]),
  rad('silver', [[0, '#FFFFFF'], [.5, '#C9CED1'], [1, '#7E868A']], .4, .35, .7),
  rad('gold', [[0, '#FFF2A0'], [.5, '#E8B530'], [1, '#9A6A10']], .4, .35, .7),
  lin('barsBG', [[0, '#3A1E0C'], [.45, '#F0AE5C'], [.6, '#F6C27A'], [1, '#4A2810']], 1, 0),
  lin('cityBG', [[0, '#0A0E2E'], [.6, '#1A2A6A'], [1, '#2A1A4A']]),
  lin('sky', [[0, '#5FB6F0'], [1, '#C8EAFF']]),
  rad('netBG', [[0, '#1E6A3A'], [.6, '#0E3A1E'], [1, '#04140A']], .5, .45, .75),
  rad('redBG', [[0, '#8A1E2A'], [.7, '#4A0A12'], [1, '#1A0306']], .5, .45, .75),
  lin('curtain', [[0, '#5A3A9A'], [1, '#8A6AD0']]),
  lin('wood', [[0, '#8A5A30'], [1, '#5A3418']]),
  lin('goldWood', [[0, '#C49A50'], [1, '#6A4818']]),
  lin('spot', [[0, '#fff', .55], [1, '#fff', 0]]),
  lin('phoneScr', [[0, '#E8E8EC'], [1, '#C8C8D0']]),
  lin('bill', [[0, '#BFE8C0'], [1, '#7CC48A']], 1, 1),
  `<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#000" flood-opacity=".5"/></filter>`,
  `<filter id="blur"><feGaussianBlur stdDeviation="18"/></filter>`,
  `<filter id="glowG" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>`,
].join('');

// ---------- personajes ----------
function braid(d, w = 24, tip = null) {
  let s = `<path d="${d}" stroke="#141010" stroke-width="${w}" stroke-linecap="round" fill="none"/><path d="${d}" stroke="#4A4442" stroke-width="${w * .62}" stroke-dasharray="4 7" stroke-linecap="butt" fill="none"/>`;
  if (tip) s += `<path d="${d}" stroke="${tip}" stroke-width="${w * .55}" stroke-dasharray="0 260 30 900" fill="none" opacity=".9"/>`;
  return s;
}
const braidsBack = (() => {
  let s = ''; for (const sd of [-1, 1]) for (let k = 0; k < 8; k++) {
    const x0 = sd * (60 + k * 9), y0 = -190 + k * 18, x1 = sd * (150 + k * 12), y1 = 340 + (k % 3) * 25;
    s += braid(`M${x0},${y0} C${sd * (150 + k * 6)},${y0 + 30} ${sd * (150 + k * 10)},${lerp(y0, y1, .5)} ${x1},${y1}`, 24, k % 4 === 1 ? '#C9A040' : null);
  }
  return s;
})();
const braidsFront = (() => {
  let s = ''; for (const sd of [-1, 1]) for (let k = 0; k < 4; k++) {
    const x0 = sd * (80 + k * 12), y0 = -150 + k * 22, x1 = sd * (118 + k * 14), y1 = 300 + k * 18;
    s += braid(`M${x0},${y0} C${sd * (120 + k * 8)},${y0 + 60} ${sd * (128 + k * 10)},${lerp(y0, y1, .55)} ${x1},${y1}`, 22, k === 2 ? '#C9A040' : null);
  }
  return s;
})();
function face(o, skin = 'url(#skin)') {
  const bl = o.blink || 0, m = o.mouth || 0;
  let s = `<path d="M-115,-40 C-118,-150 -60,-195 0,-195 C60,-195 118,-150 115,-40 C112,40 95,110 60,150 C35,175 15,186 0,186 C-15,186 -35,175 -60,150 C-95,110 -112,40 -115,-40Z" fill="${skin}"/>`;
  s += `<path d="M-60,-120 Q0,-140 60,-120 Q0,-100 -60,-120Z" fill="#A86A44" opacity=".35"/><path d="M-8,-20 L-12,50 Q0,58 12,50 L8,-20Z" fill="#A86A44" opacity=".35"/>`;
  for (const sd of [-1, 1]) {
    const ex = sd * 48, ey = -12;
    s += `<path d="M${ex - 30},${ey - 30} Q${ex},${ey - 44} ${ex + 30},${ey - 30}" stroke="#140A06" stroke-width="11" stroke-linecap="round" fill="none" transform="rotate(${sd * -6} ${ex} ${ey})"/>`;
    const lid = 0.45 + 0.55 * bl;
    s += `<path d="M${ex - 28},${ey} Q${ex},${ey - 14} ${ex + 28},${ey} Q${ex},${ey + 12} ${ex - 28},${ey}Z" fill="#F2E6DC"/>`;
    s += `<circle cx="${ex + sd * 1}" cy="${ey + 1}" r="10.5" fill="#2A1408"/><circle cx="${ex + sd * 1 + 3}" cy="${ey - 2}" r="3" fill="#fff" opacity=".8"/>`;
    s += `<path d="M${ex - 30},${ey - 1} Q${ex},${f1(ey - 16 + 26 * lid)} ${ex + 30},${ey - 1} L${ex + 30},${ey - 16} L${ex - 30},${ey - 16}Z" fill="#6A3A22"/>`;
    s += `<path d="M${ex - 30},${ey - 1} Q${ex},${f1(ey - 16 + 26 * lid)} ${ex + 30},${ey - 1}" stroke="#140A06" stroke-width="5" fill="none"/><path d="M${ex - 22},${ey + 10} Q${ex},${ey + 17} ${ex + 22},${ey + 10}" stroke="#4A2614" stroke-width="3" fill="none" opacity=".6"/>`;
  }
  s += `<path d="M-32,52 Q-42,74 -22,80 Q0,88 22,80 Q42,74 32,52 Q16,62 0,60 Q-16,62 -32,52Z" fill="#5A321E"/><ellipse cx="-17" cy="74" rx="8" ry="5" fill="#2A1408"/><ellipse cx="17" cy="74" rx="8" ry="5" fill="#2A1408"/><ellipse cx="0" cy="58" rx="12" ry="8" fill="#A26840" opacity=".6"/>`;
  s += `<path d="M-36,106 Q-36,100 -24,99 Q0,92 24,99 Q36,100 36,106" stroke="#1A0C06" stroke-width="5" fill="none"/>`;
  if (m > .05) s += `<ellipse cx="0" cy="${f1(108 + m * 8)}" rx="${f1(26 + m * 4)}" ry="${f1(4 + m * 12)}" fill="#2A0A06"/>`;
  s += `<path d="M-38,104 Q-20,96 0,98 Q20,96 38,104 Q20,100 0,102 Q-20,100 -38,104Z" fill="#3A1A0E"/><path d="M-32,${f1(110 + m * 14)} Q0,${f1(134 + m * 14)} 32,${f1(110 + m * 14)} Q0,${f1(118 + m * 14)} -32,${f1(110 + m * 14)}Z" fill="#7A4028"/>`;
  return s;
}
function naayHead(o = {}) {
  let s = braidsBack;
  s += `<rect x="-52" y="110" width="104" height="160" fill="#5E3420"/>`;
  s += `<ellipse cx="-114" cy="0" rx="16" ry="30" fill="#6A3A22"/><ellipse cx="114" cy="0" rx="16" ry="30" fill="#6A3A22"/>`;
  s += face(o);
  s += `<path d="M-16,140 Q0,134 16,140 L12,186 Q0,196 -12,186Z" fill="#141010"/><path d="M-30,92 Q0,84 30,92" stroke="#141010" stroke-width="4" fill="none" opacity=".7"/>`;
  s += `<path d="M-128,-30 C-138,-175 -70,-228 0,-228 C70,-228 138,-175 128,-30 C116,-100 70,-140 0,-146 C-70,-140 -116,-100 -128,-30Z" fill="#141010"/>`;
  for (let k = -3; k <= 3; k++) if (k) s += `<path d="M${k * 7},-226 Q${k * 34},-190 ${k * 40},-143" stroke="#555" stroke-width="3" fill="none" opacity=".8"/>`;
  s += `<path d="M0,-228 V-146" stroke="#C9A040" stroke-width="3" opacity=".8"/>`;
  s += braidsFront;
  return s;
}
const sparkles = (() => { const r = rng(4); let s = ''; for (let k = 0; k < 70; k++) { const x = (r() - .5) * 600, y = 280 + r() * 420; s += `<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(1.5 + r() * 3)}" fill="#fff" opacity="${f1(.3 + r() * .5)}"/>`; } return s; })();
function chain(gold, cy = 520) {
  let s = ''; const n = 34;
  for (let k = 0; k <= n; k++) { const a = Math.PI * (k / n); const x = -Math.cos(a) * 80, y = 250 + Math.sin(a) * (cy - 250 - 34); s += `<ellipse cx="${f1(x)}" cy="${f1(y)}" rx="9" ry="6" fill="none" stroke="${gold ? '#E8B530' : '#D9DEE0'}" stroke-width="4" transform="rotate(${f1(-Math.cos(a) * 60)} ${f1(x)} ${f1(y)})"/>`; }
  s += `<circle cx="0" cy="${cy}" r="36" fill="url(#${gold ? 'gold' : 'silver'})" stroke="${gold ? '#7A5208' : '#6E7679'}" stroke-width="4"/><circle cx="0" cy="${cy}" r="20" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="4"/>`;
  return s;
}
function arms(pose, sleeve, skin, tattoo) {
  if (pose === 'cross') {
    let s = `<path d="M-300,560 Q-60,540 220,600 L210,680 Q-60,630 -300,660Z" fill="${sleeve}"/><ellipse cx="225" cy="636" rx="44" ry="40" fill="${skin}"/>`;
    s += `<path d="M300,590 Q60,580 -220,640 L-210,720 Q60,670 300,690Z" fill="${sleeve}" filter="url(#sh)"/><ellipse cx="-225" cy="676" rx="44" ry="40" fill="${skin}"/>`;
    if (tattoo) s += `<path d="M-160,650 q30,-20 60,0 M-120,690 q30,-16 60,0" stroke="#2A1810" stroke-width="4" fill="none"/>`;
    return s;
  }
  if (pose === 'head') {
    let s = '';
    for (const sd of [-1, 1]) s += `<path d="M${sd * 230},320 C${sd * 320},120 ${sd * 260},-120 ${sd * 150},-200 L${sd * 100},-160 C${sd * 190},-90 ${sd * 230},100 ${sd * 160},300Z" fill="${sleeve}"/><ellipse cx="${sd * 95}" cy="-205" rx="60" ry="44" fill="${skin}" transform="rotate(${sd * -20} ${sd * 95} -205)"/>${[0, 1, 2].map(k => `<path d="M${sd * (60 + k * 22)},-240 q${sd * 6},-26 ${sd * 18},-4" stroke="${skin}" stroke-width="20" stroke-linecap="round" fill="none"/>`).join('')}`;
    return s;
  }
  if (pose === 'phone') {
    return `<path d="M300,420 Q260,600 120,560 L110,500 Q220,520 240,420Z" fill="${sleeve}"/><g transform="translate(90,470) rotate(-12)"><rect x="-38" y="-70" width="76" height="140" rx="14" fill="#1E5AE0" stroke="#0A1A50" stroke-width="5"/><rect x="-30" y="-58" width="60" height="112" rx="8" fill="#9AC0FF"/></g><ellipse cx="110" cy="520" rx="40" ry="36" fill="${skin}"/>` + arms('none', sleeve, skin);
  }
  return '';
}
function naay(o = {}) {
  const br = Math.sin((o.t || 0) * 2.2) * 4;
  let s = `<g transform="translate(0,${f1(br * .3)})">`;
  s += `<path d="M-340,900 L-318,380 C-306,300 -230,262 -130,250 L-60,244 L0,300 L60,244 L130,250 C230,262 306,300 318,380 L340,900Z" fill="url(#jacket)"/>`;
  s += `<path d="M-340,900 L-318,380 C-310,330 -280,300 -240,282 L-250,900Z" fill="url(#jacketSide)" opacity=".7"/><path d="M340,900 L318,380 C310,330 280,300 240,282 L250,900Z" fill="url(#jacketSide)" opacity=".7"/>`;
  s += `<path d="M-74,248 Q0,300 74,248 L60,900 L-60,900Z" fill="#141010"/><path d="M-74,248 L-110,420 L-60,900 M74,248 L110,420 L60,900" stroke="#8E1620" stroke-width="10" fill="none"/>`;
  s += sparkles + chain(false);
  s += arms(o.pose || 'cross', 'url(#jacket)', '#6A3A22');
  s += `</g>`;
  if (o.pose === 'head') s = s.replace(arms('head', 'url(#jacket)', '#6A3A22'), '');
  let hs = `<g transform="translate(0,${f1(br * .5)}) rotate(${f1(o.tilt || 0)})">${naayHead(o)}</g>`;
  return o.pose === 'head' ? s + hs + arms('head', 'url(#jacket)', '#6A3A22') : s + hs;
}
function huan(o = {}) {
  let s = `<path d="M-330,900 L-310,370 C-300,300 -220,262 -120,252 L120,252 C220,262 300,300 310,370 L330,900Z" fill="#17171A"/><path d="M-70,252 Q0,300 70,252" stroke="#333" stroke-width="10" fill="none"/>`;
  s += chain(true, 500);
  s += arms('cross', '#5E3420', '#6A3E26', true);
  let h = `<rect x="-50" y="110" width="100" height="160" fill="#5A321E"/>`;
  for (const sd of [-1, 1]) for (let k = 0; k < 6; k++) h += braid(`M${sd * (70 + k * 10)},${-150 + k * 20} Q${sd * (130 + k * 6)},${-60 + k * 20} ${sd * (126 + k * 8)},${120 + k * 22}`, 20, null).replaceAll('#141010', '#D2542C').replaceAll('#4A4442', '#F08A4A');
  h += face(o, 'url(#skin2)');
  h += `<path d="M-14,140 Q0,134 14,140 L10,180 Q0,188 -10,180Z" fill="#141010"/>`;
  h += `<path d="M-140,-70 C-140,-210 140,-210 140,-70 Z" fill="#F2A6CC"/><path d="M-150,-70 Q0,-40 230,-80 Q240,-58 220,-50 Q0,-20 -150,-50Z" fill="#E68AB6"/><path d="M-40,-140 q15,-20 30,0 q15,-20 30,0 q15,-20 30,0" stroke="#fff" stroke-width="7" fill="none"/>`;
  return s + `<g>${h}</g>`;
}
function silhouette(x, y, s, fill = '#14162A', stroke = '#3A3E6A') {
  return `<g transform="translate(${x},${y}) scale(${s})"><circle cx="0" cy="-90" r="52" fill="${fill}" stroke="${stroke}" stroke-width="5"/><path d="M-95,90 C-95,-10 -50,-28 0,-28 C50,-28 95,-10 95,90Z" fill="${fill}" stroke="${stroke}" stroke-width="5"/></g>`;
}
function official(x, y, s) {
  return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-230,600 C-230,260 -150,200 0,200 C150,200 230,260 230,600Z" fill="#141626" stroke="#6A6E9A" stroke-width="6"/><path d="M-50,205 L0,330 L50,205Z" fill="#E8E8F0"/>
  <circle cx="0" cy="40" r="120" fill="#141626" stroke="#6A6E9A" stroke-width="6"/><path d="M-118,20 C-118,-110 118,-110 118,20 C100,-30 60,-50 0,-52 C-60,-50 -100,-30 -118,20Z" fill="#E8E8F0"/></g>`;
}

// ---------- fondos ----------
function sunburst(t, c1, c2, cx = 540, cy = 760) {
  let s = `<rect width="${W}" height="${H}" fill="${c2}"/>`; const n = 24, rot = t * 6;
  for (let k = 0; k < n; k += 2) { const a0 = (k / n) * 360 + rot, a1 = ((k + 1) / n) * 360 + rot; const p = (a) => `${f1(cx + Math.cos(a * Math.PI / 180) * 2400)},${f1(cy + Math.sin(a * Math.PI / 180) * 2400)}`; s += `<polygon points="${cx},${cy} ${p(a0)} ${p(a1)}" fill="${c1}"/>`; }
  s += `<circle cx="${cx}" cy="${cy}" r="430" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="5"/><circle cx="${cx}" cy="${cy}" r="300" fill="#fff" opacity=".08"/>`;
  return s;
}
function bars(t, door = true) {
  let s = `<rect width="${W}" height="${H}" fill="url(#barsBG)"/><rect width="${W}" height="${H}" fill="#000" opacity=".1"/>`;
  for (let k = 0; k < 9; k++) { const x = 30 + k * 128; s += `<rect x="${x}" y="0" width="34" height="${H}" fill="#1A1210"/><rect x="${x + 6}" y="0" width="8" height="${H}" fill="#6A5A50" opacity=".7"/>`; }
  s += `<rect x="0" y="250" width="${W}" height="40" fill="#1A1210"/><rect x="0" y="256" width="${W}" height="8" fill="#6A5A50"/><rect x="0" y="1420" width="${W}" height="40" fill="#1A1210"/>`;
  if (door) s += `<rect x="760" y="700" width="70" height="110" rx="10" fill="#2A2420"/><circle cx="795" cy="740" r="12" fill="#0A0806"/><rect x="789" y="745" width="12" height="30" fill="#0A0806"/>`;
  return s;
}
function bars_front() { let s = ''; for (let k = 0; k < 9; k++) { const x = 30 + k * 128; s += `<rect x="${x}" y="0" width="34" height="${H}" fill="#1A1210"/><rect x="${x + 6}" y="0" width="8" height="${H}" fill="#7A6A5E" opacity=".7"/>`; } return s; }
function city(t) {
  let s = `<rect width="${W}" height="${H}" fill="url(#cityBG)"/>`; const r = rng(9);
  let x = -20; while (x < W) { const w = 110 + r() * 110, h = 500 + r() * 600; s += `<rect x="${f1(x)}" y="${f1(1500 - h)}" width="${f1(w)}" height="${f1(h + 500)}" fill="#141A44"/>`; for (let yy = 1500 - h + 30; yy < 1480; yy += 46) for (let xx = x + 16; xx < x + w - 20; xx += 34) if (r() < .55) s += `<rect x="${f1(xx)}" y="${f1(yy)}" width="16" height="22" fill="${r() < .5 ? '#F2C04A' : '#E8505A'}" opacity="${f1(.5 + r() * .5)}"/>`; x += w + 8; }
  const ph = Math.sin(t * 9);
  s += `<rect width="${W}" height="${H}" fill="#E0202A" opacity="${f1(Math.max(0, ph) * .28)}"/><rect width="${W}" height="${H}" fill="#2050FF" opacity="${f1(Math.max(0, -ph) * .28)}"/>`;
  s += `<rect x="0" y="1480" width="${W}" height="440" fill="#0A0C1E"/><path d="M0,1530 H${W}" stroke="#F2C04A" stroke-width="10" stroke-dasharray="70 60"/>`;
  return s;
}
function republic(t) {
  let s = `<rect width="${W}" height="${H}" fill="url(#sky)"/>`;
  const houses = [['#F2C33A', 0, 300], ['#2FB5A8', 280, 260], ['#E8508A', 520, 300], ['#3A7AE0', 800, 300]];
  for (const [c, x, w] of houses) { s += `<rect x="${x}" y="760" width="${w}" height="900" fill="${c}"/><rect x="${x}" y="740" width="${w}" height="40" fill="#fff" opacity=".85"/>`; for (let r = 0; r < 3; r++) for (let q = 0; q < 2; q++) s += `<rect x="${x + 50 + q * (w - 160)}" y="${860 + r * 230}" width="70" height="140" rx="35" fill="#1A2A3A" opacity=".75"/><rect x="${x + 44 + q * (w - 160)}" y="${1000 + r * 230}" width="82" height="12" fill="#fff" opacity=".8"/>`; }
  s += `<path d="M0,690 C200,640 380,720 560,670 C760,620 900,700 1080,660" stroke="#222" stroke-width="4" fill="none"/>`;
  const wv = (x) => Math.sin(t * 5 + x / 60) * 12;
  s += `<rect x="790" y="420" width="10" height="460" fill="#555"/>`;
  s += `<g transform="translate(800,430)">`; const fw = 230, fh = 150;
  const q = (x0, y0, x1, y1, c) => `<path d="M${x0},${f1(y0 + wv(x0))} L${x1},${f1(y0 + wv(x1))} L${x1},${f1(y1 + wv(x1))} L${x0},${f1(y1 + wv(x0))}Z" fill="${c}"/>`;
  s += q(0, 0, 100, 65, '#0A3A9A') + q(130, 0, fw, 65, '#D0202A') + q(0, 85, 100, fh, '#D0202A') + q(130, 85, fw, fh, '#0A3A9A') + q(100, 0, 130, fh, '#fff') + q(0, 65, fw, 85, '#fff') + `</g>`;
  s += `<path d="M120,1660 C110,1300 150,1000 120,820" stroke="#7A5A30" stroke-width="28" fill="none"/>${[0, 1, 2, 3, 4].map(k => `<path d="M120,820 q${-160 + k * 80},${-60 + Math.abs(k - 2) * 30} ${-260 + k * 130},${60 + Math.abs(k - 2) * 50}" stroke="#2E9A4A" stroke-width="34" stroke-linecap="round" fill="none"/>`).join('')}`;
  s += `<rect x="0" y="1640" width="${W}" height="300" fill="#8A8A8A"/>`;
  return s;
}
function network(t) {
  let s = `<rect width="${W}" height="${H}" fill="url(#netBG)"/>`;
  for (let x = 0; x < W; x += 90) s += `<path d="M${x},0 V${H}" stroke="#2A8A4A" stroke-opacity=".12" stroke-width="2"/>`;
  for (let y = 0; y < H; y += 90) s += `<path d="M0,${y} H${W}" stroke="#2A8A4A" stroke-opacity=".12" stroke-width="2"/>`;
  const r = rng(3); const nodes = []; for (let k = 0; k < 11; k++) nodes.push([120 + r() * 840, 380 + r() * 1100]); nodes[0] = [540, 900];
  for (let k = 1; k < nodes.length; k++) { s += `<path d="M540,900 L${f1(nodes[k][0])},${f1(nodes[k][1])}" stroke="#4AE07A" stroke-opacity=".5" stroke-width="3"/>`; const p = ((t * .8 + k * .13) % 1); s += `<circle cx="${f1(lerp(540, nodes[k][0], p))}" cy="${f1(lerp(900, nodes[k][1], p))}" r="7" fill="#8AFFB0" filter="url(#glowG)"/>`; }
  nodes.forEach(([x, y], k) => { const sc = k ? .8 : 1.5; s += `<g transform="translate(${f1(x)},${f1(y)}) scale(${sc})"><rect x="-28" y="-48" width="56" height="96" rx="10" fill="#0E2A16" stroke="#4AE07A" stroke-width="5"/><rect x="-18" y="-34" width="36" height="58" rx="4" fill="#3AC06A" opacity=".7"/></g>`; });
  return s;
}
function redApp(t) {
  let s = `<rect width="${W}" height="${H}" fill="url(#redBG)"/>`;
  for (let y = 0; y < H; y += 150) for (let x = (y / 150 % 2) * 75; x < W; x += 150) s += `<rect x="${x + 10}" y="${y + 10}" width="120" height="120" rx="16" fill="#fff" opacity=".04"/>`;
  const r = rng(8); for (let k = 0; k < 14; k++) { const x = r() * W, y = ((r() * H - t * 120 * (0.5 + r())) % H + H) % H; s += r() < .5 ? `<path d="M${f1(x)},${f1(y)} l40,24 l-40,24Z" fill="#E8303A" opacity=".8"/>` : `<path d="M${f1(x)},${f1(y)} c-12,-18 -36,-4 -18,16 l18,16 l18,-16 c18,-20 -6,-34 -18,-16Z" fill="#FF5A6A" opacity=".8"/>`; }
  return s;
}
function bigPhone(t) {
  return `<g transform="translate(540,960) rotate(${f1(-8 + Math.sin(t * 2) * 2)})" filter="url(#sh)"><rect x="-200" y="-380" width="400" height="760" rx="56" fill="#1A1A1E"/><rect x="-176" y="-350" width="352" height="700" rx="36" fill="url(#phoneScr)"/>
  <rect x="-160" y="-320" width="320" height="110" rx="18" fill="#D8343A"/><circle cx="-110" cy="-265" r="30" fill="#fff"/><rect x="-60" y="-285" width="180" height="16" rx="8" fill="#fff"/><rect x="-60" y="-255" width="120" height="12" rx="6" fill="#fff" opacity=".7"/>
  <rect x="-140" y="-180" width="280" height="250" rx="16" fill="#1E1E24"/><path d="M-80,-120 H70 L45,-30 H-55Z" fill="#3AF09A"/><circle cx="-40" cy="5" r="13" fill="#3AF09A"/><circle cx="30" cy="5" r="13" fill="#3AF09A"/>
  <rect x="-140" y="100" width="200" height="16" rx="8" fill="#A0A0AA"/><rect x="-140" y="130" width="260" height="14" rx="7" fill="#B8B8C2"/><rect x="-130" y="200" width="260" height="80" rx="40" fill="#2AB04A"/><path d="M-30,240 H30 M10,220 L32,240 L10,260" stroke="#fff" stroke-width="10" stroke-linecap="round" fill="none"/></g>`;
}
function court(t, spot = true) {
  let s = `<rect width="${W}" height="${H}" fill="url(#curtain)"/>`;
  for (let x = 0; x < W; x += 90) s += `<rect x="${x}" y="0" width="45" height="1200" fill="#3A2470" opacity=".35"/>`;
  if (spot) s += `<polygon points="440,0 640,0 900,1500 180,1500" fill="url(#spot)" opacity=".5"/>`;
  return s;
}
const bench = () => { let s = `<rect x="0" y="1180" width="${W}" height="760" fill="url(#wood)"/><rect x="0" y="1160" width="${W}" height="36" fill="#A06A3A"/>`; for (let x = 20; x < W; x += 175) s += `<rect x="${x}" y="1230" width="150" height="500" rx="10" fill="#6A401E" stroke="#4A2810" stroke-width="5"/>`; return s; };
function papers(t) {
  let s = `<rect width="${W}" height="${H}" fill="#D8D2C4"/>`; const r = rng(17);
  for (let y = -60; y < H; y += 190) for (let x = -40; x < W; x += 230) { s += `<g transform="translate(${x},${y}) rotate(${f1((r() - .5) * 6)})"><rect width="215" height="175" fill="#F2EEE4" stroke="#B0A898" stroke-width="2"/><rect x="12" y="12" width="190" height="20" fill="#3A3A3A"/>`; for (let k = 0; k < 5; k++) s += `<rect x="12" y="${44 + k * 24}" width="${f1(90 + r() * 100)}" height="12" fill="${['#8A8A8A', '#C0303A', '#3A6AC0', '#E0A030'][Math.floor(r() * 4)]}" opacity=".7"/>`; s += `</g>`; }
  return s;
}
function money(t, c1 = '#2A9A4A', c2 = '#1E7A3A') {
  let s = sunburst(t, c1, c2); const r = rng(31);
  for (let k = 0; k < 16; k++) { const x = r() * W, sp = 200 + r() * 300, y = ((r() * H + t * sp) % (H + 300)) - 150, rot = (r() - .5) * 90 + t * 40 * (r() - .5); s += `<g transform="translate(${f1(x)},${f1(y)}) rotate(${f1(rot)})"><rect x="-80" y="-40" width="160" height="80" rx="6" fill="url(#bill)" stroke="#3A8A4A" stroke-width="4"/><circle r="22" fill="none" stroke="#3A8A4A" stroke-width="4"/><text y="10" text-anchor="middle" font-family="M" font-weight="900" font-size="28" fill="#3A8A4A">$</text></g>`; }
  return s;
}
function goldCourt(t) {
  let s = `<rect width="${W}" height="${H}" fill="url(#goldWood)"/>`;
  for (let x = 40; x < W; x += 250) s += `<rect x="${x}" y="300" width="200" height="900" rx="12" fill="#000" opacity=".12"/>`;
  s += `<g transform="translate(540,600)" stroke="#F2D27A" stroke-width="12" fill="none" opacity=".7"><path d="M0,-150 V200 M-120,200 H120 M-220,-80 H220"/><path d="M-220,-80 L-280,60 H-160Z M220,-80 L160,60 H280Z"/></g>`;
  s += `<rect x="0" y="1150" width="${W}" height="800" fill="#5A3A14"/><rect x="0" y="1130" width="${W}" height="40" fill="#8A6020"/>`;
  return s;
}
function calendarIcon(x, y) { return `<g transform="translate(${x},${y})" filter="url(#sh)"><rect x="-60" y="-55" width="120" height="115" rx="12" fill="#fff"/><rect x="-60" y="-55" width="120" height="34" rx="12" fill="#D8343A"/>${[0, 1, 2].map(r => [0, 1, 2].map(q => `<rect x="${-44 + q * 32}" y="${-10 + r * 22}" width="22" height="14" fill="#555"/>`).join('')).join('')}<rect x="-90" y="68" width="180" height="34" rx="8" fill="#141414"/><text x="0" y="93" text-anchor="middle" font-family="M" font-weight="800" font-size="22" fill="#fff">PRESENTARSE</text></g>`; }
function box(x, y, s) { return `<g transform="translate(${x},${y}) scale(${s})" filter="url(#sh)"><path d="M-160,-60 L0,-130 L160,-60 L0,10Z" fill="#E0B070"/><path d="M-160,-60 L0,10 V200 L-160,130Z" fill="#B8864A"/><path d="M160,-60 L0,10 V200 L160,130Z" fill="#C89658"/><path d="M-60,-104 L100,-34" stroke="#F2E2B0" stroke-width="26"/><text x="80" y="110" text-anchor="middle" font-family="M" font-weight="900" font-size="34" fill="#3AF09A" transform="skewY(-24)">ZAZA</text></g>`; }

// ---------- escenas ----------
// cada toma: [inicio, fondo+personajes(t, lt), título [l1, l2, t2, estilo], tag]
const vig = () => `<rect width="${W}" height="${H}" fill="url(#vig)"/>`;
const char = (fn, x, y, s, o) => `<g transform="translate(${x},${y}) scale(${s})">${fn(o)}</g>`;
const zoom = (lt, a = 1, b = 1.06, d = 4) => lerp(a, b, eio(lt / d));
function frame(z, inner) { return `<g transform="translate(540,960) scale(${z.toFixed(4)}) translate(-540,-960)">${inner}</g>`; }

const S = [];
const add = (t0, draw, title, tag) => S.push({ t0, draw, title, tag });
const tt = (line, w) => wt(line, w);

add(0, (t, lt) => frame(zoom(lt, 1.02, 1.1, 3), sunburst(t, '#F2742A', '#E83A6A') + char(naay, 540, 1050, 1.45, { t, blink: blink(t) })), ['Lil Naay', 'Lo admitió todo', tt(0, 'admitido'), 'w|y']);
add(L[1].s - .1, (t, lt) => frame(zoom(lt, 1.08, 1.0, 2.5), bars(t) + char(naay, 520, 1150, 1.05, { t, blink: blink(t, 1) })), ['¿Y eso le abre', 'la puerta?', tt(1, 'puerta'), 'w|y']);
add(L[3].s - .1, (t, lt) => frame(zoom(lt, 1.0, 1.08, 2), city(t) + char(naay, 540, 1150, 1.15, { t, pose: 'head', blink: blink(t, 2) })), ['Arrestado en la', 'Operación Criptox', tt(3, 'operación'), 'w|y']);
add(tt(3, 'república') - .05, (t, lt) => frame(zoom(lt, 1.0, 1.06, 2), republic(t) + char(naay, 540, 1250, 1.05, { t, blink: blink(t, 3) })), ['República', 'Dominicana', tt(3, 'dominicana'), 'w|y']);
add(L[4].s - .1, (t, lt) => frame(zoom(lt, 1.12, 1.0, 2.5), network(t)), ['Una red llamada', '«Glizzy Zaza»', tt(4, 'glizzy'), 'w|y'], 'SEGÚN LA FISCALÍA');
add(tt(4, 'vendía') - .05, (t, lt) => frame(zoom(lt, 1.0, 1.06, 2), redApp(t) + bigPhone(t)), ['Vendía dr*ga', 'por redes sociales', tt(4, 'por'), 'w|y']);
add(L[5].s - .1, (t, lt) => frame(zoom(lt, 1.0, 1.05, 3), sunburst(t, '#7A3AD0', '#3A1A8A') + silhouette(330, 1180, 2.4, '#0E0E1E', '#6A6AAA') + char(naay, 720, 1250, .95, { t, blink: blink(t, 4) })), ['El jefe de la red', 'era su mánager', tt(5, 'era'), 'w|y'], 'SEGÚN LA FISCALÍA');
add(words.filter(x => x.line === 5 && norm(x.w) === 'el')[1].s - .05, (t, lt) => frame(zoom(lt, 1.0, 1.06, 2), money(t, '#3AB060', '#1E7A3A') + silhouette(320, 1180, 2.4, '#0E1E14', '#6AAA7A') + char(naay, 720, 1250, .95, { t, blink: blink(t, 5) })), ['Y pagaba', 'su carrera', tt(5, 'carrera'), 'w|y']);
add(L[6].s - .1, (t, lt) => {
  let g = sunburst(t, '#F2C02A', '#E08A1A'); const n = Math.floor(clamp((lt - .15) / .05, 0, 16));
  for (let k = 0; k < n; k++) { const r = Math.floor(k / 4), q = k % 4; const c = k === 5 ? '#E8303A' : k === 10 ? '#F2A6CC' : '#141418'; g += silhouette(270 + q * 180, 730 + r * 200, .95, c, '#fff'); }
  return frame(zoom(lt, 1.0, 1.04, 2), g);
}, ['16', 'acusados', tt(6, 'acusados'), 'big|w']);
add(tt(6, 'fiscalía') - .05, (t, lt) => frame(zoom(lt, 1.0, 1.06, 3), bars(t, false) + char(naay, 330, 1250, .85, { t, blink: blink(t, 6) }) + char(huan, 760, 1250, .85, { t, blink: blink(t, 7) })), ['La fiscalía pedía', '18 meses', tt(6, 'dieciocho'), 'w|y'], 'PRISIÓN PREVENTIVA');
add(L[7].s - .1, (t, lt) => frame(zoom(lt, 1.1, 1.0, 2), sunburst(t, '#F04A9A', '#B02A7A') + char(naay, 540, 1100, 1.45, { t, blink: blink(t, 8) })), ['Pero hoy pasó algo', 'que nadie esperaba', tt(7, 'que'), 'w|y']);
add(L[8].s - .1, (t, lt) => frame(zoom(lt, 1.0, 1.06, 2.3), court(t) + char(naay, 540, 860, 1.0, { t, mouth: Math.abs(Math.sin(t * 13)) * .8, blink: blink(t, 9) }) + bench()), ['Habló él mismo', 'en la sala', tt(8, 'en'), 'y|w']);
add(L[9].s - .1, (t, lt) => frame(zoom(lt, 1.0, 1.06, 3), court(t) + char(naay, 540, 1080, 1.4, { t, mouth: Math.abs(Math.sin(t * 11)) * .7, blink: blink(t, 10) })), ['«De acuerdo con', 'la investigación»', tt(9, 'investigación'), 'w|w']);
add(tt(9, 'prestó') - .05, (t, lt) => frame(zoom(lt, 1.0, 1.06, 3), redApp(t) + char(naay, 540, 1200, 1.15, { t, pose: 'phone', blink: blink(t, 11) })), ['Prestó su imagen', 'para promocionar', tt(9, 'para'), 'y|w']);
add(L[10].s - .1, (t, lt) => frame(zoom(lt, 1.0, 1.05, 2.5), papers(t)), ['Según la prensa', 'dominicana', tt(10, 'dominicana'), 'w|y']);
add(tt(10, 'reconoció') - .05, (t, lt) => frame(zoom(lt, 1.0, 1.06, 2.5), network(t) + char(naay, 360, 1300, .9, { t, blink: blink(t, 12) }) + box(760, 1150, lerp(.2, 1, back(seg(lt, .2, .6))))), ['Reconoció que', 'recibió paquetes', tt(10, 'recibió'), 'w|y']);
add(L[11].s - .1, (t, lt) => frame(zoom(lt, 1.1, 1.0, 1.5), sunburst(t, '#2AC0A0', '#1A7A6A') + char(naay, 540, 1100, 1.45, { t, blink: blink(t, 13) })), ['Y aquí viene', 'lo fuerte', tt(11, 'lo'), 'w|y']);
add(L[12].s - .1, (t, lt) => { const p = back(seg(lt, .3, .7)); return frame(zoom(lt, 1.0, 1.06, 2.5), court(t) + char(naay, 330, 920, .9, { t, blink: blink(t, 14) }) + official(790, 820, 1.0) + `<g transform="translate(660,${f1(lerp(1100, 700, p))}) rotate(${f1(lerp(30, 6, p))}) scale(${f1(clamp(p, 0, 1.2))})" filter="url(#sh)"><rect x="-90" y="-120" width="180" height="240" fill="#fff"/><rect x="-70" y="-100" width="100" height="14" fill="#222"/>${[0, 1, 2, 3, 4, 5].map(k => `<rect x="-70" y="${-70 + k * 22}" width="${k % 2 ? 120 : 140}" height="8" fill="#9A9AA8"/>`).join('')}<path d="M-60,90 q15,-20 30,0 q15,-20 30,0" stroke="#2A4AE0" stroke-width="5" fill="none"/></g>` + bench()); }, ['Quiere colaborar', 'con la fiscalía', tt(12, 'con'), 'y|w']);
add(L[13].s - .1, (t, lt) => frame(zoom(lt, 1.08, 1.0, 2.5), sunburst(t, '#F2B02A', '#E0701A') + official(540, 1080, 1.45)), ['¿El resultado?', 'La fiscalía cambió', tt(13, 'la'), 'w|w']);
add(L[14].s - .1, (t, lt) => frame(zoom(lt, 1.0, 1.06, 2), bars(t) + char(naay, 540, 1150, 1.1, { t, pose: 'head', blink: blink(t, 15) })), ['De', '18 meses preso...', tt(14, 'dieciocho'), 'w|w']);
add(tt(14, 'a') - .05, (t, lt) => frame(zoom(lt, 1.0, 1.05, 3), money(t) + char(naay, 540, 1200, 1.1, { t, blink: blink(t, 16) }) + (t > tt(14, 'presentarse') - .1 ? calendarIcon(220, 1080) : '')), ['...a pagar', 'RD$1 millón', tt(14, 'un'), 'w|y']);
add(L[15].s - .1, (t, lt) => frame(zoom(lt, 1.1, 1.0, 1.5), sunburst(t, '#F2742A', '#E83A6A') + char(naay, 540, 1100, 1.45, { t, blink: blink(t, 17) })), ['Solo', 'para él', tt(15, 'para'), 'w|y']);
add(tt(15, 'huan6eis2') - .2, (t, lt) => { let g = bars(t, false); for (let k = 0; k < 6; k++) g += silhouette(120 + k * 170, 880 + (k % 2) * 40, 1.15, '#1A1C30', '#5A5E8A'); return frame(zoom(lt, 1.0, 1.06, 3), g + char(huan, 540, 1180, 1.1, { t, blink: blink(t, 18) })); }, ['Huan6eis2 y los demás', 'siguen pidiendo cárcel', tt(15, 'siguen'), 'sm|y']);
add(L[16].s - .1, (t, lt) => frame(zoom(lt, 1.1, 1.0, 1.5), sunburst(t, '#A04AF0', '#5A2AB0') + char(naay, 540, 1100, 1.45, { t, blink: blink(t, 19) })), ['Ojo:', 'todavía no hay condena', tt(16, 'todavía'), 'w|y']);
add(tt(16, 'y') - .05, (t, lt) => { const sl = seg(lt, .5, .62); return frame(zoom(lt, 1.0, 1.05, 2), goldCourt(t) + official(540, 760, 1.25) + `<rect x="0" y="1240" width="1080" height="700" fill="#4A3010"/><rect x="0" y="1220" width="1080" height="36" fill="#8A6020"/>` + `<g transform="translate(700,900) rotate(${f1(lerp(-40, 10, eout(sl)))} 120 0)"><rect x="-20" y="0" width="40" height="230" fill="#6A3A14"/><rect x="-80" y="-50" width="160" height="80" rx="16" fill="#8A5020"/></g>`); }, ['El juez', 'no ha decidido', tt(16, 'no'), 'w|y']);
add(L[17].s - .1, (t, lt) => frame(zoom(lt, 1.0, 1.06, 3), bars(t) + char(naay, 520, 1150, 1.05, { t, blink: blink(t, 20) })), ['¿Colaborar basta', 'para salir libre?', tt(17, 'para'), 'w|y']);
add(tt(17, 'o') - .05, (t, lt) => frame(zoom(lt, 1.0, 1.08, 2.5), city(t) + char(naay, 540, 1150, 1.15, { t, pose: t > tt(17, 'caro') - .3 ? 'head' : 'cross', blink: blink(t, 21) })), ['¿O en la calle', 'eso se paga caro?', tt(17, 'eso'), 'w|y']);

// ---------- textos ----------
const titleEl = document.getElementById('title'), tagEl = document.getElementById('tag'), wordEl = document.getElementById('word');
function setTitle(sh, t) {
  const [l1, l2, t2, st] = sh.title; const [s1, s2] = st.split('|');
  const pop = (t0) => back(seg(t, t0, t0 + .18));
  const p1 = pop(sh.t0 + .02), p2 = pop(t2 - .02);
  const cls = (s) => s === 'y' ? 'y' : s === 'big' ? 'y big' : s === 'sm' ? 'w sm' : 'w';
  let h = `<span class="l ${cls(s1)}" style="transform:scale(${p1.toFixed(3)})">${l1}</span>`;
  if (t >= t2 - .02) h += `<span class="l ${cls(s2)}" style="transform:scale(${p2.toFixed(3)})${s1 === 'sm' ? ';font-size:.8em' : ''}">${l2}</span>`;
  titleEl.innerHTML = h;
  for (const el of titleEl.querySelectorAll('.l')) { const sc = el.style.transform; el.style.transform = 'none'; const fs = parseFloat(getComputedStyle(el).fontSize); if (el.scrollWidth > 1010) el.style.fontSize = (fs * 1010 / el.scrollWidth) + 'px'; el.style.transform = sc; }
  if (sh.tag) { tagEl.style.display = 'block'; tagEl.textContent = sh.tag; tagEl.style.top = (titleEl.offsetTop + titleEl.offsetHeight + 18) + 'px'; tagEl.style.opacity = clamp((t - sh.t0) / .15); }
  else tagEl.style.display = 'none';
}
function setWord(t) {
  let cur = null; for (const w of words) if (t >= w.s - .03) cur = w;
  if (!cur || t > cur.e + .6) { wordEl.textContent = ''; return; }
  const p = back(seg(t, cur.s - .03, cur.s + .1));
  wordEl.textContent = cur.w.replace(/[.,:;«»]/g, '').replace(/^¿|\?$/g, (m) => m);
  wordEl.style.transform = `scale(${(0.6 + 0.4 * p).toFixed(3)})`;
}

const root = document.getElementById('root');
window.renderFrame = (t) => {
  let k = 0; for (let i = 0; i < S.length; i++) if (t >= S[i].t0) k = i;
  const sh = S[k], lt = t - sh.t0;
  const punch = 1 + .07 * Math.pow(1 - seg(lt, 0, .18), 2);
  root.innerHTML = `<g transform="translate(540,960) scale(${punch.toFixed(4)}) translate(-540,-960)">${sh.draw(t, lt)}</g>` + vig();
  setTitle(sh, t); setWord(t);
};
window.TOTAL = T.total;
window.ready = true;
