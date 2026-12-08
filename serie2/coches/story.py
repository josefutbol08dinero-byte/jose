import sys, importlib.util; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/titanic', '/home/user/jose/serie2/monalisa', '/home/user/jose/serie2/oro']
_sp = importlib.util.spec_from_file_location('mts', '/home/user/jose/serie2/montana/story.py'); mts = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(mts)
_sp = importlib.util.spec_from_file_location('azs', '/home/user/jose/serie2/amazon/story.py'); azs = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(azs)
fbs = mts.fbs
from kit import *
import kit
import front as F
from front import fig
from ship import gdot
I, Sh, ease, pill = fbs.I, fbs.Sh, fbs.ease, fbs.pill
txf, clamp01, seg01, pop, sparkle, cached, paste_bg, up, sub_cv = fbs.txf, fbs.clamp01, fbs.seg01, fbs.pop, fbs.sparkle, fbs.cached, fbs.paste_bg, fbs.up, fbs.sub_cv
vgrad, spot, globe, bighead, STU = fbs.vgrad, fbs.spot, fbs.globe, fbs.bighead, fbs.STU
stxt, balance, person_icon = mts.stxt, mts.balance, mts.person_icon
car_front, car_body, bust = azs.car_front, azs.car_body, azs.bust
FB, FR, FMONO = fbs.FB, fbs.FR, fbs.FMONO
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
RQ.FADE_IN = 0
SS = R.S; TAU = 2 * math.pi
WHT = (255, 255, 255); RD = (236, 60, 60); GR = (110, 230, 150); GD = (255, 210, 90); CY = (90, 200, 255); OR = (255, 150, 50); GRY = (150, 156, 166)
OUT = (24, 20, 18)
CARS = [(220, 60, 50), (40, 110, 200), (240, 240, 236), (30, 30, 34), (150, 156, 166), (240, 190, 40), (60, 150, 90), (120, 40, 50), (90, 160, 220), (200, 200, 205)]
KEYS = {'coches', 'mundo', 'ciudad', 'atasco', 'historia', 'mil', 'quinientos', 'millones', 'vehículos', 'aparcamiento', 'doce', 'metros', 'cuadrados',
        'diecinueve', 'kilómetros', 'veinte', 'nueva', 'york', 'salvador', 'centro', 'setenta', 'siete', 'salida', 'quince', 'horas', 'dos', 'doscientos',
        'toneladas', 'cuatro', 'humanos', 'luna', 'nueve', 'motor', 'ralentí', 'calor', 'sol', 'humo', 'minutos', 'noventa', 'cinco', 'aparcado', 'existe',
        'planeta', 'aparcamientos'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.14, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5)

F.KINDS.update({
    'dri':  dict(shirt=(220, 90, 60), pants=(50, 60, 100), hair=(40, 30, 24), skin=(222, 180, 144), eyes=(86, 58, 36)),
    'walk': dict(shirt=(60, 140, 210), pants=(60, 60, 70), hair=(120, 76, 40), skin=(240, 206, 176), eyes=(70, 110, 160), cap=True, hat='cap', hatc=(220, 60, 50)),
    'cough': dict(shirt=(110, 170, 110), pants=(50, 54, 70), hairstyle='long', hair=(60, 36, 24), skin=(236, 196, 160), eyes=(80, 60, 40)),
})

