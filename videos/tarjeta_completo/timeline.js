// Video completo: ¿Qué pasa cuando pagas acercando la tarjeta?
// Requiere WORDS y PARAS (words.js). Todos los eventos se anclan a palabras de la narración.

const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]/g, '');
function at(p, word, occ = 1) {
  let n = 0;
  for (const w of WORDS) if (w.para === p && norm(w.text) === norm(word) && ++n === occ) return w.start;
  throw new Error(`no encuentro "${word}" (${occ}) en la sección ${p}`);
}
function wi(p, word, occ = 1) {
  let n = 0;
  for (let i = 0; i < WORDS.length; i++) if (WORDS[i].para === p && norm(WORDS[i].text) === norm(word) && ++n === occ) return i;
  throw new Error(`no encuentro "${word}" en la sección ${p}`);
}
const P = PARAS;
const END = WORDS[WORDS.length - 1].end + 0.9;
const CODE = 'A7F3 91C2 5D08';

// personajes recurrentes
const cliente = (t, o) => person(Object.assign({ x: 150, y: 930, s: 1.05, t, seed: 0, hairStyle: 'short', hair: '#2a1b14', shirt: '#e76f51', pants: '#264653', look: 1 }, o));
const cajera = (t, o) => person(Object.assign({ x: 490, y: 905, t, seed: 2, hairStyle: 'bun', hair: '#4a2c1d', skin: '#c98e63', shirt: '#2a9d8f', apron: '#e8f4f1', look: -1 }, o));
const ladron = (t, o) => person(Object.assign({ x: 150, y: 930, s: 1.05, t, seed: 4, hairStyle: 'beanie', hair: '#2d2d3a', skin: '#e0ac85', shirt: '#3d405b', pants: '#22223b', look: 1 }, o));
const banquero = (t, o) => person(Object.assign({ x: 200, y: 905, t, seed: 6, hairStyle: 'short', hair: '#6b6b6b', skin: '#f1c7a1', shirt: '#34495e', tie: '#c8243a', glasses: true, look: 1 }, o));
const heldCard = (dy = 0) => card(24, -40 + dy, 84, { rot: -12, id: 'hc' });
const NODES = [[140, 380], [436, 520], [140, 660], [436, 800]];
const drift = (lt, s0 = 1, s1 = 1.05, cy0 = 512, cy1 = 512) => ({ s: tw(lt, 0, 9, s0, s1, E.inOut), cx: 288, cy: tw(lt, 0, 9, cy0, cy1, E.inOut) });

function storeBase(t, o = {}) {
  let s = bgStore(o.sign !== false);
  s += cajera(t, { expr: o.cajeraExpr || 'neutral' });
  s += counter();
  s += terminal(336, 588, .8, o.term || 'idle', o.stars || 0);
  return s;
}
function mapNodes(t, show, labels) {
  let s = '';
  for (let i = 0; i < 3; i++) if (show[i + 1] > 0 && show[i] > 0)
    s += `<line x1="${NODES[i][0]}" y1="${NODES[i][1]}" x2="${NODES[i + 1][0]}" y2="${NODES[i + 1][1]}" stroke="#5bc0be" stroke-width="5" stroke-dasharray="10 12" stroke-dashoffset="${-t * 30}" opacity="${Math.min(show[i], show[i + 1]) * .8}"/>`;
  s += storeIcon(NODES[0][0], NODES[0][1], show[0] * .85);
  s += bankIcon(NODES[1][0], NODES[1][1], show[1] * .85, '#2453b8');
  s += globeIcon(NODES[2][0], NODES[2][1], show[2] * .85, t);
  s += bankIcon(NODES[3][0], NODES[3][1], show[3] * .85, '#1f7a47');
  const cols = [PILL.red, PILL.blue, PILL.purple, PILL.green];
  labels.forEach((l, i) => { if (l) s += pill(NODES[i][0], NODES[i][1] + 84, l, cols[i], show[i]); });
  return s;
}
function badge(x, y, s) { return s > 0 ? `<g transform="translate(${x},${y}) scale(${s})"><circle r="22" fill="#1f9d55" stroke="#fff" stroke-width="4"/><path d="M-9,0 L-2,8 L10,-7" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>` : ''; }

const SC = [];

