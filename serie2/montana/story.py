import sys, importlib.util; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/titanic', '/home/user/jose/serie2/monalisa', '/home/user/jose/serie2/oro']
_sp = importlib.util.spec_from_file_location('fbs', '/home/user/jose/serie2/facebook/story.py'); fbs = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(fbs)
from kit import *
import kit
import front as F
from front import fig
from ship import gdot
from gold import fbm
from chars import capsule
I, Sh, ease, pill = fbs.I, fbs.Sh, fbs.ease, fbs.pill
txf, clamp01, seg01, pop, sparkle, cached, paste_bg, up, sub_cv = fbs.txf, fbs.clamp01, fbs.seg01, fbs.pop, fbs.sparkle, fbs.cached, fbs.paste_bg, fbs.up, fbs.sub_cv
vgrad, spot, globe, bighead, STU = fbs.vgrad, fbs.spot, fbs.globe, fbs.bighead, fbs.STU
XX, YY = fbs.XX, fbs.YY
FB, FR, FSERIF = fbs.FB, fbs.FR, fbs.FSERIF
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
RQ.FADE_IN = 0
SS = R.S; TAU = 2 * math.pi
BR = (126, 80, 44); BRL = (168, 112, 64); BRD = (80, 48, 24)
WHT = (255, 255, 255); RD = (236, 60, 60); GR = (110, 230, 150); GD = (255, 210, 90); CY = (90, 200, 255); OR = (255, 160, 60)
OUT = (24, 20, 18)
KEYS = {'pesaría', 'montaña', 'excrementos', 'humanos', 'año', 'enorme', 'cuenta', 'ciento', 'treinta', 'gramos', 'caca', 'día', 'cincuenta', 'kilos',
        'adolescente', 'ocho', 'mil', 'millones', 'personas', 'millón', 'toneladas', 'tres', 'empire', 'state', 'veinticuatro', 'horas', 'cuatrocientos',
        'sesenta', 'pirámides', 'egipto', 'quinientos', 'metros', 'eiffel', 'dos', 'kilómetros', 'cuartas', 'agua', 'bacterias', 'intestinos',
        'quinientos', 'saneamiento', 'ríos', 'campos', 'abono', 'biogás', 'energía', 'cadena', 'parte'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.14, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5)
SH = (0, 0, 0, 170)
def stxt(cv, x, y, t, sz, col, path=FB):
    txf(cv, x + 3, y + 3, t, sz, SH, path); txf(cv, x, y, t, sz, col, path)

# ======================= personajes (de frente) =======================
F.KINDS.update({
    'sci':  dict(jacket=(240, 240, 240), shirt=(150, 190, 230), pants=(60, 64, 80), tie=(40, 80, 160), hair=(90, 60, 40), glasses=True, skin=(236, 200, 170), eyes=(70, 110, 160)),
    'per':  dict(shirt=(230, 120, 60), pants=(50, 60, 100), hair=(40, 30, 24), skin=(222, 180, 144), eyes=(86, 58, 36)),
    'teen': dict(shirt=(90, 170, 120), pants=(60, 70, 110), hair=(120, 76, 40), skin=(240, 206, 176), eyes=(70, 110, 160)),
    'kid':  dict(shirt=(230, 200, 90), pants=(90, 70, 50), hair=(20, 18, 16), skin=(150, 104, 72), eyes=(50, 34, 20), short_sleeve=True),
})

