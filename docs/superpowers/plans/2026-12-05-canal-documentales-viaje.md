# Canal automatizado de documentales de viaje: plan de implementación

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Un programa que, ejecutado por calendario, produce y sube como privado un documental de viaje en español de 20 a 25 minutos.

**Architecture:** Paquete Python `canal` con un módulo por etapa (tema, guion, voz, video de archivo, montaje, metadatos, subida) y un `pipeline.run_once` que las encadena. Cada etapa recibe y devuelve tipos simples definidos en este plan, y los servicios externos se inyectan para poder probar sin red.

**Tech Stack:** Python 3.12, pytest, `anthropic` (guion), Fish Audio vía `requests` (voz), Pexels API (video), ffmpeg (montaje), Pillow (miniatura), `google-api-python-client` (subida), GitHub Actions (calendario).

**Spec:** `docs/superpowers/specs/2026-12-05-canal-documentales-viaje-design.md`

## Global Constraints

- Idioma de guion, voz, título y descripción: español.
- Duración final del video: de 1200 a 1500 segundos (20 a 25 min); guion de 3000 a 3700 palabras.
- Voz: **Fish Audio** (`https://api.fish.audio`). No usar ElevenLabs ni otro proveedor de voz.
- Voz de narrador neutra; prohibido usar voces de personajes o personas reales.
- Video y música solo con licencia comercial; guardar el origen de cada clip.
- Nada de contenido reutilizado de otros canales.
- Los videos se suben con `privacyStatus="private"` durante el primer mes.
- Títulos sin superlativos de peligro ("el país más peligroso…").
- Ninguna clave en el repositorio ni en logs; se leen de variables de entorno: `ANTHROPIC_API_KEY`, `FISH_API_KEY`, `PEXELS_API_KEY`, `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`.

## Review Focus

1. Guion fuera de 3000–3700 palabras: se rechaza y se regenera (máx. 3 intentos), nunca se avanza.
2. Fish Audio rechaza o corta textos largos: el texto se parte en tramos por oración y se une el audio; un tramo vacío no se envía.
3. Pexels no devuelve clips para una escena: se usa una búsqueda de respaldo, y si aun así no hay, falla con mensaje claro (no video negro).
4. El mismo tema no se publica dos veces, y si la subida falla el tema no queda marcado como hecho.
5. Duración final del video fuera de 1200–1500 s: no se sube y se informa.

---

### Task 1: Esqueleto y configuración

**Files:**
- Create: `pyproject.toml`, `src/canal/__init__.py`, `src/canal/config.py`, `tests/test_config.py`

**Interfaces:**
- Produces: `config.MIN_SECONDS = 1200`, `config.MAX_SECONDS = 1500`, `config.MIN_WORDS = 3000`, `config.MAX_WORDS = 3700`, `config.get_secret(name: str) -> str` (lanza `RuntimeError` con el nombre de la variable, nunca su valor, si falta).

- [ ] **Step 1: Escribir tests** `test_get_secret_missing_raises_naming_variable` (monkeypatch sin `FISH_API_KEY`; el mensaje contiene `"FISH_API_KEY"`) y `test_constants` (los cinco valores de arriba).
- [ ] **Step 2: Ejecutar** `pytest tests/test_config.py -v`; esperado: FAIL (módulo inexistente).
- [ ] **Step 3: Implementar** `config.py` y `pyproject.toml` con las dependencias del Tech Stack y `pytest` en extras `dev`.
- [ ] **Step 4: Ejecutar** `pytest tests/test_config.py -v`; esperado: PASS.
- [ ] **Step 5: Commit** `feat: project skeleton and config`.

### Task 2: Cola de temas

**Files:**
- Create: `src/canal/topics.py`, `topics.yaml`, `tests/test_topics.py`

**Interfaces:**
- Produces: `@dataclass Topic(slug: str, country: str, angle: str)`; `next_topic(path: Path) -> Topic | None`; `mark_done(path: Path, slug: str) -> None`. Estado en `state.json` junto a `topics.yaml` (lista de slugs hechos).

- [ ] **Step 1: Tests:** `test_next_topic_skips_done` (con dos temas y uno hecho devuelve el otro), `test_next_topic_none_when_exhausted`, `test_mark_done_is_idempotent` (marcar dos veces no duplica).
- [ ] **Step 2: Ejecutar** `pytest tests/test_topics.py -v`; esperado: FAIL.
- [ ] **Step 3: Implementar** `topics.py` con PyYAML. Sembrar `topics.yaml` con 20 temas (país + ángulo) tomados de los patrones del spec: Nepal, Finlandia, Escocia, Alaska, Perú, Japón, Chile, Islandia, Noruega, Marruecos, Vietnam, Nueva Zelanda, Patagonia, Croacia, Portugal, Turquía, Mongolia, Cáucaso, Irlanda, Australia.
- [ ] **Step 4: Ejecutar** los tests; esperado: PASS.
- [ ] **Step 5: Commit** `feat: topic queue with idempotent state`.

