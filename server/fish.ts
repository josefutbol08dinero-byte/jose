// Voces con Fish Audio: búsqueda de voces y texto a voz.
import { db } from './db';
import type { NicheStyle } from '../src/remotion/styles';

const API = 'https://api.fish.audio';

const headers = (extra: Record<string, string> = {}) => ({
  Authorization: `Bearer ${db.settings.fishKey || process.env.FISH_API_KEY || 'sin-clave'}`,
  ...extra,
});

const explain = async (res: Response) => {
  let msg = '';
  try {
    const j = (await res.json()) as { message?: string };
    msg = j.message ?? '';
  } catch {
    /* sin cuerpo */
  }
  if (res.status === 401) return 'Clave de Fish Audio inválida o vacía. Revísala en Ajustes.';
  if (res.status === 402) return `Fish Audio: sin crédito de API para el modelo "${db.settings.fishModel}". Usa el modelo gratuito "s2.1-pro-free" en Ajustes o recarga crédito. ${msg}`;
  return `Fish Audio respondió ${res.status}. ${msg}`;
};

export interface VoiceOption {
  id: string;
  name: string;
  description: string;
  tags: string[];
  languages: string[];
  sampleUrl: string | null;
  uses: number;
  likes: number;
  score: number;
}

interface FishModel {
  _id: string;
  title: string;
  description?: string;
  tags?: string[];
  languages?: string[];
  samples?: { audio?: string }[];
  task_count?: number;
  like_count?: number;
  visibility?: string;
  state?: string;
}

// Señales de voces que imitan a personas o personajes reales (se excluyen).
const BLOCKED = [
  'celebrity', 'famous', 'famoso', 'famosa', 'meme', 'anime', 'cartoon', 'caricatura', 'character', 'personaje',
  'parody', 'parodia', 'imitación', 'imitacion', 'youtuber', 'streamer', 'presidente', 'president', 'politician',
  'singer', 'cantante', 'actor', 'actriz', 'actress', 'rapper', 'game', 'videojuego', 'teto', 'miku', 'goku',
  'trump', 'biden', 'milei', 'amlo', 'messi', 'bad bunny', 'shakira', 'spongebob', 'bob esponja',
];

const blocked = (m: FishModel) => {
  const hay = `${m.title} ${m.description ?? ''} ${(m.tags ?? []).join(' ')}`.toLowerCase();
  return BLOCKED.some((b) => hay.includes(b));
};

const fetchModels = async (language: string, query: string, pageSize = 40): Promise<FishModel[]> => {
  const url = new URL(`${API}/model`);
  url.searchParams.set('page_size', String(pageSize));
  url.searchParams.set('page_number', '1');
  url.searchParams.set('language', language);
  url.searchParams.set('sort_by', 'score');
  if (query) url.searchParams.set('title', query);
  const res = await fetch(url, { headers: headers() });
  if (!res.ok) throw new Error(await explain(res));
  const j = (await res.json()) as { items: FishModel[] };
  return j.items ?? [];
};

const toOption = (m: FishModel, hints: string[]): VoiceOption => {
  const hay = `${m.title} ${m.description ?? ''} ${(m.tags ?? []).join(' ')}`.toLowerCase();
  const match = hints.filter((h) => hay.includes(h.toLowerCase())).length;
  const popularity = Math.log10((m.task_count ?? 0) + 10);
  return {
    id: m._id,
    name: m.title,
    description: (m.description ?? '').slice(0, 160),
    tags: (m.tags ?? []).slice(0, 8),
    languages: m.languages ?? [],
    sampleUrl: m.samples?.[0]?.audio ?? null,
    uses: m.task_count ?? 0,
    likes: m.like_count ?? 0,
    score: match * 2 + popularity,
  };
};

/** Propone voces para un estilo: busca por las palabras clave del nicho y ordena por coincidencia y popularidad. */
export async function suggestVoices(style: NicheStyle | null, query = '', limit = 8): Promise<VoiceOption[]> {
  const lang = db.settings.language || 'es';
  const hints = style ? [...style.voiceHints, 'narra', 'narration', 'narrador', 'voiceover'] : [];
  const lists = await Promise.all(
    query ? [fetchModels(lang, query, 40)] : [fetchModels(lang, '', 60), ...(style?.voiceHints.slice(0, 3) ?? []).map((h) => fetchModels(lang, h, 20))],
  );
  const seen = new Set<string>();
  const out: VoiceOption[] = [];
  for (const m of lists.flat()) {
    if (seen.has(m._id) || blocked(m)) continue;
    seen.add(m._id);
    out.push(toOption(m, hints));
  }
  return out.sort((a, b) => b.score - a.score).slice(0, limit);
}

/** Texto a voz. Devuelve un WAV. */
export async function tts(text: string, voiceId: string): Promise<Buffer> {
  let lastErr = '';
  for (let attempt = 0; attempt < 3; attempt++) {
    const res = await fetch(`${API}/v1/tts`, {
      method: 'POST',
      headers: headers({ 'Content-Type': 'application/json', model: db.settings.fishModel || 's2.1-pro-free' }),
      body: JSON.stringify({ text, reference_id: voiceId, format: 'wav', normalize: true, latency: 'normal' }),
    });
    if (res.ok) return Buffer.from(await res.arrayBuffer());
    lastErr = await explain(res);
    if (res.status === 401 || res.status === 402) break;
    await new Promise((r) => setTimeout(r, 1500 * (attempt + 1)));
  }
  throw new Error(lastErr);
}

/** Duración en segundos de un WAV PCM. */
export function wavDuration(buf: Buffer): number {
  let off = 12;
  let byteRate = 0;
  while (off + 8 <= buf.length) {
    const id = buf.toString('ascii', off, off + 4);
    const size = buf.readUInt32LE(off + 4);
    if (id === 'fmt ') byteRate = buf.readUInt32LE(off + 16);
    if (id === 'data') {
      const real = Math.min(size, buf.length - off - 8);
      return byteRate ? real / byteRate : 0;
    }
    off += 8 + size + (size % 2);
  }
  return 0;
}
