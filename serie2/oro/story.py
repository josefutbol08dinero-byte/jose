import sys; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/titanic', '/home/user/jose/serie2/monalisa', '/home/user/jose/serie2/oro']
from kit import *
import kit
_sp = importlib.util.spec_from_file_location('bmstory', '/home/user/jose/serie2/bermudas/story.py'); bm = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(bm)
from ship import gpoly, gdot
import chars as C
from chars import man, bust, shade, smooth
import gold as G
from gold import ingot, coin, cube, warp_to, pal, fbm, STOPS, SILVER, IRON
from PIL import ImageFont
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
RQ.FADE_IN = 0
I = bm.I; Sh = bm.Sh; ease = bm.ease; mixc = bm.mixc; pill = bm.pill; noise2 = bm.noise2
SS = R.S
CY = (90, 220, 255); RD = (236, 60, 60); AM = (255, 196, 64); GR = (110, 230, 150); WHT = (255, 255, 255); GD = (255, 210, 90)
OUT = (14, 10, 8)
KEYS = {'oxida', 'codiciado', 'miles', 'oro', 'vale', 'tanto', 'espacio', 'forjó', 'millones', 'chocaron', 'neutrones', 'tierra', 'meteoritos', 'rarísimo',
        'cubo', 'veintidós', 'metros', 'estropea', 'hierro', 'plata', 'ennegrece', 'moneda', 'dos', 'mil', 'brillando', 'blando', 'gramo', 'kilómetros',
        'lámina', 'luz', 'egipcios', 'carne', 'dioses', 'reyes', 'monedas', 'billetes', 'bóvedas', 'móvil', 'astronautas', 'electricidad', 'sol',
        'derrumba', 'comprar', 'dispara', 'raro', 'bello', 'eterno', 'metal'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.14, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5); DEEP = (1.0, 1.24, .5, .5, .5, .5)
TAU = 2 * math.pi
FSERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
_FT = {}
def fnt(path, sz):
    k = (path, int(sz))
    if k not in _FT: _FT[k] = ImageFont.truetype(path, max(2, int(sz)))
    return _FT[k]
def txf(cv, x, y, t, sz, col, path=FB, anchor='mm'): cv.d.text(cv.P(x, y), t, font=fnt(path, sz * SS), fill=col, anchor=anchor)
def clamp01(v): return max(0.0, min(1.0, v))
def seg01(a, t0, t1): return ease((a - t0) / max(t1 - t0, 1e-3))
def sparkle(cv, x, y, r, a=255, col=(255, 250, 220)):
    if r < 1: return
    gdot(cv, x, y, r * 1.6, (255, 220, 140), int(a * .5))
    for ang, L in ((0, 1.0), (math.pi / 2, 1.0), (math.pi / 4, .45), (3 * math.pi / 4, .45)):
        dx, dy = math.cos(ang) * r * 2.4 * L, math.sin(ang) * r * 2.4 * L
        cv.poly([(x - dx, y - dy), (x - dy * .06, y + dx * .06), (x + dx, y + dy), (x + dy * .06, y - dx * .06)], col + (int(a),))
    cv.ell(x - r * .3, y - r * .3, x + r * .3, y + r * .3, (255, 255, 255, int(a)))
def glints(cv, a, pts, seed=1, rmax=14):
    r = random.Random(seed)
    for (x, y) in pts:
        ph = r.random() * 6; k = max(0, math.sin(a * 2.2 + ph)) ** 6
        if k > .05: sparkle(cv, x, y, rmax * k, 255 * k)
_BG = {}
def cached(key, fn):
    if key not in _BG: _BG[key] = fn()
    return _BG[key]
