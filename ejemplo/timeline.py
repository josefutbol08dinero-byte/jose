"""Línea de tiempo compartida entre el video y el audio (segundos)."""
W, H, FPS = 1080, 1920, 30
DUR = 21.0

BPM = 140
BEAT = 60 / BPM
BAR = 4 * BEAT
STEP = BEAT / 4

DROP = 14.0                 # Disciplina se levanta con aura -> drop phonk
G0 = DROP - 8 * BAR         # arranca el ritmo
CUT = G0 + 7 * BAR          # la música se corta: Disciplina cae de rodillas
FINISH = DROP + 2 * BAR     # Disciplina cruza la meta -> golpe de aura

RUN_START = 0.5

SLEEP_SIT = 3.2             # Pereza se sienta
SLEEP_LIE = 4.0             # Pereza se acuesta a dormir
X_PEREZA = 4.6

PHONE = 6.4                 # Celular saca el teléfono
X_PHONE = 7.6

EGO_TRIP = 10.3             # Ego tropieza
EGO_LAND = 10.9             # Ego cae de cara
X_EGO = 11.5

KNEEL = CUT
HEART = [CUT + 0.45, CUT + 1.05]
