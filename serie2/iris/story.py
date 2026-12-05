import sys; sys.path.insert(0, '/home/user/jose/serie2')
from kit import *
import kit
from collections import OrderedDict
_sp = importlib.util.spec_from_file_location('chapostory', '/home/user/jose/serie2/chapo/story.py'); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
I = _m.I
def Sh(bg, items, fx=(), cam=None, at=None, tr=None, shake=0.0, kick=0.0, punch=0.0):
    d = {'bg': bg, 'items': items, 'fx': fx}
    for k, v in (('cam', cam), ('at', at), ('tr', tr)):
        if v is not None: d[k] = v
    d.update(shake=shake, kick=kick, punch=punch); return d
CY = (90, 220, 255); RD = (236, 60, 60); AM = (255, 184, 48); GR = (110, 230, 150); WHT = (255, 255, 255); BL = (90, 150, 255)
KEYS = {'único', 'ocho', 'millones', 'iris', 'músculo', 'pupila', 'luz', 'cámara', 'cristalino', 'retina', 'cerebro', 'zoom', 'criptas', 'surcos', 'anillos',
        'relieve', 'nacer', 'azar', 'genes', 'color', 'dibujo', 'gemelos', 'izquierdo', 'derecho', 'azules', 'azul', 'pigmento', 'cielo', 'doscientos', 'huella',
        'aeropuertos', 'identificarte', 'firma', 'nadie', 'espejo'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.12, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5); DEEP = (1.0, 1.22, .5, .5, .5, .5)
TAU = 2 * math.pi

def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def mixc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def pill(cv, x, y, text, col=WHT, size=22):
    wd = len(text) * size * .62 + 30; cv.rr(x - wd / 2, y - size * .85, x + wd / 2, y + size * .85, size * .85, (0, 8, 20, 200), col, 2); cv.tx(x, y, text, size, col)
def lead(cv, p0, p1, col=CY):
    cv.ln([p0, p1], col + (210,), 2); cv.ell(p0[0] - 6, p0[1] - 6, p0[0] + 6, p0[1] + 6, None, col, 2); cv.ell(p0[0] - 2.5, p0[1] - 2.5, p0[0] + 2.5, p0[1] + 2.5, col)
def along(pts, t):
    L = [0.0]
    for i in range(1, len(pts)): L.append(L[-1] + math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))
    d = t * L[-1]
    for i in range(1, len(pts)):
        if d <= L[i] or i == len(pts) - 1:
            k = (d - L[i - 1]) / max(L[i] - L[i - 1], 1e-6); return (pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k)

# ======================= fondos =======================
def bg_optic(cv, lt, pan=0, **k):
    kit._grad(cv, (3, 6, 14), (8, 16, 32)); r = random.Random(5)
    for i in range(14):
        x = (r.uniform(-100, 820) + lt * r.uniform(-6, 6)) % 900 - 90; y = r.uniform(0, 1280) + math.sin(lt * .4 + i) * 12
        spr(cv, glow(r.uniform(40, 120), r.choice([(60, 140, 255), (120, 90, 255), (40, 200, 220)]), int(r.uniform(18, 44)), 1.4), x - 120, y - 120)
def bg_face(cv, lt, pan=0, **k):
    kit._grad(cv, (6, 4, 4), (22, 12, 10))
def bg_sky(cv, lt, pan=0, **k):
    kit._grad(cv, (30, 90, 200), (150, 200, 245)); spr(cv, glow(260, (255, 250, 220), 160, 1.6), 560 - 260, 160 - 260)
    r = random.Random(2)
    for i in range(5):
        x = (r.uniform(0, 720) + lt * 10) % 900 - 90; y = r.uniform(600, 1250)
        for j in range(5): cv.ell(x + j * 40 - 60, y - 30 - (j % 2) * 20, x + j * 40 + 30, y + 30, (255, 255, 255, 90))
kit.BG['optic'] = bg_optic; kit.BG['face'] = bg_face; kit.BG['skyb'] = bg_sky

# ======================= generador de iris (numpy, coordenadas polares) =======================
PAL = {'hazel': ((176, 118, 46), (104, 112, 62), (66, 82, 58)), 'brown': ((120, 66, 28), (96, 54, 24), (58, 34, 18)),
       'blue': ((132, 144, 140), (92, 146, 200), (44, 78, 132)), 'green': ((176, 136, 58), (82, 136, 92), (46, 92, 74)),
       'gray': ((160, 158, 146), (124, 142, 152), (72, 86, 100)), 'amber': ((214, 146, 50), (182, 112, 38), (112, 66, 26)),
       'dark': ((70, 40, 22), (54, 32, 18), (30, 20, 14)), 'violet': ((170, 150, 160), (110, 110, 170), (60, 60, 110))}
NU, NT = 200, 2048
_PC = {}; _CC = {}; _IC = OrderedDict()
def _pn(rng, n, th):
    v = rng.random(n); v = np.concatenate([v, v[:1]]); x = th * n; i = np.floor(x).astype(int) % n; f = x - np.floor(x); f = f * f * (3 - 2 * f)
    return v[i] * (1 - f) + v[i + 1] * f

