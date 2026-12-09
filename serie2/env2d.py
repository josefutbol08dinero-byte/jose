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
def city_sunset(seed=1, night=False):
    """Calle de ciudad al atardecer: cielo naranja-rosa, rascacielos, acera y calzada."""
    if night:
        sky = vgrad(WS, HS, [(0, (30, 20, 56)), (.3, (80, 40, 96)), (.5, (190, 80, 110)), (.6, (240, 130, 110)), (1, (240, 130, 110))])
        sky += glow_layer((WS, HS), 720, 1500, 900, (255, 120, 90), .5)
    else:
        sky = vgrad(WS, HS, [(0, (54, 40, 92)), (.25, (170, 80, 110)), (.42, (255, 150, 90)), (.55, (255, 196, 120)), (1, (255, 196, 120))])
        sky += glow_layer((WS, HS), 980, 1220, 700, (255, 200, 120), .9)
    back = to_im(sky); d = ImageDraw.Draw(back, 'RGBA')
    if night:
        r0 = random.Random(9)
        for i in range(120):
            x, y, s_ = r0.uniform(0, WS), r0.uniform(0, 1000), r0.uniform(1.5, 4); d.ellipse([x - s_, y - s_, x + s_, y + s_], fill=(255, 240, 255, r0.randint(90, 230)))
        d.ellipse([1040, 220, 1180, 360], fill=(255, 244, 230)); d.ellipse([1080, 230, 1200, 350], fill=(90, 50, 100))
    else:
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
    for i, (bx, by, bw, col) in enumerate(specs): building(d, bx, by, bx + bw, 1700, col, seed=i + seed, lit=.6 if night else .35)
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



def floor_persp(d, y0, y1, col_a, col_b, vx=720, n=14, rows=(), lw=4):
    for i in range(-n, n + 1): d.line([(vx + i * 110, y0), (vx + i * 330, y1)], fill=col_b, width=lw)
    for y in rows: d.line([(0, y), (WS, y)], fill=col_b, width=lw)

def sea(d, y0, y1, top, bot, seed=3, hl=(255, 255, 255)):
    r = random.Random(seed); h = y1 - y0
    for i in range(int(h)):
        k = i / max(h - 1, 1); d.line([(0, y0 + i), (WS, y0 + i)], fill=tuple(int(top[j] + (bot[j] - top[j]) * k) for j in range(3)))
    for i in range(160):
        y = y0 + (r.random() ** 1.6) * h; w = 20 + (y - y0) / h * 120; x = r.uniform(-50, WS)
        d.line([(x, y), (x + w, y)], fill=hl + (int(60 + 80 * (y - y0) / h),), width=max(2, int(2 + (y - y0) / h * 5)))

def day_sky(top=(70, 150, 230), mid=(150, 205, 245), hor=(225, 238, 246), y_hor=.5, seed=4, sun=None):
    sky = vgrad(WS, HS, [(0, top), (y_hor * .6, mid), (y_hor, hor), (1, hor)])
    if sun: sky += glow_layer((WS, HS), sun[0], sun[1], 500, (255, 240, 200), .6)
    im = to_im(sky); d = ImageDraw.Draw(im, 'RGBA'); clouds(d, WS, HS, seed, (255, 255, 255, 120), 6, 220, int(HS * y_hor * .8))
    if sun: d.ellipse([sun[0] - 70, sun[1] - 70, sun[0] + 70, sun[1] + 70], fill=(255, 250, 225))
    return im.filter(ImageFilter.GaussianBlur(1.5))

