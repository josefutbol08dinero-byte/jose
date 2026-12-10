// Personajes 2D vectoriales (SVG) con proporciones humanas, plano de cintura para arriba.
// Origen: centro de la base del cuello. Cabeza ~150px de ancho a escala 1.

export function shade(hex, k) { // k<0 oscurece, k>0 aclara
  const n = parseInt(hex.slice(1), 16); let r = n >> 16, g = (n >> 8) & 255, b = n & 255;
  const f = (c) => Math.round(k < 0 ? c * (1 + k) : c + (255 - c) * k);
  return '#' + [f(r), f(g), f(b)].map(x => Math.max(0, Math.min(255, x)).toString(16).padStart(2, '0')).join('');
}
const rad = (d) => d * Math.PI / 180;

let uid = 0;
// ---------- brazo: hombro -> codo -> mano ----------
function arm(sx, sy, a1, a2, o, side) {
  const L1 = 132, L2 = 122;
  const ex = sx + Math.sin(rad(a1)) * L1, ey = sy + Math.cos(rad(a1)) * L1;
  const a = a1 + a2;
  const hx = ex + Math.sin(rad(a)) * L2, hy = ey + Math.cos(rad(a)) * L2;
  const sl = o.sleeve || o.top, sd = shade(sl, -0.18);
  const fore = o.longSleeve === false ? o.skin : sl;
  let s = '';
  s += `<path d="M${sx},${sy} L${ex},${ey}" stroke="${sd}" stroke-width="58" stroke-linecap="round"/>`;
  s += `<path d="M${sx},${sy} L${ex},${ey}" stroke="${sl}" stroke-width="50" stroke-linecap="round"/>`;
  s += `<path d="M${ex},${ey} L${hx},${hy}" stroke="${shade(fore, -0.18)}" stroke-width="48" stroke-linecap="round"/>`;
  s += `<path d="M${ex},${ey} L${hx},${hy}" stroke="${fore}" stroke-width="41" stroke-linecap="round"/>`;
  if (o.longSleeve !== false) { // puño
    const cx = ex + (hx - ex) * 0.86, cy = ey + (hy - ey) * 0.86;
    s += `<circle cx="${cx}" cy="${cy}" r="22" fill="${shade(sl, -0.1)}"/>`;
  }
  s += hand(hx, hy, a, o.skin, side, o.handPose);
  return s;
}
function hand(x, y, ang, skin, side, pose) {
  const d = shade(skin, -0.22);
  const rot = -ang;
  let s = `<g transform="translate(${x},${y}) rotate(${rot})">`;
  if (pose === 'fist') {
    s += `<rect x="-22" y="-8" width="44" height="42" rx="16" fill="${skin}" stroke="${d}" stroke-width="2"/>`;
    for (let i = 0; i < 3; i++) s += `<path d="M${-14 + i * 12},28 v-8" stroke="${d}" stroke-width="2" stroke-linecap="round"/>`;
  } else {
    s += `<path d="M-20,-6 C-24,20 -20,44 -12,52 C-4,58 10,58 16,48 C22,36 22,12 20,-6 Z" fill="${skin}" stroke="${d}" stroke-width="2"/>`;
    for (let i = 0; i < 3; i++) s += `<path d="M${-9 + i * 9},38 v14" stroke="${d}" stroke-width="2" stroke-linecap="round"/>`;
    s += `<path d="M${side * 18},4 C${side * 34},12 ${side * 36},26 ${side * 26},32" fill="none" stroke="${skin}" stroke-width="13" stroke-linecap="round"/>`;
    s += `<path d="M${side * 18},4 C${side * 34},12 ${side * 36},26 ${side * 26},32" fill="none" stroke="${d}" stroke-width="2" stroke-linecap="round" opacity=".6"/>`;
  }
  return s + '</g>';
}

