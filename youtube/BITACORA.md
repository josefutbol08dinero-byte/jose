# Canal "Sabas esto": bitácora de operación

El canal lo opera Claude: produce, publica y revisa las estadísticas.
**Meta:** pasar de 11 a más de 100 mil vistas al mes, y después llegar a la monetización de YouTube (1,000 suscriptores y 10 millones de vistas en Shorts en 90 días).

## Fórmula ACTUAL (desde 2026-12-14): historias reales en 3D low-poly, estilo @EmptymHD
Referencia: @EmptymHD ("Empty M", 90.8K subs, 128M vistas en 6 meses, ~2 Shorts/día). Sus top: rivalidades de marcas
y "la historia real de…" (Coca-Cola vs tendera 8.1M, Costco hot dog 5.9M, Crocs 5.2M), y "¿por qué…?" (huellas 2.6M).
- **Formato:** 60–90 s, historia completa: gancho con el conflicto en los primeros 5 s → contexto ("para entender…")
  → protagonista → giro → desenlace con dato fuerte. Frases cortas, tú, lugares y cifras concretas.
- **Visual (motor 3D, `tiktok/motor/lib3d.js` + `render3d.js`):** personajes de bloques con caras dibujadas y expresiones
  (neutral, happy, laugh, shock, angry, sad/worried, smug, proud, side), escenarios completos, sol y sombras suaves,
  cámara que siempre se mueve, un plano nuevo cada 2–4 s (≈25–30 planos). Encima: `tag` rojo arriba (año/frase clave),
  `stamp` (QUIEBRA, NO), `card` amarilla (cifras), `pill` oscura (nombres). Subtítulos karaoke (3 palabras, palabra
  actual en recuadro azul) en y=1330. Nunca tapar caras con letreros (tags y≈250, cards y≈380–560, stamps y≈330 o ≥1050).
- **Audio:** voz Fish "Esqueleto voz" + efectos (pop, ding, thud, whoosh, swish, crack, tick). **SIN música de fondo**
  (el dueño no la quiere): `MUSICA=none`.
- **Título:** frase gancho + emoji + #shorts. Descripción: 1–2 frases + 5 hashtags.
- **Ritmo: 2 Shorts al día (máximo gratis desde 2026-12-15; el dueño pidió 5)** a las 08:00 (Buffer) y 18:00 (Windsor), Bogotá, canal "Sabas esto"
  (`6b1d73635ead0a865dab6d27`, org `6b1ba610aae9248d0719b35b`). Buffer solo sirve de hosting del mp4 (límite 1 post YouTube/día).
- **Datos:** solo hechos verificables; si algo es solo versión de alguien, decirlo ("eso es lo que él cuenta").
- No copiar historias que ya hizo @EmptymHD (ver su lista); buscar historias equivalentes.

## CALIDAD ALTA (desde 2026-12-20, el dueño exigió más calidad)
- En escenas3d.js poner `window.HQ = { round: true, ao: true };` (bordes redondeados + oclusión ambiental).
- Escenarios con detalle de `tiktok/motor/sets3d.js`: `L.room({...})` (ventana con ciudad, estantes, plantas, lámparas, alfombra),
  `L.officeDesk`, `L.crt`, `L.street()`, `L.garage()`, `L.crowd()`, `L.bookshelf`, `L.plant`, `L.frame`. Nada de paredes vacías.
- Cuadro vertical angosto: ancho visible ≈ 0.4 × distancia de cámara. Personajes a ≤1.6 de distancia entre sí.
- Alternar plano abierto → primer plano de la cara en la reacción (cámara al frente de la cara, ~3.5 de distancia).
- Nunca cámara detrás de un personaje cuando habla o reacciona.

