# Prompts de video 3D por escena (9:16)

Pensados para Runway, Kling, Luma, Veo, Pika, etc. Están en inglés porque suelen rendir mejor. La narración en español ya está generada en `pack/audio/<historia>/sN.wav`.

## Bloque de estilo (pégalo al inicio de CADA prompt)
> Stylized 3D animated short, cinematic diorama look, Pixar-like characters with simplified faceless silhouettes, dramatic volumetric lighting, shallow depth of field, rich film grain, vertical 9:16, 24 fps, smooth dynamic camera, no text, no subtitles, no logos.

## Consejos
- Los modelos de video generan clips de 5–10 s. Las escenas de más de 10 s van divididas en **A** y **B**: genera dos clips y únelos.
- Usa el mismo "Bloque de estilo" y la misma paleta en todas las escenas de una historia para mantener coherencia.
- Si el modelo lo permite, usa la imagen del último fotograma como inicio de la siguiente escena.
- Subtítulos: añádelos al editar (CapCut) con la narración. No los pidas al modelo.
- Voz usada: Cartesia "Dario", la mejor voz en español sin tener que pagar. Es clara y natural, pero en TikTok conviene subirle un 5–8 % la velocidad al montar.

---

## 1. EL ROBO DE LOS MARCOS VACÍOS · paleta azul noche, dorado, rojo alarma
Audio: `pack/audio/gardner/`

| Escena | Duración audio | Prompt |
|---|---|---|
| 1 Gancho | 6.8 s | Overhead shot of a dark luxurious museum at night, two silhouetted figures in police caps and uniforms walk to the front door, a giant glowing digital "81" counter-like clock reflection on the marble floor, tense mood, deep blue and gold palette. |
| 2 Boston | 8.4 s | Low angle, slow push-in on two security guards in a small museum lobby opening a heavy door for two fake police officers, close-up on shiny gold badges, guards smile naively, warm lamp light against cold blue night outside, Boston 1990 vibe. |
| 3 Sótano | 5.8 s | Dim basement, two guards sitting back to back wrapped in grey tape, red alarm light pulsing on the walls, a huge antique clock ticking in the foreground, claustrophobic handheld camera. |
| 4 Robo | 8.4 s | Fast tracking shot through museum galleries, framed paintings peel out of their golden frames and float away in a swirl of dust, thieves' shadows moving quickly across the walls, glitch-like cinematic energy. |
| 5 Final (A, 8 s) | 17.5 s | Slow dolly toward a single empty golden frame on a museum wall, dust particles drifting in a warm spotlight, mournful atmosphere. |
| 5 Final (B, 9 s) | | Camera pulls back to reveal a whole gallery of empty frames still hanging in perfect order, a lone visitor silhouette staring at the empty frames, soft golden light, quiet and eerie. |

---

## 2. EL ROBO QUE HIZO FAMOSA A LA MONA LISA · paleta sepia parisino, verde bosque
Audio: `pack/audio/mona-lisa/`

| Escena | Duración audio | Prompt |
|---|---|---|
| 1 Gancho | 5.0 s | Grand gallery of the Louvre in early 1900s style, a bare wall with four empty hooks where a famous portrait should hang, a guard walking past without noticing, dusty sunlight beams, sepia tones. |
| 2 Armario (A, 9 s) | 9.4 s | A small worker in a smock sneaks into a narrow cleaning closet while the museum is closing, a night guard walking by, time-lapse of light changing from day to dusk, comedic suspense. |
| 3 Robo (A, 9 s) | 9.4 s | In the empty dawn museum, the worker lifts a small framed portrait off the wall, hides it under his smock and walks calmly through a side door into misty Paris streets, then a caricatured Picasso being questioned by police, newspapers flying. |
| 4 Baúl | 6.6 s | A humble Paris attic room, the worker opens an old wooden trunk and the portrait glows inside, calendar pages flipping to show two years passing, then a train rolling toward Florence at sunrise. |
| 5 Final (A, 9 s) | 9.1 s | Police arrest a man in a Florence art dealer's office, then the camera whips up to a huge crowd lining up at a museum to see the portrait, the line growing endlessly, flashbulbs, golden hour, triumphant mood. |

