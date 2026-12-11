// Cola de producción: voz → render → paquete de publicación.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { bundle } from '@remotion/bundler';
import { renderMedia, selectComposition } from '@remotion/renderer';
import { db, updateVideo, type Video } from './db';
import { tts, wavDuration } from './fish';
import { BASE_URL, MUSIC_DIR, ROOT, WORK_DIR } from './paths';
import { wordTimings } from '../src/remotion/demo';
import { FPS, type RenderScene, type ShortProps } from '../src/remotion/types';

let serveUrlPromise: Promise<string> | null = null;
export const getServeUrl = () => {
  if (!serveUrlPromise) {
    serveUrlPromise = bundle({ entryPoint: path.join(ROOT, 'src', 'remotion', 'index.ts') }).catch((e) => {
      serveUrlPromise = null;
      throw e;
    });
  }
  return serveUrlPromise;
};

const browserOpts = () => ({
  browserExecutable: process.env.FABRICA_BROWSER || null,
  chromiumOptions: process.env.FABRICA_IGNORE_CERTS ? { ignoreCertificateErrors: true } : {},
});

const slug = (s: string) =>
  s
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .replace(/[^a-zA-Z0-9]+/g, '-')
    .replace(/^-|-$/g, '')
    .slice(0, 60) || 'video';

const today = () => new Date().toISOString().slice(0, 10);

const pickMusic = (styleId: string): string | null => {
  const exts = /\.(mp3|wav|m4a|aac|ogg)$/i;
  for (const dir of [path.join(MUSIC_DIR, styleId), MUSIC_DIR]) {
    if (!fs.existsSync(dir)) continue;
    const files = fs.readdirSync(dir).filter((f) => exts.test(f));
    if (files.length) {
      const f = files[Math.floor(Math.random() * files.length)];
      const rel = path.relative(MUSIC_DIR, path.join(dir, f)).split(path.sep).map(encodeURIComponent).join('/');
      return `${BASE_URL}/musica/${rel}`;
    }
  }
  return null;
};

async function produce(v: Video) {
  const script = v.script;
  if (!script) throw new Error('El video no tiene guion.');
  const work = path.join(WORK_DIR, v.id);
  fs.mkdirSync(work, { recursive: true });

  // 1) Voz por escena
  updateVideo(v, { status: 'voz', step: 'Generando voz', progress: 0 });
  const scenes: RenderScene[] = [];
  for (let i = 0; i < script.scenes.length; i++) {
    const sc = script.scenes[i];
    const file = path.join(work, `escena-${i}.wav`);
    let buf: Buffer;
    if (fs.existsSync(file) && fs.statSync(file).size > 1000) buf = fs.readFileSync(file);
    else {
      buf = await tts(sc.narration, v.voiceId);
      fs.writeFileSync(file, buf);
    }
    const seconds = wavDuration(buf) || sc.narration.split(/\s+/).length / 2.6;
    const lead = 3;
    const tail = 9; // respiro al final de cada escena
    const durationInFrames = Math.max(45, Math.ceil(seconds * FPS) + lead + tail);
    scenes.push({
      narration: sc.narration,
      block: sc.block,
      audioUrl: `${BASE_URL}/trabajo/${v.id}/escena-${i}.wav`,
      durationInFrames,
      words: wordTimings(sc.narration, durationInFrames, lead, tail),
    });
    updateVideo(v, { progress: Math.round(((i + 1) / script.scenes.length) * 100), step: `Voz ${i + 1}/${script.scenes.length}` });
  }

  // 2) Render
  updateVideo(v, { status: 'renderizando', step: 'Preparando render', progress: 0 });
  const serveUrl = await getServeUrl();
  const inputProps: ShortProps = {
    styleId: v.styleId,
    scenes,
    musicUrl: pickMusic(v.styleId),
    musicVolume: db.settings.musicVolume,
    showCaptions: db.settings.showCaptions,
  };
  const composition = await selectComposition({ serveUrl, id: 'Short', inputProps, ...browserOpts() });
  const outDir = path.join(db.settings.outputDir, today(), `${slug(script.title)}-${v.id.slice(0, 4)}`);
  fs.mkdirSync(outDir, { recursive: true });
  const outFile = path.join(outDir, 'video.mp4');
  await renderMedia({
    composition,
    serveUrl,
    codec: 'h264',
    outputLocation: outFile,
    inputProps,
    concurrency: db.settings.renderConcurrency || Math.max(1, Math.floor(os.cpus().length / 2)),
    ...browserOpts(),
    onProgress: ({ progress }) => {
      const p = Math.round(progress * 100);
      if (p !== v.progress) updateVideo(v, { progress: p, step: `Renderizando ${p}%` });
    },
  });

  // 3) Paquete de publicación
  const txt = `TÍTULO\n${script.title}\n\nDESCRIPCIÓN\n${script.description}\n\n${script.hashtags.join(' ')}\n\nGUION\n${script.scenes
    .map((s, i) => `${i + 1}. ${s.narration}`)
    .join('\n')}\n`;
  fs.writeFileSync(path.join(outDir, 'publicacion.txt'), txt, 'utf8');
  updateVideo(v, { status: 'listo', step: 'Listo', progress: 100, outputDir: outDir, error: null });
}

let running = false;
export const pipelineState = { current: null as string | null };

async function tick() {
  if (running) return;
  const next = db.videos.find((v) => v.status === 'aprobado');
  if (!next) return;
  running = true;
  pipelineState.current = next.id;
  try {
    await produce(next);
  } catch (e) {
    console.error('Error produciendo', next.id, e);
    updateVideo(next, { status: 'error', error: e instanceof Error ? e.message : String(e), step: 'Error' });
  } finally {
    running = false;
    pipelineState.current = null;
  }
}

export const startPipeline = () => {
  setInterval(() => void tick(), 2000);
};
