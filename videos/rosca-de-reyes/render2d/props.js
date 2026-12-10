// Fondos y objetos 2D vectoriales
import { shade } from './chars.js';
export const W = 1080, H = 1920;
let n = 0; const id = (p) => p + (n++);
export const resetIds = () => { n = 0; };

export function lin(stops, x1 = 0, y1 = 0, x2 = 0, y2 = 1) {
  const i = id('g');
  return [i, `<linearGradient id="${i}" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}">${stops.map(([o, c, a]) => `<stop offset="${o}" stop-color="${c}" stop-opacity="${a ?? 1}"/>`).join('')}</linearGradient>`];
}
export function radial(stops) {
  const i = id('r');
  return [i, `<radialGradient id="${i}">${stops.map(([o, c, a]) => `<stop offset="${o}" stop-color="${c}" stop-opacity="${a ?? 1}"/>`).join('')}</radialGradient>`];
}
export function rng(seed) { return () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }; }

// ---------- papel picado ----------
export function papelPicado(y, x0 = -40, x1 = W + 40, n = 9, t = 0, sag = 40) {
  const cols = ['#E8365D', '#F2A33A', '#3DB8A0', '#7B4FC4', '#2F8FE0', '#F2D23A', '#5BBF55'];
  let s = `<path d="M${x0},${y} Q${(x0 + x1) / 2},${y + sag * 2} ${x1},${y}" fill="none" stroke="#f4efe6" stroke-width="3"/>`;
  const w = (x1 - x0) / n;
  for (let i = 0; i < n; i++) {
    const cx = x0 + w * (i + 0.5), u = (i + 0.5) / n, yy = y + 4 * sag * u * (1 - u);
    const sw = Math.sin(t * 2 + i) * 3;
    const c = cols[i % cols.length], fw = w * 0.82, fh = w * 1.0;
    s += `<g transform="translate(${cx},${yy}) rotate(${sw})"><path d="M${-fw / 2},0 H${fw / 2} V${fh * 0.8} L${fw * 0.3},${fh} L${fw * 0.1},${fh * 0.82} L${-fw * 0.1},${fh} L${-fw * 0.3},${fh * 0.82} L${-fw / 2},${fh} Z" fill="${c}"/>`;
    s += `<circle cx="0" cy="${fh * 0.38}" r="${fw * 0.14}" fill="rgba(0,0,0,.25)"/><path d="M${-fw * 0.3},${fh * 0.18} l${fw * 0.1},${fw * 0.1} M${fw * 0.3},${fh * 0.18} l${-fw * 0.1},${fw * 0.1} M${-fw * 0.25},${fh * 0.6} h${fw * 0.12} M${fw * 0.25},${fh * 0.6} h${-fw * 0.12}" stroke="rgba(0,0,0,.25)" stroke-width="${fw * 0.06}" stroke-linecap="round"/></g>`;
  }
  return s;
}
export function stringLights(y, x0 = -40, x1 = W + 40, n = 14, sag = 50, t = 0) {
  let s = `<path d="M${x0},${y} Q${(x0 + x1) / 2},${y + sag * 2} ${x1},${y}" fill="none" stroke="#3a2a2a" stroke-width="3"/>`;
  const [g, gd] = radial([[0, '#FFE9A8', 0.9], [0.4, '#FFC861', 0.35], [1, '#FFC861', 0]]);
  s = `<defs>${gd}</defs>` + s;
  for (let i = 0; i < n; i++) {
    const u = (i + 0.5) / n, x = x0 + (x1 - x0) * u, yy = y + 4 * sag * u * (1 - u) + 10;
    const fl = 0.85 + 0.15 * Math.sin(t * 5 + i * 1.7);
    s += `<circle cx="${x}" cy="${yy}" r="${34 * fl}" fill="url(#${g})"/><ellipse cx="${x}" cy="${yy}" rx="7" ry="10" fill="#FFF4CF"/>`;
  }
  return s;
}

