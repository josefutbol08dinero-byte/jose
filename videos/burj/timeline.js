// Burj Khalifa (words.js + ../motor2d/common.js + timeline.js)
const TIERS = [[0, .16, 130], [.16, .3, 108], [.3, .42, 88], [.42, .52, 72], [.52, .6, 58], [.6, .66, 46], [.66, .7, 36]];
const burj = (x, yb, H, p = 1, o = {}) => { const top = yb - H * p; let s = `<defs><linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="#d8eeff"/><stop offset=".45" stop-color="#7fb6e8"/><stop offset="1" stop-color="#3a78bd"/></linearGradient></defs>`;
  const st = o.ghost ? `fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="10 8" opacity="${o.ghost}"` : `fill="${o.dark ? '#1f2a44' : 'url(#gl)'}" stroke="${o.dark ? '#111a30' : '#2c5f99'}" stroke-width="2"`;
  TIERS.forEach(([a, b, w]) => { const y0 = yb - H * a, y1 = Math.max(yb - H * b, top); if (y1 >= y0) return; s += `<rect x="${x - w / 2}" y="${y1}" width="${w}" height="${y0 - y1}" ${st}/>`;
    if (!o.ghost && !o.dark) s += [.25, .5, .75].map(f => `<line x1="${x - w / 2 + w * f}" y1="${y1}" x2="${x - w / 2 + w * f}" y2="${y0}" stroke="#fff" stroke-width="1.5" opacity=".35"/>`).join(''); });
  const ys = yb - H * .7; if (top < ys) s += `<polygon points="${x - 6},${ys} ${x + 6},${ys} ${x + 1.5},${top} ${x - 1.5},${top}" ${o.ghost ? st : `fill="${o.dark ? '#111a30' : '#d9dbe3'}" stroke="#8a8d99" stroke-width="1"`}/>`;
  return s; };
const eiffel = (x, yb, h) => { const l = f => f * h; return `<path d="M${x - l(.3)},${yb} L${x - l(.04)},${yb - l(.55)} L${x - l(.012)},${yb - h} L${x + l(.012)},${yb - h} L${x + l(.04)},${yb - l(.55)} L${x + l(.3)},${yb} L${x + l(.22)},${yb} Q${x},${yb - l(.3)} ${x - l(.22)},${yb}Z" fill="#8a6a4a" stroke="#5a4028" stroke-width="2"/>${[.2, .4, .55, .75].map(f => `<line x1="${x - l(.3) * (1 - f) - 1}" y1="${yb - l(f)}" x2="${x + l(.3) * (1 - f) + 1}" y2="${yb - l(f)}" stroke="#5a4028" stroke-width="2"/>`).join('')}`; };
const crane = (x, yb, h, lt = 0, dir = 1) => `<g transform="translate(${x},${yb})"><rect x="-8" y="${-h}" width="16" height="${h}" fill="none" stroke="#f4b400" stroke-width="3"/>${R(Math.floor(h / 24)).map(i => `<line x1="-8" y1="${-i * 24}" x2="8" y2="${-i * 24 - 24}" stroke="#f4b400" stroke-width="2"/>`).join('')}<rect x="${dir > 0 ? -20 : -110}" y="${-h - 8}" width="130" height="8" fill="#f4b400"/><line x1="${dir * 80}" y1="${-h}" x2="${dir * 80}" y2="${-h + 60 + 10 * Math.sin(lt * 2)}" stroke="#333" stroke-width="2"/><rect x="${dir * 80 - 10}" y="${-h + 58 + 10 * Math.sin(lt * 2)}" width="20" height="12" fill="#888"/></g>`;
const bgDesert = (lt = 0, mode = 'day') => { const c = { day: ['#7fc8ff', '#ffe3b0'], dusk: ['#3a2a6b', '#ff9a5a'], night: ['#0b1030', '#2a3a7a'] }[mode];
  return `<defs><linearGradient id="sk_${mode}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c[0]}"/><stop offset="1" stop-color="${c[1]}"/></linearGradient></defs><rect x="-200" y="-200" width="976" height="1200" fill="url(#sk_${mode})"/>${mode === 'day' ? `<circle cx="470" cy="330" r="46" fill="#fff6c9" opacity=".9"/>` : ''}<path d="M-200,900 Q0,830 150,880 T420,860 T780,890 L780,1300 L-200,1300Z" fill="${mode === 'night' ? '#3a3350' : '#e8b86d'}"/><path d="M-200,950 Q100,900 300,940 T780,930 L780,1300 L-200,1300Z" fill="${mode === 'night' ? '#2a2540' : '#d9a352'}"/><rect x="-200" y="958" width="976" height="400" fill="${mode === 'night' ? '#241f38' : '#c98f3f'}"/>`; };