// 0. En la tienda: acercas la tarjeta, beep, el dinero viaja. ¿Qué pasa en esos segundos?
{
  const tb = at(0, 'beep'), td = at(0, 'dinero'), tq = at(0, 'que'), te = at(0, 'esos');
  SC.push({
    cam: lt => lt < tq ? { s: tw(lt, 0, tq, 1.0, 1.06, E.inOut), cx: 288, cy: tw(lt, 0, tq, 560, 580, E.inOut) }
      : { s: tw(lt, tq, .7, 1.06, 1.75, E.inOut), cx: tw(lt, tq, .7, 288, 330, E.inOut), cy: tw(lt, tq, .7, 580, 600, E.inOut) },
    draw: (lt, t) => {
      const ok = t >= tb, tap = t > tb - .2 && t < tb + .4 ? Math.sin((t - tb + .2) / .6 * Math.PI) * 6 : 0;
      let s = storeBase(t, { term: ok ? 'ok' : 'idle', cajeraExpr: ok ? 'smile' : 'neutral' });
      if (t >= tb && t < tb + 1.5) s += waves(336, 586, t - tb, 1, '#3ddc84');
      s += cliente(t, { expr: t < tb ? 'neutral' : t < tq ? 'happy' : 'surprised', armR: tw(t, .2, .9, 10, 125, E.inOut), hold: heldCard(tap) });
      s += bubble(392, 452, '¡BEEP!', pop(t, tb + .02) * (1 - fade(t, td + 1.2, .2)), 'bl');
      R(4).forEach(k => {
        const p = clamp((t - td - k * .22) / .95);
        if (p > 0 && p < 1) { const x = lerp(336, 660, E.inOut(p)), y = lerp(600, 380, p) - Math.sin(Math.PI * p) * 120; s += k % 2 ? bill(x, y, 1, p * 220) : coin(x, y, 1, p * 360); }
      });
      s += stopwatch(428, 650, pop(t, te) * .9, t - te);
      return s;
    }
  });
}

// 1. Fondo rojo: el chip, tamaño de una uña, memoria segura, clave secreta
{
  const tc = at(1, 'chip'), tt = at(1, 'tamano'), tm = at(1, 'memoria'), ts = at(1, 'secreto'), tn = at(1, 'nunca');
  SC.push({
    cam: (lt, t) => t < tc ? { s: 1, cx: 288, cy: 600 } : { s: tw(t, tc, .55, 1, 2.1, E.inOut), cx: tw(t, tc, .55, 288, 190, E.inOut), cy: 600 },
    draw: (lt, t, c) => {
      const cy = tw(lt, 0, .45, 1250, 600, E.out) + Math.sin(lt * 1.6) * 3;
      let s = bgRed() + card(288, cy, 440, { id: 'bc', chipGlow: t >= ts ? .55 + .45 * Math.sin(t * 6) : 0 });
      const [chx, chy] = chipCenter(288, cy, 440);
      const p = (t - tn) / .86;
      if (p > .35 && p < .7) s += `<rect x="${chx - 37}" y="${chy - 30}" width="74" height="60" rx="8" fill="none" stroke="#e63946" stroke-width="4"/>`;
      let kx = chx;
      if (p > 0 && p < 1) kx += p < .4 ? lerp(0, 20, p / .4) : lerp(20, 0, E.back(clamp((p - .4) / .6))) + Math.sin(p * 40) * 2 * (1 - p);
      s += keyIcon(kx, chy, pop(t, ts) * .62);
      s += padlock(100, 538, pop(t, tm) * .95);
      s += finger(239, tw(t, tt, .5, 1150, 556, E.out), 1.35);
      s += pill(chx, chy + 58, 'CHIP EMV', PILL.purple, pop(t, tc + .05) * (1 - fade(t, ts - .05, .15)) / c.s);
      s += pill(chx, chy + 58, 'CLAVE SECRETA', PILL.red, pop(t, ts + .05) / c.s);
      return s;
    }
  });
}

