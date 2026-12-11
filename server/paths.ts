import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const DATA_DIR = path.join(ROOT, 'datos');
export const WORK_DIR = path.join(DATA_DIR, 'trabajo');
export const MUSIC_DIR = path.join(ROOT, 'musica');
export const DEFAULT_OUTPUT_DIR = path.join(ROOT, 'Salida');
export const DIST_DIR = path.join(ROOT, 'dist');

for (const d of [DATA_DIR, WORK_DIR, MUSIC_DIR]) fs.mkdirSync(d, { recursive: true });

export const PORT = Number(process.env.PORT || 4545);
export const BASE_URL = `http://localhost:${PORT}`;
