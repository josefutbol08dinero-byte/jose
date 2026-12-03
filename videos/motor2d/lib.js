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
    pants = '#2b3446', shoes = '#1d1d24', expr = 'neutral', armL = 8, armR = 8, look = 0, hold = '', tilt = 0, apron = null, tie = null, glasses = false } = o;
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
    beanie: `<path d="M-64,-356 C-72,-452 72,-452 64,-356 Z" fill="${hair}"/><rect x="-67" y="-372" width="134" height="24" rx="11" fill="#000" opacity=".25"/><circle cx="0" cy="-446" r="12" fill="${hair}"/>`,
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
    <path d="M-15,-280 L0,-258 L15,-280 Z" fill="${tie ? '#fff' : skinD}"/>
    ${tie ? `<path d="M-5,-272 L5,-272 L4,-262 L9,-206 L0,-194 L-9,-206 L-4,-262 Z" fill="${tie}"/>` : ''}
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
      ${glasses ? `<g fill="none" stroke="#2b2b33" stroke-width="3.5"><circle cx="-22" cy="-354" r="16"/><circle cx="22" cy="-354" r="16"/><path d="M-6,-356 Q0,-360 6,-356"/></g>` : ''}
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
function terminal(x, y, s = 1, state = 'idle', stars = 0) {
  const scr = state === 'ok' ? '#3ddc84' : state === 'wait' ? '#ffd166' : state === 'bad' ? '#ff5a5f' : state === 'pin' ? '#e8f0ff' : '#8fd3ff';
  return `<g transform="translate(${x},${y}) scale(${s})">
  <rect x="-44" y="4" width="88" height="128" rx="14" fill="#000" opacity=".2"/>
  <rect x="-46" y="0" width="92" height="128" rx="14" fill="#2b2f3a"/>
  <rect x="-46" y="0" width="46" height="128" rx="14" fill="#fff" opacity=".04"/>
  <rect x="-36" y="10" width="72" height="44" rx="6" fill="${scr}"/>
  ${state === 'ok' ? `<path d="M-12,32 L-3,41 L14,22" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>` :
    state === 'bad' ? `<path d="M-9,23 L9,41 M9,23 L-9,41" stroke="#fff" stroke-width="6" stroke-linecap="round"/>` :
    state === 'ask' ? `<text x="0" y="45" text-anchor="middle" font-family="Pop" font-weight="800" font-size="34" fill="#1b4f72">?</text>` :
    state === 'pin' ? `<text x="0" y="28" text-anchor="middle" font-family="Pop" font-weight="800" font-size="13" fill="#1b4f72">PIN</text>${R(4).map(i => `<circle cx="${-18 + i * 12}" cy="40" r="4" fill="${i < stars ? '#1b4f72' : '#b9c7e0'}"/>`).join('')}` :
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
function bgStore(sign = true) {
  const boxes = ['#e4572e', '#29a19c', '#ffc914', '#2e86ab', '#a23b72', '#76b041'];
  const shelf = (y, off) => `<rect x="-20" y="${y}" width="300" height="12" rx="3" fill="#8a5a3c"/>` +
    R(6).map(i => { const h = 44 + ((i + off) % 3) * 9, c = boxes[(i + off) % 6]; return `<rect x="${-6 + i * 46}" y="${y - h}" width="38" height="${h}" rx="3" fill="${c}"/><rect x="${-6 + i * 46}" y="${y - h + 12}" width="38" height="10" fill="#fff" opacity=".45"/>`; }).join('');
  return `<rect x="-200" y="-200" width="976" height="850" fill="#f0dcc2"/>
  ${R(12).map(i => `<rect x="${-200 + i * 90}" y="-200" width="45" height="850" fill="#e8d0b2" opacity=".55"/>`).join('')}
  <rect x="-200" y="640" width="976" height="600" fill="#c99a6b"/>
  ${R(8).map(i => `<line x1="-200" y1="${672 + i * 46}" x2="776" y2="${672 + i * 46}" stroke="#b5875a" stroke-width="3"/>`).join('')}
  <rect x="-200" y="630" width="976" height="16" fill="#a97a4d"/>
  ${shelf(400, 0)}${shelf(500, 2)}
  ${sign ? '' : '<!--'}<g transform="translate(450,352)"><rect x="-92" y="-30" width="184" height="60" rx="5" fill="#c8243a"/><rect x="-92" y="-30" width="184" height="10" rx="5" fill="#fff" opacity=".15"/>
  <text y="12" text-anchor="middle" font-family="Pop" font-weight="800" font-size="32" fill="#fff">TIENDA</text></g>${sign ? '' : '-->'}`;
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
function cam(c) { return `translate(288,512) rotate(${c.r || 0}) scale(${c.s}) translate(${-c.cx},${-c.cy})`; }
function renderAt(t) {
  const tl = window.TIMELINE;
  const sc = tl.scenes.find(s => t >= s.t0 && t < s.t1) || tl.scenes[tl.scenes.length - 1];
  const lt = t - sc.t0, c = sc.cam(lt, t);
  document.getElementById('world').innerHTML = `<g transform="${cam(c)}">${sc.draw(lt, t, c)}</g>${topShade()}${tl.post ? tl.post(t, sc, lt) : ''}`;
  document.getElementById('subs').innerHTML = renderSubs(t, tl.words, tl.emph);
}

// ---------------------------------------------------------------- piezas extra (video completo)
function sparkles(x, y, lt, s = 1, color = '#ffe066') {
  return R(6).map(i => {
    const a = i * 60 + lt * 40, r = 46 + 10 * Math.sin(lt * 5 + i), k = .5 + .5 * Math.sin(lt * 7 + i * 2);
    const px = x + Math.cos(a * Math.PI / 180) * r * s, py = y + Math.sin(a * Math.PI / 180) * r * s;
    return `<path d="M${px},${py - 9 * k * s} L${px + 3 * k * s},${py} L${px},${py + 9 * k * s} L${px - 3 * k * s},${py} Z" fill="${color}"/>`;
  }).join('');
}
// certificado digital estilo documento (como los documentos de la referencia)
function certDoc(x, y, s, sig = 0) {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) rotate(-3) scale(${s})">
  <rect x="-186" y="-128" width="380" height="270" rx="8" fill="#000" opacity=".2"/>
  <rect x="-190" y="-135" width="380" height="270" rx="8" fill="#fbf6ea"/>
  <rect x="-190" y="-135" width="380" height="46" rx="8" fill="#1f7a47"/><rect x="-190" y="-100" width="380" height="11" fill="#1f7a47"/>
  <text x="0" y="-104" text-anchor="middle" font-family="Pop" font-weight="800" font-size="20" fill="#fff">CERTIFICADO DIGITAL</text>
  ${[['Emisor:', 'Tu banco'], ['Tarjeta:', '•••• 4821'], ['Válido hasta:', '08/2029']].map(([a, b], i) => `
  <text x="-160" y="${-50 + i * 38}" font-family="Pop" font-weight="700" font-size="17" fill="#3a3a46">${a}</text>
  <text x="-10" y="${-50 + i * 38}" font-family="Pop" font-weight="600" font-size="17" fill="#2453b8" font-style="italic">${b}</text>
  <line x1="-12" y1="${-44 + i * 38}" x2="160" y2="${-44 + i * 38}" stroke="#d6cfbd" stroke-width="2"/>`).join('')}
  <text x="-160" y="92" font-family="Pop" font-weight="700" font-size="15" fill="#3a3a46">Firma del banco:</text>
  <path d="M-10,92 C10,60 25,110 45,80 S80,60 95,90 S130,96 150,74" pathLength="1" stroke="#2453b8" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="${1 - sig}"/>
  </g>`;
}
function stamp(x, y, s, text, color = '#d62839', rot = -14) {
  if (s <= 0) return '';
  const w = textW(text, 800, 22);
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})" opacity=".92">
  <rect x="${-w / 2 - 18}" y="-28" width="${w + 36}" height="56" rx="10" fill="none" stroke="${color}" stroke-width="5"/>
  <rect x="${-w / 2 - 11}" y="-21" width="${w + 22}" height="42" rx="6" fill="none" stroke="${color}" stroke-width="2"/>
  <text x="0" y="8" text-anchor="middle" font-family="Pop" font-weight="800" font-size="22" fill="${color}">${esc(text)}</text></g>`;
}
function handsetStrike(x, y, s, strike) {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) scale(${s})"><circle r="40" fill="#fff"/>
  <path d="M-18,-20 C-24,-14 -20,0 -8,12 C4,24 18,28 24,22 L26,12 L14,4 L8,10 C2,8 -8,-2 -10,-8 L-4,-14 L-12,-26 Z" fill="#2b2f3a"/>
  <line x1="-30" y1="-30" x2="${-30 + 60 * strike}" y2="${-30 + 60 * strike}" stroke="#e63946" stroke-width="8" stroke-linecap="round"/></g>`;
}
function chipBig(x, y, s, glow = 0) {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) scale(${s})">
  ${glow > 0 ? `<rect x="-92" y="-74" width="184" height="148" rx="30" fill="#ffe066" opacity="${glow * .45}"/>` : ''}
  <rect x="-80" y="-62" width="160" height="124" rx="18" fill="#e9c46a" stroke="#b8902f" stroke-width="4"/>
  <path d="M-27,-62 V62 M27,-62 V62 M-80,0 H-27 M27,0 H80 M-27,-20 H27 M-27,20 H27" stroke="#b8902f" stroke-width="4"/></g>`;
}
function codeBox(x, y, s, text, o = {}) {
  if (s <= 0) return '';
  const w = text.length * 17 + 40;
  return `<g transform="translate(${x},${y}) scale(${s})"><rect x="${-w / 2}" y="-34" width="${w}" height="68" rx="14" fill="#14122b" stroke="${o.border || '#7c5cff'}" stroke-width="3"/>
  <text x="0" y="11" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="28" fill="${o.color || '#7dffb0'}" letter-spacing="2">${esc(text)}</text></g>`;
}
function rollCode(final, k, seed = 1) {
  // k 0..1: los caracteres se van fijando de izquierda a derecha
  const chars = '0123456789ABCDEF';
  return final.split('').map((c, i) => c === ' ' ? ' ' : (i / final.length < k ? c : chars[Math.floor((Math.sin((i + 1) * 99 + seed * 7 + k * 60) * .5 + .5) * 16) % 16])).join('');
}
function paperNote(x, y, s, text, rot = 6) {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><rect x="-70" y="-26" width="140" height="52" rx="4" fill="#fffdf5" stroke="#d9d2bf" stroke-width="2"/>
  <text x="0" y="7" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="15" fill="#3a3a46">${esc(text)}</text></g>`;
}
// reverso de la tarjeta con banda magnética; flip 0 = frente, 1 = reverso
function cardFlip(cx, cy, w, flip, o = {}) {
  const sx = Math.abs(Math.cos(flip * Math.PI));
  if (flip < .5) return `<g transform="translate(${cx},${cy}) scale(${Math.max(sx, .02)},1) translate(${-cx},${-cy})">${card(cx, cy, w, o)}</g>`;
  const h = w / 1.586, x0 = -w / 2, y0 = -h / 2, hl = o.stripeGlow || 0;
  return `<g transform="translate(${cx},${cy}) scale(${Math.max(sx, .02)},1)">
  <rect x="${x0 + 4}" y="${y0 + 8}" width="${w}" height="${h}" rx="${w * .06}" fill="#000" opacity=".22"/>
  <rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="${w * .06}" fill="#1e3f9e"/>
  ${hl > 0 ? `<rect x="${x0 - 6}" y="${y0 + .12 * h - 6}" width="${w + 12}" height="${.22 * h + 12}" fill="none" stroke="#ffe066" stroke-width="5" opacity="${hl}"/>` : ''}
  <rect x="${x0}" y="${y0 + .12 * h}" width="${w}" height="${.22 * h}" fill="#151515"/>
  <rect x="${x0 + .07 * w}" y="${y0 + .48 * h}" width="${.6 * w}" height="${.16 * h}" fill="#f4f1e8"/>
  ${R(5).map(i => `<line x1="${x0 + .09 * w}" y1="${y0 + .52 * h + i * .025 * h}" x2="${x0 + .64 * w}" y2="${y0 + .52 * h + i * .025 * h}" stroke="#c9c2ae" stroke-width="1.5"/>`).join('')}
  <rect x="${x0 + .7 * w}" y="${y0 + .48 * h}" width="${.14 * w}" height="${.16 * h}" fill="#fff"/>
  <text x="${x0 + .77 * w}" y="${y0 + .6 * h}" text-anchor="middle" font-family="Pop" font-weight="700" font-size="${w * .04}" fill="#333">123</text>
  </g>`;
}
function dataRow(x, y, label, value, a, color = '#fff') {
  if (a <= 0) return '';
  return `<g opacity="${a}" transform="translate(${x},${y})"><rect x="-200" y="-24" width="400" height="48" rx="12" fill="#000" opacity=".28"/>
  <text x="-182" y="8" font-family="Pop" font-weight="700" font-size="18" fill="#ffd166">${esc(label)}</text>
  <text x="182" y="8" text-anchor="end" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="19" fill="${color}">${esc(value)}</text></g>`;
}
function priceTag(x, y, s, text, color = '#1f7a47') {
  if (s <= 0) return '';
  const w = textW(text, 800, 30) + 46;
  return `<g transform="translate(${x},${y}) rotate(-6) scale(${s})"><path d="M${-w / 2},-28 H${w / 2 - 14} L${w / 2 + 6},0 L${w / 2 - 14},28 H${-w / 2} Z" fill="#fff"/>
  <circle cx="${w / 2 - 14}" cy="0" r="5" fill="#d9d2bf"/><text x="${-10}" y="11" text-anchor="middle" font-family="Pop" font-weight="800" font-size="30" fill="${color}">${esc(text)}</text></g>`;
}
function bankIcon(x, y, s, color = '#2453b8') {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) scale(${s})"><ellipse cx="0" cy="58" rx="80" ry="10" fill="#000" opacity=".25"/>
  <path d="M-74,-22 L0,-64 L74,-22 Z" fill="${color}"/><rect x="-70" y="-24" width="140" height="10" fill="${color}"/>
  ${R(4).map(i => `<rect x="${-58 + i * 34}" y="-12" width="14" height="56" fill="#f4f1ff"/>`).join('')}
  <rect x="-76" y="44" width="152" height="12" rx="3" fill="${color}"/><circle cx="0" cy="-38" r="9" fill="#ffd166"/></g>`;
}
function storeIcon(x, y, s) {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) scale(${s})"><ellipse cx="0" cy="58" rx="80" ry="10" fill="#000" opacity=".25"/>
  <rect x="-66" y="-20" width="132" height="76" fill="#f0dcc2"/>
  ${R(6).map(i => `<path d="M${-72 + i * 24},-44 h24 v24 a12,12 0 0 1 -24,0 Z" fill="${i % 2 ? '#fff' : '#c8243a'}"/>`).join('')}
  <rect x="-50" y="6" width="44" height="50" fill="#5b8bd6"/><rect x="10" y="0" width="40" height="34" fill="#9fd3ff"/></g>`;
}
function globeIcon(x, y, s, lt = 0) {
  if (s <= 0) return '';
  const o = (lt * 20) % 40;
  return `<g transform="translate(${x},${y}) scale(${s})"><circle r="58" fill="#3b82f6"/>
  <g fill="none" stroke="#bfdbfe" stroke-width="3"><ellipse rx="58" ry="20"/><ellipse rx="26" ry="58"/><line x1="0" y1="-58" x2="0" y2="58"/><line x1="-58" y1="0" x2="58" y2="0"/></g>
  ${[[-30, -30], [34, -18], [-12, 36], [28, 34]].map(([a, b]) => `<circle cx="${a}" cy="${b}" r="7" fill="#ffd166"/>`).join('')}
  <circle r="${58 + o}" fill="none" stroke="#93c5fd" stroke-width="3" opacity="${1 - o / 40}"/></g>`;
}
function envelope(x, y, s, color = '#ffd166') {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) scale(${s})"><circle r="34" fill="${color}" opacity=".3"/>
  <rect x="-24" y="-16" width="48" height="32" rx="4" fill="#fff" stroke="${color}" stroke-width="3"/><path d="M-24,-14 L0,4 L24,-14" fill="none" stroke="${color}" stroke-width="3"/></g>`;
}
function polyPos(pts, k) {
  const L = []; let tot = 0;
  for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(d); tot += d; }
  let r = clamp(k) * tot;
  for (let i = 0; i < L.length; i++) { if (r <= L[i] || i === L.length - 1) { const f = L[i] ? r / L[i] : 0; return [lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)]; } r -= L[i]; }
}
function checklist(x, y, s, items) {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) rotate(3) scale(${s})"><rect x="-116" y="-150" width="232" height="300" rx="14" fill="#8a5a3c"/>
  <rect x="-102" y="-132" width="204" height="270" rx="6" fill="#fff"/><rect x="-40" y="-160" width="80" height="30" rx="8" fill="#9aa3ad"/>
  <text x="0" y="-92" text-anchor="middle" font-family="Pop" font-weight="800" font-size="20" fill="#2b2f3a">REVISIÓN</text>
  ${items.map((it, i) => `<g transform="translate(0,${-40 + i * 66})"><rect x="-84" y="-20" width="40" height="40" rx="8" fill="#eef2f7" stroke="#c5cdd8" stroke-width="2"/>
    ${it.done > 0 ? `<path d="M-74,0 L-66,10 L-50,-12" stroke="#1f9d55" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="${1 - it.done}"/>` : ''}
    <text x="-30" y="8" font-family="Pop" font-weight="700" font-size="21" fill="#2b2f3a">${esc(it.label)}</text></g>`).join('')}</g>`;
}
function alertCard(x, y, s, lines) {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-176" y="-104" width="360" height="216" rx="18" fill="#000" opacity=".25"/>
  <rect x="-180" y="-110" width="360" height="216" rx="18" fill="#fff" stroke="#e63946" stroke-width="6"/>
  <path d="M0,-92 L36,-30 L-36,-30 Z" fill="#e63946" stroke="#e63946" stroke-width="8" stroke-linejoin="round"/>
  <rect x="-4" y="-76" width="8" height="26" rx="3" fill="#fff"/><circle cx="0" cy="-41" r="4.5" fill="#fff"/>
  ${lines.map((l, i) => l.a > 0 ? `<text x="0" y="${12 + i * 46}" text-anchor="middle" font-family="Pop" font-weight="${i ? 600 : 800}" font-size="${i ? 22 : 25}" fill="${i ? '#555' : '#2b2f3a'}" opacity="${l.a}">${esc(l.text)}</text>` : '').join('')}</g>`;
}
function calendar(x, y, s, top, big) {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-56" y="-60" width="112" height="124" rx="12" fill="#000" opacity=".2"/>
  <rect x="-60" y="-66" width="120" height="126" rx="12" fill="#fff"/><rect x="-60" y="-66" width="120" height="38" rx="12" fill="#e63946"/><rect x="-60" y="-40" width="120" height="12" fill="#e63946"/>
  <circle cx="-30" cy="-66" r="6" fill="#3a3f4b"/><circle cx="30" cy="-66" r="6" fill="#3a3f4b"/>
  <text x="0" y="-40" text-anchor="middle" font-family="Pop" font-weight="800" font-size="17" fill="#fff">${esc(top)}</text>
  <text x="0" y="34" text-anchor="middle" font-family="Pop" font-weight="800" font-size="50" fill="#2b2f3a">${esc(big)}</text></g>`;
}
function accountPanel(x, y, s, held) {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-196" y="-96" width="400" height="200" rx="18" fill="#000" opacity=".22"/>
  <rect x="-200" y="-100" width="400" height="200" rx="18" fill="#fff"/>
  <text x="-176" y="-60" font-family="Pop" font-weight="800" font-size="20" fill="#2453b8">TU CUENTA</text>
  <text x="-176" y="-14" font-family="Pop" font-weight="600" font-size="18" fill="#666">Saldo</text>
  <text x="176" y="-14" text-anchor="end" font-family="Pop" font-weight="800" font-size="30" fill="#2b2f3a">$1.000</text>
  <rect x="-176" y="12" width="352" height="26" rx="13" fill="#3ddc84"/>
  <rect x="${176 - 352 * .45 * held}" y="12" width="${352 * .45 * held}" height="26" rx="13" fill="#ffd166"/>
  ${held > .5 ? `<text x="176" y="74" text-anchor="end" font-family="Pop" font-weight="700" font-size="18" fill="#b7791f" opacity="${(held - .5) * 2}">$450 apartados</text>${padlock(-150, 66, (held - .5) * 2 * .7)}` : ''}</g>`;
}
function phone(x, y, s, o = {}) {
  const { glow = 0, rot = 0 } = o;
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})">
  ${glow > 0 ? `<rect x="-36" y="-64" width="72" height="128" rx="18" fill="#ffd166" opacity="${glow * .55}"/>` : ''}
  <rect x="-28" y="-56" width="56" height="112" rx="12" fill="#1d1d24"/><rect x="-23" y="-48" width="46" height="94" rx="6" fill="#dfe9ff"/>
  ${card(0, -12, 40, { id: 'ph' + Math.round(x), rot: 0 })}<circle cx="0" cy="30" r="7" fill="#3ddc84"/></g>`;
}
function callout(x, y, s, label, value, strike = 0, color = '#2b2f3a') {
  if (s <= 0) return '';
  return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-104" y="-50" width="208" height="100" rx="16" fill="#000" opacity=".22"/>
  <rect x="-108" y="-54" width="208" height="100" rx="16" fill="#fff"/>
  <text x="-4" y="-22" text-anchor="middle" font-family="Pop" font-weight="700" font-size="16" fill="#888">${esc(label)}</text>
  <text x="-4" y="22" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="30" fill="${color}">${esc(value)}</text>
  ${strike > 0 ? `<line x1="-84" y1="12" x2="${-84 + 160 * strike}" y2="12" stroke="#e63946" stroke-width="7" stroke-linecap="round"/>` : ''}</g>`;
}
function bgOffice() {
  const cols = ['#e4572e', '#2e86ab', '#76b041', '#ffc914', '#a23b72', '#29a19c'];
  return `<rect x="-200" y="-200" width="976" height="900" fill="#eef4f1"/><rect x="-200" y="470" width="976" height="230" fill="#bfe3d6"/>
  <rect x="-200" y="462" width="976" height="10" fill="#9fcfbe"/>
  ${[330, 430].map((yy, r) => `<rect x="300" y="${yy}" width="250" height="10" rx="3" fill="#8a5a3c"/>` + R(8).map(i => `<rect x="${306 + i * 30}" y="${yy - 62 + (i % 3) * 6}" width="24" height="${62 - (i % 3) * 6}" rx="3" fill="${cols[(i + r * 2) % 6]}"/>`).join('')).join('')}
  <g transform="translate(130,330)"><rect x="-70" y="-48" width="140" height="96" fill="#f8fbff" stroke="#c9d6e3" stroke-width="4"/>
  ${[[-50, 20], [-30, 0], [-10, -10], [10, 8], [30, -26]].map(([a, b], i) => `<rect x="${a}" y="${b}" width="14" height="${36 - b}" fill="${['#2e86ab', '#76b041', '#e4572e', '#ffc914', '#a23b72'][i]}"/>`).join('')}</g>
  <rect x="-200" y="700" width="976" height="600" fill="#9aa3ad"/>${R(8).map(i => `<line x1="${-200 + i * 140}" y1="700" x2="${-260 + i * 160}" y2="1100" stroke="#8a929b" stroke-width="3"/>`).join('')}`;
}
function desk() {
  return `<rect x="20" y="700" width="420" height="230" fill="#f4f1ea"/><rect x="8" y="684" width="444" height="24" rx="6" fill="#d9d2bf"/>
  <rect x="20" y="708" width="420" height="8" fill="#000" opacity=".1"/><rect x="190" y="760" width="80" height="12" rx="4" fill="#c9c2ae"/>`;
}
function bgMap(lt = 0) {
  return `<rect x="-200" y="-200" width="976" height="1424" fill="#1c2541"/>
  ${R(15).map(r => R(10).map(c => `<circle cx="${-30 + c * 70}" cy="${60 + r * 70}" r="2.5" fill="#3a506b"/>`).join('')).join('')}
  <path d="M-40,560 C40,500 120,540 160,600 S260,700 200,760 S60,820 -40,780 Z" fill="#24335a"/><path d="M380,300 C460,260 600,300 620,380 S560,520 480,500 S360,380 380,300 Z" fill="#24335a"/>`;
}
function bgStreet() {
  return `<rect x="-200" y="-200" width="976" height="900" fill="url(#sky)"/>
  ${[[-60, 300, 150], [80, 380, 120], [190, 260, 140], [320, 340, 130], [440, 280, 170]].map(([bx, by, bw], j) => `<rect x="${bx}" y="${by}" width="${bw}" height="${700 - by}" fill="${j % 2 ? '#2a2347' : '#332a55'}"/>` +
    R(10).map(k => `<rect x="${bx + 16 + (k % 3) * 40}" y="${by + 24 + Math.floor(k / 3) * 56}" width="18" height="26" fill="${(k + j) % 4 ? '#ffd166' : '#4a3f75'}" opacity=".85"/>`).join('')).join('')}
  <rect x="-200" y="700" width="976" height="600" fill="#6b6478"/><rect x="-200" y="690" width="976" height="16" fill="#8b8498"/>
  ${R(9).map(i => `<line x1="${-200 + i * 120}" y1="706" x2="${-240 + i * 130}" y2="1100" stroke="#5c5669" stroke-width="3"/>`).join('')}`;
}