// ---------- comedor mexicano ----------
export function diningBG(t, night = true) {
  const [g1, d1] = lin([[0, '#EF7E98'], [1, '#D65A7C']]);
  const [g2, d2] = lin([[0, '#14204A'], [1, '#3A2A6A']]);
  let s = `<defs>${d1}${d2}<filter id="plaster" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .02" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .3  0 0 0 0 .1  0 0 0 0 .15  0 0 0 .9 -.25"/></filter></defs><rect width="${W}" height="${H}" fill="url(#${g1})"/><rect width="${W}" height="1180" filter="url(#plaster)" opacity=".35"/>`;
  s += `<rect y="1120" width="${W}" height="60" fill="#000" opacity=".08"/>`;
  s += `<rect y="1180" width="${W}" height="740" fill="#F2A35C"/><rect y="1180" width="${W}" height="18" fill="#C9743A"/>`;
  for (let i = 0; i < 12; i++) s += `<rect x="${i * 96 + 6}" y="1210" width="84" height="84" rx="6" fill="${i % 2 ? '#2F8FE0' : '#F4EAD8'}" opacity=".5"/><circle cx="${i * 96 + 48}" cy="1252" r="20" fill="${i % 2 ? '#F4EAD8' : '#2F8FE0'}" opacity=".5"/>`;
  // ventana
  s += `<g transform="translate(120,420)"><rect x="-14" y="-14" width="308" height="408" rx="10" fill="#7A4A2E"/><rect width="280" height="380" fill="url(#${g2})"/>`;
  s += `<circle cx="200" cy="90" r="38" fill="#FFF3C8"/><circle cx="214" cy="80" r="34" fill="#22305A"/>`;
  for (let i = 0; i < 14; i++) { const r = rng(i + 3); s += `<circle cx="${r() * 280}" cy="${r() * 220}" r="${1.5 + r() * 2}" fill="#fff" opacity="${0.4 + 0.5 * Math.abs(Math.sin(t * 2 + i))}"/>`; }
  s += `<path d="M0,300 L40,250 L80,290 L120,240 L170,300 L220,260 L280,300 V380 H0 Z" fill="#1a1638"/><rect x="132" width="16" height="380" fill="#7A4A2E"/><rect y="182" width="280" height="16" fill="#7A4A2E"/></g>`;
  // cuadro de la virgen/ paisaje
  s += `<g transform="translate(700,470)"><rect x="-12" y="-12" width="254" height="324" rx="8" fill="#C9963A"/><rect width="230" height="300" fill="#2E6F8E"/><circle cx="115" cy="110" r="50" fill="#F2C230"/><path d="M0,210 Q60,150 115,200 Q170,150 230,200 V300 H0 Z" fill="#3E8A4A"/><path d="M0,250 Q80,210 230,250 V300 H0 Z" fill="#2E6F3A"/></g>`;
  s += papelPicado(120, -40, W + 40, 9, t, 34) + stringLights(270, -40, W + 40, 12, 40, t) + papelPicado(300, -40, W + 40, 11, t + 1, 30);
  return s;
}
export function tableFront(y = 1360, cloth = '#E84A5F') {
  let s = `<rect x="-20" y="${y}" width="${W + 40}" height="${H - y}" fill="${cloth}"/>`;
  const cols = ['#F2C230', '#2FA3E0', '#5BBF55', '#ffffff', '#7B4FC4', '#F28A2E'];
  for (let i = 0; i < 12; i++) s += `<rect x="${-20 + i * 96}" y="${y}" width="22" height="${H - y}" fill="${cols[i % cols.length]}" opacity=".85"/>`;
  for (let k = 0; k < 40; k++) s += `<rect x="-20" y="${y + 40 + k * 14}" width="${W + 40}" height="2" fill="#000" opacity=".05"/>`;
  s += `<rect x="-20" y="${y}" width="${W + 40}" height="26" fill="${shade(cloth, 0.15)}"/><rect x="-20" y="${y + 26}" width="${W + 40}" height="60" fill="rgba(0,0,0,.14)"/>`;
  for (let i = 0; i < 46; i++) s += `<path d="M${-10 + i * 24},${y + 4} l6,14 l6,-14" fill="none" stroke="#fff" stroke-width="2.5" opacity=".55"/>`;
  return s;
}