## Cómo producir un Short 3D
```
cd youtube && mkdir NN-tema && (guion.md con "## Narración")
./producir.sh voz NN-tema                       # voz + subs.json (revisar duración 60–90 s)
(escribir NN-tema/escenas3d.js: window.SHOTS = at => [...]; copiar la estructura de 04-blockbuster/escenas3d.js)
./producir.sh stills3d NN-tema 1.5,4,...        # 1 imagen por plano; revisar y corregir cámara/letreros
MUSICA=none ./producir.sh video3d NN-tema       # NN-tema/final.mp4 (~18 min de render)
```
Contenedor nuevo: `cd tiktok/motor && npm install` y `pip install faster-whisper`.
Subir. LÍMITES GRATIS: Buffer = 1 post YouTube por fecha (bajó de 2 a 1 el 2026-12-15); Windsor = 1 subida/día (reinicia 03:00 Bogotá). Total 2/día.
(Para 5/día hace falta plan pago: Windsor Basic = 100 subidas/día.)
1. Buffer `upload_asset` (file name+size) → PUT del archivo = hosting público en
   `https://buffer-media-uploads.s3.amazonaws.com/6b1ba610aae9248d0719b35b/<assetId>`.
2. 1 por fecha con Buffer `create_post` (customScheduled). El 3º con Windsor `youtube_upload_video` (account `182240` = canal "Sabas esto"), category_id 27, made_for_kids false,
   privacy_status private + publish_at en la franja (-05:00). YouTube lo hace público a esa hora.

## Fórmula anterior (abandonada): "sabías esto" de supervivencia en SVG plano, 30 s. Al dueño no le gustó la calidad.

## Publicados
| # | Fecha | Título | Carpeta | Vistas a 48 h | Notas |
|---|---|---|---|---|---|
| 0 | 2026-12-13 | ¿Por qué hay trancones sin ningún choque? | (lo subió el dueño) | 12 | antes del plan |
| 1 | 2026-12-14 12:26 | Si tu carro cae al agua, NO abras la puerta 🚗🌊 | 01-carro-agua | | publicado de inmediato |
| 4 | 2026-12-14 15:11 | Le ofrecieron Netflix por 50 millones y se rieron en su cara 📼 | 04-blockbuster | | primer 3D, con música |
| 9 | 2026-12-16 08:00 | 33 mineros atrapados a 700 metros… y un papelito lo cambió todo ⛏️ | 09-mineros | | Buffer post 6b20a3d1ac21d036a8d0c084 |
| 7 | 2026-12-15 14:00 | Escobar trajo 4 hipopótamos a Colombia… hoy son más de 160 🦛 | 07-hipopotamos | | Buffer post 6b20562c95f1294aacd9694a |
| 6 | 2026-12-15 08:00 | Kodak inventó la cámara digital en 1975… y la escondió 📷 | 06-kodak | | Buffer post 6b205429d6af270813125838 |
| 10 | 2026-12-17 08:00 | Este perro esperó a su dueño en la estación… durante casi 10 años 🐕 | 10-hachiko | | Buffer post 6b212e75f070017933be6372 (asset 6b2100ed659acb5ec1dc2841) |
| 13 | 2026-12-16 18:00 | Su pegamento fue un fracaso… y terminó creando el Post-it 📝 | 13-post-it | | Windsor; YouTube u5F8LiLGLZ8 |
| 8 | 2026-12-15 09:30 | Vendió la Torre Eiffel… y lo hizo DOS veces 🗼 | 08-torre-eiffel | | Windsor; YouTube m8PFwC546yA |
| 5 | 2026-12-14 18:00 | Pagó 2 pizzas con 10.000 bitcoins… hoy valdrían una fortuna 🍕 | 05-pizza-bitcoin | | sin música; YouTube vCQm6t_NZaI (Windsor) |

## Listos para subir (pendientes de cupo)
- 11-ray-kroc: entregado al dueño el 2026-12-15 (lo publica él). NO subirlo por Windsor.
- 12-garbo: entregado al dueño el 2026-12-15 (lo publica él). NO subirlo por Windsor.
- 14-lego: entregado al dueño el 2026-12-16 (lo publica él). NO subirlo.
- 15-nokia: entregado al dueño el 2026-12-17 (lo publica él). NO subirlo.
- 16-nintendo: entregado al dueño el 2026-12-18 (lo publica él). NO subirlo.
- 17-guantes: entregado al dueño el 2026-12-19 (lo publica él). NO subirlo.
- 18-selfie-mono: entregado al dueño el 2026-12-19 (lo publica él). NO subirlo.

