export default function (L) {
  const { c, W, H, lerp, clamp01, ease, easeOut, easeBack, blinkAt, lg, rg, rr, ell, fillE, fillR, circle, line, shadowOn, shadowOff, camBegin, camEnd,
    iconX, iconCheck, iconWarn, iconHeart, drawChar, snakeChain, coilPoints, slitherPoints, bgOutdoor, bgSolid, bgDark } = L;

  const HIKER = { skin: 'tan', shirt: '#2fb5a8', shirtD: '#23958a', pants: '#cdb78a', pantsD: '#a8905f', shoes: '#7a4b2a', hair: '#2a1a14', style: 'cap', cap: '#f0653a', capD: '#c9482a' };
  const DOC = { skin: 'light', coat: true, pants: '#6fa8dc', pantsD: '#5a8fc4', shoes: '#f4f4f4', hair: '#4a2a1a', style: 'long' };
  const GY = 985; // y de los pies en el camino

  const walkPose = (ph, amp = 0.5) => {
    const a = Math.sin(ph) * amp, b = -a;
    const fx = (v) => Math.max(0, -Math.cos(ph + (v < 0 ? 0 : Math.PI))) * 0.55;
    return {
      legL: [a, a - Math.max(0, Math.cos(ph)) * 0.6], legR: [b, b - Math.max(0, -Math.cos(ph)) * 0.6],
      armL: [b * 0.9, b * 0.9 + 0.25], armR: [a * 0.9, a * 0.9 + 0.25], bob: -Math.abs(Math.sin(ph)) * 7,
    };
  };
  const starburst = (x, y, r, rot, a = 1) => {
    c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha = a; c.beginPath();
    for (let i = 0; i < 20; i++) { const rad = i % 2 ? r * 0.55 : r; const an = (i / 20) * Math.PI * 2; c.lineTo(Math.cos(an) * rad, Math.sin(an) * rad); }
    c.closePath(); c.fillStyle = '#ffd23f'; c.fill(); c.lineWidth = 6; c.strokeStyle = '#ff6a2a'; c.lineJoin = 'round'; c.stroke();
    c.beginPath(); c.arc(0, 0, r * 0.25, 0, 7); c.fillStyle = '#fff3b0'; c.fill(); c.restore();
  };
  const sparkle = (x, y, r, a = 1) => { c.save(); c.translate(x, y); c.globalAlpha = a; c.beginPath(); for (let i = 0; i < 8; i++) { const rad = i % 2 ? r * 0.25 : r; const an = (i / 8) * Math.PI * 2 - Math.PI / 2; c.lineTo(Math.cos(an) * rad, Math.sin(an) * rad); } c.closePath(); c.fillStyle = '#fff7b0'; c.fill(); c.restore(); };
  const dashed = (x0, y0, x1, y1, col, w = 5) => { c.save(); c.setLineDash([14, 12]); line([[x0, y0], [x1, y1]], w, col, 'round'); c.restore(); };
  const arrowHead = (x, y, dir, col, s = 1) => { c.save(); c.translate(x, y); c.rotate(dir); c.beginPath(); c.moveTo(0, 0); c.lineTo(-22 * s, -14 * s); c.lineTo(-22 * s, 14 * s); c.closePath(); c.fillStyle = col; c.fill(); c.restore(); };
  const rock = (x, y, w, h) => {
    c.beginPath(); c.moveTo(x - w / 2, y); c.bezierCurveTo(x - w / 2, y - h * 1.1, x + w / 2, y - h * 1.1, x + w / 2, y); c.closePath();
    c.fillStyle = lg(x - w / 2, y - h, x + w / 2, y, [[0, '#b8c0ca'], [1, '#848e9b']]); c.fill();
    c.beginPath(); c.moveTo(x - w * 0.35, y - h * 0.55); c.quadraticCurveTo(x - w * 0.1, y - h * 0.95, x + w * 0.15, y - h * 0.8); c.strokeStyle = 'rgba(255,255,255,.35)'; c.lineWidth = 8; c.lineCap = 'round'; c.stroke();
    fillE(x, y + 6, w * 0.55, 12, 'rgba(15,40,20,.18)');
  };
  const snakeCoil = (cx, cy, head, t, sc = 1) => {
    const pts = coilPoints(cx, cy, head, { r0: 78 * sc, r1: 30 * sc, flat: 0.34, lift: 80 * sc });
    snakeChain(pts, { scale: sc, t });
  };

  const S = [];
  // 0 — gancho: la mordedura
  S.push((lt, d, T) => {
    const k = ease(clamp01(lt / d)), cx = lerp(300, 340, k), cy = 760, z = lerp(1.0, 1.18, k);
    bgOutdoor(cx, cy, z, T); camBegin(cx, cy, z);
    const walkEnd = 2.0; const hx = lt < walkEnd ? lerp(110, 290, ease(clamp01(lt / walkEnd))) : 290;
    let pose = { x: hx, y: GY, s: 0.95, look: 0.9, mood: 'smile', blink: blinkAt(lt) };
    if (lt < walkEnd) Object.assign(pose, walkPose(lt * 7));
    else {
      const a = lt - walkEnd; Object.assign(pose, { mood: 'o', sweat: lt, brow: 6, bob: -Math.max(0, Math.sin(a * 9)) * 30 * Math.exp(-a * 2), armL: [-1.1, -0.9], armR: [1.1, 0.9], legL: [-0.2, -0.2], legR: [0.2, 0.15], tilt: -0.08 });
    }
    const sway = Math.sin(lt * 1.7) * 6;
    let head = [560, 850 + sway];
    if (lt > 1.85) { const kk = ease(clamp01((lt - 1.85) / 0.17)); head = [lerp(560, hx + 40, kk), lerp(850, GY - 80, kk)]; if (lt > 2.25) { const r = ease(clamp01((lt - 2.25) / 0.6)); head = [lerp(hx + 40, 560, r), lerp(GY - 80, 850, r)]; } }
    snakeCoil(580, GY, head, T, 1);
    drawChar(HIKER, pose);
    if (lt > 2.0 && lt < 2.6) starburst(hx + 20, GY - 80, lerp(30, 62, easeOut((lt - 2.0) / 0.2)), (lt - 2) * 2, 1 - clamp01((lt - 2.3) / 0.3));
    if (lt > 2.0) iconWarn(hx, GY - 480, 1, easeBack((lt - 2.0) / 0.3));
    camEnd();
  });
  // 1 — alejarse sin correr
  S.push((lt, d, T) => {
    bgOutdoor(340, 760, 1.0, T); camBegin(340, 760, 1.0);
    const k = ease(clamp01((lt - 0.5) / 2.8)); const hx = lerp(330, 120, k);
    const moving = lt > 0.5 && lt < 3.3;
    let pose = { x: hx, y: GY, s: 0.95, look: 0.9, mood: lt > 3.6 ? 'calm' : 'worry', blink: blinkAt(lt), sweat: lt < 3.6 ? lt : 0 };
    if (moving) Object.assign(pose, walkPose(-lt * 6, 0.42)); else Object.assign(pose, { armL: [0.15, 0.2], armR: [-0.15, -0.2] });
    const head = [590, 860 + Math.sin(lt * 1.5) * 6];
    snakeCoil(610, GY, head, T, 1);
    drawChar(HIKER, pose);
    if (moving) for (let i = 0; i < 3; i++) { const a = (lt * 2 + i * 0.33) % 1; circle(hx + 50 + a * 60, GY - 6 - a * 14, 10 * (1 - a) + 3, `rgba(255,255,255,${0.5 * (1 - a)})`); }
    // distancia
    const x0 = hx + 70, x1 = 520, yy = 1062; const a = clamp01((lt - 0.8) / 0.5);
    if (a > 0 && x1 - x0 > 60) { c.globalAlpha = a; dashed(x0, yy, x1, yy, 'rgba(255,255,255,.85)', 6); arrowHead(x1 + 6, yy, 0, 'rgba(255,255,255,.9)'); arrowHead(x0 - 6, yy, Math.PI, 'rgba(255,255,255,.9)'); c.globalAlpha = 1; }
    if (lt > 4.2) iconCheck(hx, GY - 480, 1, easeBack((lt - 4.2) / 0.3));
    camEnd();
  });
  // 2 — calma: el corazón se frena
  S.push((lt, d, T) => {
    const k = ease(clamp01(lt / d)), cx = 360, cy = lerp(840, 800, k), z = lerp(1.3, 1.4, k);
    bgOutdoor(cx, cy, z, T); camBegin(cx, cy, z);
    const br = Math.sin(lt * lerp(3.4, 1.4, clamp01(lt / d)));
    drawChar(HIKER, { x: 360, y: GY, s: 1.0, mood: lt > d * 0.45 ? 'calm' : 'worry', sweat: lt < d * 0.45 ? lt : 0, blink: blinkAt(lt), bob: br * 2.5, armR: [0.35, -2.4], armL: [0.1, 0.1], look: 0, tilt: Math.sin(lt * 0.8) * 0.02 });
    camEnd();
    // corazón + ECG
    const f0 = 4.4, f1 = 1.2; const Phi = (t) => f0 * t + ((f1 - f0) * t * t) / (2 * d);
    const beat = Math.pow(Math.max(0, Math.sin(2 * Math.PI * Phi(lt))), 3);
    iconHeart(580, 330, 1.2 + beat * 0.35);
    c.save(); c.globalAlpha = 0.92; fillR(40, 1090, 640, 130, 26, 'rgba(14,30,60,.82)'); c.restore();
    const ecg = (ph) => { const u = ph - Math.floor(ph); if (u < 0.12) return 0; if (u < 0.2) return -Math.sin(((u - 0.12) / 0.08) * Math.PI) * 9; if (u < 0.3) return 0; if (u < 0.34) return ((u - 0.3) / 0.04) * 10; if (u < 0.38) return 10 - ((u - 0.34) / 0.04) * 62; if (u < 0.42) return -52 + ((u - 0.38) / 0.04) * 62; if (u < 0.5) return 10 - ((u - 0.42) / 0.08) * 10; if (u < 0.7) return -Math.sin(((u - 0.5) / 0.2) * Math.PI) * 15; return 0; };
    c.save(); rr(40, 1090, 640, 130, 26); c.clip(); c.beginPath();
    for (let x = 60; x <= 660; x += 3) { const tt = lt - (660 - x) / 190; const y = 1160 - ecg(Phi(Math.max(0, tt)) * 1) * 1.1; x === 60 ? c.moveTo(x, y) : c.lineTo(x, y); }
    c.strokeStyle = '#42ff9a'; c.lineWidth = 5; c.lineJoin = 'round'; c.stroke(); c.restore();
  });
  // 3 — anillos, pulseras y reloj
  S.push((lt, d, T) => {
    bgSolid('#e9f5ff', '#cfe6ff');
    const sparks = [];
    c.save(); c.translate(380, 760); c.rotate(-0.95);
    const skin = '#e0a077', skinD = '#c98458';
    // antebrazo
    c.beginPath(); c.moveTo(-560, -82); c.lineTo(10, -76); c.lineTo(10, 76); c.lineTo(-560, 88); c.closePath(); c.fillStyle = lg(0, -80, 0, 80, [[0, '#ebb088'], [1, skinD]]); shadowOn(22, 10, 0.2); c.fill(); shadowOff();
    // mano
    rr(0, -84, 190, 168, 60); c.fillStyle = lg(0, -84, 0, 84, [[0, '#ebb088'], [1, skinD]]); c.fill();
    const fingers = [[-64, 150, 38], [-20, 172, 40], [24, 150, 38], [64, 118, 33]];
    fingers.forEach(([y, len, w], i) => { rr(120, y - w / 2, len, w, w / 2); c.fillStyle = '#e4a67d'; c.fill(); line([[150, y + w / 2], [120 + len - 14, y + w / 2]], 2.5, 'rgba(120,70,40,.35)'); });
    c.save(); c.translate(70, -96); c.rotate(-0.7); rr(-10, -22, 120, 44, 22); c.fillStyle = '#e4a67d'; c.fill(); c.restore();
    // marcas de mordedura + hinchazón
    const sw = 1 + Math.sin(lt * 3) * 0.08;
    circle(-70, -20, 46 * sw, 'rgba(235,70,70,.22)'); circle(-70, -20, 26 * sw, 'rgba(235,70,70,.3)');
    circle(-80, -28, 5.5, '#c0182a'); circle(-60, -12, 5.5, '#c0182a');
    // objetos
    const times = [0.9, 2.0, 3.1];
    const fly = (i) => clamp01((lt - times[i]) / 0.6);
    const items = [
      () => { // anillo
        c.save(); rr(150, -96, 16, 52, 6); c.fillStyle = '#ffc928'; c.fill(); rr(154, -92, 5, 44, 3); c.fillStyle = '#fff3b0'; c.fill(); c.restore(); },
      () => { // reloj
        rr(-190, -92, 64, 184, 10); c.fillStyle = '#232a38'; c.fill(); rr(-206, -52, 96, 104, 24); c.fillStyle = '#dfe6ee'; c.fill(); rr(-198, -44, 80, 88, 18); c.fillStyle = '#1b2a49'; c.fill();
        c.fillStyle = '#7fe0ff'; c.font = '700 22px Inter'; c.textAlign = 'center'; c.fillText('9:41', -158, 8); },
      () => { // pulsera
        rr(-340, -86, 22, 176, 10); c.fillStyle = '#ffc928'; c.fill(); rr(-336, -82, 7, 168, 4); c.fillStyle = '#fff3b0'; c.fill(); },
    ];
    [0, 1, 2].forEach((i) => {
      const f = fly(i); if (f >= 1) return; const e = ease(f);
      c.save(); c.translate(e * -60, -e * 260 * 0 + 0);
      c.translate(0, 0);
      if (f > 0) { c.translate(0, -e * 340); c.rotate(e * -2.4); c.globalAlpha = 1 - e; c.scale(1 - e * 0.5, 1 - e * 0.5); }
      shadowOn(8, 4, 0.3); items[i](); shadowOff(); c.restore();
      if (f > 0 && f < 1) for (let j = 0; j < 5; j++) sparks.push([(-60 * e) + Math.cos(j * 1.3) * 60 * e, -e * 340 + Math.sin(j * 1.3) * 60 * e, 16 * (1 - e)]);
    });
    c.restore();
    sparks.forEach(([x, y, r]) => { c.save(); c.translate(380, 760); c.rotate(-0.95); sparkle(x, y, r); c.restore(); });
    if (lt > 3.7) iconCheck(190, 330, 1.4, easeBack((lt - 3.7) / 0.3));
  });
  // 4 — inmovilizar, por debajo del corazón
  S.push((lt, d, T) => {
    const k = ease(clamp01(lt / d)), cx = lerp(420, 360, k), cy = 800, z = lerp(1.15, 1.25, k);
    bgOutdoor(cx, cy, z, T); camBegin(cx, cy, z);
    const hero = { x: 360, y: GY, s: 1.0, armL: [0.12, 0.1], armR: [0.2, 0.12], mood: 'calm', blink: blinkAt(lt), look: 0, bob: Math.sin(lt * 2) * 1.5 };
    drawChar(HIKER, hero);
    // férula y vendas sobre el antebrazo derecho (coordenadas locales)
    c.save(); c.translate(hero.x, hero.y); c.scale(hero.s, hero.s);
    const e = [58 + Math.sin(0.2) * 64, -256 + Math.cos(0.2) * 64], h = [e[0] + Math.sin(0.12) * 62, e[1] + Math.cos(0.12) * 62];
    const ang = Math.atan2(h[0] - e[0], h[1] - e[1]);
    if (lt > 0.5) { const a = easeOut((lt - 0.5) / 0.4); const p0 = [e[0] + 16, e[1] - 14], p1 = [h[0] + 16, h[1] + 22]; line([[p0[0], p0[1]], [lerp(p0[0], p1[0], a), lerp(p0[1], p1[1], a)]], 11, '#8a5a33'); line([[p0[0] - 2, p0[1]], [lerp(p0[0], p1[0], a) - 2, lerp(p0[1], p1[1], a)]], 4, '#b58354'); }
    [0.22, 0.5, 0.78].forEach((u, i) => { const a = easeBack((lt - (1.2 + i * 0.8)) / 0.3); if (a <= 0) return; c.save(); c.translate(lerp(e[0], h[0], u) + 6, lerp(e[1], h[1], u)); c.rotate(-ang); c.scale(a, a); rr(-24, -8, 48, 16, 7); c.fillStyle = '#ffffff'; c.fill(); c.strokeStyle = '#d3dbe6'; c.lineWidth = 2; c.stroke(); c.restore(); });
    c.restore();
    // corazón y flecha hacia abajo
    const hx = hero.x + 150, heartY = hero.y - 262 * hero.s, handY = hero.y + h[1] * hero.s;
    iconHeart(hx, heartY, 0.9 + Math.pow(Math.max(0, Math.sin(lt * 4)), 3) * 0.06);
    if (lt > 4.0) { const a = clamp01((lt - 4.0) / 0.4), bob = Math.sin(lt * 5) * 5; c.globalAlpha = a; dashed(hx, heartY + 46, hx, handY - 8 + bob, '#ffc928', 7); arrowHead(hx, handY + 12 + bob, Math.PI / 2, '#ffc928', 1.5); c.globalAlpha = 1; }
    camEnd();
  });
  // 5 — mitos
  S.push((lt, d, T) => {
    bgDark('#25477a', '#14264a');
    const kinds = ['mouth', 'knife', 'band']; const ys = [390, 690, 990]; const t0s = [0.08, 0.38, 0.66];
    kinds.forEach((kd, i) => {
      const a = easeBack((lt - d * t0s[i]) / 0.5); if (a <= 0) return;
      c.save(); c.translate(360 + (1 - clamp01(a)) * 700, ys[i]); c.rotate((1 - clamp01(a)) * 0.2);
      shadowOn(24, 12, 0.35); rr(-230, -125, 460, 250, 40); c.fillStyle = '#ffffff'; c.fill(); shadowOff();
      // icono
      c.save(); c.translate(-80, 0);
      if (kd === 'mouth') { c.beginPath(); c.moveTo(-70, 12); c.quadraticCurveTo(-34, -42, 0, -18); c.quadraticCurveTo(34, -42, 70, 12); c.quadraticCurveTo(0, 82, -70, 12); c.fillStyle = '#e8453c'; c.fill(); line([[-70, 12], [0, 30], [70, 12]], 6, '#a82820'); c.save(); c.translate(0, -70); c.beginPath(); c.moveTo(0, -30); c.quadraticCurveTo(26, 4, 0, 16); c.quadraticCurveTo(-26, 4, 0, -30); c.fillStyle = '#34b04a'; c.fill(); c.restore(); }
      if (kd === 'knife') { c.rotate(-0.6); c.beginPath(); c.moveTo(-90, 18); c.lineTo(40, 18); c.quadraticCurveTo(86, 16, 96, -22); c.lineTo(-90, -22); c.closePath(); c.fillStyle = lg(0, -22, 0, 18, [[0, '#e3eaf2'], [1, '#aab6c5']]); c.fill(); fillR(-150, -20, 70, 34, 14, '#8a5a33'); fillR(-98, -26, 14, 46, 4, '#6b4222'); }
      if (kd === 'band') { rr(-100, -34, 200, 68, 34); c.fillStyle = '#e0a077'; c.fill(); fillR(-14, -46, 32, 92, 8, '#e8362d'); line([[2, 0], [44, -46]], 10, '#e8362d'); line([[2, 0], [48, 52]], 10, '#e8362d'); }
      c.restore();
      // X sello
      const xa = easeBack((lt - d * t0s[i] - 0.85) / 0.35); if (xa > 0) { c.save(); c.translate(120, 20); c.rotate(-0.2); iconX(0, 0, 2.0, xa); c.restore(); }
      c.restore();
    });
  });
  // 6 — foto desde lejos
  S.push((lt, d, T) => {
    bgOutdoor(340, 760, 1.0, T); camBegin(340, 760, 1.0);
    const hero = { x: 120, y: GY, s: 0.95, look: 0.9, mood: 'smile', blink: blinkAt(lt), armR: [1.5, 1.5], armL: [0.1, 0.1], bob: Math.sin(lt * 2) * 2 };
    const head = [575, 868 + Math.sin(lt * 1.5) * 6];
    snakeCoil(600, GY, head, T, 1);
    drawChar(HIKER, hero);
    // móvil en la mano
    const hh = [hero.x + (58 + 64 * Math.sin(1.5) + 62 * Math.sin(1.5)) * hero.s, hero.y + (-256 + 64 * Math.cos(1.5) + 62 * Math.cos(1.5)) * hero.s];
    c.save(); c.translate(hh[0] + 14, hh[1]); rr(-18, -34, 36, 66, 8); c.fillStyle = '#20233a'; c.fill(); rr(-14, -30, 28, 56, 5); c.fillStyle = '#3a5bd9'; c.fill(); c.restore();
    // visor
    const t0 = d * 0.55; const va = clamp01((lt - d * 0.15) / 0.3); if (va > 0) {
      c.save(); c.globalAlpha = va; const sz = 150 * (1 + Math.max(0, 0.12 - Math.abs(lt - t0)) * 1.5); c.translate(590, 880); c.strokeStyle = '#ffffff'; c.lineWidth = 7; c.lineCap = 'round';
      for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { c.beginPath(); c.moveTo(sx * sz, sy * (sz - 40)); c.lineTo(sx * sz, sy * sz); c.lineTo(sx * (sz - 40), sy * sz); c.stroke(); }
      c.restore(); }
    // distancia
    dashed(hh[0] + 40, 1062, 520, 1062, 'rgba(255,255,255,.85)', 6); arrowHead(526, 1062, 0, 'rgba(255,255,255,.9)'); arrowHead(hh[0] + 34, 1062, Math.PI, 'rgba(255,255,255,.9)');
    camEnd();
    const fl = lt - t0; if (fl > 0 && fl < 0.35) { c.globalAlpha = (1 - fl / 0.35) * 0.55; c.fillStyle = '#fff'; c.fillRect(0, 0, W, H); c.globalAlpha = 1; }
    if (lt > d * 0.7) { const a = easeBack((lt - d * 0.7) / 0.4); c.save(); c.translate(200, 520); c.rotate(-0.08); c.scale(a, a); shadowOn(16, 8, 0.3); rr(-80, -80, 160, 180, 10); c.fillStyle = '#fff'; c.fill(); shadowOff(); rr(-68, -68, 136, 120, 4); c.fillStyle = lg(0, -68, 0, 52, [[0, '#8ccdf7'], [1, '#86cf5e']]); c.fill(); circle(10, 30, 24, '#4fb84a'); circle(34, 14, 10, '#4fb84a'); c.restore(); }
  });
  // 7 — hospital
  S.push((lt, d, T) => {
    const cx = lerp(300, 380, ease(clamp01(lt / d)));
    bgOutdoor(cx, 760, 1.0, T, { grass: ['#a6e07a', '#7cc556'] }); camBegin(cx, 760, 1.0);
    // carretera
    fillR(-500, 930, 1700, 110, 0, '#59616f'); fillR(-500, 925, 1700, 8, 0, '#8d96a5'); for (let i = -10; i < 22; i++) fillR(i * 110 - ((T * 160) % 110), 985, 60, 9, 4, '#f4f1e6');
    // hospital
    const bx = 420, by = 540, bw = 340, bh = 390;
    shadowOn(24, 10, 0.2); rr(bx, by, bw, bh, 14); c.fillStyle = '#f4f7fb'; c.fill(); shadowOff(); fillR(bx - 12, by - 22, bw + 24, 30, 10, '#5aa0e0');
    for (let r = 0; r < 2; r++) for (let q = 0; q < 3; q++) { fillR(bx + 28 + q * 100, by + 130 + r * 90, 62, 56, 8, '#bfe1ff'); fillR(bx + 28 + q * 100, by + 130 + r * 90, 62, 14, 6, '#a3d0f5'); }
    circle(bx + bw / 2, by + 66, 42, '#e8362d'); fillR(bx + bw / 2 - 28, by + 56, 56, 20, 4, '#fff'); fillR(bx + bw / 2 - 10, by + 38, 20, 56, 4, '#fff');
    fillR(bx + bw / 2 - 52, by + bh - 130, 104, 130, 8, '#9fd8ff'); line([[bx + bw / 2, by + bh - 128], [bx + bw / 2, by + bh]], 4, '#6fb0e6');
    // ambulancia
    const ax = lerp(-330, 20, easeOut(clamp01(lt / 3.4))); const ay = 990;
    c.save(); c.translate(ax, ay);
    shadowOn(14, 8, 0.25); rr(-130, -150, 230, 120, 22); c.fillStyle = '#ffffff'; c.fill(); rr(80, -118, 100, 88, 20); c.fillStyle = '#ffffff'; c.fill(); shadowOff();
    fillR(-130, -78, 310, 16, 0, '#e8362d'); rr(100, -108, 52, 40, 10); c.fillStyle = '#9fd8ff'; c.fill();
    fillR(-82, -128, 44, 14, 4, '#e8362d'); fillR(-67, -143, 14, 44, 4, '#e8362d');
    const on = Math.floor(T * 5) % 2 === 0; fillR(-40, -170, 30, 20, 8, on ? '#ff3030' : '#7a1c1c'); fillR(0, -170, 30, 20, 8, on ? '#2f5dff' : '#1c2a66');
    if (on) { c.globalAlpha = 0.25; circle(-25, -160, 46, '#ff3030'); c.globalAlpha = 1; } else { c.globalAlpha = 0.25; circle(15, -160, 46, '#2f5dff'); c.globalAlpha = 1; }
    for (const wx of [-70, 130]) { circle(wx, -26, 32, '#252a35'); circle(wx, -26, 16, '#c3cbd8'); c.save(); c.translate(wx, -26); c.rotate(T * 8); line([[-14, 0], [14, 0]], 4, '#7f8896'); line([[0, -14], [0, 14]], 4, '#7f8896'); c.restore(); }
    c.restore();
    // doctora
    drawChar(DOC, { x: 600, y: GY - 12, s: 0.82, flip: -1, look: 0.8, mood: 'smile', blink: blinkAt(lt), armR: [0.2, 0.15], armL: [-2.2, -2.6 + Math.sin(T * 6) * 0.15] });
    // héroe sale hacia el hospital
    const wa = clamp01((lt - 3.6) / 2.4); if (lt > 3.4) {
      const hx = lerp(260, 470, ease(wa)); const pose = { x: hx, y: GY - 10, s: 0.82, look: 0.9, mood: 'smile', blink: blinkAt(lt) };
      if (wa > 0 && wa < 1) Object.assign(pose, walkPose(lt * 6, 0.4)); pose.armR = [0.2, 0.12];
      drawChar(HIKER, pose);
      c.save(); c.translate(pose.x, pose.y); c.scale(0.82, 0.82); const e = [58 + Math.sin(0.2) * 64, -256 + Math.cos(0.2) * 64], h = [e[0] + Math.sin(0.12) * 62, e[1] + Math.cos(0.12) * 62];
      line([[e[0] + 16, e[1] - 14], [h[0] + 16, h[1] + 22]], 11, '#8a5a33'); [0.22, 0.5, 0.78].forEach((u) => { c.save(); c.translate(lerp(e[0], h[0], u) + 6, lerp(e[1], h[1], u)); rr(-24, -8, 48, 16, 7); c.fillStyle = '#fff'; c.fill(); c.restore(); }); c.restore();
    }
    camEnd();
    if (lt > d * 0.82) iconCheck(560, 380, 1.3, easeBack((lt - d * 0.82) / 0.3));
  });
  // 8 — final
  S.push((lt, d, T) => {
    const k = ease(clamp01(lt / d)), z = lerp(1.0, 1.2, k), cx = 360, cy = lerp(760, 790, k);
    bgOutdoor(cx, cy, z, T); camBegin(cx, cy, z);
    // serpiente que se aleja al fondo
    const sx = lerp(300, 1000, clamp01(lt / (d * 0.95))); snakeChain(slitherPoints(sx, 925, 1, T, 46, 8, 7), { scale: 0.55, t: T });
    const hero = { x: 360, y: GY, s: 0.98, mood: 'big', blink: blinkAt(lt), look: 0, bob: Math.abs(Math.sin(lt * 3)) * -4, armR: [2.3, 2.95], armL: [0.15, 0.15], brow: 4, tilt: Math.sin(lt * 1.6) * 0.04 };
    drawChar(HIKER, hero);
    // pulgar arriba
    const hs = hero.s; const e = [58 + Math.sin(2.3) * 64, -256 + Math.cos(2.3) * 64], h = [e[0] + Math.sin(2.95) * 62, e[1] + Math.cos(2.95) * 62];
    c.save(); c.translate(hero.x, hero.y + hero.bob); c.scale(hs, hs); rr(h[0] - 7, h[1] - 38, 14, 34, 7); c.fillStyle = '#e0a077'; c.fill(); circle(h[0], h[1], 17, '#e0a077'); c.restore();
    for (let i = 0; i < 6; i++) { const a = (T * 0.8 + i / 6) % 1; sparkle(360 + Math.cos(i * 1.7) * 230, GY - 120 - a * 440 + Math.sin(i) * 30, 18 * Math.sin(a * Math.PI), 1); }
    camEnd();
    if (lt > 0.6) iconCheck(600, 300, 1.4, easeBack((lt - 0.6) / 0.35));
  });
  return { scenes: S };
}