// ---------- ojos, boca ----------
function eye(x, y, o, blink, look) {
  const id = 'e' + (uid++);
  const ry = 10 * (1 - blink);
  let s = `<clipPath id="${id}"><ellipse cx="${x}" cy="${y}" rx="16" ry="${Math.max(0.5, ry)}"/></clipPath>`;
  s += `<ellipse cx="${x}" cy="${y}" rx="16" ry="${Math.max(0.5, ry)}" fill="#FBF8F4"/>`;
  if (blink < 0.9) {
    s += `<g clip-path="url(#${id})"><circle cx="${x + look[0]}" cy="${y + look[1]}" r="8.5" fill="${o.iris || '#5A3A22'}"/><circle cx="${x + look[0]}" cy="${y + look[1]}" r="4" fill="#120c0a"/><circle cx="${x + look[0] + 3}" cy="${y + look[1] - 3}" r="2.4" fill="#fff"/></g>`;
  }
  // párpado superior y pestaña
  s += `<path d="M${x - 17},${y + 1 - ry * 0.1} Q${x},${y - ry - 3} ${x + 17},${y - 1}" fill="none" stroke="#2a1812" stroke-width="3.6" stroke-linecap="round"/>`;
  if (o.lashes) s += `<path d="M${x + 15},${y - 3} l6,-5 M${x + 11},${y - ry + 1} l4,-6" stroke="#2a1812" stroke-width="2.4" stroke-linecap="round"/>`;
  s += `<path d="M${x - 12},${y + ry + 4} Q${x},${y + ry + 7} ${x + 12},${y + ry + 4}" fill="none" stroke="${shade(o.skin, -0.25)}" stroke-width="1.6" opacity=".6"/>`;
  return s;
}
function mouth(o, kind, talk) {
  const lip = o.lip || shade(o.skin, -0.35);
  const y = -58;
  if (kind === 'open' || talk > 0.05) {
    const h = kind === 'open' ? 18 : 4 + talk * 12;
    return `<path d="M-17,${y} Q0,${y - 4} 17,${y} Q12,${y + h} 0,${y + h + 2} Q-12,${y + h} -17,${y} Z" fill="#5A1E1E"/><path d="M-12,${y} Q0,${y - 2} 12,${y} v4 Q0,${y + 2} -12,${y + 4} Z" fill="#fff"/><path d="M-17,${y} Q0,${y - 4} 17,${y}" fill="none" stroke="${lip}" stroke-width="3" stroke-linecap="round"/>`;
  }
  if (kind === 'frown') return `<path d="M-15,${y + 4} Q0,${y - 6} 15,${y + 4}" fill="none" stroke="${lip}" stroke-width="3.6" stroke-linecap="round"/>`;
  if (kind === 'neutral') return `<path d="M-13,${y} Q0,${y + 2} 13,${y}" fill="none" stroke="${lip}" stroke-width="3.4" stroke-linecap="round"/>`;
  // sonrisa
  return `<path d="M-19,${y - 3} Q0,${y + 14} 19,${y - 3}" fill="none" stroke="${lip}" stroke-width="3.6" stroke-linecap="round"/><path d="M-21,${y - 5} q-3,1 -4,4 M21,${y - 5} q3,1 4,4" stroke="${shade(o.skin, -0.25)}" stroke-width="2" stroke-linecap="round" fill="none"/>`;
}