const wind = (x0, y0, len, lt, a = 1, color = '#fff') => a <= 0 ? '' : `<path d="M${x0},${y0} q${len / 8},-16 ${len / 4},0 t${len / 4},0 t${len / 4},0 t${len / 4},0" stroke="${color}" stroke-width="5" fill="none" stroke-linecap="round" stroke-dasharray="40 26" stroke-dashoffset="${-lt * 140}" opacity="${a * .85}"/>`;
const vortex = (x, y, r, lt, color = '#ff5a5a', a = 1) => `<g transform="translate(${x},${y}) rotate(${lt * 200})" opacity="${a}"><circle r="${r}" fill="none" stroke="${color}" stroke-width="5" stroke-dasharray="${r * 2.2} ${r * 1.4}"/><circle r="${r * .5}" fill="none" stroke="${color}" stroke-width="4" stroke-dasharray="${r} ${r * .8}"/></g>`;
const flower = (x, y, s) => G(x, y, s, R(6).map(i => `<ellipse cx="0" cy="-34" rx="14" ry="38" fill="#ffb3d1" stroke="#d6709a" stroke-width="3" transform="rotate(${i * 60})"/>`).join('') + `<circle r="12" fill="#ffd166"/>`);
const yplan = (x, y, s, lt = 0, a = 1) => G(x, y, s, [90, 210, 330].map(r => `<rect x="-22" y="-120" width="44" height="120" rx="20" fill="#7fb6e8" stroke="#fff" stroke-width="4" transform="rotate(${r - 90 + 90})"/>`).join('') + `<polygon points="-30,-17 0,-34 30,-17 30,17 0,34 -30,17" fill="#2c5f99" stroke="#fff" stroke-width="4"/>`);
const truck = (x, y, s, drum = 0, lt = 0) => G(x, y, s, `<rect x="-90" y="-46" width="170" height="26" fill="#555"/><rect x="40" y="-90" width="60" height="70" rx="8" fill="#f4b400"/><rect x="52" y="-80" width="30" height="26" fill="#bfe6ff"/><ellipse cx="-20" cy="-84" rx="60" ry="40" fill="#e9ecef" stroke="#8a95a5" stroke-width="4" transform="rotate(-12 -20 -84)"/>${R(5).map(i => `<line x1="${-70 + i * 22}" y1="-118" x2="${-50 + i * 22}" y2="-52" stroke="#8a95a5" stroke-width="3" opacity="${.5 + .5 * Math.sin(lt * 5 + i)}"/>`).join('')}<circle cx="-50" cy="-14" r="18" fill="#222"/><circle cx="20" cy="-14" r="18" fill="#222"/><circle cx="80" cy="-14" r="18" fill="#222"/>`);
const person2 = (x, y, s, lt, i, c) => G(x, y + Math.abs(Math.sin(lt * 5 + i)) * -6, s, `<circle cy="-120" r="16" fill="#f1c7a1"/><path d="M-18,-132 Q0,-158 18,-132Z" fill="#ffd166"/><rect x="-16" y="-104" width="32" height="56" rx="10" fill="${c}"/><rect x="-14" y="-50" width="12" height="50" fill="#264653"/><rect x="2" y="-50" width="12" height="50" fill="#264653"/>`);
const tree = (x, yb, h, rot) => G(x, yb, 1, `<rect x="-6" y="${-h}" width="12" height="${h}" fill="#7a5230"/><circle cy="${-h}" r="${h * .3}" fill="#3dbb6a"/><circle cx="${h * .18}" cy="${-h + 14}" r="${h * .22}" fill="#2f9e5a"/>`, rot);
const wpos = (t, t0, t1, a, b) => lerp(a, b, E.inOut(clamp((t - t0) / Math.max(.1, t1 - t0))));
const cnt_ = (t, t0, t1, a, b) => Math.round(lerp(a, b, clamp((t - t0) / Math.max(.1, t1 - t0))));
const fmt = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
const thermo = (x, y, s, hot = 1) => G(x, y, s, `<rect x="-14" y="-90" width="28" height="140" rx="14" fill="#fff"/><circle cy="58" r="26" fill="#fff"/><rect x="-7" y="${-50 + 60 * (1 - hot)}" width="14" height="${100 - 60 * (1 - hot)}" fill="#e63946"/><circle cy="58" r="17" fill="#e63946"/>`);
const sway = (t, k) => Math.sin(t * 3) * k;

