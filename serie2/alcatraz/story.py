import sys; sys.path.insert(0, '/home/user/jose/serie2')
from kit import *
import kit
_sp = importlib.util.spec_from_file_location('chapostory', '/home/user/jose/serie2/chapo/story.py'); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)   # registra torre, celda, barrotes, calendario, etc.
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
I, Sh = _m.I, _m.Sh
import detail   # personajes, celdas, bloque de celdas, isla detallada (sobrescribe 'cell')
GR = (110, 230, 150); RD = (236, 60, 54); AM = (255, 184, 48); TEAL = (90, 200, 210)
KEYS = {'alcatraz', 'inexpugnable', 'fuga', 'presos', 'isla', 'bahía', 'frank', 'morris', 'anglin', 'allen', 'west', 'cucharas', 'aspiradora', 'acordeón', 'cabezas', 'balsa', 'impermeables', 'cincuenta', 'alarma', 'fbi', 'ahogaron', 'cuerpos', 'misterio', 'mil', 'sesenta', 'dos', 'tres', 'junio', 'once', 'cerró'}
PUSH = (1.1, 1.28, .5, .5, .5, .5); PULL = (1.3, 1.12, .5, .5, .5, .5); PANR = (1.22, 1.22, .3, .7, .5, .5); PANL = (1.22, 1.22, .7, .3, .5, .5); UP = (1.2, 1.2, .5, .5, .75, .3); DOWN = (1.2, 1.2, .5, .5, .3, .75)

def bg_bay(cv, lt, pan=0, **k):
    kit.BG['ocean'](cv, lt, pan, 800, (6, 10, 22), (10, 38, 56), (60, 130, 150), True)
    r = random.Random(3)
    for i in range(46):
        x = 20 + i * 15 + r.uniform(-4, 4); cv.rr(x, 760 - r.uniform(0, 30), x + r.uniform(5, 11), 800, 0, (14, 20, 30), None)
        if i % 3 == 0: cv.ell(x + 2, 770, x + 5, 773, (255, 214, 120, int(120 + 90 * math.sin(lt * 2 + i))))
kit.BG['bay'] = bg_bay

# ---------------- elementos ----------------
@elem
def e_island(cv, x, y, s, a, beam=True, **k):
    ang = 3.9 + math.sin(a * 0.7) * 1.1
    if beam: cv.poly([(x - 60 * s, y - 250 * s), (x - 60 * s + math.cos(ang - 0.06) * 1500, y - 250 * s - math.sin(ang - 0.06) * 600 + 200), (x - 60 * s + math.cos(ang + 0.06) * 1500, y - 250 * s - math.sin(ang + 0.06) * 600 + 200)], (255, 244, 200, 30))
    cv.poly(smooth_pts([(x - 330 * s, y + 60 * s), (x - 280 * s, y - 20 * s), (x - 180 * s, y - 70 * s), (x + 150 * s, y - 70 * s), (x + 280 * s, y - 20 * s), (x + 340 * s, y + 60 * s), (x + 200 * s, y + 110 * s), (x - 200 * s, y + 110 * s)]), (46, 50, 62)); cv.ln(smooth_pts([(x - 330 * s, y + 60 * s), (x - 280 * s, y - 20 * s), (x - 180 * s, y - 70 * s), (x + 150 * s, y - 70 * s), (x + 280 * s, y - 20 * s), (x + 340 * s, y + 60 * s), (x + 200 * s, y + 110 * s), (x - 200 * s, y + 110 * s)]) + [(x - 330 * s, y + 60 * s)], OUT, 4)
    cv.rr(x - 200 * s, y - 190 * s, x + 130 * s, y - 70 * s, 4, (84, 88, 104), OUT, 4); cv.rr(x - 200 * s, y - 190 * s, x + 130 * s, y - 176 * s, 3, (255, 255, 255, 40), None)
    for i in range(10): cv.rr(x - 184 * s + i * 32 * s, y - 160 * s, x - 168 * s + i * 32 * s, y - 130 * s, 2, (255, 214, 120, int(120 + 90 * math.sin(a * 2 + i))) if i % 3 else (20, 22, 30), None)
    cv.rr(x - 90 * s, y - 250 * s, x - 30 * s, y - 190 * s, 3, (104, 108, 124), OUT, 3); cv.rr(x - 62 * s, y - 280 * s, x - 58 * s, y - 250 * s, 1, (200, 204, 214), None)
    cv.rr(x + 150 * s, y - 280 * s, x + 190 * s, y - 70 * s, 3, (190, 194, 206), OUT, 3.5); cv.rr(x + 140 * s, y - 310 * s, x + 200 * s, y - 280 * s, 4, (255, 214, 120), OUT, 3); spr(cv, glow(120 * s, (255, 230, 160), 150, 1.8), x + 170 * s - 120 * s, y - 296 * s - 120 * s)
