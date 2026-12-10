// Personajes 2D vectoriales (SVG) semi-realistas, plano de cintura para arriba.
// Origen: centro de la base del cuello. Luz principal desde arriba a la izquierda.

export function shade(hex, k) { // k<0 oscurece, k>0 aclara
  if (!hex || hex[0] !== '#') return hex;
  const n = parseInt(hex.slice(1), 16); let r = n >> 16, g = (n >> 8) & 255, b = n & 255;
  const f = (c) => Math.round(k < 0 ? c * (1 + k) : c + (255 - c) * k);
  return '#' + [f(r), f(g), f(b)].map(x => Math.max(0, Math.min(255, x)).toString(16).padStart(2, '0')).join('');
}
const rad = (d) => d * Math.PI / 180;

// ---------- registro de degradados compartidos (se vacía en cada frame) ----------
const DEFS = new Map();
let NOW = 0; export function setNow(t) { NOW = t; }
export function addDef(id, d) { if (!DEFS.has(id)) DEFS.set(id, d); }
export function takeDefs() { const s = [...DEFS.values()].join(''); DEFS.clear(); return s; }
// degradado lineal de luz (claro arriba-izq -> oscuro abajo-der)
function lg(c, k1 = 0.16, k2 = -0.2, dir = 'diag') {
  const id = 'L' + dir + c.slice(1) + Math.round(k1 * 100) + Math.round(k2 * 100);
  if (!DEFS.has(id)) {
    const [x1, y1, x2, y2] = dir === 'v' ? [0, 0, 0, 1] : dir === 'h' ? [0, 0, 1, 0] : [0.1, 0, 0.9, 1];
    DEFS.set(id, `<linearGradient id="${id}" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"><stop offset="0" stop-color="${shade(c, k1)}"/><stop offset=".55" stop-color="${c}"/><stop offset="1" stop-color="${shade(c, k2)}"/></linearGradient>`);
  }
  return `url(#${id})`;
}
function rg(c, k1 = 0.25, k2 = -0.35) { // radial: centro claro
  const id = 'R' + c.slice(1) + Math.round(k1 * 100) + Math.round(k2 * 100);
  if (!DEFS.has(id)) DEFS.set(id, `<radialGradient id="${id}" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="${shade(c, k1)}"/><stop offset=".6" stop-color="${c}"/><stop offset="1" stop-color="${shade(c, k2)}"/></radialGradient>`);
  return `url(#${id})`;
}
function softShadowDef() {
  if (!DEFS.has('dsh')) DEFS.set('dsh', `<filter id="dsh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="10" dy="14" stdDeviation="14" flood-color="#1a0a1a" flood-opacity=".35"/></filter><filter id="blur3"><feGaussianBlur stdDeviation="3"/></filter><filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter>`);
}

