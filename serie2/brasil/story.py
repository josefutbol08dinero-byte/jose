import sys; sys.path.insert(0, '/home/user/jose/serie2')
from kit import *
import kit
_sp = importlib.util.spec_from_file_location('chapostory', '/home/user/jose/serie2/chapo/story.py'); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
import detail, rig
from detail import smooth, head, SKIN as SK
from rig import body, POSES, ROBBER, OFFICE, COP
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
I = _m.I
def Sh(bg, items, fx=(), cam=None, at=None, tr=None, shake=0.0, kick=0.0, punch=0.0):
    d = {'bg': bg, 'items': items, 'fx': fx}
    for k, v in (('cam', cam), ('at', at), ('tr', tr)):
        if v is not None: d[k] = v
    d.update(shake=shake, kick=kick, punch=punch); return d
GR = (110, 230, 150); RD = (236, 60, 54); AM = (255, 184, 48); WHT = (255, 255, 255); CASH = (214, 150, 84); TEAL = (90, 200, 210)
KEYS = {'túnel', 'ochenta', 'bóveda', 'banco', 'central', 'brasil', 'fortaleza', 'césped', 'artificial', 'tierra', 'tres', 'meses', 'cuatro', 'madera', 'luz', 'aire', 'acondicionado', 'concreto', 'acero', 'alarma', 'toneladas', 'ciento', 'sesenta', 'cinco', 'millones', 'setenta', 'dólares', 'lunes', 'agujero', 'policía', 'efectivo', 'decenas', 'nunca', 'apareció', 'robos', 'historia'}
PUSH = (1.0, 1.14, .5, .5, .5, .5); PULL = (1.14, 1.0, .5, .5, .5, .5); PANR = (1.12, 1.12, .35, .65, .5, .5); PANL = (1.12, 1.12, .65, .35, .5, .5); DOWN = (1.12, 1.12, .5, .5, .35, .65); UP = (1.12, 1.12, .5, .5, .65, .35)

def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def mixc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def strips(cv, x0, y0, x1, y1, top, bot, n=24):
    for i in range(n): cv.rr(x0, y0 + (y1 - y0) * i / n - 1, x1, y0 + (y1 - y0) * (i + 1) / n + 1, 0, mixc(top, bot, i / max(n - 1, 1)), None)
def arrow(cv, p0, p1, col, w=6, hd=18):
    cv.ln([p0, p1], col, w); ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    cv.poly([p1, (p1[0] - hd * math.cos(ang - .45), p1[1] - hd * math.sin(ang - .45)), (p1[0] - hd * math.cos(ang + .45), p1[1] - hd * math.sin(ang + .45))], col)
def pill(cv, x, y, text, col=WHT, size=24):
    wd = len(text) * size * .6 + 30; cv.rr(x - wd / 2, y - size * .8, x + wd / 2, y + size * .8, size * .8, (0, 0, 0, 170), col, 2); cv.tx(x, y, text, size, col)
def note(cv, x, y, w, ang, col=CASH):
    c, s_ = math.cos(ang), math.sin(ang); h = w * .46
    pts = [(x + (dx * c - dy * s_), y + (dx * s_ + dy * c)) for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
    cv.poly(pts, col); cv.ln(pts + [pts[0]], shade(col, .55), 1.5)
    cv.ell(x - h * .28, y - h * .28, x + h * .28, y + h * .28, shade(col, .78))
def brick(cv, x, y, w=60, col=CASH):
    h = w * .42; cv.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 3, col, OUT, 1.6); cv.rr(x - w * .08, y - h / 2, x + w * .08, y + h / 2, 0, (246, 240, 226), None); cv.ln([(x - w / 2 + 3, y - h / 2 + 4), (x + w / 2 - 3, y - h / 2 + 4)], (255, 255, 255, 70), 2)
def sack(cv, x, y, s, col=(168, 140, 96)):
    cv.ell(x - 40 * s, y - 44 * s, x + 40 * s, y + 46 * s, col, OUT, 2.5); cv.rr(x - 12 * s, y - 58 * s, x + 12 * s, y - 40 * s, 4, shade(col, .72), OUT, 2); cv.tx(x, y + 6 * s, 'R$', int(24 * s), (70, 50, 30))

# ---------------- fondos y partículas ----------------
def bg_earth(cv, lt, pan=0, **k):
    strips(cv, -5, -5, 725, 1290, (40, 28, 20), (22, 15, 11), 40); r = random.Random(3)
    for i in range(70):
        x = (r.uniform(0, 760) - pan * .3) % 760 - 20; y = r.uniform(0, 1280); w = r.uniform(10, 40); cv.ell(x, y, x + w, y + w * .6, (70 + r.randint(0, 30), 52 + r.randint(0, 20), 38, 120))
    for i in range(8):
        y = 120 + i * 150; cv.ln([(x_, y + math.sin(x_ * .02 + i) * 12) for x_ in range(-20, 760, 40)], (0, 0, 0, 50), 3)
def bg_steel(cv, lt, pan=0, **k):
    strips(cv, -5, -5, 725, 1290, (60, 66, 78), (26, 30, 38), 40)
    for i in range(9):
        x = 40 + i * 80 - (pan * .2) % 80; cv.ln([(x, 0), (x, 1280)], (0, 0, 0, 40), 3)
        for j in range(16): cv.ell(x + 8, j * 80 + 30, x + 16, j * 80 + 38, (150, 156, 170, 120))
    spr(cv, glow(420, (255, 230, 170), 60, 2.0), 360 - 420, 300 - 420)
kit.BG['earth'] = bg_earth; kit.BG['steel'] = bg_steel

def fx_debris(cv, lt, **k):
    r = random.Random(17)
    for i in range(46):
        x = r.uniform(0, 720); sp = r.uniform(120, 320); y = (r.uniform(0, 1300) + lt * sp) % 1300; w = r.uniform(3, 9)
        cv.ell(x, y, x + w, y + w, (120, 90, 60, 200))