# ======================= fondos =======================
def bg_sky(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((90, 150, 220), (250, 214, 170), 1.0); im = up(a_); c = sub_cv(im)
        c.ell(520, 300, 640, 420, (255, 246, 210))
        c.poly([(-10, 1000), (180, 940), (400, 990), (730, 930), (730, 1290), (-10, 1290)], (120, 160, 90))
        return im
    paste_bg(cv, cached('sky', mk))
def bg_lab(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((200, 212, 220), (150, 166, 178)) * (.32 + .5 * spot(360, 640, 800, 1.1))[..., None]
        im = up(a_); c = sub_cv(im)
        for j in range(12): c.ln([(-10, 360 + j * 60), (730, 360 + j * 60)], (200, 210, 216, 90), 2)
        c.rr(-10, 1000, 730, 1290, 0, (230, 232, 236)); c.ln([(-10, 1002), (730, 1002)], (140, 150, 160), 4)
        return im
    paste_bg(cv, cached('lab', mk))
def bg_field(cv, lt, pan=0, **k):
    def mk():
        a_ = vgrad((150, 190, 220), (230, 220, 180), 1.0); im = up(a_); c = sub_cv(im)
        c.poly([(-10, 760), (240, 700), (520, 750), (730, 700), (730, 1290), (-10, 1290)], (130, 160, 90))
        t = np.linspace(0, 1, 30)
        L = [(320 + math.sin(u * 5) * 60 - 20 - u * 260, 760 + u * 530) for u in t]; Rr = [(340 + math.sin(u * 5) * 60 + 20 + u * 260, 760 + u * 530) for u in t]
        c.poly(L + Rr[::-1], (100, 108, 80))
        return im
    paste_bg(cv, cached('field', mk))
    r = random.Random(3)
    for i in range(16):
        u = ((r.random() + lt * .08) % 1); px = 330 + math.sin(u * 5) * 60 + r.uniform(-.8, .8) * (20 + u * 240); py = 760 + u * 530
        s = 6 + u * 18; cv.ell(px - s, py - s * .5, px + s, py + s * .5, (90, 62, 30, 200))
    for i in range(10):
        u = ((i / 10) + lt * .05) % 1; px = 330 + math.sin(u * 5) * 60; py = 760 + u * 530; w = 10 + u * 120
        cv.ln([(px - w, py), (px - w * .4, py - 3), (px + w * .2, py)], (180, 190, 160, 120), 2)
kit.BG.update({'sky': bg_sky, 'lab': bg_lab, 'field': bg_field})

# ======================= dibujos =======================
def poop(cv, x, y, s, face=False, a=0.0, col=BR):
    """caca estilizada en espiral; (x,y) = base."""
    lt = tuple(min(255, int(c * 1.3)) for c in col); dk = tuple(int(c * .6) for c in col)
    tiers = [(1.0, 0), (.78, .34), (.54, .62)]
    for w, h in tiers:
        cy = y - s * h - s * .18; cv.ell(x - s * w * .62, cy - s * .2, x + s * w * .62, cy + s * .2, col, OUT, max(1, s * .04))
        cv.ell(x - s * w * .4, cy - s * .15, x + s * w * .05, cy - s * .04, lt + (150,))
    tip = [(x - s * .18, y - s * .86), (x + s * .06, y - s * 1.12), (x + s * .2, y - s * .86)]
    cv.poly(tip, col); cv.ln(tip, OUT, max(1, s * .04))
    if face:
        bl = 1.5 < (a * 1.3) % 3 < 1.62
        for sx in (-1, 1):
            ex, ey = x + sx * s * .2, y - s * .55
            if bl: cv.ln([(ex - s * .08, ey), (ex + s * .08, ey)], OUT, max(1, s * .04))
            else: cv.ell(ex - s * .1, ey - s * .13, ex + s * .1, ey + s * .13, WHT, OUT, max(1, s * .03)); cv.ell(ex - s * .05, ey - s * .06, ex + s * .05, ey + s * .07, OUT)
        m = [(x - s * .2 + s * .4 * t, y - s * .32 + math.sin(t * math.pi) * s * .1) for t in np.linspace(0, 1, 8)]
        cv.ln(m, OUT, max(1, s * .05))
def mountain(cv, cx, base, h, w, a=0.0, face=False):
    """montaña de caca: capas en espiral."""
    gdot(cv, cx, base - h * .4, w * .7, (255, 200, 120), 50)
    n = 6
    for i in range(n):
        t0 = i / n; t1 = (i + 1) / n; wy = base - h * t0; w0 = w * (1 - t0 * .82) / 2
        th = h / n * 1.25
        pts = [(cx + math.cos(u) * w0, wy - th * .5 + math.sin(u) * th * .55) for u in np.linspace(0, math.pi, 20)]
        top = [(cx + math.cos(u) * w0 * .96, wy - th * .5 - math.sin(u) * th * .35) for u in np.linspace(math.pi, 0, 20)]
        col = tuple(int(c * (.85 + .25 * (i % 2))) for c in BR)
        cv.poly(pts + top, col); cv.ln(pts + top + [pts[0]], OUT, max(1.5, w * .004))
        cv.ln([(cx - w0 * .7, wy - th * .7), (cx - w0 * .1, wy - th * .78)], tuple(min(255, int(c * 1.4)) for c in BR) + (140,), max(2, w * .01))
    tip = [(cx - w * .06, base - h * .98), (cx + w * .01, base - h * 1.1), (cx + w * .07, base - h * .98)]
    cv.poly(tip, BR); cv.ln(tip, OUT, 2)
    if face:
        s = h * .18; bl = 1.5 < (a * 1.3) % 3 < 1.62
        for sx in (-1, 1):
            ex, ey = cx + sx * s * .55, base - h * .5
            if bl: cv.ln([(ex - s * .2, ey), (ex + s * .2, ey)], OUT, 4)
            else: cv.ell(ex - s * .22, ey - s * .28, ex + s * .22, ey + s * .28, WHT, OUT, 3); cv.ell(ex - s * .1, ey - s * .12, ex + s * .1, ey + s * .16, OUT)
        m = [(cx - s * .45 + s * .9 * t, base - h * .3 + math.sin(t * math.pi) * s * .25) for t in np.linspace(0, 1, 10)]
        cv.ln(m, OUT, 5)
    # moscas
    for i in range(5):
        ang = a * (2 + i * .3) + i * 1.3; fx, fy = cx + math.cos(ang) * w * .4, base - h * .8 + math.sin(ang * 1.4) * h * .25
        cv.ell(fx - 4, fy - 3, fx + 4, fy + 3, (20, 20, 24)); cv.ell(fx - 6, fy - 8, fx, fy - 2, (220, 230, 255, 160)); cv.ell(fx, fy - 8, fx + 6, fy - 2, (220, 230, 255, 160))
def scale_big(cv, x, y, w, a, txt, col=GD):
    cv.rr(x - w / 2, y, x + w / 2, y + w * .32, 14, (70, 76, 90), OUT, 3)
    cv.rr(x - w * .3, y + w * .06, x + w * .3, y + w * .24, 8, (20, 30, 24), (120, 130, 140), 2)
    txf(cv, x, y + w * .15, txt, w * (.1 if len(txt) < 9 else .065), col, fbs.FMONO)
    cv.rr(x - w * .55, y - 16, x + w * .55, y + 4, 6, (160, 166, 176), OUT, 3)
def kitchen_scale(cv, x, y, w, val):
    cv.rr(x - w / 2, y - w * .25, x + w / 2, y + w * .2, 14, (236, 236, 240), OUT, 3)
    cv.rr(x - w * .28, y - w * .12, x + w * .28, y + w * .08, 6, (40, 60, 50), OUT, 2); txf(cv, x, y - w * .02, f'{val} g', w * .1, (120, 255, 160), fbs.FMONO)
    cv.ell(x - w * .45, y - w * .36, x + w * .45, y - w * .22, (200, 204, 210), OUT, 3)
def balance(cv, x, y, w, tilt, a):
    cv.rr(x - 14, y, x + 14, y + 380, 4, (120, 126, 140), OUT, 3); cv.rr(x - 90, y + 370, x + 90, y + 400, 8, (90, 96, 110), OUT, 3)
    ang = tilt; dx, dy = math.cos(ang) * w / 2, math.sin(ang) * w / 2
    L, Rr = (x - dx, y - dy), (x + dx, y + dy)
    cv.ln([L, Rr], (150, 156, 170), 12); cv.ln([L, Rr], OUT, 2); cv.ell(x - 16, y - 16, x + 16, y + 16, GD, OUT, 3)
    pans = []
    for p in (L, Rr):
        cv.ln([p, (p[0] - 90, p[1] + 160)], (90, 96, 110), 3); cv.ln([p, (p[0] + 90, p[1] + 160)], (90, 96, 110), 3)
        cv.poly([(p[0] - 120, p[1] + 160), (p[0] + 120, p[1] + 160), (p[0] + 90, p[1] + 186), (p[0] - 90, p[1] + 186)], (200, 206, 216)); cv.ln([(p[0] - 120, p[1] + 160), (p[0] + 120, p[1] + 160), (p[0] + 90, p[1] + 186), (p[0] - 90, p[1] + 186), (p[0] - 120, p[1] + 160)], OUT, 3)
        pans.append((p[0], p[1] + 160))
    return pans
def esb(cv, x, base, h, fill=0.0, col=(170, 176, 190)):
    """rascacielos tipo Empire State; fill = fracción llena de marrón."""
    tiers = [(0, .6, .34), (.6, .78, .24), (.78, .86, .16), (.86, .9, .1)]
    for t0, t1, w in tiers:
        cv.rr(x - h * w / 2, base - h * t1, x + h * w / 2, base - h * t0, 2, col, OUT, 2)
    cv.ln([(x, base - h * .9), (x, base - h)], OUT, 3)
    if fill > 0:
        fy = base - h * fill
        for t0, t1, w in tiers:
            y0 = max(fy, base - h * t1)
            if y0 < base - h * t0: cv.rr(x - h * w / 2 + 3, y0, x + h * w / 2 - 3, base - h * t0 - 1, 0, BR + (235,))
    for j in range(int(h * .6 / 16)):
        cv.ln([(x - h * .15, base - 10 - j * 16), (x + h * .15, base - 10 - j * 16)], (100, 110, 130, 90), 2)
def pyramid(cv, x, base, w, col=(222, 190, 120)):
    cv.poly([(x - w / 2, base), (x, base - w * .64), (x + w / 2, base)], col); cv.poly([(x, base - w * .64), (x + w / 2, base), (x + w * .1, base)], tuple(int(c * .78) for c in col))
    cv.ln([(x - w / 2, base), (x, base - w * .64), (x + w / 2, base)], OUT, max(1, w * .02))
def eiffel(cv, x, base, h, col=(120, 90, 70)):
    L = [(x - h * .32 + (h * .3) * (1 - (1 - t) ** 2.2) , base - h * t) for t in np.linspace(0, .92, 16)]
    Rr = [(2 * x - p[0], p[1]) for p in L]
    cv.poly(L + Rr[::-1], col); cv.ln(L, OUT, 2); cv.ln(Rr, OUT, 2)
    cv.poly([(x - h * .17, base), (x, base - h * .2), (x + h * .17, base)], (150, 190, 230)); cv.ln([(x - h * .17, base), (x, base - h * .2), (x + h * .17, base)], OUT, 2)
    for t, ww in ((.3, .22), (.58, .12)): cv.rr(x - h * ww, base - h * t - 6, x + h * ww, base - h * t + 4, 2, col, OUT, 2)
    cv.ln([(x, base - h * .92), (x, base - h)], OUT, 3)
    for j in range(10): yy = base - h * (j / 10) * .9; cv.ln([(x - h * .02, yy), (x + h * .02, yy - 10)], (90, 60, 44), 1)
def ruler(cv, x, base, h, k, label, col=GD):
    top = base - h * k
    cv.ln([(x, base), (x, top)], col, 4)
    for j in range(11):
        yy = base - h * j / 10
        if yy >= top: cv.ln([(x - (14 if j % 5 == 0 else 8), yy), (x + (14 if j % 5 == 0 else 8), yy)], col, 3)
    cv.ln([(x - 18, top), (x + 18, top)], col, 5)
    if k > .95: pill(cv, x + 80, top, label, col, 24)
def drop(cv, x, y, r, fill, a):
    pts = [(x + math.cos(t) * r, y + math.sin(t) * r) for t in np.linspace(-math.pi * .15, math.pi * 1.15, 30)] + [(x, y - r * 1.7)]
    cv.poly(pts, (30, 60, 110));
    fy = y + r - 2 * r * fill
    cl = [p for p in pts]
    # relleno por bandas
    for j in range(int(r * 2.7)):
        yy = y + r - j
        if yy < fy: break
        if yy > y - r * 1.7:
            if yy >= y - r * .5:
                half = math.sqrt(max(0, r * r - (yy - y) ** 2))
            else:
                half = r * .55 * (yy - (y - r * 1.7)) / (r * 1.2)
            cv.ln([(x - half + 2, yy), (x + half - 2, yy)], (70, 150, 230), 2)
    cv.ln(pts + [pts[0]], OUT, 3)
    cv.ell(x - r * .5, y - r * .5, x - r * .2, y - r * .1, (255, 255, 255, 120))
def bacterium(cv, x, y, s, ang, col, a):
    dx, dy = math.cos(ang) * s, math.sin(ang) * s
    for k in range(3):
        ph = a * 8 + k
        cv.ln([(x - dx, y - dy), (x - dx * 1.5 + math.sin(ph) * 6, y - dy * 1.5 + math.cos(ph) * 6), (x - dx * 2, y - dy * 2 + math.sin(ph) * 8)], col, 2)
    capsule(cv, (x - dx, y - dy), (x + dx, y + dy), s * .45, s * .45, col, OUT, 1.5)
    cv.ell(x - s * .2, y - s * .2, x + s * .05, y, (255, 255, 255, 120))
def person_icon(cv, x, y, s, col):
    cv.ell(x - s * .3, y - s, x + s * .3, y - s * .4, col); cv.rr(x - s * .42, y - s * .35, x + s * .42, y + s * .4, s * .15, col)
def toilet(cv, x, base, s):
    cv.rr(x - s * .55, base - s * 1.9, x + s * .55, base - s * 1.3, 8, (214, 218, 226), OUT, 3)  # cisterna alta
    cv.ln([(x - s * .1, base - s * 1.3), (x - s * .1, base - s * .7)], (210, 214, 220), 8)
    cv.ell(x - s * .6, base - s * .78, x + s * .6, base - s * .5, (214, 218, 226), OUT, 3); cv.ell(x - s * .45, base - s * .74, x + s * .45, base - s * .56, (150, 200, 230))
    cv.poly([(x - s * .5, base - s * .64), (x + s * .5, base - s * .64), (x + s * .3, base), (x - s * .3, base)], (200, 204, 214)); cv.ln([(x - s * .5, base - s * .64), (x - s * .3, base), (x + s * .3, base), (x + s * .5, base - s * .64)], OUT, 3)

# ======================= escenas =======================
@elem
def e_mhook(cv, x, y, s, a, **k):
    g = .75 + .25 * clamp01(a / 3.5)
    mountain(cv, 360, 960, 470 * g, 560 * g, a, face=True)
    scale_big(cv, 360, 985, 560, a, '? ? ? t' if a < 3.7 else '??? MILLONES t', RD if a % .5 < .25 else GD)
    stxt(cv, 360, 395, 'TODA LA CACA HUMANA', 40, WHT)
    stxt(cv, 360, 450, 'DE 1 AÑO', 44, GD)
    for i in range(6):
        ph = (a * .7 + i / 6) % 1
        poop(cv, 80 + i * 112, 360 + ph * 440, 22, False, a)
@elem
def e_sci(cv, x, y, s, a, **k):
    cv.rr(40, 440, 680, 700, 10, (34, 70, 52), (150, 110, 70), 8)
    eqs = ['130 g × 365 días', '× 8.100.000.000', '= ¿ ? ? ?']
    for j, e in enumerate(eqs):
        kk = seg01(a, .3 + j * .7, .8 + j * .7)
        if kk > 0: txf(cv, 360, 500 + j * 70, e[:max(1, int(len(e) * kk))], 40, (240, 240, 230) if j < 2 else GD, fbs.FMONO)
    fig(cv, 360, 1260, 540, 'sci', a, arms=((60, 80), (100, 40)), mouth='talk', brows=1)
@elem
def e_gram(cv, x, y, s, a, **k):
    v = int(130 * clamp01(a / 2.2))
    kitchen_scale(cv, 470, 940, 300, v)
    poop(cv, 470, 900, 70, True, a)
    fig(cv, 190, 1270, 480, 'per', a, arms=((25, 150), (10, 0)), mouth='o', brows=1, look=(.6, 0))
    # pinza en la nariz: mano cerca de la cara
@elem
def e_teen(cv, x, y, s, a, **k):
    tilt = -.12 * (1 - seg01(a, .3, 1.6)) + .02 * math.sin(a * 3) * (1 - seg01(a, 1.6, 2.5))
    pans = balance(cv, 360, 560, 440, tilt, a)
    (lx, ly), (rx, ry) = pans
    fig(cv, lx, ly, 260, 'teen', a, arms=((30, 20), (30, 20)), mouth='o' if a < 1.6 else 'smile', brows=1)
    n = int(40 * clamp01(a / 1.4)); r = random.Random(2)
    for i in range(n):
        row = 0; cnt = 0
        rr_ = i; lvl = 0
        while rr_ >= 9 - lvl: rr_ -= 9 - lvl; lvl += 1
        px = rx - (8 - lvl) * 13 + rr_ * 26 + lvl * 0; py = ry - lvl * 22
        poop(cv, px, py, 22, False, a)
@elem
def e_crowd(cv, x, y, s, a, **k):
    globe(cv, 360, 720, 250, a + 3, dots=1.0, seed=6)
    r = random.Random(5)
    n = int(70 * clamp01(a / 2.4))
    for i in range(n):
        ang = r.uniform(0, TAU); d = r.uniform(280, 330)
        px, py = 360 + math.cos(ang) * d, 720 + math.sin(ang) * d * 1.05
        bighead(cv, px, py, 1.4, STU[i % 10], a + i, 'smile')
@elem
def e_rain(cv, x, y, s, a, **k):
    h = 120 + 260 * clamp01(a / 3.6)
    mountain(cv, 360, 1060, h, h * 1.25, a)
    r = random.Random(9)
    for i in range(26):
        sp = r.uniform(.8, 1.3); ph = (a * sp + r.random()) % 1; px = r.uniform(80, 640)
        poop(cv, px, 330 + ph * (1060 - h * .6 - 330), r.uniform(14, 26), False, a)
@elem
def e_esb(cv, x, y, s, a, **k):
    for i, px in enumerate((150, 360, 570)):
        p = pop(a, .9 + i * .25)
        if p <= 0: continue
        fill = seg01(a, 1.6 + i * .3, 3.0 + i * .3)
        esb(cv, px, 1150, 560 * min(p, 1.05), fill)
    # reloj 24 h
    cx_, cy_ = 600, 470; cv.ell(cx_ - 60, cy_ - 60, cx_ + 60, cy_ + 60, (250, 250, 252), OUT, 3)
    ang = a * 6; cv.ln([(cx_, cy_), (cx_ + math.sin(ang) * 48, cy_ - math.cos(ang) * 48)], RD, 4); cv.ln([(cx_, cy_), (cx_ + math.sin(ang / 12) * 30, cy_ - math.cos(ang / 12) * 30)], OUT, 6)
    txf(cv, cx_, cy_ + 34, '24 h', 16, (60, 60, 70))
@elem
def e_year(cv, x, y, s, a, **k):
    h = 300 + 160 * clamp01(a / 3.0)
    mountain(cv, 360, 1010, h, h * 1.3, a, face=True)
@elem
def e_pyr(cv, x, y, s, a, **k):
    n = int(64 * clamp01(a / 1.6))
    for i in range(n):
        c_, r_ = i % 8, i // 8; px = 70 + c_ * 83; py = 470 + r_ * 70
        pyramid(cv, px, py + 50, 70)
    if a > 1.7: mountain(cv, 360, 1210, 200, 300, a)
@elem
def e_cmp(cv, x, y, s, a, **k):
    base = 1120; H = 520   # 500 m ~ 520 px
    k_ = seg01(a, 0, 2.4)
    mountain(cv, 290, base, H * k_ + 4, (H * 1.1) * (.4 + .6 * k_), a, face=k_ > .8)
    eh = H * 330 / 500
    if a > 4.0:
        p = min(pop(a, 4.0), 1); eiffel(cv, 625, base, eh * p)
        if p > .95: pill(cv, 590, base - eh - 30, 'TORRE EIFFEL 330 m', WHT, 18)
    ruler(cv, 48, base, H, seg01(a, 1.8, 2.8), '≈ 500 m')
    fig(cv, 520, base, 26, 'per', a)
    if a > 5.1:
        kk = seg01(a, 5.1, 5.8); w = H * 1.1 * .5 * kk
        cv.ln([(290 - w, base + 40), (290 + w, base + 40)], CY, 4)
        if kk > .95: pill(cv, 290, base + 80, '≈ 2 KM DE ANCHO', CY, 22)
@elem
def e_water(cv, x, y, s, a, **k):
    drop(cv, 360, 820, 210, .75 * seg01(a, 2.6, 3.4), a)
    if a > 3.0: stxt(cv, 360, 860, '75%', int(80 * min(pop(a, 3.0), 1.1)), WHT)
    if a > 3.2: pill(cv, 360, 1150, 'AGUA', CY, 30)
@elem
def e_bact(cv, x, y, s, a, **k):
    gdot(cv, 360, 780, 380, (120, 255, 160), 60)
    cv.ell(70, 490, 650, 1070, (230, 240, 210), (60, 70, 80), 18)
    r = random.Random(4)
    for i in range(34):
        px = 360 + r.uniform(-230, 230) + math.sin(a * r.uniform(1, 2) + i) * 16; py = 780 + r.uniform(-230, 230) + math.cos(a * r.uniform(1, 2) + i) * 16
        if (px - 360) ** 2 + (py - 780) ** 2 > 255 ** 2: continue
        bacterium(cv, px, py, r.uniform(14, 26), r.uniform(0, TAU) + a * .5, r.choice([(120, 200, 110), (200, 140, 200), (230, 180, 80), (110, 170, 220)]), a + i)
    cv.ln([(560, 980), (660, 1120)], (60, 70, 80), 30)
@elem
def e_grid(cv, x, y, s, a, **k):
    n = int(100 * clamp01(a / 1.2))
    for i in range(n):
        c_, r_ = i % 10, i // 10; px = 90 + c_ * 60; py = 470 + r_ * 66
        red = i < 43 and a > 2.0
        person_icon(cv, px, py + 30, 24, RD if red else (200, 210, 230))
@elem
def e_river(cv, x, y, s, a, **k):
    fig(cv, 180, 1230, 440, 'kid', a, arms=((10, 0), (70, 40)), mouth='sad', brows=-1)
    fig(cv, 560, 1230, 380, 'stu3', a + 1, arms=((10, 0), (10, 0)), mouth='sad', brows=-1)
@elem
def e_bio(cv, x, y, s, a, **k):
    # abono: planta que crece
    p1 = seg01(a, 1.2, 2.4)
    cv.rr(90, 900, 330, 960, 10, (110, 80, 50), OUT, 2)
    if p1 > 0:
        cv.ln([(210, 900), (210, 900 - 260 * p1)], (60, 150, 60), 8)
        for j in range(int(5 * p1)):
            yy = 860 - j * 50; sx = 1 if j % 2 else -1
            lf = [(210, yy), (210 + sx * 40, yy - 40), (210 + sx * 90, yy - 34), (210 + sx * 50, yy + 4)]; cv.poly(lf, (90, 190, 90)); cv.ln(lf + [lf[0]], OUT, 2)
    # biogás: cúpula + llama + bombilla
    cv.ell(400, 780, 660, 1000, (180, 190, 200), OUT, 3); cv.rr(400, 890, 660, 960, 0, (150, 160, 170), OUT, 3)
    poop(cv, 530, 950, 40, False, a)
    if a > 2.1:
        k_ = min(pop(a, 2.1), 1)
        cv.ln([(530, 780), (530, 700)], (120, 126, 140), 8)
        fl = 30 * k_ * (1 + .15 * math.sin(a * 14))
        cv.poly([(530 - fl * .6, 700), (530, 700 - fl * 2), (530 + fl * .6, 700)], (90, 150, 255)); gdot(cv, 530, 680, 90, (120, 170, 255), int(160 * k_))
    if a > 3.0:
        k_ = min(pop(a, 3.0), 1)
        gdot(cv, 530, 520, 160, (255, 230, 120), int(200 * k_)); cv.ell(500, 470, 560, 540, (255, 240, 170), OUT, 3); cv.rr(512, 540, 548, 570, 3, (150, 150, 160), OUT, 2)
@elem
def e_flush(cv, x, y, s, a, **k):
    mountain(cv, 520, 760, 300, 380, a)
    toilet(cv, 500, 1210, 220)
    pull = a > 1.0 and a < 2.2
    J = fig(cv, 230, 1250, 540, 'per', a, arms=((10, 0), (95 if pull else 110, 15 if pull else 25)), mouth='smile' if a > 2.6 else 'neutral', look=(.4, -.2))
    hx, hy = J['hand_r']; cv.ln([(500 + 88, 1210 - 220 * 1.3), (hx, hy)], (150, 150, 160), 3)
    if a > 1.4:
        k_ = clamp01((a - 1.4) / 1.4)
        if k_ < 1:
            px = 500 + (520 - 500) * k_; py = 1100 - math.sin(k_ * math.pi) * 500 - (1100 - 620) * k_ * .9
            poop(cv, px, py, 26, True, a)
        else: sparkle(cv, 520, 470, 14)

SEG = [
[Sh('night', [I('mhook', 360, 640, 1.0, pop=0)], ('bits', 'vig'), PUSH, punch=.06),
 Sh('lab', [I('sci', 360, 640, 1.0, pop=0), I('chip', 360, 1210, text='HAGAMOS LA CUENTA', col=GD, t='Hagamos')], ('vig',), PUSH, tr='whip', at='cifra')],
[Sh('lab', [I('gram', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='≈ 130 g AL DÍA', col=OR, t='gramos')], ('vig',), PUSH),
 Sh('lab', [I('teen', 360, 640, 1.0, pop=0), I('counter', 360, 1190, .62, to=47, dur=1.4, pre='≈ ', post=' KG', sub='EN UN AÑO', col=OR, t=0.05), I('chip', 360, 470, text='= UN ADOLESCENTE', col=GR, t='adolescente')], ('vig',), PUSH, tr='whip', at='año')],
[Sh('space', [I('crowd', 360, 640, 1.0, pop=0), I('counter', 360, 1170, .62, to=8100000000, dur=1.4, sub='PERSONAS', col=CY, t='ocho')], ('vig',), PUSH),
 Sh('sky', [I('rain', 360, 640, 1.0, pop=0), I('counter', 360, 1190, .62, to=1000000, dur=1.2, post=' t', sub='CADA DÍA', col=OR, t='millón')], ('vig',), FLAT, tr='whip', at='Cada')],
[Sh('sky', [I('esb', 360, 640, 1.0, pop=0), I('chip', 360, 1210, text='3 EMPIRE STATE · CADA DÍA', col=OR, t='State')], ('vig',), PUSH)],
[Sh('night', [I('year', 360, 640, 1.0, pop=0), I('counter', 360, 1170, .62, to=400000000, dur=1.3, pre='≈ ', post=' t', sub='EN UN AÑO', col=GD, t='cuatrocientos')], ('bits', 'vig'), PUSH),
 Sh('sky', [I('pyr', 360, 640, 1.0, pop=0), I('chip', 360, 1000, text='+60 PIRÁMIDES DE GIZA', col=GD, t=1.0)], ('vig',), FLAT, tr='whip', at='más')],
[Sh('sky', [I('cmp', 360, 640, 1.0, pop=0)], ('vig',), PULL)],
[Sh('night', [I('water', 360, 640, 1.0, pop=0)], ('bits', 'vig'), PUSH),
 Sh('lab', [I('bact', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='BACTERIAS DEL INTESTINO', col=GR, t=0.05)], ('vig',), PUSH, tr='whip', at='bacterias')],
[Sh('night', [I('grid', 360, 640, 1.0, pop=0), I('counter', 360, 1190, .62, to=3500, dur=1.0, pre='≈ ', post=' MILLONES', sub='SIN SANEAMIENTO SEGURO', col=RD, t='millones')], ('vig',), FLAT),
 Sh('field', [I('river', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='RÍOS Y CAMPOS CONTAMINADOS', col=RD, t=0.05)], ('vig',), PUSH, tr='whip', at='muchísima')],
[Sh('lab', [I('bio', 360, 640, 1.0, pop=0), I('chip', 210, 1030, text='ABONO', col=GR, t='abono'), I('chip', 530, 1050, text='BIOGÁS', col=CY, t='biogás')], ('vig',), PUSH),
 Sh('lab', [I('flush', 360, 640, 1.0, pop=0), I('big', 360, 450, text='ERES PARTE', col=WHT, size=50, t='eres'), I('big', 360, 510, text='DE LA MONTAÑA', col=OR, size=46, t='parte')], ('vig',), PUSH, tr='whip', at='próxima')],
]

if __name__ == '__main__': run(SEG, KEYS)