// ---------- brazo: hombro -> codo -> mano (con volumen) ----------
function limb(x1, y1, x2, y2, w, c) {
  const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
  const off = w * 0.18; // brillo hacia la luz (izquierda/arriba)
  const sx = nx < 0 || (nx === 0 && ny < 0) ? 1 : -1;
  return `<path d="M${x1},${y1} L${x2},${y2}" stroke="${shade(c, -0.28)}" stroke-width="${w + 6}" stroke-linecap="round"/>` +
    `<path d="M${x1},${y1} L${x2},${y2}" stroke="${shade(c, -0.08)}" stroke-width="${w}" stroke-linecap="round"/>` +
    `<path d="M${x1 + nx * off * sx},${y1 + ny * off * sx} L${x2 + nx * off * sx},${y2 + ny * off * sx}" stroke="${c}" stroke-width="${w * 0.62}" stroke-linecap="round"/>` +
    `<path d="M${x1 + nx * off * 2 * sx},${y1 + ny * off * 2 * sx} L${x2 + nx * off * 2 * sx},${y2 + ny * off * 2 * sx}" stroke="${shade(c, 0.22)}" stroke-width="${w * 0.18}" stroke-linecap="round" opacity=".55"/>`;
}
function arm(sx, sy, a1, a2, o, side) {
  const L1 = 132, L2 = 122;
  const ex = sx + Math.sin(rad(a1)) * L1, ey = sy + Math.cos(rad(a1)) * L1;
  const a = a1 + a2;
  const hx = ex + Math.sin(rad(a)) * L2, hy = ey + Math.cos(rad(a)) * L2;
  const sl = o.sleeve || o.top;
  const bare = o.longSleeve === false;
  let s = limb(sx, sy, ex, ey, 52, sl);
  if (bare) {
    s += limb(ex, ey, hx, hy, 40, o.skin);
    s += `<path d="M${sx},${sy} L${sx + (ex - sx) * 0.45},${sy + (ey - sy) * 0.45}" stroke="${shade(sl, -0.05)}" stroke-width="58" stroke-linecap="round"/>`;
    s += limb(sx + (ex - sx) * 0.45, sy + (ey - sy) * 0.45, ex, ey, 44, o.skin);
  } else {
    s += limb(ex, ey, hx, hy, 44, sl);
    // pliegue del codo y puño
    s += `<path d="M${ex - 14},${ey - 4} q14,10 28,0" stroke="${shade(sl, -0.3)}" stroke-width="3" fill="none" opacity=".6" transform="rotate(${-a1} ${ex} ${ey})"/>`;
    const cx = ex + (hx - ex) * 0.84, cy = ey + (hy - ey) * 0.84;
    s += `<g transform="translate(${cx},${cy}) rotate(${-a})"><rect x="-25" y="-10" width="50" height="22" rx="9" fill="${shade(sl, -0.12)}"/><rect x="-25" y="-10" width="50" height="6" rx="3" fill="${shade(sl, 0.12)}" opacity=".7"/></g>`;
  }
  s += hand(hx, hy, a, o.skin, side, o.handPose);
  return s;
}
function hand(x, y, ang, skin, side, pose) {
  const d = shade(skin, -0.25), fill = lg(skin, 0.12, -0.18);
  let s = `<g transform="translate(${x},${y}) rotate(${-ang})">`;
  if (pose === 'fist') {
    s += `<rect x="-23" y="-6" width="46" height="42" rx="17" fill="${fill}" stroke="${d}" stroke-width="2"/>`;
    for (let i = 0; i < 3; i++) s += `<path d="M${-13 + i * 13},30 v-8" stroke="${d}" stroke-width="2" stroke-linecap="round"/>`;
  } else {
    // palma + dedos separados
    s += `<path d="M-21,-6 C-24,14 -22,30 -18,40 L18,40 C22,28 23,12 21,-6 Z" fill="${fill}" stroke="${d}" stroke-width="2"/>`;
    [[-14, 52, 7], [-4, 58, 7.5], [6, 57, 7.5], [15, 50, 6.5]].forEach(([fx, fy, fw]) => {
      s += `<path d="M${fx},34 L${fx * 1.05},${fy}" stroke="${d}" stroke-width="${fw * 2 + 3}" stroke-linecap="round"/><path d="M${fx},34 L${fx * 1.05},${fy}" stroke="${skin}" stroke-width="${fw * 2}" stroke-linecap="round"/><ellipse cx="${fx * 1.05}" cy="${fy + 2}" rx="${fw * 0.55}" ry="${fw * 0.4}" fill="${shade(skin, 0.25)}" opacity=".6"/>`;
    });
    s += `<path d="M${side * 19},2 C${side * 36},10 ${side * 38},26 ${side * 28},34" fill="none" stroke="${d}" stroke-width="15" stroke-linecap="round"/><path d="M${side * 19},2 C${side * 36},10 ${side * 38},26 ${side * 28},34" fill="none" stroke="${skin}" stroke-width="12" stroke-linecap="round"/>`;
    s += `<path d="M-14,16 q14,6 28,0" stroke="${d}" stroke-width="1.6" fill="none" opacity=".5"/>`;
  }
  return s + '</g>';
}