// ---------- rosca de reyes (vista 3/4) ----------
export function rosca(cx, cy, s = 1, opts = {}) {
  const rx = 300 * s, ry = 135 * s, th = 52 * s, irx = 150 * s, iry = 56 * s;
  const [gb, db] = lin([[0, '#D99448'], [1, '#B06A28']]);
  let o = `<defs>${db}</defs>`;
  o += `<ellipse cx="${cx}" cy="${cy + th + 10 * s}" rx="${rx * 1.02}" ry="${ry * 1.0}" fill="rgba(0,0,0,.22)"/>`;
  o += `<ellipse cx="${cx}" cy="${cy + th}" rx="${rx}" ry="${ry}" fill="#9A5A20"/>`;
  o += `<rect x="${cx - rx}" y="${cy}" width="${rx * 2}" height="${th}" fill="#9A5A20"/>`;
  o += `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="url(#${gb})"/>`;
  o += `<ellipse cx="${cx}" cy="${cy + 4 * s}" rx="${irx}" ry="${iry}" fill="${opts.hole || '#C93A52'}"/>`;
  o += `<path d="M${cx - irx},${cy + 4 * s} A${irx},${iry} 0 0 1 ${cx + irx},${cy + 4 * s}" fill="none" stroke="#7A4418" stroke-width="${16 * s}" opacity=".55"/>`;
  // costra horneada: zonas tostadas y brillo de huevo
  for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2, rr = (rx + irx) / 2 + Math.sin(i * 3.1) * 30 * s, x = cx + Math.cos(a) * rr, y = cy + Math.sin(a) * (ry + iry) / 2; o += `<ellipse cx="${x}" cy="${y}" rx="${34 * s}" ry="${14 * s}" fill="#8A4A18" opacity=".18" transform="rotate(${a * 57} ${x} ${y})"/>`; }
  o += `<path d="M${cx - rx * 0.92},${cy - ry * 0.1} A${rx * 0.92},${ry * 0.9} 0 0 1 ${cx + rx * 0.3},${cy - ry * 0.86}" fill="none" stroke="#FFE0A8" stroke-width="${10 * s}" opacity=".35" stroke-linecap="round"/>`;
  o += `<ellipse cx="${cx - rx * 0.4}" cy="${cy - ry * 0.55}" rx="${rx * 0.2}" ry="${ry * 0.09}" fill="#fff" opacity=".28"/>`;
  o += `<path d="M${cx - rx},${cy + 6 * s} A${rx},${ry} 0 0 0 ${cx + rx},${cy + 6 * s}" fill="none" stroke="#6E3A12" stroke-width="${6 * s}" opacity=".35"/>`;
  // tiras de azúcar y frutas
  const N = 10, cols = ['#E0283C', '#4FB848', '#F2C230', '#A0302A', '#E0283C'];
  for (let i = 0; i < N; i++) {
    const a = (i / N) * Math.PI * 2 + 0.15, rr = (rx + irx) / 2, rry = (ry + iry) / 2;
    const x = cx + Math.cos(a) * rr, y = cy + Math.sin(a) * rry;
    const tang = Math.atan2(Math.cos(a) * rry, -Math.sin(a) * rr) * 180 / Math.PI;
    o += `<g transform="translate(${x},${y}) rotate(${tang + 90}) scale(1,${0.55 + 0.45 * Math.abs(Math.cos(a))})"><rect x="${-62 * s}" y="${-15 * s}" width="${124 * s}" height="${30 * s}" rx="${14 * s}" fill="#F6E7C8"/><rect x="${-62 * s}" y="${4 * s}" width="${124 * s}" height="${11 * s}" rx="${6 * s}" fill="#E0C894"/><path d="M${-40 * s},${-6 * s} l${10 * s},${8 * s} M${-6 * s},${-10 * s} l${6 * s},${10 * s} M${28 * s},${-8 * s} l${8 * s},${9 * s}" stroke="#C9A878" stroke-width="${2 * s}" stroke-linecap="round"/><rect x="${-50 * s}" y="${-12 * s}" width="${60 * s}" height="${5 * s}" rx="${2 * s}" fill="#fff" opacity=".7"/></g>`;
    const a2 = a + Math.PI / N, x2 = cx + Math.cos(a2) * rr, y2 = cy + Math.sin(a2) * rry, c = cols[i % cols.length];
    const glow = opts.glow || 0;
    if (glow) o += `<circle cx="${x2}" cy="${y2}" r="${40 * s * glow}" fill="${c}" opacity=".35"/>`;
    if (i % 2) o += `<rect x="${x2 - 26 * s}" y="${y2 - 10 * s}" width="${52 * s}" height="${20 * s}" rx="${5 * s}" fill="${c}" transform="rotate(${tang} ${x2} ${y2})"/><rect x="${x2 - 20 * s}" y="${y2 - 8 * s}" width="${20 * s}" height="${5 * s}" fill="#fff" opacity=".5" transform="rotate(${tang} ${x2} ${y2})"/>`;
    else o += `<circle cx="${x2}" cy="${y2}" r="${15 * s}" fill="${c}"/><circle cx="${x2 - 5 * s}" cy="${y2 - 5 * s}" r="${5 * s}" fill="#fff" opacity=".6"/>`;
  }
  return o;
}

