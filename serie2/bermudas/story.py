import sys; sys.path.insert(0, '/home/user/jose/serie2')
from kit import *
import kit
_sp = importlib.util.spec_from_file_location('chapostory', '/home/user/jose/serie2/chapo/story.py'); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
I = _m.I
def Sh(bg, items, fx=(), cam=None, at=None, tr=None, shake=0.0, kick=0.0, punch=0.0):
    d = {'bg': bg, 'items': items, 'fx': fx}
    for k, v in (('cam', cam), ('at', at), ('tr', tr)):
        if v is not None: d[k] = v
    d.update(shake=shake, kick=kick, punch=punch); return d
CY = (90, 220, 255); RD = (236, 60, 60); AM = (255, 184, 48); GR = (110, 230, 150); WHT = (255, 255, 255); BL = (90, 150, 255)
KEYS = {'barcos', 'aviones', 'rastro', 'triángulo', 'verdad', 'bermudas', 'miami', 'puerto', 'rico', 'millón', 'transitadas', 'vuelo', 'diecinueve', 'cinco',
        'nunca', 'regresaron', 'desapareció', 'imposible', 'explicación', 'desorientó', 'combustible', 'noche', 'vapores', 'gasolina', 'llamas', 'corriente',
        'golfo', 'tormentas', 'olas', 'gigantes', 'revelador', 'aseguradoras', 'guardia', 'costera', 'más', 'exageradas', 'setenta', 'misterio', 'creyéndolo'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.12, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5); DEEP = (1.0, 1.22, .5, .5, .5, .5)
TAU = 2 * math.pi
def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def mixc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def pill(cv, x, y, text, col=WHT, size=22):
    wd = len(text) * size * .62 + 30; cv.rr(x - wd / 2, y - size * .85, x + wd / 2, y + size * .85, size * .85, (0, 6, 14, 215), col, 2); cv.tx(x, y, text, size, col)
def along(pts, t):
    L = [0.0]
    for i in range(1, len(pts)): L.append(L[-1] + math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))
    d = t * L[-1]
    for i in range(1, len(pts)):
        if d <= L[i] or i == len(pts) - 1:
            k = (d - L[i - 1]) / max(L[i] - L[i - 1], 1e-6); return (pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k)

# ======================= océano y cielo =======================
def bolt(cv, x, y0, y1, seed, a=255):
    r = random.Random(seed); pts = [(x, y0)]; yy = y0
    while yy < y1: yy += r.uniform(30, 70); pts.append((pts[-1][0] + r.uniform(-40, 40), yy))
    cv.ln(pts, (200, 220, 255, int(a * .5)), 10); cv.ln(pts, (255, 255, 255, a), 3)
    for i in range(2, len(pts) - 1, 3): cv.ln([pts[i], (pts[i][0] + r.uniform(-80, 80), pts[i][1] + r.uniform(40, 90))], (230, 240, 255, int(a * .7)), 2)
def bg_sea(cv, lt, pan=0, storm=0.0, night=True, horizon=820, light=True, **k):
    top = mixc((10, 16, 34) if night else (60, 110, 170), (16, 18, 24), storm); bot = mixc((40, 56, 90) if night else (170, 200, 220), (40, 44, 56), storm)
    kit._grad(cv, top, bot); r = random.Random(7)
    if night and storm < .5:
        for i in range(70): x, y = r.uniform(0, 720), r.uniform(0, horizon - 80); cv.ell(x - 1.2, y - 1.2, x + 1.2, y + 1.2, (255, 255, 255, int(r.uniform(60, 200) * (1 - storm * 2))))
        spr(cv, glow(200, (210, 225, 255), 60, 1.5), 560 - 200, 560 - 200); cv.ell(525, 525, 595, 595, (230, 234, 226))
    flash = 0
    if storm > 0 and light:
        ph = lt % 3.7
        if ph < .25: flash = (1 - ph / .25); bolt(cv, 200 + 300 * ((int(lt / 3.7) * 37) % 10) / 10, 0, horizon, int(lt / 3.7), int(255 * flash))
    for i in range(10):
        cx = (r.uniform(-200, 900) + lt * r.uniform(4, 14)) % 1100 - 200; cy = r.uniform(380, horizon - 40); w = r.uniform(180, 380)
        spr(cv, glow(w, mixc((40, 46, 70), (20, 22, 28), storm), int(80 + 120 * storm), 1.1), cx - w, cy - w * .9)
    if flash: cv.rr(0, 0, 720, horizon, 0, (220, 230, 255, int(90 * flash)))
    sea_top = mixc((18, 40, 70) if night else (40, 100, 150), (24, 34, 44), storm); sea_bot = mixc((4, 10, 22), (8, 10, 14), storm)
    cv.rr(0, horizon, 720, 1280, 0, sea_bot)
    amp = 6 + 30 * storm
    for band in range(14):
        f = band / 13; y0 = horizon + (1280 - horizon) * f ** 1.6; col = mixc(sea_top, sea_bot, f)
        pts = [(-10, 1300)]
        for xi in range(0, 741, 20):
            yy = y0 + math.sin(xi * .015 * (1 + band * .2) + lt * (1.2 + band * .15) + band) * amp * (.3 + f) + math.sin(xi * .041 + lt * 2.1 + band * 2) * amp * .4 * (.3 + f)
            pts.append((xi, yy))
        pts.append((740, 1300)); cv.poly(pts, col)
        if band > 2: cv.ln(pts[1:-1], (180, 210, 240, int(30 + 60 * storm)), 2)
    spr(cv, glow(300, (180, 200, 240), int(30 + 60 * flash), 1.2), 360 - 300, horizon - 300)
def bg_chart(cv, lt, pan=0, **k):
    kit._grad(cv, (4, 14, 30), (2, 6, 14))
    for i in range(0, 721, 60): cv.ln([(i, 0), (i, 1280)], (40, 90, 140, 40), 1)
    for j in range(0, 1281, 60): cv.ln([(0, j), (720, j)], (40, 90, 140, 40), 1)
def bg_desk(cv, lt, pan=0, **k):
    kit._grad(cv, (40, 26, 16), (14, 8, 4)); spr(cv, glow(500, (255, 200, 120), 60, 1.4), 360 - 500, 700 - 500)
kit.BG.update({'sea': bg_sea, 'chart': bg_chart, 'desk': bg_desk})
def fx_rain(cv, lt, **k):
    r = random.Random(3)
    for i in range(110):
        x = (r.uniform(0, 900) - lt * 260) % 900 - 90; y = (r.uniform(0, 1300) + lt * r.uniform(900, 1300)) % 1300 - 20; cv.ln([(x, y), (x - 10, y + 34)], (190, 210, 240, 110), 2)
kit.FX.update(rain2=fx_rain)

# ======================= mapa del Caribe =======================
FLA = [(-81.0, 32.0), (-80.6, 28.5), (-80.1, 26.8), (-80.4, 25.2), (-81.1, 25.1), (-81.8, 26.1), (-82.7, 27.8), (-82.6, 29.0), (-83.7, 29.9), (-85.4, 29.7), (-87.5, 30.3), (-90, 30.2),
       (-90, 37.5), (-75.5, 37.5), (-75.6, 35.2), (-76, 34.6), (-77.9, 33.8), (-79.2, 33.2), (-80.9, 32.0)]