// ---------- ojos ----------
let uid = 0;
function eye(x, y, o, blink, look, side) {
  const id = 'e' + (uid++ % 100000);
  const ry = 10.5 * (1 - blink);
  const skin = o.skin, iris = o.iris || '#6B4226';
  const irisId = 'I' + iris.slice(1);
  if (!DEFS.has(irisId)) DEFS.set(irisId, `<radialGradient id="${irisId}" cx=".5" cy=".55" r=".5"><stop offset="0" stop-color="${shade(iris, 0.35)}"/><stop offset=".55" stop-color="${iris}"/><stop offset=".9" stop-color="${shade(iris, -0.45)}"/><stop offset="1" stop-color="#1a0f0a"/></radialGradient>`);
  if (!DEFS.has('sclera')) DEFS.set('sclera', `<radialGradient id="sclera" cx=".5" cy=".4" r=".6"><stop offset=".55" stop-color="#FFFDFA"/><stop offset="1" stop-color="#D9CCC4"/></radialGradient>`);
  let s = '';
  // sombra de cuenca / párpado superior
  s += `<ellipse cx="${x}" cy="${y - 6}" rx="22" ry="15" fill="${shade(skin, -0.12)}" opacity=".55"/>`;
  s += `<clipPath id="${id}"><path d="M${x - 17},${y} Q${x - 4},${y - ry - 3} ${x + 17},${y - 1} Q${x + 4},${y + ry + 1} ${x - 17},${y} Z"/></clipPath>`;
  s += `<path d="M${x - 17},${y} Q${x - 4},${y - ry - 3} ${x + 17},${y - 1} Q${x + 4},${y + ry + 1} ${x - 17},${y} Z" fill="url(#sclera)"/>`;
  if (blink < 0.9) {
    const ix = x + look[0], iy = y + look[1] + 1;
    s += `<g clip-path="url(#${id})"><circle cx="${ix}" cy="${iy}" r="9" fill="url(#${irisId})"/><circle cx="${ix}" cy="${iy}" r="4.2" fill="#0d0806"/><circle cx="${ix + 3.2}" cy="${iy - 3.4}" r="2.6" fill="#fff"/><circle cx="${ix - 3}" cy="${iy + 3.6}" r="1.2" fill="#fff" opacity=".7"/><rect x="${x - 20}" y="${y - ry - 4}" width="40" height="6" fill="#000" opacity=".18"/></g>`;
  }
  // párpado, pliegue y pestañas
  s += `<path d="M${x - 18},${y + 1} Q${x - 4},${y - ry - 4.5} ${x + 18},${y - 1.5}" fill="none" stroke="#24140e" stroke-width="4" stroke-linecap="round"/>`;
  s += `<path d="M${x - 15},${y - ry - 5} Q${x},${y - ry - 11} ${x + 15},${y - ry - 6}" fill="none" stroke="${shade(skin, -0.3)}" stroke-width="2" opacity=".55"/>`;
  if (o.lashes) s += `<path d="M${x + side * 16},${y - 2} l${side * 6},-5 M${x + side * 11},${y - ry - 1} l${side * 4},-6 M${x + side * 5},${y - ry - 3} l${side * 2},-6" stroke="#24140e" stroke-width="2.2" stroke-linecap="round"/>`;
  s += `<path d="M${x - 13},${y + ry * 0.6 + 4} Q${x},${y + ry + 6} ${x + 13},${y + ry * 0.6 + 4}" fill="none" stroke="${shade(skin, -0.3)}" stroke-width="1.6" opacity=".5"/>`;
  return s;
}
// ---------- boca ----------
function mouth(o, kind, talk) {
  const lip = o.lip || shade(o.skin, -0.32), lipL = shade(lip, 0.2), y = -58;
  if (kind === 'open' || talk > 0.05) {
    const h = kind === 'open' ? 20 : 4 + talk * 12;
    return `<path d="M-19,${y} Q0,${y - 5} 19,${y} Q13,${y + h + 2} 0,${y + h + 4} Q-13,${y + h + 2} -19,${y} Z" fill="#4A1414"/><path d="M-13,${y + 0.5} Q0,${y - 2} 13,${y + 0.5} L12,${y + 5} Q0,${y + 3} -12,${y + 5} Z" fill="#F8F4EE"/><path d="M-8,${y + h} Q0,${y + h - 6} 8,${y + h} Q0,${y + h + 2} -8,${y + h} Z" fill="#C0505A"/><path d="M-19,${y} Q-9,${y - 6} 0,${y - 3} Q9,${y - 6} 19,${y}" fill="none" stroke="${lip}" stroke-width="3.4" stroke-linecap="round"/><path d="M-12,${y + h + 5} Q0,${y + h + 9} 12,${y + h + 5}" fill="none" stroke="${lipL}" stroke-width="3" stroke-linecap="round" opacity=".8"/>`;
  }
  if (kind === 'frown') return `<path d="M-16,${y + 4} Q0,${y - 7} 16,${y + 4}" fill="none" stroke="${lip}" stroke-width="4" stroke-linecap="round"/><path d="M-9,${y + 8} Q0,${y + 11} 9,${y + 8}" fill="none" stroke="${lipL}" stroke-width="3" stroke-linecap="round" opacity=".6"/>`;
  if (kind === 'neutral') return `<path d="M-15,${y} Q-7,${y - 3} 0,${y - 1} Q7,${y - 3} 15,${y}" fill="none" stroke="${lip}" stroke-width="3.6" stroke-linecap="round"/><path d="M-10,${y + 6} Q0,${y + 10} 10,${y + 6}" fill="none" stroke="${lipL}" stroke-width="3.4" stroke-linecap="round" opacity=".7"/>`;
  return `<path d="M-20,${y - 3} Q0,${y + 13} 20,${y - 3} Q0,${y + 6} -20,${y - 3} Z" fill="${shade(lip, -0.1)}"/><path d="M-20,${y - 3} Q0,${y + 13} 20,${y - 3}" fill="none" stroke="${lip}" stroke-width="3.6" stroke-linecap="round"/><path d="M-10,${y + 10} Q0,${y + 14} 10,${y + 10}" fill="none" stroke="${lipL}" stroke-width="3" stroke-linecap="round" opacity=".7"/><path d="M-22,${y - 5} q-3,1 -4,5 M22,${y - 5} q3,1 4,5" stroke="${shade(o.skin, -0.28)}" stroke-width="2" stroke-linecap="round" fill="none"/>`;
}

