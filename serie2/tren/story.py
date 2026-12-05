import sys; sys.path.insert(0, '/home/user/jose/serie2')
from kit import *
import kit
_sp = importlib.util.spec_from_file_location('chapostory', '/home/user/jose/serie2/chapo/story.py'); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
import rig
from rig import body, POSES
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
I = _m.I
def Sh(bg, items, fx=(), cam=None, at=None, tr=None, shake=0.0, kick=0.0, punch=0.0):
    d = {'bg': bg, 'items': items, 'fx': fx}
    for k, v in (('cam', cam), ('at', at), ('tr', tr)):
        if v is not None: d[k] = v
    d.update(shake=shake, kick=kick, punch=punch); return d
CY = (90, 220, 255); RD = (236, 60, 60); AM = (255, 184, 48); GR = (110, 230, 150); WHT = (255, 255, 255); BL = (90, 150, 255); GOLDC = (232, 190, 90)
KEYS = {'agosto', 'madrugada', 'tren', 'correo', 'media', 'hora', 'dos', 'millones', 'libras', 'glasgow', 'londres', 'vagón', 'dinero', 'guardia', 'quince',
        'bruce', 'reynolds', 'verde', 'guante', 'roja', 'baterías', 'jack', 'mills', 'hierro', 'nunca', 'puente', 'cadena', 'humana', 'ciento', 'veinte', 'camión',
        'granja', 'monopoly', 'reales', 'huellas', 'kétchup', 'policía', 'treinta', 'ronnie', 'biggs', 'escapó', 'seis', 'cincuenta', 'apareció'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.12, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5); DEEP = (1.0, 1.22, .5, .5, .5, .5)
PANR = (1.08, 1.08, .3, .7, .5, .5); PANL = (1.08, 1.08, .7, .3, .5, .5)
TAU = 2 * math.pi
GREEN = (38, 104, 70); MAROON = (116, 28, 34); NOTE1 = (110, 160, 110); NOTE5 = (90, 130, 190)
def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def mixc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def pill(cv, x, y, text, col=WHT, size=22):
    wd = len(text) * size * .62 + 30; cv.rr(x - wd / 2, y - size * .85, x + wd / 2, y + size * .85, size * .85, (0, 6, 14, 210), col, 2); cv.tx(x, y, text, size, col)
def along(pts, t):
    L = [0.0]
    for i in range(1, len(pts)): L.append(L[-1] + math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))
    d = t * L[-1]
    for i in range(1, len(pts)):
        if d <= L[i] or i == len(pts) - 1:
            k = (d - L[i - 1]) / max(L[i] - L[i - 1], 1e-6); return (pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k)
def travel(t, spd, stop=None, go=None):
    """distancia recorrida: velocidad constante, o frenando hasta parar en `stop` s, o arrancando en `go` s"""
    if stop: tt = min(t, stop); return spd * (tt - tt * tt / (2 * stop))
    if go: tt = max(0.0, t); return spd * tt * tt / (2 * go) if tt < go else spd * (go / 2 + tt - go)
    return spd * t