def smooth_pts(p): return smooth(p, 6) if 'smooth' in globals() else p
def smooth(pts, n=8):
    P = pts + pts[:3]; out = []
    for i in range(len(pts)):
        p0, p1, p2, p3 = P[i - 1] if i else pts[-1], P[i], P[i + 1], P[i + 2]
        for j in range(n):
            t = j / n; t2, t3 = t * t, t * t * t
            out.append((0.5 * (2 * p1[0] + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3), 0.5 * (2 * p1[1] + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)))
    return out
@elem
def e_baymap(cv, x, y, s, a, route=False, **k):
    P = lambda pt: (x + (pt[0] - 360) * s, y + (pt[1] - 640) * s)
    cv.rr(40, 340, 680, 1000, 20, (8, 40, 64), TEAL + (120,), 3)
    land = [[(40, 340), (250, 340), (210, 450), (150, 500), (170, 640), (110, 760), (150, 900), (60, 1000), (40, 1000)], [(250, 340), (680, 340), (680, 470), (560, 440), (470, 400), (380, 420), (290, 400)], [(680, 470), (680, 1000), (560, 1000), (580, 800), (540, 640), (610, 560)]]
    for poly in land: cv.poly([P(p) for p in poly], (40, 70, 66)); cv.ln([P(p) for p in poly + [poly[0]]], (160, 220, 190, 160), 3)
    cv.tx(*P((110, 700)), 'SAN FRANCISCO', int(20 * s), (255, 255, 255, 220)); cv.tx(*P((420, 372)), 'MARIN', int(20 * s), (255, 255, 255, 180)); cv.tx(*P((610, 800)), 'OAKLAND', int(18 * s), (255, 255, 255, 180))
    cv.ell(*P((300, 640)), *P((344, 670)), (200, 206, 220), (255, 255, 255), 2); cv.tx(*P((322, 700)), 'ALCATRAZ', int(22 * s), AM)
    cv.ell(*P((420, 470)), *P((470, 500)), (60, 90, 76), (160, 220, 190), 2); cv.tx(*P((445, 520)), 'ISLA ÁNGEL', int(16 * s), (255, 255, 255, 190))
    spr(cv, glow(60 * s, AM, 120, 1.6), P((322, 655))[0] - 60 * s, P((322, 655))[1] - 60 * s)
    if route:
        f = eo(clamp(a / 3.0)); X0, Y0 = P((322, 655)); X1, Y1 = P((445, 485)); cv.ln([(X0, Y0), (lerp(X0, X1, f), lerp(Y0, Y1, f))], (120, 255, 190), 6)
@elem
def e_currents(cv, x, y, s, a, **k):
    for i in range(7):
        yy = y - 240 + i * 80; xx = ((a * 120 + i * 90) % 800) - 40; pts = [(xx + j * 14, yy + math.sin(j * 0.6 + a * 3 + i) * 12) for j in range(14)]
        cv.ln(pts, TEAL + (180,), 5); cv.poly([(pts[-1][0] + 24, pts[-1][1]), (pts[-1][0], pts[-1][1] - 12), (pts[-1][0], pts[-1][1] + 12)], TEAL + (180,))
@elem
def e_boat(cv, x, y, s, a, beam=True, **k):
    if beam: cv.poly([(x + 100 * s, y - 40 * s), (x + 700 * s, y - 120 * s), (x + 700 * s, y + 60 * s)], (255, 244, 200, 34))
    cv.poly([(x - 130 * s, y - 20 * s), (x + 130 * s, y - 20 * s), (x + 90 * s, y + 30 * s), (x - 110 * s, y + 30 * s)], (60, 70, 90)); cv.ln([(x - 130 * s, y - 20 * s), (x + 130 * s, y - 20 * s), (x + 90 * s, y + 30 * s), (x - 110 * s, y + 30 * s), (x - 130 * s, y - 20 * s)], OUT, 3.5)
    cv.rr(x - 40 * s, y - 70 * s, x + 50 * s, y - 20 * s, 6, (130, 140, 160), OUT, 3.5); cv.rr(x - 28 * s, y - 60 * s, x + 38 * s, y - 38 * s, 3, (255, 214, 120, 200), None); spr(cv, glow(50 * s, (255, 244, 200), 190, 1.6), x + 100 * s - 50 * s, y - 40 * s - 50 * s)
