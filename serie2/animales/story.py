import sys, importlib.util; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/titanic', '/home/user/jose/serie2/monalisa', '/home/user/jose/serie2/oro']
def _load(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
mts = _load('mts', '/home/user/jose/serie2/montana/story.py')
oro = _load('orostory', '/home/user/jose/serie2/oro/story.py')
tds = _load('tdstory', '/home/user/jose/serie2/tardi/story.py')
fbs = mts.fbs
from kit import *
import kit
import front as F
from front import fig
from ship import gdot
I, Sh, ease, pill = fbs.I, fbs.Sh, fbs.ease, fbs.pill
txf, clamp01, seg01, pop, sparkle, cached, paste_bg, up, sub_cv = fbs.txf, fbs.clamp01, fbs.seg01, fbs.pop, fbs.sparkle, fbs.cached, fbs.paste_bg, fbs.up, fbs.sub_cv
vgrad, spot, globe, bighead, STU = fbs.vgrad, fbs.spot, fbs.globe, fbs.bighead, fbs.STU
stxt, person_icon, bacterium = mts.stxt, mts.person_icon, mts.bacterium
blob, fbm = tds.blob, oro.fbm
FB = fbs.FB
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
RQ.FADE_IN = 0
SS = R.S; TAU = 2 * math.pi
WHT = (255, 255, 255); RD = (236, 60, 60); GR = (110, 230, 150); GD = (255, 210, 90); CY = (90, 200, 255); OR = (255, 150, 50); ICE = (170, 230, 255); PK = (255, 140, 170)
OUT = (24, 18, 14)
KEYS = {'asteroide', 'dinosaurios', 'vida', 'animales', 'ganador', 'imaginas', 'cucaracha', 'radiación', 'diez', 'veces', 'mes', 'comer', 'débil', 'basura',
        'calor', 'ciudades', 'difícil', 'escorpión', 'duro', 'congelado', 'caminar', 'año', 'cocodrilo', 'sobrevivió', 'sesenta', 'seis', 'millones', 'años',
        'energía', 'océano', 'hidrotermales', 'gusanos', 'bacterias', 'sol', 'cielo', 'campeón', 'milímetro', 'tardígrado', 'oso', 'agua', 'barrilito',
        'vida.', 'frío', 'cero', 'absoluto', 'cien', 'grados', 'cientos', 'dos', 'mil', 'siete', 'vacío', 'espacio', 'satélite', 'oxford', 'hirvieran',
        'océanos', 'supernova', 'tierra', 'despertado', 'cuarenta', 'siberia', 'esperar', 'fin', 'mundo', 'vacía', 'dueños', 'pequeños', 'brutal'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.14, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5)

def mixc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def dk(c, k=.65): return tuple(int(v * k) for v in c[:3])
def lt(c, k=.35): return tuple(int(v + (255 - v) * k) for v in c[:3])
def vol(cv, x, y, w, h, col, ang=0):
    """elipse con volumen (luz arriba-izquierda)."""
    cv.layer_paste(blob(w * SS, h * SS, col, 'micro', ang), x, y)
def eyes(cv, x, y, r, gap, a, look=(0, 0), blink=True, lid=0.0, col=(30, 22, 18)):
    bl = blink and (1.5 < (a * 1.3 + x * .001) % 3.2 < 1.62)
    for sx in (-1, 1):
        ex = x + sx * gap
        if bl: cv.ln([(ex - r * .8, y), (ex + r * .8, y)], OUT, max(2, r * .22)); continue
        cv.ell(ex - r, y - r * 1.1, ex + r, y + r * 1.1, (252, 252, 248), OUT, max(2, r * .14))
        px, py = ex + look[0] * r * .35, y + look[1] * r * .35 + r * .1
        cv.ell(px - r * .55, py - r * .6, px + r * .55, py + r * .6, col)
        cv.ell(px - r * .32, py - r * .42, px - r * .05, py - r * .15, (255, 255, 255))
        if lid > 0: cv.rr(ex - r * 1.08, y - r * 1.2, ex + r * 1.08, y - r * 1.2 + r * 2.2 * lid, r * .3, None)
def lids(cv, x, y, r, gap, k, col):
    if k <= 0: return
    for sx in (-1, 1):
        ex = x + sx * gap; cv.rr(ex - r * 1.06, y - r * 1.16, ex + r * 1.06, y - r * 1.16 + r * 2.3 * k, r * .9, col, OUT, max(2, r * .12))
def mouth(cv, x, y, w, kind='smile', col=OUT):
    if kind == 'smile': cv.ln([(x - w, y - w * .2), (x - w * .5, y + w * .25), (x, y + w * .35), (x + w * .5, y + w * .25), (x + w, y - w * .2)], col, max(2, w * .18))
    elif kind == 'sad': cv.ln([(x - w, y + w * .3), (x - w * .5, y - w * .05), (x, y - w * .15), (x + w * .5, y - w * .05), (x + w, y + w * .3)], col, max(2, w * .18))
    elif kind == 'o': cv.ell(x - w * .45, y - w * .5, x + w * .45, y + w * .5, (90, 30, 30), col, max(2, w * .14))
    elif kind == 'grin':
        cv.poly([(x - w, y - w * .1), (x + w, y - w * .1), (x + w * .6, y + w * .5), (x - w * .6, y + w * .5)], (90, 30, 30)); cv.ln([(x - w, y - w * .1), (x + w, y - w * .1)], OUT, max(2, w * .14))
        cv.rr(x - w * .8, y - w * .1, x + w * .8, y + w * .12, 2, (250, 250, 245))
def seglegs(cv, pts, col, w):
    cv.ln(pts, OUT, w + 4); cv.ln(pts, col, w)
    for p in pts[1:-1]: cv.ell(p[0] - w * .55, p[1] - w * .55, p[0] + w * .55, p[1] + w * .55, col, OUT, 2)

# ======================= animales (siempre de frente, cara visible) =======================
def roach(cv, x, y, s, a, mood='smile', run=0.0, look=(0, 0), brows=0):
    B = (128, 66, 30); ph = a * 14 * run
    for side in (-1, 1):   # antenas
        sw = math.sin(a * 3 + side) * 10
        pts = [(x + side * 30 * s, y - 150 * s), (x + side * (70 + sw) * s, y - 260 * s), (x + side * (150 + sw * 2) * s, y - 330 * s), (x + side * (230 + sw * 3) * s, y - 340 * s)]
        cv.ln(pts, OUT, 8 * s); cv.ln(pts, (90, 46, 20), 5 * s)
    for side in (-1, 1):   # 6 patas
        for j, (yy, ang) in enumerate(((-20, -.5), (40, .1), (100, .6))):
            sw = math.sin(ph + j * 2 + (side > 0) * math.pi) * 14 * (run > 0)
            p0 = (x + side * 70 * s, y + yy * s); p1 = (x + side * 165 * s, y + (yy - 40 + sw) * s); p2 = (x + side * 215 * s, y + (yy + 70 * (1 + ang) + sw) * s)
            seglegs(cv, [p0, p1, p2], (90, 46, 22), 11 * s)
    vol(cv, x, y + 50 * s, 190 * s, 270 * s, B)   # abdomen / alas
    cv.ln([(x, y - 60 * s), (x, y + 180 * s)], (70, 34, 14, 200), 4 * s)
    for q in range(3): cv.ln([(x - 80 * s, y + (90 + q * 30) * s), (x + 80 * s, y + (90 + q * 30) * s)], (90, 46, 20, 90), 3 * s)
    vol(cv, x, y - 70 * s, 170 * s, 80 * s, (150, 84, 40))   # pronoto
    vol(cv, x, y - 140 * s, 150 * s, 120 * s, (110, 58, 28))   # cabeza
    eyes(cv, x, y - 150 * s, 24 * s, 34 * s, a, look)
    if brows:
        for sx in (-1, 1): cv.ln([(x + sx * 58 * s, y - (184 + 8 * brows * sx * 0) * s), (x + sx * 14 * s, y - (182 - 10 * brows) * s)], OUT, 6 * s)
    mouth(cv, x, y - 104 * s, 18 * s, mood)
def scorpion(cv, x, y, s, a, mood='smile', frozen=0.0, look=(0, 0)):
    B = (206, 150, 70) if frozen < .5 else mixc((206, 150, 70), (170, 210, 235), frozen)
    an = a * (1 - frozen)
    seg = [(x + math.sin(an * 2 + i * .5) * 6 * s * i, y - (40 + i * 60) * s + (i ** 2) * 6 * s) for i in range(6)]
    seg = [(x + (math.sin(an * 2) * 8 + i * 14) * s, y - (60 + i * 58) * s + i * i * 9 * s) for i in range(6)]
    for i, p in enumerate(seg):   # cola detrás
        r_ = (48 - i * 5) * s; vol(cv, p[0], p[1], r_ * 2, r_ * 1.8, dk(B, .9))
    tx, ty = seg[-1][0] + 50 * s, seg[-1][1] + 40 * s
    cv.poly([(seg[-1][0], seg[-1][1] - 20 * s), (tx + 40 * s, ty - 10 * s), (tx + 10 * s, ty + 40 * s)], (60, 30, 20), )
    for side in (-1, 1):   # patas
        for j in range(4):
            yy = 30 + j * 34; sw = math.sin(an * 8 + j + side) * 6
            seglegs(cv, [(x + side * 70 * s, y + yy * s), (x + side * (150 + j * 6) * s, y + (yy - 30 + sw) * s), (x + side * (200 + j * 10) * s, y + (yy + 60) * s)], dk(B, .8), 9 * s)
    for side in (-1, 1):   # pinzas
        sn = math.sin(an * 4 + side) * .3 * (1 - frozen)
        e = (x + side * 150 * s, y - 20 * s); w_ = (x + side * 230 * s, y - 130 * s)
        seglegs(cv, [(x + side * 60 * s, y), e, w_], B, 22 * s)
        vol(cv, w_[0] + side * 10 * s, w_[1] - 40 * s, 90 * s, 110 * s, B)
        cv.poly([(w_[0] + side * 30 * s, w_[1] - 80 * s), (w_[0] + side * (70 + 20 * sn) * s, w_[1] - 170 * s), (w_[0] + side * 10 * s, w_[1] - 110 * s)], B)
        cv.poly([(w_[0] - side * 10 * s, w_[1] - 80 * s), (w_[0] - side * (20 + 20 * sn) * s, w_[1] - 160 * s), (w_[0] + side * 10 * s, w_[1] - 100 * s)], dk(B, .85))
    vol(cv, x, y + 60 * s, 180 * s, 200 * s, B)
    for q in range(4): cv.ln([(x - 70 * s, y + (20 + q * 36) * s), (x + 70 * s, y + (20 + q * 36) * s)], dk(B, .7) + (160,), 3 * s)
    vol(cv, x, y - 30 * s, 160 * s, 110 * s, lt(B, .1))
    eyes(cv, x, y - 40 * s, 22 * s, 32 * s, a, look, blink=frozen < .5)
    if frozen > .5: lids(cv, x, y - 40 * s, 22 * s, 32 * s, .6, lt(B, .1))
    mouth(cv, x, y + 2 * s, 16 * s, mood)
def croc(cv, x, y, s, a, mood='grin', open_=0.0, look=(0, 0), lid=0.0):
    G = (78, 128, 62); G2 = (110, 160, 80)
    o = open_ * 60 * s
    vol(cv, x, y + 70 * s, 480 * s, 200 * s, dk(G, .85))    # cuerpo
    for i in range(7): cv.poly([(x - 180 * s + i * 60 * s, y - 10 * s), (x - 155 * s + i * 60 * s, y - 50 * s), (x - 130 * s + i * 60 * s, y - 10 * s)], dk(G, .7))
    # mandíbula inferior
    cv.poly([(x - 170 * s, y + 20 * s), (x + 170 * s, y + 20 * s), (x + 120 * s, y + (140 * s + o)), (x - 120 * s, y + (140 * s + o))], dk(G, .8))
    if open_ > .05:
        cv.poly([(x - 150 * s, y + 30 * s), (x + 150 * s, y + 30 * s), (x + 110 * s, y + 120 * s + o * .9), (x - 110 * s, y + 120 * s + o * .9)], (170, 60, 70))
    for i in range(9):  # dientes
        tx = x - 140 * s + i * 35 * s; cv.poly([(tx - 10 * s, y + 40 * s), (tx + 10 * s, y + 40 * s), (tx, y + 70 * s)], (250, 248, 236))
        cv.poly([(tx + 7 * s, y + 110 * s + o), (tx + 25 * s, y + 110 * s + o), (tx + 16 * s, y + 80 * s + o)], (250, 248, 236))
    # hocico superior (ancho, de frente)
    cv.poly([(x - 190 * s, y - 80 * s), (x + 190 * s, y - 80 * s), (x + 165 * s, y + 45 * s), (x - 165 * s, y + 45 * s)], G, OUT) if False else None
    vol(cv, x, y - 20 * s, 380 * s, 150 * s, G)
    for side in (-1, 1): vol(cv, x + side * 50 * s, y - 70 * s, 70 * s, 46 * s, G2); cv.ell(x + side * 50 * s - 12 * s, y - 78 * s, x + side * 50 * s + 12 * s, y - 64 * s, (30, 40, 24))
    for i in range(14): r_ = random.Random(i); px = x + r_.uniform(-150, 150) * s; py = y + r_.uniform(-50, 30) * s; cv.ell(px - 6 * s, py - 4 * s, px + 6 * s, py + 4 * s, dk(G, .8) + (150,))
    # ojos saltones arriba
    for side in (-1, 1): vol(cv, x + side * 110 * s, y - 140 * s, 110 * s, 100 * s, G2)
    eyes(cv, x, y - 140 * s, 30 * s, 110 * s, a, look, col=(40, 30, 10))
    for side in (-1, 1):
        cv.ell(x + side * 110 * s - 7 * s, y - 165 * s, x + side * 110 * s + 7 * s, y - 115 * s, (20, 20, 10))
    lids(cv, x, y - 140 * s, 30 * s, 110 * s, lid, G2)
def tardigrade(cv, x, y, s, a, tun=0.0, mood='o', look=(0, 0), wave=0.0, col=(214, 176, 132)):
    k = tun; c = mixc(col, (150, 112, 74), k * .6)
    sq = 1 - .3 * k
    for side in (-1, 1):   # 4 pares de patitas
        for j in range(4):
            ln_ = 70 * s * (1 - .9 * k)
            if ln_ < 6: continue
            yy = y + (-70 + j * 62) * s * sq; sw = math.sin(a * 6 + j + side) * 8 * s * (1 - k)
            if wave and j == 0: sw -= wave * (20 + 30 * math.sin(a * 9)) * s
            bx = x + side * 110 * s * (1 - .2 * k); ex = bx + side * ln_ * .9; ey = yy + ln_ * .45 + sw
            vol(cv, (bx + ex) / 2, (yy + ey) / 2, 70 * s * (1 - .5 * k) + ln_ * .8, 60 * s * (1 - .5 * k), dk(c, .92))
            for q in range(4):
                cx = ex + side * 12 * s + (q - 1.5) * 9 * s; cv.ln([(cx, ey + 12 * s), (cx + side * 12 * s, ey + 34 * s * (1 - k))], (60, 40, 30), 4 * s)
    vol(cv, x, y, 260 * s * (1 - .05 * k), 360 * s * sq, c)
    for q in range(5):
        yy = y + (-120 + q * 60) * s * sq; cv.ln([(x - 110 * s, yy), (x - 40 * s, yy + 10 * s), (x + 40 * s, yy + 10 * s), (x + 110 * s, yy)], dk(c, .8) + (110,), 4 * s)
    hy = y - 150 * s * sq
    vol(cv, x, hy, 200 * s, 160 * s * (1 - .2 * k), lt(c, .08))
    if k < .7:
        eyes(cv, x, hy - 15 * s, 16 * s, 44 * s, a, look)
        if k > .2: lids(cv, x, hy - 15 * s, 16 * s, 44 * s, (k - .2) * 2, lt(c, .08))
    else:
        for sx in (-1, 1): cv.ln([(x + sx * 44 * s - 14 * s, hy - 12 * s), (x + sx * 44 * s, hy - 6 * s), (x + sx * 44 * s + 14 * s, hy - 12 * s)], OUT, 4 * s)
    if mood == 'o': cv.ell(x - 18 * s, hy + 28 * s, x + 18 * s, hy + 62 * s, (200, 110, 120), OUT, 3 * s); cv.ell(x - 8 * s, hy + 38 * s, x + 8 * s, hy + 54 * s, (90, 30, 40))
    else: mouth(cv, x, hy + 40 * s, 20 * s, mood)
    cv.ell(x - 70 * s, hy + 10 * s, x - 40 * s, hy + 30 * s, (255, 150, 150, 90)); cv.ell(x + 40 * s, hy + 10 * s, x + 70 * s, hy + 30 * s, (255, 150, 150, 90))
def worm(cv, x, y, L, a, col=(240, 150, 160), w=10, amp=14, freq=3, wake=1.0):
    pts = [(x + t * L - L / 2, y + math.sin(t * freq * TAU + a * 6 * wake) * amp * wake) for t in np.linspace(0, 1, 18)]
    cv.ln(pts, OUT, w + 4); cv.ln(pts, col, w); cv.ln(pts, lt(col, .4) + (160,), max(2, w * .3))
    cv.ell(pts[-1][0] - 2, pts[-1][1] - 5, pts[-1][0] + 2, pts[-1][1] - 1, OUT)
def trefoil(cv, x, y, r, col=(255, 210, 40), rot=0.0, bg=(20, 20, 20)):
    cv.ell(x - r, y - r, x + r, y + r, col, OUT, 4)
    for i in range(3):
        a0 = rot + i * TAU / 3 - math.pi / 2
        pts = [(x, y)] + [(x + math.cos(t) * r * .85, y + math.sin(t) * r * .85) for t in np.linspace(a0 - .52, a0 + .52, 12)]
        pts2 = [(x + math.cos(t) * r * .24, y + math.sin(t) * r * .24) for t in np.linspace(a0 + .52, a0 - .52, 8)]
        cv.poly(pts[1:] + pts2, bg)
    cv.ell(x - r * .16, y - r * .16, x + r * .16, y + r * .16, bg)
def satellite(cv, x, y, s, a):
    for side in (-1, 1):
        x0 = x + side * 60 * s; x1 = x + side * 260 * s; cv.ln([(x + side * 40 * s, y), (x0, y)], (180, 180, 190), 6 * s)
        cv.rr(min(x0, x1), y - 50 * s, max(x0, x1), y + 50 * s, 4, (30, 60, 130), (180, 200, 230), 3)
        for q in range(1, 5): xx = x0 + (x1 - x0) * q / 5; cv.ln([(xx, y - 50 * s), (xx, y + 50 * s)], (120, 150, 210), 2)
    cv.rr(x - 60 * s, y - 70 * s, x + 60 * s, y + 70 * s, 10 * s, (210, 180, 90), OUT, 3); cv.ln([(x, y - 70 * s), (x, y - 120 * s)], (200, 200, 210), 4 * s); cv.ell(x - 14 * s, y - 134 * s, x + 14 * s, y - 106 * s, (230, 230, 240), OUT, 2)
def asteroid(cv, x, y, r, a, trail=True):
    if trail:
        for q in range(24):
            k_ = q / 24; px, py = x + k_ * r * 4, y - k_ * r * 6; rr = r * (1 - k_) * 1.1
            cv.ell(px - rr, py - rr, px + rr, py + rr, (255, int(210 - 130 * k_), 80, int(190 * (1 - k_))))
    gdot(cv, x, y, r * 2.6, (255, 190, 110), 170)
    cv.ell(x - r, y - r, x + r, y + r, (96, 78, 66), (255, 200, 120), 3)
    for dx, dy, rr in ((-.3, -.2, .25), (.3, .25, .2), (.1, -.45, .14)): cv.ell(x + dx * r - rr * r, y + dy * r - rr * r, x + dx * r + rr * r, y + dy * r + rr * r, (70, 56, 48))

# ======================= fondos =======================
def bg_swamp(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((20, 40, 50), (40, 70, 60), 1.0); a_ += spot(360, 520, 700)[..., None] * np.array((60, 50, 20)); im = up(a_); c = sub_cv(im)
        r = random.Random(3)
        for i in range(9):
            x0 = r.uniform(-50, 770); h = r.uniform(300, 600); c.rr(x0 - 14, 860 - h, x0 + 14, 870, 6, (30, 44, 30))
            for j in range(6): ang = r.uniform(-2.6, -.5); c.ln([(x0, 860 - h), (x0 + math.cos(ang) * 120, 860 - h + math.sin(ang) * 60 + 60)], (40, 80, 40), 10)
        c.rr(-10, 860, 730, 1290, 0, (24, 60, 58))
        for j in range(16): y = 880 + j * 26; c.ln([(r.uniform(-50, 300), y), (r.uniform(400, 780), y)], (70, 120, 110, 90), 3)
        return im
    paste_bg(cv, cached('zswamp', mk))
def bg_desert(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((10, 14, 40), (70, 46, 60), 1.0); im = up(a_); c = sub_cv(im); r = random.Random(5)
        for i in range(120): x, y = r.uniform(0, 720), r.uniform(0, 800); b = r.uniform(80, 230); c.ell(x - 1.5, y - 1.5, x + 1.5, y + 1.5, (255, 255, 255, int(b)))
        c.ell(520, 150, 640, 270, (240, 240, 225), None); gdot(c, 580, 210, 140, (220, 220, 255), 70)
        c.poly([(-10, 900), (200, 820), (420, 880), (730, 800), (730, 1290), (-10, 1290)], (110, 76, 60)); c.poly([(-10, 1000), (300, 960), (730, 1020), (730, 1290), (-10, 1290)], (140, 98, 72))
        return im
    paste_bg(cv, cached('zdesert', mk))
def bg_ruin(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((30, 26, 30), (70, 50, 40), 1.0); im = up(a_); c = sub_cv(im); r = random.Random(9)
        x = -20
        while x < 740:
            w = r.uniform(60, 130); h = r.uniform(250, 600); c.poly([(x, 980), (x, 980 - h), (x + w * .5, 980 - h + r.uniform(0, 80)), (x + w, 980 - h * r.uniform(.6, .9)), (x + w, 980)], (44, 40, 44))
            for wy in range(int(980 - h + 40), 960, 50):
                for wx in range(int(x + 12), int(x + w - 14), 30): c.rr(wx, wy, wx + 14, wy + 22, 1, (20, 18, 20))
            x += w + 6
        c.rr(-10, 970, 730, 1290, 0, (50, 44, 40))
        return im
    paste_bg(cv, cached('zruin', mk))
def bg_cityn(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((14, 18, 44), (40, 40, 70), 1.0); im = up(a_); c = sub_cv(im); r = random.Random(4)
        x = -20
        while x < 740:
            w = r.uniform(70, 140); h = r.uniform(250, 620); c.rr(x, 980 - h, x + w, 980, 2, (30, 34, 56))
            for wy in range(int(980 - h + 30), 960, 44):
                for wx in range(int(x + 12), int(x + w - 14), 28):
                    if r.random() < .55: c.rr(wx, wy, wx + 14, wy + 22, 1, (255, 210, 120, 200))
            x += w + 8
        c.rr(-10, 970, 730, 1290, 0, (40, 40, 50))
        return im
    paste_bg(cv, cached('zcity', mk))
def bg_abyss(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((4, 30, 60), (2, 8, 18), 1.0); im = up(a_); c = sub_cv(im)
        c.poly([(-10, 1060), (180, 1000), (420, 1050), (730, 990), (730, 1290), (-10, 1290)], (24, 26, 34))
        return im
    paste_bg(cv, cached('zabyss', mk))
    r = random.Random(4)
    for i in range(40): x, y = r.uniform(0, 720), (r.uniform(0, 1280) - lt_ * 18) % 1300; cv.ell(x - 2, y - 2, x + 2, y + 2, (160, 220, 255, 110))
kit.BG.update({'zswamp': bg_swamp, 'zdesert': bg_desert, 'zruin': bg_ruin, 'zcity': bg_cityn, 'zabyss': bg_abyss})

# ======================= escenas =======================
@elem
def e_zhook(cv, x, y, s, a, **k):
    oro.E['meteor'](cv, x, y, s, a + .2) if False else None
    ex, ey, er = 360, 1900, 1050
    globe(cv, ex, ey, er, 1.0, dots=0, seed=2)
    t = clamp01(a / 3.4); mx, my = 640 - t * 280, 560 + t * 380
    asteroid(cv, mx, my, 46 + 14 * t, a)
    for i, (px, sp) in enumerate(((150, .9), (360, 1.0), (570, 1.1))):
        pass
    if a > 3.4:
        f = math.exp(-(a - 3.4) * 2.5); gdot(cv, 340, 820, 520, (255, 230, 170), int(255 * f))
    stxt(cv, 360, 395, '¿QUIÉN SOBREVIVIRÍA', 46, GD); stxt(cv, 360, 452, 'AL FIN DEL MUNDO?', 46, WHT)
@elem
def e_zlineup(cv, x, y, s, a, **k):
    labels = ('?', '?', '?', '?')
    for i in range(4):
        cx = 112 + i * 165; cy = 820; k_ = pop(a, .15 * i)
        if k_ <= 0: continue
        w = 70 * min(k_, 1.1); cv.rr(cx - w, cy - w * 2, cx + w, cy + w * 2, 14, (24, 30, 50, 230), GD, 4)
        txf(cv, cx, cy, '?', int(120 * min(k_, 1.1)) + 2, GD)
    for i in range(4):
        cx = 112 + i * 165; k_ = seg01(a, 1.0 + i * .15, 1.4 + i * .15)
        if k_ > 0: txf(cv, cx, 1000, ('CUCARACHA', 'ESCORPIÓN', 'COCODRILO', '???')[i], 21, (255, 255, 255, int(255 * k_)))
@elem
def e_zroach(cv, x, y, s, a, **k):
    gdot(cv, 360, 800, 420, (255, 210, 40), int(60 + 40 * math.sin(a * 3)))
    trefoil(cv, 360, 760, 250, (255, 200, 40, 70), a * .3, (0, 0, 0, 0)) if False else None
    for i in range(3): r_ = 260 + ((a * 90 + i * 100) % 300); cv.ell(360 - r_, 800 - r_, 360 + r_, 800 + r_, None, (255, 210, 40, int(140 * (1 - (r_ - 260) / 300))), 4)
    roach(cv, 360, 880, 1.25, a, 'smile', 0, (0, 0))
    trefoil(cv, 600, 520, 56, (255, 210, 40), a * .6)
@elem
def e_zbars(cv, x, y, s, a, **k):
    base = 1060
    k1 = seg01(a, .2, .8); k2 = seg01(a, .6, 2.0)
    cv.rr(150, base - 50 * k1, 290, base, 6, (120, 170, 230), OUT, 3); cv.rr(430, base - 400 * k2, 570, base, 6, (255, 200, 60), OUT, 3)
    bighead(cv, 220, base - 50 * k1 - 90, 6, STU[1], a, 'o', (1, 0), -1)
    roach(cv, 500, base - 400 * k2 - 120, .45, a, 'smile')
    txf(cv, 220, base + 34, 'PERSONA', 24, WHT); txf(cv, 500, base + 34, 'CUCARACHA', 24, GD)
    if a > 2.0: stxt(cv, 250, 700, '×10', int(64 * min(pop(a, 2.0), 1.1)) + 2, GD)
@elem
def e_zfast(cv, x, y, s, a, **k):
    cv.ell(160, 1010, 560, 1110, (230, 230, 236), OUT, 4); cv.ell(210, 1030, 510, 1090, (200, 200, 210))
    roach(cv, 360, 880, 1.0, a, 'smile', look=(0, 1))
@elem
def e_zcity(cv, x, y, s, a, **k):
    # cubo de basura con la cucaracha feliz
    cv.rr(140, 720, 400, 1040, 16, (70, 90, 80), OUT, 4); cv.rr(124, 690, 416, 740, 10, (90, 110, 100), OUT, 4)
    for i, (px, py, c) in enumerate(((180, 690, (200, 60, 60)), (260, 680, (230, 200, 80)), (340, 690, (120, 180, 90)))): cv.ell(px - 30, py - 26, px + 30, py + 10, c, OUT, 3)
    gdot(cv, 560, 760, 160, (255, 170, 80), 80)
    roach(cv, 520, 900, .8, a, 'smile', look=(-1, 0))
    for i in range(3): r_ = random.Random(i); px = 560 + math.sin(a * 2 + i) * 30; py = 700 - ((a * 40 + i * 60) % 180); cv.ln([(px, py), (px + 10, py - 20), (px, py - 40)], (255, 170, 80, 150), 4)
@elem
def e_zruin(cv, x, y, s, a, **k):
    roach(cv, 360, 900, .95, a, 'sad', look=(0, 1), brows=1)
    r = random.Random(2)
    for i in range(40): px = (r.uniform(0, 720) + a * 20) % 720; py = (r.uniform(0, 1280) + a * r.uniform(40, 90)) % 1280; cv.ell(px - 3, py - 3, px + 3, py + 3, (220, 220, 230, 160))
@elem
def e_zscorp(cv, x, y, s, a, **k):
    melt = seg01(a, 2.4, 3.4)
    scorpion(cv, 360, 900, 1.15, a if melt > .5 else 0, 'smile' if melt > .5 else 'sad', frozen=1 - melt)
    if melt < 1:
        al = int(200 * (1 - melt)); cv.rr(110, 520, 610, 1120, 30, (170, 220, 250, int(al * .55)), (230, 250, 255, al), 4)
        cv.ln([(160, 560), (240, 700)], (255, 255, 255, al), 6); cv.ln([(520, 600), (580, 760)], (255, 255, 255, al), 4)
        if melt > 0:
            r = random.Random(3)
            for i in range(10): px = r.uniform(150, 570); py = 1120 + (a * 200 + r.uniform(0, 100)) % 120; cv.ell(px - 6, py - 8, px + 6, py + 8, (170, 220, 250, al))
@elem
def e_zcroc(cv, x, y, s, a, **k):
    croc(cv, 360, 900, 1.25, a, 'grin', open_=.5 + .5 * math.sin(a * 1.5) if a < 1.6 else .2)
    cv.rr(-10, 1010, 730, 1290, 0, (24, 60, 58, 220))
    for j in range(5): cv.ln([(80 + j * 120 + math.sin(a * 2 + j) * 20, 1030 + j * 14), (160 + j * 120 + math.sin(a * 2 + j) * 20, 1030 + j * 14)], (140, 200, 190, 140), 3)
@elem
def e_zdino(cv, x, y, s, a, **k):
    asteroid(cv, 620 - a * 40, 200 + a * 70, 40, a)
    croc(cv, 360, 900, 1.0, a, 'grin', 0, (0, -1))
    cv.rr(-10, 1010, 730, 1290, 0, (24, 60, 58, 220))
@elem
def e_zsave(cv, x, y, s, a, **k):
    croc(cv, 360, 940, 1.0, a, 'smile', 0, (0, 0), lid=.45)
    cv.rr(-10, 1050, 730, 1290, 0, (24, 60, 58, 230))
    bx, by = 360, 560; cv.rr(bx - 110, by - 50, bx + 90, by + 50, 10, (20, 24, 30, 220), WHT, 4); cv.rr(bx + 90, by - 20, bx + 106, by + 20, 4, WHT)
    lvl = .2 + .05 * math.sin(a * 3); cv.rr(bx - 100, by - 40, bx - 100 + 180 * lvl, by + 40, 6, GR)
@elem
def e_zvent(cv, x, y, s, a, **k):
    # chimenea hidrotermal con humo negro, gusanos tubícolas y bacterias
    cv.poly([(250, 1080), (300, 700), (340, 660), (380, 700), (420, 1080)], (50, 44, 44)); cv.poly([(290, 1080), (320, 760), (350, 760), (380, 1080)], (70, 60, 58))
    r = random.Random(4)
    for i in range(16):
        ph = (a * .35 + i / 16) % 1; py = 660 - ph * 520; px = 340 + math.sin(ph * 6 + i) * 40 * ph; rr = 30 + ph * 90
        cv.ell(px - rr, py - rr, px + rr, py + rr, (20, 18, 22, int(200 * (1 - ph))))
    gdot(cv, 340, 680, 100, (255, 140, 60), 120)
    for i in range(14):
        bx = 90 + i * 42 + (180 if i > 6 else 0) - (0 if i > 6 else 0); bx = (60 + i * 46) if i < 5 else (430 + (i - 5) * 30); h = r.uniform(120, 260); sw = math.sin(a * 2 + i) * 8
        cv.ln([(bx, 1090), (bx + sw, 1090 - h)], (240, 236, 220), 12); cv.ell(bx + sw - 16, 1090 - h - 26, bx + sw + 16, 1090 - h + 8, (230, 50, 60), OUT, 2)
    eyes(cv, 520, 820, 14, 20, a) if False else None
    for i in range(14):
        px = 100 + (i * 47) % 520 + math.sin(a + i) * 10; py = 1150 + (i % 3) * 30; bacterium(cv, px, py, 14, a + i, (120, 230, 170), 255)
@elem
def e_zdark(cv, x, y, s, a, **k):
    k_ = seg01(a, 0, 1.5)
    cv.rr(-10, -10, 730, 640, 0, (60, 40, 30, int(200 * k_)))
    r = random.Random(7)
    for i in range(50): px = (r.uniform(0, 720) + a * 10) % 720; py = (r.uniform(0, 600) + a * 30) % 620; cv.ell(px - 3, py - 3, px + 3, py + 3, (120, 110, 100, int(160 * k_)))
    cv.ln([(-10, 640), (730, 640)], (200, 220, 255, 120), 3)
@elem
def e_zmicro(cv, x, y, s, a, **k):
    r = 300; cx, cy = 360, 820
    cv.ell(cx - r - 30, cy - r - 30, cx + r + 30, cy + r + 30, (40, 44, 54), OUT, 6); cv.ell(cx - r, cy - r, cx + r, cy + r, (14, 40, 44))
    gdot(cv, cx, cy, r, (60, 160, 150), 90)
    tardigrade(cv, cx, cy + 40, .8 * min(pop(a, 0, .5), 1.05) + .001, a, 0, 'o', (0, 0), wave=1.0 if a > 3.0 else 0)
    if a > 2.0:
        k_ = seg01(a, 2.0, 2.5); cv.ln([(170, 1180), (170 + 380 * k_, 1180)], GD, 5); cv.ln([(170, 1166), (170, 1194)], GD, 5)
        if k_ > .95: cv.ln([(550, 1166), (550, 1194)], GD, 5); txf(cv, 360, 1220, '< 1 mm', 30, GD)
@elem
def e_ztun(cv, x, y, s, a, **k):
    k_ = seg01(a, 1.2, 2.8)
    tardigrade(cv, 360, 860, .95, a, k_, 'o' if k_ < .5 else 'smile')
    if k_ > .95: pill(cv, 360, 1180, 'MODO "BARRILITO"', GD, 26)
    r = random.Random(4)
    for i in range(12):
        ph = (a * .8 + r.random()) % 1; px = 360 + r.uniform(-200, 200); py = 860 - ph * 300
        if k_ < .9: cv.ell(px - 8, py - 12, px + 8, py + 8, (120, 200, 255, int(200 * (1 - ph) * (1 - k_))))
@elem
def e_ztemps(cv, x, y, s, a, **k):
    cv.rr(-10, -10, 365, 1290, 0, (30, 90, 160, 160)); cv.rr(355, -10, 730, 1290, 0, (190, 60, 20, 150))
    for i in range(20): r_ = random.Random(i); px = r_.uniform(10, 340); py = (r_.uniform(0, 1280) + a * 60) % 1280; cv.ell(px - 3, py - 3, px + 3, py + 3, (255, 255, 255, 180))
    tardigrade(cv, 360, 860, .8, a, 1.0, 'smile')
    if a > 1.6: stxt(cv, 180, 520, '-272 °C', int(46 * min(pop(a, 1.6), 1.1)) + 2, ICE)
    if a > 3.0: stxt(cv, 540, 520, '+100 °C', int(46 * min(pop(a, 3.0), 1.1)) + 2, (255, 180, 90))
@elem
def e_zrad(cv, x, y, s, a, **k):
    base = 1080; k1 = seg01(a, .1, .6); k2 = seg01(a, .4, 1.8)
    cv.rr(130, base - 20 * k1, 270, base, 4, (120, 170, 230), OUT, 3); cv.rr(430, base - 420 * k2, 590, base, 6, GR, OUT, 3)
    bighead(cv, 200, base - 20 * k1 - 90, 6, STU[2], a, 'o', (1, -1), -1)
    tardigrade(cv, 510, base - 420 * k2 - 110, .38, a, 0, 'smile')
    txf(cv, 200, base + 34, 'PERSONA', 24, WHT); txf(cv, 510, base + 34, 'TARDÍGRADO', 24, GR)
    trefoil(cv, 200, 760, 50, (255, 210, 40), a * .6)
@elem
def e_zsat(cv, x, y, s, a, **k):
    globe(cv, 360, 1500, 560, a + 3, dots=0, seed=2)
    sx, sy = 360 + math.sin(a * .4) * 40, 700 + math.cos(a * .6) * 14
    satellite(cv, sx, sy, 1.0, a)
    for i, dx in enumerate((-30, 0, 30)): tardigrade(cv, sx + dx, sy + 105, .1, a + i, 1.0, 'smile')
    cv.ell(sx - 70, sy + 70, sx + 70, sy + 140, None, GD, 3)
@elem
def e_zboil(cv, x, y, s, a, **k):
    cv.rr(-10, 760, 730, 1290, 0, (30, 70, 110))
    pts = [(x_, 760 + math.sin(x_ * .02 + a * 4) * 16) for x_ in range(-10, 740, 20)]
    cv.poly(pts + [(730, 1290), (-10, 1290)], (40, 90, 140))
    r = random.Random(3)
    for i in range(40):
        ph = (a * 1.2 + r.random()) % 1; px = r.uniform(0, 720); py = 1250 - ph * 480; rr = 6 + ph * 14
        cv.ell(px - rr, py - rr, px + rr, py + rr, None, (220, 240, 255, int(220 * (1 - ph * .5))), 3)
    for i in range(14):
        ph = (a * .4 + r.random()) % 1; px = r.uniform(0, 720) + math.sin(a + i) * 20; py = 740 - ph * 500; rr = 40 + ph * 80
        cv.ell(px - rr, py - rr * .7, px + rr, py + rr * .7, (230, 230, 240, int(90 * (1 - ph))))
    tardigrade(cv, 360, 1110, .35, a, 1.0, 'o')
@elem
def e_znova(cv, x, y, s, a, **k):
    k_ = seg01(a, 0, 1.2)
    gdot(cv, 360, 700, 200 + 500 * k_, (255, 230, 180), int(220 * (1 - .4 * k_)))
    for i in range(24):
        ang = i / 24 * TAU + .1; L = (120 + 520 * k_) * (1 + .3 * math.sin(i * 3)); cv.ln([(360, 700), (360 + math.cos(ang) * L, 700 + math.sin(ang) * L)], (255, 200, 140, int(200 * (1 - k_ * .5))), 5)
    cv.ell(360 - 60, 700 - 60, 360 + 60, 700 + 60, (255, 255, 240))
    globe(cv, 360, 1250, 140, a, dots=0, seed=2)
@elem
def e_zice(cv, x, y, s, a, **k):
    melt = seg01(a, 4.2, 5.4)
    cv.rr(110, 560, 610, 1120, 30, (170, 220, 250, int(150 * (1 - melt) + 30)), (230, 250, 255, int(220 * (1 - melt) + 30)), 4)
    for i, (px, py, L) in enumerate(((260, 700, 160), (440, 800, 140), (300, 940, 180), (470, 1030, 120))):
        worm(cv, px, py, L, a + i, wake=melt * (1 if melt > .2 else 0) + .001, amp=14)
    if melt < .9:
        cv.ln([(160, 600), (230, 720)], (255, 255, 255, int(200 * (1 - melt))), 6); cv.ln([(520, 620), (570, 760)], (255, 255, 255, int(200 * (1 - melt))), 4)
@elem
def e_zfinal(cv, x, y, s, a, **k):
    roach(cv, 140, 1060, .42, a, 'smile', look=(1, 0))
    scorpion(cv, 590, 1060, .42, a, 'smile', look=(-1, 0))
    croc(cv, 360, 1120, .55, a, 'grin')
    for i in range(3): worm(cv, 160 + i * 200, 1220, 90, a + i, (240, 150, 160), 8, 8)
    tardigrade(cv, 360, 780, .85, a, 0, 'smile', wave=1.0)
@elem
def e_zcrown(cv, x, y, s, a, **k):
    gdot(cv, 360, 820, 360, (255, 220, 140), 90)
    tardigrade(cv, 360, 880, 1.05, a, 0, 'smile', wave=1.0)
    cy = 640 + math.sin(a * 2) * 6
    cv.poly([(270, cy), (270, cy - 80), (315, cy - 40), (360, cy - 100), (405, cy - 40), (450, cy - 80), (450, cy)], GD); cv.ln([(270, cy), (270, cy - 80), (315, cy - 40), (360, cy - 100), (405, cy - 40), (450, cy - 80), (450, cy), (270, cy)], OUT, 4)
    for px in (315, 360, 405): cv.ell(px - 9, cy - 30, px + 9, cy - 12, RD)

SEG = [
[Sh('space', [I('zhook', 360, 640, 1.0, pop=0)], ('vig',), PUSH, punch=.06),
 Sh('night', [I('zlineup', 360, 640, 1.0, pop=0), I('chip', 360, 1150, text='EL GANADOR TE VA A SORPRENDER', col=GD, t='ganador')], ('vig',), FLAT, tr='flash', at='Pero', shake=.3)],
[Sh('night', [I('zroach', 360, 640, 1.0, pop=0), I('chip', 360, 1200, text='LA CUCARACHA', col=GD, t=0.1)], ('vig',), PUSH),
 Sh('night', [I('zbars', 360, 640, 1.0, pop=0), I('chip', 360, 1200, text='RADIACIÓN QUE AGUANTA', col=GD, t=0.1)], ('vig',), FLAT, tr='whip', at='diez'),
 Sh('night', [I('zfast', 360, 640, 1.0, pop=0), I('counter', 360, 1200, .62, to=30, dur=.8, pre='', post=' DÍAS', sub='SIN COMER', col=GD, t='mes')], ('vig',), PUSH, tr='whip', at='puede')],
[Sh('zcity', [I('zcity', 360, 640, 1.0, pop=0), I('chip', 360, 1180, text='VIVE DE NOSOTROS', col=OR, t='basura')], ('vig',), PUSH),
 Sh('zruin', [I('zruin', 360, 640, 1.0, pop=0), I('stamp', 360, 1180, text='SIN CIUDADES, PEOR', size=34, col=RD, t='ciudades')], ('vig',), PULL, tr='whip', at='Sin')],
[Sh('zdesert', [I('zscorp', 360, 640, 1.0, pop=0), I('chip', 360, 1220, text='CONGELADO… Y REVIVE', col=ICE, t='congelado'), I('chip', 360, 470, text='1 AÑO SIN COMER', col=GD, t='año')], ('vig',), PUSH)],
[Sh('zswamp', [I('zdino', 360, 640, 1.0, pop=0), I('counter', 360, 470, .62, to=66, dur=.8, post=' M DE AÑOS', sub='SOBREVIVIÓ AL ASTEROIDE', col=GD, t='sesenta')], ('vig',), PUSH, punch=.05),
 Sh('zswamp', [I('zsave', 360, 640, 1.0, pop=0), I('chip', 360, 1200, text='MODO AHORRO DE ENERGÍA', col=GR, t='gastando')], ('vig',), PUSH, tr='whip', at='gastando')],
[Sh('zabyss', [I('zvent', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='FUENTES HIDROTERMALES', col=OR, t='hidrotermales')], ('vig',), PUSH),
 Sh('zabyss', [I('zvent', 360, 640, 1.0, pop=0), I('zdark', 360, 640, 1.0, pop=0), I('chip', 360, 1240, text='NO NECESITAN EL SOL', col=GD, t='Aunque')], ('vig',), PULL, tr='whip', at='Aunque')],
[Sh('micro', [I('zmicro', 360, 640, 1.0, pop=0), I('stamp', 360, 470, text='TARDÍGRADO', size=58, col=GD, t='tardígrado')], ('vig',), PUSH, punch=.08)],
[Sh('micro', [I('ztun', 360, 640, 1.0, pop=0)], ('vig',), PUSH),
 Sh('night', [I('ztemps', 360, 640, 1.0, pop=0)], (), FLAT, tr='whip', at='Así')],
[Sh('night', [I('zrad', 360, 640, 1.0, pop=0), I('chip', 360, 1200, text='CIENTOS DE VECES MÁS', col=GR, t='cientos')], ('vig',), FLAT),
 Sh('space', [I('zsat', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='2007 · EXPUESTOS AL ESPACIO', col=GD, t='dos'), I('chip', 360, 1200, text='¡Y SOBREVIVIERON!', col=GR, t='pegado')], ('vig',), PUSH, tr='whip', at='año')],
[Sh('night', [I('zboil', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='ESTUDIO DE OXFORD (2017)', col=CY, t=0.1), I('chip', 360, 560, text='OCÉANOS HIRVIENDO', col=OR, t='hirvieran')], ('vig',), PUSH),
 Sh('space', [I('znova', 360, 640, 1.0, pop=0), I('chip', 360, 1150, text='O UNA SUPERNOVA CERCANA', col=GD, t='supernova')], ('vig',), PUSH, tr='flash', at='una', shake=.4)],
[Sh('night', [I('zice', 360, 640, 1.0, pop=0), I('counter', 360, 1210, .62, to=40000, dur=1.0, pre='+', post=' AÑOS', sub='CONGELADOS EN SIBERIA', col=ICE, t='cuarenta'), I('chip', 360, 470, text='¡Y DESPERTARON!', col=GR, t='La')], ('vig',), PUSH)],
[Sh('zruin', [I('zfinal', 360, 640, 1.0, pop=0), I('big', 360, 460, text='NUEVOS DUEÑOS', col=GD, size=56, t='dueños')], ('vig',), PULL),
 Sh('micro', [I('zcrown', 360, 640, 1.0, pop=0), I('chip', 360, 1200, text='MUY, MUY PEQUEÑOS', col=GD, t='pequeños')], ('vig',), PUSH, tr='whip', at='Y')],
]

if __name__ == '__main__': run(SEG, KEYS)
