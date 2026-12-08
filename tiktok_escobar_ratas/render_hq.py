"""Motor gráfico HQ (2D con aspecto 3D): sprites con volumen, luces, bloom, profundidad, cámara y grano de cine.
Uso: python3 render_hq.py preview | python3 render_hq.py
"""
import sys, os, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from render import HQ, OW, OH
from render import (W, H, S, FPS, START, DURS, WORDS, NFR, TOTAL, CHUNKS, KEY, norm, font, Cv, stamp, grad, clamp, lerp, eo, eio, back,
                    mix, shade, wtime, GOLD, RED, BILL, SKIN, HATC, JACK, scene_at)

SP = {}
OUT = (30, 18, 16)

# ======================= sprites con volumen =======================
def spr(cv, im, x, y):
    cv.im.paste(im, (int((x + cv.ox) * S), int((y + cv.oy) * S)), im)

def box_sprite(w, h, d, gray=0.0, k=1.0):
    key = ('box', w, h, d, round(gray, 2), round(k, 2))
    if key in SP: return SP[key]
    base = mix(shade(BILL, k), (108, 110, 112), gray)
    w, h, d = int(w), int(h), int(d)
    im = Image.new('RGBA', ((w + d) * S, (h + d) * S), (0, 0, 0, 0)); dr = ImageDraw.Draw(im, 'RGBA')
    dr.polygon([(0, d * S), (d * S, 0), ((w + d) * S, 0), (w * S, d * S)], fill=shade(base, 1.42))          # cara superior
    dr.polygon([(w * S, d * S), ((w + d) * S, 0), ((w + d) * S, h * S), (w * S, (h + d) * S)], fill=shade(base, 0.52))  # lado
    for i in range(1, 4):                                                                                    # billetes apilados (líneas)
        yy = d * S * (1 - i / 4.0)
        dr.line([(i * d / 4.0 * S, (d - i * d / 4.0) * S), ((w + i * d / 4.0) * S, (d - i * d / 4.0) * S)], fill=(0, 0, 0, 38), width=S)
    for i in range(1, 5):
        xx = w + d * i / 5.0
        dr.line([(xx * S, (d - d * i / 5.0) * S), (xx * S, (h + d - d * i / 5.0) * S)], fill=(0, 0, 0, 40), width=S)
    front = grad(w, h, shade(base, 1.22), shade(base, 0.7))
    mask = Image.new('L', front.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, front.width - 1, front.height - 1], radius=4 * S, fill=255)
    im.paste(front, (0, d * S), mask)
    dr.rounded_rectangle([0, d * S, w * S - 1, (h + d) * S - 1], radius=4 * S, outline=shade(base, 0.4), width=S)
    bw = max(w * 0.2, 8)                                                                                     # banda de papel
    bx0, bx1 = (w - bw) / 2, (w + bw) / 2
    dr.rectangle([bx0 * S, d * S, bx1 * S, (h + d) * S - 1], fill=mix((240, 230, 196), (150, 150, 150), gray))
    dr.line([(bx0 * S, d * S), (bx0 * S, (h + d) * S)], fill=(150, 130, 90, 160), width=S); dr.line([(bx1 * S, d * S), (bx1 * S, (h + d) * S)], fill=(150, 130, 90, 160), width=S)
    r = min(h * 0.26, bw * 0.45)
    dr.ellipse([(w / 2 - r) * S, (d + h / 2 - r) * S, (w / 2 + r) * S, (d + h / 2 + r) * S], fill=shade(base, 0.62))
    dr.ellipse([(w / 2 - r * 0.6) * S, (d + h / 2 - r * 0.6) * S, (w / 2 + r * 0.6) * S, (d + h / 2 + r * 0.6) * S], outline=(240, 230, 196, 200), width=S)
    dr.rounded_rectangle([5 * S, (d + 4) * S, (w - 5) * S, (d + h * 0.3) * S], radius=3 * S, fill=(255, 255, 255, 34))   # brillo
    SP[key] = im; return im

def glow(r, color, a=255, power=2.2):
    key = ('glow', r, color, a, power)
    if key not in SP:
        n = int(2 * r * S); yy, xx = np.mgrid[0:n, 0:n]; d = np.sqrt((xx - n / 2) ** 2 + (yy - n / 2) ** 2) / (n / 2)
        arr = np.zeros((n, n, 4), np.uint8); arr[..., :3] = color; arr[..., 3] = (np.clip(1 - d, 0, 1) ** power * a).astype(np.uint8)
        SP[key] = Image.fromarray(arr, 'RGBA')
    return SP[key]

def cone(wt, wb, h, color=(255, 232, 176), a=70):
    key = ('cone', wt, wb, h, color, a)
    if key not in SP:
        H2, W2 = int(h * S), int(wb * S); yy, xx = np.mgrid[0:H2, 0:W2]; f = yy / H2
        half = (lerp(wt, wb, f) / 2) * S; dist = np.abs(xx - W2 / 2)
        edge = np.clip((half - dist) / (half * 0.55 + 1), 0, 1) ** 1.4
        arr = np.zeros((H2, W2, 4), np.uint8); arr[..., :3] = color; arr[..., 3] = (edge * (1 - f * 0.85) * a).astype(np.uint8)
        SP[key] = Image.fromarray(arr, 'RGBA')
    return SP[key]

def shadow(w, h, a=120):
    key = ('sh', w, h, a)
    if key not in SP:
        im = Image.new('RGBA', (int((w + 40) * S), int((h + 40) * S)), (0, 0, 0, 0))
        ImageDraw.Draw(im).ellipse([20 * S, 20 * S, (20 + w) * S, (20 + h) * S], fill=(0, 0, 0, a)); SP[key] = im.filter(ImageFilter.GaussianBlur(10 * S))
    return SP[key]

def put_shadow(cv, cx, cy, w, h, a=120): spr(cv, shadow(w, h, a), cx - w / 2 - 20, cy - h / 2 - 20)

def noise_tex(w, h, amp, seed):
    rng = np.random.default_rng(seed); n = rng.normal(0, amp, (h, w, 1)); return n

def bake(im):
    return im

