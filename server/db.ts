// Almacenamiento simple en un archivo JSON (datos/db.json).
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { DATA_DIR, DEFAULT_OUTPUT_DIR } from './paths';
import type { Block } from '../src/remotion/types';

export type VideoStatus =
  | 'generando'
  | 'pendiente'
  | 'aprobado'
  | 'voz'
  | 'renderizando'
  | 'listo'
  | 'error'
  | 'descartado';

export interface ScriptScene {
  narration: string;
  block: Block;
}

export interface Script {
  title: string;
  description: string;
  hashtags: string[];
  scenes: ScriptScene[];
}

export interface Video {
  id: string;
  batchId: string;
  styleId: string;
  voiceId: string;
  voiceName: string;
  topic: string;
  script: Script | null;
  status: VideoStatus;
  progress: number;
  step: string;
  error: string | null;
  outputDir: string | null;
  createdAt: string;
  updatedAt: string;
}

export interface Batch {
  id: string;
  styleId: string;
  voiceId: string;
  voiceName: string;
  instructions: string;
  topics: string[];
  autoApprove: boolean;
  status: 'generando' | 'listo' | 'error';
  error: string | null;
  createdAt: string;
}

export interface FavoriteVoice {
  id: string;
  name: string;
  styleIds: string[];
  sampleUrl?: string | null;
}

export interface Settings {
  anthropicKey: string;
  fishKey: string;
  claudeModel: string;
  claudeEffort: 'low' | 'medium' | 'high';
  fishModel: string;
  language: string;
  outputDir: string;
  renderConcurrency: number | null;
  musicVolume: number;
  showCaptions: boolean;
  defaultVoiceByStyle: Record<string, { id: string; name: string }>;
}

interface DB {
  settings: Settings;
  batches: Batch[];
  videos: Video[];
  favorites: FavoriteVoice[];
}

const FILE = path.join(DATA_DIR, 'db.json');

const defaults = (): DB => ({
  settings: {
    anthropicKey: '',
    fishKey: '',
    claudeModel: 'claude-opus-5-5',
    claudeEffort: 'medium',
    fishModel: 's2.1-pro-free',
    language: 'es',
    outputDir: DEFAULT_OUTPUT_DIR,
    renderConcurrency: null,
    musicVolume: 0.12,
    showCaptions: true,
    defaultVoiceByStyle: {},
  },
  batches: [],
  videos: [],
  favorites: [],
});

const load = (): DB => {
  try {
    const raw = JSON.parse(fs.readFileSync(FILE, 'utf8')) as Partial<DB>;
    const d = defaults();
    return {
      settings: { ...d.settings, ...(raw.settings ?? {}) },
      batches: raw.batches ?? [],
      videos: raw.videos ?? [],
      favorites: raw.favorites ?? [],
    };
  } catch {
    return defaults();
  }
};

export const db: DB = load();

// Al arrancar, lo que quedó a medias vuelve a la cola.
for (const v of db.videos) {
  if (v.status === 'voz' || v.status === 'renderizando') {
    v.status = 'aprobado';
    v.progress = 0;
    v.step = 'En cola (reanudado)';
  }
  if (v.status === 'generando') {
    v.status = 'error';
    v.error = 'Se interrumpió la generación del guion. Pide reescribirlo.';
  }
}
for (const b of db.batches) if (b.status === 'generando') b.status = 'error';

let timer: NodeJS.Timeout | null = null;
export const save = () => {
  if (timer) return;
  timer = setTimeout(() => {
    timer = null;
    const tmp = FILE + '.tmp';
    fs.writeFileSync(tmp, JSON.stringify(db, null, 2));
    fs.renameSync(tmp, FILE);
  }, 150);
};
save();

export const id = () => crypto.randomBytes(6).toString('hex');
export const now = () => new Date().toISOString();

export const updateVideo = (v: Video, patch: Partial<Video>) => {
  Object.assign(v, patch, { updatedAt: now() });
  save();
};

/** Ajustes sin exponer las claves completas al navegador. */
export const publicSettings = () => {
  const s = db.settings;
  const mask = (k: string) => (k ? `••••${k.slice(-4)}` : '');
  return { ...s, anthropicKey: mask(s.anthropicKey), fishKey: mask(s.fishKey), hasAnthropicKey: !!s.anthropicKey, hasFishKey: !!s.fishKey };
};
