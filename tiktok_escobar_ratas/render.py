"""Animación 2D estilo 'low-poly cartoon' hecha 100% con Python (Pillow) + ffmpeg. Sin IA de pago.
Uso:  python3 render.py [preview]      (preview = solo 12 fotogramas de prueba)
"""
import json, math, random, subprocess, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, S, FPS = 720, 1280, 2, 30
HQ = os.environ.get('HQ') == '1'          # modo alta calidad: 60 fps y salida 1080x1920
if HQ: FPS = 60
OW, OH = (1080, 1920) if HQ else (W, H)
T = json.load(open('audio/timing.json'))
DURS, WORDS = T['durs'], T['words']
import os as _os
PAD, VOICE_DELAY = float(_os.environ.get('VOICE_PAD', 0.5)), float(_os.environ.get('VOICE_DELAY', 0.12))
START, acc = [], 0.0
for d in DURS:
    START.append(acc); acc += d + PAD
TOTAL = acc + 0.4
NFR = int(TOTAL * FPS)

# ---------- utilidades ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, t): return a + (b - a) * t
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3
def eio(t): t = clamp(t); return 3 * t * t - 2 * t * t * t
def back(t):
    t = clamp(t); c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def mix(c1, c2, t): return tuple(int(lerp(a, b, t)) for a, b in zip(c1, c2))
def shade(c, k): return tuple(int(clamp(v * k, 0, 255)) for v in c)

FONT_B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
_fonts = {}
def font(sz):
    sz = int(sz)
    if sz not in _fonts: _fonts[sz] = ImageFont.truetype(FONT_B, sz)
    return _fonts[sz]

GOLD, RED, BILL = (246, 198, 66), (222, 62, 58), (74, 156, 88)
SKIN, HATC, JACK = (226, 176, 136), (208, 184, 134), (104, 66, 52)

_grad = {}
def grad(w, h, top, bot):
    k = (w, h, top, bot)
    if k not in _grad:
        a = np.linspace(0, 1, h * S)[:, None, None]
        arr = (np.array(top)[None, None, :] * (1 - a) + np.array(bot)[None, None, :] * a)
        arr = np.repeat(arr, w * S, axis=1).astype(np.uint8)
        _grad[k] = Image.fromarray(arr, 'RGB')
    return _grad[k]

class Cv:
    def __init__(s):
        s.im = Image.new('RGB', (W * S, H * S)); s.d = ImageDraw.Draw(s.im, 'RGBA'); s.ox = s.oy = 0
    def P(s, x, y): return ((x + s.ox) * S, (y + s.oy) * S)
    def bg(s, img, x=0, y=0): s.im.paste(img, (int((x + s.ox) * S), int((y + s.oy) * S))); s.d = ImageDraw.Draw(s.im, 'RGBA')
    def poly(s, pts, f): s.d.polygon([s.P(*p) for p in pts], fill=f)
    def ell(s, x0, y0, x1, y1, f, o=None, w=1):
        (a0, b0), (a1, b1) = s.P(x0, y0), s.P(x1, y1)
        if a1 < a0: a0, a1 = a1, a0
        if b1 < b0: b0, b1 = b1, b0
        s.d.ellipse([a0, b0, a1, b1], fill=f, outline=o, width=int(w * S))
    def rr(s, x0, y0, x1, y1, r, f, o=None, w=1):
        (a0, b0), (a1, b1) = s.P(x0, y0), s.P(x1, y1)
        if a1 < a0: a0, a1 = a1, a0
        if b1 < b0: b0, b1 = b1, b0
        rr_ = max(0, min(r * S, (a1 - a0) / 2, (b1 - b0) / 2))
        try: s.d.rounded_rectangle([a0, b0, a1, b1], radius=rr_, fill=f, outline=o, width=int(w * S))
        except ValueError:
            try: s.d.rectangle([a0, b0, max(a1, a0), max(b1, b0)], fill=f)
            except Exception: pass
    def ln(s, pts, f, w=2):
        s.d.line([s.P(*p) for p in pts], fill=f, width=int(w * S), joint='curve')
    def tx(s, x, y, t, sz, f=(255, 255, 255), a='mm', sh=None):
        if sh: s.d.text(s.P(x + 2, y + 3), t, font=font(sz * S), fill=sh, anchor=a)
        s.d.text(s.P(x, y), t, font=font(sz * S), fill=f, anchor=a)
    def layer_paste(s, layer, cx, cy):
        s.im.paste(layer, (int((cx + s.ox) * S - layer.width / 2), int((cy + s.oy) * S - layer.height / 2)), layer)
        s.d = ImageDraw.Draw(s.im, 'RGBA')

