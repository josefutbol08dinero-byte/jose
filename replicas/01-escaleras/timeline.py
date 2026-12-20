"""Línea de tiempo de la réplica 'Escaleras': Obsesión vs Disciplina vs Motivación."""
W, H, FPS = 1080, 1920, 30
DUR = 18.0

BPM = 112
BEAT = 60 / BPM
BAR = 4 * BEAT
DROP = 8.4                     # drop: Motivación rueda escaleras abajo
G0 = DROP - 4 * BAR            # arranque del ritmo (antes del 0, se recorta)
SPOT = DROP + 3 * BAR          # foco de luz sobre Disciplina

N_STEPS = 20                   # escalones 0..19, rellano = 20

# progreso k (escalón, con decimales) de cada personaje: (tiempo, k)
K_DIS = [(0, 0.5), (0.3, 0.5), (14.0, 20.4), (14.6, 20.9)]
K_OBS = [(0, 0.5), (0.3, 0.5), (3.0, 7.2), (6.0, 11.4), (6.8, 12.1), (8.4, 13.2),
         (9.5, 14.3), (12.0, 17.4), (14.3, 20.3), (14.9, 20.6)]
K_MOT = [(0, 0.5), (0.3, 0.5), (1.4, 5.2), (2.0, 3.6), (2.6, 3.6), (4.6, 8.2), (5.2, 6.6),
         (5.8, 6.6), (8.3, 12.2), (9.4, 8.0), (12.6, 8.0), (15.0, 20.4), (15.5, 20.7)]

OBS_RED = 1.5                  # Obsesión empieza a lastimarse
OBS_DROP1 = 6.8                # pierde el primer pedazo (escalón ~12)
OBS_DROP2 = 9.5                # pierde el segundo (escalón ~14) y se arrastra
OBS_CRAWL = 9.4
OBS_SLUMP = 14.4

MOT_FALLS = [(1.4, 2.0), (4.6, 5.2), (DROP, 9.4)]   # (empieza, termina) cada caída
MOT_SIT = 9.6
MOT_SLEEP = 10.3
MOT_WAKE = 12.6
MOT_TIRED = 15.0


def interp(keys, t):
    if t <= keys[0][0]:
        return keys[0][1]
    for (ta, va), (tb, vb) in zip(keys, keys[1:]):
        if t <= tb:
            return va + (vb - va) * (t - ta) / (tb - ta)
    return keys[-1][1]