def fx_notes(cv, lt, **k):
    r = random.Random(23)
    for i in range(34):
        x = r.uniform(-40, 760) + math.sin(lt * 1.5 + i) * 40; sp = r.uniform(90, 200); y = (r.uniform(0, 1400) + lt * sp) % 1400 - 80
        note(cv, x, y, r.uniform(44, 70) * (.7 + .3 * abs(math.cos(lt * 3 + i))), lt * r.uniform(-2, 2) + i)
def fx_siren(cv, lt, **k):
    ph = int(lt * 5) % 2; col = (255, 40, 40) if ph == 0 else (40, 90, 255)
    spr(cv, glow(560, col, 70, 1.8), (-160 if ph == 0 else 880) - 560, 380 - 560)
def fx_sparks(cv, lt, **k): pass
kit.FX.update(debris=fx_debris, notes=fx_notes, siren=fx_siren)

# ---------------- el corte: casa, calle, banco, túnel ----------------
@elem
def e_section(cv, x, y, s, a, prog=1.0, grow=0.0, ann=False, digger=True, tag=True, **k):
    P = lambda px, py: (x + (px - 360) * s, y + (py - 640) * s); G = 700
    pr = prog if not grow else min(1.0, prog + (1 - prog) * ease(a / grow))
    # calle y edificios
    hb = [P(30, 520), P(250, 520), P(250, G), P(30, G)]; cv.poly(hb, (206, 190, 160)); cv.ln(hb + [hb[0]], OUT, 3)
    cv.poly([P(16, 524), P(140, 470), P(264, 524)], (110, 60, 50)); cv.ln([P(16, 524), P(140, 470), P(264, 524)], OUT, 3)
    cv.rr(*P(60, 610), *P(160, G), 3, (120, 110, 100), OUT, 2.5)
    for i in range(6): cv.ln([P(62, 618 + i * 14), P(158, 618 + i * 14)], (0, 0, 0, 60), 2)
    cv.rr(*P(180, 590), *P(230, 640), 3, (255, 214, 120, 220), OUT, 2)
    if tag:
        cv.rr(*P(46, 538), *P(234, 576), 6, (40, 140, 70), OUT, 2.5); cv.tx(*P(140, 557), 'GRAMA SINTÉTICA', int(17 * s), WHT)
    bk = [P(440, 330), P(705, 330), P(705, G), P(440, G)]; cv.poly(bk, (90, 104, 128)); cv.ln(bk + [bk[0]], OUT, 3)
    for i in range(5):
        for j in range(6): cv.rr(*P(458 + i * 50, 352 + j * 44), *P(488 + i * 50, 380 + j * 44), 2, (255, 214, 120, 200) if (i + j) % 3 else (30, 40, 60), None)
    cv.rr(*P(450, 620), *P(695, 650), 3, (220, 224, 234), OUT, 2.5); cv.tx(*P(572, 635), 'BANCO CENTRAL', int(18 * s), (30, 50, 90))
    for i in range(5): cv.rr(*P(460 + i * 50, 652), *P(472 + i * 50, G), 2, (200, 206, 220), OUT, 1.5)
    cv.rr(*P(0, G - 6), *P(720, G + 10), 0, (50, 52, 60), None)
    for i in range(6): cv.rr(*P(270 + i * 30 - (a * 60 % 30), G - 3), *P(284 + i * 30 - (a * 60 % 30), G), 0, (230, 220, 120), None)
    cx = 250 + (a * 120) % 260 - 40
    cv.rr(*P(cx, G - 34), *P(cx + 80, G - 10), 8, (200, 50, 50), OUT, 2); cv.rr(*P(cx + 14, G - 50), *P(cx + 60, G - 32), 6, (170, 40, 40), OUT, 2)
    for wx in (cx + 16, cx + 64): cv.ell(*P(wx - 9, G - 18), *P(wx + 9, G), (20, 20, 24), OUT, 1.5)
    # subsuelo
    strips(cv, *P(0, G + 10), *P(720, 1300), (96, 70, 48), (44, 30, 22), 20)
    r = random.Random(8)
    for i in range(60): px, py = r.uniform(0, 720), r.uniform(G + 30, 1280); w = r.uniform(6, 22); cv.ell(*P(px, py), *P(px + w, py + w * .6), (120, 96, 70, 150))
    for i in range(4): cv.ln([P(px_, G + 80 + i * 110 + math.sin(px_ * .02 + i) * 10) for px_ in range(0, 740, 40)], (0, 0, 0, 50), 3)
    cv.rr(*P(0, G + 36), *P(720, G + 52), 6, (130, 136, 150), OUT, 2)
    # bóveda
    vb = [P(470, 820), P(690, 820), P(690, 990), P(470, 990)]; cv.poly(vb, (150, 154, 166)); cv.ln(vb + [vb[0]], OUT, 3); cv.rr(*P(486, 836), *P(674, 974), 4, (40, 44, 56), None)
    for i in range(3):
        for j in range(4): brick(cv, *P(512 + j * 44, 870 + i * 34), 36 * s)
    cv.tx(*P(580, 806), 'BÓVEDA', int(20 * s), (255, 214, 120), sh=(0, 0, 0, 180))
    # túnel
    tx0, tx1 = 130, 575; xe = tx0 + (tx1 - tx0) * pr; ty0, ty1 = 1010, 1052
    cv.rr(*P(118, G + 2), *P(148, ty1), 0, (26, 18, 12), None)
    if pr > 0:
        cv.rr(*P(118, ty0), *P(xe, ty1), 0, (26, 18, 12), None); cv.ln([P(118, ty0), P(xe, ty0)], (140, 100, 60), 3 * s)
        for px in range(150, int(xe), 28): cv.ln([P(px, ty0), P(px, ty1)], (150, 100, 56), 3 * s)
        for i, px in enumerate(range(170, int(xe), 56)): X, Y = P(px, ty0 + 8); spr(cv, glow(26 * s, (255, 220, 150), 180 + int(40 * math.sin(a * 6 + i)), 1.8), X - 26 * s, Y - 26 * s)
    if pr >= .999:
        cv.rr(*P(560, 990), *P(590, ty1), 0, (26, 18, 12), None); cv.ell(*P(552, 982), *P(598, 998), (255, 220, 120, 200))
    elif digger:
        body(cv, *P(xe - 40, ty1 - 2), .2 * s, POSES['crawl'](a), face=1, a=a, **ROBBER)
        for i in range(6): t = (a * 2 + i / 6) % 1; X, Y = P(xe + 4 + t * 10, ty0 + 10 + t * 30); cv.ell(X - 3, Y - 3, X + 3, Y + 3, (170, 120, 70, int(220 * (1 - t))))
    if ann:
        arrow(cv, P(300, 1100), P(130, 1100), AM, 4 * s, 14 * s); arrow(cv, P(400, 1100), P(575, 1100), AM, 4 * s, 14 * s); pill(cv, *P(350, 1100), '≈ 78 m', AM, int(24 * s))
        arrow(cv, P(82, 820), P(82, G + 14), (130, 220, 255), 4 * s, 14 * s); arrow(cv, P(82, 900), P(82, ty1), (130, 220, 255), 4 * s, 14 * s); pill(cv, *P(82, 860), '≈ 4 m', (130, 220, 255), int(20 * s))