CUBA = [(-84.9, 21.9), (-83, 22.9), (-81, 23.2), (-79, 22.5), (-77, 21.2), (-75, 20.1), (-74.2, 20.2), (-75.7, 19.9), (-77.7, 19.9), (-78.4, 21.2), (-80.5, 21.8), (-82.5, 21.6), (-84, 21.9)]
HISP = [(-74.4, 19.8), (-72.8, 19.9), (-71, 19.9), (-69, 19.3), (-68.4, 18.6), (-69.9, 18.2), (-71.4, 17.7), (-72.8, 18.1), (-74.4, 18.3)]
PRI = [(-67.3, 18.5), (-65.6, 18.4), (-65.6, 18.0), (-67.2, 17.95)]; JAM = [(-78.3, 18.4), (-76.3, 18.2), (-76.8, 17.9), (-78.3, 18.2)]
YUC = [(-90, 21.2), (-88, 21.5), (-86.8, 21.4), (-87.5, 19.0), (-88.3, 16.5), (-90, 16)]
BAH = [(-77.9, 24.5), (-77.4, 25.1), (-76.0, 24.0), (-75.4, 23.3), (-73.6, 22.3), (-77.0, 26.5), (-78.5, 26.6), (-76.3, 25.2), (-74.5, 22.9)]
MIA, BER, SJU, FTL = (-80.19, 25.76), (-64.75, 32.3), (-66.1, 18.47), (-80.14, 26.12)
GULF = [(-82, 23.8), (-80.0, 24.6), (-79.8, 27), (-79.3, 30), (-76.5, 32.8), (-73, 35), (-68, 36.6), (-61, 37.6)]
F19 = [(-80.14, 26.12), (-78.9, 25.6), (-78.0, 26.4), (-78.6, 27.4), (-77.4, 28.4), (-78.6, 29.0), (-79.2, 29.6)]
def MP(x, y, s):
    K = 22.5 * s
    return lambda lo, la: (x + (lo + 74.5) * .9 * K, y - (la - 27) * K)
def land(cv, P, pts, col=(46, 70, 52), out=(130, 190, 150)):
    pp = [P(*p) for p in pts]; cv.poly([(px + 5, py + 6) for px, py in pp], (0, 0, 0, 110)); cv.poly(pp, col); cv.ln(pp + [pp[0]], out, 2)
@elem
def e_map(cv, x, y, s, a, tri=1.0, tri_t=0.0, traffic=False, gulf=False, f19=False, cities=True, pulse=True, ships=False, **k):
    P = MP(x, y, s)
    for poly in (FLA, CUBA, HISP, PRI, JAM, YUC): land(cv, P, poly)
    for b in BAH: px, py = P(*b); cv.ell(px - 7, py - 4, px + 9, py + 5, (60, 96, 70), (130, 190, 150), 1)
    bx, by = P(*BER); cv.ell(bx - 7, by - 7, bx + 7, by + 7, (60, 96, 70), (130, 190, 150), 2)
    if traffic:
        r = random.Random(5); ports = [P(-80.2, 25.8), P(-81.6, 30.4), P(-76.3, 36.9), P(-66.1, 18.5), P(-64.7, 32.3), P(-79.9, 32.8), P(-70, 19.5), P(-61, 30), P(-61, 22), P(-90, 29), P(-84, 24.5)]
        for i in range(26):
            p0, p1 = r.sample(ports, 2); cv.ln([p0, p1], (120, 200, 255, 50), 2)
            for j in range(2):
                ph = (a * r.uniform(.08, .2) + r.random() + j * .5) % 1.0; px, py = p0[0] + (p1[0] - p0[0]) * ph, p0[1] + (p1[1] - p0[1]) * ph
                cv.ell(px - 4, py - 4, px + 4, py + 4, (180, 230, 255, 220)) if j else cv.poly([(px - 6, py + 4), (px + 6, py + 4), (px, py - 7)], (255, 230, 160, 220))
    if gulf:
        gp = [P(*p) for p in GULF]; cv.ln(gp, (60, 140, 255, 60), 46); cv.ln(gp, (90, 170, 255, 90), 22)
        for i in range(40):
            ph = (a * .35 + i / 40) % 1.0; px, py = along(gp, ph); spr(cv, glow(14, (140, 210, 255), 220, 1.4), px - 14, py - 14)
        mx, my = along(gp, .62); pill(cv, mx - 40, my - 60, 'CORRIENTE DEL GOLFO', CY, 20)
    if tri > 0:
        T = [P(*MIA), P(*BER), P(*SJU)]; k_ = ease((a - tri_t) / 1.2) * tri
        if k_ > 0:
            pul = .5 + .5 * math.sin(a * 4) if pulse else .5
            cv.poly(T, (255, 40, 40, int((40 + 30 * pul) * k_)))
            per = T + [T[0]]; n = 60; pts = [along(per, i / n * k_) for i in range(int(n * k_) + 1)]
            if len(pts) > 1: cv.ln(pts, (255, 70, 70, 120), 12); cv.ln(pts, (255, 120, 110), 4); spr(cv, glow(36, (255, 90, 80), 230, 1.4), pts[-1][0] - 36, pts[-1][1] - 36)
    if cities:
        for (lo, la), nm, dx in ((MIA, 'MIAMI', -1), (BER, 'BERMUDAS', -1), (SJU, 'PUERTO RICO', -1)):
            px, py = P(lo, la); cv.ell(px - 8, py - 8, px + 8, py + 8, WHT, RD, 3); cv.tx(px + dx * 14, py - 22, nm, 22, WHT, a='rm' if dx < 0 else 'lm', sh=(0, 0, 0, 200))
    if f19:
        fp = [P(*p) for p in F19]; fr = ease(a / 3.0); n = 50; pts = [along(fp, i / n * fr) for i in range(int(n * fr) + 1)]
        for i in range(0, len(pts) - 1, 2): cv.ln([pts[i], pts[i + 1]], AM, 4)
        if len(pts) > 1:
            px, py = pts[-1]; spr(cv, glow(30, AM, 230, 1.4), px - 30, py - 30)
            if fr >= 1:
                k2 = ease((a - 3.0) / .4); cv.ln([(px - 16, py - 16), (px + 16, py + 16)], (255, 70, 70, int(255 * k2)), 5); cv.ln([(px - 16, py + 16), (px + 16, py - 16)], (255, 70, 70, int(255 * k2)), 5)
        fx_, fy_ = P(*FTL); pill(cv, fx_ - 110, fy_ + 40, 'FORT LAUDERDALE', AM, 18)