def note(cv, x, y, w, ang, col=NOTE1):
    c, s_ = math.cos(ang), math.sin(ang); h = w * .5
    pts = [(x + (dx * c - dy * s_), y + (dx * s_ + dy * c)) for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
    cv.poly(pts, col); cv.ln(pts + [pts[0]], shade(col, .55), 1.5)
    cv.ell(x + w * .18 * c - h * .22, y + w * .18 * s_ - h * .22, x + w * .18 * c + h * .22, y + w * .18 * s_ + h * .22, shade(col, .75))
def mailsack(cv, x, y, s, col=(176, 160, 120), tag=True):
    cv.ell(x - 34 * s, y - 40 * s, x + 34 * s, y + 42 * s, col, OUT, 2.5); cv.ell(x - 24 * s, y - 30 * s, x - 6 * s, y + 24 * s, (255, 255, 255, 40))
    cv.poly([(x - 12 * s, y - 38 * s), (x + 12 * s, y - 38 * s), (x + 6 * s, y - 54 * s), (x - 6 * s, y - 54 * s)], shade(col, .75)); cv.ln([(x - 14 * s, y - 40 * s), (x + 14 * s, y - 40 * s)], (80, 60, 40), 3 * s)
    if tag: cv.tx(x, y + 8 * s, '£', int(30 * s), (90, 60, 30))

# ======================= fondo nocturno con movimiento =======================
def bg_night(cv, lt, pan=0, spd=0.0, stop=None, go=None, rail=True, gy=1000, moon=True, **k):
    off = travel(lt, spd, stop, go)
    kit._grad(cv, (4, 8, 22), (22, 32, 62)); r = random.Random(2)
    for i in range(90): x, y = r.uniform(0, 720), r.uniform(0, gy - 200); b = r.uniform(60, 220) * (.7 + .3 * math.sin(lt * 2 + i)); cv.ell(x - 1.3, y - 1.3, x + 1.3, y + 1.3, (255, 255, 255, int(b)))
    if moon:
        spr(cv, glow(220, (200, 220, 255), 70, 1.5), 590 - 220, 640 - 220); cv.ell(550, 600, 630, 680, (236, 238, 226)); cv.ell(566, 614, 588, 634, (210, 212, 200)); cv.ell(598, 644, 614, 660, (214, 216, 204))
    def ridge(par, base, amp, col, seed, step=60):
        rr = random.Random(seed); hs = [rr.uniform(0, 1) for _ in range(40)]; o = (off * par) % (step * 40); pts = [(-step, 1400)]
        for i in range(-1, 16):
            xx = i * step - (o % step); idx = (i + int(o // step)) % 40; pts.append((xx, base - amp * hs[idx]))
        pts.append((16 * step, 1400)); cv.poly(pts, col)
    ridge(.05, gy - 120, 90, (14, 22, 40), 3, 90); ridge(.15, gy - 60, 70, (10, 16, 28), 5, 70)
    rr = random.Random(9); o = (off * .4) % 2400
    for i in range(14):
        tx = (i * 180 + rr.uniform(-40, 40) - o) % 2400 - 200
        if -150 < tx < 870:
            th = rr.uniform(70, 150); cv.ln([(tx, gy - 40), (tx, gy - 40 - th * .4)], (8, 10, 14), 8)
            for j in range(4): cv.ell(tx - th * .4 + j * 6, gy - 40 - th + j * th * .15, tx + th * .4 - j * 6, gy - 40 - th * .3 + j * 10, (8 + j * 2, 14 + j * 2, 16 + j))
    cv.rr(-20, gy - 50, 740, 1400, 0, (10, 14, 16))
    spr(cv, glow(600, (120, 140, 180), 26, 1.0), 360 - 600, gy - 80 - 600)
    if rail:
        o = off % 60; cv.rr(-20, gy - 12, 740, gy + 34, 0, (40, 40, 44))
        for i in range(-1, 14): xx = i * 60 - o; cv.poly([(xx, gy + 4), (xx + 30, gy + 4), (xx + 22, gy + 22), (xx - 8, gy + 22)], (54, 42, 32))
        cv.ln([(-20, gy), (740, gy)], (120, 124, 132), 5); cv.ln([(-20, gy - 2), (740, gy - 2)], (190, 200, 220, 160), 2)
        o2 = (off * 1.0) % 520
        for i in range(3):
            px = i * 520 - o2 + 100
            if -40 < px < 760:
                cv.ln([(px, gy - 30), (px, gy - 330)], (20, 18, 16), 7); cv.ln([(px - 34, gy - 310), (px + 34, gy - 310)], (20, 18, 16), 5)
        cv.ln([(-20, gy - 300), (740, gy - 296)], (30, 30, 34, 140), 2)
def bg_room(cv, lt, pan=0, warm=True, **k):
    kit._grad(cv, (26, 18, 12) if warm else (12, 14, 20), (8, 6, 4) if warm else (4, 4, 8)); spr(cv, glow(520, (255, 190, 110) if warm else (140, 160, 200), 60, 1.4), 360 - 520, 600 - 520)
def bg_paper(cv, lt, pan=0, **k):
    kit._grad(cv, (40, 36, 30), (14, 12, 10)); r = random.Random(3)
    for i in range(200): x, y = r.uniform(0, 720), r.uniform(0, 1280); cv.ell(x, y, x + 2, y + 2, (255, 240, 200, 18))
def bg_cell(cv, lt, pan=0, **k):
    kit._grad(cv, (30, 32, 36), (10, 10, 12))
    for i in range(30): y = 300 + i * 34; cv.ln([(0, y), (720, y)], (0, 0, 0, 60), 2)
kit.BG.update({'night': bg_night, 'roomw': bg_room, 'paper': bg_paper, 'cellb': bg_cell})
def fx_notes(cv, lt, **k):
    r = random.Random(23)
    for i in range(30):
        x = r.uniform(-40, 760) + math.sin(lt * 1.5 + i) * 40; sp = r.uniform(90, 200); y = (r.uniform(0, 1400) + lt * sp) % 1400 - 80
        note(cv, x, y, r.uniform(48, 74) * (.6 + .4 * abs(math.cos(lt * 3 + i))), lt * r.uniform(-2, 2) + i, NOTE1 if i % 3 else NOTE5)
def fx_siren(cv, lt, **k):
    ph = int(lt * 4) % 2; spr(cv, glow(520, (60, 120, 255), 80 if ph else 30, 1.8), (-120 if ph == 0 else 840) - 520, 700 - 520)
kit.FX.update(notes=fx_notes, siren=fx_siren)

# ======================= el tren =======================
def wheel(cv, x, y, r, ang):
    cv.ell(x - r, y - r, x + r, y + r, (34, 34, 38), OUT, 2.5); cv.ell(x - r * .78, y - r * .78, x + r * .78, y + r * .78, None, (90, 94, 104), 2)
    for i in range(6): an = ang + i * TAU / 6; cv.ln([(x, y), (x + math.cos(an) * r * .75, y + math.sin(an) * r * .75)], (80, 84, 94), 2.5)
    cv.ell(x - r * .2, y - r * .2, x + r * .2, y + r * .2, (120, 124, 134))
def bogie(cv, cx, gy, s, ang, n=2, sp=62):
    cv.rr(cx - (n * sp / 2 + 10) * s, gy - 52 * s, cx + (n * sp / 2 + 10) * s, gy - 30 * s, 4, (28, 28, 32), OUT, 2)
    for i in range(n): wheel(cv, cx + (i - (n - 1) / 2) * sp * s, gy - 22 * s, 22 * s, ang)
def loco(cv, x, gy, s, ang, lights=True, glow_=1.0):
    L = 540; P = lambda px, py: (x + px * s, gy + py * s)
    for cx in (-430, -120): bogie(cv, P(cx, 0)[0], gy, s, ang, 4, 54)
    body_ = [P(-540, -70), P(-540, -262), P(-470, -276), P(-60, -276), P(-20, -262), P(10, -220), P(16, -120), P(10, -70)]
    cv.poly(body_, GREEN); cv.ln(body_ + [body_[0]], OUT, 3)
    cv.poly([P(-540, -276 + 14), P(-470, -290), P(-60, -290), P(-30, -276)], (70, 76, 82)); cv.ln([P(-540, -110), P(12, -110)], (200, 200, 190), 4 * s)
    cv.poly([P(-20, -262), P(10, -220), P(16, -150), P(-14, -150), P(-30, -230)], (230, 196, 40))
    for wx in (-110, -60): cv.rr(*P(wx, -248), *P(wx + 38, -196), 6, (255, 220, 150) if lights else (60, 80, 100), OUT, 2)
    cv.poly([P(-22, -250), P(2, -214), P(-20, -196), P(-36, -236)], (170, 200, 220)); cv.ln([P(-22, -250), P(2, -214)], OUT, 2)
    for g0 in (-470, -330, -230):
        for j in range(7): xx = g0 + j * 12; cv.ln([P(xx, -236), P(xx, -150)], (24, 70, 46), 3)
    cv.tx(*P(-300, -88), 'D326', int(20 * s), (230, 230, 220)); cv.rr(*P(-520, -60), *P(4, -50), 2, (30, 30, 34))
    for bx in (6, -546): cv.rr(*P(bx, -86), *P(bx + 22, -70), 3, (60, 60, 66), OUT, 2)
    if lights:
        hx, hy = P(14, -96); spr(cv, glow(90 * s, (255, 240, 200), int(240 * glow_), 1.6), hx - 90 * s, hy - 90 * s)
        cv.poly([(hx, hy - 6 * s), (hx + 700 * s, hy - 120 * s), (hx + 700 * s, hy + 110 * s)], (255, 240, 200, int(28 * glow_)))
def coach(cv, x, gy, s, ang, hvp=False, lights=True, cut=False):
    P = lambda px, py: (x + px * s, gy + py * s)
    for cx in (-400, -60): bogie(cv, P(cx, 0)[0], gy, s, ang, 2, 60)
    b = [P(-460, -70), P(-460, -268), P(0, -268), P(0, -70)]; cv.poly(b, MAROON); cv.ln(b + [b[0]], OUT, 3)
    cv.poly([P(-460, -268), P(-440, -286), P(-20, -286), P(0, -268)], (60, 60, 66))
    if not cut:
        for i in range(5):
            wx = -420 + i * 82; cv.rr(*P(wx, -236), *P(wx + 44, -196), 5, (255, 214, 140) if lights else (40, 30, 30), OUT, 2)
            if lights: spr(cv, glow(40 * s, (255, 200, 120), 60, 1.5), P(wx + 22, -216)[0] - 40 * s, P(wx + 22, -216)[1] - 40 * s)
        cv.tx(*P(-230, -140), 'ROYAL MAIL', int(24 * s), GOLDC); cv.ell(*P(-246, -178), *P(-214, -156), None, GOLDC, 2)
    cv.ln([P(-460, -110), P(0, -110)], (70, 16, 20), 3); cv.rr(*P(0, -96), *P(16, -82), 2, (40, 40, 44))
    if hvp and not cut: spr(cv, glow(300 * s, (255, 200, 90), 70, 1.5), P(-230, -170)[0] - 300 * s, P(-230, -170)[1] - 300 * s)

@elem
def e_train(cv, x, y, s, a, spd=0.0, stop=None, go=None, n=4, hvp=False, lights=True, gap=0.0, gapt=None, sep=1, cut=False, glow_=1.0, **k):
    ang = travel(a, spd, stop, go) / (22 * s)
    g = 0 if gapt is None else gap * ease((a - gapt) / 1.4)
    shake = (math.sin(a * 40) * 1.2 if spd and (not stop or a < stop) else 0)
    for i in range(n, 0, -1):
        cx = x - (540 + 16) * s - (i - 1) * (460 + 16) * s - (g if i > sep else 0)
        if cx < -60 or cx - 470 * s > 780: continue
        coach(cv, cx, y + shake * (i % 2), s, ang, hvp and i == 1, lights, cut and i == 1)
    loco(cv, x, y + shake, s, ang, lights, glow_)

# ======================= mapa del Reino Unido =======================
LONLAT = [(-5.0,58.6),(-3.0,58.65),(-3.1,58.4),(-4.0,57.9),(-3.6,57.65),(-2.0,57.7),(-1.8,57.4),(-2.1,57.1),(-2.5,56.7),(-2.8,56.45),(-2.6,56.25),(-3.3,56.05),(-2.5,56.0),(-2.0,55.8),
 (-1.6,55.5),(-1.5,55.0),(-1.2,54.6),(-0.6,54.45),(-0.2,54.1),(0.1,53.6),(0.3,53.4),(0.35,53.1),(0.2,52.95),(0.5,52.95),(1.3,52.95),(1.75,52.6),(1.6,52.1),(1.3,51.9),(0.9,51.6),
 (0.5,51.5),(1.4,51.35),(1.35,51.1),(0.95,50.95),(0.3,50.75),(-0.8,50.75),(-1.3,50.8),(-2.0,50.6),(-3.0,50.7),(-3.5,50.35),(-4.2,50.35),(-5.0,50.05),(-5.7,50.05),(-5.0,50.45),
 (-4.5,50.9),(-4.2,51.2),(-3.3,51.2),(-2.9,51.4),(-3.2,51.5),(-4.0,51.55),(-4.7,51.65),(-5.3,51.75),(-4.8,52.1),(-4.2,52.4),(-4.1,52.8),(-4.7,52.8),(-4.3,53.15),(-4.6,53.3),
 (-3.4,53.35),(-3.0,53.4),(-3.05,53.85),(-3.2,54.1),(-3.6,54.5),(-3.2,54.95),(-3.9,54.85),(-4.9,54.65),(-5.1,55.0),(-4.7,55.4),(-4.9,55.8),(-5.6,55.3),(-5.7,56.0),(-5.6,56.5),
 (-6.0,56.7),(-5.7,57.2),(-5.8,57.8),(-5.1,58.3)]
ROUTE = [(-4.25,55.86),(-3.6,55.5),(-2.93,54.9),(-2.7,53.76),(-2.44,53.09),(-1.26,52.37),(-0.66,51.85),(-0.13,51.51)]
@elem
def e_ukmap(cv, x, y, s, a, route=True, mark=False, **k):
    K = 74 * s; P = lambda lo, la: (x + (lo + 2.0) * .588 * K, y - (la - 54.4) * K)
    land = [P(*p) for p in LONLAT]; spr(cv, glow(420 * s, (60, 120, 200), 60, 1.5), x - 420 * s, y - 420 * s)
    cv.poly([(px + 6, py + 8) for px, py in land], (0, 0, 0, 120)); cv.poly(land, (52, 86, 66)); cv.ln(land + [land[0]], (150, 210, 180), 3)
    rt = [P(*p) for p in ROUTE]; gl, ld = rt[0], rt[-1]
    cv.ln(rt, (255, 255, 255, 50), 3)
    if route:
        fr = ease(a / 2.4); n = 60; pts = [along(rt, i / n * fr) for i in range(int(n * fr) + 1)]
        if len(pts) > 1:
            cv.ln(pts, (255, 214, 120), 5); tx, ty = pts[-1]; spr(cv, glow(30, (255, 220, 140), 230, 1.4), tx - 30, ty - 30); cv.rr(tx - 14, ty - 8, tx + 14, ty + 8, 3, GREEN, (255, 255, 255), 2)
    for (px, py), nm in ((gl, 'GLASGOW'), (ld, 'LONDRES')):
        cv.ell(px - 9, py - 9, px + 9, py + 9, RD, WHT, 2); cv.tx(px - 18, py, nm, 26, WHT, a='rm', sh=(0, 0, 0, 180))
    if mark:
        mx, my = rt[-2]; k_ = ease(a / .5); rr = 24 + 10 * math.sin(a * 6)
        cv.ell(mx - rr, my - rr, mx + rr, my + rr, None, (255, 80, 80, int(255 * k_)), 4); pill(cv, mx - 150, my - 60, 'SEARS CROSSING', RD, 20)

# ======================= vagón HVP en corte =======================
@elem
def e_hvp(cv, x, y, s, a, guards=True, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-330, -230), *P(330, 120), 14, MAROON, OUT, 4); cv.rr(*P(-310, -210), *P(310, 100), 8, (54, 40, 30))
    spr(cv, glow(260 * s, (255, 210, 120), 120, 1.4), x - 260 * s, P(0, -200)[1] - 100 * s)
    for sh_ in (-140, -20): cv.rr(*P(-300, sh_), *P(300, sh_ + 10), 2, (110, 80, 50))
    r = random.Random(5)
    for row, yy in enumerate((-160, -40, 70)):
        for i in range(9): mailsack(cv, P(-270 + i * 66 + r.uniform(-6, 6), yy)[0], P(0, yy)[1], .62 * s, (176 - row * 8, 160 - row * 8, 120))
    for i, px in enumerate((-150, 130)):
        body(cv, *P(px, 104), .62 * s, POSES['stand'](a + i), face=1 if i else -1, a=a, shirt=(214, 216, 222), pants=(40, 44, 60), cap=(30, 34, 50))
    cv.rr(*P(-330, -300), *P(330, -250), 8, (10, 8, 6, 220), GOLDC, 2); cv.tx(*P(0, -275), 'VAGÓN HVP · PAQUETES DE ALTO VALOR', int(20 * s), GOLDC)

# ======================= la señal trucada =======================
@elem
def e_signal(cv, x, y, s, a, glove=None, red=None, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-14, -120), *P(14, 520), 4, (40, 42, 46), OUT, 2); cv.ln([P(-60, 520), P(60, 520)], (40, 42, 46), 10 * s)
    cv.rr(*P(-80, -300), *P(80, 40), 30, (14, 14, 16), (80, 80, 86), 4)
    gon = glove is None or a < glove; ron = red is not None and a >= red
    for yy, col, on in ((-200, (60, 255, 120), gon), (-60, (255, 50, 40), ron)):
        cv.ell(*P(-48, yy - 48), *P(48, yy + 48), (30, 30, 32), (70, 70, 76), 3)
        if on: spr(cv, glow(170 * s, col, 220, 1.6), P(0, yy)[0] - 170 * s, P(0, yy)[1] - 170 * s); cv.ell(*P(-40, yy - 40), *P(40, yy + 40), mixc(col, (255, 255, 255), .45))
        else: cv.ell(*P(-40, yy - 40), *P(40, yy + 40), shade(col, .25))
        cv.rr(*P(-56, yy - 62), *P(56, yy - 44), 6, (14, 14, 16))
    if glove is not None and a > glove - .6:
        k_ = ease((a - glove + .6) / .6); gx, gy = P(-260 + 260 * k_, -200)
        cv.ln([(gx - 260 * s, gy + 60 * s), (gx - 40 * s, gy + 10 * s)], (40, 40, 52), 46 * s)
        cv.ell(gx - 60 * s, gy - 52 * s, gx + 56 * s, gy + 52 * s, (120, 76, 40), OUT, 3)
        for f in range(4): cv.rr(gx + (20 - f * 4) * s, gy + (-46 + f * 24) * s, gx + (70 - f * 6) * s, gy + (-28 + f * 24) * s, 8, (130, 84, 46), OUT, 2)
        if k_ >= 1: pill(cv, P(-170, -330)[0], P(0, -330)[1], 'UN GUANTE', AM, 22)
    if red is not None:
        k_ = ease((a - red + .8) / .6); bx, by = P(-200, 260)
        if k_ > 0:
            cv.rr(bx - 70 * s, by - 50 * s, bx + 70 * s, by + 50 * s, 8, (200, 160, 40), OUT, 3); cv.tx(bx, by, '6 V', int(30 * s), (40, 30, 10))
            w = [(bx + 60 * s, by - 40 * s), (bx + 120 * s, by - 160 * s), P(-60, -60)]; m = ease((a - red + .5) / .5)
            pts = [along(w, i / 20 * m) for i in range(int(20 * m) + 1)]
            if len(pts) > 1: cv.ln(pts, (255, 80, 60), 5)
            if ron: pill(cv, P(-190, 140)[0], P(0, 140)[1], 'BATERÍAS', AM, 22)

# ======================= banda de 15 =======================
GANG = dict(shirt=(46, 52, 62), pants=(34, 36, 44), helmet=(56, 60, 68), lamp=False)
@elem
def e_gang(cv, x, y, s, a, hi=None, **k):
    for i in range(15):
        row, c = i // 5, i % 5; px = x + (c - 2) * 128 * s + (row % 2) * 40 * s; py = y + (row - 1) * 230 * s
        sc = ease((a - i * .06) / .3)
        if sc <= .15: continue
        dim = hi is not None and a > hi and i != 7
        body(cv, px, py, .52 * s * sc, POSES['stand'](a + i), face=1 if i % 2 else -1, a=a + i, **GANG, mood='tense')
        if dim: cv.rr(px - 60 * s, py - 260 * s, px + 60 * s, py + 10 * s, 10, (0, 0, 0, 140))
        if hi is not None and a > hi and i == 7:
            k_ = ease((a - hi) / .4); spr(cv, glow(140 * s, AM, int(120 * k_), 1.5), px - 140 * s, py - 260 * s)
            pill(cv, px, py + 40 * s, 'BRUCE REYNOLDS', AM, 22)

# ======================= cabina =======================
@elem
def e_cab(cv, x, y, s, a, hit=None, brake=0.0, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-340, -420), *P(340, 300), 20, (30, 40, 36), OUT, 4); cv.rr(*P(60, -360), *P(320, -110), 10, (8, 12, 26), (120, 130, 140), 6)
    spr(cv, glow(120 * s, (255, 50, 40), 230, 1.6), P(220, -260)[0] - 120 * s, P(220, -260)[1] - 120 * s); cv.ell(*P(204, -276), *P(236, -244), (255, 120, 100))
    cv.ln([P(60, -235), P(320, -235)], (120, 130, 140), 4)
    cv.rr(*P(-60, -40), *P(320, 90), 10, (50, 56, 52), OUT, 3)
    for i, (gx, lab) in enumerate(((20, 'FRENO'), (130, ''), (230, ''))):
        cv.ell(*P(gx - 34, -20), *P(gx + 34, 48), (230, 226, 210), OUT, 3); an = -2.4 + (.6 + i * .5) + math.sin(a * 3 + i) * .05
        cv.ln([P(gx, 14), P(gx + math.cos(an) * 26, 14 + math.sin(an) * 26)], RD, 3)
    hk = ease(brake); lx, ly = P(110, 90); cv.ln([(lx, ly), (lx + math.cos(-1.2 - hk * .9) * 110 * s, ly + math.sin(-1.2 - hk * .9) * 110 * s)], (160, 160, 170), 10 * s)
    hitk = hit is not None and a >= hit
    pose = 'shock' if hitk else 'hands'
    body(cv, *P(60, 290), 1.05 * s, POSES[pose](a - (hit or 0) if hitk else a), face=1, a=a, shirt=(40, 56, 84), pants=(36, 44, 66), cap=(34, 38, 52), mood='shock' if hitk else 'n')
    if hit is not None and a > hit - 1.0:
        k_ = ease((a - hit + 1.0) / .8); rx = P(-420 + 220 * k_, 0)[0]
        d = body(cv, rx, P(0, 290)[1], 1.05 * s, POSES['drillup'](a) if not hitk else POSES['stand'](a), face=1, a=a, **GANG, mood='angry')
        hx, hy = d['hand']; cv.ln([(hx - 10 * s, hy + 30 * s), (hx + 40 * s, hy - 90 * s)], (90, 94, 104), 10 * s)
    if hitk and a < hit + .25: cv.rr(0, 0, 720, 1280, 0, (255, 255, 255, int(200 * (1 - (a - hit) / .25))))

