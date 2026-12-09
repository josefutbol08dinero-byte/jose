"""Escenarios ilustrados completos (calle, interiores, puerto, aeropuerto...) pintados por capas a 1440x2560.
Cada escenario devuelve capas: 'back' (cielo y fondo lejano), 'mid' (edificios), 'front' (suelo y primer plano)."""
import math, random
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFilter
import r3d

WS, HS = 1440, 2560     # resolución interna (720x1280 x2)

def vgrad(w, h, stops):
    """stops: [(pos 0..1, (r,g,b)), ...]"""
    y = np.linspace(0, 1, h, dtype=np.float32); out = np.zeros((h, 3), np.float32)
    for i in range(3): out[:, i] = np.interp(y, [p for p, _ in stops], [c[i] for _, c in stops])
    return np.broadcast_to(out[:, None, :], (h, w, 3)).copy()

def to_im(a): return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def rgba(a, al): return Image.fromarray(np.dstack([np.clip(a, 0, 255), np.clip(al, 0, 255)]).astype(np.uint8), 'RGBA')

def glow_layer(size, x, y, r, col, k=1.0, p=2.0):
    w, h = size; yy, xx = np.mgrid[:h, :w].astype(np.float32)
    g = np.clip(1 - np.hypot(xx - x, yy - y) / r, 0, 1) ** p * k
    return g[..., None] * np.array(col, np.float32)

def clouds(d, w, h, seed, col, n=7, y0=200, y1=900):
    r = random.Random(seed)
    for i in range(n):
        cx, cy = r.uniform(-100, w + 100), r.uniform(y0, y1); sc = r.uniform(.6, 1.4)
        for j in range(6):
            ox, oy, rr = r.uniform(-260, 260) * sc, r.uniform(-40, 40) * sc, r.uniform(80, 170) * sc
            d.ellipse([cx + ox - rr, cy + oy - rr * .6, cx + ox + rr, cy + oy + rr * .6], fill=col)

def building(d, x0, y0, x1, y1, col, win_lit=(255, 214, 140), win_dark=None, seed=0, rows=None, cols=None, lit=.45, ledge=True):
    """Edificio con fachada sombreada, ventanas con marco y luz cálida."""
    r = random.Random(seed); win_dark = win_dark or tuple(int(c * .55) for c in col)
    d.rectangle([x0, y0, x1, y1], fill=col)
    d.rectangle([x1 - (x1 - x0) * .14, y0, x1, y1], fill=tuple(int(c * .8) for c in col))     # lateral en sombra
    if ledge: d.rectangle([x0 - 8, y0 - 14, x1 + 8, y0 + 6], fill=tuple(min(255, int(c * 1.15)) for c in col))
    w = x1 - x0; cols = cols or max(2, int(w / 70)); rows = rows or max(3, int((y1 - y0) / 90))
    cw = w * .86 / cols; ch = (y1 - y0 - 40) / rows
    for i in range(rows):
        for j in range(cols):
            wx = x0 + w * .05 + j * cw + cw * .18; wy = y0 + 30 + i * ch + ch * .2
            on = r.random() < lit
            d.rectangle([wx - 3, wy - 3, wx + cw * .64 + 3, wy + ch * .6 + 3], fill=tuple(int(c * .7) for c in col))
            d.rectangle([wx, wy, wx + cw * .64, wy + ch * .6], fill=win_lit if on else win_dark)
            if on: d.rectangle([wx, wy, wx + cw * .64, wy + ch * .15], fill=tuple(min(255, c + 30) for c in win_lit))

def lamp(d, x, yb, h=520, col=(40, 40, 48)):
    d.rectangle([x - 9, yb - h, x + 9, yb], fill=col); d.rectangle([x - 22, yb - 20, x + 22, yb], fill=col)
    d.line([x, yb - h, x + 70, yb - h - 10], fill=col, width=12); d.rounded_rectangle([x + 50, yb - h - 16, x + 110, yb - h + 8], radius=8, fill=col)

