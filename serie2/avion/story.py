import sys; sys.path.insert(0, '/home/user/jose/serie2')
from kit import *
import kit
_sp = importlib.util.spec_from_file_location('chapostory', '/home/user/jose/serie2/chapo/story.py'); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
import detail
from detail import head, figure, smooth
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
I, Sh = _m.I, _m.Sh
GR = (110, 230, 150); RD = (236, 60, 54); AM = (255, 184, 48); TEAL = (90, 200, 210); SKYB = (110, 190, 255); WHT = (255, 255, 255)
KEYS = {'diez', 'cincuenta', 'aire', 'respirar', 'nueve', 'doce', 'everest', 'densidad', 'tercio', 'resistencia', 'combustible', 'motores', 'frío', 'ideal', 'clima', 'tormentas', 'troposfera', 'corrientes', 'chorro', 'doscientos', 'favor', 'contra', 'londres', 'ave', 'presión', 'presurización', 'cabina', 'oídos', 'sonido', 'ataúd', 'esquina', 'máscaras', 'oxígeno', 'tres', 'velocidad', 'gasto', 'minuto', 'cuarta'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.12, 1.0, .5, .5, .5, .5); PANR = (1.1, 1.1, .4, .6, .5, .5); PANL = (1.1, 1.1, .6, .4, .5, .5); UP = (1.1, 1.1, .5, .5, .6, .4); DOWN = (1.1, 1.1, .5, .5, .4, .6); FLAT = (1.0, 1.05, .5, .5, .5, .5)

def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def mixc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def dash(cv, p0, p1, col, w=3, d=14, off=0.0):
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]) or 1; ux, uy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L; t = -(off % (2 * d))
    while t < L:
        a0, a1 = max(t, 0), min(t + d, L)
        if a1 > a0: cv.ln([(p0[0] + ux * a0, p0[1] + uy * a0), (p0[0] + ux * a1, p0[1] + uy * a1)], col, w)
        t += 2 * d
def arrow(cv, p0, p1, col, w=8, hd=22):
    cv.ln([p0, p1], col, w); ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    cv.poly([p1, (p1[0] - hd * math.cos(ang - 0.45), p1[1] - hd * math.sin(ang - 0.45)), (p1[0] - hd * math.cos(ang + 0.45), p1[1] - hd * math.sin(ang + 0.45))], col)
def cloud(cv, x, y, w, col=(255, 255, 255), al=220, sh=(150, 175, 215)):
    for dx, dy, rw, rh in ((0, 0, 1.0, .42), (-.3, -.08, .5, .38), (.05, -.26, .55, .5), (.33, -.06, .5, .36), (-.08, .12, 1.1, .3)):
        cv.ell(x + (dx - rw / 2) * w, y + (dy - rh / 2) * w * .6, x + (dx + rw / 2) * w, y + (dy + rh / 2) * w * .6, col + (al,))
    cv.ell(x - .55 * w, y + .08 * w * .6, x + .55 * w, y + .26 * w * .6, sh + (int(al * .35),))
def pill(cv, x, y, text, col=WHT, size=26, bg=(0, 0, 0, 150)):
    wd = len(text) * size * 0.58 + 30; cv.rr(x - wd / 2, y - size * 0.8, x + wd / 2, y + size * 0.8, size * 0.8, bg, col + (200,) if len(col) == 3 else col, 2); cv.tx(x, y, text, size, col)

# ---------------- fondo cielo ----------------
def bg_sky(cv, lt, pan=0, alt=0.5, sheet=True, cband=1000, sun=True, **k):
    a0, a1, a2 = ((86, 156, 226), (206, 232, 250)), ((34, 90, 178), (150, 202, 240)), ((6, 14, 44), (34, 70, 140))
    if alt < .5: t0, b0 = mixc(a0[0], a1[0], alt / .5), mixc(a0[1], a1[1], alt / .5)
    else: t0, b0 = mixc(a1[0], a2[0], (alt - .5) / .5), mixc(a1[1], a2[1], (alt - .5) / .5)
    _t = grad_fill(cv, t0, b0)
    if alt > .65:
        r = random.Random(2); fa = min(1, (alt - .65) / .3)
        for i in range(90): x = (r.uniform(0, 720) + pan * .08) % 720; y = r.uniform(0, 760); cv.ell(x, y, x + 2.4, y + 2.4, (255, 255, 255, int((80 + 120 * (0.5 + 0.5 * math.sin(lt * 2 + i))) * fa)))
    if sun and alt < .95: spr(cv, glow(300, (255, 244, 200), int(130 - 60 * alt), 1.8), 600 - 300, 170 - 300); cv.ell(570, 140, 630, 200, (255, 250, 226))
    r = random.Random(7)
    for layer, (sp, par, al, wd, dy) in enumerate(((6, .15, 120, 150, -40), (12, .3, 170, 210, 20), (24, .6, 215, 300, 80))):
        for i in range(5):
            cx = (r.uniform(0, 1000) - lt * sp - pan * par) % 1000 - 140; cy = cband + dy + r.uniform(-60, 60) + layer * 30
            if cy < 1300: cloud(cv, cx, cy, wd * r.uniform(.8, 1.2), al=al)
    if sheet:
        for i in range(16):
            cx = i * 56 - 20 + (math.sin(lt * .4 + i) * 6); cy = cband + 150 + (i % 3) * 18; cv.ell(cx - 80, cy - 50, cx + 80, cy + 60, (240, 246, 255, 235))
        cv.rr(0, cband + 160, 720, 1300, 0, (224, 236, 250))
        cv.rr(0, cband + 160, 720, 1300, 0, (120, 150, 200, 40))
def grad_fill(cv, top, bot):
    n = 48
    for i in range(n): cv.rr(-5, i * 1300 / n - 1, 725, (i + 1) * 1300 / n + 2, 0, mixc(top, bot, i / (n - 1)), None)
kit.BG['sky'] = bg_sky