def stamp(cv, text, cx, cy, size, color, angle, scale, alpha=255):
    pw, ph = int(size * len(text) * 0.78 + 60), int(size * 1.7)
    ly = Image.new('RGBA', (pw * S, ph * S), (0, 0, 0, 0)); d = ImageDraw.Draw(ly)
    d.rounded_rectangle([6 * S, 6 * S, (pw - 6) * S, (ph - 6) * S], radius=14 * S, outline=color + (alpha,), width=int(9 * S))
    d.rounded_rectangle([20 * S, 20 * S, (pw - 20) * S, (ph - 20) * S], radius=8 * S, outline=color + (alpha,), width=int(3 * S))
    d.text((pw * S / 2, ph * S / 2), text, font=font(size * S), fill=color + (alpha,), anchor='mm')
    ly = ly.rotate(angle, expand=True, resample=Image.BICUBIC)
    ly = ly.resize((int(ly.width * scale), int(ly.height * scale)), Image.BICUBIC)
    cv.layer_paste(ly, cx, cy)

# ---------- personajes y objetos ----------
def bundle(cv, x, y, w, h, gray=0.0, k=1.0):
    if w < 14 or h < 14: return
    base = mix(shade(BILL, k), (96, 98, 100), gray)
    cv.rr(x, y, x + w, y + h, 6, shade(base, 0.62))
    cv.rr(x, y, x + w, y + h - h * 0.14, 6, base)
    cv.rr(x + 3, y + 3, x + w - 3, y + h * 0.34, 4, shade(base, 1.22))
    bw = w * 0.2
    cv.rr(x + w / 2 - bw / 2, y, x + w / 2 + bw / 2, y + h, 2, mix((238, 226, 190), (150, 150, 150), gray))
    cv.ell(x + w / 2 - h * 0.2, y + h * 0.3, x + w / 2 + h * 0.2, y + h * 0.7, mix((60, 120, 70), (110, 110, 110), gray))

_pile = {}
def pile_items(cx, base, rows, bw, bh, seed=3):
    k = (cx, base, rows, bw, bh)
    if k not in _pile:
        r = random.Random(seed); L = []
        for row in range(rows):
            n = rows - row
            for i in range(n):
                x = cx - n * bw / 2 + i * bw + r.uniform(-4, 4)
                y = base - (row + 1) * bh + r.uniform(-3, 3)
                L.append((x, y, row, i, n, r.random()))
        _pile[k] = L
    return _pile[k]

def pile(cv, cx, base, rows, bw, bh, decay=0.0, t=0.0):
    items = pile_items(cx, base, rows, bw, bh)
    for x, y, row, i, n, rnd in items:
        right_top = (row >= rows - 4) and (i >= n - 3)           # zona que "se pudre"
        g = 0.0
        if right_top: g = clamp(decay * 1.4 - rnd * 0.4)
        k = 0.78 + 0.3 * (row / rows)
        yy = y + (g * 14 if right_top else 0)
        bundle(cv, x, yy, bw, bh, gray=g, k=k)

def rat(cv, x, y, s, d=1, t=0.0, eyes=True):
    wob = math.sin(t * 9) * 2 * s
    cv.ell(x - 30 * s, y - 20 * s + wob, x + 30 * s, y + 10 * s + wob, (12, 10, 14))
    hx = x + d * 30 * s
    cv.ell(hx - 16 * s, y - 16 * s + wob, hx + 16 * s, y + 6 * s + wob, (12, 10, 14))
    cv.poly([(hx + d * 14 * s, y - 8 * s + wob), (hx + d * 34 * s, y - 2 * s + wob), (hx + d * 14 * s, y + 2 * s + wob)], (12, 10, 14))
    cv.ell(hx - 4 * s, y - 26 * s + wob, hx + 8 * s, y - 10 * s + wob, (22, 16, 20))
    pts = [(x - d * 30 * s - d * k * 6 * s, y - 4 * s + math.sin(t * 8 + k) * 6 * s + wob) for k in range(0, 8)]
    cv.ln(pts, (12, 10, 14), 4 * s)
    if eyes:
        ex = hx + d * 6 * s; ey = y - 8 * s + wob
        cv.ell(ex - 9 * s, ey - 9 * s, ex + 9 * s, ey + 9 * s, (255, 40, 40, 70))
        cv.ell(ex - 4 * s, ey - 4 * s, ex + 4 * s, ey + 4 * s, (255, 70, 60))
    for dx in (-18, -4, 10):
        cv.rr(x + dx * s - 3 * s, y + 6 * s + wob, x + dx * s + 3 * s, y + 14 * s, 2, (12, 10, 14))