// 2. Habitación de noche: sin batería, antena, energía del datáfono, 4 cm
function roomBase(t, cy, o = {}) {
  let s = bgRoom() + table(288, 900, 300);
  s += terminal(288, 772, 1.0, o.term || 'idle');
  if (o.waves) s += waves(288, 770, t, 1.05, '#ffe066');
  s += card(288, cy, 300, Object.assign({ id: 'rc' }, o.card || {}));
  return s;
}
{
  const tno = at(2, 'no'), tb = at(2, 'bateria'), tsu = at(2, 'su'), ta = at(2, 'antena'), te = at(2, 'energia'), teso = at(2, 'eso'), tu = at(2, 'unos'), tc = at(2, 'cuatro');
  SC.push({
    cam: lt => ({ s: tw(lt, 0, 8, 1.0, 1.08, E.inOut), cx: 288, cy: tw(lt, 0, 8, 560, 600, E.inOut) }),
    draw: (lt, t) => {
      const cy = tw(t, teso, .8, 420, 537, E.inOut) + (t < teso ? Math.sin(lt * 1.6) * 3 : 0);
      const en = fade(t, te, .4);
      let s = roomBase(t, cy, { term: en > 0 ? 'wait' : 'idle', waves: t >= te - .4, card: { xray: fade(t, ta - .2, .4), coil: tw(t, ta, .8, 0, 1, E.inOut), energy: en, phase: (t - te) * .5, chipGlow: en * (.6 + .4 * Math.sin(t * 7)) } });
      s += battery(288, 615, pop(t, tno) * .85 * (1 - fade(t, tsu, .2)), clamp((t - tb) / .35));
      s += pill(288, cy + 120, 'ANTENA', PILL.purple, pop(t, ta) * (1 - fade(t, teso, .15)));
      const da = fade(t, tu, .3);
      if (da > 0) {
        s += `<line x1="336" y1="772" x2="440" y2="772" stroke="#fff" stroke-width="3" stroke-dasharray="6 6" opacity="${da}"/>`;
        s += dimension(458, cy + 94.6, 772, da);
        s += pill(458, (cy + 94.6 + 772) / 2, '4 cm', PILL.purple, pop(t, tc));
      }
      return s;
    }
  });
}

// 3. El datáfono pregunta qué tarjeta es; la tarjeta responde su marca
{
  const td = at(3, 'despierta'), tp = at(3, 'pregunta'), tv = at(3, 'visa'), tm = at(3, 'mastercard');
  SC.push({
    cam: lt => ({ s: tw(lt, 0, 8, 1.06, 1.12, E.inOut), cx: 288, cy: 600 }),
    draw: (lt, t) => {
      const cy = 537 + Math.sin(lt * 1.6) * 3;
      const glow = t >= td ? .6 + .4 * Math.sin(t * 6) : 0;
      let s = roomBase(t, cy, { term: t >= tp ? 'ask' : 'wait', waves: true, card: { chipGlow: glow } });
      if (t >= td) { const [x, y] = chipCenter(288, cy, 300); s += sparkles(x, y, t - td, .9); }
      s += bubble(175, 700, '¿QUÉ TARJETA ERES?', pop(t, tp), 'br');
      s += bubble(330, 400, t < tm ? 'SOY VISA' : 'SOY MASTERCARD', t < tm ? pop(t, tv) : pop(t, tm, .25), 'bl');
      return s;
    }
  });
}

// 4. Certificado firmado por el banco; el datáfono comprueba que no es copia
{
  const tf = at(4, 'firmado'), tb = at(4, 'banco'), ta = at(4, 'asi'), tc = at(4, 'copia'), tl = at(4, 'llamar'), tn = at(4, 'nadie');
  SC.push({
    cam: lt => drift(lt, 1.0, 1.04, 600, 600),
    draw: (lt, t) => {
      let s = bgRed();
      s += certDoc(288, tw(lt, 0, .45, 1300, 560, E.out), 1, tw(t, tf, .7, 0, 1));
      s += t >= tb ? stamp(395, 640, lerp(1.8, 1, E.out(clamp((t - tb) / .18))), 'FIRMADO') : '';
      s += terminal(150, tw(t, ta, .45, 1150, 790, E.out), .9, t >= tc ? 'ok' : 'idle');
      s += pill(150, 755, 'AUTÉNTICA', PILL.green, pop(t, tc));
      s += handsetStrike(440, 840, pop(t, tl) * .9, clamp((t - tn) / .3));
      return s;
    }
  });
}

