import sys, importlib.util; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/titanic', '/home/user/jose/serie2/monalisa', '/home/user/jose/serie2/oro']
_sp = importlib.util.spec_from_file_location('fbs', '/home/user/jose/serie2/facebook/story.py'); fbs = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(fbs)
from kit import *
import kit
import front as F
from front import fig
from ship import gdot
from gold import fbm
I, Sh, ease, pill = fbs.I, fbs.Sh, fbs.ease, fbs.pill
txf, clamp01, seg01, pop, sparkle, cached, paste_bg, up, sub_cv = fbs.txf, fbs.clamp01, fbs.seg01, fbs.pop, fbs.sparkle, fbs.cached, fbs.paste_bg, fbs.up, fbs.sub_cv
vgrad, spot, card_layer, ltext, put, _BG = fbs.vgrad, fbs.spot, fbs.card_layer, fbs.ltext, fbs.put, fbs._BG
laptop, globe, bighead, browser, calendar = fbs.laptop, fbs.globe, fbs.bighead, fbs.browser, fbs.calendar
FB, FR, FSERIF, FSERI, FMONO = fbs.FB, fbs.FR, fbs.FSERIF, fbs.FSERI, fbs.FMONO
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
RQ.FADE_IN = 0
XX, YY = fbs.XX, fbs.YY
SS = R.S; TAU = 2 * math.pi
OR = (255, 153, 0); AZ = (35, 47, 62); WHT = (255, 255, 255); RD = (236, 60, 60); GR = (110, 230, 150); GD = (255, 210, 90); CY = (90, 200, 255)
CARD = (196, 160, 110); OUT = (24, 20, 18)
KEYS = {'libros', 'internet', 'todo', 'mil', 'novecientos', 'noventa', 'cuatro', 'wall', 'street', 'sueldo', 'jeff', 'bezos', 'treinta', 'dos', 'ciento',
        'renunció', 'seattle', 'plan', 'garaje', 'puertas', 'cadabra', 'cadáver', 'amazon', 'río', 'julio', 'cinco', 'primer', 'libro', 'campana',
        'cincuenta', 'cuarenta', 'países', 'burbuja', 'explotó', 'acciones', 'muerta', 'rindió', 'música', 'películas', 'electrónica', 'juguetes',
        'prime', 'nube', 'kindle', 'almacenes', 'robots', 'ricas', 'cientos', 'millones', 'productos'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.14, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5)
SH = (0, 0, 0, 170)
def stxt(cv, x, y, t, sz, col, path=FB):
    txf(cv, x + 3, y + 3, t, sz, SH, path); txf(cv, x, y, t, sz, col, path)

# ======================= personajes (todos de frente) =======================
F.KINDS.update({
    'jeffws': dict(jacket=(30, 38, 66), shirt=(240, 240, 236), pants=(30, 38, 66), tie=(170, 30, 40), hair=(70, 50, 36), skin=(236, 198, 166), eyes=(70, 90, 70), shoes=(20, 18, 18)),
    'jeff':   dict(shirt=(110, 150, 205), pants=(196, 176, 136), hair=(70, 50, 36), skin=(236, 198, 166), eyes=(70, 90, 70), shoes=(90, 60, 40)),
    'jeffb':  dict(jacket=(26, 26, 30), shirt=(236, 236, 236), pants=(26, 26, 30), hairstyle='bald', hair=(120, 100, 86), skin=(232, 192, 160), eyes=(70, 90, 70), shoes=(16, 14, 14)),
    'mack':   dict(shirt=(190, 80, 90), pants=(50, 60, 90), hairstyle='long', hair=(60, 40, 28), skin=(240, 206, 176), eyes=(80, 60, 40)),
    'trader': dict(jacket=(60, 62, 70), shirt=(236, 236, 236), pants=(60, 62, 70), tie=(40, 80, 160), hair=(150, 110, 60), skin=(240, 206, 178)),
    'emp0':   dict(shirt=(90, 150, 100), pants=(60, 60, 70), hair=(150, 70, 30), skin=(240, 210, 180), hairstyle='long'),
    'emp1':   dict(shirt=(230, 180, 70), pants=(50, 60, 100), hair=(30, 24, 20), skin=(170, 120, 86), glasses=True),
    'emp2':   dict(shirt=(240, 240, 236), pants=(40, 40, 46), hair=(200, 160, 90), skin=(236, 200, 168), beard=True),
})

