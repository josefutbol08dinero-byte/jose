"""Tomas del vídeo 'Ronald Wayne / Apple': cada toma = (imagen IA, foco). Tiempos sacados de la voz."""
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
# (inicio, imagen, foco opcional)
SEQ = [(0.0, 0, None), (cue(0, 'ochocientos'), 2, None),
       (S(1), 3, None), (cue(1, 'Ronald'), 1, None),
       (S(2), 4, None), (cue(2, 'dinero'), 5, None),
       (S(3), 6, None),
       (S(4), 8, None), (cue(4, 'contrato'), 0, (.45, .75)),
       (S(5), 5, (.5, .72)),
       (S(6), 7, None), (cue(6, 'préstamo'), 12, None),
       (cue(7, 'casa'), 9, None),
       (S(8), 10, None), (cue(8, 'ochocientos'), 11, None), (cue(8, 'quinientos'), 2, (.3, .45)),
       (S(9), 0, (.4, .78)), (cue(9, 'millón'), 3, None),
       (S(10), 13, None), (cue(10, 'Nevada'), 14, None),
       (S(11), 15, None)]
def bounds():
    ts = [s[0] for s in SEQ] + [TOTAL]
    return [(ts[i], ts[i + 1], SEQ[i]) for i in range(len(SEQ))]
