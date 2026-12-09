"""Tomas del vídeo 'Victor Lustig / Torre Eiffel': cada toma = (imagen IA, foco). Tiempos sacados de la voz."""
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
SEQ = [(0.0, 0, None), (cue(0, 'loco'), 1, None),
       (S(1), 8, None),
       (S(2), 0, (.62, .3)),
       (S(3), 4, None),
       (S(4), 5, None), (cue(4, 'funcionario'), 6, None),
       (S(5), 7, None),
       (S(6), 8, (.5, .45)),
       (S(7), 9, None),
       (S(8), 10, None), (cue(8, 'corrupto'), 6, (.5, .62)),
       (S(9), 1, (.5, .62)), (cue(9, 'Poisson'), 12, None),
       (S(10), 7, (.3, .45)), (cue(10, 'policía'), 1, (.5, .78)),
       (S(11), 10, (.45, .6)), (cue(11, 'terminó'), 8, (.5, .4), 'bars'),
       (S(12), 0, (.42, .28))]
def bounds():
    ts = [s[0] for s in SEQ] + [TOTAL]
    return [(ts[i], ts[i + 1], SEQ[i]) for i in range(len(SEQ))]