# ---------------- el avión ----------------
def jet(cv, x, y, s, a, rot=0.0, col=(238, 242, 250), acc=(30, 110, 200), trail=True, thrust=0.0, strobe=True, bank=0.0):
    c, sn = math.cos(rot), math.sin(rot); P = lambda px, py: (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s); L = lambda pts: [P(*p) for p in pts]
    if trail:
        for off in (66, 82):
            for i in range(46):
                t = i / 45; px = -340 - t * 640; py = off + math.sin(t * 7 + a * 2) * 2 * (1 + t * 3); r = (4 + t * 16) * s; X, Y = P(px, py)
                cv.ell(X - r, Y - r, X + r, Y + r, (255, 255, 255, int(120 * (1 - t) ** 1.4)))
    cv.poly(L([(-296, -36), (-350, -150), (-306, -152), (-212, -38)]), acc); cv.ln(L([(-296, -36), (-350, -150), (-306, -152), (-212, -38)]), OUT, 2.5 * s)
    cv.poly(L([(-286, -6), (-346, 12), (-316, 18), (-236, 2)]), shade(col, .78)); cv.ln(L([(-286, -6), (-346, 12), (-316, 18), (-236, 2)]), OUT, 2.2 * s)
    fus = smooth([(304, 12), (288, -12), (256, -30), (200, -40), (60, -42), (-120, -40), (-232, -36), (-300, -46), (-340, -52), (-338, -36), (-300, -6), (-230, 22), (-120, 36), (60, 40), (200, 36), (264, 26), (294, 20)], 5)
    cv.poly(L(fus), col); cv.ln(L(fus + [fus[0]]), OUT, 3.2 * s)
    cv.poly(L([(-300, 18), (-120, 36), (60, 40), (200, 36), (264, 26), (264, 12), (-200, 12)]), (0, 0, 0, 30))
    cv.ln(L([(-296, 4), (-100, 10), (120, 12), (280, 8)]), acc, 9 * s)
    for i in range(18): wx = -236 + i * 26; X, Y = P(wx, -18); cv.ell(X - 7 * s, Y - 8 * s, X + 7 * s, Y + 8 * s, (40, 62, 96), OUT, 1.2)
    cv.poly(L([(266, -30), (290, -14), (274, -8), (252, -12)]), (40, 62, 96)); cv.ln(L([(266, -30), (290, -14), (274, -8), (252, -12)]), OUT, 1.5 * s)
    wing = L([(72, 22), (-96, 118), (-142, 114), (-44, 22)]); cv.poly(wing, shade(col, .88)); cv.ln(wing + [wing[0]], OUT, 2.6 * s); cv.ln(L([(-30, 30), (-110, 106)]), (0, 0, 0, 36), 2 * s)
    cv.poly(L([(-142, 114), (-158, 74), (-150, 72), (-128, 112)]), acc)
    cv.rr(*P(-8, 44), *P(2, 66), 2, shade(col, .7), OUT, 1.5 * s) if False else None
    ex, ey = P(8, 80); cv.rr(ex - 62 * s, ey - 26 * s, ex + 62 * s, ey + 24 * s, 22 * s, shade(col, .92), OUT, 2.8 * s)
    ix, iy = P(70, 80); cv.ell(ix - 14 * s, iy - 24 * s, ix + 14 * s, iy + 24 * s, (36, 40, 52), OUT, 2.4 * s); cv.ell(ix - 7 * s, iy - 12 * s, ix + 7 * s, iy + 12 * s, (120, 130, 150))
    cv.ln([P(-26, 52), P(-26, 60)], OUT, 3 * s)
    if thrust > 0:
        fx, fy = P(-56, 80); cv.poly([(fx, fy - 14 * s), (fx - 80 * s * thrust, fy), (fx, fy + 14 * s)], (255, 170, 60, 170))
    if strobe and int(a * 2) % 2 == 0:
        for (px, py, cc) in ((-156, 70, (255, 70, 60)), (-338, -44, (255, 255, 255))): X, Y = P(px, py); spr(cv, glow(26 * s, cc, 220, 1.8), X - 26 * s, Y - 26 * s)
@elem
def e_jet(cv, x, y, s, a, **k): jet(cv, x, y, s, a, **k)

# ---------------- atmósfera / altitud ----------------
@elem
def e_atmos(cv, x, y, s, a, frm=0.0, to=10.7, dur=4.0, plane=True, mount=True, tropo=False, lab=True, **k):
    P = lambda px, py: (x + px * s, y + py * s); KM = 50.0; G = 400.0; hk = lambda h: G - h * KM
    for i in range(28):
        h = i * .5; col = mixc((70, 140, 220), (22, 72, 160), h / 11) if h < 11 else mixc((70, 46, 130), (22, 14, 64), min((h - 11) / 4, 1))
        cv.rr(*P(-250, hk(h + .5) - 1), *P(250, hk(h) + 1), 0, col, None)
    cv.rr(*P(-250, G), *P(250, G + 34), 0, (84, 120, 64), None); cv.rr(*P(-250, G), *P(250, G + 8), 0, (60, 92, 48), None)
    cv.rr(*P(-250, hk(14)), *P(250, G + 34), 0, None, (255, 255, 255, 160), 3)
    for h, cx, w in ((1.0, -150, 150), (2.6, 120, 130), (4.0, -170, 120), (5.4, 150, 140), (7.0, -120, 110)): cloud(cv, *P(cx, hk(h)), w * s, al=200)
    if tropo:
        pul = 0.5 + 0.5 * math.sin(a * 5); cv.rr(*P(-250, hk(11)), *P(250, G), 0, (90, 190, 255, int(34 + 30 * pul)), (90, 200, 255, 230), 4)
    cv.tx(*P(0, hk(13)), 'ESTRATOSFERA', int(26 * s), (190, 170, 255), sh=(0, 0, 0, 150))
    cv.tx(*P(0, hk(5.6)), 'TROPOSFERA', int(26 * s), (255, 255, 255, 230), sh=(0, 0, 0, 170)) if lab else None
    dash(cv, P(-250, hk(11)), P(250, hk(11)), (255, 255, 255, 220), 3 * s, 14 * s, a * 30)
    for km in range(0, 15, 2): cv.tx(*P(-292, hk(km)), f'{km} km', int(22 * s), (230, 240, 255)); cv.ln([P(-252, hk(km)), P(-240, hk(km))], (255, 255, 255), 2)
    if mount:
        pk = hk(8.848); m = [P(98, G), P(130, hk(3.5)), P(150, hk(6.2)), P(172, pk), P(190, hk(6.8)), P(210, hk(4.4)), P(250, G)]
        cv.poly(m, (92, 92, 108)); cv.ln(m, OUT, 3); cv.poly([P(150, hk(6.2)), P(172, pk), P(190, hk(6.8)), P(172, hk(7.2)), P(162, hk(6.5))], (246, 250, 255))
        cv.ln([P(172, pk), P(172, pk - 34)], OUT, 2.5); cv.poly([P(172, pk - 34), P(200, pk - 26), P(172, pk - 18)], RD)
        cv.tx(*P(120, pk - 56), 'EVEREST · 8 848 m', int(21 * s), (255, 255, 255), sh=(0, 0, 0, 180))
    if plane:
        k_ = ease(a / dur); h = frm + (to - frm) * k_; rot = (-.3 if to > frm else .3) * (1 - ease((a - dur) / .6)) if a < dur + .6 else 0
        X, Y = P(-40, hk(h)); jet(cv, X, Y, .27 * s, a, rot=rot, trail=True)
        dash(cv, (P(-250, hk(h))[0], Y), (X - 110 * s, Y), (255, 255, 255, 150), 2.4, 10)
        pill(cv, *P(-110 if h > 6 else -40, hk(h) - 36), f'{int(h * 1000):,}'.replace(',', ' ') + ' m', GOLD, int(22 * s))

