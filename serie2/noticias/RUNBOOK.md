# CurioShock Noticias — rutina diaria (4 noticias → TikTok frutivida23 vía Buffer)

Formato aprobado por el usuario (NO cambiarlo): titular fijo arriba (palabra clave en amarillo), vídeo/foto REAL de lo que pasó
en el centro (Wikimedia Commons, nunca IA), dos fotos reales de los protagonistas abajo con su nombre, subtítulos palabra a palabra,
stickers amarillos con cifras, cinta roja "ÚLTIMA HORA". Voz de noticiero Fish "Noticias ALAN", ~60 s, voz continua (0 silencios ≥0,25 s).
El usuario exige calidad: nada a medias. Revisar SIEMPRE la hoja de fotogramas antes de publicar.

## 0. Preparación
    cd serie2/noticias        # rama claude/eloquent-ride-o6uirr
    pip install -q opencv-python-headless
Ejemplos completos de spec.json: n1_israel, n2_colombia, n3_cjng, n4_delcy (formato documentado en motor.py).

## 1. Elegir 4 noticias del día (WebSearch, modo extended)
- Polémicas / de impacto, preferiblemente de interés para Latinoamérica y España (política, narcotráfico, EE. UU., escándalos, sucesos grandes).
- Verificar cada dato con 2+ fuentes. Si algo no está confirmado: "según…". Nada de bulos. Evitar sucesos con menores o víctimas identificables.
- Protagonistas que tengan fotos en Commons (políticos, famosos, lugares conocidos).

## 2. Guion (12–13 frases, 58–64 s)
Frase 1 = afirmación impactante. Contexto suficiente para entenderlo. Números escritos en letras ("cincuenta y ocho").
Última frase: pregunta + "Te leo en los comentarios."

## 3. Media (Commons) — LO LENTO, empezar pronto
    printf 'b|Persona X\nv|Persona X\nb|Lugar Y\n' > q_hoy.txt
    python3 buscar.py q_hoy.txt busq_hoy.json        # b = fotos, v = vídeos
- Centro: 1 toma cada ~4 s; vídeos (.webm, con "ss" = segundo de inicio) cuando haya. Ver fotogramas de un vídeo antes de elegir "ss".
- Abajo: pares de fotos de los protagonistas con etiquetas cortas en mayúsculas.
- Licencias libres solamente (CC0, Public domain, CC BY, CC BY-SA, Attribution). El crédito sale en pantalla automáticamente.
- Wikimedia limita la velocidad (429): `python3 motor.py <carpeta> media` reintenta; si algo sigue fallando, sustituirlo por otra imagen ya descargada.
- NO lanzar varias descargas `media` en paralelo (se pisan los créditos).

## 4. Producir
    python3 motor.py nX_tema voz        # comprobar duración 58–65 s y "silencios >=0.25s: 0"; si es corta, añadir una frase de contexto
    python3 motor.py nX_tema preview 1 15 30 45   # mirar prev_*.jpg: caras visibles, nada tapado
    python3 motor.py nX_tema render     # ~15 min; se pueden renderizar las 4 en paralelo
Leer nX_tema/nX_tema_hoja.jpg con Read. Si una foto corta la cara o un vídeo muestra algo que no corresponde → cambiar spec y repetir.

## 5. Publicar en Buffer (canal TikTok frutivida23)
organizationId 6b1ba610aae9248d0719b35b · channelId 6b1c98f65ead0a865da0982b · zona America/Bogota
Para cada vídeo:
1. mcp__Buffer__upload_asset con file {name, size exacto en bytes} → PUT con curl --fail-with-body -X PUT --data-binary "@archivo.mp4" "<upload.url>"
2. mcp__Buffer__create_post: channelId, schedulingType "automatic", mode "customScheduled", dueAt (hora Bogotá -05:00),
   text = caption + "\n\n" + hashtags, assets [{video:{id}}], metadata.tiktok {isAiGenerated: true}.
Horarios: 17:00, 18:30, 20:00 y 21:30 (hora de Bogotá). Si ya pasó la hora, usar los siguientes 15 min libres.
Antes, mirar con mcp__Buffer__list_posts que no queden publicaciones viejas atascadas (límite del plan: 10 programadas).

## 6. Guardar
No subir mp4 ni cache al repo (ya están en .gitignore). Commit de los spec.json y push a claude/eloquent-ride-o6uirr.
Dejar un resumen corto: 4 titulares, horarios y cualquier problema.