# ======================= fondos =======================
def warehouse_hq():
    k = 'wh_hq'
    if k in SP: return SP[k]
    WH = 2080; wi, hi = W * S, WH * S
    ys = np.linspace(0, 1, hi)[:, None, None]; xs = np.arange(wi)[None, :, None]
    wall = np.array([8, 18, 24]) * (1 - np.clip(ys / 0.72, 0, 1)) + np.array([40, 78, 86]) * np.clip(ys / 0.72, 0, 1)
    stripes = 0.92 + 0.12 * (0.5 + 0.5 * np.sin(xs / S * 2 * math.pi / 26))                                    # chapa corrugada
    arr = wall * stripes
    flo = (ys > 1500 / WH)
    ff = np.clip((ys - 1500 / WH) / (580 / WH), 0, 1)
    floor = np.array([84, 70, 62]) * (1 - ff) + np.array([16, 12, 14]) * ff
    arr = np.where(flo, floor + 0 * stripes, arr)
    arr = arr + noise_tex(wi, hi, 5, 1)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGB'); d = ImageDraw.Draw(im, 'RGBA')
    for y in (430, 820, 1190):                                                                                 # vigas horizontales
        d.rectangle([0, y * S, wi, (y + 18) * S], fill=(10, 16, 20, 200)); d.rectangle([0, (y + 18) * S, wi, (y + 21) * S], fill=(120, 170, 180, 60))
    for x in (40, 680):                                                                                        # columnas
        d.rectangle([(x - 22) * S, 200 * S, (x + 22) * S, 1500 * S], fill=(12, 20, 26, 230)); d.rectangle([(x - 22) * S, 200 * S, (x - 16) * S, 1500 * S], fill=(120, 170, 180, 50))
    rng = random.Random(4)
    for i in range(14):                                                                                        # manchas de humedad
        x, y = rng.uniform(0, 720), rng.uniform(500, 1450); r = rng.uniform(30, 90)
        d.ellipse([(x - r) * S, (y - r * 1.8) * S, (x + r) * S, (y + r * 1.8) * S], fill=(0, 0, 0, 22))
    d.rectangle([0, 0, wi, 200 * S], fill=(5, 9, 12)); d.rectangle([0, 196 * S, wi, 214 * S], fill=(20, 34, 40))
    for x in range(0, 720, 120):                                                                               # cerchas del techo
        d.line([x * S, 0, (x + 120) * S, 196 * S], fill=(26, 40, 46), width=5 * S); d.line([(x + 120) * S, 0, x * S, 196 * S], fill=(26, 40, 46), width=5 * S)
    vp = (360, 1500)                                                                                           # perspectiva del piso
    for i in range(-10, 11):
        d.line([vp[0] * S, vp[1] * S, (360 + i * 170) * S, WH * S], fill=(0, 0, 0, 55), width=2 * S)
    for j in range(1, 9):
        y = 1500 + (j / 8.0) ** 2 * 580; d.line([0, y * S, wi, y * S], fill=(0, 0, 0, 45), width=2 * S)
    im = im.filter(ImageFilter.GaussianBlur(0.9 * S))                                                          # profundidad de campo
    d = ImageDraw.Draw(im, 'RGBA')
    haze = Image.new('RGBA', (wi, 260 * S), (0, 0, 0, 0)); ha = np.zeros((260 * S, wi, 4), np.uint8); ha[..., :3] = (150, 190, 190)
    ha[..., 3] = (np.linspace(0, 1, 260 * S)[:, None] ** 1.5 * 0 + (1 - np.abs(np.linspace(-1, 1, 260 * S))[:, None]) * 55).astype(np.uint8)
    im.paste(Image.fromarray(ha, 'RGBA'), (0, 1380 * S), Image.fromarray(ha, 'RGBA'))
    for x in (180, 540):                                                                                       # lámparas con conos de luz
        d = ImageDraw.Draw(im, 'RGBA'); d.line([x * S, 214 * S, x * S, 300 * S], fill=(8, 8, 8), width=4 * S)
        d.polygon([(x - 40) * S, 300 * S, (x + 40) * S, 300 * S, (x + 12) * S, 336 * S, (x - 12) * S, 336 * S], fill=(26, 28, 30))
        cs = cone(36, 520, 1200, (255, 228, 160), 62); im.paste(cs, ((x - 260) * S, 330 * S), cs)
        g = glow(90, (255, 230, 160), 190, 1.8); im.paste(g, ((x - 90) * S, (326 - 90) * S), g)
        d = ImageDraw.Draw(im, 'RGBA'); d.ellipse([(x - 22) * S, 318 * S, (x + 22) * S, 346 * S], fill=(255, 244, 196))
        pool = glow(150, (255, 222, 150), 70, 2.0); im.paste(pool, ((x - 150) * S, (1500 - 40) * S), pool)
    SP[k] = im; return im

def cam_world(cv, cy):
    cv.oy = -cy; cv.ox = 0; cv.im.paste(warehouse_hq(), (0, int(-cy * S)))

def pile_hq(cv, cx, base, rows, bw, bh, d=16, decay=0.0, t=0.0):
    r = random.Random(3)
    for row in range(rows):
        n = rows - row
        for i in range(n):
            x = cx - n * bw / 2 + i * bw + r.uniform(-3, 3); y = base - (row + 1) * bh + r.uniform(-2, 2); rnd = r.random()
            g = 0.0
            if (row >= rows - 4) and (i >= n - 3): g = clamp(decay * 1.4 - rnd * 0.4)
            kk = 0.82 + 0.28 * (row / rows) + (rnd - 0.5) * 0.12
            spr(cv, box_sprite(bw, bh, d, round(g, 1), round(kk, 2)), x, y + (g * 14 if g else 0) - d)

# ======================= personajes =======================
def outline_ell(cv, x0, y0, x1, y1, fill, w=2.2): cv.ell(x0, y0, x1, y1, fill, OUT, w)
def outline_poly(cv, pts, fill, w=2.2): cv.d.polygon([cv.P(*p) for p in pts], fill=fill, outline=OUT, width=int(w * S))

