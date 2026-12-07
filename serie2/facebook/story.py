import sys; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/titanic', '/home/user/jose/serie2/monalisa', '/home/user/jose/serie2/oro']
from kit import *
import kit
_sp = importlib.util.spec_from_file_location('bmstory', '/home/user/jose/serie2/bermudas/story.py'); bm = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(bm)
from ship import gdot
from chars import shade, smooth
from gold import fbm
import front as F
from front import fig
from PIL import ImageFont
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
RQ.FADE_IN = 0
I = bm.I; Sh = bm.Sh; ease = bm.ease; mixc = bm.mixc; pill = bm.pill
SS = R.S; TAU = 2 * math.pi
FBB = (59, 89, 152); FBL = (110, 150, 230); CY = (90, 220, 255); RD = (236, 60, 60); GR = (110, 230, 150); WHT = (255, 255, 255); GD = (255, 210, 90)
OUT = (24, 20, 18)
KEYS = {'página', 'universitaria', 'miles', 'millones', 'personas', 'estudiante', 'diecinueve', 'habitación', 'mark', 'zuckerberg', 'harvard', 'facemash',
        'fotos', 'atractivo', 'expulsan', 'febrero', 'lanzó', 'facebook', 'cuarto', 'veinticuatro', 'mil', 'stanford', 'yale', 'columbia', 'cientos',
        'california', 'gemelos', 'robarles', 'idea', 'sesenta', 'cinco', 'dólares', 'yahoo', 'veintidós', 'no', 'mundo', 'noticias', 'gusta', 'usuarios',
        'instagram', 'whatsapp', 'congreso', 'escándalo', 'datos', 'tres', 'mes'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.14, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5)
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FSERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
FSERI = '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'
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
def card_layer(w, h, col=(244, 240, 230), seed=1, border=None):
    n = fbm(int(w), int(h), seed, ((4, 4, 1), (12, 12, .4)))
    a_ = np.array(col, np.float32) * (.93 + .1 * n[..., None]); im = Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8)).resize((int(w * SS), int(h * SS))).convert('RGBA')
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

# ======================= personajes (todos de frente) =======================
F.KINDS.update({
    'mark':   dict(shirt=(146, 150, 160), pants=(62, 84, 126), hair=(122, 78, 42), skin=(242, 210, 182), eyes=(96, 130, 170), hood=True, shoes=(60, 60, 64), face_w=1.0),
    'twin':   dict(jacket=(28, 40, 74), shirt=(240, 240, 236), pants=(200, 190, 160), tie=(150, 30, 40), hair=(196, 156, 96), skin=(244, 212, 184), eyes=(70, 110, 160), shoes=(80, 50, 30)),
    'exec':   dict(jacket=(76, 30, 110), shirt=(240, 236, 240), pants=(50, 30, 70), tie=(250, 210, 40), hairstyle='bald', hair=(110, 96, 86), glasses=True, stout=1.15, skin=(232, 196, 166), shoes=(20, 18, 18)),
    'senator': dict(jacket=(70, 72, 80), shirt=(236, 236, 236), pants=(60, 62, 70), tie=(40, 60, 140), hair=(190, 186, 180), glasses=True, skin=(236, 200, 172)),
    'dean':   dict(jacket=(90, 30, 36), shirt=(236, 236, 236), pants=(50, 40, 40), tie=(30, 30, 30), hairstyle='bald', hair=(170, 166, 160), glasses=True, stache='gray', skin=(232, 196, 166)),
    'markst': dict(jacket=(30, 30, 34), shirt=(236, 236, 236), pants=(30, 30, 34), tie=(60, 80, 140), hair=(122, 78, 42), skin=(242, 210, 182), eyes=(96, 130, 170)),
})
_r = random.Random(12)
STU = []
for i in range(10):
    k = f'stu{i}'; fem = i % 2 == 1
    F.KINDS[k] = dict(shirt=_r.choice([(200, 70, 70), (70, 130, 200), (90, 160, 100), (230, 180, 60), (150, 90, 170), (240, 240, 236), (60, 60, 70)]), pants=_r.choice([(50, 60, 100), (40, 40, 46), (190, 170, 130)]),
                      hair=_r.choice([(40, 30, 24), (120, 76, 40), (200, 160, 90), (20, 18, 16), (150, 60, 30)]), skin=_r.choice([(242, 210, 182), (220, 176, 140), (170, 120, 86), (120, 84, 60), (236, 200, 168)]),
                      hairstyle='long' if fem else 'short', dress=fem and i % 4 == 1, eyes=_r.choice([(86, 58, 36), (60, 110, 60), (70, 110, 160)]))
    STU.append(k)

def bighead(cv, x, y, u, kind, a=0.0, mouth='smile', look=(0, 0), brows=0):
    K = dict(F.KINDS['base']); K.update(F.KINDS[kind]); F.head(cv, x, y, u, K, a, mouth, look, brows)