@elem
def e_raft(cv, x, y, s, a, inflate=1.0, men=3, paddle=True, **k):
    h = 40 * s * max(inflate, 0.1); L = 260 * s; bob = math.sin(a * 2.2) * 5
    cv.ell(x - L / 2 - 20, y + 20 * s, x + L / 2 + 20, y + 44 * s, (0, 0, 0, 90))
    pts = smooth([(x - L / 2, y + bob), (x - L / 2 + 20 * s, y - h + bob), (x + L / 2 - 20 * s, y - h + bob), (x + L / 2, y + bob), (x + L / 2 - 30 * s, y + 26 * s + bob), (x - L / 2 + 30 * s, y + 26 * s + bob)], 6)
    cv.poly(pts, (58, 68, 44)); cv.ln(pts + [pts[0]], OUT, 4); cv.ln([(x - L / 2 + 30 * s, y - h * 0.5 + bob), (x + L / 2 - 30 * s, y - h * 0.5 + bob)], (255, 255, 255, 50), 3)
    for i in range(7): xx = x - L / 2 + 40 * s + i * 30 * s; cv.ln([(xx, y - h + 4 + bob), (xx, y + 20 * s + bob)], (30, 36, 24, 200), 2.5)
    for i in range(men):
        px = x - 70 * s + i * 70 * s; e_person(cv, px, y - h * 0.4 + bob, 0.7 * s, a + i, (24, 28, 34), 0, False)
    if paddle:
        for sx in (-1, 1): ang = math.sin(a * 3 + sx) * 0.4; cv.ln([(x + sx * 80 * s, y - h - 30 * s + bob), (x + sx * (150 + 60 * math.sin(ang)) * s, y + 30 * s + bob)], (150, 110, 70), 6 * s)
@elem
def e_cutaway(cv, x, y, s, a, prog=1.0, **k):
    # corte del bloque de celdas: celdas, pasillo de servicio detrás, techo y orilla
    cv.rr(x - 300 * s, y - 340 * s, x + 300 * s, y + 340 * s, 6, (40, 46, 62), OUT, 4)
    cv.rr(x - 300 * s, y - 340 * s, x + 300 * s, y - 300 * s, 4, (70, 76, 92), OUT, 3.5)
    for r_ in range(3):
        for c in range(5):
            px = x - 280 * s + c * 80 * s; py = y - 280 * s + r_ * 150 * s; cv.rr(px, py, px + 70 * s, py + 120 * s, 3, (24, 28, 40), (150, 156, 172), 2.5)
            for j in range(4): cv.ln([(px + 12 * s + j * 16 * s, py), (px + 12 * s + j * 16 * s, py + 120 * s)], (150, 156, 172, 150), 2)
    cv.rr(x + 130 * s, y - 300 * s, x + 270 * s, y + 280 * s, 4, (16, 18, 26), AM + (120,), 3)
    cv.tx(x + 200 * s, y - 320 * s, 'PASILLO', int(15 * s), AM)
    path = [(x - 245 * s, y - 220 * s), (x + 200 * s, y - 220 * s), (x + 200 * s, y + 260 * s)] if False else [(x - 245 * s, y - 220 * s), (x - 160 * s, y - 220 * s), (x + 80 * s, y + 80 * s), (x + 200 * s, y + 80 * s), (x + 200 * s, y - 330 * s), (x + 280 * s, y - 380 * s), (x + 330 * s, y + 340 * s)]
    partial(cv, path, eo(clamp(a / 4.0 * prog)), (120, 255, 190), 6)
@elem
def e_vent(cv, x, y, s, a, hole=0.0, dig=False, **k):
    cv.rr(x - 260 * s, y - 330 * s, x + 260 * s, y + 330 * s, 10, (96, 100, 112), OUT, 4)
    for i in range(7): cv.ln([(x - 260 * s, y - 300 * s + i * 100 * s), (x + 260 * s, y - 300 * s + i * 100 * s)], (255, 255, 255, 16), 2)
    for j in range(5): cv.ln([(x - 160 * s + j * 2, y - 330 * s), (x - 140 * s - j * 20, y - 100 * s)], (70, 74, 86, 140), 2)
    cv.rr(x - 120 * s, y - 100 * s, x + 120 * s, y + 100 * s, 6, (30, 32, 42), OUT, 4)
    for i in range(7): cv.rr(x - 110 * s, y - 86 * s + i * 26 * s, x + 110 * s, y - 72 * s + i * 26 * s, 2, (150, 156, 170), OUT, 2)
    if hole > 0: cv.rr(x - 140 * s, y + 130 * s, x + 140 * s, y + 130 * s + 150 * s * min(hole, 1), 6, (4, 4, 8), AM + (180,), 3); spr(cv, glow(160 * s, AM, int(70 * min(hole, 1)), 2), x - 160 * s, y + 200 * s - 160 * s)
    for i in range(14):
        f = (a * 0.9 + i / 14) % 1; cv.ell(x + math.sin(i * 3.1) * 60 * s - 3, y + 80 * s + f * 360 * s, x + math.sin(i * 3.1) * 60 * s + 3, y + 86 * s + f * 360 * s, (200, 190, 170, int(200 * (1 - f))))
