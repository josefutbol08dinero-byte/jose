// Prueba de estilo 2D: escenas 1-3 del guion aprobado (tarjeta contactless)
const WORDS_ = [{"text": "Acercas", "start": 0, "end": 0.56}, {"text": "la", "start": 0.6, "end": 0.64}, {"text": "tarjeta,", "start": 0.72, "end": 1.52}, {"text": "suena", "start": 1.6, "end": 1.84}, {"text": "un", "start": 1.92, "end": 2}, {"text": "beep...", "start": 2.08, "end": 2.88}, {"text": "y", "start": 2.907, "end": 2.933}, {"text": "tu", "start": 2.96, "end": 3.12}, {"text": "dinero", "start": 3.2, "end": 3.6}, {"text": "ya", "start": 3.68, "end": 3.84}, {"text": "está", "start": 3.92, "end": 4.08}, {"text": "viajando.", "start": 4.2, "end": 4.88}, {"text": "¿Qué", "start": 5.12, "end": 5.2}, {"text": "pasa", "start": 5.36, "end": 5.6}, {"text": "en", "start": 5.64, "end": 5.68}, {"text": "esos", "start": 5.76, "end": 5.92}, {"text": "segundos?", "start": 6, "end": 6.64}, {"text": "Dentro", "start": 7.2, "end": 7.52}, {"text": "de", "start": 7.56, "end": 7.6}, {"text": "la", "start": 7.68, "end": 7.72}, {"text": "tarjeta", "start": 7.76, "end": 8.32}, {"text": "hay", "start": 8.4, "end": 8.56}, {"text": "un", "start": 8.64, "end": 8.72}, {"text": "chip", "start": 8.84, "end": 8.96}, {"text": "del", "start": 9.04, "end": 9.12}, {"text": "tamaño", "start": 9.2, "end": 9.6}, {"text": "de", "start": 9.68, "end": 9.76}, {"text": "una", "start": 9.84, "end": 10.08}, {"text": "uña,", "start": 10.16, "end": 10.72}, {"text": "con", "start": 10.8, "end": 10.88}, {"text": "memoria", "start": 10.96, "end": 11.28}, {"text": "segura", "start": 11.36, "end": 11.76}, {"text": "y", "start": 11.92, "end": 12}, {"text": "un", "start": 12.04, "end": 12.08}, {"text": "secreto", "start": 12.16, "end": 12.64}, {"text": "que", "start": 12.72, "end": 12.88}, {"text": "nunca", "start": 13.04, "end": 13.36}, {"text": "sale", "start": 13.52, "end": 13.76}, {"text": "de", "start": 13.8, "end": 13.84}, {"text": "ahí.", "start": 13.92, "end": 14.16}, {"text": "No", "start": 14.72, "end": 14.88}, {"text": "tiene", "start": 15.04, "end": 15.36}, {"text": "batería.", "start": 15.4, "end": 16.16}, {"text": "Su", "start": 16.4, "end": 16.48}, {"text": "antena", "start": 16.6, "end": 16.96}, {"text": "capta", "start": 17.04, "end": 17.36}, {"text": "la", "start": 17.44, "end": 17.48}, {"text": "energía", "start": 17.52, "end": 17.92}, {"text": "del", "start": 18, "end": 18.08}, {"text": "datáfono,", "start": 18.16, "end": 18.96}, {"text": "y", "start": 19.04, "end": 19.12}, {"text": "por", "start": 19.2, "end": 19.28}, {"text": "eso", "start": 19.4, "end": 19.52}, {"text": "solo", "start": 19.68, "end": 19.84}, {"text": "funciona", "start": 19.92, "end": 20.4}, {"text": "a", "start": 20.44, "end": 20.48}, {"text": "unos", "start": 20.56, "end": 20.8}, {"text": "cuatro", "start": 20.96, "end": 21.2}, {"text": "centímetros.", "start": 21.28, "end": 22.32}];
const W = WORDS_;
window.TIMELINE = {
  words: W,
  // palabras con recuadro azul: beep..., segundos?, chip, secreto, batería., centímetros.
  emph: new Set([5, 16, 23, 34, 42, 58]),
  scenes: [
    { // A. En la tienda: acercas la tarjeta, beep, el dinero viaja; ¿qué pasa en esos segundos?
      t0: 0, t1: 7.0,
      cam: lt => lt < 5.0 ? { s: tw(lt, 0, 5, 1.0, 1.06, E.inOut), cx: 288, cy: tw(lt, 0, 5, 560, 580, E.inOut) }
        : { s: tw(lt, 5.0, .7, 1.06, 1.75, E.inOut), cx: tw(lt, 5.0, .7, 288, 330, E.inOut), cy: tw(lt, 5.0, .7, 580, 600, E.inOut) },
      draw: (lt, t, c) => {
        const ok = t >= 2.08;
        const tap = t > 1.9 && t < 2.5 ? Math.sin((t - 1.9) / .6 * Math.PI) * 6 : 0;
        const held = card(24, -40 + tap, 84, { rot: -12, id: 'hc' });
        let s = bgStore();
        s += person({ x: 490, y: 905, t, seed: 2, hairStyle: 'bun', hair: '#4a2c1d', skin: '#c98e63', shirt: '#2a9d8f', apron: '#e8f4f1', expr: ok ? 'smile' : 'neutral', look: -1 });
        s += counter();
        s += terminal(336, 588, .8, ok ? 'ok' : 'idle');
        if (t >= 2.08 && t < 3.6) s += waves(336, 586, t - 2.08, 1, '#3ddc84');
        s += person({ x: 150, y: 930, s: 1.05, t, seed: 0, hairStyle: 'short', hair: '#2a1b14', shirt: '#e76f51', pants: '#264653', look: 1,
          expr: t < 2.1 ? 'neutral' : t < 5.0 ? 'happy' : 'surprised', armR: tw(t, .3, 1.0, 10, 125, E.inOut), hold: held });
        s += bubble(392, 452, '¡BEEP!', pop(t, 2.1) * (1 - fade(t, 3.6, .2)), 'bl');
        R(4).forEach(k => {
          const k0 = 3.2 + k * .22, p = clamp((t - k0) / .95);
          if (p > 0 && p < 1) {
            const x = lerp(336, 660, E.inOut(p)), y = lerp(600, 380, p) - Math.sin(Math.PI * p) * 120;
            s += k % 2 ? bill(x, y, 1, p * 220) : coin(x, y, 1, p * 360);
          }
        });
        s += stopwatch(428, 650, pop(t, 5.3) * .9, t - 5.3);
        return s;
      }
    },
    { // B. Fondo rojo con rombos (como los planos de documentos de la referencia): el chip
      t0: 7.0, t1: 14.5,
      cam: lt => lt < 1.84 ? { s: 1, cx: 288, cy: 600 }
        : { s: tw(lt, 1.84, .55, 1, 2.1, E.inOut), cx: tw(lt, 1.84, .55, 288, 190, E.inOut), cy: 600 },
      draw: (lt, t, c) => {
        const cy = tw(lt, 0, .45, 1250, 600, E.out) + Math.sin(lt * 1.6) * 3;
        const glow = t >= 12.16 ? .55 + .45 * Math.sin(t * 6) : 0;
        let s = bgRed();
        s += card(288, cy, 440, { id: 'bc', chipGlow: glow });
        const [chx, chy] = chipCenter(288, cy, 440);
        if (t >= 13.04 && t < 13.9) {
          const p = (t - 13.04) / .86, flash = p > .35 && p < .7;
          if (flash) s += `<rect x="${chx - 37}" y="${chy - 30}" width="74" height="60" rx="8" fill="none" stroke="#e63946" stroke-width="4"/>`;
        }
        let kx = chx;
        if (t >= 13.04 && t < 13.9) { const p = (t - 13.04) / .86; kx += p < .4 ? lerp(0, 20, p / .4) : lerp(20, 0, E.back(clamp((p - .4) / .6))) + Math.sin(p * 40) * 2 * (1 - p); }
        s += keyIcon(kx, chy, pop(t, 12.2) * .62);
        s += padlock(100, 538, pop(t, 10.96) * .95);
        s += finger(239, tw(t, 9.2, .5, 1150, 556, E.out), 1.35);
        const inv = 1 / c.s;
        s += pill(chx, chy + 58, 'CHIP EMV', PILL.purple, pop(t, 8.9) * (1 - fade(t, 12.1, .15)) * inv);
        s += pill(chx, chy + 58, 'CLAVE SECRETA', PILL.red, pop(t, 12.25) * inv);
        return s;
      }
    },
    { // C. Habitación de noche: sin batería, antena de cobre, energía del datáfono, 4 cm
      t0: 14.5, t1: 99,
      cam: lt => ({ s: tw(lt, 0, 8, 1.0, 1.08, E.inOut), cx: 288, cy: tw(lt, 0, 8, 560, 600, E.inOut) }),
      draw: (lt, t, c) => {
        const cy = tw(t, 19.1, .8, 420, 537, E.inOut) + (t < 19.1 ? Math.sin(lt * 1.6) * 3 : 0);
        const en = fade(t, 17.5, .4);
        let s = bgRoom();
        s += table(288, 900, 300);
        s += terminal(288, 772, 1.0, en > 0 ? 'wait' : 'idle');
        if (t >= 17.0) s += waves(288, 770, t - 17.0, 1.05, '#ffe066');
        s += card(288, cy, 300, { id: 'rc', xray: fade(t, 16.4, .4), coil: tw(t, 16.6, .8, 0, 1, E.inOut), energy: en, phase: (t - 17.5) * .5, chipGlow: en * (.6 + .4 * Math.sin(t * 7)) });
        s += battery(288, 615, pop(t, 14.72) * .85 * (1 - fade(t, 16.2, .2)), clamp((t - 15.4) / .35));
        s += pill(288, cy + 120, 'ANTENA', PILL.purple, pop(t, 16.62) * (1 - fade(t, 19.0, .15)));
        const da = fade(t, 20.3, .3);
        if (da > 0) {
          s += `<line x1="336" y1="772" x2="440" y2="772" stroke="#fff" stroke-width="3" stroke-dasharray="6 6" opacity="${da}"/>`;
          s += dimension(458, cy + 94.6, 772, da);
          s += pill(458, (cy + 94.6 + 772) / 2, '4 cm', PILL.purple, pop(t, 20.96));
        }
        return s;
      }
    },
  ],
};
