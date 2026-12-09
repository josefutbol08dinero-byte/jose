"""Montaje con escenas estilo caricatura 3D (IA) + movimiento de cámara virtual + capas de comp.py."""
import importlib.util, os, json, math
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('comp', os.path.join(HERE, 'comp.py')); C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
FOCUS = json.load(open(os.path.join(HERE, 'ai/focus.json'))) if os.path.exists(os.path.join(HERE, 'ai/focus.json')) else {}
_IM = {}
def img(i):
    if i not in _IM: _IM[i] = Image.open(os.path.join(HERE, f'ai/s{i:02d}.png')).convert('RGB')
    return _IM[i]
def plan(i, dur):
    fx, fy = FOCUS.get(str(i), [.5, .5])           # centro de interés (rostros)
    A = ((.5, .5, 1.0), (.5, .5, 1.12))              # plano general con empuje
    Bm = ((fx - .06, fy, 1.55), (fx + .06, fy, 1.7))  # plano medio con paneo
    Cc = ((fx, fy - .03, 2.0), (fx, fy, 2.25))       # primer plano
    moves = [A] if dur < 1.3 else [A, Bm] if dur < 2.6 else [A, Bm, Cc]
    n = len(moves); return [(dur * k / n, dur * (k + 1) / n, *moves[k]) for k in range(n)]
SH = C.SHOTS
def frame_for(t):
    for i, (t0, t1, fn) in enumerate(SH):
        if t0 <= t < t1 or i == len(SH) - 1:
            for a, b, p0, p1 in plan(i, t1 - t0):
                if a <= t - t0 < b or b == t1 - t0:
                    k = (t - t0 - a) / (b - a); k = k * k * (3 - 2 * k)
                    cx, cy, z = [p0[j] + (p1[j] - p0[j]) * k for j in range(3)]
                    cx += .004 * math.sin(t * 3.1); cy += .004 * math.sin(t * 2.3 + 1)   # cámara en mano
                    S = img(i); W, H = S.size; cw, ch = W / z, H / z
                    x = min(max(cx * W - cw / 2, 0), W - cw); y = min(max(cy * H - ch / 2, 0), H - ch)
                    p = '/tmp/claude-0/s/975350103828/scratchpad/_f.png'; S.crop((x, y, x + cw, y + ch)).save(p, compress_level=1)
                    return i, t - t0 - a, 1.0, p
C.frame_for = frame_for
if __name__ == '__main__':
    C.main(); os.replace(os.path.join(HERE, 'google3d.mp4'), os.path.join(HERE, 'google_pixar.mp4')); print('-> google_pixar.mp4')
