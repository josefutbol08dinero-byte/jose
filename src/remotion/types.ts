// Tipos compartidos entre el video (Remotion), el servidor y el panel.

export const BLOCK_TYPES = [
  'hook', // título gancho
  'kinetic', // frase palabra por palabra
  'list', // lista numerada
  'counter', // cifra grande que cuenta
  'bars', // gráfico de barras
  'timeline', // línea de tiempo
  'versus', // comparación A vs B
  'quote', // cita destacada
  'fact', // tarjeta "¿Sabías que…?"
  'icons', // íconos con etiqueta
  'location', // lugar / país
  'cta', // cierre: suscríbete
] as const;

export type BlockType = (typeof BLOCK_TYPES)[number];

export interface Block {
  type: BlockType;
  title?: string | null;
  subtitle?: string | null;
  items?: string[] | null;
  number?: number | null;
  prefix?: string | null;
  suffix?: string | null;
  bars?: { label: string; value: number }[] | null;
  events?: { year: string; text: string }[] | null;
  left?: string | null;
  right?: string | null;
  author?: string | null;
  emoji?: string | null;
  icons?: { emoji: string; label: string }[] | null;
}

export interface Word {
  text: string;
  /** frames relativos al inicio de la escena */
  start: number;
  end: number;
}

export interface RenderScene {
  narration: string;
  block: Block;
  audioUrl?: string | null;
  durationInFrames: number;
  words: Word[];
}

export interface ShortProps {
  styleId: string;
  scenes: RenderScene[];
  musicUrl?: string | null;
  musicVolume?: number;
  showCaptions?: boolean;
  [key: string]: unknown;
}

export const FPS = 30;
export const WIDTH = 1080;
export const HEIGHT = 1920;
export const TRANSITION_FRAMES = 8;
