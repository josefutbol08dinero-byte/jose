import sys; sys.path.insert(0, '/home/user/jose/serie2'); sys.path.insert(0, '/home/user/jose/serie2/titanic')
from kit import *
import kit
_sp = importlib.util.spec_from_file_location('bmstory', '/home/user/jose/serie2/bermudas/story.py'); bm = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(bm)
import ship as SH
from ship import titanic, gpoly, gdot, ytop, FUN, BULK, BULK_TOP
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
I = bm.I; Sh = bm.Sh; ease = bm.ease; mixc = bm.mixc; pill = bm.pill; noise2 = bm.noise2
SS = R.S
CY = (90, 220, 255); RD = (236, 60, 60); AM = (255, 184, 48); GR = (110, 230, 150); WHT = (255, 255, 255); ICE = (200, 235, 255)
KEYS = {'insumergible', 'hundió', 'primer', 'viaje', 'dos', 'horas', 'cuarenta', 'minutos', 'abril', 'titanic', 'grande', 'mundo', 'nueva', 'york', 'personas',
        'once', 'vigía', 'iceberg', 'frente', 'timón', 'tarde', 'hielo', 'raspa', 'seis', 'compartimentos', 'cuatro', 'muros', 'bandeja', 'condenado',
        'error', 'botes', 'mitad', 'vacíos', 'veinte', 'popa', 'luces', 'apagan', 'parte', 'desaparecer', 'bajo', 'cero', 'murieron', 'quinientas',
        'setecientas', 'salvaron', 'restos', 'ochenta', 'profundidad', 'confianza'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.12, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5); DEEP = (1.0, 1.22, .5, .5, .5, .5)
TAU = 2 * math.pi
NOMOON = (360, -900)
HZ = 760

# ======================= fondos =======================
def bg_night(cv, lt, pan=0, horizon=HZ, day=False, storm=0.0, **k):
    moon = (150, 470) if day else NOMOON
    cv.im.paste(bm.sky_img(lt, storm, not day, horizon, moon, 0), (0, 0)); cv.im.paste(bm.ocean_img(lt, storm, not day, horizon, moon, 0), (0, horizon * SS))
    cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    if not day:
        r = random.Random(2)   # vía láctea tenue
        for i in range(160):
            x = r.uniform(0, 720); y = 120 + x * .45 + r.gauss(0, 50)
            if y < horizon - 20: cv.ell(x - .8, y - .8, x + .8, y + .8, (255, 255, 255, r.randint(40, 140)))
