// Servidor del panel: API + archivos + interfaz web.
import { exec } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import express, { type NextFunction, type Request, type Response } from 'express';
import { STYLES, getStyle } from '../src/remotion/styles';
import { generateScripts, rewriteScript, suggestTopics } from './claude';
import { db, id, now, publicSettings, save, updateVideo, type Batch, type Script, type Video } from './db';
import { suggestVoices, tts } from './fish';
import { BASE_URL, DIST_DIR, MUSIC_DIR, PORT, WORK_DIR } from './paths';
import { getServeUrl, pipelineState, startPipeline } from './pipeline';

const app = express();
app.use(express.json({ limit: '2mb' }));

type H = (req: Request, res: Response) => Promise<unknown> | unknown;
const wrap = (fn: H) => (req: Request, res: Response, next: NextFunction) => {
  Promise.resolve(fn(req, res)).catch(next);
};
const findVideo = (vid: string) => {
  const v = db.videos.find((x) => x.id === vid);
  if (!v) throw Object.assign(new Error('Video no encontrado'), { status: 404 });
  return v;
};

// ---------- estilos y ajustes ----------
app.get('/api/styles', (_req, res) => res.json(STYLES));

app.get('/api/settings', (_req, res) => res.json(publicSettings()));
app.put(
  '/api/settings',
  wrap((req, res) => {
    const b = req.body as Record<string, unknown>;
    const s = db.settings;
    if (typeof b.anthropicKey === 'string' && !b.anthropicKey.startsWith('••••')) s.anthropicKey = b.anthropicKey.trim();
    if (typeof b.fishKey === 'string' && !b.fishKey.startsWith('••••')) s.fishKey = b.fishKey.trim();
    if (typeof b.claudeModel === 'string') s.claudeModel = b.claudeModel;
    if (b.claudeEffort === 'low' || b.claudeEffort === 'medium' || b.claudeEffort === 'high') s.claudeEffort = b.claudeEffort;
    if (typeof b.fishModel === 'string') s.fishModel = b.fishModel;
    if (typeof b.language === 'string') s.language = b.language;
    if (typeof b.outputDir === 'string' && b.outputDir.trim()) s.outputDir = b.outputDir.trim();
    if (b.renderConcurrency === null || typeof b.renderConcurrency === 'number') s.renderConcurrency = b.renderConcurrency as number | null;
    if (typeof b.musicVolume === 'number') s.musicVolume = Math.min(1, Math.max(0, b.musicVolume));
    if (typeof b.showCaptions === 'boolean') s.showCaptions = b.showCaptions;
    save();
    res.json(publicSettings());
  }),
);

// ---------- estado ----------
app.get('/api/state', (_req, res) =>
  res.json({
    batches: [...db.batches].reverse(),
    videos: [...db.videos].reverse(),
    current: pipelineState.current,
    favorites: db.favorites,
    defaultVoiceByStyle: db.settings.defaultVoiceByStyle,
  }),
);

// ---------- voces ----------
app.get(
  '/api/voices',
  wrap(async (req, res) => {
    const style = req.query.styleId ? getStyle(String(req.query.styleId)) : null;
    res.json(await suggestVoices(style, String(req.query.q ?? ''), 8));
  }),
);

app.post(
  '/api/voices/preview',
  wrap(async (req, res) => {
    const { voiceId, text } = req.body as { voiceId: string; text: string };
    const dir = path.join(WORK_DIR, 'muestras');
    fs.mkdirSync(dir, { recursive: true });
    const name = `${voiceId}-${Date.now()}.wav`;
    fs.writeFileSync(path.join(dir, name), await tts(String(text).slice(0, 300), voiceId));
    res.json({ url: `/trabajo/muestras/${name}` });
  }),
);

app.post(
  '/api/favorites',
  wrap((req, res) => {
    const { id: vid, name, styleId, sampleUrl, makeDefault } = req.body as {
      id: string;
      name: string;
      styleId?: string;
      sampleUrl?: string;
      makeDefault?: boolean;
    };
    let f = db.favorites.find((x) => x.id === vid);
    if (!f) {
      f = { id: vid, name, styleIds: [], sampleUrl: sampleUrl ?? null };
      db.favorites.push(f);
    }
    if (styleId && !f.styleIds.includes(styleId)) f.styleIds.push(styleId);
    if (styleId && makeDefault) db.settings.defaultVoiceByStyle[styleId] = { id: vid, name };
    save();
    res.json(db.favorites);
  }),
);
app.delete('/api/favorites/:id', (req, res) => {
  db.favorites = db.favorites.filter((f) => f.id !== req.params.id);
  for (const [k, v] of Object.entries(db.settings.defaultVoiceByStyle)) if (v.id === req.params.id) delete db.settings.defaultVoiceByStyle[k];
  save();
  res.json(db.favorites);
});