// 5. El chip crea un código único; un ladrón lo copia y no le sirve
{
  const tcl = at(5, 'clave'), tco = at(5, 'codigo'), tpa = at(5, 'pago'), tun = at(5, 'unico'), tsi = at(5, 'si'), tcp = at(5, 'copia'), tsv = at(5, 'sirve'), tna = at(5, 'nada'), tus = at(5, 'uso');
  SC.push({
    cam: lt => drift(lt, 1.0, 1.05, 540, 560),
    draw: (lt, t) => {
      let s = bgStreet();
      const m = E.inOut(clamp((t - tsi) / .6));
      const chx = lerp(288, 140, m), chy = lerp(430, 400, m), chs = lerp(.9, .55, m);
      s += chipBig(chx, chy, chs * pop(t, P[5]), t >= tcl ? .6 + .4 * Math.sin(t * 6) : 0);
      s += keyIcon(chx, chy, pop(t, tcl) * 1.3 * chs / .9);
      const k = clamp((t - tco) / Math.max(.3, tpa + .3 - tco));
      s += codeBox(lerp(288, 300, m), lerp(600, 420, m), pop(t, tco) * lerp(1, .75, m), rollCode(CODE, k));
      s += pill(288, 662, 'CÓDIGO ÚNICO', PILL.purple, pop(t, tun) * (1 - fade(t, tsi, .15)));
      if (t >= tsi) {
        s += table(440, 860, 170) + terminal(440, 732, .95, t >= tna ? 'bad' : 'idle');
        s += ladron(t, { x: tw(t, tsi, .6, -140, 150, E.out), expr: t >= tna ? 'worried' : 'neutral', armR: t >= tsv ? tw(t, tsv, .4, 60, 112, E.inOut) : tw(t, tcp, .4, 8, 60, E.inOut), hold: paperNote(24, -14, .6 * pop(t, tcp), CODE) });
        s += t >= tus ? stamp(300, 420, lerp(1.8, 1, E.out(clamp((t - tus) / .18))), 'USADO') : '';
        s += pill(440, 700, 'YA SE USÓ', PILL.red, pop(t, tus + .05));
      }
      return s;
    }
  });
}

// 6. La banda magnética: sus datos nunca cambian
{
  const tcl = at(6, 'clona'), tcp = at(6, 'copiar'), tba = at(6, 'banda'), tda = at(6, 'datos'), tnu = at(6, 'nunca'), tca = at(6, 'cambian');
  SC.push({
    cam: lt => drift(lt, 1.0, 1.04, 580, 580),
    draw: (lt, t) => {
      const m = E.inOut(clamp((t - tda) / .5));
      const cy = lerp(tw(lt, 0, .45, 1300, 520, E.out), 450, m) + Math.sin(lt * 1.6) * 3, w = lerp(400, 320, m);
      let s = bgRed();
      s += cardFlip(288, cy, w, E.inOut(clamp((t - tcp) / .5)), { id: 'fc', stripeGlow: t >= tba ? .6 + .4 * Math.sin(t * 6) : 0 });
      s += pill(288, 680, 'DIFÍCIL DE CLONAR', PILL.green, pop(t, tcl) * (1 - fade(t, tcp, .15)));
      s += pill(288, 680, 'BANDA MAGNÉTICA', PILL.purple, pop(t, tba) * (1 - fade(t, tda, .15)));
      s += dataRow(288, 620, 'Pago 1', '4821 · 08/29 · 123', fade(t, tda + .2, .25));
      s += dataRow(288, 680, 'Pago 2', '4821 · 08/29 · 123', fade(t, tnu, .25));
      s += pill(288, 750, 'SIEMPRE IGUALES', PILL.red, pop(t, tca));
      return s;
    }
  });
}