## Temas pendientes (historias, en orden de prioridad)
1. La pizza más cara de la historia: 10.000 bitcoins por 2 pizzas (Laszlo Hanyecz, 22 may 2010) ✅ hecho
2. Kodak inventó la cámara digital en 1975 y la escondió… y quebró en 2012 ✅ hecho
3. Yahoo pudo comprar Google por 1 millón (1998) y terminó vendida por 4.480 millones (2017)
4. Los hipopótamos de Pablo Escobar: eran 4 y hoy son más de 160 en Colombia ✅ hecho
5. El hombre que vendió la Torre Eiffel… dos veces (Victor Lustig, 1925) ✅ hecho
6. Los 33 mineros de Chile: 69 días a 700 metros bajo tierra (2010) ✅ hecho
7. Nintendo empezó vendiendo cartas en 1889 ✅ hecho (lo publica el dueño)
8. Ray Kroc le quitó McDonald's a los hermanos McDonald ✅ hecho
9. LEGO casi quiebra en 2003 y hoy es la juguetera más grande ✅ hecho (lo publica el dueño)
10. Super Mario se llama así por el casero de Nintendo en EE. UU. (Mario Segale)
11. El Monopoly lo inventó una mujer (Lizzie Magie) y otro se llevó la fama
12. El Post-it nació de un pegamento que "falló" ✅ hecho
13. Garbo: el espía español que engañó a Hitler con agentes inventados ✅ hecho (lo publica el dueño)
14. Hachikō: el perro que esperó a su dueño casi 10 años ✅ hecho
15. Nokia: el rey de los celulares que desapareció ✅ hecho (lo publica el dueño)
16. Blackberry tenía el 50% del mercado en EE. UU. y lo perdió con el iPhone
17. WD-40 se llama así por el intento número 40
18. Los Andes 1972: 72 días en la cordillera (contar con respeto)
19. Guantes sin relleno: Resto vs. Collins 1983 ✅ hecho (referencia TikTok @factscuriosos03 que mandó el dueño)
20. ✅ La selfie del mono (Naruto, David Slater, PETA 2011–2017) — de la misma referencia

## Revisión de estadísticas (cada día)
- Windsor `youtube`: `video_title`, `views`, `average_view_duration`, `average_view_percentage`, `likes`, `shares` y `subscribers_gained` por video, más `subscriber_count`.
- **Reglas:**
  - Si un tema supera 2 veces la mediana de vistas, hacer 2 variantes de ese tema.
  - Si un video retiene menos del 60%, hacer el gancho más corto y poner el primer corte antes de 1.5 s.
- Anotar aquí cada día las vistas totales y los suscriptores.

