"""Render del video 'Negocios que no parecen rentables' con ilustraciones + subtítulos palabra por palabra.
Uso: python3 render.py [fps] [salida.mp4] [t0 t1]
"""
import json, re, sys, subprocess, os
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = int(sys.argv[1]) if len(sys.argv) > 1 else 60
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'video_mudo.mp4')
W, H = 1080, 1920
T = json.load(open(os.path.join(HERE, 'timing.json')))
WORDS = T['words']
TOTAL = T['total']
T0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
T1 = float(sys.argv[4]) if len(sys.argv) > 4 else TOTAL


def wt(line, prefix, nth=0):
    hits = [w for w in WORDS if w['line'] == line and w['w'].startswith(prefix)]
    if len(hits) <= nth:
        raise ValueError(f'palabra no encontrada: {line} {prefix}')
    return hits[nth]['s'] - 0.04


# (inicio, imagen, (cx, cy, zoom) inicial, (cx, cy, zoom) final)
SHOTS = [
    (0.0,               0, (0.5, 0.5, 1.0), (0.5, 0.45, 1.25)),
    (wt(0, 'Parte'),    1, (0.5, 0.4, 1.25), (0.5, 0.45, 1.0)),
    (wt(1, '¿Alguna'),  2, (0.5, 0.5, 1.0), (0.4, 0.4, 1.3)),
    (wt(2, 'Cumple'),   3, (0.5, 0.17, 2.8), (0.5, 0.17, 3.1)),
    (wt(2, 'bautizos'), 3, (0.5, 0.5, 2.8), (0.45, 0.5, 3.1)),
    (wt(2, 'kermeses'), 3, (0.5, 0.83, 2.8), (0.55, 0.83, 3.1)),
    (wt(3, 'Y'),        4, (0.45, 0.2, 2.0), (0.45, 0.4, 1.1)),
    (wt(4, 'Así'),      5, (0.5, 0.5, 1.0), (0.5, 0.55, 1.2)),
    (wt(4, 'ocho'),     5, (0.5, 0.55, 1.8), (0.5, 0.55, 2.05)),
    (wt(5, 'Su'),       6, (0.5, 0.5, 1.0), (0.5, 0.5, 1.2)),
    (wt(5, 'juguete'),  6, (0.72, 0.55, 1.8), (0.68, 0.55, 2.0)),
    (wt(6, 'El'),       7, (0.5, 0.5, 1.0), (0.5, 0.45, 1.2)),
    (wt(6, 'mil'),      7, (0.8, 0.45, 1.8), (0.75, 0.45, 2.0)),
    (wt(7, 'En'),       8, (0.5, 0.55, 1.0), (0.45, 0.65, 1.3)),
    (wt(8, 'Pero'),     9, (0.55, 0.5, 1.0), (0.55, 0.48, 1.3)),
    (wt(9, 'Las'),     10, (0.5, 0.5, 1.0), (0.35, 0.5, 1.4)),
    (wt(9, 'mesas'),    2, (0.6, 0.75, 1.8), (0.65, 0.7, 2.0)),
    (wt(10, 'Así'),     7, (0.4, 0.4, 1.4), (0.5, 0.45, 1.1)),
    (wt(11, 'Nunca'),   0, (0.5, 0.4, 1.6), (0.5, 0.4, 1.9)),
    (wt(11, 'La'),      7, (0.85, 0.45, 2.0), (0.85, 0.45, 2.2)),
    (wt(11, 'comadre,'), 10, (0.3, 0.5, 1.7), (0.3, 0.5, 1.9)),
    (wt(11, 'vecina,'), 3, (0.5, 0.5, 2.8), (0.4, 0.5, 3.0)),
    (wt(11, 'todo'),    3, (0.5, 0.83, 2.8), (0.6, 0.83, 3.0)),
    (wt(12, 'Hoy'),     1, (0.5, 0.5, 1.0), (0.55, 0.4, 1.2)),
    (wt(12, 'dos'),     1, (0.75, 0.5, 1.8), (0.7, 0.5, 2.0)),
    (wt(13, 'Cada'),    2, (0.35, 0.35, 1.6), (0.35, 0.4, 1.9)),
    (wt(13, 'diciembre'), 7, (0.3, 0.35, 1.6), (0.3, 0.35, 1.9)),
    (wt(14, 'Mientras'), 4, (0.3, 0.55, 1.6), (0.3, 0.55, 1.9)),
    (wt(14, 'él'),      7, (0.6, 0.45, 1.3), (0.6, 0.45, 1.5)),
    (wt(14, 'entre'),   5, (0.4, 0.7, 1.8), (0.4, 0.65, 2.0)),
    (wt(15, 'Sin'),     8, (0.4, 0.7, 1.4), (0.4, 0.7, 1.7)),
    (wt(15, 'cobrando'), 5, (0.55, 0.55, 1.6), (0.6, 0.5, 1.8)),
    (wt(16, 'Y'),       9, (0.55, 0.45, 1.4), (0.55, 0.45, 1.6)),
    (wt(16, 'el'),      5, (0.35, 0.7, 1.5), (0.4, 0.7, 1.8)),
    (wt(16, 'sigue'),   2, (0.35, 0.35, 1.5), (0.4, 0.4, 1.2)),
    (wt(17, '¿Tú'),     9, (0.55, 0.5, 1.0), (0.55, 0.5, 1.35)),
]
SHOTS[0] = (0.0,) + SHOTS[0][1:]

