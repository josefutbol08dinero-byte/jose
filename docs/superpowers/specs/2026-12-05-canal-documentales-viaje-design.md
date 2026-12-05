# Canal automatizado de documentales de viaje en español: diseño

Fecha: 2026-12-05. Estado: pendiente de aprobación.

## Intención
Un canal de YouTube en español que publica solo, sin que el dueño aparezca en cámara, con documentales de viaje y geografía del mundo de 20 a 25 minutos. Se eligió el nicho con datos de NexLev por tener buen rendimiento y bajo riesgo.

## Por qué este nicho (datos de NexLev, 2026-12-05)
- Planeta Increíble: 140K subs, ~40M vistas en 5 meses, RPM estimado $5.9. Sus dos videos más vistos tienen título en español (3.8M y 2.9M vistas).
- Sin Coordenadas: 57K subs, 16M vistas con 31 videos. Exploradores Épicos: video de 3.4M vistas (30x su promedio).
- Sin noticias, política ni salud; sin clips de terceros; contenido atemporal y apto para anunciantes.
- Los ingresos son estimaciones de NexLev. Varios videos grandes de estos canales tienen título en inglés, así que el público en español puede ser menor.

## Metas
- Publicar 2 a 3 videos por semana, de 20 a 25 min (unas 3,000 a 3,700 palabras de guion), de forma automática.
- Voz generada con **Fish Audio**.
- Mantener la monetización: guion original, video con licencia, nada reutilizado de otros canales.

## Fuera de alcance
- Videos cortos (Shorts).
- Aparecer en cámara o clonar la voz de una persona real.
- Reutilizar video de otros canales.

## Antimetas (fracaso aunque funcione técnicamente)
- Contenido masivo y repetitivo sin aporte propio, que YouTube clasifica como "inauténtico" y no monetiza.
- Títulos exagerados tipo "el país más peligroso del mundo" que limitan los anuncios.
- Voces que imitan a personajes o personas reales (en Fish Audio hay voces así; se evitan).

## Enfoque elegido: programa propio en este repositorio
Flujo en Python con calendario semanal:
1. **Tema:** toma el siguiente de una lista priorizada (`topics.yaml`), basada en los países y formatos que más rinden en NexLev.
2. **Guion:** Claude escribe un guion de 3,000 a 3,700 palabras, dividido en capítulos, con hechos verificables y una lista de escenas para buscar video.
3. **Voz:** Fish Audio, con una voz de narrador neutra en español, por tramos de texto y unidos después.
4. **Video:** clips 4K con licencia (Pexels y Pixabay) según las escenas del guion.
5. **Montaje:** ffmpeg une voz, clips, música de fondo y subtítulos.
6. **Miniatura y metadatos:** título, descripción y capítulos.
7. **Subida:** a la cuenta de YouTube del dueño, primero como privado o programado, para revisión.

Alternativas descartadas: modo semiautomático dentro de la sesión (no es automático) y herramienta sin código (más cara y poco apta para videos largos).

## Decisiones ya tomadas por el dueño
- Nicho: documentales de viaje y geografía, en español.
- Duración: 20 a 25 minutos.
- Voz: Fish Audio.
- Todo automatizado en su canal.

## Pendiente (lo resuelve quien construya)
- Voz específica de Fish Audio (se propone una de narración neutra y se prueba).
- Fuente de música con licencia.
- Dónde corre el programa (GitHub Actions o un servidor) y dónde se guardan las claves.
- Conexión al canal: el conector de YouTube aún no tiene cuenta; hay que autorizar la Brand Account.

## Riesgos y medidas
- **Monetización:** el primer mes se revisa cada video antes de hacerlo público. Se declara el contenido sintético cuando YouTube lo pida.
- **Derechos:** solo video y música con licencia comercial; se guarda el origen de cada clip.
- **Calidad:** el programa rechaza guiones fuera de 20 a 25 min y marca para revisión humana los que no pasen una revisión de hechos.
- **Claves:** las claves de Fish Audio y YouTube no se guardan en el repositorio.