# ======================= dibujos =======================
def car_top(cv, x, y, w, col, horiz=False, lights=False):
    """coche visto desde arriba (vertical por defecto)."""
    L = w * 2.1
    if horiz: x0, y0, x1, y1 = x - L / 2, y - w / 2, x + L / 2, y + w / 2
    else: x0, y0, x1, y1 = x - w / 2, y - L / 2, x + w / 2, y + L / 2
    dk = tuple(int(c * .7) for c in col); lt = tuple(min(255, int(c * 1.15 + 20)) for c in col)
    cv.rr(x0, y0, x1, y1, w * .28, col, OUT, max(1, w * .05))
    if horiz:
        cv.rr(x - L * .2, y0 + w * .14, x + L * .22, y1 - w * .14, w * .15, lt)
        cv.rr(x + L * .1, y0 + w * .12, x + L * .24, y1 - w * .12, 3, (40, 60, 80)); cv.rr(x - L * .3, y0 + w * .14, x - L * .2, y1 - w * .14, 3, (40, 60, 80))
        if lights:
            for yy in (y0 + w * .2, y1 - w * .2): gdot(cv, x1 + 6, yy, w * .5, (255, 240, 180), 120)
    else:
        cv.rr(x0 + w * .14, y - L * .22, x1 - w * .14, y + L * .2, w * .15, lt)
        cv.rr(x0 + w * .12, y - L * .3, x1 - w * .12, y - L * .16, 3, (40, 60, 80)); cv.rr(x0 + w * .14, y + L * .2, x1 - w * .14, y + L * .3, 3, (40, 60, 80))
        if lights:
            for xx in (x0 + w * .2, x1 - w * .2): gdot(cv, xx, y0 - 6, w * .5, (255, 240, 180), 120)
def car_layer(key, w, gapx, gapy, seed=1, width=720, height=1280):
    """capa enorme de coches aparcados (se calcula una vez)."""
    def mk():
        im = Image.new('RGBA', (int(width * SS), int(height * SS)), (0, 0, 0, 0)); c = sub_cv(im)
        r = random.Random(seed); L = w * 2.1; row = 0; y = L / 2 + 4
        while y < height + L:
            x = w / 2 + 4 + (row % 2) * 0
            while x < width + w:
                car_top(c, x, y, w, r.choice(CARS)); x += w + gapx
            y += L + gapy; row += 1
        return im
    return cached(key, mk)
def lot_bg(cv, key, w, gapx, gapy, off=0.0, seed=1):
    lay = car_layer(key, w, gapx, gapy, seed, 720, 1280 + 400)
    cv.layer_paste(lay, 360, 640 + 200 - (off % 200))
def clock(cv, x, y, r, a, speed=6):
    cv.ell(x - r, y - r, x + r, y + r, (250, 250, 252), OUT, 3)
    for j in range(12): ang = j / 12 * TAU; cv.ln([(x + math.sin(ang) * r * .82, y - math.cos(ang) * r * .82), (x + math.sin(ang) * r * .92, y - math.cos(ang) * r * .92)], OUT, 2)
    ang = a * speed; cv.ln([(x, y), (x + math.sin(ang) * r * .8, y - math.cos(ang) * r * .8)], RD, 4); cv.ln([(x, y), (x + math.sin(ang / 12) * r * .5, y - math.cos(ang / 12) * r * .5)], OUT, 6)
def skyline(cv, x0, y0, x1, y1, col=(120, 130, 150), seed=3):
    r = random.Random(seed); x = x0
    while x < x1:
        w = r.uniform(.08, .16) * (x1 - x0); h = r.uniform(.3, 1) * (y1 - y0)
        cv.rr(x, y1 - h, min(x + w, x1), y1, 0, col, OUT, 1)
        x += w + 1
def thermo(cv, x, y, h, k):
    cv.rr(x - 16, y - h, x + 16, y, 16, (250, 250, 252), OUT, 3); cv.ell(x - 30, y - 10, x + 30, y + 50, RD, OUT, 3)
    cv.rr(x - 8, y - 10 - (h - 30) * k, x + 8, y + 10, 8, RD)
    for j in range(8): cv.ln([(x + 16, y - 20 - j * (h - 40) / 8), (x + 28, y - 20 - j * (h - 40) / 8)], OUT, 2)
def sun(cv, x, y, r, a):
    gdot(cv, x, y, r * 2.4, (255, 200, 80), 140)
    for i in range(12):
        ang = i / 12 * TAU + a * .3; cv.ln([(x + math.cos(ang) * r * 1.15, y + math.sin(ang) * r * 1.15), (x + math.cos(ang) * r * 1.5, y + math.sin(ang) * r * 1.5)], (255, 200, 60), 6)
    cv.ell(x - r, y - r, x + r, y + r, (255, 220, 90), (230, 150, 40), 3)