// 0. Gancho: 2,5 Torres Eiffel
{ const bj = at(0, 'burj'), ei = at(0, 'eiffel'), dos = at(0, 'dos'), me = at(0, 'media'), och = at(0, 'ochocientos');
  sc(lt => drift(lt, 1, 1.03, 600, 580), (lt, t) => { let x = bgDesert(t);
    x += G(110, 940, pop(t, ei), eiffel(0, 0, 255)) + G(110, 685, pop(t, dos), eiffel(0, 0, 255)) + G(110, 430, pop(t, me), eiffel(0, 0, 127));
    x += burj(390, 940, 640, E.out(clamp((t - bj) / 2.8)));
    x += dimension(520, 300, 940, fade(t, och, .3)) + pill(470, 540, '828 m', PILL.red, pop(t, och)) + pill(390, 1000, 'BURJ KHALIFA · DUBÁI', PILL.blue, pop(t, bj)) + pill(110, 1000, '2,5 EIFFEL', PILL.purple, pop(t, me));
    return x; });
  fx(ei, 'pop'); fx(dos, 'pop'); fx(me, 'pop'); fx(bj, 'whoosh'); fx(och, 'shimmer'); }

// 1. 2004 en el desierto
{ const ca = at(1, 'cuatro'), de = at(1, 'desierto'), co = at(1, 'construir'), hi = at(1, 'historia');
  sc(lt => drift(lt, 1, 1.04, 600, 590), (lt, t) => { let x = bgDesert(t) + crane(90, 960, 300, lt) + crane(500, 960, 240, lt + 1, -1);
    x += burj(300, 960, 620, 1, { ghost: Math.max(.001, fade(t, co, .6)) });
    x += calendar(440, 520, pop(t, ca) * .8, 'AÑO', '2004') + pill(300, 1000, 'DESIERTO DE DUBÁI', PILL.gold, pop(t, de)) + pill(300, 440, 'EL MÁS ALTO DE LA HISTORIA', PILL.red, pop(t, hi));
    return x; });
  fx(ca, 'pop'); fx(de, 'pop'); fx(co, 'shimmer'); fx(hi, 'pop'); }

// 2. La forma de Y
{ const s = at(2, 'smith'), f = at(2, 'forma'), fl = at(2, 'flor'), so = at(2, 'sostenga');
  const smith = mk({ x: 110, seed: 13, hairStyle: 'short', hair: '#9a9a9a', skin: '#f1c7a1', shirt: '#34495e', pants: '#2b2d42', glasses: true, s: .95 });
  sc(lt => drift(lt, 1, 1.04, 600, 600), (lt, t) => { let x = bgOffice() + smith(t, { armR: 70, expr: 'smile' }) + desk();
    x += `<rect x="270" y="440" width="250" height="250" rx="12" fill="#1d4f91" stroke="#fff" stroke-width="5" opacity="${fade(t, s, .3)}"/>` + yplan(395, 565, 1.0 * pop(t, f), t) + pill(110, 440, 'ADRIAN SMITH', PILL.purple, pop(t, s));
    x += flower(395, 820, pop(t, fl) * 1.1) + pill(395, 920, 'FLOR DEL DESIERTO', PILL.green, pop(t, fl));
    if (t >= so) x += R(3).map(i => `<path d="M${395 + Math.cos(i * 2.1) * 90},${565 + Math.sin(i * 2.1) * 90} A90,90 0 0 1 ${395 + Math.cos(i * 2.1 + 1.6) * 90},${565 + Math.sin(i * 2.1 + 1.6) * 90}" stroke="#ffd166" stroke-width="6" fill="none" stroke-dasharray="14 8" stroke-dashoffset="${-t * 40}"/>`).join('') + pill(288, 990, 'SE SOSTIENE A SÍ MISMO', PILL.red, pop(t, so));
    return x; });
  fx(s, 'pop'); fx(f, 'pop'); fx(fl, 'shimmer'); fx(so, 'pop'); }