_BG = {}
def bg_split(cv, lt, pan=0, surf=560, **k):
    key = ('split', surf)
    if key not in _BG:
        top = bm.sky_img(0, 0, True, surf, NOMOON, 0)
        h = 1280 - surf; y = np.linspace(0, 1, h)[:, None, None]
        base = np.array((10, 40, 60), np.float32) * (1 - y) ** 1.5 + np.array((1, 5, 10), np.float32) * (1 - (1 - y) ** 1.5)
        n = noise2(720, h, 66, ((6, 3, 1.0), (14, 6, .5), (30, 12, .25)))
        col = base + (n[..., None] - .5) * 18
        im = Image.fromarray(np.clip(np.repeat(col, 720, axis=1) if col.shape[1] == 1 else col, 0, 255).astype(np.uint8), 'RGB').resize((720 * SS, h * SS), Image.BICUBIC)
        _BG[key] = (top, im)
    top, im = _BG[key]; cv.im.paste(top, (0, 0)); cv.im.paste(im, (0, surf * SS)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    for i in range(6):   # rayos de luz
        x = 80 + i * 120 + math.sin(lt * .5 + i) * 30; cv.poly([(x - 14, surf), (x + 14, surf), (x + 70, 1280), (x - 40, 1280)], (120, 200, 230, 10))
def bg_abyss(cv, lt, pan=0, floor=1010, **k):
    key = ('abyss', floor)
    if key not in _BG:
        y = np.linspace(0, 1, 1280)[:, None, None]; base = np.array((4, 16, 26), np.float32) * (1 - y) + np.array((1, 3, 6), np.float32) * y
        n = noise2(720, 1280, 77, ((5, 9, 1.0), (12, 20, .5), (30, 50, .25)))
        col = np.repeat(base, 720, axis=1) + (n[..., None] - .5) * 10
        sea = noise2(720, 1280 - floor, 78, ((20, 4, 1.0), (60, 10, .5), (160, 30, .3)))
        yy = np.linspace(0, 1, 1280 - floor)[:, None]; sand = np.array((54, 58, 52), np.float32) * (1 - yy[..., None] * .7) * (.7 + .5 * sea[..., None])
        col[floor:] = sand
        _BG[key] = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8), 'RGB').resize((720 * SS, 1280 * SS), Image.BICUBIC)
    cv.im.paste(_BG[key], (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def bg_ocean_top(cv, lt, pan=0, **k):
    if 'top' not in _BG:
        n = noise2(720, 1280, 88, ((6, 10, 1.0), (14, 24, .5), (30, 52, .25), (70, 120, .12)))
        col = np.array((4, 14, 26), np.float32) + (n[..., None] - .5) * np.array((10, 26, 40), np.float32)
        _BG['top'] = n
    n = _BG['top']; sh = int(lt * 30) % 1280
    nn = np.roll(n, sh, axis=0); col = np.array((4, 14, 26), np.float32) + (nn[..., None] - .5) * np.array((14, 30, 46), np.float32)
    rip = (np.abs(((nn * 18) % 1) - .5) < .04)[..., None] * np.array((30, 50, 70), np.float32) * .4
    cv.im.paste(Image.fromarray(np.clip(col + rip, 0, 255).astype(np.uint8), 'RGB').resize((720 * SS, 1280 * SS), Image.BICUBIC), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
kit.BG.update({'night': bg_night, 'split': bg_split, 'abyss': bg_abyss, 'otop': bg_ocean_top, 'chart': bm.bg_chart})
NIGHT = lambda **kw: ('night', kw)
def fx_frost(cv, lt, **k):
    r = random.Random(4)
    for i in range(60):
        an = r.uniform(0, TAU); d = r.uniform(.78, 1.0); x = 360 + math.cos(an) * 520 * d; y = 640 + math.sin(an) * 820 * d
        for j in range(3):
            a2 = an + math.pi + r.uniform(-.8, .8); L = r.uniform(20, 70); cv.ln([(x, y), (x + math.cos(a2) * L, y + math.sin(a2) * L)], (220, 240, 255, 70), 2)
    for i in range(70):
        x = (r.uniform(0, 720) + math.sin(lt + i) * 20); y = (r.uniform(0, 1280) + lt * r.uniform(20, 50)) % 1280; cv.ell(x - 1.5, y - 1.5, x + 1.5, y + 1.5, (255, 255, 255, 120))
def fx_snow(cv, lt, **k):
    r = random.Random(8)
    for i in range(90):
        x = (r.uniform(0, 720) + math.sin(lt * .7 + i) * 15) % 720; y = (r.uniform(0, 1280) + lt * r.uniform(8, 25)) % 1280; rr = r.uniform(1, 2.6)
        cv.ell(x - rr, y - rr, x + rr, y + rr, (200, 220, 220, r.randint(40, 120)))
kit.FX.update(frost=fx_frost, snow=fx_snow)

# ======================= utilidades del barco =======================
class Layer(R.Cv):
    def __init__(s, cv):
        s.im = Image.new('RGBA', cv.im.size, (0, 0, 0, 0)); s.d = ImageDraw.Draw(s.im, 'RGBA'); s.ox, s.oy = cv.ox, cv.oy
def Tf(x0, y0, k, ang=0.0, px=0.0, py=0.0):
    c, s_ = math.cos(ang), math.sin(ang)
    return lambda x, y: (x0 + ((x - px) * c - (y - py) * s_) * k, y0 + ((x - px) * s_ + (y - py) * c) * k)
def put(cv, lay, wl=None, wl_soft=6, tint=None):
    arr = np.array(lay.im)
    if wl is not None:
        yy = np.arange(arr.shape[0], dtype=np.float32)[:, None] / SS
        xx = np.arange(arr.shape[1], dtype=np.float32)[None, :] / SS
        edge = wl + np.sin(xx * .06) * 1.5
        k_ = np.clip((edge - yy) / wl_soft + 1, 0, 1); arr[..., 3] = (arr[..., 3] * k_).astype(np.uint8)
    if tint is not None:
        ty, col, amt = tint; yy = np.arange(arr.shape[0])[:, None] / SS; m = (yy > ty)[..., None]
        arr[..., :3] = np.where(m, (arr[..., :3] * (1 - amt) + np.array(col) * amt).astype(np.uint8), arr[..., :3])
    im = Image.fromarray(arr, 'RGBA'); cv.im.paste(im, (0, 0), im); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def reflect(cv, x0, x1, wl, a, amt=1.0, col=(255, 200, 120)):
    r = random.Random(5)
    for i in range(70):
        x = r.uniform(x0, x1); d = r.uniform(4, 150); y = wl + d; w = r.uniform(4, 14) * (1 + d / 80)
        sh = math.sin(a * 2.5 + i + d * .08) * 6; al = int(150 * amt * (1 - d / 150) * (.5 + .5 * math.sin(a * 5 + i * 1.7)))
        if al > 4: cv.ln([(x - w + sh, y), (x + w + sh, y)], col + (al,), 2)
def wake(cv, xb, xs, wl, a, sp=1.0):
    r = random.Random(int(a * 12))
    for i in range(60):
        x = r.uniform(xs - 120, xb); d = (xb - x) / max(xb - xs + 120, 1)
        y = wl + r.uniform(-2, 6); rr = r.uniform(2, 7)
        cv.ell(x - rr * 1.6, y - rr * .5, x + rr * 1.6, y + rr * .5, (210, 225, 235, int(r.uniform(60, 160) * sp * (1 - d * .5))))
    for i in range(14):
        x = xb + r.uniform(-6, 10); y = wl - r.uniform(0, 10) * sp; cv.ell(x - 3, y - 3, x + 3, y + 3, (230, 240, 250, 170))

@elem
def e_tship(cv, x, y, s, a, lights=1.0, smoke=1.0, day=False, sp=1.0, bob=1.0, dims=None, **k):
    """barco navegando: (x,y)=centro en la línea de flotación, s=escala px/u"""
    lay = Layer(cv); yy = y + math.sin(a * .9) * 1.5 * bob; ang = math.sin(a * .6) * .004 * bob
    titanic(lay, Tf(x, yy, s, ang), s, a=a, lights=lights, smoke=smoke, day=day)
    put(cv, lay, wl=y + 2)
    if lights and not day: reflect(cv, x - 480 * s, x + 470 * s, y + 4, a, lights)
    wake(cv, x + 500 * s, x - 500 * s, y + 2, a, sp)
    if dims is not None and a > dims:
        kk = ease((a - dims) / .8); x0, x1 = x - 500 * s, x + 500 * s; yd = y + 70
        xm = (x0 + x1) / 2; hw = (x1 - x0) / 2 * kk
        cv.ln([(xm - hw, yd), (xm + hw, yd)], AM, 3)
        for sx in (-1, 1): cv.ln([(xm + sx * hw, yd - 12), (xm + sx * hw, yd + 12)], AM, 3); cv.poly([(xm + sx * hw, yd), (xm + sx * (hw - 14), yd - 8), (xm + sx * (hw - 14), yd + 8)], AM)
        if kk > .6: pill(cv, xm, yd + 42, '269 METROS', AM, 26)

# ---- hundimiento ----
def sink_pose(a):
    """devuelve (fase, ángulo proa, hundimiento proa, ángulo popa, hundimiento popa, luces, roto)"""
    if a < 2.0: th = .1 + .06 * ease(a / 2.0); return th, 40 + 20 * ease(a / 2), None, None, 1.0, False
    if a < 4.7:
        f = ease((a - 2.0) / 2.7); th = .16 + .36 * f; lt = 1.0 if a < 3.5 else max(0, 1 - (a - 3.5) / .25) * (1 if int(a * 14) % 3 else .3)
        return th, 60 + 60 * f, None, None, lt, False
    t = a - 4.7
    thb = .52 + .9 * ease(t / 1.6); db = 120 + 520 * ease(t / 2.0) ** 1.4
    if t < .9: ths = .52 - .42 * ease(t / .9); ds = 120 - 50 * ease(t / .9)
    elif t < 2.2: ths = .10 + 1.38 * ease((t - .9) / 1.3); ds = 70 + 60 * ease((t - .9) / 1.3)
    else: ths = 1.48; ds = 130 + 300 * ease((t - 2.2) / 2.5) ** 1.3
    return thb, db, ths, ds, 0.0, True
SPLIT = -100
def jag(x0, sgn):
    r = random.Random(3); pts = []
    for yv in range(-160, 60, 12): pts.append((x0 + r.uniform(-14, 14), yv))
    return pts
@elem
def e_sink(cv, x, y, s, a, t0=0.0, **k):
    a = a + t0; thb, db, ths, ds, lt, broken = sink_pose(a); wl = y
    piv = (-90, 0)
    if not broken:
        lay = Layer(cv); T = Tf(x, wl + db * s - 60 * s, s, thb, *piv)
        titanic(lay, T, s, a=a, lights=lt, smoke=.4)
        put(cv, lay, wl=wl + 2)
    else:
        for part in ('bow', 'stern'):
            lay = Layer(cv)
            if part == 'bow': T = Tf(x + 40 * s, wl + db * s - 60 * s, s, thb, *piv)
            else: T = Tf(x - 20 * s, wl + ds * s - 60 * s, s, ths, *piv)
            titanic(lay, T, s, a=a, lights=0, smoke=0)
            m = Image.new('L', lay.im.size, 0); J = jag(SPLIT, 1)
            if part == 'bow': poly = J + [(600, 60), (600, -300)][::-1]; poly = [(SPLIT, -300)] + J + [(SPLIT, 80), (600, 80), (600, -300)]
            else: poly = [(SPLIT, -300)] + J + [(SPLIT, 80), (-600, 80), (-600, -300)]
            ImageDraw.Draw(m).polygon([(px * SS + cv.ox * SS, py * SS + cv.oy * SS) for px, py in (T(*p) for p in poly)], fill=255)
            arr = np.array(lay.im); arr[..., 3] = (arr[..., 3] * (np.array(m, np.float32) / 255)).astype(np.uint8); lay.im = Image.fromarray(arr, 'RGBA')
            for (px_, py_) in J[::2]:
                qx, qy = T(px_, py_)
                if qy < wl: gdot(cv, qx, qy, 10, (255, 150, 60), 120) if a - 4.7 < .8 else None
            put(cv, lay, wl=wl + 2)
    # espuma, agitación y luces reflejadas
    r = random.Random(int(a * 10))
    for i in range(50):
        px = x + r.uniform(-260, 300) * s; py = wl + r.uniform(-3, 8); rr = r.uniform(3, 9)
        cv.ell(px - rr * 1.5, py - rr * .5, px + rr * 1.5, py + rr * .5, (220, 232, 240, r.randint(60, 160)))
    if lt > 0: reflect(cv, x - 300 * s, x + 200 * s, wl + 4, a, lt)
    if broken and a - 4.7 < 1.2:
        t = a - 4.7; spx = x - 60 * s
        for i in range(30):
            an = r.uniform(-2.8, -.3); sp = r.uniform(100, 300); qx, qy = spx + math.cos(an) * sp * t, wl - 40 + math.sin(an) * sp * t + 300 * t * t
            if qy < wl: cv.ell(qx - 3, qy - 3, qx + 3, qy + 3, (255, r.randint(140, 220), 80, 200))

# ======================= iceberg =======================
def iceberg(cv, x, y, s, under=True, wl=None, seed=3):
    r = random.Random(seed)
    above = [(-130, 0), (-110, -40), (-80, -70), (-50, -120), (-20, -112), (10, -160), (40, -100), (80, -80), (110, -30), (140, 0)]
    below = [(140, 0), (190, 60), (230, 160), (200, 280), (120, 340), (0, 360), (-140, 330), (-220, 240), (-240, 120), (-180, 40), (-130, 0)]
    if under:
        bp = [(x + px * s, y + py * s) for px, py in below + above[:1]]
        gpoly(cv, bp, (120, 190, 220), (30, 80, 110), None, gloss=.1, alpha=115)
        for i in range(6):
            cx_, cy_ = r.uniform(-180, 150), r.uniform(40, 300); cv.poly([(x + (cx_ + r.uniform(-60, 60)) * s, y + (cy_ + r.uniform(-50, 50)) * s) for _ in range(3)], (180, 230, 250, 30))
    ap = [(x + px * s, y + py * s) for px, py in above]
    gpoly(cv, ap, (250, 254, 255), (150, 190, 215), None, gloss=.2, gpos=.2)
    for i in range(5):
        j = r.randint(1, len(above) - 3); p0, p1 = above[j], above[j + 1]; cv.poly([(x + p0[0] * s, y + p0[1] * s), (x + p1[0] * s, y + p1[1] * s), (x + (p0[0] + p1[0]) / 2 * s + r.uniform(-20, 20) * s, y - 6 * s)], (120, 170, 210, 70))
    cv.ln(ap, (255, 255, 255, 160), 2)

@elem
def e_berg(cv, x, y, s, a, grow=0.0, under=False, **k):
    sc = s * (1 if not grow else .15 + .85 * ease(a / grow))
    spr(cv, glow(200 * sc, (180, 220, 255), 40, 1.2), x - 200 * sc, y - 120 * sc - 200 * sc)
    iceberg(cv, x, y, sc, under=under)
    cv.ln([(x - 160 * sc, y + 2), (x + 170 * sc, y + 2)], (230, 245, 255, 120), 2)

@elem
def e_crow(cv, x, y, s, a, **k):
    # vista desde la cofa: proa del Titanic abajo, mástil a la izquierda
    gpoly(cv, [(140, 1280), (330, 900), (390, 900), (580, 1280)], (40, 34, 30), (8, 6, 6), None, gloss=.05)
    cv.ln([(330, 900), (140, 1280)], (200, 180, 140, 120), 3); cv.ln([(390, 900), (580, 1280)], (200, 180, 140, 120), 3)
    for i in range(1, 9):
        f = i / 9; cv.ln([(330 - 190 * f, 900 + 380 * f), (330 - 190 * f, 880 + 380 * f)], (200, 190, 160, 80), 2); cv.ln([(390 + 190 * f, 900 + 380 * f), (390 + 190 * f, 880 + 380 * f)], (200, 190, 160, 80), 2)
    cv.ln([(360, 900), (360, 1280)], (160, 140, 110, 90), 2)
    gpoly(cv, [(70, 1280), (84, 300), (100, 300), (120, 1280)], (150, 120, 84), (40, 30, 20), None, gloss=.3, horiz=True)
    gpoly(cv, [(20, 640), (170, 640), (160, 760), (30, 760)], (90, 74, 56), (30, 24, 18), (10, 8, 6), 3, gloss=.2)
    # vigía (silueta)
    cv.ell(110, 560, 150, 604, (22, 22, 26)); cv.poly([(96, 640), (106, 600), (156, 600), (166, 640)], (22, 22, 26)); cv.rr(108, 556, 152, 568, 4, (30, 30, 36))
    if a > 1.5:
        k_ = ease((a - 1.5) / .3); cv.ln([(168, 610), (230 + 30 * k_, 590)], (22, 22, 26), 10)

# ======================= vista cenital: el giro =======================
def plan(cv, cx, cy, k, ang, a, dmg=0.0):
    c, s_ = math.cos(ang), math.sin(ang)
    T = lambda u, v: (cx + (v * c - u * s_) * k * -1 * -1 if False else cx + (-u * s_ + v * c) * k, cy + (-u * c - v * s_) * k)
    hull = [(500, 0), (430, 34), (320, 50), (-380, 50), (-460, 40), (-498, 18), (-498, -18), (-460, -40), (-380, -50), (320, -50), (430, -34)]
    cv.poly([(px + 10, py + 14) for px, py in (T(*p) for p in hull)], (0, 0, 0, 110))
    gpoly(cv, [T(*p) for p in hull], (40, 40, 46), (14, 14, 16), (6, 6, 8), 2, gloss=.1, horiz=True)
    deck = [(470, 0), (420, 28), (320, 42), (-380, 42), (-450, 34), (-486, 14), (-486, -14), (-450, -34), (-380, -42), (320, -42), (420, -28)]
    gpoly(cv, [T(*p) for p in deck], (214, 178, 124), (160, 126, 84), None, gloss=.1, horiz=True)
    for u in range(460, -480, -14): cv.ln([T(u, -40), T(u, 40)], (120, 90, 60, 50), 1)
    sup = [(330, 30), (-310, 30), (-310, -30), (330, -30)]; gpoly(cv, [T(*p) for p in sup], (240, 240, 232), (190, 190, 182), (120, 120, 120), 1, gloss=.2, horiz=True)
    for u0, u1 in ((292, 172), (130, 88), (30, -10), (-80, -120), (-190, -250)): gpoly(cv, [T(u0, 18), T(u1, 18), T(u1, -18), T(u0, -18)], (236, 236, 230), (196, 196, 190), (90, 90, 90), 1, gloss=.1)
    for u in (235, 218, 201, 184, -30, -47, -190, -207):
        for v in (-40, 40): gpoly(cv, [T(u + 8, v - 5), T(u - 8, v - 5), T(u - 8, v + 5), T(u + 8, v + 5)], (255, 255, 255), (200, 200, 200), None)
    for fx in FUN:
        px, py = T(fx, 0); r = 15 * k; cv.ell(px - r, py - r, px + r, py + r, (214, 160, 80), (40, 30, 20), 2); cv.ell(px - r * .7, py - r * .7, px + r * .7, py + r * .7, (20, 20, 22))
    for mu in (365, -345): px, py = T(mu, 0); cv.ell(px - 4, py - 4, px + 4, py + 4, (150, 120, 80))
    if dmg > 0:
        n = int(14 * dmg)
        for i in range(n):
            u = 470 - i * 22; p0, p1 = T(u, 46), T(u - 14, 47); cv.ln([p0, p1], (255, 70, 60), 5)
    return T
@elem
def e_turn(cv, x, y, s, a, **k):
    # el barco avanza hacia arriba y gira a babor (izquierda); el iceberg roza estribor
    t = ease(a / 4.0); ang = -.32 * ease((a - .6) / 3.0)
    cx = x - 30 * t; cy = y + 520 - 300 * t
    bx, by = x + 112, y
    r = random.Random(4)
    for i in range(50):   # estela
        u = -500 - i * 14; px, py = cx + (-u * math.sin(ang)) * s, cy + (-u * math.cos(ang)) * s
        w_ = (30 + i * 1.5) * s; cv.ell(px - w_, py - 5, px + w_, py + 5, (200, 220, 235, max(0, 90 - i * 2)))
    # iceberg en planta
    pts = [(bx + math.cos(an) * (70 + 18 * math.sin(an * 3 + 1)) , by + math.sin(an) * (60 + 14 * math.cos(an * 4))) for an in [i / 20 * TAU for i in range(20)]]
    cv.poly([(px + 8, py + 12) for px, py in pts], (0, 0, 0, 100)); cv.poly([(bx + (px - bx) * 1.4, by + (py - by) * 1.4) for px, py in pts], (90, 150, 190, 70))
    gpoly(cv, pts, (250, 254, 255), (160, 200, 225), (220, 240, 255), 2, gloss=.2)
    dmg = ease((a - 2.6) / 1.6)
    T = plan(cv, cx, cy, s, ang, a, dmg)
    if 2.6 < a < 4.4:
        for i in range(10):
            px, py = bx - 70 + r.uniform(-10, 10), by + 40 + r.uniform(-20, 30); gdot(cv, px, py, 16, (255, 220, 160), 200)
    # flechas de giro
    if a > .6:
        k_ = ease((a - .6) / .6); px, py = T(560, 0); cv.ln([(px, py), (px - 70 * k_, py - 30 * k_)], AM, 6)
        cv.poly([(px - 70 * k_, py - 30 * k_), (px - 50 * k_, py - 40 * k_), (px - 56 * k_, py - 14 * k_)], AM)

# ======================= vista submarina del choque =======================
@elem
def e_scrape(cv, x, y, s, a, **k):
    surf = 560; k_ = s; gx1 = 470 - 260 * ease((a - .3) / 4.5); ox = 520 - gx1 * k_
    lay = Layer(cv); T = Tf(ox, surf, k_); titanic(lay, T, k_, a=a, lights=1, smoke=0)
    for i, gx in enumerate(range(470, int(gx1), -16)):
        yv = 16 + 6 * math.sin(gx * .1); p0 = T(gx, yv); p1 = T(gx - 11, yv + 3)
        lay.ln([p0, p1], (20, 0, 0), 3); lay.ln([p0, p1], (255, 120, 60, 160), 1)
    put(cv, lay, tint=(surf, (10, 60, 90), .45))
    bxs = 610
    iceberg(cv, bxs, surf, .62, under=True)
    cv.rr(0, surf * 1 + 1, 720, 1280, 0, (20, 80, 120, 50))
    cx, cy = T(gx1, 18)
    if a > .3 and gx1 > 220:
        r = random.Random(int(a * 20))
        for i in range(14): an = r.uniform(-3.1, 0); d = r.uniform(5, 50); gdot(cv, cx + math.cos(an) * d, cy + math.sin(an) * d, 8, (255, 210, 150), 220)
        for i in range(10): bx_, by_ = cx + r.uniform(-30, 30), cy - ((a * 80 + i * 30) % 120); cv.ell(bx_ - 3, by_ - 3, bx_ + 3, by_ + 3, None, (200, 240, 255, 160), 1)
    cv.ln([(0, surf), (720, surf)], (180, 220, 255, 140), 2)

@elem
def e_xray(cv, x, y, s, a, mode='open', **k):
    surf = y
    if mode == 'open':
        fl = [min(1, max(0, (a - .2 - i * .25) / 1.6)) * (.95 - .1 * i) for i in range(6)] + [0] * 10; ang = .0
    else:
        base = [1, 1, 1, 1, 1, .9]; fl = base + [0] * 10; ang = .06 * ease(a / 4.5)
        for j in range(6, 11):
            st = .3 + (j - 6) * .8; fl[j] = min(1, max(0, (a - st) / 1.0))
        for i in range(6): fl[i] = 1.15
    lay = Layer(cv); T = Tf(x, surf + 8 * s + ang * 300 * s, s, ang); titanic(lay, T, s, a=a, lights=.6, smoke=0, xray=1.0, flood=fl)
    put(cv, lay)
    for i in range(16):
        xr = 500 if i == 0 else BULK[i - 1]; xl = BULK[i] if i < 15 else -462; px, py = T((xr + xl) / 2, 58)
        on = fl[i] > .05; cv.tx(px, py, str(i + 1), 16, RD if on else (150, 190, 220))
        if on and mode == 'open':
            q = [T(xr, 41), T(xl, 41), T(xl, BULK_TOP[min(i, 14)]), T(xr, BULK_TOP[min(i, 14)])]; cv.ln(q + [q[0]], (255, 70, 60, int(160 + 80 * math.sin(a * 6))), 3)
    if mode == 'spill':
        for j in range(5, 10):
            if 0 < fl[j + 1] < 1:
                px, py = T(BULK[j], BULK_TOP[j] - 2)
                for q in range(8): qy = py + q * 8; cv.ell(px - 10 - q, qy - 3, px + 2, qy + 3, (120, 200, 255, 200))
    cv.ln([(0, surf), (720, surf)], (120, 200, 255, 120), 2)
    if mode == 'spill': cv.ln([(0, surf), (720, surf)], (120, 200, 255, 80), 1)

# ======================= botes =======================
@elem
def e_people(cv, x, y, s, a, **k):
    n, cols = 44, 11; cap = 24; saved = 0
    plate_w = cols * 52 + 40; cv.rr(x - plate_w / 2, y - 150, x + plate_w / 2, y + 180, 18, (4, 10, 20, 225), (90, 140, 190), 2)
    for i in range(n):
        cx_ = x - (cols - 1) * 26 + (i % cols) * 52; cy_ = y - 90 + (i // cols) * 66; kk = ease((a - i * .02) / .3)
        if kk <= 0: continue
        inb = i < cap and a > 1.2; col = GR if inb else ((220, 220, 230) if a < 1.2 else (200, 70, 70))
        cv.ell(cx_ - 9 * kk, cy_ - 22 * kk, cx_ + 9 * kk, cy_ - 4 * kk, col); cv.rr(cx_ - 13 * kk, cy_ - 2, cx_ + 13 * kk, cy_ + 24 * kk, 8, col)
    cv.tx(x, y + 150, 'CADA FIGURA ≈ 50 PERSONAS', 18, (170, 190, 210))
    if a > 1.4:
        pill(cv, x - 150, y - 190, 'BOTES: 1.178 PLAZAS', GR, 22); pill(cv, x + 160, y - 190, 'A BORDO: 2.224', RD, 22)
@elem
def e_lower(cv, x, y, s, a, **k):
    k_ = s; low = 62 * ease((a - .1) / 2.2)
    T = lambda xx, yy: (360 + (xx - 232) * k_, y + yy * k_)
    lay = Layer(cv); titanic(lay, T, k_, a=a, lights=1, smoke=0, lower=low); put(cv, lay, wl=y + 2)
    yb0 = ytop(235) - 24; by = yb0 - 6 + low
    # cabos desde los pescantes
    for dx in (-3, 13):
        cv.ln([T(235 + dx, yb0 - 13), T(235 + (dx - 5 if dx < 0 else dx - 5), by - 3)], (220, 210, 190, 200), 2)
    bp = [T(222, by - 4), T(248, by - 4), T(245, by + 3), T(225, by + 3)]
    cv.poly([(px + 6, py + 10) for px, py in bp], (0, 0, 0, 120))
    gpoly(cv, bp, (255, 255, 250), (160, 160, 154), (20, 20, 20), 2, gloss=.3)
    for dx in (227, 232, 241):
        px, py = T(dx, by - 4); cv.ell(px - 7, py - 16, px + 7, py - 2, (34, 30, 30)); cv.rr(px - 9, py - 4, px + 9, py + 2, 3, (60, 50, 44))
    lx, ly = T(246, by - 8); gdot(cv, lx, ly, 30, (255, 200, 120), 200); cv.ell(lx - 3, ly - 4, lx + 3, ly + 4, (255, 230, 170))
    cv.ln([T(222, by + 6), T(248, by + 6)], (0, 0, 0, 0), 1)
    reflect(cv, 0, 720, y + 4, a, .8)
    # bengalas de socorro (estrellas blancas que caen)
    for i, (t0, rx) in enumerate(((.3, 520), (2.0, 230), (3.6, 600))):
        t = a - t0
        if 0 < t < 2.6:
            if t < .5: py = 720 - 540 * ease(t / .5); gdot(cv, rx, py, 12, (255, 255, 240), 230); cv.ln([(rx, py), (rx, py + 40)], (255, 240, 200, 120), 2)
            else:
                tt = t - .5; fade = max(0, 1 - tt / 2.1)
                spr(cv, glow(300, (220, 230, 255), int(70 * max(0, 1 - tt / 1.2)), 1.2), rx - 300, 180 - 300)
                for j in range(16):
                    an = j / 16 * TAU + i; d = 110 * ease(tt / .6) * (.7 + .3 * ((j * 7) % 3) / 2)
                    qx, qy = rx + math.cos(an) * d, 180 + math.sin(an) * d * .8 + 70 * tt * tt
                    cv.ln([(qx, qy), (qx - math.cos(an) * 18, qy - math.sin(an) * 14 - 10)], (255, 250, 220, int(140 * fade)), 2)
                    gdot(cv, qx, qy, 9, (255, 250, 230), int(240 * fade))

# ======================= frío y cifras =======================
@elem
def e_thermo(cv, x, y, s, a, **k):
    v = 1 - ease(a / 1.6); H = 360 * s
    cv.rr(x - 26 * s, y - H / 2, x + 26 * s, y + H / 2, 26 * s, (230, 240, 250, 60), (220, 240, 255), 3); cv.ell(x - 44 * s, y + H / 2 - 30 * s, x + 44 * s, y + H / 2 + 58 * s, (60, 140, 255), (220, 240, 255), 3)
    lvl = y + H / 2 - (H * .25 + H * .6 * v); cv.rr(x - 12 * s, lvl, x + 12 * s, y + H / 2 + 10, 10, (60, 140, 255))
    for i in range(8): yy = y - H / 2 + 30 + i * 40 * s; cv.ln([(x + 30 * s, yy), (x + 48 * s, yy)], (220, 240, 255), 2)
    cv.tx(x + 230 * s, y, '-2 °C', int(70 * s), ICE, sh=(0, 0, 0, 200))
@elem
def e_debris(cv, x, y, s, a, **k):
    r = random.Random(12)
    for i in range(40):
        px = r.uniform(20, 700); d = r.uniform(0, 1); py = y + d * 380; sc = .4 + d
        bob = math.sin(a * 1.5 + i) * 3
        if r.random() < .35: cv.rr(px - 12 * sc, py - 4 * sc + bob, px + 12 * sc, py + 4 * sc + bob, 2, (110, 80, 50, 220))
        elif r.random() < .6: cv.rr(px - 8 * sc, py - 5 * sc + bob, px + 8 * sc, py + 5 * sc + bob, 3, (230, 225, 210, 230))
        else: cv.ell(px - 4 * sc, py - 4 * sc + bob, px + 4 * sc, py + 4 * sc + bob, (30, 30, 34, 230))
        cv.ln([(px - 16 * sc, py + 6 * sc + bob), (px + 16 * sc, py + 6 * sc + bob)], (200, 220, 230, 60), 1)
@elem
def e_lifeboat(cv, x, y, s, a, **k):
    bob = math.sin(a * 1.3) * 3; ang = math.sin(a) * .04
    gpoly(cv, [(x - 90 * s, y - 10 * s + bob), (x + 90 * s, y - 14 * s + bob), (x + 70 * s, y + 16 * s + bob), (x - 70 * s, y + 16 * s + bob)], (250, 250, 246), (150, 150, 146), (20, 20, 20), 2, gloss=.25)
    for i in range(5): px = x - 60 * s + i * 30 * s; cv.ell(px - 8 * s, y - 34 * s + bob, px + 8 * s, y - 18 * s + bob, (34, 30, 30)); cv.rr(px - 10 * s, y - 20 * s + bob, px + 10 * s, y - 6 * s + bob, 4, (50, 50, 60))
    gdot(cv, x + 60 * s, y - 40 * s + bob, 26 * s, (255, 200, 120), 200); cv.ln([(x + 60 * s, y - 14 * s + bob), (x + 60 * s, y - 40 * s + bob)], (40, 40, 40), 2)
    for i in range(3):
        bx, by = x - 40 * s + i * 40 * s, y - 40 * s - ((a * 20 + i * 15) % 40); cv.ell(bx - 6, by - 4, bx + 6, by + 4, (230, 240, 255, int(60 * (1 - ((a * 20 + i * 15) % 40) / 40))))

# ======================= mapa de la ruta =======================
NA = [(-80, 32), (-80, 35.2), (-76, 35.5), (-75.6, 38), (-74, 40.5), (-72, 41), (-70, 41.6), (-70.6, 42.6), (-70.2, 43.7), (-67, 44.7), (-66, 43.8), (-64, 44.5), (-61, 45.3),
      (-60, 46.2), (-62, 47), (-65, 48.5), (-66, 50), (-60, 50.2), (-57, 51.5), (-56, 53.5), (-60, 56), (-62, 58), (-80, 58)]
NFL = [(-59.3, 47.6), (-56, 47.6), (-53.6, 46.6), (-52.6, 47.6), (-53.4, 49.2), (-55.7, 51.6), (-57.5, 50.4), (-59, 48.5)]
GB = [(-5.7, 50.0), (-3, 50.4), (1.4, 51.2), (1.7, 52.7), (0, 53.5), (-1.6, 55.6), (-2, 57.6), (-3.4, 58.6), (-5, 58.6), (-6.2, 56.3), (-4.9, 55), (-3.1, 54), (-4.5, 53.3), (-5.3, 51.7), (-3.0, 51.4)]
IRL = [(-6, 52.2), (-6.2, 53.9), (-7.5, 55.3), (-10, 54.2), (-10.4, 51.6), (-8, 51.6)]
FR = [(2, 51), (1.5, 50.3), (-1.6, 49.7), (-1.9, 48.6), (-4.7, 48.4), (-2.5, 47.3), (-1.2, 46), (-1.8, 43.4), (-9, 43.2), (-8.9, 37), (-6, 36.9), (8, 36), (8, 51)]
SOU, CHE, QUE, NYC, WRK = (-1.4, 50.9), (-1.6, 49.65), (-8.3, 51.85), (-74.0, 40.7), (-49.95, 41.73)
def MPT(x, y):
    K = 9.4
    return lambda lo, la: (x + (lo + 36.5) * K * .72, y - (la - 46) * K)
@elem
def e_route(cv, x, y, s, a, **k):
    P = MPT(x, y)
    for poly in (NA, NFL, GB, IRL, FR): bm.land(cv, P, poly)
    route = [SOU, CHE, QUE, (-30, 47.5), (-45, 43.5), WRK]
    rp = [P(*p) for p in route]; fr = ease(a / 3.2); n = 80; pts = [bm.along(rp, i / n * fr) for i in range(int(n * fr) + 1)]
    for i in range(0, len(pts) - 1, 2): cv.ln([pts[i], pts[i + 1]], AM, 4)
    rest = [P(*WRK), P(-62, 40.5), P(*NYC)]; cv.ln([rest[0], rest[1], rest[2]], (255, 255, 255, 60), 2)
    for (lo, la), nm, dx, dy in ((SOU, 'SOUTHAMPTON', 0, -26), (CHE, 'CHERBURGO', 0, 26), (QUE, 'QUEENSTOWN', -14, 24), (NYC, 'NUEVA YORK', 0, 28)):
        px, py = P(lo, la); cv.ell(px - 6, py - 6, px + 6, py + 6, WHT, AM, 2); cv.tx(px + dx, py + dy, nm, 20, WHT, a='lm' if dx > 0 else ('rm' if dx < 0 else 'mm'), sh=(0, 0, 0, 200))
    if len(pts) > 1:
        px, py = pts[-1]; spr(cv, glow(26, AM, 230, 1.4), px - 26, py - 26)
    if fr >= 1:
        px, py = P(*WRK); k2 = ease((a - 3.2) / .4); cv.ln([(px - 14 * k2, py - 14 * k2), (px + 14 * k2, py + 14 * k2)], RD, 5); cv.ln([(px - 14 * k2, py + 14 * k2), (px + 14 * k2, py - 14 * k2)], RD, 5)
        cv.tx(px, py + 30, '14 ABRIL', 18, RD, sh=(0, 0, 0, 200))

# ======================= el pecio =======================
@elem
def e_wreck(cv, x, y, s, a, **k):
    floor = 1010; lay = Layer(cv)
    T = Tf(360 - 250 * s, floor - 6, s, .05)
    titanic(lay, T, s, a=a, lights=0, smoke=0, rust=1.0, boats=0)
    arr = np.array(lay.im); yy = np.arange(arr.shape[0])[:, None] / SS; xx = np.arange(arr.shape[1])[None, :] / SS
    xb = T(-10, 0)[0]; arr[..., 3] = np.where((xx < xb) | (yy > floor + 6 + np.sin(xx * .05) * 4), 0, arr[..., 3]).astype(np.uint8)
    # oscurecer con la distancia a la luz
    lx, ly = 170 + 50 * math.sin(a * .4), 600
    d = np.sqrt((xx - lx) ** 2 + (yy - ly) ** 2); f = np.clip(1.4 - d / 650, .45, 1.15)[..., None]
    arr[..., :3] = (arr[..., :3] * f).astype(np.uint8); im = Image.fromarray(arr, 'RGBA'); cv.im.paste(im, (0, 0), im); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    r = random.Random(7)
    for i in range(40):   # rusticles
        u = r.uniform(-5, 480); px, py = T(u, r.choice([ytop(u) + 4, 8, 20])); L = r.uniform(6, 20) * s
        cv.ln([(px, py), (px + r.uniform(-2, 2), py + L)], (150, 80, 40, 200), 3)
    for i in range(30): px = r.uniform(xb, 720); cv.ell(px - 30, floor + r.uniform(-4, 10), px + 30, floor + r.uniform(10, 24), (60, 64, 58, 120))
    cv.poly([(lx - 30, ly), (lx + 30, ly), (x + 300, floor + 60), (x - 200, floor + 60)], (160, 220, 240, 18))
    spr(cv, glow(90, (200, 240, 255), 160, 1.4), lx - 90, ly - 90)
    # submarino
    sx, sy = lx - 40, ly - 30
    gpoly(cv, [(sx - 30, sy - 50), (sx + 10, sy - 50), (sx + 14, sy - 34), (sx - 34, sy - 34)], (220, 60, 50), (120, 30, 24), (20, 20, 20), 2, gloss=.3)
    gpoly(cv, [(sx - 70, sy - 34), (sx + 40, sy - 34), (sx + 62, sy - 10), (sx + 50, sy + 20), (sx - 70, sy + 22), (sx - 84, sy - 6)], (250, 250, 246), (130, 130, 126), (20, 20, 20), 2, gloss=.35)
    cv.ell(sx + 34, sy - 16, sx + 54, sy + 4, (40, 90, 120), (20, 20, 20), 2); cv.rr(sx - 100, sy - 10, sx - 80, sy + 8, 4, (80, 80, 80), (20, 20, 20), 2)
    for q in range(3): cv.ln([(sx - 60 + q * 30, sy + 22), (sx - 60 + q * 30, sy + 32)], (60, 60, 60), 3)
@elem
def e_vs(cv, x, y, s, a, **k):
    lay = Layer(cv); titanic(lay, Tf(x + 90, y, s), s, a=a, lights=.7, smoke=.5); put(cv, lay, wl=y + 2)
    reflect(cv, x + 90 - 480 * s, x + 90 + 470 * s, y + 4, a, .7)
    iceberg(cv, x - 210, y, .55, under=False)

# =====================================================================
# ======================= V2: escenas completas =======================
# =====================================================================
from figs import figure
def fig(cv, x, y, h, kind, a, pose='stand', **kw): figure(cv, x, y, h, kind, a=a, pose=pose, **kw)
def wall_light(cv, x, y, r=120, col=(255, 200, 120), al=90): spr(cv, glow(r, col, al, 1.3), x - r, y - r)

# ---- proa de cerca ----
@elem
def e_bow(cv, x, y, s, a, **k):
    k_ = s; x0 = 640 - 500 * k_ + math.sin(a * .5) * 6
    lay = Layer(cv); titanic(lay, Tf(x0, y + math.sin(a * .8) * 2, k_, math.sin(a * .6) * .004), k_, a=a, lights=1, smoke=.8); put(cv, lay, wl=y + 2)
    reflect(cv, 0, 640, y + 4, a, 1.0)
    r = random.Random(int(a * 15)); bx = x0 + 500 * k_
    for i in range(70):   # ola de proa
        d = r.uniform(0, 1); px = bx - d * 380 + r.uniform(-8, 8); py = y + r.uniform(-4, 10) - (1 - d) * 26 * r.random(); rr = r.uniform(3, 10) * (1.4 - d)
        cv.ell(px - rr * 1.4, py - rr * .6, px + rr * 1.4, py + rr * .6, (225, 238, 246, int(r.uniform(80, 200) * (1 - d * .6))))
    for i in range(24): px = bx + r.uniform(-20, 10); py = y - r.uniform(0, 50); cv.ell(px - 2, py - 2, px + 2, py + 2, (240, 248, 255, 160))

# ---- muelle de Southampton ----
def tug(cv, x, y, s, a, face=1):
    gpoly(cv, [(x - 90 * s * face, y - 22 * s), (x + 80 * s * face, y - 26 * s), (x + 70 * s * face, y + 8 * s), (x - 80 * s * face, y + 8 * s)], (40, 40, 44), (12, 12, 14), OUT, 2, gloss=.15)
    gpoly(cv, [(x - 40 * s * face, y - 22 * s), (x + 20 * s * face, y - 22 * s), (x + 20 * s * face, y - 48 * s), (x - 40 * s * face, y - 48 * s)], (230, 222, 200), (170, 160, 140), OUT, 1.5)
    gpoly(cv, [(x - 10 * s * face, y - 48 * s), (x + 6 * s * face, y - 48 * s), (x + 4 * s * face, y - 90 * s), (x - 12 * s * face, y - 90 * s)], (220, 80, 40), (120, 40, 20), OUT, 1.5, horiz=True)
    cv.rr(x - 13 * s * face, y - 92 * s, x + 7 * s * face, y - 80 * s, 1, (20, 20, 20))
    for j in range(8):
        ph = (a * .4 + j / 8) % 1; gdot(cv, x - 2 * s * face - ph * 120 * s * face, y - 100 * s - ph * 70 * s, (8 + ph * 30) * s, (70, 70, 70), int(140 * (1 - ph)))
@elem
def e_dock(cv, x, y, s, a, **k):
    wl = 960; k_ = .82; x0 = 360 + 20 * ease(a / 8)
    lay = Layer(cv); titanic(lay, Tf(x0, wl, k_), k_, a=a, day=True, lights=0, smoke=1.0); put(cv, lay, wl=wl + 2)
    # banderines
    for q in range(40):
        u = 500 - q * 25; px, py = Tf(x0, wl, k_)(u, -236 + abs(u) * .02 if u > -350 else -200)
    tug(cv, x0 + 560 * k_, wl + 6, .7, a, 1); tug(cv, x0 - 520 * k_, wl + 6, .7, a + 1, -1)
    cv.ln([(x0 + 500 * k_, wl - 30), (x0 + 520 * k_, wl - 10)], (60, 50, 40), 2)
    # muelle
    gpoly(cv, [(-20, 1040), (740, 1010), (740, 1300), (-20, 1300)], (150, 146, 136), (70, 66, 60), (40, 38, 34), 3, gloss=.12, gpos=.05)
    for i in range(12): bx = 30 + i * 62; cv.rr(bx - 7, 1020 - i * 2.5, bx + 7, 1040 - i * 2.5, 3, (30, 30, 32))
    r = random.Random(4); kinds = ['gent', 'lady', 'poor', 'poorw', 'lady2', 'sailor', 'child', 'girl']
    crowd = sorted([(r.uniform(-10, 730), r.uniform(1080, 1250), r.choice(kinds), r.random()) for _ in range(46)], key=lambda t: t[1])
    for px, py, kd, ph in crowd:
        h = (60 + (py - 1080) * .55) * (.62 if kd in ('child', 'girl') else 1)
        fig(cv, px, py, h, kd, a, pose='wave' if ph < .6 else 'stand', phase=ph * 9, face=1 if ph < .5 else -1)
    for i in range(7):   # gaviotas
        gx = (i * 140 + a * (30 + i * 6)) % 820 - 50; gy = 300 + i * 40 + math.sin(a + i) * 12; fl = math.sin(a * 8 + i) * 8
        cv.ln([(gx - 14, gy - fl), (gx, gy), (gx + 14, gy - fl)], (240, 240, 240), 3)

# ---- gran escalera de primera clase ----
@elem
def e_stair(cv, x, y, s, a, **k):
    kit._grad(cv, (60, 36, 18), (24, 14, 8))
    for i in range(7):   # paneles de roble
        px = 10 + i * 104
        gpoly(cv, [(px, 300), (px + 92, 300), (px + 92, 1280), (px, 1280)], (120, 78, 40), (70, 44, 22), (40, 24, 12), 2, gloss=.08, horiz=True)
        cv.rr(px + 12, 340, px + 80, 560, 6, None, (170, 120, 70), 2); cv.rr(px + 12, 600, px + 80, 880, 6, None, (170, 120, 70), 2)
    # cúpula de hierro y cristal
    cv.ell(-80, -260, 800, 330, (40, 30, 20)); cv.ell(-50, -230, 770, 300, (190, 200, 190))
    spr(cv, glow(420, (255, 250, 230), 140, 1.2), 360 - 420, 40 - 420)
    for i in range(1, 12): an = math.pi * i / 12; cv.ln([(360, 300), (360 - math.cos(an) * 410, 300 - math.sin(an) * 530)], (60, 50, 40), 4)
    for rr_ in (120, 240, 340): cv.ell(360 - rr_ * 1.1, 300 - rr_ * 1.2, 360 + rr_ * 1.1, 300 + rr_ * 1.2, None, (60, 50, 40), 4)
    cv.ell(-50, -230, 770, 300, None, (90, 70, 40), 8)
    # lámpara de araña
    cv.ln([(360, 300), (360, 380)], (180, 150, 80), 3)
    for j in range(8):
        an = j / 8 * TAU + a * .2; px = 360 + math.cos(an) * 70; py = 400 + math.sin(an) * 14; cv.ln([(360, 392), (px, py)], (200, 170, 90), 2); gdot(cv, px, py, 18, (255, 230, 170), 230)
    wall_light(cv, 360, 400, 200, (255, 220, 160), 70)
    # reloj "Honor y Gloria"
    gpoly(cv, [(250, 560), (470, 560), (470, 760), (250, 760)], (140, 92, 50), (80, 50, 24), (40, 24, 12), 3, gloss=.15)
    cv.ell(320, 600, 400, 680, (240, 230, 200), (60, 40, 20), 3)
    for i in range(12): an = i / 12 * TAU; cv.ln([(360 + math.cos(an) * 30, 640 + math.sin(an) * 30), (360 + math.cos(an) * 36, 640 + math.sin(an) * 36)], (40, 30, 20), 2)
    cv.ln([(360, 640), (360 + math.cos(a * .5) * 22, 640 + math.sin(a * .5) * 22)], (20, 20, 20), 3); cv.ln([(360, 640), (360, 612)], (20, 20, 20), 3)
    for sx in (-1, 1): cv.poly([(360 + sx * 50, 700), (360 + sx * 100, 610), (360 + sx * 104, 700)], (200, 170, 100, 160))
    # escalera
    top_y, bot_y = 790, 1280
    for i in range(16):
        f0, f1 = i / 16, (i + 1) / 16; y0 = top_y + (bot_y - top_y) * f0; y1 = top_y + (bot_y - top_y) * f1; w0 = 150 + 220 * f0; w1 = 150 + 220 * f1
        gpoly(cv, [(360 - w0, y0), (360 + w0, y0), (360 + w1, y1), (360 - w1, y1)], (180, 130, 80), (110, 74, 40), None, gloss=.25, gpos=.15)
        cv.ln([(360 - w1, y1), (360 + w1, y1)], (60, 36, 18), 3)
    cv.poly([(360 - 70, 790), (360 + 70, 790), (360 + 170, 1280), (360 - 170, 1280)], (120, 30, 34, 120))
    for sx in (-1, 1):   # balaustrada de hierro forjado y pasamanos
        base = [(360 + sx * 150, 790), (360 + sx * 370, 1280)]
        for i in range(14):
            f = (i + .5) / 14; px = 360 + sx * (150 + 220 * f); py = 790 + 490 * f
            for q in range(3): cv.ell(px - 9 - q * 2, py - 70 + q * 22, px + 9 + q * 2, py - 54 + q * 22, None, (30, 26, 22), 3)
        cv.ln([(px_ - 0, py_ - 80) for px_, py_ in base], (70, 44, 22), 16); cv.ln([(px_, py_ - 84) for px_, py_ in base], (180, 130, 80), 5)
    # querubín con antorcha
    cv.rr(360 + 360 - 30, 1150, 360 + 360 + 10, 1280, 4, (90, 60, 30))
    gdot(cv, 704, 1060, 60, (255, 220, 160), 200); cv.ell(690, 1080, 716, 1110, (170, 140, 80)); cv.rr(686, 1106, 716, 1150, 6, (160, 130, 70))
    # gente elegante
    for i, (px, py, kd, pose, fc) in enumerate(((250, 1000, 'gent', 'walk', 1), (310, 1000, 'lady', 'walk', 1), (480, 1120, 'lady2', 'stand', -1), (540, 1130, 'gent', 'stand', -1), (150, 1230, 'gent', 'stand', 1), (220, 1240, 'lady', 'stand', 1), (390, 880, 'gent', 'stand', 1))):
        fig(cv, px + (14 * a if pose == 'walk' else 0), py - (30 * a if pose == 'walk' else 0), 150 + (py - 880) * .7, kd, a, pose=pose, face=fc, phase=i * 2)
    vignette = None

# ---- tercera clase ----
@elem
def e_third(cv, x, y, s, a, **k):
    kit._grad(cv, (110, 104, 90), (40, 38, 32))
    for i in range(0, 721, 90): cv.ln([(i, 0), (i, 1280)], (70, 66, 58), 3)
    for j in range(0, 1281, 120):
        for i in range(0, 721, 30): cv.ell(i - 2, j - 2, i + 2, j + 2, (80, 76, 66))
    for py in (60, 110): gpoly(cv, [(0, py), (720, py), (720, py + 26), (0, py + 26)], (150, 146, 136), (70, 68, 62), OUT, 2, gloss=.4, gpos=.3)
    # ojo de buey con la noche
    cv.ell(520, 600, 660, 740, (20, 20, 22), (150, 130, 90), 8); cv.ell(532, 612, 648, 728, (10, 20, 40))
    for i in range(10): r_ = random.Random(i); qx, qy = 545 + r_.uniform(0, 90), 625 + r_.uniform(0, 90); cv.ell(qx - 1, qy - 1, qx + 1, qy + 1, (255, 255, 255, 180))
    # literas
    for by in (600, 860):
        gpoly(cv, [(20, by), (330, by), (330, by + 40), (20, by + 40)], (150, 140, 120), (90, 84, 70), OUT, 2, gloss=.1)
        cv.rr(30, by - 30, 320, by + 4, 10, (110, 100, 90), OUT, 2); cv.rr(30, by - 40, 90, by - 16, 8, (220, 214, 200), OUT, 2)
    for px in (20, 330): cv.ln([(px, 420), (px, 1100)], (60, 60, 64), 8)
    # lámpara
    cv.ln([(400, 0), (400, 240)], (30, 30, 30), 3); gdot(cv, 400, 250, 26, (255, 220, 150), 240); wall_light(cv, 400, 300, 360, (255, 200, 120), 80)
    # maletas y banco
    gpoly(cv, [(420, 1000), (700, 1000), (700, 1030), (420, 1030)], (120, 84, 50), (60, 40, 20), OUT, 2)
    gpoly(cv, [(80, 1130), (200, 1130), (200, 1210), (80, 1210)], (120, 80, 40), (60, 36, 18), OUT, 2, gloss=.2); cv.rr(120, 1118, 160, 1132, 4, None, (40, 30, 20), 3)
    gpoly(cv, [(210, 1160), (290, 1160), (290, 1210), (210, 1210)], (90, 70, 60), (50, 40, 30), OUT, 2)
    fig(cv, 430, 1260, 460, 'poor', a, 'stand', face=-1); fig(cv, 590, 1260, 430, 'poorw', a, 'hold', face=-1, phase=1)
    fig(cv, 300, 1260, 250, 'child', a, 'stand', face=1, phase=2); fig(cv, 680, 1260, 230, 'girl', a, 'stand', face=-1, phase=3)
    cv.rr(0, 0, 720, 1280, 0, (40, 30, 10, 40))

# ---- sala del telégrafo Marconi ----
@elem
def e_radio(cv, x, y, s, a, mode='warn', **k):
    kit._grad(cv, (50, 40, 32), (20, 16, 12))
    for i in range(0, 721, 120): gpoly(cv, [(i + 6, 0), (i + 114, 0), (i + 114, 1280), (i + 6, 1280)], (80, 60, 40), (40, 30, 20), None, gloss=.05, horiz=True)
    # aparatos
    gpoly(cv, [(80, 420), (640, 420), (640, 860), (80, 860)], (40, 40, 44), (18, 18, 20), OUT, 3, gloss=.12)
    for i in range(5):
        px = 140 + i * 110; cv.ell(px - 34, 480, px + 34, 548, (230, 222, 196), (120, 100, 60), 4); an = -2.2 + .8 * math.sin(a * (2 + i)); cv.ln([(px, 514), (px + math.cos(an) * 26, 514 + math.sin(an) * 26)], (20, 20, 20), 3)
    for i in range(6): px = 130 + i * 90; cv.rr(px, 600, px + 40, 680, 4, (60, 50, 40), (160, 130, 80), 2); cv.ln([(px + 20, 610), (px + 20 + 14 * math.sin(i), 660)], (200, 170, 90), 5)
    sx, sy = 520, 760; on = (mode == 'sos' and int(a * 8) % 2) or (mode == 'warn' and int(a * 5) % 3 == 0)
    cv.rr(sx - 60, sy - 30, sx + 60, sy + 30, 6, (30, 30, 34), (120, 120, 120), 2)
    if on:
        gdot(cv, sx, sy, 60, (140, 180, 255), 220)
        for q in range(4): r_ = random.Random(int(a * 30) + q); cv.ln([(sx - 30, sy), (sx - 10, sy + r_.uniform(-14, 14)), (sx + 10, sy + r_.uniform(-14, 14)), (sx + 30, sy)], (220, 235, 255), 2)
    # escritorio y operador
    fig(cv, 260, 1160, 420, 'radio', a, 'type', face=1)
    gpoly(cv, [(0, 940), (720, 940), (720, 1280), (0, 1280)], (110, 74, 40), (50, 32, 16), OUT, 3, gloss=.25, gpos=.04)
    cv.rr(380, 900, 470, 944, 6, (40, 40, 44), (160, 140, 100), 2); kx = 425 + (6 if on else 0); cv.ell(kx - 16, 880 - (6 if on else 0), kx + 16, 900 - (6 if on else 0), (20, 20, 20))
    wall_light(cv, 600, 300, 260, (255, 220, 150), 70)
    if mode == 'warn':
        n = min(6, int(a / .45) + 1)
        for i in range(n):
            px, py = 130 + (i % 3) * 170, 1000 + (i // 3) * 120 - 10 * math.sin(i)
            k2 = ease((a - i * .45) / .3); ang = (i - 2.5) * .06
            cv.rr(px - 70 * k2, py - 44 * k2, px + 70 * k2, py + 44 * k2, 4, (240, 236, 220), (120, 110, 90), 2)
            if k2 > .8: cv.tx(px, py - 14, 'HIELO', 24, RD); cv.tx(px, py + 18, f'AVISO {i + 1}', 16, (80, 70, 60))
    else:
        txt = '•••  — — —  •••'; vis = txt[:int(a * 8) % (len(txt) + 6)]
        cv.tx(360, 380, vis, 44, (255, 90, 80), sh=(0, 0, 0, 200)); cv.rr(0, 0, 720, 1280, 0, (255, 40, 40, int(30 + 25 * math.sin(a * 6))))
        cv.tx(360, 1080, 'CQD · SOS', 54, (255, 230, 200), sh=(0, 0, 0, 220))

# ---- telégrafo de máquinas ----
TELS = ['ATRÁS TODA', 'ATRÁS MEDIA', 'ATRÁS POCA', 'STOP', 'AVANTE POCA', 'AVANTE MEDIA', 'AVANTE TODA']
def telegraph(cv, x, y, s, pos):
    R0 = 150 * s
    gpoly(cv, [(x - 40 * s, y), (x + 40 * s, y), (x + 60 * s, y + 340 * s), (x - 60 * s, y + 340 * s)], (220, 170, 80), (110, 70, 20), OUT, 3, gloss=.4, horiz=True)
    cv.ell(x - R0 - 16 * s, y - R0 - 16 * s, x + R0 + 16 * s, y + R0 + 16 * s, (200, 150, 60), OUT, 3); cv.ell(x - R0, y - R0, x + R0, y + R0, (244, 238, 220))
    for i, t in enumerate(TELS):
        an = math.pi + (i + .5) / 7 * math.pi; mx, my = x + math.cos(an) * R0 * .7, y + math.sin(an) * R0 * .7
        cv.ln([(x, y), (x + math.cos(an - math.pi / 14) * R0, y + math.sin(an - math.pi / 14) * R0)], (60, 50, 40), 2)
        cv.tx(mx, my, t.split()[0], int(13 * s), RD if i < 3 else ((30, 30, 30) if i == 3 else (20, 90, 40))); cv.tx(mx, my + 15 * s, (t.split() + [''])[1], int(12 * s), (40, 40, 40))
    an = math.pi + (pos + .5) / 7 * math.pi
    cv.ln([(x, y), (x + math.cos(an) * R0 * 1.15, y + math.sin(an) * R0 * 1.15)], (160, 110, 30), 12 * s); cv.ell(x - 20 * s, y - 20 * s, x + 20 * s, y + 20 * s, (210, 160, 60), OUT, 2)
@elem
def e_fullspeed(cv, x, y, s, a, **k):
    lay = Layer(cv); x0 = 200 + a * 60; titanic(lay, Tf(x0, 880, .55), .55, a=a, lights=1, smoke=1); put(cv, lay, wl=882); reflect(cv, x0 - 270, x0 + 260, 884, a)
    wake(cv, x0 + 275, x0 - 275, 882, a, 1.6)
    pos = 3 + 3 * ease(a / .6); telegraph(cv, 360, 1000, .9, pos)
    pill(cv, 360, 560, '22 NUDOS ≈ 41 KM/H', AM, 26)
@elem
def e_bridge(cv, x, y, s, a, **k):
    # ventanas del puente mirando al iceberg
    kit._grad(cv, (14, 18, 30), (6, 8, 14))
    gpoly(cv, [(0, 300), (720, 300), (720, 760), (0, 760)], (8, 14, 30), (16, 26, 46), None)
    bm_ = 600; cv.ln([(0, bm_), (720, bm_)], (60, 80, 110), 2)
    iceberg(cv, 420 - 60 * ease(a / 2), bm_, .9 + .5 * ease(a / 2), under=False)
    for px in (0, 180, 360, 540, 720): gpoly(cv, [(px - 18, 280), (px + 18, 280), (px + 18, 780), (px - 18, 780)], (240, 236, 226), (150, 146, 136), OUT, 2, horiz=True)
    gpoly(cv, [(0, 260), (720, 260), (720, 300), (0, 300)], (230, 226, 216), (160, 156, 146), OUT, 2); gpoly(cv, [(0, 760), (720, 760), (720, 1280), (0, 1280)], (90, 64, 40), (40, 26, 14), OUT, 2, gloss=.15, gpos=.03)
    # timón girando
    wx, wy, R0 = 220, 1000, 150; ang = a * 6 * (1 - ease((a - 1.5) / 1))
    cv.ell(wx - R0, wy - R0, wx + R0, wy + R0, None, (130, 80, 36), 22); cv.ell(wx - R0, wy - R0, wx + R0, wy + R0, None, (190, 130, 70), 6)
    for i in range(8):
        an = ang + i / 8 * TAU; cv.ln([(wx, wy), (wx + math.cos(an) * (R0 + 40), wy + math.sin(an) * (R0 + 40))], (150, 96, 46), 14); cv.ell(wx + math.cos(an) * (R0 + 40) - 9, wy + math.sin(an) * (R0 + 40) - 9, wx + math.cos(an) * (R0 + 40) + 9, wy + math.sin(an) * (R0 + 40) + 9, (170, 110, 56), OUT, 2)
    cv.ell(wx - 36, wy - 36, wx + 36, wy + 36, (200, 150, 60), OUT, 3)
    fig(cv, 120, 1280, 470, 'sailor', a, 'wheel', face=1)
    pos = 6 - 6 * ease((a - .3) / .5); telegraph(cv, 540, 930, .85, pos)
    fig(cv, 650, 1290, 480, 'officer', a, 'point', face=-1)

# ---- vigía con la campana ----
@elem
def e_crow2(cv, x, y, s, a, ring=2.75, **k):
    e_crow(cv, x, y, s, a)
    fig(cv, 105, 780, 240, 'sailor', a, 'ring' if a > ring - .2 else 'stand', face=1, jacket=False, lit=.7)
    gpoly(cv, [(20, 640), (170, 640), (160, 760), (30, 760)], (90, 74, 56), (30, 24, 18), (10, 8, 6), 3, gloss=.2)
    bx, by = 200, 500; sw = math.sin((a - ring) * 12) * .5 * (a > ring) * max(0, 1 - (a - ring) / 2.2)
    cv.ln([(84, 450), (bx, 450), (bx, 470)], (60, 50, 40), 6)
    cx_, cy_ = bx + math.sin(sw) * 30, by + math.cos(sw) * 30 - 30
    gpoly(cv, [(cx_ - 18, cy_ - 4), (cx_ + 18, cy_ - 4), (cx_ + 30, cy_ + 40), (cx_ - 30, cy_ + 40)], (230, 180, 80), (130, 90, 30), OUT, 2, gloss=.5, horiz=True)
    if a > ring:
        for q in range(3):
            t = a - ring - q * .45
            if 0 < t < .8:
                rr_ = 30 + t * 120; cv.ell(cx_ - rr_, cy_ + 20 - rr_ * .6, cx_ + rr_, cy_ + 20 + rr_ * .6, None, (255, 230, 150, int(200 * (1 - t / .8))), 3)
                cv.tx(cx_ + 90 + q * 50, cy_ - 30 - q * 40, '¡DING!', 30, (255, 230, 150, int(255 * (1 - t / .8))))

# ---- el golpe: costado contra el iceberg ----
@elem
def e_impact(cv, x, y, s, a, hit=1.9, **k):
    k_ = s; wl = y; prog = ease(a / 5.0); x0 = 300 - 220 * k_ + 200 * prog
    lay = Layer(cv); titanic(lay, Tf(x0, wl, k_), k_, a=a, lights=1, smoke=.6); put(cv, lay, wl=wl + 2)
    reflect(cv, 0, 720, wl + 4, a, .8)
    bx = 520; iceberg(cv, bx, wl, .95, under=False)
    spr(cv, glow(220, (200, 230, 255), 50, 1.2), bx - 220, wl - 160 - 220)
    if a > hit:
        t = a - hit; r = random.Random(3)
        if t < .2: cv.rr(0, 0, 720, 1280, 0, (230, 240, 255, int(160 * (1 - t / .2))))
        for i in range(26):   # bloques de hielo cayendo sobre la cubierta
            sx_, sy_ = bx - 60 + r.uniform(-40, 40), wl - 120 * .95 - r.uniform(0, 30); vx = r.uniform(-260, -80); vy = r.uniform(-120, 20)
            px, py = sx_ + vx * t, sy_ + vy * t + 500 * t * t; lim = wl - 50 * k_
            if py > lim: py = lim
            sz = r.uniform(4, 12); cv.poly([(px - sz, py), (px, py - sz), (px + sz, py), (px, py + sz * .6)], (230, 245, 255))
        for i in range(30):
            an = r.uniform(-3.0, -.2); sp = r.uniform(80, 300); px, py = bx - 120 + math.cos(an) * sp * t, wl + math.sin(an) * sp * t + 400 * t * t
            if py < wl: cv.ell(px - 3, py - 3, px + 3, py + 3, (240, 250, 255, int(220 * max(0, 1 - t))))
    else:
        cv.tx(360, 560, f'{int(37 * ease(a / hit))} s', 70, (255, 255, 255), sh=(0, 0, 0, 200))

# ---- sala de calderas inundándose ----
@elem
def e_boiler(cv, x, y, s, a, burst=.3, **k):
    kit._grad(cv, (40, 38, 36), (14, 12, 10))
    for j in range(0, 1281, 80):
        for i in range(0, 721, 40): cv.ell(i - 2, j - 2, i + 2, j + 2, (70, 66, 60))
    for i, bx in enumerate((150, 410, 670)):
        R0 = 150
        gpoly(cv, [(bx - R0, 560), (bx + R0, 560), (bx + R0, 1020), (bx - R0, 1020)], (110, 104, 96), (50, 46, 42), OUT, 3, gloss=.2, horiz=True)
        cv.ell(bx - R0, 470, bx + R0, 650, (90, 86, 80), OUT, 3)
        for q in range(3):
            fx = bx - 90 + q * 90; fl = .7 + .3 * math.sin(a * 9 + q + i)
            cv.rr(fx - 30, 860, fx + 30, 930, 8, (30, 26, 22), OUT, 2); gdot(cv, fx, 895, 50, (255, 140, 40), int(230 * fl)); cv.rr(fx - 22, 874, fx + 22, 918, 6, (255, 190, 80, int(220 * fl)))
    wall_light(cv, 360, 900, 380, (255, 120, 40), 70)
    cv.poly([(0, 1080), (720, 1080), (720, 1280), (0, 1280)], (40, 36, 30))
    for j in range(8): cv.poly([(j * 120 - 40, 1180), (j * 120 + 40, 1110), (j * 120 + 100, 1180)], (24, 22, 20))
    run = a > burst + .4
    for i, (px, ph) in enumerate(((220, 0), (380, 1.7), (560, 3.1))):
        mx = px - (a - burst - .4) * 260 * (i + 1) * .6 if run else px
        fig(cv, mx, 1120, 300, 'stoker', a, 'run' if run else 'shovel', face=-1 if run else 1, phase=ph, lit=.8)
    if a > burst:   # el mar entra
        t = a - burst; r = random.Random(int(a * 20))
        for j in range(5):
            jy = 700 + j * 70; L = min(1, t * 2.5) * (420 + j * 40)
            pts = [(720 - q / 10 * L, jy + (q / 10) ** 2 * 140) for q in range(11)]
            cv.ln(pts, (120, 190, 230, 160), 26 - j * 2); cv.ln(pts, (230, 245, 255, 200), 6)
            for q in range(6): px, py = pts[-1][0] + r.uniform(-30, 30), pts[-1][1] + r.uniform(-20, 20); cv.ell(px - 6, py - 6, px + 6, py + 6, (230, 245, 255, 180))
        lvl = 1280 - min(1, t / 2.0) * 260
        gpoly(cv, [(0, lvl + math.sin(a * 4) * 6), (720, lvl - math.sin(a * 4) * 6), (720, 1280), (0, 1280)], (60, 130, 170), (10, 40, 70), None, gloss=.4, gpos=.02, alpha=210)

# ---- cubierta de botes ----
def deckhouse(cv, y0, y1, lit=1.0, dark=False):
    gpoly(cv, [(0, y0), (720, y0), (720, y1), (0, y1)], (150, 150, 146) if dark else (220, 218, 208), (70, 70, 68) if dark else (130, 128, 120), OUT, 2, gloss=.1)
    for i in range(9):
        px = 30 + i * 80; on = (i * 7) % 3 != 0
        cv.rr(px, y0 + 40, px + 44, y0 + 110, 4, (255, 220, 150) if on and lit else (40, 46, 56), (90, 90, 90), 2)
        if on and lit: wall_light(cv, px + 22, y0 + 75, 70, (255, 210, 140), 60)
@elem
def e_boatdeck(cv, x, y, s, a, **k):
    deckhouse(cv, 420, 900, lit=1.0, dark=True)
    gpoly(cv, [(0, 900), (720, 900), (720, 1280), (0, 1280)], (150, 120, 84), (60, 44, 28), OUT, 2, gloss=.1, gpos=.05)
    cv.ln([(0, 1000), (720, 1000)], (230, 230, 226), 6); [cv.ln([(px, 1000), (px, 1060)], (230, 230, 226), 4) for px in range(20, 720, 70)]
    for i in range(0, 721, 40): cv.ln([(i, 980), (i - 120, 1280)], (90, 70, 48), 2)
    # pescante y bote
    for px in (110, 610): cv.ln([(px, 980), (px, 560), (px + (60 if px < 300 else -60), 520)], (200, 200, 196), 12)
    by = 760; gpoly(cv, [(140, by - 50), (580, by - 50), (540, by + 50), (180, by + 50)], (255, 255, 250), (150, 150, 144), OUT, 4, gloss=.3)
    cv.poly([(150, by - 50), (570, by - 50), (560, by - 36), (160, by - 36)], (60, 50, 40))
    for px in (170, 550): cv.ln([(px, by - 50), (px + (0 if px < 300 else 0), 520)], (210, 200, 180), 3)
    for i, (px, kd) in enumerate(((240, 'lady'), (310, 'girl'), (380, 'lady2'), (450, 'poorw'))):
        k2 = ease((a - .3 - i * .5) / .6)
        if k2 > 0: fig(cv, px, by + 30 - 30 * k2, 200 if kd != 'girl' else 130, kd, a, 'stand', jacket=True, phase=i)
    gpoly(cv, [(150, by - 14), (570, by - 14), (540, by + 50), (180, by + 50)], (255, 255, 250), (150, 150, 144), OUT, 3, gloss=.3, gpos=.1)
    cv.ln([(150, by + 8), (570, by + 8)], (200, 60, 50), 4)
    fig(cv, 640, 1230, 380, 'officer', a, 'point', face=-1)
    for i, (px, kd) in enumerate(((60, 'gent'), (150, 'poor'), (250, 'gent'))): fig(cv, px, 1260 - i * 6, 340, kd, a, 'stand', jacket=True, face=1, phase=i * 2, lit=.6)
    fig(cv, 460, 1230, 300, 'lady', a, 'walk', jacket=True, face=-1); fig(cv, 520, 1230, 190, 'child', a, 'walk', jacket=True, face=-1, phase=1)
    t = a % 3.0   # bengala
    if t < 1.6: py = 300 - 120 * ease(t / .6); gdot(cv, 360, py, 50 * (1 - t / 1.6) + 6, (255, 255, 240), int(230 * (1 - t / 1.6)))

# ---- la orquesta ----
@elem
def e_band(cv, x, y, s, a, **k):
    deckhouse(cv, 300, 900)
    cv.rr(300, 420, 420, 900, 6, (90, 60, 30), (40, 30, 20), 3); wall_light(cv, 360, 600, 300, (255, 210, 140), 90)
    gpoly(cv, [(0, 900), (720, 900), (720, 1280), (0, 1280)], (150, 120, 84), (60, 44, 28), OUT, 2, gloss=.1, gpos=.05)
    for i in range(0, 721, 40): cv.ln([(i, 900), (i - 90, 1280)], (90, 70, 48), 2)
    for i, (px, pose) in enumerate(((120, 'violin'), (250, 'violin'), (370, 'cello'), (500, 'violin'), (620, 'violin'))):
        fig(cv, px, 1130 + (i % 2) * 20, 360, 'musician', a, pose, face=1 if px < 360 else -1, phase=i * .7)
    for i in range(3):   # pasajeros con chaleco cruzando en primer plano
        px = (a * 120 + i * 300) % 1000 - 140; fig(cv, px, 1330, 520, ['gent', 'lady', 'poor'][i], a, 'walk', jacket=True, lit=.35, phase=i)
    for i in range(6):
        t = (a * .5 + i / 6) % 1; px = 200 + i * 60 + math.sin(t * 6 + i) * 30; py = 800 - t * 400
        cv.tx(px, py, '♪' if i % 2 else '♫', 40, (255, 230, 180, int(200 * math.sin(t * math.pi))))

# ---- el Carpathia en el mapa ----
@elem
def e_carp(cv, x, y, s, a, **k):
    tx_, ty_ = 230, 700; cx0, cy0 = 620, 1040
    for rr_ in (60, 120, 180):
        t = (a * .6 + rr_ / 180) % 1; cv.ell(tx_ - t * 160, ty_ - t * 160, tx_ + t * 160, ty_ + t * 160, None, (255, 80, 70, int(200 * (1 - t))), 3)
    gdot(cv, tx_, ty_, 30, (255, 80, 70), 240); cv.tx(tx_, ty_ - 40, 'TITANIC', 24, RD, sh=(0, 0, 0, 200)); cv.tx(tx_, ty_ + 40, '41°46′N 50°14′W', 16, (220, 220, 220))
    f = ease(a / 4.0) * .35; px, py = cx0 + (tx_ - cx0) * f, cy0 + (ty_ - cy0) * f
    cv.ln([(cx0, cy0), (tx_, ty_)], (255, 255, 255, 60), 2)
    for i in range(0, 20, 2): q0, q1 = i / 20, (i + 1) / 20; cv.ln([(cx0 + (tx_ - cx0) * q0, cy0 + (ty_ - cy0) * q0), (cx0 + (tx_ - cx0) * q1, cy0 + (ty_ - cy0) * q1)], (255, 255, 255, 140), 3)
    an = math.atan2(ty_ - cy0, tx_ - cx0); c, s_ = math.cos(an), math.sin(an)
    cv.poly([(px + c * 30, py + s_ * 30), (px - s_ * 12 - c * 20, py + c * 12 - s_ * 20), (px + s_ * 12 - c * 20, py - c * 12 - s_ * 20)], GR)
    for j in range(8): wx = px - c * (30 + j * 14); wy = py - s_ * (30 + j * 14); cv.ell(wx - 3, wy - 3, wx + 3, wy + 3, (200, 255, 220, 150 - j * 18))
    cv.tx(cx0 - 10, cy0 + 40, 'CARPATHIA', 24, GR, sh=(0, 0, 0, 200))
    mx, my = (tx_ + cx0) / 2 + 70, (ty_ + cy0) / 2 - 10; pill(cv, mx, my, '93 KM', WHT, 22)
    if a > 1.2: pill(cv, 360, 1180, 'A 4 HORAS DE DISTANCIA', AM, 26)

# ---- en el agua helada ----
@elem
def e_water(cv, x, y, s, a, **k):
    r = random.Random(21)
    pp = sorted([(r.uniform(-20, 740), r.uniform(800, 1180), r.random()) for _ in range(20)], key=lambda t: t[1])
    for px, py, ph in pp:
        h = 40 + (py - 800) * .25; bob = math.sin(a * 1.6 + ph * 9) * 4; yy_ = py + bob
        cv.ell(px - h * .7, yy_ - h * .08, px + h * .7, yy_ + h * .12, None, (200, 220, 240, 90), 2)
        gpoly(cv, [(px - h * .38, yy_ - h * .3), (px + h * .38, yy_ - h * .3), (px + h * .42, yy_ + 2), (px - h * .42, yy_ + 2)], (190, 188, 178), (100, 100, 94), (20, 20, 20), 1.5, gloss=.1)
        cv.ln([(px - h * .38, yy_ - h * .16), (px + h * .38, yy_ - h * .16)], (120, 120, 110), 2)
        hx_, hy_ = px, yy_ - h * .52; hr = h * .18
        gpoly(cv, [(hx_ + math.cos(t) * hr, hy_ + math.sin(t) * hr * 1.1) for t in [i / 14 * TAU for i in range(14)]], (200, 170, 150), (120, 96, 84), (20, 20, 20), 1.2, horiz=True)
        cv.poly([(hx_ - hr, hy_), (hx_ - hr * .8, hy_ - hr * .9), (hx_ + hr * .8, hy_ - hr * .9), (hx_ + hr, hy_ - hr * .2)], (40, 30, 24))
        if ph > .6: up = math.sin(a * 3 + ph * 5) * .3; cv.ln([(px + h * .3, yy_ - h * .3), (px + h * .45, yy_ - h * .8 - up * h * .3)], (30, 30, 34), max(2, h * .08))
        t = (a * .6 + ph) % 1; cv.ell(hx_ + hr * .6 - t * 6, hy_ - t * 24, hx_ + hr * 1.4 + t * 8, hy_ + 6 - t * 18, (230, 240, 255, int(90 * (1 - t))))
    e_debris(cv, x, 790, s, a)

# ---- amanecer: el Carpathia ----
def carpathia(cv, x, y, k, a):
    T = lambda u, v: (x + u * k, y + v * k)
    hull = [(260, -30), (-260, -30), (-262, 0), (-250, 22), (250, 22), (268, -6)]
    gpoly(cv, [T(*p) for p in hull], (40, 40, 44), (10, 10, 12), OUT, 2, gloss=.2)
    gpoly(cv, [T(-150, -30), T(140, -30), T(130, -56), T(-140, -56)], (250, 246, 236), (190, 184, 170), OUT, 1.5, gloss=.2)
    for u in range(-140, 130, 10): cv.ell(*T(u, -46), *T(u + 4, -41), (60, 60, 70))
    gpoly(cv, [T(-12, -56), T(14, -56), T(10, -146), T(-16, -146)], (230, 90, 40), (140, 44, 16), OUT, 1.5, horiz=True, gloss=.3)
    gpoly(cv, [T(-16, -146), T(10, -146), T(11, -126), T(-15, -126)], (20, 20, 20), (10, 10, 10), None)
    for v in (-110, -96): cv.ln([T(-14, v), T(12, v)], (20, 20, 20), max(1, 2 * k))
    for u in (220, 110, -110, -220): cv.ln([T(u, -30), T(u - 4, -170)], (60, 50, 40), max(1, 1.5 * k))
    for j in range(8):
        ph = (a * .3 + j / 8) % 1; px, py = T(-2 - ph * 160, -150 - ph * 50); gdot(cv, px, py, (8 + ph * 30) * k, (90, 80, 80), int(120 * (1 - ph)))
@elem
def e_dawn(cv, x, y, s, a, **k):
    hz = 720
    y_ = np.linspace(0, 1, hz)[:, None, None]
    sky = np.array((30, 40, 80), np.float32) * (1 - y_) ** 1.2 + np.array((250, 150, 110), np.float32) * (1 - (1 - y_) ** 1.2)
    sky = np.repeat(sky, 720, axis=1); xx = np.arange(720)[None, :]; yy = np.arange(hz)[:, None]
    d = np.sqrt((xx - 470) ** 2 + (yy - hz) ** 2); sky += (np.exp(-d / 90) * 255 + np.exp(-d / 300) * 60)[..., None] * np.array((1, .8, .55))
    cv.im.paste(Image.fromarray(np.clip(sky, 0, 255).astype(np.uint8), 'RGB').resize((720 * SS, hz * SS), Image.BICUBIC), (0, 0))
    oc = np.array(bm.ocean_img(a, 0, False, hz, (470, hz - 10), 0).resize((720, 1280 - hz)), np.float32)
    oc = oc * np.array((1.05, .75, .7)) + np.array((30, 10, 0))
    cv.im.paste(Image.fromarray(np.clip(oc, 0, 255).astype(np.uint8), 'RGB').resize((720 * SS, (1280 - hz) * SS), Image.BICUBIC), (0, hz * SS)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    for (ix, isz) in ((90, .22), (640, .3), (300, .12)): iceberg(cv, ix, hz + 2, isz, under=False, seed=int(ix))
    carpathia(cv, 470, hz + 14, .8, a)
    for i, (bx, bs) in enumerate(((200, .7), (330, .9), (120, 1.2))):
        by = hz + 60 + i * 90 - a * 4; e_lifeboat(cv, bx + a * 10 * (i + 1), by, bs * .55, a + i)
    for i in range(4): t = (a * .3 + i / 4) % 1; cv.ln([(470 + 200 * .8 - i * 3, hz + 8), (470 + 200 * .8 - i * 3, hz - 10)], (255, 255, 255, 0), 1)

# ---- hundimiento v2: con gente en la popa y botes en primer plano ----
_sink_old = kit.E['sink']
@elem
def e_sink(cv, x, y, s, a, t0=0.0, fg=True, **k):
    _sink_old(cv, x, y, s, a, t0=t0)
    aa = a + t0; thb, db, ths, ds, lt, broken = sink_pose(aa)
    th, d_ = (ths, ds) if broken else (thb, db)
    T = Tf(x - (20 if broken else 0) * s, y + d_ * s - 60 * s, s, th, -90, 0)
    r = random.Random(8)
    for i in range(60):   # gente aferrada a la popa
        u = r.uniform(-480, -140); px, py = T(u, ytop(u) - 2)
        fall = th > .7 and r.random() < min(1, (th - .7) * 1.5)
        if fall:
            t = (aa * .7 + r.random()) % 1.0; px += r.uniform(-20, 20) * t; py += 380 * t * t
        if py < y: cv.rr(px - 1.5, py - 5, px + 1.5, py, 1, (10, 10, 12))
    if fg:   # bote salvavidas en primer plano mirando
        bx, by = 140, 1150 + math.sin(aa) * 4
        cv.poly([(bx - 200, by - 20), (bx + 200, by - 26), (bx + 170, by + 40), (bx - 170, by + 40)], (8, 10, 14)); cv.ln([(bx - 200, by - 20), (bx + 200, by - 26), (bx + 170, by + 40)], (90, 110, 140, 160), 3)
        for i in range(7): px = bx - 150 + i * 46; cv.ell(px - 13, by - 64, px + 13, by - 36, (8, 10, 14)); cv.rr(px - 16, by - 40, px + 16, by - 14, 6, (8, 10, 14))
        cv.ln([(bx - 200, by - 20), (bx + 200, by - 26)], (60, 70, 90, 140), 2)

SEG = [
# 0 gancho
[Sh(NIGHT(), [I('bow', 360, 900, 1.5, pop=0), I('label', 360, 330, text='EL BARCO MÁS SEGURO DEL MUNDO', col=AM, t=0.1)], ('snow',), PUSH),
 Sh(NIGHT(), [I('sink', 360, 900, .55, t0=6.6, pop=0, fg=True), I('stamp', 360, 1180, text='EN SU PRIMER VIAJE', size=44, col=RD, t='primer')], (), DEEP, tr='slam', kick=6, at='hundió'),
 Sh(NIGHT(), [I('tship', 360, 900, .62, pop=0), I('big', 360, 520, text='TITANIC', col=AM, size=96, sub='LA HISTORIA COMPLETA', t=0.05)], ('snow',), PULL, tr='flash', at='historia')],
# 1 zarpa: muelle, primera y tercera clase
[Sh(NIGHT(day=True), [I('dock', 360, 900, 1.0, pop=0), I('label', 360, 330, text='10 ABRIL 1912 · SOUTHAMPTON', col=AM, t=0.05), I('counter', 360, 560, .8, to=2224, dur=1.2, sub='PERSONAS A BORDO', col=AM, t='dos')], (), PUSH),
 Sh('chart', [I('stair', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='PRIMERA CLASE · LA GRAN ESCALERA', col=AM, t=0.1)], (), PUSH, tr='whip', at='Millonarios'),
 Sh('chart', [I('third', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='TERCERA CLASE', col=CY, t=0.1)], (), PUSH, tr='push', at='familias')],
# 2 avisos
[Sh('chart', [I('radio', 360, 640, 1.0, mode='warn', pop=0), I('chip', 360, 470, text='6 AVISOS DE HIELO', col=RD, t=0.3)], (), PUSH),
 Sh(NIGHT(), [I('fullspeed', 360, 880, 1.0, pop=0), I('chip', 360, 470, text='¡A TODA MÁQUINA!', col=AM, t=0.05)], ('snow',), PUSH, tr='whip', at='aun')],
# 3 iceberg
[Sh(NIGHT(), [I('berg', 360, HZ + 6, .5, grow=4.0, pop=0), I('crow2', 360, 640, 1.0, ring=2.75, pop=0), I('chip', 360, 600, text='14 ABRIL · 23:40', col=CY, t=0.2), I('label', 420, 330, text='¡ICEBERG AL FRENTE!', col=RD, t='iceberg')], (), DEEP),
 Sh('chart', [I('bridge', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='GIRO A BABOR · MÁQUINAS ATRÁS', col=AM, t=0.1)], (), PUSH, tr='whip', shake=.8, at='frente'),
 Sh(NIGHT(), [I('impact', 360, 900, 1.25, hit=1.88, pop=0), I('chip', 360, 470, text='37 SEGUNDOS DESPUÉS', col=RD, t=0.05)], ('snow',), PUSH, tr='zoom', shake=1.2, at='treinta')],
# 4 daño
[Sh(('split', {}), [I('scrape', 360, 700, 1.3, pop=0), I('chip', 360, 470, text='EL HIELO ABRE EL CASCO', col=CY, t=0.1)], (), PUSH),
 Sh('chart', [I('boiler', 360, 640, 1.0, burst=.25, pop=0), I('stamp', 360, 560, text='SE HUNDIRÁ EN 2 HORAS', size=40, col=RD, t='hundirá')], (), PUSH, tr='whip', shake=1.5, at='mar')],
# 5 botes y orquesta
[Sh('chart', [I('people', 360, 860, 1.0, pop=0), I('label', 360, 330, text='BOTES PARA LA MITAD', col=RD, t=0.05)], (), PUSH),
 Sh(NIGHT(), [I('boatdeck', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='MUJERES Y NIÑOS PRIMERO', col=AM, t=0.05)], (), PUSH, tr='whip', at='Mujeres'),
 Sh(NIGHT(), [I('lower', 360, 1010, 3.6, pop=0), I('chip', 360, 470, text='BAJARON MEDIO VACÍOS', col=AM, t=0.1)], (), PUSH, tr='push', at='muchos'),
 Sh(NIGHT(), [I('band', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='LA ORQUESTA SIGUIÓ TOCANDO', col=AM, t=0.05)], (), PUSH, tr='whip', at='orquesta')],
# 6 auxilio
[Sh('chart', [I('radio', 360, 640, 1.0, mode='sos', pop=0), I('chip', 360, 470, text='PIDEN AUXILIO', col=RD, t=0.1)], (), PUSH),
 Sh('chart', [I('carp', 360, 640, 1.0, pop=0), I('label', 360, 330, text='EL CARPATHIA RESPONDE', col=GR, t=0.05)], (), PUSH, tr='whip', at='Carpathia')],
# 7 hundimiento
[Sh(NIGHT(), [I('sink', 360, 860, .6, t0=0.0, pop=0, fg=True), I('label', 360, 330, text='2:20 DE LA MADRUGADA', col=AM, t=0.05), I('chip', 360, 560, text='SE PARTE EN DOS', col=RD, t='parte')], (), DEEP, shake=0.6)],
# 8 final
[Sh(NIGHT(), [I('water', 360, 800, 1.0, pop=0), I('counter', 360, 560, .85, to=1500, dur=1.2, pre='+', sub='MUEREN EN EL AGUA HELADA', col=RD, t=0.1)], ('frost',), PUSH),
 Sh('chart', [I('dawn', 360, 640, 1.0, pop=0), I('counter', 360, 520, .85, to=705, dur=1.2, pre='≈ ', sub='RESCATADOS POR EL CARPATHIA', col=GR, t='rescata')], (), PUSH, tr='flash', at='amanecer'),
 Sh(('abyss', {}), [I('wreck', 360, 900, 1.1, pop=0), I('big', 360, 420, text='NO TERMINÓ', col=WHT, size=54, t=0.1), I('big', 360, 500, text='SU PRIMER VIAJE', col=AM, size=54, t='viaje')], ('snow',), PULL, tr='zoom', at='barco')],
]

if __name__ == '__main__': run(SEG, KEYS)