def man(cv, x, y, s=1.0, turn=1.0, t=0.0, walk=0.0, mood='n', look=(0, 0), arm='down'):
    sw = math.sin(t * 7) * walk; br = math.sin(t * 2.3) * 1.6 * s
    put_shadow(cv, x, y, 130 * s, 26 * s, 130)
    for sx, ph in ((-1, 1), (1, -1)):                                                               # piernas y zapatos
        lx = x + sx * 21 * s + ph * sw * 12 * s; lift = max(0, ph * sw) * 10 * s
        cv.rr(lx - 16 * s, y - 100 * s, lx + 16 * s, y - 8 * s - lift, 9 * s, (46, 44, 62), OUT, 2.2)
        cv.rr(lx - 6 * s, y - 100 * s, lx + 4 * s, y - 14 * s - lift, 5 * s, (255, 255, 255, 22))
        outline_ell(cv, lx - 20 * s, y - 20 * s - lift, lx + 24 * s, y + 3 * s - lift, (30, 26, 32))
        cv.ell(lx - 14 * s, y - 18 * s - lift, lx + 8 * s, y - 12 * s - lift, (255, 255, 255, 50))
    ty = y - 214 * s + br
    outline_poly(cv, [(x - 46 * s, ty), (x + 46 * s, ty), (x + 56 * s, y - 84 * s), (x - 56 * s, y - 84 * s)], JACK)              # torso
    cv.poly([(x + 8 * s, ty), (x + 46 * s, ty), (x + 56 * s, y - 84 * s), (x + 14 * s, y - 84 * s)], (0, 0, 0, 52))
    cv.poly([(x - 46 * s, ty), (x - 22 * s, ty), (x - 28 * s, y - 84 * s), (x - 56 * s, y - 84 * s)], (255, 255, 255, 34))
    cv.rr(x - 56 * s, y - 100 * s, x + 56 * s, y - 84 * s, 4 * s, (30, 20, 18), OUT, 2); cv.rr(x - 9 * s, y - 100 * s, x + 9 * s, y - 85 * s, 3 * s, GOLD, OUT, 1.5)   # cinturón
    if turn > 0.45:
        outline_poly(cv, [(x - 18 * s, ty), (x + 18 * s, ty), (x, ty + 62 * s)], (244, 242, 236), 1.8)
        cv.poly([(x - 18 * s, ty), (x - 4 * s, ty), (x - 30 * s, ty + 52 * s)], shade(JACK, 1.1)); cv.poly([(x + 18 * s, ty), (x + 4 * s, ty), (x + 30 * s, ty + 52 * s)], shade(JACK, 0.85))
        for k in range(3): cv.ell(x - 2.5 * s, ty + (60 + k * 22) * s, x + 2.5 * s, ty + (65 + k * 22) * s, (30, 20, 18))
    else:
        cv.ln([(x, ty + 6 * s), (x, y - 84 * s)], (0, 0, 0, 70), 3 * s)
    for sx in (-1, 1):                                                                              # brazos con manga y puño
        ax = x + sx * 48 * s
        if arm == 'up' and sx == 1: ex, ey = x + 78 * s, y - 262 * s + math.sin(t * 8) * 6 * s
        elif arm == 'chin' and sx == 1: ex, ey = x + 20 * s, y - 238 * s
        else: ex, ey = ax + sx * 14 * s + (sw * 9 * s * -sx), y - 118 * s
        cv.ln([(ax, ty + 12 * s), (ex, ey)], OUT, 31 * s); cv.ln([(ax, ty + 12 * s), (ex, ey)], shade(JACK, 0.98), 27 * s)
        cv.ln([(ax - sx * 3 * s, ty + 12 * s), (ex - sx * 3 * s, ey)], (255, 255, 255, 26), 8 * s)
        outline_ell(cv, ex - 13 * s, ey - 13 * s, ex + 13 * s, ey + 13 * s, SKIN)
        cv.rr(ex - 15 * s, ey - 22 * s, ex + 15 * s, ey - 9 * s, 4 * s, (240, 238, 232), OUT, 1.6)
    outline_poly(cv, [(x - 12 * s, ty - 22 * s), (x + 12 * s, ty - 22 * s), (x + 12 * s, ty + 4 * s), (x - 12 * s, ty + 4 * s)], shade(SKIN, 0.88), 1.8)
    hy = y - 264 * s + br * 0.6
    hair = (44, 30, 26)
    blink = (int(t * 10) % 37) == 0
    if turn <= 0.4:                                                                                  # de espaldas
        outline_ell(cv, x - 42 * s, hy - 42 * s, x + 42 * s, hy + 42 * s, hair)
        cv.ell(x - 38 * s, hy - 38 * s, x + 20 * s, hy + 20 * s, (255, 255, 255, 26))
        outline_ell(cv, x - 47 * s, hy - 6 * s, x - 35 * s, hy + 14 * s, shade(SKIN, 0.95), 1.8); outline_ell(cv, x + 35 * s, hy - 6 * s, x + 47 * s, hy + 14 * s, shade(SKIN, 0.9), 1.8)
    else:
        outline_ell(cv, x - 42 * s, hy - 42 * s, x + 42 * s, hy + 42 * s, SKIN)
        cv.ell(x + 6 * s, hy - 36 * s, x + 42 * s, hy + 40 * s, (0, 0, 0, 30)); cv.ell(x - 30 * s, hy - 30 * s, x - 6 * s, hy - 8 * s, (255, 255, 255, 30))
        outline_ell(cv, x - 47 * s, hy - 6 * s, x - 35 * s, hy + 14 * s, shade(SKIN, 0.95), 1.8); outline_ell(cv, x + 35 * s, hy - 6 * s, x + 47 * s, hy + 14 * s, shade(SKIN, 0.9), 1.8)
        cv.ell(x - 40 * s, hy - 38 * s, x + 40 * s, hy - 12 * s, hair)
        cv.poly([(x - 42 * s, hy - 12 * s), (x - 34 * s, hy - 12 * s), (x - 36 * s, hy + 10 * s), (x - 42 * s, hy + 6 * s)], hair); cv.poly([(x + 42 * s, hy - 12 * s), (x + 34 * s, hy - 12 * s), (x + 36 * s, hy + 10 * s), (x + 42 * s, hy + 6 * s)], hair)
        fx = (turn - 1.0) * 34 * s; fw = 0.55 + 0.45 * clamp((turn - 0.4) / 0.6)
        for sx in (-1, 1):
            ex = x + fx + sx * 17 * s * fw; rw = 13 * s * fw
            if blink: cv.ln([(ex - rw, hy + 4 * s), (ex + rw, hy + 4 * s)], OUT, 3 * s)
            else:
                cv.ell(ex - rw, hy - 11 * s, ex + rw, hy + 15 * s, (255, 255, 255), OUT, 1.8)
                px = ex + look[0] * 4 * s * fw; py = hy + 3 * s + look[1] * 4 * s
                cv.ell(px - 7 * s * fw, py - 8 * s, px + 7 * s * fw, py + 9 * s, (86, 52, 34)); cv.ell(px - 4 * s * fw, py - 5 * s, px + 4 * s * fw, py + 6 * s, (18, 14, 14))
                cv.ell(px - 5 * s * fw, py - 7 * s, px - 1 * s * fw, py - 3 * s, (255, 255, 255))
            lift = -11 * s if mood in ('wow', 'up') else -3 * s
            ia = 9 * s if mood == 'angry' else 0
            cv.ln([(ex - rw, hy - 15 * s + lift * (0.4 if sx == 1 else 1) + (ia if sx == 1 else 0)), (ex + rw, hy - 17 * s + lift * (1 if sx == 1 else 0.4) + (ia if sx == -1 else 0))], hair, 5 * s)
            cv.ell(ex - 9 * s * fw, hy + 17 * s, ex + 9 * s * fw, hy + 29 * s, (240, 120, 110, 55))
        outline_ell(cv, x + fx - 7 * s, hy + 4 * s, x + fx + 9 * s, hy + 22 * s, shade(SKIN, 0.9), 1.6)
        cv.ell(x + fx - 28 * s * fw, hy + 14 * s, x + fx + 3 * s, hy + 30 * s, (34, 22, 20), OUT, 1.2); cv.ell(x + fx - 3 * s, hy + 14 * s, x + fx + 28 * s * fw, hy + 30 * s, (34, 22, 20), OUT, 1.2)
        if mood == 'wow': cv.ell(x + fx - 8 * s, hy + 31 * s, x + fx + 8 * s, hy + 47 * s, (120, 36, 36), OUT, 1.6)
        elif mood == 'angry': cv.ln([(x + fx - 9 * s, hy + 39 * s), (x + fx, hy + 34 * s), (x + fx + 9 * s, hy + 39 * s)], (120, 56, 52), 3 * s)
        else: cv.ln([(x + fx - 9 * s, hy + 35 * s), (x + fx, hy + 38 * s), (x + fx + 9 * s, hy + 35 * s)], (120, 56, 52), 3 * s)
    cv.ell(x - 64 * s, hy - 38 * s, x + 64 * s, hy - 12 * s, shade(HATC, 0.72), OUT, 2.2)                  # sombrero
    cv.ell(x - 62 * s, hy - 42 * s, x + 62 * s, hy - 20 * s, HATC, OUT, 2.2)
    cv.rr(x - 38 * s, hy - 78 * s, x + 38 * s, hy - 28 * s, 22 * s, HATC, OUT, 2.2)
    cv.rr(x - 38 * s, hy - 44 * s, x + 38 * s, hy - 30 * s, 3 * s, (128, 36, 34), OUT, 1.6)
    cv.rr(x - 32 * s, hy - 74 * s, x + 4 * s, hy - 54 * s, 10 * s, (255, 255, 255, 60)); cv.rr(x + 8 * s, hy - 70 * s, x + 36 * s, hy - 32 * s, 12 * s, (0, 0, 0, 30))