@elem
def e_brazil(cv, x, y, s, a, **k):
    B = [(.18, .12), (.32, .05), (.45, .1), (.55, .06), (.68, .12), (.8, .2), (.95, .3), (.92, .42), (.82, .55), (.75, .72), (.62, .82), (.52, .95), (.45, .88), (.48, .75), (.38, .65), (.3, .55), (.15, .5), (.05, .4), (.08, .25)]
    P = lambda u, v: (x + (u - .5) * 560 * s, y + (v - .5) * 600 * s); pts = smooth([P(u, v) for u, v in B], 6)
    spr(cv, glow(380 * s, (60, 200, 120), 70, 2.0), x - 380 * s, y - 380 * s)
    cv.poly([(px + 10 * s, py + 14 * s) for px, py in pts], (0, 0, 0, 90)); cv.poly(pts, (40, 150, 80)); cv.ln(pts + [pts[0]], (255, 214, 60), 5 * s)
    for i in range(6): cv.ln([P(.1 + i * .14, .2), P(.05 + i * .14, .8)], (255, 255, 255, 14), 2)
    fx_, fy_ = P(.86, .22); pul = (a * 1.4) % 1
    for k_ in range(2): rr_ = (20 + (pul + k_ * .5) % 1 * 70) * s; cv.ell(fx_ - rr_, fy_ - rr_, fx_ + rr_, fy_ + rr_, None, (255, 80, 60, int(220 * (1 - (pul + k_ * .5) % 1))), 4)
    drop = max(0, 1 - ease(a / .6)) * 120 * s
    cv.ell(fx_ - 16 * s, fy_ - 60 * s - drop, fx_ + 16 * s, fy_ - 28 * s - drop, RD, OUT, 3); cv.poly([(fx_ - 13 * s, fy_ - 40 * s - drop), (fx_, fy_ - drop), (fx_ + 13 * s, fy_ - 40 * s - drop)], RD); cv.ell(fx_ - 6 * s, fy_ - 50 * s - drop, fx_ + 6 * s, fy_ - 38 * s - drop, WHT)
    cv.tx(fx_ - 120 * s, fy_ + 6 * s, 'FORTALEZA', int(28 * s), WHT, sh=(0, 0, 0, 200))

@elem
def e_house(cv, x, y, s, a, open_=0.6, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-330, -20), *P(330, 30), 0, (70, 70, 78), None)
    hb = [P(-270, -330), P(270, -330), P(270, 0), P(-270, 0)]; cv.poly(hb, (216, 200, 170)); cv.ln(hb + [hb[0]], OUT, 4)
    for i in range(10): cv.ln([P(-270, -320 + i * 32), P(270, -320 + i * 32)], (0, 0, 0, 18), 2)
    cv.poly([P(-300, -320), P(0, -420), P(300, -320)], (120, 64, 52)); cv.ln([P(-300, -320), P(0, -420), P(300, -320)], OUT, 4)
    cv.rr(*P(-220, -190), *P(60, 0), 4, (60, 50, 40), OUT, 3); spr(cv, glow(170 * s, (255, 210, 140), 150, 1.8), P(-80, -60)[0] - 170 * s, P(-80, -60)[1] - 170 * s)
    oh = 190 * (1 - open_)
    cv.rr(*P(-220, -190), *P(60, -190 + oh), 3, (150, 150, 158), OUT, 3)
    for i in range(int(oh / 14)): cv.ln([P(-218, -184 + i * 14), P(58, -184 + i * 14)], (0, 0, 0, 60), 2)
    for i in range(4):
        sx = -180 + i * 62; sack(cv, *P(sx, -36), .62 * s, (150, 120, 84))
    cv.rr(*P(110, -170), *P(220, 0), 4, (110, 70, 48), OUT, 3); cv.ell(*P(196, -90), *P(208, -78), GOLD)
    cv.rr(*P(110, -280), *P(220, -200), 4, (255, 214, 120, 220), OUT, 3); cv.ln([P(165, -280), P(165, -200)], OUT, 2)
    fl = .85 + .15 * math.sin(a * 13) * (1 if int(a * 3) % 5 == 0 else 0)
    cv.rr(*P(-250, -300), *P(80, -222), 8, (36, 130, 64), OUT, 4); spr(cv, glow(200 * s, (80, 255, 140), int(70 * fl), 1.8), P(-85, -262)[0] - 200 * s, P(-85, -262)[1] - 200 * s)
    cv.tx(*P(-85, -272), 'GRAMA', int(32 * s), (255, 255, 255, int(255 * fl))); cv.tx(*P(-85, -240), 'SINTÉTICA', int(26 * s), (220, 255, 220, int(255 * fl)))
    for i in range(20): gx = -246 + i * 16.5; cv.poly([P(gx, -222), P(gx + 5, -236), P(gx + 9, -222)], (90, 220, 110))

