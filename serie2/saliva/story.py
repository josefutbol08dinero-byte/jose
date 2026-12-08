import sys, importlib.util; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/titanic', '/home/user/jose/serie2/monalisa', '/home/user/jose/serie2/oro']
_sp = importlib.util.spec_from_file_location('mts', '/home/user/jose/serie2/montana/story.py'); mts = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(mts)
fbs = mts.fbs
from kit import *
import kit
import front as F
from front import fig
from ship import gdot
from chars import capsule
I, Sh, ease, pill = fbs.I, fbs.Sh, fbs.ease, fbs.pill
txf, clamp01, seg01, pop, sparkle, cached, paste_bg, up, sub_cv = fbs.txf, fbs.clamp01, fbs.seg01, fbs.pop, fbs.sparkle, fbs.cached, fbs.paste_bg, fbs.up, fbs.sub_cv
vgrad, spot, globe, bighead, STU = fbs.vgrad, fbs.spot, fbs.globe, fbs.bighead, fbs.STU
stxt, bacterium, drop, person_icon = mts.stxt, mts.bacterium, mts.drop, mts.person_icon
FB, FR, FMONO = fbs.FB, fbs.FR, fbs.FMONO
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
RQ.FADE_IN = 0
SS = R.S; TAU = 2 * math.pi
WHT = (255, 255, 255); RD = (236, 60, 60); GR = (110, 230, 150); GD = (255, 210, 90); CY = (90, 200, 255); OR = (255, 160, 60); LIME = (170, 220, 60)
OUT = (24, 20, 18)
WATER = (70, 170, 230); SLIME = (120, 170, 90)
KEYS = {'piscina', 'gigante', 'escupiera', 'trampa', 'asqueroso', 'escupitajo', 'dos', 'mililitros', 'ocho', 'mil', 'millones', 'dieciséis', 'litros',
        'seis', 'olímpicas', 'humanidad', 'fila', 'segundo', 'doscientos', 'cincuenta', 'años', 'cien', 'vueltas', 'tierra', 'agua', 'bacterias',
        'trillón', 'olor', 'insoportable', 'enzimas', 'almidón', 'pan', 'boca', 'litro', 'saliva', 'tres', 'piscinas', 'diarias', 'existe', 'bocas'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.14, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5)

F.KINDS.update({
    'ana':  dict(shirt=(230, 90, 120), pants=(50, 60, 100), hairstyle='long', hair=(60, 36, 24), skin=(236, 196, 160), eyes=(80, 60, 40)),
    'leo':  dict(shirt=(60, 150, 220), pants=(40, 44, 60), hair=(30, 24, 20), skin=(196, 146, 106), eyes=(60, 40, 24)),
    'abu':  dict(shirt=(150, 120, 190), pants=(70, 60, 60), hairstyle='bun', hair=(200, 200, 204), skin=(240, 206, 180), glasses=True),
    'chef': dict(jacket=(244, 244, 240), shirt=(244, 244, 240), pants=(40, 40, 46), hair=(120, 76, 40), stache=True, skin=(236, 198, 166)),
    'sci':  dict(jacket=(240, 240, 240), shirt=(150, 190, 230), pants=(60, 64, 80), tie=(40, 80, 160), hair=(90, 60, 40), glasses=True, skin=(236, 200, 170)),
})
PPL = ['ana', 'leo', 'abu', 'chef', 'sci'] + STU