def man(cv, x, y, s=1.0, turn=1.0, t=0.0, walk=0.0, mood='n', look=(0, 0), arm='down'):
    """Hombre caricaturizado (low-poly). turn: 0 espalda, 1 de frente."""
    sw = math.sin(t * 7) * walk
    cv.ell(x - 66 * s, y - 14 * s, x + 66 * s, y + 14 * s, (0, 0, 0, 90))
    for sx, ph in ((-1, 1), (1, -1)):
        lx = x + sx * 20 * s + ph * sw * 10 * s
        cv.rr(lx - 15 * s, y - 100 * s, lx + 15 * s, y - 4 * s + ph * sw * -4 * s, 8 * s, (44, 42, 56))
        cv.rr(lx - 18 * s, y - 16 * s, lx + 20 * s, y + 2 * s, 7 * s, (24, 22, 28))
    cv.poly([(x - 44 * s, y - 214 * s), (x + 44 * s, y - 214 * s), (x + 54 * s, y - 84 * s), (x - 54 * s, y - 84 * s)], JACK)
    cv.poly([(x + 6 * s, y - 214 * s), (x + 44 * s, y - 214 * s), (x + 54 * s, y - 84 * s), (x + 12 * s, y - 84 * s)], shade(JACK, 0.8))
    cv.poly([(x - 44 * s, y - 214 * s), (x - 20 * s, y - 214 * s), (x - 24 * s, y - 84 * s), (x - 54 * s, y - 84 * s)], shade(JACK, 1.15))
    if turn > 0.45:
        cv.poly([(x - 16 * s, y - 214 * s), (x + 16 * s, y - 214 * s), (x, y - 156 * s)], (240, 238, 232))
        cv.ln([(x - 10 * s, y - 214 * s), (x, y - 190 * s), (x + 10 * s, y - 214 * s)], (200, 196, 190), 3 * s)
    for sx in (-1, 1):
        ax = x + sx * 46 * s
        if arm == 'up' and sx == 1:
            ex, ey = x + 74 * s, y - 250 * s
        elif arm == 'chin' and sx == 1:
            ex, ey = x + 18 * s, y - 236 * s
        else:
            ex, ey = ax + sx * 14 * s + (sw * 8 * s * -sx), y - 116 * s
        cv.ln([(ax, y - 200 * s), (ex, ey)], shade(JACK, 0.95), 26 * s)
        cv.ell(ex - 12 * s, ey - 12 * s, ex + 12 * s, ey + 12 * s, SKIN)
    cv.rr(x - 11 * s, y - 232 * s, x + 11 * s, y - 208 * s, 5 * s, shade(SKIN, 0.9))
    hy = y - 262 * s
    hair = (46, 32, 28)
    if turn <= 0.4:                                               # de espaldas
        cv.ell(x - 40 * s, hy - 40 * s, x + 40 * s, hy + 40 * s, hair)
        cv.ell(x - 38 * s, hy - 38 * s, x + 30 * s, hy + 30 * s, shade(hair, 1.25))
        cv.ell(x - 44 * s, hy - 6 * s, x - 34 * s, hy + 12 * s, shade(SKIN, 0.95)); cv.ell(x + 34 * s, hy - 6 * s, x + 44 * s, hy + 12 * s, shade(SKIN, 0.9))
    else:
        cv.ell(x - 40 * s, hy - 40 * s, x + 40 * s, hy + 40 * s, SKIN)
        cv.ell(x + 4 * s, hy - 34 * s, x + 40 * s, hy + 38 * s, (0, 0, 0, 28))
        cv.ell(x - 44 * s, hy - 6 * s, x - 34 * s, hy + 12 * s, shade(SKIN, 0.95)); cv.ell(x + 34 * s, hy - 6 * s, x + 44 * s, hy + 12 * s, shade(SKIN, 0.9))
        cv.ell(x - 38 * s, hy - 36 * s, x + 38 * s, hy - 10 * s, hair)
        fx = (turn - 1.0) * 34 * s                                # rasgos se desplazan al girar
        fw = 0.55 + 0.45 * clamp((turn - 0.4) / 0.6)
        for sx in (-1, 1):
            ex = x + fx + sx * 16 * s * fw
            cv.ell(ex - 11 * s * fw, hy - 8 * s, ex + 11 * s * fw, hy + 14 * s, (255, 255, 255))
            px = ex + look[0] * 4 * s; py = hy + 3 * s + look[1] * 4 * s
            cv.ell(px - 5 * s * fw, py - 5 * s, px + 5 * s * fw, py + 6 * s, (30, 24, 24))
            lift = -10 * s if mood in ('wow', 'up') else -4 * s
            cv.ln([(ex - 11 * s * fw, hy - 12 * s + lift * (1 if sx == 1 else 0.3)), (ex + 11 * s * fw, hy - 14 * s + lift * (0.3 if sx == 1 else 1))], hair, 4 * s)
        cv.ell(x + fx - 6 * s, hy + 6 * s, x + fx + 8 * s, hy + 20 * s, shade(SKIN, 0.86))
        cv.ell(x + fx - 26 * s * fw, hy + 12 * s, x + fx + 2 * s, hy + 26 * s, (34, 24, 22))
        cv.ell(x + fx - 2 * s, hy + 12 * s, x + fx + 26 * s * fw, hy + 26 * s, (34, 24, 22))
        if mood == 'wow': cv.ell(x + fx - 7 * s, hy + 28 * s, x + fx + 7 * s, hy + 42 * s, (110, 40, 40))
        else: cv.ln([(x + fx - 8 * s, hy + 32 * s), (x + fx + 8 * s, hy + 32 * s)], (110, 60, 56), 3 * s)
    cv.ell(x - 62 * s, hy - 34 * s, x + 62 * s, hy - 12 * s, shade(HATC, 0.8))
    cv.ell(x - 60 * s, hy - 38 * s, x + 60 * s, hy - 18 * s, HATC)
    cv.rr(x - 36 * s, hy - 74 * s, x + 36 * s, hy - 26 * s, 20 * s, HATC)
    cv.rr(x - 36 * s, hy - 40 * s, x + 36 * s, hy - 28 * s, 3 * s, (122, 38, 36))
    cv.rr(x - 30 * s, hy - 72 * s, x + 6 * s, hy - 52 * s, 10 * s, (255, 255, 255, 50))