def smog(cv, a, k, col=(110, 104, 96)):
    r = random.Random(11)
    for i in range(26):
        x = (r.uniform(-100, 820) + a * r.uniform(10, 30)) % 920 - 100; y = r.uniform(300, 1300); s = r.uniform(80, 200)
        cv.ell(x - s, y - s * .6, x + s, y + s * .6, col + (int(90 * k),))
def pie(cv, x, y, r, k, col, bg=(60, 66, 80)):
    cv.ell(x - r, y - r, x + r, y + r, bg, OUT, 3)
    if k > 0:
        pts = [(x, y)] + [(x + math.sin(t) * r, y - math.cos(t) * r) for t in np.linspace(0, TAU * k, max(3, int(60 * k)))]
        cv.poly(pts, col); cv.ln(pts + [(x, y)], OUT, 2)
def moon(cv, x, y, r):
    gdot(cv, x, y, r * 1.6, (220, 220, 230), 70); cv.ell(x - r, y - r, x + r, y + r, (200, 200, 206), OUT, 2)
    for dx, dy, rr in ((-.3, -.2, .2), (.25, .1, .15), (-.05, .4, .12), (.35, -.35, .1)): cv.ell(x + dx * r - rr * r, y + dy * r - rr * r, x + dx * r + rr * r, y + dy * r + rr * r, (170, 170, 178))

# ======================= escenas =======================
@elem
def e_chook(cv, x, y, s, a, **k):
    lot_bg(cv, 'lotS', 34, 10, 14, a * 30, 2)
    cv.rr(0, 0, 720, 1280, 0, (0, 0, 0, 70))
    gdot(cv, 360, 420, 360, (0, 0, 0), 140)
    stxt(cv, 360, 395, '1.500 MILLONES', 48, GD)
    stxt(cv, 360, 452, 'DE COCHES EN 1 CIUDAD', 34, WHT)
    if a > 3.8: stxt(cv, 360, 1150, '¿QUÉ PASARÍA?', int(50 * min(pop(a, 3.8), 1.1)) + 2, CY)
@elem
def e_jam(cv, x, y, s, a, **k):
    for i, px in enumerate((90, 630)):
        h, yy = car_front(cv, px, 820, 300, a + i); bust(cv, px + (60 if i == 0 else -60), yy - h * .42, 2.2, STU[i * 3], a + i, 'sad', (0, 0), -1); car_body(cv, px, yy, 300, a + i)
    X, W = 360, 560
    h, yy = car_front(cv, X, 1000, W, a)
    bust(cv, X - 115, yy - h * .42, 4.0, 'dri', a, 'open', (0, 0), -1)
    car_body(cv, X, yy, W, a)
    if (a * 2) % 1 < .5:
        stxt(cv, 590, 560, '¡PIII!', 44, GD); stxt(cv, 130, 600, '¡PIII!', 34, GD)
@elem
def e_count(cv, x, y, s, a, **k):
    globe(cv, 360, 760, 260, a + 2, dots=0, seed=2)
    r = random.Random(4); n = int(60 * seg01(a, 0, 2.0))
    for i in range(n):
        ang = r.uniform(0, TAU); d = r.uniform(290, 340); car_top(cv, 360 + math.cos(ang + a * .2) * d, 760 + math.sin(ang + a * .2) * d * 1.05, 12, r.choice(CARS), horiz=bool(i % 2))
@elem
def e_space(cv, x, y, s, a, **k):
    cv.rr(-10, -10, 730, 1290, 0, (70, 72, 78))
    for i in range(5):
        xx = 110 + i * 125; cv.ln([(xx, 420), (xx, 1180)], WHT, 4)
    cv.ln([(110, 420), (610, 420)], WHT, 4)
    for i, xx in enumerate((172, 297, 547)):
        car_top(cv, xx, 800, 90, CARS[(i * 3) % 10])
    k_ = seg01(a, .2, .8)
    car_top(cv, 422, 800 + (1 - k_) * 600, 90, (220, 60, 50), lights=True)
    if a > 1.3:
        cv.ln([(360, 1215), (485, 1215)], GD, 4); txf(cv, 422, 1245, '2,5 m', 24, GD)
        cv.ln([(650, 610), (650, 990)], GD, 4); txf(cv, 690, 800, '5 m', 24, GD)
