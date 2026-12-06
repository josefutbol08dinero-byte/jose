// Motor 2D vectorial (Canvas 2D) — personajes con rig, serpiente, fondos con parallax, subtítulos.
export const W = 720, H = 1280, S = 1.5;
export const canvas = document.getElementById('c');
export const c = canvas.getContext('2d');
export const clamp01 = (x) => Math.max(0, Math.min(1, x));
export const ease = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);
export const easeOut = (t) => 1 - Math.pow(1 - clamp01(t), 3);
export const easeBack = (t) => { t = clamp01(t); const k = 1.70158; return 1 + (k + 1) * Math.pow(t - 1, 3) + k * Math.pow(t - 1, 2); };
export const lerp = (a, b, t) => a + (b - a) * t;
export const blinkAt = (t) => (t % 3.4 > 3.25 ? 0.1 : 1);
let seed = 11; export const rnd = () => { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
export const resetRnd = (s = 11) => { seed = s; };

// ---------- helpers de dibujo ----------
export function lg(x0, y0, x1, y1, stops) { const g = c.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, col]) => g.addColorStop(o, col)); return g; }
export function rg(x, y, r0, r1, stops) { const g = c.createRadialGradient(x, y, r0, x, y, r1); stops.forEach(([o, col]) => g.addColorStop(o, col)); return g; }
export function rr(x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
export function ell(x, y, rx, ry, rot = 0) { c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); }
export function fillE(x, y, rx, ry, col, rot = 0) { ell(x, y, rx, ry, rot); c.fillStyle = col; c.fill(); }
export function fillR(x, y, w, h, r, col) { rr(x, y, w, h, r); c.fillStyle = col; c.fill(); }
export function circle(x, y, r, col) { c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.fillStyle = col; c.fill(); }
export function line(pts, w, col, cap = 'round') { c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.lineWidth = w; c.strokeStyle = col; c.lineCap = cap; c.lineJoin = 'round'; c.stroke(); }
export function shadowOn(blur = 18, oy = 8, a = 0.25) { c.shadowColor = `rgba(20,30,60,${a})`; c.shadowBlur = blur; c.shadowOffsetY = oy; }
export function shadowOff() { c.shadowColor = 'transparent'; c.shadowBlur = 0; c.shadowOffsetY = 0; }
export function begin() { c.setTransform(S, 0, 0, S, 0, 0); c.clearRect(0, 0, W, H); c.globalAlpha = 1; shadowOff(); }
export function camBegin(cx = 360, cy = 640, z = 1) { c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy); }
export function camEnd() { c.restore(); }

// ---------- iconos ----------
export function iconX(x, y, s = 1, t = 1) { c.save(); c.translate(x, y); c.scale(s * t, s * t); shadowOn(10, 4, 0.3); circle(0, 0, 38, '#e8362d'); shadowOff(); line([[-17, -17], [17, 17]], 11, '#fff'); line([[17, -17], [-17, 17]], 11, '#fff'); c.restore(); }
export function iconCheck(x, y, s = 1, t = 1) { c.save(); c.translate(x, y); c.scale(s * t, s * t); shadowOn(10, 4, 0.3); circle(0, 0, 38, '#2fbf5b'); shadowOff(); line([[-17, 2], [-5, 14], [18, -12]], 11, '#fff'); c.restore(); }
export function iconWarn(x, y, s = 1, t = 1) { c.save(); c.translate(x, y); c.scale(s * t, s * t); shadowOn(10, 4, 0.3); c.beginPath(); c.moveTo(0, -42); c.lineTo(42, 30); c.lineTo(-42, 30); c.closePath(); c.fillStyle = '#ffc928'; c.lineJoin = 'round'; c.lineWidth = 10; c.strokeStyle = '#ffc928'; c.fill(); c.stroke(); shadowOff(); fillR(-4, -16, 8, 28, 4, '#5a3a00'); circle(0, 20, 5, '#5a3a00'); c.restore(); }
export function iconHeart(x, y, s = 1) { c.save(); c.translate(x, y); c.scale(s, s); shadowOn(10, 5, 0.3); c.beginPath(); c.moveTo(0, 36); c.bezierCurveTo(-54, -2, -34, -44, -4, -26); c.bezierCurveTo(-1, -30, 1, -30, 4, -26); c.bezierCurveTo(34, -44, 54, -2, 0, 36); c.fillStyle = '#ff3b5c'; c.fill(); shadowOff(); ell(-20, -14, 9, 5, -0.6); c.fillStyle = 'rgba(255,255,255,.45)'; c.fill(); c.restore(); }

