export default function (L, LINES) {
  const { c, W, H, lerp, clamp01, ease, easeOut, easeBack, lg, rr, fillE, fillR, circle, line, shadowOn, shadowOff, camBegin, camEnd,
    iconX, iconCheck, iconWarn, iconHeart, drawChar, snakeChain, coilPoints, slitherPoints, bgOutdoor, bgSolid, bgDark,
    shots, shake, badge, stopwatch, phoneBig, vial, speedLines, pauseIcon, textPill } = L;

  const HIKER = { skin: 'tan', shirt: '#2fb5a8', shirtD: '#23958a', pants: '#cdb78a', pantsD: '#a8905f', shoes: '#7a4b2a', hair: '#2a1a14', style: 'cap', cap: '#f0653a', capD: '#c9482a' };
  const DOC = { skin: 'light', coat: true, pants: '#6fa8dc', pantsD: '#5a8fc4', shoes: '#f4f4f4', hair: '#4a2a1a', style: 'long' };
  const GY = 985;

  // ---------- utilidades ----------
  const walkPose = (ph, amp = 0.5, dir = 1) => {
    const a = Math.sin(ph) * amp, b = -a;
    return { legL: [a, a - Math.max(0, Math.cos(ph)) * 0.7], legR: [b, b - Math.max(0, -Math.cos(ph)) * 0.7], armL: [b * 0.9, b * 0.9 + 0.35], armR: [a * 0.9, a * 0.9 + 0.35], bob: -Math.abs(Math.sin(ph)) * 9, lean: 0.05 * dir, tilt: Math.sin(ph * 2) * 0.02 };
  };
  const starburst = (x, y, r, rot, a = 1) => {
    c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha = clamp01(a); c.beginPath();
    for (let i = 0; i < 20; i++) { const rad = i % 2 ? r * 0.55 : r; const an = (i / 20) * Math.PI * 2; c.lineTo(Math.cos(an) * rad, Math.sin(an) * rad); }
    c.closePath(); c.fillStyle = '#ffd23f'; c.fill(); c.lineWidth = 6; c.strokeStyle = '#ff6a2a'; c.lineJoin = 'round'; c.stroke();
    circle(0, 0, r * 0.25, '#fff3b0'); c.restore();
  };
  const sparkle = (x, y, r, a = 1) => { if (r <= 0) return; c.save(); c.translate(x, y); c.globalAlpha = clamp01(a); c.beginPath(); for (let i = 0; i < 8; i++) { const rad = i % 2 ? r * 0.25 : r; const an = (i / 8) * Math.PI * 2 - Math.PI / 2; c.lineTo(Math.cos(an) * rad, Math.sin(an) * rad); } c.closePath(); c.fillStyle = '#fff7b0'; c.fill(); c.restore(); };
  const dashed = (x0, y0, x1, y1, col, w = 5) => { c.save(); c.setLineDash([14, 12]); line([[x0, y0], [x1, y1]], w, col, 'round'); c.restore(); };
  const arrowHead = (x, y, dir, col, s = 1) => { c.save(); c.translate(x, y); c.rotate(dir); c.beginPath(); c.moveTo(0, 0); c.lineTo(-22 * s, -14 * s); c.lineTo(-22 * s, 14 * s); c.closePath(); c.fillStyle = col; c.fill(); c.restore(); };
  const snakeCoil = (cx, cy, head, t, sc = 1) => snakeChain(coilPoints(cx, cy, head, { r0: 78 * sc, r1: 30 * sc, flat: 0.34, lift: 80 * sc }), { scale: sc, t });
  const along = (pts, u) => { const seg = []; let tot = 0; for (let i = 1; i < pts.length; i++) { const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg.push(l); tot += l; } let d = u * tot; for (let i = 0; i < seg.length; i++) { if (d <= seg[i]) { const k = d / seg[i]; return [lerp(pts[i][0], pts[i + 1][0], k), lerp(pts[i][1], pts[i + 1][1], k)]; } d -= seg[i]; } return pts[pts.length - 1]; };
  const pop = (st, t0, dur = 0.35) => easeBack((st - t0) / dur);
  const splintOn = (hero, k = 1) => {
    c.save(); c.translate(hero.x, hero.y + (hero.bob || 0)); c.scale(hero.s * (hero.flip || 1), hero.s);
    const a1 = hero.armR[0], a2 = hero.armR[1]; const e = [58 + Math.sin(a1) * 64, -256 + Math.cos(a1) * 64], h = [e[0] + Math.sin(a2) * 62, e[1] + Math.cos(a2) * 62];
    const ang = Math.atan2(h[0] - e[0], h[1] - e[1]);
    line([[e[0] + 16, e[1] - 14], [lerp(e[0] + 16, h[0] + 16, k), lerp(e[1] - 14, h[1] + 22, k)]], 11, '#8a5a33');
    [0.22, 0.5, 0.78].forEach((u, i) => { if (k < 0.3 + i * 0.25) return; c.save(); c.translate(lerp(e[0], h[0], u) + 6, lerp(e[1], h[1], u)); c.rotate(-ang); rr(-24, -8, 48, 16, 7); c.fillStyle = '#fff'; c.fill(); c.strokeStyle = '#d3dbe6'; c.lineWidth = 2; c.stroke(); c.restore(); });
    c.restore();
  };
  // brazo grande en primer plano
  const bigArm = ({ fly = [0, 0, 0], gone = [false, false, false], splint = 0, bands = 0, swell = 0, t = 0, ox = 380, oy = 760, rot = -0.95 }) => {
    const sparks = [];
    c.save(); c.translate(ox, oy); c.rotate(rot);
    const skinD = '#c98458';
    c.beginPath(); c.moveTo(-560, -82); c.lineTo(10, -76); c.lineTo(10, 76); c.lineTo(-560, 88); c.closePath(); c.fillStyle = lg(0, -80, 0, 80, [[0, '#ebb088'], [1, skinD]]); shadowOn(22, 10, 0.2); c.fill(); shadowOff();
    rr(0, -84, 190, 168, 60); c.fillStyle = lg(0, -84, 0, 84, [[0, '#ebb088'], [1, skinD]]); c.fill();
    [[-64, 150, 38], [-20, 172, 40], [24, 150, 38], [64, 118, 33]].forEach(([y, len, w]) => { rr(120, y - w / 2, len, w, w / 2); c.fillStyle = '#e4a67d'; c.fill(); line([[150, y + w / 2], [120 + len - 14, y + w / 2]], 2.5, 'rgba(120,70,40,.35)'); });
    c.save(); c.translate(70, -96); c.rotate(-0.7); rr(-10, -22, 120, 44, 22); c.fillStyle = '#e4a67d'; c.fill(); c.restore();
    const sw = 1 + Math.sin(t * 3) * 0.08 + swell;
    circle(-70, -20, 46 * sw, 'rgba(235,70,70,.22)'); circle(-70, -20, 26 * sw, 'rgba(235,70,70,.3)');
    circle(-80, -28, 5.5, '#c0182a'); circle(-60, -12, 5.5, '#c0182a');
    const items = [
      () => { rr(150, -96, 16, 52, 6); c.fillStyle = '#ffc928'; c.fill(); rr(154, -92, 5, 44, 3); c.fillStyle = '#fff3b0'; c.fill(); },
      () => { rr(-190, -92, 64, 184, 10); c.fillStyle = '#232a38'; c.fill(); rr(-206, -52, 96, 104, 24); c.fillStyle = '#dfe6ee'; c.fill(); rr(-198, -44, 80, 88, 18); c.fillStyle = '#1b2a49'; c.fill(); c.fillStyle = '#7fe0ff'; c.font = '700 22px Inter'; c.textAlign = 'center'; c.fillText('9:41', -158, 8); },
      () => { rr(-340, -86, 22, 176, 10); c.fillStyle = '#ffc928'; c.fill(); rr(-336, -82, 7, 168, 4); c.fillStyle = '#fff3b0'; c.fill(); },
    ];
    [0, 1, 2].forEach((i) => {
      if (gone[i]) return; const f = fly[i]; if (f >= 1) return; const e = ease(f);
      c.save(); if (f > 0) { c.translate(-60 * e, -e * 340); c.rotate(e * -2.4); c.globalAlpha = 1 - e; c.scale(1 - e * 0.5, 1 - e * 0.5); }
      shadowOn(8, 4, 0.3); items[i](); shadowOff(); c.restore();
      if (f > 0) for (let j = 0; j < 5; j++) sparks.push([-60 * e + Math.cos(j * 1.3) * 60 * e, -e * 340 + Math.sin(j * 1.3) * 60 * e, 16 * (1 - e)]);
    });
    if (splint > 0) { const k = easeOut(splint); fillR(-470, -128, 560 * k, 30, 12, '#9a6b3a'); fillR(-470, -128, 560 * k, 9, 5, '#c08a55'); }
    for (let i = 0; i < 3; i++) { const k = clamp01(bands - i); if (k <= 0) continue; const x = -400 + i * 160; c.save(); c.translate(x, 0); c.scale(1, easeBack(k)); rr(-30, -140, 60, 236, 14); c.fillStyle = '#ffffff'; shadowOn(6, 3, 0.2); c.fill(); shadowOff(); line([[-22, -120], [22, -96]], 3, '#d8e0ea'); line([[-22, -40], [22, -16]], 3, '#d8e0ea'); line([[-22, 40], [22, 64]], 3, '#d8e0ea'); c.restore(); }
    sparks.forEach(([x, y, r]) => sparkle(x, y, r));
    c.restore();
  };
  const bodyDiagram = (st, speed) => {
    c.save(); c.translate(360, 760); const B = '#9fd2ff';
    c.globalAlpha = 0.95; circle(0, -330, 70, B); fillR(-24, -270, 48, 40, 12, B); rr(-100, -240, 200, 330, 70); c.fillStyle = B; c.fill();
    line([[-100, -205], [-175, 60]], 52, B); line([[100, -205], [175, 60]], 52, B); line([[-48, 80], [-58, 380]], 64, B); line([[48, 80], [58, 380]], 64, B); c.globalAlpha = 1;
    const vein = [[178, 75], [150, -40], [118, -190], [50, -200], [-22, -140]];
    line(vein, 12, 'rgba(255,90,110,.55)');
    const beat = Math.pow(Math.max(0, Math.sin(st * speed * 2.6)), 3);
    iconHeart(-22, -140, 0.95 + beat * 0.25);
    for (let i = 0; i < 6; i++) { const u = (st * speed * 0.32 + i / 6) % 1; const p = along(vein, u); circle(p[0], p[1], 20, 'rgba(80,230,110,.3)'); circle(p[0], p[1], 11, '#3fe06a'); }
    // marca de mordedura
    circle(180, 80, 18, 'rgba(235,70,70,.35)'); circle(174, 76, 4, '#c0182a'); circle(186, 84, 4, '#c0182a');
    c.restore();
  };
  const fingerSwell = (st) => {
    bgSolid('#fff1ec', '#ffd9cf');
    const k = ease(clamp01(st / 1.5)), w = lerp(100, 150, k);
    c.save(); c.translate(360, 780);
    circle(0, 0, lerp(80, 170, k), `rgba(235,70,70,${0.12 + 0.18 * k})`);
    shadowOn(24, 10, 0.2); rr(-w / 2, -420, w, 720, w / 2); c.fillStyle = lg(-w / 2, 0, w / 2, 0, [[0, '#ebb088'], [1, '#c98458']]); c.fill(); shadowOff();
    rr(-w * 0.3, -405, w * 0.6, 110, 40); c.fillStyle = '#f7d6c6'; c.fill(); line([[-w / 2 + 14, -170], [w / 2 - 14, -170]], 3, 'rgba(120,70,40,.3)');
    shadowOn(10, 4, 0.3); rr(-58, -34, 116, 68, 14); c.fillStyle = '#ffc928'; c.fill(); shadowOff(); fillR(-50, -26, 100, 12, 6, '#fff3b0');
    if (k > 0.5) { const a = (k - 0.5) * 2; c.globalAlpha = a; for (const s of [-1, 1]) { line([[s * (w / 2 + 20), -60], [s * (w / 2 + 50), -40], [s * (w / 2 + 24), -16], [s * (w / 2 + 56), 6]], 6, '#e8362d'); } c.globalAlpha = 1; }
    c.restore();
    if (st > 1.6) iconX(560, 470, 1.8, pop(st, 1.6));
  };
  const filmFrame = (st) => {
    bgDark('#2d2152', '#130c2b');
    c.save(); c.translate(360, 380); const op = st < 0.35 ? lerp(-0.55, 0, easeOut(st / 0.35)) : 0;
    shadowOn(16, 8, 0.35); rr(-130, -40, 260, 150, 16); c.fillStyle = '#2c3442'; c.fill(); shadowOff();
    c.save(); c.translate(-130, -44); c.rotate(op); rr(0, -40, 260, 40, 8); c.fillStyle = '#2c3442'; c.fill(); c.save(); rr(0, -40, 260, 40, 8); c.clip(); for (let i = -1; i < 7; i++) { c.beginPath(); c.moveTo(i * 44, 0); c.lineTo(i * 44 + 22, 0); c.lineTo(i * 44 + 44, -40); c.lineTo(i * 44 + 22, -40); c.closePath(); c.fillStyle = '#fff'; c.fill(); } c.restore(); c.restore();
    fillR(-110, 10, 220, 8, 4, '#4a5568'); fillR(-110, 50, 220, 8, 4, '#4a5568'); c.restore();
    c.save(); c.translate(360, 790); shadowOn(20, 10, 0.4); rr(-290, -210, 580, 420, 22); c.fillStyle = '#111521'; c.fill(); shadowOff();
    for (let i = 0; i < 9; i++) { fillR(-268 + i * 64, -198, 30, 20, 4, '#e8e8e8'); fillR(-268 + i * 64, 178, 30, 20, 4, '#e8e8e8'); }
    rr(-250, -160, 500, 320, 12); c.fillStyle = lg(0, -160, 0, 160, [[0, '#ffd27a'], [1, '#ff8a5a']]); c.fill();
    c.save(); c.translate(-100, 0); c.beginPath(); c.moveTo(-70, 12); c.quadraticCurveTo(-34, -42, 0, -18); c.quadraticCurveTo(34, -42, 70, 12); c.quadraticCurveTo(0, 82, -70, 12); c.fillStyle = '#e8453c'; c.fill(); c.restore();
    c.save(); c.translate(120, 0); c.rotate(-0.6); c.beginPath(); c.moveTo(-70, 16); c.lineTo(40, 16); c.quadraticCurveTo(80, 14, 88, -20); c.lineTo(-70, -20); c.closePath(); c.fillStyle = '#dfe6ee'; c.fill(); fillR(-130, -18, 64, 32, 12, '#8a5a33'); c.restore();
    c.restore();
    if (st > 0.9) iconX(360, 790, 3.0, pop(st, 0.9, 0.4));
  };
  const outdoorHero = (cx, cy, z, T) => { bgOutdoor(cx, cy, z, T); camBegin(cx, cy, z); };

  // inicio (relativo a la línea) de la n-ésima palabra que coincide, para cortar en sincronía con la voz
  const wt = (li, word, n = 0) => { const l = LINES[li]; const ws = l.chunks.flat(); for (const x of ws) if (x.w.replace(/[^\p{L}\p{N}]/gu, '') === word && n-- === 0) return Math.max(0, x.s - l.start - 0.1); throw new Error('word ' + word); };
  const S = [];
  // 0 — gancho
  S.push((lt, d, T) => shots(lt, d, [0, Math.max(1.0, wt(0, 'muerde') - 0.3), wt(0, 'próximos'), wt(0, 'casi')], [
    (st, sd) => { // caminando feliz
      outdoorHero(lerp(250, 300, st / sd), 760, 1.05, T);
      const hx = lerp(70, 270, st / sd); drawChar(HIKER, { x: hx, y: GY, s: 0.95, look: 0.9, mood: 'smile', t: T, ...walkPose(st * 7.5, 0.5, 1) });
      c.font = '800 40px Inter'; c.fillStyle = 'rgba(255,255,255,.9)'; for (let i = 0; i < 2; i++) { const a = (st * 0.9 + i * 0.5) % 1; c.globalAlpha = Math.sin(a * Math.PI); c.fillText('♪', hx + 60 + a * 40, GY - 400 - a * 90); } c.globalAlpha = 1;
      camEnd();
    },
    (st, sd) => { // serpiente ataca
      c.save(); shake(st, 0.8, 0.4, 14); outdoorHero(560, 880, 2.0, T);
      let head = [590, 860 + Math.sin(T * 1.7) * 5];
      if (st > 0.6) { const k = ease(clamp01((st - 0.6) / 0.15)); head = [lerp(590, 470, k), lerp(860, 925, k)]; }
      if (st > 1.05) { const k = ease(clamp01((st - 1.05) / 0.3)); head = [lerp(470, 590, k), lerp(925, 860, k)]; }
      fillR(330, 760, 110, 230, 40, '#cdb78a'); fillR(330, 960, 130, 34, 14, '#7a4b2a');
      snakeCoil(620, GY, head, T, 1);
      if (st > 0.72 && st < 1.3) starburst(455, 915, lerp(26, 52, easeOut((st - 0.72) / 0.2)), st * 2, 1 - (st - 1.0) / 0.3);
      camEnd(); c.restore();
    },
    (st, sd) => { // cara de susto + reloj
      c.save(); shake(st, 0, 0.3, 8); outdoorHero(300, 700, 2.1, T);
      drawChar(HIKER, { x: 300, y: GY, s: 0.95, mood: 'o', eyes: 'wide', sweat: T, brow: 8, look: -0.5, t: T, squash: Math.exp(-st * 7) * Math.sin(st * 30) * 0.06, armL: [-0.3, -0.6], armR: [0.3, 0.6] });
      camEnd(); c.restore();
      iconWarn(130, 470, 1.4, pop(st, 0.15)); stopwatch(570, 470, 1.15, T, pop(st, 0.45));
    },
    (st, sd) => filmFrame(st),
  ], ['zoom', 'slide', 'zoom', 'up']));
  // 1 — aléjate
  S.push((lt, d, T) => shots(lt, d, [0, wt(1, 'La'), wt(1, 'Da')], [
    (st, sd) => {
      outdoorHero(330, 740, 1.45, T); const k = ease(clamp01(st / 1.8));
      const hx = lerp(330, 240, k); const moving = st < 1.8;
      drawChar(HIKER, { x: hx, y: GY, s: 0.95, look: 0.9, mood: 'worry', sweat: T, t: T, ...(moving ? walkPose(-st * 6.5, 0.42, -1) : { armL: [0.15, 0.2], armR: [-0.15, -0.2] }) });
      snakeCoil(600, GY, [575, 860 + Math.sin(T * 1.5) * 5], T, 1);
      camEnd(); badge(1, 100, 300, pop(st, 0.05));
    },
    (st, sd) => {
      outdoorHero(560, 880, 1.9, T);
      const turn = clamp01((st - 0.9) / 0.4);
      snakeCoil(600, GY, [lerp(575, 640, ease(turn)), 860 + Math.sin(T * 1.5) * 5], T, 1);
      camEnd();
      const a = clamp01(st / 0.4); c.globalAlpha = a; dashed(470, 1080, 160, 1080, 'rgba(255,255,255,.9)', 8); arrowHead(140, 1080, Math.PI, '#fff', 1.4); c.globalAlpha = 1;
      if (st > 0.5) iconX(310, 1080, 1.1, pop(st, 0.5));
    },
    (st, sd) => {
      outdoorHero(340, 760, 1.0, T);
      drawChar(HIKER, { x: 140, y: GY, s: 0.95, look: 0.9, mood: 'calm', t: T, armL: [0.12, 0.15], armR: [-0.12, -0.15] });
      snakeCoil(610, GY, [590, 860 + Math.sin(T * 1.5) * 5], T, 1);
      dashed(220, 1062, 520, 1062, 'rgba(255,255,255,.85)', 6); arrowHead(526, 1062, 0, '#fff'); arrowHead(214, 1062, Math.PI, '#fff');
      camEnd();
      pauseIcon(140, 470, 1.3, pop(st, 0.3)); if (st > 1.0) iconCheck(140, 470, 1.3, pop(st, 1.0));
    },
  ], ['slide', 'zoom', 'up']));
  // 2 — calma
  S.push((lt, d, T) => shots(lt, d, [0, wt(2, 'Si'), wt(2, 'veneno')], [
    (st, sd) => {
      outdoorHero(360, 720, 2.0, T); const br = Math.sin(st * 2.2);
      drawChar(HIKER, { x: 360, y: GY, s: 1.0, mood: 'calm', eyes: 'happy', t: T, bob: br * 3, squash: br * 0.012, armL: [0.1, 0.1], armR: [-0.1, -0.1] });
      camEnd();
      const ex = (st * 2.2 / (2 * Math.PI)) % 1; if (ex > 0.5) { const a = (ex - 0.5) * 2; c.globalAlpha = Math.sin(a * Math.PI) * 0.8; circle(460 + a * 70, 610 + a * 10, 18 + a * 18, '#ffffff'); circle(490 + a * 80, 590, 12 + a * 10, '#ffffff'); c.globalAlpha = 1; }
      badge(2, 100, 300, pop(st, 0.05));
    },
    (st, sd) => {
      bgDark('#3a1530', '#1a0a1a');
      const ph = st * 4.6; const beat = Math.pow(Math.max(0, Math.sin(ph * Math.PI * 2 / 2)), 3);
      c.save(); shake(st, 0, sd, 3); iconHeart(360, 560, 4.0 + beat * 0.9); c.restore();
      fillR(60, 880, 600, 160, 28, 'rgba(0,0,0,.4)');
      const ecg = (u) => { u -= Math.floor(u); if (u < 0.3) return 0; if (u < 0.34) return ((u - 0.3) / 0.04) * 10; if (u < 0.38) return 10 - ((u - 0.34) / 0.04) * 62; if (u < 0.42) return -52 + ((u - 0.38) / 0.04) * 62; if (u < 0.5) return 10 - ((u - 0.42) / 0.08) * 10; if (u < 0.7) return -Math.sin(((u - 0.5) / 0.2) * Math.PI) * 15; return 0; };
      c.save(); rr(60, 880, 600, 160, 28); c.clip(); c.beginPath(); for (let x = 80; x <= 640; x += 3) { const y = 965 - ecg((st - (640 - x) / 260) * 2.3) * 1.3; x === 80 ? c.moveTo(x, y) : c.lineTo(x, y); } c.strokeStyle = '#ff4d6d'; c.lineWidth = 6; c.lineJoin = 'round'; c.stroke(); c.restore();
      textPill('+ RÁPIDO', 360, 1150, '#e8362d', pop(st, 0.6), 40);
    },
    (st, sd) => { bgDark('#173257', '#0b1a33'); bodyDiagram(st, 2.2); textPill('VENENO', 520, 330, '#2fbf5b', pop(st, 0.5), 36); },
  ], ['zoom', 'zoom', 'slide']));
  // 3 — anillos y reloj
  S.push((lt, d, T) => shots(lt, d, [0, wt(3, 'Si')], [
    (st, sd) => { bgSolid('#e9f5ff', '#cfe6ff'); const z = lerp(1, 1.08, st / sd); c.save(); c.translate(360, 700); c.scale(z, z); c.translate(-360, -700); bigArm({ fly: [0.35, 1.15, 1.95].map((t0) => clamp01((st - t0) / 0.6)), t: T }); c.restore(); },
    (st, sd) => fingerSwell(st),
  ], ['zoom', 'slide']));
  // 4 — inmovilizar
  S.push((lt, d, T) => shots(lt, d, [0, wt(4, 'altura') - 0.2, wt(4, 'Una')], [
    (st, sd) => {
      outdoorHero(360, 760, 1.55, T);
      const hero = { x: 360, y: GY, s: 1.0, mood: 'calm', t: T, armR: [0.2, 0.12], armL: [0.6, 1.25], tilt: -0.05, look: 0.3 };
      drawChar(HIKER, hero); camEnd();
      pauseIcon(560, 640, 1.4, pop(st, 0.4));
    },
    (st, sd) => {
      outdoorHero(420, 720, 1.6, T);
      const hero = { x: 360, y: GY, s: 1.0, mood: 'calm', t: T, armL: [0.12, 0.1], armR: [0.2, 0.12] };
      drawChar(HIKER, hero);
      const hx = hero.x + 150, heartY = hero.y - 262, handY = hero.y - 256 + 64 * Math.cos(0.2) + 62 * Math.cos(0.12);
      iconHeart(hx, heartY, 0.9 + Math.pow(Math.max(0, Math.sin(T * 4)), 3) * 0.08);
      const a = clamp01((st - 0.3) / 0.4), bob = Math.sin(T * 5) * 5; c.globalAlpha = a; dashed(hx, heartY + 46, hx, handY - 8 + bob, '#ffc928', 7); arrowHead(hx, handY + 12 + bob, Math.PI / 2, '#ffc928', 1.5); c.globalAlpha = 1;
      line([[hx - 70, heartY], [hx + 70, heartY]], 4, 'rgba(255,255,255,.6)');
      camEnd();
    },
    (st, sd) => {
      bgSolid('#fff6e6', '#ffe6c2');
      bigArm({ gone: [true, true, true], splint: clamp01((st - 0.5) / 0.5), bands: clamp01((st - 1.1) / 1.2) * 3, t: T, ox: 430, oy: 820, rot: -0.85 });
      // palo y revista
      c.save(); const a = pop(st, 0.05); c.translate(190, 330); c.scale(a, a); c.rotate(-0.4); fillR(-110, -14, 220, 28, 12, '#9a6b3a'); fillR(-110, -14, 220, 9, 5, '#c08a55'); c.restore();
      c.save(); const b = pop(st, 0.25); c.translate(520, 340); c.scale(b, b); c.rotate(0.15); shadowOn(10, 5, 0.25); rr(-70, -90, 140, 180, 8); c.fillStyle = '#ff6a8a'; c.fill(); shadowOff(); fillR(-56, -74, 112, 24, 4, '#fff'); fillR(-56, -38, 112, 70, 6, '#ffd0da'); fillR(-56, 44, 80, 10, 4, '#fff'); fillR(-56, 62, 60, 10, 4, '#fff'); c.restore();
    },
  ], ['up', 'zoom', 'slide']));
  // 5 — mitos (una tarjeta por plano)
  const mythCard = (kd, bgA, bgB) => (st, sd) => {
    bgDark(bgA, bgB);
    const a = easeBack(st / 0.4); c.save(); c.translate(360, 700); c.scale(a, a); c.rotate((1 - clamp01(a)) * 0.15);
    shadowOn(30, 14, 0.4); rr(-260, -260, 520, 520, 56); c.fillStyle = '#fff'; c.fill(); shadowOff();
    c.save(); c.scale(2.0, 2.0);
    if (kd === 'mouth') { c.beginPath(); c.moveTo(-70, 12); c.quadraticCurveTo(-34, -42, 0, -18); c.quadraticCurveTo(34, -42, 70, 12); c.quadraticCurveTo(0, 82, -70, 12); c.fillStyle = '#e8453c'; c.fill(); line([[-70, 12], [0, 30], [70, 12]], 6, '#a82820'); c.save(); c.translate(0, -70); c.beginPath(); c.moveTo(0, -30); c.quadraticCurveTo(26, 4, 0, 16); c.quadraticCurveTo(-26, 4, 0, -30); c.fillStyle = '#34b04a'; c.fill(); c.restore(); }
    if (kd === 'knife') { c.rotate(-0.6); c.beginPath(); c.moveTo(-60, 18); c.lineTo(50, 18); c.quadraticCurveTo(92, 16, 100, -22); c.lineTo(-60, -22); c.closePath(); c.fillStyle = lg(0, -22, 0, 18, [[0, '#e3eaf2'], [1, '#aab6c5']]); c.fill(); fillR(-120, -20, 66, 34, 14, '#8a5a33'); fillR(-68, -26, 14, 46, 4, '#6b4222'); }
    if (kd === 'band') { rr(-100, -34, 200, 68, 34); c.fillStyle = '#e0a077'; c.fill(); fillR(-14, -46, 32, 92, 8, '#e8362d'); line([[2, 0], [44, -46]], 10, '#e8362d'); line([[2, 0], [48, 52]], 10, '#e8362d'); }
    c.restore(); c.restore();
    c.save(); shake(st, 0.75, 0.3, 10); iconX(540, 930, 2.4, pop(st, 0.7, 0.3)); c.restore();
  };
  S.push((lt, d, T) => shots(lt, d, [0, wt(5, 'No'), wt(5, 'no', 0), wt(5, 'no', 1)], [(st) => filmFrame(st), mythCard('mouth', '#2a4f8a', '#14264a'), mythCard('knife', '#4a2f7a', '#1e1240'), mythCard('band', '#7a2f4f', '#3a1024')], ['zoom', 'up', 'slide', 'slide']));
  // 6 — no cazarla, foto, antídoto
  S.push((lt, d, T) => shots(lt, d, [0, wt(6, 'Si'), wt(6, 'Con')], [
    (st, sd) => {
      outdoorHero(430, 800, 1.45, T);
      const poke = Math.sin(st * 6) * 0.08;
      const hero = { x: 300, y: GY, s: 0.95, look: 0.9, mood: 'smile', t: T, armR: [1.2 + poke, 1.4 + poke], armL: [0.1, 0.1], lean: 0.06 };
      const hiss = st > 0.8;
      snakeCoil(600, GY, [lerp(585, 560, hiss ? 1 : 0), hiss ? 820 : 860 + Math.sin(T * 1.5) * 5], T, 1.05);
      drawChar(HIKER, hero);
      const e = [hero.x + (58 + 64 * Math.sin(hero.armR[0]) + 62 * Math.sin(hero.armR[1])) * 0.95, hero.y + (-256 + 64 * Math.cos(hero.armR[0]) + 62 * Math.cos(hero.armR[1])) * 0.95];
      line([[e[0] - 30, e[1] + 10], [e[0] + 170, e[1] + 70]], 10, '#8a5a33');
      camEnd();
      if (hiss) { c.globalAlpha = clamp01((st - 0.8) / 0.2); for (let i = 0; i < 3; i++) { const r = 40 + i * 26 + ((T * 60) % 26); c.beginPath(); c.arc(560, 560, r, -0.6, 0.6); c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 5; c.stroke(); } c.globalAlpha = 1; }
      if (st > 1.2) iconX(360, 420, 1.8, pop(st, 1.2));
    },
    (st, sd) => {
      outdoorHero(340, 760, 1.0, T);
      const hero = { x: 120, y: GY, s: 0.95, look: 0.9, mood: 'smile', t: T, armR: [1.5, 1.5], armL: [0.1, 0.1] };
      snakeCoil(600, GY, [575, 868 + Math.sin(T * 1.5) * 6], T, 1);
      drawChar(HIKER, hero);
      const hh = [hero.x + (58 + 126 * Math.sin(1.5)) * 0.95, hero.y + (-256 + 126 * Math.cos(1.5)) * 0.95];
      c.save(); c.translate(hh[0] + 14, hh[1]); rr(-18, -34, 36, 66, 8); c.fillStyle = '#20233a'; c.fill(); rr(-14, -30, 28, 56, 5); c.fillStyle = '#3a5bd9'; c.fill(); c.restore();
      const t0 = 1.2, sz = 150 * (1 + Math.max(0, 0.12 - Math.abs(st - t0)) * 1.5);
      c.save(); c.globalAlpha = clamp01(st / 0.3); c.translate(590, 880); c.strokeStyle = '#fff'; c.lineWidth = 7; c.lineCap = 'round';
      for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { c.beginPath(); c.moveTo(sx * sz, sy * (sz - 40)); c.lineTo(sx * sz, sy * sz); c.lineTo(sx * (sz - 40), sy * sz); c.stroke(); }
      c.restore();
      dashed(hh[0] + 40, 1062, 520, 1062, 'rgba(255,255,255,.85)', 6); arrowHead(526, 1062, 0, '#fff'); arrowHead(hh[0] + 34, 1062, Math.PI, '#fff');
      camEnd();
      const fl = st - t0; if (fl > 0 && fl < 0.35) { c.globalAlpha = (1 - fl / 0.35) * 0.6; c.fillStyle = '#fff'; c.fillRect(0, 0, W, H); c.globalAlpha = 1; }
    },
    (st, sd) => {
      bgSolid('#e9f5ff', '#cfe6ff');
      phoneBig(230, 720, 1.05, () => {
        c.fillStyle = lg(0, -206, 0, 206, [[0, '#8ccdf7'], [0.5, '#bfe7a8'], [1, '#86cf5e']]); c.fillRect(-100, -210, 200, 420);
        c.save(); c.translate(0, 0); snakeChain(coilPoints(0, 90, [-10, 10], { r0: 50, r1: 20, lift: 50 }), { scale: 0.62, t: 0 }); c.restore();
        fillR(-98, 150, 196, 56, 0, 'rgba(0,0,0,.35)'); circle(0, 178, 18, '#fff');
      }, -0.06);
      const a = clamp01((st - 0.5) / 0.4); c.globalAlpha = a; line([[370, 720], [430, 720]], 10, '#3a7bff'); arrowHead(456, 720, 0, '#3a7bff', 1.4); c.globalAlpha = 1;
      vial(560, 720, 1.5, pop(st, 0.7));
      if (st > 1.4) iconCheck(560, 520, 1.3, pop(st, 1.4));
    },
  ], ['zoom', 'slide', 'up']));
  // 7 — emergencias y hospital
  S.push((lt, d, T) => shots(lt, d, [0, wt(7, 'aunque'), wt(7, 'El')], [
    (st, sd) => {
      bgSolid('#ffeef0', '#ffd6dc');
      for (let i = 0; i < 3; i++) { const a = ((T * 0.9 + i / 3) % 1); c.globalAlpha = 1 - a; c.beginPath(); c.arc(360, 700, 260 + a * 160, 0, Math.PI * 2); c.strokeStyle = '#ff5a6e'; c.lineWidth = 6; c.stroke(); } c.globalAlpha = 1;
      c.save(); shake(st, 0.2, sd, 3);
      phoneBig(360, 700, 1.15, () => {
        c.fillStyle = lg(0, -206, 0, 206, [[0, '#ff5a6e'], [1, '#c8233a']]); c.fillRect(-100, -210, 200, 420);
        c.fillStyle = '#fff'; c.font = '900 64px Inter'; c.textAlign = 'center'; c.fillText('SOS', 0, -60);
        const p = 1 + Math.sin(T * 10) * 0.06; c.save(); c.translate(0, 90); c.scale(p, p); circle(0, 0, 50, '#2fbf5b'); c.save(); c.rotate(-0.6); fillR(-26, -10, 52, 20, 10, '#fff'); fillR(-30, -18, 16, 30, 8, '#fff'); fillR(14, -18, 16, 30, 8, '#fff'); c.restore(); c.restore();
      }, Math.sin(T * 14) * 0.03 * (st > 0.2 ? 1 : 0));
      c.restore();
    },
    (st, sd) => {
      bgOutdoor(300 + st * 160, 800, 1.2, T); camBegin(360, 800, 1.2);
      fillR(-400, 930, 1600, 110, 0, '#59616f'); for (let i = -6; i < 14; i++) fillR(i * 110 - ((T * 900) % 110), 985, 60, 9, 4, '#f4f1e6');
      c.save(); c.translate(320, 995 + Math.sin(T * 30) * 1.5);
      shadowOn(14, 8, 0.25); rr(-130, -150, 230, 120, 22); c.fillStyle = '#fff'; c.fill(); rr(80, -118, 100, 88, 20); c.fill(); shadowOff();
      fillR(-130, -78, 310, 16, 0, '#e8362d'); rr(100, -108, 52, 40, 10); c.fillStyle = '#9fd8ff'; c.fill(); fillR(-82, -128, 44, 14, 4, '#e8362d'); fillR(-67, -143, 14, 44, 4, '#e8362d');
      const on = Math.floor(T * 6) % 2 === 0; fillR(-40, -170, 30, 20, 8, on ? '#ff3030' : '#7a1c1c'); fillR(0, -170, 30, 20, 8, on ? '#2f5dff' : '#1c2a66');
      c.globalAlpha = 0.25; circle(on ? -25 : 15, -160, 50, on ? '#ff3030' : '#2f5dff'); c.globalAlpha = 1;
      for (const wx of [-70, 130]) { circle(wx, -26, 32, '#252a35'); circle(wx, -26, 16, '#c3cbd8'); c.save(); c.translate(wx, -26); c.rotate(T * 20); line([[-14, 0], [14, 0]], 4, '#7f8896'); line([[0, -14], [0, 14]], 4, '#7f8896'); c.restore(); }
      c.restore(); camEnd();
      speedLines(T, 500, 1150, 12);
      stopwatch(580, 380, 1.0, T * 2, pop(st, 0.3));
    },
    (st, sd) => {
      outdoorHero(380, 760, 1.3, T);
      const bx = 430, by = 520; rr(bx, by, 340, 420, 14); c.fillStyle = '#f4f7fb'; c.fill(); fillR(bx - 12, by - 22, 364, 30, 10, '#5aa0e0');
      circle(bx + 170, by + 70, 42, '#e8362d'); fillR(bx + 142, by + 60, 56, 20, 4, '#fff'); fillR(bx + 160, by + 42, 20, 56, 4, '#fff');
      for (let q = 0; q < 2; q++) fillR(bx + 60 + q * 160, by + 160, 70, 60, 8, '#bfe1ff');
      const hero = { x: 270, y: GY, s: 0.95, look: 0.8, mood: 'smile', t: T, armR: [0.2, 0.12], armL: [0.1, 0.1] };
      drawChar(HIKER, hero); splintOn(hero);
      const docA = [-1.9, -2.6];
      const doc = { x: 520, y: GY, s: 0.95, flip: -1, look: 0.8, mood: 'smile', t: T, armL: docA, armR: [0.15, 0.1] };
      drawChar(DOC, doc);
      const dh = [doc.x - (-58 + 64 * Math.sin(docA[0]) + 62 * Math.sin(docA[1])) * 0.95, doc.y + (-256 + 64 * Math.cos(docA[0]) + 62 * Math.cos(docA[1])) * 0.95];
      vial(dh[0], dh[1] - 40, 0.6, pop(st, 0.3));
      for (let i = 0; i < 5; i++) { const a = (T * 0.8 + i / 5) % 1; sparkle(dh[0] + Math.cos(i * 1.9) * 70, dh[1] - 60 - a * 90, 14 * Math.sin(a * Math.PI)); }
      camEnd();
      if (st > 1.6) iconCheck(360, 360, 1.4, pop(st, 1.6));
    },
  ], ['zoom', 'slide', 'up']));
  // 8 — final
  S.push((lt, d, T) => shots(lt, d, [0, wt(8, 'Y')], [
    (st, sd) => {
      bgSolid('#eef8ff', '#d4ebff');
      const card = (y, a, col, label, draw) => { if (a <= 0) return; c.save(); c.translate(360, y); c.scale(a, a); shadowOn(24, 10, 0.25); rr(-270, -150, 540, 300, 44); c.fillStyle = '#fff'; c.fill(); shadowOff(); draw(); c.fillStyle = col; c.font = '900 56px Inter'; c.textAlign = 'left'; c.fillText(label, -20, 20); c.restore(); };
      card(520, pop(st, 0.1), '#ff3b5c', 'CALMA', () => iconHeart(-150, 0, 1.6 + Math.pow(Math.max(0, Math.sin(T * 3)), 3) * 0.12));
      card(900, pop(st, 1.1), '#3a7bff', 'RAPIDEZ', () => stopwatch(-150, 10, 1.1, T * 2));
    },
    (st, sd) => {
      const k = ease(clamp01(st / sd)), z = lerp(1.05, 1.3, k);
      outdoorHero(360, lerp(760, 740, k), z, T);
      snakeChain(slitherPoints(lerp(320, 1000, clamp01(st / sd)), 925, 1, T, 46, 8, 7), { scale: 0.55, t: T });
      const hero = { x: 360, y: GY, s: 0.98, mood: 'big', t: T, bob: -Math.abs(Math.sin(T * 3)) * 5, armR: [2.3, 2.95], armL: [0.15, 0.15], brow: 4, squash: Math.exp(-st * 6) * Math.sin(st * 25) * 0.05 };
      drawChar(HIKER, hero);
      const e = [58 + Math.sin(2.3) * 64, -256 + Math.cos(2.3) * 64], h = [e[0] + Math.sin(2.95) * 62, e[1] + Math.cos(2.95) * 62];
      c.save(); c.translate(hero.x, hero.y + hero.bob); c.scale(0.98, 0.98); rr(h[0] - 7, h[1] - 38, 14, 34, 7); c.fillStyle = '#e0a077'; c.fill(); circle(h[0], h[1], 17, '#e0a077'); c.restore();
      for (let i = 0; i < 7; i++) { const a = (T * 0.8 + i / 7) % 1; sparkle(360 + Math.cos(i * 1.7) * 230, GY - 120 - a * 440 + Math.sin(i) * 30, 18 * Math.sin(a * Math.PI)); }
      camEnd();
      if (st > 0.4) iconCheck(600, 330, 1.4, pop(st, 0.4));
    },
  ], ['up', 'zoom']));
  return { scenes: S };
}