@elem
def e_van(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.ell(*P(-170, -10), *P(170, 14), (0, 0, 0, 110))
    v = [P(-160, -10), P(-160, -150), P(60, -150), P(110, -100), P(160, -86), P(160, -10)]; cv.poly(v, (236, 238, 244)); cv.ln(v + [v[0]], OUT, 3.5)
    cv.poly([P(66, -142), P(104, -100), P(66, -100)], (60, 90, 130)); cv.rr(*P(-140, -120), *P(40, -60), 6, (60, 150, 80), OUT, 2); cv.tx(*P(-50, -90), 'GRAMA', int(20 * s), WHT)
    for wx in (-100, 100): cv.ell(*P(wx - 30, -40), *P(wx + 30, 20), (26, 26, 30), OUT, 3); cv.ell(*P(wx - 12, -22), *P(wx + 12, 2), (150, 156, 170))

# ---------------- dentro del túnel ----------------
@elem
def e_digface(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-400, 60), *P(400, 400), 0, (34, 24, 18), None)
    wall = smooth([P(520, -500), P(440, -380), P(470, -200), P(430, -40), P(470, 120), P(420, 300), P(520, 400)], 5) + [P(700, 400), P(700, -500)]
    cv.poly(wall, (92, 66, 44)); cv.ln(wall[:-2], (40, 28, 20), 4)
    r = random.Random(4)
    for i in range(30): px, py = r.uniform(440, 640), r.uniform(-480, 380); w = r.uniform(8, 26); cv.ell(*P(px, py), *P(px + w, py + w * .6), (120, 90, 60, 180))
    for xx in (-360, 120):
        cv.rr(*P(xx, -470), *P(xx + 34, 70), 3, (130, 88, 50), OUT, 3)
    cv.rr(*P(-380, -500), *P(420, -460), 3, (130, 88, 50), OUT, 3)
    for i, bx in enumerate((-250, 0, 250)):
        cv.ln([P(bx, -460), P(bx, -420)], (20, 20, 20), 2); spr(cv, glow(110 * s, (255, 220, 150), 170 + int(30 * math.sin(a * 7 + i)), 1.8), P(bx, -404)[0] - 110 * s, P(bx, -404)[1] - 110 * s); cv.ell(*P(bx - 10, -420), *P(bx + 10, -396), (255, 240, 190), OUT, 1.5)
    cv.rr(*P(-300, -10), *P(-200, 70), 8, (90, 96, 110), OUT, 3); cv.ell(*P(-300, -22), *P(-200, 2), (60, 44, 30), OUT, 2.5)
    body(cv, *P(-140, 70), 1.05 * s, POSES['shovel'](a + .4), face=1, a=a, prop='shovel', skin=2, hair=(30, 24, 20), mood='tense', **dict(ROBBER, shirt=(80, 60, 50)))
    body(cv, *P(250, 70), 1.15 * s, POSES['dig'](a), face=1, a=a, prop='pick', mood='tense', skin=1, beam=8, **ROBBER)
    c = (a * .95) % 1.0
    if .5 < c < .9:
        t = (c - .5) / .4
        for i in range(12):
            ang = -2.6 + i * .32; d = 40 + t * 180; X, Y = P(430 + math.cos(ang) * d, -60 + math.sin(ang) * d + t * t * 160)
            cv.ell(X - 6 * s, Y - 6 * s, X + 6 * s, Y + 6 * s, (150, 110, 70, int(240 * (1 - t))))

@elem
def e_tunnelpov(cv, x, y, s, a, speed=0.9, **k):
    VX, VY = x, y; fr = (a * speed) % 1.0
    cv.rr(0, 0, 720, 1300, 0, (8, 6, 5), None)
    for i in range(11, -1, -1):
        d = i + 1 - fr; f = 1 / (1 + d * .55); hw, hh = 300 * f * s, 330 * f * s; cy = VY + 60 * f
        dark = max(0.0, min(1.0, 1 - d / 11)); wcol = mixc((14, 10, 8), (92, 66, 44), dark)
        if i < 11:
            d2 = d + 1; f2 = 1 / (1 + d2 * .55); hw2, hh2 = 300 * f2 * s, 330 * f2 * s; cy2 = VY + 60 * f2
            cv.poly([(VX - hw, cy - hh), (VX - hw2, cy2 - hh2), (VX - hw2, cy2 + hh2), (VX - hw, cy + hh)], wcol)
            cv.poly([(VX + hw, cy - hh), (VX + hw2, cy2 - hh2), (VX + hw2, cy2 + hh2), (VX + hw, cy + hh)], shade(wcol, .85))
            cv.poly([(VX - hw, cy - hh), (VX + hw, cy - hh), (VX + hw2, cy2 - hh2), (VX - hw2, cy2 - hh2)], shade(wcol, .7))
            cv.poly([(VX - hw, cy + hh), (VX + hw, cy + hh), (VX + hw2, cy2 + hh2), (VX - hw2, cy2 + hh2)], shade(wcol, 1.15))
            cv.ln([(VX + hw * .6, cy - hh + 14 * f), (VX + hw2 * .6, cy2 - hh2 + 14 * f2)], mixc((10, 10, 10), (170, 176, 190), dark), max(2, 22 * f * s))
        wd = mixc((30, 20, 12), (150, 100, 56), dark); t_ = max(3, 26 * f * s)
        cv.rr(VX - hw, cy - hh, VX - hw + t_, cy + hh, 0, wd, None); cv.rr(VX + hw - t_, cy - hh, VX + hw, cy + hh, 0, wd, None); cv.rr(VX - hw, cy - hh, VX + hw, cy - hh + t_, 0, wd, None)
        if i % 2 == 0:
            bx, by = VX - hw * .3, cy - hh + t_ + 20 * f; spr(cv, glow(130 * f * s, (255, 220, 150), int(220 * dark + 30), 1.8), bx - 130 * f * s, by - 130 * f * s); cv.ell(bx - 7 * f * s, by - 9 * f * s, bx + 7 * f * s, by + 9 * f * s, (255, 244, 200))
    dd = 3.2 + (a * .25) % 1.5; f = 1 / (1 + dd * .55); body(cv, VX + 20 * f, VY + 60 * f + 330 * f * s, 1.5 * f * s, POSES['crawl'](a), face=1, a=a, beam=20, **ROBBER)
    cv.rr(VX + 100 * s, VY - 290 * s, VX + 220 * s, VY - 210 * s, 6, (200, 206, 220), OUT, 2.5)
    for i in range(5): cv.ln([(VX + 110 * s, VY - 280 * s + i * 14 * s), (VX + 210 * s, VY - 280 * s + i * 14 * s)], (90, 96, 110), 2)
    for i in range(4): t = (a * 1.5 + i / 4) % 1; cv.ln([(VX + 160 * s - 20 + i * 12, VY - 205 * s + t * 60), (VX + 160 * s - 26 + i * 12, VY - 190 * s + t * 60)], (150, 220, 255, int(200 * (1 - t))), 3)