# ======================= fondos =======================
def bg_trade(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((24, 30, 44), (60, 68, 86)) * (.5 + .7 * spot(360, 600, 800, 1.1))[..., None]
        im = up(a_); c = sub_cv(im)
        for i in range(3):
            for j in range(2):
                x0, y0 = 40 + i * 220, 330 + j * 170
                c.rr(x0, y0, x0 + 200, y0 + 140, 6, (10, 14, 20), (90, 96, 110), 4)
                r = random.Random(i * 7 + j); v = 70; pts = []
                for q in range(16): v += r.uniform(-14, 16); v = min(120, max(14, v)); pts.append((x0 + 10 + q * 12, y0 + 130 - v))
                c.ln(pts, (60, 220, 120) if (i + j) % 2 == 0 else (240, 80, 70), 3)
        c.rr(-10, 980, 730, 1290, 0, (70, 52, 40)); c.ln([(-10, 982), (730, 982)], (120, 90, 64), 4)
        return im
    paste_bg(cv, cached('trade', mk))
    r = random.Random(int(lt * 2))
    tick = ''.join(r.choice(['AAPL ▲', 'IBM ▼', 'MSFT ▲', 'DJI ▲', 'NYSE ▼', 'GE ▲']) + '  ' for _ in range(8))
    cv.rr(-10, 680, 730, 730, 0, (10, 10, 14)); txf(cv, 360 - (lt * 80) % 200 + 100, 705, tick, 22, (255, 200, 60), FMONO)
def bg_road(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((120, 180, 240), (250, 220, 180), 1.0); im = up(a_); c = sub_cv(im)
        c.poly([(-10, 640), (120, 470), (260, 600), (420, 430), (600, 590), (730, 500), (730, 660), (-10, 660)], (120, 140, 170))
        c.poly([(-10, 660), (730, 660), (730, 1290), (-10, 1290)], (150, 160, 110))
        c.poly([(330, 660), (390, 660), (760, 1290), (-40, 1290)], (70, 72, 78))
        return im
    paste_bg(cv, cached('road', mk))
    for i in range(7):
        t = ((i / 7) + lt * .5) % 1; y0 = 660 + (t ** 2) * 640; y1 = 660 + (min(1, t + .06) ** 2) * 640; w0 = 2 + t * 14
        cv.poly([(360 - w0 / 2, y0), (360 + w0 / 2, y0), (360 + w0 / 2 * 1.1, y1), (360 - w0 / 2 * 1.1, y1)], (250, 220, 90))
def bg_garage(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 21, ((6, 10, 1), (24, 30, .4)))
        a_ = np.array((168, 160, 150), np.float32) * (.82 + .22 * n[..., None]); a_ *= (.3 + .85 * spot(360, 560, 760, 1.2))[..., None]
        im = up(a_); c = sub_cv(im)
        for j in range(5): c.ln([(0, 330 + j * 4), (720, 330 + j * 4)], (120, 112, 104, 120), 1)
        for x0 in (30, 560):   # estanterías con cajas
            c.rr(x0, 380, x0 + 130, 920, 0, None, (90, 70, 50), 5)
            for j in range(4):
                c.ln([(x0, 500 + j * 130), (x0 + 130, 500 + j * 130)], (110, 84, 60), 6)
                for b in range(2): c.rr(x0 + 10 + b * 60, 440 + j * 130, x0 + 60 + b * 60, 498 + j * 130, 2, CARD, OUT, 2)
        c.rr(-10, 940, 730, 1290, 0, (120, 116, 110)); c.ln([(-10, 942), (730, 942)], (90, 86, 80), 4)
        return im
    paste_bg(cv, cached('garage', mk))
    sw = math.sin(lt * 1.3) * 6
    cv.ln([(360, 320), (360 + sw, 400)], (40, 40, 40), 2); gdot(cv, 360 + sw, 412, 220, (255, 220, 140), 70); cv.ell(348 + sw, 398, 372 + sw, 428, (255, 240, 190))
def bg_jungle(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 41, ((5, 8, 1), (16, 26, .5), (40, 60, .25)))
        a_ = np.array((40, 110, 50), np.float32) * (.6 + .6 * n[..., None])
        t = np.linspace(0, 1, 1280)[:, None]; cx = 360 + np.sin(t * 9) * 220 * (1 - t * .4)
        d = np.abs(XX - cx); wid = 30 + 120 * (YY / 1280)
        riv = np.clip(1 - d / wid, 0, 1) ** .4
        a_ = a_ * (1 - riv[..., None]) + np.array((120, 160, 190)) * riv[..., None] * (.8 + .3 * n[..., None])
        a_ *= (.5 + .6 * spot(360, 640, 900, 1.0))[..., None]
        return up(a_)
    paste_bg(cv, cached('jungle', mk))
def bg_ware(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((60, 66, 80), (130, 130, 136)); im = up(a_); c = sub_cv(im)
        for j in range(8): c.ln([(-10, 380 + j * 20), (730, 380 + j * 20)], (90, 96, 110), 2)
        for x0 in (0, 470):
            for j in range(5):
                y0 = 440 + j * 110; c.rr(x0, y0, x0 + 250, y0 + 8, 0, (230, 120, 40))
                for b in range(5): c.rr(x0 + 8 + b * 48, y0 - 70, x0 + 48 + b * 48, y0, 2, CARD, OUT, 2)
            for xx in (x0 + 4, x0 + 240): c.rr(xx, 360, xx + 8, 1000, 0, (40, 80, 160))
        c.rr(-10, 1000, 730, 1290, 0, (170, 170, 172)); c.ln([(-10, 1002), (730, 1002)], (110, 110, 114), 4)
        for j in range(6): c.ln([(-10, 1040 + j * 44), (730, 1040 + j * 44)], (250, 210, 60, 90), 3)
        return im
    paste_bg(cv, cached('ware', mk))
kit.BG.update({'trade': bg_trade, 'road': bg_road, 'garage': bg_garage, 'jungle': bg_jungle, 'ware': bg_ware})

# ======================= utilidades =======================
def box(cv, x, y, w, h=None, smile=True, tape=True):
    h = h or w * .8; d = w * .22
    cv.poly([(x - w / 2, y - h / 2), (x - w / 2 + d, y - h / 2 - d * .7), (x + w / 2 + d, y - h / 2 - d * .7), (x + w / 2, y - h / 2)], (214, 178, 126)); cv.ln([(x - w / 2, y - h / 2), (x - w / 2 + d, y - h / 2 - d * .7), (x + w / 2 + d, y - h / 2 - d * .7), (x + w / 2, y - h / 2)], OUT, 2)
    cv.poly([(x + w / 2, y - h / 2), (x + w / 2 + d, y - h / 2 - d * .7), (x + w / 2 + d, y + h / 2 - d * .7), (x + w / 2, y + h / 2)], (160, 126, 84)); cv.ln([(x + w / 2, y - h / 2), (x + w / 2 + d, y - h / 2 - d * .7), (x + w / 2 + d, y + h / 2 - d * .7), (x + w / 2, y + h / 2)], OUT, 2)
    cv.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 2, CARD, OUT, 2)
    if tape: cv.rr(x - w * .08, y - h / 2, x + w * .08, y - h * .1, 0, (226, 196, 150))
    if smile: smile_arrow(cv, x, y + h * .12, w * .5, max(2, w * .035))
def smile_arrow(cv, x, y, w, th, col=(30, 30, 34)):
    pts = [(x - w / 2 + w * t, y + math.sin(t * math.pi) * w * .22) for t in np.linspace(0, 1, 14)]
    cv.ln(pts, col, th)
    ex, ey = pts[-1]; cv.poly([(ex - w * .14, ey - w * .02), (ex + w * .04, ey - w * .08), (ex - w * .02, ey + w * .1)], col)
def amz_logo(cv, x, y, sz, col=WHT, scol=OR):
    stxt(cv, x, y, 'amazon', sz, col, FB)
    pts = [(x - sz * 1.4 + sz * 2.4 * t, y + sz * .55 + math.sin(t * math.pi) * sz * .3) for t in np.linspace(0, 1, 18)]
    cv.ln(pts, scol, sz * .14); ex, ey = pts[-1]
    cv.poly([(ex - sz * .25, ey - sz * .12), (ex + sz * .12, ey - sz * .16), (ex - sz * .02, ey + sz * .2)], scol)
def book(cv, x, y, w, col=(170, 40, 50), ang=0):
    h = w * 1.35
    cv.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 3, col, OUT, 2); cv.rr(x - w / 2, y - h / 2, x - w / 2 + w * .12, y + h / 2, 2, tuple(int(c * .7) for c in col))
    cv.rr(x - w * .25, y - h * .3, x + w * .35, y - h * .18, 0, (240, 220, 160))
    cv.rr(x + w / 2 - 2, y - h / 2 + 4, x + w / 2 + 4, y + h / 2 - 2, 0, (246, 242, 230), OUT, 1)
def crt(cv, x, y, w, scr=None, a=0):
    h = w * .78
    cv.rr(x - w / 2, y - h, x + w / 2, y, 12, (226, 218, 196), OUT, 3); cv.rr(x - w / 2 + 16, y - h + 16, x + w / 2 - 16, y - 34, 6, (20, 40, 30))
    if scr: scr(cv, x - w / 2 + 22, y - h + 22, x + w / 2 - 22, y - 40, a)
    cv.rr(x - w * .2, y, x + w * .2, y + 26, 3, (210, 202, 180), OUT, 2); cv.ell(x + w / 2 - 34, y - 26, x + w / 2 - 24, y - 16, (60, 200, 90))
def door_desk(cv, x, y, w):
    cv.rr(x - w / 2, y, x + w / 2, y + 34, 2, (176, 128, 80), OUT, 3)
    for i in range(3): cv.rr(x - w / 2 + 30 + i * (w - 60) / 3, y + 6, x - w / 2 + 20 + (i + 1) * (w - 60) / 3, y + 28, 2, None, (130, 90, 56), 2)
    cv.ell(x + w / 2 - 30, y + 10, x + w / 2 - 16, y + 24, (220, 190, 90), OUT, 1.5)   # pomo de la puerta
    for lx in (x - w / 2 + 50, x + w / 2 - 50):
        cv.poly([(lx - 6, y + 34), (lx + 6, y + 34), (lx + 34, y + 250), (lx + 22, y + 250)], (150, 110, 70)); cv.poly([(lx - 6, y + 34), (lx + 6, y + 34), (lx - 22, y + 250), (lx - 34, y + 250)], (150, 110, 70))
        cv.ln([(lx - 26, y + 160), (lx + 26, y + 160)], (130, 90, 56), 6)
def bell(cv, x, y, s, a, ring=0.0):
    sw = math.sin(a * 30) * 12 * ring
    cx = x + sw
    cv.poly([(cx - s * .5, y + s * .45), (cx - s * .38, y - s * .1), (cx - s * .2, y - s * .4), (cx + s * .2, y - s * .4), (cx + s * .38, y - s * .1), (cx + s * .5, y + s * .45)], (230, 180, 60)); cv.ln([(cx - s * .5, y + s * .45), (cx - s * .38, y - s * .1), (cx - s * .2, y - s * .4), (cx + s * .2, y - s * .4), (cx + s * .38, y - s * .1), (cx + s * .5, y + s * .45), (cx - s * .5, y + s * .45)], OUT, 3)
    cv.rr(cx - s * .56, y + s * .42, cx + s * .56, y + s * .54, 4, (200, 150, 40), OUT, 2); cv.ell(cx - s * .1, y + s * .5, cx + s * .1, y + s * .68, (180, 130, 30), OUT, 2)
    cv.ell(cx - s * .08, y - s * .55, cx + s * .08, y - s * .38, (200, 150, 40), OUT, 2)
    cv.poly([(cx - s * .25, y - s * .3), (cx - s * .1, y - s * .35), (cx - s * .3, y + s * .3)], (255, 240, 180, 160))
    if ring > 0:
        for i in range(3):
            r_ = s * (.7 + i * .2); al = int(200 * ring * (1 - i * .3))
            cv.ln([(x - r_, y - s * .1 - i * 10), (x - r_ - 20, y - s * .3 - i * 10)], (255, 230, 120, al), 4); cv.ln([(x + r_, y - s * .1 - i * 10), (x + r_ + 20, y - s * .3 - i * 10)], (255, 230, 120, al), 4)
def car_front(cv, x, y, w, a):
    h = w * .62; bob = math.sin(a * 9) * 2; y = y + bob
    shade = (0, 0, 0, 90); cv.ell(x - w * .6, y + h * .38, x + w * .6, y + h * .52, shade)
    for sx in (-1, 1): cv.rr(x + sx * w * .42 - 26, y + h * .2, x + sx * w * .42 + 26, y + h * .48, 8, (24, 24, 26), OUT, 2)
    cv.poly([(x - w * .32, y - h * .62), (x + w * .32, y - h * .62), (x + w * .44, y - h * .16), (x - w * .44, y - h * .16)], (60, 100, 150))   # techo + parabrisas
    cv.poly([(x - w * .29, y - h * .56), (x + w * .29, y - h * .56), (x + w * .39, y - h * .2), (x - w * .39, y - h * .2)], (150, 190, 220))
    return h, y
def car_body(cv, x, y, w, a):
    h = w * .62
    cv.poly([(x - w * .5, y - h * .18), (x + w * .5, y - h * .18), (x + w * .52, y + h * .32), (x - w * .52, y + h * .32)], (200, 60, 50)); cv.ln([(x - w * .5, y - h * .18), (x + w * .5, y - h * .18), (x + w * .52, y + h * .32), (x - w * .52, y + h * .32), (x - w * .5, y - h * .18)], OUT, 3)
    cv.ln([(x - w * .44, y - h * .16), (x - w * .32, y - h * .62), (x + w * .32, y - h * .62), (x + w * .44, y - h * .16)], OUT, 3)
    for sx in (-1, 1):
        cv.ell(x + sx * w * .36 - 30, y - h * .05, x + sx * w * .36 + 30, y + h * .1, (255, 250, 220), OUT, 2); gdot(cv, x + sx * w * .36, y + h * .02, 70, (255, 240, 180), 80)
    cv.rr(x - w * .18, y - h * .02, x + w * .18, y + h * .14, 6, (40, 40, 44), OUT, 2)
    for j in range(3): cv.ln([(x - w * .16, y + h * (.02 + j * .04)), (x + w * .16, y + h * (.02 + j * .04))], (110, 110, 116), 2)
    cv.rr(x - w * .54, y + h * .24, x + w * .54, y + h * .34, 6, (180, 180, 186), OUT, 2); cv.rr(x - 50, y + h * .18, x + 50, y + h * .26, 2, (250, 250, 240), OUT, 1.5); txf(cv, x, y + h * .22, 'WA · 1994', 14, (30, 60, 140))
def bust(cv, x, y, u, kind, a, mouth='smile', look=(0, 0), brows=0, col=None):
    K = dict(F.KINDS['base']); K.update(F.KINDS[kind]); c = col or K.get('jacket') or K['shirt']
    cv.poly([(x - u * 14, y + u * 14), (x - u * 10, y + u * 8), (x + u * 10, y + u * 8), (x + u * 14, y + u * 14), (x + u * 15, y + u * 30), (x - u * 15, y + u * 30)], c)
    cv.rr(x - u * 3, y + u * 4, x + u * 3, y + u * 10, 2, K['skin'])
    bighead(cv, x, y, u, kind, a, mouth, look, brows)
def chart(cv, x0, y0, x1, y1, vals, k, col, grid=True):
    cv.rr(x0, y0, x1, y1, 10, (14, 20, 34, 220), (90, 110, 150), 2)
    if grid:
        for j in range(1, 4): cv.ln([(x0 + 10, y0 + (y1 - y0) * j / 4), (x1 - 10, y0 + (y1 - y0) * j / 4)], (60, 80, 110, 120), 1)
    n = len(vals); m = max(vals); pts = []
    for i, v in enumerate(vals):
        if i / (n - 1) > k: break
        pts.append((x0 + 20 + (x1 - x0 - 40) * i / (n - 1), y1 - 20 - (y1 - y0 - 40) * v / m))
    if len(pts) > 1:
        cv.poly(pts + [(pts[-1][0], y1 - 10), (pts[0][0], y1 - 10)], col + (50,)); cv.ln(pts, col, 6); gdot(cv, pts[-1][0], pts[-1][1], 40, col, 150)
    return pts
def icon(cv, kind, x, y, s, a=0):
    if kind == 'book': book(cv, x, y, s * .9, (170, 40, 50))
    elif kind == 'tv':
        cv.rr(x - s, y - s * .7, x + s, y + s * .5, 6, (30, 30, 34), OUT, 2); cv.rr(x - s * .88, y - s * .6, x + s * .88, y + s * .4, 2, (70, 150, 230)); cv.ln([(x - s * .3, y + s * .7), (x + s * .3, y + s * .7)], OUT, 4)
    elif kind == 'shoe':
        cv.poly([(x - s, y + s * .4), (x - s, y - s * .3), (x - s * .4, y - s * .3), (x, y), (x + s, y + s * .1), (x + s, y + s * .4)], (230, 70, 60)); cv.rr(x - s * 1.02, y + s * .35, x + s * 1.02, y + s * .55, 4, WHT, OUT, 2)
    elif kind == 'phone':
        cv.rr(x - s * .5, y - s, x + s * .5, y + s, s * .15, (30, 30, 34), OUT, 2); cv.rr(x - s * .42, y - s * .86, x + s * .42, y + s * .8, 4, (90, 190, 230))
    elif kind == 'guitar':
        cv.ell(x - s * .6, y - s * .1, x + s * .6, y + s * .9, (200, 120, 50), OUT, 2); cv.ell(x - s * .45, y - s * .6, x + s * .45, y + s * .2, (200, 120, 50), OUT, 2); cv.ell(x - s * .18, y + s * .2, x + s * .18, y + s * .56, (60, 30, 10)); cv.rr(x - s * .08, y - s * 1.4, x + s * .08, y - s * .4, 2, (90, 50, 20), OUT, 1.5)
    elif kind == 'bear':
        for sx in (-1, 1): cv.ell(x + sx * s * .55 - s * .25, y - s * .85, x + sx * s * .55 + s * .25, y - s * .35, (170, 110, 60), OUT, 2)
        cv.ell(x - s * .65, y - s * .7, x + s * .65, y + s * .5, (180, 120, 66), OUT, 2); cv.ell(x - s * .28, y - s * .05, x + s * .28, y + s * .35, (230, 190, 140))
        for sx in (-1, 1): cv.ell(x + sx * s * .25 - 5, y - s * .3 - 5, x + sx * s * .25 + 5, y - s * .3 + 5, OUT)
        cv.ell(x - 6, y + s * .02, x + 6, y + s * .14, OUT)
    elif kind == 'note':
        cv.ell(x - s * .7, y + s * .3, x - s * .1, y + s * .8, (250, 210, 90), OUT, 2); cv.ell(x + s * .1, y + s * .1, x + s * .7, y + s * .6, (250, 210, 90), OUT, 2)
        cv.poly([(x - s * .2, y + s * .5), (x - s * .1, y + s * .5), (x - s * .1, y - s * .6), (x + s * .7, y - s * .8), (x + s * .7, y + s * .35), (x + s * .6, y + s * .35), (x + s * .6, y - s * .55), (x - s * .1, y - s * .35), (x - s * .1, y + s * .5)], (250, 210, 90)); cv.ln([(x - s * .1, y + s * .5), (x - s * .1, y - s * .6), (x + s * .7, y - s * .8), (x + s * .7, y + s * .35)], OUT, 2)
    elif kind == 'film':
        cv.rr(x - s, y - s * .3, x + s, y + s * .7, 4, (30, 30, 34), OUT, 2)
        cv.poly([(x - s, y - s * .35), (x + s * .95, y - s * .75), (x + s, y - s * .5), (x - s, y - s * .1)], (240, 240, 240)); cv.ln([(x - s, y - s * .35), (x + s * .95, y - s * .75), (x + s, y - s * .5), (x - s, y - s * .1), (x - s, y - s * .35)], OUT, 2)
        for i in range(4): cv.ln([(x - s * .6 + i * s * .45, y - s * .42 + i * -.06 * s), (x - s * .4 + i * s * .45, y - s * .2 - i * .06 * s)], OUT, 6)
    elif kind == 'robot':
        cv.rr(x - s * .5, y - s * .9, x + s * .5, y - s * .2, 6, (180, 186, 196), OUT, 2); cv.rr(x - s * .6, y - s * .2, x + s * .6, y + s * .8, 6, (90, 140, 210), OUT, 2)
        for sx in (-1, 1): cv.ell(x + sx * s * .22 - 7, y - s * .65, x + sx * s * .22 + 7, y - s * .5, (60, 230, 255))
        cv.ln([(x, y - s * .9), (x, y - s * 1.15)], OUT, 3); cv.ell(x - 6, y - s * 1.22, x + 6, y - s * 1.1, RD)
def cloud(cv, x, y, s, col=(230, 240, 255)):
    for dx, dy, r in ((-.55, .1, .4), (0, -.15, .55), (.55, .1, .4), (0, .2, .45)):
        cv.ell(x + dx * s - r * s, y + dy * s - r * s, x + dx * s + r * s, y + dy * s + r * s, col)
    cv.ln([(x - s * .95, y + s * .5), (x + s * .95, y + s * .5)], col, 4)
def kindle(cv, x, y, s, a=0):
    cv.rr(x - s * .6, y - s, x + s * .6, y + s, s * .1, (30, 30, 34), OUT, 2); cv.rr(x - s * .48, y - s * .86, x + s * .48, y + s * .74, 4, (230, 228, 216))
    for j in range(9): cv.ln([(x - s * .38, y - s * .7 + j * s * .16), (x + s * .38 - (j % 3) * 10, y - s * .7 + j * s * .16)], (90, 90, 90), 3)
    txf(cv, x, y + s * .87, 'kindle', s * .12, (160, 160, 170), FR)

# ======================= escenas =======================
# 0a gancho: un libro que se convierte en "casi todo"
@elem
def e_hook(cv, x, y, s, a, **k):
    gdot(cv, 360, 760, 420, (255, 170, 60), 70)
    kinds = ['tv', 'shoe', 'phone', 'guitar', 'bear', 'note', 'film', 'robot', 'tv', 'phone']
    for i, kd in enumerate(kinds):
        t0 = .2 + i * .22; p = pop(a, t0)
        if p <= 0: continue
        ang = i / len(kinds) * TAU + a * .35; R_ = 250 + 20 * math.sin(a * 2 + i)
        icon(cv, kd, 360 + math.cos(ang) * R_ * .95, 770 + math.sin(ang) * R_ * 1.05, 46 * p, a)
    box(cv, 360, 800, 230 + 10 * math.sin(a * 3))
    bk = 1 - seg01(a, .2, 1.0)
    if bk > .02:
        book(cv, 360, 620 - (1 - bk) * 160, 110 * bk + 1, (170, 40, 50))
    stxt(cv, 360, 395, 'UNA LIBRERÍA ONLINE', 40, WHT)
    k_ = pop(a, 2.6)
    if k_ > 0: stxt(cv, 360, 452, '→ VENDE CASI TODO', max(4, int(44 * k_)), OR)
    n = int(10 ** (0 + 8.5 * clamp01(a / 3.2)))
    stxt(cv, 360, 1100, f'{n:,}'.replace(',', '.'), 60, GD)
    txf(cv, 360, 1150, 'LIBRO' if n == 1 else 'PRODUCTOS', 24, (255, 220, 170))
# 0b Wall Street 1994
@elem
def e_wall(cv, x, y, s, a, **k):
    fig(cv, 170, 1170, 440, 'trader', a + 1, arms=((60, 80), (10, 0)), mouth='talk')
    fig(cv, 560, 1170, 440, 'trader', a + 2, arms=((10, 0), (60, 80)), mouth='open')
    fig(cv, 360, 1240, 600, 'jeffws', a, arms=((15, 0), (15, 0)), mouth='smile', look=(0, .2))
    cv.rr(-10, 1150, 730, 1290, 0, (80, 60, 46)); cv.ln([(-10, 1152), (730, 1152)], (130, 96, 70), 4)
# 1a la gráfica de internet
@elem
def e_growth(cv, x, y, s, a, **k):
    vals = [1, 1.2, 1.6, 2.4, 4, 7, 12, 22, 40, 70, 120]
    pts = chart(cv, 60, 520, 660, 850, vals, seg01(a, 1.6, 4.2), GR)
    txf(cv, 110, 550, 'INTERNET', 22, (160, 200, 170), FB, 'lm')
    if pts: sparkle(cv, pts[-1][0], pts[-1][1], 10 * (1 + .3 * math.sin(a * 8)))
    gdot(cv, 360, 1060, 300, (120, 170, 255), 110)
    bust(cv, 360, 990, 5.6, 'jeffws', a, 'o' if a > 2.4 else 'neutral', (0, -.6), 1 if a > 2.4 else 0)
    gdot(cv, 360, 650, 260, (80, 255, 140), int(60 * seg01(a, 2, 4)))
# 1b viaje en coche hasta Seattle
@elem
def e_trip(cv, x, y, s, a, **k):
    X, Y, W = 360, 900, 600
    h, yy = car_front(cv, X, Y, W, a)
    bust(cv, X - 115, yy - h * .42, 4.0, 'mack', a, 'smile', (0, 0))
    bust(cv, X + 115, yy - h * .42, 4.0, 'jeff', a + 1, 'talk', (0, .5))
    cv.rr(X + 40, yy - h * .2, X + 190, yy - h * .14, 2, (60, 60, 66))   # portátil en sus piernas
    cv.poly([(X - W * .44, yy - h * .16), (X + W * .44, yy - h * .16), (X + W * .5, yy - h * .18), (X - W * .5, yy - h * .18)], (200, 60, 50))
    cv.poly([(X - W * .32, yy - h * .62), (X - W * .28, yy - h * .56), (X - W * .39, yy - h * .2), (X - W * .44, yy - h * .16)], (200, 60, 50)); cv.poly([(X + W * .32, yy - h * .62), (X + W * .28, yy - h * .56), (X + W * .39, yy - h * .2), (X + W * .44, yy - h * .16)], (200, 60, 50))
    cv.poly([(X - W * .29, yy - h * .56), (X - W * .1, yy - h * .56), (X - W * .25, yy - h * .2), (X - W * .35, yy - h * .2)], (255, 255, 255, 50))
    car_body(cv, X, yy, W, a)
    # plan de negocio flotando
    k_ = seg01(a, 1.0, 1.6)
    if k_ > 0:
        cv.rr(470, 470, 680, 640, 4, (250, 248, 240, int(240 * k_)), OUT, 2); txf(cv, 575, 495, 'PLAN', 22, (30, 30, 40, int(255 * k_)))
        for j in range(5): cv.ln([(490, 525 + j * 22), (660 - (j % 2) * 40, 525 + j * 22)], (120, 120, 130, int(255 * k_)), 3)
# 2a el garaje y los escritorios-puerta
@elem
def e_garage(cv, x, y, s, a, **k):
    fig(cv, 360, 1220, 560, 'jeff', a, arms=((25, -80), (25, -80)), mouth='smile', look=(0, .4))
    door_desk(cv, 360, 900, 520)
    crt(cv, 190, 900, 190, None, a)
    for i in range(4): book(cv, 545 + (i % 2) * 6, 880 - i * 24, 40, [(170, 40, 50), (40, 90, 160), (60, 140, 80), (220, 160, 40)][i])
    if a > 2.9:
        k_ = pop(a, 2.9); cv.ln([(620, 1000), (560, 916)], (255, 220, 80), 4 * k_)
        pill(cv, 600, 1030, 'ESCRITORIO = PUERTA', GD, 20)
# 2b Cadabra
@elem
def e_cadabra(cv, x, y, s, a, t_x=99, **k):
    gdot(cv, 360, 640, 400, (180, 120, 255), 80)
    cv.rr(90, 520, 630, 720, 14, (40, 30, 70), (200, 170, 255), 4)
    stxt(cv, 360, 620, 'CADABRA.COM', 56, (230, 210, 255))
    for i in range(6):
        ang = a * 1.5 + i; sparkle(cv, 360 + math.cos(ang) * 300, 620 + math.sin(ang * 1.3) * 140, 6 + 3 * math.sin(a * 5 + i))
    fig(cv, 360, 1270, 420, 'jeff', a, arms=((130, 20), (130, 20)), mouth='open')
# 3a "suena a cadáver"
@elem
def e_cadaver(cv, x, y, s, a, **k):
    cv.rr(90, 520, 630, 720, 14, (40, 30, 70), (200, 170, 255), 4)
    stxt(cv, 360, 620, 'CADABRA.COM', 56, (230, 210, 255))
    k_ = seg01(a, .7, 1.1)
    if k_ > 0: cv.ln([(110, 680), (110 + 500 * k_, 560)], RD, 12)
    fig(cv, 340, 1290, 380, 'jeff', a, arms=((40, 70), (40, 70)), mouth='o' if a > .7 else 'neutral', brows=1)
    # abogado que lo oye mal
    fig(cv, 600, 1290, 360, 'trader', a + 1, arms=((10, 0), (100, 40)), mouth='open', brows=-1)
# 3b Amazon: el río
@elem
def e_river(cv, x, y, s, a, **k):
    k_ = pop(a, .1)
    cv.rr(60, 560, 660, 760, 20, (35, 47, 62, 220), OR, 4)
    if k_ > 0: amz_logo(cv, 360, 630, int(80 * min(k_, 1.1)))
    pill(cv, 360, 860, 'EL RÍO MÁS GRANDE DEL MUNDO', CY, 24) if a > .9 else None
# 3c primer libro, julio 1995
@elem
def e_first(cv, x, y, s, a, **k):
    calendar(cv, 130, 490, '16', 'JUL', 1995)
    def scr(c, x0, y0, x1, y1, a_):
        c.rr(x0, y0, x1, y1, 0, (255, 255, 255)); c.rr(x0, y0, x1, y0 + 40, 0, (20, 60, 120))
        txf(c, (x0 + x1) / 2, y0 + 20, 'Amazon.com', 20, WHT, FSERIF)
        txf(c, (x0 + x1) / 2, y0 + 60, "Earth's Biggest Bookstore", 13, (20, 60, 120), FSERI)
        for j in range(3):
            book(c, x0 + 40 + j * 80, y0 + 118, 34, [(170, 40, 50), (40, 90, 160), (60, 140, 80)][j])
        c.rr(x0 + 40, y1 - 40, x1 - 40, y1 - 14, 4, (250, 200, 60), OUT, 1.5); txf(c, (x0 + x1) / 2, y1 - 27, 'COMPRAR', 13, OUT)
    crt(cv, 360, 960, 380, scr, a)
    k_ = pop(a, 2.0)
    if k_ > 0:
        bx = 360 + (1 - min(k_, 1)) * 0; box(cv, 590, 1080 - 30 * math.sin(min(k_, 1) * math.pi), 100 * min(k_, 1.1))
# 4a la campana de los pedidos
@elem
def e_bell(cv, x, y, s, a, **k):
    ring = max(0.0, 1 - ((a * 1.4) % 1) * 2.2)
    fig(cv, 170, 1230, 430, 'emp0', a + 1, arms=((120, 40), (10, 0)), mouth='open')
    fig(cv, 560, 1230, 430, 'emp1', a + 2, arms=((10, 0), (120, 40)), mouth='smile')
    fig(cv, 360, 1250, 520, 'jeff', a, arms=((150, 20), (150, 20)), mouth='open', brows=1)
    bell(cv, 360, 520, 150, a, ring)
    if ring > .2: stxt(cv, 560, 440, '¡DING!', int(40 + 10 * ring), GD)
    n = int(a * 7); pill(cv, 140, 470, f'PEDIDOS: {n}', WHT, 22)
# 4b de un garaje a todo el mundo
@elem
def e_ship(cv, x, y, s, a, **k):
    globe(cv, 360, 740, 260, a + 12, dots=.6, seed=5)
    src = (230, 620)
    for i in range(14):
        t0 = .2 + i * .25; k_ = clamp01((a - t0) / .9)
        if k_ <= 0: continue
        r = random.Random(i); dst = (360 + r.uniform(-230, 230), 740 + r.uniform(-200, 220))
        mid = ((src[0] + dst[0]) / 2, min(src[1], dst[1]) - 160)
        pts = [((1 - t) ** 2 * src[0] + 2 * (1 - t) * t * mid[0] + t * t * dst[0], (1 - t) ** 2 * src[1] + 2 * (1 - t) * t * mid[1] + t * t * dst[1]) for t in np.linspace(0, k_, 14)]
        cv.ln(pts, (255, 170, 60, 200), 3)
        if k_ < 1: box(cv, pts[-1][0], pts[-1][1], 30, smile=False)
        else: cv.ell(dst[0] - 6, dst[1] - 6, dst[0] + 6, dst[1] + 6, OR, OUT, 1.5)
# 5a la burbuja .com
@elem
def e_bubble(cv, x, y, s, a, t_b=1.2, **k):
    if a < t_b:
        R_ = 230 + a * 40 + math.sin(a * 6) * 8
        gdot(cv, 360, 740, R_ * 1.2, (140, 200, 255), 60)
        cv.ell(360 - R_, 740 - R_, 360 + R_, 740 + R_, (160, 210, 255, 50), (200, 230, 255, 220), 4)
        cv.ell(360 - R_ * .6, 740 - R_ * .8, 360 - R_ * .2, 740 - R_ * .5, (255, 255, 255, 120))
        for i, t in enumerate(('.com', 'www', '.com', 'e-shop', '.net', '.com')):
            ang = i / 6 * TAU + a; txf(cv, 360 + math.cos(ang) * R_ * .55, 740 + math.sin(ang) * R_ * .55, t, 30, (230, 240, 255))
    else:
        k_ = clamp01((a - t_b) / .8); r = random.Random(3)
        for i in range(40):
            ang = r.uniform(0, TAU); d = 230 + k_ * r.uniform(150, 420)
            px, py = 360 + math.cos(ang) * d, 740 + math.sin(ang) * d + k_ * k_ * 200
            sz = r.uniform(6, 16) * (1 - k_ * .6)
            cv.ell(px - sz, py - sz, px + sz, py + sz, (200, 230, 255, int(220 * (1 - k_))))
        if k_ < .5: gdot(cv, 360, 740, 400, (255, 255, 255), int(200 * (1 - k_ * 2)))
        stxt(cv, 360, 740, '¡POP!', int(60 + 40 * min(1, k_ * 3)), WHT)
# 5b las acciones se hunden
@elem
def e_crash(cv, x, y, s, a, **k):
    vals = [60, 75, 90, 107, 95, 70, 50, 34, 22, 14, 9, 7, 6]
    chart(cv, 60, 440, 660, 780, vals, seg01(a, 0, 2.2), RD)
    txf(cv, 100, 470, 'AMZN', 22, (240, 160, 160), FB, 'lm')
    bust(cv, 360, 940, 6.0, 'jeff', a, 'sad', (0, -.4), -1)
    k_ = pop(a, 3.2)
    if k_ > 0:
        cv.rr(400, 1080, 690, 1250, 4, (244, 240, 228), OUT, 2)
        txf(cv, 545, 1110, 'THE DAILY NEWS', 16, (40, 40, 40), FSERIF)
        txf(cv, 545, 1160, 'AMAZON.BOMB', int(32 * min(k_, 1.1)), (20, 20, 20), FSERIF)
        for j in range(3): cv.ln([(420, 1196 + j * 16), (670, 1196 + j * 16)], (150, 150, 150), 3)
# 6a más categorías
@elem
def e_cats(cv, x, y, s, a, **k):
    fig(cv, 360, 1250, 560, 'jeff', a, arms=((100, 40), (100, 40)), mouth='smile', brows=1)
    spots = [('note', 140, 560, 1.2), ('film', 580, 560, 1.75), ('tv', 140, 860, 2.45), ('bear', 580, 860, 3.45)]
    for kd, px, py, t0 in spots:
        p = pop(a, t0)
        if p <= 0: continue
        cv.ell(px - 80 * p, py - 80 * p, px + 80 * p, py + 80 * p, (255, 255, 255, 40), (255, 190, 90), 3)
        icon(cv, kd, px, py + math.sin(a * 2 + px) * 6, 50 * p, a)
    box(cv, 360, 520, 110)
# 6b Prime, la nube y Kindle
@elem
def e_prime(cv, x, y, s, a, **k):
    items = [(.85, 470), (2.35, 760), (3.5, 1050)]
    for i, (t0, py) in enumerate(items):
        p = pop(a, t0)
        if p <= 0: continue
        cv.rr(80, py - 120 * p, 640, py + 120 * p, 18, (20, 30, 52, 230), (90, 160, 230), 3)
        if p < .5: continue
        if i == 0:
            box(cv, 200, py + 10, 120, smile=True); stxt(cv, 450, py - 20, 'prime', 64, CY, FB); smile_arrow(cv, 450, py + 30, 160, 6, CY)
        elif i == 1:
            cloud(cv, 200, py, 90); [cv.rr(170 + j * 20, py + 20, 186 + j * 20, py + 60, 2, (60, 70, 90)) for j in range(3)]
            stxt(cv, 450, py - 14, 'LA NUBE', 46, WHT); txf(cv, 450, py + 36, 'servidores para otras empresas', 18, (170, 200, 230), FR)
        else:
            kindle(cv, 200, py, 90, a); stxt(cv, 450, py - 14, 'KINDLE', 50, WHT); txf(cv, 450, py + 36, 'libros digitales', 20, (170, 200, 230), FR)
# 7a almacenes con robots
@elem
def e_ware(cv, x, y, s, a, **k):
    for i in range(4):
        px = (i * 220 + a * 120 * (1 if i % 2 else -1)) % 940 - 110; py = 1110 + (i % 2) * 90
        cv.rr(px - 60, py - 20, px + 60, py + 20, 10, (240, 140, 40), OUT, 2); cv.ell(px - 12, py - 8, px + 12, py + 8, (60, 230, 255))
        box(cv, px, py - 60, 80, smile=True)
    fig(cv, 360, 1060, 400, 'emp2', a, arms=((60, 80), (10, 0)), mouth='smile', walk=0)
# 7b uno de los más ricos
@elem
def e_rich(cv, x, y, s, a, **k):
    r = random.Random(4)
    for i in range(26):
        px = r.uniform(30, 690); py = (r.uniform(-200, 1280) + a * r.uniform(160, 300)) % 1400 - 100
        cv.rr(px - 30, py - 14, px + 30, py + 14, 3, (110, 180, 110), (40, 100, 50), 2); txf(cv, px, py, '$', 16, (30, 80, 40))
    gdot(cv, 360, 760, 360, (255, 210, 90), 70)
    fig(cv, 360, 1250, 640, 'jeffb', a, arms=((40, 70), (30, 0)), mouth='smile', brows=0)
# 8a cientos de millones de productos
@elem
def e_galaxy(cv, x, y, s, a, **k):
    r = random.Random(7)
    for i in range(90):
        ang = r.uniform(0, TAU) + a * .2; d = r.uniform(60, 420) * (1 + a * .05)
        px, py = 360 + math.cos(ang) * d, 720 + math.sin(ang) * d * 1.2
        if i % 3 == 0: icon(cv, r.choice(['tv', 'shoe', 'phone', 'guitar', 'bear', 'note', 'film', 'robot', 'book']), px, py, r.uniform(14, 26), a)
        else: box(cv, px, py, r.uniform(16, 34), smile=False, tape=False)
    box(cv, 360, 720, 200)
# 8b vuelta al garaje
@elem
def e_back(cv, x, y, s, a, **k):
    fig(cv, 360, 1220, 560, 'jeff', a, arms=((25, -80), (25, -80)), mouth='smile', look=(0, .4))
    door_desk(cv, 360, 900, 520)
    crt(cv, 190, 900, 190, None, a)
    for i in range(6): book(cv, 545 + (i % 2) * 6, 880 - i * 24, 40, [(170, 40, 50), (40, 90, 160), (60, 140, 80), (220, 160, 40)][i % 4])

SEG = [
[Sh('night', [I('hook', 360, 640, 1.0, pop=0)], ('bits', 'vig'), PUSH, punch=.06),
 Sh('trade', [I('wall', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='1994 · WALL STREET', col=GD, t='mil'), I('chip', 360, 540, text='UN GRAN SUELDO', col=GR, t='sueldo')], ('vig',), PUSH, tr='whip', at='empezó')],
[Sh('fbdark', [I('growth', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='JEFF BEZOS · 30 AÑOS', col=WHT, t=0.05), I('counter', 360, 1200, .62, to=2300, dur=1.6, pre='+', post='%', sub='CRECIMIENTO DE INTERNET AL AÑO', col=GR, t='crecía')], ('bits', 'vig'), PUSH),
 Sh('road', [I('trip', 360, 640, 1.0, pop=0), I('stamp', 360, 430, text='¡RENUNCIÓ!', size=54, col=RD, t=0.0), I('chip', 360, 1190, text='NUEVA YORK → SEATTLE', col=WHT, t='Seattle')], (), FLAT, tr='whip', at='Renunció')],
[Sh('garage', [I('garage', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='UN GARAJE ALQUILADO · 1994', col=WHT, t=0.05)], ('vig',), PUSH),
 Sh('fbdark', [I('cadabra', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='EL PRIMER NOMBRE', col=(200, 170, 255), t=0.05)], ('bits', 'vig'), PUSH, tr='whip', at='empresa')],
[Sh('fbdark', [I('cadaver', 360, 640, 1.0, pop=0), I('stamp', 360, 800, text='¿CADÁVER?', size=56, col=RD, t='cadáver')], ('vig',), FLAT),
 Sh('jungle', [I('river', 360, 640, 1.0, pop=0)], ('vig',), PULL, tr='whip', at='Amazon'),
 Sh('garage', [I('first', 360, 640, 1.0, pop=0), I('chip', 360, 1200, text='SU PRIMER LIBRO VENDIDO', col=GD, t='vendió')], ('vig',), PUSH, tr='whip', at='julio')],
[Sh('garage', [I('bell', 360, 640, 1.0, pop=0)], ('vig',), PUSH, shake=.1),
 Sh('space', [I('ship', 360, 640, 1.0, pop=0), I('chip', 360, 1080, text='50 ESTADOS', col=OR, t='cincuenta'), I('chip', 360, 1150, text='+40 PAÍSES', col=CY, t='cuarenta')], ('vig',), PUSH, tr='whip', at='mes')],
[Sh('night', [I('bubble', 360, 640, 1.0, pop=0, t_b=1.2), I('chip', 360, 470, text='AÑO 2000 · BURBUJA PUNTOCOM', col=CY, t=0.05)], ('vig',), PUSH, shake=.15),
 Sh('fbdark', [I('crash', 360, 640, 1.0, pop=0), I('stamp', 200, 1150, text='-90%', size=70, col=RD, t='noventa')], ('vig',), FLAT, tr='whip', at='acciones', shake=.2)],
[Sh('garage', [I('cats', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='NO SE RINDIÓ', col=OR, t=0.05)], ('vig',), PUSH),
 Sh('fbdark', [I('prime', 360, 640, 1.0, pop=0)], ('bits', 'vig'), FLAT, tr='whip', at='Luego')],
[Sh('ware', [I('ware', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='ALMACENES CON ROBOTS', col=OR, t='almacenes')], ('vig',), PUSH),
 Sh('night', [I('rich', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='DE LOS MÁS RICOS DEL PLANETA', col=GD, t='ricas')], ('vig',), PUSH, tr='whip', at='Bezos')],
[Sh('space', [I('galaxy', 360, 640, 1.0, pop=0), I('chip', 360, 1120, text='CIENTOS DE MILLONES DE PRODUCTOS', col=OR, t=0.1)], ('vig',), PULL),
 Sh('garage', [I('back', 360, 640, 1.0, pop=0), I('big', 360, 470, text='TODO EMPEZÓ', col=WHT, size=50, t=0.05), I('big', 360, 530, text='CON LIBROS, EN UN GARAJE', col=OR, size=36, t='libros')], ('vig',), PUSH, tr='flash', at='Y')],
]

if __name__ == '__main__': run(SEG, KEYS)