# ======================= separar vagones + puente + cadena humana =======================
@elem
def e_bridge(cv, x, y, s, a, chain=True, truck=True, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.poly([P(-400, -40), P(400, -40), P(400, 600), P(-400, 600)], (10, 14, 12))
    cv.rr(*P(-80, -40), *P(80, 260), 0, (14, 16, 20)); cv.poly([P(-80, 260), P(80, 260), P(140, 600), P(-140, 600)], (34, 34, 38))
    for i in range(6): cv.rr(*P(-120, -40 + i * 22), *P(120, -30 + i * 22), 0, (70, 62, 56)) if i == 0 else None
    cv.rr(*P(-400, -70), *P(400, -40), 0, (60, 56, 52), OUT, 2); cv.rr(*P(-110, -40), *P(-80, 260), 0, (80, 74, 66), OUT, 2); cv.rr(*P(80, -40), *P(110, 260), 0, (80, 74, 66), OUT, 2)
    for i in range(8):
        for j in range(2): cv.rr(*P(-110 + j * 190, -40 + i * 38), *P(-80 + j * 190, -38 + i * 38 + 34), 0, None, (50, 44, 40), 1)
    if truck:
        tx, ty = P(-60, 330)
        cv.rr(tx - 20 * s, ty - 160 * s, tx + 260 * s, ty, 8, (60, 72, 50), OUT, 3); cv.rr(tx - 140 * s, ty - 130 * s, tx - 20 * s, ty, 10, (70, 84, 58), OUT, 3)
        cv.rr(tx - 124 * s, ty - 116 * s, tx - 60 * s, ty - 70 * s, 4, (40, 60, 80), OUT, 2)
        for wx in (-90, 60, 200): wheel(cv, tx + wx * s, ty + 4 * s, 34 * s, 0)
        n = min(14, int(a * 4))
        for i in range(n): mailsack(cv, tx + (20 + (i % 7) * 34) * s, ty - (40 + (i // 7) * 50) * s, .5 * s, tag=False)
    if chain:
        pts = [P(-300, -90), P(-250, 20), P(-200, 120), P(-150, 210), P(-100, 290)]
        for i, (px, py) in enumerate(pts): body(cv, px, py + 60 * s, .55 * s, POSES['pass_'](a + i * .5), face=1, a=a + i, **GANG)
        for j in range(3):
            ph = (a * .7 + j / 3) % 1.0; sx, sy = along([(p[0] + 20 * s, p[1] - 70 * s) for p in pts] + [(P(-30, 230)[0], P(0, 230)[1])], ph)
            mailsack(cv, sx, sy, .5 * s)

# ======================= granja + Monopoly =======================
@elem
def e_farm(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-400, 120), *P(400, 400), 0, (12, 18, 12))
    for tx in (-320, 300, 360):
        cv.ln([P(tx, 120), P(tx, 40)], (10, 10, 10), 10 * s); cv.ell(*P(tx - 70, -120), *P(tx + 70, 60), (12, 20, 16))
    cv.rr(*P(-240, -100), *P(220, 130), 0, (70, 64, 58), OUT, 3); cv.poly([P(-270, -100), P(-10, -260), P(250, -100)], (40, 36, 40)); cv.ln([P(-270, -100), P(-10, -260), P(250, -100)], OUT, 3)
    cv.rr(*P(120, -220), *P(160, -140), 0, (60, 50, 46), OUT, 2)
    for wx, wy in ((-180, -40), (-60, -40), (80, -40), (-180, 50)):
        cv.rr(*P(wx, wy), *P(wx + 70, wy + 60), 3, (255, 200, 110), OUT, 2); spr(cv, glow(70 * s, (255, 190, 100), 90, 1.4), P(wx + 35, wy + 30)[0] - 70 * s, P(wx + 35, wy + 30)[1] - 70 * s)
        cv.ln([P(wx + 35, wy), P(wx + 35, wy + 60)], OUT, 2); cv.ln([P(wx, wy + 30), P(wx + 70, wy + 30)], OUT, 2)
    cv.rr(*P(60, 30), *P(120, 130), 3, (50, 34, 24), OUT, 2)
    cv.rr(*P(-250, -330), *P(250, -280), 8, (8, 6, 4, 220), GOLDC, 2); cv.tx(*P(0, -305), 'LEATHERSLADE FARM', int(24 * s), GOLDC)

@elem
def e_monopoly(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s); R = 260
    cv.rr(*P(-R - 40, -R - 40), *P(R + 40, R + 40), 20, (70, 44, 26), OUT, 4)
    cv.rr(*P(-R, -R), *P(R, R), 4, (206, 228, 206), OUT, 3); cv.rr(*P(-R + 70, -R + 70), *P(R - 70, R - 70), 2, (190, 220, 196), OUT, 2)
    cols = [(150, 80, 50), (120, 190, 230), (200, 60, 140), (240, 140, 40), (220, 40, 40), (240, 220, 40), (40, 160, 70), (40, 60, 160)]
    for side in range(4):
        for i in range(9):
            t = -R + 70 + i * (2 * R - 140) / 9; w = (2 * R - 140) / 9; c = cols[(side * 2 + i // 5) % 8]
            if side == 0: q = (t, R - 70, t + w, R - 52)
            elif side == 1: q = (-R + 52, t, -R + 70, t + w)
            elif side == 2: q = (t, -R + 52, t + w, -R + 70)
            else: q = (R - 70, t, R - 52, t + w)
            cv.rr(*P(q[0], q[1]), *P(q[2], q[3]), 0, c, OUT, 1)
    cv.tx(*P(0, 0), 'MONOPOLY', int(44 * s), (200, 40, 40), sh=(0, 0, 0, 80))
    r = random.Random(4)
    for i in range(16):
        ang = r.uniform(-.6, .6); px, py = r.uniform(-R - 30, R + 30), r.uniform(-R - 30, R + 30)
        if abs(px) < R - 80 and abs(py) < R - 80: continue
        note(cv, *P(px, py), 90 * s, ang + math.sin(a + i) * .03, NOTE5 if i % 3 == 0 else NOTE1)
    for i in range(2):
        dx, dy = P(-60 + i * 70, 90); an = a * 3 * (a < 1.2) + i
        cv.rr(dx - 22 * s, dy - 22 * s, dx + 22 * s, dy + 22 * s, 6, (250, 250, 250), OUT, 2); cv.ell(dx - 5 * s, dy - 5 * s, dx + 5 * s, dy + 5 * s, (20, 20, 20))
    hx = P(200 - 140 * ease((a % 3) / 1.2), 160)[0]; hy = P(0, 220)[1]
    cv.ln([(hx + 200 * s, hy + 200 * s), (hx, hy)], (46, 52, 62), 60 * s); cv.ell(hx - 30 * s, hy - 30 * s, hx + 30 * s, hy + 30 * s, rig.SKIN[0], OUT, 2)
    pill(cv, *P(0, R + 90), 'BILLETES REALES DEL ROBO', GR, 22)

# ======================= huellas + policía =======================
@elem
def e_ketchup(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    b = [P(-70, 220), P(-70, -60), P(-40, -140), P(-26, -220), P(26, -220), P(40, -140), P(70, -60), P(70, 220)]
    cv.poly(b, (190, 30, 30)); cv.ln(b + [b[0]], OUT, 3); cv.rr(*P(-30, -260), *P(30, -214), 6, (240, 240, 240), OUT, 2)
    cv.rr(*P(-70, 0), *P(70, 120), 4, (236, 230, 210), OUT, 2); cv.tx(*P(0, 40), 'KETCHUP', int(26 * s), (190, 30, 30)); cv.ln([P(-50, -100), P(-40, 180)], (255, 255, 255, 70), 8 * s)
    k_ = ease((a - .5) / .8); fx, fy = P(20, 140)
    if k_ > 0:
        for i in range(8):
            rx, ry = (6 + i * 5) * s, (8 + i * 6) * s; cv.ell(fx - rx, fy - ry, fx + rx, fy + ry, None, (120, 255, 200, int(220 * k_)), 2)
        spr(cv, glow(90 * s, (120, 255, 200), int(150 * k_), 1.5), fx - 90 * s, fy - 90 * s)
        mx, my = fx + 40 * s, fy - 20 * s; cv.ell(mx - 110 * s, my - 110 * s, mx + 110 * s, my + 110 * s, None, (200, 200, 210), 10 * s)
        cv.ln([(mx + 80 * s, my + 80 * s), (mx + 200 * s, my + 200 * s)], (90, 60, 40), 22 * s)
@elem
def e_policecar(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s); ph = int(a * 4) % 2
    cv.ell(*P(-190, -8), *P(190, 14), (0, 0, 0, 120))
    b = [P(-180, -20), P(-180, -84), P(-110, -94), P(-60, -150), P(80, -150), P(130, -94), P(180, -84), P(180, -20)]; cv.poly(b, (20, 20, 24)); cv.ln(b + [b[0]], (90, 90, 100), 3)
    cv.poly([P(-50, -142), P(70, -142), P(110, -96), P(-96, -96)], (80, 110, 140)); cv.ln([P(10, -142), P(10, -96)], (20, 20, 24), 4)
    cv.rr(*P(-20, -170), *P(40, -150), 4, (60, 120, 255) if ph else (30, 50, 100), (200, 200, 210), 2)
    if ph: spr(cv, glow(130 * s, (60, 120, 255), 220, 1.6), P(10, -160)[0] - 130 * s, P(10, -160)[1] - 130 * s)
    cv.rr(*P(-60, -76), *P(60, -54), 3, (230, 230, 230)); cv.tx(*P(0, -65), 'POLICE', int(18 * s), (20, 20, 24))
    for wx in (-110, 110): wheel(cv, *P(wx, -20), 30 * s, a * 6)
    spr(cv, glow(60 * s, (255, 240, 200), 200, 1.5), P(176, -60)[0] - 60 * s, P(176, -60)[1] - 60 * s)
@elem
def e_paper(cv, x, y, s, a, head='', sub='', **k):
    ang = (1 - ease(a / .6)) * 6; sc = .4 + .6 * ease(a / .6)
    w, h = 300 * sc * s, 400 * sc * s; cv.rr(x - w, y - h, x + w, y + h, 4, (236, 230, 214), OUT, 3)
    cv.tx(x, y - h + 40 * sc * s, 'DAILY NEWS · 1963', int(22 * sc * s), (40, 40, 40)); cv.ln([(x - w + 20, y - h + 66 * sc * s), (x + w - 20, y - h + 66 * sc * s)], (40, 40, 40), 3)
    cv.tx(x, y - h + 130 * sc * s, head, int(52 * sc * s), (20, 20, 20)); cv.tx(x, y - h + 200 * sc * s, sub, int(28 * sc * s), (60, 60, 60))
    cv.rr(x - w + 30, y - h + 240 * sc * s, x + w - 30, y + h - 30, 2, (180, 176, 164))
    for i in range(6): cv.ln([(x - w + 40, y - h + 270 * sc * s + i * 40 * sc * s), (x + w - 40, y - h + 270 * sc * s + i * 40 * sc * s)], (120, 116, 106), 3)

# ======================= cárcel, fuga y mundo =======================
@elem
def e_bars(cv, x, y, s, a, years=30, **k):
    v = int(years * ease(a / 1.6))
    cv.rr(x - 300, y - 360, x + 300, y + 360, 10, (20, 22, 26), (80, 84, 90), 4)
    for i, sk in enumerate((0, 2, 3)):
        body(cv, x - 170 + i * 170, y + 300, .78, POSES['stand'](a + i), face=1 if i % 2 else -1, a=a, shirt=(130, 130, 126), pants=(110, 110, 106), skin=sk, mood='tense')
    for i in range(9): bx = x - 280 + i * 70; cv.rr(bx - 8, y - 360, bx + 8, y + 360, 4, (120, 126, 136), OUT, 2)
    cv.rr(x - 300, y - 90, x + 300, y - 70, 4, (120, 126, 136), OUT, 2)
    cv.rr(x - 220, y - 470, x + 220, y - 390, 10, (10, 10, 12, 230), RD, 3); cv.tx(x, y - 430, f'HASTA {v} AÑOS', 40, RD)
@elem
def e_wall(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-360, -260), *P(200, 420), 0, (70, 66, 62), OUT, 3)
    for i in range(18):
        for j in range(6): cv.rr(*P(-360 + j * 94 + (i % 2) * 47, -260 + i * 38), *P(-360 + j * 94 + (i % 2) * 47 + 90, -260 + i * 38 + 34), 2, None, (50, 46, 42), 2)
    cv.ln([P(150, -260), P(150, 420)], (150, 120, 80), 5); cv.ln([P(190, -260), P(190, 420)], (150, 120, 80), 5)
    for i in range(16): cv.ln([P(150, -240 + i * 42), P(190, -240 + i * 42)], (150, 120, 80), 4)
    k_ = ease(a / 2.2); py = 380 - 640 * k_; px = 170 + (120 * ease((a - 2.2) / .6) if a > 2.2 else 0)
    body(cv, *P(px, py), .7 * s, POSES['drillup'](a * 1.5), face=-1, a=a, shirt=(130, 130, 126), pants=(110, 110, 106), mood='tense')
    spr(cv, glow(200 * s, (255, 250, 220), 50, 1.5), P(-300, -360)[0] - 200 * s, P(0, -360)[1] - 200 * s)
CONT = [[(-165,65),(-140,70),(-95,72),(-75,62),(-55,50),(-70,43),(-80,30),(-82,25),(-97,18),(-90,15),(-80,8),(-105,20),(-117,32),(-125,48),(-140,60)],
        [(-80,10),(-60,10),(-35,-5),(-40,-22),(-58,-38),(-68,-55),(-75,-45),(-72,-20),(-81,-5)],
        [(-10,36),(-9,44),(-2,48),(5,52),(10,58),(20,70),(60,70),(100,77),(140,72),(180,68),(170,60),(140,50),(130,35),(120,22),(105,10),(100,2),(95,15),(80,8),(72,20),(57,25),(50,30),(35,35),(28,40),(15,38),(5,43)],
        [(-17,15),(-10,30),(10,37),(32,32),(43,12),(51,12),(40,-15),(32,-28),(20,-35),(12,-18),(9,0),(-8,5)],
        [(114,-22),(130,-12),(142,-11),(153,-27),(146,-39),(135,-35),(115,-34)], [(-5.5,50),(1.5,51.2),(-1.8,55.5),(-5,58.5),(-6,56)], [(130,31),(141,36),(142,44),(136,35)]]
@elem
def e_world(cv, x, y, s, a, **k):
    K = 1.85 * s; P = lambda lo, la: (x + (lo - 8) * K, y - (la - 8) * K)
    cv.rr(x - 345, y - 230, x + 345, y + 230, 20, (6, 16, 30), (80, 130, 180), 2)
    for lo in range(-150, 181, 30): cv.ln([P(lo, 75), P(lo, -60)], (60, 110, 160, 40), 1)
    for la in range(-60, 76, 30): cv.ln([P(-170, la), P(185, la)], (60, 110, 160, 40), 1)
    for c in CONT: pts = [P(*p) for p in c]; cv.poly(pts, (44, 86, 64)); cv.ln(pts + [pts[0]], (110, 180, 140), 2)
    uk, au, br = P(-1, 52), P(151, -34), P(-43, -23)
    rt = [uk, P(80, 30), au]; rt2 = [au, P(60, -60), P(-20, -50), br]
    rt2 = [au, P(180, -45), P(-120, -45), br] if False else [au, P(100, -55), P(10, -50), br]
    k1 = ease(a / 1.4); k2 = ease((a - 1.6) / 1.4)
    for path, k_ in ((rt, k1), (rt2, k2)):
        pts = [along(path, i / 40 * k_) for i in range(int(40 * k_) + 1)]
        for i in range(0, len(pts) - 1, 2): cv.ln([pts[i], pts[i + 1]], AM, 4)
        if len(pts) > 1: spr(cv, glow(26, AM, 230, 1.4), pts[-1][0] - 26, pts[-1][1] - 26)
    for (px, py), nm, t0 in ((uk, 'REINO UNIDO', 0), (au, 'AUSTRALIA', 1.4), (br, 'BRASIL', 3.0)):
        if a >= t0: cv.ell(px - 9, py - 9, px + 9, py + 9, RD, WHT, 2); cv.tx(px, py - 28, nm, 22, WHT, sh=(0, 0, 0, 200))

@elem
def e_loot(cv, x, y, s, a, fade=None, **k):
    r = random.Random(3); f = 0 if fade is None else ease((a - fade) / 1.6)
    spr(cv, glow(340 * s, (255, 210, 120), int(110 * (1 - f)), 1.4), x - 340 * s, y - 340 * s)
    for i in range(46):
        row = i // 9; px = x + (i % 9 - 4) * 60 * s + r.uniform(-10, 10) + (row % 2) * 30 * s; py = y + 160 * s - row * 34 * s * (1 - f * .3)
        if f > 0: px += (px - x) * f * 1.2; py -= f * 400 * r.uniform(.4, 1)
        if f < 1: cv.rr(px - 28 * s, py - 14 * s, px + 28 * s, py + 14 * s, 3, (NOTE1 if i % 3 else NOTE5) + (int(255 * (1 - f)),), (30, 40, 30, int(255 * (1 - f))), 1.5)
    for i in range(6):
        px = x + (i - 2.5) * 100 * s; py = y + 240 * s
        if f < 1: mailsack(cv, px, py - f * 200, .8 * s)
    if f > .5: cv.tx(x, y, '?', int(240 * s * min(1, (f - .5) * 2)), (255, 255, 255, 230), sh=(0, 0, 0, 200))

@elem
def e_date(cv, x, y, s, a, text='', **k):
    n = int(len(text) * ease(a / 1.2)); cv.tx(x, y, text[:n] + ('_' if int(a * 3) % 2 else ' '), 40, (255, 236, 200), sh=(0, 0, 0, 200))

def G(pose, x, y, s=1.0, face=1, **k): kw = dict(GANG); kw.update(k); return I('guy', x, y, s, pose=pose, face=face, look=None, **kw)
NIGHT = lambda **kw: ('night', kw)
SEG = [
# 0 gancho
[Sh(NIGHT(spd=520), [I('train', 640, 1000, .72, spd=520, n=3, pop=0), I('date', 360, 470, text='08·08·1963 · 03:00', t=0.1)], (), PANR),
 Sh(NIGHT(spd=420, stop=3.0), [I('train', 560, 1000, .85, spd=420, stop=3.0, n=2, pop=0)], (), PUSH, tr='whip', at='frena'),
 Sh('night', [I('counter', 360, 520, .8, to=2600000, dur=2.0, fmt='{:,}', pre='£', sub='DESAPARECEN EN MEDIA HORA', size=76, t=0.05), I('loot', 360, 960, .9)], ('notes',), PUSH, tr='slam', kick=7, at='desaparecen')],
# 1 la ruta y el vagón
[Sh('paper', [I('ukmap', 360, 880, 1.0, pop=0), I('label', 360, 330, text='GLASGOW → LONDRES', col=AM, t=0.05)], (), PUSH),
 Sh(NIGHT(spd=300), [I('train', 640, 1060, .55, spd=300, n=3, hvp=True, pop=0), I('hvp', 360, 640, .85, t='vagón'), I('stamp', 360, 1200, text='SIN GUARDIAS ARMADOS', size=36, col=RD, t='guardia')], (), FLAT, tr='zoom', at='locomotora')],
# 2 la banda y la señal
[Sh('night', [I('gang', 360, 900, 1.0, hi=1.6), I('label', 360, 330, text='15 LADRONES', col=AM, t=0.05)], (), PUSH, punch=.08),
 Sh(('night', {'rail': False}), [I('signal', 380, 700, .95, glove=2.0, red=3.3, pop=0)], (), PUSH, tr='zoom', at='taparon')],
# 3 maquinista
[Sh(NIGHT(spd=300, stop=2.0), [I('train', 520, 1000, .6, spd=300, stop=2.0, n=3, pop=0), I('chip', 360, 470, text='EL MAQUINISTA FRENA', col=AM, t=0.1)], (), PUSH),
 Sh('roomw', [I('cab', 360, 860, .95, hit=1.1, brake=1.0, pop=0), I('chip', 360, 1210, text='NUNCA SE RECUPERÓ DEL TODO', col=RD, t='nunca')], (), FLAT, tr='zoom', at='golpearon')],
# 4 separar vagones + puente + cadena humana
[Sh(('night', {'spd': 0}), [I('train', 700, 1000, .36, n=4, gap=130, gapt=.3, sep=2, pop=0), I('label', 360, 330, text='SEPARAN LOS VAGONES', col=CY, t=0.05)], (), PANL),
 Sh(('night', {'rail': False}), [I('bridge', 360, 760, 1.0, pop=0), I('train', 560, 690, .42, n=2, lights=True, pop=0), I('counter', 360, 470, .75, to=120, dur=3.0, sub='SACAS DE DINERO', size=80, t='cadena')], (), PUSH, tr='zoom', at='puente')],
# 5 granja + monopoly
[Sh(('night', {'rail': False}), [I('farm', 360, 880, 1.0, pop=0)], (), PUSH),
 Sh('roomw', [I('monopoly', 360, 860, 1.0, pop=0), I('label', 360, 330, text='JUGARON AL MONOPOLY', col=AM, t=0.05)], ('notes',), PUSH, tr='zoom', at='jugaron')],
# 6 huellas + policía
[Sh('roomw', [I('ketchup', 330, 880, 1.0), I('label', 360, 330, text='HUELLAS POR TODAS PARTES', col=GR, t=0.05)], (), PUSH, punch=.1),
 Sh(('night', {'rail': False}), [I('farm', 360, 800, .8, pop=0), I('policecar', 220, 1160, .9, mv=[(0, -200, 1160), (1.6, 220, 1160)]), I('policecar', 520, 1200, .9, mv=[(0, 900, 1200), (1.8, 540, 1200)])], ('siren',), PULL, tr='whip', at='policía')],
# 7 condenas + Biggs
[Sh('cellb', [I('bars', 360, 900, 1.0, years=30, pop=0)], (), PUSH),
 Sh(('night', {'rail': False}), [I('wall', 360, 860, 1.0, pop=0), I('chip', 360, 470, text='RONNIE BIGGS ESCAPA · 1965', col=AM, t=0.1)], (), PUSH, tr='whip', at='ronnie'),
 Sh('paper', [I('world', 360, 860, 1.0, pop=0), I('counter', 360, 470, .75, to=36, dur=2.4, sub='AÑOS PRÓFUGO', size=80, t=0.05)], (), FLAT, tr='zoom', at='vivió')],
# 8 cierre
[Sh('night', [I('loot', 360, 920, 1.0, fade=2.4, pop=0), I('counter', 360, 470, .8, to=50, dur=1.6, pre='+£', post=' MILLONES', sub='EL BOTÍN HOY', size=70, t=0.05),
              I('stamp', 360, 1200, text='NUNCA APARECIÓ', size=46, col=RD, t='mayor')], (), PULL, kick=3)],
]

if __name__ == '__main__': run(SEG, KEYS)
