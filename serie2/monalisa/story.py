import sys; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/titanic', '/home/user/jose/serie2/monalisa']
from kit import *
import kit
_sp = importlib.util.spec_from_file_location('bmstory', '/home/user/jose/serie2/bermudas/story.py'); bm = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(bm)
from ship import gpoly, gdot
import figs as FG
import chars as C
from chars import man, bust, shade, smooth
from paint import mona_img, master_img, fbm
from PIL import ImageFont
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
I = bm.I; Sh = bm.Sh; ease = bm.ease; mixc = bm.mixc; pill = bm.pill; noise2 = bm.noise2
SS = R.S
CY = (90, 220, 255); RD = (236, 60, 60); AM = (255, 184, 48); GR = (110, 230, 150); WHT = (255, 255, 255); GOLDC = (240, 200, 110)
OUT = (14, 10, 8)
KEYS = {'louvre', 'armario', 'mona', 'lisa', 'ropa', 'vincenzo', 'peruggia', 'carpintero', 'italiano', 'pasillo', 'lunes', 'cerrado', 'blanco', 'empleado',
        'descolgó', 'marco', 'escalera', 'puerta', 'llave', 'fontanero', 'abrió', 'nada', 'veintiocho', 'horas', 'cuatro', 'ganchos', 'hierro', 'mundo',
        'miles', 'fila', 'hueco', 'vacío', 'picasso', 'interrogado', 'dos', 'años', 'baúl', 'florencia', 'anticuario', 'auténtica', 'policía', 'meses',
        'prisión', 'famoso', 'cuadro', 'trece', 'once'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.12, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5); DEEP = (1.0, 1.22, .5, .5, .5, .5)
TAU = 2 * math.pi
FSERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
FSERIF_R = '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
FMONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
_FT = {}
def fnt(path, sz):
    k = (path, int(sz))
    if k not in _FT: _FT[k] = ImageFont.truetype(path, max(2, int(sz)))
    return _FT[k]
def txf(cv, x, y, t, sz, col, path=FSERIF, anchor='mm'):
    cv.d.text(cv.P(x, y), t, font=fnt(path, sz * SS), fill=col, anchor=anchor)
def clamp01(v): return max(0.0, min(1.0, v))
def seg01(a, t0, t1): return ease((a - t0) / max(t1 - t0, 1e-3))

# ======================= utilidades de imagen =======================
_RS = {}
def pimg(cv, img, x, y, w, h=None, alpha=255, mask=None):
    if h is None: h = w * img.height / img.width
    W_, H_ = max(1, int(w * SS)), max(1, int(h * SS)); k = (id(img), W_, H_)
    if k not in _RS:
        if len(_RS) > 400: _RS.clear()
        _RS[k] = img.resize((W_, H_), Image.LANCZOS)
    im = _RS[k]; px, py = cv.P(x - w / 2, y - h / 2)
    if alpha < 255 or mask is not None:
        m = Image.new('L', im.size, int(alpha)) if mask is None else mask.resize(im.size)
        cv.im.paste(im.convert('RGB'), (int(px), int(py)), m)
    else: cv.im.paste(im.convert('RGB'), (int(px), int(py)))
    cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def darken(cv, a, col=(0, 0, 0)):
    cv.d.rectangle([0, 0, cv.im.width, cv.im.height], fill=col + (int(a),))
def vignette(cv, a=150):
    if 'vig' not in _BG:
        yy, xx = np.mgrid[:1280, :720].astype(np.float32); d = ((xx - 360) / 520) ** 2 + ((yy - 640) / 860) ** 2
        _BG['vig'] = Image.fromarray(np.clip(d * 255, 0, 255).astype(np.uint8)).resize((720 * SS, 1280 * SS))
    m = _BG['vig'].point(lambda v: int(v * a / 255)); cv.im.paste((0, 0, 0), (0, 0), m); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def beam(cv, pts, col=(255, 236, 190), a=40, blur=14): shade(cv, pts, col, a, blur)
def dust(cv, lt, x0, x1, y0, y1, n=30, seed=1, col=(255, 240, 210), a=150):
    r = random.Random(seed)
    for i in range(n):
        x = x0 + (r.random() * (x1 - x0) + math.sin(lt * .6 + i) * 14) % (x1 - x0); y = y0 + (r.random() * (y1 - y0) - lt * r.uniform(4, 14)) % (y1 - y0); rr = r.uniform(.8, 2.2)
        cv.ell(x - rr, y - rr, x + rr, y + rr, col + (int(a * (.4 + .6 * abs(math.sin(lt * 1.3 + i)))),))

# ======================= marcos y la Gioconda =======================
def gframe(cv, x, y, w, h, t=14, dark=False):
    x0, y0, x1, y1 = x - w / 2 - t, y - h / 2 - t, x + w / 2 + t, y + h / 2 + t
    shade(cv, [(x0 + 4, y0 + 8), (x1 + 8, y0 + 8), (x1 + 8, y1 + 12), (x0 + 4, y1 + 12)], (0, 0, 0), 150, max(3, t * .5))
    g1, g2 = ((250, 214, 120), (120, 80, 24)) if not dark else ((150, 120, 70), (60, 40, 14))
    gpoly(cv, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], g1, g2, OUT, 1.5, gloss=.35, gpos=.2)
    i1 = t * .38; gpoly(cv, [(x0 + i1, y0 + i1), (x1 - i1, y0 + i1), (x1 - i1, y1 - i1), (x0 + i1, y1 - i1)], mixc(g2, (0, 0, 0), .1), mixc(g1, (0, 0, 0), .05), None, gloss=.25)
    i2 = t * .72; gpoly(cv, [(x0 + i2, y0 + i2), (x1 - i2, y0 + i2), (x1 - i2, y1 - i2), (x0 + i2, y1 - i2)], g1, g2, None, gloss=.2)
    if t > 9:
        for i in range(int((x1 - x0) / 18)):
            px = x0 + 9 + i * 18; cv.ell(px - 2, y0 + t * .55 - 2, px + 2, y0 + t * .55 + 2, (255, 240, 170, 160)); cv.ell(px - 2, y1 - t * .55 - 2, px + 2, y1 - t * .55 + 2, (90, 60, 20, 160))
def glass(cv, x0, y0, x1, y1, a=1.0):
    w, h = x1 - x0, y1 - y0
    for k, wd in ((.15, .10), (.42, .05), (.6, .14)):
        cx = x0 + w * k; cv.poly([(cx, y0), (cx + w * wd, y0), (cx + w * wd - h * .35, y1), (cx - h * .35, y1)] if cx - h * .35 > x0 else [(cx, y0), (cx + w * wd, y0), (x0 + 2, y0 + (cx + w * wd - x0) / .35), (x0 + 2, y0 + (cx - x0) / .35)], (255, 255, 255, int(26 * a)))
    cv.rr(x0, y0, x1, y1, 2, None, (220, 236, 255, int(110 * a)), 1.5)
def mona(cv, x, y, w, frame=True, case=True, a=0.0, alpha=255, t=None):
    h = w * 610 / 420
    if frame:
        t = t or max(6, w * .085)
        if case: cv.rr(x - w / 2 - t * 1.9, y - h / 2 - t * 1.9, x + w / 2 + t * 1.9, y + h / 2 + t * 1.9, 3, (70, 50, 30), OUT, 1.5)
        gframe(cv, x, y, w, h, t)
    pimg(cv, mona_img(), x, y, w, h, alpha)
    if case: glass(cv, x - w / 2 - (t or 0) * 1.6, y - h / 2 - (t or 0) * 1.6, x + w / 2 + (t or 0) * 1.6, y + h / 2 + (t or 0) * 1.6)
def panel(cv, x, y, w, ang=0.0, alpha=255, back=False):
    """La tabla de álamo sin marco (opcionalmente vista por detrás)."""
    h = w * 610 / 420
    if back:
        gpoly(cv, [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], (170, 130, 80), (110, 78, 40), OUT, 1.5, gloss=.1)
        for i in range(9): cv.ln([(x - w / 2 + 4, y - h / 2 + 8 + i * h / 9), (x + w / 2 - 4, y - h / 2 + 12 + i * h / 9)], (120, 84, 44, 120), 1)
        return
    pimg(cv, mona_img(), x, y, w, h, alpha); cv.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 1, None, (60, 40, 20, int(alpha * .8)), 1.5)
def hook(cv, x, y, s=1.0, hi=0.0):
    shade(cv, [(x - 3 * s, y + 2 * s), (x + 9 * s, y + 2 * s), (x + 11 * s, y + 14 * s), (x - 1 * s, y + 14 * s)], (0, 0, 0), 120, 3)
    gpoly(cv, [(x - 4 * s, y - 4 * s), (x + 4 * s, y - 4 * s), (x + 4 * s, y + 6 * s), (x - 4 * s, y + 6 * s)], (90, 86, 84), (30, 28, 28), OUT, 1.2, gloss=.3)
    cv.ln([(x, y + 2 * s), (x, y + 10 * s), (x + 6 * s, y + 10 * s), (x + 7 * s, y + 5 * s)], (36, 32, 30), 3.5 * s); cv.ln([(x - 1, y + 2 * s), (x - 1, y + 9 * s)], (130, 126, 120), 1)
    if hi > 0:
        rr = 26 + 6 * math.sin(hi * 6); cv.ell(x + 2 - rr, y + 4 - rr, x + 2 + rr, y + 4 + rr, None, (255, 184, 48, int(230 * min(1, hi * 3))), 4)

# ======================= salas en perspectiva (cacheadas) =======================
_BG = {}
def persp_coeffs(dst, src):
    A = []; B = []
    for (x, y), (X, Y) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -X * x, -X * y]); B.append(X); A.append([0, 0, 0, x, y, 1, -Y * x, -Y * y]); B.append(Y)
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()
def warp(base, tex, quad):
    w, h = tex.size; q = [(px * SS, py * SS) for px, py in quad]; c = persp_coeffs(q, [(0, 0), (w, 0), (w, h), (0, h)])
    out = tex.convert('RGB').transform(base.size, Image.PERSPECTIVE, c, Image.BICUBIC)
    m = Image.new('L', tex.size, 255).transform(base.size, Image.PERSPECTIVE, c, Image.BILINEAR); base.paste(out, (0, 0), m)