# ---------------- moléculas de aire ----------------
@elem
def e_airbox(cv, x, y, s, a, n1=84, n2=28, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    for side, n, title, sub, col in ((-1, n1, 'NIVEL DEL MAR', '100 %', (255, 130, 110)), (1, n2, '11 000 m', '≈ 33 %', (110, 220, 255))):
        cx = side * 165; cv.rr(*P(cx - 145, -190), *P(cx + 145, 215), 18, (10, 20, 44, 190), col + (230,), 3.5)
        cv.tx(*P(cx, -160), title, int(26 * s), col, sh=(0, 0, 0, 170)); cv.tx(*P(cx, 180), sub, int(44 * s), (255, 255, 255), sh=(0, 0, 0, 180))
        r = random.Random(5 + side)
        for i in range(n):
            if a < 0.04 * i * (60 / max(n, 1)) * .5: continue
            bx, by = r.uniform(cx - 120, cx + 120), r.uniform(-125, 135); ph, sp = r.uniform(0, 6.28), r.uniform(1.5, 3.5)
            X, Y = P(bx + math.sin(a * sp + ph) * 12, by + math.cos(a * sp * .8 + ph) * 12); rr_ = 5.2 * s
            cv.ell(X - rr_, Y - rr_, X + rr_, Y + rr_, col + (230,)); cv.ell(X - rr_ * .4, Y - rr_ * .5, X, Y - rr_ * .1, (255, 255, 255, 160))
    cv.tx(*P(0, 5), '→', int(70 * s), (255, 255, 255, 200))

# ---------------- flujo de aire / resistencia ----------------
@elem
def e_airflow(cv, x, y, s, a, dense=True, **k):
    P = lambda px, py: (x + px * s, y + py * s); n = 15 if dense else 5; col = (255, 150, 120) if dense else (120, 220, 255)
    cv.rr(*P(-340, -190), *P(340, 190), 20, (10, 20, 44, 120), col + (150,), 3)
    for i in range(n):
        yo = -170 + (i + .5) * 340 / n; amp = 0 if abs(yo) > 120 else (1 - abs(yo) / 120) * (55 if yo < 0 else 80)
        pts = []
        for j in range(60):
            px = 330 - j * 11; bump = amp * math.exp(-((px) / 150) ** 2) * (-1 if yo < 0 else 1) * 0.0 + (-amp if yo < 0 else amp) * math.exp(-((px) / 170) ** 2) * (0.35)
            pts.append(P(px, yo + bump))
        for j in range(0, 59, 3):
            ph = (j - a * 18 * (1.4 if dense else 1)) % 12
            if ph < 6: cv.ln([pts[j], pts[j + 1]], col + (235,), 5 * s)
    r = random.Random(9)
    for i in range(46 if dense else 12):
        px = (r.uniform(-340, 340) + a * 140 * 1.2) % 680 - 340; py = r.uniform(-180, 180)
        if abs(py) < 55 and abs(px) < 300: continue
        X, Y = P(px, py); cv.ell(X - 3, Y - 3, X + 3, Y + 3, col + (210,))
    jet(cv, *P(0, 5), .52 * s, a, trail=False, strobe=False)
    nn = 4 if dense else 1
    for i in range(nn):
        yy = -60 + i * 34 if dense else 0; arrow(cv, P(335, yy + 5), P(262 - (0 if dense else 0), yy + 5), RD, (9 if dense else 5) * s, 18 * s)
    cv.tx(*P(0, -215), 'AIRE DENSO · MUCHA RESISTENCIA' if dense else 'AIRE FINO · POCA RESISTENCIA', int(25 * s), col, sh=(0, 0, 0, 170))

@elem
def e_fuel(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    for side, lv, title, col in ((-1, 1.0, 'A BAJA ALTURA', (255, 120, 100)), (1, .56, 'A 10 000 m', (110, 230, 150))):
        cx = side * 150; cv.rr(*P(cx - 70, -190), *P(cx + 70, 190), 18, (10, 20, 44, 200), (255, 255, 255, 220), 3.5)
        h = 360 * lv * ease(a / 1.6 - (0 if side < 0 else .15)); cv.rr(*P(cx - 60, 180 - h), *P(cx + 60, 180), 12, col + (235,), None)
        cv.rr(*P(cx - 60, 180 - h), *P(cx + 60, 180 - h + 14), 8, (255, 255, 255, 90), None)
        cv.tx(*P(cx, 230), title, int(22 * s), col); cv.tx(*P(cx, 270), 'COMBUSTIBLE', int(18 * s), (255, 255, 255, 200))
        for j in range(4):
            dy = ((a * 60 + j * 55) % 220) * (1 if side < 0 else .6); X, Y = P(cx, -230 + dy); cv.poly([(X, Y - 16 * s), (X + 11 * s, Y + 4 * s), (X, Y + 12 * s), (X - 11 * s, Y + 4 * s)], col + (200,))
    cv.tx(*P(0, 0), '→', int(60 * s), (255, 255, 255, 220))

# ---------------- motor a reacción ----------------
@elem
def e_turbofan(cv, x, y, s, a, thin=False, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-300, -170), *P(300, 170), 18, (10, 20, 44, 150), None)
    cv.poly([P(-290, -120), P(-120, -140), P(140, -100), P(290, -60), P(290, 60), P(140, 100), P(-120, 140), P(-290, 120)], (46, 54, 72)); cv.ln([P(-290, -120), P(-120, -140), P(140, -100), P(290, -60)], (190, 198, 214), 6 * s); cv.ln([P(-290, 120), P(-120, 140), P(140, 100), P(290, 60)], (190, 198, 214), 6 * s)
    cv.poly([P(-286, -96), P(-120, -120), P(140, -82), P(280, -46), P(280, 46), P(140, 82), P(-120, 120), P(-286, 96)], (22, 26, 40))
    for i in range(7):
        ph = (a * 2.2 + i / 7) % 1; yy = -90 + ph * 180; br = int(120 + 120 * math.sin(ph * 3.14))
        cv.rr(*P(-262, yy - 11), *P(-226, yy + 11), 5, (br, br + 10, br + 30), OUT, 1.5)
    for st in range(6):
        xx = -170 + st * 36; hh = 78 - st * 9
        for k_ in range(5): cv.rr(*P(xx, -hh + k_ * hh * .4 + (a * 12 % 4)), *P(xx + 12, -hh + k_ * hh * .4 + hh * .2 + (a * 12 % 4)), 2, (170, 180, 200), None); cv.rr(*P(xx, hh - k_ * hh * .4 - hh * .2 - (a * 12 % 4)), *P(xx + 12, hh - k_ * hh * .4 - (a * 12 % 4)), 2, (170, 180, 200), None)
    fl = .75 + .25 * math.sin(a * 22); spr(cv, glow(120 * s, (255, 150, 50), int(190 * fl), 1.7), P(70, 0)[0] - 120 * s, P(70, 0)[1] - 120 * s)
    cv.rr(*P(30, -44), *P(110, 44), 14, (255, 120, 40, int(160 * fl)), (255, 210, 120, 200), 3)
    for st in range(4):
        xx = 140 + st * 30
        for k_ in range(5): cv.rr(*P(xx, -52 + k_ * 24), *P(xx + 10, -40 + k_ * 24), 2, (210, 120, 70), None)
    cv.poly([P(280, -44), P(330, -20), P(330, 20), P(280, 44)], (150, 156, 172)); cv.poly([P(330, -16), P(430 - 0, 0), P(330, 16)], (255, 160, 60, int(150 * fl)))
    ncol = (255, 130, 110) if thin else (110, 220, 255)
    for i, yy in enumerate((-150, -110, 110, 150)):
        sx = -290 + ((a * (60 if thin else 150) + i * 70) % 220); alp = 90 if thin else 230
        if thin and i % 2: continue
        arrow(cv, P(sx - 70, yy), P(sx, yy), ncol + (alp,), 6 * s, 16 * s)
    for i, yy in enumerate((-70, -30, 30, 70)):
        if thin and i % 2: continue
        sx = -300 + ((a * (60 if thin else 150) + i * 60) % 200); arrow(cv, P(sx - 60, yy), P(sx, yy), ncol + (170 if not thin else 80,), 5 * s, 14 * s)
    cv.tx(*P(-150, -200), 'POCO AIRE' if thin else 'AIRE FRÍO', int(26 * s), ncol, sh=(0, 0, 0, 170))

@elem
def e_thermo(cv, x, y, s, a, to=-56, **k):
    P = lambda px, py: (x + px * s, y + py * s); k_ = ease(a / 2.2); val = 20 + (to - 20) * k_
    cv.rr(*P(-34, -230), *P(34, 210), 34 * s, (240, 244, 252), OUT, 4); cv.ell(*P(-62, 150), *P(62, 274), (240, 244, 252), OUT, 4)
    cv.rr(*P(-14, 190 - (val + 60) / 80 * 370), *P(14, 230), 12 * s, (90, 190, 255), None); cv.ell(*P(-46, 162), *P(46, 254), (90, 190, 255), None)
    for t in range(-60, 21, 20): yy = 190 - (t + 60) / 80 * 370; cv.ln([P(40, yy), P(66, yy)], (255, 255, 255), 3); cv.tx(*P(100, yy), f'{t}°', int(22 * s), (255, 255, 255))
    cv.tx(*P(0, -290), f'{int(val)} °C'.replace('-', '−'), int(64 * s), (150, 220, 255), sh=(0, 0, 0, 190))
    r = random.Random(4)
    for i in range(14):
        px = r.uniform(-260, 260); py = ((r.uniform(0, 500) + a * 50) % 520) - 250; star(cv, *P(px, py), 7 * s, (210, 235, 255), 160, a)

@elem
def e_effcurve(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s); cv.rr(*P(-300, -220), *P(300, 220), 18, (10, 20, 44, 190), None)
    cv.ln([P(-250, 170), P(-250, -170)], (255, 255, 255), 3); cv.ln([P(-250, 170), P(260, 170)], (255, 255, 255), 3)
    cv.tx(*P(-250, -195), 'EFICIENCIA', int(20 * s), (255, 255, 255)); cv.tx(*P(170, 200), 'ALTURA →', int(20 * s), (255, 255, 255))
    f = lambda t: 170 - 330 * math.sin(max(0, min(1, t)) ** 0.8 * 3.14159 * 0.92) ** 1.6 * 0.95 - 10
    pts = [P(-250 + t * 500, f(t)) for t in [i / 60 for i in range(61)]]; cv.ln(pts, (255, 184, 48), 6 * s)
    k_ = ease(a / 2.4); pk = 0.55; tm = pk * k_ + 0.12 * (1 - k_) if a < 2.4 else pk; X, Y = P(-250 + tm * 500, f(tm))
    cv.ell(X - 12 * s, Y - 12 * s, X + 12 * s, Y + 12 * s, WHT, OUT, 3)
    if a > 2.4:
        dash(cv, P(-250 + pk * 500, f(pk)), P(-250 + pk * 500, 170), GR + (220,), 3, 10, a * 20); star(cv, *P(-250 + pk * 500, f(pk) - 40), 22 * s, GR, 240, a * 2); cv.tx(*P(-250 + pk * 500, f(pk) - 84), 'ALTURA IDEAL', int(26 * s), GR, sh=(0, 0, 0, 180))
    cv.tx(*P(-170, 120), 'MUY BAJO', int(18 * s), (255, 130, 110)); cv.tx(*P(205, 120), 'MUY ALTO', int(18 * s), (255, 130, 110))

# ---------------- clima ----------------
@elem
def e_storm(cv, x, y, s, a, plane=True, **k):
    P = lambda px, py: (x + px * s, y + py * s); r = random.Random(12)
    if plane:
        jet(cv, *P(-20 + math.sin(a * .8) * 20, -170 + math.sin(a * 1.3) * 8), .55 * s, a, trail=True)
    dash(cv, P(-360, -50), P(360, -50), (255, 255, 255, 200), 3, 14, a * 30); pill(cv, *P(210, -76), 'LÍMITE DE LA TROPOSFERA', GOLD, int(17 * s))
    for i in range(9):
        cx = -330 + i * 85; w = 230 + (i % 3) * 40; cy = 120 + (i % 2) * 40 - (60 if i in (3, 4) else 0)
        cloud(cv, *P(cx, cy), w * s, col=(86, 94, 118), al=250, sh=(40, 44, 60))
    for i in range(7):
        cx = -300 + i * 100; cloud(cv, *P(cx, 230 + (i % 2) * 40), 200 * s, col=(58, 64, 86), al=250, sh=(26, 30, 44))
    for i in range(34):
        px = r.uniform(-340, 340); py0 = r.uniform(140, 300); dy = ((a * 420 + r.uniform(0, 300)) % 300)
        cv.ln([P(px, py0 + dy - 20), P(px - 6, py0 + dy + 6)], (150, 200, 255, 170), 2)
    ph = (a * 1.7) % 3.0
    if ph < .35 or (1.1 < ph < 1.25):
        bx = -170 if int(a * 1.7 / 3) % 2 == 0 else 150; pts = [P(bx, 80)]
        rr_ = random.Random(int(a * 10))
        for j in range(7): pts.append(P(bx + rr_.uniform(-36, 36) * (1 if j % 2 else -1), 80 + (j + 1) * 36))
        spr(cv, glow(260 * s, (255, 250, 200), 130, 1.8), P(bx, 160)[0] - 260 * s, P(bx, 160)[1] - 260 * s); cv.ln(pts, (255, 255, 200), 7 * s); cv.ln(pts, (255, 255, 255), 3 * s)

@elem
def e_jetstream(cv, x, y, s, a, both=True, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    for i in range(7):
        yy = -150 + i * 22; pts = [P(-370 + j * 24, yy + math.sin(j * .35 + a * 1.4 + i) * 16) for j in range(32)]
        for j in range(0, 31, 2):
            ph = (j - a * 14) % 10
            if ph < 6: cv.ln([pts[j], pts[j + 1]], (130, 230, 255, 200), 4 * s)
    for i in range(3): arrow(cv, P(-330 + i * 40, -170 - i * 4), P(-250 + i * 40, -170 - i * 4), (130, 230, 255), 5, 14) if False else None
    cv.tx(*P(0, -205), 'CORRIENTE EN CHORRO →', int(26 * s), (130, 230, 255), sh=(0, 0, 0, 170))
    px = -300 + ((a * 120) % 760); jet(cv, *P(px - 60, -90), .36 * s, a, trail=True)
    for i in range(5): X, Y = P(px - 250 - i * 30, -90 + i * 6); cv.ln([(X, Y), (X - 40 * s, Y)], (255, 255, 255, 150 - i * 25), 3)
    if both:
        qx = 360 - ((a * 55) % 760); jet(cv, *P(qx, 150 + math.sin(a * 2) * 4), .36 * s, a, trail=False)
    pill(cv, *P(-150, -30), 'A FAVOR', GR, int(26 * s)); pill(cv, *P(150, 220), 'EN CONTRA', RD, int(26 * s)) if both else None

@elem
def e_atlantic(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-340, -200), *P(340, 220), 18, (14, 50, 92), (255, 255, 255, 120), 3)
    for i in range(6): cv.ln([P(-330, -150 + i * 62), P(330, -150 + i * 62)], (255, 255, 255, 14), 2)
    na = smooth([P(-340, -200), P(-210, -200), P(-190, -140), P(-250, -90), P(-230, -30), P(-290, 30), P(-340, 60)], 4); cv.poly(na, (96, 120, 84)); cv.ln(na, OUT, 3)
    eu = smooth([P(340, -200), P(150, -200), P(120, -150), P(170, -100), P(130, -40), P(190, 20), P(340, 80)], 4); cv.poly(eu, (110, 128, 88)); cv.ln(eu, OUT, 3)
    for X, Y, nm in ((-215, -70, 'NUEVA YORK'), (150, -118, 'LONDRES')): X, Y = P(X, Y); cv.ell(X - 9, Y - 9, X + 9, Y + 9, GOLD, OUT, 2.5); cv.tx(X, Y + 26 * s, nm, int(20 * s), WHT, sh=(0, 0, 0, 180))
    for k_, (col, yo, txt, direc) in enumerate(((GR, -78, 'MÁS CORTO (A FAVOR)', 1), (RD, 74, 'MÁS LARGO (EN CONTRA)', -1))):
        p0, p1 = (-215, -70), (150, -118)
        pts = [P(p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t + yo * math.sin(t * 3.14) * (1 if k_ == 0 else -1) * .9) for t in [i / 40 for i in range(41)]]
        for j in range(0, 40, 2): cv.ln([pts[j], pts[j + 1]], col + (200,), 4 * s)
        t = ((a * .22 + k_ * .5) % 1.0); idx = int(t * 40); idx = idx if direc == 1 else 40 - idx; idx = min(max(idx, 0), 40)
        X, Y = pts[idx]; jet(cv, X, Y, .17 * s, a, rot=0 if direc == 1 else math.pi, trail=False, strobe=False)
        cv.tx(*P(0, -176 if k_ == 0 else 190), txt, int(24 * s), col, sh=(0, 0, 0, 170))
    for i in range(4): cv.tx(*P(-80 + i * 55 + (a * 40) % 55, 8), '➤', int(30 * s), (130, 230, 255, 120))

@elem
def e_birds(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s); r = random.Random(21)
    cv.rr(*P(-300, -230), *P(300, 230), 18, (110, 180, 240, 90), (255, 255, 255, 140), 3)
    cv.rr(*P(-300, 140), *P(300, 230), 18, (84, 120, 64), OUT, 3); m = [P(-300, 140), P(-190, 60), P(-120, 100), P(-60, 20), P(30, 140)]; cv.poly(m, (100, 100, 116)); cv.ln(m, OUT, 3)
    for i in range(14):
        bx = (r.uniform(-300, 300) + a * 30 * (1 if i % 2 else .6)) % 600 - 300; by = r.uniform(60, 125) + math.sin(a + i) * 8; X, Y = P(bx, by); fl = math.sin(a * 9 + i) * 8 * s
        cv.ln([(X - 14 * s, Y - fl), (X, Y), (X + 14 * s, Y - fl)], (30, 30, 40), 3.5 * s)
    jet(cv, *P(0 + math.sin(a) * 10, -120), .5 * s, a, trail=True)
    dash(cv, P(-300, 10), P(300, 10), (255, 255, 255, 160), 3, 12, a * 20); pill(cv, *P(180, -14), 'ZONA DE AVES', GOLD, int(18 * s))
    cv.tx(*P(0, 200), 'A 10 000 m: CASI NINGUNA', int(24 * s), WHT, sh=(0, 0, 0, 170))

# ---------------- presión / supervivencia ----------------
@elem
def e_barometer(cv, x, y, s, a, val=.23, dur=2.8, **k):
    P = lambda px, py: (x + px * s, y + py * s); k_ = ease(a / dur); v = 1 - (1 - val) * k_
    cv.ell(*P(-190, -190), *P(190, 190), (14, 20, 36), (230, 236, 246), 8 * s)
    for i in range(61):
        t = i / 60; ang = math.radians(150 + 240 * t); col = RD if t < .3 else (AM if t < .6 else GR)
        cv.ln([P(math.cos(ang) * 150, math.sin(ang) * 150), P(math.cos(ang) * 172, math.sin(ang) * 172)], col, 4 * s)
    for i in range(11):
        t = i / 10; ang = math.radians(150 + 240 * t); X, Y = P(math.cos(ang) * 124, math.sin(ang) * 124); cv.tx(X, Y, str(int(t * 100)), int(17 * s), (220, 228, 240))
    ang = math.radians(150 + 240 * v); tip = P(math.cos(ang) * 138, math.sin(ang) * 138); cv.ln([P(0, 0), tip], (255, 90, 80), 8 * s); cv.ell(*P(-16, -16), *P(16, 16), (230, 236, 246), OUT, 3)
    cv.tx(*P(0, 78), f'{int(v * 100)} %', int(52 * s), WHT, sh=(0, 0, 0, 190)); cv.tx(*P(0, 128), 'PRESIÓN DEL AIRE', int(18 * s), (200, 214, 235))

@elem
def e_hypoxia(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s); sway = math.sin(a * 3) * 10 * min(1, a / 2)
    spr(cv, glow(300 * s, (110, 160, 255), 60, 1.8), P(0, -60)[0] - 300 * s, P(0, -60)[1] - 300 * s)
    figure(cv, *P(sway, 200), 1.15 * s, a, 'inmate', 'stand', skin=3, mood='wow' if a > 1 else 'n', uniform=(120, 140, 170), turn=0)
    for i in range(8): px = -180 + i * 52; py = ((a * 30 + i * 70) % 300) - 150; X, Y = P(px, py); cv.ell(X - 8 * s, Y - 8 * s, X + 8 * s, Y + 8 * s, None, (140, 210, 255, int(190 * (1 - min(1, a / 3)))), 2.5); cv.tx(X, Y, 'O₂', int(11 * s), (140, 210, 255, int(190 * (1 - min(1, a / 3)))))
    cv.tx(*P(0, -255), '−56 °C · SIN AIRE', int(26 * s), (190, 225, 255), sh=(0, 0, 0, 180))

@elem
def e_timer(cv, x, y, s, a, dur=3.0, **k):
    P = lambda px, py: (x + px * s, y + py * s); fr = min(1, a / dur)
    cv.ell(*P(-120, -120), *P(120, 120), (10, 16, 32), (255, 255, 255, 230), 6 * s)
    n = 90
    for i in range(int(n * fr)): ang = -math.pi / 2 + 2 * math.pi * i / n; cv.ln([P(math.cos(ang) * 96, math.sin(ang) * 96), P(math.cos(ang) * 112, math.sin(ang) * 112)], RD if fr > .6 else AM, 5 * s)
    cv.tx(*P(0, -6), '< 60 s', int(46 * s), WHT, sh=(0, 0, 0, 190)); cv.tx(*P(0, 40), 'CONSCIENCIA', int(16 * s), (255, 170, 160))

# ---------------- cabina ----------------
@elem
def e_cabin(cv, x, y, s, a, air=True, mask=0.0, press=1.0, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    if mask >= 1: mask = ease(a / 1.0)
    shell = [P(-330, -90), P(-250, -150), P(250, -150), P(330, -90), P(330, 90), P(250, 150), P(-250, 150), P(-330, 90)]
    cv.poly(smooth(shell, 6), (214, 220, 232)); cv.ln(smooth(shell, 6) + [smooth(shell, 6)[0]], OUT, 5 * s)
    cv.rr(*P(-300, -128), *P(300, 76), 26 * s, (74, 86, 120), OUT, 3.5 * s); cv.rr(*P(-300, 76), *P(300, 128), 6, (150, 130, 100), OUT, 3 * s)
    for i in range(7): cv.rr(*P(-270 + i * 82, 84), *P(-218 + i * 82, 118), 4, (120, 96, 66), OUT, 2)
    cv.rr(*P(-300, -128), *P(300, -84), 20 * s, (196, 204, 220), OUT, 3 * s)
    for i in range(6): cv.ln([P(-232 + i * 100, -126), P(-232 + i * 100, -86)], (0, 0, 0, 60), 2)
    for i in range(10):
        wx = -268 + i * 60; cv.rr(*P(wx, -64), *P(wx + 28, -22), 12 * s, mixc((120, 190, 255), (200, 230, 250), i / 10), OUT, 2.5)
    for i in range(9):
        sx = -262 + i * 62; sk = (i * 3) % 4; seatc = (50, 90, 170) if i % 3 else (170, 70, 70)
        cv.rr(*P(sx - 22, -6), *P(sx + 24, 76), 10 * s, seatc, OUT, 2.5); cv.rr(*P(sx - 26, 44), *P(sx + 28, 62), 6, shade(seatc, .85), OUT, 2)
        head(cv, *P(sx + 1, -16), .5 * s, detail.SKIN[sk], (40 + 26 * sk, 30 + 14 * sk, 24), mood='n' if mask < .6 else 'wow')
    if mask > 0:
        for i in range(9):
            sx = -262 + i * 62; my = -86 + (mask * 74) ; cv.ln([P(sx, -86), P(sx, my)], (30, 30, 36), 2.5 * s)
            cv.ell(*P(sx - 14, my - 8), *P(sx + 14, my + 14), (255, 214, 66), OUT, 2); cv.ell(*P(sx - 9, my + 12), *P(sx + 9, my + 44 + math.sin(a * 4 + i) * 4), (255, 255, 255, 220), OUT, 1.5)
    cv.poly([P(318, -60), P(350, -30), P(350, 30), P(318, 60)], (60, 70, 100)); cv.rr(*P(320, -4), *P(346, 40), 4, (30, 40, 60), None)
    head(cv, *P(334, -8), .48 * s, detail.SKIN[0], (50, 36, 28), cap=(30, 38, 70), badge=True); cv.rr(*P(326, 18), *P(344, 58), 5, (32, 46, 88), OUT, 2)
    if air:
        for i in range(26):
            t = ((a * .32 + i / 26) % 1.0); px = 250 - t * 540; py = -105 + math.sin(t * 20 + i) * 4
            col = (110, 220, 255, int(220 * min(1, t * 6, (1 - t) * 4) * press)); cv.ell(*P(px - 5, py - 5), *P(px + 5, py + 5), col)
            dy = (t * 120 % 120); X, Y = P(-250 + i * 22, -86 + dy * .75); cv.ell(X - 3.5 * s, Y - 3.5 * s, X + 3.5 * s, Y + 3.5 * s, (110, 220, 255, int(150 * press * (1 - dy / 120))))
        arrow(cv, P(240, -190), P(240, -132), (110, 220, 255), 8 * s, 22 * s); cv.tx(*P(240, -214), 'AIRE COMPRIMIDO', int(20 * s), (110, 220, 255), sh=(0, 0, 0, 180))

@elem
def e_earpop(cv, x, y, s, a, **k):
    pu = ease((a - .8) / .3)
    head(cv, x, y, 3.2 * s, detail.SKIN[0], (60, 40, 30), mood='tense' if pu < .5 else 'wow', look=0)
    if pu > 0:
        for i in range(3): r_ = (30 + i * 26 + a * 20 % 26) * s; cv.ell(x - 112 * s - r_, y + 20 * s - r_, x - 112 * s + r_, y + 20 * s + r_, None, (255, 255, 255, int(170 * (1 - i / 3))), 4)
        cv.tx(x - 190 * s, y - 70 * s, '¡POP!', int(54 * s), GOLD, sh=(0, 0, 0, 200))

@elem
def e_envelope(cv, x, y, s, a, plane=True, dur=4.0, flash=False, **k):
    P = lambda px, py: (x + px * s, y + py * s); Y0, Y1 = 220, -220
    lx = lambda t: -240 + 210 * t ** 1.5; rx = lambda t: 250 - 250 * t ** 1.7
    cv.rr(*P(-300, -260), *P(300, 260), 18, (10, 20, 44, 190), None)
    pl = [P(lx(t), Y0 + (Y1 - Y0) * t) for t in [i / 40 for i in range(41)]]; pr = [P(rx(t), Y0 + (Y1 - Y0) * t) for t in [i / 40 for i in range(41)]]
    cv.poly(pl + pr[::-1], (110, 230, 150, 90)); cv.ln(pl, (255, 130, 110), 5 * s); cv.ln(pr, (255, 130, 110), 5 * s)
    cv.tx(*P(-205, 240), 'VELOCIDAD →', int(18 * s), WHT); cv.tx(*P(-262, -240), 'ALTURA', int(18 * s), WHT)
    cv.tx(*P(-250, -35), 'CAE', int(22 * s), (255, 130, 110)); cv.tx(*P(-250, -8), 'SUSTENTACIÓN', int(14 * s), (255, 130, 110)) if False else None
    cv.tx(*P(-200, 0), 'POCA\nSUSTENTACIÓN'.split('\n')[0], int(18 * s), (255, 150, 130)); cv.tx(*P(-200, 24), 'SUSTENTACIÓN', int(14 * s), (255, 150, 130))
    cv.tx(*P(215, -10), 'MUY CERCA DEL', int(14 * s), (255, 150, 130)); cv.tx(*P(215, 14), 'SONIDO', int(18 * s), (255, 150, 130))
    t = ease(a / dur) * .96 if plane else 0; yy = Y0 + (Y1 - Y0) * t; xx = (lx(t) + rx(t)) / 2
    jet(cv, *P(xx, yy), .2 * s, a, rot=-.4 * (1 - ease((a - dur) / .5)) if a < dur + .5 else 0, trail=False)
    if flash and a > dur - .3:
        fl = .5 + .5 * math.sin(a * 14); spr(cv, glow(120 * s, (255, 60, 50), int(200 * fl), 1.8), P(xx, Y1 + 10)[0] - 120 * s, P(xx, Y1 + 10)[1] - 120 * s)
        cv.tx(*P(0, -262 + 0), '⚠ ESQUINA DEL ATAÚD ⚠', int(26 * s), (255, 90, 80, int(150 + 100 * fl)), sh=(0, 0, 0, 200))

@elem
def e_window(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-200, -300), *P(200, 200), 170 * s, (232, 234, 240), OUT, 6 * s); cv.rr(*P(-172, -272), *P(172, 172), 146 * s, (30, 44, 80), OUT, 4 * s)
    for i in range(24):
        t = i / 23; col = mixc((16, 50, 140), (130, 190, 250), t); cv.rr(*P(-172, -272 + t * 436), *P(172, -272 + (t + .05) * 436), 0, col, None)
    cv.rr(*P(-172, -272), *P(172, 172), 146 * s, None, OUT, 4 * s)
    spr(cv, glow(200 * s, (255, 244, 200), 150, 1.8), P(90, -150)[0] - 200 * s, P(90, -150)[1] - 200 * s)
    for i in range(7): cloud(cv, *P(-130 + i * 48 + ((a * 14) % 48), 100 + (i % 2) * 20), 130 * s, al=230)
    cv.poly([P(-172, 20), P(120, 40), P(172, 56), P(172, 80), P(-172, 86)], (210, 216, 228)); cv.ln([P(-172, 20), P(120, 40), P(172, 56)], OUT, 3 * s)
    cv.poly([P(-172, 100), P(172, 100), P(172, 172), P(-172, 172)], (240, 246, 255, 0)); cv.poly([P(-150, -250), P(-60, -270), P(-100, -120), P(-150, -100)], (255, 255, 255, 40))
    cv.rr(*P(-172, -272), *P(172, -272 + 60 + 20 * math.sin(a)), 20 * s, (222, 224, 232), OUT, 3 * s) if False else None
    cv.rr(*P(-260, 250), *P(260, 276), 8, (200, 190, 176), OUT, 3 * s)
    cx = 60
    cv.poly([P(cx - 56, 130), P(cx + 56, 130), P(cx + 42, 246), P(cx - 42, 246)], (246, 246, 250)); cv.ln([P(cx - 56, 130), P(cx - 42, 246), P(cx + 42, 246), P(cx + 56, 130), P(cx - 56, 130)], OUT, 3 * s)
    cv.poly([P(cx - 52, 168), P(cx + 52, 168), P(cx + 47, 196), P(cx - 47, 196)], (30, 110, 200)); cv.ell(*P(cx - 56, 122), *P(cx + 56, 140), (110, 70, 44), OUT, 2.5 * s)
    cv.ln([P(cx + 56, 150), P(cx + 92, 150), P(cx + 92, 200), P(cx + 48, 210)], OUT, 5 * s)
    for i in range(3):
        pts = [P(cx - 24 + i * 24 + math.sin(a * 2 + j * .6 + i) * 8, 114 - j * 14) for j in range(8)]; cv.ln(pts, (255, 255, 255, 120 - i * 10), 5 * s)

@elem
def e_ground(cv, x, y, s, a, **k): pass

# ---------------- escenas ----------------
def sky(alt=.8, **k): return ('sky', dict(alt=alt, **k))
SEG = [
# 0 gancho
[Sh(sky(.8, cband=1030), [I('jet', 360, 900, .86, mv=[(0, 250, 900), (6, 370, 880)], bob=(6, 1.3)), I('big', 360, 470, text='10 000 m', col=AM, size=96, t=0.3, sub='ALTURA DE CRUCERO')], ('dust',), PUSH),
 Sh(sky(.85, cband=1080), [I('thermo', 360, 880, 0.9), I('chip', 360, 470, text='−56 °C AFUERA', col=(150, 220, 255), t=0.2), I('chip', 360, 1170, text='CASI SIN AIRE', col=RD, t='aire')], ('snow',), PULL, at='cincuenta'),
 Sh(sky(.78, cband=1060), [I('jet', 360, 900, .88, mv=[(0, 330, 900), (5, 380, 880)], bob=(6, 1.3)), I('big', 360, 520, text='¿POR QUÉ', col=WHT, size=70, t=0.2), I('big', 360, 625, text='TAN ALTO?', col=AM, size=96, t=0.55)], ('dust',), PUSH, at='entonces')],
# 1 altitud / Everest
[Sh('dark', [I('atmos', 360, 850, 0.84, to=10.7, dur=4.5, mount=True), I('chip', 360, 470, text='9 000 – 12 000 m', col=AM, t='nueve')], ('dust',), PUSH),
 Sh('dark', [I('atmos', 360, 850, 0.84, frm=10.7, to=10.7, dur=.1, mount=True), I('counter', 360, 1170, 0.7, to=8848, dur=2.2, fmt='{:,}', post=' m', sub='CIMA DEL EVEREST', size=78, t='Everest'), I('label', 360, 330, text='MÁS ALTO QUE EL EVEREST', col=GR, t='Eso')], ('dust',), PULL, at='Eso')],
# 2 aire menos denso
[Sh('dark', [I('airbox', 360, 860, 0.9), I('label', 360, 330, text='RAZÓN 1 · EL AIRE', col=AM, t='primera')], ('dust',), PUSH),
 Sh('dark', [I('airbox', 360, 850, 0.9, n1=84, n2=28), I('counter', 360, 1170, 0.8, to=33, dur=1.8, fmt='{}', pre='≈ ', post=' %', sub='DE DENSIDAD A 11 000 m', size=72, t='tercio')], ('dust',), PULL, at='once')],
# 3 resistencia y combustible
[Sh('dark', [I('airflow', 360, 860, 0.9, dense=True), I('chip', 360, 470, text='ABAJO: AIRE DENSO', col=RD, t=0.3)], ('dust',), PUSH),
 Sh('dark', [I('airflow', 360, 860, 0.9, dense=False), I('chip', 360, 470, text='ARRIBA: MENOS RESISTENCIA', col=GR, t=0.3)], ('dust',), PULL, at='desliza'),
 Sh('dark', [I('fuel', 360, 860, 0.86), I('label', 360, 330, text='GASTA MUCHO MENOS', col=GR, t=0.3)], ('dust', 'sparkle'), PUSH, at='gasta')],
# 4 motores y altura ideal
[Sh('dark', [I('turbofan', 360, 850, 0.9), I('chip', 360, 470, text='MOTOR A REACCIÓN', col=AM, t='motor'), I('chip', 360, 1170, text='RINDE MEJOR CON AIRE FRÍO', col=(110, 220, 255), t='frío')], ('dust',), PUSH),
 Sh('dark', [I('turbofan', 360, 850, 0.9, thin=True), I('chip', 360, 470, text='DEMASIADO ALTO', col=RD, t=0.3), I('chip', 360, 1170, text='NO RECIBE SUFICIENTE AIRE', col=RD, t='suficiente')], ('dust',), PULL, at='Pero'),
 Sh('dark', [I('effcurve', 360, 860, 0.92), I('label', 360, 330, text='LA ALTURA IDEAL', col=GR, t=0.3)], ('dust',), PUSH, at='ideal')],
# 5 clima
[Sh(sky(.88, sheet=False, cband=1500), [I('storm', 360, 840, 0.9, plane=False), I('label', 360, 330, text='RAZÓN 2 · EL CLIMA', col=AM, t='segunda')], ('rain',), PUSH),
 Sh('dark', [I('atmos', 360, 850, 0.84, to=10.7, frm=10.7, dur=.1, tropo=True, mount=False), I('chip', 360, 470, text='TROPOSFERA: LA CAPA DEL CLIMA', col=SKYB, t='troposfera')], ('dust',), PULL, at='troposfera'),
 Sh(sky(.88, sheet=False, cband=1500), [I('storm', 360, 840, 0.9, plane=True), I('chip', 360, 470, text='POR ENCIMA DE LAS TORMENTAS', col=GR, t='encima')], ('dust',), PUSH, at='Volando')],
# 6 corrientes en chorro
[Sh('dark', [I('jetstream', 360, 860, 0.88, both=False), I('counter', 360, 1170, 0.8, to=200, dur=2.0, fmt='{}', pre='+', post=' km/h', sub='VIENTOS EN CHORRO', size=72, t='doscientos')], ('dust',), PUSH),
 Sh('dark', [I('jetstream', 360, 860, 0.88, both=True), I('label', 360, 330, text='A FAVOR O EN CONTRA', col=GOLD, t='favor')], ('dust',), PULL, at='favor')],
# 7 Nueva York - Londres y aves
[Sh('dark', [I('atlantic', 360, 860, 0.88), I('label', 360, 330, text='NUEVA YORK ⇄ LONDRES', col=AM, t=0.3)], ('dust',), PUSH),
 Sh('dark', [I('birds', 360, 860, 0.92), I('chip', 360, 470, text='MENOS OBSTÁCULOS', col=GR, t='obstáculos')], ('dust',), PULL, at='obstáculos')],
# 8 sin aire para sobrevivir
[Sh(sky(.9, cband=1200), [I('hypoxia', 360, 1010, 1.0), I('label', 360, 330, text='AHÍ NO SE SOBREVIVE', col=RD, t=0.3)], ('snow',), PUSH),
 Sh('dark', [I('barometer', 360, 860, 1.0), I('chip', 360, 470, text='MENOS DE LA CUARTA PARTE', col=RD, t='cuarta')], ('dust',), PULL, at='presión'),
 Sh('dark', [I('timer', 360, 820, 1.2, dur=3.5), I('chip', 360, 1170, text='SIN AYUDA, SEGUNDOS', col=RD, t='perderías')], ('dust',), PUSH, at='perderías')],
# 9 presurización
[Sh('dark', [I('cabin', 360, 840, 0.95, air=True), I('label', 360, 330, text='LA SOLUCIÓN: PRESURIZAR', col=GR, t='solución')], ('dust',), PUSH),
 Sh('dark', [I('cabin', 360, 840, 0.95, air=True), I('chip', 360, 470, text='AIRE EXTERIOR → COMPRIMIDO', col=(110, 220, 255), t='comprime'), I('chip', 360, 1040, text='AFUERA: PRESIÓN DE 11 000 m', col=RD, t='exterior'), I('chip', 360, 1120, text='ADENTRO: PRESIÓN DE ≈ 2 000 m', col=GR, t='dos')], ('dust',), PULL, at='comprime'),
 Sh('dark', [I('earpop', 380, 880, 1.0), I('label', 360, 330, text='POR ESO SE TAPAN LOS OÍDOS', col=GOLD, t='oídos')], ('dust',), PUSH, at='veces')],
# 10 esquina del ataúd
[Sh('dark', [I('envelope', 360, 860, 0.92, dur=3.0), I('label', 360, 330, text='¿Y MÁS ALTO?', col=AM, t=0.3)], ('dust',), PUSH),
 Sh('dark', [I('envelope', 360, 860, 0.92, dur=6.0), I('chip', 360, 470, text='AIRE FINO: HAY QUE IR RÁPIDO', col=AM, t='necesita')], ('dust',), PULL, at='necesita'),
 Sh('dark', [I('envelope', 360, 860, 0.92, dur=3.0, flash=True), I('chip', 360, 470, text='SIN PASAR LA VELOCIDAD DEL SONIDO', col=RD, t='sonido')], ('dust',), PUSH, at='sonido'),
 Sh('dark', [I('envelope', 360, 860, 0.92, dur=.1, flash=True), I('stamp', 360, 1170, text='ESQUINA DEL ATAÚD', size=38, t='esquina')], ('dust', 'scan'), PULL, at='esquina')],
# 11 máscaras y descenso
[Sh('dark', [I('cabin', 360, 860, 0.9, air=False, mask=0.0), I('cabin', 360, 860, 0.9, air=False, mask=1.0, t='máscaras'), I('chip', 360, 470, text='CAEN LAS MÁSCARAS DE OXÍGENO', col=AM, t='máscaras')], ('dust',), PUSH),
 Sh('dark', [I('atmos', 360, 850, 0.84, frm=10.7, to=3.0, dur=5.0, mount=False), I('chip', 360, 470, text='DESCIENDEN A ≈ 3 000 m', col=GR, t='descienden')], ('dust',), PULL, at='pilotos')],
# 12 cierre
[Sh(sky(.8, cband=1080), [I('jet', 360, 740, .8, mv=[(0, 330, 740), (8, 380, 725)], bob=(6, 1.3)), I('chip', 360, 930, text='MENOS AIRE', col=SKYB, t='aire'), I('chip', 360, 1010, text='MENOS GASTO', col=GR, t='gasto'), I('chip', 360, 1090, text='MEJOR CLIMA', col=TEAL, t='clima'), I('chip', 360, 1170, text='MÁS VELOCIDAD', col=AM, t='velocidad')], ('dust',), PUSH),
 Sh('dark', [I('window', 360, 800, 0.82), I('big', 360, 470, text='10 000 m', col=AM, size=70, t='Diez')], ('dust',), PULL, at='Diez')],
]

if __name__ == '__main__': run(SEG, KEYS)