// ---------- personaje ----------
const SK = { tan: ['#e0a077', '#c98458'], light: ['#f3c9a5', '#dba37c'], dark: ['#a8714a', '#8a5a3a'] };
export function drawChar(o, p) {
  const { capD = '#c9482a', skin = 'tan', shirt = '#2fb5a8', shirtD = '#23958a', pants = '#c9b184', pantsD = '#a8905f', shoes = '#7a4b2a', hair = '#2a1a14', style = 'short', cap = '#2fb5a8', coat = false } = o;
  const { x = 360, y = 960, s = 1, flip = 1, bob = 0, lean = 0, tilt = 0, look = 0, mood = 'smile', blink = null, t = null, eyes = 'open', squash = 0, hipY = -150, armL = [0.08, 0.1], armR = [-0.08, -0.1], legL = [0.03, 0.03], legR = [-0.03, -0.03], armsOver = false, noArms = false, sweat = 0, brow = 0, shadow = 1 } = p;
  const [sk, skD] = SK[skin];
  const idle = t !== null, ub = idle ? Math.sin(t * 2.4) * 1.8 : 0, sw = idle ? Math.sin(t * 1.7) * 0.035 : 0;
  const bl = blink !== null ? blink : idle ? blinkAt(t + x * 0.013) : 1, tl = tilt + (idle ? Math.sin(t * 1.25) * 0.025 : 0);
  c.save(); c.translate(x, y); c.scale(s * flip, s);
  if (shadow) fillE(0, 2, 66, 13, 'rgba(15,40,20,0.2)');
  if (squash) c.scale(1 - squash * 0.5, 1 + squash);
  c.translate(0, bob);
  // piernas
  const limb = (jx, jy, a, l, w, col) => { const ex = jx + Math.sin(a) * l, ey = jy + Math.cos(a) * l; line([[jx, jy], [ex, ey]], w, col); return [ex, ey]; };
  const leg = (side, ang) => {
    const [a1, a2] = ang; const jx = side * 26, jy = hipY;
    const k = limb(jx, jy, a1, 78, 42, pantsD); const f = limb(k[0], k[1], a2, 74, 36, pantsD);
    c.lineWidth = 0; const k2 = limb(jx, jy, a1, 78, 38, pants); limb(k2[0], k2[1], a2, 74, 32, pants);
    // zapato
    c.save(); c.translate(f[0] + 8, f[1] + 2); c.rotate((a2 + 0) * 0.3);
    fillR(-26, -8, 56, 22, 11, shoes); fillR(-26, 8, 56, 8, 4, '#f4efe6'); fillE(-10, -2, 14, 6, 'rgba(255,255,255,.2)'); c.restore();
  };
  leg(-1, legL); leg(1, legR);
  // cuerpo (con lean alrededor de la cadera)
  c.save(); c.translate(0, hipY); c.rotate(lean); c.translate(0, -hipY + ub);
  // torso
  c.beginPath(); c.moveTo(-44, hipY - 6); c.bezierCurveTo(-52, hipY - 50, -60, -230, -54, -262); c.quadraticCurveTo(0, -282, 54, -262); c.bezierCurveTo(60, -230, 52, hipY - 50, 44, hipY - 6); c.quadraticCurveTo(0, hipY + 8, -44, hipY - 6); c.closePath();
  c.fillStyle = lg(-60, 0, 60, 0, [[0, coat ? '#ffffff' : shirt], [0.7, coat ? '#f1f5fa' : shirt], [1, coat ? '#d9e2ee' : shirtD]]); c.fill();
  if (coat) { line([[0, -268], [0, hipY]], 3, '#c8d4e3'); circle(0, -200, 3.5, '#9fb3c8'); circle(0, -160, 3.5, '#9fb3c8'); fillR(14, -230, 22, 26, 4, 'rgba(120,150,190,.25)'); }
  else { c.save(); c.clip(); fillR(-70, hipY - 22, 140, 12, 0, 'rgba(0,0,0,.12)'); c.restore(); }
  fillR(-46, hipY - 14, 92, 16, 6, '#2c3442'); fillR(-8, hipY - 12, 16, 12, 3, '#d9b04a');
  // cuello y cuello de camisa
  fillR(-14, -296, 28, 34, 10, skD);
  c.beginPath(); c.moveTo(-26, -266); c.quadraticCurveTo(0, -240, 26, -266); c.lineTo(14, -276); c.quadraticCurveTo(0, -262, -14, -276); c.closePath(); c.fillStyle = coat ? '#e8eef5' : '#ffffff'; c.fill();
  c.restore();
  // brazos
  const drawArms = () => {
    for (const [side, ang] of [[-1, armL], [1, armR]]) {
      const jx = side * 58, jy = -256; c.save(); c.translate(0, hipY); c.rotate(lean); c.translate(0, -hipY + ub);
      const a1 = ang[0] + sw * side, a2 = ang[1] + sw * side * 1.4; const e = [jx + Math.sin(a1) * 64, jy + Math.cos(a1) * 64]; const h = [e[0] + Math.sin(a2) * 62, e[1] + Math.cos(a2) * 62];
      line([[e[0], e[1]], [h[0], h[1]]], 27, skD); line([[e[0], e[1]], [h[0], h[1]]], 24, sk);
      line([[jx, jy], [e[0], e[1]]], 38, coat ? '#d9e2ee' : shirtD); line([[jx, jy], [e[0], e[1]]], 34, coat ? '#ffffff' : shirt);
      circle(jx, jy, 20, coat ? '#ffffff' : shirt);
      circle(h[0], h[1], 16, sk); fillE(h[0] - 3, h[1] - 5, 6, 4, 'rgba(255,255,255,.25)');
      c.restore();
      c.save(); c.translate(0, hipY); c.rotate(lean); c.translate(0, -hipY + ub); c.restore();
    }
  };
  if (!armsOver && !noArms) drawArms();
  // cabeza
  c.save(); c.translate(0, hipY); c.rotate(lean); c.translate(0, -hipY + ub);
  c.translate(0, -348); c.rotate(tl);
  const lx = look * 9;
  if (style === 'long') { c.beginPath(); c.moveTo(-66, -10); c.bezierCurveTo(-90, 60, -80, 130, -58, 150); c.lineTo(58, 150); c.bezierCurveTo(80, 130, 90, 60, 66, -10); c.closePath(); c.fillStyle = hair; c.fill(); }
  fillE(-61, 8, 9, 14, skD); fillE(61, 8, 9, 14, skD);
  ell(0, 0, 62, 58); c.fillStyle = rg(-18, -22, 4, 90, [[0, sk], [1, skD]]); c.fill();
  // mejillas
  fillE(-36 + lx, 24, 11, 7, 'rgba(255,110,120,.30)'); fillE(36 + lx, 24, 11, 7, 'rgba(255,110,120,.30)');
  // pelo
  if (style === 'short' || style === 'long') {
    c.beginPath(); c.moveTo(-64, -4); c.bezierCurveTo(-76, -78, 76, -78, 64, -4); c.quadraticCurveTo(52, -38, 22, -34); c.quadraticCurveTo(0, -20, -18, -34); c.quadraticCurveTo(-48, -30, -64, -4); c.closePath(); c.fillStyle = hair; c.fill();
    c.beginPath(); c.moveTo(-40, -52); c.quadraticCurveTo(-10, -70, 30, -56); c.strokeStyle = 'rgba(255,255,255,.18)'; c.lineWidth = 6; c.lineCap = 'round'; c.stroke();
  } else if (style === 'cap') {
    c.beginPath(); c.moveTo(-66, -22); c.bezierCurveTo(-76, -98, 76, -98, 66, -22); c.closePath(); c.fillStyle = cap; c.fill();
    c.beginPath(); c.moveTo(-44, -66); c.quadraticCurveTo(-8, -86, 36, -70); c.strokeStyle = 'rgba(255,255,255,.28)'; c.lineWidth = 8; c.lineCap = 'round'; c.stroke();
    ell(lx * 0.6, -19, 71, 12); c.fillStyle = 'rgba(0,0,0,.22)'; c.fill();
    ell(lx * 0.6, -24, 74, 13); c.fillStyle = capD; c.fill();
    circle(lx * 0.3, -70, 9, '#ffffff'); circle(lx * 0.3, -70, 5, cap);
  }
  // ojos
  for (const sd of [-1, 1]) {
    const ex = sd * 23 + lx, ey = 4;
    if (eyes === 'closed') { c.beginPath(); c.arc(ex, ey - 4, 12, 0.15 * Math.PI, 0.85 * Math.PI); c.strokeStyle = '#3a2418'; c.lineWidth = 5; c.lineCap = 'round'; c.stroke(); }
    else if (eyes === 'happy') { c.beginPath(); c.arc(ex, ey + 8, 12, 1.12 * Math.PI, 1.88 * Math.PI); c.strokeStyle = '#3a2418'; c.lineWidth = 5; c.lineCap = 'round'; c.stroke(); }
    else { const er = eyes === 'wide' ? 1.18 : 1; fillE(ex, ey, 14 * er, 16 * bl * er, '#ffffff'); c.save(); ell(ex, ey, 14 * er, 16 * bl * er); c.clip();
    const pr = eyes === 'wide' ? 0.75 : 1; circle(ex + look * 5, ey + 1, 9 * pr, '#3a2418'); circle(ex + look * 5, ey + 1, 5 * pr, '#120a06'); circle(ex + look * 5 + 3, ey - 3, 3.2, '#fff'); c.restore(); }
    // cejas
    const by = ey - 21 - brow; const sl = mood === 'worry' ? -sd * 0.38 : mood === 'mad' ? sd * 0.4 : 0;
    c.save(); c.translate(ex, by); c.rotate(sl); line([[-11, 0], [11, mood === 'worry' ? -2 : 0]], 5, hair); c.restore();
  }
  // nariz
  c.beginPath(); c.moveTo(lx * 1.2 - 5, 24); c.quadraticCurveTo(lx * 1.2, 30, lx * 1.2 + 5, 24); c.strokeStyle = skD; c.lineWidth = 3.5; c.lineCap = 'round'; c.stroke();
  // boca
  const mx = lx * 1.1, my = 40; c.lineCap = 'round';
  if (mood === 'smile') { c.beginPath(); c.arc(mx, my - 6, 14, 0.15 * Math.PI, 0.85 * Math.PI); c.strokeStyle = '#7a3328'; c.lineWidth = 4.5; c.stroke(); }
  else if (mood === 'big') { c.beginPath(); c.moveTo(mx - 18, my - 6); c.quadraticCurveTo(mx, my + 26, mx + 18, my - 6); c.closePath(); c.fillStyle = '#7a2a22'; c.fill(); c.save(); c.clip(); fillE(mx, my + 14, 10, 7, '#ee7a82'); fillR(mx - 15, my - 8, 30, 7, 3, '#fff'); c.restore(); }
  else if (mood === 'worry') { c.beginPath(); c.arc(mx, my + 12, 12, 1.15 * Math.PI, 1.85 * Math.PI); c.strokeStyle = '#7a3328'; c.lineWidth = 4.5; c.stroke(); }
  else if (mood === 'o') { fillE(mx, my + 4, 9, 12, '#7a2a22'); fillE(mx, my + 9, 6, 5, '#ee7a82'); }
  else if (mood === 'calm') { c.beginPath(); c.moveTo(mx - 10, my); c.quadraticCurveTo(mx, my + 5, mx + 10, my); c.strokeStyle = '#7a3328'; c.lineWidth = 4.5; c.stroke(); }
  if (sweat) { c.save(); c.translate(60, -24 + Math.sin(sweat * 6) * 3); c.beginPath(); c.moveTo(0, -14); c.quadraticCurveTo(12, 6, 0, 12); c.quadraticCurveTo(-12, 6, 0, -14); c.fillStyle = '#8fd3ff'; c.fill(); c.restore(); }
  c.restore();
  if (armsOver && !noArms) drawArms();
  c.restore();
}

