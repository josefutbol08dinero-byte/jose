# Fábrica de Videos IA — Diseño

Fecha: 2026-12-11
Estado: aprobado por el dueño ("créela") — versión 1 construida

## 1. Intención (el porqué)

El dueño quiere publicar **unos 10 videos de buena calidad al día** en YouTube sin editar a mano.
Quiere un **panel web en su PC con Windows** donde solo da instrucciones (temas, estilo) y la IA
ejecuta el resto. Él conserva el control en dos puntos: **aprueba los guiones** y **elige la voz**.

Cómo se hace el video (decidido por el dueño):
- El **estilo** se toma de un **video de referencia** que él sube.
- El **contenido visual** lo genera **código Remotion** (React → MP4).
- La **voz** la genera **Fish Audio**; la IA propone voces y él escoge.
- Los **guiones** los escribe la IA (Claude) y él los aprueba.

## 2. Objetivos

1. Convertir un video de referencia en una **Plantilla de Estilo** reutilizable.
2. Generar guiones en lote (hasta ~10 por tanda) desde una lista de temas + plantilla.
3. Flujo de aprobación de guiones (aprobar / editar / pedir reescritura con comentario).
4. Propuesta de voces Fish Audio con **muestra leyendo su propio guion**; favoritas guardadas.
5. Generar narración, subtítulos sincronizados y video Remotion con el estilo de la plantilla.
6. **Cola de render** que trabaja sola (ej. aprobar en la mañana, MP4 listos después).
7. Paquete de publicación por video: MP4 + miniatura (PNG) + título, descripción y etiquetas.
8. Interruptor **"Aprobar automáticamente"** (propuesta mía): salta la aprobación de guiones y usa la voz favorita de la plantilla.

## 3. No-objetivos (versión 1)

- Subir automáticamente a YouTube (se puede añadir después; v1 entrega archivos listos).
- Servidor en internet / acceso desde celular (v1 es local; el diseño no lo impide).
- Clips de stock, video con IA generativa o avatares. Solo motion graphics Remotion.
- Usar fragmentos del video de referencia en el resultado.

## 4. Anti-objetivos (aunque "funcione", sería un fracaso)

- Videos que YouTube marque como **contenido reutilizado/repetitivo**: la referencia solo aporta estilo; cada guion debe ser original y los videos de una tanda no deben parecer clones (variar bloques, colores dentro de la paleta, ganchos).
- **Voces que imiten a personas o personajes reales/famosos.** El selector filtra a voces de narrador genéricas.
- Panel que exija tocar la terminal en el uso diario. Uso diario = doble clic en un acceso directo.
- Videos estáticos tipo "diapositivas": debe haber movimiento constante, sincronizado con la voz.

## 5. Restricciones

- Windows 10/11, PC del dueño. Requiere Node.js 22 LTS (instalación única guiada). Remotion trae su propio Chromium/ffmpeg.
- Claves propias del dueño: **API de Claude (Anthropic)** y **API de Fish Audio**, guardadas solo en su PC (pantalla Ajustes).
- Idioma de la interfaz y de los videos por defecto: **español** (el idioma del video es configurable por plantilla).
- Render en CPU: estimado 10–20 min por video de 8 min en un PC normal; la cola procesa de a uno (concurrencia configurable).

## 6. Enfoques considerados

| Enfoque | Qué ofrece | Coste |
|---|---|---|
| **A. Panel web local (elegido)** | El dueño trabaja solo, aprueba en lote, cola automática | Necesita clave API Claude y su PC encendido para renderizar |
| B. Motor manejado por Claude en el chat | Rápido de tener | No escala a 10/día; depende de sesiones |
| C. B primero y luego A | Calidad temprana | El dueño prefirió ir directo al panel |

**Elegido: A**, en Windows local, por decisión del dueño.

Enfoque para los visuales (decisión mía): **biblioteca de bloques Remotion parametrizados** que Claude
combina por escena (en lugar de que Claude escriba código TSX nuevo por cada video). Motivo: a 10
videos/día, código nuevo por video falla al compilar y da calidad irregular; los bloques son fiables
y la variedad viene de la combinación, los parámetros y la plantilla. Puerta abierta para v2: bloques
nuevos generados a partir de una referencia.

## 7. Diseño

### 7.1 Pantallas del panel

```
┌ Fábrica de Videos ─────────────────────────────────────────────┐
│ [Inicio] [Estilos] [Nueva tanda] [Guiones] [Voces] [Producción] [Ajustes] │
├────────────────────────────────────────────────────────────────┤
│ Hoy: 7 en render · 3 listos · 0 esperando aprobación           │
└────────────────────────────────────────────────────────────────┘
```