// ---------- cabello ----------
function strands(paths, c) { return paths.map(p => `<path d="${p}" fill="none" stroke="${shade(c, 0.22)}" stroke-width="3" stroke-linecap="round" opacity=".5"/>`).join('') + paths.map(p => `<path d="${p}" fill="none" stroke="${shade(c, -0.35)}" stroke-width="2" stroke-linecap="round" opacity=".45" transform="translate(6,4)"/>`).join(''); }
function hairBack(o) {
  const h = o.hair, d = shade(h, -0.25);
  if (o.hairStyle === 'long') return `<path d="M-86,-140 C-100,-60 -104,10 -116,76 C-60,100 60,100 116,76 C104,10 100,-60 86,-140 C72,-232 -72,-232 -86,-140 Z" fill="${lg(d, 0.1, -0.25, 'h')}"/>` + strands(['M-80,-100 C-90,-40 -92,10 -100,60', 'M-66,-80 C-72,-20 -74,20 -80,70', 'M80,-100 C90,-40 92,10 100,60', 'M66,-80 C72,-20 74,20 80,70'], d);
  if (o.hairStyle === 'bun') return `<circle cx="0" cy="-222" r="36" fill="${rg(h, 0.15, -0.3)}"/>` + strands(['M-20,-240 C-6,-252 14,-250 24,-236', 'M-26,-222 C-10,-236 16,-234 28,-218'], h);
  return '';
}
function hairFront(o) {
  const h = o.hair, d = shade(h, -0.22), fill = lg(h, 0.14, -0.25);
  switch (o.hairStyle) {
    case 'short':
      return `<path d="M-76,-126 C-86,-192 -42,-230 6,-224 C58,-222 88,-188 77,-124 C71,-150 64,-170 44,-178 C20,-162 -20,-168 -46,-172 C-62,-162 -70,-146 -76,-126 Z" fill="${fill}"/>` + strands(['M-50,-196 C-26,-212 10,-214 40,-204', 'M-58,-176 C-36,-196 0,-200 30,-192', 'M20,-210 C44,-204 64,-188 70,-166']) + `<path d="M-76,-126 L-73,-100 L-66,-100 L-64,-138 Z M76,-126 L73,-100 L66,-100 L64,-138 Z" fill="${d}"/>`;
    case 'curly': {
      let s = `<path d="M-78,-122 C-90,-196 -40,-232 4,-226 C56,-224 92,-192 78,-120 C70,-150 56,-168 30,-174 C0,-166 -36,-170 -58,-160 C-68,-150 -74,-138 -78,-122 Z" fill="${lg(h, 0.1, -0.3)}"/>`;
      const pts = [[-70, -150], [-58, -180], [-36, -202], [-8, -214], [22, -210], [48, -196], [66, -172], [74, -144], [-44, -176], [-14, -190], [16, -188], [42, -174], [-60, -130], [70, -124]];
      pts.forEach(([x, y], i) => { const r = 17 + (i % 3) * 2; s += `<circle cx="${x}" cy="${y}" r="${r}" fill="${rg(h, 0.18, -0.35)}"/><path d="M${x - r * 0.5},${y - r * 0.2} q${r * 0.4},${-r * 0.6} ${r},${-r * 0.1}" stroke="${shade(h, 0.35)}" stroke-width="2.5" fill="none" opacity=".45" stroke-linecap="round"/>`; });
      return s;
    }
    case 'long':
      return `<path d="M-82,-118 C-92,-202 -30,-234 10,-226 C72,-222 94,-182 84,-116 C76,-150 62,-178 30,-188 C10,-160 -40,-150 -70,-150 C-76,-140 -80,-130 -82,-118 Z" fill="${fill}"/>` + strands(['M-40,-206 C-10,-220 30,-218 60,-200', 'M26,-188 C50,-180 70,-160 78,-130', 'M-60,-160 C-40,-176 -10,-180 20,-176']);
    case 'bun':
      return `<path d="M-77,-122 C-84,-198 -30,-224 0,-222 C40,-224 86,-198 77,-122 C71,-160 40,-184 0,-182 C-40,-184 -71,-160 -77,-122 Z" fill="${fill}"/>` + strands(['M-50,-190 C-20,-206 20,-206 52,-192', 'M-66,-160 C-40,-186 0,-192 30,-188']);
    case 'bald':
      return `<path d="M-77,-118 C-79,-150 -71,-162 -64,-150 L-62,-108 Z M77,-118 C79,-150 71,-162 64,-150 L62,-108 Z" fill="${fill}"/>`;
    default: return '';
  }
  function strands(p) { return p.map(x => `<path d="${x}" fill="none" stroke="${shade(h, 0.25)}" stroke-width="3" stroke-linecap="round" opacity=".45"/>`).join('') + p.map(x => `<path d="${x}" fill="none" stroke="${shade(h, -0.4)}" stroke-width="2" stroke-linecap="round" opacity=".4" transform="translate(4,8)"/>`).join(''); }
}