// ---------- serpiente ----------
export function snakeChain(pts, o = {}) {
  const { base = '#4fb84a', dark = '#2f8a3b', light = '#86dc72', scale = 1, t = 0, headDir = null } = o;
  const n = pts.length; const rad = (i) => { const u = i / (n - 1); return scale * (u < 0.1 ? lerp(5, 17, u / 0.1) : u < 0.86 ? 17 : lerp(17, 13, (u - 0.86) / 0.14)); };
  for (let i = 0; i < n; i++) circle(pts[i][0], pts[i][1], rad(i) + 3, dark);
  for (let i = 0; i < n; i++) circle(pts[i][0], pts[i][1], rad(i), base);
  for (let i = 0; i < n; i++) circle(pts[i][0] - 3, pts[i][1] - 5, rad(i) * 0.45, light + '88');
  for (let i = 4; i < n - 3; i += 4) { const r = rad(i); ell(pts[i][0], pts[i][1] - r * 0.15, r * 0.55, r * 0.38); c.fillStyle = dark; c.fill(); }
  // cabeza
  const h = pts[n - 1], p2 = pts[n - 3]; const ang = headDir !== null ? headDir : Math.atan2(h[1] - p2[1], h[0] - p2[0]);
  c.save(); c.translate(h[0], h[1]); c.rotate(ang);
  ell(6, 0, 30 * scale, 21 * scale); c.fillStyle = dark; c.fill(); ell(6, 0, 28 * scale, 19 * scale); c.fillStyle = base; c.fill();
  ell(10, -7 * scale, 16 * scale, 5 * scale); c.fillStyle = light + '66'; c.fill();
  circle(12 * scale, -6 * scale, 6.5 * scale, '#fff3a0'); fillE(12.5 * scale, -6 * scale, 2 * scale, 5 * scale, '#111'); circle(13 * scale, -8 * scale, 1.6 * scale, '#fff');
  circle(30 * scale, -2 * scale, 1.8 * scale, dark);
  const fl = Math.max(0, Math.sin(t * 9)) > 0.2; if (fl) { line([[34 * scale, 3 * scale], [52 * scale, 3 * scale]], 2.5, '#e0243a'); line([[52 * scale, 3 * scale], [60 * scale, -2 * scale]], 2.5, '#e0243a'); line([[52 * scale, 3 * scale], [60 * scale, 8 * scale]], 2.5, '#e0243a'); }
  c.restore();
}
// espiral + cuello. head = [x,y]
export function coilPoints(cx, cy, head, o = {}) {
  const { turns = 2.3, r0 = 78, r1 = 32, flat = 0.34, N = 70, neck = 20, lift = 90 } = o;
  const pts = []; const K = N - neck;
  for (let j = 0; j < K; j++) { const u = j / (K - 1); const th = Math.PI * 2 * turns * u + 0.4; const r = lerp(r0, r1, u); pts.push([cx + Math.cos(th) * r, cy + Math.sin(th) * r * flat - u * 16]); }
  const P0 = pts[pts.length - 1];
  for (let j = 1; j <= neck; j++) {
    const u = j / neck, a = 1 - u; const c1 = [P0[0] - 10, P0[1] - lift * 0.9], c2 = [head[0] - (head[0] - P0[0]) * 0.1 - 0, head[1] + lift * 0.5];
    pts.push([a * a * a * P0[0] + 3 * a * a * u * c1[0] + 3 * a * u * u * c2[0] + u * u * u * head[0], a * a * a * P0[1] + 3 * a * a * u * c1[1] + 3 * a * u * u * c2[1] + u * u * u * head[1]]);
  }
  return pts;
}
export function slitherPoints(hx, hy, dir, t, N = 60, gap = 9, amp = 12) {
  const pts = []; for (let i = N - 1; i >= 0; i--) { const k = N - 1 - i; pts.push([hx - dir * k * gap, hy + Math.sin(t * 6 - k * 0.35) * amp * Math.min(1, k / 6)]); } return pts;
}

