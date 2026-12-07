import sys; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/titanic', '/home/user/jose/serie2/monalisa', '/home/user/jose/serie2/oro']
from kit import *
import kit
_sp = importlib.util.spec_from_file_location('bmstory', '/home/user/jose/serie2/bermudas/story.py'); bm = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(bm)
from ship import gpoly, gdot
import chars as C
from chars import man, bust, shade, smooth, capsule
from gold import fbm, ingot
from PIL import ImageFont
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
RQ.FADE_IN = 0
I = bm.I; Sh = bm.Sh; ease = bm.ease; mixc = bm.mixc; pill = bm.pill
SS = R.S; TAU = 2 * math.pi
CY = (90, 220, 255); RD = (236, 60, 60); AM = (255, 196, 64); GR = (110, 230, 150); WHT = (255, 255, 255); GD = (255, 210, 90); SEP = (232, 214, 176)
OUT = (14, 10, 8)
KEYS = {'gánster', 'temido', 'asesinatos', 'policía', 'millones', 'crímenes', 'impuestos', 'capone', 'brooklyn', 'inmigrantes', 'italianos', 'pelea', 'cortes',
        'caracortada', 'prohibió', 'alcohol', 'chicago', 'negocio', 'prohibido', 'veintiséis', 'jefe', 'cervecerías', 'bares', 'apuestas', 'cien', 'dólares',
        'tarjeta', 'muebles', 'usados', 'sobornaba', 'policías', 'jueces', 'políticos', 'catorce', 'febrero', 'garaje', 'fusilaron', 'siete', 'masacre', 'valentín',
        'florida', 'nadie', 'enemigo', 'público', 'dinero', 'condenaron', 'evasión', 'once', 'alcatraz', 'sífilis', 'murió', 'niño', 'rey', 'derrotado', 'contador'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.14, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5); DEEP = (1.0, 1.22, .5, .5, .5, .5)
FSERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
FSERR = '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
FSERI = '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FMONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
_FT = {}
def fnt(path, sz):
    k = (path, int(sz))
    if k not in _FT: _FT[k] = ImageFont.truetype(path, max(2, int(sz)))
    return _FT[k]
def txf(cv, x, y, t, sz, col, path=FB, anchor='mm'): cv.d.text(cv.P(x, y), t, font=fnt(path, sz * SS), fill=col, anchor=anchor)
def clamp01(v): return max(0.0, min(1.0, v))
def seg01(a, t0, t1): return ease(clamp01((a - t0) / max(t1 - t0, 1e-3)))
def pop(a, t0, d=.35):
    k = clamp01((a - t0) / d); return 0 if k <= 0 else (1 + .25 * math.sin(k * math.pi)) * k ** .5
def sparkle(cv, x, y, r, a=255, col=(255, 250, 220)):
    if r < 1: return
    gdot(cv, x, y, r * 1.6, (255, 220, 140), int(a * .5))
    for ang, L in ((0, 1.0), (math.pi / 2, 1.0), (math.pi / 4, .45), (3 * math.pi / 4, .45)):
        dx, dy = math.cos(ang) * r * 2.4 * L, math.sin(ang) * r * 2.4 * L
        cv.poly([(x - dx, y - dy), (x - dy * .06, y + dx * .06), (x + dx, y + dy), (x + dy * .06, y - dx * .06)], col + (int(a),))
_BG = {}
def cached(key, fn):
    if key not in _BG: _BG[key] = fn()
    return _BG[key]
def paste_bg(cv, im): cv.im.paste(im, (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def up(a_): return Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8)).resize((720 * SS, 1280 * SS), Image.BICUBIC)
def sub_cv(im): c = Cv(); c.im = im; c.d = ImageDraw.Draw(im, 'RGBA'); return c
YY, XX = np.mgrid[:1280, :720].astype(np.float32)
def vgrad(top, bot, k=1.0):
    t = (YY / 1280) ** k; return np.array(top, np.float32) * (1 - t[..., None]) + np.array(bot, np.float32) * t[..., None]
def spot(cx, cy, rad, p=1.6): return np.clip(1 - np.hypot(XX - cx, YY - cy) / rad, 0, 1) ** p

C.KINDS.update({
    'capone':   dict(coat=(58, 62, 74), legs=(58, 62, 74), hair=(30, 24, 20), stache=None, skin=(214, 170, 134), hat='fedora', hatc=(176, 170, 160), band=(40, 34, 30), collar=True, tie=(150, 40, 40), pin=True, stout=1.25, scar=True, cigar=True, shoes=(20, 16, 14)),
    'capone_n': dict(coat=(58, 62, 74), legs=(58, 62, 74), hair=(30, 24, 20), stache=None, skin=(214, 170, 134), hat='fedora', hatc=(176, 170, 160), band=(40, 34, 30), collar=True, tie=(150, 40, 40), pin=True, stout=1.25, scar=True, shoes=(20, 16, 14)),
    'capone_y': dict(coat=(44, 42, 48), legs=(44, 42, 48), hair=(28, 22, 18), stache=None, skin=(218, 174, 138), collar=True, tie=(60, 40, 40), stout=1.1, shoes=(20, 16, 14)),
    'capone_s': dict(coat=(44, 42, 48), legs=(44, 42, 48), hair=(28, 22, 18), stache=None, skin=(218, 174, 138), collar=True, tie=(60, 40, 40), stout=1.1, scar=True, shoes=(20, 16, 14)),
    'capone_fl': dict(coat=(236, 232, 220), legs=(236, 232, 220), hair=(30, 24, 20), stache=None, skin=(214, 170, 134), hat='fedora', hatc=(226, 206, 150), band=(40, 34, 30), collar=True, tie=(40, 80, 140), stout=1.25, scar=True, cigar=True, shoes=(240, 236, 230)),
    'inmate':   dict(coat=(112, 122, 134), legs=(80, 88, 100), hair=(96, 88, 80), stache=None, skin=(200, 166, 138), stout=1.2, scar=True, shoes=(30, 28, 26)),
    'goon':     dict(coat=(34, 32, 34), legs=(34, 32, 34), hair=(30, 24, 20), stache='thin', skin=(220, 178, 140), hat='fedora', hatc=(50, 48, 50), collar=True, tie=(30, 30, 34), shoes=(14, 12, 12)),
    'thug':     dict(coat=(70, 60, 50), legs=(50, 46, 42), hair=(40, 30, 24), stache='thick', skin=(210, 168, 130), hat='cap', shoes=(30, 24, 20)),
    'cop':      dict(coat=(30, 36, 66), legs=(30, 36, 66), hair=(50, 40, 30), stache='walrus', skin=(226, 184, 150), hat='kepi', gold=True, shoes=(12, 12, 12)),
    'judge':    dict(coat=(24, 22, 26), legs=(24, 22, 26), hair=(170, 166, 160), stache=None, skin=(226, 190, 160), smock=True, glasses=True, shoes=(12, 12, 12)),
    'pol':      dict(coat=(40, 36, 44), legs=(40, 36, 44), hair=(120, 110, 100), stache='walrus', skin=(232, 190, 160), hat='bowler', vest=(120, 100, 60), collar=True, stout=1.2, shoes=(12, 12, 12)),
    'acct':     dict(coat=(90, 84, 76), legs=(60, 58, 56), hair=(70, 60, 50), stache=None, skin=(226, 186, 150), glasses=True, collar=True, vest=(70, 66, 60), shoes=(20, 16, 14)),
    'papa':     dict(coat=(96, 76, 54), legs=(70, 60, 50), hair=(40, 30, 24), stache='thick', skin=(206, 160, 120), hat='cap', shoes=(40, 30, 24)),
    'mamma':    dict(coat=(60, 40, 44), smock=True, legs=(50, 40, 40), hair=(40, 30, 24), stache=None, skin=(214, 168, 130), shoes=(30, 24, 20)),
})

# ======================= fondos =======================
def bg_smoke(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 3, ((3, 5, 1), (8, 12, .6), (20, 30, .3)))
        a_ = vgrad((10, 8, 10), (28, 14, 12)) + (n[..., None] - .4) * np.array((50, 36, 30))
        a_ += spot(360, 600, 700)[..., None] * np.array((90, 40, 20)) + spot(80, 200, 500)[..., None] * np.array((60, 10, 10))
        return up(a_)
    paste_bg(cv, cached('smoke', mk))
    for i, (x0, col) in enumerate(((-40, (230, 30, 40)), (760, (40, 90, 240)))):   # luces de patrulla
        f = max(0, math.sin(lt * 7 + i * math.pi)) ** 2; gdot(cv, x0, 900, 520, col, int(90 * f))
