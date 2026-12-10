import { person, place, shade, headwear, setNow, takeDefs, addDef } from './chars.js';
import * as P from './props.js';
const { W, H } = P;

const T = await (await fetch('/timing.json')).json();
const lines = T.lines, words = T.words;
const norm = (s) => s.toLowerCase().replace(/[¿?¡!.,:]/g, '');
function w(i, pref) {
  const ws = words.filter(x => x.line === i);
  if (!pref) return ws[0].s;
  const f = ws.find(x => norm(x.w).startsWith(pref));
  if (!f) throw new Error('palabra no encontrada: ' + i + ' ' + pref);
  return f.s;
}
const ls = (i) => lines[i].s, le = (i) => lines[i].e;
const clamp = (x) => Math.max(0, Math.min(1, x));
const eio = (x) => x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const eout = (x) => 1 - Math.pow(1 - x, 3);
const back = (x) => { const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const pop = (t, t0, d = 0.35) => t < t0 ? 0 : back(clamp((t - t0) / d));
const blink = (t, s = 0) => { const p = (t + s * 1.37) % (3.1 + s * 0.4); return p < 0.14 ? Math.sin(p / 0.14 * Math.PI) : 0; };
const sway = (t, s = 0, a = 3) => Math.sin(t * 1.3 + s) * a;

// ---------- reparto ----------
const CAST = {
  dad: { skin: '#C98E62', hair: '#1f140e', hairStyle: 'short', top: '#D8343A', outfit: 'shirt', mustache: '#2a1810' },
  mom: { skin: '#D9A178', hair: '#3a2014', hairStyle: 'long', top: '#8A4FC4', outfit: 'blouse', lashes: true, earrings: true, lip: '#B8474F' },
  kid: { skin: '#E2AE84', hair: '#1f140e', hairStyle: 'curly', top: '#2FA3E0', outfit: 'hoodie' },
  abuela: { skin: '#DDA77F', hair: '#d8d8d8', hairStyle: 'bun', top: '#7a3a5a', outfit: 'shawl', shawl: '#3DA07A', age: 'old', glasses: true, lashes: true },
  melchor: { skin: '#EAC09A', hair: '#e8e8e8', hairStyle: 'short', beard: '#eeeeee', mustache: '#eeeeee', top: '#C0303A', outfit: 'robe', trim: '#F2C230', cape: '#8A1C2A', hat: 'crown', age: 'old' },
  gaspar: { skin: '#D9A178', hair: '#5a3010', hairStyle: 'short', beard: '#5a3010', mustache: '#5a3010', top: '#2E8A5A', outfit: 'robe', trim: '#F2C230', cape: '#5B3A9C', hat: 'crown' },
  baltasar: { skin: '#7A4A2E', hair: '#1a1010', hairStyle: 'short', top: '#2B57B0', outfit: 'robe', trim: '#F2C230', cape: '#D9741A', hat: 'crown', blush: 0.15 },
  amo: { skin: '#E2AE84', hair: '#3a2014', hairStyle: 'short', top: '#F4F1EA', outfit: 'toga', trim: '#7A2A8C', hat: 'laurel' },
  dama: { skin: '#EAC09A', hair: '#5a3010', hairStyle: 'bun', top: '#F4F1EA', outfit: 'toga', trim: '#C0303A', lashes: true, earrings: true, lip: '#B8474F' },
  esclavo: { skin: '#B97E54', hair: '#1f140e', hairStyle: 'curly', top: '#9A7A58', outfit: 'tunic', trim: '#5a3a24', longSleeve: false },
  jose: { skin: '#C98E62', hair: '#3a2014', hairStyle: 'short', beard: '#3a2014', mustache: '#3a2014', top: '#8A5A34', outfit: 'tunic', trim: '#5a3a24', hat: 'headcloth', veilColor: '#C9A27A' },
  maria: { skin: '#E2AE84', hair: '#3a2014', top: '#F4F1EA', outfit: 'tunic', trim: '#3B6FC4', hat: 'veil', veilColor: '#3B6FC4', lashes: true },
  herodes: { skin: '#D9A178', hair: '#2a1a12', hairStyle: 'short', top: '#5A2A7A', outfit: 'robe', cape: '#C0182A', hat: 'darkcrown', beard: '#2a1a12', mustache: '#2a1a12' },
  soldado: { skin: '#D9A178', hair: '#2a1a12', hairStyle: 'short', top: '#9C2A2E', outfit: 'armor', hat: 'helmet' },
};
const HOLD = { armL: [-20, 110], armR: [20, -110] };       // sostiene algo al frente (manos en ±45,170)
const RAISE = { armR: [150, 40] };                          // mano derecha arriba (167,-200)
const CHEER = (t, s) => ({ armL: [-150 + Math.sin(t * 9 + s) * 10, -20], armR: [150 + Math.sin(t * 9 + s + 1) * 10, 20] });

// ---------- fondos ----------
function skyGrad(top, mid, bot) { const [g, d] = P.lin([[0, top], [0.55, mid], [1, bot]]); return `<defs>${d}</defs><rect x="-400" y="-400" width="${W + 800}" height="${H + 800}" fill="url(#${g})"/>`; }
function stars(n, seed, t, h = 900) { const r = P.rng(seed); let s = ''; for (let i = 0; i < n; i++) s += `<circle cx="${r() * W}" cy="${r() * h}" r="${1.5 + r() * 2.5}" fill="#fff" opacity="${0.35 + 0.55 * Math.abs(Math.sin(t * 1.5 + i))}"/>`; return s; }
function dunes(y, c1, c2) { return `<path d="M-200,${y} Q200,${y - 120} 540,${y - 20} T1300,${y - 60} V${H + 200} H-200 Z" fill="${c1}"/><path d="M-200,${y + 140} Q300,${y + 40} 700,${y + 130} T1300,${y + 100} V${H + 200} H-200 Z" fill="${c2}"/>`; }
function townSilhouette(y, c, seed) { const r = P.rng(seed); let s = ''; let x = -60; while (x < W + 60) { const w = 90 + r() * 90, h = 120 + r() * 170; s += `<rect x="${x}" y="${y - h}" width="${w}" height="${h + 400}" fill="${c}"/>`; if (r() < 0.3) s += `<circle cx="${x + w / 2}" cy="${y - h}" r="${w / 2.2}" fill="${c}"/>`; if (r() < 0.5) s += `<rect x="${x + w * 0.3}" y="${y - h + 40}" width="18" height="24" fill="#FFD27A" opacity=".8"/>`; x += w + 6; } return s; }
function star(x, y, s, t) { return `<g transform="translate(${x},${y}) scale(${s})"><circle r="90" fill="#FFF2B0" opacity=".18"/><circle r="50" fill="#FFF2B0" opacity=".25"/>${P.sparkle(0, 0, 70 + Math.sin(t * 4) * 6, 1, '#FFF6C8')}${P.sparkle(0, 0, 30, 1, '#ffffff')}</g>`; }
function column(x, y, h, w = 70) { return `<g><rect x="${x - w / 2 - 12}" y="${y - 30}" width="${w + 24}" height="30" fill="#E3D6BC"/><rect x="${x - w / 2}" y="${y - h}" width="${w}" height="${h - 30}" fill="#F1E8D6"/>${[0.2, 0.45, 0.7].map(k => `<rect x="${x - w / 2 + w * k}" y="${y - h}" width="5" height="${h - 30}" fill="#D9CBB0"/>`).join('')}<rect x="${x - w / 2 - 14}" y="${y - h - 30}" width="${w + 28}" height="34" fill="#E3D6BC"/><path d="M${x - w / 2 - 14},${y - h - 30} q-10,-16 6,-22 M${x + w / 2 + 14},${y - h - 30} q10,-16 -6,-22" stroke="#D9CBB0" stroke-width="8" fill="none"/></g>`; }

function romeBG(t) {
  let s = skyGrad('#6A3E8C', '#E46A6A', '#FFC07A');
  s += `<circle cx="760" cy="700" r="120" fill="#FFE3A0" opacity=".9"/>`;
  s += `<path d="M-100,900 L200,760 L420,880 L640,740 L900,860 L1200,780 V1100 H-100 Z" fill="#B86A6A" opacity=".55"/>`;
  s += `<rect y="1000" width="${W}" height="920" fill="#E9D8B8"/>`;
  for (let i = 0; i < 6; i++) s += `<rect x="${i * 200 - 40}" y="1000" width="6" height="920" fill="#D9C49E"/>`;
  s += `<rect x="-40" y="230" width="${W + 80}" height="80" fill="#E3D6BC"/><path d="M-40,230 L540,90 L1120,230 Z" fill="#EADFC6"/><path d="M200,200 L540,120 L880,200 Z" fill="#D9CBB0"/>`;
  for (const x of [40, 300, 780, 1040]) s += column(x, 1010, 700);
  // guirnaldas de flores
  for (let k = 0; k < 2; k++) for (let i = 0; i < 14; i++) { const u = i / 13, x = (k ? 560 : 60) + u * 480, y = 330 + Math.sin(u * Math.PI) * 70; s += `<circle cx="${x}" cy="${y}" r="16" fill="${['#5E9E3A', '#7FB04A'][i % 2]}"/>${i % 3 === 0 ? `<circle cx="${x}" cy="${y}" r="8" fill="#F27AA6"/>` : ''}`; }
  return s;
}
function romeTable(y = 1380) {
  let s = `<rect x="-20" y="${y}" width="${W + 40}" height="${H - y}" fill="#8C2E4A"/><rect x="-20" y="${y}" width="${W + 40}" height="24" fill="#A8405E"/>`;
  for (let i = 0; i < 11; i++) s += `<path d="M${i * 110 - 20},${y + 24} q55,40 110,0" fill="none" stroke="#F2C230" stroke-width="6"/>`;
  return s;
}
function grapes(x, y, s = 1) { let o = `<g transform="translate(${x},${y}) scale(${s})"><path d="M0,-50 q10,-20 30,-24" stroke="#5a3a24" stroke-width="6" fill="none"/><path d="M14,-62 q30,-10 40,10 q-24,6 -40,-10" fill="#5E9E3A"/>`; [[0, -36], [-18, -20], [18, -20], [-26, 0], [0, 0], [26, 0], [-14, 20], [14, 20], [0, 38]].forEach(([a, b]) => o += `<circle cx="${a}" cy="${b}" r="16" fill="#6B2E8C"/><circle cx="${a - 5}" cy="${b - 5}" r="5" fill="#fff" opacity=".35"/>`); return o + '</g>'; }
function goblet(x, y, s = 1) { return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-36,-60 H36 C36,-10 18,0 0,4 C-18,0 -36,-10 -36,-60 Z" fill="#E0B040"/><path d="M-30,-52 H30 C28,-28 16,-14 0,-12 C-16,-14 -28,-28 -30,-52 Z" fill="#7A1A3A"/><rect x="-5" y="4" width="10" height="44" fill="#C99A3A"/><ellipse cx="0" cy="50" rx="30" ry="9" fill="#C99A3A"/></g>`; }
function cake(x, y, s = 1, xray = 0) {
  const op = 1 - xray * 0.85;
  let o = `<g transform="translate(${x},${y}) scale(${s})" opacity="${op}"><ellipse cx="0" cy="96" rx="230" ry="40" fill="rgba(0,0,0,.2)"/><path d="M-200,0 V80 C-200,120 200,120 200,80 V0 Z" fill="#C98A48"/><ellipse cx="0" cy="0" rx="200" ry="60" fill="#E9B46A"/><path d="M-200,0 C-200,30 -150,50 -120,40 C-100,70 -60,70 -40,50 C-10,80 30,80 50,52 C80,74 120,70 140,44 C170,56 200,40 200,0" fill="#F6E7C8"/>${[[-90, -10], [0, -24], [90, -10], [-40, 14], [50, 14]].map(([a, b]) => `<circle cx="${a}" cy="${b}" r="12" fill="#E0283C"/>`).join('')}</g>`;
  return o;
}

function churchBG(t) {
  let s = skyGrad('#24204E', '#A24A7A', '#F29A5A') + stars(30, 7, t, 600);
  s += star(820, 260, 0.9, t);
  s += `<g transform="translate(540,1250)"><rect x="-330" y="-640" width="660" height="700" fill="#D8C7A8"/><path d="M-360,-640 L0,-860 L360,-640 Z" fill="#8A3A2E"/>`;
  s += `<rect x="-520" y="-900" width="200" height="960" fill="#CDBB9A"/><path d="M-540,-900 L-420,-1100 L-300,-900 Z" fill="#8A3A2E"/><rect x="-430" y="-1180" width="20" height="90" fill="#F2C230"/><rect x="-460" y="-1150" width="80" height="18" fill="#F2C230"/>`;
  s += `<rect x="-480" y="-820" width="120" height="160" rx="60" fill="#3a2a4a"/><circle cx="-420" cy="-740" r="26" fill="#E0B040"/>`;
  s += `<circle cx="0" cy="-480" r="110" fill="#3A7FD0"/>${Array.from({ length: 12 }, (_, i) => `<path d="M0,-480 L${Math.cos(i * Math.PI / 6) * 110},${-480 + Math.sin(i * Math.PI / 6) * 110}" stroke="#F2C230" stroke-width="6"/>`).join('')}<circle cx="0" cy="-480" r="110" fill="none" stroke="#7a5a3a" stroke-width="14"/>`;
  s += `<path d="M-120,60 V-200 A120,120 0 0 1 120,-200 V60 Z" fill="#5a3a24"/><path d="M0,60 V-310" stroke="#3a2416" stroke-width="6"/></g>`;
  s += `<rect y="1300" width="${W}" height="620" fill="#9C8A7A"/>`;
  for (let i = 0; i < 12; i++) for (let j = 0; j < 7; j++) if ((i + j) % 2) s += `<rect x="${i * 96}" y="${1300 + j * 96}" width="96" height="96" fill="#8E7C6C"/>`;
  return s;
}

function bakery(x, y, wall, awn, flagKind, t) {
  let s = `<g transform="translate(${x},${y})"><rect x="-420" y="-520" width="840" height="560" fill="${wall}"/><rect x="-440" y="-560" width="880" height="50" fill="${shade(wall, -0.3)}"/>`;
  for (let i = 0; i < 10; i++) s += `<path d="M${-420 + i * 84},-430 h84 v70 q-42,30 -84,0 Z" fill="${i % 2 ? '#fff' : awn}"/>`;
  s += `<rect x="-330" y="-330" width="380" height="300" rx="8" fill="#BFE3F2"/><rect x="-330" y="-330" width="380" height="300" rx="8" fill="none" stroke="${shade(wall, -0.35)}" stroke-width="14"/><path d="M-140,-330 V-30 M-330,-180 H50" stroke="${shade(wall, -0.35)}" stroke-width="8"/>`;
  s += `<rect x="130" y="-330" width="180" height="370" fill="#6E4630"/><circle cx="280" cy="-150" r="10" fill="#F2C230"/>`;
  // bandera
  const wv = (k) => Math.sin(t * 5 + k) * 10;
  s += `<rect x="350" y="-820" width="10" height="300" fill="#ddd"/>`;
  if (flagKind === 'fr') ['#2B4BA0', '#ffffff', '#D7263D'].forEach((c, i) => s += `<path d="M${360 + i * 60},${-810 + wv(i)} h60 v140 h-60 Z" fill="${c}"/>`);
  else { s += `<path d="M360,${-810 + wv(0)} h180 v140 h-180 Z" fill="#C8102E"/><path d="M360,${-775 + wv(1)} h180 v70 h-180 Z" fill="#F6C500"/>`; }
  return s + '</g>';
}
function galette(x, y, s, t) {
  return `<g transform="translate(${x},${y}) scale(${s})"><ellipse cx="0" cy="40" rx="250" ry="70" fill="rgba(0,0,0,.2)"/><path d="M-230,0 V30 C-230,90 230,90 230,30 V0 Z" fill="#B8742E"/><ellipse cx="0" cy="0" rx="230" ry="80" fill="#E0A24A"/>${[-160, -80, 0, 80, 160].map((x, i) => `<path d="M${x - 60},${-50 + Math.abs(x) * 0.12} Q${x},${-20} ${x + 60},${-50 + Math.abs(x) * 0.12}" stroke="#B8742E" stroke-width="7" fill="none"/>`).join('')}<path d="M-120,-10 L-110,-120 L-60,-70 L0,-140 L60,-70 L110,-120 L120,-10 Z" fill="#F4C430" stroke="#C99A2A" stroke-width="4"/></g>`;
}

function oceanBG(t) {
  let s = skyGrad('#4A3A8C', '#E46A6A', '#FFC07A');
  s += `<circle cx="540" cy="820" r="150" fill="#FFE3A0"/>`;
  for (let i = 0; i < 5; i++) s += `<ellipse cx="${(i * 260 + t * 20) % 1400 - 160}" cy="${300 + i * 90}" rx="${140 + i * 20}" ry="30" fill="#fff" opacity=".25"/>`;
  s += `<rect y="900" width="${W}" height="1100" fill="#2E7FB8"/>`;
  for (let j = 0; j < 9; j++) { let d = `M-60,${920 + j * 110}`; for (let x = -60; x <= W + 60; x += 60) d += ` q30,${-14 - j} 60,0`; s += `<path d="${d}" fill="none" stroke="${j % 2 ? '#5BB0E0' : '#1E6A9E'}" stroke-width="${4 + j}" transform="translate(${Math.sin(t * 1.5 + j) * 30},0)" opacity=".8"/>`; }
  s += `<path d="M340,900 h400 l-60,30 h-280 Z" fill="#FFE3A0" opacity=".5"/>`;
  return s;
}
function galleon(x, y, s, t) {
  const r = Math.sin(t * 1.6) * 3, bob = Math.sin(t * 1.6) * 10;
  let o = `<g transform="translate(${x},${y + bob}) rotate(${r}) scale(${s})">`;
  o += `<path d="M-330,-40 L330,-40 L280,90 C120,120 -120,120 -280,90 Z" fill="#7A4A2A"/><path d="M-330,-40 L330,-40 L320,-10 L-320,-10 Z" fill="#F2C230"/><path d="M-330,-150 h170 v110 h-170 Z" fill="#8A5A34"/><path d="M-330,-150 h170 v20 h-170 Z" fill="#F2C230"/>`;
  for (let i = 0; i < 6; i++) o += `<circle cx="${-200 + i * 80}" cy="30" r="12" fill="#3a2416"/>`;
  for (const [mx, mh] of [[-120, 460], [80, 560], [250, 400]]) {
    o += `<rect x="${mx - 7}" y="${-40 - mh}" width="14" height="${mh}" fill="#5a3a24"/>`;
    for (const [k, sw] of [[0.3, 200], [0.68, 150]]) { const yy = -40 - mh * (1 - k) - 60; o += `<path d="M${mx - sw / 2},${yy - mh * 0.22} Q${mx + 14},${yy} ${mx - sw / 2},${yy + mh * 0.22} L${mx + sw / 2},${yy + mh * 0.22} Q${mx + sw / 2 + 30},${yy} ${mx + sw / 2},${yy - mh * 0.22} Z" fill="#F6EFE0"/><path d="M${mx - 4},${yy - mh * 0.18} l40,30 m-40,0 l40,-30" stroke="#C8102E" stroke-width="8"/>`; }
  }
  o += `<path d="M80,-600 l80,${12 + Math.sin(t * 6) * 8} l-80,24 Z" fill="#C8102E"/>`;
  return o + '</g>';
}

function palaceBG(t) {
  let s = `<rect x="-400" y="-400" width="${W + 800}" height="${H + 800}" fill="#2A1430"/>`;
  s += `<rect x="-40" y="0" width="${W + 80}" height="1500" fill="#4A2A54"/>`;
  for (const x of [80, 1000]) s += `<rect x="${x - 50}" y="0" width="100" height="1500" fill="#6E4A7E"/><rect x="${x - 60}" y="1440" width="120" height="60" fill="#5A3A68"/>`;
  for (const x of [250, 830]) { s += `<rect x="${x - 70}" y="200" width="140" height="420" fill="#C0182A"/><path d="M${x - 70},620 l70,60 l70,-60 Z" fill="#C0182A"/>${P.crownIcon(x, 360, 0.5, '#E0B040', '#2a1430')}`; }
  for (const x of [170, 910]) { const f = 1 + Math.sin(t * 13 + x) * 0.12; s += `<rect x="${x - 8}" y="820" width="16" height="120" fill="#4a2a1a"/><circle cx="${x}" cy="800" r="${80 * f}" fill="#FF9A2E" opacity=".25"/><path d="M${x - 24},820 Q${x - 26},${780 - 30 * f} ${x},${740 - 40 * f} Q${x + 26},${780 - 30 * f} ${x + 24},820 Z" fill="#FFB347"/><path d="M${x - 12},820 Q${x - 12},${790} ${x},${770 - 20 * f} Q${x + 12},${790} ${x + 12},820 Z" fill="#FFE08A"/>`; }
  s += `<path d="M260,1500 L820,1500 L760,560 Q540,430 320,560 Z" fill="#B08A2E"/><path d="M300,1500 L780,1500 L730,600 Q540,500 350,600 Z" fill="#9C1C2E"/>`;
  s += `<rect y="1500" width="${W}" height="420" fill="#3A2440"/><path d="M380,1500 L700,1500 L800,1920 L280,1920 Z" fill="#9C1C2E"/>`;
  return s;
}
function nightBG(t) {
  let s = skyGrad('#0B0F2E', '#232058', '#4A2E6A') + stars(70, 11, t, 1100);
  s += star(780, 300, 1.2, t);
  s += `<path d="M780,300 L620,1150 L940,1150 Z" fill="#FFF2B0" opacity=".06"/>`;
  s += townSilhouette(1180, '#1A1638', 5);
  s += dunes(1320, '#3E3456', '#2E2646');
  return s;
}
function desertBG(t) {
  let s = skyGrad('#5FB0E8', '#A9D6F0', '#FCE3B0');
  s += `<circle cx="830" cy="330" r="90" fill="#FFF3C0"/><circle cx="830" cy="330" r="140" fill="#FFF3C0" opacity=".25"/>`;
  s += `<path d="M-100,1050 L120,820 L300,980 L520,760 L760,990 L960,840 L1200,1050 Z" fill="#D9895A"/><path d="M-100,1100 L200,940 L420,1060 L700,900 L1000,1060 L1200,980 V1200 H-100 Z" fill="#C9744A"/>`;
  s += `<rect y="1100" width="${W}" height="820" fill="#E8C07A"/>`;
  for (let i = 0; i < 18; i++) { const r = P.rng(i + 40); s += `<ellipse cx="${r() * W}" cy="${1150 + r() * 700}" rx="${20 + r() * 30}" ry="${5 + r() * 6}" fill="#D9A860" opacity=".7"/>`; }
  s += saguaro(120, 1140, 0.8) + saguaro(960, 1180, 0.65);
  return s;
}
function saguaro(x, y, s) { const c = '#3E8A4A', d = '#2E6E3A'; return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-30" y="-420" width="60" height="420" rx="30" fill="${c}"/><path d="M-30,-200 H-80 V-300" stroke="${c}" stroke-width="44" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M30,-260 H80 V-340" stroke="${c}" stroke-width="40" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M-8,-400 V-10 M10,-400 V-10" stroke="${d}" stroke-width="4"/></g>`; }
function biznaga(x, y, s, t) {
  let o = `<g transform="translate(${x},${y}) scale(${s})"><ellipse cx="0" cy="20" rx="300" ry="50" fill="rgba(0,0,0,.18)"/>`;
  o += `<path d="M-260,0 C-290,-200 -220,-420 0,-430 C220,-420 290,-200 260,0 C180,30 -180,30 -260,0 Z" fill="#4E9A5A"/>`;
  for (let i = -5; i <= 5; i++) { const k = i / 5.5; o += `<path d="M${k * 250},${8 - Math.abs(k) * 4} C${k * 290},-200 ${k * 200},-400 0,-428" fill="none" stroke="#2F6E3A" stroke-width="7"/>`; for (let j = 1; j < 6; j++) { const yy = -j * 72, xx = k * 255 * Math.sin((j / 6) * Math.PI * 0.95 + 0.35); o += `<path d="M${xx},${yy} l-12,-14 M${xx},${yy} l14,-12 M${xx},${yy} l2,-20" stroke="#F5E6B0" stroke-width="3" stroke-linecap="round"/>`; } }
  o += `<path d="M120,-380 C160,-300 170,-160 150,-20" stroke="#6EBA6E" stroke-width="18" fill="none" opacity=".5" stroke-linecap="round"/>`;
  for (let i = 0; i < 7; i++) { const a = -Math.PI / 2 + (i - 3) * 0.32; o += `<g transform="translate(${Math.cos(a) * 80},${-420 + Math.sin(a) * 30 + 30}) rotate(${(i - 3) * 14})"><path d="M0,0 C-26,-30 -20,-64 0,-74 C20,-64 26,-30 0,0 Z" fill="#F27AA6"/><path d="M0,0 C-10,-30 -6,-56 0,-62 C6,-56 10,-30 0,0 Z" fill="#FFB8D0"/></g>`; }
  return o + '</g>';
}

// ---------- rayos X (estilo infografía) ----------
function xrayRosca(cx, cy, s, k, t, babyIn = true) {
  if (k <= 0) return '';
  const rx = 300 * s, ry = 135 * s;
  let o = `<g opacity="${k}">`;
  o += `<rect x="-200" y="-200" width="${W + 400}" height="${H + 400}" fill="#0A1A4A" opacity=".55"/>`;
  o += `<ellipse cx="${cx}" cy="${cy + 26 * s}" rx="${rx}" ry="${ry + 20 * s}" fill="#3FC8FF" opacity=".16"/>`;
  o += `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="none" stroke="#7FE0FF" stroke-width="5"/><ellipse cx="${cx}" cy="${cy + 52 * s}" rx="${rx}" ry="${ry}" fill="none" stroke="#7FE0FF" stroke-width="3" stroke-dasharray="14 10"/><ellipse cx="${cx}" cy="${cy + 4 * s}" rx="${150 * s}" ry="${56 * s}" fill="none" stroke="#7FE0FF" stroke-width="4"/>`;
  if (babyIn) {
    const bx = cx + 205 * s, by = cy + 70 * s;
    o += `<circle cx="${bx}" cy="${by}" r="${80 * s}" fill="#FF3B30" opacity="${0.25 + 0.15 * Math.sin(t * 8)}"/>`;
    o += `<g transform="translate(${bx},${by}) rotate(-70) scale(${1.05 * s})"><ellipse cx="0" cy="22" rx="26" ry="34" fill="none" stroke="#FF4A3A" stroke-width="5"/><circle cx="0" cy="-22" r="24" fill="none" stroke="#FF4A3A" stroke-width="5"/><path d="M-22,4 C-40,10 -42,26 -32,30 M22,4 C40,10 42,26 32,30" stroke="#FF4A3A" stroke-width="5" fill="none"/></g>`;
    o += P.brackets(bx - 110 * s, by - 100 * s, 220 * s, 200 * s, '#FFD23F', s);
  }
  const sy = cy - ry - 40 + ((t * 420) % (ry * 2 + 160));
  o += `<rect x="${cx - rx - 30}" y="${sy}" width="${rx * 2 + 60}" height="6" fill="#7FE0FF" opacity=".55"/>`;
  return o + '</g>';
}
function xrayGeneric(x, y, w, h, k, t, inner) {
  if (k <= 0) return '';
  return `<g opacity="${k}"><rect x="-200" y="-200" width="${W + 400}" height="${H + 400}" fill="#0A1A4A" opacity=".5"/>${inner}${P.brackets(x, y, w, h)}<rect x="${x}" y="${y + ((t * 300) % h)}" width="${w}" height="5" fill="#7FE0FF" opacity=".5"/></g>`;
}

// ---------- PLANOS ----------
// cam: [cx, cy, zoom, rot] desde -> hasta (coordenadas de la escena 1080x1920)
const shots = [];
const S = (t0, draw, c0 = [540, 960, 1], c1 = c0, look = 'warm') => shots.push({ t0, draw, c0, c1, look });
const dof = (bg, k = 2.4) => { addDef('dof' + k, `<filter id="dof${k}" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="${k}"/></filter>`); return `<g filter="url(#dof${k})">${bg}</g>`; };

// 1) Familia a la mesa + rayos X al bebé
S(0, (t) => {
  let s = dof(P.diningBG(t));
  s += place(person(CAST.abuela, { blink: blink(t, 1), headTilt: sway(t, 1, 3) }), 175, 1150, 1.05);
  s += place(person(CAST.kid, { blink: blink(t, 2), headTilt: sway(t, 2, 4), lookX: 4, lookY: 4 }), 905, 1170, 0.95);
  s += place(person(CAST.dad, { blink: blink(t, 0), headTilt: sway(t, 0, 2), lookY: 5 }), 390, 1120, 1.15);
  s += place(person(CAST.mom, { blink: blink(t, 3), headTilt: sway(t, 3, 3), lookY: 5, mouth: t > 2.2 && t < 3.2 ? 'open' : 'smile' }), 680, 1125, 1.1);
  s += P.tableFront(1360);
  s += P.mug(140, 1500, 1.1) + P.mug(940, 1520, 1.1);
  s += P.rosca(540, 1560, 1.05);
  const xk = clamp((t - w(0, 'bebé') + 0.1) / 0.25);
  s += xrayRosca(540, 1560, 1.05, xk, t);
  return s;
}, [540, 1250, 1.0], [540, 1420, 1.22]);

// 2) Papá encuentra el muñeco + tamales
S(w(1, 'y') - 0.05, (t, lt) => {
  let s = dof(P.diningBG(t), 4);
  const hold = P.baby(167, -240, 1.3, Math.sin(t * 3) * 8);
  s += place(person(CAST.dad, { blink: blink(t), mouth: 'open', brow: 'up', headTilt: -4, lookX: 6, lookY: -5, ...RAISE, armL: [-8, 10], hold }), 470, 1250, 2.05);
  const tk = w(1, 'tamales');
  for (let i = 0; i < 7; i++) { const p = clamp((t - tk - i * 0.06) / 0.3); if (p <= 0) continue; const yy = 1700 - (i % 3) * 70 - Math.floor(i / 3) * 70; s += P.tamal(260 + (i % 3) * 200 + Math.floor(i / 3) * 60, yy - (1 - eout(p)) * 900, 1.5, -8 + i * 5); }
  s += P.burst(810, 740, clamp((t - w(1, 'y')) / 0.7));
  return s;
}, [540, 900, 1.05], [560, 860, 1.12]);

// 3) ¿Por qué está ahí?
S(ls(2) - 0.1, (t) => {
  let s = dof(P.diningBG(t), 5) + P.tableFront(1100);
  s += P.rosca(540, 1380, 1.6);
  const q = w(2, 'nadie');
  [[200, 900, -14], [880, 860, 12], [300, 1150, 8], [800, 1180, -10]].forEach(([x, y, r], i) => s += P.qmark(x, y + Math.sin(t * 5 + i) * 12, pop(t, q + i * 0.1, 0.3), r + Math.sin(t * 3 + i) * 6));
  s += place(person(CAST.kid, { blink: blink(t), lookX: -6, lookY: 6, brow: 'up', mouth: 'neutral' }), 930, 1820 - 160 * eout(clamp((t - ls(2)) / 0.5)), 1.3);
  return s;
}, [540, 1200, 1.0], [540, 1260, 1.1]);

// 4) Reyes Magos: no empezó con ellos
S(ls(3) - 0.1, (t) => {
  let s = dof(skyGrad('#0E1240', '#2E2A6A', '#6A3A7A') + stars(60, 3, t, 900) + star(540, 300, 1.1, t) + dunes(1350, '#C9944A', '#B8823E'), 2);
  s += place(person(CAST.gaspar, { blink: blink(t, 1), headTilt: sway(t, 1, 2), lookX: -5 }), 220, 1300, 1.15);
  s += place(person(CAST.baltasar, { blink: blink(t, 2), headTilt: sway(t, 2, 2), lookX: 5 }), 860, 1300, 1.15);
  s += place(person(CAST.melchor, { blink: blink(t, 0), headTilt: sway(t, 0, 2) }), 540, 1380, 1.3);
  const xk = pop(t, w(3, 'no'), 0.3);
  if (xk > 0) s += `<g transform="translate(540,980) scale(${xk}) rotate(-6)" opacity=".92"><path d="M-330,-330 L330,330 M330,-330 L-330,330" stroke="#E0322F" stroke-width="70" stroke-linecap="round"/></g>`;
  return s;
}, [540, 1000, 1.0], [540, 1020, 1.06], 'night');

// 5) Mapa del viaje: tu mesa <- Roma, haba, rey asesino
S(ls(4) - 0.1, (t) => {
  let s = `<rect x="-400" y="-400" width="${W + 800}" height="${H + 800}" fill="#13183A"/>`;
  for (let i = -2; i < 14; i++) s += `<path d="M${i * 100},-400 V${H + 400} M-400,${i * 160} H${W + 400}" stroke="#20285A" stroke-width="2"/>`;
  const nodes = [[540, 1560, w(4, 'mesa'), 'TU MESA'], [260, 1180, w(4, 'fiesta'), 'ROMA'], [800, 860, w(4, 'haba'), 'UN HABA'], [360, 520, w(4, 'rey'), 'UN REY']];
  for (let i = 1; i < nodes.length; i++) {
    const [x0, y0] = nodes[i - 1], [x1, y1, t1] = nodes[i]; const k = clamp((t - t1 + 0.35) / 0.35);
    if (k > 0) s += `<path d="M${x0},${y0} Q${(x0 + x1) / 2 + (i % 2 ? 200 : -200)},${(y0 + y1) / 2} ${x1},${y1}" fill="none" stroke="#FFD23F" stroke-width="8" stroke-dasharray="22 16" pathLength="1000" stroke-dashoffset="0" opacity="${k}"/>`;
  }
  nodes.forEach(([x, y, tt, lab], i) => {
    const k = pop(t, tt, 0.4); if (k <= 0) return;
    s += `<g transform="translate(${x},${y}) scale(${k})"><circle r="150" fill="#1E2660" stroke="#FFD23F" stroke-width="8"/>`;
    if (i === 0) s += P.rosca(0, -10, 0.38, { hole: '#1E2660' });
    if (i === 1) s += `<g transform="scale(.42) translate(0,120)">${column(-120, 0, 360, 50)}${column(0, 0, 360, 50)}${column(120, 0, 360, 50)}<path d="M-190,-390 L0,-470 L190,-390 Z" fill="#EADFC6"/></g>`;
    if (i === 2) s += P.haba(0, 0, 1.7, -10);
    if (i === 3) s += P.crownIcon(0, 10, 0.95, '#B8923A', '#C0182A') + `<path d="M60,-90 L110,40" stroke="#ddd" stroke-width="10"/><path d="M50,-110 h24" stroke="#8a5a2a" stroke-width="12"/>`;
    s += `</g><text x="${x}" y="${y + 200}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="56" fill="#fff" opacity="${clamp(k)}">${lab}</text>`;
  });
  return s;
}, [540, 1200, 0.95], [540, 1000, 1.0]);
// 5b) Empecemos: zoom a Roma
S(ls(5) - 0.15, (t) => shots[4].draw(t), [540, 1000, 1.0], [260, 1180, 3.2]);

// 6) Roma: Saturnales, mundo al revés
const romeScene = (t, opts = {}) => {
  let s = dof(romeBG(t), 3);
  s += place(person(CAST.dama, { blink: blink(t, 2), headTilt: sway(t, 2, 3), mouth: opts.cheer ? 'open' : 'smile', ...(opts.cheer ? CHEER(t, 1) : {}) }), 820, 1330, 1.05);
  s += place(person(CAST.amo, { blink: blink(t, 0), headTilt: sway(t, 0, 3), ...(opts.cheer ? CHEER(t, 2) : {}), mouth: opts.cheer ? 'open' : 'smile' }), 250, 1320, 1.1);
  s += place(person(CAST.esclavo, { blink: blink(t, 1), headTilt: sway(t, 1, 3), ...(opts.slave || {}) }), 540, 1360, 1.2);
  s += romeTable(1460) + grapes(150, 1560, 1.3) + goblet(930, 1570, 1.3) + grapes(860, 1720, 1) + goblet(260, 1760, 1.1);
  return s;
};
S(ls(6) - 0.15, (t) => romeScene(t), [540, 1150, 0.95], [540, 1150, 1.05]);
shots[shots.length - 1].rot = (t) => 180 * eio(clamp((t - w(6, 'cabeza') + 0.1) / 0.6));
// 7) esclavos y amos juntos
S(ls(7) - 0.1, (t) => romeScene(t), [540, 1100, 1.15], [540, 1080, 1.25]);
// 7b) haba escondida en el pastel (rayos X)
S(w(7, 'dentro') - 0.05, (t) => {
  let s = romeBG(t) + romeTable(1200);
  const xk = clamp((t - w(7, 'haba') + 0.15) / 0.25);
  s += cake(540, 1380, 1.9, xk);
  s += xrayGeneric(250, 1150, 580, 460, xk, t, `<g transform="translate(540,1380) scale(1.9)"><path d="M-200,0 V80 C-200,120 200,120 200,80 V0" fill="none" stroke="#7FE0FF" stroke-width="3"/><ellipse cx="0" cy="0" rx="200" ry="60" fill="none" stroke="#7FE0FF" stroke-width="3"/><circle cx="20" cy="60" r="${50 + Math.sin(t * 8) * 4}" fill="#FF3B30" opacity=".3"/></g>${P.haba(578, 1494, 1.7, -10, '#FF5A3A')}`);
  return s;
}, [540, 1350, 1.0], [540, 1380, 1.1]);
// 8) rey por un día
S(ls(8) - 0.1, (t) => {
  const cT = w(8, 'coronado');
  const k = eout(clamp((t - cT + 0.2) / 0.5));
  let s = dof(romeBG(t), 4);
  for (let i = 0; i < 5; i++) s += place(person(i % 2 ? CAST.dama : CAST.amo, { ...(t > cT ? CHEER(t, i) : {}), mouth: t > cT ? 'open' : 'smile', blink: blink(t, i) }), 60 + i * 240, 1250, 0.7);
  s += `<rect x="-200" y="1150" width="${W + 400}" height="900" fill="#000" opacity=".25"/>`;
  s += place(person({ ...CAST.esclavo, hat: k >= 1 ? 'goldlaurel' : undefined }, { blink: blink(t), mouth: t > cT + 0.3 ? 'open' : 'smile', brow: t > cT ? 'up' : undefined, ...(t > cT + 0.4 ? CHEER(t, 0) : {}), lookY: t < cT ? -6 : 0 }), 540, 1420, 1.9);
  if (k < 1 && t > cT - 0.2) s += `<g transform="translate(540,${1420 - (1 - k) * 700}) scale(1.9)">${headwear({ hat: 'goldlaurel' })}</g>`;
  s += P.burst(540, 1000, clamp((t - cT - 0.3) / 0.8), '#FFE27A', 1.4);
  for (let i = 0; i < 10; i++) { const r = P.rng(i + 90); if (t > cT) s += P.sparkle(200 + r() * 680, 650 + r() * 700, 14 + r() * 18, 0.5 + 0.5 * Math.sin(t * 6 + i), '#FFE27A'); }
  return s;
}, [540, 1150, 1.0], [540, 1080, 1.12]);

// 9) Se volvió cristiana: Día de Reyes
S(ls(9) - 0.15, (t) => {
  let s = dof(churchBG(t), 1.6);
  const lt = t - ls(9);
  [['gaspar', 230], ['melchor', 540], ['baltasar', 850]].forEach(([k, x], i) => s += place(person(CAST[k], { blink: blink(t, i), headTilt: sway(t, i, 2), lookY: -4 }), x, 1650 - Math.abs(Math.sin(lt * 5 + i)) * 10, 0.95));
  return s;
}, [540, 900, 0.92], [540, 1200, 1.0]);

// 10) Francia y España (pantalla dividida)
S(ls(10) - 0.1, (t) => {
  const tFr = w(10, 'francia'), tEs = w(10, 'españa'), tH = w(10, 'escondida');
  const kEs = eio(clamp((t - tEs + 0.2) / 0.45));
  let s = `<rect x="-400" y="-400" width="${W + 800}" height="${H + 800}" fill="#9AD0F0"/>`;
  s += `<g><clipPath id="top"><rect x="-400" y="-400" width="${W + 800}" height="${2400 - 1040 * kEs}"/></clipPath><g clip-path="url(#top)"><g transform="translate(540,${-140 * kEs}) scale(${1 - 0.3 * kEs}) translate(-540,0)"><rect x="-200" y="-200" width="${W + 400}" height="1400" fill="#A9D6F0"/>${bakery(540, 1100, '#F4EAD8', '#2B4BA0', 'fr', t)}<rect x="-200" y="1140" width="${W + 400}" height="1200" fill="#C9B89A"/><rect x="-200" y="1140" width="${W + 400}" height="20" fill="#B8A688"/>${galette(540, 1400, 1.25, t)}</g></g></g>`;
  if (kEs > 0) s += `<g transform="translate(0,${(1 - kEs) * 1000})"><rect x="-200" y="960" width="${W + 400}" height="1200" fill="#FCE3B0"/>${bakery(540, 1600, '#F2C98A', '#C8102E', 'es', t)}<rect x="-200" y="1640" width="${W + 400}" height="400" fill="#B8552E"/>${P.rosca(540, 1730, 0.9)}<rect x="-200" y="952" width="${W + 400}" height="16" fill="#fff"/></g>`;
  const hk = clamp((t - tH + 0.1) / 0.3);
  if (hk > 0) {
    s += `<g opacity="${hk}">${P.haba(540, 820, 1.2, 0, '#FF5A3A')}${P.brackets(430, 730, 220, 180)}${P.haba(700, 1790, 1.0, 10, '#FF5A3A')}${P.brackets(600, 1700, 200, 180)}</g>`;
  }
  s += chip('FRANCIA', 540, 470, '#2B4BA0', pop(t, tFr, 0.3)) + chip('ESPAÑA', 540, 1040, '#C8102E', pop(t, tEs, 0.3));
  return s;
}, [540, 960, 1.0], [540, 960, 1.04], 'day');
function chip(txt, x, y, c, k) { if (k <= 0) return ''; return `<g transform="translate(${x},${y}) scale(${k})"><rect x="${-txt.length * 19 - 30}" y="-44" width="${txt.length * 38 + 60}" height="88" rx="44" fill="${c}"/><text y="18" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="52" fill="#fff" letter-spacing="3">${txt}</text></g>`; }

// 11) Nueva España: galeón
S(ls(11) - 0.15, (t) => { const lt = t - ls(11); return oceanBG(t) + galleon(260 + lt * 110, 1150, 0.95, t) + `<path d="M900,960 Q980,920 1100,930 V980 H880 Z" fill="#3E8A4A"/>`; }, [540, 1000, 1.0], [600, 1020, 1.1]);
// 11b) haba -> niño Dios
S(w(11, 'y') - 0.05, (t) => {
  const mt = w(11, 'niño');
  let s = `<rect x="-400" y="-400" width="${W + 800}" height="${H + 800}" fill="#3A1A3A"/>`;
  const [g, d] = P.radial([[0, '#FFE6A0', 0.55], [1, '#FFE6A0', 0]]); s += `<defs>${d}</defs><circle cx="540" cy="1000" r="600" fill="url(#${g})"/>`;
  s += `<path d="M200,1250 C200,1150 880,1150 880,1250 C880,1380 200,1380 200,1250 Z" fill="#9C1C2E"/><path d="M220,1240 C300,1190 780,1190 860,1240" stroke="#C0303A" stroke-width="12" fill="none"/>${[230, 850].map(x => `<circle cx="${x}" cy="1290" r="22" fill="#F2C230"/>`).join('')}`;
  const hk = t < mt ? pop(t, w(11, 'y'), 0.35) : 1 - clamp((t - mt) / 0.15);
  if (hk > 0) s += P.haba(540, 1120 + Math.sin(t * 3) * 10, 2.6 * hk, -8);
  const bk = pop(t, mt + 0.05, 0.45);
  if (bk > 0) s += P.baby(540, 1080 + Math.sin(t * 3) * 10, 3.0 * bk, Math.sin(t * 2) * 5);
  s += P.burst(540, 1080, clamp((t - mt) / 0.8), '#FFE27A', 1.5);
  return s;
}, [540, 1150, 1.0], [540, 1120, 1.1]);

// 12) ¿Y por qué escondido?
S(ls(12) - 0.1, (t) => {
  let s = dof(P.diningBG(t), 5) + P.tableFront(1100) + P.rosca(540, 1380, 1.6);
  [[220, 920, -12], [860, 900, 10], [540, 800, 0]].forEach(([x, y, r], i) => s += P.qmark(x, y + Math.sin(t * 5 + i) * 12, pop(t, ls(12) + i * 0.1, 0.3), r));
  return s;
}, [540, 1250, 1.05], [540, 1250, 1.15]);

// 13) José y María esconden a Jesús
S(ls(13) - 0.1, (t) => {
  let s = dof(nightBG(t), 2.5);
  s += place(person(CAST.jose, { blink: blink(t, 1), headTilt: 6 + sway(t, 1, 2), lookX: 6, lookY: 3, brow: 'up', mouth: 'neutral', armL: [-30, 70] }), 330, 1420, 1.2);
  const bb = P.baby(0, 120, 1.1, -70, '#F4E0C8');
  s += place(person(CAST.maria, { blink: blink(t, 2), headTilt: -6 + sway(t, 2, 2), lookX: -3, lookY: 8, mouth: 'neutral', ...HOLD, hold: `<path d="M-90,80 C-60,200 60,200 90,80 Z" fill="#DDE8F8"/>` + bb }), 740, 1420, 1.25);
  return s;
}, [540, 1100, 1.0], [560, 1150, 1.08], 'night');
// 13b) Herodes
S(w(13, 'del') - 0.05, (t) => {
  let s = dof(palaceBG(t), 3);
  s += place(person(CAST.herodes, { blink: blink(t), brow: 'angry', mouth: t > w(13, 'herodes') + 0.3 ? 'open' : 'frown', headTilt: sway(t, 0, 2), armR: t > w(13, 'herodes') ? [150, 40] : [-12, 8], armL: [-20, -20] }), 540, 1480, 1.6);
  return s;
}, [540, 1000, 1.0], [540, 900, 1.15], 'fire');
// 13c) soldados buscan en Belén
S(w(13, 'mandó') - 0.05, (t) => {
  let s = dof(nightBG(t), 2.5);
  const lt = t - w(13, 'mandó');
  for (let i = 0; i < 3; i++) {
    const x = 220 + i * 320 + lt * 40, y = 1500 + Math.abs(Math.sin(lt * 6 + i)) * 14;
    s += `<g><path d="M${x + 150},${y - 520} L${x + 170},${y + 200}" stroke="#7a5a3a" stroke-width="12"/><path d="M${x + 150},${y - 560} l-18,50 h36 Z" fill="#cfcfcf"/></g>`;
    s += place(person(CAST.soldado, { blink: blink(t, i), brow: 'angry', mouth: 'frown', lookX: -4, armR: [10, -30] }), x, y, i === 1 ? 1.15 : 1.0);
  }
  return s;
}, [540, 1150, 1.0], [600, 1180, 1.06], 'night');

// 14) Redonda como una corona
S(ls(14) - 0.15, (t) => {
  let s = dof(P.diningBG(t), 5) + P.tableFront(1000);
  s += P.rosca(540, 1350, 1.55);
  const ck = pop(t, w(14, 'corona') - 0.1, 0.5);
  if (ck > 0) s += `<g opacity=".95">${P.crownIcon(540, 1150 - 40 * ck, 3.0 * ck, '#F4C430', '#2FA3E0')}</g>` + P.burst(540, 1120, clamp((t - w(14, 'corona')) / 0.8), '#FFE27A', 1.6);
  return s;
}, [540, 1250, 1.0], [540, 1220, 1.08]);
// 15) Frutas = joyas
S(ls(15) - 0.1, (t) => {
  const gl = clamp((t - w(15, 'joyas') + 0.3) / 0.3) * (0.7 + 0.3 * Math.sin(t * 10));
  let s = dof(P.diningBG(t), 6) + P.tableFront(900);
  s += P.rosca(540, 1300, 2.2, { glow: gl });
  for (let i = 0; i < 12; i++) { const r = P.rng(i + 7); s += P.sparkle(120 + r() * 840, 1000 + r() * 600, (16 + r() * 22) * gl, gl, '#ffffff'); }
  return s;
}, [540, 1300, 1.0], [540, 1300, 1.1]);

// 16) Acitrón / biznaga
S(ls(16) - 0.15, (t) => {
  let s = dof(desertBG(t), 1.8) + biznaga(540, 1480, 1.25, t);
  const ak = pop(t, w(16, 'acitrón'), 0.4) * (t > w(16, 'así') ? 1 - clamp((t - w(16, 'así')) / 0.3) : 1);
  if (ak > 0) s += `<g transform="translate(240,1660) scale(${ak})">${[[0, 0], [90, 0], [45, -70], [-60, 20]].map(([x, y]) => `<rect x="${x - 40}" y="${y - 36}" width="80" height="72" rx="10" fill="#E8D88A"/><rect x="${x - 40}" y="${y - 36}" width="80" height="18" rx="8" fill="#F6EAB0"/>`).join('')}</g>`;
  const pk = pop(t, w(16, 'protegido'), 0.4) * (t > w(16, 'así') ? 1 - clamp((t - w(16, 'así')) / 0.3) : 1);
  if (pk > 0) s += `<g transform="translate(800,800) scale(${pk}) rotate(-8)"><path d="M0,-150 L130,-100 C130,40 70,120 0,160 C-70,120 -130,40 -130,-100 Z" fill="#2F8F4E" stroke="#fff" stroke-width="10"/><path d="M-50,0 L-10,40 L60,-50" stroke="#fff" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`;
  const ek = pop(t, w(16, 'ate'), 0.35), hk = pop(t, w(16, 'higo'), 0.35);
  if (ek > 0) s += `<g transform="translate(250,1640) scale(${ek})"><rect x="-120" y="-70" width="240" height="140" rx="14" fill="#9C2A2A"/><rect x="-120" y="-70" width="240" height="30" rx="12" fill="#B84040"/><rect x="-90" y="-50" width="60" height="10" fill="#fff" opacity=".3"/></g>`;
  if (hk > 0) s += `<g transform="translate(840,1640) scale(${hk})"><path d="M0,-110 C60,-60 90,20 60,70 C30,110 -30,110 -60,70 C-90,20 -60,-60 0,-110 Z" fill="#6E3B5E"/><path d="M0,-110 q10,-30 30,-36" stroke="#4E8A3A" stroke-width="10" fill="none"/><ellipse cx="-26" cy="-20" rx="14" ry="26" fill="#fff" opacity=".2"/></g>`;
  return s;
}, [540, 1150, 1.0], [540, 1200, 1.08], 'day');
shots[shots.length - 1].mid = { t: w(16, 'pero'), c: [540, 1050, 0.95] };

// 17) El muñeco que nadie debía encontrar (rayos X)
S(ls(17) - 0.15, (t) => {
  let s = dof(P.diningBG(t), 5) + P.tableFront(1000) + P.rosca(540, 1350, 1.55);
  s += xrayRosca(540, 1350, 1.55, clamp((t - ls(17) - 0.1) / 0.3), t);
  return s;
}, [540, 1300, 1.0], [700, 1420, 1.25]);

// 18) Candelaria: te tocan los tamales
S(ls(18) - 0.15, (t) => {
  let s = dof(P.diningBG(t), 4);
  const ck = pop(t, w(18, '2') - 0.05, 0.4);
  if (ck > 0) s += `<g transform="translate(830,640) rotate(${6 + Math.sin(t * 2) * 3}) scale(${ck})"><rect x="-150" y="-170" width="300" height="340" rx="16" fill="#fff"/><rect x="-150" y="-170" width="300" height="90" rx="16" fill="#D7263D"/><text y="-108" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="54" fill="#fff">FEBRERO</text><text y="130" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="220" fill="#2a1a22">2</text>${[-100, 0, 100].map(x => `<circle cx="${x}" cy="-170" r="12" fill="#888"/>`).join('')}</g>`;
  const surprised = t > w(18, 'te');
  s += place(person(CAST.dad, { blink: blink(t), mouth: surprised ? 'open' : 'smile', brow: surprised ? 'up' : undefined, lookX: 6, lookY: -4, ...RAISE, hold: P.baby(167, -240, 1.3, Math.sin(t * 3) * 8) }), 400, 1300, 1.9);
  const tk = w(18, 'tamales');
  for (let i = 0; i < 9; i++) { const p = clamp((t - tk - i * 0.05) / 0.3); if (p <= 0) continue; s += P.tamal(180 + (i % 3) * 220 + Math.floor(i / 3) * 70, 1780 - Math.floor(i / 3) * 80 - (1 - eout(p)) * 1000, 1.6, -6 + i * 4); }
  return s;
}, [540, 1000, 1.05], [520, 980, 1.12]);

// 19) Cierre: familia celebra, +2000 años
S(ls(19) - 0.15, (t) => {
  let s = dof(P.diningBG(t));
  const ch = t > w(19, 'acuérdate');
  s += place(person(CAST.abuela, { blink: blink(t, 1), ...(ch ? CHEER(t, 1) : {}), mouth: ch ? 'open' : 'smile' }), 175, 1150, 1.05);
  s += place(person(CAST.kid, { blink: blink(t, 2), ...(ch ? CHEER(t, 2) : {}), mouth: ch ? 'open' : 'smile' }), 905, 1170, 0.95);
  s += place(person(CAST.dad, { blink: blink(t, 0), ...(ch ? CHEER(t, 0) : {}), mouth: ch ? 'open' : 'smile' }), 390, 1120, 1.15);
  s += place(person(CAST.mom, { blink: blink(t, 3), ...(ch ? CHEER(t, 3) : {}), mouth: ch ? 'open' : 'smile' }), 680, 1125, 1.1);
  s += P.tableFront(1360) + P.rosca(540, 1560, 1.05) + P.mug(140, 1500, 1.1) + P.mug(940, 1520, 1.1);
  const dk = w(19, 'dos');
  if (t > dk) { const r = P.rng(5); for (let i = 0; i < 60; i++) { const x = r() * W, sp = 300 + r() * 300, y = -50 + ((t - dk) * sp + r() * 400) % 2000; s += `<rect x="${x}" y="${y}" width="16" height="26" fill="${['#E8365D', '#F2C230', '#2FA3E0', '#5BBF55', '#7B4FC4'][i % 5]}" transform="rotate(${(t * 200 + i * 40) % 360} ${x} ${y})"/>`; } }
  s += P.burst(300, 500, clamp((t - dk) / 0.8), '#fff', 1.2) + P.burst(800, 420, clamp((t - dk - 0.3) / 0.8), '#FFE27A', 1.2);
  return s;
}, [540, 1350, 1.2], [540, 1000, 1.0]);

// 20) ¿Cuántas veces te ha salido?
S(ls(20) - 0.1, (t) => {
  let s = dof(P.diningBG(t), 5) + P.tableFront(1000) + P.rosca(540, 1420, 1.55);
  const bk = pop(t, ls(20), 0.45);
  s += P.baby(540, 1150 - 60 * bk, 3.2 * bk, Math.sin(t * 3) * 10);
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2 + t; s += P.sparkle(540 + Math.cos(a) * 260, 1120 + Math.sin(a) * 260, 18 + 8 * Math.sin(t * 6 + i), bk, '#FFE27A'); }
  return s;
}, [540, 1250, 1.0], [540, 1200, 1.1]);

shots.forEach((s, i) => s.t1 = i < shots.length - 1 ? shots[i + 1].t0 : T.total);

// ---------- Titulares grandes (estilo "MIRA EL TECHO") ----------
const heads = [
  [w(0, 'bebé'), le(0) + 0.15, 'UN BEBÉ ESCONDIDO'],
  [w(1, 'tamales') - 0.1, le(1) + 0.15, '¡PAGA LOS TAMALES!'],
  [w(3, 'no'), le(3) + 0.1, 'NO EMPEZÓ AQUÍ'],
  [ls(5), le(5) + 0.4, 'EMPECEMOS'],
  [w(6, 'cabeza'), le(6) + 0.1, 'EL MUNDO AL REVÉS'],
  [w(7, 'haba'), le(7) + 0.15, 'UN HABA ESCONDIDA'],
  [w(8, 'coronado'), le(8) + 0.15, 'REY POR UN DÍA'],
  [w(9, 'día'), le(9) + 0.15, 'DÍA DE REYES'],
  [w(11, 'nueva'), w(11, 'y'), 'NUEVA ESPAÑA'],
  [w(11, 'niño'), le(11) + 0.15, 'HABA → NIÑO DIOS'],
  [ls(12), le(12) + 0.1, '¿POR QUÉ ESCONDIDO?'],
  [w(13, 'herodes'), w(13, 'mandó') - 0.05, 'REY HERODES'],
  [w(14, 'corona'), le(14) + 0.1, 'UNA CORONA'],
  [w(15, 'joyas'), le(15) + 0.15, 'SUS JOYAS'],
  [w(16, 'protegido'), w(16, 'así'), 'ESPECIE PROTEGIDA'],
  [w(17, 'nadie'), le(17) + 0.15, 'NADIE DEBÍA ENCONTRARLO'],
  [w(18, 'tamales') - 0.1, le(18) + 0.15, '¡TE TOCAN LOS TAMALES!'],
  [w(19, 'dos'), le(19) + 0.2, '+2,000 AÑOS'],
  [ls(20) + 0.2, T.total, '¿CUÁNTAS VECES TE HA SALIDO?'],
];
const KEY = new Set(['bebé', 'tamales', 'reyes', 'romana', 'haba', 'asesino', 'roma', 'saturnales', 'cabeza', 'rey', 'cristiana', 'francia', 'españa', 'roscón', 'niño', 'dios', 'herodes', 'belén', 'corona', 'joyas', 'acitrón', 'biznaga', 'protegido', 'muñeco', 'candelaria', 'dos', 'mil', 'escondido', 'escondida', 'mesa']);

// páginas de subtítulos
const pages = [];
{ let cur = null; words.forEach((wd) => { if (!cur || cur.line !== wd.line || cur.w.length >= 6) { cur = { line: wd.line, w: [] }; pages.push(cur); } cur.w.push(wd); if (/[.,:?!]$/.test(wd.w) && cur.w.length >= 3) cur = null; });
  pages.forEach((p, i) => { p.s = p.w[0].s; const nx = pages[i + 1]; p.e = nx && nx.s - p.w[p.w.length - 1].e < 0.6 ? nx.s : p.w[p.w.length - 1].e + 0.35; }); }

const LOOKDEFS = `<radialGradient id="vig" cx=".5" cy=".48" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#12060f" stop-opacity=".55"/></radialGradient><radialGradient id="lw" cx=".25" cy=".15" r=".9"><stop offset="0" stop-color="#FFE2A8" stop-opacity=".55"/><stop offset="1" stop-color="#FFE2A8" stop-opacity="0"/></radialGradient><radialGradient id="lc" cx=".7" cy=".12" r=".9"><stop offset="0" stop-color="#9FB8FF" stop-opacity=".45"/><stop offset="1" stop-color="#2A2A6A" stop-opacity=".25"/></radialGradient><radialGradient id="lf" cx=".5" cy=".4" r=".8"><stop offset="0" stop-color="#FFB060" stop-opacity=".45"/><stop offset="1" stop-color="#5A0A20" stop-opacity=".35"/></radialGradient>`;
const LOOK = {
  warm: `<rect width="1080" height="1920" fill="url(#lw)" style="mix-blend-mode:soft-light"/><rect width="1080" height="1920" fill="url(#vig)"/>`,
  day: `<rect width="1080" height="1920" fill="url(#lw)" style="mix-blend-mode:soft-light" opacity=".7"/><rect width="1080" height="1920" fill="url(#vig)" opacity=".6"/>`,
  night: `<rect width="1080" height="1920" fill="url(#lc)" style="mix-blend-mode:soft-light"/><rect width="1080" height="1920" fill="url(#vig)"/>`,
  fire: `<rect width="1080" height="1920" fill="url(#lf)" style="mix-blend-mode:soft-light"/><rect width="1080" height="1920" fill="url(#vig)"/>`,
};
const svg = document.getElementById('scene'), sub = document.getElementById('sub'), head = document.getElementById('head'), flash = document.getElementById('flash');
let lastPage = null;
window.renderFrame = (t) => {
  P.resetIds();
  const i = shots.findIndex(s => t >= s.t0 && t < s.t1); const sh = shots[i < 0 ? shots.length - 1 : i];
  let k = eio(clamp((t - sh.t0) / (sh.t1 - sh.t0)));
  let c0 = sh.c0, c1 = sh.c1;
  if (sh.mid) { if (t < sh.mid.t) { c1 = sh.mid.c; k = eio(clamp((t - sh.t0) / (sh.mid.t - sh.t0))); } else { c0 = sh.mid.c; k = eio(clamp((t - sh.mid.t) / (sh.t1 - sh.mid.t))); } }
  const cx = c0[0] + (c1[0] - c0[0]) * k, cy = c0[1] + (c1[1] - c0[1]) * k, z = c0[2] + (c1[2] - c0[2]) * k;
  const rot = sh.rot ? sh.rot(t) : 0;
  const zc = Math.max(1, z), hw = 540 / zc, hh = 960 / zc;
  const ccx = Math.min(W - hw, Math.max(hw, cx)), ccy = Math.min(H - hh, Math.max(hh, cy));
  setNow(t);
  const body = sh.draw(t, t - sh.t0);
  svg.innerHTML = `<defs>${takeDefs()}${LOOKDEFS}</defs><g transform="translate(540,960) rotate(${rot}) scale(${zc}) translate(${-ccx},${-ccy})">${body}</g>${LOOK[sh.look] || ''}`;
  // destello blanco en cortes principales
  const fl = Math.max(0, 1 - Math.abs(t - (ls(5) + 0.5)) / 0.15);
  flash.style.opacity = fl.toFixed(3);
  // subtítulos (aparecen palabra por palabra)
  const pg = pages.find(p => t >= p.s && t < p.e);
  if (pg !== lastPage) { sub.innerHTML = pg ? pg.w.map(x => `<span class="${KEY.has(norm(x.w)) ? 'k' : ''}">${x.w}</span>`).join(' ') : ''; lastPage = pg; }
  if (pg) [...sub.children].forEach((sp, j) => { const a = clamp((t - pg.w[j].s + 0.02) / 0.14); sp.style.opacity = a.toFixed(3); sp.style.transform = `translateY(${((1 - eout(a)) * 14).toFixed(1)}px)`; });
  // titular
  const hd = heads.find(([a, b]) => t >= a && t < b + 0.2);
  if (hd) { const [a, b, txt] = hd; const kin = clamp((t - a) / 0.3), kout = clamp((t - b) / 0.2); if (head.textContent !== txt) { head.textContent = txt; head.style.fontSize = '88px'; const sw = head.scrollWidth; if (sw > 980) head.style.fontSize = Math.floor(88 * 980 / sw) + 'px'; } head.style.opacity = (Math.min(1, kin * 3) * (1 - kout)).toFixed(3); head.style.transform = `translateX(-50%) scale(${(back(kin) * (1 - kout * 0.2)).toFixed(3)}) rotate(${(-2 + Math.sin(t * 3) * 0.6).toFixed(2)}deg)`; }
  else head.style.opacity = 0;
};
window.TOTAL = T.total;
window.SFX = { cuts: shots.map(s => s.t0).filter(x => x > 0.2), heads: heads.map(h => h[0]), pops: [w(0, 'bebé'), w(4, 'mesa'), w(4, 'fiesta'), w(4, 'haba'), w(4, 'rey'), w(11, 'niño'), w(14, 'corona'), w(16, 'acitrón'), w(16, 'ate'), w(16, 'higo'), w(18, '2')], sparkles: [w(8, 'coronado'), w(15, 'joyas'), w(19, 'dos'), ls(20)], drops: [w(1, 'tamales'), w(18, 'tamales')] };
window.ok = 1; window.ready = true;