// 7. PIN: compra pequeña sin PIN, compra grande con PIN; si pierdes la tarjeta, compra bloqueada
{
  const tpe = at(7, 'pequena'), tpin = at(7, 'pin'), tpero = at(7, 'pero'), tmo = at(7, 'monto'), tpide = at(7, 'pide', 2), tcf = at(7, 'confirmar'),
    tas = at(7, 'asi'), tna = at(7, 'nadie'), tgr = at(7, 'grandes');
  SC.push({
    cam: lt => drift(lt, 1.02, 1.08, 560, 580),
    draw: (lt, t) => {
      const stars = t >= tas ? 0 : Math.floor(4 * clamp((t - tcf) / .9));
      const term = t >= tgr ? 'bad' : t >= tas ? (t >= tna ? 'pin' : 'idle') : t >= tpide ? 'pin' : (t >= tpin && t < tpero) ? 'ok' : 'idle';
      let s = storeBase(t, { term, stars, cajeraExpr: t >= tgr ? 'worried' : 'neutral' });
      if (t < tas) {
        const typing = t >= tcf && t < tcf + 1.0;
        s += cliente(t, { expr: t >= tpin && t < tpero ? 'happy' : 'neutral', armR: typing ? 108 + Math.sin(t * 22) * 5 : 125, hold: typing ? '' : heldCard() });
      } else {
        if (t < tna) s += card(232, 922, 70, { rot: 8, id: 'fl' }) + sparkles(232, 916, t, .6, '#fff');
        s += ladron(t, { x: tw(t, tas, .8, -140, 150, E.out), expr: t >= tgr ? 'worried' : 'smile', armR: t >= tna ? 125 : 10, hold: t >= tna ? heldCard() : '' });
      }
      s += t < tmo ? priceTag(392, 455, pop(t, tpe), '$8', '#1f7a47') : priceTag(392, 455, pop(t, tmo, .25), '$450', '#c8243a');
      s += pill(380, 790, 'SIN PIN', PILL.green, pop(t, tpin) * (1 - fade(t, tpero, .15)));
      s += pill(380, 790, 'PIN', PILL.purple, pop(t, tpide) * (1 - fade(t, tas, .1)));
      s += pill(380, 790, 'COMPRA BLOQUEADA', PILL.red, pop(t, tgr));
      return s;
    }
  });
}

// 8. El viaje: tienda -> banco del comercio -> red -> tu banco
{
  const tsa = at(8, 'sale'), tvi = at(8, 'viaja'), tb1 = at(8, 'banco'), tco = at(8, 'comercio'), tlu = at(8, 'luego'), tre = at(8, 'red'), tah = at(8, 'ahi'), tb2 = at(8, 'banco', 2);
  SC.push({
    cam: lt => drift(lt, 1.0, 1.04, 590, 600),
    draw: (lt, t) => {
      const show = [pop(t, P[8] + .1), pop(t, tb1), pop(t, tre), pop(t, tb2)];
      let s = bgMap(t) + mapNodes(t, show, ['TIENDA', 'BANCO DEL COMERCIO', 'RED VISA / MASTERCARD', 'TU BANCO']);
      const legs = [[tvi, tco + .2], [tlu, tre + .3], [tah, tb2 + .25]];
      let pos = NODES[0];
      legs.forEach(([a, b], i) => { if (t >= a) pos = polyPos([NODES[i], NODES[i + 1]], E.inOut(clamp((t - a) / (b - a)))); });
      s += envelope(pos[0], pos[1], pop(t, tsa) * 1.1);
      return s;
    }
  });
}

// 9. Tu banco revisa: saldo, límite, fraude
{
  const tsa = at(9, 'saldo'), tli = at(9, 'limite'), tfr = at(9, 'fraude'), tej = at(9, 'ejemplo'), tcm = at(9, 'compra'), tmi = at(9, 'minutos');
  SC.push({
    cam: lt => drift(lt, 1.0, 1.05, 560, 570),
    draw: (lt, t) => {
      let s = bgOffice();
      s += banquero(t, { expr: t >= tej ? 'surprised' : t >= tfr ? 'smile' : 'neutral', armR: 20, armL: 20 });
      s += desk();
      s += pill(200, 432, 'TU BANCO', PILL.green, pop(t, P[9] + .1));
      s += checklist(440, 540, pop(t, P[9] + .2) * .9, [{ label: 'Saldo', done: tw(t, tsa, .3, 0, 1) }, { label: 'Límite', done: tw(t, tli, .3, 0, 1) }, { label: 'Fraude', done: tw(t, tfr, .3, 0, 1) }]);
      s += alertCard(288, 790, pop(t, tej) * .95, [{ text: 'Compra en otro país', a: fade(t, tcm, .2) }, { text: '5 minutos después', a: fade(t, tmi, .2) }]);
      return s;
    }
  });
}