def iris_polar(seed, pal, form=1.0):
    form = round(form, 2); key = (seed, pal, form)
    if key in _PC: return _PC[key]
    rng = np.random.default_rng(seed); ci, cm, co = [np.array(c, float) for c in PAL[pal]]
    u = np.linspace(0, 1, NU)[:, None]; t = np.linspace(0, 1, NT, endpoint=False)[None, :]
    warp = 0.0035 * np.sin(u * 7 + _pn(rng, 9, t) * 6) + 0.0012 * np.sin(u * 19 + _pn(rng, 17, t) * 9)
    tt = (t + warp) % 1.0
    fib = 0.42 * _pn(rng, 150, tt) + 0.33 * _pn(rng, 420, tt) + 0.25 * _pn(rng, 1000, tt) - 0.5
    fk = 0.12 + 0.88 * form
    uc = 0.30 + 0.07 * (_pn(rng, 14, t) - .5) + 0.03 * (_pn(rng, 70, t) - .5)
    col = np.exp(-((u - uc) / 0.026) ** 2); inner = 1 / (1 + np.exp((u - uc) / 0.02))
    h = 0.6 * fib * fk + 0.9 * col * form; dark = np.zeros((NU, NT)); crypts = []
    for i in range(int(rng.integers(26, 42))):
        t0 = rng.random(); near = rng.random() < .75
        u0 = (float(np.interp(t0, t[0], uc[0])) + rng.uniform(.03, .22)) if near else rng.uniform(.55, .82)
        du = rng.uniform(.03, .08) * (1 if near else .7); dt = rng.uniform(.005, .016); thr = rng.uniform(0, .75)
        w = np.clip((form - thr) / .2, 0, 1) * rng.uniform(.55, .95)
        if w <= 0: continue
        dtt = ((t - t0 + .5) % 1) - .5; d = ((u - u0) / du) ** 2 + (dtt / dt) ** 2
        cr = np.exp(-d ** 2); rim = np.exp(-((np.sqrt(d) - 1.1) / .3) ** 2)
        dark += cr * w * 1.15; h += -1.4 * cr * w + .45 * rim * w
        if w > .5: crypts.append((u0, t0, du))
    furrows = []
    for uf in sorted(rng.uniform(.66, .9, int(rng.integers(2, 5)))):
        ring = np.exp(-((u - uf - .012 * (_pn(rng, 8, t) - .5)) / .006) ** 2) * np.clip((_pn(rng, 5, t) - .3) * 4, 0, 1)
        dark += .45 * ring * form; h -= .7 * ring * form; furrows.append(uf)
    frk = np.zeros((NU, NT))
    for i in range(int(rng.integers(0, 4))):
        t0, u0 = rng.random(), rng.uniform(.4, .85); dtt = ((t - t0 + .5) % 1) - .5
        frk += np.exp(-(((u - u0) / .03) ** 2 + (dtt / .008) ** 2) ** 1.5) * form
    lim = np.clip((u - .84) / .16, 0, 1) ** 1.6; ruff = np.exp(-(u / .04) ** 2)
    base = cm * (1 - inner[..., None]) + ci * inner[..., None]
    ow = np.clip((u - .55) / .45, 0, 1)[..., None]; base = base * (1 - ow) + co * ow
    br = 0.62 + 0.95 * fib * fk + 0.30 * col * form + rng.normal(0, .035, (NU, NT))
    rgb = base * br[..., None] * (1 - .78 * np.clip(dark, 0, 1))[..., None]
    rgb = rgb * (1 - .8 * lim[..., None]) + np.array([20, 24, 30]) * .8 * lim[..., None]
    rgb = rgb * (1 - .75 * ruff[..., None]) + np.array([46, 26, 14]) * .75 * ruff[..., None]
    fr = np.clip(frk, 0, 1)[..., None]; rgb = rgb * (1 - .8 * fr) + np.array([96, 50, 22]) * .8 * fr
    out = (np.clip(rgb, 0, 255).astype(np.float32), h.astype(np.float32), crypts, furrows)
    _PC[key] = out
    if len(_PC) > 40: _PC.pop(next(iter(_PC)))
    return out

def _coords(D):
    if D not in _CC:
        c = (D - 1) / 2; yy, xx = np.mgrid[0:D, 0:D]; dx, dy = (xx - c) / c, (yy - c) / c
        _CC[D] = (np.hypot(dx, dy).astype(np.float32), ((np.arctan2(dy, dx) / TAU) % 1).astype(np.float32))
        if len(_CC) > 12: _CC.pop(next(iter(_CC)))
    return _CC[D]

def iris_img(seed, pal, Dpx, pupil=.33, form=1.0, relief=1.0):
    D = max(16, int(Dpx / 4) * 4); pupil = round(pupil, 3); key = (seed, pal, D, pupil, round(form, 2), relief)
    if key in _IC: _IC.move_to_end(key); return _IC[key]
    rgb, h, _, _ = iris_polar(seed, pal, form); r, th = _coords(D)
    rp = pupil * (1 + .012 * np.sin(th * TAU * 7 + seed))
    u = np.clip((r - rp) / (1 - rp), 0, 1); ui = (u * (NU - 1)).astype(np.int32); ti = (th * NT).astype(np.int32) % NT
    img = rgb[ui, ti]; hh = h[ui, ti]
    gy, gx = np.gradient(hh); sh = 1 + relief * np.clip(-(gx * .8 + gy * .9) * D * .012, -.6, .6)
    img = img * sh[..., None]
    vig = 1 - .25 * np.clip((r - .7) / .3, 0, 1); img *= vig[..., None]
    pm = np.clip((r - rp) * D * .5, 0, 1)[..., None]; img = img * pm + np.array([6, 5, 6]) * (1 - pm)
    a = np.clip((1 - r) * D * .25, 0, 1) * 255
    im = Image.fromarray(np.dstack([np.clip(img, 0, 255), a]).astype(np.uint8), 'RGBA')
    _IC[key] = im
    if len(_IC) > 26: _IC.popitem(last=False)
    return im

def iris_draw(cv, x, y, R, seed, pal, pupil=.33, form=1.0, relief=1.0, hl=True):
    im = iris_img(seed, pal, 2 * R * S, pupil, form, relief); cv.layer_paste(im, x, y)
    if hl:
        cv.ell(x - R * .42, y - R * .44, x - R * .3, y - R * .35, (255, 255, 255, 150)); cv.ell(x - R * .46, y - R * .48, x - R * .26, y - R * .31, (255, 255, 255, 40)); cv.ell(x + R * .3, y + R * .28, x + R * .36, y + R * .34, (255, 255, 255, 110))
        spr(cv, glow(R * .9, (200, 230, 255), 26, 1.6), x - R * .9 - R * .2, y - R * .9 - R * .2)