@elem
def e_spoon(cv, x, y, s, a, **k):
    sw = math.sin(a * 8) * 14 * s; cv.ln([(x - 130 * s + sw, y + 90 * s), (x + 20 * s + sw, y)], OUT, 22 * s); cv.ln([(x - 130 * s + sw, y + 90 * s), (x + 20 * s + sw, y)], (200, 204, 216), 14 * s)
    cv.ell(x + 8 * s + sw, y - 26 * s, x + 76 * s + sw, y + 22 * s, (220, 224, 234), OUT, 3.5); cv.ell(x + 22 * s + sw, y - 14 * s, x + 50 * s + sw, y + 4 * s, (255, 255, 255, 140))
@elem
def e_drill(cv, x, y, s, a, **k):
    cv.rr(x - 90 * s, y - 40 * s, x + 50 * s, y + 40 * s, 12, (60, 70, 96), OUT, 4); cv.rr(x + 50 * s, y - 12 * s, x + 170 * s + math.sin(a * 40) * 4, y + 12 * s, 3, (200, 204, 216), OUT, 3.5)
    for i in range(3): cv.ln([(x - 60 * s + i * 40 * s, y - 40 * s), (x - 60 * s + i * 40 * s, y + 40 * s)], (255, 255, 255, 60), 3)
    for i in range(6): f = (a * 3 + i / 6) % 1; spr(cv, glow(16 * s, (255, 220, 140), int(200 * (1 - f)), 1.6), x + 170 * s + f * 60 - 16, y - 16 + math.sin(i * 5) * 20 * f)
@elem
def e_accordion(cv, x, y, s, a, **k):
    w = 70 + 30 * math.sin(a * 3)
    cv.rr(x - 150 * s - w * s * 0.3, y - 60 * s, x - 110 * s - w * s * 0.3, y + 60 * s, 6, (150, 40, 60), OUT, 3.5); cv.rr(x + 110 * s + w * s * 0.3, y - 60 * s, x + 150 * s + w * s * 0.3, y + 60 * s, 6, (150, 40, 60), OUT, 3.5)
    for i in range(10): xx = x - 110 * s - w * s * 0.3 + i * (220 * s + w * s * 0.6) / 10; cv.rr(xx, y - 50 * s, xx + (22 * s + w * s * 0.06), y + 50 * s, 2, (240, 236, 226), OUT, 2)
    for i in range(4): f = (a * 0.8 + i / 4) % 1; cv.tx(x - 80 * s + i * 60 * s, y - 80 * s - f * 140 * s, '♪', int(46 * s), (255, 255, 255, int(220 * (1 - f))))
@elem
def e_dummy(cv, x, y, s, a, real_hair=True, **k):
    cv.rr(x - 220 * s, y + 20 * s, x + 220 * s, y + 160 * s, 14, (96, 106, 130), OUT, 4); cv.rr(x - 200 * s, y - 30 * s, x - 110 * s, y + 30 * s, 12, (230, 232, 240), OUT, 3.5)
    cv.poly(smooth([(x - 120 * s, y + 20 * s), (x - 60 * s, y - 60 * s), (x + 190 * s, y - 20 * s), (x + 210 * s, y + 20 * s)], 6), (70, 82, 110)); cv.ell(x - 190 * s, y - 110 * s, x - 90 * s, y + 10 * s, (230, 205, 180), OUT, 3.5)
    if real_hair: cv.poly([(x - 192 * s, y - 70 * s), (x - 170 * s, y - 118 * s), (x - 120 * s, y - 120 * s), (x - 92 * s, y - 70 * s), (x - 120 * s, y - 86 * s)], (90, 60, 40))
    cv.ln([(x - 160 * s, y - 56 * s), (x - 140 * s, y - 52 * s)], (60, 50, 50), 4); cv.ln([(x - 130 * s, y - 52 * s), (x - 108 * s, y - 56 * s)], (60, 50, 50), 4)