def mansion():
    """Mansión moderna frente al mar con piscina (día)."""
    back = day_sky(y_hor=.47, sun=(1150, 520)); d = ImageDraw.Draw(back, 'RGBA')
    d.polygon([(0, 1170), (260, 1080), (520, 1150), (760, 1110), (900, 1200), (0, 1210)], fill=(90, 140, 130))       # isla lejana
    sea(d, 1200, 1560, (40, 130, 190), (60, 170, 200), 3)
    mid = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(mid)
    for x, h, sd in ((60, 760, 1), (1330, 700, 2)): palm(d, x, 1620, h, sd)
    d.rectangle([140, 1560, 1300, 1640], fill=(200, 196, 190))                                          # zócalo
    d.rectangle([180, 1260, 1260, 1580], fill=(244, 242, 236))                                          # planta baja
    for i in range(6):                                                                                  # ventanales con luz
        x = 220 + i * 172; d.rectangle([x, 1300, x + 150, 1560], fill=(130, 175, 205)); d.rectangle([x, 1440, x + 150, 1560], fill=(255, 214, 150))
        d.polygon([(x, 1300), (x + 60, 1300), (x, 1380)], fill=(200, 226, 240)); d.rectangle([x + 72, 1300, x + 78, 1560], fill=(220, 220, 220))
    d.rectangle([320, 960, 1200, 1260], fill=(250, 250, 248)); d.rectangle([320, 960, 520, 1260], fill=(176, 124, 84))   # planta alta y madera
    for i in range(4):
        x = 560 + i * 155; d.rectangle([x, 1000, x + 135, 1240], fill=(120, 170, 205)); d.rectangle([x, 1150, x + 135, 1240], fill=(255, 210, 150))
        d.polygon([(x, 1000), (x + 50, 1000), (x, 1070)], fill=(205, 230, 242))
    d.rectangle([260, 930, 1260, 972], fill=(255, 255, 255)); d.rectangle([260, 972, 1260, 990], fill=(190, 190, 196))   # losa volada
    d.rectangle([150, 1240, 1290, 1270], fill=(255, 255, 255)); d.rectangle([150, 1270, 1290, 1284], fill=(196, 196, 200))
    d.rectangle([180, 1270, 1260, 1300], fill=(150, 150, 156, 120))
    for x in (390, 1060): d.rectangle([x, 1600, x + 120, 1660], fill=(70, 130, 70)); d.ellipse([x - 30, 1500, x + 150, 1640], fill=(80, 150, 80))
    front = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(front)
    deck = vgrad(WS, HS - 1640, [(0, (226, 214, 196)), (1, (196, 180, 160))]); front.paste(to_im(deck), (0, 1640)); d = ImageDraw.Draw(front, 'RGBA')
    floor_persp(d, 1640, HS, None, (180, 164, 146), rows=(1760, 1930, 2160, 2460), lw=3)
    pool = [(620, 1700), (1440, 1700), (1440, 2300), (420, 2300)]
    d.polygon([(p[0] - 24 if i in (0, 3) else p[0], p[1] + (-20 if i < 2 else 24)) for i, p in enumerate(pool)], fill=(250, 250, 248))
    pm = Image.new('L', (WS, HS), 0); ImageDraw.Draw(pm).polygon(pool, fill=255)
    wat = vgrad(WS, HS, [(0, (60, 200, 220)), (.66, (60, 200, 220)), (.9, (30, 150, 200)), (1, (30, 150, 200))])
    wat_im = to_im(wat); dw = ImageDraw.Draw(wat_im, 'RGBA'); r = random.Random(5)
    for i in range(140):
        x, y = r.uniform(400, WS), r.uniform(1700, 2300); dw.arc([x, y, x + r.uniform(40, 120), y + 24], 200, 340, fill=(220, 255, 255, 150), width=4)
    front.paste(wat_im, (0, 0), pm)
    return back, mid, front

def airport():
    back = day_sky((90, 150, 220), (170, 200, 235), (250, 220, 190), .55, 6, sun=(300, 900)); d = ImageDraw.Draw(back, 'RGBA')
    d.rectangle([0, 1330, WS, 1420], fill=(176, 184, 196))
    for x in range(0, WS, 120): d.rectangle([x + 10, 1345, x + 100, 1395], fill=(110, 150, 190))                       # terminal
    d.rectangle([0, 1320, WS, 1334], fill=(220, 224, 230))
    d.rectangle([1150, 960, 1200, 1330], fill=(200, 204, 212)); d.polygon([(1100, 960), (1250, 960), (1230, 880), (1120, 880)], fill=(70, 110, 150))
    d.rectangle([1100, 950, 1250, 966], fill=(230, 230, 236))
    d.rectangle([0, 1420, WS, 1480], fill=(120, 160, 90))
    front = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); tm = vgrad(WS, HS - 1480, [(0, (150, 150, 158)), (1, (96, 96, 104))]); front.paste(to_im(tm), (0, 1480))
    d = ImageDraw.Draw(front, 'RGBA')
    for i in range(14): y = 1480 + (i / 13) ** 1.8 * 1080; d.line([(0, y), (WS, y)], fill=(120, 120, 128, 80), width=3)
    d.polygon([(700, 1480), (740, 1480), (1000, HS), (880, HS)], fill=(250, 210, 60))                                    # línea de rodaje
    for i in range(6): y = 1520 + i * 180; d.polygon([(80 - i * 30, y), (120 - i * 30, y), (60 - i * 40, y + 90), (10 - i * 40, y + 90)], fill=(240, 240, 240, 180))
    return back, Image.new('RGBA', (WS, HS), (0, 0, 0, 0)), front