- **Inicio:** resumen del día (esperando aprobación, en cola, listos, errores).
- **Estilos:** subir MP4 de referencia (o pegar link de YouTube, si yt-dlp está disponible) → análisis → ficha de la plantilla con vista previa animada en el navegador (Remotion Player). El dueño puede retocar colores, fuentes, ritmo, y el "tono de narración".
- **Nueva tanda:** elegir plantilla, formato (horizontal 16:9 / Short 9:16), duración objetivo, e instrucciones libres + lista de temas (uno por línea, hasta 10+). Botón "Generar guiones".
- **Guiones:** tarjetas por video. Acciones: Aprobar, Editar texto, "Reescribir con este comentario", Descartar. "Aprobar todos".
- **Voces:** para una plantilla, la IA propone 4 voces Fish Audio (filtradas por idioma y tono); cada una con muestra de ~15 s leyendo el guion. Elegir = favorita de la plantilla. Búsqueda manual opcional.
- **Producción:** cola con estado por video (voz → subtítulos → render → miniatura → listo), progreso, reintentar, vista previa, botón "Abrir carpeta" y descargar.
- **Ajustes:** claves API, carpeta de salida, carpeta de música propia, concurrencia de render, modo automático.

### 7.2 Flujo de datos

1. **Análisis de referencia**
   - ffmpeg: detección de cortes de escena (duración media de planos), fotogramas clave (~1 por escena, máx. ~40), paleta dominante, nivel/presencia de música.
   - Fish Audio ASR: transcripción de la narración → palabras por minuto, estructura (gancho, desarrollo, cierre), tono.
   - Claude (visión + texto) recibe fotogramas, métricas y transcripción → devuelve **Plantilla de Estilo** (JSON validado): paleta, fuentes (de un set de Google Fonts incluido), ritmo de corte, bloques preferidos y su frecuencia, estilo de texto en pantalla, transiciones, estilo de subtítulos, mood musical, guía de tono y estructura del guion.
2. **Guiones:** Claude, con la plantilla + instrucciones + tema → guion por escenas: texto narrado, bloque visual sugerido y sus datos (ej. lista de 3 ítems, cifra a contar), además de título, descripción, etiquetas y texto de miniatura. Guiones de una misma tanda se generan sabiendo de los demás para evitar repeticiones.
3. **Voz:** Fish Audio TTS por escena con la voz elegida → MP3/WAV por escena; duración real de cada escena = duración del audio (+ respiro).
4. **Subtítulos:** Fish Audio ASR sobre la narración generada → marcas de tiempo por palabra → subtítulos animados.
5. **Render:** `@remotion/renderer` con composición única `Video` que recibe {plantilla, escenas, audios, tiempos, música}. Miniatura con `renderStill`.
6. **Salida:** `Salida/AAAA-MM-DD/<titulo>/` con `video.mp4`, `miniatura.png`, `publicacion.txt` (título, descripción, etiquetas).

### 7.3 Biblioteca de bloques Remotion (v1, ~12)

