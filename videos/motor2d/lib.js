// Motor de animación 2D: utilidades, subtítulos karaoke, personajes y objetos.
// Todo es determinista: renderAt(t) dibuja el fotograma del segundo t.

// ---------------------------------------------------------------- utilidades
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const R = n => [...Array(n).keys()];
const E = {
  lin: k => k,
  out: k => 1 - Math.pow(1 - k, 3),
  inOut: k => (k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2),
  back: k => { const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(k - 1, 3) + c1 * Math.pow(k - 1, 2); },
};
// interpola de a hacia b entre t0 y t0+dur
function tw(t, t0, dur, a, b, e = E.out) { return lerp(a, b, e(clamp((t - t0) / dur))); }
// escala con rebote para apariciones (0 antes de t0)
function pop(t, t0, dur = .35) { return t < t0 ? 0 : E.back(clamp((t - t0) / dur)); }
function fade(t, t0, dur = .2) { return clamp((t - t0) / dur); }
function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }

let _ctx;
function textW(txt, weight, size) {
  _ctx = _ctx || document.createElement('canvas').getContext('2d');
  _ctx.font = `${weight} ${size}px Pop`;
  return _ctx.measureText(txt).width;
}

// ---------------------------------------------------------------- subtítulos
// Igual que la referencia: palabra actual en blanco y negrita, las anteriores
// del bloque en gris fino, bloques de 1-2 líneas centrados en el tercio superior,
// y palabras clave con recuadro azul de selección y dos puntos en las esquinas.
const SUB = { fs: 34, maxW: 390, y1: 191, lh: 46, maxChars: 32 };
const SHORT = new Set(['de', 'la', 'el', 'un', 'una', 'y', 'a', 'del', 'en', 'que', 'con', 'por', 'su', 'tu', 'los', 'las', 'se', 'al', 'lo', 'es', 'o', 'mi', 'no']);