@elem
def e_city(cv, x, y, s, a, **k):
    k_ = seg01(a, .3, 2.6); sz = 60 + 520 * k_
    cv.rr(360 - sz / 2, 780 - sz / 2, 360 + sz / 2, 780 + sz / 2, 6, (60, 64, 72), GD, 4)
    lay = car_layer('lotXS', 8, 3, 4, 5, 600, 600)
    crop = lay.crop((0, 0, int(sz * SS), int(sz * SS))) if sz > 4 else None
    if crop: cv.layer_paste(crop, 360, 780)
    cv.rr(360 - sz / 2, 780 - sz / 2, 360 + sz / 2, 780 + sz / 2, 6, None, GD, 4)
@elem
def e_nyc(cv, x, y, s, a, **k):
    cv.rr(40, 440, 680, 1080, 8, (60, 64, 72), GD, 4)
    lay = car_layer('lotXS', 8, 3, 4, 5, 600, 600); cv.layer_paste(lay.crop((0, 0, 640 * SS, 640 * SS)), 360, 760)
    n = int(24 * seg01(a, 0, 1.4))
    for i in range(n):
        c_, r_ = i % 6, i // 6; x0 = 60 + c_ * 102; y0 = 460 + r_ * 150
        cv.rr(x0, y0, x0 + 96, y0 + 140, 6, (40, 90, 60, 230), WHT, 2); skyline(cv, x0 + 6, y0 + 30, x0 + 90, y0 + 130, (170, 180, 200), i)
        txf(cv, x0 + 48, y0 + 16, 'NY', 14, WHT)
@elem
def e_center(cv, x, y, s, a, **k):
    lot_bg(cv, 'lotM', 26, 8, 10, 0, 7)
    cv.rr(0, 0, 720, 1280, 0, (0, 0, 0, 90))
    for q in range(3):
        r_ = 40 + ((a * 120 + q * 120) % 360); cv.ell(360 - r_, 760 - r_, 360 + r_, 760 + r_, None, (255, 80, 80, int(200 * (1 - r_ / 400))), 4)
    car_top(cv, 360, 760, 44, (236, 60, 60), lights=True); gdot(cv, 360, 760, 80, (255, 80, 80), 90)
    if a > 2.6:
        k_ = seg01(a, 2.6, 3.6); cv.ln([(360, 760), (360 + 330 * k_, 760)], GD, 6)
        if k_ > .9: pill(cv, 540, 720, '≈ 77 KM', GD, 30); pill(cv, 640, 820, 'SALIDA →', WHT, 20)
@elem
def e_walk(cv, x, y, s, a, **k):
    lot_bg(cv, 'lotL', 60, 12, 16, a * 60, 9)
    cv.rr(0, 0, 720, 1280, 0, (0, 0, 0, 70))
    fig(cv, 300, 1240, 560, 'walk', a, walk=1, arms=((10, 0), (10, 0)), mouth='sad', brows=-1)
    clock(cv, 560, 620, 90, a, 9)
@elem
def e_weight(cv, x, y, s, a, **k):
    r = random.Random(3)
    for i in range(int(46 * seg01(a, 0, 2.4))):
        lvl = int((math.sqrt(8 * i + 1) - 1) / 2); j = i - lvl * (lvl + 1) // 2
        px = 360 + (j - lvl / 2) * 60; py = 1120 - (9 - lvl) * 0 - (lvl) * -0
        py = 620 + lvl * 52
        car_top(cv, px, py, 26, r.choice(CARS), horiz=True)
@elem
def e_scale(cv, x, y, s, a, **k):
    tilt = .2 * seg01(a, .2, 1.4)
    pans = balance(cv, 360, 600, 440, tilt, a)
    (lx, ly), (rx, ry) = pans
    for i in range(12):
        c_, r_ = i % 4, i // 4; person_icon(cv, lx - 66 + c_ * 44, ly - 20 - r_ * 46, 22, (200, 210, 230))
    r = random.Random(2)
    for lvl in range(4):
        for j in range(4 - lvl):
            car_top(cv, rx - (3 - lvl) * 28 + j * 56, ry - 18 - lvl * 32, 14, r.choice(CARS), horiz=True)
    pill(cv, lx, ly + 70, 'HUMANOS', WHT, 20); pill(cv, rx, ry + 70, 'COCHES', GD, 20)
