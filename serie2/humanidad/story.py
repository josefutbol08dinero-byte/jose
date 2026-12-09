import sys, importlib.util; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/titanic', '/home/user/jose/serie2/monalisa', '/home/user/jose/serie2/oro']
def _load(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
mts = _load('mts', '/home/user/jose/serie2/montana/story.py')
tds = _load('tdstory', '/home/user/jose/serie2/tardi/story.py')
fbs = mts.fbs
from kit import *
import kit
import front as F
from front import fig
from ship import gdot
I, ease, pill = fbs.I, fbs.ease, fbs.pill
txf, clamp01, seg01, pop, sparkle, cached, paste_bg, up, sub_cv = fbs.txf, fbs.clamp01, fbs.seg01, fbs.pop, fbs.sparkle, fbs.cached, fbs.paste_bg, fbs.up, fbs.sub_cv
vgrad, spot, bighead, globe = fbs.vgrad, fbs.spot, fbs.bighead, fbs.globe
stxt, balance, bacterium = mts.stxt, mts.balance, mts.bacterium
blob = tds.blob
FB = fbs.FB
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
RQ.FADE_IN = 0
SS = R.S; TAU = 2 * math.pi
WHT = (255, 255, 255); RD = (240, 64, 64); GR = (110, 230, 150); GD = (255, 206, 80); CY = (90, 210, 255); OR = (255, 150, 50); GRY = (170, 174, 184); PK = (255, 150, 180)
OUT = (20, 16, 12)
KEYS = {'ocho', 'mil', 'millones', 'humanos', 'cubo', 'rascacielos', 'alto', 'licuarnos', 'cuatrocientos', 'toneladas', 'agua', 'metro', 'cúbico',
        'setecientos', 'cuarenta', 'metros', 'burj', 'khalifa', 'ochocientos', 'treinta', 'humanidad', 'punta', 'espera', 'vacas', 'cerdos', 'doble',
        'salvajes', 'elefantes', 'ballenas', 'leones', 'seis', 'menos', 'hormigas', 'veinte', 'billones', 'quinta', 'bacterias', 'plantas', 'ochenta',
        'vida', 'inquietante', 'dos', 'fabricado', 'cemento', 'metal', 'plástico', 'superó', 'peso', 'vivos', 'animales', 'nosotros', 'construido',
        'entera', 'duplica', 'años'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.16, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.05, .5, .5, .5, .5)
RISE = (1.1, 1.18, .5, .5, .62, .42); DOLLY = (1.22, 1.04, .5, .5, .35, .5)

def Sh(bg, items, fx=(), cam=None, at=None, tr=None, shake=0.0, kick=0.0, punch=0.0, dof=0):
    d = {'bg': bg, 'items': items, 'fx': fx, 'shake': shake, 'kick': kick, 'punch': punch, 'dof': dof}
    for k, v in (('cam', cam), ('at', at), ('tr', tr)):
        if v is not None: d[k] = v
    return d

def mixc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def dk(c, k=.65): return tuple(int(v * k) for v in c[:3])
def lt(c, k=.35): return tuple(int(v + (255 - v) * k) for v in c[:3])
def vol(cv, x, y, w, h, col): cv.layer_paste(blob(max(w, 8) * SS, max(h, 8) * SS, col, 'micro', 0), x, y)
def paste_at(cv, im, X, Y): cv.im.paste(im, (int((X + cv.ox) * SS), int((Y + cv.oy) * SS)), im); cv.d = ImageDraw.Draw(cv.im, 'RGBA')

# ======================= texto cinético (entra sincronizado con la voz) =======================
def kin(cv, x, y, text, size, col, a, t0, glow=True):
    if a < t0: return
    k = clamp01((a - t0) / .22); sc = 1 + (1 - k) ** 2 * .9 - .08 * math.sin(k * math.pi)
    sh = (1 - k) * 10 * math.sin(a * 80)
    if glow: gdot(cv, x, y, size * len(text) * .32 * sc, col, int(70 * k))
    stxt(cv, x + sh, y, text, int(size * sc) + 1, col)

# ======================= multitudes y el cubo de humanos =======================
SKINS = [(246, 214, 186), (232, 190, 152), (200, 150, 110), (160, 110, 76), (120, 80, 56), (240, 200, 170)]
SHIRTS = [(230, 70, 70), (60, 130, 220), (250, 200, 60), (70, 180, 110), (240, 240, 240), (150, 90, 200), (250, 140, 60), (40, 50, 70)]
def crowd_tex(key, n=1100, cell=40, seed=1):
    def mk():
        im = Image.new('RGBA', (n, n), (40, 34, 40, 255)); d = ImageDraw.Draw(im); r = random.Random(seed)
        for row in range(-1, n // cell + 2):
            for col in range(-1, n // cell + 2):
                x = col * cell + (row % 2) * cell / 2 + r.uniform(-2, 2); y = row * cell + r.uniform(-2, 2)
                sc = r.choice(SHIRTS); sk = r.choice(SKINS)
                d.rounded_rectangle([x - cell * .42, y + cell * .05, x + cell * .42, y + cell * .62], cell * .2, fill=sc)
                d.ellipse([x - cell * .26, y - cell * .42, x + cell * .26, y + cell * .1], fill=sk)
                d.ellipse([x - cell * .26, y - cell * .46, x + cell * .26, y - cell * .2], fill=r.choice([(40, 30, 24), (90, 60, 30), (20, 20, 20), (180, 140, 90)]))
                for sx in (-1, 1): d.ellipse([x + sx * cell * .1 - cell * .04, y - cell * .2, x + sx * cell * .1 + cell * .04, y - cell * .11], fill=(20, 16, 12))
                d.line([x - cell * .07, y - cell * .03, x + cell * .07, y - cell * .03], fill=(140, 60, 50), width=max(1, cell // 14))
        return im
    return cached(key, mk)
def shade_im(im, k):
    a = np.array(im).astype(np.float32); a[..., :3] *= k; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')
def cube(cv, x, yb, side, a, depth=.38, tex='crowd', glow=0):
    """cubo en perspectiva oblicua, caras con textura de personas (frente, techo iluminado y lateral en sombra)."""
    if side < 4: return
    T = crowd_tex('crowd') if tex == 'crowd' else cached('liq', lambda: Image.new('RGBA', (64, 64), (230, 150, 120, 235)))
    Tt = cached(tex + '_top', lambda: shade_im(T, 1.25)); Tr = cached(tex + '_rt', lambda: shade_im(T, .6))
    d = side * depth; cx, cy = .78, -.62
    dx, dy = d * cx, d * cy
    x0, x1, ytop = x - side / 2 - dx / 2, x + side / 2 - dx / 2, yb - side
    if glow: gdot(cv, x, yb - side / 2, side * 1.1, (255, 200, 140), int(glow))
    N = T.size[0]; Ssz = int(side * SS)
    # frente
    paste_at(cv, T.resize((Ssz, Ssz), Image.BICUBIC), x0, ytop)
    # techo
    Wb, Hb = int((side + dx) * SS) + 2, int(-dy * SS) + 2; k = N / (side * SS); m = N / (d * SS); cxs, cys = cx, cy
    h0 = -dy * SS
    data = (k, -k * cxs / cys, k * cxs * h0 / cys, 0, m / cys, -m * h0 / cys)
    top = Tt.transform((Wb, Hb), Image.AFFINE, data, Image.BICUBIC, fillcolor=(0, 0, 0, 0))
    paste_at(cv, top, x0, ytop + dy)
    # lateral
    Wb2, Hb2 = int(dx * SS) + 2, int((side - dy) * SS) + 2
    data2 = (m / cxs, 0, 0, -k * cys / cxs, k, -k * h0)
    rt = Tr.transform((Wb2, Hb2), Image.AFFINE, data2, Image.BICUBIC, fillcolor=(0, 0, 0, 0))
    paste_at(cv, rt, x1, ytop + dy)
    for poly_ in ([(x0, ytop), (x1, ytop), (x1, yb), (x0, yb)], [(x0, ytop), (x1, ytop), (x1 + dx, ytop + dy), (x0 + dx, ytop + dy)], [(x1, ytop), (x1 + dx, ytop + dy), (x1 + dx, yb + dy), (x1, yb)]):
        cv.ln(poly_ + [poly_[0]], (255, 236, 200, 200), max(2, side * .006))
def crowd_field(cv, a, y0, y1, n, seed=3, s0=.4, s1=1.2, wave=0.0):
    """multitud de personitas de frente, más grandes cerca de la cámara."""
    r = random.Random(seed); pts = sorted([(r.uniform(y0, y1), r.uniform(-30, 750), r.random()) for _ in range(n)])
    for y, x, q in pts:
        k = (y - y0) / max(y1 - y0, 1); s = s0 + (s1 - s0) * k; u = 14 * s
        jump = abs(math.sin(a * 5 + q * 20)) * 6 * s * wave
        sc = SHIRTS[int(q * 97) % len(SHIRTS)]; sk = SKINS[int(q * 31) % len(SKINS)]
        cv.rr(x - u * .9, y - u * .2 - jump, x + u * .9, y + u * 1.6 - jump, u * .4, sc, OUT, max(1, s))
        cv.ell(x - u * .6, y - u * 1.3 - jump, x + u * .6, y - u * .05 - jump, sk, OUT, max(1, s))
        if s > .8:
            for sx in (-1, 1): cv.ell(x + sx * u * .22 - u * .08, y - u * .75 - jump, x + sx * u * .22 + u * .08, y - u * .55 - jump, OUT)

# ======================= animales de frente =======================
def eyes2(cv, x, y, r, gap, a):
    bl = 1.5 < (a * 1.2 + x * .002) % 3.4 < 1.62
    for sx in (-1, 1):
        ex = x + sx * gap
        if bl: cv.ln([(ex - r, y), (ex + r, y)], OUT, max(2, r * .3)); continue
        cv.ell(ex - r, y - r * 1.1, ex + r, y + r * 1.1, (252, 252, 248), OUT, max(2, r * .15)); cv.ell(ex - r * .55, y - r * .5, ex + r * .55, y + r * .7, OUT); cv.ell(ex - r * .3, y - r * .4, ex, y - r * .1, WHT)
def cow(cv, x, y, s, a):
    for sx in (-1, 1):
        cv.poly([(x + sx * 60 * s, y - 70 * s), (x + sx * 110 * s, y - 120 * s), (x + sx * 80 * s, y - 60 * s)], (240, 230, 200)); vol(cv, x + sx * 110 * s, y - 40 * s, 70 * s, 36 * s, (236, 236, 236))
    vol(cv, x, y, 170 * s, 190 * s, (244, 244, 244)); vol(cv, x - 40 * s, y - 40 * s, 60 * s, 50 * s, (40, 40, 44))
    vol(cv, x, y + 60 * s, 130 * s, 80 * s, (246, 170, 180))
    for sx in (-1, 1): cv.ell(x + sx * 24 * s - 8 * s, y + 52 * s, x + sx * 24 * s + 8 * s, y + 68 * s, (120, 60, 70))
    eyes2(cv, x, y - 18 * s, 13 * s, 36 * s, a)
def pig(cv, x, y, s, a):
    P = (250, 170, 180)
    for sx in (-1, 1): cv.poly([(x + sx * 40 * s, y - 70 * s), (x + sx * 95 * s, y - 100 * s), (x + sx * 80 * s, y - 30 * s)], dk(P, .9))
    vol(cv, x, y, 190 * s, 170 * s, P); vol(cv, x, y + 30 * s, 80 * s, 56 * s, (255, 150, 165))
    for sx in (-1, 1): cv.ell(x + sx * 14 * s - 7 * s, y + 22 * s, x + sx * 14 * s + 7 * s, y + 40 * s, (150, 70, 80))
    eyes2(cv, x, y - 26 * s, 12 * s, 40 * s, a)
def elephant(cv, x, y, s, a):
    G = (150, 156, 170)
    for sx in (-1, 1): vol(cv, x + sx * 105 * s, y, 130 * s, 170 * s, dk(G, .9))
    vol(cv, x, y - 10 * s, 160 * s, 170 * s, G)
    sw = math.sin(a * 2) * 12 * s
    cv.ln([(x, y + 30 * s), (x + sw * .3, y + 100 * s), (x + sw, y + 150 * s), (x + sw + 16 * s, y + 160 * s)], OUT, 44 * s + 4); cv.ln([(x, y + 30 * s), (x + sw * .3, y + 100 * s), (x + sw, y + 150 * s), (x + sw + 16 * s, y + 160 * s)], G, 40 * s)
    for sx in (-1, 1): cv.poly([(x + sx * 30 * s, y + 40 * s), (x + sx * 50 * s, y + 90 * s), (x + sx * 40 * s, y + 50 * s)], (250, 246, 230))
    eyes2(cv, x, y - 30 * s, 11 * s, 40 * s, a)
def whale(cv, x, y, s, a):
    B = (70, 110, 190)
    vol(cv, x, y, 280 * s, 170 * s, B); vol(cv, x, y + 40 * s, 220 * s, 80 * s, (200, 210, 230))
    for sx in (-1, 1): cv.poly([(x + sx * 120 * s, y + 20 * s), (x + sx * 190 * s, y + 50 * s + math.sin(a * 3) * 10 * s), (x + sx * 120 * s, y + 50 * s)], dk(B, .85))
    cv.ln([(x - 70 * s, y + 20 * s), (x, y + 36 * s), (x + 70 * s, y + 20 * s)], OUT, 4 * s)
    eyes2(cv, x, y - 18 * s, 12 * s, 70 * s, a)
    for q in range(3): t = (a * .8 + q / 3) % 1; cv.ell(x - 6 * s + math.sin(t * 6) * 8, y - 90 * s - t * 90 * s, x + 6 * s + math.sin(t * 6) * 8, y - 78 * s - t * 90 * s, (180, 220, 255, int(220 * (1 - t))))
def lion(cv, x, y, s, a):
    for i in range(16): ang = i / 16 * TAU; vol(cv, x + math.cos(ang) * 80 * s, y + math.sin(ang) * 80 * s, 80 * s, 80 * s, (170, 96, 40))
    vol(cv, x, y, 150 * s, 160 * s, (236, 180, 90))
    cv.poly([(x - 18 * s, y + 16 * s), (x + 18 * s, y + 16 * s), (x, y + 34 * s)], (120, 60, 50))
    cv.ln([(x, y + 34 * s), (x, y + 46 * s)], OUT, 3 * s); cv.ln([(x - 22 * s, y + 52 * s), (x, y + 46 * s), (x + 22 * s, y + 52 * s)], OUT, 3 * s)
    eyes2(cv, x, y - 20 * s, 12 * s, 34 * s, a)
def ant(cv, x, y, s, ang, a, col=(30, 22, 18)):
    c, sn = math.cos(ang), math.sin(ang)
    def P(u, v): return (x + u * c - v * sn, y + u * sn + v * c)
    for j in (-1, 0, 1):
        sw = math.sin(a * 18 + j) * 3 * s
        for sd in (-1, 1): cv.ln([P(j * 5 * s, 0), P(j * 7 * s + sw, sd * 12 * s)], col, max(1, 1.6 * s))
    for u, r in ((-11, 5), (0, 3.6), (9, 4.4)): px, py = P(u * s, 0); cv.ell(px - r * s, py - r * s, px + r * s, py + r * s, col)

# ======================= fondos =======================
def bg_nightcity(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((6, 10, 30), (50, 34, 70), 1.0); a_ += spot(360, 980, 700)[..., None] * np.array((90, 50, 40)); im = up(a_); c = sub_cv(im); r = random.Random(7)
        for i in range(140): x, y = r.uniform(0, 720), r.uniform(0, 700); b = r.uniform(60, 200); c.ell(x - 1.3, y - 1.3, x + 1.3, y + 1.3, (255, 255, 255, int(b)))
        x = -20
        while x < 740:
            w = r.uniform(50, 110); h = r.uniform(120, 360); c.rr(x, 1180 - h, x + w, 1290, 2, (22, 24, 44))
            for wy in range(int(1180 - h + 16), 1280, 26):
                for wx in range(int(x + 8), int(x + w - 10), 18):
                    if r.random() < .45: c.rr(wx, wy, wx + 9, wy + 14, 1, (255, 206, 120, 170))
            x += w + 6
        return im
    paste_bg(cv, cached('znc', mk))
def bg_studio(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((12, 14, 26), (34, 28, 44), 1.0); a_ += spot(360, 700, 620)[..., None] * np.array((60, 50, 50)); im = up(a_); c = sub_cv(im)
        c.ell(40, 1080, 680, 1200, (44, 40, 54)); return im
    paste_bg(cv, cached('zst2', mk))
def bg_savanna(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((40, 30, 60), (200, 110, 60), 1.0); im = up(a_); c = sub_cv(im)
        c.ell(220, 760, 500, 1040, (255, 190, 90)); c.poly([(-10, 960), (730, 920), (730, 1290), (-10, 1290)], (90, 70, 40))
        for tx in (90, 600):
            c.ln([(tx, 960), (tx, 820)], (40, 30, 24), 12); c.ell(tx - 90, 780, tx + 90, 830, (50, 60, 30))
        return im
    paste_bg(cv, cached('zsav', mk))
def bg_red(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((20, 4, 8), (60, 10, 16), 1.0); a_ += spot(360, 700, 600)[..., None] * np.array((90, 20, 20)); return up(a_)
    paste_bg(cv, cached('zred', mk))
    r = random.Random(4)
    for i in range(40): x = r.uniform(0, 720); y = (r.uniform(0, 1280) - lt_ * r.uniform(10, 30)) % 1300; s_ = r.uniform(1, 3); cv.ell(x - s_, y - s_, x + s_, y + s_, (255, 120, 100, int(r.uniform(40, 120))))
def bg_forest(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((10, 30, 30), (20, 60, 40), 1.0); im = up(a_); c = sub_cv(im); r = random.Random(3)
        for i in range(40):
            x = r.uniform(-40, 760); y = r.uniform(700, 1300); h = r.uniform(160, 320); col = mixc((30, 90, 50), (70, 150, 70), r.random())
            c.poly([(x, y - h), (x - h * .35, y), (x + h * .35, y)], col)
        return im
    paste_bg(cv, cached('zfor', mk))
def bg_sand(cv, lt_, pan=0, **k):
    def mk():
        a_ = vgrad((120, 90, 56), (150, 112, 70), 1.0); n = fbs.fbm(720, 1280, 5, ((8, 14, 1), (30, 50, .4))) if hasattr(fbs, 'fbm') else None
        im = up(a_); c = sub_cv(im); r = random.Random(2)
        for i in range(900): x, y = r.uniform(0, 720), r.uniform(0, 1280); rr = r.uniform(1, 4); c.ell(x - rr, y - rr, x + rr, y + rr, (100 + r.randint(0, 60), 76 + r.randint(0, 40), 46, 160))
        return im
    paste_bg(cv, cached('zsand', mk))
kit.BG.update({'zsand': bg_sand, 'znc': bg_nightcity, 'zst2': bg_studio, 'zsav': bg_savanna, 'zred': bg_red, 'zfor': bg_forest})

# ======================= escenas =======================
def tower(cv, x, yb, h, a, col=(150, 170, 200)):
    w = h * .09
    pts = [(x - w, yb), (x - w * .7, yb - h * .35), (x - w * .45, yb - h * .62), (x - w * .22, yb - h * .82), (x - w * .06, yb - h * .93), (x, yb - h), (x + w * .06, yb - h * .93), (x + w * .22, yb - h * .82), (x + w * .45, yb - h * .62), (x + w * .7, yb - h * .35), (x + w, yb)]
    cv.poly(pts, col); cv.poly([(x, yb - h)] + [(x + w * .06, yb - h * .93), (x + w * .22, yb - h * .82), (x + w * .45, yb - h * .62), (x + w * .7, yb - h * .35), (x + w, yb), (x, yb)], dk(col, .72))
    for j in range(40):
        yy = yb - h * j / 40; ww = w * (1 - j / 44); cv.ln([(x - ww * .8, yy), (x + ww * .8, yy)], (255, 230, 170, 60), 1)
    gdot(cv, x, yb - h, 26, (255, 90, 90), int(180 + 60 * math.sin(a * 6)))
@elem
def e_zhero(cv, x, y, s, a, k=1.0, tower_on=True, **kk):
    side = 560 * k
    if tower_on: tower(cv, 560, 1200, 640, a)
    cube(cv, 330, 1200, side, a, glow=90)
@elem
def e_zhook(cv, x, y, s, a, **k):
    cv.rr(0, 330, 720, 560, 0, (0, 0, 0, 90))
    kin(cv, 360, 400, '8.000 MILLONES', 64, GD, a, -0.16)
    kin(cv, 360, 470, 'DE HUMANOS', 46, WHT, a, -0.16)
    kin(cv, 360, 535, 'EN UN SOLO CUBO', 44, CY, a, 2.9)
@elem
def e_zlow(cv, x, y, s, a, **k):
    tower(cv, 470, 1260, 1050, a)
    cube(cv, 270, 1260, 470, a, glow=60)
    kin(cv, 360, 440, 'MÁS BAJO QUE ESTO', 52, GD, a, .15)
@elem
def e_zblend(cv, x, y, s, a, **k):
    cx, cy = 360, 820
    cv.rr(cx - 150, cy + 170, cx + 150, cy + 300, 20, (70, 74, 90), OUT, 4); cv.ell(cx - 40, cy + 210, cx + 40, cy + 260, (220, 60, 60), OUT, 3)
    jar = [(cx - 190, cy - 280), (cx + 190, cy - 280), (cx + 140, cy + 170), (cx - 140, cy + 170)]
    cv.poly(jar, (180, 220, 255, 50))
    spin = a * 6; lvl = seg01(a, .6, 2.0)
    if lvl > 0: cv.poly([(cx - 140 - 50 * lvl * .9, cy + 170 - 400 * lvl), (cx + 140 + 50 * lvl * .9, cy + 170 - 400 * lvl), (cx + 140, cy + 170), (cx - 140, cy + 170)], (230, 150, 120, 200))
    r = random.Random(3)
    for i in range(40):
        rad = r.uniform(30, 140); ph = r.uniform(0, TAU) + spin * r.uniform(.8, 1.2); yy = cy + r.uniform(-240, 140)
        px = cx + math.cos(ph) * rad; u = 9 * (1 - lvl * .7)
        if u > 2: cv.rr(px - u, yy - u * .2, px + u, yy + u * 1.6, u * .4, SHIRTS[i % 8]); cv.ell(px - u * .6, yy - u * 1.3, px + u * .6, yy, SKINS[i % 6])
    cv.ln([(cx - 60, cy + 150), (cx + 60, cy + 150)], (220, 220, 230), 8)
    cv.ln(jar + [jar[0]], (220, 240, 255, 200), 5); cv.rr(cx - 200, cy - 310, cx + 200, cy - 270, 10, (70, 74, 90), OUT, 4)
    cv.ln([(cx - 160, cy - 250), (cx - 120, cy + 120)], (255, 255, 255, 90), 10)
@elem
def e_zscale(cv, x, y, s, a, **k):
    cx, cy = 360, 860
    cv.rr(cx - 230, cy - 20, cx + 230, cy + 30, 14, (200, 204, 214), OUT, 4); cv.rr(cx - 260, cy + 30, cx + 260, cy + 260, 24, (90, 96, 114), OUT, 4)
    cv.rr(cx - 150, cy + 90, cx + 150, cy + 190, 12, (14, 30, 20), OUT, 3)
    v = int(400 * seg01(a, 1.0, 1.9)); txf(cv, cx, cy + 140, f'{v} M t', 44, GR)
    lvl = seg01(a, 0, .9); cv.rr(cx - 200, cy - 20 - 360 * lvl, cx + 200, cy - 20, 30, (230, 150, 120, 220), OUT, 3)
    for i in range(int(14 * lvl)): r = random.Random(i); bx = cx + r.uniform(-170, 170); by = cy - 30 - r.uniform(0, 340 * lvl); cv.ell(bx - 8, by - 8, bx + 8, by + 8, None, (255, 220, 200, 160), 2)
@elem
def e_zm3(cv, x, y, s, a, **k):
    # 1 tonelada = 1 m³, con una persona al lado para la escala
    cube(cv, 300, 1120, 300, a, tex='liquid', glow=60)
    fig(cv, 560, 1140, 520, 'base', a, arms=((20, 0), (60, 50)), mouth='o', look=(-1, 0))
    if a > .2:
        k_ = min(pop(a, .2), 1.06); cv.rr(160 - 120 * k_, 600 - 40 * k_, 160 + 120 * k_, 600 + 40 * k_, 12, (12, 18, 30, 230), CY, 3); txf(cv, 160, 600, '1 t = 1 m³', int(32 * k_) + 2, CY)
@elem
def e_zgrow(cv, x, y, s, a, **k):
    k_ = .15 + .85 * seg01(a, 0, 1.8)
    cube(cv, 330, 1200, 560 * k_, a, glow=80)
    if a > 1.2:
        side = 560 * k_; x0 = 330 - side / 2 - side * .38 * .78 / 2
        cv.ln([(x0 - 26, 1200), (x0 - 26, 1200 - side)], GD, 5)
        for yy in (1200, 1200 - side): cv.ln([(x0 - 40, yy), (x0 - 12, yy)], GD, 5)
@elem
def e_zvs(cv, x, y, s, a, **k):
    tower(cv, 560, 1200, 640, a)
    cube(cv, 300, 1200, 571, a, glow=60)
    if a > .4:
        k_ = min(pop(a, .4), 1.06); cv.rr(560 - 90 * k_, 500 - 34 * k_, 560 + 90 * k_, 500 + 34 * k_, 10, (12, 18, 30, 230), (255, 120, 120), 3); txf(cv, 560, 500, '828 m', int(30 * k_) + 2, (255, 150, 150))
    cv.rr(300 - 90, 610 - 34, 300 + 90, 610 + 34, 10, (12, 18, 30, 230), GD, 3); txf(cv, 300, 610, '≈ 740 m', 30, GD)
@elem
def e_zespera(cv, x, y, s, a, **k):
    crowd_field(cv, a, 760, 1300, 90, 4, .6, 2.2, wave=1.0)
    kin(cv, 360, 520, 'PERO ESPERA…', 60, GD, a, .3)
def scale_scene(cv, a, tilt, left, right, labl, labr):
    pans = balance(cv, 360, 640, 440, tilt, a)
    (lx, ly), (rx, ry) = pans
    left(cv, lx, ly); right(cv, rx, ry)
    pill(cv, lx, ly + 70, labl, WHT, 22); pill(cv, rx, ry + 70, labr, GD, 22)
def humans_on(cv, x, y):
    r = random.Random(2)
    for i in range(14):
        c_, r_ = i % 5, i // 5; px = x - 80 + c_ * 40 + (r_ % 2) * 20; py = y - 26 - r_ * 34; u = 10
        cv.rr(px - u, py, px + u, py + u * 1.6, u * .4, SHIRTS[i % 8], OUT, 1); cv.ell(px - u * .65, py - u * 1.3, px + u * .65, py + u * .1, SKINS[i % 6], OUT, 1)
@elem
def e_zlivestock(cv, x, y, s, a, **k):
    tilt = .22 * seg01(a, .3, 1.5)
    def L(cv_, px, py): humans_on(cv_, px, py)
    def Rr(cv_, px, py): cow(cv_, px - 45, py - 70, .42, a); pig(cv_, px + 50, py - 60, .38, a)
    scale_scene(cv, a, tilt, L, Rr, 'HUMANOS', 'VACAS Y CERDOS')
@elem
def e_zwild(cv, x, y, s, a, t_el=0.0, t_wh=0.0, t_li=0.0, **k):
    for px, f, t0, lab in ((150, elephant, t_el, 'ELEFANTES'), (360, whale, t_wh, 'BALLENAS'), (575, lion, t_li, 'LEONES')):
        k_ = min(pop(a, t0), 1.08)
        if k_ <= 0: continue
        f(cv, px, 820, .78 * k_, a); txf(cv, px, 1010, lab, 24, WHT)
@elem
def e_zwild2(cv, x, y, s, a, **k):
    tilt = -.24 * seg01(a, .2, 1.4)
    def L(cv_, px, py): humans_on(cv_, px, py)
    def Rr(cv_, px, py): elephant(cv_, px - 40, py - 40, .2, a); lion(cv_, px + 40, py - 36, .2, a)
    scale_scene(cv, a, tilt, L, Rr, 'HUMANOS', 'MAMÍFEROS SALVAJES')
@elem
def e_zants(cv, x, y, s, a, **k):
    r = random.Random(5)
    for i in range(420):
        x0, y0 = r.uniform(-40, 760), r.uniform(380, 1300); ang = r.uniform(0, TAU) + math.sin(a + i) * .3; sp = r.uniform(20, 60)
        px = (x0 + math.cos(ang) * sp * a) % 800 - 40; py = (y0 + math.sin(ang) * sp * a - 380) % 920 + 380
        ant(cv, px, py, r.uniform(.8, 1.6), ang, a + i)
@elem
def e_zbars(cv, x, y, s, a, vals=(), t0=.2, **k):
    base = 1120; n = len(vals); mx = max(v for _, v, _, _ in vals)
    for i, (lab, v, col, draw) in enumerate(vals):
        px = 360 + (i - (n - 1) / 2) * 260; h = 600 * v / mx * seg01(a, t0 + i * .2, t0 + .8 + i * .2)
        cv.rr(px - 80, base - h, px + 80, base, 10, col, OUT, 3); txf(cv, px, base + 34, lab, 24, col)
        if draw: draw(cv, px, base - h - 80)
@elem
def e_ztitle(cv, x, y, s, a, l1='', l2='', c1=GD, c2=WHT, **k):
    kin(cv, 360, 600, l1, 54, c1, a, .1); kin(cv, 360, 680, l2, 54, c2, a, .5)
@elem
def e_zbact(cv, x, y, s, a, **k):
    r = random.Random(7)
    for i in range(70):
        px = (r.uniform(-40, 760) + math.sin(a * .6 + i) * 30); py = r.uniform(380, 1260) + math.cos(a * .5 + i) * 20
        bacterium(cv, px, py, r.uniform(14, 30), r.uniform(0, TAU) + a * .3, r.choice([(120, 230, 170), (255, 150, 180), (150, 200, 255)]), 230)
    if a > .9:
        k_ = min(pop(a, .9), 1.06); cv.rr(360 - 170 * k_, 1100 - 60 * k_, 360 + 170 * k_, 1100 + 60 * k_, 16, (10, 20, 20, 230), GR, 3); txf(cv, 360, 1100, '×1.000', int(64 * k_) + 2, GR)
@elem
def e_zplants(cv, x, y, s, a, **k):
    k_ = .82 * seg01(a, .6, 1.8); cx, cy, r = 360, 820, 230
    cv.ell(cx - r, cy - r, cx + r, cy + r, (60, 56, 70), OUT, 3)
    pts = [(cx, cy)] + [(cx + math.sin(t) * r, cy - math.cos(t) * r) for t in np.linspace(0, TAU * k_, max(3, int(90 * k_)))]
    if k_ > 0: cv.poly(pts, (90, 200, 110)); cv.ln(pts + [(cx, cy)], OUT, 2)
    stxt(cv, cx, cy + r + 70, f'{int(round(k_ * 100))}% PLANTAS', 52, GR)
@elem
def e_zdread(cv, x, y, s, a, **k):
    gdot(cv, 360, 800, 380, (255, 60, 60), int(80 + 40 * math.sin(a * 3)))
    globe(cv, 360, 820, 220, a, dots=0, seed=2)
    kin(cv, 360, 480, 'LO MÁS INQUIETANTE', 50, RD, a, .3)
def building_mass(cv, a, k_, seed=9):
    r = random.Random(seed); x = 30
    while x < 700:
        w = r.uniform(50, 110); h = r.uniform(150, 520) * k_; col = r.choice([(120, 124, 136), (150, 150, 160), (96, 100, 112)])
        cv.rr(x, 1180 - h, x + w, 1180, 3, col, OUT, 2)
        for wy in range(int(1180 - h + 14), 1170, 28):
            for wx in range(int(x + 8), int(x + w - 10), 20): cv.rr(wx, wy, wx + 10, wy + 14, 1, (60, 70, 90))
        x += w + 4
    for i in range(int(40 * k_)):
        bx, by = r.uniform(20, 700), r.uniform(1120, 1230); bottle(cv, bx, by, .7, r.uniform(-1.4, 1.4), r.choice([(110, 190, 240), (120, 220, 160), (240, 240, 240)]))
def bottle(cv, x, y, s, ang, col):
    c, sn = math.cos(ang), math.sin(ang)
    def P(u, v): return (x + u * c - v * sn, y + u * sn + v * c)
    cv.poly([P(-12 * s, -30 * s), P(12 * s, -30 * s), P(12 * s, 30 * s), P(-12 * s, 30 * s)], col + (200,)); cv.poly([P(-5 * s, -44 * s), P(5 * s, -44 * s), P(5 * s, -30 * s), P(-5 * s, -30 * s)], (60, 120, 220))
@elem
def e_z2020(cv, x, y, s, a, **k):
    k_ = seg01(a, .2, 3.2); building_mass(cv, a, .3 + .7 * k_)
    yr = int(1900 + 120 * seg01(a, 0, 1.2))
    stxt(cv, 360, 520, str(yr), 90, GD)
    for i, (lab, t0) in enumerate((('CEMENTO', 2.0), ('METAL', 2.45), ('PLÁSTICO', 2.85))):
        if a > t0: pill(cv, 140 + i * 220, 640, lab, (220, 220, 230), 22)
@elem
def e_zlifevs(cv, x, y, s, a, **k):
    tilt = .28 * seg01(a, .2, 1.1)
    pans = balance(cv, 360, 640, 440, tilt, a); (lx, ly), (rx, ry) = pans
    for i in range(6): r = random.Random(i); cv.ell(lx - 70 + r.uniform(0, 100), ly - 70 - r.uniform(0, 30), lx - 30 + r.uniform(0, 100), ly - 20 - r.uniform(0, 30), mixc((70, 170, 80), (40, 120, 60), r.random()), OUT)
    cow(cv, lx - 30, ly - 90, .25, a); elephant(cv, lx + 40, ly - 80, .18, a)
    for i in range(4): cv.rr(rx - 90 + i * 46, ry - 60 - (i % 2) * 50, rx - 50 + i * 46, ry - 10, 2, (130, 134, 146), OUT, 2)
    pill(cv, lx, ly + 70, 'SERES VIVOS', GR, 22); pill(cv, rx, ry + 70, 'LO FABRICADO', (220, 220, 230), 22)
@elem
def e_zplastic(cv, x, y, s, a, **k):
    tilt = .3 * seg01(a, .2, 1.2)
    pans = balance(cv, 360, 640, 440, tilt, a); (lx, ly), (rx, ry) = pans
    cow(cv, lx - 50, ly - 60, .22, a); lion(cv, lx + 10, ly - 60, .2, a); humans_on(cv, lx + 60, ly)
    r = random.Random(3)
    for i in range(30): bottle(cv, rx + r.uniform(-80, 80), ry - 30 - r.uniform(0, 80) * (1 - abs(r.uniform(-1, 1)) * .5), .8, r.uniform(-1.5, 1.5), r.choice([(110, 190, 240), (120, 220, 160), (240, 240, 240)]))
    pill(cv, lx, ly + 70, 'ANIMALES', GR, 20); pill(cv, rx, ry + 70, 'PLÁSTICO', CY, 22)
    if a > 1.6: kin(cv, 360, 470, '×2', 90, CY, a, 1.6)
@elem
def e_zend(cv, x, y, s, a, **k):
    building_mass(cv, a, 1.0 + .15 * math.sin(a * .5), 11)
    cube(cv, 360, 1180, 120, a, glow=120)
    pill(cv, 360, 1230, 'TODA LA HUMANIDAD', GD, 20)
@elem
def e_zexp(cv, x, y, s, a, **k):
    x0, y0, x1, y1 = 90, 1120, 640, 520
    cv.ln([(x0, y0), (x1, y0)], (200, 200, 210), 3); cv.ln([(x0, y0), (x0, y1)], (200, 200, 210), 3)
    k_ = seg01(a, .2, 1.6); pts = []
    for t in np.linspace(0, k_, 60): pts.append((x0 + (x1 - x0) * t, y0 - (y0 - y1) * (2 ** (t * 6) - 1) / 63))
    if len(pts) > 1: cv.ln(pts, RD, 7)
    for i in range(6):
        if k_ * 6 >= i + 1: px, py = x0 + (x1 - x0) * (i + 1) / 6, y0 - (y0 - y1) * (2 ** (i + 1) - 1) / 63; cv.ell(px - 9, py - 9, px + 9, py + 9, GD, OUT, 2)
    for i, yr in enumerate(('1900', '1960', '2020')): txf(cv, x0 + (x1 - x0) * i / 2, y0 + 30, yr, 22, (200, 200, 210))
    if a > .9: kin(cv, 360, 1210, '×2 CADA 20 AÑOS', 46, RD, a, .9)

SEG = [
[Sh('znc', [I('zhero', 360, 640, 1.0, pop=0), I('zhook', 360, 640, 1.0, pop=0)], ('vig',), PUSH, punch=.08, dof=2),
 Sh('znc', [I('zlow', 360, 640, 1.0, pop=0)], ('vig',), RISE, tr='whip', at='rascacielos', kick=6, dof=3)],
[Sh('zst2', [I('zblend', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='PRIMERO, HABRÍA QUE LICUARNOS', col=PK, t=.8)], ('vig',), PUSH, shake=.6),
 Sh('zst2', [I('zscale', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='TODA LA HUMANIDAD EN LA BÁSCULA', col=GD, t=.1)], ('vig',), FLAT, tr='whip', at='Juntos', kick=4),
 Sh('zst2', [I('zm3', 360, 640, 1.0, pop=0)], ('vig',), PUSH, tr='whip', at='agua')],
[Sh('znc', [I('zgrow', 360, 640, 1.0, pop=0), I('counter', 360, 470, .62, to=740, dur=1.0, pre='≈ ', post=' m', sub='DE LADO', col=GD, t='setecientos')], ('vig',), PULL, dof=3),
 Sh('znc', [I('zvs', 360, 640, 1.0, pop=0)], ('vig',), DOLLY, tr='whip', at='Burj', dof=3),
 Sh('znc', [I('zlow', 360, 640, 1.0, pop=0)], ('vig',), RISE, tr='flash', at='Toda', dof=3)],
[Sh('zst2', [I('zespera', 360, 640, 1.0, pop=0)], ('vig',), PUSH, kick=5),
 Sh('zsav', [I('zlivestock', 360, 640, 1.0, pop=0), I('stamp', 360, 470, text='CASI EL DOBLE', size=50, col=RD, t='doble')], ('vig',), FLAT, tr='whip', at='vacas', dof=4)],
[Sh('zsav', [I('zwild', 360, 640, 1.0, pop=0, t_el=3.1, t_wh=3.7, t_li=4.25), I('chip', 360, 470, text='MAMÍFEROS SALVAJES', col=GD, t='mamíferos')], ('vig',), PUSH, dof=4),
 Sh('zsav', [I('zwild2', 360, 640, 1.0, pop=0), I('stamp', 360, 470, text='6 VECES MENOS', size=50, col=RD, t='seis')], ('vig',), FLAT, tr='whip', at='pesan', dof=4)],
[Sh('zsand', [I('zants', 360, 640, 1.0, pop=0), I('counter', 360, 470, .62, to=20000, dur=1.0, post=' BILLONES', sub='HORMIGAS', fmt='{:,}', col=GD, t='veinte')], ('vig',), PUSH, dof=5),
 Sh('zst2', [I('zbars', 360, 640, 1.0, pop=0, vals=(('HUMANOS', 5, CY, None), ('HORMIGAS', 1, OR, lambda c, x, y: ant(c, x, y, 3.5, -1.57, 0)))), I('stamp', 360, 470, text='SOLO 1/5', size=54, col=OR, t='quinta')], ('vig',), FLAT, tr='whip', at='pero')],
[Sh('zred', [I('ztitle', 360, 640, 1.0, pop=0, l1='NO SOMOS', l2='LOS QUE MÁS PESAN')], ('vig',), PUSH, kick=4),
 Sh('micro', [I('zbact', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='BACTERIAS', col=GR, t=.1)], ('vig',), PUSH, tr='whip', at='bacterias'),
 Sh('zfor', [I('zplants', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='DE TODA LA VIDA DE LA TIERRA', col=GR, t='ochenta')], ('vig',), PULL, tr='whip', at='plantas', dof=5)],
[Sh('zred', [I('zdread', 360, 640, 1.0, pop=0)], ('vig',), PUSH, shake=.4),
 Sh('znc', [I('z2020', 360, 640, 1.0, pop=0)], ('vig',), RISE, tr='slam', at='año', kick=6, dof=2),
 Sh('zst2', [I('zlifevs', 360, 640, 1.0, pop=0), I('stamp', 360, 470, text='YA PESA MÁS', size=54, col=RD, t='superó')], ('vig',), FLAT, tr='flash', at='superó', kick=8)],
[Sh('zst2', [I('zplastic', 360, 640, 1.0, pop=0)], ('vig',), PUSH, kick=5)],
[Sh('znc', [I('zend', 360, 640, 1.0, pop=0)], ('vig',), PULL, dof=2),
 Sh('zred', [I('zexp', 360, 640, 1.0, pop=0)], ('vig',), PUSH, tr='whip', at='esa', kick=4)],
]

if __name__ == '__main__': run(SEG, KEYS)