FONT = ImageFont.truetype(os.path.join(HERE, 'fonts', 'luckiest-guy-latin-400-normal.woff'), 118)
IMGS = {}


def img(i):
    if i not in IMGS:
        im = Image.open(os.path.join(HERE, 'img', f'{i:02d}.png')).convert('RGB')
        IMGS[i] = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    return IMGS[i]


def lerp(a, b, k):
    return a + (b - a) * k


def frame_bg(t):
    k = max(j for j, s in enumerate(SHOTS) if s[0] <= t)
    s0, ii, a, b = SHOTS[k]
    s1 = SHOTS[k + 1][0] if k + 1 < len(SHOTS) else TOTAL
    p = min(1.0, max(0.0, (t - s0) / max(0.01, s1 - s0)))
    cx, cy, z = (lerp(a[j], b[j], p) for j in range(3))
    dt = t - s0
    punch = 0.0
    if k > 0 and dt < 0.14:            # golpe de zoom en el corte
        punch = (1 - dt / 0.14) ** 2
        z *= 1 + 0.10 * punch
    im = img(ii)
    iw, ih = im.size
    cw = iw / z
    ch = cw * H / W
    if ch > ih:
        ch = ih; cw = ch * W / H
    x0 = min(max(cx * iw - cw / 2, 0), iw - cw)
    y0 = min(max(cy * ih - ch / 2, 0), ih - ch)
    fr = im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    if punch > 0.05:
        fr = fr.filter(ImageFilter.GaussianBlur(10 * punch))
    return fr


def clean(w):
    w = re.sub(r'[,.:;!]+$', '', w)
    return w.upper()


def caption(fr, t):
    cur = None
    for j, w in enumerate(WORDS):
        nxt = WORDS[j + 1]['s'] if j + 1 < len(WORDS) else w['e'] + 0.5
        end = min(nxt, w['e'] + 0.6)
        if w['s'] - 0.02 <= t < end:
            cur = w
            break
    if not cur:
        return fr
    txt = clean(cur['w'])
    dt = t - cur['s']
    sc = 1.0 + 0.18 * max(0.0, 1 - dt / 0.09)
    size = int(118 * sc)
    f = FONT if size == 118 else FONT.font_variant(size=size)
    d = ImageDraw.Draw(fr)
    bb = d.textbbox((0, 0), txt, font=f, stroke_width=11)
    tw = bb[2] - bb[0]
    if tw > W - 80:
        f = FONT.font_variant(size=int(size * (W - 80) / tw))
        bb = d.textbbox((0, 0), txt, font=f, stroke_width=11)
        tw = bb[2] - bb[0]
    th = bb[3] - bb[1]
    x = (W - tw) / 2 - bb[0]
    y = H * 0.47 - th / 2 - bb[1]
    d.text((x + 6, y + 9), txt, font=f, fill=(0, 0, 0), stroke_width=11, stroke_fill=(0, 0, 0))
    d.text((x, y), txt, font=f, fill=(246, 240, 22), stroke_width=11, stroke_fill=(0, 0, 0))
    return fr


def render(n):
    t = T0 + n / FPS
    return caption(frame_bg(t), t).tobytes()


if __name__ == '__main__':
    N = int(round((T1 - T0) * FPS))
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                           '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow',
                           '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), OUT], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        # por bloques para que la cola de cuadros no llene la memoria
        for s0 in range(0, N, 64):
            for buf in pool.map(render, range(s0, min(N, s0 + 64)), chunksize=4):
                ff.stdin.write(buf)
            if s0 % 640 == 0:
                print(f'frame {s0}/{N}', flush=True)
    ff.stdin.close()
    ff.wait()
    print('listo', OUT)
