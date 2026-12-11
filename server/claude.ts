// Guiones y temas con Claude (API de Anthropic) usando salidas estructuradas.
import Anthropic from '@anthropic-ai/sdk';
import { betaZodOutputFormat } from '@anthropic-ai/sdk/helpers/beta/zod';
import { z } from 'zod';
import { BLOCK_TYPES } from '../src/remotion/types';
import type { NicheStyle } from '../src/remotion/styles';
import { db, type Script } from './db';

const BlockZ = z.object({
  type: z.enum(BLOCK_TYPES),
  title: z.string().nullable(),
  subtitle: z.string().nullable(),
  items: z.array(z.string()).nullable(),
  number: z.number().nullable(),
  prefix: z.string().nullable(),
  suffix: z.string().nullable(),
  bars: z.array(z.object({ label: z.string(), value: z.number() })).nullable(),
  events: z.array(z.object({ year: z.string(), text: z.string() })).nullable(),
  left: z.string().nullable(),
  right: z.string().nullable(),
  author: z.string().nullable(),
  emoji: z.string().nullable(),
  icons: z.array(z.object({ emoji: z.string(), label: z.string() })).nullable(),
});

const ScriptZ = z.object({
  topic: z.string(),
  title: z.string(),
  description: z.string(),
  hashtags: z.array(z.string()),
  scenes: z.array(z.object({ narration: z.string(), block: BlockZ })),
});

const ScriptsZ = z.object({ scripts: z.array(ScriptZ) });
const TopicsZ = z.object({ topics: z.array(z.string()) });

const client = () =>
  new Anthropic({
    apiKey: db.settings.anthropicKey || undefined,
    timeout: 10 * 60 * 1000,
  });

const BLOCK_GUIDE = `Bloques visuales disponibles (campo "block.type") y qué campos usa cada uno (los demás van en null):
- hook: title (gancho corto, máx. 8 palabras), subtitle opcional, emoji. SIEMPRE es la escena 1.
- kinetic: title (frase corta y potente, máx. 10 palabras; se anima palabra por palabra), emoji opcional.
- list: title, items (2 a 5 ítems de máx. 5 palabras).
- counter: number (cifra), prefix/suffix (ej. "$", "%", " km"), title (qué mide), subtitle opcional, emoji.
- bars: title, bars (2 a 5 {label, value}), subtitle opcional.
- timeline: title, events (2 a 4 {year, text corto}).
- versus: title, left, right (máx. 3 palabras cada uno), subtitle opcional.
- quote: title (la cita, auténtica), author.
- fact: title (el dato, máx. 14 palabras), subtitle (etiqueta, ej. "¿Sabías que…?"), emoji.
- icons: title, icons (2 a 4 {emoji, label de 1-3 palabras}).
- location: title (lugar), subtitle, emoji (bandera o 📍).
- cta: title (pregunta para comentar), subtitle (ej. "Síguenos para más"). SIEMPRE es la última escena.`;

const systemPrompt = (style: NicheStyle, language: string) => `Eres el guionista principal de un canal de YouTube Shorts sin rostro del nicho "${style.name}" (${style.niches.join(', ')}).
Escribes guiones VERTICALES de 30 a 55 segundos que retienen a la audiencia hasta el final.

Estilo del canal:
${style.scriptGuide}

Reglas de guion:
- Idioma de la narración y los textos en pantalla: ${language === 'es' ? 'español neutro latinoamericano' : language}.
- 7 a 10 escenas. Cada "narration" es lo que dice la voz en off en esa escena: 1 o 2 frases, 8 a 25 palabras.
- La escena 1 es un gancho fuerte (los primeros 2 segundos deciden si la gente se queda).
- Cada escena aporta algo nuevo; nada de relleno. El texto en pantalla resume, no repite palabra por palabra la narración.
- Usa sobre todo estos bloques: ${style.preferredBlocks.join(', ')}. Varía los bloques: no repitas el mismo dos veces seguidas.
- Datos verificables. Si no estás seguro de una cifra, no la inventes: usa otro bloque.
- Escribe los números de la narración como se pronuncian si son complejos (ej. "tres mil millones").
- Contenido original: no copies guiones ni frases de otros creadores.
- Título de YouTube: máx. 70 caracteres, curioso, sin clickbait engañoso. Descripción: 2 o 3 frases. 3 a 6 hashtags (incluye #shorts).

${BLOCK_GUIDE}`;

