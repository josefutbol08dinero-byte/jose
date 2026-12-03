# Producción diaria de videos TikTok (7 al día, calidad alta, borradores)

Cuenta: TikTok Insights en Porter (`list_accounts connector=tiktok-insights`). Voz: **Nacho** (Speko, Inworld).
Rama de trabajo: `claude/exciting-cerf-8q55y5` (haz `git fetch origin claude/exciting-cerf-8q55y5 && git checkout claude/exciting-cerf-8q55y5`).
Motor: `videos/motor2d/` (lib.js, common.js, cine.js, align_auto.py, sfx.py, check.sh, stills.sh, make.sh). Ejemplo completo: `videos/gardner_v2/` (timeline.js = ~75 planos).

## Reglas
- NUNCA publicar en público sin que el usuario lo haya autorizado: por defecto `upload_to_draft=true`.
- Si el saldo de Speko (`credits_balance_get`) baja de $0.15, parar y avisar; no recargar nada.
- Nicho que funcionó: historia real con mito/giro (ej. "las zanahorias y el radar"). 45–75 s, gancho en la 1ª frase, cierre con pregunta concreta. Evitar repetir temas (revisa `videos/*/guion.txt` y `tiktok_insights.video_list`).
- Datos: solo hechos conocidos y verificables; si hay cifras inciertas, redáctalas con cautela y lístalas aparte para verificar. Marca `is_ai_generated=true` al publicar.

## Pasos por video (carpeta `videos/<slug>/`)
1. `guion.txt`: 120–190 palabras, un párrafo por línea (cada línea = una sección). Sin tildes raras en números: escribir las cifras con letras.
2. Voz: `audio_synthesize` con body `{"text": <guion>, "intent": {"language":"es-MX"}, "voice":"Nacho", "model":"inworld-tts-2", "constraints":{"allowedProviders":{"tts":["inworld"]}}}` (≤2000 caracteres por llamada; el resultado trae la ruta del .wav en `tool-results/mcp-Speko-blob-*.wav`, copiarla a `voz_raw.wav`). Renderizar cada pasaje UNA sola vez.
3. Quitar silencios: dejar máximo 0.2 s entre palabras (ver el script usado en gardner_v2: segmenta por RMS y recorta silencios largos) → `voz_original.wav`.
4. `python3 videos/motor2d/align_auto.py videos/<slug> 0` → genera `words.js` y `voz.wav`.
5. `timeline.js`: copiar el bloque de helpers (cop/guard/etc. si hacen falta) o usar solo `cine.js` + sets (`zGallery`, `zNight`, `zDesk`, `zCorridor`, `zBasement`, `zSide`) y primitivas de `lib.js`; crear escenas propias del tema. Un plano nuevo cada 1.5–3 s con `cut(tiempo, V(...), (lt,t)=>svg, grade, {lab:[texto,PILL.x,tiempo], rain, cctv})`, anclando con `at(párrafo,'palabra')`; cerrar con `finishCut([[párrafo,'palabra'],...])`. Cámara siempre en movimiento, primeros planos, nada estático.
6. `videos/motor2d/check.sh videos/<slug>` (debe decir `errores 0`) → `stills.sh videos/<slug> 0.5 "t1,t2,..."` y revisar las hojas en `$VIDEO_TMP` (default /tmp/vid) → `make.sh videos/<slug>`.
7. Comprimir: `ffmpeg -i <slug>.mp4 -c:v libx264 -preset slow -crf 25 -maxrate 4M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart <slug>_tiktok.mp4` (debe pesar <100 MB).
8. Subir: `prepare_upload purpose=public_url path=<slug>.mp4` y POST `{"params":{"content_base64":...}}` desde Python (host mcp.portermetrics.com ya permitido) → `asset_url`.
9. Publicar: `execute_action tiktok_insights.video_publish` con `account_id` de la cuenta, `video_url=asset_url`, `caption` (emoji + gancho + 2-3 viñetas + pregunta + hashtags), `upload_to_draft=true`, `is_ai_generated=true`. Verificar con `publish_status_get`.
10. `git add -A videos && git commit && git push` (los `.mp4` y `bundle.js` están en .gitignore salvo los ya existentes).

## Resumen final del día
Lista de videos: tema, enlace/estado del borrador, datos a verificar, saldo de Speko restante, métricas de la semana (`query_data` por video).