// 10. Aprobado: la respuesta vuelve en un par de segundos
{
  const tap = at(10, 'aprobado'), tre = at(10, 'respuesta'), tse = at(10, 'segundos'), tpa = at(10, 'par');
  SC.push({
    cam: lt => drift(lt, 1.04, 1.0, 600, 590),
    draw: (lt, t) => {
      let s = bgMap(t) + mapNodes(t, [1, 1, 1, 1], ['TIENDA', 'BANCO DEL COMERCIO', 'RED VISA / MASTERCARD', '']);
      s += pill(NODES[3][0], NODES[3][1] + 84, 'APROBADO', PILL.green, pop(t, tap));
      s += badge(NODES[3][0] + 62, NODES[3][1] - 52, pop(t, tap));
      const k = E.inOut(clamp((t - tre) / Math.max(.5, tse + .3 - tre)));
      const pos = polyPos([NODES[3], NODES[2], NODES[1], NODES[0]], k);
      s += envelope(pos[0], pos[1], pop(t, tap) * 1.1, '#3ddc84');
      s += badge(NODES[0][0] + 62, NODES[0][1] - 52, pop(t, tse + .3));
      s += stopwatch(300, 380, pop(t, tpa) * .6, t - tpa);
      return s;
    }
  });
}

// 11. El dinero todavía no se mueve: se aparta y se liquida días después
{
  const tmu = at(11, 'mueve'), tap = at(11, 'aparta'), tdi = at(11, 'dias'), tli = at(11, 'liquidan');
  SC.push({
    cam: lt => drift(lt, 1.0, 1.04, 590, 600),
    draw: (lt, t) => {
      let s = bgRed();
      s += accountPanel(288, 440, pop(t, P[11] + .1), tw(t, tap, .6, 0, 1));
      s += `<line x1="200" y1="800" x2="376" y2="800" stroke="#fff" stroke-width="4" stroke-dasharray="8 10" opacity=".7"/>`;
      s += bankIcon(130, 790, .85, '#1f7a47') + storeIcon(446, 790, .85);
      s += pill(130, 872, 'TU BANCO', PILL.green, 1) + pill(446, 872, 'COMERCIO', PILL.red, 1);
      const shake = t >= tmu && t < tmu + .6 ? Math.sin((t - tmu) * 40) * 5 : 0;
      const k = clamp((t - tli) / .9);
      R(3).forEach(i => {
        const kk = clamp(k * 1.3 - i * .15), x = lerp(205, 372, E.inOut(kk)), y = 790 - i * 14 - Math.sin(Math.PI * kk) * 70;
        s += coin(x + shake, y, .9, kk * 360);
      });
      const day = t < tdi ? '1' : String(1 + Math.min(2, Math.floor((t - tdi) / .45)));
      s += calendar(288, 640, pop(t, tdi) * .85, 'DÍA', day);
      s += pill(288, 950, 'LIQUIDACIÓN', PILL.purple, pop(t, tli));
      return s;
    }
  });
}

// 12. Con el celular viaja un token, no tu número real
{
  const tnu = at(12, 'numero'), tvi = at(12, 'viaja'), tto = at(12, 'token'), tte = at(12, 'telefono'), tsi = at(12, 'si', 2), tni = at(12, 'ningun');
  SC.push({
    cam: lt => drift(lt, 1.02, 1.08, 560, 580),
    draw: (lt, t) => {
      const tap = P[12] + .6, ok = t >= tap && t < tsi;
      let s = storeBase(t, { sign: false, term: t >= tni ? 'bad' : ok ? 'ok' : 'idle', cajeraExpr: ok ? 'smile' : 'neutral' });
      if (ok && t < tap + 1.2) s += waves(336, 586, t - tap, 1, '#3ddc84');
      if (t < tsi) {
        s += cliente(t, { expr: 'happy', armR: tw(t, P[12], .5, 10, 125, E.inOut), hold: phone(24, -46, .9, { glow: t >= tte ? .6 + .4 * Math.sin(t * 6) : 0 }) });
        s += t < tto ? callout(410, 420, pop(t, tnu), 'Número real', '4821', clamp((t - tvi) / .35))
          : callout(410, 420, pop(t, tto, .25), 'Viaja un token', '7039', 0, '#b7791f');
        s += pill(410, 500, 'TOKEN', PILL.gold, pop(t, tto + .05));
        s += pill(400, 790, 'SOLO EN ESTE TELÉFONO', PILL.purple, pop(t, tte));
      } else {
        s += ladron(t, { x: tw(t, tsi, .6, -140, 150, E.out), expr: t >= tni ? 'worried' : 'smile', armR: tw(t, tsi + .4, .4, 10, 125, E.inOut), hold: phone(24, -46, .9) });
        s += callout(410, 420, pop(t, tsi + .3), 'Token copiado', '7039', clamp((t - tni) / .35), '#b7791f');
        s += pill(400, 790, 'NO SIRVE', PILL.red, pop(t, tni));
      }
      return s;
    }
  });
}

