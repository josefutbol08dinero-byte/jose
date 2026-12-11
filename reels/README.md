# Motor de reels cristianos (generados con código)

Genera reels verticales 1080x1920 sin costo: escenas animadas con shaders WebGL,
texto animado palabra por palabra, narración con la voz **Valentino Narración Bíblica**
(Fish Audio, modelo gratuito) y música ambiental sintetizada.

## Uso

```bash
npm install
node engine/render.js guiones/01-solo.json salida/01-solo.mp4   # un reel
./render-todos.sh                                              # todos los guiones sin video
node engine/stills.js guiones/01-solo.json /tmp/fotos 2 6 12    # fotos para revisar rápido
```

Cada reel deja `salida/NOMBRE.mp4` y `salida/NOMBRE.txt` (descripción + hashtags para TikTok).

## Formato de un guion

```json
{
  "scene": "amanecer | tormenta | noche | apocalipsis",
  "seed": 1.3,
  "beats": [
    { "style": "hook",  "text": "Si hoy te sientes *solo*… no pases este video" },
    { "style": "body",  "text": "Hay batallas que nadie ve." },
    { "style": "verse", "text": "No temas, porque yo estoy contigo", "ref": "ISAÍAS 41:10",
      "say": "No temas, porque yo estoy contigo. Isaías, capítulo cuarenta y uno." },
    { "style": "cta",   "text": "Escribe *AMÉN* si lo recibes" }
  ],
  "caption": "Texto de la publicación",
  "hashtags": ["Dios", "Fe"]
}
```

- Las palabras entre `*asteriscos*` salen en dorado.
- `say` cambia lo que dice el narrador sin cambiar el texto en pantalla.
- `"narrator": false` hace un reel solo con música.
- Otra voz: `VOICE_ID=<id de fish.audio> node engine/render.js ...`