Título gancho cinético · Texto palabra por palabra · Lista numerada · Contador/cifra grande ·
Gráfico de barras · Línea de tiempo · Comparación A vs B · Cita destacada · Tarjeta de dato ("¿Sabías
que…?") · Íconos con etiqueta · Mapa/ubicación simple · Cierre con llamada a suscribirse.
Más: fondos animados, transiciones, barra de progreso y subtítulos, todos teñidos por la plantilla.

### 7.4 Música

No se genera música. La plantilla define un mood; el panel elige al azar de la **carpeta de música
del dueño** (subcarpetas por mood) con volumen bajado bajo la voz (ducking). Sin carpeta → video sin
música. (Recomendar al dueño la Biblioteca de audio de YouTube.)

### 7.5 Técnica (decisiones mías)

- Un solo proyecto Node/TypeScript: servidor **Express** + interfaz **React (Vite)** + **Remotion**.
- Datos en **SQLite integrado de Node** (`node:sqlite`, sin compilaciones nativas en Windows) + archivos en `datos/`.
- Cola de trabajos en el mismo proceso, persistida en SQLite (sobrevive a reinicios).
- Llamadas a Claude con salida JSON validada (zod) y reintento ante JSON inválido.
- Lanzamiento: `Instalar.bat` (una vez: comprueba Node, `npm install`, crea acceso directo) e `Iniciar Fábrica.bat` (arranca y abre el navegador en `http://localhost:4545`).
- Modelos: Claude más reciente con visión para análisis y guiones (configurable en Ajustes).

### 7.6 Decisiones tomadas tras la revisión (propuestas mías)

- **Voz:** se elige **por plantilla** (favorita) y se puede cambiar **por tanda**. Las muestras leen
  el gancho del primer guion de la tanda (o un texto de ejemplo de la plantilla si aún no hay guion).
- **Filtro de voces:** la IA descarta voces cuyo nombre/descr. aluda a personas o personajes conocidos y
  prioriza voces de narrador; la decisión final siempre es del dueño, que escucha y elige. Las voces
  aprobadas quedan en una lista de favoritas reutilizable.
- **Costes:** análisis con máx. ~20 fotogramas; modelo de guiones configurable con un modelo rápido
  por defecto; el panel muestra el coste estimado por tanda (Claude + Fish Audio) antes de ejecutar.
- **Render:** concurrencia por defecto según núcleos/RAM detectados; 1080p H.264.

## 8. Lo que queda al constructor

- Prompts exactos de análisis y guion; esquema JSON detallado de la plantilla y escenas.
- Diseño visual del panel (oscuro, limpio, en español).
- Detalles de animación de cada bloque y el set de fuentes incluido.
- Manejo de errores y reintentos por paso; límites de tasa de las APIs.

### 7.7 Catálogo de estilos por nicho (pedido del dueño)

El dueño no quiere buscar referencias: quiere que el sistema traiga **estilos ya analizados de los
nichos que más funcionan** y él elige. El panel incluye una sección **Catálogo** con plantillas
de estilo prediseñadas (además de poder subir una referencia propia).

Investigación (Nexlev, 2026-12-11; ~80 canales faceless en crecimiento, ES y EN, outlier ≥ 1–1.5).
Estilos de v1, todos realizables 100% con código Remotion:

| # | Estilo | Nichos | Ejemplos con outlier alto | Bloques clave |
|---|---|---|---|---|
| 1 | Explicador animado | ciencia, historia, curiosidades | Server History (37.7), Camba Explora (23.9), Pecas Explica (9.2) | íconos, mapas, línea de tiempo |
| 2 | Finanzas y datos | finanzas personales, jubilación, inversión | Rentenklar (9.7), Sesgos Financieros (3.8), Ollie Finance (3.3) | gráficos, contadores, comparaciones |
| 3 | Mentalidad oscura | psicología, estoicismo, superación | Duerme con Estoicismo (5.5), Quiet Dude Explains | tipografía cinética, citas |
| 4 | Top / Ranking / Quiz | listas, rankings, quizzes | DetectiQuiz (4.1), Luna y los Países | cuenta regresiva, tarjetas numeradas |
| 5 | Misterios y leyendas | paranormal, leyendas, casos sin resolver | HiddenGuy Explainer (18.5), Arándano 13 (8.2) | texturas, texto tipo expediente |
| 6 | Tecnología e IA | IA, apps, futuro | Hola Futuro (74.4), Mati Tech (7.2) | interfaces, código, estética futurista |
| 7 | Geopolítica explicada | noticias, países, conflictos | Vive Uruguay Hoy (8.5), Así Se Siente México (9.2) | mapas, banderas, líneas de tiempo |

Fuera de v1 (necesita imágenes generadas por IA, no solo código): **historias narradas / drama**
(p. ej. Corazones del Viejo Oeste, outlier 80; muy fuerte en español). Candidato para v2 con un
generador de imágenes.

Cada estilo del catálogo trae: paleta, fuentes, ritmo, mezcla de bloques, estructura de guion
(gancho → desarrollo → cierre), tono de voz sugerido y una vista previa animada. El panel puede
"Actualizar tendencias" en v2 (requiere API de un servicio de datos de YouTube); en v1 el catálogo
lo mantengo yo.

## 8a. Decisiones finales del dueño

- **Solo formato vertical (Shorts 9:16, 30–55 s).** Se elimina el formato horizontal y la miniatura.
- Uso personal (Remotion gratis para individuos y equipos de hasta 3 personas).
- Fish Audio: la cuenta actual no tiene crédito de API → por defecto el modelo gratuito `s2.1-pro-free`;
  la transcripción (ASR) requiere crédito, así que los subtítulos se sincronizan repartiendo el tiempo
  de cada escena según la longitud de cada palabra (escenas cortas → desfase mínimo).
- Fuentes incluidas en el proyecto (@fontsource) para que el render no dependa de internet.

## 8b. Pendiente de respuesta del dueño (histórico)

- ~~Tipo de canales/videos de referencia~~ → resuelto: catálogo de estilos por nicho (7.7).
- Mezcla diaria de videos largos vs Shorts, y PC disponible.
- Persona individual o empresa de más de 3 empleados (licencia de Remotion).

## 9. Criterio de éxito

- Desde una referencia nueva, el dueño obtiene una plantilla usable sin tocar código.
- Una tanda de 10 temas → 10 guiones en pocos minutos; tras aprobar, 10 MP4 listos sin intervención.
- Los videos tienen movimiento constante, voz clara, subtítulos sincronizados y se sienten del estilo de la referencia.
