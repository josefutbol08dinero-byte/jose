import sys, importlib.util; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/titanic', '/home/user/jose/serie2/monalisa', '/home/user/jose/serie2/oro']
def _load(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
mts = _load('mts', '/home/user/jose/serie2/montana/story.py')
tds = _load('tdstory', '/home/user/jose/serie2/tardi/story.py')
fbs = mts.fbs
from kit import *
import kit
import front as F
from front import fig
from ship import gdot
I, Sh, ease, pill = fbs.I, fbs.Sh, fbs.ease, fbs.pill
txf, clamp01, seg01, pop, sparkle, cached, paste_bg, up, sub_cv = fbs.txf, fbs.clamp01, fbs.seg01, fbs.pop, fbs.sparkle, fbs.cached, fbs.paste_bg, fbs.up, fbs.sub_cv
vgrad, spot, bighead = fbs.vgrad, fbs.spot, fbs.bighead
stxt = mts.stxt
blob = tds.blob
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
RQ.FADE_IN = 0
SS = R.S; TAU = 2 * math.pi
WHT = (255, 255, 255); RD = (236, 60, 60); GR = (110, 230, 150); GD = (255, 210, 90); CY = (90, 210, 255); OR = (255, 150, 50); TEAL = (90, 220, 200); PAT = (90, 190, 150)
OUT = (20, 16, 12)
KEYS = {'millón', 'monedas', 'océano', 'fortuna', 'perdida', 'curioso', 'euro', 'siete', 'gramos', 'medio', 'toneladas', 'media', 'metal', 'cinco', 'coches',
        'caja', 'metro', 'euros', 'nevera', 'recta', 'girando', 'zigzagueando', 'hoja', 'separando', 'corrientes', 'enorme', 'fondo', 'largo', 'tres', 'mil',
        'setecientos', 'metros', 'hora', 'presión', 'cuatrocientas', 'oscuridad', 'igual', 'enemigo', 'salada', 'cobre', 'verde', 'estatua', 'libertad',
        'céntimo', 'acero', 'peor', 'rompiera', 'oxidarse', 'siglos', 'naufragios', 'dos', 'rescataron', 'plata', 'español', 'ochocientos', 'cuatro',
        'doscientos', 'años', 'mar', 'oro', 'brillando', 'nuevas', 'desaparecería', 'tesoro', 'encuentre'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.14, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.05, .5, .5, .5, .5); DRIFT = (1.06, 1.12, .5, .4, .5, .6)

F.KINDS.update({'yo2': dict(shirt=(230, 120, 60), pants=(40, 44, 60), hair=(60, 40, 28), skin=(232, 192, 158), eyes=(70, 50, 30))})

def mixc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def dk(c, k=.65): return tuple(int(v * k) for v in c[:3])
def lt(c, k=.35): return tuple(int(v + (255 - v) * k) for v in c[:3])

# ======================= la moneda (giro 3D) =======================
GOLD_R = (214, 178, 84); SIL = (206, 208, 214); CU = (196, 112, 70); GOLD = (250, 200, 60); SILV = (220, 224, 232)
def coin(cv, x, y, r, ang=0.0, kind='euro', green=0.0, rust=0.0, face=None, glow=0, tilt=1.0):
    """moneda vista de frente que gira sobre su eje vertical (ang en radianes)."""
    c = math.cos(ang); w = r * abs(c); th = max(2.0, r * .16)
    if kind == 'euro': ring, core = GOLD_R, SIL
    elif kind == 'cent': ring, core = CU, CU
    elif kind == 'gold': ring, core = GOLD, GOLD
    elif kind == 'silver': ring, core = SILV, SILV
    else: ring, core = kind, kind
    if green: ring, core = mixc(ring, PAT, green), mixc(core, mixc(core, PAT, .7), green)
    if rust: ring, core = mixc(ring, (150, 70, 30), rust), mixc(core, (140, 64, 28), rust)
    if glow: gdot(cv, x, y, r * 2, lt(ring, .3), int(glow))
    h = r * tilt
    edge = dk(ring, .62)
    sx = math.copysign(1, math.sin(ang)) if abs(math.sin(ang)) > .01 else 1
    cv.rr(x - w - th * abs(math.sin(ang)) * (sx < 0), y - h, x + w + th * abs(math.sin(ang)) * (sx > 0), y + h, min(w, h) + .1 if w > 1 else 0, edge)
    if w < 2.5:
        cv.rr(x - th * .5, y - h, x + th * .5, y + h, th * .4, edge, OUT, 1); return
    ox = th * abs(math.sin(ang)) * -sx * .0
    cv.ell(x - w, y - h, x + w, y + h, ring, OUT, max(1, r * .05))
    cv.ell(x - w * .66, y - h * .66, x + w * .66, y + h * .66, core, dk(core, .7), max(1, r * .03))
    if r > 18 and w > r * .35:
        if face is None:
            lab = {'euro': '1', 'cent': '1', 'gold': '$', 'silver': '8'}.get(kind if isinstance(kind, str) else '', '')
            if lab and abs(c) > .55: txf(cv, x, y + r * .02, lab, int(r * .78 * min(1, abs(c) * 1.3)) + 2, dk(core, .55))
        elif face:
            for s_ in (-1, 1): ex = x + s_ * w * .25; cv.ell(ex - r * .08, y - r * .2, ex + r * .08, y + r * .02, OUT); cv.ell(ex - r * .03, y - r * .16, ex + r * .01, y - r * .1, WHT)
            if face == 'cool':
                cv.rr(x - w * .45, y - r * .24, x + w * .45, y - r * .02, r * .06, (20, 20, 26)); cv.ln([(x - w * .45, y - r * .14), (x - w * .62, y - r * .2)], (20, 20, 26), max(2, r * .04))
            cv.ln([(x - w * .22, y + r * .18), (x, y + r * .28), (x + w * .22, y + r * .18)], OUT, max(2, r * .05))
    # brillo
    cv.poly([(x - w * .55, y - h * .55), (x - w * .2, y - h * .78), (x - w * .62, y + h * .1)], (255, 255, 255, int(110 * abs(c))))
    for q in range(int(rust * 9)):
        r_ = random.Random(q + int(x)); px = x + r_.uniform(-.6, .6) * w; py = y + r_.uniform(-.6, .6) * h; rr = r * r_.uniform(.08, .2)
        cv.ell(px - rr, py - rr, px + rr, py + rr, (120, 52, 20, 220))
def coin_rain(cv, a, n, x0, x1, y0, y1, t_span, r=(10, 22), seed=1, kind='euro', g=900, start=-1.5):
    rr = random.Random(seed)
    for i in range(n):
        t0 = start + rr.uniform(0, t_span); x = rr.uniform(x0, x1); rad = rr.uniform(*r); sp = rr.uniform(6, 14) * rr.choice((-1, 1)); vx = rr.uniform(-40, 40)
        t = a - t0
        if t < 0: continue
        y = y0 + .5 * g * t * t + 140 * t
        if y > y1 + 60: continue
        coin(cv, x + vx * t, y, rad, sp * t + i, kind)
def sink_pos(i, a, rr, x0, x1, y0, v=(50, 90), amp=(30, 90), drift=0.0):
    x = rr.uniform(x0, x1); vv = rr.uniform(*v); A = rr.uniform(*amp); w = rr.uniform(1.6, 3.0); ph = rr.uniform(0, TAU)
    y = y0 + vv * a; xx = x + A * math.sin(w * a + ph) + drift * a * rr.uniform(.6, 1.4)
    ang = .5 * math.pi * math.cos(w * a + ph) + .8; tilt = .35 + .55 * abs(math.cos(w * a + ph))
    return xx, y, ang, tilt

# ======================= fondos =======================
def bg_sea(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((12, 16, 40), (60, 50, 80), 1.0); a_ += spot(360, 640, 500)[..., None] * np.array((80, 50, 40))
        YY = np.mgrid[0:1280, 0:720][0]; sea = YY > 700
        a_[sea] = (np.array((10, 50, 80)) * 1.0 + (YY[sea, None] - 700) / 580 * np.array((-6, -30, -50)))
        im = up(a_); c = sub_cv(im)
        r = random.Random(2)
        for i in range(80): x, y = r.uniform(0, 720), r.uniform(0, 600); b = r.uniform(80, 220); c.ell(x - 1.4, y - 1.4, x + 1.4, y + 1.4, (255, 255, 255, int(b)))
        return im
    paste_bg(cv, cached('zsea', mk))
    for j in range(14):
        y = 704 + j * j * 3.2; ph = lt_ * (1 + j * .15)
        pts = [(x, y + math.sin(x * .03 + ph * 2 + j) * (2 + j * .5)) for x in range(-10, 740, 20)]
        cv.ln(pts, (120, 170, 210, max(20, 120 - j * 7)), 2)
    gdot(cv, 360, 640, 260, (255, 170, 120), 50)
def bg_under(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((20, 90, 120), (2, 14, 30), .8); im = up(a_); return im
    paste_bg(cv, cached('zunder', mk))
    for i in range(7):
        x = 60 + i * 110 + math.sin(lt_ * .5 + i) * 30; w = 40 + 20 * math.sin(i * 2.3)
        cv.poly([(x - w, -10), (x + w, -10), (x + w * 3 + 120, 1290), (x - w + 120, 1290)], (160, 230, 255, int(18 + 10 * math.sin(lt_ + i * 1.7))))
    r = random.Random(3)
    for i in range(60):
        x = (r.uniform(0, 720) + math.sin(lt_ * .5 + i) * 10) % 720; y = (r.uniform(0, 1280) - lt_ * r.uniform(5, 20)) % 1300; s = r.uniform(1, 3)
        cv.ell(x - s, y - s, x + s, y + s, (200, 240, 255, int(r.uniform(40, 130))))
def bg_abyss(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((2, 16, 34), (0, 3, 8), 1.0); im = up(a_); c = sub_cv(im)
        c.poly([(-10, 1080), (150, 1050), (330, 1090), (520, 1040), (730, 1080), (730, 1290), (-10, 1290)], (26, 30, 40))
        r = random.Random(4)
        for i in range(60): x = r.uniform(0, 720); y = r.uniform(1080, 1280); c.ell(x - r.uniform(4, 14), y - 3, x + r.uniform(4, 14), y + 3, (36, 40, 52))
        return im
    paste_bg(cv, cached('zabyss2', mk))
    r = random.Random(5)
    for i in range(50):
        x = (r.uniform(0, 720) + lt_ * r.uniform(-3, 3)) % 720; y = (r.uniform(0, 1100) + lt_ * r.uniform(10, 25)) % 1100; s = r.uniform(1, 2.6)
        cv.ell(x - s, y - s, x + s, y + s, (190, 210, 230, int(r.uniform(40, 110))))
def bg_studio(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((14, 18, 30), (30, 26, 40), 1.0); a_ += spot(360, 760, 600)[..., None] * np.array((50, 44, 40)); im = up(a_); c = sub_cv(im)
        c.ell(60, 1000, 660, 1120, (40, 38, 50)); return im
    paste_bg(cv, cached('zstudio', mk))
kit.BG.update({'zsea': bg_sea, 'zunder': bg_under, 'zabyss2': bg_abyss, 'zstudio': bg_studio})

# ======================= dibujos auxiliares =======================
def small_car(cv, x, y, w, col):
    h = w * .45
    cv.rr(x - w / 2, y - h * .5, x + w / 2, y + h * .4, h * .3, col, OUT, 3); cv.rr(x - w * .3, y - h, x + w * .25, y - h * .4, h * .25, dk(col, .8), OUT, 3)
    cv.rr(x - w * .25, y - h * .9, x + w * .2, y - h * .5, 4, (170, 210, 240))
    for sx in (-1, 1): cv.ell(x + sx * w * .3 - h * .28, y + h * .2, x + sx * w * .3 + h * .28, y + h * .76, (30, 30, 34), OUT, 2)
def wreck(cv, x, y, s, a, sink=0.0, tilt=0.0):
    """galeón visto de frente/lado simplificado."""
    ang = tilt
    def R(px, py): return (x + (px * math.cos(ang) - py * math.sin(ang)) * s, y + (px * math.sin(ang) + py * math.cos(ang)) * s)
    hull = [R(-230, 0), R(230, 0), R(190, 90), R(-190, 90)]
    cv.poly(hull, (90, 56, 34)); cv.ln(hull + [hull[0]], OUT, 3)
    for j in range(3): cv.ln([R(-210 + j * 6, 25 + j * 22), R(210 - j * 6, 25 + j * 22)], (60, 36, 20), 3)
    for i in range(5): px = -150 + i * 75; cv.rr(*R(px - 10, 30), *R(px + 10, 46), 2, (20, 14, 10)) if abs(ang) < .01 else None
    for mx, mh in ((-110, 300), (0, 380), (110, 280)):
        cv.ln([R(mx, 0), R(mx, -mh)], (70, 46, 28), 8 * s + 2)
        for q, sw in ((.3, 100), (.6, 80)):
            p = R(mx, -mh * q); cv.poly([R(mx - sw, -mh * q - 50), R(mx + sw, -mh * q - 50), R(mx + sw * .9, -mh * q + 30), R(mx - sw * .9, -mh * q + 30)], (220, 210, 190, 200 if sink < .5 else 120))
    cv.poly([R(230, -10), R(300, -40), R(230, 20)], (90, 56, 34))
def rov(cv, x, y, s, a):
    cv.rr(x - 120 * s, y - 70 * s, x + 120 * s, y + 70 * s, 14 * s, (230, 190, 40), OUT, 3); cv.rr(x - 100 * s, y + 70 * s, x + 100 * s, y + 90 * s, 4, (60, 60, 70), OUT, 2)
    for sx in (-1, 1):
        cv.ell(x + sx * 70 * s - 22 * s, y - 30 * s, x + sx * 70 * s + 22 * s, y + 14 * s, (255, 250, 220), OUT, 2); gdot(cv, x + sx * 70 * s, y - 8 * s, 70 * s, (255, 250, 200), 140)
        cv.poly([(x + sx * 70 * s, y - 8 * s), (x + sx * 70 * s + sx * 40 * s - 160 * s, y + 520 * s), (x + sx * 70 * s + sx * 40 * s + 160 * s, y + 520 * s)], (255, 250, 210, 30))
    cv.ell(x - 26 * s, y - 34 * s, x + 26 * s, y + 18 * s, (20, 30, 40), OUT, 2); cv.ell(x - 10 * s, y - 20 * s, x + 4 * s, y - 6 * s, (120, 200, 255))
    cv.ln([(x, y - 70 * s), (x + math.sin(a) * 30, y - 400 * s)], (220, 220, 220, 180), 3)
def statue(cv, x, y, s, a):
    G = (98, 178, 150); G2 = (70, 140, 116)
    cv.rr(x - 120 * s, y + 160 * s, x + 120 * s, y + 380 * s, 10, (110, 120, 130), OUT, 3)
    cv.poly([(x - 90 * s, y - 40 * s), (x + 90 * s, y - 40 * s), (x + 130 * s, y + 170 * s), (x - 130 * s, y + 170 * s)], G); cv.ln([(x - 90 * s, y - 40 * s), (x + 90 * s, y - 40 * s), (x + 130 * s, y + 170 * s), (x - 130 * s, y + 170 * s), (x - 90 * s, y - 40 * s)], OUT, 3)
    for q in range(4): cv.ln([(x - 60 * s + q * 40 * s, y - 20 * s), (x - 80 * s + q * 50 * s, y + 160 * s)], G2, 4)
    cv.ln([(x + 70 * s, y - 30 * s), (x + 120 * s, y - 200 * s)], G, 26 * s); cv.ln([(x + 70 * s, y - 30 * s), (x + 120 * s, y - 200 * s)], OUT, 2)
    cv.rr(x + 104 * s, y - 250 * s, x + 136 * s, y - 196 * s, 4, G, OUT, 2); gdot(cv, x + 120 * s, y - 280 * s, 50 * s, (255, 200, 90), 200)
    cv.poly([(x + 104 * s, y - 250 * s), (x + 120 * s, y - 300 * s - math.sin(a * 8) * 6 * s), (x + 136 * s, y - 250 * s)], (255, 190, 60))
    cv.rr(x - 120 * s, y + 20 * s, x - 40 * s, y + 90 * s, 4, G2, OUT, 2)
    hx, hy = x, y - 100 * s
    for i in range(7): ang = -math.pi / 2 + (i - 3) * .32; cv.poly([(hx + math.cos(ang) * 50 * s, hy - 10 * s + math.sin(ang) * 50 * s), (hx + math.cos(ang - .1) * 40 * s, hy - 10 * s + math.sin(ang - .1) * 40 * s), (hx + math.cos(ang) * 100 * s, hy - 10 * s + math.sin(ang) * 100 * s)], G)
    cv.ell(hx - 52 * s, hy - 62 * s, hx + 52 * s, hy + 62 * s, G, OUT, 3)
    for sx in (-1, 1): cv.ell(hx + sx * 20 * s - 8 * s, hy - 10 * s, hx + sx * 20 * s + 8 * s, hy + 4 * s, G2)
    cv.ln([(hx - 14 * s, hy + 30 * s), (hx + 14 * s, hy + 30 * s)], G2, 3)
def leaf(cv, x, y, s, ang, col=(210, 120, 50)):
    pts = [(x + math.cos(ang + t) * s * (1 if abs(t) < .01 else 1) * math.cos(t), y + math.sin(ang + t) * s * .45) for t in np.linspace(0, TAU, 20)]
    cv.poly([(x + math.cos(ang) * s * math.cos(t) - math.sin(ang) * s * .42 * math.sin(t), y + math.sin(ang) * s * math.cos(t) + math.cos(ang) * s * .42 * math.sin(t)) for t in np.linspace(0, TAU, 22)], col)
    cv.ln([(x - math.cos(ang) * s * 1.2, y - math.sin(ang) * s * 1.2), (x + math.cos(ang) * s, y + math.sin(ang) * s)], dk(col, .6), 3)
def chest(cv, x, y, s, a, open_=1.0):
    gdot(cv, x, y - 40 * s, 260 * s, (255, 210, 120), int(120 * open_))
    cv.rr(x - 150 * s, y - 60 * s, x + 150 * s, y + 90 * s, 10, (110, 66, 30), OUT, 3)
    for sx in (-1, 0, 1): cv.rr(x + sx * 110 * s - 12 * s, y - 60 * s, x + sx * 110 * s + 12 * s, y + 90 * s, 2, (200, 160, 60), OUT, 2)
    r = random.Random(3)
    for i in range(30): coin(cv, x + r.uniform(-130, 130) * s, y - 60 * s - r.uniform(0, 40) * s, 16 * s, r.uniform(0, 1.3), 'gold', tilt=.45)
    lid_y = y - 60 * s - 110 * s * open_
    cv.poly([(x - 150 * s, y - 60 * s - 20 * s * open_), (x + 150 * s, y - 60 * s - 20 * s * open_), (x + 150 * s, lid_y), (x - 150 * s, lid_y)], (130, 80, 36)); cv.ln([(x - 150 * s, y - 60 * s - 20 * s * open_), (x + 150 * s, y - 60 * s - 20 * s * open_), (x + 150 * s, lid_y), (x - 150 * s, lid_y), (x - 150 * s, y - 60 * s - 20 * s * open_)], OUT, 3)
def fish(cv, x, y, s, a, col=(255, 150, 80), d=1):
    sw = math.sin(a * 8) * 6 * s
    cv.poly([(x - d * 40 * s, y), (x - d * 70 * s, y - 22 * s + sw), (x - d * 70 * s, y + 22 * s + sw)], dk(col, .8))
    cv.ell(x - 46 * s, y - 24 * s, x + 46 * s, y + 24 * s, col, OUT, 2)
    ex = x + d * 22 * s; cv.ell(ex - 8 * s, y - 12 * s, ex + 8 * s, y + 4 * s, WHT, OUT, 1); cv.ell(ex - 3 * s, y - 8 * s, ex + 4 * s, y, OUT)

# ======================= escenas =======================
@elem
def e_zpour(cv, x, y, s, a, **k):
    # chorro de monedas que cae al mar (visible desde el fotograma 0)
    coin_rain(cv, a, 260, 230, 490, 480, 655, 7.0, (12, 26), 1, start=-1.4, g=700)
    for i in range(6):   # salpicaduras
        ph = (a * 1.6 + i / 6) % 1; px = 300 + i * 25; rr_ = 20 + ph * 90
        cv.ell(px - rr_, 712 - rr_ * .35, px + rr_, 712 + rr_ * .1, None, (210, 240, 255, int(200 * (1 - ph))), 3)
    r = random.Random(5)
    for i in range(30):
        ph = (a * 1.3 + r.random()) % 1; ang = r.uniform(-2.6, -.5); v = r.uniform(120, 260)
        px = 360 + math.cos(ang) * v * ph; py = 712 + math.sin(ang) * v * ph + 300 * ph * ph
        cv.ell(px - 4, py - 4, px + 4, py + 4, (220, 245, 255, int(220 * (1 - ph))))
    stxt(cv, 360, 400, '1.000.000', 66, GD); stxt(cv, 360, 466, 'DE MONEDAS AL MAR', 38, WHT)
@elem
def e_zdescend(cv, x, y, s, a, **k):
    rr = random.Random(7)
    for i in range(70):
        off = rr.uniform(0, 1500); xx, yy, ang, tl = sink_pos(i, a, rr, -40, 760, 0, (60, 110), (20, 70))
        yy = (yy + off) % 1500 - 100; rad = rr.uniform(9, 24) * (1 if yy < 1300 else 0)
        if rad: coin(cv, xx, yy, rad, ang, 'euro', tilt=tl)
@elem
def e_zone(cv, x, y, s, a, **k):
    gdot(cv, 360, 780, 300, (255, 220, 140), 70)
    coin(cv, 360, 780 + math.sin(a * 2) * 10, 190, a * 2.2, 'euro', glow=90)
    if a > 2.2:
        k_ = min(pop(a, 2.2), 1.08); cv.rr(360 - 120 * k_, 1060 - 46 * k_, 360 + 120 * k_, 1060 + 46 * k_, 12, (20, 24, 34, 230), GD, 3); txf(cv, 360, 1060, '7,5 g', int(48 * k_) + 2, GD)
@elem
def e_zpile(cv, x, y, s, a, **k):
    rr = random.Random(9); n = int(260 * seg01(a, 0, 2.6))
    for i in range(n):
        lvl = rr.random() ** .6; px = 360 + rr.uniform(-1, 1) * 260 * (1 - lvl * .85); py = 1000 - lvl * 300
        coin(cv, px, py, rr.uniform(12, 18), rr.uniform(0, 1.2), 'euro', tilt=.4)
    if a > 3.3:
        for j in range(5):
            k_ = min(pop(a, 3.3 + j * .12), 1.05)
            if k_ > 0: small_car(cv, 120 + j * 120, 1180, 96 * k_, ((200, 60, 50), (60, 110, 200), (230, 190, 50), (60, 160, 90), (200, 200, 205))[j])
@elem
def e_zcube(cv, x, y, s, a, k0=0.0, **kk):
    # cubo isométrico relleno de monedas + persona de referencia (de frente)
    k_ = max(k0, seg01(a, .1, 1.6)); cx, cy, E = 300, 900, 250
    top = [(cx, cy - E * .5 - E * k_), (cx + E * .85, cy - E * .1 - E * k_), (cx, cy + E * .3 - E * k_), (cx - E * .85, cy - E * .1 - E * k_)]
    left = [(cx - E * .85, cy - E * .1 - E * k_), (cx, cy + E * .3 - E * k_), (cx, cy + E * .3), (cx - E * .85, cy - E * .1)]
    right = [(cx, cy + E * .3 - E * k_), (cx + E * .85, cy - E * .1 - E * k_), (cx + E * .85, cy - E * .1), (cx, cy + E * .3)]
    cv.poly(left, (150, 124, 60)); cv.poly(right, (120, 98, 46))
    rr = random.Random(2)
    for i in range(int(90 * k_)):
        u, v = rr.random(), rr.random(); px = cx - E * .85 * (1 - u) + 0 * v; py = cy - E * .1 + E * .4 * u - E * k_ * v
        coin(cv, px, py, 9, 1.2, 'euro', tilt=.95)
        u, v = rr.random(), rr.random(); px = cx + E * .85 * u; py = cy + E * .3 - E * .4 * u - E * k_ * v
        coin(cv, px, py, 9, 1.0, 'euro', tilt=.95)
    cv.poly(top, (200, 170, 80))
    for i in range(40):
        u, v = rr.random(), rr.random(); px = top[0][0] + (top[1][0] - top[0][0]) * u + (top[3][0] - top[0][0]) * v; py = top[0][1] + (top[1][1] - top[0][1]) * u + (top[3][1] - top[0][1]) * v
        coin(cv, px, py, 10, 0, 'euro', tilt=.45)
    for poly_ in (left, right, top): cv.ln(poly_ + [poly_[0]], OUT, 3)
    if k_ > .95:
        cv.ln([(cx - E * .85 - 30, cy - E * .1), (cx - E * .85 - 30, cy - E * 1.1)], GD, 4); txf(cv, cx - E * .85 - 30, cy - E * .6 - 0, '', 2, GD)
        pill(cv, cx - E * .85 + 10, cy - E * 1.25, '≈ 1,2 m', GD, 24)
    fig(cv, 600, 1190, 560, 'yo2', a, arms=((20, 0), (40, 40)), mouth='o' if a > 1.6 else 'smile', look=(-1, 0))
@elem
def e_zfall(cv, x, y, s, a, **k):
    # recta tachada vs. zigzag real + hoja
    cv.ln([(200, 430), (200, 1160)], (255, 255, 255, 90), 4)
    if a > 1.6: k_ = seg01(a, 1.6, 2.0); cv.ln([(150, 760), (150 + 100 * k_, 760 + 100 * k_)], RD, 8); cv.ln([(250, 760), (250 - 100 * k_, 760 + 100 * k_)], RD, 8)
    t = (a * .22) % 1; pts = []
    for q in np.linspace(0, 1, 60): pts.append((470 + 120 * math.sin(q * 5 * math.pi), 420 + q * 760))
    n = max(2, int(len(pts) * min(1, a * .3))); cv.ln(pts[:n], (255, 210, 90, 120), 3)
    q = min(1, a * .3); px, py = 470 + 120 * math.sin(q * 5 * math.pi), 420 + q * 760
    coin(cv, px, py, 34, math.pi / 2 * math.cos(q * 5 * math.pi) + .6, 'euro', tilt=.4 + .5 * abs(math.cos(q * 5 * math.pi)))
    if a > 4.4:
        q2 = (a - 4.4) * .5; lx = 200 + 90 * math.sin(q2 * 5 * math.pi); ly = 440 + q2 * 700; leaf(cv, lx, ly, 40, math.cos(q2 * 5 * math.pi) * .8)
@elem
def e_zspread(cv, x, y, s, a, **k):
    rr = random.Random(11)
    for i in range(50):
        xx, yy, ang, tl = sink_pos(i, a + 2, rr, 300, 420, 300, (60, 100), (30, 80), drift=60 * (1 if i % 2 else -.4))
        if yy < 1280: coin(cv, xx, yy, rr.uniform(10, 20), ang, 'euro', tilt=tl)
    if a > 2.5:
        for j in range(4):
            yy = 500 + j * 180; ph = (a * .6 + j * .3) % 1
            cv.ln([(40 + ph * 200, yy), (220 + ph * 200, yy)], (160, 230, 255, int(200 * (1 - ph))), 6)
            cv.poly([(230 + ph * 200, yy), (210 + ph * 200, yy - 12), (210 + ph * 200, yy + 12)], (160, 230, 255, int(200 * (1 - ph))))
@elem
def e_zfloor(cv, x, y, s, a, **k):
    rr = random.Random(12)
    for i in range(int(160 * seg01(a, 0, 1.5))):
        px = rr.uniform(-20, 740); py = rr.uniform(1050, 1240); coin(cv, px, py, rr.uniform(5, 11) * (.6 + (py - 1050) / 400), rr.uniform(0, 1.3), 'euro', tilt=.35)
@elem
def e_zdepth(cv, x, y, s, a, **k):
    # corte del océano: superficie arriba, fondo abajo; la moneda baja y el contador avanza
    cv.rr(-10, 420, 730, 1200, 0, (0, 0, 0, 0))
    for j, (d, lab, col) in enumerate(((0, '0 m', WHT), (200, '200 m · SE ACABA LA LUZ', CY), (1000, '1.000 m · OSCURIDAD TOTAL', TEAL), (3700, '3.700 m · FONDO MEDIO', GD))):
        yy = 440 + d / 3700 * 700
        cv.ln([(60, yy), (660, yy)], col + (110,), 2); txf(cv, 70, yy - 18, lab, 20, col, anchor='lm')
    k_ = seg01(a, .3, 6.6); cy = 440 + k_ * 700
    coin(cv, 520 + 40 * math.sin(a * 2.4), cy, 22, math.cos(a * 2.4) * 1.4, 'euro', tilt=.6, glow=60)
    depth = int(3700 * k_ / 10) * 10
    cv.rr(470, 1160, 690, 1236, 12, (10, 16, 30, 220), GD, 2); txf(cv, 580, 1198, f'{depth:,} m'.replace(',', '.'), 32, GD)
    mins = int(75 * k_); cv.rr(40, 1160, 260, 1236, 12, (10, 16, 30, 220), CY, 2); txf(cv, 150, 1198, f'{mins // 60}h {mins % 60:02d}min', 30, CY)
@elem
def e_zpress(cv, x, y, s, a, **k):
    cx, cy = 360, 820
    for i in range(12):
        ang = i / 12 * TAU; ph = (a * 1.2 + i * .1) % 1; d0 = 330 - ph * 120
        p0 = (cx + math.cos(ang) * d0, cy + math.sin(ang) * d0); p1 = (cx + math.cos(ang) * (d0 - 70), cy + math.sin(ang) * (d0 - 70))
        cv.ln([p0, p1], (120, 200, 255, 200), 8); cv.poly([(p1[0] + math.cos(ang) * -10, p1[1] + math.sin(ang) * -10), (p1[0] + math.cos(ang + 2.6) * -22, p1[1] + math.sin(ang + 2.6) * -22), (p1[0] + math.cos(ang - 2.6) * -22, p1[1] + math.sin(ang - 2.6) * -22)], (120, 200, 255, 200))
    coin(cv, cx, cy, 120, .25 + .1 * math.sin(a), 'euro', face='cool' if a > 5.0 else True, glow=40)
    if a > 1.3:
        k_ = min(pop(a, 1.3), 1.08); stxt(cv, 360, 1120, '×400 PRESIÓN', int(48 * k_) + 2, CY)
@elem
def e_zsalt(cv, x, y, s, a, **k):
    g = seg01(a, 2.0, 6.0)
    coin(cv, 360, 820, 200, .35, 'euro', green=g * .85, glow=40)
    r = random.Random(4)
    for i in range(18):
        ang = r.uniform(0, TAU); ph = (a * .5 + r.random()) % 1; d = 420 - ph * 200
        px, py = 360 + math.cos(ang) * d, 820 + math.sin(ang) * d * 1.1
        lab = r.choice(('Cl⁻', 'Na⁺', 'O₂', 'H₂O')); col = {'Cl⁻': GR, 'Na⁺': OR, 'O₂': CY, 'H₂O': (160, 200, 255)}[lab]
        cv.ell(px - 30, py - 22, px + 30, py + 22, col + (60,), col + (200,), 2); txf(cv, px, py, lab, 20, col)
@elem
def e_zliberty(cv, x, y, s, a, **k):
    statue(cv, 470, 760, 1.15, a)
    coin(cv, 160, 900, 110, .3, 'euro', green=.85)
    txf(cv, 160, 1050, 'MONEDA', 22, PAT)
@elem
def e_zcent(cv, x, y, s, a, **k):
    # corte transversal: piel de cobre + núcleo de acero, la capa se rompe y aparece el óxido
    cx, cy = 360, 800; W, H = 520, 110
    crack = seg01(a, 4.4, 5.0); rust = seg01(a, 5.6, 7.0)
    cv.rr(cx - W / 2, cy - H / 2, cx + W / 2, cy + H / 2, 40, CU, OUT, 3)
    cv.rr(cx - W / 2 + 14, cy - H / 2 + 14, cx + W / 2 - 14, cy + H / 2 - 14, 30, mixc((150, 154, 164), (150, 70, 30), rust * .8))
    if crack > 0:
        pts = [(cx - 40, cy - H / 2 - 2), (cx - 20, cy - H / 2 + 10), (cx - 34, cy - H / 2 + 18)]
        cv.poly([(cx - 70 * crack, cy - H / 2 - 4), (cx + 70 * crack, cy - H / 2 - 4), (cx + 40 * crack, cy - H / 2 + 16), (cx - 40 * crack, cy - H / 2 + 16)], (14, 50, 70))
        r = random.Random(2)
        for i in range(int(rust * 30)):
            px = cx + r.uniform(-1, 1) * (60 + rust * 200); py = cy + r.uniform(-30, 30); rr_ = r.uniform(8, 20)
            cv.ell(px - rr_, py - rr_, px + rr_, py + rr_, (160, 70, 26, 220))
    if a > 1.9: pill(cv, cx, cy + 130, 'NÚCLEO DE ACERO', (190, 196, 210), 22)
    if a > 0.4: pill(cv, cx, cy - 130, 'CAPA FINA DE COBRE', OR, 22)
    coin(cv, 590, 1080, 60, a * 1.2, 'cent', rust=rust)
@elem
def e_zcent2(cv, x, y, s, a, **k):
    pass
@elem
def e_zcenturies(cv, x, y, s, a, **k):
    k_ = seg01(a, .3, 3.4)
    coin(cv, 360, 780, 170, .2, 'euro', green=.2 + .5 * k_)
    yr = int(100 + 900 * k_)
    cv.rr(160, 1030, 560, 1110, 14, (10, 16, 30, 220), GD, 2); txf(cv, 360, 1070, f'AÑO {yr}', 34, GD)
    cv.rr(160, 1130, 560, 1150, 8, (40, 50, 70)); cv.rr(160, 1130, 160 + 400 * k_, 1150, 8, GD)
@elem
def e_zwreck(cv, x, y, s, a, **k):
    wreck(cv, 360, 1010, .9, a, sink=1, tilt=-.12)
    gdot(cv, 360, 1000, 260, (120, 200, 230), 50)
    for i in range(3): fish(cv, (100 + a * 50 + i * 230) % 820 - 50, 600 + i * 90, .7, a + i, ((255, 160, 80), (120, 200, 255), (255, 220, 90))[i])
@elem
def e_zrov(cv, x, y, s, a, **k):
    wreck(cv, 360, 1150, .6, a, sink=1, tilt=-.12)
    rov(cv, 360, 640 - 20 * math.sin(a), .9, a)
    rr = random.Random(3)
    for i in range(int(40 * seg01(a, 1.0, 2.5))):
        coin(cv, 360 + rr.uniform(-150, 150), 820 - i * 2 + rr.uniform(-60, 60) - a * 20, 12, rr.uniform(0, 3) + a * 3, 'silver', glow=30)
@elem
def e_zsink1804(cv, x, y, s, a, **k):
    k_ = seg01(a, 0, 4.0)
    wreck(cv, 360, 780 + 320 * k_, .8, a, sink=k_, tilt=-.05 - .25 * k_)
    for i in range(14):
        ph = (a * .8 + i / 14) % 1; px = 220 + i * 22 + math.sin(a * 3 + i) * 10; py = 760 + 320 * k_ - ph * 400
        cv.ell(px - 6, py - 6, px + 6, py + 6, None, (200, 240, 255, int(180 * (1 - ph))), 2)
@elem
def e_zgold(cv, x, y, s, a, **k):
    # plata ennegrecida y concrecionada vs. oro brillante
    cv.ln([(360, 460), (360, 1160)], (255, 255, 255, 60), 2)
    r = random.Random(2)
    for i in range(7):
        px = 180 + r.uniform(-70, 70); py = 760 + r.uniform(-60, 60); cv.ell(px - 70, py - 60, px + 70, py + 60, (60, 64, 60), OUT, 2)
    coin(cv, 180, 780, 80, .3, (70, 72, 70))
    txf(cv, 180, 960, 'PLATA', 28, (190, 196, 200)); txf(cv, 180, 1000, 'ennegrecida', 22, (150, 156, 160))
    rise = seg01(a, 2.0, 4.2)
    coin(cv, 540, 900 - 140 * rise, 100, a * 1.6, 'gold', glow=120 + 80 * rise)
    for i in range(6):
        ang = i / 6 * TAU + a; sparkle(cv, 540 + math.cos(ang) * 150, 900 - 140 * rise + math.sin(ang) * 150, 10 + 6 * math.sin(a * 5 + i), 220)
    txf(cv, 540, 1080, 'ORO', 28, GD); txf(cv, 540, 1120, 'como nuevo', 22, GD)
@elem
def e_zchest(cv, x, y, s, a, **k):
    chest(cv, 360, 1010, 1.0, a, seg01(a, .2, 1.4))
    rr = random.Random(5)
    for i in range(int(50 * seg01(a, .2, 2.0))):
        px = rr.uniform(20, 700); py = rr.uniform(1100, 1240); coin(cv, px, py, rr.uniform(6, 12), rr.uniform(0, 1), 'euro', tilt=.35, green=rr.uniform(0, .5))
    for i in range(3): fish(cv, (a * 40 + i * 260) % 860 - 70, 560 + i * 110, .6, a + i, ((255, 160, 80), (120, 200, 255), (255, 220, 90))[i])

SEG = [
[Sh('zsea', [I('zpour', 360, 640, 1.0, pop=0)], ('vig',), PUSH, punch=.05),
 Sh('zunder', [I('zdescend', 360, 640, 1.0, pop=0), I('chip', 360, 1200, text='¿QUÉ LES PASA AHÍ ABAJO?', col=GD, t='abajo')], ('vig',), DRIFT, tr='whip', at='pero')],
[Sh('zstudio', [I('zone', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='MONEDA DE 1 €', col=GD, t='euro')], ('vig',), PUSH),
 Sh('zstudio', [I('zpile', 360, 640, 1.0, pop=0), I('counter', 360, 470, .62, to=7500, dur=.8, post=' kg', sub='UN MILLÓN DE MONEDAS', col=GD, t='toneladas'), I('chip', 360, 1250, text='= 5 COCHES', col=WHT, t='cinco')], ('vig',), PULL, tr='whip', at='millón')],
[Sh('zstudio', [I('zcube', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='CABE EN UNA CAJA', col=GD, t='caja')], ('vig',), PUSH),
 Sh('zstudio', [I('zcube', 360, 640, 1.0, pop=0, k0=1.0), I('stamp', 360, 470, text='1.000.000 €', size=56, col=GD, t='euros')], ('vig',), FLAT, tr='whip', at='euros', punch=.06)],
[Sh('zunder', [I('zfall', 360, 640, 1.0, pop=0), I('chip', 360, 1220, text='GIRA Y ZIGZAGUEA', col=GD, t='girando')], ('vig',), FLAT)],
[Sh('zunder', [I('zspread', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='LAS CORRIENTES LAS ARRASTRAN', col=CY, t='corrientes')], ('vig',), DRIFT),
 Sh('zabyss2', [I('zfloor', 360, 640, 1.0, pop=0), I('chip', 360, 900, text='REPARTIDAS POR UNA ZONA ENORME', col=GD, t='zona')], ('vig',), PULL, tr='whip', at='Acabarían')],
[Sh('zabyss2', [I('zdepth', 360, 640, 1.0, pop=0)], ('vig',), FLAT)],
[Sh('zabyss2', [I('zpress', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='OSCURIDAD TOTAL', col=TEAL, t='oscuridad'), I('chip', 360, 1210, text='A LA MONEDA LE DA IGUAL', col=GD, t='igual')], ('vig',), PUSH)],
[Sh('zunder', [I('zsalt', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='EL AGUA SALADA ATACA AL COBRE', col=GR, t='salada')], ('vig',), PUSH),
 Sh('zsea', [I('zliberty', 360, 640, 1.0, pop=0), I('chip', 360, 1230, text='LA MISMA PÁTINA VERDE', col=PAT, t='Estatua')], ('vig',), PULL, tr='whip', at='verde')],
[Sh('zstudio', [I('zcent', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='MONEDAS DE CÉNTIMO', col=OR, t='céntimo'), I('stamp', 360, 1210, text='¡ÓXIDO!', size=50, col=(220, 110, 40), t='oxidarse')], ('vig',), PUSH)],
[Sh('zunder', [I('zcenturies', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='EL EURO AGUANTA SIGLOS', col=GD, t='siglos')], ('vig',), PUSH),
 Sh('zunder', [I('zwreck', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='LA PRUEBA: LOS NAUFRAGIOS', col=CY, t='naufragios')], ('vig',), PULL, tr='whip', at='Y')],
[Sh('zabyss2', [I('zrov', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='2007 · RESCATE', col=CY, t='dos'), I('counter', 360, 1200, .62, to=500000, dur=.9, pre='+', sub='MONEDAS DE PLATA', col=(210, 216, 224), t='medio')], ('vig',), PUSH),
 Sh('zunder', [I('zsink1804', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='BARCO ESPAÑOL · HUNDIDO EN 1804', col=GD, t='español'), I('counter', 360, 1210, .62, to=200, dur=.7, sub='AÑOS BAJO EL MAR', col=GD, t='doscientos')], ('vig',), PUSH, tr='whip', at='barco')],
[Sh('zunder', [I('zgold', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='EL ORO NO SE OXIDA', col=GD, t='brillando')], ('vig',), PUSH)],
[Sh('zabyss2', [I('zchest', 360, 640, 1.0, pop=0), I('big', 360, 470, text='UN TESORO ESPERANDO', col=GD, size=50, t='tesoro')], ('vig',), PULL)],
]

if __name__ == '__main__': run(SEG, KEYS)
