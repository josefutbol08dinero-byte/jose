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
vgrad, spot, bighead, STU = fbs.vgrad, fbs.spot, fbs.bighead, fbs.STU
stxt, person_icon = mts.stxt, mts.person_icon
blob = tds.blob
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
RQ.FADE_IN = 0
SS = R.S; TAU = 2 * math.pi
WHT = (255, 255, 255); RD = (236, 60, 60); GR = (110, 230, 150); GD = (255, 210, 90); CY = (90, 200, 255); OR = (255, 150, 50); PK = (255, 150, 180); VI = (190, 140, 255)
OUT = (24, 18, 14)
BR = (238, 150, 170)
KEYS = {'cerebro', 'doble', 'capacidad', 'superpoder', 'caro', 'kilo', 'medio', 'dos', 'ciento', 'veinte', 'energía', 'tercio', 'hambre', 'cuatrocientas',
        'calorías', 'pensar', 'calor', 'estufa', 'vatios', 'sobrecalentarías', 'parto', 'bebé', 'pelvis', 'imposible', 'indefensos', 'años', 'cabeza',
        'extra', 'cuello', 'golpe', 'peligroso', 'listo', 'elefante', 'cinco', 'kilos', 'cachalote', 'ocho', 'neandertales', 'grande', 'nosotros',
        'cableado', 'señales', 'lejos', 'acuerdo', 'inteligente', 'tamaño', 'conectan', 'ochenta', 'seis', 'mil', 'millones', 'neuronas', 'cien',
        'billones', 'conexiones', 'truco', 'mejor', 'ahora', 'video'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.14, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5)

F.KINDS.update({
    'yo':   dict(shirt=(70, 120, 200), pants=(40, 44, 60), hairstyle='bald', hair=(60, 40, 28), skin=(232, 192, 158), eyes=(70, 50, 30)),
    'yo2':  dict(shirt=(70, 120, 200), pants=(40, 44, 60), hair=(60, 40, 28), skin=(232, 192, 158), eyes=(70, 50, 30)),
    'bebe': dict(shirt=(250, 220, 120), pants=(250, 220, 120), hairstyle='bald', hair=(200, 150, 100), skin=(246, 210, 182), eyes=(60, 90, 140)),
    'nean': dict(shirt=(120, 84, 50), pants=(90, 64, 40), hair=(110, 70, 40), beard=True, stache=True, skin=(222, 178, 140), eyes=(80, 56, 30)),
    'sap':  dict(shirt=(70, 150, 110), pants=(50, 54, 70), hair=(40, 28, 20), skin=(200, 150, 110), eyes=(50, 34, 20)),
})

def mixc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def dk(c, k=.65): return tuple(int(v * k) for v in c[:3])
def vol(cv, x, y, w, h, col): cv.layer_paste(blob(max(w, 8) * SS, max(h, 8) * SS, col, 'micro', 0), x, y)

# ======================= dibujos =======================
def brain(cv, x, y, w, h, a=0.0, col=BR, glow=0, face=False, seed=3):
    if glow: gdot(cv, x, y, w * .9, (255, 140, 190), int(glow))
    vol(cv, x, y, w, h, col)
    r = random.Random(seed); lc = dk(col, .7) + (200,); lw = max(2, w * .016)
    for i in range(int(14 + w / 22)):
        ang = r.uniform(0, TAU); d = math.sqrt(r.random()) * .78
        px, py = x + math.cos(ang) * d * w / 2, y + math.sin(ang) * d * h / 2
        pts = [(px, py)]; th = r.uniform(0, TAU)
        for j in range(5):
            th += r.uniform(-1.6, 1.6); nx, ny = pts[-1][0] + math.cos(th) * w * .07, pts[-1][1] + math.sin(th) * h * .07
            if ((nx - x) / (w * .45)) ** 2 + ((ny - y) / (h * .45)) ** 2 > 1: break
            pts.append((nx, ny))
        if len(pts) > 2: cv.ln(pts, lc, lw)
    cv.ln([(x + math.sin(t * 9) * w * .015, y - h * .46 + t * h * .8) for t in np.linspace(0, 1, 10)], dk(col, .6) + (220,), lw * 1.4)
    if face:
        for sx in (-1, 1):
            ex = x + sx * w * .17; ey = y + h * .05; rr = w * .07
            cv.ell(ex - rr, ey - rr * 1.1, ex + rr, ey + rr * 1.1, (252, 252, 248), OUT, 2); cv.ell(ex - rr * .5, ey - rr * .5, ex + rr * .5, ey + rr * .6, OUT)
        cv.ln([(x - w * .08, y + h * .25), (x, y + h * .3), (x + w * .08, y + h * .25)], OUT, max(2, w * .02))