// 3. El viento
{ const r = at(3, 'resistir'), v = at(3, 'viento', 2), vi = at(3, 'violento'), ar = at(3, 'arbol');
  sc(lt => drift(lt, 1, 1.04, 600, 590), (lt, t) => { const k = fade(t, vi, .8) * 5 + fade(t, v, .5) * 1.5; let x = bgDesert(t, 'dusk');
    x += tree(110, 960, 220, sway(t, 3 + 9 * fade(t, ar - 1, 1))) + G(330, 960, 1, burj(0, 0, 640, 1, { dark: 0 }).replace(/<defs>.*?<\/defs>/, ''), sway(t, k)) + `<defs><linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="#d8eeff"/><stop offset=".45" stop-color="#7fb6e8"/><stop offset="1" stop-color="#3a78bd"/></linearGradient></defs>`;
    R(7).forEach(i => { x += wind(-60, 330 + i * 80, 700, t + i * .3, fade(t, v, .4)); });
    x += pill(288, 1000, 'RESISTIR EL VIENTO', PILL.purple, pop(t, r)) + pill(288, 440, '¡VIENTO VIOLENTO!', PILL.red, pop(t, vi));
    return x; });
  fx(r, 'pop'); fx(v, 'whoosh'); fx(vi, 'zap'); }

// 4. Espiral que confunde al viento
{ const e = at(4, 'espiral'), es = at(4, 'escalones'), ni = at(4, 'nunca'), re = at(4, 'remolinos'), vi = at(4, 'vibrar');
  sc(lt => drift(lt, 1, 1.04, 600, 600), (lt, t) => { let x = bgDesert(t, 'dusk');
    const rect = (X) => `<rect x="${X - 45}" y="-580" width="90" height="580" fill="url(#gl)" stroke="#2c5f99" stroke-width="2"/>`;
    x += `<defs><linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="#d8eeff"/><stop offset=".45" stop-color="#7fb6e8"/><stop offset="1" stop-color="#3a78bd"/></linearGradient></defs>`;
    x += G(130, 960, 1, rect(0), sway(t, t >= re ? 2.5 : 0)) + burj(410, 960, 600, 1);
    R(7).forEach(i => { x += wind(-60, 360 + i * 80, 340, t + i * .3, .6); x += wind(280, 360 + i * 80, 300, t + i * .4, .6); });
    x += [0, 1, 2].map(i => vortex(230, 480 + i * 160, 38, t + i * .3, '#ff5a5a', fade(t, re, .3))).join('');
    x += [0, 1, 2, 3, 4].map(i => vortex(500 - (i % 2) * 40, 470 + i * 90, 12 + i % 3 * 3, t + i, '#7ae582', fade(t, ni, .3) * .8)).join('');
    x += pill(130, 1000, 'SIN ESCALONES', PILL.red, pop(t, re)) + pill(410, 1000, 'EN ESPIRAL', PILL.green, pop(t, e)) + pill(288, 440, 'EL VIENTO SE CONFUNDE', PILL.purple, pop(t, ni));
    return x; });
  fx(e, 'pop'); fx(es, 'pop'); fx(ni, 'shimmer'); fx(re, 'error'); fx(vi, 'pop'); }

