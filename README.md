# 🎬 Fábrica de Videos IA — Shorts verticales

Panel web que funciona en tu PC con Windows. Eliges un **nicho** y una **voz**, escribes (o pides a la IA) los **temas**, y la fábrica hace el resto:

1. **Claude** escribe los guiones con el estilo del nicho.
2. Tú **apruebas**, editas o pides cambios (o activas "Aprobar automáticamente").
3. **Fish Audio** genera la voz en off.
4. **Remotion** anima el video vertical 1080×1920 con subtítulos sincronizados.
5. Recibes en `Salida/fecha/título/` el `video.mp4` y `publicacion.txt` con título, descripción y hashtags.

## Instalación (una sola vez)

1. Instala **Node.js LTS** desde https://nodejs.org/es/download
2. Descarga esta carpeta (botón verde **Code → Download ZIP** en GitHub) y descomprímela, por ejemplo en `Documentos\FabricaVideos`.
3. Haz doble clic en **`Instalar.bat`**. Al terminar, crea el acceso directo **"Fabrica de Videos"** en tu escritorio.

## Uso diario

1. Abre **"Fabrica de Videos"** desde el escritorio (o `Iniciar Fabrica.bat`). Se abre el panel en `http://localhost:4545`.
   Deja la ventana negra abierta mientras produces.
2. La primera vez ve a **Ajustes** y pega tus claves:
   - **Claude**: https://console.anthropic.com → API Keys (pago por uso; cada guion cuesta centavos).
   - **Fish Audio**: https://fish.audio → Developers → API Keys. El modelo `s2.1-pro-free` es gratis; los modelos de pago necesitan **crédito de API**, que es aparte de la suscripción.
3. **Crear videos** → nicho → voz → temas → *Crear videos*.
4. **Aprobar guiones** → revisa y aprueba (o "Aprobar los 10").
5. **Producción** → mira el avance y descarga los videos listos.

## Nichos incluidos

| Estilo | Nichos |
|---|---|
| 🧪 Explicador animado | ciencia, historia, curiosidades |
| 💰 Finanzas y datos | finanzas personales, inversión, jubilación |
| 🗿 Mentalidad oscura | psicología, estoicismo, superación |
| 🏆 Top / Ranking / Quiz | listas, rankings, adivinanzas |
| 👁️ Misterios y leyendas | paranormal, leyendas, casos sin resolver |
| 🤖 Tecnología e IA | IA, apps, futuro |
| 🌎 Geopolítica explicada | países, noticias, conflictos |

Los estilos salen de un análisis de canales sin rostro que están creciendo (Nexlev, diciembre 2026).

## Música

Pon música **sin derechos** (por ejemplo, de la Biblioteca de audio de YouTube) en la carpeta `musica/`. Para una música distinta por nicho, usa subcarpetas: `musica/misterio/`, `musica/finanzas/`, etc.

## Consejos para no tener problemas con YouTube

- Cada guion es original, y los videos de una misma tanda evitan repetir ganchos.
- Revisa los datos antes de aprobar: la IA puede equivocarse.
- Las voces que imitan a famosos o a personajes quedan filtradas, pero escucha la voz antes de elegirla.

## Para desarrolladores

- `npm run dev`: servidor y panel con recarga automática (panel en http://localhost:5173).
- `npm run studio`: abre Remotion Studio para editar las animaciones (`src/remotion/`).
- `server/`: API (Express), cola de producción, Claude (`claude.ts`) y Fish Audio (`fish.ts`).
- `src/remotion/styles.ts`: catálogo de nichos (colores, fuentes, guía de guion, voces).
- `src/remotion/blocks/Blocks.tsx`: los 12 bloques animados.