def port():
    back = day_sky((60, 140, 220), (140, 200, 240), (230, 240, 246), .44, 8, sun=(1180, 420)); d = ImageDraw.Draw(back, 'RGBA')
    d.polygon([(0, 1130), (200, 980), (420, 1060), (640, 940), (900, 1080), (1160, 990), (1440, 1100), (1440, 1140), (0, 1140)], fill=(110, 150, 150))
    d.polygon([(0, 1140), (300, 1080), (700, 1130), (1100, 1070), (1440, 1130), (1440, 1150), (0, 1150)], fill=(80, 130, 120))
    for i in range(14): x = 60 + i * 100; d.rectangle([x, 1110, x + 60, 1146], fill=(240, 236, 226)); d.rectangle([x, 1110, x + 60, 1122], fill=(200, 110, 80))
    sea(d, 1146, 2000, (30, 120, 170), (20, 150, 170), 7)
    front = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(front, 'RGBA')
    d.rectangle([0, 1960, WS, HS], fill=(170, 120, 80))
    for i in range(30):
        y = 1960 + (i / 29) ** 1.5 * 600; d.line([(0, y), (WS, y)], fill=(130, 88, 58), width=3 + i // 6)
    d.rectangle([0, 1940, WS, 1976], fill=(120, 84, 56))
    for x in (100, 1340): d.rectangle([x - 22, 1880, x + 22, 1990], fill=(90, 64, 44)); d.ellipse([x - 26, 1866, x + 26, 1896], fill=(110, 80, 56))
    return back, Image.new('RGBA', (WS, HS), (0, 0, 0, 0)), front

def garage():
    """Concesionario/garaje de lujo: paredes grafito, tiras LED y suelo pulido."""
    wall = vgrad(WS, HS, [(0, (54, 54, 64)), (.55, (84, 84, 96)), (1, (84, 84, 96))]); back = to_im(wall); d = ImageDraw.Draw(back, 'RGBA')
    for y in (260, 520): d.rectangle([0, y, WS, y + 16], fill=(250, 246, 230))
    back = Image.fromarray(np.clip(np.asarray(back, np.float32) + glow_layer((WS, HS), 720, 268, 900, (255, 240, 210), .25) + glow_layer((WS, HS), 720, 528, 900, (255, 240, 210), .2), 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(back, 'RGBA')
    for x in (0, 470, 950, 1420): d.rectangle([x - 20, 560, x + 20, 1500], fill=(110, 110, 120)); d.rectangle([x + 12, 560, x + 20, 1500], fill=(80, 80, 90))
    d.rectangle([470, 680, 970, 830], fill=(26, 26, 32))
    fl = vgrad(WS, HS - 1500, [(0, (110, 110, 120)), (1, (46, 46, 54))]); back.paste(to_im(fl), (0, 1500)); d = ImageDraw.Draw(back, 'RGBA')
    floor_persp(d, 1500, HS, None, (90, 90, 100), rows=(1600, 1760, 2000, 2340), lw=3)
    d.rectangle([0, 1490, WS, 1506], fill=(140, 140, 150))
    return back, Image.new('RGBA', (WS, HS), (0, 0, 0, 0)), Image.new('RGBA', (WS, HS), (0, 0, 0, 0))

def penthouse():
    """Ático de noche: ventanal enorme a la ciudad, suelo de madera, sofá y lámpara."""
    back = city_sunset(3, night=True)
    b = back[0].copy(); b.alpha_composite(back[1]) if b.mode == 'RGBA' else b.paste(back[1], (0, 0), back[1])
    b = b.convert('RGB').resize((WS, HS)).filter(ImageFilter.GaussianBlur(2))
    mid = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(mid, 'RGBA')
    d.rectangle([0, 170, WS, 1600], fill=(120, 140, 200, 26))
    d.rectangle([0, 0, WS, 150], fill=(60, 50, 56)); d.rectangle([0, 150, WS, 170], fill=(40, 34, 38))
    for x in (0, 360, 720, 1080, 1440): d.rectangle([x - 14, 150, x + 14, 1620], fill=(40, 34, 38))
    d.rectangle([0, 900, WS, 914], fill=(40, 34, 38)); d.rectangle([0, 1600, WS, 1640], fill=(50, 42, 46))
    flo = vgrad(WS, HS - 1640, [(0, (150, 100, 70)), (1, (100, 64, 44))]); mid.paste(to_im(flo), (0, 1640)); d = ImageDraw.Draw(mid, 'RGBA')
    for i in range(-10, 20): d.line([(720 + i * 70, 1640), (720 + i * 260, HS)], fill=(120, 80, 56), width=4)
    d.rounded_rectangle([-60, 1720, 380, 1900], radius=40, fill=(200, 196, 190)); d.rounded_rectangle([-60, 1620, 340, 1760], radius=40, fill=(220, 216, 210))
    d.rounded_rectangle([60, 1660, 200, 1760], radius=24, fill=(220, 170, 90)); d.rectangle([-60, 1890, 380, 1910], fill=(60, 50, 50))
    d.rectangle([1200, 1700, 1300, 1900], fill=(230, 226, 220)); d.ellipse([1130, 1380, 1380, 1740], fill=(60, 130, 70)); d.ellipse([1180, 1300, 1340, 1560], fill=(80, 150, 80))
    d.line([(980, 170), (980, 560)], fill=(30, 30, 30), width=4); d.polygon([(920, 560), (1040, 560), (1010, 500), (950, 500)], fill=(230, 190, 120))
    out = Image.fromarray(np.clip(np.asarray(b, np.float32) * 0.85, 0, 255).astype(np.uint8))
    return out, mid, Image.new('RGBA', (WS, HS), (0, 0, 0, 0))

def bank():
    """Interior de banco clásico: mármol, columnas, mostrador y rótulo dorado."""
    wall = vgrad(WS, HS, [(0, (196, 176, 150)), (.6, (226, 210, 186)), (1, (226, 210, 186))]); back = to_im(wall); d = ImageDraw.Draw(back, 'RGBA')
    r = random.Random(2)
    for i in range(50): x, y = r.uniform(0, WS), r.uniform(0, 1500); d.line([(x, y), (x + r.uniform(-200, 200), y + r.uniform(40, 200))], fill=(180, 160, 140, 90), width=3)
    d.rectangle([0, 120, WS, 200], fill=(160, 130, 100)); d.rectangle([0, 200, WS, 220], fill=(120, 96, 76))
    for x in (90, 520, 920, 1350):
        d.rectangle([x - 60, 220, x + 60, 1500], fill=(240, 230, 214))
        for j in range(5): d.line([(x - 40 + j * 20, 240), (x - 40 + j * 20, 1480)], fill=(210, 196, 176), width=5)
        d.rectangle([x - 80, 220, x + 80, 260], fill=(250, 244, 230)); d.rectangle([x - 80, 1460, x + 80, 1500], fill=(250, 244, 230))
    d.rounded_rectangle([600, 600, 840, 830], radius=120, fill=(60, 50, 44)); d.ellipse([616, 616, 824, 824], fill=(250, 248, 240))
    d.line([(720, 720), (720, 650)], fill=(30, 30, 30), width=8); d.line([(720, 720), (780, 740)], fill=(30, 30, 30), width=6)
    d.rectangle([0, 1180, WS, 1500], fill=(120, 76, 50)); d.rectangle([0, 1170, WS, 1200], fill=(160, 110, 74))         # mostrador
    for x in range(0, WS, 240): d.rectangle([x + 20, 1240, x + 220, 1460], outline=(96, 60, 40), width=6)
    d.rectangle([0, 820, WS, 1170], fill=(200, 230, 240, 70)); d.rectangle([0, 812, WS, 826], fill=(200, 170, 90))
    for x in range(0, WS, 240): d.rectangle([x, 812, x + 10, 1170], fill=(200, 170, 90))
    fl = Image.new('RGB', (WS, HS - 1500), (230, 224, 214)); df = ImageDraw.Draw(fl)
    for i in range(16):
        for j in range(9):
            y0 = (j / 9) ** 1.4 * (HS - 1500); y1 = ((j + 1) / 9) ** 1.4 * (HS - 1500)
            if (i + j) % 2: df.polygon([(720 + (i - 8) * 110 * (1 + y0 / 400), y0), (720 + (i - 7) * 110 * (1 + y0 / 400), y0), (720 + (i - 7) * 110 * (1 + y1 / 400), y1), (720 + (i - 8) * 110 * (1 + y1 / 400), y1)], fill=(60, 60, 66))
    back.paste(fl, (0, 1500))
    return back, Image.new('RGBA', (WS, HS), (0, 0, 0, 0)), Image.new('RGBA', (WS, HS), (0, 0, 0, 0))

def skyline_day():
    """Ciudad de día con rascacielos de cristal y plaza (para la torre de billetes)."""
    back = day_sky((60, 140, 230), (140, 195, 240), (220, 234, 244), .6, 11); d = ImageDraw.Draw(back, 'RGBA')
    r = random.Random(4); x = -30
    while x < WS:
        w = r.uniform(90, 170); h = r.uniform(300, 700); d.rectangle([x, 1560 - h, x + w, 1600], fill=(150, 175, 200)); x += w + 10
    mid = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(mid)
    for i, (bx, by, bw) in enumerate([(-40, 700, 260), (230, 1000, 200), (1000, 760, 240), (1230, 1040, 240)]):
        g = vgrad(bw, 1800 - by, [(0, (90, 150, 200)), (1, (50, 90, 140))]); mid.paste(to_im(g), (int(bx), by)); d = ImageDraw.Draw(mid, 'RGBA')
        for yy in range(by + 20, 1800, 46): d.line([(bx, yy), (bx + bw, yy)], fill=(30, 60, 100), width=4)
        for xx in range(int(bx) + 20, int(bx + bw), 40): d.line([(xx, by), (xx, 1800)], fill=(60, 100, 150), width=3)
        d.polygon([(bx, by), (bx + bw * .5, by), (bx, by + 300)], fill=(200, 230, 250, 90))
    front = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); pl = vgrad(WS, HS - 1800, [(0, (200, 196, 190)), (1, (160, 156, 150))]); front.paste(to_im(pl), (0, 1800))
    d = ImageDraw.Draw(front, 'RGBA'); floor_persp(d, 1800, HS, None, (176, 170, 164), rows=(1900, 2060, 2300), lw=3)
    for x in (150, 1290): lamp(d, x, 1900, 560)
    return back, mid, front

def beach():
    back = day_sky((40, 140, 230), (120, 200, 245), (230, 244, 246), .5, 12, sun=(1100, 600)); d = ImageDraw.Draw(back, 'RGBA')
    sea(d, 1280, 1700, (20, 130, 190), (40, 190, 200), 9)
    front = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(front, 'RGBA')
    d.polygon([(0, 1700), (WS, 1660), (WS, 1740), (0, 1780)], fill=(250, 250, 245, 200))
    sand = vgrad(WS, HS - 1720, [(0, (250, 226, 180)), (1, (226, 196, 150))]); m = Image.new('L', (WS, HS), 0); ImageDraw.Draw(m).polygon([(0, 1760), (WS, 1720), (WS, HS), (0, HS)], fill=255)
    sl = Image.new('RGB', (WS, HS)); sl.paste(to_im(sand), (0, 1720)); front.paste(sl, (0, 0), m); d = ImageDraw.Draw(front, 'RGBA')
    r = random.Random(3)
    for i in range(300): x, y = r.uniform(0, WS), r.uniform(1760, HS); d.ellipse([x, y, x + 5, y + 4], fill=(200, 170, 120, 120))
    for x, h, sd in ((80, 1100, 3), (1360, 980, 4)): palm(d, x, 2000, h, sd)
    d.line([(1150, 1560), (1060, 2060)], fill=(240, 240, 240), width=14)
    d.chord([860, 1420, 1440, 1700], 180, 360, fill=(240, 80, 70)); d.chord([1010, 1420, 1290, 1700], 180, 360, fill=(255, 250, 240))
    d.polygon([(960, 2060), (1300, 2010), (1330, 2060), (990, 2110)], fill=(255, 255, 255)); d.polygon([(1240, 2020), (1340, 1900), (1360, 1920), (1300, 2040)], fill=(250, 250, 250))
    return back, Image.new('RGBA', (WS, HS), (0, 0, 0, 0)), front

def campus():
    """Sede tecnológica: edificio de cristal, césped, árboles y plaza (día)."""
    back = day_sky((70, 150, 230), (150, 205, 245), (225, 238, 246), .5, 14, sun=(260, 480)); d = ImageDraw.Draw(back, 'RGBA')
    d.polygon([(0, 1250), (400, 1180), (900, 1230), (1440, 1170), (1440, 1300), (0, 1300)], fill=(120, 170, 130))
    mid = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(mid, 'RGBA')
    g = vgrad(1240, 760, [(0, (170, 210, 235)), (1, (90, 140, 180))]); mid.paste(to_im(g), (100, 760)); d = ImageDraw.Draw(mid, 'RGBA')
    for x in range(100, 1341, 124): d.rectangle([x, 760, x + 8, 1520], fill=(235, 240, 245))
    for y in range(760, 1521, 152): d.rectangle([100, y, 1340, y + 10], fill=(235, 240, 245))
    for x in range(124, 1330, 124):
        for y in range(780, 1500, 152):
            if (x * 7 + y) % 5 < 2: d.rectangle([x, y + 60, x + 100, y + 140], fill=(255, 230, 170, 120))
    d.polygon([(100, 760), (700, 760), (100, 1200)], fill=(255, 255, 255, 50))
    d.rectangle([80, 720, 1360, 770], fill=(245, 245, 248)); d.rectangle([560, 1360, 880, 1520], fill=(60, 80, 100))
    d.rounded_rectangle([420, 600, 1020, 716], radius=58, fill=(255, 255, 255)); d.ellipse([460, 624, 528, 692], outline=(110, 110, 120), width=10)
    d.line([(518, 682), (546, 710)], fill=(110, 110, 120), width=12)
    for x, c in ((600, (66, 133, 244)), (680, (234, 67, 53)), (760, (251, 188, 5)), (840, (52, 168, 83))): d.ellipse([x, 640, x + 36, 676], fill=c)
    for x in (60, 1380): d.rectangle([x - 14, 1400, x + 14, 1620], fill=(110, 80, 56)); d.ellipse([x - 150, 1140, x + 150, 1460], fill=(60, 140, 70)); d.ellipse([x - 100, 1100, x + 110, 1340], fill=(80, 160, 80))
    front = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(front, 'RGBA')
    d.rectangle([0, 1520, WS, 1660], fill=(110, 170, 80))
    pl = vgrad(WS, HS - 1640, [(0, (214, 208, 200)), (1, (176, 170, 160))]); front.paste(to_im(pl), (0, 1640)); d = ImageDraw.Draw(front, 'RGBA')
    floor_persp(d, 1640, HS, None, (190, 182, 172), rows=(1760, 1960, 2240), lw=3)
    for x in (180, 1260):
        d.rectangle([x - 60, 1980, x + 60, 2020], fill=(140, 100, 70)); d.ellipse([x - 90, 1840, x + 90, 2000], fill=(70, 150, 80))
    return back, mid, front

def living():
    """Salón de casa acogedor: ventana con ciudad al atardecer, sofá, lámpara, estantería y alfombra."""
    wall = vgrad(WS, HS, [(0, (232, 214, 190)), (.65, (214, 192, 166)), (1, (214, 192, 166))]); back = to_im(wall); d = ImageDraw.Draw(back, 'RGBA')
    win = vgrad(560, 640, [(0, (120, 90, 150)), (.5, (250, 150, 110)), (1, (255, 200, 140))]); back.paste(to_im(win), (800, 420)); d = ImageDraw.Draw(back, 'RGBA')
    r = random.Random(5); x = 800
    while x < 1360: w = r.uniform(50, 110); h = r.uniform(120, 360); d.rectangle([x, 1060 - h, x + w, 1060], fill=(90, 70, 100)); x += w + 6
    d.rectangle([790, 410, 1370, 430], fill=(250, 246, 240)); d.rectangle([790, 1050, 1370, 1080], fill=(250, 246, 240))
    d.rectangle([1070, 420, 1090, 1060], fill=(250, 246, 240)); d.rectangle([800, 730, 1360, 744], fill=(250, 246, 240))
    d.rectangle([740, 380, 800, 1200], fill=(180, 70, 60)); d.rectangle([1360, 380, 1420, 1200], fill=(180, 70, 60))
    d.rectangle([80, 420, 520, 1300], fill=(140, 96, 64))
    for y in (560, 760, 960, 1160): d.rectangle([80, y, 520, y + 18], fill=(110, 74, 48))
    for j, y in enumerate((560, 760, 960, 1160)):
        x = 100
        while x < 480:
            w = r.uniform(24, 46); h = r.uniform(110, 170); d.rectangle([x, y - h, x + w, y], fill=r.choice([(200, 60, 60), (60, 120, 180), (230, 190, 80), (80, 150, 90), (240, 240, 230)])); x += w + 4
    flo = vgrad(WS, HS - 1600, [(0, (160, 110, 72)), (1, (120, 80, 52))]); back.paste(to_im(flo), (0, 1600)); d = ImageDraw.Draw(back, 'RGBA')
    for i in range(-10, 20): d.line([(720 + i * 70, 1600), (720 + i * 260, HS)], fill=(130, 88, 58), width=4)
    d.rectangle([0, 1580, WS, 1610], fill=(240, 230, 214))
    d.ellipse([200, 1900, 1240, 2300], fill=(200, 90, 70)); d.ellipse([280, 1940, 1160, 2260], fill=(220, 130, 100))
    mid = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(mid, 'RGBA')
    d.rounded_rectangle([560, 1300, 1440, 1520], radius=50, fill=(70, 110, 150)); d.rounded_rectangle([520, 1420, 1440, 1700], radius=50, fill=(80, 124, 166))
    d.rounded_rectangle([700, 1360, 860, 1480], radius=30, fill=(240, 200, 90)); d.rounded_rectangle([1180, 1360, 1340, 1480], radius=30, fill=(230, 230, 236))
    d.rectangle([560, 1690, 600, 1760], fill=(60, 40, 30)); d.rectangle([1380, 1690, 1420, 1760], fill=(60, 40, 30))
    d.line([(640, 600), (640, 1600)], fill=(50, 50, 54), width=10); d.polygon([(560, 600), (720, 600), (690, 480), (590, 480)], fill=(250, 230, 180))
    d.ellipse([600, 1580, 680, 1620], fill=(50, 50, 54))
    return back, mid, Image.new('RGBA', (WS, HS), (0, 0, 0, 0))

def shop():
    """Tienda de zapatillas deportivas: estanterías iluminadas con zapatillas, mostrador y suelo claro."""
    wall = vgrad(WS, HS, [(0, (240, 240, 244)), (1, (220, 222, 228))]); back = to_im(wall); d = ImageDraw.Draw(back, 'RGBA')
    d.rectangle([0, 160, WS, 300], fill=(255, 120, 60)); 
    r = random.Random(8)
    for col in range(3):
        x0 = 60 + col * 460; d.rectangle([x0, 380, x0 + 400, 1500], fill=(200, 200, 208))
        for row in range(5):
            y = 520 + row * 210; d.rectangle([x0, y, x0 + 400, y + 14], fill=(255, 255, 255)); d.rectangle([x0, y + 14, x0 + 400, y + 22], fill=(170, 170, 180))
            for k in range(3):
                sx = x0 + 30 + k * 125; c = r.choice([(240, 70, 60), (60, 140, 240), (250, 250, 250), (40, 40, 44), (250, 200, 40), (90, 200, 120)])
                d.polygon([(sx, y), (sx + 100, y), (sx + 100, y - 40), (sx + 60, y - 50), (sx + 30, y - 90), (sx, y - 90)], fill=c)
                d.rectangle([sx, y - 12, sx + 100, y], fill=(250, 250, 250)); d.line([(sx + 30, y - 80), (sx + 50, y - 50)], fill=(255, 255, 255), width=4)
    fl = vgrad(WS, HS - 1500, [(0, (210, 200, 190)), (1, (180, 170, 160))]); back.paste(to_im(fl), (0, 1500)); d = ImageDraw.Draw(back, 'RGBA')
    floor_persp(d, 1500, HS, None, (196, 186, 176), rows=(1620, 1800, 2060, 2400), lw=3)
    d.rectangle([0, 1490, WS, 1510], fill=(160, 160, 170))
    front = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(front, 'RGBA')
    d.rectangle([1060, 1700, 1440, 2000], fill=(60, 60, 70)); d.rectangle([1040, 1680, 1440, 1720], fill=(255, 120, 60))
    return back, Image.new('RGBA', (WS, HS), (0, 0, 0, 0)), front

def auction():
    """Sala de subastas: cortinas rojas, atril, pantalla de pujas y suelo de moqueta."""
    wall = vgrad(WS, HS, [(0, (90, 30, 40)), (.6, (130, 46, 56)), (1, (130, 46, 56))]); back = to_im(wall); d = ImageDraw.Draw(back, 'RGBA')
    for x in range(0, WS, 60): d.rectangle([x, 0, x + 26, 1500], fill=(110, 36, 46))
    d.rectangle([0, 0, WS, 120], fill=(200, 160, 80)); d.rectangle([0, 120, WS, 140], fill=(150, 110, 50))
    d.rectangle([380, 600, 1060, 1000], fill=(30, 30, 36)); d.rectangle([396, 616, 1044, 984], fill=(14, 16, 24))
    d.rectangle([0, 1300, WS, 1500], fill=(180, 140, 90)); d.rectangle([0, 1290, WS, 1310], fill=(220, 180, 110))
    d.polygon([(560, 1080), (880, 1080), (840, 1320), (600, 1320)], fill=(120, 80, 50)); d.rectangle([540, 1060, 900, 1090], fill=(150, 104, 66))
    d.ellipse([690, 1020, 760, 1060], fill=(200, 160, 80))
    fl = vgrad(WS, HS - 1500, [(0, (150, 50, 50)), (1, (110, 36, 40))]); back.paste(to_im(fl), (0, 1500)); d = ImageDraw.Draw(back, 'RGBA')
    for i in range(10): y = 1500 + (i / 9) ** 1.6 * 1060; d.line([(0, y), (WS, y)], fill=(130, 42, 46), width=3)
    for x in (100, 1340):
        for j in range(4): d.ellipse([x - 120 + j * 10, 200 + j * 300, x + 120 - j * 10, 520 + j * 300], fill=(150, 40, 50, 90))
    return back, Image.new('RGBA', (WS, HS), (0, 0, 0, 0)), Image.new('RGBA', (WS, HS), (0, 0, 0, 0))

def office():
    """Despacho elegante (abogados / sala de juntas): librería, ventana, escritorio de madera."""
    wall = vgrad(WS, HS, [(0, (70, 92, 84)), (1, (96, 120, 108))]); back = to_im(wall); d = ImageDraw.Draw(back, 'RGBA')
    for x in range(0, WS, 180): d.rectangle([x, 900, x + 170, 1520], outline=(80, 104, 94), width=8)
    d.rectangle([0, 880, WS, 900], fill=(140, 110, 70))
    win = vgrad(500, 600, [(0, (120, 180, 230)), (1, (220, 236, 246))]); back.paste(to_im(win), (870, 220)); d = ImageDraw.Draw(back, 'RGBA')
    r = random.Random(6); x = 870
    while x < 1370: w = r.uniform(50, 110); h = r.uniform(150, 420); d.rectangle([x, 820 - h, x + w, 820], fill=(140, 170, 200)); x += w + 8
    d.rectangle([860, 210, 1380, 230], fill=(140, 110, 70)); d.rectangle([860, 810, 1380, 830], fill=(140, 110, 70)); d.rectangle([1110, 220, 1130, 820], fill=(140, 110, 70))
    d.rectangle([60, 180, 620, 870], fill=(100, 66, 40))
    for y in (320, 480, 640, 800): d.rectangle([60, y, 620, y + 16], fill=(80, 52, 32))
    for y in (320, 480, 640, 800):
        x = 80
        while x < 600:
            w = r.uniform(22, 40); h = r.uniform(90, 130); d.rectangle([x, y - h, x + w, y], fill=r.choice([(120, 30, 30), (30, 60, 100), (40, 80, 50), (140, 110, 60), (60, 40, 30)])); x += w + 3
    d.ellipse([700, 300, 820, 420], fill=(200, 170, 90)); d.ellipse([716, 316, 804, 404], fill=(240, 236, 220))
    fl = vgrad(WS, HS - 1520, [(0, (120, 76, 50)), (1, (90, 56, 36))]); back.paste(to_im(fl), (0, 1520)); d = ImageDraw.Draw(back, 'RGBA')
    for i in range(-10, 20): d.line([(720 + i * 70, 1520), (720 + i * 260, HS)], fill=(100, 64, 42), width=4)
    d.rectangle([0, 1500, WS, 1530], fill=(70, 50, 36))
    mid = Image.new('RGBA', (WS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(mid, 'RGBA')
    d.rectangle([880, 1300, 1440, 1360], fill=(110, 70, 44)); d.rectangle([900, 1360, 1440, 1640], fill=(90, 56, 34))
    d.rectangle([1000, 1220, 1140, 1300], fill=(30, 30, 34)); d.rectangle([1060, 1300, 1080, 1310], fill=(30, 30, 34))
    d.rectangle([1200, 1270, 1300, 1300], fill=(240, 236, 226)); d.ellipse([1320, 1250, 1370, 1300], fill=(200, 160, 80))
    return back, mid, Image.new('RGBA', (WS, HS), (0, 0, 0, 0))

def datacenter():
    """Centro de datos: pasillo de racks con luces, suelo técnico claro y focos (luz blanca, no azul marino)."""
    wall = vgrad(WS, HS, [(0, (200, 206, 214)), (1, (170, 176, 186))]); back = to_im(wall); d = ImageDraw.Draw(back, 'RGBA')
    for y in (120, 300): d.rectangle([0, y, WS, y + 24], fill=(255, 255, 250))
    r = random.Random(3)
    for side in (0, 1):
        for j in range(4):
            sc = 1 - j * .18; w = 300 * sc; h = 1300 * sc
            x0 = (40 + j * 150) if side == 0 else (WS - 40 - j * 150 - w); y1 = 1560 - j * 90; y0 = y1 - h
            d.rectangle([x0, y0, x0 + w, y1], fill=(46, 48, 56)); d.rectangle([x0 + 10 * sc, y0 + 10 * sc, x0 + w - 10 * sc, y1 - 10 * sc], fill=(30, 32, 38))
            for k in range(int(h / (34 * sc))):
                yy = y0 + 20 * sc + k * 34 * sc; d.rectangle([x0 + 20 * sc, yy, x0 + w - 20 * sc, yy + 22 * sc], fill=(54, 56, 66))
                for m in range(3):
                    if r.random() < .6: d.ellipse([x0 + w - 60 * sc + m * 12 * sc, yy + 7 * sc, x0 + w - 52 * sc + m * 12 * sc, yy + 15 * sc], fill=r.choice([(80, 255, 120), (80, 200, 255), (255, 200, 60)]))
    fl = vgrad(WS, HS - 1500, [(0, (220, 224, 230)), (1, (180, 186, 196))]); back.paste(to_im(fl), (0, 1500)); d = ImageDraw.Draw(back, 'RGBA')
    floor_persp(d, 1500, HS, None, (190, 196, 206), rows=(1600, 1740, 1960, 2300), lw=4)
    return back, Image.new('RGBA', (WS, HS), (0, 0, 0, 0)), Image.new('RGBA', (WS, HS), (0, 0, 0, 0))

def scene_layers(name, **k):
    return {'city': city_sunset, 'night': lambda: city_sunset(1, True), 'mansion': mansion, 'airport': airport, 'port': port,
            'garage': garage, 'penthouse': penthouse, 'bank': bank, 'sky': skyline_day, 'beach': beach, 'campus': campus, 'living': living, 'shop': shop, 'auction': auction, 'office': office, 'datacenter': datacenter}[name](**k)