@elem
def e_scissors(cv, x, y, s, a, **k):
    op = 0.35 + 0.3 * math.sin(a * 8); L = 120 * s
    for sg in (-1, 1): cv.ln([(x, y), (x + math.cos(sg * op) * L, y + math.sin(sg * op) * L)], (210, 214, 226), 10 * s); cv.ell(x - 40 * s, y - 20 * s + sg * 20 * s, x - 10 * s, y + 10 * s + sg * 20 * s, None, (210, 214, 226), 6)
    for i in range(10): f = (a * 0.8 + i / 10) % 1; cv.ell(x + 60 * s + math.sin(i) * 50 * s, y + f * 340 * s, x + 66 * s + math.sin(i) * 50 * s, y + 24 * s + f * 340 * s, (90, 60, 40, int(230 * (1 - f))))
@elem
def e_coats(cv, x, y, s, a, n=50, **k):
    r = random.Random(2)
    for i in range(min(int(a * 20), n)):
        px = x + r.uniform(-200, 200) * s; py = y + r.uniform(-60, 120) * s - max(0, 1 - (a * 20 - i) / 6) * 200
        cv.poly(smooth([(px - 40 * s, py - 20 * s), (px, py - 34 * s), (px + 40 * s, py - 20 * s), (px + 30 * s, py + 30 * s), (px - 30 * s, py + 30 * s)], 4), (50 + (i % 4) * 8, 60 + (i % 3) * 8, 44))
@elem
def e_vest(cv, x, y, s, a, **k):
    cv.poly([(x - 60 * s, y - 50 * s), (x - 20 * s, y - 60 * s), (x + 20 * s, y - 60 * s), (x + 60 * s, y - 50 * s), (x + 50 * s, y + 50 * s), (x - 50 * s, y + 50 * s)], (240, 130, 40)); cv.ln([(x - 60 * s, y - 50 * s), (x - 20 * s, y - 60 * s), (x + 20 * s, y - 60 * s), (x + 60 * s, y - 50 * s), (x + 50 * s, y + 50 * s), (x - 50 * s, y + 50 * s), (x - 60 * s, y - 50 * s)], OUT, 3.5); cv.ln([(x, y - 60 * s), (x, y + 50 * s)], OUT, 3)
@elem
def e_clock(cv, x, y, s, a, h=7.0, m=0.0, hm=None, col=AM, **k):
    R = 130 * s; spr(cv, glow(R * 1.4, col, 60, 2), x - R * 1.4, y - R * 1.4); cv.ell(x - R, y - R, x + R, y + R, (6, 10, 22), col, 5)
    for i in range(12): ang = i * 0.5236 - 1.5708; cv.ln([(x + math.cos(ang) * R * 0.85, y + math.sin(ang) * R * 0.85), (x + math.cos(ang) * R * 0.95, y + math.sin(ang) * R * 0.95)], (255, 255, 255, 220), 4)
    mm = m + a * 6 if hm is None else hm; hh = h + mm / 60; ang_m = mm / 60 * 6.283 - 1.5708; ang_h = hh / 12 * 6.283 - 1.5708
    cv.ln([(x, y), (x + math.cos(ang_m) * R * 0.78, y + math.sin(ang_m) * R * 0.78)], (255, 255, 255), 5); cv.ln([(x, y), (x + math.cos(ang_h) * R * 0.5, y + math.sin(ang_h) * R * 0.5)], col, 8); cv.ell(x - 8, y - 8, x + 8, y + 8, col)
@elem
def e_debris(cv, x, y, s, a, **k):
    for i, (dx, dy, kind) in enumerate(((-150, 0, 'vest'), (20, 40, 'paddle'), (150, -10, 'vest'), (-40, 90, 'paddle'))):
        bob = math.sin(a * 1.8 + i) * 8; X, Y = x + dx * s + math.sin(a * 0.6 + i) * 14, y + dy * s + bob
        if kind == 'vest': e_vest(cv, X, Y, 0.55 * s, a)
        else: cv.ln([(X - 70 * s, Y + 10), (X + 70 * s, Y - 10)], (150, 110, 70), 8 * s); cv.ell(X + 50 * s, Y - 22, X + 100 * s, Y + 6, (150, 110, 70), OUT, 2.5)
@elem
def e_qmark(cv, x, y, s, a, **k): cv.tx(x, y + math.sin(a * 2) * 8, '?', int(220 * s), (255, 255, 255, 220), sh=(0, 0, 0, 180))

