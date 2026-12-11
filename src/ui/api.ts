import type { NicheStyle } from '../remotion/styles';
import type { Block } from '../remotion/types';

export type VideoStatus = 'generando' | 'pendiente' | 'aprobado' | 'voz' | 'renderizando' | 'listo' | 'error' | 'descartado';

export interface Script {
  title: string;
  description: string;
  hashtags: string[];
  scenes: { narration: string; block: Block }[];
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
  voiceName: string;
  topics: string[];
  autoApprove: boolean;
  status: 'generando' | 'listo' | 'error';
  error: string | null;
  createdAt: string;
}

export interface Voice {
  id: string;
  name: string;
  description: string;
  tags: string[];
  sampleUrl: string | null;
  uses: number;
  likes: number;
}

export interface Favorite {
  id: string;
  name: string;
  styleIds: string[];
  sampleUrl?: string | null;
}

export interface State {
  batches: Batch[];
  videos: Video[];
  current: string | null;
  favorites: Favorite[];
  defaultVoiceByStyle: Record<string, { id: string; name: string }>;
}

export interface Settings {
  anthropicKey: string;
  fishKey: string;
  hasAnthropicKey: boolean;
  hasFishKey: boolean;
  claudeModel: string;
  claudeEffort: 'low' | 'medium' | 'high';
  fishModel: string;
  language: string;
  outputDir: string;
  renderConcurrency: number | null;
  musicVolume: number;
  showCaptions: boolean;
}

async function req<T>(method: string, url: string, body?: unknown): Promise<T> {
  const res = await fetch(url, {
    method,
    headers: body ? { 'Content-Type': 'application/json' } : undefined,
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error((data as { error?: string }).error || `Error ${res.status}`);
  return data as T;
}

export const api = {
  styles: () => req<NicheStyle[]>('GET', '/api/styles'),
  state: () => req<State>('GET', '/api/state'),
  settings: () => req<Settings>('GET', '/api/settings'),
  saveSettings: (s: Partial<Settings>) => req<Settings>('PUT', '/api/settings', s),
  voices: (styleId: string, q = '') => req<Voice[]>('GET', `/api/voices?styleId=${encodeURIComponent(styleId)}&q=${encodeURIComponent(q)}`),
  preview: (voiceId: string, text: string) => req<{ url: string }>('POST', '/api/voices/preview', { voiceId, text }),
  favorite: (v: { id: string; name: string; styleId?: string; sampleUrl?: string | null; makeDefault?: boolean }) =>
    req<Favorite[]>('POST', '/api/favorites', v),
  unfavorite: (id: string) => req<Favorite[]>('DELETE', `/api/favorites/${id}`),
  topics: (styleId: string, count: number, instructions: string) => req<string[]>('POST', '/api/topics', { styleId, count, instructions }),
  createBatch: (b: { styleId: string; voiceId: string; voiceName: string; instructions: string; topics: string[]; autoApprove: boolean }) =>
    req<Batch>('POST', '/api/batches', b),
  approve: (id: string) => req('POST', `/api/videos/${id}/approve`),
  approveAll: (batchId?: string) => req('POST', '/api/videos/approve-all', { batchId }),
  discard: (id: string) => req('POST', `/api/videos/${id}/discard`),
  retry: (id: string) => req('POST', `/api/videos/${id}/retry`),
  rewrite: (id: string, comment: string) => req('POST', `/api/videos/${id}/rewrite`, { comment }),
  saveScript: (id: string, script: Script) => req('PUT', `/api/videos/${id}/script`, { script }),
  setVoice: (id: string, voiceId: string, voiceName: string) => req('POST', `/api/videos/${id}/voice`, { voiceId, voiceName }),
  remove: (id: string) => req('DELETE', `/api/videos/${id}`),
  open: (id: string) => req('POST', `/api/videos/${id}/open`),
};