def rat(cv, x, y, s, d=1, t=0.0, eyes=True):
    wob = math.sin(t * 11) * 2 * s; body = (46, 38, 42)
    put_shadow(cv, x, y + 12 * s, 70 * s, 12 * s, 110)
    pts = [(x - d * 30 * s - d * k * 7 * s, y - 2 * s + math.sin(t * 8 + k * 0.8) * 7 * s + wob) for k in range(9)]
    cv.ln(pts, (200, 140, 140), 4 * s)
    for dx, ph in ((-20, 0), (-8, 2), (8, 4), (20, 1)):
        lg = math.sin(t * 14 + ph) * 5 * s; cv.ln([(x + dx * s, y + 4 * s + wob), (x + dx * s + lg, y + 15 * s)], OUT, 4 * s)
    outline_ell(cv, x - 32 * s, y - 22 * s + wob, x + 32 * s, y + 12 * s + wob, body, 1.8)
    cv.ell(x - 22 * s, y - 14 * s + wob, x + 14 * s, y - 2 * s + wob, (255, 255, 255, 32)); cv.ell(x - 26 * s, y + 0 * s + wob, x + 26 * s, y + 12 * s + wob, (150, 120, 120, 70))
    hx = x + d * 32 * s
    outline_ell(cv, hx - 18 * s, y - 18 * s + wob, hx + 18 * s, y + 8 * s + wob, body, 1.8)
    cv.poly([(hx + d * 12 * s, y - 10 * s + wob), (hx + d * 36 * s, y - 2 * s + wob), (hx + d * 12 * s, y + 4 * s + wob)], body); cv.ell(hx + d * 32 * s - 3 * s, y - 5 * s + wob, hx + d * 32 * s + 4 * s, y + 1 * s + wob, (230, 130, 140))
    outline_ell(cv, hx - 8 * s, y - 30 * s + wob, hx + 8 * s, y - 12 * s + wob, (190, 120, 130), 1.6)
    for k in (-1, 1): cv.ln([(hx + d * 30 * s, y - 2 * s + wob), (hx + d * (52) * s, y - 8 * s + k * 7 * s + wob)], (230, 230, 230, 120), 1.5 * s)
    if eyes:
        ex = hx + d * 8 * s; ey = y - 8 * s + wob
        spr(cv, glow(14 * s, (255, 40, 40), 230, 1.6), ex - 14 * s, ey - 14 * s); cv.ell(ex - 4 * s, ey - 4 * s, ex + 4 * s, ey + 4 * s, (255, 90, 80))

def sack(cv, x, y, s=1.0, t=0.0):
    put_shadow(cv, x, y, 150 * s, 24 * s, 130)
    outline_ell(cv, x - 70 * s, y - 120 * s, x + 70 * s, y - 4 * s, (176, 140, 92), 2.4)
    outline_poly(cv, [(x - 26 * s, y - 112 * s), (x + 26 * s, y - 112 * s), (x + 14 * s, y - 150 * s), (x - 14 * s, y - 150 * s)], (176, 140, 92), 2.4)
    cv.ln([(x - 22 * s, y - 118 * s), (x + 22 * s, y - 118 * s)], (122, 38, 34), 7 * s)
    cv.ell(x - 56 * s, y - 108 * s, x - 10 * s, y - 56 * s, (255, 255, 255, 36)); cv.tx(x, y - 64 * s, '$', int(54 * s), (96, 62, 30))
    cv.ln([(x - 40 * s, y - 80 * s), (x - 24 * s, y - 68 * s)], OUT, 3 * s); cv.ln([(x + 24 * s, y - 80 * s), (x + 40 * s, y - 68 * s)], OUT, 3 * s)   # ojos cerrados
    cv.d.arc([cv.P(x - 14 * s, y - 62 * s)[0], cv.P(x - 14 * s, y - 62 * s)[1], cv.P(x + 14 * s, y - 40 * s)[0], cv.P(x + 14 * s, y - 40 * s)[1]], 0, 180, fill=OUT, width=int(3 * S))