// ---------- niño Dios de plástico ----------
export function baby(x, y, s = 1, rot = 0, col = '#F7F1EA') {
  const d = '#D9CFC4';
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><ellipse cx="0" cy="22" rx="26" ry="34" fill="${col}" stroke="${d}" stroke-width="3"/><path d="M-22,4 C-40,10 -42,26 -32,30 M22,4 C40,10 42,26 32,30" stroke="${col}" stroke-width="13" stroke-linecap="round" fill="none"/><circle cx="0" cy="-22" r="24" fill="${col}" stroke="${d}" stroke-width="3"/><circle cx="-8" cy="-22" r="3" fill="#5a4a40"/><circle cx="8" cy="-22" r="3" fill="#5a4a40"/><path d="M-5,-12 q5,4 10,0" stroke="#C49080" stroke-width="2.4" fill="none" stroke-linecap="round"/><circle cx="-14" cy="-14" r="4" fill="#F0B0B0" opacity=".6"/><circle cx="14" cy="-14" r="4" fill="#F0B0B0" opacity=".6"/><path d="M-10,-38 q10,-10 20,0" stroke="${d}" stroke-width="3" fill="none"/><ellipse cx="-8" cy="54" rx="10" ry="7" fill="${col}" stroke="${d}" stroke-width="2"/><ellipse cx="8" cy="54" rx="10" ry="7" fill="${col}" stroke="${d}" stroke-width="2"/></g>`;
}
export function tamal(x, y, s = 1, rot = 0) {
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><path d="M-70,-26 C-20,-40 40,-36 70,-18 L86,0 L70,18 C40,36 -20,40 -70,26 C-86,10 -86,-10 -70,-26 Z" fill="#E8D08E"/><path d="M-60,-20 C-10,-30 40,-26 66,-12 M-62,0 H70 M-60,20 C-10,30 40,26 66,12" stroke="#C9AE68" stroke-width="3" fill="none"/><path d="M70,-18 L96,-28 L90,0 L96,28 L70,18 Z" fill="#D9BE76"/><ellipse cx="-74" cy="0" rx="12" ry="24" fill="#F4D35E"/></g>`;
}
export function haba(x, y, s = 1, rot = 0, col = '#8CC04A') {
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><path d="M-46,-6 C-46,-40 0,-44 20,-30 C40,-18 54,-30 56,0 C58,32 20,42 -6,36 C-30,30 -46,22 -46,-6 Z" fill="${col}" stroke="${shade(col, -0.3)}" stroke-width="3"/><path d="M-14,-30 C-6,-20 -6,-10 -14,0" stroke="${shade(col, -0.35)}" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="-22" cy="-18" rx="12" ry="6" fill="#fff" opacity=".35"/></g>`;
}
export function mug(x, y, s = 1) {
  return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-40,-50 H40 L34,40 C30,52 -30,52 -34,40 Z" fill="#F2EDE4"/><path d="M40,-30 C70,-30 70,20 36,16" stroke="#F2EDE4" stroke-width="12" fill="none"/><ellipse cx="0" cy="-50" rx="40" ry="10" fill="#6B3A22"/><path d="M-36,-20 H36" stroke="#2FA3E0" stroke-width="10"/><path d="M-10,-70 q-10,-20 0,-40 M10,-70 q10,-20 0,-40" stroke="#fff" stroke-width="4" fill="none" opacity=".5" stroke-linecap="round"/></g>`;
}

