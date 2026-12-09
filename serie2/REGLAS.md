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

## Rendimiento (desde el video de la humanidad, tras revisar las vistas)
- Datos del perfil: lo que más funciona es "toda la humanidad + algo absurdo/asqueroso" (saliva 5.858, caca 1.431, coches 1.479). Los de 1:26-1:30 rinden peor.
- Duración objetivo: ~60-65 s. Voz más rápida: `SPEED=1.12 python3 ../fish_voice_fast.py` (prosody de Fish).
- La 1.ª frase es una afirmación impactante, no "¿Qué pasaría si...?". Gancho visual fuerte en el fotograma 0 con texto cinético (`kin`).
- Un corte o cambio visual cada ~2 s; "giros" en el guion ("pero espera", "lo más inquietante") y final con dato que deje pensando.
- Cámara: `dof=` en las tomas (fondo desenfocado = profundidad), kick/punch en los golpes, rótulos sincronizados con la palabra.

## Estilo desde dic 2026 (vídeo de referencia del usuario)
- Subtítulos `subs_cf.py` (por defecto en kit.py, `SUB_STYLE=cf`): arriba (17 % de la altura), sin fondo, Poppins,
  palabras que aparecen al decirse, palabra actual en negrita blanca, anteriores en gris claro, números y palabras clave en negrita.
  Fuentes en `serie2/fonts/` (Poppins, licencia OFL).
- Visuales: el usuario eligió NO usar IA de imágenes (Runway). Todo con código: motor `r3d.py` (ilustración 3D:
  piezas infladas, luz principal cálida, contorno azul, brillo, oclusión y sombreado pintado). Etiquetas tipo cristal (`chip`).
  Sprites cacheados en `<video>/cache/`.
- PROHIBIDO (el usuario lo odia): fondos lisos / azul marino / bokeh sin lógica y personajes a medias (bustos).
  OBLIGATORIO (aprobado en 'millones'): cada escena es un ESCENARIO ILUSTRADO COMPLETO (`env2d.py`: calle, mansión,
  aeropuerto, puerto, garaje, ático, banco, ciudad de día, playa...) con el personaje de CUERPO ENTERO de frente
  (`r3dchar.person`), objetos 3D (`props3d.py`: jet, yate, helicóptero, coches) y textos con `fxkit`.
- Voz (desde vídeo insomnio): "NANDEZ ESPAÑOL" 6af8a8e604ba467b9af5c23f83b9cbdc, `SPEED=1.05 python3 ../fish_voice_fast.py`
  (es la más parecida a la referencia; la voz exacta del creador de referencia no está en Fish Audio).
