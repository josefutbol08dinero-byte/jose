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

SEG = [
# 0 gancho
[Sh(NIGHT(), [I('tship', 400, 880, .74, pop=0, mv=[(0, 300, 880), (4, 420, 880)]), I('label', 360, 330, text='EL BARCO «INSUMERGIBLE»', col=AM, t='insumergible')], ('snow',), PUSH),
 Sh(NIGHT(), [I('sink', 360, 900, .55, t0=2.6, pop=0), I('stamp', 360, 1150, text='2 H 40 MIN', size=56, col=RD, t='cuarenta')], (), DEEP, tr='slam', kick=6, at='hundió'),
 Sh(NIGHT(), [I('tship', 360, 900, .62, pop=0), I('big', 360, 520, text='TITANIC', col=AM, size=96, sub='1912 · DE PRINCIPIO A FIN', t=0.05)], ('snow',), PULL, tr='flash', at='Así')],
# 1 zarpa
[Sh(NIGHT(day=True), [I('tship', 360, 900, .64, day=True, dims=3.6, pop=0, mv=[(0, 330, 900), (8, 410, 900)]), I('label', 360, 330, text='10 DE ABRIL DE 1912', col=AM, t=0.05)], (), PUSH),
 Sh('chart', [I('route', 360, 860, 1.0, pop=0), I('counter', 360, 1130, .9, to=2224, dur=1.5, sub='PERSONAS A BORDO', col=AM, t='personas')], (), PUSH, tr='whip', at='zarpa')],
# 2 iceberg
[Sh(NIGHT(), [I('berg', 360, HZ + 6, .5, grow=4.0, pop=0), I('crow', 360, 640, 1.0, pop=0), I('chip', 360, 600, text='14 ABRIL · 23:40', col=CY, t='once'), I('label', 420, 330, text='¡ICEBERG AL FRENTE!', col=RD, t='iceberg')], (), DEEP, kick=0),
 Sh('otop', [I('turn', 360, 700, .85, pop=0), I('chip', 360, 470, text='SOLO 37 SEGUNDOS', col=AM, t=0.1), I('stamp', 360, 1180, text='DEMASIADO TARDE', size=44, col=RD, t='tarde')], (), PUSH, tr='whip', at='Giran')],
# 3 daño
[Sh(('split', {}), [I('scrape', 360, 700, 1.3, pop=0), I('chip', 360, 470, text='RASPA BAJO EL AGUA', col=CY, t=0.1)], (), PUSH),
 Sh(('split', {}), [I('xray', 230, 560, .95, mode='open', pop=0), I('chip', 360, 470, text='6 COMPARTIMENTOS ABIERTOS', col=RD, t=0.1), I('stamp', 360, 1060, text='FLOTABA CON 4 · NO CON 6', size=36, col=AM, t='cuatro')], (), FLAT, tr='zoom', at='compartimentos')],
# 4 bandeja de hielo
[Sh(('split', {}), [I('xray', 230, 560, .95, mode='spill', pop=0), I('label', 360, 330, text='COMO UNA BANDEJA DE HIELO', col=CY, t='bandeja')], (), PUSH),
 Sh(NIGHT(), [I('sink', 360, 900, .58, t0=0.0, pop=0), I('stamp', 360, 1150, text='CONDENADO', size=60, col=RD, t='condenado')], (), PUSH, tr='flash', at='Titanic')],
# 5 botes
[Sh('chart', [I('people', 360, 860, 1.0, pop=0), I('label', 360, 330, text='EL PEOR ERROR', col=RD, t=0.05)], (), PUSH),
 Sh(NIGHT(), [I('lower', 360, 1010, 3.6, pop=0), I('chip', 360, 470, text='BAJARON MEDIO VACÍOS', col=AM, t=0.1)], (), PUSH, tr='whip', at='primeros')],
# 6 hundimiento
[Sh(NIGHT(), [I('sink', 360, 860, .6, t0=0.0, pop=0), I('label', 360, 330, text='2:20 DE LA MADRUGADA', col=AM, t=0.05), I('chip', 360, 560, text='SE PARTE EN DOS', col=RD, t='parte')], (), DEEP, shake=0.6)],
# 7 frío
[Sh(NIGHT(), [I('debris', 360, 800, 1.0, pop=0), I('thermo', 220, 930, .9, pop=0, t='dos'), I('label', 360, 330, text='AGUA A -2 °C', col=CY, t='cero')], ('frost',), PUSH),
 Sh(NIGHT(), [I('lifeboat', 360, 980, 1.3, pop=0), I('counter', 360, 520, .85, to=1500, dur=1.2, pre='+', sub='MURIERON', col=RD, t=0.1), I('counter', 360, 700, .85, to=700, dur=1.0, pre='≈ ', sub='SOBREVIVIERON', col=GR, t='setecientas')], ('frost',), PUSH, tr='whip', at='Murieron')],
# 8 restos y cierre
[Sh(('abyss', {}), [I('wreck', 360, 900, 1.1, pop=0), I('label', 360, 330, text='1985 · EL PECIO', col=AM, t=0.05), I('chip', 360, 470, text='≈ 3.800 M DE PROFUNDIDAD', col=CY, t='metros')], ('snow',), PUSH),
 Sh(NIGHT(), [I('vs', 360, 900, .5, pop=0), I('big', 360, 520, text='¿EL ICEBERG…', col=WHT, size=48, t=0.05), I('big', 360, 600, text='…O LA CONFIANZA?', col=AM, size=48, t='exceso')], ('snow',), PULL, tr='slam', kick=5, at='Fue')],
]

if __name__ == '__main__': run(SEG, KEYS)
