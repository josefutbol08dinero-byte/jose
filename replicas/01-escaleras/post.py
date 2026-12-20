"""Postproducción de la réplica 3D: escala, brillo de LEDs, color, textos, extras y codificación.

Uso:  python3 post.py <carpeta_frames> <salida.mp4> <audio.wav> [t1,t2,...]
Con la lista de tiempos sólo guarda PNG de prueba.
"""
import json
import math
import os
import subprocess
import sys
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timeline import FPS, DUR, OBS_RED, SPOT, MOT_SLEEP, MOT_WAKE, MOT_TIRED  # noqa: E402

W, H = 1080, 1920
NF = int(DUR * FPS)
FONT = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", 38)
ZFONT = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", 30)
LABELS = ["OBSESIÓN", "DISCIPLINA", "MOTIVACIÓN"]
WHITE = (250, 250, 252)
RED = (255, 62, 58)
GOLD = (255, 196, 56)
TRACK = 4

_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.45 * np.clip(((_xx - W / 2) / (W * 0.85)) ** 2 + ((_yy - H * 0.5) / (H * 0.8)) ** 2, 0, 1))[..., None]
_rng = np.random.default_rng(3)
GRAIN = [(_rng.standard_normal((H // 2, W // 2)).astype(np.float32) * 0.012) for _ in range(6)]


def smooth(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def ramp(t, a, b):
    return smooth((t - a) / (b - a))


def lerpc(a, b, w):
    return tuple(int(round(x + (y - x) * w)) for x, y in zip(a, b))


def text_w(s, font, track):
    return sum(font.getlength(c) for c in s) + track * (len(s) - 1)


def draw_text(d, x, y, s, font, fill, track=TRACK, stroke=4, alpha=255):
    for c in s:
        d.text((x, y), c, font=font, fill=(*fill, alpha), stroke_width=stroke, stroke_fill=(8, 8, 10, alpha))
        x += font.getlength(c) + track


def bloom(img):
    lum = img.max(axis=2, keepdims=True)
    hi = img * np.clip((lum - 0.72) / 0.28, 0, 1)
    small = hi[::4, ::4]
    b = gaussian_filter(small, (5, 5, 0)) * 0.55 + gaussian_filter(small, (18, 18, 0)) * 0.45
    b = np.repeat(np.repeat(b, 4, axis=0), 4, axis=1)[:H, :W]
    return img + b * 0.55


def grade(img):
    img = img * np.array([1.035, 1.0, 0.93], np.float32)            # cálido
    img = np.clip(img, 0, None)
    img = img / (1 + 0.08 * img)                                     # hombro suave
    img = (img - 0.5) * 1.06 + 0.5                                   # algo de contraste
    return img


def gold_aura(img, x, y, t, ppm):
    k = ramp(t, SPOT, SPOT + 0.4)
    if k <= 0:
        return img
    r = 0.55 * ppm
    cy = y + 0.45 * ppm
    x0, x1 = int(max(0, x - 3 * r)), int(min(W, x + 3 * r))
    y0, y1 = int(max(0, cy - 3 * r)), int(min(H, cy + 3 * r))
    xx, yy = _xx[y0:y1, x0:x1], _yy[y0:y1, x0:x1]
    d2 = ((xx - x) ** 2 + ((yy - cy) * 0.75) ** 2) / (r * r)
    a = np.exp(-d2 * 1.4)[..., None] * (0.30 + 0.06 * math.sin(t * 6)) * k
    img[y0:y1, x0:x1] += a * np.array([1.0, 0.72, 0.22], np.float32)
    return img


def overlay(im, info):
    t = info["t"]
    d = ImageDraw.Draw(im, "RGBA")
    heads = info["heads"]
    exs = info["ex"]
    # extras de Motivación
    hx, hy, ppm = heads[2]
    ex = exs[2]
    if ex.get("zzz"):
        for k in range(3):
            age = ((t - MOT_SLEEP) * 0.7 + k / 3) % 1.0
            sz = int(18 + 22 * age)
            f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", sz)
            d.text((hx + 30 + age * 50, hy - 20 - age * 110), "Z", font=f, fill=(255, 255, 255, int(255 * (1 - age))),
                   stroke_width=3, stroke_fill=(8, 8, 10, int(255 * (1 - age))))
    if ex.get("alert"):
        a = int(255 * max(0.0, 1 - (t - MOT_WAKE) / 0.6))
        cx, cy = hx, hy + 0.12 * ppm
        for j in range(7):
            ang = -math.pi / 2 + (j - 3) * 0.36
            r0, r1 = 0.20 * ppm, 0.34 * ppm
            d.line([(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0), (cx + math.cos(ang) * r1, cy + math.sin(ang) * r1)],
                   fill=(255, 255, 255, a), width=5)
    if ex.get("sweat"):
        for k in range(3):
            age = ((t - MOT_TIRED) * 1.3 + k / 3) % 1.0
            x = hx + (-0.12 + 0.12 * k) * ppm
            y = hy + 0.05 * ppm + age * 0.25 * ppm
            a = int(230 * (1 - age))
            rr = 6
            d.ellipse([x - rr, y - rr, x + rr, y + rr * 1.4], fill=(170, 215, 255, a), outline=(20, 40, 70, a), width=2)
            d.polygon([(x - rr * 0.8, y - rr * 0.3), (x + rr * 0.8, y - rr * 0.3), (x, y - rr * 2.2)], fill=(170, 215, 255, a))
    # etiquetas
    boxes = []
    for s in range(3):
        hx, hy, ppm = heads[s]
        col = WHITE if s == 1 else GOLD
        if s == 0:
            col = lerpc(WHITE, RED, ramp(t, OBS_RED, OBS_RED + 0.4))
        lab = LABELS[s]
        tw = text_w(lab, FONT, TRACK)
        x = hx - tw / 2
        y = hy - 50
        x = max(22, min(W - 22 - tw, x))
        boxes.append([x, y, tw])
    # evita que se pisen: separa verticalmente si se solapan
    order = sorted(range(3), key=lambda i: boxes[i][1])
    for a_i in range(3):
        for b_i in range(a_i + 1, 3):
            a, b = boxes[order[a_i]], boxes[order[b_i]]
            if a[0] < b[0] + b[2] and b[0] < a[0] + a[2] and abs(a[1] - b[1]) < 50:
                b[1] = a[1] + 50
    for s in range(3):
        x, y, tw = boxes[s]
        col = WHITE if s == 1 else GOLD
        if s == 0:
            col = lerpc(WHITE, RED, ramp(t, OBS_RED, OBS_RED + 0.4))
        draw_text(d, x + 3, y + 4, LABELS[s], FONT, (0, 0, 0), stroke=4, alpha=110)
        draw_text(d, x, y, LABELS[s], FONT, col)
    return im


def process(f, folder):
    png = os.path.join(folder, f"f_{f:04d}.png")
    with open(png[:-4] + ".json") as fh:
        info = json.load(fh)
    im = Image.open(png).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.LANCZOS)
    img = np.asarray(im, np.float32) / 255.0
    img = bloom(img)
    hx, hy, ppm = info["heads"][1]
    img = gold_aura(img, hx, hy, info["t"], ppm)
    img = grade(img) * VIG
    g = GRAIN[f % len(GRAIN)]
    img = img + np.repeat(np.repeat(g, 2, 0), 2, 1)[..., None]
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8))
    im = overlay(im, info)
    return np.asarray(im.convert("RGB")).tobytes()


def _job(args):
    return process(*args)


def main():
    folder, out, audio = sys.argv[1], sys.argv[2], sys.argv[3]
    if len(sys.argv) > 4:
        for tt in sys.argv[4].split(","):
            f = min(NF - 1, int(round(float(tt) * FPS)))
            Image.frombytes("RGB", (W, H), process(f, folder)).save(f"post_{tt}.png")
        return
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", audio, "-c:v", "libx264", "-preset", "slow", "-crf", "20",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for k, fr in enumerate(pool.imap(_job, [(f, folder) for f in range(NF)], chunksize=4)):
            proc.stdin.write(fr)
            if k % 90 == 0:
                print("frame", k, "/", NF, flush=True)
    proc.stdin.close()
    proc.wait()
    print("video ok", out)


if __name__ == "__main__":
    main()