# ---------------- escenas (versión detallada) ----------------
def skyline(y=860): return [I('sfcity', 360, y, 1.0, par=.1), I('golden', 560, y - 20, 0.7, par=.15)]
SEG = [
# 0 gancho
[Sh('bay', skyline(780) + [I('alcatraz', 360, 960, 1.05, par=.25), I('label', 360, 330, text='ALCATRAZ · 1962', col=AM, t=0.4)], ('fog', 'dust'), PUSH),
 Sh('night', [I('cellblock', 360, 640, 1.0), I('big', 360, 420, text='3 PRESOS', col=(255, 255, 255), size=96, t=0.2), I('chip', 360, 1220, text='DESAPARECIERON', col=RD, t=2.4)], ('dust',), PULL, at='una'),
 Sh('bay', skyline(780) + [I('big', 360, 470, text='LA FUGA DE', col=(255, 255, 255), size=52, t=0.1), I('big', 360, 580, text='ALCATRAZ', col=AM, size=84, t=0.4, sub='LA PRISIÓN INEXPUGNABLE'), I('alcatraz', 360, 1010, 1.0, par=.3)], ('fog', 'dust'), PULL, at='inexpugnable')],
# 1 la isla
[Sh('dark', [I('baymap', 360, 640, 1.0, route=False), I('label', 360, 330, text='BAHÍA DE SAN FRANCISCO', col=TEAL, t=0.3)], ('dust',), PUSH),
 Sh('bay', skyline(700) + [I('alcatraz', 360, 930, 1.15), I('currents', 360, 1150, 1.0), I('chip', 360, 330, text='AGUAS FRÍAS', col=TEAL, t='frías'), I('chip', 360, 1240, text='CORRIENTES FUERTES', col=TEAL, t='corrientes')], ('fog',), PULL, at='rodeada')],
# 2 prisión a prueba de fugas
[Sh('night', [I('alcatraz', 360, 960, 1.3), I('tower', 70, 1100, 1.1), I('wire', 360, 1100), I('label', 360, 330, text='A PRUEBA DE FUGAS', col=RD, t=0.3)], ('fog', 'rain'), UP),
 Sh('bay', [I('boat', 200, 880, 1.2, mv=[(0, -120, 880), (4, 440, 880)]), I('guard', 560, 1100, 1.1, pose='stand', prop='baton'), I('inmate', 180, 1120, 1.2, pose='walk', skin=1, mv=[(0, 100, 1120), (4, 380, 1120)]), I('label', 360, 330, text='LOS MÁS DIFÍCILES', col=GOLD, t=0.3)], ('fog', 'dust'), PANR, at='enviaban'),
 Sh('night', [I('cellblock', 360, 640, 1.0), I('big', 360, 420, text='¿ESCAPAR?', col=(255, 255, 255), size=84, t=0.2), I('cross', 360, 800, 2.4, t='nadie')], ('dust',), PULL, at='decía')],
# 3 los cuatro
[Sh('dark', [I('mugshot', 130, 800, 0.85, name='F. MORRIS', skin=0, hair=(60, 44, 30), t=0.3), I('mugshot', 360, 800, 0.85, name='J. ANGLIN', skin=3, hair=(110, 78, 40), t='hermanos'), I('mugshot', 590, 800, 0.85, name='C. ANGLIN', skin=3, hair=(100, 70, 36), t='Clarence'), I('chip', 130, 1010, text='FRANK MORRIS', col=GOLD, t='Frank'), I('chip', 360, 1010, text='JOHN ANGLIN', col=GOLD, t='hermanos'), I('chip', 590, 1010, text='CLARENCE ANGLIN', col=GOLD, t='Clarence')], ('dust', 'rays'), PUSH),
 Sh('dark', [I('mugshot', 360, 760, 1.3, name='ALLEN WEST', skin=2, hair=(30, 24, 20)), I('chip', 360, 330, text='UN CUARTO PRESO', col=GOLD, t='cuarto'), I('chip', 360, 1120, text='ALLEN WEST', col=(255, 255, 255), t=0.4)], ('dust',), PULL, at='cuarto')],
# 4 paredes deterioradas
[Sh('dark', [I('cell', 360, 760, 1.3, vent=True, who='stand', pose='bars'), I('label', 360, 330, text='REJILLA DE VENTILACIÓN', col=TEAL, t=0.4)], ('dust',), PUSH),
 Sh('dark', [I('cell', 360, 780, 1.6, vent=True, hole=1.0, bars=False), I('chip', 360, 330, text='PAREDES CON HUMEDAD', col=AM, t='humedad'), I('chip', 360, 1230, text='UNA ZONA PARA CAVAR', col=GR, t='cavar')], ('dust',), (1.1, 1.5, .5, .5, .62, .68), at='detrás')],
# 5 cucharas, taladro, acordeón
[Sh('dark', [I('cell', 360, 760, 1.35, vent=True, hole=0.5, bars=False, who='stand', pose='crouch'), I('hands_dig', 360, 880, 1.5, t=0.6), I('chip', 360, 330, text='CUCHARAS AFILADAS', col=AM, t='cucharas')], ('dust',), PUSH),
 Sh('dark', [I('cell', 360, 780, 1.35, vent=True, hole=0.8, bars=False, who='stand', pose='crouch'), I('drill', 260, 900, 1.3), I('chip', 360, 330, text='TALADRO IMPROVISADO', col=AM, t='taladro'), I('chip', 360, 1230, text='MOTOR DE ASPIRADORA (SE REPORTÓ)', col=(255, 255, 255), t='aspiradora')], ('dust', 'sparkle'), PULL, at='taladro'),
 Sh('dark', [I('cell', 360, 780, 1.35, vent=True, hole=0.8, bars=False), I('inmate', 250, 1000, 1.5, pose='sit', skin=0, mood='smile'), I('accordion', 440, 900, 1.3), I('chip', 360, 330, text='ACORDEÓN PARA TAPAR EL RUIDO', col=AM, t='acordeón'), I('chip', 360, 1230, text='SEGÚN SE CUENTA', col=(255, 255, 255), t='cuenta')], ('dust',), PUSH, at='acordeón')],
# 6 cabezas falsas
[Sh('dark', [I('dummy', 360, 760, 1.3), I('inmate', 140, 1050, 1.3, pose='crouch', skin=3), I('chip', 360, 330, text='CABEZAS FALSAS', col=RD, t='cabezas'), I('chip', 360, 1230, text='JABÓN · YESO · PAPEL', col=GOLD, t='jabón')], ('dust',), PUSH),
 Sh('dark', [I('scissors', 250, 640, 1.4), I('inmate', 560, 1090, 1.5, pose='stand', skin=1, mood='smile'), I('chip', 360, 330, text='CABELLO REAL', col=AM, t='cabello')], ('dust',), PULL, at='cabello'),
 Sh('night', [I('cellblock', 360, 640, 1.0), I('dummy', 360, 900, 0.9), I('check', 360, 450, 2.0, t=2.0), I('chip', 360, 330, text='LOS GUARDIAS NO NOTAN NADA', col=GR, t=1.5)], ('dust', 'scan'), PANR, at='notaran')],
# 7 salida y balsa
[Sh('dark', [I('cutaway', 360, 760, 1.0, prog=1.0), I('inmate', 120, 1150, 1.0, pose='climb', skin=0), I('label', 360, 330, text='PASILLO → TECHO', col=GR, t=0.4)], ('dust',), PUSH),
 Sh('dark', [I('coats', 360, 700, 1.4), I('counter', 360, 1100, 0.8, to=50, dur=2.5, fmt='{}', pre='≈ ', sub='IMPERMEABLES PEGADOS CON CALOR', size=80, t='cincuenta'), I('label', 360, 330, text='UNA BALSA CASERA', col=AM, t='balsa')], ('dust',), PULL, at='balsa'),
 Sh('bay', [I('raft', 360, 900, 1.2, inflate=1.0), I('vest', 160, 1090, 1.0, t='chalecos'), I('vest', 570, 1090, 1.0, t='chalecos'), I('label', 360, 330, text='+ CHALECOS SALVAVIDAS', col=(240, 130, 40), t='chalecos')], ('fog',), PUSH, at='chalecos')],
# 8 la noche del 11 de junio
[Sh('dark', [I('cal2', 360, 640, 0.9, month='JUNIO 1962', hi=(11,), start=5, days=30), I('label', 360, 330, text='LA NOCHE DEL 11 DE JUNIO', col=AM, t=0.3)], ('dust',), PUSH),
 Sh('night', [I('cellblock', 360, 640, 1.0), I('dummy', 360, 980, 0.9), I('chip', 360, 330, text='LAS CABEZAS EN LAS CAMAS', col=GOLD, t='cabezas')], ('dust',), PULL, at='cabezas'),
 Sh('dark', [I('cell', 360, 780, 1.4, vent=True, hole=1.0, bars=False), I('inmate', 200, 1100, 1.4, pose='climb', skin=0, mv=[(0, 200, 1100), (3, 480, 1000)]), I('inmate', 480, 1150, 1.4, pose='walk', skin=3, mv=[(0.3, 560, 1150), (3.3, 330, 1100)]), I('chip', 360, 330, text='MORRIS Y LOS ANGLIN SALEN', col=GR, t='lograron')], ('dust',), PANR, at='lograron'),
 Sh('dark', [I('cell', 360, 780, 1.3, vent=True, hole=1.0, who='stand', pose='bars', bars=True, fig=dict(skin=2, mood='tense')), I('cross', 360, 700, 2.0, t=1.0), I('chip', 360, 330, text='ALLEN WEST NO LOGRÓ SALIR', col=RD, t='West')], ('dust', 'scan'), PULL, at='West')],
# 9 techo y orilla
[Sh('night', [I('cutaway', 360, 760, 1.0), I('inmate', 560, 1150, 1.0, pose='climb', skin=3), I('label', 360, 330, text='TECHO → ORILLA', col=GR, t=0.4)], ('fog', 'dust'), PUSH),
 Sh('bay', skyline(740) + [I('alcatraz', 160, 900, 0.55, par=.2), I('raft', 380, 1000, 1.3, inflate=0.2, mv=[(0, 380, 1000), (6, 520, 1000)]), I('chip', 360, 330, text='LA BALSA, EN LA OSCURIDAD', col=GOLD, t='balsa')], ('fog', 'dust'), PULL, at='balsa')],
# 10 la mañana
[Sh('dark', [I('clock', 360, 640, 1.2, hm=0.0, h=7.0), I('label', 360, 330, text='LA MAÑANA', col=AM, t=0.3)], ('dust', 'rays'), PUSH),
 Sh('dark', [I('cell', 360, 780, 1.4, bars=True), I('dummy', 300, 960, 1.0), I('guard', 560, 1150, 1.4, pose='bars', mood='wow', prop='baton'), I('text', 360, 500, text='¡?', size=120, t=1.5), I('chip', 360, 330, text='UNA CABEZA NO SE MUEVE', col=RD, t='cabezas')], ('dust',), PULL, at='cabezas'),
 Sh('bay', [I('boat', 100, 900, 1.2, mv=[(0, -100, 900), (5, 500, 900)]), I('boat', 560, 1010, 1.0, mv=[(0, 800, 1010), (5, 100, 1010)]), I('bell', 360, 540, 1.3), I('chip', 360, 330, text='BÚSQUEDA EN TODA LA BAHÍA', col=RD, t='búsqueda')], ('fog',), PANR, at='alarma')],
# 11 objetos flotando
[Sh('bay', [I('debris', 360, 900, 1.5), I('magnifier', 360, 880, 1.2, mv=[(0, 200, 920), (3, 520, 880)]), I('label', 360, 330, text='OBJETOS FLOTANDO', col=TEAL, t=0.3)], ('fog',), PUSH),
 Sh('dark', [I('qmark', 360, 700, 1.6), I('chip', 360, 330, text='NI RASTRO DE LOS TRES', col=RD, t='rastro')], ('dust', 'fog'), PULL, at='ni')],
# 12 FBI
[Sh('dark', [I('doc', 360, 700, 1.2, title='FBI', stampt='¿AHOGADOS?'), I('label', 360, 330, text='CONCLUSIÓN DEL FBI', col=AM, t=0.3)], ('dust',), PUSH),
 Sh('bay', [I('currents', 360, 900, 1.0), I('chip', 360, 330, text='AGUAS HELADAS', col=TEAL, t='heladas'), I('chip', 360, 1170, text='CUERPOS JAMÁS ENCONTRADOS', col=RD, t='cuerpos')], ('fog',), PULL, at='heladas')],
# 13 cierre de la prisión
[Sh('dark', [I('cal2', 360, 640, 0.9, month='MARZO 1963', hi=(21,), start=5), I('stamp', 360, 1080, text='CERRADA', size=60, t='cerró'), I('label', 360, 330, text='ALCATRAZ CIERRA', col=AM, t=0.3)], ('dust',), PUSH),
 Sh('dark', [I('mugshot', 190, 760, 0.8, name='¿?', skin=0), I('mugshot', 530, 760, 0.8, name='¿?', skin=3), I('chip', 190, 990, text='MURIERON', col=RD, t=1.0), I('chip', 530, 990, text='LLEGARON', col=GR, t=1.6)], ('dust', 'fog'), PULL, at='teorías')],
# 14 loop
[Sh('bay', skyline(760) + [I('alcatraz', 140, 940, 0.6, par=.3), I('raft', 360, 1000, 1.1, mv=[(0, 360, 1000), (5, 360, 940)]), I('big', 360, 470, text='UN MISTERIO', col=AM, size=70, t=0.4), I('big', 360, 570, text='SIN RESPUESTA', col=(255, 255, 255), size=60, t=1.0)], ('fog', 'dust'), PULL)],
]

if __name__ == '__main__': run(SEG, KEYS)