## Registro diario
- 2027-01-01 (03:37 Bogotá, tarea diaria): igual que ayer; solo los 2 últimos tienen vistas en 14 días (sin título 1282, guantes 1255). 16 suscriptores. Sin videos nuevos. Nada subido.
- 2026-12-31 (03:37 Bogotá, tarea diaria): solo los 2 últimos (sin título 1282, guantes 1254) tienen vistas en la ventana de 14 días; todos los demás entre 1 y 94. 16 suscriptores. Sin videos nuevos. Nada subido.
- 2026-12-30 (03:37 Bogotá, tarea diaria): en los últimos 14 días solo crecen los recientes (Post-it 1366, sin título 1282, mineros 1268, guantes 1254); los viejos ya casi no reciben vistas (entre 2 y 26). 16 suscriptores. Sin videos nuevos. Nada subido.
- 2026-12-29 (03:37 Bogotá, tarea diaria): canal quieto. Los primeros videos (Netflix, trancones, pizza, carro) salen bajos porque sus vistas fuertes quedaron fuera de la ventana de 14 días, no porque bajaran. 16 suscriptores. Sin videos nuevos. Nada subido.
- 2026-12-28 (03:37 Bogotá, tarea diaria): canal quieto (máx. +5 vistas). 16 suscriptores. Sin videos nuevos. Nada subido.
- 2026-12-27 (03:37 Bogotá, tarea diaria): canal quieto (máx. +6 vistas). 16 suscriptores. Sin videos nuevos. Nada subido.
- 2026-12-26 (03:37 Bogotá, tarea diaria): canal quieto (máx. +3 vistas). 16 suscriptores. Sin videos nuevos. Nada subido.
- 2026-12-25 (03:37 Bogotá, tarea diaria): canal quieto (máx. +1 vista por video). 16 suscriptores. Sin videos nuevos. Nada subido.
- 2026-12-24 (03:37 Bogotá, tarea diaria): canal quieto (máx. +3 vistas por video). 16 suscriptores. Sin videos nuevos. Nada subido.
- 2026-12-23 (03:37 Bogotá, tarea diaria): todo estable (variaciones de menos de 20 vistas). "#shorts" sin título 1282, guantes 1239. 16 suscriptores. Nada subido.
- 2026-12-22 (03:37 Bogotá, tarea diaria): aparecen 2 videos nuevos publicados por el dueño: guantes 1225 vistas (43% visto, +3 subs) y uno titulado solo "#shorts" 1267 vistas (60%). El resto estable. 16 suscriptores. Nada subido (lo publica el dueño).
- 2026-12-21 (03:37 Bogotá, tarea diaria): estadísticas casi iguales al día anterior (mineros 1268 vistas, +93; el resto ±1). 16 suscriptores. Nada subido: el dueño publica él y el estilo está en revisión (Blender / Veo). La tarea programada sigue con instrucciones viejas (publicar y estilo EmptymHD).
- 2026-12-20 (03:37 Bogotá, tarea diaria): estadísticas 14 días (Windsor), 9 videos: carro al agua 1462 vistas (25 s, 66%); Post-it 1363 (58 s, 70%, 36 likes, 1 compartido); Netflix 1295; Ray Kroc 1294 (59 s, 75%, la mejor retención); Torre Eiffel 1264 (49%); espías 1241; trancones 1224; pizza bitcoin 1204 (+4 subs); mineros 1175. Total ~11.5k vistas; 16 suscriptores (antes 7). Historias de negocios/inventos retienen mejor (70–75%). Nada subido: el dueño publica él los nuevos (21, 22, 23 entregados en estilo referencia).
- 2026-12-19: el dueño mandó un TikTok de referencia (@factscuriosos03, 3D casi realista, 2 historias en 66 s, 9.1k vistas). Se toman sus historias reales en nuestro estilo, una por video: hechos 17-guantes y 18-selfie-mono.
  Stats 14 días (19-dic): Post-it 1351 vistas/70%/36 likes; Ray Kroc 1294/75%; Carro al agua 1459/66%; Trancones 1224/64%; Mineros 1174/55%; Netflix 1293/55%; Pizza 1204/53% (+4 subs); Garbo 1241/51%; Torre Eiffel 1264/49%. Regla: negocios e inventos retienen más.