// ---------- temas y tandas ----------
app.post(
  '/api/topics',
  wrap(async (req, res) => {
    const { styleId, count, instructions } = req.body as { styleId: string; count: number; instructions?: string };
    res.json(await suggestTopics(getStyle(styleId), Math.min(20, Math.max(1, count || 10)), instructions ?? ''));
  }),
);

const runBatch = async (batch: Batch, videos: Video[]) => {
  try {
    await generateScripts(getStyle(batch.styleId), batch.instructions, batch.topics, (topic, script) => {
      const v = videos.find((x) => x.topic === topic && x.status === 'generando') ?? videos.find((x) => x.status === 'generando');
      if (!v) return;
      const { topic: _t, ...clean } = script;
      void _t;
      updateVideo(v, {
        script: clean,
        status: batch.autoApprove ? 'aprobado' : 'pendiente',
        step: batch.autoApprove ? 'En cola' : 'Esperando aprobación',
      });
    });
    batch.status = 'listo';
  } catch (e) {
    batch.status = 'error';
    batch.error = e instanceof Error ? e.message : String(e);
  }
  for (const v of videos)
    if (v.status === 'generando') updateVideo(v, { status: 'error', error: batch.error ?? 'No se generó el guion.', step: 'Error' });
  save();
};

app.post(
  '/api/batches',
  wrap((req, res) => {
    const b = req.body as Partial<Batch>;
    const topics = (b.topics ?? []).map((t) => String(t).trim()).filter(Boolean).slice(0, 30);
    if (!topics.length) return res.status(400).json({ error: 'Escribe al menos un tema.' });
    if (!b.styleId || !b.voiceId) return res.status(400).json({ error: 'Elige un nicho y una voz.' });
    const batch: Batch = {
      id: id(),
      styleId: b.styleId,
      voiceId: b.voiceId,
      voiceName: b.voiceName ?? '',
      instructions: b.instructions ?? '',
      topics,
      autoApprove: !!b.autoApprove,
      status: 'generando',
      error: null,
      createdAt: now(),
    };
    db.batches.push(batch);
    const videos: Video[] = topics.map((topic) => ({
      id: id(),
      batchId: batch.id,
      styleId: batch.styleId,
      voiceId: batch.voiceId,
      voiceName: batch.voiceName,
      topic,
      script: null,
      status: 'generando',
      progress: 0,
      step: 'Escribiendo guion',
      error: null,
      outputDir: null,
      createdAt: now(),
      updatedAt: now(),
    }));
    db.videos.push(...videos);
    save();
    void runBatch(batch, videos);
    res.json(batch);
  }),
);