// 5. Túnel de viento
{ const tu = at(5, 'tuneles'), ma = at(5, 'maquetas'), me = at(5, 'meses'), aj = at(5, 'ajustaron');
  sc(lt => drift(lt, 1, 1.04, 650, 650), (lt, t) => { let x = `<rect x="-200" y="-200" width="976" height="1400" fill="#26324a"/><rect x="40" y="520" width="496" height="360" rx="26" fill="#cfd8e3" stroke="#8a95a5" stroke-width="6"/><rect x="62" y="544" width="452" height="312" rx="16" fill="#eaf1f8"/>`;
    x += G(120, 700, 1, `<g transform="rotate(${t * 600})">${R(4).map(i => `<ellipse cx="0" cy="-36" rx="14" ry="38" fill="#8a95a5" transform="rotate(${i * 90})"/>`).join('')}</g><circle r="10" fill="#555"/>`);
    R(5).forEach(i => { x += wind(160, 580 + i * 56, 330, t + i * .25, fade(t, tu, .4), '#7fb6e8'); });
    const m = t >= aj; x += m ? burj(380, 856, 220, 1) : `<rect x="345" y="650" width="70" height="206" fill="#c4b8a0" stroke="#8a7f66" stroke-width="3"/>`;
    x += pill(288, 480, 'TÚNEL DE VIENTO', PILL.blue, pop(t, tu)) + pill(380, 920, 'MAQUETA', PILL.gold, pop(t, ma)) + calendar(110, 960, pop(t, me) * .6, 'MESES', '3+') + pill(330, 990, 'AJUSTAR LA FORMA', PILL.green, pop(t, aj));
    return x; });
  fx(tu, 'pop'); fx(ma, 'pop'); fx(me, 'pop'); fx(aj, 'shimmer'); }

// 6. Cimientos
{ const pe = at(6, 'pesa'), no = at(6, 'noventa'), ci = at(6, 'ciento'), cu = at(6, 'cuarenta');
  sc(lt => drift(lt, 1, 1.03, 640, 640), (lt, t) => { let x = bgDesert(t) + `<rect x="-200" y="730" width="976" height="140" fill="#d9a352"/><rect x="-200" y="870" width="976" height="500" fill="#8a6a4a"/>`;
    x += burj(288, 730, 440, pop(t, P[6] + .2) * .45);
    const n = cnt_(t, ci, no + .8, 0, 192), cnt = Math.ceil(n / 192 * 26);
    R(cnt).forEach(i => { x += `<rect x="${112 + i * 14}" y="730" width="9" height="${250 + (i % 3) * 8}" rx="3" fill="#bfc7d1" stroke="#5a6572" stroke-width="2"/>`; });
    x += `<g opacity="${fade(t, pe, .3)}">${R(4).map(i => `<path d="M${200 + i * 60},560 v60 m-10,-12 l10,12 l10,-12" stroke="#e63946" stroke-width="6" fill="none"/>`).join('')}</g>`;
    x += dimension(512, 740, 990, fade(t, cu, .3)) + pill(470, 880, '43 m', PILL.purple, pop(t, cu)) + pill(288, 440, '192 PILOTES' , PILL.gold, pop(t, ci)).replace('192 PILOTES', `${n} PILOTES`) + pill(288, 1010, 'TODO ESE PESO', PILL.red, pop(t, pe));
    return x; });
  fx(pe, 'thud'); fx(ci, 'pop'); R(8).forEach(i => fx(ci + i * .25, 'tick')); fx(cu, 'pop'); }