// ---------- fondos ----------
const treeData = []; resetRnd(5);
for (let i = 0; i < 26; i++) treeData.push({ x: -260 + i * 62 + rnd() * 30, s: 0.8 + rnd() * 0.7, c: rnd() > 0.5 ? 0 : 1 });
const cloudData = [[80, 150, 1], [420, 100, 0.8], [640, 230, 1.2], [-100, 260, 0.9], [900, 130, 1]];
const tuftData = []; for (let i = 0; i < 70; i++) tuftData.push([-300 + rnd() * 1400, 1010 + rnd() * 270, 0.6 + rnd() * 0.8, rnd()]);
const flowerData = []; for (let i = 0; i < 22; i++) flowerData.push([-250 + rnd() * 1300, 1020 + rnd() * 240, rnd() > 0.5 ? '#ffd23f' : '#ff7a8a']);
function layer(cx, cy, z, f, draw) {
  const lcx = 360 + (cx - 360) * f, lcy = 640 + (cy - 640) * f, lz = 1 + (z - 1) * f;
  c.save(); c.translate(W / 2, H / 2); c.scale(lz, lz); c.translate(-lcx, -lcy); draw(); c.restore();
}
export function bgOutdoor(cx = 360, cy = 640, z = 1, t = 0, o = {}) {
  const { top = '#4d9ff0', mid = '#8ccdf7', bot = '#dff3ff', grass = ['#9be06a', '#6fbf4e'] } = o;
  c.fillStyle = lg(0, 0, 0, 900, [[0, top], [0.55, mid], [1, bot]]); c.fillRect(0, 0, W, H);
  layer(cx, cy, z, 0.05, () => { circle(560, 150, 70, 'rgba(255,244,190,.35)'); circle(560, 150, 46, '#fff2b0'); });
  layer(cx, cy, z, 0.12, () => { cloudData.forEach(([x, y, s]) => { const xx = x + t * 4 * s; c.save(); c.translate(xx, y); c.scale(s, s); [[0, 0, 44], [46, 8, 34], [-46, 10, 30], [14, -22, 34], [86, 16, 22]].forEach(([dx, dy, r]) => circle(dx, dy, r, '#ffffff')); fillE(20, 30, 110, 12, 'rgba(180,205,235,.5)'); c.restore(); }); });
  layer(cx, cy, z, 0.25, () => { c.beginPath(); c.moveTo(-400, 880); for (let x = -400; x <= 1200; x += 40) c.lineTo(x, 760 + Math.sin(x * 0.006) * 50 + Math.sin(x * 0.017) * 18); c.lineTo(1200, 1000); c.lineTo(-400, 1000); c.closePath(); c.fillStyle = '#9bd68a'; c.fill(); });
  layer(cx, cy, z, 0.4, () => { c.beginPath(); c.moveTo(-400, 900); for (let x = -400; x <= 1200; x += 40) c.lineTo(x, 830 + Math.sin(x * 0.009 + 2) * 36); c.lineTo(1200, 1000); c.lineTo(-400, 1000); c.closePath(); c.fillStyle = '#7ccb6a'; c.fill(); });
  layer(cx, cy, z, 0.7, () => {
    treeData.forEach((tr) => {
      const x = tr.x, y = 900, s = tr.s; c.save(); c.translate(x, y); c.scale(s, s);
      fillR(-9, -84, 18, 86, 6, '#8a5a33'); fillR(-9, -84, 7, 86, 4, 'rgba(0,0,0,.14)');
      const g1 = tr.c ? '#46b05a' : '#3a9c4c', g2 = tr.c ? '#66c96e' : '#58b866';
      circle(0, -118, 52, g1); circle(-32, -92, 36, g1); circle(34, -90, 38, g1); circle(-6, -132, 44, g2); circle(-18, -150, 22, 'rgba(255,255,255,.12)');
      c.restore();
    });
  });
  layer(cx, cy, z, 1, () => {
    c.fillStyle = lg(0, 880, 0, 1280, [[0, grass[0]], [1, grass[1]]]); c.fillRect(-500, 880, 1700, 700);
    c.beginPath(); c.moveTo(-500, 920); c.lineTo(1200, 920); c.lineTo(1200, 1010); c.lineTo(-500, 1010); c.closePath(); c.fillStyle = '#e7c48a'; c.fill();
    c.fillStyle = lg(0, 920, 0, 1010, [[0, 'rgba(160,110,60,.28)'], [0.25, 'rgba(160,110,60,0)'], [1, 'rgba(160,110,60,.12)']]); c.fillRect(-500, 920, 1700, 90);
    fillR(-500, 1006, 1700, 7, 0, 'rgba(110,160,60,.5)');
    tuftData.forEach(([x, y, s, r]) => { c.save(); c.translate(x, y); c.scale(s, s); line([[0, 0], [-6, -22]], 4, '#4aa84a'); line([[0, 0], [2, -28]], 4, '#58b957'); line([[0, 0], [9, -20]], 4, '#3f9a40'); c.restore(); });
    flowerData.forEach(([x, y, col]) => { circle(x, y - 14, 6, col); circle(x, y - 14, 2.4, '#fff7c4'); line([[x, y], [x, y - 12]], 3, '#3f9a40'); });
  });
}
export function bgSolid(a = '#e8f4ff', b = '#cfe6ff') { c.fillStyle = lg(0, 0, 0, H, [[0, a], [1, b]]); c.fillRect(0, 0, W, H); for (let i = 0; i < 14; i++) circle((i * 197) % 760, (i * 331) % 1300, 40 + (i % 4) * 20, 'rgba(255,255,255,.35)'); }
export function bgDark(a = '#1f3a63', b = '#122441') { c.fillStyle = lg(0, 0, 0, H, [[0, a], [1, b]]); c.fillRect(0, 0, W, H); for (let i = 0; i < 18; i++) circle((i * 173) % 760, (i * 311) % 1300, 4 + (i % 3) * 3, 'rgba(255,255,255,.05)'); }