def brainhead(cv, x, y, u, kind, a, k=1.0, mouth='smile', look=(0, 0), brows=0, glow=0, sweat=0.0):
    """cabeza frontal con el cerebro asomando arriba; k = tamaño del cerebro (1 normal, 2 doble)."""
    bw = 15.5 * u * (.78 + .22 * k) * k ** .35; bh = 11 * u * k ** .55
    by = y - 8.5 * u - bh * .32
    if glow: gdot(cv, x, by, bw * .9, (255, 140, 200), int(glow))
    bighead(cv, x, y, u, kind, a, mouth, look, brows)
    brain(cv, x, by, bw, bh, a, seed=5)
    cv.rr(x - 7.8 * u, y - 9.2 * u, x + 7.8 * u, y - 7.2 * u, u, (220, 190, 200), OUT, 2)
    if sweat > 0:
        for i, (dx, ph) in enumerate(((-8.5, 0), (8.8, .5), (-6, .25))):
            t = (a * .9 + ph) % 1; px = x + dx * u; py = y - 4 * u + t * 8 * u; r_ = 1.1 * u
            cv.poly([(px + math.cos(q) * r_, py + math.sin(q) * r_) for q in np.linspace(-math.pi * .15, math.pi * 1.15, 16)] + [(px, py - r_ * 1.8)], (140, 200, 255, int(230 * sweat * (1 - t * .5))))
    return by - bh / 2
def pie(cv, x, y, r, k, col, bg=(50, 56, 74)):
    cv.ell(x - r, y - r, x + r, y + r, bg, OUT, 3)
    if k > 0:
        pts = [(x, y)] + [(x + math.sin(t) * r, y - math.cos(t) * r) for t in np.linspace(0, TAU * k, max(3, int(80 * k)))]
        cv.poly(pts, col); cv.ln(pts + [(x, y)], OUT, 2)
def bolt(cv, x, y, s, col=GD):
    pts = [(x - 10 * s, y - 40 * s), (x + 20 * s, y - 40 * s), (x + 4 * s, y - 6 * s), (x + 22 * s, y - 6 * s), (x - 16 * s, y + 44 * s), (x - 2 * s, y + 6 * s), (x - 20 * s, y + 6 * s)]
    cv.poly(pts, col); cv.ln(pts + [pts[0]], OUT, 3)
def burger(cv, x, y, s):
    cv.ell(x - 60 * s, y - 50 * s, x + 60 * s, y + 10 * s, (220, 150, 70), OUT, 3)
    cv.rr(x - 64 * s, y - 6 * s, x + 64 * s, y + 8 * s, 6 * s, (110, 200, 80)); cv.rr(x - 60 * s, y + 4 * s, x + 60 * s, y + 24 * s, 8 * s, (120, 70, 40), OUT, 2)
    cv.rr(x - 60 * s, y + 22 * s, x + 60 * s, y + 44 * s, 10 * s, (220, 150, 70), OUT, 3)
    for i in range(5): cv.ell(x - 40 * s + i * 20 * s - 3 * s, y - 38 * s, x - 40 * s + i * 20 * s + 3 * s, y - 32 * s, (255, 240, 200))
def thermo(cv, x, y, h, k):
    cv.rr(x - 16, y - h, x + 16, y, 16, (240, 240, 244), OUT, 3); cv.ell(x - 30, y - 10, x + 30, y + 50, RD, OUT, 3)
    cv.rr(x - 8, y - 10 - (h - 30) * k, x + 8, y + 10, 8, RD)