// 13. Cierre: resumen en tres etiquetas y el beep final
{
  const tb1 = at(13, 'beep'), tch = at(13, 'chip'), tco = at(13, 'codigo'), tvi = at(13, 'viaje'), tb2 = at(13, 'beep', 2);
  SC.push({
    cam: lt => ({ s: tw(lt, 0, 10, 1.1, 1.0, E.inOut), cx: 288, cy: 560 }),
    draw: (lt, t) => {
      const ok = t >= tb1;
      const tap = (tt => t > tt - .2 && t < tt + .4 ? Math.sin((t - tt + .2) / .6 * Math.PI) * 6 : 0);
      let s = storeBase(t, { sign: false, term: ok ? 'ok' : 'idle', cajeraExpr: ok ? 'smile' : 'neutral' });
      if (ok && t < tb1 + 1.5) s += waves(336, 586, t - tb1, 1, '#3ddc84');
      if (t >= tb2) s += waves(336, 586, t - tb2, 1, '#3ddc84');
      s += cliente(t, { expr: ok ? 'happy' : 'smile', armR: 125, hold: heldCard(tap(tb1) + tap(tb2)) });
      s += pill(400, 720, 'CHIP SIN BATERÍA', PILL.purple, pop(t, tch));
      s += pill(400, 772, 'CÓDIGO DE UN SOLO USO', PILL.red, pop(t, tco));
      s += pill(400, 824, 'IDA Y VUELTA EN 2 s', PILL.green, pop(t, tvi));
      s += bubble(392, 470, '¡BEEP!', Math.max(pop(t, tb1 + .02) * (1 - fade(t, tb1 + 1.4, .2)), pop(t, tb2 + .02)), 'bl');
      return s;
    }
  });
}

SC.forEach((sc, i) => { sc.t0 = P[i]; sc.t1 = i + 1 < P.length ? P[i + 1] : 999; });

// palabras con recuadro azul (como en la referencia)
const EMPH = new Set([
  wi(0, 'beep'), wi(0, 'segundos'), wi(1, 'chip'), wi(1, 'secreto'), wi(2, 'bateria'), wi(2, 'centimetros'), wi(3, 'eres'),
  wi(4, 'firmado'), wi(4, 'copia'), wi(5, 'unico'), wi(5, 'uso'), wi(6, 'magnetica'), wi(6, 'cambian'), wi(7, 'pin'), wi(7, 'grandes'),
  wi(8, 'red'), wi(9, 'fraude'), wi(10, 'aprobado'), wi(11, 'aparta'), wi(11, 'dias'), wi(12, 'token'), wi(12, 'telefono'), wi(13, 'uso'), wi(13, 'beep', 2),
]);