// ---------- cabello ----------
function hairBack(o) {
  const h = o.hair, d = shade(h, -0.2);
  if (o.hairStyle === 'long') return `<path d="M-84,-140 C-98,-60 -100,10 -110,70 C-60,92 60,92 110,70 C100,10 98,-60 84,-140 C70,-230 -70,-230 -84,-140 Z" fill="${d}"/><path d="M-76,-120 C-86,-40 -86,20 -92,62 L-60,70 C-62,10 -62,-60 -60,-120 Z" fill="${h}" opacity=".7"/>`;
  if (o.hairStyle === 'bun') return `<circle cx="0" cy="-218" r="34" fill="${d}"/><circle cx="-6" cy="-224" r="18" fill="${h}" opacity=".6"/>`;
  if (o.hairStyle === 'ponytail') return `<path d="M50,-190 C110,-170 110,-60 80,-20 C70,-70 70,-140 40,-170 Z" fill="${d}"/>`;
  return '';
}
function hairFront(o) {
  const h = o.hair, d = shade(h, -0.22), l = shade(h, 0.18);
  switch (o.hairStyle) {
    case 'short':
      return `<path d="M-75,-128 C-84,-190 -40,-228 6,-222 C56,-220 86,-186 76,-126 C70,-150 64,-170 44,-176 C20,-160 -20,-166 -46,-170 C-62,-160 -70,-146 -75,-128 Z" fill="${h}"/><path d="M-40,-206 C-10,-218 30,-214 52,-198" fill="none" stroke="${l}" stroke-width="5" stroke-linecap="round" opacity=".5"/><path d="M-75,-128 L-72,-104 L-66,-104 L-64,-138 Z M75,-128 L72,-104 L66,-104 L64,-138 Z" fill="${d}"/>`;
    case 'curly':
      return [[-60, -170], [-34, -196], [0, -206], [34, -196], [60, -170], [-72, -140], [72, -140]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="26" fill="${h}"/>`).join('') + `<circle cx="-10" cy="-200" r="10" fill="${l}" opacity=".4"/>`;
    case 'long':
      return `<path d="M-80,-120 C-90,-200 -30,-232 10,-224 C70,-220 92,-180 82,-118 C74,-150 60,-176 30,-186 C10,-160 -40,-150 -68,-150 C-74,-140 -78,-132 -80,-120 Z" fill="${h}"/><path d="M-30,-208 C0,-220 40,-214 60,-196" fill="none" stroke="${l}" stroke-width="5" stroke-linecap="round" opacity=".45"/>`;
    case 'bun':
      return `<path d="M-76,-124 C-82,-196 -30,-222 0,-220 C40,-222 84,-196 76,-124 C70,-160 40,-182 0,-180 C-40,-182 -70,-160 -76,-124 Z" fill="${h}"/><path d="M-40,-200 C-10,-212 20,-210 44,-198" fill="none" stroke="${l}" stroke-width="4" opacity=".5"/>`;
    case 'ponytail':
      return `<path d="M-76,-124 C-84,-196 -30,-226 4,-222 C50,-222 84,-190 76,-124 C66,-160 30,-180 -10,-176 C-40,-170 -66,-150 -76,-124 Z" fill="${h}"/>`;
    case 'bald':
      return `<path d="M-76,-120 C-78,-150 -70,-160 -64,-150 L-62,-110 Z M76,-120 C78,-150 70,-160 64,-150 L62,-110 Z" fill="${h}"/>`;
    default: return '';
  }
}

// ---------- torso / ropa ----------
function torso(o) {
  const c = o.top, d = shade(c, -0.16), dd = shade(c, -0.3);
  let s = '';
  // hombros y cuerpo
  s += `<path d="M-150,62 C-150,22 -120,6 -60,0 L60,0 C120,6 150,22 150,62 L156,420 L-156,420 Z" fill="${c}"/>`;
  s += `<path d="M40,0 C120,6 150,22 150,62 L156,420 L70,420 C90,300 96,160 40,0 Z" fill="${d}" opacity=".55"/>`;
  if (o.outfit === 'hoodie') {
    s += `<path d="M-62,2 C-40,40 40,40 62,2 C40,24 -40,24 -62,2 Z" fill="${dd}"/>`;
    s += `<path d="M-18,30 L-22,120 M18,30 L22,120" stroke="#f4f0ea" stroke-width="4" stroke-linecap="round"/>`;
    s += `<path d="M-70,250 L70,250 L80,330 L-80,330 Z" fill="${d}" opacity=".6"/>`;
  } else if (o.outfit === 'shirt') {
    s += `<path d="M-34,0 L0,46 L34,0 L22,-6 L0,28 L-22,-6 Z" fill="${shade(c, 0.35)}"/>`;
    s += `<path d="M0,46 L0,420" stroke="${dd}" stroke-width="3"/>`;
    for (let i = 0; i < 4; i++) s += `<circle cx="7" cy="${80 + i * 70}" r="4.5" fill="${shade(c, 0.4)}"/>`;
  } else if (o.outfit === 'blouse') {
    s += `<path d="M-50,0 C-30,50 30,50 50,0" fill="${shade(o.skin, -0.05)}"/>`;
    s += `<path d="M-50,0 C-30,50 30,50 50,0" fill="none" stroke="${o.trim || '#F2C230'}" stroke-width="9"/>`;
    for (let i = -2; i <= 2; i++) s += `<circle cx="${i * 18}" cy="${44 + Math.abs(i) * -6}" r="5" fill="${['#E8365D', '#3DB8A0', '#F2A33A'][(i + 3) % 3]}"/>`;
  } else if (o.outfit === 'shawl') {
    s += `<path d="M-150,62 C-140,10 -60,-2 0,40 C60,-2 140,10 150,62 L156,200 C80,150 -80,150 -156,200 Z" fill="${o.shawl || '#3DA07A'}"/>`;
    for (let i = 0; i < 9; i++) s += `<path d="M${-120 + i * 30},${178 - Math.sin(i / 8 * Math.PI) * 30} v22" stroke="${shade(o.shawl || '#3DA07A', -0.25)}" stroke-width="4"/>`;
  } else if (o.outfit === 'toga') {
    s += `<path d="M-150,62 C-120,20 -40,0 30,0 L150,62 L156,180 C60,200 -40,300 -156,420 L-156,140 Z" fill="${shade(c, 0.12)}" opacity=".85"/>`;
    s += `<path d="M30,0 C-20,120 -90,260 -150,360" fill="none" stroke="${o.trim || '#7A2A8C'}" stroke-width="22"/>`;
    s += `<path d="M-40,40 C-20,90 0,120 20,140 M-80,120 C-50,170 -30,200 -10,230" fill="none" stroke="${dd}" stroke-width="3" opacity=".5"/>`;
  } else if (o.outfit === 'robe') {
    s += `<path d="M-46,0 L0,60 L46,0 Z" fill="${shade(o.skin, -0.06)}"/>`;
    s += `<path d="M-46,0 L0,60 L0,420 M46,0 L0,60" fill="none" stroke="${o.trim || '#F2C230'}" stroke-width="12"/>`;
    s += `<path d="M-156,230 L156,230" stroke="${o.trim || '#F2C230'}" stroke-width="14" opacity=".9"/>`;
  } else if (o.outfit === 'tunic') {
    s += `<path d="M-40,0 C-20,30 20,30 40,0" fill="${shade(o.skin, -0.05)}"/>`;
    s += `<path d="M-156,240 L156,240" stroke="${o.trim || '#5a3a24'}" stroke-width="18"/>`;
  } else if (o.outfit === 'armor') {
    s += `<path d="M-120,40 L120,40 L110,300 L-110,300 Z" fill="#9AA0AA"/><path d="M-120,40 L120,40 L110,300 L-110,300 Z" fill="none" stroke="#6E747E" stroke-width="5"/>`;
    for (let i = 0; i < 4; i++) s += `<path d="M-112,${100 + i * 50} L112,${100 + i * 50}" stroke="#7E848E" stroke-width="4"/>`;
  }
  if (o.cape) s += `<path d="M-150,62 C-150,20 -120,6 -80,2 L-100,60 L-160,420 Z M150,62 C150,20 120,6 80,2 L100,60 L160,420 Z" fill="${o.cape}"/>`;
  return s;
}

// ---------- accesorios de cabeza ----------
export function headwear(o) {
  const w = o.hat;
  if (w === 'crown' || w === 'darkcrown') {
    const g = w === 'darkcrown' ? '#B8923A' : '#F4C430', gd = shade(g, -0.25), gem = w === 'darkcrown' ? '#C0182A' : '#2FA3E0';
    return `<g transform="translate(0,-204)"><path d="M-62,20 L-66,-40 L-36,-6 L-18,-52 L0,-10 L18,-52 L36,-6 L66,-40 L62,20 Z" fill="${g}" stroke="${gd}" stroke-width="3"/><rect x="-64" y="4" width="128" height="20" rx="4" fill="${gd}"/>${[-40, 0, 40].map(x => `<circle cx="${x}" cy="14" r="7" fill="${gem}"/><circle cx="${x - 2}" cy="12" r="2" fill="#fff" opacity=".7"/>`).join('')}${[-66, -18, 18, 66].map(x => `<circle cx="${x}" cy="${x === -66 || x === 66 ? -42 : -54}" r="6" fill="${g}"/>`).join('')}</g>`;
  }
  if (w === 'laurel') return `<g transform="translate(0,-186)">${Array.from({ length: 9 }, (_, i) => { const a = -150 + i * 15; const x = Math.cos(rad(a)) * 82, y = Math.sin(rad(a)) * 40; return `<ellipse cx="${x}" cy="${y}" rx="16" ry="7" transform="rotate(${a + 90} ${x} ${y})" fill="${i % 2 ? '#7FB04A' : '#5E9E3A'}"/>` + `<ellipse cx="${-x}" cy="${y}" rx="16" ry="7" transform="rotate(${-a - 90} ${-x} ${y})" fill="${i % 2 ? '#5E9E3A' : '#7FB04A'}"/>`; }).join('')}</g>`;
  if (w === 'goldlaurel') return `<g transform="translate(0,-186)">${Array.from({ length: 9 }, (_, i) => { const a = -150 + i * 15; const x = Math.cos(rad(a)) * 82, y = Math.sin(rad(a)) * 40; return `<ellipse cx="${x}" cy="${y}" rx="16" ry="7" transform="rotate(${a + 90} ${x} ${y})" fill="${i % 2 ? '#F4C430' : '#D9A520'}"/><ellipse cx="${-x}" cy="${y}" rx="16" ry="7" transform="rotate(${-a - 90} ${-x} ${y})" fill="${i % 2 ? '#D9A520' : '#F4C430'}"/>`; }).join('')}</g>`;
  if (w === 'helmet') return `<path d="M-84,-130 C-90,-220 90,-220 84,-130 L84,-112 L-84,-112 Z" fill="#9AA0AA" stroke="#6E747E" stroke-width="4"/><path d="M-10,-214 C-6,-250 6,-250 10,-214" fill="#C0303A"/><path d="M-12,-200 L-60,-262 C-20,-250 20,-250 60,-262 L12,-200 Z" fill="#C0303A"/>`;
  if (w === 'veil') return `<path d="M-92,-150 C-100,-240 100,-240 92,-150 L110,60 C60,40 60,-60 74,-140 C40,-176 -40,-176 -74,-140 C-60,-60 -60,40 -110,60 Z" fill="${o.veilColor || '#DDE8F8'}"/><path d="M-92,-150 C-100,-240 100,-240 92,-150" fill="none" stroke="${shade(o.veilColor || '#DDE8F8', -0.2)}" stroke-width="5"/>`;
  if (w === 'headcloth') return `<path d="M-90,-140 C-96,-236 96,-236 90,-140 L104,20 C70,10 70,-60 76,-130 C40,-170 -40,-170 -76,-130 C-70,-60 -70,10 -104,20 Z" fill="${o.veilColor || '#C9A27A'}"/><path d="M-82,-150 C-40,-176 40,-176 82,-150" fill="none" stroke="#8A5A34" stroke-width="10"/>`;
  return '';
}
function veilBack(o) {
  if (o.hat === 'veil' || o.hat === 'headcloth') return `<path d="M-100,-120 C-120,0 -130,60 -150,120 L150,120 C130,60 120,0 100,-120 Z" fill="${shade(o.veilColor || '#DDE8F8', -0.15)}"/>`;
  return '';
}

// ---------- personaje completo ----------
// st: {blink, talk, mouth, armL:[a1,a2], armR:[a1,a2], headTilt, lookX, lookY, brow}
export function person(o, st = {}) {
  const skin = o.skin, sd = shade(skin, -0.18);
  const blink = st.blink || 0, look = [st.lookX || 0, st.lookY || 0];
  const [l1, l2] = st.armL || [12, -8], [r1, r2] = st.armR || [-12, 8];
  let s = '';
  s += veilBack(o);
  s += `<g transform="rotate(${st.headTilt || 0} 0 -30)">${hairBack(o)}</g>`;
  if (st.armsBehind !== false) { }
  s += torso(o);
  // cuello
  s += `<path d="M-30,-50 L-32,10 C-10,22 10,22 32,10 L30,-50 Z" fill="${skin}"/><path d="M-30,-40 C-10,-20 10,-20 30,-40 L30,-24 C10,-6 -10,-6 -30,-24 Z" fill="${sd}" opacity=".7"/>`;
  if (o.outfit === 'hoodie' || o.outfit === 'shirt' || o.outfit === 'tunic' || o.outfit === 'armor') s += `<path d="M-46,-2 C-30,18 30,18 46,-2" fill="none" stroke="${shade(o.top, -0.25)}" stroke-width="8" stroke-linecap="round"/>`;
  // cabeza
  s += `<g transform="rotate(${st.headTilt || 0} 0 -30)">`;
  s += `<ellipse cx="-74" cy="-112" rx="13" ry="21" fill="${skin}"/><ellipse cx="74" cy="-112" rx="13" ry="21" fill="${skin}"/><ellipse cx="-74" cy="-112" rx="6" ry="12" fill="${sd}" opacity=".6"/><ellipse cx="74" cy="-112" rx="6" ry="12" fill="${sd}" opacity=".6"/>`;
  if (o.earrings) s += `<circle cx="-74" cy="-86" r="6" fill="#F2C230"/><circle cx="74" cy="-86" r="6" fill="#F2C230"/>`;
  const face = `M-72,-140 C-76,-214 76,-214 72,-140 L70,-104 C66,-64 34,-30 0,-28 C-34,-30 -66,-64 -70,-104 Z`;
  s += `<path d="${face}" fill="${skin}"/>`;
  s += `<path d="M30,-200 C70,-190 76,-160 72,-140 L70,-104 C66,-64 34,-30 0,-28 C40,-50 56,-90 56,-130 C56,-160 48,-186 30,-200 Z" fill="${sd}" opacity=".35"/>`;
  if (o.age === 'old') s += `<path d="M-50,-90 q8,10 0,22 M50,-90 q-8,10 0,22 M-30,-168 q30,-8 60,0" fill="none" stroke="${sd}" stroke-width="2.5" stroke-linecap="round"/>`;
  // mejillas
  s += `<ellipse cx="-42" cy="-82" rx="15" ry="9" fill="#E8707A" opacity="${o.blush ?? 0.28}"/><ellipse cx="42" cy="-82" rx="15" ry="9" fill="#E8707A" opacity="${o.blush ?? 0.28}"/>`;
  s += eye(-30, -118, o, blink, look) + eye(30, -118, o, blink, look);
  // cejas
  const bc = o.brows || shade(o.hair || '#2a1a12', -0.1), by = -144 - (st.brow === 'up' ? 8 : 0);
  if (st.brow === 'angry') s += `<path d="M-50,-150 L-12,-138 M50,-150 L12,-138" stroke="${bc}" stroke-width="8" stroke-linecap="round"/>`;
  else s += `<path d="M-48,${by + 4} Q-30,${by - 6} -12,${by + 2} M48,${by + 4} Q30,${by - 6} 12,${by + 2}" fill="none" stroke="${bc}" stroke-width="7" stroke-linecap="round"/>`;
  // nariz
  s += `<path d="M2,-112 C-2,-100 -10,-90 -8,-84 C-4,-80 6,-80 10,-84" fill="none" stroke="${shade(skin, -0.28)}" stroke-width="3" stroke-linecap="round"/>`;
  if (o.beard) s += `<path d="M-70,-104 C-66,-40 -30,-6 0,-4 C30,-6 66,-40 70,-104 C60,-70 40,-62 20,-66 C10,-70 -10,-70 -20,-66 C-40,-62 -60,-70 -70,-104 Z" fill="${o.beard}"/>`;
  if (o.mustache) s += `<path d="M0,-72 C-12,-80 -30,-78 -38,-62 C-26,-68 -12,-66 0,-64 C12,-66 26,-68 38,-62 C30,-78 12,-80 0,-72 Z" fill="${o.mustache}"/>`;
  s += mouth(o, st.mouth || 'smile', st.talk || 0);
  s += hairFront(o);
  s += headwear(o);
  if (o.glasses) s += `<circle cx="-30" cy="-118" r="22" fill="none" stroke="#3a2a22" stroke-width="4"/><circle cx="30" cy="-118" r="22" fill="none" stroke="#3a2a22" stroke-width="4"/><path d="M-8,-120 h16" stroke="#3a2a22" stroke-width="4"/>`;
  s += `</g>`;
  // brazos (delante del torso)
  s += arm(-122, 46, l1, l2, o, -1) + arm(122, 46, r1, r2, o, 1);
  if (st.hold) s += st.hold;
  return s;
}

// helper: colocar un personaje
export function place(svg, x, y, sc = 1, flip = false) {
  return `<g transform="translate(${x},${y}) scale(${flip ? -sc : sc},${sc})">${svg}</g>`;
}