def floaters(cv, t, n=10, seed=2, y0=0, y1=1280, a=255):
    r = random.Random(seed)
    for i in range(n):
        x0, ph, sp, sz = r.uniform(40, 680), r.uniform(0, 7), r.uniform(26, 60), r.uniform(0.7, 1.2)
        y = y0 + ((ph * 90 + t * sp) % (y1 - y0)); x = x0 + math.sin(t * 1.3 + ph) * 26
        ang = (t * 70 * (1 if i % 2 else -1) + ph * 50) % 360
        key = ('bill', int(ang // 6), round(sz, 1))
        if key not in SP:
            b = Image.new('RGBA', (60 * S, 30 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
            d.rounded_rectangle([2 * S, 2 * S, 58 * S, 28 * S], radius=3 * S, fill=(104, 180, 112), outline=(40, 96, 56), width=S); d.ellipse([22 * S, 7 * S, 38 * S, 23 * S], outline=(40, 96, 56), width=S)
            SP[key] = b.rotate(int(ang // 6) * 6, expand=True, resample=Image.BICUBIC).resize((int(b.width * sz * 0.9), int(b.height * sz * 0.9)))
        im = SP[key]
        if a < 255: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a / 255)))
        cv.im.paste(im, (int((x + cv.ox) * S - im.width / 2), int((y + cv.oy) * S - im.height / 2)), im)

def sparkle(cv, t, n=26, seed=5, a=90):
    r = random.Random(seed)
    for i in range(n):
        x0, y0, sp, sz = r.uniform(0, W), r.uniform(0, H), r.uniform(6, 22), r.uniform(1.5, 3.5)
        x = (x0 + math.sin(t * 0.6 + i) * 20) % W; y = (y0 + t * sp) % H
        cv.ell(x - sz, y - sz, x + sz, y + sz, (255, 240, 200, a))

# ======================= UI de datos =======================
def plate(cv, x0, y0, x1, y1, line=GOLD, a=225):
    spr(cv, glow(max(x1 - x0, y1 - y0) / 2, line, 70, 2.4), (x0 + x1) / 2 - max(x1 - x0, y1 - y0) / 2, (y0 + y1) / 2 - max(x1 - x0, y1 - y0) / 2)
    cv.rr(x0, y0 + 4, x1, y1 + 4, 22, (0, 0, 0, 110))
    cv.rr(x0, y0, x1, y1, 22, (8, 12, 18, a), line, 4); cv.rr(x0 + 6, y0 + 6, x1 - 6, (y0 + y1) / 2, 18, (255, 255, 255, 18))

def counter(cv, v, y, a=255):
    plate(cv, 60, y - 74, 660, y + 74)
    cv.tx(360, y - 40, 'PÉRDIDA POR AÑO', 24, (186, 200, 206, a))
    cv.tx(360, y + 14, '$ ' + f'{int(v):,}'.replace(',', '.'), 58, GOLD + (a,), sh=(0, 0, 0, 170))

def badge(cv, x, y, r, text, color=RED, size=56):
    spr(cv, glow(r * 1.7, color, 140, 2.0), x - r * 1.7, y - r * 1.7)
    cv.ell(x - r, y - r + 5, x + r, y + r + 5, (0, 0, 0, 100)); cv.ell(x - r, y - r, x + r, y + r, color, (255, 255, 255), 5)
    cv.ell(x - r * 0.72, y - r * 0.9, x + r * 0.4, y - r * 0.2, (255, 255, 255, 70)); cv.tx(x, y + 2, text, size, (255, 255, 255), sh=(0, 0, 0, 120))

# ======================= escenas =======================
def s1(cv, t, dur, loop_end=False):
    drop = eo(t / 2.8)
    if loop_end: drop = 1 - eio(clamp((t - (dur - 2.2)) / 2.0))
    cam = 800 * drop; cam_world(cv, cam)
    pile_hq(cv, 360, 1965, 9, 78, 50, 18)
    for i in range(6): rat(cv, 50 + i * 125 + math.sin(t * 0.7 + i) * 10, 2045 + (i % 2) * 14, 0.8, d=1 if i % 2 else -1, t=t + i)
    man(cv, 360 + math.sin(t * 0.8) * 2, 2040, 1.32, turn=0.0, t=t)
    cv.ox = cv.oy = 0
    cv.rr(-20, 70 - cam * 1.25, W + 20, 118 - cam * 1.25, 0, (6, 8, 10, 235)); cv.rr(-20, 110 - cam * 1.25, W + 20, 120 - cam * 1.25, 0, (120, 170, 180, 50))   # tubería en primer plano
    floaters(cv, t, 9, 2, 0, H, 220); sparkle(cv, t)
    if t > 1.2 or loop_end:
        a = 255 if loop_end else int(255 * eo((t - 1.2) / 0.5))
        counter(cv, 2_100_000_000 * (1.0 if loop_end else eo((t - 1.2) / 3.2)), 330, a)
    return {'zoom': 1.0 + 0.05 * eio(t / dur), 'cy': 0.5}

def s2_bg():
    k = 's2_hq'
    if k in SP: return SP[k]
    WW = 2160; wi, hi = WW * S, H * S
    ys = np.linspace(0, 1, hi)[:, None, None]; xs = np.arange(wi)[None, :, None]
    p1 = np.array([10, 24, 30]) * (1 - ys) + np.array([46, 84, 92]) * ys
    p2 = np.array([40, 22, 20]) * (1 - ys) + np.array([112, 70, 50]) * ys
    p3 = np.array([26, 20, 62]) * (1 - np.clip(ys / 0.7, 0, 1)) + np.array([248, 150, 96]) * np.clip(ys / 0.7, 0, 1)
    sel = (xs < 720 * S) * p1 + ((xs >= 720 * S) & (xs < 1440 * S)) * p2 + (xs >= 1440 * S) * p3
    sel = sel * (0.94 + 0.10 * (0.5 + 0.5 * np.sin(xs / S * 2 * math.pi / 26)) * (xs < 720 * S) + 0.06 * (xs >= 720 * S)) + noise_tex(wi, hi, 4, 2)
    im = Image.fromarray(np.clip(sel, 0, 255).astype(np.uint8), 'RGB'); d = ImageDraw.Draw(im, 'RGBA'); r = random.Random(6)
    d.rectangle([0, 900 * S, 720 * S, hi], fill=(52, 42, 38)); d.rectangle([720 * S, 900 * S, 1440 * S, hi], fill=(74, 50, 38))
    for x in range(720, 1440, 96):                                                                          # ladrillos con variación de color
        for yb in range(100, 900, 62):
            off = 48 if (yb // 62) % 2 else 0; c = r.randint(-14, 14); col = (128 + c, 74 + c // 2, 56 + c // 2, 255)
            d.rectangle([(x + off) * S, yb * S, (x + off + 92) * S, (yb + 58) * S], fill=col, outline=(30, 16, 14, 150), width=2 * S)
            d.rectangle([(x + off) * S, yb * S, (x + off + 92) * S, (yb + 8) * S], fill=(255, 255, 255, 18))
    d.rectangle([1440 * S, 900 * S, wi, hi], fill=(100, 64, 44))
    for i in range(60):
        sx, sy = (1440 + r.uniform(0, 720)) * S, r.uniform(0, 440) * S; d.ellipse([sx, sy, sx + 5, sy + 5], fill=(255, 255, 255, 150))
    im.paste(glow(120, (255, 180, 120), 120, 1.6), (int(2000 * S), int(560 * S)), glow(120, (255, 180, 120), 120, 1.6))
    d.polygon([(1440 * S, 900 * S), (1620 * S, 640 * S), (1810 * S, 900 * S)], fill=(52, 30, 62)); d.polygon([(1700 * S, 900 * S), (1900 * S, 700 * S), (wi, 900 * S)], fill=(66, 36, 70))
    d.polygon([(1440 * S, 940 * S), (1560 * S, 820 * S), (1700 * S, 940 * S)], fill=(34, 20, 44)); d.polygon([(1900 * S, 960 * S), (2040 * S, 840 * S), (wi, 960 * S)], fill=(34, 20, 44))
    for x in (0, 716, 1436):
        d.rectangle([x * S, 0, (x + 10) * S, hi], fill=(8, 8, 10)); d.rectangle([(x + 10) * S, 0, (x + 14) * S, hi], fill=(255, 255, 255, 30))
    im = im.filter(ImageFilter.GaussianBlur(1.1 * S)); cv = Cv(); cv.im = im; cv.d = ImageDraw.Draw(im, 'RGBA')
    for row in range(3):                                                                                    # panel 1 estantes
        y = 470 + row * 150
        cv.rr(60, y + 62, 660, y + 76, 3, (26, 18, 16), OUT, 2); cv.rr(60, y + 62, 660, y + 66, 2, (255, 255, 255, 40))
        for i in range(7): spr(cv, box_sprite(72, 52, 14, 0, round(0.88 + (i % 3) * 0.06, 2)), 76 + i * 80, y + 10)
    for x in (180, 540): spr(cv, glow(90, (255, 230, 160), 170, 1.8), x - 90, 120); spr(cv, cone(30, 300, 800, (255, 228, 160), 55), x - 150, 180)
    cv.rr(900, 420, 1244, 784, 16, (14, 10, 8), OUT, 4); cv.rr(914, 434, 1230, 770, 12, (34, 22, 18))           # panel 2 agujero en la pared
    cv.ln([(870, 300), (905, 380), (890, 430), (930, 500)], (30, 20, 16), 5); cv.ln([(1260, 760), (1230, 830), (1262, 900)], (30, 20, 16), 4)
    for j in range(3):
        for i in range(2): spr(cv, box_sprite(136, 90, 16, 0, round(0.92 + 0.04 * j, 2)), 924 + i * 150, 446 + j * 104)
    cv.ell(1560, 850, 2080, 1010, (56, 34, 26)); cv.ell(1580, 856, 2060, 990, (84, 52, 38))                    # panel 3 campo
    cv.rr(1640, 760, 1964, 884, 18, (116, 72, 40), OUT, 3.5); cv.rr(1640, 760, 1964, 800, 18, (150, 96, 56), OUT, 3.5)
    for i in range(4): spr(cv, box_sprite(66, 50, 12, 0, 1.0), 1650 + i * 76, 722 - (i % 2) * 6)
    cv.ln([(2078, 730), (2008, 990)], (130, 96, 62), 10); outline_poly(cv, [(2040, 980), (2112, 958), (2090, 1012), (2020, 1022)], (170, 172, 184))
    for x in range(1450, 2160, 38):                                                                          # pasto
        h2 = r.uniform(16, 38); cv.ln([(x, 1010), (x + r.uniform(-8, 8), 1010 - h2)], (60, 76, 46), 4)
    SP[k] = cv.im; return SP[k]

def s2(cv, t, dur):
    cam = 1440 * eio(t / dur)
    cv.im.paste(s2_bg(), (int(-cam * S), 0)); cv.ox = -cam
    for i in range(3): rat(cv, 130 + i * 230, 1020 + (i % 2) * 28, 0.85, d=1 if i % 2 else -1, t=t + i)
    rat(cv, 1180, 1010, 0.75, d=-1, t=t)
    cv.ox = 0
    man(cv, 360, 1110 + abs(math.sin(t * 7)) * -3, 1.2, turn=0.62, t=t, walk=1.0)
    cv.ox = -cam * 1.5; cv.rr(-60, 1160, 160, 1320, 12, (10, 12, 14, 235), None); cv.rr(-60, 1150, 160, 1170, 8, (255, 255, 255, 24))                 # primer plano
    for x in (900, 1500): cv.rr(x, 1180, x + 150, 1330, 12, (10, 12, 14, 235), None)
    cv.ox = 0
    for key, word, x, y in (('BODEGAS', 'bodegas', 180, 320), ('PAREDES', 'paredes', 360, 320), ('CAMPOS', 'campos', 540, 320)):
        tt = t - wtime(1, word, 99)
        if tt > 0:
            sc = back(tt / 0.4); w = len(key) * 19 + 46
            if sc > 0.05:
                spr(cv, glow(70 * sc, GOLD, 90, 2), x - 70 * sc, y - 70 * sc)
                cv.rr(x - w / 2 * sc, y - 28 * sc, x + w / 2 * sc, y + 28 * sc, 14 * sc, (10, 14, 18, 235), GOLD, 3)
                if sc > 0.6: cv.tx(x, y, key, 25 * min(sc, 1.0), GOLD)
    return {'zoom': 1.03, 'cy': 0.55}

def s3(cv, t, dur):
    cam_world(cv, 500)
    t10 = wtime(2, 'diez', 2.5); decay = eo((t - t10) / 4.0) if t > t10 else 0.0
    pile_hq(cv, 360, 1560, 10, 66, 52, 15, decay=decay)
    cv.ox = cv.oy = 0
    if decay > 0: spr(cv, cone(40, 240, 620, (255, 230, 150), int(70 * min(decay * 2, 1))), 400, 60)
    rng = random.Random(9)
    for i in range(26):
        if decay <= 0: break
        x = 470 + rng.uniform(0, 170) + math.sin(t * 2 + i) * 9; y = 560 + ((t * 70 + rng.uniform(0, 520)) % 520)
        cv.ell(x - 3, y - 3, x + 3, y + 3, (150, 150, 150, int(160 * decay)))
    for i in range(7):                                                                                  # goteras de humedad
        x = 60 + i * 100; yy = ((t * 260 + i * 177) % 700) + 380
        if decay > 0.05 and i % 2 == 0: cv.ell(x - 3, yy - 6, x + 3, yy + 6, (150, 200, 230, 170))
    for i, (x0, d) in enumerate(((30, 1), (690, -1), (10, 1), (710, -1))):
        prog = eo((t - 1.0 - i * 0.8) / 3.2); x = lerp(x0, 360 + (-130 if d == 1 else 130), prog)
        rat(cv, x, 1125 + (i % 2) * 40, 1.0 + (i % 2) * 0.25, d=d, t=t + i)
    if t > t10 - 0.1:
        sc = back((t - t10) / 0.45)
        if sc > 0.05: badge(cv, 500, 300, 82 * sc, '10%' if sc > 0.5 else '', size=int(58 * min(sc, 1)))
    tp = wtime(2, 'pérdida', 99)
    if t > tp: stamp(cv, 'PÉRDIDA NORMAL', 360, 1200, 40, (230, 66, 60), -6, max(back((t - tp) / 0.4), 0.01) * 0.95)
    floaters(cv, t, 5, 7, 0, H, 150); sparkle(cv, t, 20, 8, 60)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s4(cv, t, dur):
    cv.im.paste(grad(W, H, (6, 3, 8), (64, 8, 16)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    pulse = 0.5 + 0.5 * math.sin(t * 5)
    spr(cv, glow(430, (210, 22, 34), int(150 + 60 * pulse), 1.5), 360 - 430, 880 - 430)
    for i in range(22):                                                                                 # rayos de velocidad
        a = i / 22 * 2 * math.pi + t * 0.4; r1, r2 = 220 + (t * 380 + i * 53) % 260, 520 + (t * 380 + i * 53) % 260
        cv.ln([(360 + math.cos(a) * r1, 880 + math.sin(a) * r1 * 1.4), (360 + math.cos(a) * r2, 880 + math.sin(a) * r2 * 1.4)], (255, 90, 90, 40), 6)
    turn = eio(t / 1.6)
    man(cv, 360, 1100, 1.8, turn=turn, t=t, mood='wow' if turn > 0.8 else 'n', arm='up' if t > 1.8 else 'down')
    if t > 1.7:
        sc = back((t - 1.7) / 0.35)
        if sc > 0.05: badge(cv, 360, 360, 66 * sc, '!', RED, int(96 * min(sc, 1)))
    return {'zoom': 1.0 + 0.16 * eo(t / dur), 'cy': 0.7}

def s5_bg():
    k = 's5_hq'
    if k in SP: return SP[k]
    arr = np.zeros((H * S, W * S, 3), np.float32); ys = np.linspace(0, 1, H * S)[:, None, None]
    arr[:] = np.array([84, 56, 40]) * (1 - ys) + np.array([40, 26, 20]) * ys
    pl = (np.arange(H * S)[:, None, None] // (96 * S)) % 2; arr *= (0.9 + 0.12 * pl)
    rng = np.random.default_rng(3); grain = rng.normal(0, 1, (H * S, W * S, 1)); gl = np.repeat(rng.normal(0, 1, (H * S // 6 + 1, 1, 1)), 6, 0)[:H * S]
    arr += gl * 5 + grain * 3
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, 'RGBA')
    for y in range(0, H, 96): d.rectangle([0, y * S, W * S, (y + 4) * S], fill=(0, 0, 0, 90))
    g = glow(460, (255, 214, 150), 90, 1.8); im.paste(g, (int((360 - 460) * S), int((560 - 460) * S)), g)
    SP[k] = im; return im

def s5(cv, t, dur):
    cv.im.paste(s5_bg(), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    t0 = wtime(4, 'ligas', 0.3); t1 = wtime(4, 'tenían', dur * .6)
    n = int(clamp((t - t0) / (t1 - t0 + 0.001)) * 15)
    for idx in range(15):
        r, c = divmod(idx, 3); x, y = 84 + c * 190, 310 + r * 116
        if idx > n + 2: continue
        pop = back((t - t0 - idx * ((t1 - t0) / 15.0)) / 0.3) if idx <= n else 0
        if pop <= 0.05: continue
        put_shadow(cv, x + 90, y + 110, 180, 24, 120)
        cv.im.paste(box_sprite(160, 80, 18, 0, 1.0).resize((int(178 * S * min(pop, 1.05)), int(98 * S * min(pop, 1.05)))), (int((x + (1 - min(pop, 1.05)) * 80) * S), int(y * S)), box_sprite(160, 80, 18, 0, 1.0).resize((int(178 * S * min(pop, 1.05)), int(98 * S * min(pop, 1.05)))))
        if idx < n:
            bx = x + 80; cv.rr(bx - 26, y + 8, bx + 26, y + 102, 16, None, (140, 82, 22), 10); cv.rr(bx - 26, y + 8, bx + 26, y + 102, 16, None, (236, 150, 50), 6); cv.rr(bx - 22, y + 14, bx - 14, y + 90, 4, (255, 220, 160, 110))
    plate(cv, 60, 930, 660, 1058)
    cv.tx(360, 962, 'LIGAS DE CAUCHO', 26, (190, 200, 206)); amt = 2500 * clamp((t - t0) / 3.0)
    cv.tx(360, 1018, f'$ {int(amt):,}'.replace(',', '.') + ' / MES', 54, GOLD, sh=(0, 0, 0, 170))
    tc = wtime(4, 'contarlo', 99)
    if t > tc:
        a = eo((t - tc) / 0.5); cx, cy = 596, 262
        spr(cv, glow(100, (255, 240, 200), int(110 * a), 2), cx - 100, cy - 100)
        cv.ell(cx - 64, cy - 64, cx + 64, cy + 64, (30, 30, 36), (210, 170, 70), 7); cv.ell(cx - 54, cy - 54, cx + 54, cy + 54, (244, 240, 228))
        for k in range(12): ang = k * math.pi / 6; cv.ln([(cx + math.sin(ang) * 44, cy - math.cos(ang) * 44), (cx + math.sin(ang) * 50, cy - math.cos(ang) * 50)], (50, 50, 50), 3)
        ang = (t - tc) * 14; cv.ln([(cx, cy), (cx + math.sin(ang) * 44, cy - math.cos(ang) * 44)], (40, 40, 40), 5); cv.ln([(cx, cy), (cx + math.sin(ang / 12) * 30, cy - math.cos(ang / 12) * 30)], RED, 7)
    man(cv, 360, 1268, 0.6, turn=1.0, t=t, mood='wow' if t > tc else 'n', arm='up' if int(t * 4) % 2 else 'down')
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.45}

def chart_axes(cv):
    cv.im.paste(grad(W, H, (8, 16, 36), (20, 52, 74)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    spr(cv, glow(420, (40, 120, 160), 90, 1.6), 360 - 420, 640 - 420)
    cv.rr(40, 300, 680, 1040, 26, (10, 18, 30, 170), (120, 170, 200, 90), 3)
    for y in range(380, 1000, 100): cv.rr(70, y, 650, y + 2, 1, (255, 255, 255, 30))
    cv.ln([(70, 330), (70, 1000), (650, 1000)], (200, 215, 225), 5)

def s6(cv, t, dur):
    chart_axes(cv)
    tg = wtime(5, 'invertido', 2.0); prog = eio((t - tg + 0.3) / 6.0) if t > tg - 0.3 else 0.0
    pts = []
    for i in range(8):
        v = (1.12 ** (i * 3.2) - 1) / (1.12 ** (7 * 3.2) - 1); h = 40 + v * 560
        hh = h * clamp(prog * 1.25 - (i / 7.0) * 0.25 + 0.001, 0, 1); x = 96 + i * 70
        if hh > 4:
            cv.rr(x, 1000 - hh, x + 54, 1000, 9, mix((30, 110, 70), (96, 214, 124), i / 7)); cv.rr(x + 4, 1000 - hh, x + 18, 1000, 6, (255, 255, 255, 50)); pts.append((x + 27, 1000 - hh))
    if len(pts) > 1: cv.ln(pts, (60, 40, 0, 120), 12); cv.ln(pts, GOLD, 7)
    for p in pts: spr(cv, glow(20, GOLD, 200, 1.5), p[0] - 20, p[1] - 20); cv.ell(p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9, (255, 255, 255), GOLD, 4)
    plate(cv, 90, 236, 630, 300); cv.tx(360, 268, 'SI SE HUBIERA INVERTIDO', 28, GOLD)
    for i in range(6):                                                                                    # monedas que suben
        zz = (t * 0.3 + i * 0.17) % 1; cv.ell(110 + i * 100, 1000 - zz * 500, 140 + i * 100, 1030 - zz * 500, (246, 198, 66, int(160 * (1 - zz))), (255, 240, 170, int(160 * (1 - zz))), 3)
    man(cv, 130, 1236, 0.95, turn=1.0, t=t, mood='up', arm='chin', look=(0.8, -0.6))
    if t > tg + 3.5:
        sc = back((t - tg - 3.5) / 0.5)
        if sc > 0.05: badge(cv, 560, 480, 64 * sc, '¿?', (250, 250, 255), int(70 * min(sc, 1)));
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s7(cv, t, dur):
    chart_axes(cv); ts = 0.45; shake = 0
    if ts < t < ts + 0.5: shake = math.sin(t * 90) * 12 * (1 - (t - ts) / 0.5)
    cv.ox = shake
    for i in range(8):
        v = (1.12 ** (i * 3.2) - 1) / (1.12 ** (7 * 3.2) - 1); h = 40 + v * 560
        if i > 4: h *= (1 - eo((t - ts) / 0.4)) if t > ts else 1
        x = 96 + i * 70
        if h > 4: cv.rr(x, 1000 - h, x + 54, 1000, 9, mix((30, 110, 70), (96, 214, 124), i / 7)); cv.rr(x + 4, 1000 - h, x + 18, 1000, 6, (255, 255, 255, 50))
    cv.ox = 0
    if t > ts:
        k = (t - ts); sc = clamp(1 - k / 0.25); big = 1 + 1.6 * sc
        if k < 0.7:
            r = 80 + k * 700; cv.ell(360 - r, 620 - r * 0.8, 360 + r, 620 + r * 0.8, None, (255, 120, 100, int(200 * (1 - k / 0.7))), 6)
        stamp(cv, 'NO LO HIZO', 360, 620, 74, (236, 60, 54), -8, big * 0.85, 255)
    tl = wtime(6, 'tener', 99)
    if t > tl:
        a = eo((t - tl) / 0.6); plate(cv, 60, 1060, 660, 1200, GOLD, int(225 * a))
        cv.tx(360, 1102, 'DINERO PARADO', 40, (255, 255, 255, int(255 * a))); cv.tx(360, 1160, '= DINERO PERDIDO', 40, GOLD + (int(255 * a),), sh=(0, 0, 0, 150))
        sack(cv, 560, 930, 0.7, t)
        for i in range(3):
            zz = (t * 0.7 + i * 0.33) % 1; cv.tx(540 + zz * 70, 800 - zz * 150, 'Z', int(26 + i * 10), (255, 255, 255, int(230 * (1 - zz))))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55, 'glitch': 1.0 if ts < t < ts + 0.18 else 0.0}

SCENES = [s1, s2, s3, s4, s5, s6, s7, lambda cv, t, d: s1(cv, t, d, loop_end=True)]

# ======================= posproducción =======================
_VIG = None; _NZ = None
def post(im, zoom, cy, n, fade=1.0, glitch=0.0):
    global _VIG, _NZ
    w, h = im.size; bw, bh = w / zoom, h / zoom; x0 = (w - bw) / 2; y0 = clamp((h - bh) * cy, 0, h - bh)
    out = im.resize((OW, OH), Image.LANCZOS, box=(x0, y0, x0 + bw, y0 + bh))
    a = np.asarray(out, np.float32) / 255.0
    lum = a.mean(2, keepdims=True)
    small = Image.fromarray((np.clip((lum - (0.68 if HQ else 0.58)) * 2.4, 0, 1) * a * 255).astype(np.uint8)).resize((OW // 4, OH // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(5)).resize((OW, OH), Image.BILINEAR)
    a = a + np.asarray(small, np.float32) / 255.0 * (0.45 if HQ else 0.85)
    a = (a - 0.5) * 1.07 + 0.5; a = a * np.array([1.03, 1.0, 0.97], np.float32) + np.array([0.0, 0.006, 0.014], np.float32) * (1 - lum)
    if _VIG is None:
        yy, xx = np.mgrid[0:OH, 0:OW]; d = np.sqrt(((xx - OW / 2) / (OW / 2)) ** 2 + ((yy - OH / 2) / (OH / 2)) ** 2); _VIG = (1 - np.clip((d - 0.6) / 0.9, 0, 1) ** 1.5 * 0.5)[..., None].astype(np.float32)
        _NZ = [np.random.default_rng(i).normal(0, 0.007 if HQ else 0.014, (OH, OW, 1)).astype(np.float32) for i in range(6)]
    a = a * _VIG + _NZ[n % 6]
    if glitch > 0:
        g = int(14 * OW / W); a[:, :, 0] = np.roll(a[:, :, 0], g, 1); a[:, :, 2] = np.roll(a[:, :, 2], -g, 1)
    a = a * fade
    out = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    if HQ: out = out.filter(ImageFilter.UnsharpMask(radius=1.4, percent=70, threshold=2))   # más enfoque
    return out

_SUBFONT = {}
def sfont(sz):
    sz = int(sz)
    if sz not in _SUBFONT:
        try: _SUBFONT[sz] = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', sz)
        except Exception: _SUBFONT[sz] = font(sz)
    return _SUBFONT[sz]

def build_chunks2():
    import render as R
    ch = []
    for si, ws in enumerate(R.WORDS):
        cur = []
        for j, w in enumerate(ws):
            cur.append(w)
            txt = ' '.join(x['w'] for x in cur)
            last = j == len(ws) - 1
            if last or len(cur) >= 4 or w['w'][-1:] in '.,:?!…' or len(txt) + len(ws[j + 1]['w']) > 25:
                t0 = R.START[si] + R.VOICE_DELAY + cur[0]['t']
                nxt = ws[j + 1]['t'] if not last else R.DURS[si]
                ch.append({'t0': t0, 't1': R.START[si] + R.VOICE_DELAY + nxt + 0.05, 'words': [(x['w'], R.START[si] + R.VOICE_DELAY + x['t']) for x in cur]})
                cur = []
    return ch
CHUNKS2 = build_chunks2()

SUB_Y, SUB_SIZE, SUB_ALPHA = 150, 31, 92
def subs_final(img, t):
    if HQ: return subs_v2(img, t)
    """Subtítulos pequeños y elegantes, siempre dentro del área segura (máx. 520 px de ancho)."""
    c = None
    for ch in CHUNKS2:
        if ch['t0'] - 0.05 <= t < ch['t1']: c = ch; break
    if not c: return
    al = clamp((t - c['t0'] + 0.05) / 0.16)
    base = SUB_SIZE * S; f = sfont(base); ws = [w for w, _ in c['words']]
    tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    sp = tmp.textlength(' ', font=f); widths = [tmp.textlength(w, font=f) for w in ws]; tot = sum(widths) + sp * (len(ws) - 1)
    maxw = 520 * S
    if tot > maxw:
        f = sfont(base * maxw / tot); sp = tmp.textlength(' ', font=f); widths = [tmp.textlength(w, font=f) for w in ws]; tot = sum(widths) + sp * (len(ws) - 1)
    LH = 120 * S; lay = Image.new('RGBA', (W * S, LH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); cy = LH // 2
    px, py = 20 * S, 13 * S; x0 = (W * S - tot) / 2
    d.rounded_rectangle([x0 - px, cy - 25 * S - py + 6 * S, x0 + tot + px, cy + 25 * S + py - 6 * S], radius=26 * S, fill=(6, 10, 16, SUB_ALPHA))
    sh = Image.new('RGBA', lay.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh); x = x0
    for (w, tw), wd in zip(c['words'], widths):
        sd.text((x, cy + 2 * S), w, font=f, fill=(0, 0, 0, 150), anchor='lm'); x += wd + sp
    sh = sh.filter(ImageFilter.GaussianBlur(2.2 * S)); lay = Image.alpha_composite(lay, sh); d = ImageDraw.Draw(lay); x = x0
    for (w, tw), wd in zip(c['words'], widths):
        spoken = t >= tw - 0.02; key = norm(w) in KEY or any(ch.isdigit() for ch in w)
        col = (244, 200, 96) if key else (255, 255, 255); a2 = 245 if spoken else 120
        d.text((x, cy), w, font=f, fill=col + (a2,), anchor='lm'); x += wd + sp
    lay = lay.resize((W, LH // S), Image.LANCZOS)
    if al < 1: lay.putalpha(lay.getchannel('A').point(lambda v: int(v * al)))
    img.paste(lay, (0, SUB_Y - (LH // S) // 2 + int((1 - al) * 6)), lay)

_SF2 = {}
def sfont2(sz, w='Bold'):
    k = (int(sz), w)
    if k not in _SF2:
        try: _SF2[k] = ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', int(sz))
        except Exception: _SF2[k] = font(int(sz))
    return _SF2[k]
def subs_v2(img, t):
    """Subtítulos HQ: mismo tamaño visual, dibujados al doble de la resolución final, con contorno fino,
    sombra suave, cápsula de cristal y resaltado tipo karaoke que se desliza de palabra en palabra."""
    c = None
    for ch in CHUNKS2:
        if ch['t0'] - 0.05 <= t < ch['t1']: c = ch; break
    if not c: return
    O = OW / W; Q = 2                       # O: escala salida/720 ; Q: supersampling del texto
    k = O * Q
    al = eo(clamp((t - c['t0'] + 0.05) / 0.18))
    f = sfont2(SUB_SIZE * k, 'Bold'); ws = [w for w, _ in c['words']]
    tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    sp = tmp.textlength(' ', font=f) * 1.35; widths = [tmp.textlength(w, font=f) for w in ws]; tot = sum(widths) + sp * (len(ws) - 1)
    maxw = 540 * k
    if tot > maxw:
        f = sfont2(SUB_SIZE * k * maxw / tot, 'Bold'); sp = tmp.textlength(' ', font=f) * 1.35; widths = [tmp.textlength(w, font=f) for w in ws]; tot = sum(widths) + sp * (len(ws) - 1)
    LW, LH = int(OW * Q), int(130 * k); lay = Image.new('RGBA', (LW, LH), (0, 0, 0, 0)); cy = LH // 2
    asc, desc = f.getmetrics(); th = asc + desc
    px, py = 18 * k, 10 * k; x0 = (LW - tot) / 2
    box = [x0 - px, cy - th / 2 - py, x0 + tot + px, cy + th / 2 + py]
    # sin fondo: solo texto con sombra suave y contorno fino
    xs = []; x = x0
    for wd in widths: xs.append(x); x += wd + sp
    cur = -1
    for j, (w, tw) in enumerate(c['words']):
        if t >= tw - 0.03: cur = j
    sh = Image.new('RGBA', lay.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for j, w in enumerate(ws): sd.text((xs[j], cy + 2.5 * k), w, font=f, fill=(0, 0, 0, 170), anchor='lm', stroke_width=int(2.5 * k), stroke_fill=(0, 0, 0, 170))
    lay = Image.alpha_composite(lay, sh.filter(ImageFilter.GaussianBlur(4 * k))); d = ImageDraw.Draw(lay)
    for j, ((w, tw), wd) in enumerate(zip(c['words'], widths)):
        key = norm(w) in KEY or any(ch.isdigit() for ch in w)
        spoken = clamp((t - tw + 0.03) / 0.08)
        if j == cur: col = (255, 200, 70); a2 = 255
        else: col = (255, 222, 130) if key else (255, 255, 255); a2 = int(150 + 105 * spoken)
        d.text((xs[j], cy), w, font=f, fill=col + (a2,), anchor='lm', stroke_width=max(1, int(1.4 * k)), stroke_fill=(10, 10, 14, a2))
    sc = 0.96 + 0.04 * al
    out = lay.resize((int(LW / Q * sc), int(LH / Q * sc)), Image.LANCZOS)
    if al < 1: out.putalpha(out.getchannel('A').point(lambda v: int(v * al)))
    img.paste(out, (int((OW - out.width) / 2), int(SUB_Y * O - out.height / 2 + (1 - al) * 10 * O)), out)

def frame(n):
    t = n / FPS; i = scene_at(t); end = START[i + 1] if i + 1 < len(START) else TOTAL
    lt, dur = t - START[i], end - START[i]
    cv = Cv(); info = SCENES[i](cv, lt, dur) or {}
    fade = clamp(lt / 0.18) if i > 0 else 1.0
    im = post(cv.im, info.get('zoom', 1.0), info.get('cy', 0.5), n, fade, info.get('glitch', 0.0))
    subs_final(im, t)
    return im.tobytes()

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'preview':
        os.makedirs('preview', exist_ok=True)
        picks = [10, 55, int(START[1] * FPS) + 30, int(START[1] * FPS) + 240, int(START[2] * FPS) + 240, int(START[2] * FPS) + 60,
                 int(START[3] * FPS) + 80, int(START[4] * FPS) + 200, int(START[5] * FPS) + 170, int(START[6] * FPS) + 20, int(START[6] * FPS) + 220, int(START[7] * FPS) + 100]
        sheet = Image.new('RGB', (360 * 6, 640 * 2)); import time; t0 = time.time()
        for k, n in enumerate(picks):
            im = Image.frombytes('RGB', (W, H), frame(n)); im.save(f'preview/f{k}.png'); sheet.paste(im.resize((360, 640)), ((k % 6) * 360, (k // 6) * 640))
        sheet.save('preview/sheet_hq.png'); print('ok', round((time.time() - t0) / 12, 2), 's/frame'); sys.exit()
    from multiprocessing import Pool
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', 'video_silent.mp4'], stdin=subprocess.PIPE)
    with Pool(4) as p:
        for k, b in enumerate(p.imap(frame, range(NFR), chunksize=4)):
            ff.stdin.write(b)
            if k % 200 == 0: print(k, '/', NFR, flush=True)
    ff.stdin.close(); ff.wait(); print('video listo')