---

## 3. EL ATRACO "IMPOSIBLE" CAÍDO POR UN SÁNDWICH · paleta negro, turquesa, destellos de diamante
Audio: `pack/audio/amberes/`

| Escena | Duración audio | Prompt |
|---|---|---|
| 1 Gancho | 7.8 s | Macro shot of a giant vault door with ten glowing layers of security locks and lasers, then a cartoonish half-eaten sandwich dropping onto a shiny floor in slow motion, sleek heist-movie lighting, black and turquoise. |
| 2 Seguridad (A, 8 s) | 8.4 s | Cutaway cross-section of a diamond center building, thermal sensors, magnetic fields and infrared beams drawn as glowing layers of light surrounding a vault, futuristic and clean. |
| 3 Oficina | 7.9 s | Elegant man in a tailored suit rents an office in a diamond building, shaking hands with a manager, time-lapse of seasons changing outside the window, calm confident smile, cinematic. |
| 4 Robo (A, 10 s) | 10.6 s | Weekend night inside a vault, safe deposit boxes opening one by one, sparkling diamonds floating in the air, quick cuts of shadowy thieves with flashlights, Ocean's Eleven energy. |
| 5 Final (A, 10 s) | 11.6 s | Black trash bags tossed in a dark forest at dawn, a neighbor finds them, close-up of a half-eaten sandwich, a DNA helix rises over it in glowing turquoise, then handcuffs closing and an empty vault. |

---

## 4. EL HOMBRE QUE SE LANZÓ DE UN AVIÓN CON 200.000 DÓLARES · paleta cielo nocturno, azul cobalto, lluvia
Audio: `pack/audio/cooper/`

| Escena | Duración audio | Prompt |
|---|---|---|
| 1 Gancho | 6.8 s | A 1970s Boeing 727 flying through storm clouds at night, its rear stairs slowly lowering, rain streaking past, a mysterious silhouette standing at the opening, dramatic blue lightning. |
| 2 Nota (A, 9 s) | 8.8 s | Interior of a vintage airliner, a man in a dark suit and sunglasses with a briefcase calmly hands a folded note to a flight attendant, her expression turning to fear, tense close-ups, 1971 retro colors. |
| 3 Rescate | 6.8 s | Airport tarmac at night, a bag of cash and four parachutes being carried up the airstair, passengers walking down in single file, cold floodlights. |
| 4 Salto (A, 6 s + B, 6 s) | 11.9 s | A: The plane takes off again into stormy darkness. B: The rear stairs open, the man in the suit steps out and falls into the rain-filled black sky, parachute opening far below; then FBI aircraft sweeping searchlights over a dark forest. |
| 5 Final (A, 6 s + B, 6 s) | 11.7 s | A: A small boy playing on a sandy riverbank at golden hour finds moldy green banknotes half-buried. B: Close-up on the bills as serial numbers glow, the camera pulls back to a vast empty river valley and a dark sky, unanswered mystery. |

---

## Notas de verificación (datos reales)
- Gardner, 1990: 13 obras, 81 minutos y unos 500 M USD (estimación). Nadie ha sido condenado y los marcos siguen colgados vacíos.
- Mona Lisa, 1911: Peruggia trabajaba en el Louvre. La recuperaron en Florencia en 1913. Picasso fue interrogado.
- Amberes, 2003: se citan unos 100 M USD en valor (según la fuente puede variar). Notarbartolo fue condenado a 10 años. La evidencia se halló en basura abandonada.
- D. B. Cooper, 1971: rescate de 200.000 USD. En 1980 un niño halló unos 5.800 USD con números de serie coincidentes. La FBI cerró el caso en 2016 sin identificarlo.