// 7. Concreto récord
{ const tr = at(7, 'trescientos'), su = at(7, 'subirlo'), se = at(7, 'seiscientos'), re = at(7, 'record');
  sc(lt => drift(lt, 1, 1.03, 600, 600), (lt, t) => { let x = bgDesert(t) + burj(240, 940, 640, .78) + truck(440, 960, 1.0, 1, t);
    const top = 940 - 640 * .78; x += `<line x1="352" y1="940" x2="352" y2="${top}" stroke="#555" stroke-width="12"/><line x1="352" y1="940" x2="352" y2="${top}" stroke="#bbb" stroke-width="5" stroke-dasharray="6 18" stroke-dashoffset="${-t * 120}" opacity="${fade(t, su, .3)}"/>`;
    x += dimension(80, top, 940, fade(t, se, .3)) + pill(110, 520, '+600 m', PILL.purple, pop(t, se)) + pill(288, 440, '330 000 m³ DE CONCRETO', PILL.gold, pop(t, tr)) + pill(288, 1010, 'RÉCORD MUNDIAL', PILL.red, pop(t, re)) + (t >= re ? sparkles(240, top, t - re, 1.4) : '');
    return x; });
  fx(tr, 'pop'); fx(su, 'whoosh'); fx(se, 'pop'); fx(re, 'shimmer'); }

// 8. Calor, noche y hielo
{ const ca = at(8, 'calor'), no = at(8, 'noche'), hi = at(8, 'hielo');
  sc(lt => drift(lt, 1, 1.03, 600, 600), (lt, t) => { const n = fade(t, no, 1); let x = bgDesert(t) + burj(130, 960, 520, .6) + `<rect x="-200" y="-200" width="976" height="1400" fill="#0b1030" opacity="${n * .8}"/>`;
    x += n > 0 ? `<circle cx="470" cy="330" r="40" fill="#fff6c9" opacity="${n}"/>` : G(470, 330, 1 + .08 * Math.sin(t * 6), `<circle r="60" fill="#ffd166" opacity=".4"/><circle r="40" fill="#ffb02e"/>`);
    x += thermo(500, 640, pop(t, ca) * .8 * (1 - n), .9) + truck(350, 960, 1.15, 1, t);
    R(5).forEach(i => { const k = ((t - hi) * 1.2 + i * .2) % 1; if (t >= hi) x += `<rect x="${330 + (i % 3) * 14 - k * 10}" y="${600 + k * 180}" width="18" height="18" rx="4" fill="#e8f6ff" stroke="#7fd0ff" stroke-width="2" transform="rotate(${k * 90} ${340} ${700})"/>`; });
    x += pill(288, 440, 'CALOR DEL DESIERTO', PILL.red, pop(t, ca) * (1 - n)) + pill(288, 440, 'CONCRETO DE NOCHE', PILL.purple, pop(t, no)) + pill(288, 1010, 'HIELO EN LA MEZCLA', PILL.blue, pop(t, hi));
    return x; });
  fx(ca, 'pop'); fx(no, 'shimmer'); fx(hi, 'pop'); R(5).forEach(i => fx(hi + i * .4, 'tick')); }

// 9. Doce mil obreros, un piso cada tres días
{ const d = at(9, 'doce'), tr = at(9, 'tres'), di = at(9, 'dias');
  sc(lt => drift(lt, 1, 1.03, 600, 600), (lt, t) => { const p = lerp(.15, .62, E.lin(clamp(lt / 9))); const fl = Math.max(1, Math.round(p * 163 / .7)); let x = bgDesert(t) + crane(110, 960, 380, lt) + crane(480, 960, 340, lt + 2, -1) + burj(290, 940, 640, p);
    R(8).forEach(i => { x += person2(60 + i * 62, 985 + (i % 2) * 14, .55, t, i, ['#e76f51', '#2a9d8f', '#e9c46a', '#8338ec'][i % 4]); });
    x += pill(288, 440, '12 000 OBREROS', PILL.gold, pop(t, d)) + pill(130, 300 + 160, `PISO ${Math.min(fl, 163)}`, PILL.blue, pop(t, P[9] + .3)).replace('translate(130', 'translate(100') + calendar(480, 560, pop(t, di) * .8, 'CADA', '3') + pill(480, 640, 'DÍAS', PILL.purple, pop(t, di));
    x += pill(288, 1040, 'UN PISO CADA 3 DÍAS', PILL.green, pop(t, tr));
    return x; });
  fx(d, 'pop'); fx(tr, 'pop'); R(14).forEach(i => fx(P[9] + 1 + i * .6, 'tick')); }

