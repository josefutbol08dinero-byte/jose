// Escenas de demostración por estilo (vista previa sin voz).
import { getStyle } from './styles';
import { FPS, type Block, type RenderScene, type ShortProps, type Word } from './types';

/** Reparte el tiempo de la escena entre sus palabras según su longitud. */
export const wordTimings = (text: string, durationInFrames: number, leadIn = 4, tail = 10): Word[] => {
  const words = text.split(/\s+/).filter(Boolean);
  const usable = Math.max(1, durationInFrames - leadIn - tail);
  const weights = words.map((w) => w.length + 2);
  const total = weights.reduce((a, b) => a + b, 0) || 1;
  let t = leadIn;
  return words.map((w, i) => {
    const d = (weights[i] / total) * usable;
    const word = { text: w, start: Math.round(t), end: Math.round(t + d) };
    t += d;
    return word;
  });
};

const scene = (narration: string, block: Block, seconds = 3.2): RenderScene => {
  const durationInFrames = Math.round(seconds * FPS);
  return { narration, block, durationInFrames, words: wordTimings(narration, durationInFrames) };
};

export const demoProps = (styleId: string): ShortProps => {
  const s = getStyle(styleId);
  const topic = s.sampleTopics[0];
  return {
    styleId,
    showCaptions: true,
    scenes: [
      scene(topic, { type: 'hook', title: topic, subtitle: s.name, emoji: s.emoji }),
      scene('Esto es más común de lo que crees', { type: 'counter', number: 87, suffix: '%', title: 'de las personas', subtitle: 'no lo sabe' }),
      scene('Hay tres claves que debes conocer', {
        type: 'list',
        title: '3 claves',
        items: ['La primera sorprende', 'La segunda cambia todo', 'La tercera nadie la cuenta'],
      }),
      scene('Y al final, la decisión es tuya', { type: 'versus', title: '¿Qué eliges?', left: 'Opción A', right: 'Opción B' }),
      scene('Sígueme para más videos como este', { type: 'cta', title: '¿Te sorprendió?', subtitle: 'Comenta tu opinión' }),
    ],
  };
};