// ---------- acciones sobre videos ----------
app.post(
  '/api/videos/approve-all',
  wrap((req, res) => {
    const { batchId } = req.body as { batchId?: string };
    for (const v of db.videos)
      if (v.status === 'pendiente' && (!batchId || v.batchId === batchId)) updateVideo(v, { status: 'aprobado', step: 'En cola' });
    res.json({ ok: true });
  }),
);
app.post(
  '/api/videos/:id/approve',
  wrap((req, res) => {
    const v = findVideo(req.params.id);
    if (!v.script) throw new Error('Este video aún no tiene guion.');
    updateVideo(v, { status: 'aprobado', step: 'En cola', error: null, progress: 0 });
    res.json(v);
  }),
);
app.post(
  '/api/videos/:id/discard',
  wrap((req, res) => {
    const v = findVideo(req.params.id);
    updateVideo(v, { status: 'descartado', step: 'Descartado' });
    res.json(v);
  }),
);
app.post(
  '/api/videos/:id/retry',
  wrap((req, res) => {
    const v = findVideo(req.params.id);
    if (!v.script) throw new Error('Este video no tiene guion: pide reescribirlo.');
    updateVideo(v, { status: 'aprobado', step: 'En cola', error: null, progress: 0 });
    res.json(v);
  }),
);
app.put(
  '/api/videos/:id/script',
  wrap((req, res) => {
    const v = findVideo(req.params.id);
    const script = (req.body as { script: Script }).script;
    if (!script?.scenes?.length) throw new Error('Guion vacío.');
    fs.rmSync(path.join(WORK_DIR, v.id), { recursive: true, force: true }); // la voz debe regenerarse
    updateVideo(v, { script, status: v.status === 'listo' || v.status === 'error' ? 'pendiente' : v.status });
    res.json(v);
  }),
);
app.post(
  '/api/videos/:id/voice',
  wrap((req, res) => {
    const v = findVideo(req.params.id);
    const { voiceId, voiceName } = req.body as { voiceId: string; voiceName: string };
    fs.rmSync(path.join(WORK_DIR, v.id), { recursive: true, force: true });
    updateVideo(v, { voiceId, voiceName });
    res.json(v);
  }),
);
app.post(
  '/api/videos/:id/rewrite',
  wrap(async (req, res) => {
    const v = findVideo(req.params.id);
    const { comment } = req.body as { comment?: string };
    const prev = v.status;
    updateVideo(v, { status: 'generando', step: 'Reescribiendo guion', error: null });
    try {
      const script = await rewriteScript(getStyle(v.styleId), v.topic, v.script, comment ?? '');
      fs.rmSync(path.join(WORK_DIR, v.id), { recursive: true, force: true });
      updateVideo(v, { script, status: 'pendiente', step: 'Esperando aprobación' });
    } catch (e) {
      updateVideo(v, { status: prev === 'generando' ? 'error' : prev, error: e instanceof Error ? e.message : String(e) });
      throw e;
    }
    res.json(v);
  }),
);
app.delete('/api/videos/:id', (req, res) => {
  const v = db.videos.find((x) => x.id === req.params.id);
  if (v && pipelineState.current !== v.id) {
    db.videos = db.videos.filter((x) => x.id !== v.id);
    fs.rmSync(path.join(WORK_DIR, v.id), { recursive: true, force: true });
    save();
  }
  res.json({ ok: true });
});
app.post(
  '/api/videos/:id/open',
  wrap((req, res) => {
    const v = findVideo(req.params.id);
    if (!v.outputDir) throw new Error('El video todavía no está listo.');
    const cmd =
      process.platform === 'win32' ? `explorer "${v.outputDir}"` : process.platform === 'darwin' ? `open "${v.outputDir}"` : `xdg-open "${v.outputDir}"`;
    exec(cmd);
    res.json({ ok: true });
  }),
);
app.get('/api/videos/:id/file/:name', (req, res) => {
  const v = db.videos.find((x) => x.id === req.params.id);
  const name = req.params.name;
  if (!v?.outputDir || !['video.mp4', 'publicacion.txt'].includes(name)) return res.status(404).end();
  const f = path.join(v.outputDir, name);
  if (!fs.existsSync(f)) return res.status(404).end();
  if (req.query.download) res.download(f, `${v.script?.title ?? 'video'}${path.extname(name)}`);
  else res.sendFile(f);
});

// ---------- archivos ----------
app.use('/trabajo', express.static(WORK_DIR));
app.use('/musica', express.static(MUSIC_DIR));
app.use(express.static(DIST_DIR));
app.get(/^\/(?!api|trabajo|musica).*/, (_req, res) => {
  const index = path.join(DIST_DIR, 'index.html');
  if (fs.existsSync(index)) res.sendFile(index);
  else res.status(503).send('Falta compilar la interfaz: ejecuta "npm run build".');
});

app.use((err: Error & { status?: number }, _req: Request, res: Response, _next: NextFunction) => {
  void _next;
  console.error(err.message);
  res.status(err.status ?? 500).json({ error: err.message });
});

app.listen(PORT, () => {
  console.log(`\n  🎬 Fábrica de Videos lista en ${BASE_URL}\n`);
  startPipeline();
  // Prepara el empaquetado de Remotion en segundo plano para que el primer render sea rápido.
  getServeUrl().catch((e) => console.error('No se pudo preparar Remotion:', e));
  if (process.env.FABRICA_OPEN !== '0' && process.platform === 'win32') exec(`start "" "${BASE_URL}"`);
});