@elem
def e_drill(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s); SY = -320
    cv.rr(*P(-420, SY - 240), *P(420, SY), 0, (150, 152, 160), None)
    r = random.Random(2)
    for i in range(80): px, py = r.uniform(-400, 400), r.uniform(SY - 230, SY - 10); cv.ell(*P(px, py), *P(px + 5, py + 5), (110, 112, 120, 200))
    for i in range(9): cv.ell(*P(-380 + i * 95, SY - 70), *P(-356 + i * 95, SY - 46), (130, 80, 50), OUT, 2.5)
    for i in range(9): cv.ell(*P(-334 + i * 95, SY - 170), *P(-310 + i * 95, SY - 146), (130, 80, 50), OUT, 2.5)
    cv.ln([P(-420, SY), P(420, SY)], OUT, 4)
    cv.tx(*P(-250, SY - 205), 'CONCRETO + ACERO', int(24 * s), (40, 40, 50))
    dep = min(1, a / 5.0)
    cv.poly([P(-30, SY), P(30, SY), P(18, SY - 40 - 150 * dep), P(-18, SY - 40 - 150 * dep)], (30, 26, 24))
    for i in range(6):
        ln_ = 40 + 120 * dep + i * 10; ang = -math.pi / 2 + (i - 2.5) * .5; cv.ln([P(0, SY), P(math.cos(ang) * ln_ * .9, SY + math.sin(ang) * ln_ * .4)], (40, 40, 44), 3 * s)
    body(cv, *P(-6, 250), 1.4 * s, POSES['drillup'](a), face=1, a=a, prop='drill', mood='tense', beam=-60, **ROBBER)
    r2 = random.Random(int(a * 30))
    for i in range(22):
        ang = r2.uniform(.2, math.pi - .2); d = r2.uniform(30, 200); X, Y = P(0, SY + 6)
        cv.ln([(X, Y), (X + math.cos(ang) * d * s, Y + math.sin(ang) * d * s)], (255, 220 - r2.randint(0, 80), 80, 230), 3)
    spr(cv, glow(170 * s, (255, 210, 120), 230, 1.6), P(0, SY)[0] - 170 * s, P(0, SY)[1] - 170 * s)

@elem
def e_alarm(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-140, -160), *P(140, 120), 20, (60, 64, 76), OUT, 4); cv.ell(*P(-110, -130), *P(110, 90), (200, 40, 40), OUT, 5); cv.ell(*P(-60, -80), *P(60, 40), (150, 30, 30), OUT, 3)
    cv.ell(*P(-16, -36), *P(16, -4), (60, 20, 20))
    sx = math.sin(a * 2.4) * 160; cv.poly([P(-260, 230), P(-260 + sx - 40, 470), P(-260 + sx + 40, 470)], (255, 40, 40, 40))
    cv.rr(*P(-290, 210), *P(-230, 250), 8, (230, 232, 240), OUT, 3); cv.ell(*P(-268, 220), *P(-252, 236), (255, 60, 60, 120))
    k_ = ease((a - .3) / .3)
    if k_ > 0:
        cv.ln([P(-170 * k_, -190 * k_), P(170 * k_, 150 * k_)], RD, 22 * s); cv.ln([P(170 * k_, -190 * k_), P(-170 * k_, 150 * k_)], RD, 22 * s)
    cv.tx(*P(0, 300), 'SILENCIO', int(46 * s), WHT, sh=(0, 0, 0, 200))

