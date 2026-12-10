"""Montaje Northwoods: imágenes IA + cámara virtual (general -> medio -> primer plano) + capas de comp.py."""
import importlib.util, os, json, math
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('comp', os.path.join(HERE, 'comp.py')); C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
FOCUS = {}
_IM = {}
def img(i):
    if i not in _IM: _IM[i] = (lambda m: m.crop((0, 0, m.width, int(m.height * .955))))(Image.open(os.path.join(HERE, f'ai/s{i:02d}.jpg')).convert('RGB'))
    return _IM[i]
def plan(fx, fy, dur):
    A = ((.5, .5, 1.0), (.5, .5, 1.12))
    Bm = ((fx - .05, fy, 1.25), (fx + .05, fy, 1.35))
    Cc = ((fx, fy - .03, 1.45), (fx, fy, 1.55))
    moves = [A] if dur < 1.3 else [A, Bm] if dur < 2.6 else [A, Bm, Cc]
    n = len(moves); return [(dur * k / n, dur * (k + 1) / n, *moves[k]) for k in range(n)]
SH = C.SHOTS
from PIL import ImageDraw, ImageEnhance
def bars(fr):
    fr = ImageEnhance.Color(ImageEnhance.Brightness(fr).enhance(.7)).enhance(.45).convert('RGB')
    d = ImageDraw.Draw(fr); w, h = fr.size; n = 6; bw = w * .045
    for k in range(n):
        x = (k + .5) * w / n
        d.rectangle([x - bw / 2, 0, x + bw / 2, h], fill=(48, 50, 56)); d.rectangle([x - bw / 2, 0, x - bw / 2 + bw * .25, h], fill=(110, 112, 120))
    for yy in (h * .18, h * .82): d.rectangle([0, yy - bw / 2, w, yy + bw / 2], fill=(48, 50, 56))
    return fr
TMP = '/tmp/claude-0/s/975350103828/scratchpad/_fa.png'
def frame_for(t):
    for i, (t0, t1, sq) in enumerate(SH):
        im_i, foc = sq[1], sq[2]; fx_ = sq[3] if len(sq) > 3 else None
        if t0 <= t < t1 or i == len(SH) - 1:
            fx, fy = foc or FOCUS.get(str(im_i), [.5, .42])
            # si la imagen se repite con foco propio, arrancar ya en plano medio para que no parezca igual
            ps = plan(fx, fy, t1 - t0)
            if foc: ps = [(a, b, (p0[0] * .3 + fx * .7, p0[1] * .3 + fy * .7, max(p0[2], 1.2)), p1) for a, b, p0, p1 in ps]
            for a, b, p0, p1 in ps:
                if a <= t - t0 < b or b == t1 - t0:
                    k = min(1, (t - t0 - a) / (b - a)); k = k * k * (3 - 2 * k)
                    cx, cy, z = [p0[j] + (p1[j] - p0[j]) * k for j in range(3)]
                    cx += .004 * math.sin(t * 3.1); cy += .004 * math.sin(t * 2.3 + 1)
                    S = img(im_i); W, H = S.size; cw, ch = W / z, H / z
                    x = min(max(cx * W - cw / 2, 0), W - cw); y = min(max(cy * H - ch / 2, 0), H - ch)
                    fr = S.crop((x, y, x + cw, y + ch))
                    if fx_ == 'bars': fr = bars(fr)
                    fr.save(TMP, compress_level=1)
                    return i, t - t0 - a, 1.0, TMP
C.frame_for = frame_for
if __name__ == '__main__':
    C.main(); os.replace(os.path.join(HERE, 'nw_raw.mp4'), os.path.join(HERE, 'northwoods.mp4')); print('-> northwoods.mp4')