# ======================= fondos =======================
def bg_night(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((6, 10, 30), (20, 34, 80), 1.2) + spot(360, 760, 700, 1.4)[..., None] * np.array((30, 50, 110))
        r = np.random.default_rng(3); ys, xs = r.integers(0, 1280, 300), r.integers(0, 720, 300); a_[ys, xs] = 180
        return up(a_)
    paste_bg(cv, cached('night', mk))
def bg_dorm(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 5, ((6, 10, 1), (20, 30, .4)))
        a_ = np.array((150, 136, 120), np.float32) * (.85 + .2 * n[..., None]); a_ *= (.25 + .85 * spot(360, 700, 760, 1.2))[..., None]
        im = up(a_); c = sub_cv(im)
        c.rr(440, 330, 660, 610, 4, (20, 30, 60), (90, 70, 50), 10)   # ventana de noche
        c.ln([(550, 330), (550, 610)], (90, 70, 50), 8); c.ln([(440, 470), (660, 470)], (90, 70, 50), 8)
        c.ell(590, 360, 630, 400, (240, 240, 220))
        c.poly([(80, 360), (260, 400), (80, 440)], (170, 30, 40)); c.ln([(80, 350), (80, 450)], (90, 60, 30), 5)   # banderín
        txf(c, 140, 400, 'H', 28, (240, 220, 200), FSERIF)
        c.rr(120, 470, 300, 640, 3, (230, 220, 190), (60, 50, 40), 3); txf(c, 210, 520, 'MATRIX', 18, (40, 160, 60)); c.rr(140, 540, 280, 620, 0, (20, 40, 30))
        c.rr(-10, 960, 730, 1290, 0, (90, 64, 44)); c.ln([(-10, 962), (730, 962)], (140, 100, 70), 4)
        return im
    paste_bg(cv, cached('dorm', mk))
def bg_campus(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((120, 170, 220), (230, 220, 200), 1.1); im = up(a_); c = sub_cv(im)
        # edificio de ladrillo con torre blanca
        c.rr(60, 420, 660, 900, 0, (160, 70, 50), (70, 30, 20), 3)
        for yy in range(430, 900, 10): c.ln([(60, yy), (660, yy)], (130, 54, 38, 120), 1)
        c.poly([(40, 430), (360, 330), (680, 430)], (90, 90, 96)); c.ln([(40, 430), (360, 330), (680, 430)], OUT, 3)
        c.rr(320, 180, 400, 340, 0, (244, 244, 240), OUT, 2); c.poly([(310, 190), (360, 100), (410, 190)], (60, 110, 100)); c.ln([(360, 100), (360, 60)], OUT, 3)
        c.ell(340, 220, 380, 260, (40, 40, 44), (200, 180, 120), 3)
        for i in range(8):
            for j in range(3): wx = 90 + i * 72; wy = 480 + j * 130; c.rr(wx, wy, wx + 36, wy + 70, 2, (240, 236, 226), OUT, 2); c.rr(wx + 4, wy + 4, wx + 32, wy + 66, 0, (60, 80, 100))
        c.rr(320, 760, 400, 900, 2, (240, 236, 226), OUT, 2)
        for tx in (40, 690):   # árboles de otoño
            c.rr(tx - 10, 700, tx + 10, 930, 0, (90, 60, 30))
            for q in range(6): r_ = 60 + q * 6; c.ell(tx - r_, 560 + q * 20 - r_ * .5, tx + r_, 640 + q * 20 + r_ * .5, [(220, 120, 40), (200, 80, 30), (230, 170, 50)][q % 3])
        c.rr(-10, 900, 730, 1290, 0, (110, 150, 80)); c.poly([(300, 900), (420, 900), (560, 1290), (160, 1290)], (200, 190, 170))
        return im
    paste_bg(cv, cached('campus', mk))
def bg_dark(cv, lt, pan=0, **k):
    paste_bg(cv, cached('fbdark', lambda: up(vgrad((10, 14, 30), (24, 34, 66)) + spot(360, 640, 700, 1.4)[..., None] * np.array((40, 60, 120)))))
def bg_map(cv, lt, pan=0, **k):
    paste_bg(cv, cached('fbmap', lambda: up(vgrad((14, 22, 46), (30, 46, 90)) + spot(360, 700, 700, 1.4)[..., None] * np.array((20, 40, 90)))))
def bg_cali(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((90, 170, 240), (255, 220, 170), 1.1) + spot(560, 280, 300, 2)[..., None] * np.array((60, 40, 0))
        im = up(a_); c = sub_cv(im)
        c.ell(510, 230, 610, 330, (255, 250, 220))
        c.poly([(-10, 800), (200, 680), (420, 760), (730, 660), (730, 900), (-10, 900)], (150, 170, 130))
        c.rr(140, 640, 560, 900, 0, (240, 226, 200), OUT, 3); c.poly([(110, 650), (350, 520), (590, 650)], (180, 80, 60)); c.ln([(110, 650), (350, 520), (590, 650)], OUT, 3)
        for wx in (180, 440): c.rr(wx, 700, wx + 90, 790, 2, (120, 170, 210), OUT, 2); c.ln([(wx + 45, 700), (wx + 45, 790)], OUT, 2)
        c.rr(310, 760, 390, 900, 2, (120, 80, 50), OUT, 2)
        c.rr(-10, 900, 730, 1290, 0, (120, 170, 90)); c.poly([(310, 900), (390, 900), (500, 1290), (200, 1290)], (220, 210, 190))
        return im
    paste_bg(cv, cached('cali', mk))
    for (px, h_) in ((60, 520), (650, 460)): palm(cv, px, 920, h_, lt)
def bg_office(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((200, 206, 214), (150, 156, 166)); a_ *= (.45 + .6 * spot(360, 600, 800, 1.2))[..., None]
        im = up(a_); c = sub_cv(im); c.rr(-10, 980, 730, 1290, 0, (90, 96, 106)); c.ln([(-10, 982), (730, 982)], (60, 64, 70), 4)
        for x0 in range(0, 720, 180): c.rr(x0 + 20, 300, x0 + 160, 700, 2, (220, 230, 240), (120, 126, 136), 3)
        return im
    paste_bg(cv, cached('office', mk))
def bg_hearing(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 9, ((2, 50, 1), (4, 120, .5)))
        a_ = np.array((96, 60, 34), np.float32) * (.6 + .5 * n[..., None]); a_ *= (.35 + .8 * spot(360, 560, 800, 1.2))[..., None]
        a_[:560] = a_[:560] * .3 + np.array((40, 60, 120)) * .5
        im = up(a_); c = sub_cv(im)
        for x0 in range(0, 760, 60): c.ln([(x0, 0), (x0 + 10, 560)], (30, 44, 96), 6)
        c.rr(-10, 540, 730, 600, 0, (120, 76, 40), OUT, 2)
        return im
    paste_bg(cv, cached('hearing', mk))
def bg_space(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((2, 4, 14), (10, 16, 40)); r = np.random.default_rng(5); ys, xs = r.integers(0, 1280, 600), r.integers(0, 720, 600); a_[ys, xs] = r.uniform(100, 255, (600, 1))
        return up(a_)
    paste_bg(cv, cached('space', mk))
kit.BG.update({'night': bg_night, 'dorm': bg_dorm, 'campus': bg_campus, 'fbdark': bg_dark, 'fbmap': bg_map, 'cali': bg_cali, 'office2': bg_office, 'hearing': bg_hearing, 'space': bg_space})
def fx_vig(cv, lt, **k):
    if 'vig' not in _BG:
        d = ((XX - 360) / 520) ** 2 + ((YY - 640) / 860) ** 2
        _BG['vig'] = Image.fromarray(np.clip(d * 150, 0, 160).astype(np.uint8)).resize((720 * SS, 1280 * SS))
    cv.im.paste((0, 0, 0), (0, 0), _BG['vig']); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def fx_leaves(cv, lt, **k):
    r = random.Random(6)
    for i in range(18):
        x = (r.uniform(0, 720) + math.sin(lt * 1.2 + i) * 40) % 720; y = (r.uniform(0, 1280) + lt * r.uniform(40, 90)) % 1280; a_ = lt * 3 + i
        cv.poly([(x + math.cos(a_) * 8, y + math.sin(a_) * 4), (x - math.sin(a_) * 4, y + math.cos(a_) * 8), (x - math.cos(a_) * 8, y - math.sin(a_) * 4), (x + math.sin(a_) * 4, y - math.cos(a_) * 8)], r.choice([(220, 120, 40), (200, 80, 30), (230, 170, 50)]))
def fx_bits(cv, lt, **k):
    r = random.Random(8)
    for i in range(30):
        x = r.uniform(0, 720); y = (r.uniform(0, 1280) - lt * r.uniform(20, 60)) % 1280; s_ = r.uniform(2, 5)
        cv.ell(x - s_, y - s_, x + s_, y + s_, (120, 170, 255, r.randint(40, 140)))
kit.FX.update(vig=fx_vig, leaves=fx_leaves, bits=fx_bits)

# ======================= utilidades =======================
def palm(cv, x, y, h, a, f=1):
    from chars import capsule
    pts = [(x + f * math.sin(t * 1.2) * h * .15, y - t * h) for t in np.linspace(0, 1, 12)]
    for i in range(len(pts) - 1): capsule(cv, pts[i], pts[i + 1], 12 - i * .5, 11 - i * .5, (120, 90, 60), OUT, 1.2)
    tx, ty = pts[-1]
    for j in range(7):
        ang = -math.pi + j / 6 * math.pi + math.sin(a * 1.5 + j) * .05; L = h * .4
        p1 = (tx + math.cos(ang) * L * .5, ty + math.sin(ang) * L * .3 - 20); p2 = (tx + math.cos(ang) * L, ty + math.sin(ang) * L * .4 + 40)
        cv.poly([(tx, ty), p1, p2, (p1[0], p1[1] + 26)], (60, 140, 60)); cv.ln([(tx, ty), p1, p2], (20, 80, 30), 2)
def avatar(cv, x, y, r, bg=(200, 214, 240), fg=(255, 255, 255), ring=None):
    cv.ell(x - r, y - r, x + r, y + r, bg, ring or (60, 80, 130), max(1, r * .08))
    cv.ell(x - r * .36, y - r * .62, x + r * .36, y + r * .1, fg)
    m = [(x + math.cos(t) * r * .62, y + r * .78 + math.sin(t) * r * .55) for t in np.linspace(math.pi, 2 * math.pi, 12)]
    cv.poly(m, fg)
def browser(cv, x0, y0, x1, y1, title, col=FBB):
    cv.rr(x0, y0, x1, y1, 6, (250, 250, 252), OUT, 2); cv.rr(x0, y0, x1, y0 + 30, 6, (220, 222, 228), OUT, 2)
    for i, c in enumerate(((240, 90, 80), (240, 200, 70), (90, 200, 90))): cv.ell(x0 + 12 + i * 18, y0 + 9, x0 + 24 + i * 18, y0 + 21, c)
    cv.rr(x0 + 70, y0 + 6, x1 - 12, y0 + 24, 6, (255, 255, 255), (180, 180, 186), 1); txf(cv, x0 + 80, y0 + 15, title, 12, (90, 90, 100), FR, 'lm')
def tfb_screen(cv, x0, y0, x1, y1, a, n=0):
    cv.rr(x0, y0, x1, y1, 0, (255, 255, 255)); cv.rr(x0, y0, x1, y0 + (y1 - y0) * .16, 0, FBB)
    sz = (x1 - x0) * .06; txf(cv, x0 + (x1 - x0) * .06, y0 + (y1 - y0) * .08, '[ thefacebook ]', sz, WHT, FB, 'lm')
    cv.rr(x0 + 8, y0 + (y1 - y0) * .22, x0 + (x1 - x0) * .3, y1 - 8, 0, (230, 236, 248))
    for j in range(4): cv.rr(x0 + 14, y0 + (y1 - y0) * (.28 + j * .1), x0 + (x1 - x0) * .26, y0 + (y1 - y0) * (.32 + j * .1), 0, (180, 196, 226))
    txf(cv, (x0 + x1) / 2 + (x1 - x0) * .14, y0 + (y1 - y0) * .32, 'Welcome to Thefacebook', sz * .75, FBB, FB)
    for j in range(5): cv.rr(x0 + (x1 - x0) * .36, y0 + (y1 - y0) * (.44 + j * .09), x1 - 14 - (j % 2) * 30, y0 + (y1 - y0) * (.47 + j * .09), 0, (200, 206, 220))
def laptop(cv, x, y, w, a, screen=None, back=False):
    """Portátil abierto de frente. (x,y) = borde inferior de la pantalla."""
    h = w * .64
    if back:   # visto por detrás (tapa) con luz que ilumina al personaje
        cv.rr(x - w / 2, y - h, x + w / 2, y, 10, (190, 192, 198), OUT, 2); cv.rr(x - w / 2 + 6, y - h + 6, x + w / 2 - 6, y - 6, 8, (210, 212, 218))
        cv.ell(x - 16, y - h / 2 - 18, x + 16, y - h / 2 + 14, (240, 240, 244), (160, 160, 168), 1.5)
        cv.poly([(x - w / 2 - 20, y), (x + w / 2 + 20, y), (x + w / 2 + 40, y + 24), (x - w / 2 - 40, y + 24)], (160, 162, 170)); cv.ln([(x - w / 2 - 40, y + 24), (x + w / 2 + 40, y + 24)], OUT, 2)
        return
    cv.rr(x - w / 2, y - h, x + w / 2, y, 10, (40, 42, 48), OUT, 2)
    bx0, by0, bx1, by1 = x - w / 2 + 12, y - h + 12, x + w / 2 - 12, y - 12
    if screen: screen(cv, bx0, by0, bx1, by1, a)
    else: cv.rr(bx0, by0, bx1, by1, 0, (20, 30, 60))
    gdot(cv, x, y - h / 2, w * .7, (120, 160, 255), 50)
    cv.poly([(x - w / 2 - 10, y), (x + w / 2 + 10, y), (x + w / 2 + 60, y + w * .22), (x - w / 2 - 60, y + w * .22)], (170, 172, 180)); cv.ln([(x - w / 2 - 10, y), (x + w / 2 + 10, y), (x + w / 2 + 60, y + w * .22), (x - w / 2 - 60, y + w * .22), (x - w / 2 - 10, y)], OUT, 2)
    for j in range(4):
        t0, t1 = .1 + j * .17, .22 + j * .17
        for i in range(12):
            u0, u1 = i / 12, (i + .8) / 12
            def P(u, t): xl = (x - w / 2 - 10) + ((x - w / 2 - 60) - (x - w / 2 - 10)) * t; xr = (x + w / 2 + 10) + ((x + w / 2 + 60) - (x + w / 2 + 10)) * t; return (xl + 20 + (xr - xl - 40) * u, y + w * .22 * t)
            cv.poly([P(u0, t0), P(u1, t0), P(u1, t1 - .03), P(u0, t1 - .03)], (90, 92, 100))
def flogo(cv, x, y, s, col=FBB):
    cv.rr(x - s, y - s, x + s, y + s, s * .22, col, OUT, 2)
    txf(cv, x + s * .18, y + s * .1, 'f', s * 1.7, WHT, FB)
def thumb(cv, x, y, s, col=FBB):
    cv.ell(x - s, y - s, x + s, y + s, col, OUT, 2)
    cv.rr(x - s * .55, y - s * .05, x - s * .3, y + s * .5, 2, WHT)
    cv.poly([(x - s * .22, y - s * .05), (x - s * .02, y - s * .55), (x + s * .12, y - s * .5), (x + s * .05, y - s * .12), (x + s * .5, y - s * .12), (x + s * .5, y + s * .5), (x - s * .22, y + s * .5)], WHT)
def network(cv, cx, cy, a, n, rmax, seed=1, grow=1.0, node_r=12):
    r = random.Random(seed); pts = []
    for i in range(n):
        ang = r.uniform(0, TAU); d = rmax * math.sqrt((i + 1) / n); pts.append((cx + math.cos(ang) * d, cy + math.sin(ang) * d * 1.25, d / rmax))
    vis = [p for p in pts if p[2] <= grow]
    for i, p in enumerate(vis):
        best = sorted(vis[:i], key=lambda q: (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)[:2] if i else [(cx, cy, 0)]
        for q in best: cv.ln([(q[0], q[1]), (p[0], p[1])], (120, 170, 255, 110), 2)
    for i, p in enumerate(vis):
        k_ = clamp01((grow - p[2]) * 6); rr = node_r * (.4 + .6 * k_)
        avatar(cv, p[0], p[1], rr, ring=(150, 190, 255))
        pulse = (a * 1.5 + i * .37) % 1
        if pulse < .3: cv.ell(p[0] - rr * (1 + pulse * 3), p[1] - rr * (1 + pulse * 3), p[0] + rr * (1 + pulse * 3), p[1] + rr * (1 + pulse * 3), None, (150, 200, 255, int(160 * (1 - pulse / .3))), 2)
def calendar(cv, x, y, day, month, year):
    cv.rr(x - 80, y - 90, x + 80, y + 90, 8, (244, 242, 236), OUT, 2); cv.rr(x - 80, y - 90, x + 80, y - 48, 8, (200, 40, 50)); txf(cv, x, y - 69, f'{month} {year}', 20, WHT)
    txf(cv, x, y + 16, day, 70, (30, 30, 34), FSERIF)
def globe(cv, cx, cy, R_, a, dots=0.0, seed=4):
    gdot(cv, cx, cy, R_ * 1.3, (60, 120, 255), 90)
    if 'globe' not in _BG:
        n = fbm(400, 200, 31, ((3, 2, 1), (8, 5, .6), (20, 12, .3)))
        _BG['globe'] = n
    n = _BG['globe']; S_ = int(R_ * 2)
    yy, xx = np.mgrid[:S_, :S_].astype(np.float32); u = (xx - R_) / R_; v = (yy - R_) / R_; m = u * u + v * v <= 1
    z = np.sqrt(np.clip(1 - u * u - v * v, 0, 1)); lon = (np.arctan2(u, z) / math.pi * .5 + a * .03) % 1; lat = np.arcsin(np.clip(v, -1, 1)) / math.pi + .5
    land = n[(lat * 199).astype(int), (lon * 399).astype(int)] > .52
    col = np.where(land[..., None], np.array((60, 140, 90)), np.array((20, 70, 160))).astype(np.float32) * (.35 + .75 * z[..., None])
    rgba = np.dstack([np.clip(col, 0, 255), m * 255]).astype(np.uint8); im = Image.fromarray(rgba, 'RGBA').resize((S_ * SS, S_ * SS), Image.BICUBIC)
    cv.layer_paste(im, cx, cy)
    if dots > 0:
        r = random.Random(seed)
        for i in range(int(260 * dots)):
            lo, la = r.random(), r.uniform(.2, .8); ll = (lo + a * .03) % 1; ang = (ll - .5) * math.pi * 2
            if abs(ang) > math.pi / 2: continue
            px = cx + math.sin(ang) * math.cos((la - .5) * math.pi) * R_; py = cy + math.sin((la - .5) * math.pi) * R_
            if n[int(la * 199), int(lo * 399)] > .48:
                tw = .5 + .5 * math.sin(a * 4 + i); cv.ell(px - 3, py - 3, px + 3, py + 3, (160, 200, 255, int(140 + 110 * tw)))

# ======================= escenas =======================
# 0a gancho: un portátil que conecta al mundo
@elem
def e_hook(cv, x, y, s, a, **k):
    g = clamp01(.7 + a / 6.0)
    network(cv, 360, 770, a, 46, 230, 3, g, 14)
    laptop(cv, 360, 820, 300, a, lambda c, *b: tfb_screen(c, *b))
    sh = (0, 0, 0, 160)
    for dx, dy in ((3, 3), (0, 0)):
        txf(cv, 360 + dx, 395 + dy, 'UNA PÁGINA UNIVERSITARIA', 40, sh if dx else WHT)
    k_ = pop(a, 3.1)
    if k_ > 0:
        for dx, dy in ((3, 3), (0, 0)):
            txf(cv, 360 + dx, 452 + dy, '→ MILES DE MILLONES', max(4, int(44 * k_)), sh if dx else FBL)
    n = int(10 ** (4.6 + 4.88 * clamp01(a / 4.4)))
    for dx, dy in ((3, 3), (0, 0)):
        txf(cv, 360 + dx, 1095 + dy, f'{n:,}'.replace(',', '.'), 64, sh if dx else GD)
    txf(cv, 360, 1148, 'PERSONAS CONECTADAS', 24, (190, 210, 255))
# 0b el estudiante en su cuarto
@elem
def e_dorm(cv, x, y, s, a, **k):
    J = fig(cv, 360, 1180, 560, 'mark', a, arms=((20, -70), (20, -70)), mouth='smile', look=(0, .6))
    gdot(cv, 360, 690, 200, (120, 170, 255), 90)
    cv.rr(-10, 960, 730, 1290, 0, (110, 76, 50)); cv.ln([(-10, 962), (730, 962)], (150, 110, 70), 4)   # escritorio
    laptop(cv, 360, 960, 280, a, back=True)
    for i in range(3): cv.rr(560 + i * 8, 900 - i * 20, 680, 920 - i * 20, 2, [(200, 60, 60), (60, 120, 200), (230, 200, 80)][i], OUT, 1.5)
    cv.rr(60, 880, 120, 960, 6, (240, 240, 236), OUT, 2); cv.ell(64, 876, 116, 890, (90, 60, 30))
# 1a Harvard
@elem
def e_campus(cv, x, y, s, a, **k):
    for i, kd in enumerate(STU[:4]):
        fig(cv, 90 + i * 180, 950 - (i % 2) * 10, 170, kd, a + i, walk=1, phase=i, arms=((10, 0), (10, 0)))
    fig(cv, 360 + math.sin(a * .5) * 10, 1220, 540, 'mark', a, walk=1, mouth='smile', arms=((10, 0), (10, 0)))
# 1b Facemash
@elem
def e_facemash(cv, x, y, s, a, t_casi=4.6, **k):
    browser(cv, 40, 430, 680, 1120, 'facemash.com')
    cv.rr(42, 462, 678, 540, 0, (150, 20, 30)); txf(cv, 360, 501, 'FACEMASH', 40, WHT)
    txf(cv, 360, 575, '¿Quién es más atractivo? Haz clic para elegir', 18, (60, 60, 70), FR)
    ch = int(a * 1.6)
    for side, (cx_, kd) in enumerate(((200, STU[(ch * 2) % 10]), (520, STU[(ch * 2 + 1) % 10]))):
        cv.rr(cx_ - 130, 610, cx_ + 130, 960, 6, (236, 236, 240), OUT, 2)
        bighead(cv, cx_, 770, 11, kd, a + side, 'smile')
        votes = int(a * 37 + side * 11 + ch * 5); cv.rr(cx_ - 80, 980, cx_ + 80, 1030, 8, (60, 110, 200), OUT, 2); txf(cv, cx_, 1005, f'♥ {votes}', 22, WHT)
    txf(cv, 360, 790, 'VS', 46, (150, 20, 30))
    sel = 200 if ch % 2 == 0 else 520; ph = (a * 1.6) % 1
    cx_, cy_ = sel + 40, 900 + (1 - ph) * 60
    cv.poly([(cx_, cy_), (cx_ + 26, cy_ + 34), (cx_ + 12, cy_ + 34), (cx_ + 20, cy_ + 52), (cx_ + 12, cy_ + 56), (cx_ + 4, cy_ + 38), (cx_ - 6, cy_ + 48)], WHT); cv.ln([(cx_, cy_), (cx_ + 26, cy_ + 34), (cx_ + 12, cy_ + 34), (cx_ + 20, cy_ + 52), (cx_ + 12, cy_ + 56), (cx_ + 4, cy_ + 38), (cx_ - 6, cy_ + 48), (cx_, cy_)], OUT, 2)
    if a > t_casi:
        k_ = clamp01((a - t_casi) / .3); cv.rr(40, 430, 680, 1120, 6, (200, 20, 30, int(170 * k_)))
        txf(cv, 360, 700, 'SITIO CERRADO', 44, (255, 255, 255, int(255 * k_)))
        fig(cv, 600, 1270, 380, 'dean', a, arms=((10, 0), (100, 30)), mouth='open', brows=-1)
# 2a el lanzamiento
@elem
def e_launch(cv, x, y, s, a, t_l=2.27, **k):
    calendar(cv, 130, 470, '4', 'FEB', 2004)
    on = a > t_l
    fig(cv, 470, 1180, 520, 'mark', a, arms=((20, -70), (20, -70)) if not on else ((150, 10), (150, 10)), mouth='open' if on else 'neutral', look=(0, .6) if not on else (0, 0), brows=1 if on else 0)
    cv.rr(-10, 960, 730, 1290, 0, (110, 76, 50)); cv.ln([(-10, 962), (730, 962)], (150, 110, 70), 4)
    laptop(cv, 330, 1110, 300, a, lambda c, *b: tfb_screen(c, *b) if on else c.rr(*b[:4], 0, (20, 26, 40)))
    if on and a < t_l + .5: gdot(cv, 330, 1000, 300, (180, 210, 255), int(200 * (1 - (a - t_l) / .5)))
# 2b 24 horas: más de mil registrados
@elem
def e_signup(cv, x, y, s, a, **k):
    n = int(clamp01(a / 2.6) * 30)
    for i in range(n):
        col, row = i % 5, i // 5; cx_, cy_ = 96 + col * 132, 470 + row * 120
        p = pop(a, i * 2.6 / 30); w_ = 58 * p
        if w_ < 2: continue
        cv.rr(cx_ - w_, cy_ - 50 * p, cx_ + w_, cy_ + 50 * p, 6, (250, 250, 252), FBB, 2)
        bighead(cv, cx_, cy_ - 10 * p, 2.4 * p, STU[i % 10], a + i)
        cv.rr(cx_ - 36 * p, cy_ + 30 * p, cx_ + 36 * p, cy_ + 38 * p, 2, (180, 196, 226))
# 3a de universidad en universidad
US = [(60, 480), (120, 420), (250, 410), (420, 420), (520, 400), (600, 380), (650, 410), (630, 470), (580, 520), (560, 600), (520, 640), (480, 610), (380, 640), (300, 640), (220, 620), (150, 600), (90, 560)]
@elem
def e_usmap(cv, x, y, s, a, **k):
    sc = 1.0; P = lambda p: (p[0], p[1] * 1.2 + 120)
    pts = [P(p) for p in US]
    cv.poly(smooth(pts, 4), (40, 70, 130)); cv.ln(smooth(pts, 4) + [smooth(pts, 4)[0]], (120, 170, 255), 3)
    H = P((628, 430)); unis = [('STANFORD', P((80, 520)), .86), ('YALE', P((612, 445)), 1.2), ('COLUMBIA', P((598, 462)), 1.72)]
    for nm, p, t0 in unis:
        k_ = clamp01((a - t0 + .5) / .5)
        if k_ > 0:
            e = (H[0] + (p[0] - H[0]) * k_, H[1] + (p[1] - H[1]) * k_ - math.sin(k_ * math.pi) * 120)
            m = [(H[0] + (p[0] - H[0]) * q, H[1] + (p[1] - H[1]) * q - math.sin(q * math.pi) * 120) for q in np.linspace(0, k_, 20)]
            cv.ln(m, (255, 210, 90), 4)
            if k_ >= 1: avatar(cv, p[0], p[1], 14); pill(cv, p[0] + (60 if nm == 'STANFORD' else -10), p[1] + (40 if nm != 'COLUMBIA' else 70), nm, GD, 16)
    r = random.Random(3); n = int(clamp01((a - 2.6) / 1.2) * 60)
    for i in range(n):
        px = r.uniform(90, 600); py = r.uniform(500, 860); avatar(cv, px, py, 7)
    avatar(cv, H[0], H[1], 18, bg=(200, 40, 50)); pill(cv, H[0] - 40, H[1] - 44, 'HARVARD', WHT, 16)
# 3b se muda a California
@elem
def e_cali(cv, x, y, s, a, **k):
    def case(cv_, w, J):
        cv_.rr(w[0] - 40, w[1] + 8, w[0] + 40, w[1] + 70, 6, (140, 80, 40), OUT, 2); cv_.ln([(w[0] - 12, w[1] + 8), (w[0] - 10, w[1]), (w[0] + 10, w[1]), (w[0] + 12, w[1] + 8)], OUT, 3)
    fig(cv, 360, 1220, 520, 'mark', a, walk=1, arms=((10, 0), (8, 0)), prop_r=case, mouth='smile')
    sg = (60, 1080); cv.rr(sg[0] - 6, 1000, sg[0] + 6, 1200, 0, (120, 100, 80)); cv.rr(sg[0] - 60, 960, sg[0] + 80, 1020, 6, (40, 120, 60), OUT, 2); txf(cv, sg[0] + 10, 990, 'PALO ALTO', 18, WHT)
# 4a los gemelos
@elem
def e_twins(cv, x, y, s, a, **k):
    for i, xx in enumerate((150, 570)):
        ang = 38 + math.sin(a * 6) * 3
        fig(cv, xx, 1150, 600, 'twin', a + i * .1, arms=((10, 0), (ang, 15)) if i == 0 else ((ang, 15), (10, 0)), mouth='open', brows=-1, look=((1, 0) if i == 0 else (-1, 0)))
    fig(cv, 360, 1250, 460, 'mark', a, arms=((40, 60), (40, 60)), mouth='o', brows=1)
# 4b el pago
@elem
def e_payout(cv, x, y, s, a, **k):
    if 'check' not in _BG:
        im = card_layer(600, 270, (220, 236, 222), 5, (60, 110, 70)); d = ImageDraw.Draw(im)
        ltext(im, 40, 40, 'THE FACEBOOK, INC.', 22, (30, 60, 40), FB, 'lm'); ltext(im, 560, 40, '2008', 20, (30, 60, 40), FMONO, 'rm')
        ltext(im, 40, 100, 'PAY TO THE ORDER OF:', 16, (30, 60, 40), FB, 'lm'); ltext(im, 280, 100, 'ConnectU', 28, (20, 30, 90), FSERI, 'lm')
        d.line([270 * SS, 116 * SS, 560 * SS, 116 * SS], fill=(30, 60, 40), width=SS)
        d.rectangle([380 * SS, 140 * SS, 570 * SS, 190 * SS], outline=(30, 60, 40), width=2 * SS); ltext(im, 475, 165, '$65,000,000', 26, (20, 30, 90), FSERI)
        ltext(im, 400, 230, 'M. Zuckerberg', 26, (20, 30, 90), FSERI); d.line([300 * SS, 245 * SS, 560 * SS, 245 * SS], fill=(30, 60, 40), width=SS)
        _BG['check'] = im
    k_ = seg01(a, 0, .5); put(cv, _BG['check'], 360, 690 + (1 - k_) * 300, rot=-4 + (1 - k_) * 20, sc=.8 + .2 * k_)
    fig(cv, 360, 1300, 440, 'mark', a, arms=((15, 0), (15, 0)), mouth='sad', look=(0, -.6))
# 5a la oferta de Yahoo
@elem
def e_yahoo(cv, x, y, s, a, **k):
    J = fig(cv, 190, 1230, 580, 'exec', a, arms=((15, -95), (15, -95)), mouth='smile')
    hl, hr = J['hand_l'], J['hand_r']; bx, by = (hl[0] + hr[0]) / 2, (hl[1] + hr[1]) / 2
    cv.rr(bx - 120, by - 20, bx + 120, by + 120, 8, (40, 40, 44), OUT, 3); cv.rr(bx - 112, by - 14, bx + 112, by + 40, 4, (120, 150, 100))
    for i in range(6): cv.rr(bx - 100 + i * 34, by - 10, bx - 72 + i * 34, by + 36, 2, (150, 180, 120), (60, 90, 50), 1.5)
    cv.ln([(bx - 26, by - 20), (bx - 20, by - 40), (bx + 20, by - 40), (bx + 26, by - 20)], OUT, 6)
    fig(cv, 540, 1230, 540, 'mark', a, arms=((-5, -125), (-5, -125)), mouth='neutral', brows=-1 if a > 2 else 0, look=(-1, 0))
    pill(cv, 190, 520, '$1.000.000.000', GR, 30)
# 5b "No"
@elem
def e_no(cv, x, y, s, a, t_no=1.7, **k):
    sh_ = math.sin((a - t_no) * 14) * 26 * math.exp(-(a - t_no) * 2.5) if a > t_no else 0
    bighead(cv, 360 + sh_, 700, 34, 'mark', a, 'neutral' if a < t_no else 'open', look=(0, 0), brows=-1 if a > t_no else 0)
    cv.poly([(140, 1000), (580, 1000), (640, 1300), (80, 1300)], (146, 150, 160)); cv.ln([(140, 1000), (80, 1300)], OUT, 3); cv.ln([(580, 1000), (640, 1300)], OUT, 3)
# 6a abierto al mundo
@elem
def e_world(cv, x, y, s, a, **k):
    globe(cv, 360, 760, 250, a, dots=clamp01(a / 2.4))
    flogo(cv, 360, 760 - 330, 40)
# 6b noticias, fotos y me gusta
@elem
def e_feed(cv, x, y, s, a, t_ph=1.17, t_like=1.76, t_bill=3.74, **k):
    px0, py0, px1, py1 = 160, 400, 560, 1180
    cv.rr(px0 - 14, py0 - 14, px1 + 14, py1 + 14, 40, (24, 24, 28), OUT, 3); cv.rr(px0, py0, px1, py1, 26, (236, 238, 244))
    cv.rr(px0, py0, px1, py0 + 70, 0, FBB); txf(cv, px0 + 24, py0 + 38, 'facebook', 28, WHT, FB, 'lm')
    off = (a * 90) % 260
    for j in range(5):
        yy = py0 + 90 + j * 260 - off
        if yy > py1 - 40 or yy < py0 + 70 - 220: continue
        cv.rr(px0 + 14, max(py0 + 74, yy), px1 - 14, min(py1 - 10, yy + 240), 8, WHT, (210, 214, 224), 1.5)
        if yy > py0 + 74:
            avatar(cv, px0 + 44, yy + 30, 18); cv.rr(px0 + 72, yy + 18, px0 + 220, yy + 28, 2, (120, 130, 150)); cv.rr(px0 + 72, yy + 34, px0 + 160, yy + 42, 2, (190, 196, 210))
        if a > t_ph and yy + 60 > py0 + 74 and yy + 180 < py1:
            cv.rr(px0 + 24, yy + 60, px1 - 24, yy + 180, 4, [(120, 180, 230), (240, 190, 120), (130, 200, 140), (230, 140, 150), (170, 150, 230)][j], OUT, 1)
            cv.poly([(px0 + 40, yy + 175), (px0 + 140, yy + 90), (px0 + 230, yy + 175)], (255, 255, 255, 90))
        if a > t_like and yy + 210 < py1: thumb(cv, px0 + 44, yy + 208, 14)
    if a > t_like:
        for i in range(6):
            t = ((a - t_like) * .8 + i / 6) % 1; thumb(cv, 600 + math.sin(t * 7 + i) * 30, 1100 - t * 620, 16 + 6 * (1 - t))
# 7a compras
def ig_icon(cv, x, y, s):
    for j in range(10):
        t = j / 9; cv.rr(x - s + t * s * .05, y - s + t * 2 * s * .95, x + s, y - s + (t + .12) * 2 * s * .95, 0, mixc((130, 60, 200), (250, 170, 60), t))
    cv.rr(x - s, y - s, x + s, y + s, s * .3, None, OUT, 2); cv.rr(x - s * .62, y - s * .62, x + s * .62, y + s * .62, s * .22, None, WHT, s * .1)
    cv.ell(x - s * .28, y - s * .28, x + s * .28, y + s * .28, None, WHT, s * .1); cv.ell(x + s * .32, y - s * .42, x + s * .44, y - s * .3, WHT)
def wa_icon(cv, x, y, s):
    cv.rr(x - s, y - s, x + s, y + s, s * .3, (40, 200, 100), OUT, 2); cv.ell(x - s * .6, y - s * .62, x + s * .6, y + s * .58, None, WHT, s * .1)
    cv.poly([(x - s * .5, y + s * .3), (x - s * .66, y + s * .7), (x - s * .25, y + s * .52)], WHT)
@elem
def e_buy(cv, x, y, s, a, **k):
    flogo(cv, 360, 860, 110)
    for i, (fn, t0, lab) in enumerate(((ig_icon, .0, 'INSTAGRAM · 2012 · ≈ $1.000 M'), (wa_icon, .75, 'WHATSAPP · 2014 · ≈ $19.000 M'))):
        k_ = seg01(a, t0 + .3, t0 + 1.1); sx, sy = (150 if i == 0 else 570), 640
        px = sx + (360 - sx) * k_ * .55; py = sy + (860 - sy) * k_ * .55
        if a > t0: fn(cv, px, py, 70 * (1 - .2 * k_)); pill(cv, 360, 1060 + i * 62, lab, WHT, 22)
# 7b ante el Congreso
@elem
def e_hearing(cv, x, y, s, a, **k):
    for i, xx in enumerate((90, 250, 470, 630)): fig(cv, xx, 560, 190, 'senator', a + i, arms=((10, 0), (10, 0)), mouth='talk' if i == 1 else 'neutral', look=(0, .8))
    J = fig(cv, 360, 1280, 520, 'markst', a, arms=((20, -60), (20, -60)), mouth='talk', brows=1)
    cv.rr(40, 1030, 680, 1290, 0, (110, 70, 40), OUT, 3); cv.ln([(40, 1034), (680, 1034)], (160, 110, 70), 4)
    cv.rr(270, 1060, 450, 1110, 4, (240, 236, 226), OUT, 2); txf(cv, 360, 1085, 'Mr. Zuckerberg', 18, (30, 30, 34), FSERIF)
    cv.ln([(480, 1030), (430, 900)], (40, 40, 44), 5); cv.ell(418, 880, 444, 910, (40, 40, 44))
    r = random.Random(int(a * 3))
    if r.random() < .5: gdot(cv, r.choice((60, 660)), r.uniform(700, 1000), 160, (255, 255, 255), 160)
# 8a 3.000 millones
@elem
def e_planet(cv, x, y, s, a, **k):
    globe(cv, 360, 760, 270, a + 30, dots=1.0, seed=9)
    network(cv, 360, 760, a, 26, 300, 7, 1.0, 10)
# 8b vuelta al cuarto
@elem
def e_back(cv, x, y, s, a, **k):
    network(cv, 360, 700, a, 30, 300, 11, clamp01(a / 2.5), 9)
    fig(cv, 360, 1180, 560, 'mark', a, arms=((20, -70), (20, -70)), mouth='smile', look=(0, .6))
    gdot(cv, 360, 690, 200, (120, 170, 255), 90)
    cv.rr(-10, 960, 730, 1290, 0, (110, 76, 50)); cv.ln([(-10, 962), (730, 962)], (150, 110, 70), 4)
    laptop(cv, 360, 960, 280, a, back=True)

SEG = [
[Sh('night', [I('hook', 360, 640, 1.0, pop=0)], ('bits', 'vig'), PUSH, punch=.06),
 Sh('dorm', [I('dorm', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='19 AÑOS · SU HABITACIÓN', col=WHT, t='diecinueve')], ('vig',), PUSH, tr='whip', at='Y')],
[Sh('campus', [I('campus', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='HARVARD · 2003', col=(200, 40, 50), t=0.1), I('chip', 360, 1240, text='MARK ZUCKERBERG', col=WHT, t='Mark')], ('leaves', 'vig'), PUSH),
 Sh('fbdark', [I('facemash', 360, 640, 1.0, pop=0, t_casi=4.6), I('stamp', 290, 1170, text='CASI LO EXPULSAN', size=40, col=RD, t='Casi')], ('vig',), FLAT, tr='whip', at='Facemash')],
[Sh('dorm', [I('launch', 360, 640, 1.0, pop=0, t_l=2.27), I('chip', 360, 470, text='THE FACEBOOK', col=FBL, t='lanzó')], ('vig',), PUSH),
 Sh('fbdark', [I('signup', 360, 640, 1.0, pop=0), I('counter', 360, 1170, .62, to=1200, dur=2.4, pre='+', sub='REGISTRADOS EN 24 HORAS', col=FBL, t=0.1)], ('bits', 'vig'), FLAT, tr='whip', at='solo')],
[Sh('fbmap', [I('usmap', 360, 640, 1.0, pop=0), I('chip', 360, 1000, text='DE HARVARD A TODO EE.UU.', col=GD, t=0.1)], ('bits', 'vig'), FLAT),
 Sh('cali', [I('cali', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='DEJÓ HARVARD', col=RD, t=0.05), I('chip', 360, 540, text='CALIFORNIA · 2004', col=WHT, t='California')], ('vig',), PUSH, tr='whip', at='Mark')],
[Sh('office2', [I('twins', 360, 640, 1.0, pop=0), I('chip', 360, 420, text='«¡NOS ROBÓ LA IDEA!»', col=RD, t='acusaron')], ('vig',), PUSH, shake=.2),
 Sh('fbdark', [I('payout', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='ACUERDO · 2008', col=WHT, t=0.05)], ('vig',), PUSH, tr='whip', at='pagándoles')],
[Sh('office2', [I('yahoo', 360, 640, 1.0, pop=0), I('chip', 360, 1215, text='YAHOO OFRECE', col=(160, 90, 220), t='Yahoo')], ('vig',), PUSH),
 Sh('fbdark', [I('no', 360, 640, 1.0, pop=0, t_no=1.7), I('chip', 360, 462, text='MARK · 22 AÑOS', col=WHT, t='veintidós'), I('stamp', 360, 1120, text='¡NO!', size=90, col=RD, t='dijo')], ('vig',), PUSH, tr='whip', at='Mark')],
[Sh('space', [I('world', 360, 640, 1.0, pop=0), I('chip', 360, 1150, text='2006 · ABIERTO A TODO EL MUNDO', col=FBL, t=0.2)], ('vig',), PUSH),
 Sh('fbdark', [I('feed', 360, 640, 1.0, pop=0, t_ph=1.17, t_like=1.76), I('counter', 360, 1185, .62, to=1000000000, dur=1.0, sub='USUARIOS · 2012', col=GD, t='alcanzó')], ('vig',), FLAT, tr='whip', at='Llegaron')],
[Sh('fbdark', [I('buy', 360, 640, 1.0, pop=0), I('chip', 360, 480, text='COMPRÓ A LA COMPETENCIA', col=GD, t=0.05)], ('bits', 'vig'), PUSH),
 Sh('hearing', [I('hearing', 360, 640, 1.0, pop=0), I('chip', 360, 700, text='2018 · ESCÁNDALO DE DATOS', col=RD, t='escándalo')], ('vig',), PUSH, tr='whip', at='declarar')],
[Sh('space', [I('planet', 360, 640, 1.0, pop=0), I('counter', 360, 1170, .7, to=3000000000, dur=1.3, pre='≈ ', sub='PERSONAS CADA MES', col=FBL, t=0.1)], ('vig',), PUSH),
 Sh('dorm', [I('back', 360, 640, 1.0, pop=0), I('big', 360, 1095, text='TODO EMPEZÓ', col=WHT, size=50, t=0.1), I('big', 360, 1165, text='EN UN CUARTO DE HARVARD', col=FBL, size=36, t='estudiantes')], ('vig',), PUSH, tr='flash', at='Y')],
]

if __name__ == '__main__': run(SEG, KEYS)
