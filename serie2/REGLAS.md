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