// ---------- torso / ropa ----------
function torso(o) {
  const c = o.top, d = shade(c, -0.18), dd = shade(c, -0.32);
  let s = '';
  s += `<path d="M-150,62 C-150,22 -120,6 -60,0 L60,0 C120,6 150,22 150,62 L156,440 L-156,440 Z" fill="${lg(c, 0.14, -0.22)}"/>`;
  // sombra lateral y pliegues
  s += `<path d="M40,0 C120,6 150,22 150,62 L156,440 L70,440 C90,300 96,160 40,0 Z" fill="${dd}" opacity=".35"/>`;
  s += `<path d="M-110,80 C-96,160 -100,260 -116,360 M-70,120 C-60,200 -64,300 -80,400 M96,90 C88,180 92,280 104,380" fill="none" stroke="${dd}" stroke-width="4" opacity=".28" stroke-linecap="round"/>`;
  s += `<path d="M-136,40 C-120,20 -80,8 -40,6" fill="none" stroke="${shade(c, 0.3)}" stroke-width="6" opacity=".5" stroke-linecap="round"/>`;
  if (o.outfit === 'hoodie') {
    s += `<path d="M-64,2 C-42,44 42,44 64,2 C40,26 -40,26 -64,2 Z" fill="${dd}"/><path d="M-64,2 C-80,-6 -84,-20 -70,-30 M64,2 C80,-6 84,-20 70,-30" fill="none" stroke="${d}" stroke-width="14" stroke-linecap="round"/>`;
    s += `<path d="M-18,32 L-22,124 M18,32 L22,124" stroke="#f4f0ea" stroke-width="4.5" stroke-linecap="round"/><circle cx="-22" cy="128" r="5" fill="#ddd"/><circle cx="22" cy="128" r="5" fill="#ddd"/>`;
    s += `<path d="M-74,256 L74,256 L84,340 L-84,340 Z" fill="${d}" opacity=".65"/><path d="M-74,256 L74,256" stroke="${dd}" stroke-width="3" opacity=".6"/>`;
  } else if (o.outfit === 'shirt') {
    s += `<path d="M-36,0 L0,48 L36,0 L24,-8 L0,30 L-24,-8 Z" fill="${shade(c, 0.3)}"/><path d="M-36,0 L0,48 L-10,58 L-48,14 Z M36,0 L0,48 L10,58 L48,14 Z" fill="${shade(c, 0.06)}" stroke="${dd}" stroke-width="2"/>`;
    s += `<path d="M0,48 L0,440" stroke="${dd}" stroke-width="3"/><path d="M6,48 L6,440" stroke="${shade(c, 0.2)}" stroke-width="2" opacity=".5"/>`;
    for (let i = 0; i < 5; i++) s += `<circle cx="10" cy="${84 + i * 68}" r="5" fill="${shade(c, 0.45)}" stroke="${dd}" stroke-width="1.5"/>`;
    s += `<path d="M-120,120 h50 v40 h-50 Z" fill="none" stroke="${dd}" stroke-width="3" opacity=".45"/>`;
  } else if (o.outfit === 'blouse') {
    s += `<path d="M-52,0 C-32,54 32,54 52,0" fill="${lg(o.skin, 0.08, -0.12)}"/>`;
    s += `<path d="M-52,0 C-32,54 32,54 52,0" fill="none" stroke="${o.trim || '#F2C230'}" stroke-width="10"/>`;
    for (let i = -3; i <= 3; i++) { const yy = 40 - Math.abs(i) * 7 + 6; s += `<circle cx="${i * 15}" cy="${yy}" r="6" fill="${['#E8365D', '#3DB8A0', '#F2A33A'][(i + 6) % 3]}"/><circle cx="${i * 15 - 2}" cy="${yy - 2}" r="2" fill="#fff" opacity=".6"/>`; }
    // bordado
    for (let i = 0; i < 6; i++) s += `<path d="M${-110 + i * 44},300 l10,-14 l10,14 l10,-14" fill="none" stroke="${['#F2C230', '#E8365D', '#3DB8A0'][i % 3]}" stroke-width="5"/>`;
  } else if (o.outfit === 'shawl') {
    const sh = o.shawl || '#3DA07A';
    s += `<path d="M-150,62 C-140,10 -60,-2 0,40 C60,-2 140,10 150,62 L156,210 C80,160 -80,160 -156,210 Z" fill="${lg(sh, 0.15, -0.2)}"/>`;
    for (let i = 0; i < 6; i++) s += `<path d="M${-140 + i * 6},${70 + i * 20} C-60,${60 + i * 20} 60,${60 + i * 20} ${140 - i * 6},${70 + i * 20}" fill="none" stroke="${shade(sh, i % 2 ? 0.2 : -0.2)}" stroke-width="2.5" opacity=".3"/>`;
    for (let i = 0; i < 11; i++) s += `<path d="M${-130 + i * 26},${186 - Math.sin(i / 10 * Math.PI) * 32} v24" stroke="${shade(sh, -0.3)}" stroke-width="4" stroke-linecap="round"/>`;
  } else if (o.outfit === 'toga') {
    s += `<path d="M-150,62 C-120,20 -40,0 30,0 L150,62 L156,190 C60,210 -40,310 -156,440 L-156,140 Z" fill="${shade(c, 0.1)}" opacity=".9"/>`;
    s += `<path d="M30,0 C-20,120 -90,260 -150,370" fill="none" stroke="${shade(o.trim || '#7A2A8C', -0.2)}" stroke-width="26"/><path d="M30,0 C-20,120 -90,260 -150,370" fill="none" stroke="${o.trim || '#7A2A8C'}" stroke-width="18"/>`;
    s += `<path d="M-40,40 C-20,90 0,120 20,150 M-80,120 C-50,170 -30,210 -10,240 M-120,200 C-90,250 -70,290 -50,320 M60,60 C40,120 20,170 0,200" fill="none" stroke="${dd}" stroke-width="4" opacity=".35" stroke-linecap="round"/>`;
  } else if (o.outfit === 'robe') {
    const tr = o.trim || '#F2C230';
    s += `<path d="M-48,0 L0,62 L48,0 Z" fill="${lg(o.skin, 0.06, -0.15)}"/>`;
    s += `<path d="M-48,0 L0,62 L0,440 M48,0 L0,62" fill="none" stroke="${shade(tr, -0.3)}" stroke-width="16"/><path d="M-48,0 L0,62 L0,440 M48,0 L0,62" fill="none" stroke="${tr}" stroke-width="10"/>`;
    for (let i = 0; i < 6; i++) s += `<circle cx="0" cy="${110 + i * 55}" r="5" fill="${shade(tr, 0.4)}"/>`;
    s += `<path d="M-156,236 L156,236" stroke="${shade(tr, -0.3)}" stroke-width="20" opacity=".9"/><path d="M-156,232 L156,232" stroke="${tr}" stroke-width="10"/>`;
  } else if (o.outfit === 'tunic') {
    const tr = o.trim || '#5a3a24';
    s += `<path d="M-42,0 C-22,34 22,34 42,0" fill="${lg(o.skin, 0.06, -0.15)}"/><path d="M-42,0 C-22,34 22,34 42,0" fill="none" stroke="${dd}" stroke-width="4"/>`;
    s += `<path d="M-156,246 C-60,256 60,256 156,246" stroke="${shade(tr, -0.2)}" stroke-width="22" fill="none"/><path d="M-156,242 C-60,252 60,252 156,242" stroke="${tr}" stroke-width="10" fill="none" opacity=".8"/>`;
  } else if (o.outfit === 'armor') {
    s += `<path d="M-124,40 L124,40 L114,310 L-114,310 Z" fill="${lg('#A7ADB7', 0.3, -0.3)}"/><path d="M-124,40 L124,40 L114,310 L-114,310 Z" fill="none" stroke="#5E646E" stroke-width="5"/>`;
    for (let i = 0; i < 4; i++) s += `<path d="M-116,${100 + i * 52} L116,${100 + i * 52}" stroke="#6E747E" stroke-width="5"/><path d="M-116,${104 + i * 52} L116,${104 + i * 52}" stroke="#E0E4EA" stroke-width="2" opacity=".6"/>`;
    s += `<path d="M-90,60 C-80,140 -82,220 -92,290" stroke="#fff" stroke-width="8" opacity=".25" fill="none" stroke-linecap="round"/>`;
  }
  if (o.cape) s += `<path d="M-150,62 C-150,20 -120,6 -80,2 L-100,60 L-162,440 Z M150,62 C150,20 120,6 80,2 L100,60 L162,440 Z" fill="${lg(o.cape, 0.12, -0.25)}"/>`;
  return s;
}