def dust(cv, t, n=36, seed=5, a=90):
    r = random.Random(seed)
    for i in range(n):
        x0, y0, sp, sz = r.uniform(0, W), r.uniform(0, H), r.uniform(6, 22), r.uniform(1.5, 4)
        x = (x0 + math.sin(t * 0.6 + i) * 20) % W; y = (y0 + t * sp) % H
        cv.ell(x - sz, y - sz, x + sz, y + sz, (255, 240, 200, a))

def vignette(cv, strength=140, color=(0, 0, 0)):
    k = ('vig', strength, color)
    if k not in _grad:
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        a = np.clip((d - 0.55) / 0.9, 0, 1) ** 1.6 * strength
        arr = np.zeros((H, W, 4), np.uint8); arr[..., :3] = color; arr[..., 3] = a.astype(np.uint8)
        _grad[k] = Image.fromarray(arr, 'RGBA').resize((W * S, H * S), Image.BILINEAR)
    cv.im.paste(_grad[k], (0, 0), _grad[k]); cv.d = ImageDraw.Draw(cv.im, 'RGBA')

# ---------- fondos ----------
def warehouse_world():
    k = 'wh'
    if k not in _grad:
        WH = 2080
        im = Image.new('RGB', (W * S, WH * S))
        im.paste(grad(W, 1500, (10, 24, 30), (34, 66, 74)), (0, 0))
        im.paste(grad(W, 580, (62, 48, 42), (20, 16, 18)), (0, 1500 * S))
        d = ImageDraw.Draw(im, 'RGBA')
        for x in range(0, W, 120):                                  # paneles de la pared
            d.rectangle([x * S, 220 * S, (x + 3) * S, 1500 * S], fill=(0, 0, 0, 70))
        for y in (420, 760, 1100):
            d.rectangle([0, y * S, W * S, (y + 4) * S], fill=(0, 0, 0, 60))
        d.rectangle([0, 0, W * S, 200 * S], fill=(6, 12, 16)); d.rectangle([0, 190 * S, W * S, 215 * S], fill=(24, 40, 46))
        for x in (60, 300, 560):
            d.rectangle([x * S, 0, (x + 26) * S, 200 * S], fill=(16, 28, 34))
        for x in (180, 540):                                        # lámparas y conos de luz
            d.line([x * S, 215 * S, x * S, 300 * S], fill=(8, 8, 8), width=4 * S)
            d.polygon([(x - 36) * S if False else (x - 36) * S, 300 * S, (x + 36) * S, 300 * S, (x + 10) * S, 330 * S, (x - 10) * S, 330 * S], fill=(30, 30, 30))
            d.polygon([(x - 18) * S, 330 * S, (x + 18) * S, 330 * S, (x + 230) * S, 1500 * S, (x - 230) * S, 1500 * S], fill=(255, 226, 150, 26))
            d.ellipse([(x - 24) * S, 314 * S, (x + 24) * S, 346 * S], fill=(255, 236, 170))
        for x, y in ((90, 1220), (610, 1160)):                      # fajos en grietas de la pared
            for j in range(3): pass
        _grad[k] = im
    return _grad[k]

def cam_world(cv, cy):
    cv.oy = -cy; cv.bg(warehouse_world(), 0, 0)

def counter(cv, v, y=1010, a=255):
    cv.rr(70, y - 70, 650, y + 70, 24, (8, 10, 14, int(a * 0.82)), (246, 198, 66, a), 4)
    cv.tx(360, y - 38, 'PÉRDIDA POR AÑO', 24, (190, 200, 205, a))
    s = '$ ' + f'{int(v):,}'.replace(',', '.')
    cv.tx(360, y + 12, s, 56, GOLD + (a,), sh=(0, 0, 0, 160))

# ---------- escenas ----------
def wtime(seg, word, default=0.0):
    for w in WORDS[seg]:
        if w['w'].strip('.,:;¿?¡!…«»"').lower() == word.strip('.,:;¿?¡!…«»"').lower(): return w['t'] + VOICE_DELAY
    return default