@elem
def e_moon(cv, x, y, s, a, **k):
    globe(cv, 150, 1000, 110, a + 1, dots=.3, seed=2); moon(cv, 590, 520, 60)
    p0, p1 = (220, 930), (545, 560)
    cv.ln([p0, p1], (255, 200, 80, 120), 3)
    for i in range(12):
        t = ((a * .35 + i / 12) % 1); tt = t * 2 if t < .5 else 2 - t * 2
        px, py = p0[0] + (p1[0] - p0[0]) * tt, p0[1] + (p1[1] - p0[1]) * tt
        car_top(cv, px, py, 10, CARS[i % 10], horiz=True)
@elem
def e_heat(cv, x, y, s, a, **k):
    lot_bg(cv, 'lotM', 26, 8, 10, 0, 7)
    k_ = seg01(a, .8, 4.0)
    cv.rr(0, 0, 720, 1280, 0, (255, 80, 20, int(110 * k_)))
    r = random.Random(5)
    for i in range(30):
        px = r.uniform(0, 720); ph = (a * .7 + r.random()) % 1; py = 1280 - ph * 900
        pts = [(px + math.sin(t * 8 + a * 4) * 8, py - t * 60) for t in np.linspace(0, 1, 8)]
        cv.ln(pts, (255, 220, 160, int(160 * (1 - ph) * k_)), 4)
    cv.rr(60, 440, 660, 760, 16, (20, 24, 34, 210), (255, 180, 80), 3)
    thermo(cv, 150, 700, 230, k_)
    sun(cv, 520, 590, 60, a)
    if a > 3.9:
        pk = min(pop(a, 3.9), 1); pie(cv, 340, 600, 70 * pk, .6, OR); txf(cv, 340, 700, '≈ 60%', 26, WHT)
@elem
def e_smog(cv, x, y, s, a, **k):
    lot_bg(cv, 'lotM', 26, 8, 10, 0, 7)
    smog(cv, a, .6 + .4 * seg01(a, 0, 1.5))
    fig(cv, 360, 1260, 620, 'cough', a, arms=((25, 150), (15, 0)), mouth='o', brows=-1)
    smog(cv, a + 3, .4)
@elem
def e_parked(cv, x, y, s, a, **k):
    cv.rr(-10, 900, 730, 1290, 0, (70, 72, 78))
    pie(cv, 360, 640, 170, .95 * seg01(a, 1.8, 3.2), (90, 160, 230))
    if a > 3.0: stxt(cv, 360, 640, '95%', int(70 * min(pop(a, 3.0), 1.1)) + 2, WHT)
    h, yy = car_front(cv, 360, 1080, 380, 0); car_body(cv, 360, 1080, 380, 0)
    for q in range(3):   # telarañas / polvo
        cv.ln([(360 - 190 + q * 20, 1080 - h * .62), (360 - 120, 1080 - h * .5 + q * 15)], (230, 230, 230, 150), 2)
@elem
def e_world(cv, x, y, s, a, **k):
    globe(cv, 360, 760, 270, a + 6, dots=0, seed=3)
    r = random.Random(8); n = int(120 * seg01(a, .3, 2.0))
    for i in range(n):
        lo = r.random(); la = r.uniform(.25, .75); ang = ((lo + (a + 6) * .03) % 1 - .5) * TAU
        if abs(ang) > math.pi / 2 - .1: continue
        px = 360 + math.sin(ang) * math.cos((la - .5) * math.pi) * 270; py = 760 + math.sin((la - .5) * math.pi) * 270
        w = 8 * math.cos(ang); cv.rr(px - w, py - 6, px + w, py + 6, 1, (90, 94, 104), (220, 220, 220), 1)
@elem
def e_lots(cv, x, y, s, a, **k):
    cv.rr(-10, -10, 730, 1290, 0, (90, 130, 80))
    r = random.Random(6)
    for i in range(9):
        c_, r_ = i % 3, i // 3; x0 = 30 + c_ * 230; y0 = 420 + r_ * 270
        cv.rr(x0, y0, x0 + 200, y0 + 240, 6, (70, 72, 78), (200, 200, 200), 2)
        for j in range(6):
            for q in range(2):
                if r.random() < .85: car_top(cv, x0 + 25 + j * 30, y0 + 60 + q * 120, 18, r.choice(CARS))