# ======================= fondos =======================
def bg_poolside(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((70, 140, 205), (205, 190, 165), 1.0); im = up(a_); c = sub_cv(im)
        c.rr(-10, 900, 730, 1290, 0, (186, 180, 166))
        for j in range(10): c.ln([(-10, 920 + j * 40), (730, 920 + j * 40)], (160, 154, 140), 2)
        return im
    paste_bg(cv, cached('poolside', mk))
def bg_bath(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((170, 196, 208), (120, 146, 162)) * (.3 + .5 * spot(360, 640, 800, 1.1))[..., None]
        im = up(a_); c = sub_cv(im)
        for x0 in range(0, 760, 60): c.ln([(x0, 300), (x0, 1000)], (170, 200, 212, 120), 2)
        for y0 in range(300, 1000, 60): c.ln([(0, y0), (720, y0)], (170, 200, 212, 120), 2)
        c.rr(-10, 1000, 730, 1290, 0, (120, 140, 156)); c.ln([(-10, 1002), (730, 1002)], (90, 104, 120), 4)
        return im
    paste_bg(cv, cached('bath', mk))
def bg_micro(cv, lt, pan=0, **k):
    paste_bg(cv, cached('micro', lambda: up(vgrad((8, 20, 18), (20, 46, 40)) + spot(360, 760, 600, 1.5)[..., None] * np.array((20, 70, 50)))))
kit.BG.update({'poolside': bg_poolside, 'bath': bg_bath, 'micro': bg_micro})

# ======================= dibujos =======================
def pool(cv, x0, y0, x1, y1, a, level=1.0, wcol=WATER, lanes=True, deck=(200, 194, 180)):
    """piscina vista en perspectiva (desde arriba y de frente)."""
    sk = (x1 - x0) * .12
    cv.poly([(x0 + sk - 24, y0 - 18), (x1 - sk + 24, y0 - 18), (x1 + 24, y1 + 22), (x0 - 24, y1 + 22)], deck); cv.ln([(x0 + sk - 24, y0 - 18), (x1 - sk + 24, y0 - 18), (x1 + 24, y1 + 22), (x0 - 24, y1 + 22), (x0 + sk - 24, y0 - 18)], OUT, 3)
    inner = [(x0 + sk, y0), (x1 - sk, y0), (x1, y1), (x0, y1)]
    cv.poly(inner, (90, 130, 160)); cv.ln(inner + [inner[0]], OUT, 3)
    for j in range(1, 8):   # baldosas del fondo
        u = j / 8; cv.ln([(x0 + sk + (x1 - x0 - 2 * sk) * u, y0), (x0 + (x1 - x0) * u, y1)], (120, 160, 190, 140), 2)
    if level > 0.01:
        ly = y1 - (y1 - y0) * level; f = (ly - y0) / max(y1 - y0, 1)
        lx0 = x0 + sk * (1 - f); lx1 = x1 - sk * (1 - f)
        cv.poly([(lx0, ly), (lx1, ly), (x1, y1), (x0, y1)], wcol + (215,))
        for i in range(9):
            yy = ly + (y1 - ly) * ((i / 9 + a * .08) % 1); w_ = 30 + 40 * ((i * 37) % 5) / 5; xx = x0 + 60 + ((i * 113 + a * 40) % max(1, (x1 - x0 - 120)))
            cv.ln([(xx - w_, yy), (xx - w_ * .3, yy - 4), (xx + w_ * .4, yy), (xx + w_, yy - 3)], (255, 255, 255, 110), 3)
        if lanes:
            for j in range(1, 5):
                u = j / 5; ax = lx0 + (lx1 - lx0) * u; bx = x0 + (x1 - x0) * u
                pts = [(ax + (bx - ax) * t, ly + (y1 - ly) * t) for t in np.linspace(0, 1, 18)]
                for q, p in enumerate(pts): cv.ell(p[0] - 4, p[1] - 3, p[0] + 4, p[1] + 3, RD if q % 2 else WHT)
def spit(cv, x, y, r, a=0, col=(214, 232, 240)):
    """gota de saliva espumosa (punta arriba)."""
    pts = [(x + math.cos(t) * r, y + math.sin(t) * r) for t in np.linspace(-math.pi * .2, math.pi * 1.2, 24)] + [(x, y - r * 1.8)]
    cv.poly(pts, col + (235,)); cv.ln(pts + [pts[0]], (60, 80, 100), max(1.5, r * .05))
    r_ = random.Random(int(r) + 3)
    for i in range(6):
        bx = x + r_.uniform(-.6, .6) * r; by = y + r_.uniform(-.5, .6) * r; br = r * r_.uniform(.08, .18)
        cv.ell(bx - br, by - br, bx + br, by + br, (255, 255, 255, 200), (150, 170, 190), 1)
    cv.ell(x - r * .55, y - r * .55, x - r * .2, y - r * .15, (255, 255, 255, 170))
def cylinder(cv, x, y, w, h, fill, label):
    cv.rr(x - w / 2, y - h, x + w / 2, y, 6, (220, 240, 255, 70), (160, 190, 210), 3)
    if fill > 0: cv.rr(x - w / 2 + 5, y - h * fill * .8, x + w / 2 - 5, y - 4, 4, (214, 232, 240, 230))
    for j in range(9): yy = y - h * j / 10; cv.ln([(x - w / 2, yy), (x - w / 2 + (20 if j % 5 == 0 else 10), yy)], (60, 80, 100), 2)
    cv.ell(x - w / 2 - 14, y - h - 10, x + w / 2 + 14, y - h + 8, None, (160, 190, 210), 3)
    pass
def crowd_ring(cv, cx, cy, rx, ry, n, a, s=1.6):
    for i in range(n):
        ang = i / n * TAU; px, py = cx + math.cos(ang) * rx, cy + math.sin(ang) * ry
        bighead(cv, px, py + math.sin(a * 3 + i) * 2, s, PPL[i % len(PPL)], a + i, 'smile')
def stink(cv, x, y, a, col=LIME):
    for i in range(3):
        ph = (a * .8 + i / 3) % 1; yy = y - ph * 160; al = int(220 * (1 - ph))
        pts = [(x + (i - 1) * 50 + math.sin(t * 6 + a * 3) * 14, yy - t * 70) for t in np.linspace(0, 1, 10)]
        cv.ln(pts, col + (al,), 6)
def enzyme(cv, x, y, s, a, mouth=.5):
    m = .1 + .5 * abs(math.sin(a * 8)) * mouth
    pts = [(x, y)] + [(x + math.cos(t) * s, y + math.sin(t) * s) for t in np.linspace(m, TAU - m, 30)]
    cv.poly(pts, (240, 120, 200)); cv.ln(pts + [pts[0]], OUT, 3)
    cv.ell(x - s * .1, y - s * .62, x + s * .2, y - s * .3, WHT, OUT, 2); cv.ell(x + s * .02, y - s * .54, x + s * .14, y - s * .38, OUT)
def glucose(cv, x, y, s, col=(255, 230, 150)):
    pts = [(x + math.cos(t) * s, y + math.sin(t) * s) for t in np.linspace(0, TAU, 7)[:-1] + math.pi / 6]
    cv.poly(pts, col); cv.ln(pts + [pts[0]], OUT, 2)
def bread(cv, x, y, s, k=0.0):
    """rebanada de pan; k = cuánto se ha deshecho (0..1)."""
    if k >= 1: return
    sc = s * (1 - k * .6); al = int(255 * (1 - k * .8))
    cv.rr(x - sc * .9, y - sc * .5, x + sc * .9, y + sc * .9, sc * .2, (200, 140, 70, al), (110, 70, 30, al), 3)
    for sx in (-1, 1): cv.ell(x + sx * sc * .5 - sc * .5, y - sc * .9, x + sx * sc * .5 + sc * .5, y - sc * .1, (200, 140, 70, al), (110, 70, 30, al), 3)
    cv.rr(x - sc * .75, y - sc * .4, x + sc * .75, y + sc * .78, sc * .15, (250, 230, 190, al))
    for sx in (-1, 1): cv.ell(x + sx * sc * .5 - sc * .4, y - sc * .78, x + sx * sc * .5 + sc * .4, y - sc * .2, (250, 230, 190, al))
    r = random.Random(5)
    for i in range(int(14 * k)):
        cv.ell(x + r.uniform(-1.5, 1.5) * s - 6, y + r.uniform(-.5, 1.4) * s - 6, x + r.uniform(-1.5, 1.5) * s + 6, y + r.uniform(-.5, 1.4) * s + 6, (250, 230, 190, 150))
def bottle(cv, x, y, h, fill, a):
    w = h * .42
    cv.rr(x - w / 2, y - h * .8, x + w / 2, y, w * .2, (220, 240, 255, 80), (150, 180, 200), 3); cv.rr(x - w * .22, y - h, x + w * .22, y - h * .8, 4, (90, 140, 200), OUT, 2)
    if fill > 0: cv.rr(x - w / 2 + 6, y - h * .78 * fill, x + w / 2 - 6, y - 6, w * .16, (214, 232, 240, 230))
    cv.rr(x - w / 2 + 6, y - h * .5, x + w / 2 - 6, y - h * .32, 2, (250, 250, 250), OUT, 1.5); txf(cv, x, y - h * .41, '1 L', h * .1, (40, 60, 90))

# ======================= escenas =======================
@elem
def e_shook(cv, x, y, s, a, **k):
    pool(cv, 110, 700, 610, 1060, a, .85)
    crowd_ring(cv, 360, 880, 330, 250, 34, a, 1.5)
    # la gota que cae
    ph = (a * .9) % 1.3
    if ph < 1:
        dy = 520 + ph * 330; spit(cv, 360, dy, 30 + ph * 10, a)
    else:
        k_ = (ph - 1) / .3; r_ = 30 + k_ * 160
        cv.ell(360 - r_, 880 - r_ * .3, 360 + r_, 880 + r_ * .3, None, (255, 255, 255, int(220 * (1 - k_))), 5)
    stxt(cv, 360, 395, '8.000 MILLONES', 44, GD)
    stxt(cv, 360, 450, 'ESCUPEN EN UNA PISCINA', 34, WHT)
    if a > 2.0: stxt(cv, 360, 1180, '¿QUÉ PASARÍA?', int(50 * min(pop(a, 2.0), 1.1)) + 2, CY)
@elem
def e_yuck(cv, x, y, s, a, **k):
    gdot(cv, 360, 760, 360, (150, 220, 80), 70)
    fig(cv, 360, 1260, 640, 'ana', a, arms=((25, 150), (25, 150)), mouth='sad', brows=-1, look=(0, .3))
    stink(cv, 200, 640, a); stink(cv, 520, 640, a + .5)
@elem
def e_spit(cv, x, y, s, a, **k):
    J = fig(cv, 360 - 170 * seg01(a, 1.0, 1.4), 1270, 620, 'leo', a, arms=((15, 0), (15, 0)), mouth='o' if a < 1.0 else 'smile', brows=1 if a < 1.0 else 0)
    hx, hy = J['head']
    k_ = seg01(a, .25, 1.0)
    if 0 < k_ < 1:
        spit(cv, hx + 40 + 260 * k_, hy + 50 - 140 * k_, 8 + 50 * k_, a)
    if a >= 1.0:
        p = min(pop(a, 1.0), 1); fill = seg01(a, 1.0, 1.8)
        cv.rr(370, 440, 680, 980, 16, (20, 34, 50, 210), (120, 170, 200), 3)
        cylinder(cv, 525, 930, 110 * p, 340 * p, fill, '')
        if fill > .3: stxt(cv, 525, 520, '≈ 2 mL', int(56 * min(1, (fill - .3) * 3)) + 2, CY)
@elem
def e_world(cv, x, y, s, a, **k):
    globe(cv, 360, 740, 250, a + 5, dots=1.0, seed=3)
    r = random.Random(2)
    for i in range(40):
        ang = r.uniform(0, TAU); d0 = r.uniform(420, 600); ph = (a * r.uniform(.5, .9) + r.random()) % 1
        d = d0 * (1 - ph) + 250 * ph; spit(cv, 360 + math.cos(ang) * d, 740 + math.sin(ang) * d, 7 + 5 * (1 - ph), a)
@elem
def e_six(cv, x, y, s, a, **k):
    for i in range(6):
        c_, r_ = i % 2, i // 2; x0 = 70 + c_ * 300; y0 = 470 + r_ * 220
        p = pop(a, .3 + i * .15)
        if p <= 0: continue
        w = 260 * min(p, 1.05)
        pool(cv, x0 + 130 - w / 2, y0 + 30, x0 + 130 + w / 2, y0 + 30 + w * .6, a + i, .9 * seg01(a, 1.0, 2.2), (140, 180, 200), lanes=False)
@elem
def e_allspit(cv, x, y, s, a, **k):
    pool(cv, 60, 1060, 660, 1240, a, .9, lanes=False)
    for i, kd in enumerate(['abu', 'leo', 'ana', 'chef', 'sci']):
        px = 80 + i * 140; J = fig(cv, px, 1000, 330, kd, a + i, arms=((15, 0), (15, 0)), mouth='o' if (a * 1.5 + i * .3) % 1 < .3 else 'smile')
        ph = (a * 1.5 + i * .3) % 1
        if ph < .8:
            hx, hy = J['head']; spit(cv, hx, hy + 20 + ph * 260, 9, a)
@elem
def e_queue(cv, x, y, s, a, **k):
    gdot(cv, 360, 620, 260, (255, 240, 200), 90)
    pool(cv, 250, 560, 470, 640, a, .8, lanes=False)
    rows = [(1220, 300, 3), (1110, 230, 4), (1020, 170, 5), (950, 128, 6), (895, 96, 7), (852, 72, 9), (818, 54, 11), (790, 40, 13), (768, 30, 16)]
    for j, (yy, h, n) in enumerate(rows[::-1]):
        for i in range(n):
            px = 360 + (i - (n - 1) / 2) * h * .55
            fig(cv, px, yy, h, PPL[(i * 3 + j) % len(PPL)], a + i + j, arms=((10, 0), (10, 0)), mouth='neutral' if (i + j) % 3 else 'smile', blink=False)
@elem
def e_wrap(cv, x, y, s, a, **k):
    globe(cv, 360, 760, 230, a + 8, dots=.4, seed=4)
    n = int(26 * seg01(a, .2, 1.4))
    for i in range(n):
        tl = -.6 + i / 26 * 1.2; rx = 250 + (i % 3) * 6; ry = 70 + (i % 5) * 10
        pts = []
        for t in np.linspace(0, TAU, 60):
            px, py = math.cos(t) * rx, math.sin(t) * ry; c_, s_ = math.cos(tl), math.sin(tl)
            pts.append((360 + px * c_ - py * s_, 760 + px * s_ + py * c_))
        cv.ln(pts, (255, 200, 80, 170), 3)
    r = random.Random(1)
    for i in range(24):
        t = a * .6 + i / 24 * TAU; px, py = 360 + math.cos(t) * 262, 760 + math.sin(t) * 90
        bighead(cv, px, py, 1.1, PPL[i % len(PPL)], a + i, 'smile')
@elem
def e_dive(cv, x, y, s, a, **k):
    drop(cv, 360, 860, 230, .99 * seg01(a, 2.6, 3.3), a)
    if a > 3.0: stxt(cv, 360, 900, '99%', int(84 * min(pop(a, 3.0), 1.1)) + 2, WHT);
    if a > 3.2: pill(cv, 360, 1180, 'AGUA', CY, 30)
@elem
def e_scope(cv, x, y, s, a, **k):
    gdot(cv, 360, 780, 380, (120, 255, 160), 60)
    cv.ell(70, 490, 650, 1070, (150, 180, 165), (40, 50, 60), 22)
    r = random.Random(7); n = int(10 + 50 * seg01(a, .4, 1.8))
    for i in range(n):
        px = 360 + r.uniform(-230, 230) + math.sin(a * r.uniform(1, 2) + i) * 14; py = 780 + r.uniform(-230, 230) + math.cos(a * r.uniform(1, 2) + i) * 14
        if (px - 360) ** 2 + (py - 780) ** 2 > 255 ** 2: continue
        bacterium(cv, px, py, r.uniform(12, 22), r.uniform(0, TAU) + a * .6, r.choice([(120, 200, 110), (200, 140, 200), (230, 180, 80), (110, 170, 220)]), a + i)
    pill(cv, 360, 1110, '1 mL DE SALIVA', WHT, 22)
@elem
def e_green(cv, x, y, s, a, **k):
    pool(cv, 70, 640, 650, 1090, a, .88, (100, 160, 70), lanes=False)
    r = random.Random(3)
    for i in range(60):
        px = r.uniform(120, 600) + math.sin(a * 2 + i) * 8; py = r.uniform(700, 1060) + math.cos(a * 2 + i) * 6
        bacterium(cv, px, py, r.uniform(7, 13), r.uniform(0, TAU) + a, r.choice([(170, 230, 120), (230, 170, 220), (240, 200, 90)]), a + i)
    stxt(cv, 360, 520, '1.600.000.000.000.000.000', 34, LIME)
@elem
def e_nose(cv, x, y, s, a, **k):
    pool(cv, 70, 980, 650, 1240, a, .9, (100, 150, 60), lanes=False)
    gdot(cv, 360, 700, 300, (150, 220, 60), 80)
    fig(cv, 360, 1150, 560, 'chef', a, arms=((25, 150), (40, 70)), mouth='sad', brows=-1)
    for i, xx in enumerate((150, 360, 570)): stink(cv, xx, 1000, a + i * .4)
@elem
def e_enz(cv, x, y, s, a, **k):
    n = 9; eat = seg01(a, .8, 3.0)
    ex = 140 + eat * 420
    for i in range(n):
        gx = 140 + i * 56
        if gx < ex - 20:
            r = random.Random(i); ph = a * 2 + i
            glucose(cv, gx + r.uniform(-60, 60) + math.sin(ph) * 10, 640 + r.uniform(-120, 120) - (a - .8) * 20, 18, (255, 200, 120))
        else: glucose(cv, gx, 760, 24);
        if i < n - 1 and gx + 56 >= ex: cv.ln([(gx + 24, 760), (gx + 32, 760)], OUT, 4)
    enzyme(cv, ex - 40, 760, 70, a)
    pill(cv, ex - 40, 870, 'AMILASA', (240, 120, 200), 22)
    pill(cv, 520, 1020, 'ALMIDÓN', GD, 22)
@elem
def e_bread(cv, x, y, s, a, **k):
    pool(cv, 70, 700, 650, 1160, a, .88, (140, 180, 200), lanes=False)
    fall = seg01(a, .2, .9); dis = seg01(a, 1.4, 3.4)
    by = 350 + fall * 560
    if fall >= 1:
        for q in range(3): r_ = 40 + ((a * 60 + q * 50) % 150); cv.ell(360 - r_, by - r_ * .3, 360 + r_, by + r_ * .3, None, (255, 255, 255, int(160 * (1 - r_ / 190))), 3)
    bread(cv, 360, by, 90, dis)
    for i in range(int(5 * dis)):
        enzyme(cv, 220 + i * 70, 1020 + math.sin(a * 3 + i) * 10, 24, a + i)
@elem
def e_liter(cv, x, y, s, a, **k):
    fig(cv, 230, 1260, 600, 'abu', a, arms=((15, 0), (60, 60)), mouth='smile', look=(.4, 0))
    bottle(cv, 500, 1060, 420, seg01(a, .3, 4.0), a)
    for i in range(3):
        ph = (a * .9 + i / 3) % 1; spit(cv, 500 + math.sin(i * 2) * 20, 520 + ph * 160, 10, a)
@elem
def e_grid(cv, x, y, s, a, **k):
    n = int(48 * seg01(a, 0, 1.4))
    for i in range(n):
        c_, r_ = i % 6, i // 6; x0 = 40 + c_ * 108; y0 = 460 + r_ * 80
        pool(cv, x0 + 6, y0 + 10, x0 + 96, y0 + 60, a + i, .85 * clamp01((a - i * .03) / .6), (190, 214, 222), lanes=False, deck=(200, 194, 180))
@elem
def e_mouth(cv, x, y, s, a, **k):
    gdot(cv, 360, 760, 420, (120, 190, 255), 80)
    g = seg01(a, 3.2, 3.7) * (1 - seg01(a, 4.0, 4.5))
    J = fig(cv, 360, 1300, 600, 'leo', a, arms=((15, 0), (15, 0)), mouth='o' if g < .2 else 'neutral', brows=1 if a > 3 else 0)
    hx, hy = J['head']
    if g > 0:   # trago
        for sx in (-1, 1): cv.ln([(hx + sx * 70, hy + 60), (hx + sx * 95, hy + 50)], (255, 255, 255, int(220 * g)), 4)
    k_ = pop(a, 1.6)
    if k_ > 0:
        sz = min(k_, 1.05)
        pool(cv, 360 - 140 * sz, 420, 360 + 140 * sz, 420 + 120 * sz, a, .8, lanes=False)
        for q in range(5):
            yy = 600 + q * 30; cv.ell(360 - 5, yy - 5, 360 + 5, yy + 5, (200, 230, 255, int(200 * sz)))

SEG = [
[Sh('poolside', [I('shook', 360, 640, 1.0, pop=0)], ('vig',), PUSH, punch=.06),
 Sh('bath', [I('yuck', 360, 640, 1.0, pop=0), I('stamp', 360, 470, text='FINAL ASQUEROSO', size=50, col=(120, 180, 40), t='asqueroso')], ('vig',), PUSH, tr='whip', at='respuesta')],
[Sh('bath', [I('spit', 360, 640, 1.0, pop=0)], ('vig',), PUSH),
 Sh('space', [I('world', 360, 640, 1.0, pop=0), I('counter', 360, 1170, .62, to=16000000, dur=1.3, post=' L', sub='DE SALIVA', col=CY, t='dieciséis')], ('vig',), PUSH, tr='whip', at='Multiplicado')],
[Sh('poolside', [I('six', 360, 640, 1.0, pop=0), I('chip', 360, 1200, text='≈ 6 PISCINAS OLÍMPICAS', col=CY, t='seis')], ('vig',), FLAT),
 Sh('poolside', [I('allspit', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='TODA LA HUMANIDAD', col=GD, t=0.05)], ('vig',), PUSH, tr='whip', at='Toda')],
[Sh('poolside', [I('queue', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='1 PERSONA POR SEGUNDO', col=WHT, t='persona'), I('counter', 360, 1190, .62, to=257, dur=1.2, pre='+', post=' AÑOS', sub='HASTA EL ÚLTIMO', col=OR, t='doscientos')], ('vig',), PUSH),
 Sh('space', [I('wrap', 360, 640, 1.0, pop=0), I('counter', 360, 1170, .62, to=100, dur=1.0, pre='≈ ', post=' VUELTAS', sub='A LA TIERRA', col=GD, t='cien')], ('vig',), PUSH, tr='whip', at='cola')],
[Sh('night', [I('dive', 360, 640, 1.0, pop=0)], ('bits', 'vig'), PUSH),
 Sh('micro', [I('scope', 360, 640, 1.0, pop=0), I('counter', 360, 1200, .62, to=100000000, dur=1.0, sub='BACTERIAS POR MILILITRO', col=GR, t='cien')], ('vig',), PUSH, tr='whip', at='cada')],
[Sh('poolside', [I('green', 360, 640, 1.0, pop=0), I('chip', 360, 1200, text='+1 TRILLÓN DE BACTERIAS', col=LIME, t='trillón')], ('vig',), PUSH),
 Sh('poolside', [I('nose', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='OLOR INSOPORTABLE', col=LIME, t=0.05)], ('vig',), PUSH, tr='whip', at='olor', shake=.15)],
[Sh('micro', [I('enz', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='ENZIMAS EN LA SALIVA', col=(240, 120, 200), t='enzimas')], ('vig',), FLAT),
 Sh('poolside', [I('bread', 360, 640, 1.0, pop=0), I('chip', 360, 1240, text='EL PAN SE DESHACE', col=GD, t='deshaciendo')], ('vig',), PUSH, tr='whip', at='lanzaras')],
[Sh('bath', [I('liter', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='≈ 1 LITRO AL DÍA', col=CY, t='litro')], ('vig',), PUSH),
 Sh('poolside', [I('grid', 360, 640, 1.0, pop=0), I('counter', 360, 1190, .62, to=3000, dur=1.0, pre='+', sub='PISCINAS OLÍMPICAS CADA DÍA', col=CY, t='tres')], ('vig',), FLAT, tr='whip', at='Juntos')],
[Sh('night', [I('mouth', 360, 640, 1.0, pop=0), I('big', 360, 1080, text='LA PISCINA YA EXISTE', col=WHT, size=44, t='existe'), I('big', 360, 1140, text='EN NUESTRAS BOCAS', col=CY, size=40, t='dentro')], ('bits', 'vig'), PUSH)],
]

if __name__ == '__main__': run(SEG, KEYS)
