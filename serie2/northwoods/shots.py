"""Tomas del vídeo 'Operación Northwoods': cada toma = (imagen IA, foco). Tiempos sacados de la voz."""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, 'audio/timing.json')))
START = [0.0]
for d in T['durs']: START.append(START[-1] + d)
TOTAL = START[-1] + .35
def cue(seg, word, k=0):
    ws = [w for w in T['words'][seg] if w['w'].lower().strip('.,¿?¡!') == word.lower()]
    return START[seg] + ws[k]['t']
S = lambda seg: START[seg]
# (inicio, imagen, foco opcional[, efecto])
SEQ = [(0.0, 0, None), (cue(0, 'firmaron'), 1, None),
       (S(1), 2, None), (cue(1, 'documento'), 3, None),
       (S(2), 4, None), (cue(2, 'pasaba'), 8, None),
       (S(3), 6, None), (cue(3, 'ciento'), 5, None),
       (S(4), 7, None), (cue(4, 'excusa'), 9, None),
       (S(5), 10, None),
       (S(6), 11, None), (cue(6, 'funerales'), 12, None),
       (S(7), 13, None), (cue(7, 'Washington'), 14, None),
       (S(8), 15, None), (cue(8, 'controlado'), 16, None),
       (S(9), 17, None), (cue(9, 'presentaron'), 18, None),
       (S(10), 19, None), (cue(10, 'Lemnitzer'), 20, None),
       (S(11), 21, None), (cue(11, '1997'), 22, None),
       (S(12), 23, None), (cue(12, 'Te'), 24, None)]
def bounds():
    ts = [s[0] for s in SEQ] + [TOTAL]
    return [(ts[i], ts[i + 1], SEQ[i]) for i in range(len(SEQ))]