SEG = [
[Sh('night', [I('chook', 360, 640, 1.0, pop=0)], ('vig',), PUSH, punch=.06),
 Sh('road', [I('jam', 360, 640, 1.0, pop=0), I('stamp', 360, 470, text='EL MAYOR ATASCO', size=50, col=RD, t='atasco')], ('vig',), PUSH, tr='whip', at='Sería', shake=.2)],
[Sh('space', [I('count', 360, 640, 1.0, pop=0), I('counter', 360, 1190, .62, to=1500000000, dur=1.3, sub='VEHÍCULOS EN EL MUNDO', col=GD, t='mil')], ('vig',), PUSH),
 Sh('night', [I('space', 360, 640, 1.0, pop=0), I('chip', 360, 360, text='≈ 12 m² POR COCHE', col=GD, t='doce')], ('vig',), FLAT, tr='whip', at='plaza')],
[Sh('night', [I('city', 360, 640, 1.0, pop=0), I('counter', 360, 1190, .62, to=18750, dur=1.4, pre='≈ ', post=' km²', sub='DE CIUDAD-APARCAMIENTO', col=GD, t='diecinueve')], ('bits', 'vig'), PULL),
 Sh('night', [I('nyc', 360, 640, 1.0, pop=0), I('chip', 360, 1150, text='+20 NUEVA YORK', col=WHT, t='veinte'), I('chip', 360, 1220, text='≈ EL SALVADOR', col=CY, t='Salvador')], ('vig',), FLAT, tr='whip', at='veinte')],
[Sh('night', [I('center', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='TU COCHE, EN EL CENTRO', col=RD, t=0.1)], ('vig',), PUSH),
 Sh('night', [I('walk', 360, 640, 1.0, pop=0), I('counter', 360, 470, .62, to=15, dur=1.0, pre='+', post=' HORAS', sub='CAMINANDO', col=GD, t='quince')], ('vig',), PUSH, tr='whip', at='Caminando')],
[Sh('night', [I('weight', 360, 640, 1.0, pop=0), I('counter', 360, 1190, .62, to=2200000000, dur=1.3, pre='≈ ', post=' t', sub='PESO DE TODOS LOS COCHES', col=GD, t='dos')], ('bits', 'vig'), PUSH),
 Sh('night', [I('scale', 360, 640, 1.0, pop=0), I('chip', 360, 1180, text='> 4 VECES TODOS LOS HUMANOS', col=GD, t='cuatro')], ('vig',), FLAT, tr='whip', at='más')],
[Sh('space', [I('moon', 360, 640, 1.0, pop=0), I('chip', 360, 1180, text='≈ 9 VIAJES DE IDA Y VUELTA', col=GD, t='nueve')], ('vig',), PUSH)],
[Sh('night', [I('heat', 360, 640, 1.0, pop=0), I('chip', 360, 1180, text='MOTORES AL RALENTÍ', col=OR, t='ralentí')], ('vig',), PUSH),
 Sh('night', [I('smog', 360, 640, 1.0, pop=0), I('chip', 360, 1200, text='HUMO EN MINUTOS', col=GRY, t='humo')], ('vig',), PUSH, tr='whip', at='aire')],
[Sh('night', [I('parked', 360, 640, 1.0, pop=0), I('chip', 360, 860, text='DE SU VIDA, APARCADO', col=CY, t='aparcado')], ('vig',), PUSH)],
[Sh('space', [I('world', 360, 640, 1.0, pop=0), I('big', 360, 1150, text='YA EXISTE', col=GD, size=56, t='existe')], ('vig',), PUSH),
 Sh('night', [I('lots', 360, 640, 1.0, pop=0), I('chip', 360, 1240, text='REPARTIDA EN APARCAMIENTOS', col=GD, t='aparcamientos')], ('vig',), PULL, tr='flash', at='repartida')],
]

if __name__ == '__main__': run(SEG, KEYS)