// efectos de sonido
const SFX = [];
const fx = (t, k) => SFX.push([+t.toFixed(3), k]);
P.slice(1).forEach(p => fx(p - .2, 'whoosh'));
{ const tb = at(0, 'beep'), td = at(0, 'dinero'), te = at(0, 'esos'); fx(tb, 'beep'); fx(tb + .02, 'pop'); R(4).forEach(k => fx(td + k * .22, 'coin')); fx(te, 'pop'); for (let x = te + .1; x < P[1] - .2; x += .25) fx(x, 'tick'); }
fx(at(1, 'chip') + .05, 'pop'); fx(at(1, 'tamano'), 'whoosh'); fx(at(1, 'memoria'), 'pop'); fx(at(1, 'secreto'), 'pop'); fx(at(1, 'secreto'), 'shimmer'); fx(at(1, 'nunca') + .34, 'thud');
fx(at(2, 'no'), 'pop'); fx(at(2, 'bateria'), 'whoosh'); fx(at(2, 'antena'), 'pop'); fx(at(2, 'antena'), 'shimmer'); fx(at(2, 'energia'), 'zap'); fx(at(2, 'eso'), 'whoosh'); fx(at(2, 'cuatro'), 'pop');
fx(at(3, 'despierta'), 'shimmer'); fx(at(3, 'pregunta'), 'pop'); fx(at(3, 'visa'), 'pop'); fx(at(3, 'mastercard'), 'pop');
fx(at(4, 'banco'), 'thud'); fx(at(4, 'asi'), 'whoosh'); fx(at(4, 'copia'), 'beep'); fx(at(4, 'copia') + .03, 'pop'); fx(at(4, 'llamar'), 'pop'); fx(at(4, 'nadie'), 'whoosh');
{ const a = at(5, 'codigo'), b = at(5, 'pago') + .3; for (let x = a; x < b; x += .12) fx(x, 'tick'); }
fx(at(5, 'clave'), 'shimmer'); fx(at(5, 'unico'), 'pop'); fx(at(5, 'si'), 'whoosh'); fx(at(5, 'copia'), 'pop'); fx(at(5, 'nada'), 'error'); fx(at(5, 'uso'), 'thud'); fx(at(5, 'uso') + .05, 'pop');
fx(at(6, 'clona'), 'pop'); fx(at(6, 'copiar'), 'whoosh'); fx(at(6, 'banda'), 'pop'); fx(at(6, 'datos') + .2, 'pop'); fx(at(6, 'nunca'), 'pop'); fx(at(6, 'cambian'), 'pop');
{ const c = at(7, 'confirmar'); fx(at(7, 'pequena'), 'pop'); fx(at(7, 'pin'), 'beep'); fx(at(7, 'pin') + .03, 'pop'); fx(at(7, 'monto'), 'pop'); fx(at(7, 'pide', 2), 'pop'); R(4).forEach(i => fx(c + i * .225 + .1, 'tick')); fx(at(7, 'asi'), 'whoosh'); fx(at(7, 'grandes'), 'error'); fx(at(7, 'grandes') + .03, 'pop'); }
fx(P[8] + .1, 'pop'); fx(at(8, 'banco'), 'pop'); fx(at(8, 'red'), 'pop'); fx(at(8, 'banco', 2), 'pop'); fx(at(8, 'viaja'), 'whoosh'); fx(at(8, 'luego'), 'whoosh'); fx(at(8, 'ahi'), 'whoosh');
fx(P[9] + .1, 'pop'); fx(at(9, 'saldo'), 'pop'); fx(at(9, 'limite'), 'pop'); fx(at(9, 'fraude'), 'pop'); fx(at(9, 'ejemplo'), 'error'); fx(at(9, 'ejemplo') + .03, 'pop');
fx(at(10, 'aprobado'), 'beep'); fx(at(10, 'aprobado') + .03, 'pop'); fx(at(10, 'respuesta'), 'whoosh'); fx(at(10, 'par'), 'pop');
fx(P[11] + .1, 'pop'); fx(at(11, 'mueve'), 'thud'); fx(at(11, 'aparta'), 'pop'); fx(at(11, 'dias'), 'pop'); R(2).forEach(i => fx(at(11, 'dias') + (i + 1) * .45, 'tick')); R(3).forEach(i => fx(at(11, 'liquidan') + i * .15, 'coin')); fx(at(11, 'liquidan'), 'pop');
fx(P[12] + .6, 'beep'); fx(at(12, 'numero'), 'pop'); fx(at(12, 'viaja'), 'whoosh'); fx(at(12, 'token'), 'pop'); fx(at(12, 'token'), 'shimmer'); fx(at(12, 'telefono'), 'pop'); fx(at(12, 'si', 2), 'whoosh'); fx(at(12, 'ningun'), 'error'); fx(at(12, 'ningun') + .03, 'pop');
fx(at(13, 'beep'), 'beep'); fx(at(13, 'beep') + .02, 'pop'); fx(at(13, 'chip'), 'pop'); fx(at(13, 'codigo'), 'pop'); fx(at(13, 'viaje'), 'pop'); fx(at(13, 'beep', 2), 'beep'); fx(at(13, 'beep', 2) + .02, 'pop');

window.TIMELINE = { words: WORDS, emph: EMPH, scenes: SC, sfx: SFX, end: END };