def palm(d, x, yb, h=700, seed=0):
    r = random.Random(seed); pts = []
    for i in range(12):
        t = i / 11; pts.append((x + math.sin(t * 1.4) * 60 * (1 if seed % 2 else -1), yb - t * h))
    for i in range(11): d.line([pts[i], pts[i + 1]], fill=(110, 80, 50), width=int(34 - i * 1.5))
    tx, ty = pts[-1]
    for k in range(9):
        a = k / 9 * math.tau + r.uniform(-.2, .2); L = r.uniform(200, 280)
        ex, ey = tx + math.cos(a) * L, ty + math.sin(a) * L * .55 + 60
        mx, my = (tx + ex) / 2, (ty + ey) / 2 - 50
        d.line([(tx, ty), (mx, my), (ex, ey)], fill=(40, 120, 60), width=26, joint='curve')
        d.line([(tx, ty), (mx, my), (ex, ey)], fill=(70, 160, 80), width=8, joint='curve')

def grade(im, warm=(1.06, 1.0, .92), contrast=1.05):
    a = np.asarray(im, np.float32)
    a = (a - 128) * contrast + 128; a[..., :3] *= np.array(warm, np.float32)
    return to_im(a)

# ======================= escenarios =======================
def city_sunset(seed=1):
    """Calle de ciudad al atardecer: cielo naranja-rosa, rascacielos, acera y calzada."""
    sky = vgrad(WS, HS, [(0, (54, 40, 92)), (.25, (170, 80, 110)), (.42, (255, 150, 90)), (.55, (255, 196, 120)), (1, (255, 196, 120))])
    sky += glow_layer((WS, HS), 980, 1220, 700, (255, 200, 120), .9)
    back = to_im(sky); d = ImageDraw.Draw(back, 'RGBA')
    clouds(d, WS, HS, seed, (255, 190, 170, 70), 8, 260, 900)
    d.ellipse([900, 1140, 1060, 1300], fill=(255, 236, 190))
    r = random.Random(seed)
    x = -40
    while x < WS:   # skyline lejano con bruma
        w = r.uniform(120, 220); h = r.uniform(400, 900)
        d.rectangle([x, 1500 - h, x + w, 1600], fill=(150, 100, 120, 200)); x += w + r.uniform(-10, 30)
    back = back.filter(ImageFilter.GaussianBlur(2))
    mid = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(mid)
    specs = [(-60, 520, 300, (88, 70, 96)), (300, 760, 220, (110, 84, 104)), (980, 600, 420, (96, 74, 100)), (1240, 900, 260, (80, 64, 90))]
    for i, (bx, by, bw, col) in enumerate(specs): building(d, bx, by, bx + bw, 1700, col, seed=i + seed, lit=.35)
    # pantalla gigante en el edificio central derecho
    front = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(front)
    d.rectangle([0, 1700, WS, 1820], fill=(150, 140, 150))              # acera lejana
    d.rectangle([0, 1820, WS, 2050], fill=(64, 60, 70))                 # calzada
    for i in range(8): d.rectangle([i * 220 + 40, 1925, i * 220 + 160, 1945], fill=(240, 220, 160))
    d.rectangle([0, 2050, WS, 2080], fill=(120, 116, 126))              # bordillo
    side = vgrad(WS, HS - 2080, [(0, (196, 170, 160)), (1, (150, 126, 128))])
    front.paste(to_im(side), (0, 2080))
    d = ImageDraw.Draw(front)
    for i in range(-6, 14):                                             # losas en perspectiva
        d.line([(720 + i * 160, 2080), (720 + i * 420, HS)], fill=(130, 110, 112), width=4)
    for y in (2200, 2360, 2530): d.line([(0, y), (WS, y)], fill=(130, 110, 112), width=4)
    for x in (140, 1300): lamp(d, x, 2100, 640)
    return back, mid, front

def scene_layers(name, **k):
    return {'city': city_sunset}[name](**k)
