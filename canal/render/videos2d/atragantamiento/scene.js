export default function (L, LINES) {
  const { c, W, H, lerp, clamp01, ease, easeOut, easeBack, lg, rg, rr, fillE, fillR, circle, line, shadowOn, shadowOff, camBegin, camEnd,
    iconX, iconCheck, iconWarn, iconHeart, drawChar, bgSolid, bgDark, shots, shake, badge, stopwatch, phoneBig, textPill } = L;

  const VIC = { skin: 'dark', shirt: '#f2b134', shirtD: '#d39a22', pants: '#3a4a6b', pantsD: '#2c3a56', shoes: '#2c2c2c', hair: '#1a1a1a', style: 'short' };
  const RES = { skin: 'light', shirt: '#e2506a', shirtD: '#c23d57', pants: '#4f6fa8', pantsD: '#3e5a8c', shoes: '#f4f4f4', hair: '#7a3b1e', style: 'long' };
  const DOC = { skin: 'tan', coat: true, pants: '#6fa8dc', pantsD: '#5a8fc4', shoes: '#f4f4f4', hair: '#2a1a14', style: 'short' };
  const GY = 985;

  // ---------- utilidades ----------
  const wt = (li, word, n = 0) => { const l = LINES[li]; for (const x of l.chunks.flat()) if (x.w.replace(/[^\p{L}\p{N}]/gu, '') === word && n-- === 0) return Math.max(0, x.s - l.start - 0.1); throw new Error('word ' + word); };
  const pop = (st, t0, dur = 0.35) => easeBack((st - t0) / dur);
  const sparkle = (x, y, r, a = 1) => { if (r <= 0) return; c.save(); c.translate(x, y); c.globalAlpha = clamp01(a); c.beginPath(); for (let i = 0; i < 8; i++) { const rad = i % 2 ? r * 0.25 : r; const an = (i / 8) * Math.PI * 2 - Math.PI / 2; c.lineTo(Math.cos(an) * rad, Math.sin(an) * rad); } c.closePath(); c.fillStyle = '#fff7b0'; c.fill(); c.restore(); };
  const starburst = (x, y, r, rot, a = 1, col = '#ffd23f', edge = '#ff6a2a') => { if (a <= 0 || r <= 0) return; c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha = clamp01(a); c.beginPath(); for (let i = 0; i < 20; i++) { const rad = i % 2 ? r * 0.55 : r; const an = (i / 20) * Math.PI * 2; c.lineTo(Math.cos(an) * rad, Math.sin(an) * rad); } c.closePath(); c.fillStyle = col; c.fill(); c.lineWidth = 6; c.strokeStyle = edge; c.lineJoin = 'round'; c.stroke(); c.restore(); };
  const arrowHead = (x, y, dir, col, s = 1) => { c.save(); c.translate(x, y); c.rotate(dir); c.beginPath(); c.moveTo(0, 0); c.lineTo(-22 * s, -14 * s); c.lineTo(-22 * s, 14 * s); c.closePath(); c.fillStyle = col; c.fill(); c.restore(); };
  const arrow = (x0, y0, x1, y1, col, w = 10, s = 1.4) => { const d = Math.atan2(y1 - y0, x1 - x0); line([[x0, y0], [x1 - Math.cos(d) * 18 * s, y1 - Math.sin(d) * 18 * s]], w, col); arrowHead(x1, y1, d, col, s); };
  const comic = (txt, x, y, a, rot = -0.12, size = 54) => { if (a <= 0) return; c.save(); c.translate(x, y); c.rotate(rot); c.scale(a, a); starburst(0, 0, size * 1.9, 0.2, 1, '#ffffff', '#2c3442'); c.fillStyle = '#e8362d'; c.font = `900 ${size}px Inter, sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(txt, 0, 2); c.textBaseline = 'alphabetic'; c.restore(); };

  // cinemática del muñeco: local <-> mundo (incluye inclinación alrededor de la cadera)
  const toW = (p, lx, ly) => { const ln = p.lean || 0, f = p.flip || 1, ry = ly + 150; const x = lx * Math.cos(ln) - ry * Math.sin(ln), y = lx * Math.sin(ln) + ry * Math.cos(ln) - 150; return [p.x + p.s * f * x, p.y + p.s * (y + (p.bob || 0))]; };
  const toL = (p, wx, wy) => { const ln = -(p.lean || 0), f = p.flip || 1; const x = (wx - p.x) / (p.s * f), y = (wy - p.y) / p.s - (p.bob || 0) + 150; return [x * Math.cos(ln) - y * Math.sin(ln), x * Math.sin(ln) + y * Math.cos(ln) - 150]; };
  const ik = (side, tx, ty) => {
    const sx = side * 58, sy = -256, dx = tx - sx, dy = ty - sy; const D = Math.min(Math.max(Math.hypot(dx, dy), 4), 125.5);
    const th = Math.atan2(dx, dy), al = Math.acos(clamp01(((64 * 64 + D * D - 62 * 62) / (2 * 64 * D) + 1) / 2) * 2 - 1);
    let best = null; for (const sg of [1, -1]) { const a1 = th + sg * al, ex = sx + Math.sin(a1) * 64, ey = sy + Math.cos(a1) * 64, sc = side * ex; if (!best || sc > best.sc) best = { sc, a1, a2: Math.atan2(tx - ex, ty - ey) }; }
    return [best.a1, best.a2];
  };
  const reach = (p, side, wx, wy) => { const [lx, ly] = toL(p, wx, wy); return ik(side, lx, ly); };
  const handW = (p, side) => { const a = side < 0 ? p.armL : p.armR; const ex = side * 58 + Math.sin(a[0]) * 64, ey = -256 + Math.cos(a[0]) * 64; return toW(p, ex + Math.sin(a[1]) * 62, ey + Math.cos(a[1]) * 62); };
  const throat = (p) => ({ ...p, armsOver: true, armL: ik(-1, -14, -284), armR: ik(1, 14, -284) });

  // ---------- escenario: comedor ----------
  const room = (cx, cy, z, T) => {
    c.fillStyle = '#ffe3bf'; c.fillRect(0, 0, W, H);
    camBegin(cx, cy, z);
    c.fillStyle = lg(0, -300, 0, 985, [[0, '#ffeacc'], [1, '#ffd6a3']]); c.fillRect(-500, -400, 1720, 1385);
    // ventana
    c.save(); c.translate(470, 330); shadowOn(14, 6, 0.15); fillR(-150, -170, 300, 330, 18, '#ffffff'); shadowOff();
    rr(-130, -150, 260, 290, 10); c.fillStyle = lg(0, -150, 0, 140, [[0, '#7cc4f5'], [1, '#d4f0ff']]); c.fill();
    c.save(); rr(-130, -150, 260, 290, 10); c.clip(); circle(-40 + Math.sin(T * 0.2) * 20, -70, 34, 'rgba(255,255,255,.9)'); circle(-10 + Math.sin(T * 0.2) * 20, -80, 40, 'rgba(255,255,255,.9)'); circle(-70, 140, 120, '#8fd16a'); circle(90, 150, 110, '#7cc35a'); c.restore();
    fillR(-6, -150, 12, 290, 0, '#ffffff'); fillR(-130, -12, 260, 12, 0, '#ffffff');
    c.fillStyle = '#f26d6d'; c.beginPath(); c.moveTo(-170, -190); c.quadraticCurveTo(-120, 0, -160, 190); c.lineTo(-110, 190); c.quadraticCurveTo(-90, 0, -100, -190); c.closePath(); c.fill();
    c.beginPath(); c.moveTo(170, -190); c.quadraticCurveTo(120, 0, 160, 190); c.lineTo(110, 190); c.quadraticCurveTo(90, 0, 100, -190); c.closePath(); c.fill();
    fillR(-200, -200, 400, 16, 8, '#b36a3a'); c.restore();
    // cuadro
    c.save(); c.translate(130, 380); c.rotate(-0.03); shadowOn(10, 5, 0.15); fillR(-80, -60, 160, 120, 8, '#8a5a33'); shadowOff(); fillR(-66, -46, 132, 92, 4, '#bfe3ff'); c.beginPath(); c.moveTo(-66, 46); c.lineTo(-20, -6); c.lineTo(10, 26); c.lineTo(34, 4); c.lineTo(66, 46); c.closePath(); c.fillStyle = '#6fbf4e'; c.fill(); circle(36, -20, 12, '#ffd23f'); c.restore();
    // lámpara
    line([[260, -400], [260, 150]], 4, '#5a4636'); c.save(); c.translate(260, 150); c.rotate(Math.sin(T * 1.1) * 0.03); c.beginPath(); c.moveTo(-60, 60); c.lineTo(-24, 0); c.lineTo(24, 0); c.lineTo(60, 60); c.closePath(); c.fillStyle = '#2fb5a8'; c.fill(); fillE(0, 62, 60, 10, '#fff6c8'); c.restore();
    c.fillStyle = 'rgba(255,246,200,.18)'; c.beginPath(); c.moveTo(200, 210); c.lineTo(320, 210); c.lineTo(460, 985); c.lineTo(60, 985); c.closePath(); c.fill();
    // zócalo y suelo
    c.fillStyle = '#f0b37a'; c.fillRect(-500, 760, 1720, 225); for (let i = -6; i < 16; i++) fillR(i * 80, 780, 4, 190, 2, 'rgba(160,90,40,.18)'); fillR(-500, 752, 1720, 14, 0, '#d9935a');
    c.fillStyle = lg(0, 985, 0, 1500, [[0, '#c98b5a'], [1, '#a86e43']]); c.fillRect(-500, 985, 1720, 600);
    for (let i = 0; i < 6; i++) fillR(-500, 1020 + i * 70, 1720, 3, 0, 'rgba(90,50,20,.18)');
  };
  const table = (x, y = GY, food = 1) => {
    c.save(); c.translate(x, y); fillE(0, 4, 180, 14, 'rgba(60,30,10,.2)'); fillR(-150, -150, 16, 150, 6, '#8a5a33'); fillR(134, -150, 16, 150, 6, '#8a5a33');
    shadowOn(10, 6, 0.2); fillR(-185, -168, 370, 26, 10, '#b97a47'); shadowOff(); fillR(-185, -168, 370, 9, 5, '#d69a62');
    fillR(-170, -150, 340, 30, 0, '#ffffff'); for (let i = 0; i < 8; i++) fillR(-170 + i * 44, -150, 22, 30, 0, '#f26d6d');
    fillE(40, -172, 66, 14, '#e6edf5'); fillE(40, -176, 54, 10, '#ffffff');
    if (food > 0) { fillE(30, -182, 22 * food, 10 * food, '#c96a2e'); fillE(58, -180, 16 * food, 8 * food, '#e8b04a'); circle(44, -186, 6 * food, '#6fbf4e'); }
    c.save(); c.translate(-90, -168); rr(-18, -60, 36, 60, 8); c.fillStyle = 'rgba(190,230,255,.6)'; c.fill(); fillR(-15, -36, 30, 33, 6, 'rgba(90,170,240,.6)'); c.restore();
    c.restore();
  };
  const fork = (x, y, rot) => { c.save(); c.translate(x, y); c.rotate(rot); fillR(-4, -6, 8, 70, 4, '#b8c2ce'); for (let i = -1; i <= 1; i++) fillR(i * 7 - 2, -34, 4, 30, 2, '#b8c2ce'); fillR(-10, -10, 20, 8, 4, '#b8c2ce'); circle(0, -40, 9, '#c96a2e'); c.restore(); };

  // ---------- diagramas ----------
  const airway = (st, mode = 'block') => {
    bgDark('#1d3557', '#0f1d33');
    c.save(); c.translate(360, 0);
    // pulmones
    for (const s of [-1, 1]) { c.save(); c.translate(s * 120, 900); c.beginPath(); c.moveTo(0, -170); c.bezierCurveTo(s * 120, -170, s * 130, 60, s * 80, 150); c.quadraticCurveTo(0, 170, -s * 20, 120); c.lineTo(-s * 30, -120); c.quadraticCurveTo(-s * 20, -170, 0, -170); c.closePath(); c.fillStyle = '#ff8fa3'; c.fill(); c.strokeStyle = '#ffb3c1'; c.lineWidth = 5; c.stroke(); c.restore(); }
    // tráquea
    c.fillStyle = '#ffc2cc'; rr(-36, 300, 72, 470, 30); c.fill(); for (let y = 330; y < 760; y += 34) fillR(-36, y, 72, 8, 4, '#ffa6b5');
    line([[0, 760], [-90, 820]], 40, '#ffc2cc'); line([[0, 760], [90, 820]], 40, '#ffc2cc');
    // boca (perfil simple arriba)
    fillE(0, 268, 90, 46, '#ffc2cc'); fillE(0, 262, 60, 22, '#c8405a');
    // bloqueo
    let by = 520; if (mode === 'finger') by = lerp(520, 680, ease(clamp01((st - 0.6) / 1.2)));
    const pulse = 1 + Math.sin(st * 8) * 0.04;
    c.save(); c.translate(0, by); c.scale(pulse, pulse); shadowOn(12, 6, 0.4); c.beginPath(); c.moveTo(-34, -20); c.bezierCurveTo(-30, -48, 26, -52, 36, -18); c.bezierCurveTo(48, 14, 18, 40, -6, 36); c.bezierCurveTo(-36, 32, -42, 6, -34, -20); c.fillStyle = '#e88a2e'; c.fill(); shadowOff(); fillE(-8, -18, 12, 6, 'rgba(255,255,255,.35)'); c.restore();
    // partículas de aire que se detienen
    for (let i = 0; i < 9; i++) { const u = (st * 0.9 + i / 9) % 1; let y = lerp(150, by - 50, u); const x = Math.sin(i * 2.1) * 18; c.globalAlpha = Math.min(1, u * 5) * (u > 0.85 ? (1 - u) / 0.15 : 1); circle(x, y, 10, '#9fe3ff'); } c.globalAlpha = 1;
    if (mode === 'finger') {
      const fy = lerp(180, by - 80, ease(clamp01((st - 0.3) / 1.4)));
      c.save(); c.translate(0, fy); rr(-26, -260, 52, 260, 26); c.fillStyle = '#c98458'; c.fill(); rr(-18, -30, 36, 26, 10); c.fillStyle = '#f3c9a5'; c.fill(); c.restore();
      if (st > 1.2) { arrow(150, 520, 150, 720, '#ff3b3b', 12, 1.6); }
    }
    c.restore();
    if (mode === 'block' && st > 0.6) { iconX(560, by - 70, 1.3, pop(st, 0.6)); textPill('BLOQUEADO', 360, 1150, '#e8362d', pop(st, 0.8), 42); }
    if (mode === 'finger' && st > 1.4) { iconWarn(560, 420, 1.5, pop(st, 1.4)); }
  };
  const backDiagram = (st) => {
    bgSolid('#fff3e6', '#ffe0c2');
    c.save(); c.translate(360, 720);
    // espalda
    shadowOn(24, 10, 0.18); c.beginPath(); c.moveTo(-230, -230); c.quadraticCurveTo(0, -290, 230, -230); c.bezierCurveTo(260, -60, 210, 220, 170, 360); c.lineTo(-170, 360); c.bezierCurveTo(-210, 220, -260, -60, -230, -230); c.closePath(); c.fillStyle = lg(-230, 0, 230, 0, [[0, '#f2b134'], [1, '#d39a22']]); c.fill(); shadowOff();
    fillR(-40, -330, 80, 110, 30, '#8a5a3a'); circle(0, -380, 90, '#1a1a1a');
    // omóplatos
    for (const s of [-1, 1]) { c.save(); c.translate(s * 110, -100); c.rotate(s * 0.25); c.beginPath(); c.moveTo(-50 * s, -70); c.lineTo(60 * s, -60); c.lineTo(20 * s, 90); c.closePath(); c.strokeStyle = 'rgba(140,80,10,.45)'; c.lineWidth = 6; c.lineJoin = 'round'; c.stroke(); c.restore(); }
    line([[0, -220], [0, 330]], 5, 'rgba(140,80,10,.3)');
    // diana
    const a = clamp01(st / 0.3); c.globalAlpha = a; circle(0, -110, 70, 'rgba(232,54,45,.2)'); c.beginPath(); c.arc(0, -110, 70, 0, Math.PI * 2); c.strokeStyle = '#e8362d'; c.lineWidth = 6; c.setLineDash([12, 10]); c.stroke(); c.setLineDash([]); c.globalAlpha = 1;
    // golpes con el talón de la mano
    const per = 0.42, k = Math.max(0, st - 0.3), ph = (k % per) / per, n = Math.min(5, Math.floor(k / per) + 1);
    const hy = ph < 0.4 ? lerp(-330, -120, ease(ph / 0.4)) : lerp(-120, -330, ease((ph - 0.4) / 0.6));
    if (st > 0.3) { c.save(); c.translate(150, hy); c.rotate(-0.5); shadowOn(14, 6, 0.3); rr(-50, -40, 100, 110, 40); c.fillStyle = '#f3c9a5'; c.fill(); shadowOff(); for (let i = 0; i < 4; i++) rr(-46 + i * 24, -96, 20, 66, 10), c.fill(); fillR(-40, 60, 80, 120, 20, '#e2506a'); c.restore();
      if (ph > 0.38 && ph < 0.7) { const q = (ph - 0.38) / 0.32; c.globalAlpha = 1 - q; c.beginPath(); c.arc(0, -110, 70 + q * 80, 0, Math.PI * 2); c.strokeStyle = '#fff'; c.lineWidth = 8; c.stroke(); c.globalAlpha = 1; } }
    c.restore();
    if (st > 0.3) { c.save(); c.translate(600, 330); circle(0, 0, 62, '#e8362d'); c.fillStyle = '#fff'; c.font = '900 72px Inter'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(String(n), 0, 4); c.textBaseline = 'alphabetic'; c.restore(); }
  };
  const bellyDiagram = (st, sd, thrust) => {
    bgSolid('#eaf6ff', '#cfe6ff');
    c.save(); c.translate(360, 700);
    shadowOn(24, 10, 0.18); c.beginPath(); c.moveTo(-220, -360); c.quadraticCurveTo(0, -400, 220, -360); c.bezierCurveTo(250, -100, 230, 200, 200, 380); c.lineTo(-200, 380); c.bezierCurveTo(-230, 200, -250, -100, -220, -360); c.closePath(); c.fillStyle = lg(-220, 0, 220, 0, [[0, '#f2b134'], [1, '#d39a22']]); c.fill(); shadowOff();
    fillR(-200, 300, 400, 34, 10, '#2c3442'); fillR(-44, -430, 88, 90, 30, '#8a5a3a'); c.beginPath(); c.moveTo(-60, -378); c.quadraticCurveTo(0, -330, 60, -378); c.lineTo(40, -392); c.quadraticCurveTo(0, -360, -40, -392); c.closePath(); c.fillStyle = '#fff'; c.fill();
    // ombligo y esternón
    circle(0, 200, 13, 'rgba(120,70,10,.55)'); textPill('OMBLIGO', 0, 270, '#2c3442', clamp01(st / 0.3), 26);
    c.globalAlpha = 0.5; c.beginPath(); c.moveTo(-60, -330); c.lineTo(60, -330); c.lineTo(0, -120); c.closePath(); c.strokeStyle = 'rgba(120,70,10,.6)'; c.lineWidth = 5; c.setLineDash([10, 8]); c.stroke(); c.setLineDash([]); c.globalAlpha = 1;
    // puño
    const fa = pop(st, 0.25); const push = thrust ? Math.pow(Math.max(0, Math.sin(st * 7)), 4) : 0;
    if (fa > 0) { c.save(); c.translate(0, 110 - push * 40); c.scale(fa * (1 - push * 0.08), fa * (1 - push * 0.08)); shadowOn(14, 6, 0.3); rr(-70, -60, 140, 120, 46); c.fillStyle = '#f3c9a5'; c.fill(); shadowOff(); for (let i = 0; i < 4; i++) line([[-50 + i * 33, -56], [-50 + i * 33, -20]], 4, 'rgba(160,100,60,.5)'); rr(-80, -30, 34, 70, 16); c.fillStyle = '#e9b48d'; c.fill();
      // la otra mano cubriendo
      const ca = thrust ? 1 : clamp01((st - 1.0) / 0.5); if (ca > 0) { c.globalAlpha = ca; rr(-90, -40, 180, 100, 40); c.fillStyle = '#e9b88f'; c.fill(); for (let i = 0; i < 4; i++) line([[-60 + i * 38, -36], [-60 + i * 38, 54]], 4, 'rgba(160,100,60,.45)'); c.globalAlpha = 1; }
      c.restore(); }
    if (thrust) { c.globalAlpha = 0.6 + push * 0.4; c.beginPath(); c.moveTo(0, 300); c.quadraticCurveTo(-10, 120, 0, -60); c.strokeStyle = '#3a7bff'; c.lineWidth = 14; c.stroke(); arrowHead(0, -80, -Math.PI / 2, '#3a7bff', 1.8); c.globalAlpha = 1; textPill('DENTRO Y ARRIBA', 0, -420 + 0, '#3a7bff', pop(st, 0.2), 34); }
    c.restore();
    if (!thrust && st > 1.0) textPill('ENCIMA DEL OMBLIGO', 360, 1170, '#ff7a2f', pop(st, 0.5), 34);
  };
  const thrustScene = (st, T, count, cam = [360, 700, 1.25]) => {
    room(...cam, T); table(-60);
    const per = 0.5, k = Math.max(0, st - 0.2), ph = (k % per) / per, push = ph < 0.35 ? Math.sin((ph / 0.35) * Math.PI) : 0;
    const v = { x: 330, y: GY, s: 1, t: T, mood: 'o', eyes: 'wide', sweat: T, brow: 6, lean: 0.12, bob: -push * 14, squash: push * 0.03 };
    const r = { x: 445, y: GY + 4, s: 1.04, t: T, mood: 'worry', look: -0.8, noArms: true, lean: 0.12 };
    drawChar(RES, r);
    drawChar(VIC, { ...v, armL: ik(-1, -70, -200), armR: ik(1, 40, -330), armsOver: true });
    // brazos de la rescatadora rodeando la cintura
    const [fx, fy] = toW(v, 0, -190 - push * 10);
    for (const s of [-1, 1]) { const [sx, sy] = toW(v, s * 62, -215); line([[sx + s * 10, sy - 6], [fx + s * 26, fy - 4]], 34, RES.shirt); line([[lerp(sx, fx, 0.5) + s * 10, lerp(sy, fy, 0.5)], [fx + s * 20, fy]], 26, '#f3c9a5'); }
    circle(fx, fy, 26, '#f3c9a5'); fillE(fx, fy - 4, 30, 20, '#e9b88f');
    if (push > 0.2) { arrow(fx + 120, fy + 40, fx + 120, fy - 70, '#3a7bff', 10, 1.3); }
    if (count) { const n = Math.min(5, Math.floor(k / per) + 1); c.save(); c.translate(520, 470); c.scale(0.8 + push * 0.1, 0.8 + push * 0.1); circle(0, 0, 62, '#3a7bff'); c.fillStyle = '#fff'; c.font = '900 72px Inter'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(String(n), 0, 4); c.textBaseline = 'alphabetic'; c.restore(); }
    return push;
  };

  const S = [];
  // 0 — gancho
  S.push((lt, d, T) => shots(lt, d, [0, wt(0, 'tienes'), wt(0, 'Y')], [
    (st, sd) => {
      const ch = st > sd * 0.5; c.save(); if (ch) shake(st, sd * 0.5, 0.4, 12);
      room(330, 740, 1.35, T);
      const v = { x: 300, y: GY, s: 1, t: T, look: 0.4 };
      if (!ch) { const bite = (Math.sin(st * 5) + 1) / 2; const hp = [v.x + 20, lerp(v.y - 250, v.y - 300, bite)]; drawChar(VIC, { ...v, mood: bite > 0.7 ? 'o' : 'smile', eyes: 'happy', armR: reach(v, 1, hp[0], hp[1]), armL: [0.1, 0.1], armsOver: true }); fork(hp[0] + 6, hp[1] - 4, -0.3); }
      else { drawChar(VIC, { ...throat(v), mood: 'o', eyes: 'wide', sweat: T, brow: 8, squash: Math.exp(-(st - sd * 0.5) * 7) * Math.sin(st * 30) * 0.06 }); fork(v.x + 120, v.y - 30 + Math.min(0, 0), 1.5); }
      table(470);
      camEnd(); c.restore();
      if (ch) comic('¡!', 560, 430, pop(st, sd * 0.5, 0.3), 0.1, 70);
    },
    (st, sd) => {
      c.save(); shake(st, 0, sd, 3); room(300, 640, 2.2, T);
      const v = throat({ x: 300, y: GY, s: 1, t: T }); drawChar(VIC, { ...v, mood: 'o', eyes: 'wide', sweat: T, brow: 8, tilt: Math.sin(T * 9) * 0.04 });
      camEnd(); c.restore();
      c.fillStyle = 'rgba(232,54,45,.12)'; c.fillRect(0, 0, W, H);
      stopwatch(560, 420, 1.3, T * 2, pop(st, 0.15)); iconWarn(150, 420, 1.3, pop(st, 0.35));
    },
    (st, sd) => {
      bgDark('#173257', '#0b1a33');
      c.save(); const a = pop(st, 0.05); c.translate(360, 700); c.scale(a * 1.6, a * 1.6);
      shadowOn(20, 10, 0.4); c.beginPath(); c.moveTo(-80, -130); c.lineTo(80, -130); c.lineTo(62, 130); c.lineTo(-62, 130); c.closePath(); c.fillStyle = 'rgba(200,235,255,.5)'; c.fill(); shadowOff();
      const lvl = -40 + Math.sin(T * 3) * 4; c.beginPath(); c.moveTo(-80 + (lvl + 130) * 0.07, lvl); c.quadraticCurveTo(0, lvl + 10, 80 - (lvl + 130) * 0.07, lvl); c.lineTo(62, 130); c.lineTo(-62, 130); c.closePath(); c.fillStyle = '#4fb3ff'; c.fill();
      fillR(-60, -110, 14, 200, 7, 'rgba(255,255,255,.5)'); circle(20, 40, 8, 'rgba(255,255,255,.6)'); circle(-10, 80, 6, 'rgba(255,255,255,.6)');
      c.restore();
      c.save(); shake(st, 0.7, 0.35, 12); iconX(520, 900, 2.4, pop(st, 0.65, 0.3)); c.restore();
      textPill('AGUA: NO', 360, 1130, '#e8362d', pop(st, 0.9), 40);
    },
  ], ['zoom', 'zoom', 'up']));
  // 1 — ¿puede toser o hablar?
  S.push((lt, d, T) => shots(lt, d, [0, wt(1, 'Si'), wt(1, 'es')], [
    (st, sd) => {
      room(330, 720, 1.5, T);
      const v = { x: 330, y: GY, s: 1, t: T };
      const cough = Math.pow(Math.max(0, Math.sin(st * 6)), 6);
      drawChar(VIC, { ...v, mood: 'o', eyes: cough > 0.5 ? 'closed' : 'open', brow: 5, lean: -cough * 0.08, armR: ik(1, 10, -300), armL: [0.1, 0.1], armsOver: true, squash: cough * 0.03 });
      camEnd();
      badge(1, 100, 300, pop(st, 0.05));
      textPill('¿TOSE?', 200, 1110, '#ff7a2f', pop(st, 0.6), 40); textPill('¿HABLA?', 520, 1110, '#ff7a2f', pop(st, 1.1), 40);
    },
    (st, sd) => {
      room(380, 720, 1.25, T); table(-40);
      const cough = Math.pow(Math.max(0, Math.sin(st * 7)), 6);
      const v = { x: 270, y: GY, s: 1, t: T };
      drawChar(VIC, { ...v, mood: 'o', eyes: cough > 0.4 ? 'closed' : 'open', brow: 4, lean: -cough * 0.1, armR: ik(1, 10, -300), armL: [0.1, 0.1], armsOver: true, squash: cough * 0.03 });
      const r = { x: 490, y: GY, s: 1, flip: -1, t: T, mood: 'big', eyes: 'happy', look: 0.6 };
      const cheer = Math.sin(T * 8) * 0.15; drawChar(RES, { ...r, armR: [2.6 + cheer, 2.9 + cheer], armL: [-2.6 - cheer, -2.9 - cheer] });
      camEnd();
      for (let i = 0; i < 3; i++) { const a = (st * 1.1 + i / 3) % 1; c.globalAlpha = Math.sin(a * Math.PI) * 0.85; circle(260 - a * 120, 500 - a * 60, 18 + a * 22, '#ffffff'); } c.globalAlpha = 1;
      comic('¡COF!', 150, 420, pop(st, 0.3, 0.25) * (1 + cough * 0.12), -0.2, 46);
    },
    (st, sd) => {
      bgSolid('#eafaf0', '#c9f0d6');
      const cough = Math.pow(Math.max(0, Math.sin(st * 7)), 6);
      c.save(); c.translate(360, 760); c.scale(1.5 + cough * 0.05, 1.5 + cough * 0.05); c.translate(-360, -760);
      drawChar(VIC, { x: 300, y: 1260, s: 1.5, t: T, mood: 'o', eyes: cough > 0.4 ? 'closed' : 'open', brow: 4, armR: [0.1, 0.1], armL: [0.1, 0.1] });
      c.restore();
      comic('¡COF COF!', 520, 430, pop(st, 0.1, 0.25) * (1 + cough * 0.1), 0.1, 40);
      iconCheck(560, 1020, 1.6, pop(st, 0.5));
    },
  ], ['zoom', 'slide', 'up']));
  // 2 — no puede hablar, toser ni respirar
  S.push((lt, d, T) => shots(lt, d, [0, wt(2, 'se'), wt(2, 'el')], [
    (st, sd) => {
      bgDark('#3a1530', '#1a0a1a');
      const items = [['HABLAR', (x, y) => { rr(x - 50, y - 36, 100, 64, 20); c.fillStyle = '#fff'; c.fill(); c.beginPath(); c.moveTo(x - 20, y + 26); c.lineTo(x - 34, y + 48); c.lineTo(x + 2, y + 26); c.fill(); for (let i = -1; i <= 1; i++) circle(x + i * 24, y - 4, 7, '#3a1530'); }],
        ['TOSER', (x, y) => { circle(x - 14, y, 30, '#fff'); circle(x + 20, y - 10, 24, '#fff'); circle(x + 26, y + 18, 18, '#fff'); }],
        ['RESPIRAR', (x, y) => { for (const s of [-1, 1]) fillE(x + s * 26, y + 6, 22, 40, '#ff8fa3'); fillR(x - 6, y - 50, 12, 40, 6, '#ffc2cc'); }]];
      const dur = Math.max(0.5, sd / 3);
      items.forEach(([lab, draw], i) => { const y = 420 + i * 260, a = pop(st, i * dur * 0.8); if (a <= 0) return; c.save(); c.translate(360, y); c.scale(a, a); c.translate(-360, -y); shadowOn(16, 6, 0.3); fillR(110, y - 100, 500, 200, 40, 'rgba(255,255,255,.1)'); shadowOff(); draw(220, y); c.fillStyle = '#fff'; c.font = '900 50px Inter'; c.textAlign = 'left'; c.fillText(lab, 300, y + 18); c.restore(); iconX(560, y - 70, 1.0, pop(st, i * dur * 0.8 + 0.25)); });
    },
    (st, sd) => {
      c.save(); shake(st, 0.05, 0.4, 10); room(300, 620, 2.4, T);
      drawChar(VIC, { ...throat({ x: 300, y: GY, s: 1, t: T }), mood: 'o', eyes: 'wide', sweat: T, brow: 9, tilt: Math.sin(T * 10) * 0.05 });
      camEnd(); c.restore();
      c.fillStyle = 'rgba(232,54,45,.15)'; c.fillRect(0, 0, W, H);
      textPill('SEÑAL DE ALERTA', 360, 1120, '#e8362d', pop(st, 0.25), 42); iconWarn(600, 360, 1.3, pop(st, 0.4));
    },
    (st, sd) => airway(st, 'block'),
  ], ['up', 'zoom', 'slide']));
  // 3 — emergencias, actúa, golpes en la espalda
  S.push((lt, d, T) => shots(lt, d, [0, wt(3, 'actúa'), wt(3, 'Inclínale'), wt(3, 'entre')], [
    (st, sd) => {
      bgSolid('#ffeef0', '#ffd6dc');
      for (let i = 0; i < 3; i++) { const a = ((T * 0.9 + i / 3) % 1); c.globalAlpha = 1 - a; c.beginPath(); c.arc(360, 700, 260 + a * 160, 0, Math.PI * 2); c.strokeStyle = '#ff5a6e'; c.lineWidth = 6; c.stroke(); } c.globalAlpha = 1;
      phoneBig(360, 700, 1.15, () => {
        c.fillStyle = lg(0, -206, 0, 206, [[0, '#ff5a6e'], [1, '#c8233a']]); c.fillRect(-100, -210, 200, 420);
        c.fillStyle = '#fff'; c.font = '900 64px Inter'; c.textAlign = 'center'; c.fillText('SOS', 0, -60);
        const p = 1 + Math.sin(T * 10) * 0.06; c.save(); c.translate(0, 90); c.scale(p, p); circle(0, 0, 50, '#2fbf5b'); c.save(); c.rotate(-0.6); fillR(-26, -10, 52, 20, 10, '#fff'); fillR(-30, -18, 16, 30, 8, '#fff'); fillR(14, -18, 16, 30, 8, '#fff'); c.restore(); c.restore();
      }, Math.sin(T * 14) * 0.03);
    },
    (st, sd) => {
      room(360, 640, 2.1, T);
      const r = { x: 360, y: GY, s: 1, t: T, mood: 'calm', brow: -4, look: 0 };
      drawChar(RES, { ...r, armR: ik(1, -10, -230), armL: [0.15, 0.1], armsOver: true });
      camEnd(); textPill('¡ACTÚA TÚ!', 360, 1120, '#2fbf5b', pop(st, 0.15), 46);
    },
    (st, sd) => {
      room(380, 720, 1.4, T);
      const k = ease(clamp01(st / 0.5));
      const v = { x: 330, y: GY, s: 1, t: T, lean: -0.55 * k, mood: 'o', eyes: 'wide', brow: 7, sweat: T, look: -0.6 };
      const per = 0.42, kk = Math.max(0, st - 0.5), ph = (kk % per) / per;
      const r = { x: 510, y: GY, s: 1, flip: -1, t: T, mood: 'calm', brow: -3, look: 0.5, lean: 0.1 };
      const back = toW(v, 20, -235);
      const lift = ph < 0.45 ? lerp(-110, 0, ease(ph / 0.45)) : lerp(0, -110, ease((ph - 0.45) / 0.55));
      const hit = st > 0.5 ? [back[0] + 30 + lift * -0.2, back[1] - 10 + lift] : [back[0] + 60, back[1] - 60];
      drawChar(VIC, { ...v, armL: ik(-1, -40, -170), armR: ik(1, 30, -180) });
      drawChar(RES, { ...r, armL: reach(r, -1, hit[0], hit[1]), armR: reach(r, 1, back[0] + 10, back[1] + 120), armsOver: true });
      if (st > 0.5 && ph > 0.4 && ph < 0.7) starburst(back[0] + 10, back[1] - 10, lerp(20, 44, (ph - 0.4) / 0.3), T * 3, 1 - (ph - 0.4) / 0.3);
      camEnd();
      if (st > 0.5) { const n = Math.min(5, Math.floor(kk / per) + 1); c.save(); c.translate(600, 330); circle(0, 0, 62, '#e8362d'); c.fillStyle = '#fff'; c.font = '900 72px Inter'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(String(n), 0, 4); c.textBaseline = 'alphabetic'; c.restore(); }
      textPill('5 GOLPES', 200, 1120, '#e8362d', pop(st, 0.3), 42);
    },
    (st, sd) => backDiagram(st + 1.3),
  ], ['up', 'zoom', 'slide', 'zoom']));
  // 4 — compresiones abdominales
  S.push((lt, d, T) => shots(lt, d, [0, wt(4, 'pon'), wt(4, 'empuja')], [
    (st, sd) => {
      room(380, 720, 1.4, T); table(-60);
      const k = ease(clamp01((st - 0.2) / 1.0));
      const v = { x: 330, y: GY, s: 1, t: T, mood: 'o', eyes: 'wide', brow: 7, sweat: T };
      const rx = lerp(570, 445, k);
      if (k > 0.85) { drawChar(RES, { x: rx, y: GY + 4, s: 1.04, t: T, mood: 'calm', look: -0.8, noArms: true }); drawChar(VIC, throat(v)); }
      else { drawChar(VIC, throat(v)); drawChar(RES, { x: rx, y: GY, s: 1, flip: -1, t: T, mood: 'calm', look: 0.6, ...(k < 0.85 && st > 0.2 ? { legL: [Math.sin(st * 9) * 0.4, Math.sin(st * 9) * 0.4 - 0.2], legR: [-Math.sin(st * 9) * 0.4, -Math.sin(st * 9) * 0.4 - 0.2], bob: -Math.abs(Math.sin(st * 9)) * 6 } : {}) }); }
      camEnd();
      if (k > 0.85) textPill('DETRÁS', 360, 1120, '#ff7a2f', pop(st, 1.2), 44);
    },
    (st, sd) => bellyDiagram(st, sd, false),
    (st, sd) => { thrustScene(st, T, false); camEnd(); textPill('DENTRO Y ARRIBA', 360, 1120, '#3a7bff', pop(st, 0.2), 40); },
  ], ['slide', 'zoom', 'up']));
  // 5 — cinco veces y alternar
  S.push((lt, d, T) => shots(lt, d, [0, wt(5, 'alterna'), wt(5, 'objeto') - 0.3], [
    (st, sd) => { thrustScene(st, T, true, [360, 680, 1.35]); camEnd(); textPill('5 COMPRESIONES', 260, 1120, '#3a7bff', pop(st, 0.2), 38); },
    (st, sd) => {
      bgSolid('#f3eeff', '#ddd2ff');
      const rot = T * 1.6; c.save(); c.translate(360, 720); c.rotate(rot); for (let i = 0; i < 2; i++) { c.rotate(Math.PI); c.beginPath(); c.arc(0, 0, 250, 0.35, Math.PI - 0.35); c.strokeStyle = '#8a6cf0'; c.lineWidth = 14; c.lineCap = 'round'; c.stroke(); arrowHead(Math.cos(Math.PI - 0.35) * 250, Math.sin(Math.PI - 0.35) * 250, Math.PI - 0.35 + Math.PI / 2, '#8a6cf0', 1.6); } c.restore();
      const card = (y, a, col, txt) => { if (a <= 0) return; c.save(); c.translate(360, y); c.scale(a, a); shadowOn(20, 8, 0.25); rr(-250, -70, 500, 140, 36); c.fillStyle = '#fff'; c.fill(); shadowOff(); c.fillStyle = col; c.font = '900 42px Inter'; c.textAlign = 'center'; c.fillText(txt, 0, 16); c.restore(); };
      const sw = Math.floor(T * 1.6 / Math.PI) % 2;
      card(560, pop(st, 0.05) * (sw ? 1 : 1.08), '#e8362d', '5 GOLPES'); card(880, pop(st, 0.3) * (sw ? 1.08 : 1), '#3a7bff', '5 COMPRESIONES');
    },
    (st, sd) => {
      c.save(); shake(st, 0.35, 0.3, 8); room(330, 700, 1.4, T); table(-60);
      const out = clamp01((st - 0.3) / 0.6), relief = st > 0.6;
      const v = { x: 330, y: GY, s: 1, t: T, mood: relief ? 'big' : 'o', eyes: relief ? 'happy' : 'wide', brow: relief ? 4 : 7, squash: relief ? Math.exp(-(st - 0.6) * 5) * Math.sin(st * 20) * 0.04 : 0 };
      drawChar(RES, { x: 445, y: GY + 4, s: 1.04, t: T, mood: relief ? 'big' : 'worry', eyes: relief ? 'happy' : 'open', look: -0.6, noArms: true });
      drawChar(VIC, { ...v, armL: [0.2, 0.1], armR: [-0.2, -0.1] });
      const m = toW(v, 0, -308);
      if (st > 0.3) { const e = easeOut(out); c.save(); c.translate(m[0] - e * 260, m[1] - e * 200 + e * e * 160); c.rotate(e * -6); fillE(0, 0, 22, 16, '#e88a2e'); c.restore(); starburst(m[0] - 20, m[1], 40 * (1 - out), 0, 1 - out); }
      camEnd(); c.restore();
      if (st > 0.9) { iconCheck(560, 380, 1.5, pop(st, 0.9)); for (let i = 0; i < 6; i++) { const a = (T * 0.8 + i / 6) % 1; sparkle(330 + Math.cos(i * 1.7) * 200, 700 - a * 300, 16 * Math.sin(a * Math.PI)); } }
    },
  ], ['zoom', 'slide', 'up']));
  // 6 — nunca dedos a ciegas
  S.push((lt, d, T) => shots(lt, d, [0, wt(6, 'Puedes')], [
    (st, sd) => {
      c.save(); shake(st, 1.0, 0.35, 10); room(300, 620, 2.5, T);
      drawChar(VIC, { x: 300, y: GY, s: 1, t: T, mood: 'o', eyes: 'wide', brow: 8, sweat: T, armL: [0.1, 0.1], armR: [0.1, 0.1] });
      camEnd(); c.restore();
      const k = ease(clamp01(st / 0.9)); c.save(); c.translate(lerp(820, 470, k), lerp(900, 760, k)); c.rotate(-0.5); rr(-200, -36, 300, 72, 36); c.fillStyle = '#f3c9a5'; c.fill(); rr(-230, -40, 70, 80, 30); c.fill(); fillR(90, -60, 160, 120, 30, '#e2506a'); c.restore();
      c.save(); shake(st, 1.0, 0.35, 10); iconX(520, 470, 2.2, pop(st, 0.95, 0.3)); c.restore();
      textPill('NUNCA', 360, 1130, '#e8362d', pop(st, 1.1), 46);
    },
    (st, sd) => airway(st, 'finger'),
  ], ['zoom', 'slide']));
  // 7 — pierde el conocimiento
  S.push((lt, d, T) => shots(lt, d, [0, wt(7, 'empieza'), wt(7, 'Y')], [
    (st, sd) => {
      room(360, 760, 1.25, T);
      const k = ease(clamp01(st / 0.9));
      c.save(); c.translate(470, GY - 62 * k); c.rotate(-Math.PI / 2 * k); drawChar(VIC, { x: 0, y: 62 * k * 0 , s: 0.95, t: T, eyes: 'closed', mood: 'calm', shadow: 0, armL: [0.1 + k * 0.3, 0.1], armR: [-0.1 - k * 0.3, -0.1] }); c.restore();
      const r = { x: 250, y: GY, s: 0.95, t: T, mood: 'worry', look: 0.7, lean: 0.35 * k };
      const tgt = [lerp(330, 330, k), lerp(GY - 280, GY - 90, k)];
      drawChar(RES, { ...r, armR: reach(r, 1, tgt[0] + 40, tgt[1]), armL: reach(r, -1, tgt[0], tgt[1] + 10) });
      camEnd();
      textPill('TÚMBALO', 360, 1120, '#ff7a2f', pop(st, 0.7), 44);
    },
    (st, sd) => {
      bgDark('#2a1d4a', '#130c2b');
      const per = 0.5, ph = (st % per) / per, press = ph < 0.4 ? Math.sin((ph / 0.4) * Math.PI) : 0;
      c.save(); c.translate(360, 820);
      shadowOn(20, 10, 0.3); rr(-280, -100, 560, 420, 60); c.fillStyle = lg(-280, 0, 280, 0, [[0, '#f2b134'], [1, '#d39a22']]); c.fill(); shadowOff();
      c.save(); c.translate(0, -60 + press * 30); line([[0, -560], [0, -120]], 70, '#e2506a'); line([[-60, -560], [-20, -130]], 60, '#e2506a');
      rr(-90, -150, 180, 120, 50); c.fillStyle = '#f3c9a5'; c.fill(); rr(-80, -170, 160, 90, 40); c.fillStyle = '#e9b88f'; c.fill(); for (let i = 0; i < 4; i++) line([[-54 + i * 36, -166], [-54 + i * 36, -96]], 4, 'rgba(160,100,60,.45)'); c.restore();
      c.restore();
      if (press > 0.1) for (const s of [-1, 1]) arrow(360 + s * 200, 640, 360 + s * 200, 640 + 80 * press + 30, '#ffc928', 9, 1.2);
      const beat = Math.pow(Math.max(0, Math.sin(T * 6.28)), 3); iconHeart(580, 400, 1.4 + beat * 0.3);
      textPill('REANIMACIÓN', 360, 1150, '#e8362d', pop(st, 0.2), 42);
    },
    (st, sd) => {
      bgSolid('#e9f5ff', '#cfe6ff');
      fillR(60, 300, 600, 680, 30, 'rgba(255,255,255,.55)'); circle(360, 380, 46, '#e8362d'); fillR(330, 368, 60, 24, 6, '#fff'); fillR(348, 350, 24, 60, 6, '#fff');
      const v = { x: 230, y: GY, s: 0.95, t: T, mood: 'smile', look: 0.6, armL: [0.1, 0.1], armR: [0.15, 0.1] };
      drawChar(VIC, v);
      const dcp = { x: 490, y: GY, s: 0.95, flip: -1, t: T, mood: 'smile', look: 0.6 };
      drawChar(DOC, { ...dcp, armL: [-1.2, -2.6], armR: [-1.0, -2.3], armsOver: true });
      const h = toW(dcp, -20, -250); c.save(); c.translate(h[0], h[1]); c.rotate(0.1); fillR(-40, -54, 80, 108, 8, '#8a5a33'); fillR(-32, -44, 64, 92, 4, '#fff'); for (let i = 0; i < 4; i++) fillR(-24, -30 + i * 20, 48, 6, 3, '#c8d4e3'); fillR(-14, -60, 28, 14, 4, '#9aa6b6'); c.restore();
      if (st > 0.5) iconCheck(600, 420, 1.3, pop(st, 0.5));
      textPill('AL MÉDICO', 360, 1120, '#3a7bff', pop(st, 0.3), 44);
    },
  ], ['zoom', 'up', 'slide']));
  // 8 — resumen y cierre
  S.push((lt, d, T) => shots(lt, d, [0, wt(8, 'Ahora')], [
    (st, sd) => {
      bgSolid('#eef8ff', '#d4ebff');
      const card = (y, a, col, label, draw) => { if (a <= 0) return; c.save(); c.translate(360, y); c.scale(a, a); shadowOn(24, 10, 0.25); rr(-280, -110, 560, 220, 44); c.fillStyle = '#fff'; c.fill(); shadowOff(); draw(); c.fillStyle = col; c.font = '900 50px Inter'; c.textAlign = 'left'; c.fillText(label, -120, 18); c.restore(); };
      textPill('RECUERDA', 360, 260, '#2c3442', pop(st, 0.05), 44);
      card(440, pop(st, wt(8, 'tos')), '#ff7a2f', 'TOS', () => { circle(-200, 0, 26, '#ffd9b8'); circle(-176, -14, 20, '#ffd9b8'); circle(-172, 16, 16, '#ffd9b8'); });
      card(700, pop(st, wt(8, 'cinco', 0)), '#e8362d', '5 GOLPES', () => { c.save(); c.translate(-195, 0); rr(-34, -30, 68, 74, 28); c.fillStyle = '#f3c9a5'; c.fill(); for (let i = 0; i < 4; i++) rr(-32 + i * 17, -66, 14, 44, 7), c.fill(); c.restore(); });
      card(960, pop(st, wt(8, 'cinco', 1)), '#3a7bff', '5 COMPRESIONES', () => { c.save(); c.translate(-195, 0); rr(-44, -34, 88, 70, 30); c.fillStyle = '#f3c9a5'; c.fill(); arrowHead(0, -60, -Math.PI / 2, '#3a7bff', 1.3); c.restore(); });
    },
    (st, sd) => {
      const z = lerp(1.15, 1.35, ease(clamp01(st / sd)));
      room(370, 720, z, T); table(-80, GY, 0.6);
      const v = { x: 280, y: GY, s: 0.98, t: T, mood: 'big', eyes: 'happy', bob: -Math.abs(Math.sin(T * 3)) * 5, armL: [0.2, 0.1], armR: [2.3, 2.95] };
      const r = { x: 470, y: GY, s: 0.98, flip: -1, t: T, mood: 'big', look: 0.5, armR: [2.5, 2.9], armL: [0.1, 0.1], bob: -Math.abs(Math.sin(T * 3 + 1)) * 5 };
      drawChar(VIC, v); drawChar(RES, r);
      for (let i = 0; i < 5; i++) { const a = (T * 0.6 + i / 5) % 1; c.save(); c.globalAlpha = Math.sin(a * Math.PI); iconHeart(375 + Math.sin(i * 2.3 + a * 4) * 40, 560 - a * 240, 0.5); c.restore(); }
      for (let i = 0; i < 7; i++) { const a = (T * 0.8 + i / 7) % 1; sparkle(375 + Math.cos(i * 1.7) * 260, GY - 120 - a * 440 + Math.sin(i) * 30, 18 * Math.sin(a * Math.PI)); }
      camEnd();
      if (st > 0.3) iconCheck(600, 330, 1.4, pop(st, 0.3));
    },
  ], ['up', 'zoom']));
  return { scenes: S };
}