def damask(w, h, base, seed=1, motif=True):
    yy, xx = np.mgrid[:h, :w].astype(np.float32); n = fbm(w, h, seed, ((4, 6, 1), (12, 16, .5), (40, 50, .2)))
    pat = np.zeros((h, w), np.float32)
    if motif:
        px, py = 46.0, 64.0; u = (xx % px) / px - .5; v = (yy % py) / py - .5; off = ((yy // py) % 2) * .5
        u = ((xx + off * px) % px) / px - .5
        pat = np.clip(1 - np.hypot(u * 2.2, v * 1.6) * 1.6, 0, 1) * .8 + (np.abs(np.sin(u * 9) * np.cos(v * 7)) > .7) * .25
    c = np.array(base, np.float32) * (.84 + .14 * n[..., None] + .12 * pat[..., None])
    return Image.fromarray(np.clip(c, 0, 255).astype(np.uint8), 'RGB')
def frame_pil(d, x0, y0, x1, y1, t):
    for i, col in enumerate(((90, 60, 20), (236, 196, 110), (170, 124, 50), (250, 222, 140), (110, 74, 26))):
        k = t * i / 5; d.rectangle([x0 + k, y0 + k, x1 - k, y1 - k], fill=col)
def wall_tex(w, h, base, paints=(), seed=1, dado=True, cornice=True, light=1.0):
    im = damask(w, h, base, seed); d = ImageDraw.Draw(im, 'RGBA')
    if cornice:
        ch = int(h * .07); d.rectangle([0, 0, w, ch], fill=(206, 170, 100)); d.rectangle([0, ch - 6, w, ch], fill=(120, 84, 30))
        for i in range(0, w, 22): d.rectangle([i, ch * .35, i + 10, ch * .65], fill=(160, 120, 50))
    if dado:
        dh = int(h * .14); d.rectangle([0, h - dh, w, h], fill=(70, 44, 24)); d.rectangle([0, h - dh, w, h - dh + 8], fill=(210, 170, 96))
        for i in range(0, w, 120): d.rectangle([i + 12, h - dh + 22, i + 108, h - 16], outline=(46, 28, 14), width=3)
    for (img, x, y, pw, ph) in paints:
        t = max(8, int(pw * .08)); d.rectangle([x - pw / 2 - t + 8, y - ph / 2 - t + 14, x + pw / 2 + t + 8, y + ph / 2 + t + 16], fill=(0, 0, 0, 90))
        frame_pil(d, x - pw / 2 - t, y - ph / 2 - t, x + pw / 2 + t, y + ph / 2 + t, t)
        im.paste(img.resize((int(pw), int(ph)), Image.LANCZOS), (int(x - pw / 2), int(y - ph / 2)))
    a = np.asarray(im, np.float32) * light; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def parquet(w, h, seed=3):
    r = np.random.default_rng(seed); pw = 26; cols = w // pw + 1
    tone = r.uniform(.78, 1.12, (60, cols)); im = np.zeros((h, w, 3), np.float32) + np.array((150, 96, 52), np.float32) * .95
    seg = h // 12
    for j in range(cols):
        for k in range(15):
            y0 = k * seg - int(r.uniform(0, seg)); t = tone[k % 60, j]
            im[max(0, y0):max(0, y0 + seg), j * pw:(j + 1) * pw] = np.array((150, 96, 52)) * t
    n = fbm(w, h, seed + 1, ((40, 8, 1), (120, 20, .5)))
    im = im * (.85 + .25 * n[..., None]); im[:, ::pw] *= .55
    return Image.fromarray(np.clip(im, 0, 255).astype(np.uint8))
def ceiling_tex(w, h):
    im = Image.new('RGB', (w, h), (214, 196, 160)); d = ImageDraw.Draw(im)
    m = int(min(w, h) * .14); d.rectangle([m, m, w - m, h - m], fill=(236, 240, 236))
    for i in range(1, 8): x = m + (w - 2 * m) * i / 8; d.line([x, m, x, h - m], fill=(150, 150, 150), width=5)
    for i in range(1, 5): y = m + (h - 2 * m) * i / 5; d.line([m, y, w - m, y], fill=(150, 150, 150), width=5)
    d.rectangle([m - 14, m - 14, w - m + 14, h - m + 14], outline=(190, 150, 80), width=14); return im
def room(key, bw, wall, back=(), left=(), right=(), k=2.7, light=1.0, side_w=1400):
    if key in _BG: return _BG[key]
    bx0, by0, bx1, by1 = bw; vx, vy = (bx0 + bx1) / 2, (by0 + by1) / 2
    N = lambda px, py: (vx + (px - vx) * k, vy + (py - vy) * k)
    base = Image.new('RGB', (720 * SS, 1280 * SS), (20, 16, 12))
    BW_, BH_ = int((bx1 - bx0) * SS), int((by1 - by0) * SS)
    warp(base, ceiling_tex(900, 900), [N(bx0, by0), N(bx1, by0), (bx1, by0), (bx0, by0)])
    warp(base, parquet(900, 1400), [(bx0, by1), (bx1, by1), N(bx1, by1), N(bx0, by1)])
    sw = wall_tex(side_w, BH_, mixc(wall, (0, 0, 0), .18), left, 5, light=light * .9)
    warp(base, sw, [N(bx0, by0), (bx0, by0), (bx0, by1), N(bx0, by1)])
    sw2 = wall_tex(side_w, BH_, mixc(wall, (0, 0, 0), .25), right, 6, light=light * .85).transpose(Image.FLIP_LEFT_RIGHT)
    warp(base, sw2, [(bx1, by0), N(bx1, by0), N(bx1, by1), (bx1, by1)])
    bwi = wall_tex(BW_, BH_, wall, back, 7, light=light)
    base.paste(bwi, (int(bx0 * SS), int(by0 * SS)))
    # luz cenital, viñeta y reflejos del parqué
    a = np.asarray(base, np.float32); yy, xx = np.mgrid[:1280 * SS, :720 * SS].astype(np.float32) / SS
    g = np.exp(-(((xx - vx) / 380) ** 2 + ((yy - by0) / 520) ** 2)) * 46
    refl = np.exp(-(((xx - vx) / 160) ** 2) - (((yy - (by1 + 140)) / 160) ** 2)) * 50 * (yy > by1)
    vg = np.clip(1 - (((xx - 360) / 560) ** 2 + ((yy - 640) / 900) ** 2), .25, 1)
    a = (a + (g + refl)[..., None] * np.array((1, .95, .82))) * vg[..., None]
    _BG[key] = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); return _BG[key]
def depth_h(yf, horizon, ref_y, ref_h): return ref_h * (yf - horizon) / (ref_y - horizon)

# Salón Carré: pared del fondo con la Gioconda (o vacía), vistas laterales con cuadros
CARRE = (150, 330, 570, 860)
def carre_tex(with_mona=True):
    BW_, BH_ = (CARRE[2] - CARRE[0]) * SS, (CARRE[3] - CARRE[1]) * SS
    ps = [(master_img('scene', 11, 240, 300), 150, 470, 190, 250), (master_img('scene', 12, 240, 300), 690, 470, 190, 250),
          (master_img('portrait', 13), 420, 215, 110, 140), (master_img('land', 14), 150, 160, 150, 100), (master_img('land', 15), 690, 160, 150, 100)]
    return ps
def bg_carre(cv, lt, pan=0, mona_on=True, dim=1.0, **k):
    key = ('carre', mona_on, dim)
    side = [(master_img('scene', 20 + i, 220, 260), 160 + i * 320, 470, 200 if i % 2 == 0 else 150, 250 if i % 2 == 0 else 190) for i in range(4)] + \
           [(master_img('portrait', 30 + i), 320 + i * 320, 160, 100, 130) for i in range(3)]
    im = room(key, CARRE, (128, 34, 30), carre_tex(), side, side, 2.7, dim)
    cv.im.paste(im, (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    # la Gioconda (o el hueco) en la pared del fondo
    mx, my, mw = 360, 588, 66
    if mona_on: mona(cv, mx, my, mw, case=True, t=7)
    else: empty_spot(cv, mx, my, mw, s=.28)
GALL = (306, 470, 414, 610)
def bg_gallery(cv, lt, pan=0, **k):
    side = [(master_img(['scene', 'portrait', 'land'][i % 3], 40 + i, 200, 240), 140 + i * 230, 470 if i % 2 else 430, 150 + (i % 3) * 20, 200 - (i % 2) * 40) for i in range(12)]
    im = room('gall', GALL, (120, 36, 32), [(master_img('scene', 60, 240, 300), 216, 140, 120, 150)], side, side, 7.6, 1.0, side_w=2800)
    cv.im.paste(im, (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def empty_spot(cv, x, y, w, s=1.0, hi=0.0):
    h = w * 610 / 420; m = w * .2
    cv.rr(x - w / 2 - m, y - h / 2 - m, x + w / 2 + m, y + h / 2 + m, 3, (255, 210, 190, 34))
    for hx, hy in ((x - w * .34, y - h / 2 - m * .6), (x + w * .34, y - h / 2 - m * .6), (x - w * .34, y + h / 2 + m * .2), (x + w * .34, y + h / 2 + m * .2)): hook(cv, hx, hy, s, hi)
kit.BG.update({'carre': bg_carre, 'gallery': bg_gallery})

# ======================= fondos dedicados =======================
def bg_paris(cv, lt, pan=0, **k):
    """El Louvre de noche (fachada con pabellón central, farolas de gas, adoquines)."""
    if 'paris' not in _BG:
        base = Image.new('RGB', (720 * SS, 1280 * SS)); base.paste(bm.sky_img(0, .1, True, 900, (560, 300), 0), (0, 0))
        cv2 = Cv(); cv2.im = base; cv2.d = ImageDraw.Draw(base, 'RGBA')
        st1, st2 = (96, 104, 124), (40, 44, 58)
        gpoly(cv2, [(-20, 590), (740, 590), (740, 930), (-20, 930)], st1, st2, None, gloss=.08)
        # tejado mansarda con buhardillas
        gpoly(cv2, [(-20, 590), (740, 590), (740, 520), (-20, 520)], (52, 60, 78), (34, 38, 50), None)
        for i in range(11):
            x = 10 + i * 70
            if 230 < x < 490: continue
            gpoly(cv2, [(x - 14, 590), (x + 14, 590), (x + 14, 548), (x, 532), (x - 14, 548)], (90, 96, 112), (50, 54, 66), OUT, 1)
            cv2.rr(x - 7, 552, x + 7, 584, 3, (24, 26, 34))
        # pabellón central
        gpoly(cv2, [(240, 940), (480, 940), (480, 520), (240, 520)], (110, 118, 136), (46, 50, 64), None, gloss=.1)
        gpoly(cv2, smooth([(230, 520), (490, 520), (470, 420), (420, 360), (360, 340), (300, 360), (250, 420)], 4), (64, 72, 90), (30, 34, 46), OUT, 1.5, horiz=True)
        cv2.rr(352, 300, 368, 345, 3, (70, 76, 90)); cv2.poly([(350, 302), (370, 302), (360, 280)], (60, 64, 76))
        cv2.ell(330, 400, 390, 460, (196, 190, 160), OUT, 2); cv2.ell(338, 408, 382, 452, (230, 226, 200))
        cv2.ln([(360, 430), (360, 412)], (30, 30, 30), 2); cv2.ln([(360, 430), (374, 434)], (30, 30, 30), 2)
        gpoly(cv2, [(250, 520), (470, 520), (360, 470)], (130, 136, 150), (70, 74, 88), OUT, 1.2)
        for x in (250, 290, 430, 470): gpoly(cv2, [(x - 6, 940), (x + 6, 940), (x + 6, 540), (x - 6, 540)], (150, 156, 170), (70, 74, 90), None, horiz=True)
        r = random.Random(5)
        for row, y0 in ((0, 610), (1, 760)):
            for i in range(12):
                x = 22 + i * 60
                if 236 < x < 484 and row == 0 and not (300 < x < 420): continue
                lit = r.random() < .22
                c = (255, 200, 120) if lit else (20, 24, 36)
                cv2.rr(x - 13, y0, x + 13, y0 + 100, 12, c, OUT, 1.2); cv2.ln([(x, y0 + 4), (x, y0 + 100)], (60, 50, 40) if lit else (40, 44, 56), 2); cv2.ln([(x - 13, y0 + 46), (x + 13, y0 + 46)], (60, 50, 40) if lit else (40, 44, 56), 2)
                cv2.poly([(x - 18, y0 - 6), (x + 18, y0 - 6), (x, y0 - 20)], (120, 128, 146))
                if lit: gdot(cv2, x, y0 + 50, 46, (255, 190, 110), 70)
        for i in range(3): x = 300 + i * 60; cv2.rr(x - 18, 820, x + 18, 940, 18, (16, 16, 22), OUT, 1.5)
        cv2.ln([(-20, 700), (740, 700)], (130, 138, 156), 4); cv2.ln([(-20, 592), (740, 592)], (140, 146, 162), 5)
        # adoquines
        n = noise2(720, 340, 41, ((30, 12, 1.0), (90, 30, .4)))
        yy = np.linspace(0, 1, 340)[:, None]; cob = np.array((38, 36, 40), np.float32) * (.7 + .5 * n[..., None]) * (.6 + .6 * yy[..., None])
        xs = np.arange(720)[None, :]; ys = np.arange(340)[:, None]
        cob *= (1 - .45 * ((((xs + (ys // 14) * 10) % 22) < 2) | ((ys % 14) < 2)))[..., None]
        base.paste(Image.fromarray(np.clip(cob, 0, 255).astype(np.uint8)).resize((720 * SS, 340 * SS)), (0, 940 * SS))
        cv2.d = ImageDraw.Draw(base, 'RGBA')
        for lx, ly, sc in ((70, 1180, 1.3), (640, 1150, 1.15), (210, 990, .6), (520, 985, .6)):
            gdot(cv2, lx, ly - 220 * sc, 120 * sc, (255, 196, 110), 110); gdot(cv2, lx, ly + 10, 130 * sc, (255, 190, 110), 60)
            cv2.ln([(lx, ly), (lx, ly - 200 * sc)], (20, 20, 22), 6 * sc); cv2.rr(lx - 14 * sc, ly - 236 * sc, lx + 14 * sc, ly - 198 * sc, 3, (255, 226, 160), OUT, 2)
            cv2.poly([(lx - 18 * sc, ly - 236 * sc), (lx + 18 * sc, ly - 236 * sc), (lx, ly - 252 * sc)], (20, 20, 22))
        _BG['paris'] = base
    cv.im.paste(_BG['paris'], (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    for i in range(3):   # niebla
        x = (lt * 18 + i * 300) % 1100 - 200; shade(cv, [(x, 880), (x + 420, 870), (x + 440, 960), (x - 20, 970)], (150, 160, 190), 40, 30)
def bg_quay(cv, lt, pan=0, **k):
    """Lateral del Louvre por la mañana: muro de piedra, puerta de servicio, acera."""
    if 'quay' not in _BG:
        base = Image.new('RGB', (720 * SS, 1280 * SS)); base.paste(bm.sky_img(0, 0, False, 900, (620, 360), 0), (0, 0))
        a = np.asarray(base, np.float32) * np.array((1.08, .98, .86)) + np.array((20, 10, 0)); base = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        cv2 = Cv(); cv2.im = base; cv2.d = ImageDraw.Draw(base, 'RGBA')
        n = noise2(720, 1000, 51, ((10, 14, 1), (40, 60, .5)))
        st = np.array((206, 188, 156), np.float32) * (.8 + .3 * n[..., None]); ys = np.arange(1000)[:, None]; xs = np.arange(720)[None, :]
        st *= (1 - .35 * (((ys % 60) < 3) | (((xs + (ys // 60) % 2 * 70) % 140) < 3)))[..., None]
        st *= np.linspace(1.05, .7, 1000)[:, None, None]
        base.paste(Image.fromarray(np.clip(st, 0, 255).astype(np.uint8)).resize((720 * SS, 1000 * SS)), (0, 0)); cv2.d = ImageDraw.Draw(base, 'RGBA')
        # cornisa y ventanas
        for wx in (60, 600):
            cv2.rr(wx - 50, 120, wx + 50, 420, 4, (40, 44, 50), OUT, 2); cv2.ln([(wx, 120), (wx, 420)], (150, 140, 120), 4); cv2.ln([(wx - 50, 270), (wx + 50, 270)], (150, 140, 120), 4)
            gpoly(cv2, [(wx - 66, 120), (wx + 66, 120), (wx, 80)], (220, 206, 176), (150, 136, 110), OUT, 1.5)
        # puerta de servicio
        gpoly(cv2, [(250, 980), (470, 980), (470, 560), (250, 560)], (80, 56, 34), (40, 26, 16), OUT, 2, horiz=True)
        cv2.ell(250, 470, 470, 650, (80, 56, 34), OUT, 2); cv2.rr(250, 560, 470, 980, 0, (66, 46, 28)); cv2.ln([(360, 500), (360, 980)], (30, 20, 12), 3)
        for i in range(4):
            for j in range(2): cv2.rr(266 + j * 104, 600 + i * 92, 350 + j * 104, 680 + i * 92, 3, None, (40, 26, 14), 3)
        cv2.ell(340, 800, 352, 812, (210, 170, 80)); cv2.ell(368, 800, 380, 812, (210, 170, 80))
        gpoly(cv2, [(230, 1000), (490, 1000), (490, 980), (230, 980)], (190, 176, 150), (120, 110, 90), OUT, 1.5)
        # acera
        gpoly(cv2, [(-10, 1000), (730, 1000), (730, 1290), (-10, 1290)], (150, 140, 124), (90, 84, 74), None)
        for i in range(9): cv2.ln([(i * 90 - 40, 1000), (i * 90 - 120, 1290)], (90, 84, 74), 2)
        cv2.ln([(-10, 1110), (730, 1110)], (100, 94, 84), 2)
        shade(cv2, [(-10, 960), (730, 960), (730, 1010), (-10, 1010)], (0, 0, 0), 60, 10)
        _BG['quay'] = base
    cv.im.paste(_BG['quay'], (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    beam(cv, [(720, 0), (720, 500), (140, 1280), (-200, 1280)], (255, 220, 160), 30, 40)
def bg_closet(cv, lt, pan=0, **k): darken(cv, 255, (6, 5, 4))
def bg_card(cv, lt, pan=0, **k): bm.bg_desk(cv, lt, pan)
def bg_stairs(cv, lt, pan=0, **k):
    if 'stairs' not in _BG:
        base = Image.new('RGB', (720 * SS, 1280 * SS)); n = noise2(720, 1280, 61, ((8, 14, 1), (30, 50, .5), (90, 150, .2)))
        st = np.array((120, 110, 96), np.float32) * (.7 + .4 * n[..., None]); ys = np.arange(1280)[:, None]; xs = np.arange(720)[None, :]
        st *= (1 - .4 * (((ys % 80) < 3) | (((xs + (ys // 80) % 2 * 60) % 120) < 3)))[..., None]
        st *= np.clip(1.1 - np.hypot(xs - 560, ys - 200) / 1100, .25, 1)[..., None]
        base = Image.fromarray(np.clip(st, 0, 255).astype(np.uint8)).resize((720 * SS, 1280 * SS)); cv2 = Cv(); cv2.im = base; cv2.d = ImageDraw.Draw(base, 'RGBA')
        for i in range(12):   # peldaños bajando hacia la izquierda
            x0 = 760 - i * 72; y0 = 760 + i * 48
            gpoly(cv2, [(x0 - 900, y0), (x0, y0), (x0, y0 + 14), (x0 - 900, y0 + 14)], (196, 184, 160), (150, 140, 120), None)
            gpoly(cv2, [(x0 - 900, y0 + 14), (x0, y0 + 14), (x0 - 72, y0 + 48), (x0 - 972, y0 + 48)], (110, 100, 86), (70, 64, 56), None)
            cv2.ln([(x0 - 900, y0), (x0, y0)], (230, 220, 200), 2)
        gpoly(cv2, [(-10, 620), (730, 760), (730, 790), (-10, 650)], (90, 60, 34), (50, 32, 18), OUT, 1.5)
        for i in range(9): x = 30 + i * 85; y = 626 + i * 85 * .19; cv2.ln([(x, y + 4), (x - 40, y + 210)], (60, 40, 22), 7)
        cv2.rr(520, 120, 640, 300, 50, (230, 226, 210), OUT, 3); cv2.ln([(580, 120), (580, 300)], (60, 56, 50), 5); cv2.ln([(520, 210), (640, 210)], (60, 56, 50), 5)
        _BG['stairs'] = base
    cv.im.paste(_BG['stairs'], (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    beam(cv, [(520, 160), (640, 140), (520, 1280), (40, 1280)], (255, 236, 200), 50, 30); dust(cv, lt, 100, 600, 200, 1100, 40, 3)
def bg_door(cv, lt, pan=0, opened=0.0, **k):
    if 'door' not in _BG:
        base = Image.new('RGB', (720 * SS, 1280 * SS)); n = noise2(720, 1280, 71, ((6, 10, 1), (24, 40, .4)))
        st = np.array((150, 140, 120), np.float32) * (.75 + .35 * n[..., None]) * np.linspace(1.05, .6, 1280)[:, None, None]
        base = Image.fromarray(np.clip(st, 0, 255).astype(np.uint8)).resize((720 * SS, 1280 * SS)); cv2 = Cv(); cv2.im = base; cv2.d = ImageDraw.Draw(base, 'RGBA')
        gpoly(cv2, [(-10, 1080), (730, 1080), (730, 1290), (-10, 1290)], (110, 96, 80), (60, 52, 44), None)
        for i in range(8): cv2.ln([(360 + (i - 3.5) * 70, 1080), (360 + (i - 3.5) * 220, 1290)], (70, 60, 50), 2)
        gpoly(cv2, [(120, 1090), (460, 1090), (460, 330), (120, 330)], (120, 110, 96), (70, 62, 52), OUT, 3, horiz=True)
        _BG['door'] = base
    cv.im.paste(_BG['door'], (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    ox0, oy0, ox1, oy1 = 150, 360, 430, 1080
    if opened > 0:
        gpoly(cv, [(ox0, oy0), (ox1, oy0), (ox1, oy1), (ox0, oy1)], (255, 250, 230), (255, 226, 170), None, gloss=.2)
        beam(cv, [(ox0, oy1), (ox1, oy1), (ox1 + 260 * opened, 1290), (ox0 - 160 * opened, 1290)], (255, 240, 200), int(120 * opened), 16)
    w = (ox1 - ox0) * (1 - .82 * opened); sk = 60 * opened
    gpoly(cv, [(ox0, oy0), (ox0 + w, oy0 - sk * .4), (ox0 + w, oy1 + sk * .4), (ox0, oy1)], (110, 74, 44), (60, 38, 20), OUT, 2, horiz=True, gloss=.12)
    if opened < .3:
        for i in range(3):
            for j in range(2): cv.rr(ox0 + 22 + j * (w / 2 - 10), oy0 + 30 + i * 230, ox0 + w / 2 - 10 + j * (w / 2 - 10), oy0 + 230 + i * 230, 4, None, (40, 24, 12), 3)
        cv.ell(ox0 + w - 44, 730, ox0 + w - 20, 790, (60, 40, 20), OUT, 1.5); cv.ell(ox0 + w - 36, 740, ox0 + w - 28, 752, (10, 8, 6))
        cv.rr(ox0 + w - 40, 762, ox0 + w - 24, 780, 2, (20, 14, 10))
def bg_wall(cv, lt, pan=0, **k):
    if 'wall' not in _BG:
        im = wall_tex(720 * SS, 1280 * SS, (128, 34, 30), (), 9, dado=True, cornice=False)
        a = np.asarray(im, np.float32); yy, xx = np.mgrid[:1280 * SS, :720 * SS].astype(np.float32) / SS
        a *= np.clip(1.15 - np.hypot(xx - 360, yy - 480) / 900, .35, 1.1)[..., None]
        _BG['wall'] = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    cv.im.paste(_BG['wall'], (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def bg_attic(cv, lt, pan=0, **k):
    if 'attic' not in _BG:
        im = damask(720 * SS // 2, 1280 * SS // 2, (96, 84, 62), 13).resize((720 * SS, 1280 * SS)); cv2 = Cv(); cv2.im = im; cv2.d = ImageDraw.Draw(im, 'RGBA')
        gpoly(cv2, [(-10, -10), (730, -10), (730, 120), (-10, 520)], (70, 58, 44), (40, 32, 24), OUT, 2)
        for i in range(6): x = i * 150 - 40; cv2.ln([(x, -10), (x + 60, -10 + 0)], (0, 0, 0), 1)
        for i in range(5): y = 60 + i * 110; cv2.ln([(-10, y + 450 - i * 30), (730, y - 10 - i * 10)], (50, 40, 30, 120), 3)
        # ventana con París de noche
        wx0, wy0, wx1, wy1 = 430, 300, 640, 600
        sky = bm.sky_img(0, 0, True, 300, (560, 340), 0).crop((wx0 * SS, 0, wx1 * SS, 300 * SS)); im.paste(sky, (wx0 * SS, wy0 * SS))
        cv2.d = ImageDraw.Draw(im, 'RGBA'); r = random.Random(4)
        for i in range(9):
            bx = wx0 + i * 26 - 10; bh = r.uniform(60, 150); cv2.rr(bx, wy1 - bh, bx + 30, wy1, 0, (20, 22, 34))
            for j in range(3):
                if r.random() < .4: cv2.rr(bx + 8, wy1 - bh + 14 + j * 30, bx + 14, wy1 - bh + 24 + j * 30, 0, (255, 200, 120))
        ex = 590; cv2.poly([(ex - 22, wy1), (ex + 22, wy1), (ex + 3, wy1 - 200), (ex - 3, wy1 - 200)], (30, 32, 46)); cv2.ln([(ex - 12, wy1 - 70), (ex + 12, wy1 - 70)], (30, 32, 46), 4)
        cv2.rr(wx0 - 14, wy0 - 14, wx1 + 14, wy1 + 14, 4, None, (90, 66, 40), 14); cv2.ln([((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, wy1)], (90, 66, 40), 8); cv2.ln([(wx0, 450), (wx1, 450)], (90, 66, 40), 8)
        gpoly(cv2, [(-10, 1000), (730, 1000), (730, 1290), (-10, 1290)], (90, 64, 40), (40, 28, 18), None)
        for i in range(10): cv2.ln([(i * 80 - 40, 1000), (i * 110 - 140, 1290)], (40, 28, 18), 2)
        # cama
        gpoly(cv2, [(-10, 860), (300, 860), (300, 1060), (-10, 1060)], (200, 196, 180), (120, 116, 104), OUT, 2, gloss=.1)
        cv2.ln([(-10, 860), (300, 860)], (60, 50, 50), 6); cv2.ln([(300, 760), (300, 1090)], (40, 40, 44), 8); cv2.ln([(300, 790), (-10, 790)], (40, 40, 44), 6)
        # mesa con lámpara
        gpoly(cv2, [(520, 840), (700, 840), (700, 860), (520, 860)], (110, 76, 44), (60, 40, 20), OUT, 1.5)
        for lx in (530, 690): cv2.ln([(lx, 860), (lx, 1010)], (70, 46, 24), 8)
        cv2.rr(598, 770, 622, 840, 4, (160, 120, 60), OUT, 1.5); cv2.ell(592, 730, 628, 780, (255, 220, 150, 220), OUT, 1.5)
        _BG['attic'] = im
    cv.im.paste(_BG['attic'], (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    fl = .9 + .1 * math.sin(lt * 9) * math.sin(lt * 5.3); gdot(cv, 610, 755, 240 * fl, (255, 180, 90), 70); gdot(cv, 610, 755, 50, (255, 220, 150), 200)
def bg_florence(cv, lt, pan=0, **k):
    if 'flo' not in _BG:
        y_ = np.linspace(0, 1, 1280)[:, None, None]
        sky = np.array((70, 90, 150), np.float32) * (1 - y_) ** 1.3 + np.array((250, 170, 110), np.float32) * (1 - (1 - y_) ** 1.3)
        sky = np.repeat(sky, 720, axis=1); xx = np.arange(720)[None, :]; yy = np.arange(1280)[:, None]
        d = np.hypot(xx - 560, yy - 760); sky += (np.exp(-d / 70) * 200 + np.exp(-d / 300) * 60)[..., None] * np.array((1, .8, .5))
        im = Image.fromarray(np.clip(sky, 0, 255).astype(np.uint8)).resize((720 * SS, 1280 * SS)); cv2 = Cv(); cv2.im = im; cv2.d = ImageDraw.Draw(im, 'RGBA')
        r = random.Random(9)
        # colinas
        gpoly(cv2, smooth([(-20, 760), (120, 700), (260, 730), (420, 690), (600, 720), (740, 700), (740, 900), (-20, 900)], 5), (100, 90, 110), (70, 60, 80), None)
        # tejados
        for row in range(4):
            y0 = 790 + row * 46
            for i in range(14):
                x = i * 56 + r.uniform(-20, 20) + row * 17; h = r.uniform(40, 80); c = mixc((214, 120, 80), (120, 70, 60), row * .15 + r.random() * .2)
                gpoly(cv2, [(x - 34, y0 + 60), (x + 34, y0 + 60), (x + 34, y0 + 60 - h), (x - 34, y0 + 60 - h)], mixc((236, 206, 160), (0, 0, 0), row * .1), mixc((170, 140, 110), (0, 0, 0), row * .1), OUT, 1)
                cv2.poly([(x - 40, y0 + 62 - h), (x + 40, y0 + 62 - h), (x + 24, y0 + 40 - h), (x - 24, y0 + 40 - h)], c)
                for j in range(2): cv2.rr(x - 20 + j * 26, y0 + 70 - h + 10, x - 12 + j * 26, y0 + 70 - h + 26, 0, (60, 40, 30))
        M1, M2 = (240, 232, 214), (176, 160, 140)
        # Campanile de Giotto
        gpoly(cv2, [(236, 820), (278, 820), (278, 500), (236, 500)], M1, M2, OUT, 1.5, horiz=True)
        for y in range(510, 820, 44):
            cv2.ln([(236, y), (278, y)], (80, 120, 90), 3); cv2.rr(248, y + 10, 266, y + 34, 6, (60, 50, 50))
        gpoly(cv2, [(230, 500), (284, 500), (284, 488), (230, 488)], M1, M2, OUT, 1.2)
        # Duomo: nave, tambor octogonal y cúpula de Brunelleschi
        gpoly(cv2, [(300, 820), (640, 820), (640, 720), (300, 720)], M1, M2, OUT, 1.5, horiz=True)
        for x in range(310, 640, 30): cv2.ln([(x, 724), (x, 818)], (90, 130, 100), 2)
        for x in range(320, 640, 60): cv2.rr(x, 740, x + 16, 790, 8, (60, 50, 50))
        cv2.poly([(300, 722), (640, 722), (600, 700), (340, 700)], (200, 100, 70))
        gpoly(cv2, [(376, 700), (530, 700), (530, 630), (376, 630)], M1, M2, OUT, 1.5, horiz=True)
        for x in range(392, 530, 34): cv2.ell(x - 7, 652, x + 7, 666, (60, 50, 50))
        gpoly(cv2, smooth([(370, 632), (536, 632), (530, 590), (512, 540), (482, 500), (453, 486), (424, 500), (394, 540), (376, 590)], 6), (230, 120, 78), (140, 58, 36), OUT, 2, horiz=True, gloss=.18)
        for u in (-70, -36, 0, 36, 70): cv2.ln([(453 + u * 1.12, 630), (453 + u * .55, 560), (453 + u * .12, 492)], (246, 240, 228), 3)
        cv2.rr(442, 456, 464, 490, 3, M1, OUT, 1.2); cv2.poly([(440, 458), (466, 458), (453, 430)], M1); cv2.ell(449, 422, 457, 432, (230, 190, 100))
        # Palazzo Vecchio
        gpoly(cv2, [(80, 850), (200, 850), (200, 690), (80, 690)], (214, 180, 126), (140, 108, 70), OUT, 1.5, horiz=True)
        for i in range(10): cv2.rr(80 + i * 12, 680, 88 + i * 12, 692, 0, (190, 156, 104))
        for i in range(3):
            for j in range(4): cv2.rr(92 + j * 28, 720 + i * 42, 104 + j * 28, 744 + i * 42, 4, (60, 44, 30))
        gpoly(cv2, [(126, 690), (156, 690), (156, 560), (126, 560)], (214, 180, 126), (140, 108, 70), OUT, 1.5, horiz=True)
        gpoly(cv2, [(118, 560), (164, 560), (164, 526), (118, 526)], (200, 166, 112), (130, 98, 64), OUT, 1.2)
        for i in range(5): cv2.rr(118 + i * 10, 518, 124 + i * 10, 528, 0, (190, 156, 104))
        gpoly(cv2, [(130, 518), (152, 518), (152, 494), (130, 494)], (200, 166, 112), (130, 98, 64), OUT, 1)
        cv2.poly([(128, 496), (154, 496), (141, 470)], (150, 110, 70))
        # Arno y Ponte Vecchio
        n = noise2(720, 280, 81, ((40, 6, 1), (120, 14, .4)))
        w_ = np.array((90, 80, 100), np.float32) * (.7 + .4 * n[..., None]) + np.exp(-((np.arange(720)[None, :] - 560) / 90) ** 2)[..., None] * 90 * np.array((1, .7, .4))
        im.paste(Image.fromarray(np.clip(w_, 0, 255).astype(np.uint8)).resize((720 * SS, 280 * SS)), (0, 1000 * SS)); cv2.d = ImageDraw.Draw(im, 'RGBA')
        for i in range(12): x = i * 64; cv2.rr(x, 878, x + 56, 942, 0, mixc((214, 170, 110), (180, 110, 70), (i % 3) * .3), OUT, 1); cv2.rr(x + 10, 892, x + 22, 912, 0, (70, 46, 30)); cv2.rr(x + 32, 892, x + 44, 912, 0, (70, 46, 30))
        gpoly(cv2, [(-10, 940), (730, 940), (730, 1004), (-10, 1004)], (206, 168, 116), (140, 104, 64), OUT, 1.5)
        for i in range(3):
            cx = 120 + i * 240; cv2.poly([(cx - 90, 1004)] + [(cx - 90 * math.cos(t), 1004 - 40 * math.sin(t)) for t in np.linspace(0, math.pi, 16)] + [(cx + 90, 1004)], (50, 44, 60))
        _BG['flo'] = im
    cv.im.paste(_BG['flo'], (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def bg_hotel(cv, lt, pan=0, **k):
    if 'hotel' not in _BG:
        im = damask(720 * SS // 2, 1280 * SS // 2, (84, 104, 80), 17).resize((720 * SS, 1280 * SS)); cv2 = Cv(); cv2.im = im; cv2.d = ImageDraw.Draw(im, 'RGBA')
        gpoly(cv2, [(80, 200), (330, 200), (330, 640), (80, 640)], (255, 244, 220), (230, 210, 170), OUT, 2)
        cv2.ln([(205, 200), (205, 640)], (110, 90, 70), 8); cv2.ln([(80, 420), (330, 420)], (110, 90, 70), 8)
        for sx, c in ((60, (150, 50, 40)), (330, (150, 50, 40))): gpoly(cv2, [(sx, 170), (sx + 50, 170), (sx + 64, 700), (sx - 14, 700)], c, mixc(c, (0, 0, 0), .5), OUT, 1.5, horiz=True)
        gpoly(cv2, [(-10, 980), (730, 980), (730, 1290), (-10, 1290)], (110, 70, 40), (50, 30, 16), None)
        for i in range(12): cv2.ln([(i * 70 - 60, 980), (i * 100 - 200, 1290)], (60, 36, 18), 2)
        cv2.ln([(-10, 900), (730, 900)], (60, 40, 24), 10)
        _BG['hotel'] = im
    cv.im.paste(_BG['hotel'], (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    beam(cv, [(80, 200), (330, 200), (520, 1290), (40, 1290)], (255, 240, 210), 40, 26)
def bg_cell(cv, lt, pan=0, **k):
    if 'cell' not in _BG:
        n = noise2(720, 1280, 91, ((6, 10, 1), (24, 40, .5), (80, 140, .2)))
        st = np.array((96, 96, 100), np.float32) * (.6 + .5 * n[..., None]); ys = np.arange(1280)[:, None]; xs = np.arange(720)[None, :]
        st *= (1 - .4 * (((ys % 90) < 3) | (((xs + (ys // 90) % 2 * 80) % 160) < 3)))[..., None]
        st *= np.clip(1.15 - np.hypot(xs - 470, ys - 300) / 900, .2, 1)[..., None]
        im = Image.fromarray(np.clip(st, 0, 255).astype(np.uint8)).resize((720 * SS, 1280 * SS)); cv2 = Cv(); cv2.im = im; cv2.d = ImageDraw.Draw(im, 'RGBA')
        cv2.rr(400, 200, 540, 340, 4, (170, 190, 220), OUT, 3)
        for i in range(4): cv2.ln([(420 + i * 33, 200), (420 + i * 33, 340)], (30, 30, 34), 7)
        gpoly(cv2, [(-10, 1000), (730, 1000), (730, 1290), (-10, 1290)], (70, 70, 74), (34, 34, 38), None)
        gpoly(cv2, [(60, 880), (460, 880), (460, 910), (60, 910)], (110, 80, 50), (60, 40, 24), OUT, 2)
        for lx in (80, 440): cv2.ln([(lx, 910), (lx, 1010)], (40, 30, 20), 8)
        for g in range(4):
            gx = 120 + g * 60
            for i in range(4): cv2.ln([(gx + i * 9, 560), (gx + i * 9, 610)], (40, 40, 44, 160), 3)
            cv2.ln([(gx - 4, 600), (gx + 32, 568)], (40, 40, 44, 160), 3)
        _BG['cell'] = im
    cv.im.paste(_BG['cell'], (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    beam(cv, [(400, 210), (540, 210), (620, 1290), (180, 1290)], (220, 230, 255), 46, 22); dust(cv, lt, 220, 600, 300, 1100, 30, 5, (220, 230, 255))
def bg_interro(cv, lt, pan=0, **k):
    darken(cv, 255, (12, 12, 14))
    gdot(cv, 360, 600, 520, (255, 210, 140), 90)
    gpoly(cv, [(-10, 1020), (730, 1020), (730, 1290), (-10, 1290)], (90, 64, 40), (30, 20, 12), None, gloss=.12)
kit.BG.update({'paris': bg_paris, 'quay': bg_quay, 'closet': bg_closet, 'card': bg_card, 'stairs': bg_stairs, 'door': bg_door, 'wall': bg_wall,
               'attic': bg_attic, 'florence': bg_florence, 'hotel': bg_hotel, 'cell': bg_cell, 'interro': bg_interro})
def fx_vig(cv, lt, **k): vignette(cv, 160)
def fx_grain(cv, lt, **k):
    r = random.Random(int(lt * 30))
    for i in range(90): x = r.uniform(0, 720); y = r.uniform(0, 1280); cv.ell(x - .8, y - .8, x + .8, y + .8, (255, 255, 255, r.randint(10, 40)))
kit.FX.update(vig=fx_vig, grain=fx_grain)

# ======================= escenas =======================
# --- 0a: el Louvre de noche ---
@elem
def e_louvre(cv, x, y, s, a, **k):
    for i in range(3):
        wx = 82 + i * 180 + (i == 2) * 360
    gdot(cv, 562, 300, 60, (240, 240, 255), 160)
    cv.ell(548, 286, 576, 314, (236, 236, 226))
    if a > .6:   # una ventana se apaga: el guardia termina su ronda
        f = clamp01((a - .6) / .4); gdot(cv, 202, 660, 50, (255, 210, 130), int(120 * (1 - f)))
# --- 0b: el armario ---
@elem
def e_closet(cv, x, y, s, a, **k):
    # interior del armario: escobas y cubos
    for bx in (90, 640):
        cv.ln([(bx, 200), (bx + 20, 1100)], (40, 30, 20), 10); gpoly(cv, [(bx - 10, 1080), (bx + 50, 1080), (bx + 60, 1200), (bx - 20, 1200)], (60, 44, 24), (30, 20, 12), None)
    gpoly(cv, [(520, 1060), (640, 1060), (630, 1200), (530, 1200)], (80, 80, 86), (40, 40, 44), OUT, 1.5, horiz=True)
    bust(cv, 360, 620, 120, 'peru', a=a, lite=.95, look=.6 + .4 * math.sin(a * .8))
    # oscuridad salvo la rendija de luz que cruza los ojos
    m = Image.new('L', (720 // 4, 1280 // 4), 238); d = ImageDraw.Draw(m)
    bx = 300 + math.sin(a * .5) * 8
    d.polygon([(bx / 4, 0), ((bx + 50) / 4, 0), ((bx + 80) / 4, 1280 / 4), ((bx + 10) / 4, 1280 / 4)], fill=40)
    d.rectangle([0, 580 / 4, 720 / 4, 640 / 4], fill=120)
    m = m.filter(ImageFilter.GaussianBlur(6)).resize((720 * SS, 1280 * SS), Image.BILINEAR)
    cv.im.paste((4, 3, 2), (0, 0), m); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    beam(cv, [(bx, 0), (bx + 50, 0), (bx + 80, 1280), (bx + 10, 1280)], (255, 220, 160), 50, 10)
    dust(cv, a, bx, bx + 70, 0, 1280, 26, 2, (255, 230, 180), 200)
    for i in range(7): xx = 30 + i * 100; cv.ln([(xx, 0), (xx, 1280)], (0, 0, 0, 150), 4)
    # reloj de la noche a la mañana
    hh = 22 + min(9, a * 4.6); h_ = int(hh) % 24; mm = int((hh % 1) * 60)
    pill(cv, 360, 1180, f'{"DOMINGO" if hh < 24 else "LUNES"}  {h_:02d}:{mm:02d}', AM, 26)
# --- 0c: sale caminando con el cuadro bajo la ropa (rayos X) ---
@elem
def e_exit(cv, x, y, s, a, xray=1.2, **k):
    px = -60 + a * 110
    def prop(cv_, J):
        if a < xray: return
        f = clamp01((a - xray) / .4); cx, cy = J['sh'][0] + 4 * J['u'], J['sh'][1] + 20 * J['u']
        panel(cv_, cx, cy, 24 * J['u'], alpha=int(200 * f))
        for i in range(0, 40): yy = cy - 18 * J['u'] + i * .9 * J['u']; cv_.ln([(cx - 14 * J['u'], yy), (cx + 14 * J['u'], yy)], (90, 220, 255, int(30 * f)), 1)
        cv_.rr(cx - 15 * J['u'], cy - 19 * J['u'], cx + 15 * J['u'], cy + 19 * J['u'], 4, None, (90, 220, 255, int(220 * f)), 3)
    shade(cv, [(px - 90, 1176), (px + 120, 1176), (px + 140, 1196), (px - 70, 1196)], (0, 0, 0), 110, 10)
    man(cv, px, 1190, 760, 'peru', 'walk', 1, a, walk=.9, bulge=.6, prop=prop)
# --- 1a: ficha policial de Bertillon ---
@elem
def e_card(cv, x, y, s, a, **k):
    cx, cy = 360, 650
    shade(cv, [(70, 330), (670, 330), (680, 1000), (60, 1000)], (0, 0, 0), 160, 16)
    gpoly(cv, [(60, 320), (660, 320), (660, 990), (60, 990)], (236, 222, 186), (206, 188, 146), OUT, 2, gloss=.06)
    for i in range(12): cv.ln([(80, 600 + i * 30), (640, 600 + i * 30)], (160, 140, 110, 120), 1)
    for (fx_, prof) in ((200, False), (520, True)):
        gpoly(cv, [(fx_ - 130, 350), (fx_ + 130, 350), (fx_ + 130, 580), (fx_ - 130, 580)], (196, 178, 140), (120, 100, 76), OUT, 1.5)
        cv.d.rectangle([*cv.P(fx_ - 120, 360), *cv.P(fx_ + 120, 570)], fill=(170, 150, 116))
        bust(cv, fx_ - (14 if prof else 0), 440, 50, 'peru', profile=prof, sepia=True, a=a + 1.5, blink=False)
        cv.d.rectangle([*cv.P(fx_ - 120, 360), *cv.P(fx_ + 120, 570)], outline=(90, 70, 50), width=4)
        shade(cv, [(fx_ - 120, 360), (fx_ + 120, 360), (fx_ + 120, 570), (fx_ - 120, 570)], (120, 90, 50), 40, 2)
    lines = [('Nom:', 'PERUGGIA'), ('Prénom:', 'Vincenzo'), ('Né le:', '8 oct. 1881 — Dumenza (Italie)'), ('Profession:', 'peintre-vitrier'), ('Taille:', '1 m 61')]
    for i, (k1, v1) in enumerate(lines):
        txf(cv, 90, 620 + i * 34, k1, 20, (90, 70, 50), FMONO, 'lm')
        n = int(clamp01((a - .2 - i * .18) / .35) * len(v1)); txf(cv, 260, 620 + i * 34, v1[:n], 22, (30, 26, 60), FMONO, 'lm')
    for i in range(5):   # huellas dactilares
        fx_, fy_ = 130 + i * 110, 930
        for j in range(7): cv.ell(fx_ - 14 + j * 2, fy_ - 20 + j * 2.6, fx_ + 14 - j * 2, fy_ + 20 - j * 2.6, None, (40, 30, 60, 150), 1.5)
    txf(cv, 360, 880, 'PRÉFECTURE DE POLICE — SERVICE D\'IDENTITÉ', 16, (120, 90, 60), FSERIF, 'mm')
# --- 1b: la Gran Galería ---
@elem
def e_gall(cv, x, y, s, a, **k):
    yf = 1180 - a * 70; h = depth_h(yf, 540, 1180, 640); px = 400 - a * 18
    shade(cv, [(px - h * .2, yf - 6), (px + h * .25, yf - 6), (px + h * .3, yf + 8), (px - h * .2, yf + 8)], (0, 0, 0), 120, 8)
    man(cv, px, yf, h, 'peru', 'walk', -1, a, walk=.85)
    # mini plano con la ruta
    mx, my = 40, 1020; cv.rr(mx, my, mx + 220, my + 160, 10, (10, 14, 22, 220), (240, 200, 110), 2)
    plan = [(mx + 20, my + 130), (mx + 20, my + 40), (mx + 120, my + 40), (mx + 120, my + 100), (mx + 200, my + 100), (mx + 200, my + 30)]
    for p, q in zip(plan, plan[1:]): cv.ln([p, q], (120, 120, 140), 6)
    t = clamp01(a / 1.2); P = bm.along(plan, t)
    cv.ln([plan[0]] + [p for p in plan[1:] if bm.along(plan, 1)[0] or True][:1], (240, 200, 110), 1)
    pts = [plan[0]]; L = 0
    for p, q in zip(plan, plan[1:]):
        pts.append(q)
    cv.ln([bm.along(plan, tt) for tt in np.linspace(0, t, 30)], (255, 184, 48), 4); cv.ell(P[0] - 6, P[1] - 6, P[0] + 6, P[1] + 6, (255, 240, 200))
# --- 2a: el lunes sale del armario en el Salón Carré ---
@elem
def e_carre_in(cv, x, y, s, a, **k):
    # puerta del armario en la pared lateral izquierda
    op = seg01(a, .3, 1.0)
    gpoly(cv, [(40, 560), (110, 610), (110, 950), (40, 1000)], (30, 20, 12), (20, 14, 8), OUT, 2)
    gpoly(cv, [(110, 610), (110 - 120 * op, 590), (110 - 120 * op, 970), (110, 950)] if op > .02 else [(40, 560), (110, 610), (110, 950), (40, 1000)], (130, 92, 52), (70, 46, 24), OUT, 2, horiz=True)
    if a > .6:
        t = clamp01((a - .6) / 2.6); yf = 1000 + t * 120; px = 90 + t * 210; h = depth_h(yf, 595, 860, 150)
        shade(cv, [(px - h * .15, yf - 4), (px + h * .3, yf - 4), (px + h * .3, yf + 8), (px - h * .15, yf + 8)], (0, 0, 0), 110, 6)
        man(cv, px, yf, h, 'peru', 'walk', 1, a, walk=.9)
    dust(cv, a, 150, 570, 330, 900, 26, 7, (255, 240, 210), 120)
# --- 2b: descuelga el cuadro ---
@elem
def e_lift(cv, x, y, s, a, **k):
    mx, my, mw = 330, 600, 230; mh = mw * 610 / 420
    empty_spot(cv, mx, my, mw, s=1.6)
    up = seg01(a, .25, .7) * 26; side = seg01(a, .8, 1.6)
    px_, py_ = mx + side * 120, my - up + side * 60
    hold = a > .25
    if not hold: mona(cv, mx, my, mw, case=True, t=18)
    def prop(cv_, J):
        if hold: mona(cv_, px_, py_, mw, case=True, t=18)
    man(cv, 600 + side * 40, 1460, 1060, 'peru', 'carry' if side > 0 else 'reach', -1, a, prop=prop)
# --- 2c: en la escalera le quita el marco ---
@elem
def e_unframe(cv, x, y, s, a, **k):
    # marco vacío apoyado y vitrina
    fx_, fy_ = 170, 840
    gpoly(cv, [(fx_ - 120, fy_ - 170), (fx_ + 90, fy_ - 190), (fx_ + 110, fy_ + 130), (fx_ - 100, fy_ + 150)], (250, 214, 120), (120, 80, 24), OUT, 2, gloss=.3)
    gpoly(cv, [(fx_ - 92, fy_ - 140), (fx_ + 64, fy_ - 156), (fx_ + 80, fy_ + 100), (fx_ - 74, fy_ + 116)], (40, 32, 26), (20, 16, 12), None)
    for i in range(3): cv.ln([(fx_ - 60 + i * 40, fy_ - 130), (fx_ - 40 + i * 40, fy_ + 100)], (255, 255, 255, 30), 6)
    gk = seg01(a, .2, 1.0)
    def prop(cv_, J):
        hx, hy = (J['hf'][0] + J['hb'][0]) / 2, (J['hf'][1] + J['hb'][1]) / 2
        tuck = seg01(a, .7, 1.3)
        cx, cy = hx + (J['sh'][0] - hx) * tuck, hy + (J['sh'][1] + 14 * J['u'] - hy) * tuck
        panel(cv_, cx, cy, 24 * J['u'] * (1 - .25 * tuck), alpha=int(255 * (1 - tuck * .9)))
    man(cv, 470, 1150, 640, 'peru', 'kneel', -1, a, prop=prop)
# --- 3: la puerta cerrada y el fontanero ---
@elem
def e_locked(cv, x, y, s, a, **k):
    man(cv, 640, 1280, 860, 'peru', 'rattle', -1, a, bulge=.6)
    if (a * 3) % 1 < .5: cv.tx(380, 700, '¡CLAC!', 30, (255, 240, 200), sh=(0, 0, 0, 200))
@elem
def e_plumber(cv, x, y, s, a, **k):
    op = seg01(a, 1.1, 1.8)
    kit.BG['door'](cv, a, 0, opened=op)
    t = clamp01(a / .9); px = -160 + t * 280
    pose = 'walk' if a < .9 else ('reach' if a < 1.5 else 'stand')
    man(cv, px, 1270, 820, 'plumber', pose, 1, a, walk=.9 if a < .9 else 0)
    if a > 1.4:   # Peruggia cruza la puerta
        t2 = clamp01((a - 1.4) / 1.4); yf = 1250 - t2 * 170; h = 820 * (1 - t2 * .45); px2 = 640 - t2 * 340
        man(cv, px2, yf, h, 'peru', 'walk', -1, a, walk=.9, bulge=.6, lite=1 - t2 * .3)
    else: man(cv, 640, 1280, 860, 'peru', 'stand', -1, a, bulge=.6)
    if .9 < a < 1.6:
        kx, ky = 400, 760; cv.ln([(kx - 30, ky), (kx, ky)], (200, 200, 210), 4); gdot(cv, kx, ky, 20, (255, 255, 220), 120)
# --- 4: la pared vacía, cuatro ganchos ---
@elem
def e_hooks(cv, x, y, s, a, hi_t=3.0, **k):
    hi = max(0, a - hi_t)
    empty_spot(cv, 360, 520, 230, s=1.7, hi=hi)
    # el pintor Louis Béroud con su caballete
    ex, ey = -40, 1140
    for p, q in (((ex - 60, ey), (ex, ey - 420)), ((ex + 60, ey), (ex, ey - 420)), ((ex, ey + 10), (ex + 10, ey - 380))): cv.ln([p, q], (110, 76, 40), 8)
    gpoly(cv, [(ex - 80, ey - 380), (ex + 80, ey - 380), (ex + 80, ey - 170), (ex - 80, ey - 170)], (236, 226, 200), (196, 180, 150), OUT, 2)
    cv.rr(ex - 64, ey - 360, ex + 64, ey - 190, 2, None, (120, 80, 50), 3); cv.ln([(ex - 30, ey - 300), (ex + 30, ey - 300)], (140, 100, 60), 2)
    man(cv, 130, 1420, 860, 'painter', 'pointup' if a > 1.2 else 'stand', 1, a)
    man(cv, 610, 1440, 880, 'guard', 'hips' if a > 1.8 else 'stand', -1, a)
# --- 5a: periódicos de todo el mundo ---
PAPERS = [('LE PETIT PARISIEN', 'LA JOCONDE A DISPARU', 'Paris — 23 août 1911', (236, 228, 206), -8, (200, 780)),
          ('The New York Times', '"MONA LISA" STOLEN', 'New York — Aug. 23, 1911', (230, 226, 214), 7, (520, 840)),
          ('CORRIERE DELLA SERA', 'RUBATA LA GIOCONDA', 'Milano — 23 agosto 1911', (238, 232, 214), -3, (360, 960))]
@elem
def e_papers(cv, x, y, s, a, **k):
    for i, (mast, head, dl, col, ang, (px, py)) in enumerate(PAPERS):
        t = a - i * .42
        if t <= 0: continue
        k_ = clamp01(t / .45); sc = .25 + .75 * ease(k_); rot = ang + (1 - ease(k_)) * 300
        w, h = 400 * sc, 520 * sc
        ly = Image.new('RGBA', (int(400 * SS), int(520 * SS)), col + (255,)); d = ImageDraw.Draw(ly)
        d.text((200 * SS, 50 * SS), mast, font=fnt(FSERIF, 34 * SS), fill=(20, 20, 20), anchor='mm'); d.line([20 * SS, 80 * SS, 380 * SS, 80 * SS], fill=(20, 20, 20), width=3 * SS)
        d.text((200 * SS, 96 * SS), dl, font=fnt(FSERIF_R, 14 * SS), fill=(40, 40, 40), anchor='mm')
        d.text((200 * SS, 140 * SS), head, font=fnt(FSERIF, 32 * SS), fill=(10, 10, 10), anchor='mm')
        g = mona_img().convert('L').resize((150 * SS, 218 * SS)); ly.paste(Image.merge('RGBA', (g, g, g, Image.new('L', g.size, 255))), (30 * SS, 180 * SS))
        for j in range(20): d.line([200 * SS, (186 + j * 10) * SS, 380 * SS, (186 + j * 10) * SS], fill=(120, 120, 120), width=3 * SS)
        for j in range(8): d.line([30 * SS, (410 + j * 12) * SS, 380 * SS, (410 + j * 12) * SS], fill=(120, 120, 120), width=3 * SS)
        ly = ly.rotate(rot, expand=True, resample=Image.BICUBIC); ly = ly.resize((max(1, int(ly.width * sc)), max(1, int(ly.height * sc))), Image.BICUBIC)
        shade(cv, [(px - w / 2 + 12, py - h / 2 + 16), (px + w / 2 + 12, py - h / 2 + 16), (px + w / 2 + 12, py + h / 2 + 16), (px - w / 2 + 12, py + h / 2 + 16)], (0, 0, 0), int(120 * k_), 10)
        cv.layer_paste(ly, px, py)
# --- 5b: miles de personas haciendo fila para ver el hueco ---
@elem
def e_queue(cv, x, y, s, a, **k):
    kinds = ['gent', 'lady', 'lady2', 'poor', 'poorw', 'gent', 'lady', 'child', 'gent', 'girl']
    r = random.Random(3); ppl = []; i = 0
    for row in range(6):
        yf = 900 + row * 74; xl, xr = 210 - row * 30, 510 + row * 30; n = 4 + row // 2
        for j in range(n):
            t = (j + .5) / n if row % 2 == 0 else 1 - (j + .5) / n
            ppl.append((yf + r.uniform(-6, 6), xl + (xr - xl) * t + r.uniform(-10, 10), kinds[i % len(kinds)], r.random(), row)); i += 1
    FG.figure(cv, 470, 868, depth_h(868, 595, 860, 150), 'officer', a, 'stand', -1, 2)
    for row in range(6):
        yf = 900 + row * 74; xl, xr = 210 - row * 30, 510 + row * 30
        for yy, xx, kd, ph, rw in ppl:
            if rw != row: continue
            h = depth_h(yy, 595, 860, 150); sh_ = math.sin(a * 2 + ph * 6) * 2
            FG.figure(cv, xx + sh_, yy, h, kd, a, 'point' if ph > .86 else 'stand', 1 if row % 2 == 0 else -1, ph * 9)
        yr = yf + 34; hh = depth_h(yr, 595, 860, 150) * .42   # cordón de terciopelo
        for x0 in np.linspace(xl - 20, xr + 20, 5): cv.ln([(x0, yr), (x0, yr - hh)], (210, 170, 80), 3)
        cv.ln([(xl - 20, yr - hh * .85), (xr + 20, yr - hh * .85)], (160, 30, 30, 220), 3)
# --- 5c: interrogan a Picasso ---
@elem
def e_picasso(cv, x, y, s, a, **k):
    sw = math.sin(a * 1.6) * 10
    beam(cv, [(340 + sw, 120), (380 + sw, 120), (600, 1100), (120, 1100)], (255, 220, 150), 50, 20)
    cv.ln([(360, -10), (360 + sw, 120)], (20, 20, 20), 3); gpoly(cv, [(310 + sw, 160), (410 + sw, 160), (380 + sw, 120), (340 + sw, 120)], (60, 60, 60), (20, 20, 20), OUT, 1.5); gdot(cv, 360 + sw, 168, 40, (255, 240, 200), 230)
    bust(cv, 360, 560, 96, 'picasso', a=a, look=-.3 + .3 * math.sin(a * 1.2))
    gpoly(cv, [(-10, 940), (730, 940), (730, 1020), (-10, 1020)], (110, 76, 44), (60, 40, 20), OUT, 2, gloss=.2)
    # inspector de espaldas en primer plano
    gpoly(cv, smooth([(-60, 1290), (-40, 1000), (60, 940), (200, 930), (260, 1000), (280, 1290)], 4), (40, 40, 48), (10, 10, 12), OUT, 2, horiz=True)
    gpoly(cv, smooth([(60, 940), (80, 820), (140, 790), (200, 820), (210, 930)], 4), (30, 24, 20), (10, 8, 6), OUT, 2)
    cv.ell(40, 790, 240, 840, (20, 20, 22), OUT, 2); gpoly(cv, smooth([(80, 810), (90, 730), (140, 715), (190, 730), (200, 810)], 4), (40, 40, 44), (14, 14, 16), OUT, 2)
    txf(cv, 360, 860, 'PABLO PICASSO · 29 AÑOS', 26, (240, 220, 190), FSERIF, 'mm')
# --- 6: dos años escondida en un baúl ---
@elem
def e_trunk(cv, x, y, s, a, **k):
    man(cv, 200, 1160, 520, 'peru_s', 'sit', 1, a, hipdrop=34)
    tx, ty = 470, 1080
    op = seg01(a, .2, .9)
    gpoly(cv, [(tx - 130, ty - 110), (tx + 130, ty - 110), (tx + 130, ty + 60), (tx - 130, ty + 60)], (120, 76, 40), (60, 36, 18), OUT, 2, horiz=True, gloss=.15)
    for yy in (ty - 70, ty + 20): cv.ln([(tx - 130, yy), (tx + 130, yy)], (180, 140, 70), 6)
    gpoly(cv, [(tx - 118, ty - 104), (tx + 118, ty - 104), (tx + 118, ty - 70), (tx - 118, ty - 70)], (30, 20, 12), (20, 14, 8), None)
    pw = 150; panel(cv, tx, ty - 110 - 60 * op, pw * (.6 + .4 * op), alpha=int(255 * op)) if op > .05 else None
    if op > .05: gdot(cv, tx, ty - 150, 200 * op, (255, 220, 150), int(80 * op))
    lid_h = 180; ang = op * 1.9
    gpoly(cv, [(tx - 130, ty - 110), (tx + 130, ty - 110), (tx + 130 + math.sin(ang) * 30, ty - 110 - math.sin(ang) * lid_h), (tx - 130 + math.sin(ang) * 30, ty - 110 - math.sin(ang) * lid_h)], (140, 90, 50), (80, 50, 26), OUT, 2) if ang < 1.6 else None
    # calendario que pasa de 1911 a 1913
    yr = 1911 + min(2, int(a * 1.0)); mo = ['AGO', 'DIC', 'ABR', 'AGO', 'DIC', 'ABR', 'AGO', 'NOV', 'DIC'][min(8, int(a * 2.4))]
    cx_, cy_ = 230, 560; cv.rr(cx_ - 70, cy_ - 90, cx_ + 70, cy_ + 90, 6, (240, 236, 226), OUT, 2); cv.rr(cx_ - 70, cy_ - 90, cx_ + 70, cy_ - 40, 6, (180, 40, 40))
    txf(cv, cx_, cy_ - 65, mo, 26, WHT, FSERIF); txf(cv, cx_, cy_ + 20, str(yr), 46, (30, 30, 30), FSERIF)
    if (a * 2.4) % 1 < .25 and a < 3.4: cv.poly([(cx_ - 70, cy_ - 40), (cx_ + 70, cy_ - 40), (cx_ + 60, cy_ + 40 - ((a * 2.4) % 1) * 300), (cx_ - 60, cy_ + 50 - ((a * 2.4) % 1) * 320)], (250, 248, 240))
# --- 7a: Florencia ---
@elem
def e_flo(cv, x, y, s, a, **k):
    px = 80 + a * 50
    man(cv, px, 942, 66, 'peru_s', 'walk', 1, a, walk=.9, lite=.5)
    cv.rr(px + 4, 920, px + 22, 934, 2, (60, 40, 24))
    for i in range(8): x_ = (a * 30 + i * 110) % 800 - 40; cv.ell(x_ - 30, 300 + i * 30, x_ + 30, 312 + i * 30, (255, 220, 200, 40))
# --- 7b: el anticuario comprueba que es auténtica ---
@elem
def e_dealer(cv, x, y, s, a, **k):
    gpoly(cv, [(60, 930), (600, 930), (640, 1010), (20, 1010)], (236, 230, 216), (190, 180, 160), OUT, 2)
    gpoly(cv, [(20, 1010), (640, 1010), (640, 1040), (20, 1040)], (150, 110, 70), (90, 60, 30), OUT, 1.5)
    for lx in (50, 610): cv.ln([(lx, 1040), (lx, 1290)], (80, 50, 30), 12)
    shade(cv, [(250, 640), (420, 640), (450, 940), (260, 940)], (0, 0, 0), 120, 12)
    panel(cv, 350, 800, 190)
    man(cv, 640, 1300, 820, 'peru_s', 'hips', -1, a)
    lx, ly = 340 + math.sin(a * 1.3) * 16, 742 + math.cos(a * 1.1) * 10
    def prop(cv_, J):
        hx, hy = J['hf']; cv_.ln([(hx, hy), (lx - 40, ly + 40)], (60, 40, 20), 8)
    man(cv, 120, 1300, 800, 'dealer', 'magnify', 1, a, prop=prop)
    # lupa con el rostro aumentado
    r_ = 62; src = mona_img(); cx_, cy_ = (lx - 350 + 95) / 190 * 420, (ly - 800 + 138) / 276 * 610
    crop = src.crop((int(cx_ - 75), int(cy_ - 75), int(cx_ + 75), int(cy_ + 75))).resize((int(2 * r_ * SS), int(2 * r_ * SS)), Image.LANCZOS)
    m = Image.new('L', crop.size, 0); ImageDraw.Draw(m).ellipse([0, 0, crop.width - 1, crop.height - 1], fill=255)
    px, py = cv.P(lx - r_, ly - r_); cv.im.paste(crop, (int(px), int(py)), m); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    cv.ell(lx - r_, ly - r_, lx + r_, ly + r_, None, (200, 170, 90), 8); cv.ell(lx - r_ * .6, ly - r_ * .7, lx - r_ * .1, ly - r_ * .35, (255, 255, 255, 90))
# --- 7c: llega la policía ---
@elem
def e_arrest(cv, x, y, s, a, **k):
    t = clamp01(a / .7)
    man(cv, 760 - t * 220, 1300, 840, 'carab', 'grab' if a > .6 else 'walk', -1, a, walk=.9 if a < .6 else 0)
    man(cv, 360, 1290, 800, 'peru_s', 'cuffed' if a > .7 else 'shrug', 1, a, cuff=a > .7)
    man(cv, -60 + t * 170, 1300, 860, 'carab', 'grab' if a > .6 else 'walk', 1, a, walk=.9 if a < .6 else 0)
# --- 8a: unos meses en prisión ---
@elem
def e_prison(cv, x, y, s, a, **k):
    man(cv, 260, 1000, 560, 'peru_p', 'sit', 1, a, hipdrop=21)
    for i in range(9):   # barrotes en primer plano
        bx = 20 + i * 86; gpoly(cv, [(bx - 9, -10), (bx + 9, -10), (bx + 9, 1290), (bx - 9, 1290)], (90, 90, 96), (20, 20, 24), OUT, 1.5, horiz=True, gloss=.35)
    for yy in (180, 1120): gpoly(cv, [(-10, yy - 12), (730, yy - 12), (730, yy + 12), (-10, yy + 12)], (90, 90, 96), (20, 20, 24), OUT, 1.5, gloss=.3)
# --- 8b: vuelve al Louvre — el cuadro más famoso del mundo ---
@elem
def e_return(cv, x, y, s, a, **k):
    for i in range(10): t = (a * .4 + i / 10) % 1; gdot(cv, 360 + math.sin(i * 2.3) * 80, 588 - t * 200, 6, (255, 230, 160), int(200 * (1 - t)))
    gdot(cv, 360, 588, 130, (255, 220, 150), 60)
    r = random.Random(11); kinds = ['gent', 'lady', 'lady2', 'gent', 'poor', 'lady', 'gent', 'girl', 'poorw', 'gent']
    ppl = sorted([(880 + r.uniform(0, 400), r.uniform(60, 660), kinds[i % 10], r.random()) for i in range(22)])
    for yf, xx, kd, ph in ppl:
        h = depth_h(yf, 595, 860, 150); FG.figure(cv, xx, yf, h, kd, a, 'wave' if ph > .8 else 'stand', 1 if xx < 360 else -1, ph * 9)

SEG = [
# 0 gancho
[Sh('paris', [I('louvre', 360, 640, 1.0, pop=0), I('label', 360, 330, text='PARÍS · AGOSTO DE 1911', col=AM, t=0.1)], ('vig',), PUSH),
 Sh('closet', [I('closet', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='ESCONDIDO EN UN ARMARIO', col=AM, t=0.1)], ('grain',), (1.0, 1.1, .5, .5, .45, .45), tr='slam', at='armario'),
 Sh('quay', [I('exit', 360, 640, 1.0, pop=0, xray=1.15), I('label', 360, 330, text='LA MONA LISA BAJO LA ROPA', col=CY, t='Mona')], ('vig',), FLAT, tr='flash', at='salió')],
# 1 quién era
[Sh('card', [I('card', 360, 640, 1.0, pop=0), I('chip', 360, 1180, text='VINCENZO PERUGGIA · 30 AÑOS', col=AM, t=0.4)], ('vig',), PUSH),
 Sh('gallery', [I('gall', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='CONOCÍA CADA PASILLO', col=AM, t=0.05)], ('vig',), DEEP, tr='whip', at='Conocía')],
# 2 el robo
[Sh(('carre', {'mona_on': True}), [I('carre_in', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='LUNES · MUSEO CERRADO', col=AM, t=0.05), I('chip', 360, 1180, text='VESTIDO DE EMPLEADO', col=WHT, t='blanco')], ('vig',), PUSH),
 Sh('wall', [I('lift', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='DESCOLGÓ EL CUADRO', col=AM, t=0.1)], ('vig',), PUSH, tr='whip', at='Descolgó'),
 Sh('stairs', [I('unframe', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='SIN MARCO NI VITRINA', col=AM, t=0.05)], ('vig',), PUSH, tr='push', at='marco')],
# 3 la puerta
[Sh('door', [I('locked', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='PUERTA CERRADA CON LLAVE', col=RD, t=0.1)], ('vig',), PUSH, shake=.4),
 Sh(('door', {}), [I('plumber', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='UN FONTANERO LE ABRIÓ', col=AM, t=0.1), I('stamp', 360, 1180, text='SIN SOSPECHAR NADA', size=40, col=RD, t='sospechar')], ('vig',), FLAT, tr='whip', at='fontanero')],
# 4 la pared vacía
[Sh('wall', [I('hooks', 360, 640, 1.0, pop=0, hi_t=3.35), I('counter', 360, 1150, .8, to=28, dur=1.0, sub='HORAS SIN QUE NADIE LO NOTARA', col=AM, t=0.1)], ('vig',), PUSH)],
# 5 el mundo
[Sh('card', [I('papers', 360, 640, 1.0, pop=0), I('label', 360, 330, text='EL ROBO DA LA VUELTA AL MUNDO', col=AM, t=0.1)], ('vig',), PUSH),
 Sh(('carre', {'mona_on': False}), [I('queue', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='FILAS PARA VER EL HUECO VACÍO', col=AM, t=0.1)], ('vig',), PUSH, tr='whip', at='Miles'),
 Sh('interro', [I('picasso', 360, 640, 1.0, pop=0), I('stamp', 360, 1180, text='INTERROGADO', size=48, col=RD, t='interrogado')], ('grain', 'vig'), PUSH, tr='slam', kick=5, at='Picasso')],
# 6 escondida
[Sh('attic', [I('trunk', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='2 AÑOS EN UN BAÚL', col=AM, t='baúl')], ('vig',), PUSH)],
# 7 Florencia
[Sh('florence', [I('flo', 360, 640, 1.0, pop=0), I('label', 360, 330, text='FLORENCIA · DICIEMBRE 1913', col=AM, t=0.1)], ('vig',), PUSH),
 Sh('hotel', [I('dealer', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='¿ES AUTÉNTICA?', col=AM, t=0.1)], ('vig',), PUSH, tr='whip', at='anticuario'),
 Sh('hotel', [I('arrest', 360, 640, 1.0, pop=0), I('stamp', 360, 1180, text='¡ARRESTADO!', size=50, col=RD, t='policía')], ('vig',), PUSH, tr='slam', kick=6, at='auténtica')],
# 8 final
[Sh('cell', [I('prison', 360, 640, 1.0, pop=0), I('chip', 360, 470, text='SOLO UNOS MESES DE PRISIÓN', col=AM, t=0.1)], ('vig',), PUSH),
 Sh(('carre', {'mona_on': True}), [I('return', 360, 640, 1.0, pop=0), I('big', 360, 440, text='EL CUADRO MÁS', col=WHT, size=40, t='cuadro'), I('big', 360, 496, text='FAMOSO DEL MUNDO', col=AM, size=40, t='famoso')], ('vig',), (1.0, 1.3, .5, .5, .5, .46), tr='flash', at='Louvre')],
]

if __name__ == '__main__': run(SEG, KEYS)