def neuron(cv, x, y, r, col, a, seed=0):
    rr = random.Random(seed)
    for i in range(6):
        ang = i / 6 * TAU + rr.uniform(-.3, .3); L = r * rr.uniform(2.2, 3.4)
        p1 = (x + math.cos(ang) * L * .5, y + math.sin(ang) * L * .5); p2 = (x + math.cos(ang + .2) * L, y + math.sin(ang + .2) * L)
        cv.ln([(x, y), p1, p2], col + (180,), max(2, r * .22)); cv.ln([p1, (p1[0] + math.cos(ang - .7) * L * .35, p1[1] + math.sin(ang - .7) * L * .35)], col + (150,), max(1, r * .15))
    gdot(cv, x, y, r * 2.2, col, 90); cv.ell(x - r, y - r, x + r, y + r, mixc(col, (255, 255, 255), .3), OUT, 2)
def pelvis(cv, x, y, s, col=(236, 226, 200)):
    for sx in (-1, 1):
        cv.poly([(x + sx * 150 * s, y - 60 * s), (x + sx * 300 * s, y - 230 * s), (x + sx * 330 * s, y - 120 * s), (x + sx * 230 * s, y + 40 * s)], col); cv.ln([(x + sx * 150 * s, y - 60 * s), (x + sx * 300 * s, y - 230 * s), (x + sx * 330 * s, y - 120 * s), (x + sx * 230 * s, y + 40 * s)], OUT, 3)
    cv.ell(x - 165 * s, y - 140 * s, x + 165 * s, y + 140 * s, None, OUT, int(34 * s) + 6); cv.ell(x - 165 * s, y - 140 * s, x + 165 * s, y + 140 * s, None, col, int(34 * s))