# ---------------- bóveda ----------------
@elem
def e_vault(cv, x, y, s, a, empty=False, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    for row in range(3):
        sy = -330 + row * 150; cv.rr(*P(-340, sy + 40), *P(340, sy + 54), 3, (110, 116, 130), OUT, 2.5)
        if not empty:
            for col in range(9):
                for lay in range(2): brick(cv, *P(-300 + col * 74, sy + 26 - lay * 26), 66 * s)
    cv.rr(*P(-400, 150), *P(400, 500), 0, (70, 74, 86), None); cv.ln([P(-400, 150), P(400, 150)], (160, 166, 180), 4)
    for i in range(9): cv.ln([P(-400 + i * 100, 150), P(-460 + i * 120, 500)], (0, 0, 0, 40), 2)
    cv.ell(*P(-110, 170), *P(110, 240), (8, 6, 6), OUT, 3)
    for i in range(10): ang = i / 10 * 6.28; cv.poly([P(math.cos(ang) * 110, 205 + math.sin(ang) * 35), P(math.cos(ang + .3) * 132, 205 + math.sin(ang + .3) * 44), P(math.cos(ang + .6) * 108, 205 + math.sin(ang + .6) * 34)], (110, 112, 120))
    spr(cv, glow(140 * s, (255, 220, 150), 120, 1.8), P(0, 205)[0] - 140 * s, P(0, 205)[1] - 140 * s)
    body(cv, *P(0, 330), 1.05 * s, POSES['pass_'](a), face=-1, a=a, mood='n', skin=2, **ROBBER)
    cv.rr(*P(-400, 222), *P(400, 500), 0, (70, 74, 86), None); cv.ell(*P(-112, 186), *P(112, 226), (8, 6, 6))
    u = (math.sin(a * 3.2) + 1) / 2; sack(cv, *P(-40, 40 - 120 * u), 1.0 * s)
    body(cv, *P(-260 + (a * 40) % 60, 360), 1.0 * s, POSES['carry'](a), face=1, a=a, prop='bag', **ROBBER)
    body(cv, *P(250, 360), 1.0 * s, POSES['hands'](a), face=-1, a=a, prop=None, skin=3, **dict(ROBBER, shirt=(90, 50, 50)))
    for i in range(3): sack(cv, *P(170 + i * 50, 330 - (i % 2) * 30), .8 * s)

@elem
def e_cashpile(cv, x, y, s, a, dur=2.5, **k):
    n = int(min(1, a / dur) * 36)
    for i in range(n):
        row = 0; idx = i; w = 8
        while idx >= w: idx -= w; row += 1; w -= 1
        bx = x + (idx - (w - 1) / 2) * 70 * s; by = y - row * 30 * s - (max(0, 1 - (a * 12 - i * .33)) * 80 * s)
        brick(cv, bx, by, 66 * s)

@elem
def e_vdoor(cv, x, y, s, a, t_open=1.2, **k):
    P = lambda px, py: (x + px * s, y + py * s); o = ease((a - t_open) / 1.0)
    cv.rr(*P(-300, -300), *P(300, 300), 24, (100, 106, 120), OUT, 5)
    cv.ell(*P(-250, -250), *P(250, 250), (20, 18, 16), OUT, 4)
    if o > 0:
        spr(cv, glow(260 * s, (255, 220, 150), int(200 * o), 1.6), x - 260 * s, y - 260 * s)
        cv.ell(*P(-120, 80), *P(120, 150), (6, 4, 4), OUT, 3); cv.tx(*P(0, -20), '?', int(80 * s * o), (255, 230, 170))
    w = math.cos(o * 1.35); cx = -250 * (1 - w)
    cv.ell(*P(cx - 250 * w, -250), *P(cx + 250 * w, 250), (176, 182, 196), OUT, 5)
    if w > .2:
        cv.ell(*P(cx - 190 * w, -190), *P(cx + 190 * w, 190), (150, 156, 170), OUT, 3)
        for i in range(12): ang = i / 12 * 6.28; cv.ell(*P(cx + math.cos(ang) * 220 * w - 9, math.sin(ang) * 220 - 9), *P(cx + math.cos(ang) * 220 * w + 9, math.sin(ang) * 220 + 9), (110, 116, 130), OUT, 1.5)
        rot = a * 4 if a < t_open else t_open * 4
        for i in range(3): ang = rot + i * 2.09; cv.ln([P(cx, 0), P(cx + math.cos(ang) * 110 * w, math.sin(ang) * 110)], (60, 64, 76), 14 * s)
        cv.ell(*P(cx - 30 * w, -30), *P(cx + 30 * w, 30), (200, 206, 220), OUT, 3)

@elem
def e_hole(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-420, -60), *P(420, 400), 0, (140, 144, 156), None)
    for i in range(12): cv.ln([P(-420 + i * 80, -60), P(-700 + i * 130, 400)], (0, 0, 0, 40), 2)
    for i in range(6): cv.ln([P(-420, -60 + i * i * 14), P(420, -60 + i * i * 14)], (0, 0, 0, 36), 2)
    hp = smooth([P(-170, 40), P(-60, -10), P(80, 0), P(190, 50), P(150, 130), P(0, 160), P(-150, 130)], 5)
    cv.poly([(px + 6, py + 10) for px, py in hp], (60, 60, 66)); cv.poly(hp, (6, 4, 4)); cv.ln(hp + [hp[0]], OUT, 4)
    for i in range(8): ang = i / 8 * 6.28; px, py = math.cos(ang) * 175, 75 + math.sin(ang) * 75; cv.ln([P(px, py), P(px * .8, py - 30)], (130, 80, 50), 5 * s)
    r = random.Random(5)
    for i in range(30):
        px, py = r.uniform(-260, 260), r.uniform(-40, 300)
        if abs(px) < 190 and -10 < py < 160: continue
        w = r.uniform(8, 24); cv.poly([P(px, py), P(px + w, py + 3), P(px + w * .6, py + w * .7)], (110, 112, 120))