// ---------- corona ----------
export function crownIcon(x, y, s = 1, g = '#F4C430', gem = '#E0283C') {
  const gd = shade(g, -0.25);
  return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-80,30 L-90,-50 L-45,-5 L-22,-70 L0,-12 L22,-70 L45,-5 L90,-50 L80,30 Z" fill="${g}" stroke="${gd}" stroke-width="4"/><rect x="-84" y="14" width="168" height="28" rx="6" fill="${gd}"/>${[-50, 0, 50].map(x => `<circle cx="${x}" cy="28" r="10" fill="${gem}"/>`).join('')}${[[-90, -52], [-22, -72], [22, -72], [90, -52]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="9" fill="${g}"/>`).join('')}</g>`;
}

// ---------- efectos ----------
export function brackets(x, y, w, h, col = '#FFD23F', k = 1) {
  const L = 60 * k, sw = 8;
  return `<g stroke="${col}" stroke-width="${sw}" fill="none" stroke-linecap="square"><path d="M${x},${y + L} V${y} H${x + L}"/><path d="M${x + w - L},${y} H${x + w} V${y + L}"/><path d="M${x},${y + h - L} V${y + h} H${x + L}"/><path d="M${x + w - L},${y + h} H${x + w} V${y + h - L}"/></g>`;
}
export function burst(x, y, k, col = '#fff', R = 1) {
  if (k <= 0 || k >= 1) return '';
  let s = `<g transform="translate(${x},${y})" stroke="${col}" stroke-linecap="round" opacity="${1 - k}">`;
  for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; const r0 = (50 + k * 160) * R, r1 = r0 + (40 + (1 - k) * 60) * R; s += `<path d="M${Math.cos(a) * r0},${Math.sin(a) * r0} L${Math.cos(a) * r1},${Math.sin(a) * r1}" stroke-width="${6 * (1 - k) + 2}"/>`; }
  return s + '</g>';
}
export function sparkle(x, y, r, op = 1, col = '#FFF6C8') {
  return `<path transform="translate(${x},${y})" d="M0,${-r} Q${r * 0.15},${-r * 0.15} ${r},0 Q${r * 0.15},${r * 0.15} 0,${r} Q${-r * 0.15},${r * 0.15} ${-r},0 Q${-r * 0.15},${-r * 0.15} 0,${-r} Z" fill="${col}" opacity="${op}"/>`;
}
export function qmark(x, y, s, rot) {
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><text x="0" y="0" text-anchor="middle" dominant-baseline="middle" font-family="Poppins" font-weight="800" font-size="150" fill="#FFD23F" stroke="#3a1f0a" stroke-width="14" paint-order="stroke">?</text></g>`;
}
export function vignette(op = 0.5) {
  const [g, d] = radial([[0.55, '#000', 0], [1, '#000', op]]);
  return `<defs>${d}</defs><rect width="${W}" height="${H}" fill="url(#${g})"/>`;
}