const friendly = (e: unknown): Error => {
  if (e instanceof Anthropic.AuthenticationError) return new Error('La clave de Claude no es válida. Revísala en Ajustes.');
  if (e instanceof Anthropic.PermissionDeniedError) return new Error('Tu clave de Claude no tiene permiso para este modelo. Prueba otro modelo en Ajustes.');
  if (e instanceof Anthropic.RateLimitError) return new Error('Claude está recibiendo demasiadas solicitudes. Espera un minuto e intenta de nuevo.');
  if (e instanceof Anthropic.BadRequestError && /credit|balance/i.test(e.message))
    return new Error('Tu cuenta de Claude no tiene saldo. Recarga en console.anthropic.com → Billing.');
  if (e instanceof Anthropic.APIConnectionError) return new Error('No hay conexión con Claude. Revisa tu internet.');
  if (e instanceof Anthropic.APIError) return new Error(`Claude respondió un error: ${e.message}`);
  return e instanceof Error ? e : new Error(String(e));
};

async function callParsed<T extends z.ZodType>(schema: T, system: string, user: string, maxTokens = 16000): Promise<z.infer<T>> {
  if (!db.settings.anthropicKey && !process.env.ANTHROPIC_API_KEY)
    throw new Error('Falta la clave de Claude. Pégala en Ajustes → Claude.');
  const res = await client()
    .beta.messages.parse({
    model: db.settings.claudeModel || 'claude-opus-5-5',
    max_tokens: maxTokens,
    betas: ['server-side-fallback-2026-07-01'],
    fallbacks: 'default',
    system,
    messages: [{ role: 'user', content: user }],
    output_config: { effort: db.settings.claudeEffort || 'medium', format: betaZodOutputFormat(schema) },
  })
    .catch((e: unknown) => {
      throw friendly(e);
    });
  if (res.stop_reason === 'refusal') throw new Error('Claude rechazó este pedido. Prueba con otro tema o instrucciones.');
  if (res.stop_reason === 'max_tokens') throw new Error('El guion salió demasiado largo. Genera menos videos por tanda.');
  if (!res.parsed_output) throw new Error('Claude no devolvió un guion válido. Intenta de nuevo.');
  return res.parsed_output as z.infer<T>;
}

const clean = (s: z.infer<typeof ScriptZ>): Script & { topic: string } => ({
  topic: s.topic,
  title: s.title,
  description: s.description,
  hashtags: s.hashtags,
  scenes: s.scenes
    .filter((sc) => sc.narration.trim())
    .map((sc) => ({ narration: sc.narration.trim(), block: sc.block })),
});

/** Genera guiones para varios temas (en grupos de 4 para no cortar la respuesta). */
export async function generateScripts(
  style: NicheStyle,
  instructions: string,
  topics: string[],
  onScript: (topic: string, script: Script & { topic: string }) => void,
): Promise<void> {
  const done: string[] = [];
  for (let i = 0; i < topics.length; i += 4) {
    const group = topics.slice(i, i + 4);
    const user = `Escribe ${group.length} guion(es) de Short, uno por cada tema, en este mismo orden:
${group.map((t, k) => `${k + 1}. ${t}`).join('\n')}
${instructions ? `\nInstrucciones del dueño del canal:\n${instructions}\n` : ''}${
      done.length ? `\nYa existen estos videos en la misma tanda; no repitas ganchos ni datos:\n- ${done.join('\n- ')}\n` : ''
    }
En "topic" copia el tema tal cual.`;
    const out = await callParsed(ScriptsZ, systemPrompt(style, db.settings.language), user);
    out.scripts.forEach((s, k) => {
      const c = clean(s);
      done.push(c.title);
      onScript(group[k] ?? c.topic, c);
    });
  }
}

export async function rewriteScript(style: NicheStyle, topic: string, current: Script | null, comment: string): Promise<Script> {
  const user = `Reescribe el guion del Short sobre "${topic}".
${current ? `Guion actual (JSON):\n${JSON.stringify(current)}\n` : ''}
Cambios pedidos por el dueño del canal: ${comment || 'hazlo más atrapante y con un gancho más fuerte.'}
Devuelve un solo guion en "scripts".`;
  const out = await callParsed(ScriptsZ, systemPrompt(style, db.settings.language), user);
  if (!out.scripts[0]) throw new Error('No se recibió el guion reescrito.');
  return clean(out.scripts[0]);
}

export async function suggestTopics(style: NicheStyle, count: number, instructions: string): Promise<string[]> {
  const user = `Propón ${count} temas para Shorts virales del nicho "${style.name}" (${style.niches.join(', ')}).
Deben ser específicos, con curiosidad o conflicto, distintos entre sí y aptos para 30-55 segundos.
Ejemplos del tono buscado: ${style.sampleTopics.join(' | ')}.
${instructions ? `Indicaciones del dueño: ${instructions}` : ''}
Escribe cada tema como un título corto en ${db.settings.language === 'es' ? 'español' : db.settings.language}.`;
  const out = await callParsed(TopicsZ, 'Eres estratega de contenido para YouTube Shorts.', user, 4000);
  return out.topics.slice(0, count);
}