@elem
def e_carrier(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.ell(*P(-360, -10), *P(320, 16), (0, 0, 0, 110))
    cv.rr(*P(-360, -60), *P(220, -40), 3, (70, 74, 86), OUT, 3); cv.rr(*P(-360, -190), *P(220, -176), 3, (70, 74, 86), OUT, 3)
    for px in (-350, -60, 210): cv.rr(*P(px, -190), *P(px + 10, -40), 2, (70, 74, 86), OUT, 2)
    cols = [(200, 50, 50), (40, 100, 200), (230, 230, 236), (40, 40, 46), (240, 180, 40), (60, 150, 90)]
    for row, yy in enumerate((-62, -192)):
        for i in range(3):
            cx = -300 + i * 180; c = cols[row * 3 + i]; cv.rr(*P(cx, yy - 44), *P(cx + 150, yy - 8), 12, c, OUT, 2.5); cv.rr(*P(cx + 30, yy - 70), *P(cx + 110, yy - 40), 12, shade(c, .85), OUT, 2.5); cv.rr(*P(cx + 40, yy - 64), *P(cx + 100, yy - 44), 4, (120, 170, 220), None)
            for wx in (cx + 32, cx + 118): cv.ell(*P(wx - 15, yy - 22), *P(wx + 15, yy + 8), (20, 20, 24), OUT, 2)
    cv.rr(*P(230, -170), *P(350, -30), 12, (220, 120, 40), OUT, 3.5); cv.rr(*P(280, -156), *P(338, -100), 6, (120, 170, 220), OUT, 2)
    for wx in (-300, -200, 100, 300): cv.ell(*P(wx - 30, -50), *P(wx + 30, 10), (20, 20, 24), OUT, 3); cv.ell(*P(wx - 11, -31), *P(wx + 11, -9), (150, 156, 170))
    cv.rr(*P(-120, -330), *P(120, -250), 10, (0, 0, 0, 170), (255, 214, 60), 3); cv.tx(*P(0, -290), 'PAGADOS EN EFECTIVO', int(18 * s), (255, 214, 60))

@elem
def e_police(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s); ph = int(a * 6) % 2
    cv.ell(*P(-190, -8), *P(190, 16), (0, 0, 0, 110))
    b = [P(-180, -20), P(-180, -80), P(-90, -90), P(-40, -140), P(90, -140), P(130, -90), P(180, -80), P(180, -20)]; cv.poly(b, (240, 242, 248)); cv.ln(b + [b[0]], OUT, 3.5)
    cv.rr(*P(-180, -70), *P(180, -40), 0, (30, 40, 80), None); cv.tx(*P(0, -55), 'POLÍCIA', int(22 * s), WHT)
    cv.poly([P(-30, -132), P(80, -132), P(112, -92), P(-74, -92)], (110, 160, 210)); cv.ln([P(25, -132), P(25, -92)], OUT, 3)
    cv.rr(*P(-30, -160), *P(80, -140), 6, (40, 40, 46), OUT, 2)
    for i, c in enumerate(((255, 40, 40), (40, 90, 255))):
        on = (i == ph); lx = -14 + i * 58; cv.rr(*P(lx, -162), *P(lx + 40, -146), 5, c if on else shade(c, .4), OUT, 1.5)
        if on: spr(cv, glow(150 * s, c, 230, 1.6), P(lx + 20, -154)[0] - 150 * s, P(lx + 20, -154)[1] - 150 * s)
    for wx in (-110, 110): cv.ell(*P(wx - 34, -54), *P(wx + 34, 14), (20, 20, 24), OUT, 3); cv.ell(*P(wx - 13, -33), *P(wx + 13, -7), (150, 156, 170))

@elem
def e_lineup(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-360, -460), *P(360, 60), 0, (190, 196, 206), None)
    for i in range(9): yy = 40 - i * 55; cv.ln([P(-360, yy), P(360, yy)], (60, 70, 90, 150), 2); cv.tx(*P(-330, yy - 12), f'{1.0 + i * .1:.1f}'.replace('.', ','), int(16 * s), (40, 50, 70))
    cfg = [(-240, 1, 0, (70, 80, 96)), (-80, -1, 2, (90, 60, 50)), (80, 1, 3, (50, 70, 60)), (240, -1, 1, (60, 60, 70))]
    for i, (px, fc, sk, sh_) in enumerate(cfg):
        body(cv, *P(px, 50), .95 * s, POSES['stand'](a + i), face=fc, a=a + i, skin=sk, shirt=sh_, pants=(40, 44, 54), mood='tense', hair=(30 + i * 20, 24 + i * 10, 20))
        cv.rr(*P(px - 34, -150), *P(px + 34, -110), 4, (20, 20, 24), WHT, 2); cv.tx(*P(px, -130), str(i + 1), int(22 * s), WHT)

@elem
def e_vanish(cv, x, y, s, a, **k):
    for i in range(7):
        ang = i / 7 * 6.28 + a * .9; d = (180 - min(170, a * 70)) * s * (1 + .15 * math.sin(i)); sc = max(.05, 1 - a / 2.6) * s
        sack(cv, x + math.cos(ang) * d, y + math.sin(ang) * d * .7, sc * .9)
    spr(cv, glow(300 * s, (40, 30, 80), 200, 1.6), x - 300 * s, y - 300 * s)
    if a > 1.6: cv.tx(x, y + math.sin(a * 3) * 8, '?', int(220 * s * min(1, (a - 1.6) / .4)), (255, 255, 255, 230), sh=(0, 0, 0, 200))

@elem
def e_shadow(cv, x, y, s, a, w=120, **k): cv.ell(x - w * s, y - 10 * s, x + w * s, y + 10 * s, (0, 0, 0, 120))

def G(pose, x, y, s=1.0, face=1, look='robber', **k): return I('guy', x, y, s, pose=pose, face=face, look=look, **k)