def bg_street(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((214, 196, 160), (150, 128, 96)); im = up(a_); c = sub_cv(im); r = random.Random(11)
        x = -20
        while x < 760:
            w = r.uniform(130, 190); h = r.uniform(520, 760); top = 900 - h; col = r.choice([(150, 96, 70), (130, 84, 62), (166, 112, 80), (120, 90, 70)])
            gpoly(c, [(x, top), (x + w, top), (x + w, 900), (x, 900)], mixc(col, (255, 230, 200), .1), mixc(col, (0, 0, 0), .25), OUT, 2, horiz=True)
            for yy in range(int(top) + 8, 900, 9): c.ln([(x, yy), (x + w, yy)], mixc(col, (0, 0, 0), .18) + (120,), 1)
            c.rr(x - 4, top - 14, x + w + 4, top, 2, mixc(col, (0, 0, 0), .4), OUT, 1.5)
            for fy in range(int(top) + 40, 840, 96):
                for fx in range(int(x + 18), int(x + w - 30), 52):
                    c.rr(fx, fy, fx + 30, fy + 50, 2, (40, 36, 34), (230, 220, 200), 2); c.ln([(fx + 15, fy), (fx + 15, fy + 50)], (230, 220, 200), 2)
                    if r.random() < .3: c.rr(fx + 2, fy + 2, fx + 28, fy + 48, 2, (255, 210, 130, 150))
                # escalera de incendios
                c.ln([(x + 6, fy + 60), (x + w - 6, fy + 60)], (40, 34, 30), 4)
                for q in range(int(x + 10), int(x + w - 8), 8): c.ln([(q, fy + 60), (q, fy + 44)], (40, 34, 30), 1.5)
                c.ln([(x + 20, fy + 60), (x + w - 30, fy + 156)], (40, 34, 30), 3)
            x += w + 2
        gpoly(c, [(-10, 900), (730, 900), (730, 1290), (-10, 1290)], (140, 122, 96), (90, 74, 56), None)
        for j in range(12):
            yy = 905 + j * j * 3.2
            for i in range(0, 760, 34): c.rr(i + (j % 2) * 17, yy, i + (j % 2) * 17 + 30, yy + 3 + j * 2, 3, (120, 104, 80), (80, 66, 50), 1)
        a2 = np.asarray(im).astype(np.float32); g = a2.mean(2, keepdims=True); a2 = a2 * .4 + g * np.array((1.08, .95, .76)) * .6
        return Image.fromarray(np.clip(a2, 0, 255).astype(np.uint8))
    paste_bg(cv, cached('street', mk))
def bg_bar(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 5, ((2, 60, 1), (4, 140, .5)))
        a_ = np.array((70, 40, 22), np.float32) * (.5 + .6 * n[..., None]); a_ *= (.35 + .9 * spot(360, 520, 760, 1.2))[..., None]
        im = up(a_); c = sub_cv(im); r = random.Random(4)
        gpoly(c, [(40, 300), (680, 300), (680, 720), (40, 720)], (60, 70, 70), (24, 26, 26), (30, 18, 10), 6, gloss=.25)   # espejo
        for sy in (420, 560, 700):
            c.rr(30, sy, 690, sy + 14, 2, (90, 56, 30), OUT, 1.5)
            x = 50
            while x < 670:
                h = r.uniform(60, 100); w = r.uniform(18, 28); col = r.choice([(60, 110, 60), (130, 70, 30), (180, 150, 90), (90, 40, 30), (200, 200, 190)])
                gpoly(c, [(x, sy), (x + w, sy), (x + w, sy - h * .62), (x + w * .66, sy - h * .8), (x + w * .66, sy - h), (x + w * .34, sy - h), (x + w * .34, sy - h * .8), (x, sy - h * .62)], mixc(col, (255, 255, 255), .2), mixc(col, (0, 0, 0), .4), OUT, 1, horiz=True, gloss=.4)
                x += w + r.uniform(4, 12)
        gpoly(c, [(-10, 900), (730, 900), (730, 1000), (-10, 1000)], (130, 76, 36), (70, 40, 18), OUT, 3, gloss=.3)   # barra
        gpoly(c, [(-10, 1000), (730, 1000), (730, 1290), (-10, 1290)], (60, 34, 16), (24, 14, 8), None)
        for i in range(-10, 740, 90): c.ln([(i, 1000), (i, 1290)], (40, 22, 10), 3)
        return im
    paste_bg(cv, cached('bar', mk))
    for lx in (180, 540): gdot(cv, lx, 160, 200, (255, 190, 110), 80); cv.ell(lx - 26, 140, lx + 26, 170, (255, 230, 170))
def bg_paper(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 7, ((6, 10, 1), (20, 30, .5), (80, 120, .2)))
        a_ = np.array((228, 214, 182), np.float32) * (.85 + .2 * n[..., None]); a_ *= (.55 + .5 * spot(360, 640, 900, 1.0))[..., None]
        return up(a_)
    paste_bg(cv, cached('paper', mk))
def bg_chicago(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((8, 10, 30), (70, 40, 60), 1.3); r = np.random.default_rng(3); ys, xs = r.integers(0, 600, 400), r.integers(0, 720, 400); a_[ys, xs] = 230
        im = up(a_); c = sub_cv(im); rr = random.Random(9)
        for layer, (yb, col, hmin, hmax, wl) in enumerate(((880, (30, 30, 52), 250, 560, .25), (940, (18, 18, 30), 160, 420, .45))):
            x = -30
            while x < 760:
                w = rr.uniform(60, 130); h = rr.uniform(hmin, hmax); gpoly(c, [(x, yb - h), (x + w, yb - h), (x + w, yb), (x, yb)], mixc(col, (90, 90, 130), .2), col, None, horiz=True)
                if rr.random() < .3: c.poly([(x + w * .3, yb - h), (x + w * .5, yb - h - 60), (x + w * .7, yb - h)], col)
                for yy in range(int(yb - h + 14), int(yb) - 8, 18):
                    for xx in range(int(x + 8), int(x + w - 8), 14):
                        if rr.random() < wl: c.rr(xx, yy, xx + 6, yy + 9, 0, (255, 210, 120, rr.randint(120, 230)))
                x += w + rr.uniform(2, 10)
        gpoly(c, [(-10, 940), (730, 940), (730, 1290), (-10, 1290)], (40, 36, 44), (10, 10, 14), None, gloss=.3)
        for i in range(8): c.ln([(-10, 1000 + i * 40), (730, 1000 + i * 40)], (255, 180, 100, 14 + i * 3), 3)
        return im
    paste_bg(cv, cached('chicago', mk))
def bg_office(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 13, ((2, 50, 1), (4, 120, .5)))
        a_ = np.array((84, 52, 30), np.float32) * (.55 + .5 * n[..., None]); a_ *= (.3 + .9 * spot(360, 560, 800, 1.2))[..., None]
        for x0 in range(0, 720, 120): a_[:, x0:x0 + 4] *= .6
        im = up(a_); c = sub_cv(im)
        c.rr(470, 140, 690, 520, 4, (30, 40, 60), (50, 30, 16), 8)
        for j in range(14): c.rr(474, 150 + j * 26, 686, 162 + j * 26, 0, (200, 190, 160))
        return im
    paste_bg(cv, cached('office', mk))
    for j in range(8): cv.poly([(80, 300 + j * 60), (360, 360 + j * 60), (360, 380 + j * 60), (80, 316 + j * 60)], (255, 230, 170, 18))
def bg_map(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 17, ((6, 10, 1), (20, 30, .5)))
        a_ = np.array((214, 200, 166), np.float32) * (.82 + .25 * n[..., None]); im = up(a_); c = sub_cv(im)
        lake = [(520, 300), (740, 280), (740, 1300), (560, 1300), (600, 1100), (560, 900), (590, 700), (540, 520)]
        gpoly(c, smooth(lake, 5), (120, 160, 186), (80, 120, 150), (60, 70, 70), 2)
        for i in range(10): c.ln([(560 + i * 18, 320), (600 + i * 14, 1280)], (100, 140, 170, 60), 2)
        for gx in range(30, 560, 46): c.ln([(gx, 300), (gx + 10, 1280)], (150, 130, 100), 2 if gx % 138 else 4)
        for gy in range(320, 1280, 46): c.ln([(0, gy), (560, gy + 6)], (150, 130, 100), 2 if gy % 138 else 4)
        c.ln([(0, 760), (300, 700), (560, 720)], (120, 150, 176), 10)   # río
        for i in range(10):
            yy = 320 + i * 96; c.ln([(0, yy), (12, yy)], (90, 70, 50), 2)
        txf(c, 280, 330, 'CHICAGO · 1925', 30, (80, 50, 30), FSERIF)
        return im
    paste_bg(cv, cached('map', mk))
def bg_snow(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((20, 24, 40), (80, 86, 110), 1.2); im = up(a_); c = sub_cv(im)
        gpoly(c, [(-10, 960), (730, 960), (730, 1290), (-10, 1290)], (220, 226, 236), (160, 168, 186), None)
        for i in range(6): c.ln([(-10, 990 + i * 50), (730, 1010 + i * 50)], (180, 188, 204, 120), 4)
        return im
    paste_bg(cv, cached('snow', mk))
def bg_brick(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 21, ((6, 10, 1), (20, 30, .5), (60, 90, .3)))
        a_ = np.array((110, 56, 40), np.float32) * (.6 + .5 * n[..., None])
        row = (YY // 30).astype(int); mort = ((YY % 30) < 3) | (((XX + (row % 2) * 40) % 80) < 3)
        a_[mort] = a_[mort] * .4 + np.array((150, 140, 130)) * .4
        a_ *= (.2 + .9 * spot(360, 640, 760, 1.3))[..., None]
        return up(a_)
    paste_bg(cv, cached('brick', mk))
def bg_miami(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((60, 150, 230), (250, 220, 170), 1.1); a_ += spot(560, 300, 320, 2)[..., None] * np.array((80, 60, 0))
        im = up(a_); c = sub_cv(im)
        gpoly(c, [(-10, 760), (730, 760), (730, 900), (-10, 900)], (40, 150, 190), (20, 100, 150), None, horiz=True)
        for i in range(8): c.ln([(-10, 780 + i * 16), (730, 780 + i * 16)], (255, 255, 255, 40), 2)
        gpoly(c, [(-10, 880), (730, 860), (730, 1290), (-10, 1290)], (244, 222, 176), (210, 180, 130), None)
        return im
    paste_bg(cv, cached('miami', mk))
    gdot(cv, 560, 300, 150, (255, 240, 200), 160); cv.ell(510, 250, 610, 350, (255, 250, 230))
def bg_wall(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 25, ((2, 70, 1), (4, 160, .5)))
        a_ = np.array((70, 46, 30), np.float32) * (.55 + .5 * n[..., None]); a_ *= (.3 + .8 * spot(360, 620, 800, 1.2))[..., None]
        return up(a_)
    paste_bg(cv, cached('wall', mk))
def bg_court(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 27, ((2, 50, 1), (4, 120, .5)))
        a_ = np.array((96, 60, 34), np.float32) * (.55 + .5 * n[..., None]); a_ *= (.35 + .8 * spot(360, 500, 800, 1.2))[..., None]
        for x0 in range(30, 720, 110): a_[120:900, x0:x0 + 6] *= .55; a_[120:900, x0 + 50:x0 + 54] *= 1.2
        im = up(a_); c = sub_cv(im)
        c.ell(290, 140, 430, 280, (190, 160, 90), OUT, 3); c.ell(310, 160, 410, 260, None, (120, 90, 40), 4); txf(c, 360, 210, '★', 50, (120, 90, 40))
        return im
    paste_bg(cv, cached('court', mk))
def bg_sea(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((6, 10, 26), (40, 50, 80), 1.4); r = np.random.default_rng(8); ys, xs = r.integers(0, 700, 300), r.integers(0, 720, 300); a_[ys, xs] = 220
        im = up(a_); c = sub_cv(im)
        c.ell(540, 150, 620, 230, (240, 240, 230)); gdot(c, 580, 190, 160, (200, 210, 240), 60)
        gpoly(c, [(-10, 820), (730, 820), (730, 1290), (-10, 1290)], (20, 34, 56), (6, 10, 20), None)
        return im
    paste_bg(cv, cached('sea', mk))
def bg_cell(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 29, ((6, 10, 1), (20, 30, .5), (60, 90, .3)))
        a_ = np.array((120, 122, 118), np.float32) * (.6 + .4 * n[..., None]); a_ *= (.15 + .8 * spot(420, 520, 700, 1.3))[..., None]
        im = up(a_); c = sub_cv(im)
        gpoly(c, [(-10, 1000), (730, 1000), (730, 1290), (-10, 1290)], (70, 70, 68), (30, 30, 30), None)
        c.rr(470, 300, 590, 380, 4, (40, 46, 60), OUT, 3)
        for j in range(5): c.ln([(470 + j * 30, 300), (470 + j * 30, 380)], (20, 20, 20), 8)
        return im
    paste_bg(cv, cached('cell', mk))
def bg_black(cv, lt, pan=0, **k):
    paste_bg(cv, cached('black', lambda: up(np.zeros((1280, 720, 3)) + spot(360, 620, 700, 1.4)[..., None] * np.array((70, 52, 36)))))
kit.BG.update({'smoke': bg_smoke, 'street': bg_street, 'bar': bg_bar, 'paper': bg_paper, 'chicago': bg_chicago, 'office': bg_office, 'map': bg_map,
               'snow': bg_snow, 'brick': bg_brick, 'miami': bg_miami, 'wall': bg_wall, 'court': bg_court, 'sea': bg_sea, 'cell': bg_cell, 'black': bg_black})
def fx_vig(cv, lt, **k):
    if 'vig' not in _BG:
        d = ((XX - 360) / 520) ** 2 + ((YY - 640) / 860) ** 2
        _BG['vig'] = Image.fromarray(np.clip(d * 160, 0, 170).astype(np.uint8)).resize((720 * SS, 1280 * SS))
    cv.im.paste((0, 0, 0), (0, 0), _BG['vig']); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def fx_dust(cv, lt, **k):
    r = random.Random(9)
    for i in range(40):
        x = (r.uniform(0, 720) + math.sin(lt * .5 + i) * 20) % 720; y = (r.uniform(0, 1280) - lt * r.uniform(5, 15)) % 1280; rr = r.uniform(.8, 2.2)
        cv.ell(x - rr, y - rr, x + rr, y + rr, (255, 230, 180, r.randint(40, 130)))
def fx_fog(cv, lt, **k):
    r = random.Random(3)
    for i in range(9):
        x = (r.uniform(-100, 800) + lt * r.uniform(8, 20)) % 920 - 100; y = r.uniform(300, 1200); rr = r.uniform(140, 260)
        gdot(cv, x, y, rr, (150, 140, 140), 26)
def fx_snow(cv, lt, **k):
    r = random.Random(5)
    for i in range(110):
        sp = r.uniform(30, 90); x = (r.uniform(0, 720) + math.sin(lt * 1.3 + i) * 14) % 720; y = (r.uniform(0, 1280) + lt * sp) % 1280; rr = sp / 40
        cv.ell(x - rr, y - rr, x + rr, y + rr, (255, 255, 255, 200))
def fx_grain(cv, lt, **k):
    r = random.Random(int(lt * 30))
    for i in range(30):
        x = r.uniform(0, 720); y = r.uniform(0, 1280); cv.ln([(x, y), (x + r.uniform(-1, 1), y + r.uniform(20, 90))], (255, 240, 220, r.randint(10, 40)), 1)
kit.FX.update(vig=fx_vig, dust=fx_dust, fog=fx_fog, snow=fx_snow, grain=fx_grain)

# ======================= utilidades de dibujo =======================
def card_layer(w, h, col=(238, 230, 206), seed=1, border=None):
    n = fbm(int(w), int(h), seed, ((4, 4, 1), (12, 12, .4)))
    a_ = np.array(col, np.float32) * (.9 + .14 * n[..., None]); im = Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8)).resize((int(w * SS), int(h * SS))).convert('RGBA')
    if border: ImageDraw.Draw(im).rectangle([6 * SS, 6 * SS, (w - 6) * SS, (h - 6) * SS], outline=border, width=3 * SS)
    return im
def ltext(im, x, y, t, sz, col, path=FSERIF, anchor='mm'): ImageDraw.Draw(im).text((x * SS, y * SS), t, font=fnt(path, sz * SS), fill=col, anchor=anchor)
def put(cv, im, x, y, rot=0, sc=1.0, shadow=True):
    if sc <= .01: return
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
    w, h = im.width / SS, im.height / SS
    if shadow: shade(cv, [(x - w / 2 + 12, y - h / 2 + 16), (x + w / 2 + 12, y - h / 2 + 16), (x + w / 2 + 12, y + h / 2 + 16), (x - w / 2 + 12, y + h / 2 + 16)], (0, 0, 0), 130, 14)
    cv.layer_paste(im, x, y)
def bills(cv, x, y, w, h, n=6, col=(110, 140, 100)):
    for i in range(n):
        yy = y - i * h * .16
        gpoly(cv, [(x - w / 2, yy - h / 2), (x + w / 2, yy - h / 2), (x + w / 2, yy + h / 2), (x - w / 2, yy + h / 2)], mixc(col, (255, 255, 255), .25), mixc(col, (0, 0, 0), .3), (40, 50, 30), 1.2)
    yy = y - (n - 1) * h * .16
    cv.ell(x - h * .3, yy - h * .3, x + h * .3, yy + h * .3, None, (60, 80, 50), 2); txf(cv, x - w * .36, yy, '$', h * .5, (50, 70, 40))
    cv.rr(x - w * .08, yy - h * .55, x + w * .08, yy + h * .55 + (n - 1) * h * .16, 1, (230, 220, 190), (120, 110, 80), 1)
def envelope(cv, x, y, w, rot=0, a=255):
    h = w * .6; c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    T = lambda px, py: (x + px * c - py * s_, y + px * s_ + py * c)
    gpoly(cv, [T(-w / 2, -h / 2), T(w / 2, -h / 2), T(w / 2, h / 2), T(-w / 2, h / 2)], (236, 226, 196), (190, 176, 140), (90, 70, 40), 1.5)
    cv.ln([T(-w / 2, -h / 2), T(0, h * .1), T(w / 2, -h / 2)], (150, 130, 90), 2)
    for i in range(3): cv.rr(*T(-w * .3 + i * w * .07, -h * .6), *T(-w * .1 + i * w * .07, -h * .45), 1, (110, 150, 100))
def car(cv, x, y, s, a=0, col=(18, 18, 22), lights=True, f=1):
    """Sedán de los años 20 de perfil. (x,y) = suelo bajo el centro."""
    P = lambda u, v: (x + f * u * s, y - v * s)
    gpoly(cv, [P(-1.9, .32), P(1.9, .32), P(1.95, .62), P(1.3, .66), P(1.2, .95), P(-.9, 1.0), P(-1.7, .9), P(-1.95, .62)], mixc(col, (120, 120, 140), .25), col, OUT, 2, gloss=.35, horiz=True)
    for (u0, u1) in ((-1.55, -.55), (-.45, .55), (.65, 1.1)): gpoly(cv, [P(u0, .66), P(u1, .66), P(u1 - .05 if u1 > 1 else u1, .92), P(u0 + .05, .92)], (90, 110, 140), (40, 50, 70), OUT, 1.2)
    cv.ln([P(1.3, .66), P(1.95, .64)], (200, 200, 206), 3); gpoly(cv, [P(1.85, .38), P(2.0, .38), P(2.0, .62), P(1.85, .62)], (200, 200, 206), (80, 80, 90), OUT, 1)
    cv.ln([P(-1.95, .3), P(1.95, .3)], (60, 60, 66), 5)
    for u in (-1.25, 1.25):
        wx, wy = P(u, .3); R_ = .36 * s; cv.ell(wx - R_, wy - R_, wx + R_, wy + R_, (14, 14, 16), OUT, 2); cv.ell(wx - R_ * .55, wy - R_ * .55, wx + R_ * .55, wy + R_ * .55, (180, 176, 170), OUT, 1)
        for q in range(8): t = a * 3 + q / 8 * TAU; cv.ln([(wx, wy), (wx + math.cos(t) * R_ * .5, wy + math.sin(t) * R_ * .5)], (90, 86, 80), 2)
    if lights:
        hx, hy = P(1.92, .72); cv.ell(hx - .1 * s, hy - .1 * s, hx + .1 * s, hy + .1 * s, (255, 240, 200), OUT, 1.5); gdot(cv, hx + f * .3 * s, hy, .6 * s, (255, 240, 200), 90)
def headscarf(cv, J, col):
    hx, hy = J['head']; r = 7.0 * J['u']
    gpoly(cv, [(hx - 1.15 * r, hy + .6 * r), (hx - 1.2 * r, hy - .5 * r), (hx - .4 * r, hy - 1.3 * r), (hx + .6 * r, hy - 1.25 * r), (hx + 1.1 * r, hy - .6 * r), (hx + .7 * r, hy - .4 * r), (hx - .2 * r, hy - .6 * r), (hx - .6 * r, hy + .4 * r)], mixc(col, (255, 255, 255), .2), mixc(col, (0, 0, 0), .3), OUT, 1.2)
def bars(cv, x0, x1, y0, y1, n=7, col=(70, 74, 80)):
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1); capsule(cv, (x, y0), (x, y1), 9, 9, col, OUT, 1.5); cv.ln([(x - 3, y0), (x - 3, y1)], (170, 176, 186, 140), 2)
    for yy in (y0 + 20, y1 - 20): cv.rr(x0 - 12, yy - 10, x1 + 12, yy + 10, 2, col, OUT, 1.5)

# ======================= escenas =======================
# --- 0a gancho: Capone en primer plano ---
@elem
def e_hook(cv, x, y, s, a, **k):
    gdot(cv, 360, 560, 360, (255, 120, 60), 60)
    br = math.sin(a * 1.6) * 3
    bust(cv, 360, 720 + br, 118, 'capone', a=a + 1.0, look=math.sin(a * .7) * .5)
    for i in range(3):   # metralleta (silueta) cruzada abajo
        pass
    gdot(cv, 360, 1180, 300, (0, 0, 0), 160)
# --- 0b soborno al policía ---
@elem
def e_bribe(cv, x, y, s, a, **k):
    gdot(cv, 360, 760, 360, (255, 170, 90), 70)
    k_ = seg01(a, .1, .8)
    def prop_c(cv_, J):
        hx, hy = J['hf']; envelope(cv_, hx + 30 + k_ * 40, hy - 6, 80, -10)
    man(cv, 170, 1230, 640, 'capone', 'stand', 1, a + 2, arms=((10, 20), (75, 10)), prop=prop_c)
    man(cv, 560, 1230, 620, 'cop', 'stand', -1, a, arms=((10, 20), (70 + 10 * k_, 10)))
    r = random.Random(3)
    for i in range(14):
        t = (a * .7 + i / 14) % 1; px = r.uniform(60, 660) + math.sin(t * 9 + i) * 30; py = -40 + t * 1300
        cv.rr(px - 22, py - 10, px + 22, py + 10, 2, (130, 160, 110, 230), (60, 80, 50), 1); txf(cv, px, py, '$', 14, (50, 70, 40))
# --- 0c impuestos ---
@elem
def e_tax(cv, x, y, s, a, **k):
    if 'form' not in _BG:
        im = card_layer(500, 660, (240, 236, 222), 3, (60, 60, 60))
        ltext(im, 250, 50, 'INCOME TAX RETURN', 34, (30, 30, 30)); ltext(im, 250, 92, 'FORM 1040 · 1929', 22, (60, 60, 60), FSERR)
        d = ImageDraw.Draw(im)
        for j in range(12):
            yy = 140 + j * 40; d.line([30 * SS, yy * SS, 470 * SS, yy * SS], fill=(150, 150, 150), width=SS); ltext(im, 40, yy - 12, f'{j + 1}.', 16, (80, 80, 80), FSERR, 'lm')
        ltext(im, 60, 168, 'Name:  Alphonse Capone', 24, (30, 40, 120), FSERI, 'lm'); ltext(im, 60, 248, 'Net income:', 22, (30, 30, 30), FSERR, 'lm')
        ltext(im, 330, 248, '$ 0 . 00', 26, (30, 40, 120), FSERI, 'lm'); ltext(im, 60, 328, 'Tax paid:', 22, (30, 30, 30), FSERR, 'lm'); ltext(im, 330, 328, '$ 0 . 00', 26, (30, 40, 120), FSERI, 'lm')
        _BG['form'] = im
    k_ = seg01(a, 0, .5)
    put(cv, _BG['form'], 360, 820 + (1 - k_) * 300, rot=-3 + (1 - k_) * 12, sc=.9 + .1 * k_)
    bust(cv, 140, 1060, 70, 'capone_n', a=a, look=.6)
# --- 1a Brooklyn 1899 ---
@elem
def e_brook(cv, x, y, s, a, **k):
    for j, yy in enumerate((520, 600)):   # cuerdas de tender
        cv.ln([(0, yy), (360, yy + 40), (720, yy)], (60, 50, 40), 2)
        for i in range(6):
            px = 50 + i * 115; py = yy + 40 * (1 - abs(px - 360) / 360) + 2; sw = math.sin(a * 2 + i + j) * 4
            col = [(230, 226, 210), (180, 60, 50), (70, 90, 140), (220, 200, 150), (90, 120, 80), (240, 240, 230)][(i + j) % 6]
            gpoly(cv, [(px - 18, py), (px + 18, py), (px + 20 + sw, py + 46), (px - 16 + sw, py + 46)], col, mixc(col, (0, 0, 0), .3), OUT, 1)
    for i, (px, sc, kd) in enumerate(((90, 300, 'thug'), (640, 280, 'papa'), (600, 260, 'mamma'))):
        J = man(cv, px, 960 - i * 4, sc, kd, 'stand', 1 if px < 360 else -1, a, walk=1 if i == 0 else 0, phase=i)
        if kd == 'mamma': headscarf(cv, J, (120, 40, 40))
    # familia en primer plano
    J = man(cv, 230, 1240, 560, 'papa', 'stand', 1, a)
    def baby(cv_, J_):
        hx, hy = J_['hf']; cv_.ell(hx - 34, hy - 30, hx + 34, hy + 20, (236, 230, 214), OUT, 1.5); cv_.ell(hx - 14, hy - 26, hx + 14, hy, (230, 190, 160), OUT, 1)
    J = man(cv, 470, 1240, 520, 'mamma', 'stand', -1, a, arms=((20, 60), (60, 70)), prop=baby); headscarf(cv, J, (60, 50, 80))
# --- 1b la pelea en el bar ---
@elem
def e_fight(cv, x, y, s, a, **k):
    hit = 1.0
    ph = clamp01((a - .6) / .25)
    def knife(cv_, J):
        hx, hy = J['hf']; ang = math.atan2(hy - J['sf'][1], hx - J['sf'][0]); cv_.ln([(hx, hy), (hx + math.cos(ang) * 50, hy + math.sin(ang) * 50)], (210, 214, 220), 6)
    man(cv, 260, 1240, 600, 'capone_y', 'stand', 1, a, arms=((40, 30), (30 + 60 * clamp01(a - .3), 40)) if a < hit else ((10, 70), (120, 80)))
    sw = 120 - 150 * ph
    man(cv, 500, 1240, 590, 'thug', 'stand', -1, a, arms=((30, 20), (sw, 20)), prop=knife)
    if .6 < a < 1.1:
        f = 1 - abs(a - .85) / .25
        cv.ln([(300, 600), (420, 700)], (255, 255, 255, int(255 * f)), 10); gdot(cv, 360, 650, 160, (255, 240, 220), int(200 * f))
    if a > .85: cv.rr(0, 0, 720, 1280, 0, (160, 0, 0, int(60 * math.exp(-(a - .85) * 4))))
# --- 1c Caracortada ---
@elem
def e_scar(cv, x, y, s, a, **k):
    gdot(cv, 360, 600, 380, (255, 120, 80), 70)
    bust(cv, 360, 600, 140, 'capone_s', a=a + 3, look=-.3)
    k_ = seg01(a, .1, .9)
    for j in range(3):
        p0 = (360 + (.56 + j * .09) * 140, 600 + (.1 + j * .15) * 140); p1 = (360 + (.84 + j * .05) * 140, 600 + (.42 + j * .16) * 140)
        kk = clamp01(k_ * 3 - j); e = (p0[0] + (p1[0] - p0[0]) * kk, p0[1] + (p1[1] - p0[1]) * kk)
        if kk > 0: cv.ln([p0, e], (255, 70, 60, 220), 6); gdot(cv, e[0], e[1], 20, (255, 80, 60), int(160 * kk))
# --- 2a la Prohibición ---
def barrel(cv, x, y, s, broke=0.0, label='WHISKEY'):
    gpoly(cv, smooth([(x - .8 * s, y - 1.2 * s), (x + .8 * s, y - 1.2 * s), (x + .95 * s, y), (x + .8 * s, y + 1.2 * s), (x - .8 * s, y + 1.2 * s), (x - .95 * s, y)], 4), (150, 96, 52), (70, 40, 20), OUT, 2, horiz=True, gloss=.2)
    for i in range(-3, 4): cv.ln([(x + i * .22 * s, y - 1.18 * s), (x + i * .26 * s, y), (x + i * .22 * s, y + 1.18 * s)], (80, 46, 22), 2)
    for yy in (-.85, .85): cv.ln([(x - .88 * s, y + yy * s), (x + .88 * s, y + yy * s)], (60, 60, 66), 7)
    cv.rr(x - .55 * s, y - .25 * s, x + .55 * s, y + .25 * s, 3, (230, 210, 160), (60, 40, 20), 1.5); txf(cv, x, y, label, .22 * s, (90, 40, 20), FSERIF)
    if broke > 0:
        for i in range(5):
            t = (broke * 1.4 + i / 5) % 1; px = x + .3 * s + t * 140; py = y + .4 * s + t * t * 300
            cv.ell(px - 10, py - 6, px + 10, py + 6, (200, 140, 50, 200))
        cv.ln([(x + .2 * s, y - .2 * s), (x + .4 * s, y + .3 * s), (x + .25 * s, y + .6 * s)], (20, 10, 6), 4)
@elem
def e_prohib(cv, x, y, s, a, t_ban=2.0, **k):
    gdot(cv, 360, 860, 400, (255, 200, 130), 60)
    hit = a > t_ban + .3
    barrel(cv, 200, 1000, 120, a - t_ban - .3 if hit else 0); barrel(cv, 500, 1020, 110, 0, 'BEER')
    for i in range(5):
        bx = 300 + i * 40; gpoly(cv, [(bx, 1180), (bx + 22, 1180), (bx + 22, 1120), (bx + 15, 1100), (bx + 15, 1070), (bx + 7, 1070), (bx + 7, 1100), (bx, 1120)], (60, 110, 60), (20, 50, 20), OUT, 1, horiz=True, gloss=.5)
    def axe(cv_, J):
        hx, hy = J['hf']; ang = math.atan2(hy - J['sf'][1], hx - J['sf'][0]); ex, ey = hx + math.cos(ang) * 90, hy + math.sin(ang) * 90
        cv_.ln([(hx - math.cos(ang) * 30, hy - math.sin(ang) * 30), (ex, ey)], (120, 80, 40), 9); gpoly(cv_, [(ex - 20, ey - 30), (ex + 26, ey - 14), (ex + 20, ey + 20), (ex - 10, ey + 6)], (180, 186, 196), (80, 86, 96), OUT, 1.5)
    sw = (-40 if not hit else 80) if a > t_ban else -40 + 10 * math.sin(a * 3)
    man(cv, 420, 1240, 560, 'goon', 'stand', -1, a, arms=((20, 30), (sw + 180, 10)), prop=axe)
    if a > t_ban:   # señal de prohibido
        p = pop(a, t_ban); R_ = 150 * p
        if R_ > 2:
            cv.ell(360 - R_, 600 - R_, 360 + R_, 600 + R_, None, (220, 30, 30), 22 * p)
            cv.ln([(360 - R_ * .7, 600 - R_ * .7), (360 + R_ * .7, 600 + R_ * .7)], (220, 30, 30), 22 * p)
@elem
def e_ban_icon(cv, x, y, s, a, **k):
    pass
# --- 2b llegada a Chicago ---
@elem
def e_chicago(cv, x, y, s, a, **k):
    # letrero de neón
    fl = 1 if (a * 7) % 5 > .4 else .3
    cv.rr(170, 560, 550, 650, 12, (20, 10, 20), (255, 80, 120, int(255 * fl)), 4); gdot(cv, 360, 605, 220, (255, 60, 120), int(60 * fl))
    txf(cv, 360, 605, 'CHICAGO', 58, (255, 150, 190, int(255 * fl)), FSERIF)
    # Capone joven camina con su maleta
    sc = 420 + a * 50; px = 300 + a * 12
    def suitcase(cv_, J):
        hx, hy = J['hf']; gpoly(cv_, [(hx - 40, hy + 6), (hx + 40, hy + 6), (hx + 40, hy + 64), (hx - 40, hy + 64)], (130, 80, 40), (60, 36, 18), OUT, 2, gloss=.2); cv_.ln([(hx - 12, hy + 6), (hx - 10, hy), (hx + 10, hy), (hx + 12, hy + 6)], (40, 24, 10), 3)
    man(cv, px, 1220, sc, 'capone_s', 'stand', 1, a, walk=.9, prop=suitcase)
    gdot(cv, px + 20, 1222, 160, (0, 0, 0), 120)
# --- 3a el jefe ---
@elem
def e_boss(cv, x, y, s, a, **k):
    gdot(cv, 360, 620, 380, (255, 200, 120), 70)
    bust(cv, 360, 600, 112, 'capone', a=a + 5, look=.2)
    gpoly(cv, [(-20, 960), (740, 960), (740, 1300), (-20, 1300)], (110, 62, 30), (50, 26, 10), OUT, 3, gloss=.3)   # escritorio
    cv.ln([(-20, 962), (740, 962)], (170, 110, 60), 4)
    gpoly(cv, [(80, 940), (170, 940), (160, 960), (90, 960)], (40, 90, 60), (10, 40, 20), OUT, 1.5)   # lámpara banquero
    cv.ln([(125, 940), (125, 860)], (180, 150, 60), 6); gpoly(cv, [(70, 860), (180, 860), (160, 820), (90, 820)], (40, 120, 70), (10, 60, 30), OUT, 1.5, gloss=.4); gdot(cv, 125, 880, 120, (255, 230, 160), 120)
    bills(cv, 560, 950, 120, 60, 7); bills(cv, 430, 950, 110, 56, 4)
    cv.ell(260, 930, 330, 956, (200, 200, 210), OUT, 1.5)
# --- 3b el imperio en el mapa ---
def icon(cv, x, y, kind, p):
    if p <= 0: return
    R_ = 30 * p; cv.ell(x - R_, y - R_, x + R_, y + R_, (30, 22, 20), (255, 220, 160), 3)
    gdot(cv, x, y, R_ * 2, (220, 60, 40), 60)
    if kind == 'beer': barrel(cv, x, y, R_ * .5, 0, '')
    elif kind == 'bar':
        cv.poly([(x - R_ * .5, y - R_ * .5), (x + R_ * .5, y - R_ * .5), (x, y + R_ * .1)], (240, 200, 120)); cv.ln([(x, y + R_ * .1), (x, y + R_ * .5)], (240, 240, 240), 3); cv.ln([(x - R_ * .25, y + R_ * .5), (x + R_ * .25, y + R_ * .5)], (240, 240, 240), 3)
    else:
        cv.rr(x - R_ * .45, y - R_ * .45, x + R_ * .45, y + R_ * .45, 4, (240, 240, 236), OUT, 1.5)
        for (dx, dy) in ((-.2, -.2), (.2, .2), (0, 0)): cv.ell(x + dx * R_ - 3, y + dy * R_ - 3, x + dx * R_ + 3, y + dy * R_ + 3, (20, 20, 20))
@elem
def e_empire(cv, x, y, s, a, tb=1.6, tc=2.6, **k):
    r = random.Random(4)
    pts = [(r.uniform(60, 520), r.uniform(420, 1220)) for _ in range(30)]
    terr = clamp01(a / 5.5)
    for i, (px, py) in enumerate(pts):
        if i / 30 < terr: gdot(cv, px, py, 120, (200, 30, 20), 50)
    for i, (px, py) in enumerate(pts):
        kd = ('beer', 'bar', 'dice')[i % 3]; t0 = (0, tb, tc)[i % 3] + (i // 3) * .07
        icon(cv, px, py, kd, pop(a, t0))
    # cuartel general
    hx, hy = 300, 820; p = pop(a, 0)
    cv.poly([(hx, hy - 60 * p), (hx + 20 * p, hy), (hx - 20 * p, hy)], (220, 30, 30)); cv.ell(hx - 12 * p, hy - 72 * p, hx + 12 * p, hy - 48 * p, (220, 30, 30), OUT, 2)
    if p > .5: pill(cv, hx, hy + 30, 'LEXINGTON HOTEL', WHT, 18)
# --- 3c el dinero ---
@elem
def e_money(cv, x, y, s, a, **k):
    gdot(cv, 360, 860, 420, (255, 220, 140), 90)
    n = int(clamp01(a / 1.4) * 22)
    r = random.Random(7)
    for i in range(n):
        row = 0; k_ = i
        for rw in range(6):
            cap = 6 - rw
            if k_ < cap: row = rw; break
            k_ -= cap
        cnt = 6 - row; px = 360 + (k_ - (cnt - 1) / 2) * 104; py = 1120 - row * 56
        bills(cv, px, py, 100, 50, 5)
    for i in range(12):
        t = (a * .8 + i / 12) % 1; px = 60 + (i * 53) % 600; py = -40 + t * 1100; rot = math.sin(a * 4 + i) * 40
        cv.rr(px - 26, py - 12, px + 26, py + 12, 2, (130, 160, 110, 230), (60, 80, 50), 1)
# --- 4a la tarjeta de visita ---
@elem
def e_card(cv, x, y, s, a, **k):
    if 'card' not in _BG:
        im = card_layer(520, 300, (244, 238, 220), 9)
        ltext(im, 260, 70, 'AL CAPONE', 52, (20, 20, 24)); ltext(im, 260, 130, 'Second Hand', 30, (40, 40, 44), FSERI); ltext(im, 260, 168, 'Furniture Dealer', 30, (40, 40, 44), FSERI)
        ltext(im, 260, 240, '2220 South Wabash Ave.', 22, (60, 60, 64), FSERR)
        d = ImageDraw.Draw(im); d.line([140 * SS, 102 * SS, 380 * SS, 102 * SS], fill=(60, 60, 60), width=SS)
        _BG['card'] = im
    k_ = seg01(a, 0, .6); rot = -6 + math.sin(a * 1.2) * 1.5
    # mano que sostiene la tarjeta
    put(cv, _BG['card'], 360, 720 + (1 - k_) * 400, rot=rot, sc=.95 + .05 * k_)
    hy = 860 + (1 - k_) * 400
    gpoly(cv, smooth([(250, hy + 400), (250, hy + 60), (290, hy - 10), (340, hy - 20), (370, hy + 10), (360, hy + 80), (330, hy + 400)], 4), (218, 176, 140), (150, 110, 80), OUT, 2, horiz=True)
    gpoly(cv, [(220, hy + 400), (360, hy + 400), (350, hy + 200), (230, hy + 200)], (58, 62, 74), (30, 32, 40), OUT, 2)
    cv.rr(226, hy + 190, 356, hy + 214, 4, (236, 232, 222), OUT, 1.5)
    if a > 1.2: pill(cv, 360, 1180, '«VENDEDOR DE MUEBLES USADOS»', GD, 24)
# --- 4b sobornos en cadena ---
@elem
def e_bribes(cv, x, y, s, a, t1=.95, t2=1.52, t3=2.09, **k):
    gdot(cv, 360, 800, 420, (255, 190, 110), 60)
    recv = [(390, 1200, 500, 'cop', t1, 'POLICÍAS'), (510, 1150, 470, 'judge', t2, 'JUECES'), (630, 1100, 440, 'pol', t3, 'POLÍTICOS')]
    for (px, py, h, kd, t0, lab) in reversed(recv):
        got = a > t0 + .45
        man(cv, px, py, h, kd, 'stand', -1, a + px, arms=((10, 20), (75 if a > t0 else 10, 10)), lite=.9)
        if got: envelope(cv, px - 40, py - h * .52, 46, 10)
        if a > t0 + .3: pill(cv, px, py - h - 40, lab, GD, 20)
    man(cv, 140, 1250, 660, 'capone', 'stand', 1, a + 7, arms=((10, 20), (70, 12)))
    for (px, py, h, kd, t0, lab) in recv:
        t = clamp01((a - t0) / .45)
        if 0 < t < 1:
            sx, sy = 260, 920; ex, ey = px - 40, py - h * .52; envelope(cv, sx + (ex - sx) * t, sy + (ey - sy) * t - math.sin(t * math.pi) * 120, 50, t * 360)
# --- 5a el garaje, 14 de febrero ---
@elem
def e_garage(cv, x, y, s, a, t_in=2.7, **k):
    # edificio
    gpoly(cv, [(260, 520), (740, 520), (740, 980), (260, 980)], (120, 70, 50), (60, 34, 24), OUT, 3, horiz=True)
    for yy in range(530, 980, 14): cv.ln([(260, yy), (740, yy)], (70, 40, 30, 120), 1)
    cv.rr(280, 560, 720, 620, 4, (230, 220, 190), OUT, 2); txf(cv, 500, 590, 'S-M-C CARTAGE CO.', 30, (40, 30, 24), FSERIF)
    cv.rr(330, 700, 450, 980, 3, (40, 30, 24), OUT, 2); cv.rr(520, 680, 700, 820, 3, (60, 70, 90), OUT, 2)
    cv.ln([(610, 680), (610, 820)], OUT, 3); cv.ln([(520, 750), (700, 750)], OUT, 3)
    gpoly(cv, [(260, 510), (740, 510), (740, 520), (260, 520)], (230, 236, 246), (200, 206, 220), None)
    # coche de "policía"
    cx = -200 + min(1, a / 1.4) * 340
    car(cv, cx, 1060, 64, a if a < 1.4 else 1.4)
    if a > 1.4: gdot(cv, cx + 40, 980, 50, (230, 40, 40), int(140 * (.5 + .5 * math.sin(a * 9))))
    # hombres vestidos de policía caminan hacia la puerta
    for i in range(4):
        t = clamp01((a - t_in + .8 - i * .25) / 1.6); px = 120 + i * 30 + t * (390 - 120 - i * 30)
        if t < 1: man(cv, px, 1100 - i * 6, 230, 'cop', 'stand', 1, a, walk=1, phase=i, lite=.8)
    # calendario
    cv.rr(40, 470, 200, 640, 6, (240, 236, 226), OUT, 2); cv.rr(40, 470, 200, 510, 6, (190, 30, 40)); txf(cv, 120, 490, 'FEB 1929', 20, WHT)
    txf(cv, 120, 570, '14', 64, (30, 26, 24), FSERIF); txf(cv, 168, 614, '♥', 26, (200, 30, 40))
# --- 5b la masacre (fogonazos) ---
@elem
def e_flash(cv, x, y, s, a, **k):
    # fachada nocturna de cerca: ventanas que se iluminan
    gpoly(cv, [(40, 420), (680, 420), (680, 1240), (40, 1240)], (90, 52, 38), (40, 22, 16), OUT, 3, horiz=True)
    for yy in range(430, 1240, 16): cv.ln([(40, yy), (680, yy)], (50, 28, 20, 140), 1)
    on = a < 1.7 and (int(a * 14) % 3 != 0)
    for (wx, wy) in ((100, 520), (390, 520)):
        col = (255, 200, 110) if on else (30, 34, 46)
        cv.rr(wx, wy, wx + 230, wy + 300, 3, col, OUT, 3); cv.ln([(wx + 115, wy), (wx + 115, wy + 300)], OUT, 4); cv.ln([(wx, wy + 150), (wx + 230, wy + 150)], OUT, 4)
        if on: gdot(cv, wx + 115, wy + 150, 260, (255, 170, 70), 120)
    for i in range(7):   # siete marcas
        if a > .2 + i * .2: cv.ell(120 + i * 70 - 8, 1000 - 8, 120 + i * 70 + 8, 1000 + 8, (20, 12, 10), (180, 120, 90), 2)
    if a > .3: txf(cv, 360, 1100, '7', 120 * min(1, (a - .3) * 3), (230, 40, 40), FSERIF)
    for i in range(6):
        t = (a * .4 + i / 6) % 1; gdot(cv, 200 + i * 60 + t * 40, 500 - t * 200, 60 + t * 60, (180, 170, 170), int(50 * (1 - t)))
@elem
def e_paper(cv, x, y, s, a, **k):
    if 'news' not in _BG:
        im = card_layer(600, 520, (234, 226, 204), 13)
        ltext(im, 300, 50, 'CHICAGO DAILY', 44, (20, 20, 20)); d = ImageDraw.Draw(im)
        d.line([20 * SS, 80 * SS, 580 * SS, 80 * SS], fill=(20, 20, 20), width=2 * SS); d.line([20 * SS, 86 * SS, 580 * SS, 86 * SS], fill=(20, 20, 20), width=SS)
        ltext(im, 300, 140, '¡MASACRE DE', 54, (20, 20, 20)); ltext(im, 300, 200, 'SAN VALENTÍN!', 54, (170, 20, 30))
        ltext(im, 300, 254, '7 muertos en un garaje de Chicago', 24, (40, 40, 40), FSERI)
        for col in range(3):
            for j in range(14): d.line([(30 + col * 190) * SS, (290 + j * 15) * SS, (190 + col * 190) * SS, (290 + j * 15) * SS], fill=(120, 116, 104), width=2 * SS)
        _BG['news'] = im
    k_ = seg01(a, 0, .5); put(cv, _BG['news'], 360, 760, rot=(1 - k_) * 540 - 4, sc=.15 + .85 * k_)
# --- 6a coartada en Florida ---
def palm(cv, x, y, h, a, f=1):
    pts = [(x + f * math.sin(t * 1.2) * h * .18, y - t * h) for t in np.linspace(0, 1, 12)]
    for i in range(len(pts) - 1): capsule(cv, pts[i], pts[i + 1], 14 - i * .6, 13 - i * .6, (120, 90, 60), OUT, 1.2)
    tx, ty = pts[-1]
    for j in range(7):
        ang = -math.pi + j / 6 * math.pi + math.sin(a * 1.5 + j) * .05; L = h * .42
        p1 = (tx + math.cos(ang) * L * .5, ty + math.sin(ang) * L * .3 - 20); p2 = (tx + math.cos(ang) * L, ty + math.sin(ang) * L * .4 + 40)
        gpoly(cv, [(tx, ty), p1, p2, (p1[0], p1[1] + 26)], (60, 140, 60), (20, 80, 30), OUT, 1.2)
@elem
def e_florida(cv, x, y, s, a, **k):
    palm(cv, 90, 1000, 560, a); palm(cv, 660, 960, 480, a + 1, -1)
    gpoly(cv, [(160, 1080), (560, 1080), (600, 1000), (200, 1000)], (240, 240, 236), (180, 180, 176), OUT, 2)   # tumbona
    for i in range(6): cv.ln([(200 + i * 70, 1000), (180 + i * 70, 1080)], (60, 140, 200), 8)
    man(cv, 360, 1120, 460, 'capone_fl', 'sit', 1, a + 9, arms=((40, 60), (60, 70)))
    cv.ln([(180, 1080), (190, 1180)], (120, 120, 126), 6); cv.ln([(560, 1080), (570, 1180)], (120, 120, 126), 6)
    # vaso de limonada
    gpoly(cv, [(600, 1110), (640, 1110), (636, 1180), (604, 1180)], (250, 230, 120), (200, 170, 60), OUT, 1.5, gloss=.5, alpha=200)
# --- 6b enemigo público nº 1 ---
@elem
def e_wanted(cv, x, y, s, a, **k):
    if 'poster' not in _BG:
        im = card_layer(500, 720, (226, 210, 170), 15, (90, 60, 30))
        ltext(im, 250, 60, 'PUBLIC ENEMY', 52, (40, 26, 16)); ltext(im, 250, 120, 'Nº 1', 60, (150, 30, 20))
        ltext(im, 250, 640, 'ALPHONSE CAPONE', 34, (40, 26, 16)); ltext(im, 250, 684, 'CHICAGO CRIME COMMISSION · 1930', 18, (70, 50, 30), FSERR)
        d = ImageDraw.Draw(im); d.rectangle([90 * SS, 160 * SS, 410 * SS, 600 * SS], fill=(196, 180, 140), outline=(90, 60, 30), width=3 * SS)
        _BG['poster'] = im
    k_ = seg01(a, 0, .5); px, py = 360, 790 + (1 - k_) * 500
    put(cv, _BG['poster'], px, py, rot=2)
    cv.ell(px - 10, py - 370, px + 10, py - 350, (180, 180, 186), OUT, 1.5)
    # retrato sepia dentro del cartel
    m = Image.new('L', cv.im.size); ImageDraw.Draw(m).rectangle([*cv.P(px - 150, py - 190), *cv.P(px + 150, py + 230)], fill=255)
    tmp = Cv(); tmp.im = cv.im.copy(); tmp.d = ImageDraw.Draw(tmp.im, 'RGBA')
    tmp.rr(0, 0, 720, 1280, 0, (196, 180, 140)); bust(tmp, px, py - 30, 70, 'capone_n', sepia=True, a=a)
    cv.im.paste(tmp.im, (0, 0), m); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
# --- 7a siguieron su dinero ---
@elem
def e_ledger(cv, x, y, s, a, **k):
    bust(cv, 360, 640, 92, 'acct', a=a, look=-.6 + math.sin(a) * .3)
    gpoly(cv, [(-20, 900), (740, 900), (740, 1300), (-20, 1300)], (100, 58, 28), (46, 24, 10), OUT, 3, gloss=.25)
    if 'ledger' not in _BG:
        im = card_layer(420, 260, (240, 234, 214), 17); d = ImageDraw.Draw(im)
        for j in range(10): d.line([20 * SS, (30 + j * 22) * SS, 400 * SS, (30 + j * 22) * SS], fill=(140, 170, 200), width=SS)
        d.line([210 * SS, 10 * SS, 210 * SS, 250 * SS], fill=(200, 60, 60), width=2 * SS); d.line([300 * SS, 10 * SS, 300 * SS, 250 * SS], fill=(200, 60, 60), width=SS)
        r = random.Random(3)
        for j in range(9): ltext(im, 290, 40 + j * 22, f'{r.randint(1, 99)},{r.randint(100, 999)}.00', 15, (30, 30, 80), FMONO, 'rm'); ltext(im, 30, 40 + j * 22, r.choice(['cerveza', 'apuestas', 'bar', 'efectivo', 'casino']), 15, (30, 30, 80), FSERI, 'lm')
        ltext(im, 390, 230, '$$$', 18, (200, 30, 30), FB, 'rm')
        _BG['ledger'] = im
    put(cv, _BG['ledger'], 360, 1010, rot=0, shadow=True)
    # rastro del dinero
    k_ = seg01(a, 1.8, 3.2)
    for i, (bx, by) in enumerate(((90, 1170), (630, 1180), (620, 900))):
        bills(cv, bx, by, 90, 44, 4)
        n = int(k_ * 14)
        for q in range(n):
            t = q / 14; px = bx + (420 - bx) * t; py = by + (1080 - by) * t; cv.ell(px - 4, py - 4, px + 4, py + 4, (230, 40, 40))
    # lupa
    mx, my = 360 + math.sin(a * 1.3) * 120, 1020 + math.cos(a) * 40
    cv.ell(mx - 50, my - 50, mx + 50, my + 50, (200, 230, 255, 60), (40, 40, 44), 6); cv.ln([(mx + 36, my + 36), (mx + 100, my + 120)], (60, 40, 20), 12)
# --- 7b el juicio ---
@elem
def e_court(cv, x, y, s, a, t_hit=3.38, **k):
    bust(cv, 360, 560, 80, 'judge', a=a)
    gpoly(cv, [(80, 720), (640, 720), (640, 1000), (80, 1000)], (120, 72, 36), (60, 32, 14), OUT, 3, gloss=.3)   # estrado
    for i in range(4): cv.rr(110 + i * 135, 750, 220 + i * 135, 970, 4, None, (70, 40, 18), 3)
    ph = clamp01((a - t_hit + .3) / .3); ang = -60 + 60 * ph if a < t_hit else 0
    if a > t_hit + .4: ang = -10
    gx, gy = 460, 700; c, s_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    hx, hy = gx + 70 * c, gy + 70 * s_; cv.ln([(gx, gy), (hx, hy)], (90, 50, 20), 9)
    gpoly(cv, [(hx - 22 * s_ - 14 * c, hy + 22 * c - 14 * s_), (hx + 22 * s_ - 14 * c, hy - 22 * c - 14 * s_), (hx + 22 * s_ + 14 * c, hy - 22 * c + 14 * s_), (hx - 22 * s_ + 14 * c, hy + 22 * c + 14 * s_)], (120, 70, 30), (60, 30, 10), OUT, 1.5)
    if t_hit < a < t_hit + .35: gdot(cv, 520, 720, 120, (255, 240, 200), int(200 * (1 - (a - t_hit) / .35)))
    man(cv, 150, 1380, 640, 'capone_n', 'stand', 1, a + 4, lite=.75)
# --- 8a Alcatraz ---
@elem
def e_alca(cv, x, y, s, a, **k):
    isl = smooth([(60, 840), (150, 760), (300, 700), (480, 690), (600, 740), (680, 830)], 5)
    gpoly(cv, isl + [(700, 860), (40, 860)], (50, 50, 56), (20, 20, 24), OUT, 2)
    gpoly(cv, [(220, 600), (520, 600), (520, 720), (220, 720)], (190, 186, 176), (110, 106, 100), OUT, 2, horiz=True)
    for i in range(10):
        for j in range(3): cv.rr(234 + i * 28, 616 + j * 32, 248 + i * 28, 634 + j * 32, 0, (255, 220, 140) if (i + j * 3) % 4 else (40, 40, 46))
    cv.rr(540, 520, 566, 720, 2, (200, 196, 186), OUT, 2); cv.poly([(536, 520), (570, 520), (553, 496)], (60, 60, 64))
    ang = a * 1.6; bx, by = 553, 530
    cv.poly([(bx, by), (bx + math.cos(ang) * 700, by + math.sin(ang) * 120 - 60), (bx + math.cos(ang) * 700, by + math.sin(ang) * 120 + 60)], (255, 240, 200, 40)); gdot(cv, bx, by, 40, (255, 240, 200), 200)
    for i in range(10):
        yy = 880 + i * 40; ph = a * 1.2 + i
        cv.ln([(-10 + (j * 80 + ph * 30) % 800 - 40, yy + math.sin(ph + j) * 4) for j in range(11)], (120, 150, 200, 50), 2)
    gdot(cv, 400, 860, 300, (255, 200, 120), 30)
# --- 8b la celda ---
@elem
def e_cell(cv, x, y, s, a, **k):
    gpoly(cv, [(140, 960), (600, 960), (600, 1010), (140, 1010)], (110, 100, 86), (60, 54, 46), OUT, 2)   # litera
    cv.rr(150, 930, 330, 962, 8, (230, 226, 214), OUT, 1.5)
    man(cv, 400, 1160, 420, 'inmate', 'sit', -1, a, hipdrop=34, arms=((40, 60), (55, 66)), lite=.8)
    J = None
    txf(cv, 430, 860, 'AZ-85', 16, (230, 230, 230), FB)
    bars(cv, 40, 680, 380, 1280, 8)
    shade(cv, [(-10, 1100), (730, 1100), (730, 1290), (-10, 1290)], (0, 0, 0), 120, 20)
# --- 8c el final ---
@elem
def e_final(cv, x, y, s, a, **k):
    gdot(cv, 360, 600, 420, (255, 200, 120), 90)
    bust(cv, 360, 740, 100, 'capone', sepia=True, a=a + 2)
    t = clamp01((a - .6) / .9); cx_ = 360 + t * 260; cy_ = 540 + t * t * 620; rot = t * 90
    if a < 2.2:
        R_ = 80; c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        T = lambda u, v: (cx_ + u * c - v * s_, cy_ + u * s_ + v * c)
        gpoly(cv, [T(-R_, 20), T(R_, 20), T(R_ * 1.1, -50), T(R_ * .5, -15), T(0, -70), T(-R_ * .5, -15), T(-R_ * 1.1, -50)], (255, 220, 110), (170, 110, 20), OUT, 2, gloss=.4, horiz=True)
        for i in range(3): px, py = T(-R_ * .6 + i * R_ * .6, 6); cv.ell(px - 7, py - 7, px + 7, py + 7, [(200, 30, 40), (40, 90, 200), (200, 30, 40)][i])
    # máquina sumadora
    gpoly(cv, [(150, 1040), (570, 1040), (610, 1250), (110, 1250)], (60, 60, 66), (20, 20, 24), OUT, 3, gloss=.3)
    for i in range(8):
        for j in range(3): cv.ell(180 + i * 48, 1090 + j * 46, 210 + i * 48, 1120 + j * 46, (220, 216, 206), OUT, 1.5)
    cv.rr(250, 960, 470, 1050, 4, (240, 236, 222), OUT, 1.5); txf(cv, 360, 1000, '$ 215.080,48', 26, (30, 30, 60), FMONO)

SEG = [
# 0 gancho
[Sh('smoke', [I('hook', 360, 640, 1.0, pop=0), I('big', 360, 420, text='AL CAPONE', col=WHT, size=64, t=0), I('chip', 360, 1170, text='ASESINATOS', col=RD, t='asesinatos')], ('fog', 'vig', 'grain'), PUSH, punch=.08),
 Sh('bar', [I('bribe', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='COMPRÓ A LA POLICÍA', col=GD, t=0.05), I('chip', 360, 1180, text='$ MILLONES $', col=GR, t='millones')], ('vig',), PUSH, tr='whip', at='compró'),
 Sh('paper', [I('tax', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='NO CAYÓ POR SUS CRÍMENES…', col=WHT, t=0.05), I('stamp', 400, 980, text='EVASIÓN DE IMPUESTOS', size=42, col=RD, t='impuestos')], ('vig',), PUSH, tr='flash', at='Pero')],
# 1 origen
[Sh('street', [I('brook', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='BROOKLYN · 1899', col=SEP, t=0.1), I('chip', 360, 1180, text='HIJO DE INMIGRANTES ITALIANOS', col=GD, t='inmigrantes')], ('dust', 'vig', 'grain'), PUSH),
 Sh('bar', [I('fight', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='UNA PELEA EN UN BAR', col=RD, t=0.05)], ('vig',), PUSH, tr='whip', shake=.5, at='pelea'),
 Sh('smoke', [I('scar', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='«SCARFACE»: 3 CORTES EN LA CARA', col=RD, t=0.05), I('stamp', 360, 1110, text='CARACORTADA', size=46, col=RD, t='Caracortada')], ('fog', 'vig'), PUSH, tr='flash', at='desde')],
# 2 Prohibición y Chicago
[Sh('paper', [I('prohib', 360, 640, 1.0, pop=0, t_ban=2.02), I('chip', 360, 1210, text='1920: LEY SECA, ALCOHOL PROHIBIDO', col=RD, t=0.1)], ('vig',), PUSH),
 Sh('chicago', [I('chicago', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='EL NEGOCIO DE SU VIDA', col=GD, t='negocio'), I('big', 360, 1170, text='VENDER LO PROHIBIDO', col=WHT, size=40, t='vender')], ('vig',), PUSH, tr='whip', at='Capone')],
# 3 el imperio
[Sh('office', [I('boss', 360, 640, 1.0, pop=0), I('chip', 360, 1230, text='CON SOLO 26 AÑOS', col=WHT, t=0.2), I('stamp', 360, 1110, text='EL JEFE', size=50, col=GD, t='jefe')], ('vig', 'dust'), PUSH),
 Sh('map', [I('empire', 360, 640, 1.0, pop=0, tb=1.66, tc=2.61), I('chip', 360, 1200, text='CERVECERÍAS · BARES · APUESTAS', col=RD, t=0.1)], ('vig',), FLAT, tr='whip', at='cervecerías'),
 Sh('dark', [I('money', 360, 640, 1.0, pop=0), I('counter', 360, 520, .8, to=100000000, dur=1.3, pre='$', sub='AL AÑO', col=GR, t=0.1)], ('vig',), PUSH, tr='flash', at='unos')],
# 4 tapadera y sobornos
[Sh('wall', [I('card', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='SU TARJETA DE VISITA', col=WHT, t=0.1)], ('vig', 'dust'), PUSH),
 Sh('office', [I('bribes', 360, 640, 1.0, pop=0, t1=.95, t2=1.52, t3=2.09), I('chip', 360, 470, text='SOBORNOS', col=GD, t=0.05)], ('vig',), FLAT, tr='whip', at='sobornaba')],
# 5 San Valentín
[Sh('snow', [I('garage', 360, 640, 1.0, pop=0, t_in=2.71), I('chip', 360, 1210, text='HOMBRES DISFRAZADOS DE POLICÍAS', col=CY, t='vestidos')], ('snow', 'vig'), PUSH),
 Sh('snow', [I('flash', 360, 640, 1.0, pop=0), I('chip', 360, 380, text='7 HOMBRES FUSILADOS', col=RD, t=0.05), I('paper', 360, 640, 1.0, pop=0, t='masacre')], ('snow', 'vig'), PUSH, tr='flash', shake=.8, at='fusilaron')],
# 6 Florida y enemigo público
[Sh('miami', [I('florida', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='COARTADA: MIAMI, FLORIDA', col=WHT, t=0.1), I('chip', 360, 560, text='NADIE PUDO PROBAR NADA', col=RD, t='nadie')], ('vig',), PUSH),
 Sh('wall', [I('wanted', 360, 640, 1.0, pop=0), I('stamp', 360, 1180, text='ENEMIGO PÚBLICO Nº 1', size=32, col=RD, t='enemigo')], ('vig', 'grain'), PUSH, tr='whip', at='Pero')],
# 7 el contable y la condena
[Sh('office', [I('ledger', 360, 640, 1.0, pop=0), I('chip', 360, 420, text='SIGUIERON SU DINERO', col=GD, t='siguió')], ('vig', 'dust'), PUSH),
 Sh('court', [I('court', 360, 640, 1.0, pop=0, t_hit=3.38), I('chip', 360, 420, text='1931 · EVASIÓN DE IMPUESTOS', col=WHT, t=0.1), I('stamp', 400, 1150, text='CULPABLE · 11 AÑOS', size=42, col=RD, t='once')], ('vig',), PUSH, tr='whip', at='mil')],
# 8 final
[Sh('sea', [I('alca', 360, 640, 1.0, pop=0), I('chip', 360, 420, text='ALCATRAZ', col=WHT, t=0.1)], ('fog', 'vig'), PUSH),
 Sh('cell', [I('cell', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='ENFERMO DE SÍFILIS', col=RD, t=0.05), I('chip', 360, 1210, text='MURIÓ EN 1947 · 48 AÑOS', col=WHT, t='murió')], ('vig',), PUSH, tr='whip', at='sífilis'),
 Sh('black', [I('final', 360, 640, 1.0, pop=0), I('big', 360, 420, text='DERROTADO POR', col=WHT, size=46, t='derrotado'), I('big', 360, 490, text='UN CONTADOR', col=GD, size=58, t='contador')], ('vig', 'grain'), PUSH, tr='flash', at='rey')],
]

if __name__ == '__main__': run(SEG, KEYS)