def s1(cv, t, dur, loop_end=False):
    """Gancho: caída desde el techo hacia la bodega."""
    drop = eo(t / 2.8)
    if loop_end: drop = 1 - eio(clamp((t - (dur - 2.2)) / 2.0))
    cam_world(cv, 800 * drop)
    cv.oy = -800 * drop
    pile(cv, 360, 1960, 10, 72, 60)
    r = random.Random(11)
    for i in range(7):
        rat(cv, 60 + i * 100 + math.sin(t + i) * 8, 2040, 0.7, d=1 if i % 2 else -1, t=t + i, eyes=True)
    man(cv, 360 + math.sin(t * 0.8) * 3, 2030, 1.25, turn=0.0, t=t)
    cv.ox = cv.oy = 0
    dust(cv, t)
    vignette(cv, 150)
    if t > 1.2 or loop_end:
        a = 255 if loop_end else int(255 * eo((t - 1.2) / 0.5))
        v = 2_100_000_000 * (1.0 if loop_end else eo((t - 1.2) / 3.2))
        counter(cv, v, 330, a)

def s2(cv, t, dur):
    """Bodegas, paredes y campos: la cámara acompaña al personaje."""
    k = 's2bg'
    if k not in _grad:
        im = Image.new('RGB', (2160 * S, H * S))
        im.paste(grad(720, 1280, (12, 30, 36), (40, 74, 80)), (0, 0)); im.paste(grad(720, 1280, (46, 26, 22), (92, 56, 40)), (720 * S, 0))
        im.paste(grad(720, 1280, (30, 24, 58), (236, 138, 90)), (1440 * S, 0))
        d = ImageDraw.Draw(im, 'RGBA')
        d.rectangle([0, 900 * S, 720 * S, H * S], fill=(54, 42, 36)); d.rectangle([720 * S, 900 * S, 1440 * S, H * S], fill=(70, 48, 36))
        d.rectangle([1440 * S, 900 * S, 2160 * S, H * S], fill=(96, 62, 44))
        for x in range(720, 1440, 90):                               # ladrillos
            for y in range(120, 900, 60):
                off = 45 if (y // 60) % 2 else 0
                d.rectangle([(x + off) * S, y * S, (x + off + 84) * S, (y + 54) * S], outline=(0, 0, 0, 40), width=2 * S)
        for x in (0, 716, 1436):
            d.rectangle([x * S, 0, (x + 8) * S, H * S], fill=(8, 8, 10))
        r = random.Random(2)
        for i in range(40):                                          # estrellas y cerros
            sx, sy = (1440 + r.uniform(0, 720)) * S, r.uniform(0, 420) * S
            d.ellipse([sx, sy, sx + 5, sy + 5], fill=(255, 255, 255, 120))
        d.polygon([(1440 * S, 900 * S), (1620 * S, 640 * S), (1800 * S, 900 * S)], fill=(40, 24, 50)); d.polygon([(1700 * S, 900 * S), (1900 * S, 700 * S), (2160 * S, 900 * S)], fill=(52, 30, 56))
        _grad[k] = im
    cam = 1440 * eio(t / dur * 1.0)
    cv.ox = -cam; cv.bg(_grad[k], 0, 0)
    # panel 1 : bodega con estantes llenos
    for row in range(3):
        y = 470 + row * 150
        cv.rr(70, y + 54, 650, y + 66, 3, (28, 20, 18))
        for i in range(7): bundle(cv, 84 + i * 80, y, 74, 54, k=0.9)
    for i in range(3): rat(cv, 130 + i * 230, 1010 + (i % 2) * 30, 0.8, d=1 if i % 2 else -1, t=t + i)
    # panel 2 : pared con huecos rellenos
    cv.rr(900, 420, 1240, 780, 14, (18, 12, 10)); cv.rr(912, 432, 1228, 768, 10, (30, 20, 16))
    for j in range(3):
        for i in range(2): bundle(cv, 922 + i * 150, 446 + j * 104, 140, 96, k=0.95)
    cv.ell(1010, 400, 1100, 440, (0, 0, 0, 60))
    rat(cv, 1180, 1000, 0.7, d=-1, t=t)
    # panel 3 : campo, montículo y cofre con fajos
    cv.ell(1560, 860, 2060, 1000, (70, 44, 32)); cv.rr(1640, 760, 1960, 880, 18, (110, 70, 40), (50, 30, 20), 4)
    for i in range(4): bundle(cv, 1650 + i * 76, 742 - (i % 2) * 6, 70, 52, k=1.0)
    cv.ln([(2070, 740), (2000, 990)], (120, 90, 60), 10); cv.poly([(2040, 980), (2110, 960), (2086, 1010), (2020, 1020)], (150, 150, 160))
    cv.ox = 0
    walk = 1.0
    man(cv, 360, 1100 + math.sin(t * 7) * 2, 1.15, turn=0.62, t=t, walk=walk)
    vignette(cv, 120)
    for key, word, x, y in (('BODEGAS', 'bodegas', 180, 330), ('PAREDES', 'paredes', 360, 330), ('CAMPOS', 'campos', 540, 330)):
        tt = t - wtime(1, word, 99)
        if tt > 0:
            sc = back(tt / 0.4); w = len(key) * 20 + 50
            cv.rr(x - w / 2 * sc, y - 28 * sc, x + w / 2 * sc, y + 28 * sc, 14 * sc, (16, 20, 24, 235), GOLD, 3)
            if sc > 0.6: cv.tx(x, y, key, 26 * min(sc, 1.0), GOLD)

def s3(cv, t, dur):
    """El 10% se pudre: ratas, humedad y 'pérdida normal'."""
    cv.im.paste(grad(W, H, (10, 24, 30), (50, 40, 38)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    cv.ell(60, 1000, 660, 1100, (0, 0, 0, 70))
    t10 = wtime(2, 'diez', 2.5)
    decay = eo((t - t10) / 4.0) if t > t10 else 0.0
    pile(cv, 360, 1060, 10, 64, 56, decay=decay, t=t)
    # rayo de luz hacia el 10 %
    if decay > 0:
        cv.poly([(420, 130), (520, 130), (620, 520), (440, 520)], (255, 230, 150, int(34 * min(decay * 2, 1))))
    rng = random.Random(9)
    for i in range(22):                                               # polvo gris que cae
        if decay <= 0: break
        x = 470 + rng.uniform(0, 160) + math.sin(t * 2 + i) * 8
        y = 560 + ((t * 70 + rng.uniform(0, 500)) % 500)
        cv.ell(x - 3, y - 3, x + 3, y + 3, (140, 140, 140, int(150 * decay)))
    for i, (x0, d) in enumerate(((40, 1), (680, -1), (20, 1), (700, -1))):
        prog = eo((t - 1.2 - i * 0.8) / 3.0)
        x = lerp(x0, 360 + (-120 if d == 1 else 120), prog)
        rat(cv, x, 1120 + (i % 2) * 36, 0.9 + (i % 2) * 0.2, d=d, t=t + i)
    if t > t10 - 0.1:
        tt = t - t10
        sc = back(tt / 0.45)
        cv.ell(480 - 80 * sc, 300 - 80 * sc, 480 + 80 * sc, 300 + 80 * sc, RED + (255,), (255, 255, 255), 5)
        if sc > .5: cv.tx(480, 300, '10%', 56 * min(sc, 1.0), (255, 255, 255))
    tp = wtime(2, 'pérdida', 99)
    if t > tp:
        sc = back((t - tp) / 0.4); ang = -6
        stamp(cv, 'PÉRDIDA NORMAL', 360, 1190, 40, (222, 62, 58), ang, max(sc, 0.01) * 0.95)
    dust(cv, t, 24, 8, 60); vignette(cv, 120)

def s4(cv, t, dur):
    """'Pero espera...' — el personaje gira hacia la cámara."""
    cv.im.paste(grad(W, H, (8, 4, 8), (60, 8, 14)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    pulse = 0.5 + 0.5 * math.sin(t * 5)
    cv.ell(60, 560, 660, 1200, (200, 20, 30, int(40 + 40 * pulse)))
    turn = eio(t / 1.6)
    man(cv, 360, 1050, 1.75, turn=turn, t=t, mood='wow' if turn > 0.8 else 'n', look=(0, 0), arm='up' if t > 1.8 else 'down')
    if t > 1.7:
        sc = back((t - 1.7) / 0.35)
        cv.rr(300, 330 - 20 * sc, 420, 330 + 90 * sc, 18, RED, (255, 255, 255), 4)
        if sc > .5: cv.tx(360, 372, '!', int(90 * min(sc, 1)), (255, 255, 255))
    vignette(cv, 190)

def s5(cv, t, dur):
    """Ligas de caucho: $2.500 al mes."""
    cv.im.paste(grad(W, H, (52, 36, 28), (24, 16, 14)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    for y in range(240, H, 90): cv.rr(0, y, W, y + 6, 2, (0, 0, 0, 50))
    t0 = wtime(4, 'ligas', 0.3); t1 = wtime(4, 'tenían', dur * .6)
    n = int(clamp((t - t0) / (t1 - t0 + 0.001)) * 15)
    for idx in range(15):
        r, c = divmod(idx, 3)
        x, y = 90 + c * 190, 330 + r * 118
        if idx > n + 2: continue
        pop = back((t - t0 - idx * ((t1 - t0) / 15.0)) / 0.3) if idx <= n else 0
        if pop <= 0: continue
        cv.ell(x - 6, y + 70, x + 176, y + 96, (0, 0, 0, 70))
        bundle(cv, x, y, 170 * min(pop, 1.05), 92, k=1.0)
        if idx < n:
            bx = x + 85
            cv.rr(bx - 26, y - 4, bx + 26, y + 96, 12, None, (224, 140, 40), 7)
            cv.rr(bx - 26, y - 4, bx + 26, y + 96, 12, None, (255, 200, 110, 120), 2)
    cv.rr(70, 925, 650, 1040, 24, (8, 10, 14, 215), GOLD, 4)
    cv.tx(360, 955, 'LIGAS DE CAUCHO', 26, (190, 200, 205))
    amt = 2500 * clamp((t - t0) / 3.0)
    cv.tx(360, 1004, f'$ {int(amt):,}'.replace(',', '.') + ' / MES', 52, GOLD, sh=(0, 0, 0, 160))
    tc = wtime(4, 'contarlo', 99)
    if t > tc:                                                       # reloj girando: trabajo de tiempo completo
        a = eo((t - tc) / 0.5)
        cx, cy = 585, 215
        cv.ell(cx - 60, cy - 60, cx + 60, cy + 60, (240, 236, 224, int(255 * a)), (20, 20, 20), 6)
        ang = (t - tc) * 14
        cv.ln([(cx, cy), (cx + math.sin(ang) * 46, cy - math.cos(ang) * 46)], (30, 30, 30), 5)
        cv.ln([(cx, cy), (cx + math.sin(ang / 12) * 30, cy - math.cos(ang / 12) * 30)], RED, 7)
    man(cv, 360, 1262, 0.6, turn=1.0, t=t, mood='wow' if t > tc else 'n', arm='up' if int(t * 4) % 2 else 'down')
    vignette(cv, 110)

def s6(cv, t, dur):
    """Y si se hubiera invertido: la barra crece."""
    cv.im.paste(grad(W, H, (10, 20, 40), (18, 46, 66)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    for y in range(330, 1000, 110): cv.rr(60, y, 660, y + 3, 1, (255, 255, 255, 36))
    cv.ln([(60, 330), (60, 1000), (660, 1000)], (200, 215, 225), 5)
    tg = wtime(5, 'invertido', 2.0)
    prog = eio((t - tg + 0.3) / 6.0) if t > tg - 0.3 else 0.0
    pts = []
    for i in range(8):
        v = (1.12 ** (i * 3.2) - 1) / (1.12 ** (7 * 3.2) - 1)
        h = 40 + v * 560 * 1.0
        full = i / 7.0
        hh = h * clamp(prog * 1.25 - full * 0.25 + 0.001, 0, 1)
        x = 90 + i * 72
        cv.rr(x, 1000 - hh, x + 54, 1000, 8, mix((40, 120, 70), (90, 205, 120), i / 7), None)
        cv.rr(x + 4, 1000 - hh, x + 18, 1000, 6, (255, 255, 255, 40))
        if hh > 8: pts.append((x + 27, 1000 - hh))
    if len(pts) > 1: cv.ln(pts, GOLD, 8)
    for p in pts: cv.ell(p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9, (255, 255, 255), GOLD, 4)
    cv.rr(90, 250, 630, 316, 18, (8, 10, 14, 220), GOLD, 3); cv.tx(360, 283, 'SI SE HUBIERA INVERTIDO', 28, GOLD)
    man(cv, 130, 1230, 0.9, turn=1.0, t=t, mood='up', arm='chin', look=(0.8, -0.6))
    if t > tg + 3.5:
        sc = back((t - tg - 3.5) / 0.5)
        cv.rr(545 - 70 * sc, 480 - 70 * sc, 545 + 70 * sc, 480 + 70 * sc, 30, (255, 255, 255, 240), GOLD, 5)
        if sc > .5: cv.tx(545, 482, '¿?', int(90 * min(sc, 1)), (20, 30, 40))
    vignette(cv, 100)

def s7(cv, t, dur):
    """Cierre: NO LO HIZO. Dinero parado = dinero perdido."""
    cv.im.paste(grad(W, H, (10, 20, 40), (18, 46, 66)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    shake = 0
    ts = 0.45
    if ts < t < ts + 0.5: shake = math.sin(t * 90) * 10 * (1 - (t - ts) / 0.5)
    cv.ox = shake
    cv.ln([(60, 330), (60, 1000), (660, 1000)], (200, 215, 225), 5)
    cut = clamp((t - 0.0) / 0.45)
    for i in range(8):
        v = (1.12 ** (i * 3.2) - 1) / (1.12 ** (7 * 3.2) - 1); h = 40 + v * 560
        if i > 4: h *= (1 - eo((t - ts) / 0.4)) if t > ts else 1
        x = 90 + i * 72
        cv.rr(x, 1000 - h, x + 54, 1000, 8, mix((40, 120, 70), (90, 205, 120), i / 7))
    cv.ox = 0
    if t > ts:
        sc = clamp(1 - (t - ts) / 0.25); big = 1 + 1.6 * sc
        stamp(cv, 'NO LO HIZO', 360, 620, 74, (232, 58, 52), -8, big * 0.85, 255)
    tl = wtime(6, 'tener', 99)
    if t > tl:
        a = eo((t - tl) / 0.6)
        cv.rr(70, 1040, 650, 1180, 24, (8, 10, 14, 235), GOLD, 4)
        cv.tx(360, 1080, 'DINERO PARADO', 40, (255, 255, 255, int(255 * a)))
        cv.tx(360, 1136, '= DINERO PERDIDO', 40, GOLD + (int(255 * a),), sh=(0, 0, 0, 150))
        for i in range(3):
            zz = (t * 0.7 + i * 0.33) % 1
            cv.tx(560 + zz * 50, 960 - zz * 150, 'Z', int(26 + i * 10), (255, 255, 255, int(220 * (1 - zz))))
    vignette(cv, 110)

SCENES = [s1, s2, s3, s4, s5, s6, s7, lambda cv, t, d: s1(cv, t, d, loop_end=True)]

# ---------- subtítulos suaves arriba ----------
KEY = {'dos', 'mil', 'cien', 'millones', 'diez', 'ciento', 'ratas', 'policía', 'caucho', 'dólares', 'quinientos', 'dinero', 'perderlo',
       'invertido', 'perdía', 'perdido', 'pudría', 'humedad', 'espera', 'escobar', 'hermano'}
def norm(w): return w.strip('.,:¿?¡!…"').lower()

def build_chunks():
    ch = []
    for si, ws in enumerate(WORDS):
        cur = []
        for j, w in enumerate(ws):
            cur.append(w)
            end = len(cur) >= 4 or w['w'][-1:] in '.,:?…' or j == len(ws) - 1 or len(' '.join(x['w'] for x in cur)) > 22
            if end:
                t0 = START[si] + VOICE_DELAY + cur[0]['t']
                nxt = ws[j + 1]['t'] if j + 1 < len(ws) else DURS[si]
                ch.append({'t0': t0, 't1': START[si] + VOICE_DELAY + nxt + 0.05, 'words': [(x['w'], START[si] + VOICE_DELAY + x['t']) for x in cur]})
                cur = []
    return ch
CHUNKS = build_chunks()

def subtitles(cv, t):
    c = None
    for ch in CHUNKS:
        if ch['t0'] - 0.05 <= t < ch['t1']: c = ch; break
    if not c: return
    a = clamp((t - c['t0'] + 0.05) / 0.18)
    lay = Image.new('RGBA', (W * S, 200 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    f = font(46 * S)
    ws = [w for w, _ in c['words']]
    widths = [d.textlength(w + ' ', font=f) for w in ws]
    tot = sum(widths) - d.textlength(' ', font=f); x = (W * S - tot) / 2; y = 100 * S
    for (w, tw), wd in zip(c['words'], widths):
        spoken = t >= tw - 0.02
        key = norm(w) in KEY or any(ch.isdigit() for ch in w)
        col = (246, 198, 66) if key and spoken else (255, 255, 255)
        al = 235 if spoken else 105
        if key and spoken:
            d.rounded_rectangle([x - 8 * S, y - 34 * S, x + wd - d.textlength(' ', font=f) + 8 * S, y + 34 * S], radius=14 * S, fill=(10, 18, 22, 120))
        d.text((x + 2 * S, y + 3 * S), w, font=f, fill=(0, 0, 0, int(al * 0.55)), anchor='lm')
        d.text((x, y), w, font=f, fill=col + (al,), anchor='lm')
        x += wd
    lay = lay.filter(ImageFilter.GaussianBlur(0.4 * S))
    if a < 1: lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
    cv.im.paste(lay, (0, 60 * S), lay)

# ---------- render ----------
def scene_at(t):
    for i in range(len(SCENES) - 1, -1, -1):
        if t >= START[i]: return i
    return 0

def frame(n):
    t = n / FPS
    i = scene_at(t)
    end = START[i + 1] if i + 1 < len(START) else TOTAL
    lt, dur = t - START[i], end - START[i]
    cv = Cv(); SCENES[i](cv, lt, dur)
    if lt < 0.18 and i > 0:                                          # corte con fundido rápido
        ov = Image.new('RGB', cv.im.size, (0, 0, 0)); cv.im = Image.blend(ov, cv.im, clamp(lt / 0.18))
        cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    subtitles(cv, t)
    return cv.im.resize((W, H), Image.LANCZOS).tobytes()

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'preview':
        os.makedirs('preview', exist_ok=True)
        picks = [8, 40, int(START[1] * FPS) + 20, int(START[1] * FPS) + 200, int(START[2] * FPS) + 150, int(START[2] * FPS) + 20,
                 int(START[3] * FPS) + 80, int(START[4] * FPS) + 200, int(START[5] * FPS) + 150, int(START[6] * FPS) + 60, int(START[6] * FPS) + 200, int(START[7] * FPS) + 100]
        sheet = Image.new('RGB', (360 * 6, 640 * 2))
        for k, n in enumerate(picks):
            im = Image.frombytes('RGB', (W, H), frame(n)).resize((360, 640)); sheet.paste(im, ((k % 6) * 360, (k // 6) * 640))
        sheet.save('preview/sheet.png'); print('ok', NFR, 'frames', round(TOTAL, 1), 's'); sys.exit()
    from multiprocessing import Pool
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', 'video_silent.mp4'], stdin=subprocess.PIPE)
    with Pool(4) as p:
        for k, b in enumerate(p.imap(frame, range(NFR), chunksize=4)):
            ff.stdin.write(b)
            if k % 150 == 0: print(k, '/', NFR, flush=True)
    ff.stdin.close(); ff.wait(); print('video listo')