// ---------- tiempo y subtítulos ----------
export const subStyle = { size: 40, y: 150, gap: 11 };
function buildChunks(line) {
  const ws = line.text.split(/\s+/);
  const weights = ws.map((w) => w.replace(/[^\p{L}\p{N}]/g, '').length + 1.5 + (/[,.;:?!]$/.test(w) ? 2.5 : 0));
  const tot = weights.reduce((a, b) => a + b, 0); let acc = 0; const out = [];
  ws.forEach((w, i) => { out.push({ w, s: line.start + (acc / tot) * line.dur }); acc += weights[i]; });
  const chunks = []; let cur = [];
  out.forEach((o) => { cur.push(o); const len = cur.map((x) => x.w).join(' ').length; if (cur.length >= 4 || /[,.;:?!]$/.test(o.w) || len > 24) { chunks.push(cur); cur = []; } });
  if (cur.length) chunks.push(cur); return chunks;
}
export function prepareLines(TL) { const lines = TL.lines; lines.forEach((l, i) => { l.end = i + 1 < lines.length ? lines[i + 1].start : TL.total; l.chunks = buildChunks(l); }); return lines; }
export function drawSubs(lines, t) {
  let chunk = null; for (const l of lines) for (const ch of l.chunks) if (t >= ch[0].s - 0.02) chunk = ch; if (!chunk) return;
  const shown = chunk.filter((x) => t >= x.s - 0.02), cur = shown.length - 1;
  c.font = `800 ${subStyle.size}px Inter, sans-serif`; c.textBaseline = 'alphabetic';
  const widths = shown.map((s) => c.measureText(s.w).width), full = chunk.map((s) => c.measureText(s.w).width);
  const total = full.reduce((a, b) => a + b, 0) + subStyle.gap * (chunk.length - 1);
  let x = (W - total) / 2; const y = subStyle.y;
  c.shadowColor = 'rgba(10,25,50,0.55)'; c.shadowBlur = 10; c.shadowOffsetY = 2;
  shown.forEach((s, i) => {
    const age = t - s.s, pop = i === cur ? 1 + 0.1 * Math.max(0, 1 - age * 7) : 1;
    c.save(); c.translate(x + widths[i] / 2, y - 14); c.scale(pop, pop); c.textAlign = 'center'; c.lineJoin = 'round'; c.lineWidth = 8; c.strokeStyle = i === cur ? 'rgba(15,45,95,0.55)' : 'rgba(15,45,95,0.35)'; c.strokeText(s.w, 0, 14); c.fillStyle = i === cur ? '#ffffff' : 'rgba(255,255,255,0.6)'; c.fillText(s.w, 0, 14); c.restore();
    x += widths[i] + subStyle.gap;
  });
  shadowOff();
}