// 10. La aguja
{ const a = at(10, 'aguja'), dos = at(10, 'doscientos'), de = at(10, 'dentro'), g = at(10, 'gatos'), l = at(10, 'lugar');
  sc(lt => ({ s: 1, cx: 288, cy: 600 }), (lt, t) => { const k = E.inOut(clamp((t - de) / Math.max(1, l - de))); const spTop = lerp(900, 300, k); let x = bgDesert(t) + `<defs><linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="#d8eeff"/><stop offset=".45" stop-color="#7fb6e8"/><stop offset="1" stop-color="#3a78bd"/></linearGradient></defs><rect x="228" y="700" width="120" height="400" fill="url(#gl)" stroke="#2c5f99" stroke-width="3"/><rect x="200" y="880" width="176" height="300" fill="url(#gl)" stroke="#2c5f99" stroke-width="3"/>`;
    x += `<rect x="278" y="${spTop}" width="20" height="${960 - spTop}" fill="#d9dbe3" stroke="#8a8d99" stroke-width="3"/><polygon points="278,${spTop} 298,${spTop} 288,${spTop - 60}" fill="#d9dbe3" stroke="#8a8d99" stroke-width="3"/>`;
    x += `<g opacity="${fade(t, g, .3)}">${[-1, 1].map(s_ => `<rect x="${288 + s_ * 36 - 8}" y="900" width="16" height="50" fill="#555"/><path d="M${288 + s_ * 36},880 v-34 m-10,12 l10,-12 l10,12" stroke="#ffd166" stroke-width="6" fill="none" opacity="${.5 + .5 * Math.sin(t * 8)}"/>`).join('')}</g>`;
    x += pill(288, 1010, 'AGUJA DE ACERO', PILL.purple, pop(t, a)) + pill(450, 560, '+200 m', PILL.gold, pop(t, dos)) + pill(130, 800, 'ARMADA POR DENTRO', PILL.blue, pop(t, de)) + pill(130, 860, 'GATOS HIDRÁULICOS', PILL.red, pop(t, g));
    return x; });
  fx(a, 'pop'); fx(dos, 'pop'); fx(de, 'whoosh'); fx(g, 'zap'); fx(l, 'thud'); }

// 11. Ascensores
{ const c = at(11, 'cincuenta'), d = at(11, 'diez'), m = at(11, 'mirador'), mi = at(11, 'minuto');
  sc(lt => drift(lt, 1, 1.03, 620, 620), (lt, t) => { const k = E.inOut(clamp((t - d) / Math.max(1, mi - d - .3))); const cy = lerp(900, 470, k); const n = Math.round(lerp(1, 124, k));
    let x = `<rect x="-200" y="-200" width="976" height="1400" fill="#1a2440"/><rect x="228" y="400" width="120" height="600" rx="8" fill="#0d1428" stroke="#7fb6e8" stroke-width="4"/>` + R(13).map(i => `<line x1="228" y1="${440 + i * 44}" x2="348" y2="${340 + i * 48}" stroke="#2c5f99" stroke-width="2"/>`).join('');
    x += `<rect x="200" y="390" width="176" height="16" rx="6" fill="#ffd166"/><rect x="252" y="${cy}" width="72" height="90" rx="8" fill="#e9ecef" stroke="#8a95a5" stroke-width="4"/><rect x="262" y="${cy + 12}" width="52" height="50" fill="#7fb6e8"/>`;
    if (t >= d) x += R(4).map(i => `<line x1="${236 + i * 26}" y1="${cy + 100 + i * 8}" x2="${236 + i * 26}" y2="${cy + 140 + i * 14}" stroke="#fff" stroke-width="3" opacity=".6"/>`).join('');
    x += pill(130, 500, '57 ASCENSORES', PILL.blue, pop(t, c)) + pill(130, 600, '10 m/s', PILL.red, pop(t, d)) + pill(450, 560, `PISO ${n}`, PILL.gold, pop(t, d)).replace(`${450},560`, `450,${cy + 40}`) + pill(450, 440, 'MIRADOR · PISO 124', PILL.green, pop(t, m)) + pill(288, 1040, 'MENOS DE UN MINUTO', PILL.purple, pop(t, mi));
    return x; });
  fx(c, 'pop'); fx(d, 'whoosh'); fx(m, 'pop'); fx(mi, 'shimmer'); }