# ======================= fondos =======================
def bg_lab(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((10, 14, 34), (34, 20, 54), 1.0); a_ += spot(360, 780, 620)[..., None] * np.array((50, 30, 70)); im = up(a_); c = sub_cv(im)
        for i in range(0, 760, 60): c.ln([(i, 0), (i, 1280)], (120, 120, 200, 18), 2)
        for j in range(0, 1300, 60): c.ln([(0, j), (720, j)], (120, 120, 200, 18), 2)
        return im
    paste_bg(cv, cached('zlab', mk))
def bg_room2(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((40, 36, 60), (60, 44, 50), 1.0); im = up(a_); c = sub_cv(im)
        c.rr(-10, 1000, 730, 1290, 0, (70, 52, 46)); gdot(c, 600, 700, 220, (255, 200, 120), 50)
        return im
    paste_bg(cv, cached('zroom', mk))
kit.BG.update({'zlab': bg_lab, 'zroom': bg_room2})

# ======================= escenas =======================
@elem
def e_zhook(cv, x, y, s, a, **k):
    kk = 1 + .9 * seg01(a, 1.6, 2.6) + .03 * math.sin(a * 5)
    brainhead(cv, 360, 960, 13, 'yo', a + .5, kk, 'o' if a > 1.8 else 'smile', (0, -1) if a > 1.8 else (0, 0), 0, glow=80 + 60 * seg01(a, 1.6, 2.6))
    for i in range(10):
        if a > 1.9:
            ang = i / 10 * TAU + a; r_ = 330 + 40 * math.sin(a * 3 + i); sparkle(cv, 360 + math.cos(ang) * r_, 760 + math.sin(ang) * r_ * .7, 10, 200)
    stxt(cv, 360, 420, '¿Y SI TU CEREBRO', 46, WHT); stxt(cv, 360, 478, 'FUERA EL DOBLE?', 52, GD)
@elem
def e_zcost(cv, x, y, s, a, **k):
    brainhead(cv, 360, 940, 13, 'yo', a, 1.9, 'sad', (0, 1), 1, glow=60, sweat=1.0)
@elem
def e_zscale(cv, x, y, s, a, **k):
    cv.rr(180, 960, 540, 1000, 10, (180, 186, 200), OUT, 4); cv.rr(230, 1000, 490, 1120, 12, (130, 136, 150), OUT, 4)
    cv.rr(300, 1030, 420, 1090, 8, (30, 40, 30), OUT, 3); txf(cv, 360, 1060, '1,4 kg' if a > 1.6 else '0,0 kg', 30, GR)
    by = 860 if a > .2 else 860 - (1 - a / .2) * 300
    brain(cv, 360, by, 300, 210, a, face=True, glow=60)
    if a > 2.9:
        k_ = min(pop(a, 2.9), 1.05); person_icon(cv, 590, 640, 130 * k_, (120, 130, 160)); pill(cv, 590, 760, 'SOLO EL 2%', GD, 24)
@elem
def e_zpie(cv, x, y, s, a, k0=.0, k1=.2, t0=.2, t1=1.4, lab='20%', **kk):
    k_ = k0 + (k1 - k0) * seg01(a, t0, t1)
    pie(cv, 360, 820, 230, k_, (255, 120, 170))
    brain(cv, 360 + math.sin(k_ * math.pi) * 120, 820 - math.cos(k_ * math.pi) * 120 - 10, 110, 80, a, face=True)
    bolt(cv, 600, 560, 1.4)
    stxt(cv, 360, 1110, f'{int(round(k_ * 100))}%', 70, PK)
    txf(cv, 360, 1170, 'DE TU ENERGÍA', 26, WHT)
@elem
def e_zeat(cv, x, y, s, a, **k):
    n = int(seg01(a, 2.0, 4.2) * 6)
    for i in range(n): burger(cv, 140 if i % 2 == 0 else 580, 1080 - (i // 2) * 90, .95)
    J = fig(cv, 360, 1260, 600, 'yo2', a, arms=((30, 140), (20, 0)), mouth='open' if (a * 3) % 1 < .5 else 'smile', look=(0, 0))
    hx, hy = J['hand_l']; burger(cv, hx - 10, hy - 30, .7)
@elem
def e_zheat(cv, x, y, s, a, **k):
    brain(cv, 360, 820, 380, 270, a, face=True, glow=100 + 40 * math.sin(a * 4), col=mixc(BR, (255, 110, 90), seg01(a, 0, 3)))
    r = random.Random(3)
    for i in range(9):
        px = 220 + i * 35; ph = (a * .8 + r.random()) % 1; py = 650 - ph * 260
        cv.ln([(px + math.sin(t * 6 + a * 4) * 10, py - t * 60) for t in np.linspace(0, 1, 8)], (255, 180, 120, int(200 * (1 - ph))), 5)
    if a > 4.3:
        k_ = min(pop(a, 4.3), 1.05); cv.ell(520 - 70 * k_, 1060 - 70 * k_, 520 + 70 * k_, 1060 + 70 * k_, (255, 240, 180, 230), OUT, 3); txf(cv, 520, 1060, '≈ 20 W', int(30 * k_) + 2, OUT)
        gdot(cv, 520, 1060, 140 * k_, (255, 230, 120), 120)
@elem
def e_zhot(cv, x, y, s, a, **k):
    kk = seg01(a, 0, 2.0)
    gdot(cv, 360, 800, 420, (255, 80, 40), int(60 + 80 * kk))
    brainhead(cv, 360, 960, 12.5, 'yo', a, 1.9, 'open', (0, 0), -1, glow=60, sweat=1.0)
    thermo(cv, 610, 1120, 300, .3 + .65 * kk)
@elem
def e_zbirth(cv, x, y, s, a, big=False, **k):
    u = 9.5 if not big else 9.5 * (1 + seg01(a, 0, .8))
    if big: gdot(cv, 360, 800, 300, (255, 60, 60), 110)
    pelvis(cv, 360, 800, 1.0, (236, 226, 200) if not big else (255, 150, 140))
    bighead(cv, 360, 790, u, 'bebe', a, 'o' if big else 'smile', (0, 0), 1 if big else 0)
    txf(cv, 360, 1000, 'PELVIS', 26, (236, 226, 200))
    if not big and a > 2.6:
        for sx in (-1, 1): cv.ln([(360 + sx * 175, 800), (360 + sx * 120, 800)], GD, 6); cv.poly([(360 + sx * 112, 800), (360 + sx * 130, 786), (360 + sx * 130, 814)], GD)
@elem
def e_zcrib(cv, x, y, s, a, **k):
    cv.rr(130, 920, 590, 1120, 20, (150, 110, 80), OUT, 4)
    for i in range(10): cv.ln([(150 + i * 46, 900), (150 + i * 46, 1120)], (110, 80, 60), 6)
    cv.rr(110, 880, 610, 910, 10, (170, 126, 90), OUT, 3)
    bighead(cv, 360, 820, 10, 'bebe', a, 'open' if (a * 1.5) % 1 < .6 else 'o', (0, 0), 1)
    cv.rr(220, 935, 500, 1030, 40, (250, 220, 120), OUT, 3)
    for sx in (-1, 1):
        t = (a * 1.4) % 1; cv.ell(360 + sx * 50 - 8, 800 + t * 60, 360 + sx * 50 + 8, 800 + t * 60 + 16, (140, 200, 255, int(220 * (1 - t))))
@elem
def e_zneck(cv, x, y, s, a, **k):
    J = fig(cv, 360, 1260, 640, 'yo2', a, arms=((25, 150), (25, 150)), mouth='sad', brows=1)
    hx, hy = J['head']; uh = J['uh']
    bw, bh = 15.5 * uh * 1.6, 11 * uh * 1.5; by = hy - 8.5 * uh - bh * .3
    brain(cv, hx, by, bw, bh, a, seed=5)
    cv.rr(hx - 7.8 * uh, hy - 9.2 * uh, hx + 7.8 * uh, hy - 7.2 * uh, uh, (220, 190, 200), OUT, 2)
    if a > 1.5:
        k_ = min(pop(a, 1.5), 1.05); tx, ty = 590, by - 40
        cv.ln([(hx + bw * .4, by - bh * .3), (tx - 50, ty + 20)], WHT, 3); cv.rr(tx - 80 * k_, ty - 36 * k_, tx + 80 * k_, ty + 36 * k_, 10, (255, 220, 120), OUT, 3)
        txf(cv, tx, ty, '+1,5 kg', int(30 * k_) + 2, OUT)
@elem
def e_ziq(cv, x, y, s, a, **k):
    brainhead(cv, 260, 1000, 11, 'yo', a, 1.9, 'neutral', (1, -1), 0, glow=50)
    cv.rr(470, 620, 640, 1120, 14, (30, 34, 54), WHT, 3)
    lvl = .45 + .05 * math.sin(a * 3) + .08 * seg01(a, .3, 1.4)
    cv.rr(490, 1100 - 460 * lvl, 620, 1100, 8, GR); cv.ln([(470, 1100 - 460 * .9), (640, 1100 - 460 * .9)], RD, 4); txf(cv, 555, 1100 - 460 * .9 - 24, '×2', 30, RD)
    txf(cv, 555, 1150, 'INTELIGENCIA', 22, WHT)
@elem
def e_zcomp(cv, x, y, s, a, **k):
    data = ((150, 1.4, 'HUMANO', '1,4 kg', 0.0), (360, 4.8, 'ELEFANTE', '≈ 5 kg', 2.2), (575, 7.8, 'CACHALOTE', '≈ 8 kg', 3.1))
    for px, kg, name, lab, t0 in data:
        k_ = min(pop(a, t0), 1.05)
        if k_ <= 0: continue
        sc = (kg / 7.8) ** (1 / 3) * k_; w = 260 * sc; h = 190 * sc
        brain(cv, px, 900 - h / 2, w, h, a, face=True, seed=int(kg * 10))
        txf(cv, px, 960, name, 24, WHT); txf(cv, px, 1000, lab, 28, GD)
@elem
def e_znean(cv, x, y, s, a, **k):
    win = seg01(a, 4.1, 4.6)
    brainhead(cv, 200, 960, 10, 'nean', a, 1.12, 'neutral', (1, 0), 1)
    brainhead(cv, 520, 960, 10, 'sap', a, 1.0, 'smile', (-1, 0), 0)
    pill(cv, 200, 1110, '≈ 1.500 cm³', GD, 24); pill(cv, 520, 1110, '≈ 1.350 cm³', CY, 24)
    txf(cv, 200, 1170, 'NEANDERTAL', 22, WHT); txf(cv, 520, 1170, 'SAPIENS', 22, WHT)
    if win > 0:
        cy = 700 - 20 * (1 - win); gdot(cv, 520, cy, 80, (255, 220, 120), int(160 * win))
        cv.poly([(470, cy), (470, cy - 50), (495, cy - 25), (520, cy - 60), (545, cy - 25), (570, cy - 50), (570, cy)], GD); cv.ln([(470, cy), (470, cy - 50), (495, cy - 25), (520, cy - 60), (545, cy - 25), (570, cy - 50), (570, cy), (470, cy)], OUT, 3)
@elem
def e_zwire(cv, x, y, s, a, **k):
    for (cx, cy, w, h, spd, lab, col) in ((360, 620, 230, 160, 1.6, 'CEREBRO NORMAL', GR), (360, 990, 430, 300, .55, 'CEREBRO DOBLE', OR)):
        brain(cv, cx, cy, w, h, a, seed=7)
        p0, p1 = (cx - w * .36, cy + h * .1), (cx + w * .36, cy - h * .1)
        cv.ln([p0, p1], col + (200,), 4)
        for p in (p0, p1): cv.ell(p[0] - 12, p[1] - 12, p[0] + 12, p[1] + 12, col, OUT, 2)
        t = (a * spd) % 1; px, py = p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t
        gdot(cv, px, py, 34, col, 230); cv.ell(px - 9, py - 9, px + 9, py + 9, WHT)
        txf(cv, cx, cy + h / 2 + 30, lab, 22, col)
@elem
def e_znet(cv, x, y, s, a, **k):
    r = random.Random(4); pts = [(r.uniform(80, 640), r.uniform(480, 1120)) for _ in range(26)]
    n = min(26, int(26 * seg01(a, 0, 2.0)) + 1)
    for i in range(n):
        for j in range(i):
            d = math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1])
            if d < 200:
                cv.ln([pts[i], pts[j]], (180, 140, 255, 90), 2)
                t = (a * .8 + (i * 7 + j) * .13) % 1; px = pts[j][0] + (pts[i][0] - pts[j][0]) * t; py = pts[j][1] + (pts[i][1] - pts[j][1]) * t
                gdot(cv, px, py, 10, (255, 230, 140), 200)
    for i in range(n): neuron(cv, pts[i][0], pts[i][1], 13, (170, 130, 255) if i % 3 else (255, 150, 190), a, i)
@elem
def e_zyou(cv, x, y, s, a, **k):
    brainhead(cv, 360, 980, 13, 'yo', a, 1.0, 'smile', (0, 0), 0, glow=110 + 50 * math.sin(a * 4))
    for i in range(8):
        ang = i / 8 * TAU + a * .6; r_ = 300; sparkle(cv, 360 + math.cos(ang) * r_, 800 + math.sin(ang) * r_ * .7, 9, 180)
@elem
def e_zphone(cv, x, y, s, a, **k):
    J = fig(cv, 360, 1270, 700, 'yo2', a, arms=((25, 140), (25, 140)), mouth='smile', look=(0, 1))
    hx, hy = J['head']; uh = J['uh']
    gdot(cv, hx, hy - 10 * uh, 12 * uh, (255, 140, 200), 120)
    lx, ly = J['hand_l']; rx, ry = J['hand_r']; px, py = (lx + rx) / 2, min(ly, ry) + 20
    py = max(py, hy + 14 * uh)
    cv.rr(px - 60, py - 100, px + 60, py + 100, 16, (20, 20, 26), OUT, 4); cv.rr(px - 50, py - 88, px + 50, py + 88, 10, (40, 60, 110))
    brain(cv, px, py, 70, 50, a, face=True)

SEG = [
[Sh('zlab', [I('zhook', 360, 640, 1.0, pop=0)], ('vig',), PUSH, punch=.06),
 Sh('zlab', [I('zcost', 360, 640, 1.0, pop=0), I('stamp', 360, 1200, text='PERO TIENE UN PRECIO', size=42, col=RD, t='caro')], ('vig',), PULL, tr='whip', at='pero', shake=.2)],
[Sh('zlab', [I('zscale', 360, 640, 1.0, pop=0)], ('vig',), PUSH),
 Sh('zlab', [I('zpie', 360, 640, 1.0, pop=0, k0=0, k1=.2, t0=.5, t1=1.6)], ('vig',), FLAT, tr='whip', at='Pero')],
[Sh('zlab', [I('zpie', 360, 640, 1.0, pop=0, k0=.2, k1=.333, t0=.6, t1=2.0)], ('vig',), PUSH),
 Sh('zroom', [I('zeat', 360, 640, 1.0, pop=0), I('counter', 360, 470, .62, to=400, dur=.9, pre='+', post=' kcal', sub='AL DÍA, SOLO PARA PENSAR', col=GD, t='cuatrocientas')], ('vig',), PUSH, tr='whip', at='Tendrías')],
[Sh('zlab', [I('zheat', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='UNA ESTUFA DE 20 VATIOS', col=OR, t='estufa')], ('vig',), PUSH),
 Sh('zlab', [I('zhot', 360, 640, 1.0, pop=0), I('stamp', 360, 1200, text='SOBRECALENTAMIENTO', size=40, col=RD, t='sobrecalentarías')], ('vig',), PUSH, tr='whip', at='Con', shake=.3)],
[Sh('zlab', [I('zbirth', 360, 640, 1.0, pop=0), I('chip', 360, 1120, text='PASA MUY JUSTA', col=GD, t='justa')], ('vig',), PUSH),
 Sh('zlab', [I('zbirth', 360, 640, 1.0, pop=0, big=True), I('stamp', 360, 1120, text='CASI IMPOSIBLE', size=48, col=RD, t='imposible')], ('vig',), PUSH, tr='whip', at='Con', shake=.4)],
[Sh('zroom', [I('zcrib', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='AÚN MÁS INDEFENSOS', col=CY, t='indefensos'), I('chip', 360, 1200, text='MÁS AÑOS PARA VALERSE SOLOS', col=GD, t='años')], ('vig',), PUSH)],
[Sh('zlab', [I('zneck', 360, 640, 1.0, pop=0), I('chip', 360, 1220, text='GOLPES MÁS PELIGROSOS', col=RD, t='golpe')], ('vig',), PUSH)],
[Sh('zlab', [I('ziq', 360, 640, 1.0, pop=0), I('stamp', 360, 470, text='¿EL DOBLE DE LISTO? NO', size=40, col=RD, t='listo')], ('vig',), FLAT),
 Sh('zlab', [I('zcomp', 360, 640, 1.0, pop=0), I('chip', 360, 1180, text='MÁS GRANDE ≠ MÁS LISTO', col=GD, t='ocho')], ('vig',), PULL, tr='whip', at='Un')],
[Sh('zlab', [I('znean', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='CEREBRO MÁS GRANDE QUE EL NUESTRO', col=GD, t='grande')], ('vig',), PUSH)],
[Sh('zlab', [I('zwire', 360, 640, 1.0, pop=0), I('chip', 360, 1240, text='SEÑALES QUE TARDAN MÁS', col=OR, t='lejos')], ('vig',), FLAT)],
[Sh('zlab', [I('znet', 360, 640, 1.0, pop=0), I('counter', 360, 470, .62, to=86000000000, dur=1.0, sub='NEURONAS', col=VI, t='ochenta'), I('chip', 360, 1210, text='≈ 100 BILLONES DE CONEXIONES', col=GD, t='cien')], ('vig',), PUSH)],
[Sh('zlab', [I('zyou', 360, 640, 1.0, pop=0), I('chip', 360, 1200, text='USA MEJOR EL QUE TIENES', col=GD, t='mejor')], ('vig',), PUSH),
 Sh('zroom', [I('zphone', 360, 640, 1.0, pop=0), I('big', 360, 470, text='AHORA MISMO', col=GD, size=56, t='ahora')], ('vig',), PULL, tr='flash', at='Y')],
]

if __name__ == '__main__': run(SEG, KEYS)
