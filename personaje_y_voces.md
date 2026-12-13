# Ideas de personaje y voces de IA (Fish Audio)

## Ideas de protagonista (tu propio "Thevan")

La idea es repetir la fórmula: un niño solitario del pueblo con un rasgo visual que se reconozca al instante.
Cada opción es distinta a Thevan (casco negro, camiseta negra y pantalón blanco).

| # | Nombre | Look (avatar de bloques) | Rasgo / "su cosa" | Gancho de ejemplo |
|---|--------|--------------------------|-------------------|-------------------|
| 1 | **Pipo** | Gorra amarilla al revés, sudadera roja, short azul, curitas en las rodillas | Siempre se cae y se lastima, pero nunca se rinde | "En este pueblo todos tienen un perro… menos yo. Yo soy Pipo." |
| 2 | **Nico** | Lentes grandes redondos, chaleco verde, mochila enorme | El que lo sabe todo, pero nadie lo invita | "En este pueblo a todos los invitan a los cumpleaños… menos a mí." |
| 3 | **Tito** | Bufanda naranja larguísima (aunque haga calor), gorro de lana gris | Friolento, lleva la bufanda en cada escena | "En este pueblo todos tienen abuelos… menos yo." |
| 4 | **Bruno** | Audífonos azules gigantes, camiseta morada, tenis blancos | Nunca se quita los audífonos; descubre cosas oyendo | "En este pueblo todos tienen un mejor amigo… menos yo." |
| 5 | **Lalo** | Pelo de bloque parado y despeinado, overol de mezclilla, un solo calcetín de color | Despistado, siempre llega tarde | "En este pueblo todos llegan a tiempo… menos yo." |

**Recomendación: Pipo o Tito.** Tienen un accesorio de color fuerte (gorra amarilla o bufanda naranja) que se ve bien en miniatura y contrasta con el pueblo de colores cálidos.

**Elenco secundario recurrente** (personajes propios, no copiados):
- **La mamá:** enfermera o taxista, siempre trabajando. Da el motivo emocional.
- **Doña Chela, la de los tamales:** el equivalente a "la panadera". Es el corazón del pueblo.
- **Don Ramiro, el del kiosko:** el viejo sabio, con bigote blanco y sombrero.
- **Los gemelos Toño y Toña:** los "populares" del pueblo, que siempre lo tienen todo.
- **Firulais:** la mascota (o una piedra con ojitos, como chiste recurrente).

## Voces de Fish Audio

Todas son voces públicas, genéricas y de niño en español, no clonadas de un actor o persona real.
Descarté a propósito las voces de personajes famosos (El Chavo, Bob Esponja, Goku…) para evitar reclamos de derechos.
Las muestras están en `muestras_voces/`, generadas con el modelo gratuito `s2.1-pro-free`.

| Muestra | Voz en Fish Audio | ID (`reference_id`) | Usos | Estilo | Encaja para… |
|---------|-------------------|---------------------|------|--------|--------------|
| `2_nino_inocente.mp3` | NIÑO | `f71f1988fce84c6badfb36a7102d4ba4` | 7,6 K | Inocente, sincero, suave | **La más parecida al tono melancólico-tierno.** Primera opción |
| `3_nino_suave_emotivo.mp3` | Niño | `fa6dc260fa614036a7c526c43955f54b` | 11,6 K | Suave, íntimo, empático | Historias tristes (estilo Navidad o barquitos) |
| `1_nino_dulce.mp3` | Niño | `541dad35db004c03a11e33c439fad693` | 27,9 K | Dulce, enérgico, expresivo | Historias cómicas (estilo de la foto) |
| `4_nino_sincero.mp3` | niño | `1dd449e1a6a74b99b5b41a72039b00b3` | 3,1 K | Claro, sincero, con urgencia | Partes de tensión (el niño perdido) |
| `5_nino_alegre.mp3` | niño | `e26d4ef6dec14d7494a8b54992317623` | 6,4 K | Alegre, brillante | Finales felices y llamada a la acción |
| `6_nino_agudo_jugueton.mp3` | niño | `c446469aecc546cb87f7a4feafb656b0` | 2,9 K | Agudo, juguetón, acento latino | Personaje secundario (un amigo o un gemelo) |

**Sugerencia:** usa **una sola voz** para el protagonista en todos los videos (así se vuelve tu marca). Prueba con la `2` o la `3`.
La `6` puede servir para un personaje secundario.

### Cómo usarlas
- En la web de Fish Audio: busca la voz por su ID (o ábrela en `fish.audio/m/<ID>`), pega el guion y genera.
- Por la API: `POST https://api.fish.audio/v1/tts` con `{"text": "...", "reference_id": "<ID>"}`.
  El modelo gratuito se elige con el encabezado `model: s2.1-pro-free`.
- Tip de ritmo: Thevan habla rápido (unas 2,5–3 palabras por segundo). Escribe frases cortas y usa "…" para las pausas dramáticas del "…menos yo".