# ======================= aviones =======================
NAVY = (44, 62, 92)
def avenger(cv, x, y, s, a, ang=0.0, col=NAVY, prop=True):
    c, sn = math.cos(ang), math.sin(ang); P = lambda px, py: (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    body_ = [(150, -10), (120, -34), (40, -44), (-60, -40), (-170, -22), (-200, -60), (-226, -62), (-220, -6), (-170, 10), (60, 26), (130, 20)]
    cv.poly([P(*p) for p in [(-150, 0), (-220, -14), (-238, -10), (-232, 6), (-160, 12)]], shade(col, .75))
    cv.poly([P(*p) for p in body_], col); cv.ln([P(*p) for p in body_ + [body_[0]]], OUT, 2.5)
    can = [(90, -36), (60, -66), (-40, -70), (-90, -50), (-60, -42), (40, -44)]; cv.poly([P(*p) for p in can], (150, 190, 220)); cv.ln([P(*p) for p in can + [can[0]]], OUT, 2)
    for xx in (40, 0, -40): cv.ln([P(xx, -44), P(xx - 6, -68)], OUT, 2)
    wing = [(70, 6), (30, 0), (-40, 8), (-10, 24), (60, 22)]; cv.poly([P(*p) for p in wing], shade(col, .85)); cv.ln([P(*p) for p in wing + [wing[0]]], OUT, 2)
    sx, sy = P(-90, -6); cv.ell(sx - 16 * s, sy - 16 * s, sx + 16 * s, sy + 16 * s, (240, 240, 240)); cv.ell(sx - 6 * s, sy - 6 * s, sx + 6 * s, sy + 6 * s, (30, 50, 110))
    cv.ell(*P(150, -22), *P(176, 10), (60, 60, 64), OUT, 2)
    if prop:
        px, py = P(178, -6); spr(cv, glow(60 * s, (220, 220, 230), 70, 1.3), px - 60 * s, py - 60 * s)
        for i in range(3): an = a * 40 + i * TAU / 3; cv.ln([(px, py), (px + math.cos(an) * 8 * s, py + math.sin(an) * 60 * s)], (200, 200, 210, 90), 3)
@elem
def e_formation(cv, x, y, s, a, fuel=None, night=False, **k):
    for i, (dx, dy) in enumerate(((0, 0), (-150, -90), (-150, 90), (-300, -170), (-300, 170))):
        bob = math.sin(a * 2 + i) * 6; avenger(cv, x + dx * s, y + dy * s + bob, s * .8, a, -.03 + math.sin(a + i) * .02)
        if night: spr(cv, glow(20, (255, 60, 60), 200, 1.4), x + dx * s - 30 * s - 20, y + dy * s + bob - 20)
@elem
def e_compass(cv, x, y, s, a, spin=True, **k):
    R = 130 * s; spr(cv, glow(R * 1.4, (255, 200, 120), 60, 1.5), x - R * 1.4, y - R * 1.4)
    cv.ell(x - R, y - R, x + R, y + R, (30, 26, 20), (200, 170, 110), 6); cv.ell(x - R * .88, y - R * .88, x + R * .88, y + R * .88, (236, 226, 200))
    for i in range(36):
        an = i / 36 * TAU; r0 = R * (.74 if i % 9 == 0 else .8); cv.ln([(x + math.cos(an) * r0, y + math.sin(an) * r0), (x + math.cos(an) * R * .86, y + math.sin(an) * R * .86)], (60, 50, 40), 2)
    for nm, an in (('N', -math.pi / 2), ('E', 0), ('S', math.pi / 2), ('O', math.pi)): cv.tx(x + math.cos(an) * R * .6, y + math.sin(an) * R * .6, nm, int(30 * s), (60, 40, 30))
    ang = (a * 7 + math.sin(a * 13) * 2) if spin else -math.pi / 2
    cv.poly([(x + math.cos(ang) * R * .7, y + math.sin(ang) * R * .7), (x + math.cos(ang + 1.57) * 12 * s, y + math.sin(ang + 1.57) * 12 * s), (x - math.cos(ang) * R * .7, y - math.sin(ang) * R * .7), (x + math.cos(ang - 1.57) * 12 * s, y + math.sin(ang - 1.57) * 12 * s)], (200, 40, 40))
    cv.poly([(x - math.cos(ang) * R * .7, y - math.sin(ang) * R * .7), (x + math.cos(ang + 1.57) * 12 * s, y + math.sin(ang + 1.57) * 12 * s), (x + math.cos(ang - 1.57) * 12 * s, y + math.sin(ang - 1.57) * 12 * s)], (230, 230, 230))
    cv.ell(x - 10 * s, y - 10 * s, x + 10 * s, y + 10 * s, (180, 150, 90))
@elem
def e_fuel(cv, x, y, s, a, dur=3.0, **k):
    R = 120 * s; v = 1 - ease(a / dur); cv.ell(x - R, y - R, x + R, y + R, (20, 20, 22), (160, 160, 170), 6)
    for i in range(11): an = math.pi * (1 + i / 10); cv.ln([(x + math.cos(an) * R * .7, y + math.sin(an) * R * .7), (x + math.cos(an) * R * .86, y + math.sin(an) * R * .86)], WHT, 3)
    cv.tx(x - R * .7, y + 20, 'E', int(30 * s), RD); cv.tx(x + R * .7, y + 20, 'F', int(30 * s), WHT); cv.tx(x, y + R * .45, 'COMBUSTIBLE', int(16 * s), (200, 200, 200))
    an = math.pi * (1 + v) + math.sin(a * 20) * .02 * v; cv.ln([(x, y), (x + math.cos(an) * R * .8, y + math.sin(an) * R * .8)], (255, 90, 60), 6); cv.ell(x - 12, y - 12, x + 12, y + 12, (90, 90, 96))
    if v < .15 and int(a * 4) % 2: spr(cv, glow(R, RD, 120, 1.5), x - R, y - R)
@elem
def e_ditch(cv, x, y, s, a, **k):
    k_ = ease(a / 2.6); px, py = x - 120 * s + 300 * s * k_, y - 220 * s + 300 * s * k_ ** 1.6
    avenger(cv, px, py, s, a, .35 * k_, prop=k_ < .9)
    if k_ > .95:
        for i in range(3): rr = (a - 2.5) * 220 * (1 + i * .4); cv.ell(px - rr, y + 80 * s - rr * .2, px + rr, y + 80 * s + rr * .2, None, (220, 240, 255, int(max(0, 200 - rr))), 4)
def mariner(cv, x, y, s, a, ang=0.0):
    c, sn = math.cos(ang), math.sin(ang); P = lambda px, py: (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    hull = [(200, 0), (170, -36), (60, -50), (-150, -40), (-250, -30), (-290, -70), (-310, -70), (-300, 0), (-200, 20), (100, 30), (180, 20)]
    cv.poly([P(*p) for p in hull], (200, 204, 210)); cv.ln([P(*p) for p in hull + [hull[0]]], OUT, 2.5)
    cv.poly([P(*p) for p in [(-280, -60), (-300, -110), (-320, -110), (-310, -60)]], (180, 184, 190))
    for xx in (150, 110, 70): cv.rr(*P(xx - 14, -40), *P(xx + 6, -26), 3, (120, 160, 200))
    wing = [(40, -50), (10, -80), (-30, -110), (-80, -100), (-40, -60)]; cv.poly([P(*p) for p in wing], (176, 180, 186)); cv.ln([P(*p) for p in wing + [wing[0]]], OUT, 2)
    for ex in (-10, -50): cv.rr(*P(ex - 10, -110), *P(ex + 60, -86), 8, (150, 154, 160), OUT, 2)
@elem
def e_mariner(cv, x, y, s, a, boom=None, **k):
    if boom is None or a < boom:
        mariner(cv, x + math.sin(a) * 10, y + math.sin(a * 1.5) * 6, s, a, -.04)
        if boom is not None and a > boom - 1.2:
            for i in range(6): r = random.Random(i + int(a * 10)); px, py = x + r.uniform(-60, 80) * s, y - 60 * s - r.uniform(0, 80) * s; cv.ell(px - 6, py - 6, px + 6, py + 6, (255, 230, 120, 120))
    else:
        t = a - boom; r = random.Random(3); sc = s / .8
        fb = min(1, t * 4) * max(0, 1 - t / 2.8)
        spr(cv, glow(420 * sc * min(1, .3 + t * 2), (255, 140, 50), int(200 * fb), 1.3), x - 420 * sc * min(1, .3 + t * 2), y - 420 * sc * min(1, .3 + t * 2))
        for i in range(14):
            an = r.uniform(0, TAU); d = r.uniform(0, 90) * sc * min(1, t * 3); rr_ = r.uniform(40, 90) * sc * (.5 + min(1, t * 2))
            px, py = x + math.cos(an) * d, y + math.sin(an) * d * .7 - t * 30 * sc
            c_ = mixc((255, 236, 170), (230, 70, 20), min(1, t * .8 + r.random() * .4)); fl = .7 + .3 * math.sin(a * 23 + i * 2.1)
            spr(cv, glow(rr_, c_, int(150 * fb * fl), 2.2), px - rr_, py - rr_)
        for i in range(10):
            an = r.uniform(-2.6, -.5); d = (60 + t * 70) * sc; rr_ = (30 + t * 40) * sc * r.uniform(.7, 1.3)
            px, py = x + math.cos(an) * d + r.uniform(-40, 40) * sc, y + math.sin(an) * d - t * 60 * sc
            spr(cv, glow(rr_ * 1.3, (26, 24, 26), int(170 * min(1, t * 1.2) * max(0, 1 - t / 4)), 1.0), px - rr_ * 1.3, py - rr_ * 1.3)
        for i in range(12):
            an = r.uniform(-3.0, -.1); sp = r.uniform(90, 240) * sc; px0, py0 = x, y
            pts = []
            for q in range(6):
                tq = max(0, t - q * .06); pts.append((px0 + math.cos(an) * sp * tq, py0 + math.sin(an) * sp * tq * .8 + 160 * tq * tq * sc))
            pts = [p for p in pts if p[1] < 815]
            if len(pts) < 2: continue
            cv.ln(pts, (255, 170, 60, int(200 * max(0, 1 - t / 3))), 3); hx, hy = pts[0]; spr(cv, glow(12, (255, 200, 100), int(230 * max(0, 1 - t / 3)), 1.4), hx - 12, hy - 12)
        for i in range(6):
            an = r.uniform(0, TAU); px, py = x + math.cos(an) * 200 * t * sc, y + math.sin(an) * 140 * t * sc + 220 * t * t * sc; rot = t * r.uniform(-4, 4)
            if py > 812: continue
            cv.poly([(px + math.cos(rot) * 30 * sc, py + math.sin(rot) * 30 * sc), (px + math.cos(rot + 2.2) * 18 * sc, py + math.sin(rot + 2.2) * 18 * sc), (px + math.cos(rot + 4) * 22 * sc, py + math.sin(rot + 4) * 22 * sc)], (70, 72, 80))
        if fb > 0: spr(cv, glow(200 * sc, (255, 140, 60), int(120 * fb), 1.2), x - 200 * sc, 840 - 60 * sc)
        if t < .15: cv.rr(0, 0, 720, 1280, 0, (255, 240, 200, int(220 * (1 - t / .15))))

# ======================= barcos, olas, corriente =======================
def ship(cv, x, y, s, a, ang=0.0, col=(60, 64, 70)):
    c, sn = math.cos(ang), math.sin(ang); P = lambda px, py: (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    hull = [(-260, -40), (250, -40), (220, 40), (-230, 40)]; cv.poly([P(*p) for p in hull], col); cv.ln([P(*p) for p in hull + [hull[0]]], OUT, 3)
    cv.poly([P(*p) for p in [(-250, 10), (236, 10), (226, 40), (-230, 40)]], (130, 40, 40))
    cv.poly([P(*p) for p in [(-220, -40), (-220, -100), (-150, -100), (-150, -40)]], (200, 200, 196)); cv.poly([P(*p) for p in [(-200, -100), (-200, -140), (-170, -140), (-170, -100)]], (40, 40, 44))
    for gx in (-80, 30, 140): cv.ln([P(gx, -40), P(gx, -150)], (90, 90, 96), 5 * s); cv.ln([P(gx - 40, -150), P(gx + 40, -150)], (90, 90, 96), 5 * s); cv.ln([P(gx + 40, -150), P(gx + 40, -100)], (90, 90, 96), 3 * s)
    for wx in range(-210, -150, 20): cv.rr(*P(wx, -86), *P(wx + 12, -74), 2, (255, 220, 150))
@elem
def e_ship(cv, x, y, s, a, roll=1.0, **k):
    ang = math.sin(a * 1.3) * .06 * roll; ship(cv, x, y + math.sin(a * 1.6) * 10 * roll, s, a, ang)
    for i in range(2): cv.ln([(x - 260 * s + i * 30, y + 40 * s + i * 6), (x + 260 * s, y + 40 * s + i * 6)], (200, 230, 255, 80), 3)
@elem
def e_rogue(cv, x, y, s, a, **k):
    k_ = ease(a / 2.2); H = 520 * s * k_; base = y + 60 * s
    pts = [(-20, 1300), (-20, base)]
    for xi in range(0, 741, 15):
        d = (xi - x - 80) / (260 * s); hh = H * math.exp(-d * d) * (1 + .1 * math.sin(xi * .05 + a * 3)); lean = 60 * s * k_ * math.exp(-d * d)
        pts.append((xi - lean * .2, base - hh))
    pts.append((740, base)); pts.append((740, 1300))
    cv.poly(pts, (16, 50, 80)); cv.ln(pts[2:-2], (190, 230, 255, 200), 4)
    crest = [p for p in pts[2:-2] if p[1] < base - H * .75]
    for i, (px, py) in enumerate(crest[::2]): cv.ell(px - 14, py - 10, px + 18, py + 10, (230, 245, 255, 200))
    r = random.Random(int(a * 12))
    for i in range(30):
        if crest: px, py = r.choice(crest); cv.ell(px + r.uniform(-30, 40) - 4, py + r.uniform(-40, 10) - 4, px + r.uniform(-30, 40) + 4, py + r.uniform(-40, 10) + 4, (240, 250, 255, 180))
    if k_ > .6: pill(cv, x + 80, base - H - 50, f'≈ {int(30 * k_)} m', CY, 24)

# ======================= datos y libros =======================
@elem
def e_bars(cv, x, y, s, a, **k):
    data = [('BERMUDAS', .52, RD), ('MAR DEL NORTE', .60, BL), ('MEDITERRÁNEO', .56, BL), ('MAR DE CHINA', .78, BL)]
    cv.rr(x - 320, y - 330, x + 320, y + 300, 18, (6, 12, 24, 220), (80, 130, 180), 2); cv.tx(x, y - 290, 'ACCIDENTES SEGÚN EL TRÁFICO (ILUSTRATIVO)', 20, (180, 200, 220))
    for i, (nm, v, col) in enumerate(data):
        by = y - 200 + i * 120; w = 480 * v * ease((a - i * .2) / 1.0)
        cv.tx(x - 290, by - 26, nm, 22, WHT, a='lm'); cv.rr(x - 290, by - 6, x - 290 + max(w, 4), by + 34, 8, col)
    if a > 1.6: pill(cv, x, y + 250, 'NADA FUERA DE LO NORMAL', GR, 24)
@elem
def e_books(cv, x, y, s, a, **k):
    titles = [('EL TRIÁNGULO', 'MALDITO', (160, 30, 30)), ('VÓRTICE', 'DEL DIABLO', (30, 60, 120)), ('SIN', 'RASTRO', (20, 90, 70))]
    for i, (t1, t2, col) in enumerate(titles):
        k_ = ease((a - i * .25) / .5)
        if k_ <= 0: continue
        bx = x + (i - 1) * 210 * s; by = y + (i % 2) * 40 * s - (1 - k_) * 300; ang = (i - 1) * .06
        w, h = 90 * s, 140 * s
        cv.rr(bx - w + 8, by - h + 10, bx + w + 8, by + h + 10, 6, (0, 0, 0, 120)); cv.rr(bx - w, by - h, bx + w, by + h, 6, col, OUT, 3)
        cv.poly([(bx - w + 20, by + 40 * s), (bx, by - 50 * s), (bx + w - 20, by + 40 * s)], (255, 230, 120, 140)); cv.ell(bx - 18 * s, by - 10 * s, bx + 18 * s, by + 18 * s, (255, 255, 255, 200))
        cv.tx(bx, by - h + 30 * s, t1, int(22 * s), (255, 236, 200)); cv.tx(bx, by - h + 58 * s, t2, int(26 * s), (255, 220, 120)); cv.tx(bx, by + h - 22 * s, '1974', int(18 * s), (255, 236, 200))
@elem
def e_qmark(cv, x, y, s, a, **k):
    spr(cv, glow(240 * s, (255, 60, 60), int(100 + 50 * math.sin(a * 3)), 1.5), x - 240 * s, y - 240 * s)
    T = [(x - 200 * s, y + 140 * s), (x + 200 * s, y + 140 * s), (x, y - 210 * s)]; cv.ln(T + [T[0]], (255, 90, 80), 6)
    cv.tx(x, y + 20 * s + math.sin(a * 2) * 6, '?', int(220 * s), (255, 255, 255), sh=(0, 0, 0, 200))

# ======================= HQ: cielo, océano, sombreado =======================
SS = R.S
_NZ = {}
def noise2(w, h, seed, octs):
    key = (w, h, seed, octs)
    if key in _NZ: return _NZ[key]
    rng = np.random.default_rng(seed); acc = np.zeros((h, w), np.float32); tot = 0
    for gw, gh, amp in octs:
        g = rng.random((gh, gw)).astype(np.float32); g3 = np.tile(g, (1, 3))
        im = Image.fromarray((g3 * 255).astype(np.uint8)).resize((w * 3, h), Image.BICUBIC)
        acc += np.asarray(im, np.float32)[:, w:2 * w] / 255 * amp; tot += amp
    acc /= tot; acc = (acc - acc.min()) / (acc.max() - acc.min() + 1e-6); _NZ[key] = acc; return acc
CLOUD_OCT = ((3, 6, 1.0), (6, 12, .55), (12, 26, .3), (26, 60, .16), (52, 120, .08))
def sky_cols(storm, night):
    top = np.array(mixc((5, 9, 24) if night else (64, 116, 178), (12, 14, 20), storm), np.float32)
    hor = np.array(mixc((38, 54, 92) if night else (196, 214, 228), (44, 48, 60), storm), np.float32)
    return top, hor
def sky_img(lt, storm, night, horizon, moon, flash):
    w, h = 720, horizon; top, hor = sky_cols(storm, night)
    y = (np.arange(h, dtype=np.float32) / h)[:, None, None]; base = top * (1 - y ** 1.4) + hor * y ** 1.4
    base = np.repeat(base, w, axis=1)
    mx, my = moon; xx = np.arange(w, dtype=np.float32)[None, :]; yy = np.arange(h, dtype=np.float32)[:, None]
    dist = np.sqrt((xx - mx) ** 2 + (yy - my) ** 2)
    mcol = np.array((210, 222, 255) if night else (255, 236, 200), np.float32)
    halo = np.exp(-dist / (70 if night else 110)) * (.55 if night else .45) + np.exp(-dist / 260) * (.25 if night else .15)
    halo *= (1 - storm * .75)
    if night and storm < .6:
        st = _NZ.get('stars')
        if st is None:
            r = np.random.default_rng(11); st = np.zeros((900, 720), np.float32)
            for _ in range(220): st[r.integers(0, 900), r.integers(0, 720)] = r.uniform(.3, 1)
            st = np.asarray(Image.fromarray((st * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)), np.float32) / 255; _NZ['stars'] = st
        tw = .7 + .3 * np.sin(lt * 3 + xx * .7)
        base += (st[:h] * tw)[..., None] * 200 * (1 - storm / .6) * (y < .85)
    # luna con relieve
    if storm < .85:
        R0 = 34 if night else 46; disk = np.clip((R0 - dist) / 1.5, 0, 1)
        if night:
            mar = noise2(720, 900, 21, ((8, 8, 1.0), (16, 16, .5), (40, 40, .2)))[:h]
            limb = np.sqrt(np.clip(1 - (dist / R0) ** 2, 0, 1)); surf = (200 + 50 * limb - 70 * np.clip(mar * 1.8 - .8, 0, 1)) * (.6 + .4 * limb)
            mc = np.dstack([surf * .98, surf, surf * .93])
        else:
            mc = np.dstack([np.full((h, w), 255.0), np.full((h, w), 250.0), np.full((h, w), 232.0)])
        base = base * (1 - disk[..., None]) + mc * disk[..., None]
    base += halo[..., None] * mcol * (1 - 0)
    # nubes
    thr = .5 - .22 * storm + (0 if night else .08)
    n1 = np.roll(noise2(720, h, 5, CLOUD_OCT), int(lt * 9) % 720, axis=1)
    n2 = np.roll(noise2(720, h, 9, CLOUD_OCT), int(lt * 17) % 720, axis=1)
    nn = n1 * .65 + n2 * .35 + (y[..., 0] - .5) * .1
    d = np.clip((nn - thr) * (3.2 + 2 * storm), 0, 1)
    sx = int(np.sign(mx - 360) * 6) or 6; sy = 6 if my < h * .5 else -6
    nl = np.roll(np.roll(nn, -sx, axis=1), sy, axis=0); lit = np.clip((nn - nl) * 9, 0, 1) * np.clip(1 - dist / 520, .15, 1)
    dark = np.array(mixc((22, 26, 44) if night else (150, 160, 175), (12, 13, 17), storm), np.float32)
    litc = mcol * (.85 if night else 1.0) * (1 - storm * .55)
    cc = dark + lit[..., None] * (litc - dark) * .8 + halo[..., None] * mcol * .5
    if flash: cc = cc + np.array((190, 200, 255), np.float32) * flash * (.4 + .6 * d[..., None]) * .9
    a = (d * (.92 + .08 * storm))[..., None]; out = base * (1 - a) + cc * a
    if flash: out += np.array((60, 70, 110), np.float32) * flash
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGB').resize((720 * SS, h * SS), Image.BICUBIC)
WAVES = [(6.0, .3, .9), (3.7, -.5, .8), (2.1, .9, 1.0), (1.3, -.2, 1.0), (.8, .6, .9), (.45, -.8, .9), (.27, .2, .8), (.16, -.4, .7)]
def ocean_img(lt, storm, night, horizon, moon, flash):
    w = 720; h = 1280 - horizon; f = 700.0; Hc = 1.0
    j = np.arange(h, dtype=np.float32)[:, None] + .7; xs = np.arange(w, dtype=np.float32)[None, :] - 359.5
    Z = f * Hc / j; X = xs / j * Hc; dZ = Z * Z / (f * Hc)
    hh = np.zeros((h, w), np.float32); hx = np.zeros_like(hh); hz = np.zeros_like(hh); amax = 0
    steep = .045 + .09 * storm
    for i, (L, ang, sp) in enumerate(WAVES):
        k = TAU / L; kx, kz = math.sin(ang) * k, math.cos(ang) * k; A = L * steep / TAU * 1.6; om = math.sqrt(9.8 * k) * .55 * sp
        att = np.exp(-(dZ * 5 / L) ** 2); ph = kx * X + kz * Z - om * lt + i * 1.7
        s_, c_ = np.sin(ph), np.cos(ph); hh += A * att * s_; hx += A * att * kx * c_; hz += A * att * kz * c_; amax += A
    nx, ny, nz = -hx, np.ones_like(hx), -hz; nn = np.sqrt(nx * nx + 1 + nz * nz); nx /= nn; ny /= nn; nz /= nn
    dl = np.sqrt(X * X + Hc * Hc + Z * Z); dx, dy, dz = X / dl, -Hc / dl, Z / dl
    dn = dx * nx + dy * ny + dz * nz; rx, ry, rz = dx - 2 * dn * nx, dy - 2 * dn * ny, dz - 2 * dn * nz
    top, hor = sky_cols(storm, night); e = np.clip(ry * 2.5, 0, 1) ** .55
    skyr = hor[None, None] * (1 - e[..., None]) + top[None, None] * e[..., None]
    F = .02 + .98 * np.clip(1 + dn, 0, 1) ** 5
    deep = np.array(mixc((3, 12, 26) if night else (18, 70, 110), (8, 14, 20), storm), np.float32)
    sss = np.array(mixc((10, 50, 64) if night else (40, 150, 160), (20, 60, 66), storm), np.float32)
    crest = np.clip(hh / (amax + 1e-6) * 1.6, 0, 1)
    col = deep * (1 - F[..., None]) + skyr * F[..., None] + sss * (crest * (.35 + .5 * storm))[..., None]
    mx, my = moon; M = np.array([(mx - 360) / f, (horizon - my) / f, 1.0]); M /= np.linalg.norm(M)
    rd = np.clip(rx * M[0] + ry * M[1] + rz * M[2], 0, 1)
    mcol = np.array((215, 228, 255) if night else (255, 240, 205), np.float32)
    sp = (rd ** 900 * 3.0 + rd ** 120 * .55 + rd ** 25 * .08) * (1 - storm * .8)
    col += sp[..., None] * mcol
    if storm > .2:
        fn = noise2(720, h, 33, ((40, 8, 1.0), (90, 20, .6), (200, 60, .35)))
        fn = np.roll(fn, int(lt * 25) % 720, axis=1)
        foam = np.clip((crest - .62) * 4, 0, 1) * np.clip(fn * 1.6 - .3, 0, 1) * storm * np.clip(j / 60, 0, 1)
        col = col * (1 - foam[..., None] * .8) + np.array((190, 205, 215), np.float32) * foam[..., None] * .8
    if flash: col += np.array((150, 165, 220), np.float32) * flash * (.15 + F[..., None] * 1.5)
    fog = np.exp(-j / 18)[..., None]; col = col * (1 - fog) + hor * fog
    return Image.fromarray(np.clip(col, 0, 255).astype(np.uint8), 'RGB').resize((720 * SS, h * SS), Image.BICUBIC)
def bg_sea(cv, lt, pan=0, storm=0.0, night=True, horizon=820, light=True, moon=None, **k):
    moon = moon or ((560, 600) if night else (590, 470)); flash = 0
    if storm > 0 and light:
        ph = lt % 3.7
        if ph < .3: flash = (1 - ph / .3) * (1 if ph > .05 else .6)
    cv.im.paste(sky_img(lt, storm, night, horizon, moon, flash), (0, 0)); cv.im.paste(ocean_img(lt, storm, night, horizon, moon, flash), (0, horizon * SS))
    cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    if flash > .2: bolt(cv, 150 + 400 * ((int(lt / 3.7) * 37) % 10) / 10, 0, horizon - 30, int(lt / 3.7), int(255 * flash))
_CH = {}
def bg_chart(cv, lt, pan=0, **k):
    if 'c' not in _CH:
        n = noise2(720, 1280, 44, ((4, 7, 1.0), (9, 16, .5), (20, 36, .25), (44, 80, .12)))
        y = np.linspace(0, 1, 1280)[:, None]; base = np.array((4, 16, 34), np.float32) * (1 - y[..., None]) + np.array((2, 7, 16), np.float32) * y[..., None]
        col = base + (n[..., None] - .5) * np.array((14, 34, 52), np.float32)
        cont = (np.abs(((n * 14) % 1) - .5) < .03).astype(np.float32)[..., None] * np.array((20, 50, 80), np.float32) * .25
        xx = np.linspace(-1, 1, 720)[None, :]; vig = 1 - .45 * np.clip(np.sqrt(xx ** 2 + ((y - .55) * 1.6) ** 2) - .4, 0, 1)
        im = Image.fromarray(np.clip((col + cont) * vig[..., None], 0, 255).astype(np.uint8), 'RGB').resize((720 * SS, 1280 * SS), Image.BICUBIC)
        d = ImageDraw.Draw(im, 'RGBA')
        for i in range(0, 721, 60): d.line([(i * SS, 0), (i * SS, 1280 * SS)], (60, 120, 170, 34), SS)
        for j in range(0, 1281, 60): d.line([(0, j * SS), (720 * SS, j * SS)], (60, 120, 170, 34), SS)
        _CH['c'] = im
    cv.im.paste(_CH['c'], (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    sy = (lt * 160) % 1500 - 100; spr(cv, glow(260, (60, 160, 255), 22, 1.0), 360 - 260, sy - 260)
def bg_desk(cv, lt, pan=0, **k):
    if 'd' not in _CH:
        g = noise2(720, 1280, 55, ((3, 40, 1.0), (6, 120, .5), (12, 400, .3), (24, 900, .15)))
        y = np.linspace(0, 1, 1280)[:, None]; x = np.linspace(-1, 1, 720)[None, :]
        grain = .55 + .45 * np.sin(g * 40 + x * 3)
        col = np.array((70, 42, 22), np.float32) * (.6 + .5 * grain[..., None])
        lamp = np.exp(-((x * 1.0) ** 2 + ((y - .62) * 1.4) ** 2) / .35)[..., None]
        col = col * (.35 + .9 * lamp) + np.array((60, 40, 10), np.float32) * lamp * .5
        _CH['d'] = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8), 'RGB').resize((720 * SS, 1280 * SS), Image.BICUBIC)
    cv.im.paste(_CH['d'], (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
kit.BG.update({'sea': bg_sea, 'chart': bg_chart, 'desk': bg_desk})
def gpoly(cv, pts, ctop, cbot, out=None, ow=2, gloss=.3, gpos=.28, alpha=255, blur=0):
    P = [cv.P(*p) for p in pts]; xs = [p[0] for p in P]; ys = [p[1] for p in P]
    x0, y0 = int(min(xs)) - 2, int(min(ys)) - 2; x1, y1 = int(max(xs)) + 3, int(max(ys)) + 3; w, h = x1 - x0, y1 - y0
    if w < 3 or h < 3: return
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon([(px - x0, py - y0) for px, py in P], fill=alpha)
    if blur: m = m.filter(ImageFilter.GaussianBlur(blur * SS))
    t = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    c = np.array(ctop, np.float32)[None, None] * (1 - t[..., None]) + np.array(cbot, np.float32)[None, None] * t[..., None]
    c = c + (np.exp(-((t - gpos) / .07) ** 2) * gloss * 255)[..., None]
    im = Image.fromarray(np.clip(np.repeat(c, w, axis=1), 0, 255).astype(np.uint8), 'RGB'); cv.im.paste(im, (x0, y0), m); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    if out: cv.ln(list(pts) + [pts[0]], out, ow)
def land(cv, P, pts, col=(46, 70, 52), out=(130, 190, 150)):
    pp = [P(*p) for p in pts]; cv.poly([(px + 6, py + 8) for px, py in pp], (0, 0, 0, 120))
    cv.ln(pp + [pp[0]], (110, 220, 170, 50), 9); gpoly(cv, pp, (78, 112, 74), (32, 52, 40), gloss=.05); cv.ln(pp + [pp[0]], out, 2)
def pill(cv, x, y, text, col=WHT, size=22):
    wd = R.font(size * SS).getlength(text) / SS + 34; cv.rr(x - wd / 2, y - size * .85, x + wd / 2, y + size * .85, size * .85, (0, 6, 14, 215), col, 2); cv.tx(x, y, text, size, col)
def light(cv, x, y, col, r=26, a=230):
    spr(cv, glow(r, col, a, 1.4), x - r, y - r); cv.ell(x - 3, y - 3, x + 3, y + 3, (255, 255, 255))

# ---- aviones sombreados ----
def avenger(cv, x, y, s, a, ang=0.0, col=NAVY, prop=True):
    c, sn = math.cos(ang), math.sin(ang); P = lambda px, py: (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    hi, lo = shade(col, 1.6), shade(col, .45)
    gpoly(cv, [P(*p) for p in [(-150, 0), (-220, -14), (-238, -10), (-232, 6), (-160, 12)]], shade(col, 1.1), lo, OUT, 2, gloss=.1)
    body_ = [(150, -10), (120, -34), (40, -44), (-60, -40), (-170, -22), (-200, -60), (-226, -62), (-220, -6), (-170, 10), (60, 26), (130, 20)]
    gpoly(cv, [P(*p) for p in body_], hi, lo, OUT, 2.5, gloss=.22, gpos=.3)
    for xx in (100, -20, -120): cv.ln([P(xx, -38 + (xx < 0) * 6), P(xx + 4, 20 - (xx < -60) * 14)], (0, 0, 0, 60), 1.5)
    can = [(90, -36), (60, -66), (-40, -70), (-90, -50), (-60, -42), (40, -44)]; gpoly(cv, [P(*p) for p in can], (200, 230, 250), (50, 80, 110), OUT, 2, gloss=.7, gpos=.25)
    for xx in (40, 0, -40): cv.ln([P(xx, -44), P(xx - 6, -68)], OUT, 2)
    wing = [(70, 6), (30, 0), (-40, 8), (-10, 24), (60, 22)]; gpoly(cv, [P(*p) for p in wing], shade(col, 1.3), shade(col, .55), OUT, 2, gloss=.25)
    sx, sy = P(-90, -6); cv.ell(sx - 16 * s, sy - 16 * s, sx + 16 * s, sy + 16 * s, (240, 240, 240)); cv.ell(sx - 6 * s, sy - 6 * s, sx + 6 * s, sy + 6 * s, (30, 50, 110))
    gpoly(cv, [P(150, -24), P(176, -20), P(180, 6), P(150, 14)], (110, 110, 118), (30, 30, 34), OUT, 2, gloss=.3)
    ex, ey = P(120, 8); spr(cv, glow(18 * s + 6, (255, 150, 60), 150, 1.5), ex - 18 * s - 6, ey - 18 * s - 6)
    if prop:
        px, py = P(178, -6); spr(cv, glow(64 * s, (220, 220, 230), 60, 1.3), px - 64 * s, py - 64 * s)
        for i in range(3): an = a * 40 + i * TAU / 3; cv.ln([(px, py), (px + math.cos(an) * 8 * s, py + math.sin(an) * 62 * s)], (210, 210, 220, 80), 3)
def mariner(cv, x, y, s, a, ang=0.0):
    c, sn = math.cos(ang), math.sin(ang); P = lambda px, py: (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    top, bot = (72, 96, 136), (196, 202, 210)
    # cola doble
    gpoly(cv, [P(*p) for p in [(-240, -40), (-330, -46), (-334, -30), (-250, -20)]], (90, 110, 150), (40, 54, 80), OUT, 2)
    for zz, sh_ in ((-120, .7), (-100, 1.0)):
        gpoly(cv, [P(*p) for p in [(-300, -40), (-318, zz), (-345, zz - 4), (-336, -36)]], shade(top, 1.2 * sh_), shade(top, .6 * sh_), OUT, 2, gloss=.15)
    hull = [(210, -4), (180, -40), (60, -54), (-150, -44), (-250, -34), (-300, -40), (-306, -8), (-200, 18), (-40, 34), (110, 34), (190, 18)]
    gpoly(cv, [P(*p) for p in hull], shade(top, 1.25), bot, OUT, 2.5, gloss=.25, gpos=.25)
    cv.ln([P(200, 8), P(-40, 26), P(-200, 12)], (60, 70, 90, 140), 2)
    for xx in range(120, -200, -40): cv.ln([P(xx, -48), P(xx + 6, 28)], (0, 0, 0, 40), 1.5)
    gpoly(cv, [P(*p) for p in [(168, -40), (150, -56), (110, -58), (104, -44)]], (210, 235, 250), (60, 90, 120), OUT, 2, gloss=.8)
    for xx in (60, 20, -20, -60): cv.ell(*P(xx - 6, -34), *P(xx + 6, -22), (255, 220, 150, 200))
    # ala de gaviota + motores
    wing = [(60, -56), (20, -96), (-40, -122), (-110, -118), (-60, -92), (-10, -56)]
    gpoly(cv, [P(*p) for p in wing], shade(top, 1.4), shade(top, .65), OUT, 2, gloss=.3)
    for ex in (-6, -66):
        gpoly(cv, [P(*p) for p in [(ex + 70, -110), (ex + 58, -124), (ex - 30, -120), (ex - 30, -98), (ex + 58, -96)]], (120, 132, 150), (36, 44, 58), OUT, 2, gloss=.4)
        px, py = P(ex + 74, -110); spr(cv, glow(52 * s, (220, 225, 235), 55, 1.3), px - 52 * s, py - 52 * s)
        for i in range(3): an = a * 40 + i * TAU / 3 + ex; cv.ln([(px, py), (px + math.cos(an) * 6 * s, py + math.sin(an) * 52 * s)], (210, 210, 220, 70), 3)
        hx, hy = P(ex - 30, -108); spr(cv, glow(14 + 10 * s, (255, 140, 60), 140, 1.5), hx - 14 - 10 * s, hy - 14 - 10 * s)
    fx_, fy_ = P(-40, 30); cv.ln([P(-30, 30), P(-36, 52)], OUT, 2); cv.ell(fx_ - 14 * s, fy_ + 18 * s, fx_ + 18 * s, fy_ + 30 * s, (140, 150, 160), OUT, 1)
    if int(a * 2.5) % 2: light(cv, *P(-112, -120), (255, 60, 60), 20)
    light(cv, *P(-340, -110), (255, 255, 255), 14, 160)

# ---- barco sombreado ----
def ship(cv, x, y, s, a, ang=0.0, col=(60, 64, 70)):
    c, sn = math.cos(ang), math.sin(ang); P = lambda px, py: (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    for gx in (-80, 30, 140):
        cv.ln([P(gx, -40), P(gx, -160)], (110, 110, 116), 6 * s + 1); cv.ln([P(gx - 44, -150), P(gx + 44, -150)], (90, 90, 96), 5 * s + 1)
        cv.ln([P(gx + 44, -150), P(gx + 70, -90)], (70, 70, 76), 3 * s + 1); cv.ln([P(gx, -160), P(gx + 70, -90)], (150, 150, 150, 120), 1)
    hull = [(-270, -46), (262, -52), (226, 40), (-236, 40)]
    gpoly(cv, [P(*p) for p in hull], (118, 124, 134), (24, 26, 32), OUT, 3, gloss=.25, gpos=.12)
    gpoly(cv, [P(*p) for p in [(-252, 12), (238, 12), (226, 40), (-236, 40)]], (170, 50, 46), (70, 20, 20), None, gloss=.1)
    for hx in range(-120, 220, 60): gpoly(cv, [P(hx, -60), P(hx + 40, -60), P(hx + 40, -46), P(hx, -46)], (100, 70, 50), (50, 34, 24))
    sup = [(-230, -46), (-230, -112), (-140, -112), (-140, -46)]; gpoly(cv, [P(*p) for p in sup], (236, 236, 230), (120, 120, 118), OUT, 2, gloss=.2)
    gpoly(cv, [P(*p) for p in [(-238, -112), (-132, -112), (-136, -126), (-234, -126)]], (210, 210, 205), (140, 140, 138), OUT, 2)
    gpoly(cv, [P(*p) for p in [(-206, -126), (-202, -170), (-170, -170), (-166, -126)]], (60, 60, 64), (20, 20, 22), OUT, 2, gloss=.2)
    cv.rr(*P(-208, -174), *P(-164, -160), 2, (170, 40, 40))
    for wx in range(-220, -150, 18): cv.rr(*P(wx, -100), *P(wx + 11, -88), 2, (255, 214, 140)); cv.rr(*P(wx, -78), *P(wx + 11, -68), 2, (255, 200, 120, 200))
    wx, wy = P(-185, -94); spr(cv, glow(70 * s + 10, (255, 200, 120), 70, 1.4), wx - 70 * s - 10, wy - 70 * s - 10)
    for px_ in range(-110, 220, 34): cv.ell(*P(px_, -22), *P(px_ + 8, -14), (255, 210, 140, 180))
    light(cv, *P(140, -166), (255, 255, 230), 20, 200); light(cv, *P(255, -50), (90, 255, 120), 14, 200)
    cv.ln([P(-80, -160), P(30, -160), P(140, -166)], (120, 120, 120, 120), 1)
@elem
def e_ship(cv, x, y, s, a, roll=1.0, **k):
    ang = math.sin(a * 1.3) * .06 * roll; by = y + math.sin(a * 1.6) * 10 * roll; ship(cv, x, by, s, a, ang)
    wl = y + 26 * s; pts = [(x - 300 * s, y + 70 * s)]
    for i in range(41):
        xx = x - 300 * s + i * 600 * s / 40; pts.append((xx, wl + math.sin(xx * .05 + a * 3) * 5 * s * (1 + roll) + math.sin(xx * .13 - a * 4) * 3 * s))
    pts.append((x + 300 * s, y + 70 * s)); gpoly(cv, pts, (16, 34, 50), (8, 18, 30), None, alpha=240, gloss=.05, gpos=.05, blur=7)
    r = random.Random(int(a * 10))
    for i in range(40):
        t_ = i / 40; px = x - 260 * s + t_ * 530 * s; py = wl + r.uniform(-4, 4) * s; rr_ = r.uniform(4, 10) * s * (1 + 1.5 * (t_ > .9))
        cv.ell(px - rr_, py - rr_ * .5, px + rr_, py + rr_ * .5, (220, 236, 245, int(r.uniform(90, 200))))
    for i in range(14):
        px = x + 250 * s + r.uniform(-10, 40) * s; py = wl - r.uniform(0, 40) * s * roll; cv.ell(px - 4, py - 4, px + 4, py + 4, (235, 245, 255, 170))
@elem
def e_rogue(cv, x, y, s, a, **k):
    k_ = ease(a / 2.2); H = 540 * s * k_; base = y + 60 * s
    pts = [(-20, 1300), (-20, base)]
    for xi in range(0, 741, 12):
        d = (xi - x - 80) / (260 * s); hh = H * math.exp(-d * d) * (1 + .08 * math.sin(xi * .05 + a * 3)); lean = 90 * s * k_ * math.exp(-(d + .3) ** 2)
        pts.append((xi - lean * .3, base - hh))
    pts.append((740, base)); pts.append((740, 1300))
    gpoly(cv, pts, (70, 160, 170), (4, 14, 26), None, gloss=.12, gpos=.42)
    for i in range(1, 6): cv.ln([(p[0], p[1] + i * 26 * s * k_) for p in pts[2:-2]], (140, 210, 230, 26), 3)
    cv.ln(pts[2:-2], (210, 240, 255, 210), 4)
    crest = [p for p in pts[2:-2] if p[1] < base - H * .7]
    for i, (px, py) in enumerate(crest[::2]): cv.ell(px - 16, py - 12, px + 20, py + 10, (232, 246, 255, 210))
    r = random.Random(int(a * 12))
    for i in range(60):
        if crest: px, py = r.choice(crest); dx_, dy_ = r.uniform(-30, 60), r.uniform(-70, 10); rr_ = r.uniform(2, 6); cv.ell(px + dx_ - rr_, py + dy_ - rr_, px + dx_ + rr_, py + dy_ + rr_, (240, 250, 255, r.randint(90, 200)))
    if crest and k_ > .3: cx_, cy_ = crest[len(crest) // 2]; spr(cv, glow(120, (200, 230, 255), 70, 1.2), cx_ - 120, cy_ - 120)
    if k_ > .6: pill(cv, x + 80, max(560, base - H - 50), f'≈ {int(30 * k_)} m', CY, 24)
@elem
def e_ditch(cv, x, y, s, a, **k):
    k_ = ease(a / 2.6); px, py = x - 120 * s + 300 * s * k_, y - 220 * s + 300 * s * k_ ** 1.6
    avenger(cv, px, py, s, a, .35 * k_, prop=k_ < .9)
    if k_ > .95:
        t = a - 2.5; r = random.Random(4)
        for i in range(3): rr = t * 220 * (1 + i * .4); cv.ell(px - rr, y + 80 * s - rr * .2, px + rr, y + 80 * s + rr * .2, None, (220, 240, 255, int(max(0, 200 - rr))), 4)
        for i in range(40):
            an = r.uniform(-2.8, -.3); sp = r.uniform(200, 520); qx, qy = px + math.cos(an) * sp * t, y + 70 * s + math.sin(an) * sp * t + 600 * t * t
            if qy < y + 90 * s: rr_ = r.uniform(3, 8); cv.ell(qx - rr_, qy - rr_, qx + rr_, qy + rr_, (230, 245, 255, int(max(0, 230 - t * 140))))

SEA = lambda **kw: ('sea', kw)
SEG = [
# 0 gancho
[Sh(SEA(storm=.8), [I('ship', 360, 980, .9, pop=0), I('label', 360, 330, text='DESAPARECEN SIN RASTRO', col=RD, t='rastro')], ('rain2',), PUSH, shake=1.0),
 Sh('chart', [I('map', 360, 900, 1.0, tri=1.0, tri_t=.2, pop=0), I('big', 360, 480, text='¿QUÉ HAY DE VERDAD?', col=AM, size=50, t='verdad')], (), PUSH, tr='slam', kick=6, at='triángulo')],
# 1 la zona
[Sh('chart', [I('map', 360, 900, 1.0, tri=1.0, tri_t=-2, pop=0), I('chip', 360, 470, text='MÁS DE 1 MILLÓN DE KM²', col=AM, t='millón')], (), PUSH),
 Sh('chart', [I('map', 360, 900, 1.0, tri=1.0, tri_t=-2, traffic=True, pop=0), I('chip', 360, 470, text='UNA DE LAS RUTAS MÁS TRANSITADAS', col=CY, t=0.1)], (), FLAT, tr='zoom', at='rutas')],
# 2 Vuelo 19
[Sh(SEA(night=False), [I('formation', 420, 700, .75, pop=0, mv=[(0, 400, 720), (6, 560, 700)]), I('label', 360, 330, text='VUELO 19 · 1945', col=AM, t=0.05)], (), PUSH),
 Sh('chart', [I('map', 360, 900, 1.0, tri=1.0, tri_t=-2, f19=True, pulse=False, pop=0), I('stamp', 360, 1210, text='NUNCA REGRESARON', size=40, col=RD, t='nunca')], (), PUSH, tr='whip', at='despegaron')],
# 3 el avión de rescate
[Sh(SEA(storm=.4), [I('mariner', 380, 680, .8, pop=0), I('chip', 360, 470, text='EL AVIÓN DE RESCATE TAMBIÉN', col=RD, t='desapareció')], (), PUSH),
 Sh('chart', [I('qmark', 360, 860, 1.0, pop=0), I('stamp', 360, 1180, text='HAY UNA EXPLICACIÓN', size=40, col=GR, t='explicación')], (), PULL, tr='slam', kick=5, at='imposible')],
# 4 desorientación y combustible
[Sh(SEA(storm=.3), [I('compass', 360, 860, 1.0, pop=0), I('label', 360, 330, text='SE DESORIENTÓ', col=AM, t=0.05)], (), PUSH, punch=.08),
 Sh(SEA(storm=.9), [I('fuel', 200, 620, .8, dur=2.2, pop=0), I('ditch', 420, 880, .8, pop=0)], ('rain2',), PUSH, tr='whip', shake=1.5, at='combustible')],
# 5 explosión del rescate
[Sh(SEA(storm=.3), [I('mariner', 380, 700, .8, boom=2.6, pop=0), I('chip', 360, 470, text='VAPORES DE GASOLINA', col=AM, t='vapores')], (), PUSH, kick=0),
 Sh(SEA(storm=.3), [I('ship', 360, 1040, .6, roll=.5, pop=0), I('mariner', 360, 640, .6, boom=0.1, pop=0), I('chip', 360, 470, text='UN BARCO VIO LLAMAS', col=RD, t=0.3)], (), PULL, tr='flash', kick=8, at='barco')],
# 6 corriente, tormentas, olas
[Sh('chart', [I('map', 360, 900, 1.0, tri=1.0, tri_t=-2, gulf=True, pulse=False, pop=0)], (), PUSH),
 Sh(SEA(storm=1.0), [I('ship', 300, 1020, .55, pop=0), I('chip', 360, 470, text='TORMENTAS Y OLAS GIGANTES', col=CY, t=0.1), I('rogue', 420, 1040, 1.0, pop=0, t='olas')], ('rain2',), PUSH, tr='whip', shake=2.5, at='tormentas')],
# 7 lo más revelador
[Sh('chart', [I('bars', 360, 860, 1.0, pop=0), I('label', 360, 330, text='LO MÁS REVELADOR', col=GR, t=0.05)], (), PUSH),
 Sh('chart', [I('map', 360, 900, 1.0, tri=1.0, tri_t=-2, traffic=True, pop=0), I('stamp', 360, 1200, text='NO DESAPARECEN MÁS BARCOS', size=34, col=GR, t='desaparecen')], (), FLAT, tr='zoom', at='dicen')],
# 8 cierre
[Sh('desk', [I('books', 360, 860, 1.0, pop=0), I('chip', 360, 470, text='EXAGERADAS EN LOS AÑOS 70', col=AM, t='exageradas')], (), PUSH),
 Sh('chart', [I('qmark', 360, 860, 1.1, pop=0), I('big', 360, 480, text='EL VERDADERO MISTERIO', col=AM, size=38, t=0.1)], (), PULL, tr='slam', kick=5, at='verdadero')],
]

if __name__ == '__main__': run(SEG, KEYS)