### Task 3: Guion

**Files:**
- Create: `src/canal/script.py`, `tests/test_script.py`

**Interfaces:**
- Consumes: `Topic` (Task 2), `config.MIN_WORDS/MAX_WORDS`.
- Produces: `@dataclass Scene(text: str, search_query: str)`; `@dataclass Script(title: str, scenes: list[Scene])` con propiedad `narration -> str` (texto unido) y `word_count -> int`; `generate_script(topic: Topic, llm: Callable[[str], str]) -> Script`. `llm` recibe el prompt y devuelve JSON con `title` y `scenes`. Lanza `ScriptError` tras 3 intentos fuera de rango.

- [ ] **Step 1: Tests:** `test_generate_script_accepts_valid_length` (llm falso devuelve 3300 palabras en 10 escenas; el resultado tiene 10 escenas), `test_generate_script_retries_then_raises` (llm falso devuelve 500 palabras siempre; llamado 3 veces y lanza `ScriptError`), `test_title_has_no_danger_superlatives` (un título con "más peligroso" se rechaza como inválido y cuenta como intento fallido).
- [ ] **Step 2: Ejecutar** `pytest tests/test_script.py -v`; esperado: FAIL.
- [ ] **Step 3: Implementar** `generate_script`. El prompt pide: español neutro, hechos verificables sin inventar cifras, estructura en capítulos, una `search_query` en inglés por escena para Pexels. Función `anthropic_llm(prompt) -> str` aparte que usa el SDK `anthropic` y `claude-sonnet-5-5`.
- [ ] **Step 4: Ejecutar** los tests; esperado: PASS.
- [ ] **Step 5: Commit** `feat: script generation with length validation`.

### Task 4: Voz con Fish Audio

**Files:**
- Create: `src/canal/voice.py`, `tests/test_voice.py`

**Interfaces:**
- Consumes: `Script.scenes`.
- Produces: `split_chunks(text: str, max_chars: int = 1000) -> list[str]` (corta por oraciones, nunca devuelve tramos vacíos); `synthesize(scenes: list[Scene], voice_id: str, out_dir: Path, post: Callable[..., bytes] = fish_post) -> list[Path]` (un `.mp3` por escena, en orden); `fish_post(text: str, voice_id: str) -> bytes`.

- [ ] **Step 1: Tests:** `test_split_chunks_respects_limit_and_sentences`, `test_split_chunks_drops_empty`, `test_synthesize_returns_one_file_per_scene_in_order` (con `post` falso que devuelve bytes distintos por texto).
- [ ] **Step 2: Ejecutar** `pytest tests/test_voice.py -v`; esperado: FAIL.
- [ ] **Step 3: Implementar.** `fish_post` hace `POST https://api.fish.audio/v1/tts` con `reference_id=voice_id`, formato mp3 y la clave `FISH_API_KEY`. Confirmar el contrato exacto con una llamada real corta antes de dar la tarea por cerrada (en esta sesión la clave la inyecta el proxy; en CI viene de `FISH_API_KEY`). `voice_id` se lee de `FISH_VOICE_ID`; elegir una voz de narración neutra de `GET /model?language=es` y registrarla en el README, nunca una voz de personaje.
- [ ] **Step 4: Ejecutar** los tests; esperado: PASS.
- [ ] **Step 5: Commit** `feat: Fish Audio narration`.

### Task 5: Video de archivo

**Files:**
- Create: `src/canal/footage.py`, `tests/test_footage.py`

**Interfaces:**
- Produces: `@dataclass Clip(path: Path, source_url: str, license: str)`; `fetch_clip(query: str, out_dir: Path, search: Callable[[str], list[dict]] = pexels_search) -> Clip`. Lanza `FootageError` si ni la consulta ni el respaldo (`"landscape nature aerial"`) devuelven resultados.

- [ ] **Step 1: Tests:** `test_fetch_clip_uses_first_result`, `test_fetch_clip_falls_back_when_empty` (primera búsqueda vacía, el respaldo devuelve un clip), `test_fetch_clip_raises_when_no_results_anywhere`, `test_clip_records_source_and_license`.
- [ ] **Step 2: Ejecutar** `pytest tests/test_footage.py -v`; esperado: FAIL.
- [ ] **Step 3: Implementar** con la API de videos de Pexels (`Authorization: PEXELS_API_KEY`), preferir resolución ≥ 1920 de ancho; `license="Pexels License"`.
- [ ] **Step 4: Ejecutar** los tests; esperado: PASS.
- [ ] **Step 5: Commit** `feat: licensed stock footage fetch`.

### Task 6: Montaje

**Files:**
- Create: `src/canal/render.py`, `tests/test_render.py`

**Interfaces:**
- Consumes: audios (Task 4) y `Clip` (Task 5), uno por escena.
- Produces: `render_video(audio_files: list[Path], clips: list[Clip], music: Path | None, out: Path) -> Path`; `probe_duration(path: Path) -> float`; `check_duration(seconds: float) -> None` (lanza `DurationError` fuera de 1200–1500).