- 2026-12-18 (03:37 Bogotá): estadísticas 14 días: Ray Kroc 1290 vistas, 59.5 s (75%, el mejor), 10 likes; Garbo 1235, 40 s (51%), 23 likes, +2; Torre Eiffel 1260, 37 s (49%), 19 likes, +2; carro al agua 1447 (66%), 16 likes; trancones 1215 (64%); Netflix 1291 (55%); pizza 1203 (53%), 28 likes, +4. Regla: historias de NEGOCIOS (Ray Kroc, Netflix, pizza) retienen más → priorizar Nintendo, Yahoo/Google, Monopoly, BlackBerry. Producido 16-nintendo para el dueño.
- 2026-12-17 (03:37 Bogotá): estadísticas 14 días (Windsor): trancones 1206 vistas, 42 s de vista media (63%), 19 likes, 1 compartido, +2 subs; Netflix 1282 vistas, 49 s (55%), 21 likes, +1; pizza bitcoin 1196, 44 s (53%), 27 likes, +4; carro al agua 1145, 25 s (67%), 12 likes. Kodak, hipopótamos, Torre Eiffel y mineros aún no aparecen (retraso de datos). Retención buena (53–67%): mantener el formato de historia de negocios. Nada en cola para Windsor (el dueño publica los nuevos). Producido 15-nokia y entregado al dueño.
- 2026-12-16 (madrugada): Post-it subido por Windsor para hoy 18:00 (u5F8LiLGLZ8). Windsor 7 días solo devolvió el video de trancones (12 vistas): los datos de YouTube vienen con retraso, revisar mañana. LEGO (14) producido (66.5 s, cola -91 dB) y entregado al dueño, que pidió publicar él los siguientes; Buffer del 18 queda libre.
- 2026-12-15 (07:11 Bogotá): Buffer rechazó un 2º post para el 16 ("máximo 1 por día"). Hachikō pasa al 17 a las 08:00; Ray Kroc va por Windsor el 16 a las 18:00 (se sube en la tarea de las 03:37 del 16).
- 2026-12-15: estadísticas (7 días, Windsor): trancones 1206 vistas (14 s de vista media, 25.6%), Netflix/Blockbuster 1282, carro al agua 1146, pizza bitcoin 1198. Likes, compartidos y suscriptores ganados: 0 en todos. Totales del canal (con retraso): 7 suscriptores. 08 subido por Windsor para hoy 09:30 (m8PFwC546yA). Producidos 10 (Hachikō) y 11 (Ray Kroc) para el 16.
- 2026-12-14: pausa pedida por el dueño ~17:00 y reanudada ~21:20 (Bogotá). Publicados 05; programados 06, 07 (15) y 09 (16); 08 espera cupo Windsor del 15 (18:00).
- 2026-12-14 (tarde): el dueño pidió el estilo @EmptymHD. Se creó el motor 3D, se publicó el Short 04 y se fijó el ritmo en 5 al día sin música. Los Shorts 02 y 03 (SVG) se descartaron.
- 2026-12-14: canal con 1 suscriptor, 1 video y 12 vistas. Arranca el plan y se publica el Short 01.

## ESTILO REFERENCIA "toon 3D" (desde 2026-12-20, pedido del dueño: copiar tal cual Ricks Clips)
- Motor: tiktok/motor/toon3d.js. En escenas3d.js: `window.HQ = { toon: true }; window.SUBSTYLE = 'rick';`
- Personaje: `L.chibi({costume, body, hat, hatColor, mustache, beard, scarf, backpack, puffy, scale})`; animar con `c.userData.update(lt, {mood, talk, pose, look, sweat, walk...}, cam)`.
  moods: neutral smug angry yell shock scared worried sad happy laugh tired. poses: idle hips point pointL up shrug hold holdR pour grab wave cross think panic wheel shout (o arrays propios).
- Post: tinta por profundidad + DOF (`L.focus(dist, apertura, maxblur)`) + viñeta/grade (`window.POST`).
- Subtítulo: una palabra MAYÚSCULA, fuente Bangers, franja oscura difusa.
- Voz: `SIN_SILENCIOS=1 ./producir.sh voz` (recorta pausas >0,16 s). Ritmo ~3,5 palabras/s.
- Guiones: youtube/estilo-rick/guiones.md (formato: arranque en frío absurdo → jefe grita → respuesta críptica → se ríen → peligro → "Verás," dato real + analogía → recompensa).
- 21-cueva-nieve, 22-escudo-tuneles, 23-arena-vias: entregados al dueño el 2026-12-20 (él los publica).