function chunkWords(words) {
  // separa en oraciones y reparte cada oración en bloques con programación dinámica
  const sentences = []; let cur = [];
  words.forEach((w, i) => { cur.push(i); if (/[.?!…]["»”)]?$/.test(w.text)) { sentences.push(cur); cur = []; } });
  if (cur.length) sentences.push(cur);
  const chunks = [];
  for (const s of sentences) {
    const n = s.length, best = Array(n + 1).fill(Infinity), cut = Array(n + 1).fill(0);
    best[0] = 0;
    for (let j = 1; j <= n; j++) {
      for (let i = j - 1; i >= 0; i--) {
        const txt = s.slice(i, j).map(k => words[k].text).join(' ');
        if (txt.length > SUB.maxChars && j - i > 1) break;
        const last = words[s[j - 1]].text;
        let c = Math.pow(SUB.maxChars - txt.length, 2);
        if (j < n && /,$/.test(last)) c -= 60;
        if (j < n && SHORT.has(last.toLowerCase())) c += 120;
        if (best[i] + c < best[j]) { best[j] = best[i] + c; cut[j] = i; }
      }
    }
    const parts = []; let j = n;
    while (j > 0) { parts.unshift(s.slice(cut[j], j)); j = cut[j]; }
    chunks.push(...parts);
  }
  return chunks;
}

function layoutChunk(idx, words) {
  const ws = idx.map(i => textW(words[i].text, 700, SUB.fs));
  const sp = textW(' ', 400, SUB.fs);
  const width = (a, b) => ws.slice(a, b).reduce((x, y) => x + y, 0) + sp * (b - a - 1);
  let lines = [[0, idx.length]];
  if (width(0, idx.length) > SUB.maxW && idx.length > 1) {
    let bestK = 1, bestM = Infinity;
    for (let k = 1; k < idx.length; k++) { const m = Math.max(width(0, k), width(k, idx.length)); if (m < bestM) { bestM = m; bestK = k; } }
    lines = [[0, bestK], [bestK, idx.length]];
  }
  const out = [];
  lines.forEach(([a, b], li) => {
    let x = 288 - width(a, b) / 2;
    for (let k = a; k < b; k++) { out.push({ i: idx[k], x, y: SUB.y1 + li * SUB.lh, w: ws[k] }); x += ws[k] + sp; }
  });
  return out;
}

let _chunks = null, _layouts = null;
function renderSubs(t, words, emph) {
  if (!_chunks) { _chunks = chunkWords(words); _layouts = _chunks.map(c => layoutChunk(c, words)); }
  let ci = -1;
  for (let c = 0; c < _chunks.length; c++) if (words[_chunks[c][0]].start <= t) ci = c;
  if (ci < 0) return '';
  const ch = _chunks[ci], lastW = words[ch[ch.length - 1]];
  const next = _chunks[ci + 1];
  const gapEnd = next ? words[next[0]].start : Infinity;
  if (gapEnd - lastW.end > 1.2 && t > lastW.end + .8) return '';
  let curI = -1;
  for (const i of ch) if (words[i].start <= t) curI = i;
  let html = '';
  for (const p of _layouts[ci]) {
    const w = words[p.i];
    if (w.start > t) continue;
    const isCur = p.i === curI, isEm = emph.has(p.i);
    const a = fade(t, w.start, .06), dy = (1 - a) * 4;
    const top = p.y - SUB.fs * .62 + dy;
    if (isEm) {
      const bx = p.x - 5, by = p.y - SUB.fs * .66, bw = p.w + 10, bh = SUB.fs * 1.22;
      html += `<div class="box" style="left:${bx}px;top:${by}px;width:${bw}px;height:${bh}px;opacity:${a}"><i style="left:-4px;top:-4px"></i><i style="right:-4px;bottom:-4px"></i></div>`;
    }
    const cls = isCur || isEm ? 'w cur' : 'w past';
    html += `<span class="${cls}" style="left:${p.x}px;top:${top}px;opacity:${a}">${esc(w.text)}</span>`;
  }
  return html;
}

// ---------------------------------------------------------------- piezas comunes
// etiqueta tipo pastilla (rojo para nombres, morado para fechas/datos)
const PILL = { red: '#c8243a', purple: '#4b2a7b', green: '#1f7a47', blue: '#2453b8', gold: '#b7791f' };
function pill(x, y, text, color, s = 1) {
  if (s <= 0) return '';
  const w = textW(text, 700, 20);
  return `<g transform="translate(${x},${y}) scale(${s})"><rect x="${-w / 2 - 16}" y="-17" width="${w + 32}" height="34" rx="17" fill="${color}"/>
  <text x="0" y="7" text-anchor="middle" font-family="Pop" font-weight="700" font-size="20" fill="#fff">${esc(text)}</text></g>`;
}
// globo de diálogo blanco con texto rojo (como "¡ZAHRA!" en la referencia)
function bubble(x, y, text, s = 1, tail = 'bl') {
  if (s <= 0) return '';
  const w = textW(text, 800, 24) + 28, h = 44;
  const tx = tail === 'bl' ? -w / 2 + 18 : w / 2 - 18, dir = tail === 'bl' ? -1 : 1;
  return `<g transform="translate(${x},${y}) scale(${s})"><path d="M${tx - 9},${h / 2 - 2} L${tx + dir * 6},${h / 2 + 16} L${tx + 9},${h / 2 - 2} Z" fill="#fff"/>
  <rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="12" fill="#fff"/>
  <text x="0" y="9" text-anchor="middle" font-family="Pop" font-weight="800" font-size="24" fill="#d62839">${esc(text)}</text></g>`;
}

// ---------------------------------------------------------------- personaje 2D
// origen en los pies; mide ~430 px a escala 1. Brazos: 0° = colgando,
// valores positivos lo abren hacia afuera / lo levantan.
function blinkAt(t, seed) { const p = (t + seed * 1.37) % 3.9; return p < .11 ? .12 : 1; }
function person(o) {
  const { x, y, s = 1, t = 0, seed = 0, skin = '#f1c7a1', hair = '#2a1b14', hairStyle = 'short', shirt = '#2f6fd6',
    pants = '#2b3446', shoes = '#1d1d24', expr = 'neutral', armL = 8, armR = 8, look = 0, hold = '', tilt = 0, apron = null } = o;
  const skinD = '#d9a882', br = 1 + .012 * Math.sin(t * 2.3 + seed), eye = blinkAt(t, seed);
  const ht = tilt + Math.sin(t * 1.3 + seed) * 1.5;
  const arm = (side, ang) => {
    const sx = side * 50, rot = side < 0 ? ang : -ang;
    return `<g transform="translate(${sx},-262) rotate(${rot})"><rect x="-12" y="-6" width="24" height="112" rx="12" fill="${shirt}"/>
      <rect x="-12" y="-6" width="12" height="112" rx="6" fill="#000" opacity=".06"/>
      <circle cx="0" cy="112" r="14" fill="${skin}"/>${side > 0 ? `<g transform="translate(0,112) rotate(${ang})">${hold}</g>` : ''}</g>`;
  };
  const browY = expr === 'surprised' ? -8 : expr === 'worried' ? -3 : 0;
  const mouth = {
    neutral: `<path d="M-11,-318 Q0,-313 11,-318" stroke="#7a3b2e" stroke-width="4" fill="none" stroke-linecap="round"/>`,
    smile: `<path d="M-15,-321 Q0,-306 15,-321" stroke="#7a3b2e" stroke-width="4.5" fill="none" stroke-linecap="round"/>`,
    happy: `<path d="M-16,-322 Q0,-298 16,-322 Z" fill="#7a2e2e"/><path d="M-10,-310 Q0,-304 10,-310" stroke="#e96b6b" stroke-width="4" fill="none" stroke-linecap="round"/>`,
    surprised: `<ellipse cx="0" cy="-314" rx="8" ry="10" fill="#7a2e2e"/>`,
    worried: `<path d="M-12,-312 Q0,-321 12,-312" stroke="#7a3b2e" stroke-width="4" fill="none" stroke-linecap="round"/>`,
  }[expr] || '';
  const hairBack = hairStyle === 'long' ? `<path d="M-64,-372 C-76,-320 -74,-270 -60,-246 L-36,-250 L-40,-350 Z M64,-372 C76,-320 74,-270 60,-246 L36,-250 L40,-350 Z" fill="${hair}"/>` : '';
  const hairTop = {
    short: `<path d="M-63,-350 C-72,-445 72,-445 63,-350 C58,-386 30,-398 6,-396 C-14,-380 -40,-392 -63,-350 Z" fill="${hair}"/>`,
    long: `<path d="M-64,-348 C-74,-448 74,-448 64,-348 C60,-390 24,-404 0,-398 C-24,-404 -60,-390 -64,-348 Z" fill="${hair}"/>`,
    bun: `<circle cx="0" cy="-432" r="24" fill="${hair}"/><path d="M-63,-350 C-72,-446 72,-446 63,-350 C56,-392 -56,-392 -63,-350 Z" fill="${hair}"/>`,
    bald: `<path d="M-62,-352 C-66,-372 -60,-384 -54,-390 L-50,-360 Z M62,-352 C66,-372 60,-384 54,-390 L50,-360 Z" fill="${hair}"/>`,
  }[hairStyle] || '';
  return `<g transform="translate(${x},${y}) scale(${s})">
  <ellipse cx="0" cy="0" rx="64" ry="11" fill="#000" opacity=".18"/>
  <rect x="-31" y="-152" width="27" height="142" rx="12" fill="${pants}"/><rect x="4" y="-152" width="27" height="142" rx="12" fill="${pants}"/>
  <rect x="-37" y="-20" width="36" height="20" rx="10" fill="${shoes}"/><rect x="1" y="-20" width="36" height="20" rx="10" fill="${shoes}"/>
  <g transform="translate(0,-140) scale(1,${br}) translate(0,140)">
    ${armL !== null ? arm(-1, armL) : ''}
    <rect x="-52" y="-280" width="104" height="152" rx="36" fill="${shirt}"/>
    <rect x="0" y="-280" width="52" height="152" rx="26" fill="#000" opacity=".06"/>
    ${apron ? `<rect x="-38" y="-250" width="76" height="122" rx="14" fill="${apron}"/><rect x="-16" y="-226" width="32" height="18" rx="4" fill="#fff" opacity=".35"/>` : ''}
    <path d="M-15,-280 L0,-258 L15,-280 Z" fill="${skinD}"/>
    <rect x="-12" y="-302" width="24" height="26" fill="${skinD}"/>
    <g transform="rotate(${ht},0,-300)">
      ${hairBack}
      <ellipse cx="-60" cy="-352" rx="11" ry="15" fill="${skinD}"/><ellipse cx="60" cy="-352" rx="11" ry="15" fill="${skinD}"/>
      <ellipse cx="0" cy="-356" rx="60" ry="66" fill="${skin}"/>
      <ellipse cx="-36" cy="-330" rx="10" ry="6" fill="#ff7b7b" opacity=".25"/><ellipse cx="36" cy="-330" rx="10" ry="6" fill="#ff7b7b" opacity=".25"/>
      <g transform="translate(0,-354) scale(1,${eye}) translate(0,354)">
        <ellipse cx="-22" cy="-354" rx="11" ry="12.5" fill="#fff"/><ellipse cx="22" cy="-354" rx="11" ry="12.5" fill="#fff"/>
        <circle cx="${-22 + look * 3.5}" cy="-352" r="6.5" fill="#2a1f1a"/><circle cx="${22 + look * 3.5}" cy="-352" r="6.5" fill="#2a1f1a"/>
        <circle cx="${-20 + look * 3.5}" cy="-355" r="2.2" fill="#fff"/><circle cx="${24 + look * 3.5}" cy="-355" r="2.2" fill="#fff"/>
      </g>
      <path d="M-34,${-377 + browY} Q-22,${-385 + browY} -10,${-378 + browY}" stroke="${hair}" stroke-width="5" fill="none" stroke-linecap="round"/>
      <path d="M10,${-378 + browY} Q22,${-385 + browY} 34,${-377 + browY}" stroke="${hair}" stroke-width="5" fill="none" stroke-linecap="round"/>
      <ellipse cx="0" cy="-336" rx="4.5" ry="3.2" fill="${skinD}"/>
      ${mouth}
      ${hairTop}
    </g>
    ${armR !== null ? arm(1, armR) : ''}
  </g></g>`;
}

// ---------------------------------------------------------------- objetos
// tarjeta bancaria: (cx,cy) centro, w ancho. xray 0..1 la vuelve translúcida,
// coil 0..1 dibuja la antena, energy>0 hace correr energía por la antena.
function card(cx, cy, w, o = {}) {
  const { rot = 0, xray = 0, coil = 0, energy = 0, phase = 0, chipGlow = 0, color = ['#2f6fe4', '#1b3a8f'], id = 'c' } = o;
  const h = w / 1.586, x0 = -w / 2, y0 = -h / 2;
  const chip = { x: x0 + .11 * w, y: y0 + .36 * h, w: .15 * w, h: .19 * h };
  const loop = d => `M${x0 + d + 10},${y0 + d} H${-x0 - d - 10} Q${-x0 - d},${y0 + d} ${-x0 - d},${y0 + d + 10} V${-y0 - d - 10} Q${-x0 - d},${-y0 - d} ${-x0 - d - 10},${-y0 - d} H${x0 + d + 10} Q${x0 + d},${-y0 - d} ${x0 + d},${-y0 - d - 10} V${y0 + d + 10} Q${x0 + d},${y0 + d} ${x0 + d + 10},${y0 + d} Z`;
  const loops = [.045, .07, .095].map(f => f * w);
  return `<g transform="translate(${cx},${cy}) rotate(${rot})">
  <defs><linearGradient id="${id}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${color[0]}"/><stop offset="1" stop-color="${color[1]}"/></linearGradient></defs>
  <rect x="${x0 + 4}" y="${y0 + 8}" width="${w}" height="${h}" rx="${w * .06}" fill="#000" opacity=".22"/>
  <g opacity="${1 - xray * .55}">
    <rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="${w * .06}" fill="url(#${id}g)"/>
    <path d="M${x0 + w * .55},${y0} L${x0 + w * .85},${y0} L${x0 + w * .45},${-y0} L${x0 + w * .15},${-y0} Z" fill="#fff" opacity=".08"/>
    <text x="${x0 + .08 * w}" y="${-y0 - .14 * h}" font-family="Pop" font-weight="600" font-size="${w * .058}" fill="#fff" opacity=".92" letter-spacing="${w * .006}">•••• •••• •••• 4821</text>
    <g transform="translate(${-x0 - .14 * w},${y0 + .22 * h}) scale(${w / 440})" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".9">
      <path d="M-14,-12 Q-6,0 -14,12"/><path d="M-4,-18 Q8,0 -4,18"/><path d="M6,-24 Q22,0 6,24"/></g>
  </g>
  ${coil > 0 ? loops.map(d => `<path d="${loop(d)}" pathLength="1" fill="none" stroke="#e08a2e" stroke-width="${w * .012}" stroke-dasharray="1" stroke-dashoffset="${1 - coil}"/>`).join('') : ''}
  ${energy > 0 ? loops.map((d, k) => `<path d="${loop(d)}" pathLength="1" fill="none" stroke="#ffe066" stroke-width="${w * .014}" stroke-linecap="round" stroke-dasharray="0.025 0.1" stroke-dashoffset="${-phase - k * .04}" opacity="${energy}"/>`).join('') : ''}
  ${chipGlow > 0 ? `<rect x="${chip.x - 10}" y="${chip.y - 10}" width="${chip.w + 20}" height="${chip.h + 20}" rx="12" fill="#ffe066" opacity="${chipGlow * .45}"/>` : ''}
  <rect x="${chip.x}" y="${chip.y}" width="${chip.w}" height="${chip.h}" rx="${w * .014}" fill="#e9c46a" stroke="#b8902f" stroke-width="${w * .004}"/>
  <path d="M${chip.x + chip.w * .33},${chip.y} V${chip.y + chip.h} M${chip.x + chip.w * .66},${chip.y} V${chip.y + chip.h} M${chip.x},${chip.y + chip.h * .5} H${chip.x + chip.w * .33} M${chip.x + chip.w * .66},${chip.y + chip.h * .5} H${chip.x + chip.w}" stroke="#b8902f" stroke-width="${w * .004}"/>
  </g>`;
}
// posición del chip dentro de la tarjeta (sin rotación), útil para la cámara
function chipCenter(cx, cy, w) { const h = w / 1.586; return [cx - w / 2 + .11 * w + .075 * w, cy - h / 2 + .36 * h + .095 * h]; }

// datáfono: (x,y) = centro superior; state: 'idle' | 'ok' | 'wait'
function terminal(x, y, s = 1, state = 'idle') {
  const scr = state === 'ok' ? '#3ddc84' : state === 'wait' ? '#ffd166' : '#8fd3ff';
  return `<g transform="translate(${x},${y}) scale(${s})">
  <rect x="-44" y="4" width="88" height="128" rx="14" fill="#000" opacity=".2"/>
  <rect x="-46" y="0" width="92" height="128" rx="14" fill="#2b2f3a"/>
  <rect x="-46" y="0" width="46" height="128" rx="14" fill="#fff" opacity=".04"/>
  <rect x="-36" y="10" width="72" height="44" rx="6" fill="${scr}"/>
  ${state === 'ok' ? `<path d="M-12,32 L-3,41 L14,22" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>` :
    `<g fill="none" stroke="#1b4f72" stroke-width="3" stroke-linecap="round"><path d="M-8,24 Q-3,32 -8,40"/><path d="M0,20 Q8,32 0,44"/><path d="M8,16 Q19,32 8,48"/></g>`}
  ${R(12).map(i => `<rect x="${-30 + (i % 3) * 22}" y="${64 + Math.floor(i / 3) * 15}" width="16" height="10" rx="3" fill="${i === 9 ? '#e63946' : i === 11 ? '#3ddc84' : '#4a505e'}"/>`).join('')}
  </g>`;
}
function waves(cx, cy, lt, s = 1, color = '#5fd3ff', up = true) {
  return R(3).map(i => {
    const r = ((lt * 95 + i * 42) % 126) + 10;
    const a = clamp(1 - r / 136);
    return `<path d="M${cx - r * s},${cy} A${r * s},${r * s} 0 0 ${up ? 1 : 0} ${cx + r * s},${cy}" stroke="${color}" stroke-width="${4 * s}" fill="none" stroke-linecap="round" opacity="${a}"/>`;
  }).join('');
}
function coin(x, y, s = 1, rot = 0) {
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><circle r="17" fill="#f7c548" stroke="#d39a1f" stroke-width="3"/>
  <text y="7" text-anchor="middle" font-family="Pop" font-weight="800" font-size="19" fill="#a8740f">$</text></g>`;
}
function bill(x, y, s = 1, rot = 0) {
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><rect x="-27" y="-15" width="54" height="30" rx="4" fill="#7bc47f" stroke="#4f9a55" stroke-width="2.5"/>
  <circle r="9" fill="#a8dba9"/><text y="6" text-anchor="middle" font-family="Pop" font-weight="800" font-size="15" fill="#3d7d42">$</text></g>`;
}
function stopwatch(x, y, s, lt) {
  if (s <= 0) return '';
  const a = lt * 300;
  return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-9" y="-62" width="18" height="14" rx="4" fill="#3a3f4b"/>
  <circle r="46" fill="#fff" stroke="#3a3f4b" stroke-width="7"/>
  ${R(12).map(i => `<line x1="0" y1="-36" x2="0" y2="${i % 3 ? -31 : -28}" stroke="#3a3f4b" stroke-width="3" transform="rotate(${i * 30})"/>`).join('')}
  <line x1="0" y1="0" x2="0" y2="-30" stroke="#e63946" stroke-width="4" stroke-linecap="round" transform="rotate(${a})"/><circle r="5" fill="#3a3f4b"/></g>`;
}
function battery(x, y, s, strike) {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-56" y="-30" width="104" height="60" rx="12" fill="#fff" stroke="#2b2f3a" stroke-width="7"/>
  <rect x="50" y="-12" width="12" height="24" rx="4" fill="#2b2f3a"/><rect x="-44" y="-18" width="22" height="36" rx="4" fill="#e63946"/>
  <line x1="-70" y1="-46" x2="${-70 + 140 * strike}" y2="${-46 + 92 * strike}" stroke="#e63946" stroke-width="11" stroke-linecap="round"/></g>`;
}
function padlock(x, y, s) {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-14,-6 V-20 A14,14 0 0 1 14,-20 V-6" stroke="#9aa3ad" stroke-width="7" fill="none"/>
  <rect x="-22" y="-8" width="44" height="36" rx="7" fill="#f2b632" stroke="#c98b12" stroke-width="2.5"/><circle cx="0" cy="6" r="5" fill="#7a5208"/><rect x="-2.5" y="8" width="5" height="11" rx="2" fill="#7a5208"/></g>`;
}
function keyIcon(x, y, s, rot = 0) {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><circle cx="-16" cy="0" r="11" fill="none" stroke="#ffd75e" stroke-width="6"/>
  <path d="M-5,0 H24 M14,0 V9 M21,0 V7" stroke="#ffd75e" stroke-width="6" stroke-linecap="round"/></g>`;
}
function finger(x, y, s = 1) {
  return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-33" y="0" width="66" height="420" rx="33" fill="#f1c7a1"/>
  <rect x="0" y="0" width="33" height="420" rx="16" fill="#000" opacity=".05"/>
  <rect x="-23" y="9" width="46" height="58" rx="20" fill="#fbe3df" stroke="#e7b8ae" stroke-width="2.5"/>
  <path d="M-16,120 Q0,126 16,120 M-14,132 Q0,137 14,132" stroke="#d9a882" stroke-width="3" fill="none" stroke-linecap="round"/></g>`;
}
// línea de medida con flechas
function dimension(x, ya, yb, a = 1) {
  return `<g opacity="${a}" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none">
  <line x1="${x}" y1="${ya + 6}" x2="${x}" y2="${yb - 6}" stroke-dasharray="7 7"/>
  <path d="M${x - 10},${ya + 14} L${x},${ya + 2} L${x + 10},${ya + 14}"/><path d="M${x - 10},${yb - 14} L${x},${yb - 2} L${x + 10},${yb - 14}"/>
  <line x1="${x - 18}" y1="${ya}" x2="${x + 18}" y2="${ya}"/><line x1="${x - 18}" y1="${yb}" x2="${x + 18}" y2="${yb}"/></g>`;
}

// ---------------------------------------------------------------- fondos
function bgStore() {
  const boxes = ['#e4572e', '#29a19c', '#ffc914', '#2e86ab', '#a23b72', '#76b041'];
  const shelf = (y, off) => `<rect x="-20" y="${y}" width="300" height="12" rx="3" fill="#8a5a3c"/>` +
    R(6).map(i => { const h = 44 + ((i + off) % 3) * 9, c = boxes[(i + off) % 6]; return `<rect x="${-6 + i * 46}" y="${y - h}" width="38" height="${h}" rx="3" fill="${c}"/><rect x="${-6 + i * 46}" y="${y - h + 12}" width="38" height="10" fill="#fff" opacity=".45"/>`; }).join('');
  return `<rect x="-200" y="-200" width="976" height="850" fill="#f0dcc2"/>
  ${R(12).map(i => `<rect x="${-200 + i * 90}" y="-200" width="45" height="850" fill="#e8d0b2" opacity=".55"/>`).join('')}
  <rect x="-200" y="640" width="976" height="600" fill="#c99a6b"/>
  ${R(8).map(i => `<line x1="-200" y1="${672 + i * 46}" x2="776" y2="${672 + i * 46}" stroke="#b5875a" stroke-width="3"/>`).join('')}
  <rect x="-200" y="630" width="976" height="16" fill="#a97a4d"/>
  ${shelf(400, 0)}${shelf(500, 2)}
  <g transform="translate(450,352)"><rect x="-92" y="-30" width="184" height="60" rx="5" fill="#c8243a"/><rect x="-92" y="-30" width="184" height="10" rx="5" fill="#fff" opacity=".15"/>
  <text y="12" text-anchor="middle" font-family="Pop" font-weight="800" font-size="32" fill="#fff">TIENDA</text></g>`;
}
function counter() {
  return `<rect x="248" y="688" width="440" height="260" fill="#9b6a43"/>
  ${R(5).map(i => `<rect x="${262 + i * 82}" y="712" width="66" height="210" rx="6" fill="#a8774e"/>`).join('')}
  <rect x="236" y="672" width="470" height="24" rx="6" fill="#c08a5c"/><rect x="236" y="690" width="470" height="6" fill="#000" opacity=".12"/>`;
}
function bgRed() {
  return `<rect x="-200" y="-200" width="976" height="1424" fill="#b51f2e"/>
  ${R(11).map(r => R(7).map(c => { const x = -90 + c * 120 + (r % 2) * 60, y = 120 + r * 100; return `<rect x="${x - 17}" y="${y - 17}" width="34" height="34" fill="#d6533b" opacity=".55" transform="rotate(45,${x},${y})"/>`; }).join('')).join('')}
  <polyline points="${R(30).map(i => `${-120 + i * 28},${420 + (i % 2 ? -14 : 14)}`).join(' ')}" fill="none" stroke="#f0b429" stroke-width="9" stroke-linejoin="round"/>`;
}
function bgRoom() {
  return `<rect x="-200" y="-200" width="976" height="900" fill="#d8c8ea"/>
  ${R(36).map(i => `<rect x="${-200 + i * 28}" y="-200" width="13" height="900" fill="#c9b6df" opacity=".75"/>`).join('')}
  <rect x="-200" y="700" width="976" height="600" fill="#8a5a3c"/>
  ${R(7).map(i => `<line x1="-200" y1="${740 + i * 52}" x2="776" y2="${740 + i * 52}" stroke="#7a4c31" stroke-width="3"/>`).join('')}
  <rect x="-200" y="690" width="976" height="14" fill="#efe6f7"/>
  <g transform="translate(512,440) scale(.7)"><rect x="-96" y="-112" width="192" height="224" fill="#f4f0f8"/>
  <rect x="-84" y="-100" width="168" height="200" fill="#1b2452"/><circle cx="44" cy="-62" r="17" fill="#fff3c4"/>
  ${[[-84, 20, 34], [-46, -12, 26], [-16, 34, 30], [18, 6, 24], [46, 40, 38]].map(([bx, by, bw]) => `<rect x="${bx}" y="${by}" width="${bw}" height="${100 - by}" fill="#121a3d"/>` +
    R(4).map(k => `<rect x="${bx + 6 + (k % 2) * 12}" y="${by + 10 + Math.floor(k / 2) * 18}" width="5" height="6" fill="#ffd166" opacity=".8"/>`).join('')).join('')}
  <rect x="-3" y="-100" width="6" height="200" fill="#f4f0f8"/></g>`;
}
function table(cx, y, w) {
  return `<rect x="${cx - w / 2 + 16}" y="${y + 18}" width="16" height="190" fill="#7a4f2a"/><rect x="${cx + w / 2 - 32}" y="${y + 18}" width="16" height="190" fill="#7a4f2a"/>
  <rect x="${cx - w / 2}" y="${y}" width="${w}" height="24" rx="6" fill="#a8743f"/><rect x="${cx - w / 2}" y="${y + 18}" width="${w}" height="6" fill="#000" opacity=".12"/>`;
}
// sombra superior para que los subtítulos se lean siempre (la referencia los pone sobre un techo oscuro)
function topShade() { return `<rect x="0" y="0" width="576" height="360" fill="url(#topShade)"/>`; }

// ---------------------------------------------------------------- render
function cam(c) { return `translate(288,512) scale(${c.s}) translate(${-c.cx},${-c.cy})`; }
function renderAt(t) {
  const tl = window.TIMELINE;
  const sc = tl.scenes.find(s => t >= s.t0 && t < s.t1) || tl.scenes[tl.scenes.length - 1];
  const lt = t - sc.t0, c = sc.cam(lt, t);
  document.getElementById('world').innerHTML = `<g transform="${cam(c)}">${sc.draw(lt, t, c)}</g>${topShade()}`;
  document.getElementById('subs').innerHTML = renderSubs(t, tl.words, tl.emph);
}
