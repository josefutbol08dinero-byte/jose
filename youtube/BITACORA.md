# Canal "Sabas esto": bitácora de operación

El canal lo opera Claude: produce, publica y revisa las estadísticas.
**Meta:** pasar de 11 a más de 100 mil vistas al mes, y después llegar a la monetización de YouTube (1,000 suscriptores y 10 millones de vistas en Shorts en 90 días).

## Fórmula (revisarla con los datos cada semana)
- **Nicho:** "¿Sabías esto?" de supervivencia y peligros de la vida diaria. Es lo que más crece en Shorts en español: "Si cae un cable de luz cerca, no corras" tiene 3.8 millones en un canal de 2,400 suscriptores.
- **Duración:** 28 a 35 s. Voz Fish "Esqueleto voz", animación del motor, subtítulos karaoke y música de suspenso.
- **Estructura:**
  1. Frase de peligro en el segundo 0, con la imagen del peligro y una X roja.
  2. Por qué es peligroso, con un dato concreto.
  3. De 3 a 5 pasos numerados.
  4. Resumen.
  5. "Guárdalo o compártelo".
  6. Repetir la frase del inicio con la misma imagen, para que el video haga bucle.
- **Título:** la frase del gancho, un emoji y #shorts. La descripción lleva los pasos y la fuente.
- **Ritmo:** 3 Shorts al día, a las 12:00, 18:00 y 21:00 (hora de Bogotá), con Buffer en el canal "Sabas esto" (id `6b1d73635ead0a865dab6d27`, organización `6b1ba610aae9248d0719b35b`). El plan gratis de Buffer admite 10 publicaciones programadas a la vez.
- **Datos:** solo hechos verificables y con fuente. Nada de mitos ni de consejos médicos dudosos.

## Cómo producir un Short
```
cd youtube && mkdir NN-tema && (escribir guion.md con "## Narración")
./producir.sh voz NN-tema          # voz + subtítulos alineados
(escribir NN-tema/escenas.js usando window.S de comun.js y window.L del motor)
./producir.sh stills NN-tema 0.5,3,8,...   # revisar las imágenes
./producir.sh video NN-tema        # NN-tema/final.mp4
```
**Si el contenedor es nuevo,** primero hay que instalar:
- `cd tiktok/motor && npm install`
- `pip install faster-whisper`

El modelo de Whisper se descarga de huggingface.co, que ya está permitido en la red.

**Para subir:**
1. Buffer `upload_asset`, con el archivo en disco, su nombre y su tamaño.
2. Un PUT al URL que devuelve.
3. `create_post` con `metadata.youtube`: `type short`, `categoryId 27`, `madeForKids false` y `privacy public`.

## Publicados
| # | Fecha | Título | Carpeta | Vistas a 48 h | Notas |
|---|---|---|---|---|---|
| 0 | 2026-12-13 | ¿Por qué hay trancones sin ningún choque? | (lo subió el dueño) | 12 | antes del plan |
| 1 | 2026-12-14 12:26 | Si tu carro cae al agua, NO abras la puerta 🚗🌊 | 01-carro-agua | | publicado de inmediato |
| 2 | 2026-12-14 18:00 | Si te persigue un perro, NO corras 🐕 | 02-perro | | programado |
| 3 | 2026-12-14 21:00 | Nunca cargues el celular debajo de la almohada 📱🔥 | 03-celular-almohada | | programado |

## Temas pendientes (en orden de prioridad)
1. Si te atragantas y estás solo, haz esto (presiona el abdomen contra el respaldo de una silla)
2. Si se incendia el aceite de la sartén, NUNCA le eches agua
3. Si tiembla, NO corras a la calle (agáchate, cúbrete y sujétate)
4. Si te arrastra una corriente en el mar, NO nades hacia la orilla (nada en paralelo)
5. Nunca mezcles cloro con vinagre o amoníaco
6. Si un cable cae sobre tu carro, NO te bajes
7. Si te pica una abeja, NO aprietes el aguijón
8. Si te muerde una serpiente, NO chupes el veneno
9. Si alguien convulsiona, NO le metas nada en la boca
10. Si te quemas, NO pongas hielo ni pasta de dientes
11. Si tu carro se queda sin frenos, haz esto
12. Si te quedas atrapado en un ascensor, NO intentes salir
13. Nunca dejes a un niño o una mascota en un carro cerrado (la temperatura sube muy rápido)
14. Si hay una tormenta eléctrica, NO te refugies bajo un árbol
15. Si se va la luz en tu casa, desconecta esto

## Revisión de estadísticas (cada día)
- Windsor `youtube`: `video_title`, `views`, `average_view_duration`, `average_view_percentage`, `likes`, `shares` y `subscribers_gained` por video, más `subscriber_count`.
- **Reglas:**
  - Si un tema supera 2 veces la mediana de vistas, hacer 2 variantes de ese tema.
  - Si un video retiene menos del 60%, hacer el gancho más corto y poner el primer corte antes de 1.5 s.
- Anotar aquí cada día las vistas totales y los suscriptores.

## Registro diario
- 2026-12-14: canal con 1 suscriptor, 1 video y 12 vistas. Arranca el plan y se publica el Short 01.