// 12. Dos atardeceres
{ const ab = at(12, 'abajo'), so = at(12, 'sol'), su = at(12, 'subes'), se = at(12, 'segunda');
  sc(lt => drift(lt, 1, 1.03, 600, 600), (lt, t) => { const down = clamp((t - so) / 3), up = clamp((t - se) / 1.4);
    const sy = lerp(560, 1010, E.inOut(down)) - 110 * E.out(up); let x = bgDesert(t, 'dusk');
    x += `<circle cx="150" cy="${sy}" r="56" fill="#ffd166"/><circle cx="150" cy="${sy}" r="90" fill="#ffd166" opacity=".25"/>`;
    x += `<path d="M-200,900 Q0,830 150,880 T420,860 T780,890 L780,1300 L-200,1300Z" fill="#c98f3f"/><rect x="-200" y="958" width="976" height="400" fill="#a8742f"/>`;
    x += burj(420, 960, 600, 1, { dark: 1 });
    const py = lerp(960, 420, E.inOut(clamp((t - su) / 2.4))), px = lerp(150, 400, E.inOut(clamp((t - su) / .8)));
    x += person2(px, py + 20, .4, 0, 0, '#e76f51');
    x += pill(150, 1010, 'DESDE ABAJO', PILL.blue, pop(t, ab)) + pill(288, 440, 'DESDE ARRIBA', PILL.purple, pop(t, su + 1.6)) + pill(288, 500, '2 ATARDECERES', PILL.gold, pop(t, se));
    return x; });
  fx(ab, 'pop'); fx(su, 'whoosh'); fx(se, 'shimmer'); }

// 13. Inauguración y el futuro
{ const e = at(13, 'enero'), mi = at(13, 'millones'), bu = at(13, 'bautizo'), pr = at(13, 'presidente'), sa = at(13, 'saudita'), ki = at(13, 'kilometro'), ci = at(13, 'cielo');
  sc(lt => drift(lt, 1, 1.04, 600, 580), (lt, t) => { let x = bgDesert(t, 'night') + burj(190, 960, 620, 1);
    x += burj(470, 960, 780, 1, { ghost: Math.max(.001, fade(t, sa, .5) * .9) });
    x += calendar(110, 500, pop(t, e) * .75, 'ENE', '4') + pill(110, 570, '2010', PILL.red, pop(t, e));
    if (t >= e && t < e + 5) x += sparkles(190, 420, t - e, 2) + sparkles(120, 560, t - e - .3, 1.4);
    x += pill(190, 1005, 'BURJ KHALIFA', PILL.blue, pop(t, bu)) + pill(190, 690, '$1 500 MILLONES', PILL.gold, pop(t, mi)) + pill(190, 750, 'EN HONOR AL PRESIDENTE', PILL.purple, pop(t, pr)) + pill(470, 1005, 'ARABIA SAUDITA', PILL.green, pop(t, sa)) + pill(470, 500, '1 000 m', PILL.red, pop(t, ki)) + pill(288, 440, 'LA CARRERA POR EL CIELO', PILL.gold, pop(t, ci));
    return x; });
  fx(e, 'shimmer'); fx(mi, 'coin'); fx(bu, 'pop'); fx(pr, 'pop'); fx(sa, 'pop'); fx(ki, 'pop'); fx(ci, 'shimmer'); }

finish([[0, 'burj'], [0, 'ochocientos'], [1, 'desierto'], [2, 'flor'], [2, 'sostenga'], [3, 'viento', 2], [3, 'violento'], [4, 'espiral'], [4, 'remolinos'], [5, 'tuneles'], [5, 'ajustaron'], [6, 'pilotes'], [6, 'cuarenta'], [7, 'trescientos'], [7, 'record'], [8, 'noche'], [8, 'hielo'], [9, 'doce'], [9, 'tres'], [10, 'aguja'], [10, 'gatos'], [11, 'diez'], [11, 'minuto'], [12, 'segunda'], [13, 'enero'], [13, 'kilometro']]);