# ======================= ojo realista por fuera =======================
_SK = {}
def skin_layer(w, h, q, tone=(190, 132, 104)):
    key = (w, h, tone)
    if key in _SK: return _SK[key]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); X = xx / q - 500; Y = yy / q - 400
    sock = np.exp(-((X / 400) ** 2 + ((Y + 10) / 210) ** 2) * 1.3); brow = np.exp(-((Y + 215) / 80) ** 2) * np.exp(-(X / 420) ** 2)
    cheek = np.exp(-((Y - 250) / 110) ** 2) * np.exp(-((X - 60) / 380) ** 2)
    rng = np.random.default_rng(4); sm = np.array(Image.fromarray((rng.random((h // 24 + 2, w // 24 + 2)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    sm2 = np.array(Image.fromarray((rng.random((h // 7 + 2, w // 7 + 2)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    sh = 1 - .42 * sock + .14 * brow + .1 * cheek + (sm - .5) * .16 + (sm2 - .5) * .07 + rng.normal(0, .03, (h, w))
    rgb = np.array(tone, np.float32)[None, None] * sh[..., None]; rgb[..., 0] += 10 * sock
    e = (X / 500) ** 2 + (Y / 390) ** 2; a = np.clip((1.15 - e) / .8, 0, 1) ** 1.5 * 255
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8), 'RGBA'); _SK[key] = im
    if len(_SK) > 8: _SK.pop(next(iter(_SK)))
    return im
_SC = {}
def sclera_layer(w, h, q):
    key = (w, h)
    if key in _SC: return _SC[key]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); X = xx / q - 500; Y = yy / q - 400
    sh = 1 - .30 * np.clip(np.abs(X) / 290, 0, 1) ** 2 - .12 * np.clip(np.abs(Y) / 140, 0, 1) ** 2
    rgb = np.array([240, 233, 226], np.float32)[None, None] * sh[..., None]
    pk = np.exp(-(((X + 270) / 70) ** 2 + (Y / 60) ** 2)); rgb = rgb * (1 - .5 * pk[..., None]) + np.array([214, 120, 120]) * .5 * pk[..., None]
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB'); d = ImageDraw.Draw(im, 'RGBA'); r = random.Random(11)
    for i in range(22):
        side = r.choice((-1, 1)); px, py = side * r.uniform(200, 290), r.uniform(-70, 70); ang = math.atan2(-py, -px) + r.uniform(-.6, .6); wd = r.uniform(1.4, 2.6)
        for j in range(r.randint(6, 12)):
            nx, ny = px + math.cos(ang) * r.uniform(10, 22), py + math.sin(ang) * r.uniform(10, 22); ang += r.uniform(-.5, .5)
            d.line([((px + 500) * q, (py + 400) * q), ((nx + 500) * q, (ny + 400) * q)], fill=(196, 70, 70, int(110 * wd / 2.6)), width=max(1, int(wd * q * .5)))
            px, py = nx, ny; wd *= .88
    _SC[key] = im
    if len(_SC) > 8: _SC.pop(next(iter(_SC)))
    return im

def lids(op):
    up, lo = [], []
    for i in range(41):
        t = i / 40; xx = -280 + 560 * t; base = 8 - 16 * t; sp = math.sin(math.pi * t ** .92)
        uo = base - 138 * sp ** .85; cl = base + 46 * sp; up.append((xx, cl + (uo - cl) * op)); lo.append((xx, base + 104 * math.sin(math.pi * t) ** 1.15))
    return up, lo

def blink_op(a, times, w=.16):
    op = 1.0
    for tb in times: op = min(op, 1 - math.exp(-((a - tb) / w) ** 2 * 3) * 1.0)
    return max(op, 0.0)

def draw_eye(cv, x, y, s, a, seed=7, pal='hazel', pupil=.33, op=1.0, look=(0, 0), brow=True, tone=(190, 132, 104)):
    q = s * S; w, h = int(1000 * q), int(800 * q)
    if w < 40: return
    Q = lambda px, py: ((px + 500) * q, (py + 400) * q)
    layer = skin_layer(w, h, q, tone).copy(); up, lo = lids(op)
    inside = sclera_layer(w, h, q).convert('RGBA'); R = 125
    ix, iy = look; ir = iris_img(seed, pal, 2 * R * q, pupil); inside.paste(ir, (int((ix - R + 500) * q), int((iy - R + 400) * q)), ir)
    di = ImageDraw.Draw(inside, 'RGBA')
    hx, hy = ix - 52, iy - 50; di.ellipse([*Q(hx - 20, hy - 15), *Q(hx + 20, hy + 15)], fill=(255, 255, 255, 215)); di.ellipse([*Q(ix + 40, iy + 34), *Q(ix + 48, iy + 42)], fill=(255, 255, 255, 140))
    for kk in range(7):
        off = 6 + kk * 9; di.polygon([Q(*p) for p in up] + [Q(px, py + off) for px, py in reversed(up)], fill=(40, 20, 16, 26))
    mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).polygon([Q(*p) for p in up] + [Q(*p) for p in reversed(lo)], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(max(1, q * 1.2))); layer.paste(inside, (0, 0), mask)
    d = ImageDraw.Draw(layer, 'RGBA'); L = lambda pts: [Q(*p) for p in pts]; Wd = lambda v: max(1, int(v * q))
    crease = [(px, py - 46 * math.sin(math.pi * (px + 280) / 560) ** .7 - 6 * (1 - op)) for px, py in lids(1.0)[0]]
    d.polygon(L(crease) + L(list(reversed(up))), fill=(120, 74, 58, 45 + int(60 * (1 - op))))
    d.line(L(crease), fill=(110, 62, 50, 150), width=Wd(3), joint='curve')
    d.line(L(lo), fill=(214, 140, 128, 230), width=Wd(5), joint='curve'); d.line(L([(px, py + 7) for px, py in lo]), fill=(150, 96, 80, 90), width=Wd(5), joint='curve')
    d.line(L(up), fill=(46, 24, 20, 255), width=Wd(7), joint='curve')
    d.ellipse([*Q(-286, -6), *Q(-252, 22)], fill=(214, 120, 120, 230))
    r = random.Random(3)
    for i in range(78):
        t = .06 + .92 * i / 77 + r.uniform(-.004, .004); bx, by = along(up, t); ln_ = (34 + 46 * t ** 1.4) * r.uniform(.8, 1.1)
        ang = -math.pi / 2 + (t - .45) * 1.5 + r.uniform(-.12, .12); cx_, cy_ = bx + math.cos(ang) * ln_ * .5, by + math.sin(ang) * ln_ * .5
        tx_, ty_ = bx + math.cos(ang + .5) * ln_, by + math.sin(ang + .5) * ln_ - ln_ * .15 * op
        d.line(L([(bx, by), (cx_, cy_), (tx_, ty_)]), fill=(26, 18, 16, 235), width=Wd(2.4 - 1.2 * (i % 3 == 0)), joint='curve')
    for i in range(30):
        t = .12 + .82 * i / 29; bx, by = along(lo, t); ln_ = 12 + 14 * t; ang = math.pi / 2 + (t - .5) * 1.0 + r.uniform(-.15, .15)
        d.line(L([(bx, by + 4), (bx + math.cos(ang) * ln_, by + 4 + math.sin(ang) * ln_)]), fill=(40, 26, 22, 170), width=Wd(1.6))
    if brow:
        for i in range(230):
            t = r.random(); bx = -300 + 590 * t; by = -232 - 34 * math.sin(math.pi * min(t * 1.25, 1)) + 26 * t + r.uniform(-14, 14) * (1 - .5 * t)
            ang = -.35 - .3 * t + r.uniform(-.2, .2); ll = r.uniform(20, 36)
            d.line(L([(bx, by), (bx + math.cos(ang) * ll, by + math.sin(ang) * ll)]), fill=(54, 34, 26, 190), width=Wd(2.2))
    cv.layer_paste(layer, x, y)

@elem
def e_eye(cv, x, y, s, a, seed=7, pal='hazel', pupil=.33, p1=None, pdur=1.5, pdel=0.0, blinks=(), open0=None, look=(0, 0), look1=None, ldur=2.0, brow=True, **k):
    p = pupil if p1 is None else pupil + (p1 - pupil) * ease((a - pdel) / pdur)
    op = blink_op(a, blinks)
    if open0 is not None: op = min(op, ease((a - open0) / .5))
    lk = look if look1 is None else tuple(look[i] + (look1[i] - look[i]) * ease(a / ldur) for i in range(2))
    draw_eye(cv, x, y, s, a, seed, pal, p, op, lk, brow)

@elem
def e_iris(cv, x, y, s, a, seed=7, pal='hazel', R=300, pupil=.33, p1=None, pdur=1.5, pdel=0.0, form=1.0, f0=None, fdur=3.0, relief=1.0, labels=None, muscle=False, light=None, scan=False, ring=False, hl=True, **k):
    Rr = R * s
    if Rr < 6: return
    if light is not None:
        on = (a % 2.6) < 1.3; tgt = .16 if on else .48; ph = (a % 1.3) / 1.3; p = (.48 + (.16 - .48) * ease(ph * 2.5)) if on else (.16 + (.48 - .16) * ease(ph * 2.5))
        if on: spr(cv, glow(Rr * 1.5, (255, 246, 210), int(120 * (1 - ph * .5)), 1.6), x - Rr * 1.5 - Rr * .9, y - Rr * 1.5 - Rr * 1.2)
    else: p = pupil if p1 is None else pupil + (p1 - pupil) * ease((a - pdel) / pdur)
    fm = form if f0 is None else f0 + (form - f0) * ease(a / fdur)
    spr(cv, glow(Rr * 1.25, (90, 170, 255), 40, 1.6), x - Rr * 1.25, y - Rr * 1.25)
    cv.ell(x - Rr * 1.02, y - Rr * 1.02, x + Rr * 1.02, y + Rr * 1.02, (236, 228, 222))
    iris_draw(cv, x, y, Rr, seed, pal, p, fm, relief, hl)
    if f0 is not None and fm < .98:
        rr_ = random.Random(int(a * 8))
        for i in range(5):
            an, rd = rr_.uniform(0, TAU), Rr * rr_.uniform(.4, .9); px, py = x + math.cos(an) * rd, y + math.sin(an) * rd
            spr(cv, glow(34 * s, (255, 230, 150), 200, 1.5), px - 34 * s, py - 34 * s); cv.ln([(px - 10, py), (px + 10, py)], (255, 250, 220), 2); cv.ln([(px, py - 10), (px, py + 10)], (255, 250, 220), 2)
        cv.ell(x - Rr * (fm + .05), y - Rr * (fm + .05), x + Rr * (fm + .05), y + Rr * (fm + .05), None, (255, 220, 140, int(200 * (1 - fm))), 3)
    if muscle:
        on = light is not None and (a % 2.6) < 1.3
        for i in range(4):
            rr = Rr * (p + .03 + i * .035); al = int((200 if on else 50) * (1 - i * .2))
            cv.ell(x - rr, y - rr, x + rr, y + rr, None, (255, 90, 80, al), 3)
        for i in range(48):
            an = i / 48 * TAU; r0, r1 = Rr * (p + .2), Rr * .95; al = 50 if on else 180
            cv.ln([(x + math.cos(an) * r0, y + math.sin(an) * r0), (x + math.cos(an) * r1, y + math.sin(an) * r1)], (120, 220, 255, al), 2)
    if scan:
        for i in range(1, 6):
            rr = Rr * (p + (1 - p) * i / 6); cv.ell(x - rr, y - rr, x + rr, y + rr, None, (110, 255, 170, 120), 2)
        for i in range(16):
            an = i / 16 * TAU; cv.ln([(x + math.cos(an) * Rr * p, y + math.sin(an) * Rr * p), (x + math.cos(an) * Rr, y + math.sin(an) * Rr)], (110, 255, 170, 90), 2)
        sa = a * 2.2; cv.ln([(x, y), (x + math.cos(sa) * Rr * 1.08, y + math.sin(sa) * Rr * 1.08)], (170, 255, 200, 230), 4)
        for k_ in range(10):
            an = sa - k_ * .05; cv.ln([(x, y), (x + math.cos(an) * Rr, y + math.sin(an) * Rr)], (110, 255, 170, 40 - k_ * 4), 6)
        rr_ = random.Random(seed); n = min(220, int(a * 70))
        for i in range(n):
            an, rd = rr_.uniform(0, TAU), Rr * rr_.uniform(p + .05, .95); px, py = x + math.cos(an) * rd, y + math.sin(an) * rd
            cv.ell(px - 3, py - 3, px + 3, py + 3, (170, 255, 200, 230))
        for c in (0, 1):
            ang = [(-.8, -.25), (2.3, 2.9)][c]
            pts = [(x + math.cos(an) * Rr * 1.1, y + math.sin(an) * Rr * 1.1) for an in np.linspace(ang[0], ang[1], 10)]; cv.ln(pts, (110, 255, 170, 230), 5)
    if ring:
        rr = Rr * (1.08 + .03 * math.sin(a * 5)); cv.ell(x - rr, y - rr, x + rr, y + rr, None, AM + (230,), 5)
    if labels:
        _, _, crypts, furrows = iris_polar(seed, pal, fm); P2 = lambda u, t: (x + math.cos(t * TAU) * Rr * (p + (1 - p) * u), y + math.sin(t * TAU) * Rr * (p + (1 - p) * u))
        for nm, tt, (lx, ly), col in labels:
            if a < tt: continue
            if nm == 'CRIPTAS' and crypts:
                c = min(crypts, key=lambda c: abs(((c[1] - .8 + .5) % 1) - .5)); pt = P2(c[0], c[1])
            elif nm == 'SURCOS' and furrows: pt = P2(furrows[-1], .1)
            elif nm == 'COLLARETE': pt = P2(.31, .87)
            elif nm == 'PUPILA': pt = (x, y + Rr * p * .3)
            else: pt = P2(.5, .4)
            lp = (x + lx * s, y + ly * s); lead(cv, pt, lp, col); pill(cv, lp[0], lp[1], nm, col, 24)

# ======================= mosaico de iris =======================
MOS = [(i * 37 + 11, list(PAL)[i % len(PAL)]) for i in range(20)]
@elem
def e_mosaic(cv, x, y, s, a, hi=None, **k):
    for i, (sd, pl) in enumerate(MOS):
        c, r = i % 4, i // 4; px, py = x + (c - 1.5) * 158 * s, y + (r - 2) * 158 * s
        sc = ease((a - i * .05) / .35)
        if sc <= .02: continue
        R = 66 * s * sc; dim = hi is not None and a > hi and i != 9
        cv.ell(px - R - 3, py - R - 3, px + R + 3, py + R + 3, (20, 26, 40))
        iris_draw(cv, px, py, R, sd, pl, .3 + .04 * math.sin(a * 2 + i), 1.0, .8)
        if dim: cv.ell(px - R - 4, py - R - 4, px + R + 4, py + R + 4, (0, 0, 0, 150))
        if hi is not None and a > hi and i == 9:
            k_ = ease((a - hi) / .4); rr = R * (1.12 + .05 * math.sin(a * 6)); cv.ell(px - rr, py - rr, px + rr, py + rr, None, AM + (int(255 * k_),), 5)

# ======================= corte del ojo (por dentro) =======================
@elem
def e_xsec(cv, x, y, s, a, rays=True, labels=True, signal=True, pal='hazel', **k):
    P = lambda px, py: (x + px * s, y + py * s); R = 270
    spr(cv, glow(R * 1.4 * s, (90, 160, 255), 50, 1.6), x - R * 1.4 * s, y - R * 1.4 * s)
    cv.ell(*P(-R, -R), *P(R, R), (34, 58, 84))
    spr(cv, glow(R * .85 * s, (120, 170, 210), 70, 1.5), x - R * .85 * s, y - R * .85 * s)
    def arc(r, a0, a1, n=60): return [P(math.cos(math.radians(an)) * r, math.sin(math.radians(an)) * r) for an in np.linspace(a0, a1, n)]
    on = ((260, 30), (275, 55)); cv.ln([P(255, 26), P(340, 40), P(420, 46)], (110, 70, 40), 64 * s); cv.ln([P(255, 26), P(340, 40), P(420, 46)], (238, 206, 130), 56 * s)
    cv.ln(arc(R - 4, -146, 146), (60, 30, 24), 26 * s); cv.ln(arc(R - 4, -146, 146), (242, 236, 228), 20 * s)
    cv.ln(arc(R - 17, -146, 146), (130, 32, 40), 9 * s); cv.ln(arc(R - 25, -146, 146), (246, 150, 104), 8 * s)
    cv.ell(*P(R - 32, -6), *P(R - 22, 6), (200, 80, 50))
    cor = [P(-225 + math.cos(math.radians(an)) * 115, math.sin(math.radians(an)) * 150) for an in np.linspace(98, 262, 40)]
    cv.poly(cor + [P(-210, 152), P(-210, -152)], (60, 110, 150)); cv.ln(cor, (150, 220, 255), 6 * s)
    ic = PAL[pal][1]
    for sg in (-1, 1):
        cv.poly([P(-212, sg * 150), P(-200, sg * 150), P(-196, sg * 52), P(-206, sg * 50)], ic + (255,)); cv.ln([P(-206, sg * 50), P(-212, sg * 150)], shade(ic, .6), 3)
        cv.poly([P(-200, sg * 150), P(-160, sg * 190), P(-150, sg * 168), P(-180, sg * 120)], (150, 60, 60))
        for j in range(5): cv.ln([P(-165, sg * (96 + j * 6)), P(-168 + j * 3, sg * (140 + j * 6))], (255, 255, 255, 90), 1.2)
    cv.ell(*P(-205, -98), *P(-125, 98), (226, 214, 150, 235), (255, 240, 180), 3); cv.ell(*P(-190, -70), *P(-170, -20), (255, 255, 255, 140))
    if rays:
        fr = ease(a / 1.6)
        cv.ln([P(-430, -40), P(-430, -150)], (160, 110, 60), 10 * s); cv.ell(*P(-470, -230), *P(-390, -130), (90, 190, 90)); cv.ell(*P(-455, -215), *P(-425, -190), (150, 230, 140))
        tgt = (R - 30, 72)
        for k_, yy in enumerate((-150, -110, -60)):
            pts = [(-430, -190), (-330, yy * .45), (-165, yy * .55), tgt] if k_ != 1 else [(-430, -190), (-330, -64), (-165, -50), tgt]
            pp = [P(*q) for q in pts]; n = 40; m = int(n * fr)
            seg_ = [along(pp, i / n) for i in range(m + 1)]
            if len(seg_) > 1: cv.ln(seg_, (255, 240, 160, 210), 3 * s); spr(cv, glow(18 * s, (255, 240, 160), 220, 1.4), seg_[-1][0] - 18 * s, seg_[-1][1] - 18 * s)
        if fr >= 1:
            tx_, ty_ = P(*tgt); k2 = ease((a - 1.6) / .4)
            cv.ln([(tx_ - 8 * s, ty_ - 40 * s * k2), (tx_ - 8 * s, ty_ + 10 * s)], (255, 220, 110), 5 * s); cv.poly([(tx_ - 20 * s, ty_ - 4 * s), (tx_ - 8 * s, ty_ + 26 * s), (tx_ + 4 * s, ty_ - 4 * s)], (110, 200, 90, int(255 * k2)))
    if signal and a > 2.0:
        path = [P(R - 20, 40), P(340, 40), P(420, 46), P(520, 40)]
        for i in range(4):
            ph = ((a - 2.0) * 1.2 + i * .25) % 1.0; px, py = along(path, ph); spr(cv, glow(26 * s, (120, 230, 255), 230, 1.4), px - 26 * s, py - 26 * s)
    if labels:
        for nm, (px, py), (lx, ly), tt in (('CÓRNEA', (-330, -60), (-260, -360), .3), ('CRISTALINO', (-160, 30), (-150, 330), .9), ('RETINA', (220, -150), (160, -360), 1.6), ('NERVIO ÓPTICO', (360, 42), (250, 330), 2.2)):
            if a > tt: lead(cv, P(px, py), P(lx, ly)); pill(cv, *P(lx, ly), nm, CY, int(22 * min(s * 1.1, 1.2)))

# ======================= formación, ADN, gemelos, azul, escáner =======================
@elem
def e_dna(cv, x, y, s, a, **k):
    pts = []
    for i in range(26):
        yy = y + (i - 12.5) * 22 * s; ph = a * 2.4 + i * .42; xa, xb = x + math.sin(ph) * 80 * s, x - math.sin(ph) * 80 * s; dep = math.cos(ph)
        cv.ln([(xa, yy), (xb, yy)], ((255, 120, 120), (120, 200, 255), (255, 210, 90), (140, 240, 150))[i % 4] + (200,), 5 * s)
        pts.append((xa, yy, xb, dep))
    for side in (0, 2):
        cv.ln([(p[side], p[1]) for p in pts], (220, 235, 255), 7 * s)
    for p in pts:
        cv.ell(p[0] - 7 * s, p[1] - 7 * s, p[0] + 7 * s, p[1] + 7 * s, (240, 248, 255)); cv.ell(p[2] - 7 * s, p[1] - 7 * s, p[2] + 7 * s, p[1] + 7 * s, (240, 248, 255))

@elem
def e_swatch(cv, x, y, s, a, **k):
    pals = ['brown', 'hazel', 'green', 'blue', 'gray']
    for i, pl in enumerate(pals):
        px = x + (i - 2) * 124 * s; sc = ease((a - i * .1) / .3)
        if sc > .02: iris_draw(cv, px, y, 54 * s * sc, 100 + i, pl, .3, 1.0, .8)

@elem
def e_neq(cv, x, y, s, a, **k): cv.tx(x, y, '≠', int(110 * s), AM, sh=(0, 0, 0, 200))

@elem
def e_scatter(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s)
    cv.rr(*P(-320, -60), *P(320, 150), 20, (70, 90, 110, 160), (170, 210, 240), 3)
    r = random.Random(4)
    for i in range(22):
        yy = -40 + i * 8; cv.ln([P(-310 + j * 31, yy + 10 * math.sin(j * .9 + i + a)) for j in range(21)], (230, 240, 255, 80), 2)
    cv.rr(*P(-320, 150), *P(320, 200), 12, (40, 22, 14), (90, 60, 40), 3); cv.tx(*P(0, 175), 'MELANINA (CAPA DEL FONDO)', int(20 * s), (230, 190, 150))
    cv.tx(*P(90, -95), 'ESTROMA: FIBRAS TRANSPARENTES', int(20 * s), (200, 230, 255))
    fr = ease(a / 1.2); src = P(-300, -330); hit = P(-40, 40)
    for k_, col in enumerate(((255, 80, 80), (120, 255, 120), (90, 150, 255))):
        o = (k_ - 1) * 10 * s; p0 = (src[0] + o, src[1]); p1 = (hit[0] + o, hit[1])
        m = (p0[0] + (p1[0] - p0[0]) * fr, p0[1] + (p1[1] - p0[1]) * fr); cv.ln([p0, m], col + (230,), 5 * s)
    if a > 1.2:
        f2 = ease((a - 1.2) / 1.0)
        for k_, col in enumerate(((255, 80, 80), (120, 255, 120))):
            p0 = (hit[0] + (k_ - .5) * 16 * s, hit[1]); p1 = (p0[0] + 40 * s, P(0, 165)[1]); m = (p0[0] + (p1[0] - p0[0]) * f2, p0[1] + (p1[1] - p0[1]) * f2)
            cv.ln([p0, m], col + (200,), 5 * s)
            if f2 >= 1: spr(cv, glow(30 * s, col, 160, 1.4), p1[0] - 30 * s, p1[1] - 30 * s)
        pts = []
        for i in range(41):
            t = i / 40 * f2; bx, by = hit[0] + t * 320 * s, hit[1] - t * 360 * s; nx, ny = .75, .66
            pts.append((bx + math.sin(t * 40 - a * 8) * 12 * s * nx, by + math.sin(t * 40 - a * 8) * 12 * s * ny))
        cv.ln(pts, (90, 160, 255), 6 * s); spr(cv, glow(40 * s, (90, 160, 255), 220, 1.4), pts[-1][0] - 40 * s, pts[-1][1] - 40 * s)
        if f2 > .6: pill(cv, *P(210, -330), 'SOLO REBOTA EL AZUL', BL, int(22 * s))

@elem
def e_finger(cv, x, y, s, a, **k):
    spr(cv, glow(150 * s, (220, 200, 180), 40, 1.6), x - 150 * s, y - 150 * s); r = random.Random(6)
    for i in range(15):
        rx, ry = (10 + i * 7.5) * s, (16 + i * 9.5) * s; pts = []
        for j in range(73):
            an = j / 72 * TAU; w = 1 + .06 * math.sin(an * 3 + i * .7) + .04 * math.sin(an * 7 + i)
            pts.append((x + math.cos(an) * rx * w + i * .8 * s, y + math.sin(an) * ry * w - i * 1.5 * s))
        g0 = r.randint(0, 72); g1 = g0 + r.randint(3, 8)
        seg1 = pts[g1 % 73:] + pts[:g0] if g1 < 73 else pts[g1 - 73:g0]
        if len(seg1) > 1: cv.ln(seg1, (225, 205, 185, 220), 3.2)
@elem
def e_code(cv, x, y, s, a, seed=7, pal='hazel', **k):
    rgb, h, _, _ = iris_polar(seed, pal, 1.0); n = 96; w = 600 * s / n
    cv.rr(x - 310 * s, y - 60 * s, x + 310 * s, y + 60 * s, 10, (8, 14, 22, 230), (110, 255, 170), 2)
    for row in range(4):
        for i in range(int(n * ease(a / 1.2))):
            v = h[40 + row * 38, i * NT // n]
            if v > np.median(h[40 + row * 38]): cv.rr(x - 300 * s + i * w, y - 48 * s + row * 24 * s, x - 300 * s + (i + 1) * w - 1, y - 48 * s + row * 24 * s + 20 * s, 1, (110, 255, 170))

@elem
def e_sign(cv, x, y, s, a, **k):
    r = random.Random(9); pts = []
    for i in range(200):
        t = i / 199; pts.append((x + (t - .5) * 520 * s + math.sin(t * 31) * 24 * s, y + math.sin(t * 17 + 1) * 40 * s * (1 - t * .5) + math.cos(t * 43) * 14 * s))
    m = int(200 * ease(a / 1.6))
    if m > 1: cv.ln(pts[:m], (255, 214, 120), 5 * s); spr(cv, glow(24 * s, (255, 220, 140), 220, 1.4), pts[m - 1][0] - 24 * s, pts[m - 1][1] - 24 * s)

def E(x, y, s, **kw): return I('eye', x, y, s, pop=0, **kw)
SEG = [
# 0 gancho: ojo que se abre → mosaico de iris
[Sh('face', [E(360, 860, .78, open0=0.05, pupil=.42, p1=.30, pdur=1.4, pdel=.6, look=(0, 0)), I('chip', 360, 470, text='TU IRIS ES ÚNICO', col=AM, t='único')], (), DEEP, punch=.08),
 Sh('optic', [I('mosaic', 360, 920, .92, hi=1.6, pop=0), I('counter', 360, 470, .8, to=8000000000, dur=1.6, fmt='{:,}', sub='PERSONAS · NINGÚN IRIS REPETIDO', size=70, t=0.05)], (), PULL, tr='slam', kick=6, at='ocho')],
# 1 el iris es un músculo
[Sh('face', [E(360, 860, 1.25, pupil=.30, look=(0, 0), blinks=(1.2,), brow=False), I('label', 360, 330, text='ACERQUÉMONOS', col=CY, t=0.05)], (), DEEP),
 Sh('optic', [I('iris', 360, 860, 1.0, R=270, light=True, muscle=True, seed=7, pop=0), I('chip', 360, 470, text='UN MÚSCULO EN FORMA DE ANILLO', col=RD, t=0.1), I('chip', 360, 1210, text='LUZ → PUPILA PEQUEÑA', col=AM, t='luz')], (), FLAT, tr='zoom', punch=.1, at='músculo')],
# 2 por dentro: una cámara
[Sh('optic', [I('xsec', 410, 860, .78, rays=False, labels=False, signal=False, pop=0), I('label', 360, 330, text='POR DENTRO: UNA CÁMARA', col=CY, t=0.05)], (), PUSH, tr='zoom'),
 Sh('optic', [I('xsec', 410, 860, .78, pop=0)], (), FLAT, at='cristalino')],
# 3 zoom macro: el paisaje del iris
[Sh('optic', [I('iris', 360, 880, 1.0, R=320, pupil=.26, seed=7, relief=1.6, pop=0, labels=[('CRIPTAS', 0.9, (-150, -380), AM), ('SURCOS', 1.6, (190, 250), CY), ('COLLARETE', 2.3, (170, -380), GR)])], (), DEEP, tr='zoom', punch=.15, at='zoom'),
 Sh('optic', [I('iris', 360, 880, 1.35, R=320, pupil=.26, seed=7, relief=2.0, pop=0), I('chip', 360, 1210, text='UN MAPA EN RELIEVE', col=AM, t=0.1)], (), PUSH, tr='zoom', at='relieve')],
# 4 se forma antes de nacer, al azar
[Sh('optic', [I('iris', 360, 860, 1.0, R=270, pupil=.3, seed=7, f0=0.0, form=1.0, fdur=2.6, relief=1.4, pop=0), I('label', 360, 330, text='ANTES DE NACER', col=AM, t=0.05)], ('sparkle',), PUSH),
 Sh('optic', [I('iris', 360, 860, 1.0, R=270, pupil=.3, seed=7, relief=1.4, ring=True, pop=0), I('stamp', 360, 1175, text='AL AZAR', size=50, col=AM, t='azar')], ('sparkle',), PULL, tr='slam', kick=6, at='pliegan')],
# 5 genes: color sí, dibujo no → gemelos → izquierdo vs derecho
[Sh('optic', [I('dna', 360, 790, .82), I('swatch', 360, 1130, 1.0, t='color'), I('chip', 360, 470, text='GENES → COLOR, NO EL DIBUJO', col=GR, t='dibujo')], (), FLAT),
 Sh('optic', [I('iris', 300, 720, 1.0, R=135, seed=21, pal='brown', pop=0), I('iris', 420, 1060, 1.0, R=135, seed=88, pal='brown', pop=0), I('text', 590, 720, text='GEMELO A', size=30, col=WHT, t=0.1), I('text', 140, 1060, text='GEMELO B', size=30, col=WHT, t=0.3), I('neq', 360, 890, .8, t=0.5), I('chip', 360, 470, text='GEMELOS IDÉNTICOS · IRIS DISTINTOS', col=AM, t=0.1)], (), FLAT, tr='whip', at='gemelos'),
 Sh('optic', [I('iris', 200, 880, 1.0, R=140, seed=31, pal='green', pop=0), I('iris', 520, 880, 1.0, R=140, seed=57, pal='green', pop=0), I('neq', 360, 880, 1.0, t=0.2), I('chip', 360, 1150, text='IZQUIERDO ≠ DERECHO', col=AM, t=0.1)], (), PUSH, tr='whip', at='izquierdo')],
# 6 el azul es luz dispersada
[Sh('optic', [I('iris', 360, 860, 1.0, R=270, seed=44, pal='blue', relief=1.2, pop=0), I('stamp', 360, 1200, text='0 PIGMENTO AZUL', size=44, col=BL, t='pigmento')], (), PUSH, punch=.12),
 Sh('optic', [I('scatter', 360, 900, .95, pop=0)], (), FLAT, tr='zoom', at='dispersada'),
 Sh('skyb', [E(360, 880, .72, seed=44, pal='blue', blinks=(1.0,)), I('chip', 360, 1210, text='COMO EL COLOR DEL CIELO', col=WHT, t=0.1)], (), PULL, tr='whip', at='cielo')],
# 7 biometría: más que una huella → aeropuertos
[Sh('optic', [I('iris', 360, 840, 1.0, R=260, seed=7, scan=True, pop=0), I('counter', 360, 470, .8, to=200, dur=2.4, pre='+', sub='RASGOS MEDIBLES EN TU IRIS', size=80, t=0.05)], (), PUSH, punch=.1),
 Sh('optic', [I('iris', 220, 850, 1.0, R=130, seed=7, pop=0), I('finger', 520, 850, 1.0), I('text', 220, 1040, text='IRIS: +200', size=36, col=GR, t=0.2), I('text', 520, 1040, text='HUELLA: ≈40', size=36, col=(220, 200, 180), t=0.5), I('chip', 360, 470, text='CASI NO CAMBIA EN TODA LA VIDA', col=CY, t='cambia')], (), FLAT, tr='whip', at='huella'),
 Sh('optic', [I('iris', 360, 780, 1.0, R=210, seed=7, scan=True, pop=0), I('code', 360, 1110, 1.0), I('stamp', 360, 470, text='IDENTIDAD VERIFICADA', size=30, col=GR, t='identificarte')], (), PUSH, tr='slam', kick=5, at='aeropuertos')],
# 8 cierre: una firma que nadie más tiene
[Sh('face', [E(360, 860, 1.0, pupil=.34, blinks=(.6,), look=(-10, 0), look1=(6, 2), ldur=3.0)], (), DEEP),
 Sh('face', [E(360, 820, .72, pupil=.32), I('sign', 360, 1150, 1.0, t=0.1), I('big', 360, 470, text='TU FIRMA ÚNICA', col=AM, size=62, t='firma')], (), PULL, tr='flash', at='firma')],
]

if __name__ == '__main__': run(SEG, KEYS)
