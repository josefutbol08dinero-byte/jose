# Historias Bíblicas Animadas (Facebook)

Pipeline: guion → voz (Fish Audio) → escena vectorial SVG animada → video MP4.

## Voz elegida
**Valentino Narración Bíblica** — Fish Audio `reference_id: 8d2c17a9b26d4d83888ea67a1ee565b2`
(masculina, calmada, seria, autoritativa; 12.8k likes, 2.4M usos). Alternativas probadas en `audio/muestras/`:
`jesus_narrador` (más suave/íntima) y `locutor_k` (más profunda/épica).
Modelo TTS: `s2.1-pro-free` (el modelo `s1` requiere crédito).

## Estructura
- `audio/` voz maestra y muestras comparativas
- `escena-david/index.html` escena animada (SVG + JS, `render(t)` determinista)
- `render/render.js` renderiza fotograma a fotograma con Playwright y une la voz con ffmpeg
- `render/stills.js` capturas rápidas de tiempos concretos para revisar
- `salida/` videos finales

## Uso
    cd render && node render.js ../salida/mi_video.mp4 30
    # Vista previa en vivo con voz: abrir escena-david/index.html en el navegador
