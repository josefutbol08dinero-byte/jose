# Reglas del canal (videos de datos / historias para TikTok)

1. **Voz continua, sin pausas vacías.** Renderizar siempre con `VOICE_PAD=0 VOICE_DELAY=0`
   y recortar el silencio final de cada toma (`continuo.py`). Comprobar con
   `silencedetect` que no queda ningún silencio ≥ 0,25 s.
2. **Duración 1:00–1:10.** Si falta tiempo, alargar el guion con datos, nunca con silencio.
3. **Gancho visible desde el fotograma 0** (`RQ.FADE_IN = 0`).
4. **Personajes SIEMPRE DE FRENTE con el rostro visible** (`front.py`, estilo low-poly facetado):
   ojos, cejas, nariz y boca a la vista. Prohibido usar personajes de perfil o en 3/4
   (`chars.man` / `chars.head3q` quedan retirados para videos nuevos).
5. Solo voz (Fish Audio «Esqueleto voz»), sin música ni efectos. Subtítulos pequeños arriba.
6. Entrega: video + tabla de escenas + texto con hashtags + 3 ganchos + comentario fijado +
   notas (etiqueta de IA y matices de las cifras).

## Calidad de imagen (desde el video de la saliva)
- Renderizar SIEMPRE con `HQ=1`: 60 fps, salida 1080x1920, cámara bicúbica, enfoque (unsharp) y menos grano/bloom.
- Comando: `export VOICE_PAD=0 VOICE_DELAY=0 HQ=1 && python3 story.py render` (ya mezcla el audio en final.mp4 a crf 19).
- Subtítulos HQ: mismo tamaño, SIN fondo/cápsula detrás (el usuario no quiere esa "manchita"); solo texto Inter Bold con contorno fino y sombra suave; la palabra que se dice va en amarillo.
- Con HQ los fotogramas van a 60 fps (frame n = segundo × 60).
- Evitar fondos muy claros/blancos: en HQ se queman. Nada debe tapar la cara de los personajes.