// ---------- accesorios de cabeza ----------
export function headwear(o) {
  const w = o.hat;
  if (w === 'crown' || w === 'darkcrown') {
    const g = w === 'darkcrown' ? '#B8923A' : '#F4C430', gd = shade(g, -0.3), gem = w === 'darkcrown' ? '#C0182A' : '#2FA3E0';
    return `<g transform="translate(0,-204)"><path d="M-62,20 L-66,-40 L-36,-6 L-18,-52 L0,-10 L18,-52 L36,-6 L66,-40 L62,20 Z" fill="${lg(g, 0.35, -0.3)}" stroke="${gd}" stroke-width="3"/><path d="M-58,10 L-60,-26 M-14,-36 L-4,-14" stroke="#fff" stroke-width="3" opacity=".5"/><rect x="-64" y="4" width="128" height="20" rx="4" fill="${lg(gd, 0.3, -0.2, 'v')}"/>${[-40, 0, 40].map(x => `<circle cx="${x}" cy="14" r="7.5" fill="${rg(gem, 0.4, -0.4)}"/><circle cx="${x - 2.5}" cy="11.5" r="2.2" fill="#fff" opacity=".85"/>`).join('')}${[-66, -18, 18, 66].map(x => `<circle cx="${x}" cy="${x === -66 || x === 66 ? -42 : -54}" r="6.5" fill="${rg(g, 0.4, -0.3)}"/>`).join('')}</g>`;
  }
  const leaves = (c1, c2) => `<g transform="translate(0,-186)">${Array.from({ length: 9 }, (_, i) => { const a = -150 + i * 15; const x = Math.cos(rad(a)) * 82, y = Math.sin(rad(a)) * 40; return `<ellipse cx="${x}" cy="${y}" rx="17" ry="7.5" transform="rotate(${a + 90} ${x} ${y})" fill="${i % 2 ? c1 : c2}" stroke="${shade(c2, -0.3)}" stroke-width="1.5"/><ellipse cx="${-x}" cy="${y}" rx="17" ry="7.5" transform="rotate(${-a - 90} ${-x} ${y})" fill="${i % 2 ? c2 : c1}" stroke="${shade(c2, -0.3)}" stroke-width="1.5"/>`; }).join('')}</g>`;
  if (w === 'laurel') return leaves('#7FB04A', '#5E9E3A');
  if (w === 'goldlaurel') return leaves('#F7D04A', '#D9A520');
  if (w === 'helmet') return `<path d="M-86,-128 C-92,-222 92,-222 86,-128 L86,-110 L-86,-110 Z" fill="${lg('#A7ADB7', 0.35, -0.3)}" stroke="#5E646E" stroke-width="4"/><path d="M-60,-190 C-40,-206 -10,-210 10,-208" stroke="#fff" stroke-width="6" opacity=".4" fill="none" stroke-linecap="round"/><path d="M-86,-118 H86" stroke="#6E747E" stroke-width="6"/><path d="M-12,-200 L-62,-264 C-20,-252 20,-252 62,-264 L12,-200 Z" fill="${lg('#C0303A', 0.2, -0.3)}"/>`;
  if (w === 'veil') { const v = o.veilColor || '#DDE8F8'; return `<path d="M-94,-150 C-102,-242 102,-242 94,-150 L112,62 C62,42 62,-60 76,-140 C40,-178 -40,-178 -76,-140 C-62,-60 -62,42 -112,62 Z" fill="${lg(v, 0.2, -0.25)}"/><path d="M-94,-150 C-102,-242 102,-242 94,-150" fill="none" stroke="${shade(v, 0.35)}" stroke-width="6"/><path d="M-80,-120 C-86,-60 -90,0 -100,50 M84,-110 C90,-50 92,0 100,44" stroke="${shade(v, -0.3)}" stroke-width="4" fill="none" opacity=".5"/>`; }
  if (w === 'headcloth') { const v = o.veilColor || '#C9A27A'; return `<path d="M-92,-140 C-98,-238 98,-238 92,-140 L106,22 C72,12 72,-60 78,-130 C40,-172 -40,-172 -78,-130 C-72,-60 -72,12 -106,22 Z" fill="${lg(v, 0.2, -0.25)}"/><path d="M-84,-152 C-40,-178 40,-178 84,-152" fill="none" stroke="#6E4428" stroke-width="12"/><path d="M-84,-152 C-40,-178 40,-178 84,-152" fill="none" stroke="#A8784A" stroke-width="4"/>`; }
  return '';
}
function veilBack(o) {
  if (o.hat === 'veil' || o.hat === 'headcloth') return `<path d="M-102,-120 C-122,0 -132,60 -152,130 L152,130 C132,60 122,0 102,-120 Z" fill="${shade(o.veilColor || '#DDE8F8', -0.2)}"/>`;
  return '';
}

