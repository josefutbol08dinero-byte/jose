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

## ESTILO NUEVO 3D BLOQUES (desde "Google en venta", dic 2026) — sustituye a todo lo anterior
Basado en los 4 vídeos de referencia del usuario (canal tipo "Empty"):
- **Motor:** `blk3d.py` (Blender bpy + Cycles CPU, 540x960, 12 muestras, denoise) → `comp.py` escala a 1080x1920 a 30 fps.
  Una toma = un proceso (`python3 shots.py N`), fotogramas en `frames/sNN/` (ignorados en git). ~5 s/fotograma.
- **Personajes:** bloques tipo juguete (`B.person`), de frente o en 3/4 suave, con cejas/boca (`B.mood`), poses (`B.pose`), `idle`, `hop`, `walk`.
- **Escenarios:** escenario rojo con telón + focos y haces de luz (`stage`), habitaciones, ciudad, globo low-poly. Utilería 3D (monedas, billetes, sacos, móviles con pantalla PIL).
- **Cámara SIEMPRE en movimiento** (`B.cam_path` en cada toma) y cambio de toma cada 1,3–2,5 s; en tomas >2,6 s, punch-in a mitad (comp.py).
- **Cabecera arriba** (cuadro rojo/negro alterno, Poppins 800 blanco en mayúsculas) que resume cada frase.
- **Subtítulos a media pantalla (y≈0,59):** trozos de 2–4 palabras, palabra actual blanca grande con contorno negro, dichas en gris; no se muestran las futuras.
- **Stickers** (píldoras de color giradas, y≈0,75) en la palabra clave con pop elástico. Flash blanco de 2 fotogramas en cada corte.
- **Guion tipo historia:** frase 1 = gancho con hecho sorprendente + conflicto ("estuvo en venta y nadie lo quiso"), luego "por qué", giro, cifra fuerte y pregunta final para comentarios. ~45 s.
- **Voz:** Fish Audio «Esqueleto voz» `a335d470fff248e8890dce6550a2874b`, `SPEED=1.1` (la más parecida a la de las referencias).

## ESTILO APROBADO (dic 2026): caricatura 3D tipo película animada con IA + montaje propio — sustituye al de bloques
- El usuario aprobó este estilo ("Epa sí ese estilo perfecto"). Los bloques de `blk3d.py` NO gustaron ("nada parecido").
- Escenas: imágenes 9:16 generadas en Runway (nano-banana-2.1, 1K, ~4 créditos c/u; plan gratis = solo imágenes).
  Prompt base: "Stylized 3D animated family movie still ... big expressive eyes, rounded soft features, soft global illumination, rich warm colors, cinematic lighting ... no logos".
  Personaje recurrente: generarlo primero y pasar su taskId como `referenceImages` (tag) en las demás escenas para que sea igual.
- Una imagen por toma (~20 por video), guardadas como `ai/sNN.png`; `ai/focus.json` = centro de las caras.
- Montaje: `python3 comp_ai.py` → 2–3 "planos" por imagen (general con empuje, medio con paneo, primer plano), cámara en mano suave,
  flash en cada corte, cabecera roja/negra arriba, subtítulos a media pantalla, stickers. 1080x1920 30 fps. Tarda ~3 min.