def paste_bg(cv, im): cv.im.paste(im, (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def radial(top, mid, cx=360, cy=640, rad=700, edge=(0, 0, 0)):
    yy, xx = np.mgrid[:1280, :720].astype(np.float32); d = np.clip(np.hypot(xx - cx, yy - cy) / rad, 0, 1)[..., None]
    a = np.array(mid, np.float32) * (1 - d) ** 1.4 + np.array(edge, np.float32) * (1 - (1 - d) ** 1.4)
    a += (fbm(720, 1280, 3, ((6, 10, 1), (20, 30, .4))) - .5)[..., None] * 10
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((720 * SS, 1280 * SS), Image.BICUBIC)

# ======================= fondos =======================
def bg_velvet(cv, lt, pan=0, **k):
    paste_bg(cv, cached('velvet', lambda: radial(None, (70, 46, 22), 360, 700, 760, (6, 4, 3))))
def bg_dark(cv, lt, pan=0, **k):
    paste_bg(cv, cached('dark', lambda: radial(None, (40, 34, 30), 360, 640, 760, (4, 4, 5))))
def bg_cosmos(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 11, ((3, 5, 1), (8, 12, .6), (20, 30, .3), (50, 80, .15)))
        n2 = fbm(720, 1280, 12, ((4, 6, 1), (10, 16, .5), (26, 40, .25)))
        a = np.zeros((1280, 720, 3), np.float32) + np.array((3, 4, 12))
        a += (np.clip(n - .45, 0, 1) ** 1.6)[..., None] * np.array((140, 60, 160)) + (np.clip(n2 - .5, 0, 1) ** 1.8)[..., None] * np.array((40, 110, 200))
        r = np.random.default_rng(4); ys, xs = r.integers(0, 1280, 900), r.integers(0, 720, 900); a[ys, xs] = r.uniform(120, 255, (900, 1))
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((720 * SS, 1280 * SS), Image.BICUBIC)
        d = ImageDraw.Draw(im); rr = random.Random(5)
        for i in range(60): x, y = rr.uniform(0, 720) * SS, rr.uniform(0, 1280) * SS; s_ = rr.uniform(1, 2.6) * SS; d.ellipse([x - s_, y - s_, x + s_, y + s_], fill=(255, 255, 255))
        return im
    paste_bg(cv, cached('cosmos', mk))
def bg_city(cv, lt, pan=0, **k):
    def mk():
        y_ = np.linspace(0, 1, 1280)[:, None, None]
        sky = np.array((60, 120, 200), np.float32) * (1 - y_) + np.array((200, 220, 236), np.float32) * y_
        im = Image.fromarray(np.clip(np.repeat(sky, 720, 1), 0, 255).astype(np.uint8)).resize((720 * SS, 1280 * SS)); cv2 = Cv(); cv2.im = im; cv2.d = ImageDraw.Draw(im, 'RGBA')
        r = random.Random(3)
        for layer, (yb, col, hmin, hmax) in enumerate(((900, (150, 170, 196), 200, 420), (930, (110, 124, 150), 150, 330))):
            x = -20
            while x < 740:
                w = r.uniform(60, 120); h = r.uniform(hmin, hmax)
                gpoly(cv2, [(x, yb - h), (x + w, yb - h), (x + w, yb), (x, yb)], mixc(col, (255, 255, 255), .1), mixc(col, (0, 0, 0), .2), None, horiz=True)
                for yy in range(int(yb - h + 14), int(yb) - 10, 22):
                    for xx in range(int(x + 8), int(x + w - 10), 16): cv2.rr(xx, yy, xx + 8, yy + 12, 0, mixc(col, (40, 60, 90), .5))
                x += w + r.uniform(4, 16)
        gpoly(cv2, [(-10, 930), (730, 930), (730, 1290), (-10, 1290)], (200, 196, 186), (140, 136, 128), None)
        for i in range(14): cv2.ln([(360 + (i - 7) * 50, 930), (360 + (i - 7) * 160, 1290)], (150, 146, 138), 2)
        for j in range(5): yy = 960 + j * j * 16; cv2.ln([(-10, yy), (730, yy)], (150, 146, 138), 2)
        return im
    paste_bg(cv, cached('city', mk))
def bg_cave(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 21, ((5, 8, 1), (14, 22, .6), (40, 60, .3), (100, 160, .15)))
        a = np.array((70, 58, 48), np.float32) * (.4 + .9 * n[..., None])
        yy, xx = np.mgrid[:1280, :720]; a *= np.clip(1.25 - np.hypot(xx - 400, yy - 560) / 700, .12, 1.2)[..., None]
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((720 * SS, 1280 * SS), Image.BICUBIC)
    paste_bg(cv, cached('cave', mk))
def bg_studio(cv, lt, pan=0, **k):
    def mk():
        im = radial(None, (66, 62, 58), 360, 560, 820, (8, 8, 9)); cv2 = Cv(); cv2.im = im; cv2.d = ImageDraw.Draw(im, 'RGBA')
        gpoly(cv2, [(-10, 860), (730, 860), (730, 1290), (-10, 1290)], (50, 46, 42), (14, 12, 10), None, gloss=.1)
        return im
    paste_bg(cv, cached('studio', mk))
def bg_sand(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 31, ((8, 14, 1), (30, 50, .5), (90, 160, .3), (240, 400, .2)))
        a = np.array((214, 176, 120), np.float32) * (.72 + .4 * n[..., None])
        yy, xx = np.mgrid[:1280, :720]; a *= np.clip(1.2 - np.hypot(xx - 360, yy - 640) / 900, .35, 1.1)[..., None]
        rip = np.sin(yy / 18 + n * 14) * 6; a += rip[..., None]
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((720 * SS, 1280 * SS), Image.BICUBIC)
    paste_bg(cv, cached('sand', mk))
def bg_wood(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 41, ((2, 40, 1), (4, 120, .5), (8, 300, .2)))
        a = np.array((90, 56, 30), np.float32) * (.55 + .6 * n[..., None])
        yy, xx = np.mgrid[:1280, :720]; a *= np.clip(1.25 - np.hypot(xx - 360, yy - 560) / 760, .2, 1.2)[..., None]
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((720 * SS, 1280 * SS), Image.BICUBIC)
    paste_bg(cv, cached('wood', mk))
def bg_tomb(cv, lt, pan=0, **k):
    def mk():
        n = fbm(720, 1280, 51, ((6, 10, 1), (20, 30, .5), (60, 90, .25)))
        a = np.array((176, 136, 84), np.float32) * (.6 + .5 * n[..., None])
        ys, xs = np.mgrid[:1280, :720]; a *= (1 - .3 * (((ys % 110) < 3) | (((xs + (ys // 110) % 2 * 90) % 180) < 3)))[..., None]
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((720 * SS, 1280 * SS), Image.BICUBIC); cv2 = Cv(); cv2.im = im; cv2.d = ImageDraw.Draw(im, 'RGBA')
        r = random.Random(7)
        for col in range(9):   # jeroglíficos
            x = 30 + col * 80; cv2.ln([(x - 34, 120), (x - 34, 860)], (90, 60, 30, 140), 2)
            y = 140
            while y < 840:
                g = r.randint(0, 5); c_ = r.choice([(40, 70, 120, 200), (130, 40, 30, 200), (50, 36, 20, 210)])
                if g == 0: cv2.ell(x - 14, y, x + 14, y + 24, None, c_, 4); cv2.ell(x - 4, y + 8, x + 4, y + 16, c_)
                elif g == 1: cv2.ln([(x - 16, y + 20), (x - 4, y), (x + 16, y + 6), (x + 12, y + 24)], c_, 4)
                elif g == 2: cv2.poly([(x - 14, y + 26), (x, y), (x + 14, y + 26)], c_)
                elif g == 3: cv2.ln([(x - 16, y + 12), (x + 16, y + 12)], c_, 5); cv2.ln([(x, y), (x, y + 26)], c_, 4)
                elif g == 4: cv2.ell(x - 8, y, x + 8, y + 12, c_); cv2.ln([(x, y + 12), (x, y + 28)], c_, 4); cv2.ln([(x - 10, y + 18), (x + 10, y + 18)], c_, 4)
                else: cv2.rr(x - 16, y + 4, x + 16, y + 22, 6, None, c_, 4)
                y += 40
        gpoly(cv2, [(-10, 940), (730, 940), (730, 1290), (-10, 1290)], (120, 90, 54), (40, 28, 16), None)
        return im
    paste_bg(cv, cached('tomb', mk))
    fl = .85 + .15 * math.sin(lt * 11) * math.sin(lt * 4.7)
    for tx in (60, 660): gdot(cv, tx, 380, 330 * fl, (255, 150, 60), 90)
def bg_vault(cv, lt, pan=0, **k):
    def mk():
        im = radial(None, (60, 64, 70), 360, 520, 800, (6, 7, 8)); cv2 = Cv(); cv2.im = im; cv2.d = ImageDraw.Draw(im, 'RGBA')
        # puerta circular de la bóveda al fondo
        cx, cy = 360, 430; cv2.ell(cx - 200, cy - 200, cx + 200, cy + 200, (70, 74, 80), OUT, 3)
        gpoly(cv2, [(cx + 200 * math.cos(t), cy + 200 * math.sin(t)) for t in np.linspace(0, TAU, 40)], (150, 156, 164), (50, 54, 60), OUT, 3, horiz=True, gloss=.3)
        cv2.ell(cx - 150, cy - 150, cx + 150, cy + 150, None, (40, 42, 46), 6)
        for i in range(12): t = i / 12 * TAU; cv2.ell(cx + 175 * math.cos(t) - 9, cy + 175 * math.sin(t) - 9, cx + 175 * math.cos(t) + 9, cy + 175 * math.sin(t) + 9, (190, 196, 204), OUT, 1.5)
        cv2.ell(cx - 40, cy - 40, cx + 40, cy + 40, (110, 116, 124), OUT, 2)
        for i in range(3): t = i / 3 * TAU; cv2.ln([(cx, cy), (cx + 120 * math.cos(t), cy + 120 * math.sin(t))], (170, 176, 184), 10)
        gpoly(cv2, [(-10, 760), (730, 760), (730, 1290), (-10, 1290)], (44, 46, 50), (12, 12, 14), None, gloss=.15)
        # pilas de lingotes (vista cacheada)
        for row in range(3):
            for k_ in range(5):
                bx = 70 + k_ * 145 + (row % 2) * 30; by = 840 + row * 150; sc = 120 + row * 22
                for lvl in range(3 - (k_ % 2)):
                    ingot(cv2, bx, by - lvl * sc * .17, sc, .1 * (k_ - 2), .5, stamp=None, shadow=(lvl == 0))
        return im
    paste_bg(cv, cached('vault', mk))
def bg_tech(cv, lt, pan=0, **k):
    def mk():
        im = radial(None, (16, 40, 70), 360, 640, 800, (2, 4, 10)); d = ImageDraw.Draw(im, 'RGBA')
        for i in range(0, 720, 40): d.line([i * SS, 0, i * SS, 1280 * SS], fill=(60, 140, 220, 22), width=2)
        for j in range(0, 1280, 40): d.line([0, j * SS, 720 * SS, j * SS], fill=(60, 140, 220, 22), width=2)
        return im
    paste_bg(cv, cached('tech', mk))
def bg_market(cv, lt, pan=0, **k):
    def mk():
        im = radial(None, (24, 20, 30), 360, 640, 800, (2, 2, 4)); d = ImageDraw.Draw(im, 'RGBA')
        for j in range(300, 1100, 100): d.line([40 * SS, j * SS, 680 * SS, j * SS], fill=(120, 120, 160, 40), width=2)
        return im
    paste_bg(cv, cached('market', mk))
kit.BG.update({'velvet': bg_velvet, 'dark': bg_dark, 'cosmos': bg_cosmos, 'city': bg_city, 'cave': bg_cave, 'studio': bg_studio, 'sand': bg_sand,
               'wood': bg_wood, 'tomb': bg_tomb, 'vault': bg_vault, 'tech': bg_tech, 'market': bg_market})
def fx_bokeh(cv, lt, **k):
    r = random.Random(2)
    for i in range(16):
        x = (r.uniform(0, 720) + math.sin(lt * .3 + i) * 30); y = (r.uniform(0, 1280) - lt * r.uniform(6, 20)) % 1300; rr = r.uniform(10, 40)
        cv.ell(x - rr, y - rr, x + rr, y + rr, (255, 200, 110, r.randint(10, 26)))
def fx_vig(cv, lt, **k):
    if 'vig' not in _BG:
        yy, xx = np.mgrid[:1280, :720].astype(np.float32); d = ((xx - 360) / 520) ** 2 + ((yy - 640) / 860) ** 2
        _BG['vig'] = Image.fromarray(np.clip(d * 150, 0, 150).astype(np.uint8)).resize((720 * SS, 1280 * SS))
    cv.im.paste((0, 0, 0), (0, 0), _BG['vig']); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def fx_dust(cv, lt, **k):
    r = random.Random(9)
    for i in range(40):
        x = (r.uniform(0, 720) + math.sin(lt * .5 + i) * 20) % 720; y = (r.uniform(0, 1280) - lt * r.uniform(5, 15)) % 1280; rr = r.uniform(.8, 2.2)
        cv.ell(x - rr, y - rr, x + rr, y + rr, (255, 230, 180, r.randint(40, 140)))
kit.FX.update(bokeh=fx_bokeh, vig=fx_vig, dust=fx_dust)

# ======================= utilidades de escena =======================
def hull_mask(cv, P, blur=0):
    m = Image.new('L', cv.im.size); ImageDraw.Draw(m).polygon([cv.P(*p) for p in P], fill=255)
    return m.filter(ImageFilter.GaussianBlur(blur)) if blur else m
def convex(P):
    pts = sorted(set((round(x, 2), round(y, 2)) for x, y in P))
    if len(pts) < 3: return pts
    def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]
_NZ = {}
def corrosion(cv, P, k, col1, col2, seed=1, blotch=False):
    """Óxido / pátina que avanza sobre la silueta P (k = 0..1)."""
    if k <= 0: return
    key = (seed, blotch)
    if key not in _NZ: _NZ[key] = fbm(720 * SS // 2, 1280 * SS // 2, seed, ((10, 16, 1), (30, 50, .6), (90, 150, .35), (240, 400, .2)))
    n = _NZ[key]; hp = convex(P); xs = [p[0] for p in hp]; ys = [p[1] for p in hp]
    x0, y0, x1, y1 = int(min(xs)) - 4, int(min(ys)) - 4, int(max(xs)) + 4, int(max(ys)) + 4
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(720, x1), min(1280, y1)
    sub = n[y0 * SS // 2:y1 * SS // 2, x0 * SS // 2:x1 * SS // 2]
    thr = np.clip((k * 1.15 - sub) * 8, 0, 1)
    col = np.array(col1, np.float32) * (1 - sub[..., None]) + np.array(col2, np.float32) * sub[..., None]
    if blotch: col *= (.6 + .6 * sub[..., None])
    tex = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).resize(((x1 - x0) * SS, (y1 - y0) * SS))
    am = Image.fromarray((thr * 255).astype(np.uint8)).resize(((x1 - x0) * SS, (y1 - y0) * SS))
    m = Image.new('L', tex.size); ImageDraw.Draw(m).polygon([((px - x0) * SS, (py - y0) * SS) for px, py in hp], fill=255)
    m = Image.fromarray((np.asarray(m, np.float32) * np.asarray(am, np.float32) / 255).astype(np.uint8))
    cv.im.paste(tex, (x0 * SS, y0 * SS), m); cv.d = ImageDraw.Draw(cv.im, 'RGBA')

# ======================= escenas =======================
# --- 0a: el gancho — el hierro se oxida, el oro no ---
@elem
def e_hook(cv, x, y, s, a, **k):
    gdot(cv, 470, 760, 300, (255, 190, 90), 60)
    # hierro (izq)
    Pi = ingot(cv, 200, 960, 240, .5, .55, stamp=('IRON', 'Fe', ''), stops=IRON)
    kr = clamp01((a - .6) / 1.6); corrosion(cv, Pi, kr, (170, 70, 20), (96, 40, 14), 3, True)
    for i in range(int(kr * 14)):
        t = (a * .6 + i / 14) % 1; fx_ = 140 + (i * 37) % 120; cv.rr(fx_, 960 + t * 260, fx_ + 5, 965 + t * 260, 1, (140, 60, 20, int(220 * (1 - t))))
    # oro (der): cae y rebota
    t = clamp01(a / .35); yy = 420 + (900 - 420) * t * t
    if a > .35: yy = 900 - abs(math.sin((a - .35) * 14)) * 30 * math.exp(-(a - .35) * 7)
    P = ingot(cv, 480, yy, 300, -.35, .55, sweep=(a * .45) % 1.6 - .2)
    if .33 < a < .9: f_ = 1 - (a - .33) / .57; gdot(cv, 480, 880, 300 * (1.4 - f_ * .4), (255, 240, 200), int(240 * f_))
    glints(cv, a, [(400, 800), (560, 830), (520, 760)], 3, 18)
    txf(cv, 200, 1110, 'HIERRO', 30, (200, 200, 205)); txf(cv, 480, 1110, 'ORO', 34, GD)
    if a > .9: txf(cv, 200, 1150, f'{int(kr * 100)} % oxidado', 22, (230, 120, 60))
# --- 0b: codiciado durante miles de años ---
def crown(cv, x, y, s, a):
    pts = [(x - 90 * s, y), (x + 90 * s, y), (x + 100 * s, y - 70 * s), (x + 60 * s, y - 30 * s), (x + 30 * s, y - 90 * s), (x, y - 40 * s), (x - 30 * s, y - 90 * s), (x - 60 * s, y - 30 * s), (x - 100 * s, y - 70 * s)]
    gpoly(cv, pts, (255, 226, 130), (150, 96, 20), (70, 40, 6), 2, gloss=.45, gpos=.3, horiz=True)
    gpoly(cv, [(x - 92 * s, y - 2), (x + 92 * s, y - 2), (x + 92 * s, y + 22 * s), (x - 92 * s, y + 22 * s)], (255, 236, 160), (160, 104, 24), (70, 40, 6), 2, gloss=.4)
    for i, c_ in enumerate(((220, 30, 40), (40, 90, 220), (40, 200, 120), (40, 90, 220), (220, 30, 40))):
        jx = x + (i - 2) * 38 * s; cv.ell(jx - 8 * s, y + 3 * s, jx + 8 * s, y + 17 * s, c_, (60, 30, 6), 1.5); cv.ell(jx - 4 * s, y + 5 * s, jx, y + 9 * s, (255, 255, 255, 200))
    for (px, py) in ((x + 100 * s, y - 70 * s), (x + 30 * s, y - 90 * s), (x - 30 * s, y - 90 * s), (x - 100 * s, y - 70 * s)): cv.ell(px - 8 * s, py - 8 * s, px + 8 * s, py + 8 * s, (255, 240, 190), (70, 40, 6), 1.5)
@elem
def e_treasure(cv, x, y, s, a, **k):
    cx, cy = 360, 900
    gdot(cv, cx, cy - 120, 380, (255, 190, 90), 90)
    # cofre (tapa abierta detrás)
    gpoly(cv, [(cx - 230, cy - 120), (cx + 230, cy - 120), (cx + 200, cy - 360), (cx - 200, cy - 360)], (110, 66, 32), (60, 34, 14), OUT, 3, horiz=True, gloss=.12)
    for u in (-150, 0, 150): cv.ln([(cx + u, cy - 120), (cx + u * .87, cy - 360)], (60, 56, 52), 12)
    gpoly(cv, [(cx - 240, cy - 120), (cx + 240, cy - 120), (cx + 240, cy + 140), (cx - 240, cy + 140)], (120, 72, 34), (56, 32, 14), OUT, 3, horiz=True, gloss=.1)
    for u in (-170, 0, 170): gpoly(cv, [(cx + u - 12, cy - 120), (cx + u + 12, cy - 120), (cx + u + 12, cy + 140), (cx + u - 12, cy + 140)], (150, 146, 140), (60, 58, 56), OUT, 1.5, horiz=True, gloss=.3)
    # montón de monedas
    r = random.Random(4)
    for i in range(70):
        t = i / 70; px = cx + r.uniform(-1, 1) * 220 * (1 - t * .55); py = cy - 120 - t * 120 + r.uniform(-10, 10)
        coin(cv, px, py, r.uniform(22, 30), 'roman' if i % 3 else 'lion', tilt=r.uniform(.35, .55), rot=r.uniform(0, 360) // 30 * 30)
    crown(cv, cx + 30, cy - 220, 1.1, a)
    # monedas que llueven
    for i in range(10):
        t = (a * .8 + i / 10) % 1; px = 80 + (i * 61) % 560; py = -60 + t * 900
        coin(cv, px, py, 26, 'roman', tilt=.9, spin=math.cos(a * 6 + i))
    glints(cv, a, [(cx - 120, cy - 170), (cx + 80, cy - 210), (cx + 150, cy - 150), (cx - 40, cy - 240), (cx + 30, cy - 300)], 5, 20)
# --- 0c: ¿por qué vale tanto? ---
@elem
def e_stack(cv, x, y, s, a, **k):
    gdot(cv, 360, 880, 380, (255, 190, 90), 80)
    sw = (a * .5) % 1.5 - .2; S_ = 190
    for (bx, by) in ((250, 1000), (470, 1000), (360, 1050)): ingot(cv, bx, by, S_, 0, .5, sweep=sw, stamp=None)
    for (bx, by) in ((300, 970), (420, 970)): ingot(cv, bx, by - 30, S_, 0, .5, sweep=sw, stamp=None, shadow=False)
    ingot(cv, 360, 905, S_, 0, .5, sweep=sw, shadow=False)
    glints(cv, a, [(300, 880), (420, 900), (360, 840)], 2, 22)
# --- 1a: estrellas de neutrones en espiral ---
def nstar(cv, x, y, r, a):
    gdot(cv, x, y, r * 6, (120, 170, 255), 70); gdot(cv, x, y, r * 2.4, (190, 220, 255), 200)
    cv.ell(x - r, y - r, x + r, y + r, (240, 248, 255))
@elem
def e_inspiral(cv, x, y, s, a, dur=4.3, **k):
    cx, cy = 360, 700; p = clamp01(a / dur); R_ = 240 * (1 - p * .78); w = 1.2 + p * p * 14
    th = a * w
    for ring in range(6):   # ondas gravitacionales
        t = (a * .5 + ring / 6) % 1; rr = 80 + t * 600
        cv.ell(cx - rr, cy - rr * .42, cx + rr, cy + rr * .42, None, (120, 170, 255, int(70 * (1 - t))), 2)
    for j in range(2):
        pts = []
        for q in range(40):
            tt = th - q * .08 - j * math.pi; rr_ = R_ * (1 + q * .006)
            pts.append((cx + math.cos(tt) * rr_, cy + math.sin(tt) * rr_ * .42))
        for q in range(len(pts) - 1): cv.ln([pts[q], pts[q + 1]], (150, 190, 255, int(160 * (1 - q / 40))), 6 * (1 - q / 40) + 1)
    for j in range(2):
        tt = th + j * math.pi; nstar(cv, cx + math.cos(tt) * R_, cy + math.sin(tt) * R_ * .42, 18, a)
    txf(cv, cx, cy + 260, '1 cucharadita = mil millones de toneladas', 22, (180, 200, 255))
# --- 1b: kilonova ---
@elem
def e_kilonova(cv, x, y, s, a, **k):
    cx, cy = 360, 700
    f = math.exp(-a * 2.2); gdot(cv, cx, cy, 500 * (1 - f * .4), (255, 220, 160), int(240 * f + 60)); gdot(cv, cx, cy, 160, (255, 255, 240), int(255 * f))
    r = random.Random(7)
    for i in range(160):
        ang = r.uniform(0, TAU); sp = r.uniform(120, 520); d = sp * (1 - math.exp(-a * 1.6)); px = cx + math.cos(ang) * d; py = cy + math.sin(ang) * d * .8
        col = r.choice([(255, 210, 90), (255, 180, 60), (255, 240, 170), (255, 120, 60)]); rr = r.uniform(2, 6)
        cv.ln([(px, py), (px - math.cos(ang) * 30 * (1 - a * .3), py - math.sin(ang) * 24 * (1 - a * .3))], col + (140,), rr * .8)
        cv.ell(px - rr, py - rr, px + rr, py + rr, col + (230,))
    for ring in range(3):
        rr = (a * 300 + ring * 60); cv.ell(cx - rr, cy - rr * .8, cx + rr, cy + rr * .8, None, (255, 200, 120, int(max(0, 160 - rr * .25))), 4)
    if a > .5:   # tabla periódica: Au
        k_ = clamp01((a - .5) / .3); bx, by = 520, 1000
        cv.rr(bx - 70, by - 80, bx + 70, by + 80, 10, (40, 28, 8, int(230 * k_)), (255, 210, 90, int(255 * k_)), 3)
        txf(cv, bx - 48, by - 56, '79', 22, (255, 230, 160, int(255 * k_)), FB, 'lm'); txf(cv, bx, by + 2, 'Au', 66, (255, 214, 100, int(255 * k_)))
        txf(cv, bx, by + 56, 'ORO', 20, (255, 230, 160, int(255 * k_)))
# --- 1c: meteorito sobre la Tierra joven ---
@elem
def e_meteor(cv, x, y, s, a, **k):
    ex, ey, er = 360, 1820, 1100
    gdot(cv, ex, ey, er + 60, (90, 150, 255), 120)
    m = Image.new('L', cv.im.size); ImageDraw.Draw(m).ellipse([*cv.P(ex - er, ey - er), *cv.P(ex + er, ey + er)], fill=255)
    if 'earth' not in _BG:
        n = fbm(720, 1280, 61, ((4, 6, 1), (10, 16, .6), (30, 44, .3)))
        a_ = np.where(n[..., None] > .55, np.array((90, 50, 30)) * (.6 + n[..., None]), np.array((20, 50, 90)) * (.6 + n[..., None]))
        a_ += np.clip((n - .7) * 6, 0, 1)[..., None] * np.array((255, 90, 20))
        _BG['earth'] = Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8)).resize(cv.im.size)
    cv.im.paste(_BG['earth'], (0, 0), m); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    t = clamp01(a / 1.3); mx, my = 760 - t * 420, -80 + t * 900
    for q in range(26):
        k_ = q / 26; px, py = mx + k_ * 260, my - k_ * 560; cv.ell(px - 30 * (1 - k_), py - 30 * (1 - k_), px + 30 * (1 - k_), py + 30 * (1 - k_), (255, int(200 - 120 * k_), 80, int(200 * (1 - k_))))
    gdot(cv, mx, my, 90, (255, 200, 120), 200); cv.ell(mx - 22, my - 22, mx + 22, my + 22, (90, 70, 60), (255, 210, 120), 3)
    for i in range(8): r_ = random.Random(i); px = mx + r_.uniform(-20, 60); py = my - r_.uniform(10, 200); cv.ell(px - 3, py - 3, px + 3, py + 3, (255, 220, 120))
    if a > 1.3:
        f = math.exp(-(a - 1.3) * 3); gdot(cv, 340, 820, 400, (255, 230, 170), int(255 * f))
# --- 2a: rarísimo: una tonelada de roca, pocos gramos ---
@elem
def e_ore(cv, x, y, s, a, **k):
    if 'rock' not in _BG:
        n = fbm(400, 300, 71, ((4, 4, 1), (12, 10, .5), (30, 24, .25)))
        col = np.array((110, 104, 98), np.float32) * (.5 + .7 * n[..., None])
        r = np.random.default_rng(3); ys, xs = r.integers(0, 300, 60), r.integers(0, 400, 60)
        for yy, xx in zip(ys, xs): col[max(0, yy - 2):yy + 2, max(0, xx - 2):xx + 3] = (255, 210, 80)
        _BG['rock'] = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)); _BG['rockpts'] = list(zip(xs, ys))
    rx, ry = 360, 860
    pts = smooth([(rx - 250, ry + 120), (rx - 280, ry - 40), (rx - 160, ry - 190), (rx + 40, ry - 220), (rx + 230, ry - 140), (rx + 280, ry + 30), (rx + 180, ry + 150)], 5)
    shade(cv, [(px + 14, py + 30) for px, py in pts], (0, 0, 0), 160, 14)
    m = Image.new('L', cv.im.size); ImageDraw.Draw(m).polygon([cv.P(*p) for p in pts], fill=255)
    big = _BG['rock'].resize((int(600 * SS), int(400 * SS))); tmp = Image.new('RGB', cv.im.size); tmp.paste(big, (int((rx - 300) * SS), int((ry - 220) * SS)))
    cv.im.paste(tmp, (0, 0), m); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    shade(cv, [(rx + 60, ry - 200), (rx + 280, ry - 120), (rx + 280, ry + 30), (rx + 180, ry + 150), (rx + 40, ry + 100)], (0, 0, 0), 90, 30)
    glints(cv, a, [(rx - 300 + px * 1.5, ry - 220 + py * 1.33) for px, py in _BG['rockpts'][:14] if True], 4, 10)
    txf(cv, 440, ry + 190, '1 TONELADA DE ROCA', 28, (230, 226, 220))
    # balanza con los gramos de oro
    bx, by = 560, 1120; k_ = seg01(a, 1.0, 1.6)
    cv.rr(bx - 90, by - 10, bx + 90, by + 30, 8, (60, 64, 70), OUT, 2); cv.rr(bx - 80, by - 18, bx + 80, by - 8, 4, (190, 196, 204), OUT, 1.5)
    for i in range(int(k_ * 5)): gpoly(cv, [(bx - 20 + i * 9, by - 20), (bx - 10 + i * 9, by - 30), (bx + i * 9, by - 20)], (255, 220, 110), (180, 120, 30), (80, 50, 10), 1)
    txf(cv, bx - 10, by + 64, '≈ 1-5 g DE ORO', 28, GD)
    # minero
    def prop(cv_, J):
        hx, hy = J['hf']; cv_.ln([(hx, hy + 60), (hx + 10, hy - 120)], (110, 70, 34), 9); gpoly(cv_, [(hx - 70, hy - 130), (hx + 90, hy - 110), (hx + 10, hy - 140)], (170, 170, 176), (70, 70, 74), OUT, 1.5)
    man(cv, 150, 1300, 560, 'miner', 'stand', 1, a, prop=prop, lite=.8)
    gdot(cv, 190, 1300 - 560 * .97, 50, (255, 240, 200), 200)
    beam(cv, [(190, 1300 - 560 * .97), (240, 1300 - 560 * .97), (520, 760), (360, 700)], (255, 240, 200), 30, 20)
def beam(cv, pts, col, a, blur): shade(cv, pts, col, a, blur)
# --- 2b: cubo de 22 m ---
@elem
def e_cube(cv, x, y, s, a, **k):
    g = seg01(a, 0, 1.0); S_ = 300 * (.2 + .8 * g)
    shade(cv, [(200, 990), (540, 990), (600, 1030), (150, 1030)], (0, 0, 0), int(140 * g), 16)
    P = cube(cv, 360, 1000, S_, .55, .22, sweep=(a * .4) % 1.6 - .2)
    if g > .95:
        top = min(p[1] for p in P); bot = max(p[1] for p in P); xl = min(p[0] for p in P) - 30
        cv.ln([(xl, top), (xl, bot)], WHT, 3); cv.ln([(xl - 12, top), (xl + 12, top)], WHT, 3); cv.ln([(xl - 12, bot), (xl + 12, bot)], WHT, 3)
        pill(cv, xl - 10, (top + bot) / 2, '22 m', WHT, 26)
    for i, (px, kd) in enumerate(((590, 'trader'), (630, 'miner'), (550, 'trader'))):   # personas para escala
        man(cv, px, 1040 + i * 8, 40, kd, 'stand', -1, a)
    glints(cv, a, [(300, 600), (450, 700), (520, 820)], 6, 20)
# --- 3a: hierro, plata, oro con el tiempo ---
@elem
def e_metals(cv, x, y, s, a, t_fe=1.36, t_ag=2.57, **k):
    yrs = int(min(100, a * 18)); txf(cv, 360, 640, f'AÑO {yrs}', 34, (220, 220, 230))
    Pf = ingot(cv, 150, 900, 200, .3, .55, stamp=('IRON', 'Fe', ''), stops=IRON)
    corrosion(cv, Pf, clamp01((a - t_fe) / 1.4), (180, 76, 22), (100, 40, 14), 3, True)
    Pa = ingot(cv, 360, 900, 200, .3, .55, stamp=('FINE SILVER', '999', ''), stops=SILVER)
    corrosion(cv, Pa, clamp01((a - t_ag) / 1.6) * .9, (40, 34, 30), (90, 70, 50), 8, True)
    ingot(cv, 570, 900, 200, .3, .55, sweep=(a * .4) % 1.6 - .2, stamp=('FINE GOLD', '999.9', ''))
    glints(cv, a, [(530, 840), (610, 860)], 8, 16)
    for xx, lab, col, t0 in ((150, 'HIERRO', (220, 120, 70), t_fe), (360, 'PLATA', (200, 200, 210), t_ag), (570, 'ORO', GD, 3.0)):
        txf(cv, xx, 1050, lab, 28, col)
        if a > t0 + .6:
            ok = lab == 'ORO'; txf(cv, xx, 1100, '✓ INTACTO' if ok else ('✗ OXIDADO' if lab == 'HIERRO' else '✗ ENNEGRECIDA'), 20, GR if ok else RD)
# --- 3b: una moneda de hace 2.000 años ---
@elem
def e_dig(cv, x, y, s, a, **k):
    cx, cy = 360, 820
    shade(cv, [(cx - 170, cy - 140), (cx + 170, cy - 140), (cx + 190, cy + 170), (cx - 190, cy + 170)], (60, 40, 20), 120, 20)
    coin(cv, cx, cy, 160, 'roman', tilt=.92, rot=0)
    # arena que cubre la moneda y se va barriendo
    k_ = seg01(a, 0, 1.6)
    if 'sandcov' not in _BG: _BG['sandcov'] = fbm(360, 360, 91, ((4, 4, 1), (12, 12, .5), (30, 30, .3)))
    n = _BG['sandcov']; m = np.clip((n - k_ * 1.1) * 6, 0, 1)
    yy, xx = np.mgrid[:360, :360]; m *= (np.hypot(xx - 180, yy - 180) < 178)
    tex = Image.fromarray(np.clip(np.array((214, 176, 120), np.float32) * (.75 + .4 * n[..., None]), 0, 255).astype(np.uint8)).resize((int(340 * SS), int(340 * SS)))
    am = Image.fromarray((m * 255).astype(np.uint8)).resize(tex.size)
    cv.im.paste(tex, (int((cx - 170) * SS), int((cy - 170) * SS)), am); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    # pincel
    bx = cx + math.sin(a * 7) * 120; by = cy - 60 + math.cos(a * 3) * 60 - k_ * 10
    if a < 1.9:
        cv.ln([(bx, by), (bx + 160, by - 260)], (140, 90, 40), 16); cv.ln([(bx + 100, by - 166), (bx + 120, by - 200)], (190, 170, 140), 18)
        for i in range(9): cv.ln([(bx - 16 + i * 4, by + 30), (bx + i * 2 - 6, by - 2)], (60, 40, 20), 3)
        for i in range(6): t = (a * 2 + i / 6) % 1; px = bx + (i - 3) * 14; cv.ell(px - 2, by + 30 + t * 40, px + 2, by + 34 + t * 40, (220, 186, 130, int(200 * (1 - t))))
    if a > 1.6: glints(cv, a, [(cx - 70, cy - 80), (cx + 90, cy - 30), (cx + 20, cy + 100)], 9, 26)
# --- 4a: 1 gramo -> hilo de 2 km ---
@elem
def e_wire(cv, x, y, s, a, **k):
    # pepita sobre la báscula
    bx, by = 160, 640
    cv.rr(bx - 100, by + 10, bx + 100, by + 70, 12, (40, 42, 46), OUT, 2); cv.rr(bx - 90, by - 4, bx + 90, by + 10, 4, (200, 204, 210), OUT, 1.5)
    cv.rr(bx - 50, by + 24, bx + 50, by + 58, 6, (20, 40, 30)); txf(cv, bx, by + 41, '1.00 g', 22, (120, 255, 160), '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf')
    gpoly(cv, smooth([(bx - 26, by - 4), (bx - 22, by - 24), (bx, by - 32), (bx + 24, by - 22), (bx + 28, by - 4)], 4), (255, 226, 130), (160, 100, 20), (70, 40, 6), 1.5, gloss=.4)
    # el hilo serpentea por la pantalla
    path = [(bx + 30, by - 10), (630, by - 10), (630, 760), (90, 760), (90, 860), (630, 860), (630, 960), (90, 960), (90, 1060), (630, 1060)]
    t = clamp01((a - .3) / 2.6); pts = [bm.along(path, q) for q in np.linspace(0, t, int(20 + t * 160))]
    if len(pts) > 1:
        cv.ln(pts, (120, 76, 14), 6); cv.ln(pts, (255, 214, 100), 3.5); cv.ln([(p[0], p[1] - 1) for p in pts], (255, 246, 200, 160), 1)
        hx, hy = pts[-1]; sparkle(cv, hx, hy, 10)
    pill(cv, 360, 1170, f'{t * 2.4:.1f} KM DE HILO', GD, 30)
# --- 4b: una lámina que deja pasar la luz ---
@elem
def e_leaf(cv, x, y, s, a, **k):
    hit = a < 1.1
    lx, ly = 360, 780
    gdot(cv, lx, ly - 40, 380, (255, 250, 220), int(120 + 120 * clamp01((a - 1.0) / .5)))
    if hit:   # el batidor golpea el paquete
        ph = (a * 4) % 1; up = abs(math.sin(ph * math.pi)) * 160
        gpoly(cv, [(lx - 200, ly + 100), (lx + 200, ly + 100), (lx + 200, ly + 220), (lx - 200, ly + 220)], (70, 60, 50), (30, 26, 22), OUT, 2, gloss=.15)
        sz = 60 + a * 120; gpoly(cv, [(lx - sz, ly + 80), (lx + sz, ly + 80), (lx + sz, ly + 100), (lx - sz, ly + 100)], (255, 226, 130), (190, 130, 30), (80, 50, 10), 1.5, gloss=.4)
        cv.ln([(lx + 40, ly - 60 - up), (lx + 260, ly - 260 - up)], (110, 70, 34), 16)
        gpoly(cv, [(lx - 40, ly - 130 - up), (lx + 80, ly - 130 - up), (lx + 80, ly - 50 - up), (lx - 40, ly - 50 - up)], (170, 170, 176), (60, 60, 64), OUT, 2, horiz=True, gloss=.3)
        if ph < .12: gdot(cv, lx, ly + 80, 70, (255, 240, 200), 200)
    else:   # lámina a contraluz (verde azulada por transmisión)
        k_ = clamp01((a - 1.1) / .4); wv = math.sin(a * 2) * 8
        pts = smooth([(lx - 220, ly - 260 + wv), (lx + 220, ly - 250 - wv), (lx + 230, ly + 240 + wv), (lx - 210, ly + 250 - wv)], 6)
        if 'leaf' not in _BG:
            n = fbm(300, 300, 101, ((5, 5, 1), (14, 14, .5), (40, 40, .3)))
            v = .55 + (n - .5) * .35; c = pal(v) * .45 + np.array((60, 150, 120)) * .55 * (1 - n[..., None] * .4)
            _BG['leaf'] = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))
        warp_to(cv, _BG['leaf'], [pts[0], pts[6], pts[12], pts[18]], int(220 * k_))
        cv.ln(pts + [pts[0]], (255, 220, 120, int(200 * k_)), 2)
        for i in range(5): cv.ln([(lx - 200 + i * 90, ly - 250), (lx - 180 + i * 85, ly + 240)], (255, 255, 255, int(20 * k_)), 3)
        txf(cv, lx, ly + 330, '0,0001 mm', 40, GD)
# --- 5a: tumba egipcia, la carne de los dioses ---
@elem
def e_tomb(cv, x, y, s, a, **k):
    mx, my = 360, 760; sc = 1.0
    gdot(cv, mx, my, 360, (255, 190, 90), 100)
    # nemes (tocado a rayas oro/azul)
    nem = smooth([(mx - 210, my + 260), (mx - 190, my + 20), (mx - 150, my - 180), (mx - 60, my - 250), (mx + 60, my - 250), (mx + 150, my - 180), (mx + 190, my + 20), (mx + 210, my + 260)], 4)
    gpoly(cv, nem + [(mx, my + 320)], (240, 190, 80), (140, 90, 20), (50, 30, 6), 3, gloss=.3, horiz=True)
    m = Image.new('L', cv.im.size); ImageDraw.Draw(m).polygon([cv.P(*p) for p in nem], fill=255)
    stripes = Image.new('RGBA', cv.im.size); d = ImageDraw.Draw(stripes)
    for i in range(-14, 15):
        xx = mx + i * 16; d.polygon([cv.P(xx, my - 260), cv.P(xx + 8, my - 260), cv.P(xx + 8 + i * 5, my + 300), cv.P(xx + i * 5, my + 300)], fill=(30, 50, 120, 230))
    cv.im.paste(stripes, (0, 0), Image.fromarray((np.asarray(m, np.float32) * np.asarray(stripes.split()[3], np.float32) / 255).astype(np.uint8))); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    # cara de oro
    fc = smooth([(mx - 110, my - 150), (mx + 110, my - 150), (mx + 118, my), (mx + 90, my + 120), (mx, my + 170), (mx - 90, my + 120), (mx - 118, my)], 5)
    gpoly(cv, fc, (255, 230, 140), (170, 110, 26), (60, 34, 6), 2.5, gloss=.45, gpos=.35, horiz=True)
    shade(cv, [(mx + 40, my - 150), (mx + 118, my - 60), (mx + 90, my + 120), (mx + 20, my + 160), (mx + 60, my)], (90, 50, 6), 110, 14)
    for ex in (-1, 1):
        cx_ = mx + ex * 50
        cv.poly([(cx_ - 34, my - 52), (cx_ + 34, my - 56), (cx_ + 44 * ex if ex > 0 else cx_ - 44, my - 40)], (20, 30, 70))
        cv.ell(cx_ - 30, my - 52, cx_ + 30, my - 28, (240, 236, 226), (20, 30, 70), 3); cv.ell(cx_ - 11, my - 51, cx_ + 11, my - 29, (20, 16, 14))
        cv.ln([(cx_ - 36, my - 74), (cx_, my - 84), (cx_ + 36, my - 76)], (20, 30, 70), 6)
    gpoly(cv, [(mx - 12, my - 40), (mx + 12, my - 40), (mx + 22, my + 40), (mx - 22, my + 40)], (255, 236, 160), (190, 130, 40), None, horiz=True)
    cv.ln([(mx - 36, my + 80), (mx, my + 86), (mx + 36, my + 80)], (120, 70, 14), 5)
    gpoly(cv, [(mx - 22, my + 160), (mx + 22, my + 160), (mx + 18, my + 290), (mx - 18, my + 290)], (60, 80, 160), (20, 30, 80), OUT, 2, horiz=True)
    for i in range(6): cv.ln([(mx - 20, my + 180 + i * 20), (mx + 20, my + 180 + i * 20)], (255, 210, 110), 3)
    cv.poly([(mx - 30, my - 160), (mx + 30, my - 160), (mx + 10, my - 240), (mx - 10, my - 240)], (255, 220, 120))
    glints(cv, a, [(mx - 70, my - 120), (mx + 90, my + 40), (mx - 150, my + 80), (mx + 20, my - 200)], 11, 22)
# --- 5b: los reyes lo convirtieron en monedas (Lidia) ---
C.KINDS['minter'] = dict(coat=(200, 180, 140), smock=True, legs=(196, 150, 110), hair=(40, 28, 20), stache='beard', skin=(200, 150, 110), shoes=(90, 60, 30))
C.KINDS['miner'] = dict(coat=(70, 80, 96), legs=(50, 54, 62), hair=(50, 40, 30), stache='thick', skin=(214, 170, 132), hat='cap', shoes=(40, 30, 24))
C.KINDS['trader'] = dict(coat=(30, 34, 44), legs=(30, 34, 44), hair=(50, 40, 30), stache=None, skin=(226, 186, 150), collar=True, shoes=(16, 14, 14))
@elem
def e_mint(cv, x, y, s, a, **k):
    gdot(cv, 360, 940, 420, (255, 140, 50), 110)
    # yunque con el cuño
    gpoly(cv, [(260, 960), (460, 960), (430, 1010), (290, 1010)], (90, 90, 96), (30, 30, 34), OUT, 2, gloss=.3)
    gpoly(cv, [(300, 1010), (420, 1010), (400, 1180), (320, 1180)], (70, 70, 76), (20, 20, 24), OUT, 2, horiz=True)
    ph = (a * 2.2) % 1; sw = math.sin(min(1, ph / .6) * math.pi)
    hit = ph > .6 and ph < .7
    def prop(cv_, J):
        hx, hy = J['hf']; ang = math.atan2(hy - J['sf'][1], hx - J['sf'][0])
        tx, ty = hx + math.cos(ang) * 30, hy + math.sin(ang) * 30
        cv_.ln([(hx, hy), (tx, ty)], (110, 70, 34), 9); gpoly(cv_, [(tx - 26, ty - 18), (tx + 26, ty - 18), (tx + 26, ty + 18), (tx - 26, ty + 18)], (150, 150, 156), (50, 50, 54), OUT, 1.5, gloss=.3)
    man(cv, 180, 1220, 560, 'minter', 'stand', 1, a, arms=((60, 40), (150 - sw * 60 if ph < .6 else 60 + (ph - .6) * 200, -40 + sw * 20)), prop=prop, lite=.9)
    cv.rr(330, 940, 390, 962, 3, (200, 200, 206), OUT, 1.5); coin(cv, 360, 938, 20, 'lion', tilt=.35)
    if hit or (ph > .6 and ph < .78):
        for i in range(12): ang = -math.pi * (i / 12); cv.ln([(360, 930), (360 + math.cos(ang) * 60, 930 + math.sin(ang) * 40)], (255, 220, 120, 200), 2)
        gdot(cv, 360, 930, 60, (255, 240, 200), 220)
    # moneda en primer plano
    k_ = seg01(a, .3, 1.0); coin(cv, 520, 640 - 0, 90 * k_ + 1, 'lion', tilt=.95, spin=math.cos(a * 2.5) if a < 1.2 else 1.0)
    txf(cv, 520, 760, 'LIDIA · 600 a.C.', 24, GD)
# --- 6: los billetes respaldados por oro ---
@elem
def e_note(cv, x, y, s, a, **k):
    glints(cv, a, [(150, 830), (300, 980), (480, 830), (600, 1120), (240, 1130)], 12, 18)
    k_ = seg01(a, 1.6, 2.3)
    if k_ <= 0: return
    nx, ny = 360, 640 - (1 - k_) * 200; w, h = 480 * k_, 220 * k_
    ly = Image.new('RGBA', (int(480 * SS), int(220 * SS)), (220, 226, 200, 255)); d = ImageDraw.Draw(ly)
    for i in range(0, 480 * SS, 6): d.line([i, 0, i - 120, 220 * SS], fill=(190, 200, 170), width=1)
    d.rectangle([8 * SS, 8 * SS, 472 * SS, 212 * SS], outline=(196, 150, 40), width=5 * SS); d.rectangle([20 * SS, 20 * SS, 460 * SS, 200 * SS], outline=(120, 100, 40), width=2 * SS)
    d.text((240 * SS, 50 * SS), 'GOLD CERTIFICATE', font=fnt(FSERIF, 34 * SS), fill=(150, 100, 20), anchor='mm')
    d.text((240 * SS, 100 * SS), 'PAYABLE IN GOLD COIN', font=fnt(FSERIF, 20 * SS), fill=(60, 50, 30), anchor='mm')
    d.text((240 * SS, 150 * SS), 'TO THE BEARER ON DEMAND', font=fnt(FSERIF, 16 * SS), fill=(60, 50, 30), anchor='mm')
    for cx_ in (70, 410): d.ellipse([(cx_ - 40) * SS, 80 * SS, (cx_ + 40) * SS, 160 * SS], outline=(196, 150, 40), width=4 * SS); d.text((cx_ * SS, 120 * SS), '20', font=fnt(FSERIF, 30 * SS), fill=(150, 100, 20), anchor='mm')
    ly = ly.rotate(-4 + (1 - k_) * 30, expand=True, resample=Image.BICUBIC); ly = ly.resize((max(1, int(ly.width * k_)), max(1, int(ly.height * k_))))
    shade(cv, [(nx - w / 2 + 10, ny - h / 2 + 14), (nx + w / 2 + 10, ny - h / 2 + 14), (nx + w / 2 + 10, ny + h / 2 + 14), (nx - w / 2 + 10, ny + h / 2 + 14)], (0, 0, 0), 140, 12)
    cv.layer_paste(ly, nx, ny)
    if k_ > .9:   # cadena: billete = oro
        for i in range(6): yy = ny + h / 2 + 10 + i * 26; cv.ell(352, yy, 368, yy + 22, None, (255, 210, 90), 4)
        pill(cv, 360, 1180, '1 BILLETE = ORO EN LA BÓVEDA', GD, 26)
# --- 7a: el oro dentro del móvil ---
@elem
def e_phone(cv, x, y, s, a, **k):
    ex = seg01(a, .2, 1.0)
    px, py, pw, ph = 360, 780, 280, 560
    # placa base que sale del móvil (vista explosionada)
    bx, by = px + 90 * ex, py
    gpoly(cv, [(bx - 130, by - 260), (bx + 130, by - 260), (bx + 130, by + 260), (bx - 130, by + 260)], (30, 90, 60), (10, 50, 30), OUT, 2, gloss=.1)
    r = random.Random(5)
    for i in range(40): x0 = bx - 120 + r.uniform(0, 240); y0 = by - 250 + r.uniform(0, 500); cv.ln([(x0, y0), (x0 + r.choice([-40, 40, 0]), y0 + r.choice([0, 40]))], (60, 160, 110, 160), 2)
    for (cx_, cy_, w, h) in ((bx - 50, by - 120, 90, 90), (bx + 60, by - 40, 60, 80), (bx - 40, by + 80, 120, 60)):
        gpoly(cv, [(cx_ - w / 2, cy_ - h / 2), (cx_ + w / 2, cy_ - h / 2), (cx_ + w / 2, cy_ + h / 2), (cx_ - w / 2, cy_ + h / 2)], (50, 50, 56), (16, 16, 20), OUT, 1.5, gloss=.2)
        for q in range(int(w / 12)):
            for yy in (cy_ - h / 2 - 6, cy_ + h / 2 + 1): gpoly(cv, [(cx_ - w / 2 + 4 + q * 12, yy), (cx_ - w / 2 + 10 + q * 12, yy), (cx_ - w / 2 + 10 + q * 12, yy + 5), (cx_ - w / 2 + 4 + q * 12, yy + 5)], (255, 220, 110), (180, 120, 30), None)
    for q in range(10): gpoly(cv, [(bx - 60 + q * 12, by + 236), (bx - 52 + q * 12, by + 236), (bx - 52 + q * 12, by + 258), (bx - 60 + q * 12, by + 258)], (255, 226, 120), (170, 110, 26), (80, 50, 10), 1)
    k_ = clamp01((a - .6) / .4)
    glints(cv, a, [(bx - 50, by - 168), (bx + 60, by - 84), (bx - 40, by + 116), (bx, by + 246)], 13, 16 * k_ + .1)
    # carcasa (se separa hacia la izquierda)
    ox = -ex * 190
    gpoly(cv, [(px - pw / 2 + ox, py - ph / 2), (px + pw / 2 + ox, py - ph / 2), (px + pw / 2 + ox, py + ph / 2), (px - pw / 2 + ox, py + ph / 2)], (40, 44, 52), (10, 10, 14), (120, 130, 150), 3, gloss=.15)
    cv.rr(px - pw / 2 + 14 + ox, py - ph / 2 + 14, px + pw / 2 - 14 + ox, py + ph / 2 - 14, 18, (20, 50, 90), None)
    gpoly(cv, [(px - pw / 2 + 14 + ox, py - ph / 2 + 14), (px + ox, py - ph / 2 + 14), (px - pw / 2 + 14 + ox, py + 40)], (255, 255, 255), (255, 255, 255), None, alpha=30)
    if a > 1.0: pill(cv, 360, 1180, '≈ 0,03 g DE ORO POR MÓVIL', GD, 26)
# --- 7b: el casco del astronauta ---
@elem
def e_astro(cv, x, y, s, a, **k):
    hx, hy, R_ = 360, 740, 200
    # Tierra al fondo
    gdot(cv, 620, 1300, 600, (80, 150, 255), 90); cv.ell(160, 1100, 1100, 2040, (30, 80, 160))
    gdot(cv, 120, 300, 140, (255, 250, 220), 230); cv.ell(100, 280, 140, 320, (255, 255, 250))
    # traje
    gpoly(cv, smooth([(hx - 300, 1300), (hx - 260, 1010), (hx - 110, 930), (hx + 110, 930), (hx + 260, 1010), (hx + 300, 1300)], 4), (236, 236, 236), (150, 150, 156), OUT, 3, horiz=True, gloss=.15)
    gpoly(cv, [(hx - 50, 1020), (hx + 50, 1020), (hx + 50, 1080), (hx - 50, 1080)], (200, 60, 50), (120, 30, 24), OUT, 2)
    # casco
    cv.ell(hx - R_, hy - R_, hx + R_, hy + R_, (230, 230, 234), OUT, 3)
    gpoly(cv, [(hx + math.cos(t) * R_, hy + math.sin(t) * R_) for t in np.linspace(0, TAU, 48)], (250, 250, 252), (160, 160, 168), OUT, 3, horiz=True, gloss=.2)
    # visor dorado con reflejos
    vr = R_ * .78; vp = [(hx + math.cos(t) * vr, hy + 10 + math.sin(t) * vr * .78) for t in np.linspace(0, TAU, 48)]
    if 'visor' not in _BG:
        yy, xx = np.mgrid[:300, :300].astype(np.float32) / 300; v = .35 + .5 * (1 - yy) + .2 * np.exp(-((xx - .3) ** 2 + (yy - .3) ** 2) / .02)
        img = pal(v); img[..., 2] *= .8
        ex_ = np.hypot(xx - .7, yy - .85) < .28; img[ex_] = img[ex_] * .3 + np.array((30, 90, 210)) * .7
        _BG['visor'] = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    m = Image.new('L', cv.im.size); ImageDraw.Draw(m).polygon([cv.P(*p) for p in vp], fill=255)
    big = _BG['visor'].resize((int(vr * 2 * SS), int(vr * 1.6 * SS))); tmp = Image.new('RGB', cv.im.size); tmp.paste(big, (int((hx - vr) * SS), int((hy + 10 - vr * .8) * SS)))
    cv.im.paste(tmp, (0, 0), m); cv.d = ImageDraw.Draw(cv.im, 'RGBA'); cv.ln(vp, (80, 60, 20), 4)
    sx_ = hx - vr * .45 + math.sin(a) * 10; sparkle(cv, sx_, hy - vr * .35, 22)
    # rayos del sol que rebotan
    if a > 2.6:
        k_ = clamp01((a - 2.6) / .5)
        for i in range(4):
            y0 = 330 + i * 30; cv.ln([(140, y0), (hx - 60, hy - 120 + i * 30)], (255, 230, 150, int(200 * k_)), 4)
            cv.ln([(hx - 60, hy - 120 + i * 30), (140 - 60, hy + 200 + i * 40)], (255, 140, 60, int(160 * k_)), 3)
        pill(cv, 360, 1180, 'REFLEJA EL CALOR DEL SOL', GD, 26)
# --- 8a: crisis: la bolsa cae, el oro sube ---
@elem
def e_crash(cv, x, y, s, a, **k):
    x0, x1 = 60, 660; n = 30; r = random.Random(3); v = 820; pts_r = []; pts_g = []
    tt = clamp01(a / 2.6)
    for i in range(n):
        f = i / (n - 1)
        if f > tt: break
        o = v; v = v + r.uniform(-30, 30) + (34 if f > .25 else -4); c_ = v
        xx = x0 + f * (x1 - x0); col = (230, 60, 60) if c_ > o else (60, 200, 120)
        cv.ln([(xx, min(o, c_) - 14), (xx, max(o, c_) + 14)], col, 2); cv.rr(xx - 7, min(o, c_), xx + 7, max(o, c_) + 2, 1, col)
        pts_r.append((xx, c_))
    txf(cv, 64, 680, 'BOLSA ▼', 24, (230, 80, 80), FB, 'lm')
    if a > 1.8:   # el oro sube
        k_ = clamp01((a - 1.8) / 1.4); gp = []
        for i in range(int(k_ * 30) + 2):
            f = i / 30; gp.append((x0 + f * (x1 - x0), 1060 - f * 520 - math.sin(f * 17) * 18))
        cv.ln(gp, (120, 76, 14), 10); cv.ln(gp, (255, 214, 100), 6); hx_, hy_ = gp[-1]; sparkle(cv, hx_, hy_, 14); coin(cv, hx_ + 40, hy_ - 40, 34, 'modern')
        if k_ > .5: pill(cv, 360, 1180, 'EL ORO SE DISPARA', GD, 30)
    for i, (px, ph) in enumerate(((110, 0), (610, 1.3))):   # inversores en pánico
        man(cv, px, 1300, 380, 'trader', 'stand', 1 if i == 0 else -1, a, arms=((165, 40 + math.sin(a * 5 + ph) * 10), (160, 50)), lite=.7)
# --- 8b: raro, bello y eterno ---
@elem
def e_final(cv, x, y, s, a, **k):
    gdot(cv, 360, 860, 420, (255, 200, 100), 110)
    r = random.Random(1)
    for i in range(30):
        t = (a * .25 + r.random()) % 1; px = r.uniform(40, 680); py = 1100 - t * 700; cv.ell(px - 2, py - 2, px + 2, py + 2, (255, 220, 140, int(200 * (1 - t))))
    ingot(cv, 350, 960, 360 + a * 8, -.2 + a * .04, .55, sweep=(a * .45) % 1.6 - .2)
    glints(cv, a, [(260, 860), (450, 880), (360, 820)], 15, 26)


# --- 6b: el billete se cambia por oro ---
@elem
def e_swap(cv, x, y, s, a, **k):
    gdot(cv, 360, 780, 420, (255, 200, 100), 90)
    k_ = seg01(a, 0, .6); sh = math.sin(a * 3) * 6
    # billete (izq)
    ly = Image.new('RGBA', (int(260 * SS), int(130 * SS)), (220, 226, 200, 255)); d = ImageDraw.Draw(ly)
    d.rectangle([6 * SS, 6 * SS, 254 * SS, 124 * SS], outline=(196, 150, 40), width=4 * SS)
    d.text((130 * SS, 40 * SS), 'GOLD', font=fnt(FSERIF, 30 * SS), fill=(150, 100, 20), anchor='mm'); d.text((130 * SS, 84 * SS), 'CERTIFICATE', font=fnt(FSERIF, 24 * SS), fill=(150, 100, 20), anchor='mm')
    ly = ly.rotate(8, expand=True, resample=Image.BICUBIC); cv.layer_paste(ly, 170 - (1 - k_) * 120, 760 + sh)
    # lingote (der)
    ingot(cv, 540 + (1 - k_) * 120, 790 - sh, 250, -.3, .55, sweep=(a * .5) % 1.6 - .2, stamp=None)
    # flechas de intercambio
    for j, (y0, dr) in enumerate(((690, 1), (850, -1))):
        pts = [(300, y0), (420, y0)]; cv.ln(pts, (255, 220, 120), 8)
        hx = 420 if dr > 0 else 300; cv.poly([(hx + dr * 26, y0), (hx, y0 - 18), (hx, y0 + 18)], (255, 220, 120))
        for q in range(4):
            t = (a * .9 + q / 4 + j * .5) % 1; px = 300 + t * 120 if dr > 0 else 420 - t * 120; cv.ell(px - 4, y0 - 4, px + 4, y0 + 4, (255, 246, 200, int(220 * (1 - abs(t - .5) * 1.4))))
    glints(cv, a, [(480, 740), (600, 800), (540, 850)], 21, 16)
    pill(cv, 360, 1150, 'CADA BILLETE = SU VALOR EN ORO', GD, 26)

SEG = [
# 0 gancho
[Sh('velvet', [I('hook', 360, 640, 1.0, pop=0), I('chip', 360, 560, text='Au · NO SE OXIDA', col=GD, t='oxida')], ('bokeh', 'vig'), PUSH, punch=.08),
 Sh('velvet', [I('treasure', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='CODICIADO DURANTE MILES DE AÑOS', col=GD, t=0.1)], ('bokeh', 'vig'), PUSH, tr='flash', at='codiciado'),
 Sh('velvet', [I('stack', 360, 640, 1.0, pop=0), I('big', 360, 520, text='¿POR QUÉ', col=WHT, size=70, t=0.05), I('big', 360, 610, text='VALE TANTO?', col=GD, size=70, t='vale')], ('bokeh', 'vig'), PUSH, tr='whip', at='Pero')],
# 1 origen cósmico
[Sh('cosmos', [I('inspiral', 360, 640, 1.0, pop=0, dur=4.3), I('chip', 360, 470, text='ESTRELLAS DE NEUTRONES', col=CY, t=0.2), I('chip', 360, 1150, text='HACE MILES DE MILLONES DE AÑOS', col=WHT, t='forjó')], ('vig',), PUSH),
 Sh('cosmos', [I('kilonova', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='KILONOVA: UNA FÁBRICA DE ORO', col=GD, t=0.1)], ('vig',), PUSH, tr='flash', kick=8, at='chocaron'),
 Sh('cosmos', [I('meteor', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='LLUEVE ORO SOBRE LA TIERRA', col=GD, t=0.1)], ('vig',), PUSH, tr='whip', shake=.5, at='llegó')],
# 2 rareza
[Sh('cave', [I('ore', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='RARÍSIMO', col=GD, t=0.1)], ('dust', 'vig'), PUSH),
 Sh('cave', [I('ore', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='UNA TONELADA → UNOS POCOS GRAMOS', col=GD, t=0.1)], ('dust', 'vig'), PULL, tr='whip', at='gramos'),
 Sh('city', [I('cube', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='TODO EL ORO DE LA HISTORIA', col=GD, t=0.1), I('counter', 360, 1180, .7, to=216000, dur=1.6, pre='≈ ', sub='TONELADAS', col=GD, t='cabría')], ('vig',), PULL, tr='whip', at='cabría')],
# 3 no se estropea
[Sh('studio', [I('metals', 360, 640, 1.0, pop=0, t_fe=1.36, t_ag=2.57), I('chip', 360, 470, text='NO SE ESTROPEA', col=GD, t=0.1)], ('vig',), FLAT),
 Sh('sand', [I('dig', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='≈ 2.000 AÑOS BAJO TIERRA', col=GD, t=0.2), I('stamp', 360, 1150, text='SIGUE BRILLANDO', size=40, col=GD, t='brillando')], ('vig',), PUSH, tr='whip', at='pero')],
# 4 blando
[Sh('wood', [I('wire', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='1 GRAMO DE ORO', col=GD, t=0.1)], ('vig',), FLAT),
 Sh('dark', [I('leaf', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='MÁS FINA QUE UN CABELLO', col=GD, t='cabello')], ('vig',), PUSH, tr='whip', at='aplastar')],
# 5 historia
[Sh('tomb', [I('tomb', 360, 640, 1.0, pop=0), I('chip', 360, 1150, text='«LA CARNE DE LOS DIOSES»', col=GD, t='carne')], ('dust', 'vig'), PUSH),
 Sh('dark', [I('mint', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='LAS PRIMERAS MONEDAS', col=GD, t=0.1)], ('vig',), PUSH, tr='whip', at='reyes')],
# 6 patrón oro
[Sh('vault', [I('note', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='PATRÓN ORO', col=GD, t=0.1)], ('vig',), PUSH),
 Sh('vault', [I('swap', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='CAMBIABLE POR LINGOTES', col=GD, t=0.1)], ('vig',), PUSH, tr='whip', at='cambiarse')],
# 7 tecnología
[Sh('tech', [I('phone', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='CONTACTOS DE ORO', col=GD, t=0.3)], ('vig',), PUSH),
 Sh('cosmos', [I('astro', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='VISOR CON CAPA DE ORO', col=GD, t=0.1)], ('vig',), PUSH, tr='whip', at='casco')],
# 8 final
[Sh('market', [I('crash', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='CRISIS', col=RD, t=0.05)], ('vig',), PUSH, shake=.3),
 Sh('velvet', [I('final', 360, 640, 1.0, pop=0), I('big', 360, 470, text='RARO', col=WHT, size=64, t='Raro'), I('big', 360, 550, text='BELLO', col=WHT, size=64, t='bello'), I('big', 360, 630, text='ETERNO', col=GD, size=72, t='eterno')], ('bokeh', 'vig'), PUSH, tr='flash', at='Raro')],
]

if __name__ == '__main__': run(SEG, KEYS)