// ---------- personaje completo ----------
// st: {t, seed, blink, talk, mouth, armL, armR, headTilt, lookX, lookY, brow, hold}
export function person(o, st = {}) {
  softShadowDef();
  const skin = o.skin, sd = shade(skin, -0.2), skinG = lg(skin, 0.12, -0.16);
  const blink = st.blink || 0, look = [st.lookX || 0, st.lookY || 0];
  const [l1, l2] = st.armL || [-6, 6], [r1, r2] = st.armR || [6, -6];
  const seed = st.seed ?? ((o.top || '').charCodeAt(2) + (o.skin || '').charCodeAt(3)); const br = Math.sin((st.t ?? NOW) * 2.1 + seed); // respiración
  const hy = br * 2.5, sh = br * 1.5;
  let s = `<g filter="url(#dsh)">`;
  s += `<g transform="translate(0,${hy})">${veilBack(o)}<g transform="rotate(${st.headTilt || 0} 0 -30)">${hairBack(o)}</g></g>`;
  s += `<g transform="translate(0,${sh}) scale(1,${1 + br * 0.006})">${torso(o)}</g>`;
  // cuello con sombra de la mandíbula
  s += `<g transform="translate(0,${hy})"><path d="M-31,-52 L-33,12 C-10,24 10,24 33,12 L31,-52 Z" fill="${skinG}"/><path d="M-31,-46 C-10,-18 10,-18 31,-46 L31,-20 C10,0 -10,0 -31,-20 Z" fill="${sd}" opacity=".75"/>`;
  if (['hoodie', 'shirt', 'tunic', 'armor'].includes(o.outfit)) s += `<path d="M-48,-2 C-30,20 30,20 48,-2" fill="none" stroke="${shade(o.top, -0.3)}" stroke-width="9" stroke-linecap="round"/>`;
  // cabeza
  s += `<g transform="rotate(${st.headTilt || 0} 0 -30)">`;
  for (const sx of [-1, 1]) s += `<ellipse cx="${sx * 75}" cy="-112" rx="14" ry="22" fill="${skinG}"/><path d="M${sx * 73},-126 q${sx * 8},10 ${sx * 2},24" fill="none" stroke="${sd}" stroke-width="4" stroke-linecap="round" opacity=".8"/>`;
  if (o.earrings) s += `<circle cx="-75" cy="-86" r="6" fill="${rg('#F2C230', 0.4, -0.3)}"/><circle cx="75" cy="-86" r="6" fill="${rg('#F2C230', 0.4, -0.3)}"/>`;
  const face = `M-72,-140 C-76,-214 76,-214 72,-140 L70,-104 C66,-64 34,-30 0,-28 C-34,-30 -66,-64 -70,-104 Z`;
  s += `<path d="${face}" fill="${skinG}"/>`;
  // volumen: sombra lateral, pómulo, frente iluminada
  s += `<path d="M34,-202 C72,-190 78,-160 72,-140 L70,-104 C66,-64 34,-30 0,-28 C40,-52 58,-92 58,-132 C58,-162 50,-188 34,-202 Z" fill="${sd}" opacity=".4"/>`;
  s += `<ellipse cx="-24" cy="-176" rx="34" ry="14" fill="#fff" opacity=".12"/><path d="M-62,-96 C-56,-74 -44,-60 -30,-52" fill="none" stroke="${sd}" stroke-width="6" opacity=".25" stroke-linecap="round"/>`;
  s += `<path d="M-14,-30 C0,-26 14,-26 24,-32" fill="none" stroke="#fff" stroke-width="4" opacity=".12" stroke-linecap="round"/>`;
  if (o.age === 'old') s += `<path d="M-50,-92 q8,10 0,22 M50,-92 q-8,10 0,22 M-30,-170 q30,-8 60,0 M-26,-160 q26,-6 52,0 M-50,-112 l-8,4 M50,-112 l8,4" fill="none" stroke="${sd}" stroke-width="2.5" stroke-linecap="round" opacity=".8"/>`;
  s += `<ellipse cx="-42" cy="-82" rx="16" ry="9" fill="#E8707A" opacity="${o.blush ?? 0.26}" filter="url(#blur3)"/><ellipse cx="42" cy="-82" rx="16" ry="9" fill="#E8707A" opacity="${o.blush ?? 0.26}" filter="url(#blur3)"/>`;
  s += eye(-30, -118, o, blink, look, -1) + eye(30, -118, o, blink, look, 1);
  // cejas con forma
  const bc = o.brows || shade(o.hair || '#2a1a12', -0.1), lift = st.brow === 'up' ? -8 : 0;
  const brow = (sx) => st.brow === 'angry'
    ? `<path d="M${sx * 52},-152 L${sx * 12},-140 L${sx * 12},-133 L${sx * 52},-144 Z" fill="${bc}"/>`
    : `<path d="M${sx * 50},${-140 + lift} Q${sx * 32},${-154 + lift} ${sx * 12},${-144 + lift} L${sx * 12},${-137 + lift} Q${sx * 32},${-146 + lift} ${sx * 50},${-135 + lift} Z" fill="${bc}"/>`;
  s += brow(-1) + brow(1);
  // nariz con volumen
  s += `<path d="M4,-128 C6,-112 12,-98 14,-88 C10,-82 2,-80 -4,-82" fill="${sd}" opacity=".35"/><path d="M-3,-122 C-4,-108 -6,-98 -4,-92" fill="none" stroke="#fff" stroke-width="3" opacity=".22" stroke-linecap="round"/>`;
  s += `<path d="M-14,-86 C-14,-78 -6,-76 0,-78 C6,-76 14,-78 14,-86" fill="none" stroke="${shade(skin, -0.32)}" stroke-width="3" stroke-linecap="round"/><ellipse cx="-6" cy="-82" rx="3.5" ry="2" fill="${shade(skin, -0.45)}" opacity=".6"/><ellipse cx="6" cy="-82" rx="3.5" ry="2" fill="${shade(skin, -0.45)}" opacity=".6"/>`;
  s += `<path d="M0,-74 v8" stroke="${sd}" stroke-width="3" opacity=".35" stroke-linecap="round"/>`;
  if (o.beard) s += `<path d="M-70,-104 C-66,-40 -30,-6 0,-4 C30,-6 66,-40 70,-104 C60,-70 40,-62 20,-66 C10,-70 -10,-70 -20,-66 C-40,-62 -60,-70 -70,-104 Z" fill="${lg(o.beard, 0.15, -0.25)}"/>` + [-40, -20, 0, 20, 40].map(x => `<path d="M${x},-50 q${x * 0.1},12 ${x * 0.05},24" stroke="${shade(o.beard, 0.25)}" stroke-width="2.5" fill="none" opacity=".5"/>`).join('');
  if (o.mustache) s += `<path d="M0,-72 C-12,-81 -32,-79 -40,-61 C-27,-68 -12,-66 0,-64 C12,-66 27,-68 40,-61 C32,-79 12,-81 0,-72 Z" fill="${lg(o.mustache, 0.2, -0.2)}"/>`;
  s += mouth(o, st.mouth || 'smile', st.talk || 0);
  s += hairFront(o) + headwear(o);
  if (o.glasses) s += `<circle cx="-30" cy="-118" r="23" fill="#fff" opacity=".08"/><circle cx="30" cy="-118" r="23" fill="#fff" opacity=".08"/><circle cx="-30" cy="-118" r="23" fill="none" stroke="#3a2a22" stroke-width="4"/><circle cx="30" cy="-118" r="23" fill="none" stroke="#3a2a22" stroke-width="4"/><path d="M-7,-121 q7,-5 14,0 M-53,-122 l-20,-4 M53,-122 l20,-4" stroke="#3a2a22" stroke-width="4" fill="none"/><path d="M-42,-132 l10,-6 M18,-132 l10,-6" stroke="#fff" stroke-width="3" opacity=".6"/>`;
  s += `</g></g>`;
  s += `<g transform="translate(0,${sh})">${arm(-122, 46, l1, l2, o, -1)}${arm(122, 46, r1, r2, o, 1)}${st.hold || ''}</g>`;
  return s + '</g>';
}

export function place(svg, x, y, sc = 1, flip = false) {
  return `<g transform="translate(${x},${y}) scale(${flip ? -sc : sc},${sc})">${svg}</g>`;
}