// ---------- planos y transiciones ----------
export function shots(lt, d, cuts, fns, trans = [], bg = '#0d1a2e') {
  let i = 0; for (let k = 0; k < cuts.length; k++) if (lt >= cuts[k]) i = k;
  const st = lt - cuts[i], sd = (i + 1 < cuts.length ? cuts[i + 1] : d) - cuts[i];
  const tt = trans[i] || (i % 2 ? 'slide' : 'zoom'); const e = easeOut(st / 0.24);
  c.fillStyle = bg; c.fillRect(0, 0, W, H); c.save();
  if (tt === 'zoom') { const z = lerp(1.14, 1, e); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2); }
  else if (tt === 'slide') { const z = lerp(1.1, 1, e); c.translate(W / 2 + lerp(70, 0, e), H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2); }
  else if (tt === 'up') { const z = lerp(1.1, 1, e); c.translate(W / 2, H / 2 + lerp(70, 0, e)); c.scale(z, z); c.translate(-W / 2, -H / 2); }
  fns[i](st, sd); c.restore();
}
export function shake(st, t0, dur = 0.35, amp = 10) { const a = st - t0; if (a < 0 || a > dur) return; const k = 1 - a / dur; c.translate(Math.sin(a * 90) * amp * k, Math.cos(a * 70) * amp * k * 0.6); }
// ---------- utilería ----------
export function badge(n, x, y, a) { if (a <= 0) return; c.save(); c.translate(x, y); c.scale(a, a); shadowOn(12, 6, 0.3); circle(0, 0, 46, '#ff7a2f'); shadowOff(); circle(0, 0, 38, '#ff9450'); c.fillStyle = '#fff'; c.font = '900 52px Inter, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(String(n), 0, 3); c.textBaseline = 'alphabetic'; c.restore(); }
export function stopwatch(x, y, s, t, a = 1) {
  if (a <= 0) return; c.save(); c.translate(x, y); c.scale(s * a, s * a); shadowOn(14, 6, 0.3);
  fillR(-14, -78, 28, 22, 6, '#e8362d'); circle(0, 0, 64, '#e8362d'); shadowOff(); circle(0, 0, 52, '#ffffff');
  for (let i = 0; i < 12; i++) { const an = (i / 12) * Math.PI * 2; line([[Math.sin(an) * 42, -Math.cos(an) * 42], [Math.sin(an) * 48, -Math.cos(an) * 48]], 3, '#9aa6b6'); }
  c.save(); c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 40, -Math.PI / 2, -Math.PI / 2 + ((t * 0.9) % 1) * Math.PI * 2); c.closePath(); c.fillStyle = 'rgba(232,54,45,.18)'; c.fill(); c.restore();
  const an = t * Math.PI * 2 * 0.9; line([[0, 0], [Math.sin(an) * 38, -Math.cos(an) * 38]], 5, '#e8362d'); circle(0, 0, 6, '#2c3442'); c.restore();
}
export function phoneBig(x, y, s, screen, rot = 0) {
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); shadowOn(26, 12, 0.35); rr(-110, -220, 220, 440, 34); c.fillStyle = '#1d2033'; c.fill(); shadowOff();
  c.save(); rr(-98, -206, 196, 412, 24); c.clip(); screen(); c.restore(); fillR(-30, -200, 60, 12, 6, '#1d2033'); c.restore();
}
export function vial(x, y, s, a = 1) {
  if (a <= 0) return; c.save(); c.translate(x, y); c.scale(s * a, s * a); shadowOn(12, 6, 0.25);
  rr(-34, -70, 68, 130, 18); c.fillStyle = 'rgba(220,240,255,.9)'; c.fill(); shadowOff();
  c.save(); rr(-34, -70, 68, 130, 18); c.clip(); c.fillStyle = lg(0, -20, 0, 60, [[0, '#5fd0ff'], [1, '#2f86ff']]); c.fillRect(-40, -10, 80, 80); c.restore();
  fillR(-40, -96, 80, 30, 8, '#e8362d'); fillR(-26, 4, 52, 34, 6, '#ffffff'); fillR(-8, 10, 16, 22, 2, '#e8362d'); fillR(-15, 17, 30, 8, 2, '#e8362d');
  fillR(-24, -60, 10, 50, 5, 'rgba(255,255,255,.6)'); c.restore();
}
export function speedLines(t, y0, y1, n = 10, col = 'rgba(255,255,255,.7)') { for (let i = 0; i < n; i++) { const y = y0 + ((i * 137) % (y1 - y0)); const x = W + 200 - ((t * 1400 + i * 260) % (W + 600)); line([[x, y], [x + 90 + (i % 3) * 40, y]], 4 + (i % 2) * 2, col); } }
export function pauseIcon(x, y, s = 1, a = 1) { if (a <= 0) return; c.save(); c.translate(x, y); c.scale(s * a, s * a); shadowOn(10, 4, 0.3); circle(0, 0, 38, '#3a7bff'); shadowOff(); fillR(-14, -16, 10, 32, 3, '#fff'); fillR(4, -16, 10, 32, 3, '#fff'); c.restore(); }
export function textPill(txt, x, y, col = '#ff7a2f', a = 1, size = 44) { if (a <= 0) return; c.save(); c.translate(x, y); c.scale(a, a); c.font = `900 ${size}px Inter, sans-serif`; const w = c.measureText(txt).width + 50; shadowOn(14, 6, 0.3); rr(-w / 2, -size * 0.85, w, size * 1.5, size * 0.75); c.fillStyle = col; c.fill(); shadowOff(); c.fillStyle = '#fff'; c.textAlign = 'center'; c.fillText(txt, 0, size * 0.28); c.restore(); }