- [ ] **Step 1: Tests:** `test_check_duration_bounds` (1199 y 1501 fallan; 1200 y 1500 pasan), `test_render_video_matches_audio_length` (generar con ffmpeg un audio de 3 s y un clip de 1 s, renderizar y comprobar que `probe_duration` ≈ 3 s ±0.5; marcar `skipif` si no hay ffmpeg).
- [ ] **Step 2: Ejecutar** `pytest tests/test_render.py -v`; esperado: FAIL.
- [ ] **Step 3: Implementar** con `ffmpeg` por `subprocess`: por escena, ajustar el clip a la duración de su audio (repetir o recortar), escalar a 1920x1080, concatenar, mezclar música a -20 dB bajo la voz.
- [ ] **Step 4: Ejecutar** los tests; esperado: PASS.
- [ ] **Step 5: Commit** `feat: ffmpeg rendering with duration check`.

### Task 7: Metadatos y miniatura

**Files:**
- Create: `src/canal/metadata.py`, `tests/test_metadata.py`

**Interfaces:**
- Produces: `@dataclass Metadata(title: str, description: str, tags: list[str])`; `build_metadata(script: Script, clips: list[Clip]) -> Metadata` (la descripción incluye capítulos con tiempos y créditos de cada clip desde `source_url`; título ≤ 100 caracteres); `make_thumbnail(frame: Path, title: str, out: Path) -> Path` (1280x720, JPG < 2 MB).

- [ ] **Step 1: Tests:** `test_title_max_100_chars`, `test_description_lists_credits_for_every_clip`, `test_thumbnail_dimensions_and_size`.
- [ ] **Step 2: Ejecutar** `pytest tests/test_metadata.py -v`; esperado: FAIL.
- [ ] **Step 3: Implementar** con Pillow para la miniatura.
- [ ] **Step 4: Ejecutar** los tests; esperado: PASS.
- [ ] **Step 5: Commit** `feat: metadata and thumbnail`.

### Task 8: Subida a YouTube

**Files:**
- Create: `src/canal/upload.py`, `tests/test_upload.py`

**Interfaces:**
- Consumes: `Metadata` (Task 7).
- Produces: `upload_private(video: Path, thumb: Path, meta: Metadata, client=None) -> str` (devuelve el `videoId`). Siempre `privacyStatus="private"` y `selfDeclaredMadeForKids=False`; declara contenido sintético.

- [ ] **Step 1: Tests** con cliente falso: `test_upload_is_always_private`, `test_upload_sets_thumbnail`, `test_upload_failure_propagates` (el error del cliente sube sin ser tragado).
- [ ] **Step 2: Ejecutar** `pytest tests/test_upload.py -v`; esperado: FAIL.
- [ ] **Step 3: Implementar** con `videos.insert` y `thumbnails.set` de YouTube Data API v3 usando el refresh token de las variables de entorno.
- [ ] **Step 4: Ejecutar** los tests; esperado: PASS.
- [ ] **Step 5: Commit** `feat: private YouTube upload`.

### Task 9: Orquestación, calendario y documentación

**Files:**
- Create: `src/canal/pipeline.py`, `src/canal/__main__.py`, `.github/workflows/publish.yml`, `tests/test_pipeline.py`
- Modify: `README.md`

**Interfaces:**
- Consumes: todas las tareas anteriores.
- Produces: `run_once(deps: Deps, dry_run: bool = False) -> str | None` (`videoId`, o `None` si no hay temas); `Deps` agrupa las funciones de cada etapa para inyectar falsos. CLI: `python -m canal [--dry-run]`.

- [ ] **Step 1: Tests:** `test_run_once_marks_topic_done_only_after_upload`, `test_run_once_failure_leaves_topic_pending` (la subida lanza error; `state.json` no cambia), `test_run_once_none_when_no_topics`, `test_run_once_rejects_bad_duration` (render con 1800 s; no se sube).
- [ ] **Step 2: Ejecutar** `pytest tests/test_pipeline.py -v`; esperado: FAIL.
- [ ] **Step 3: Implementar** `run_once`; con `dry_run=True` se detiene antes de subir y deja el MP4 en `out/`.
- [ ] **Step 4: Ejecutar** `pytest -v`; esperado: todo PASS.
- [ ] **Step 5: Crear** `publish.yml` con cron martes, jueves y sábado (14:00 UTC) y `workflow_dispatch`, que instala ffmpeg, ejecuta `python -m canal` y toma las seis claves de GitHub Secrets. Documentar en el README las claves, cómo autorizar YouTube y cómo cambiar a público tras el primer mes.
- [ ] **Step 6: Prueba real:** `python -m canal --dry-run` con las claves; esperado: un MP4 de 20 a 25 min en `out/`. Revisarlo antes de activar el calendario.
- [ ] **Step 7: Commit** `feat: pipeline, schedule and docs`.