# ---------------- escenas (≈ 60 s, cortes cada 2-3 s) ----------------
SEG = [
# 0 gancho
[Sh('city', [I('section', 360, 740, 1.0, prog=.35, grow=5.5), I('label', 360, 330, text='UN TÚNEL BAJO LA CALLE', col=AM, t=0.2)], ('dust',), PUSH, punch=.12),
 Sh('steel', [I('vault', 360, 860, .9), I('big', 360, 470, text='BANCO CENTRAL', col=WHT, size=58, t=0.05, sub='DE BRASIL')], ('notes',), PULL, tr='slam', kick=10, at='bóveda')],
# 1 Fortaleza, la casa y la excusa
[Sh('night', [I('brazil', 360, 880, 1.0), I('big', 360, 470, text='2005', col=AM, size=80, t=0.4)], ('dust',), PUSH, punch=.25),
 Sh('city', [I('house', 400, 1150, .95, open_=.5, pop=0), G('walk', 120, 1170, .95, mv=[(0, -60, 1170), (3, 200, 1170)]), G('walk', 20, 1180, 1.0, phase=.4, mv=[(0, -160, 1180), (3, 90, 1180)], skin=2)], ('dust',), PANR, tr='whip', at='banda'),
 Sh('city', [I('house', 360, 1180, 1.25, open_=.25, pop=0), I('chip', 360, 470, text='EMPRESA FALSA', col=RD, t=0.3)], ('dust',), PUSH, tr='zoom', punch=.15, at='falsa'),
 Sh('city', [I('van', 560, 1160, .9, pop=0), I('house', 120, 1170, .75, open_=.6, pop=0), G('carry', 200, 1180, 1.0, prop='bag', mv=[(0, 120, 1180), (2.6, 420, 1180)]), G('carry', 60, 1190, 1.0, prop='bag', phase=.5, skin=2, mv=[(0, -40, 1190), (2.6, 300, 1190)]), I('chip', 360, 470, text='¿CÉSPED? NO: TIERRA', col=AM, t=0.3)], ('dust',), PANR, tr='whip', at='excusa')],
# 2 cavando
[Sh('earth', [I('digface', 330, 900, .82, pop=0), I('chip', 360, 470, text='3 MESES CAVANDO', col=AM, t=0.4)], ('debris',), PUSH, shake=2.5),
 Sh('city', [I('section', 360, 600, 1.0, prog=.75, grow=0, ann=True), I('chip', 360, 470, text='≈ 4 m BAJO TIERRA', col=(130, 220, 255), t=0.2)], ('dust',), PULL, tr='slam', at='cuatro'),
 Sh('earth', [I('tunnelpov', 360, 760, 1.0, pop=0), I('chip', 360, 470, text='MADERA · LUZ · AIRE ACOND.', col=AM, t=0.3)], ('debris',), PUSH, tr='zoom', at='madera')],
# 3 perforación y alarma
[Sh('earth', [I('drill', 360, 1000, .9, pop=0), I('chip', 360, 470, text='+1 m DE CONCRETO', col=RD, t=0.6)], ('debris',), PUSH, shake=5, kick=14),
 Sh('dark', [I('alarm', 360, 860, 1.1), I('chip', 360, 470, text='NINGUNA ALARMA SONÓ', col=RD, t=0.3)], ('dust',), PULL, tr='slam', kick=8, at='ninguna')],
# 4 el botín
[Sh('steel', [I('vault', 360, 860, .9, pop=0), I('label', 360, 330, text='UN FIN DE SEMANA', col=AM, t=0.2)], ('dust',), PANL),
 Sh('steel', [I('cashpile', 360, 1100, 1.0, dur=2.0), I('counter', 360, 760, .9, to=3500, dur=2.0, fmt='{:,}', post=' kg', sub='EN BILLETES', size=88, t=0.1)], ('notes',), PUSH, tr='slam', kick=6, at='toneladas'),
 Sh('steel', [I('cashpile', 360, 1130, 1.0, dur=.1), I('counter', 360, 760, .9, to=165, dur=2.2, fmt='{}', pre='R$ ', post=' MILLONES', sub='CASI', size=78, t=0.1), I('chip', 360, 950, text='≈ US$ 70 MILLONES', col=GR, t='setenta')], ('notes',), PULL, tr='slam', kick=10, at='ciento')],
# 5 el lunes
[Sh('steel', [I('vdoor', 360, 840, .95, t_open=1.0, pop=0), G('stand', 90, 1200, 1.0, look='office', face=1), G('stand', 640, 1200, 1.0, look='office', face=-1, skin=3, phase=.5), I('chip', 360, 470, text='LUNES POR LA MAÑANA', col=AM, t=0.2)], ('dust',), PUSH),
 Sh('steel', [I('hole', 360, 980, 1.0, pop=0), G('shock', 560, 1220, 1.15, look='office', face=-1, mood='wow'), I('stamp', 360, 1160, text='UN AGUJERO', size=50, t=0.4)], ('dust',), PULL, tr='slam', kick=14, punch=.2, at='agujero')],
# 6 la policía
[Sh('city', [I('carrier', 360, 1020, .95, pop=0, mv=[(0, 760, 1020), (2.2, 380, 1020)]), I('police', 520, 1190, .9, pop=0, mv=[(0, 950, 1190), (2.4, 500, 1190)]), I('chip', 360, 470, text='AUTOS PAGADOS EN EFECTIVO', col=AM, t='autos')], ('siren',), PANR, shake=1.5),
 Sh('dark', [I('lineup', 360, 1120, .9, pop=0), I('chip', 360, 470, text='DECENAS DE DETENIDOS', col=RD, t=0.2)], ('siren',), PULL, tr='whip', at='decenas'),
 Sh('night', [I('vanish', 360, 860, 1.6), I('chip', 360, 470, text='¿DÓNDE ESTÁ EL DINERO?', col=AM, t=0.6)], ('dust',), PUSH, tr='zoom', at='nunca')],
# 7 cierre (loop)
[Sh('city', [I('section', 360, 700, 1.0, prog=1.0, ann=True), I('big', 360, 470, text='UNO DE LOS MAYORES', col=WHT, size=46, t='robos'), I('big', 360, 1210, text='ROBOS DE LA HISTORIA', col=AM, size=46, t='robos')], ('dust', 'notes'), PULL, punch=.1)],
]

if __name__ == '__main__': run(SEG, KEYS)
