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
CY = (90, 220, 255); RD = (236, 60, 60); AM = (255, 184, 48); GR = (110, 230, 150); WHT = (255, 255, 255); BL = (90, 150, 255); ICE = (170, 230, 255)
KEYS = {'medio', 'milímetro', 'espacio', 'frío', 'radiación', 'tardígrado', 'oso', 'ocho', 'garras', 'musgo', 'mar', 'antártida', 'agua', 'barrilito',
        'metabolismo', 'muerto', 'pausa', 'doscientos', 'ciento', 'presión', 'seis', 'adn', 'proteína', 'escudo', 'vidrio', 'dos', 'vacío', 'revivieron',
        'huevos', 'treinta', 'indestructibles'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.12, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5); DEEP = (1.0, 1.22, .5, .5, .5, .5)
TAU = 2 * math.pi
def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def mixc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def pill(cv, x, y, text, col=WHT, size=22):
    wd = len(text) * size * .62 + 30; cv.rr(x - wd / 2, y - size * .85, x + wd / 2, y + size * .85, size * .85, (0, 8, 20, 210), col, 2); cv.tx(x, y, text, size, col)
def lead(cv, p0, p1, col=CY):
    cv.ln([p0, p1], col + (210,), 2); cv.ell(p0[0] - 6, p0[1] - 6, p0[0] + 6, p0[1] + 6, None, col, 2); cv.ell(p0[0] - 2.5, p0[1] - 2.5, p0[0] + 2.5, p0[1] + 2.5, col)
def along(pts, t):
    L = [0.0]
    for i in range(1, len(pts)): L.append(L[-1] + math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))
    d = t * L[-1]
    for i in range(1, len(pts)):
        if d <= L[i] or i == len(pts) - 1:
            k = (d - L[i - 1]) / max(L[i] - L[i - 1], 1e-6); return (pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k)

# ======================= sprites con volumen (elipsoide iluminado) =======================
_BL = {}
def blob(w, h, base, mode='micro', ang=0):
    w, h = max(8, int(w / 3) * 3), max(8, int(h / 3) * 3); ang = int(round(ang / 3.0)) * 3; key = (w, h, base, mode, ang)
    if key in _BL: return _BL[key]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); X = (xx - w / 2 + .5) / (w / 2); Y = (yy - h / 2 + .5) / (h / 2); r2 = X * X + Y * Y
    nz = np.sqrt(np.clip(1 - r2, 0, 1)); L = np.array([-.45, -.6, .66]); L /= np.linalg.norm(L)
    dif = np.clip(X * L[0] + Y * L[1] + nz * L[2], 0, 1); rim = np.clip(1 - nz, 0, 1) ** 2.2
    Hh = L + np.array([0, 0, 1.0]); Hh /= np.linalg.norm(Hh); spec = np.clip(X * Hh[0] + Y * Hh[1] + nz * Hh[2], 0, 1) ** 40
    rng = np.random.default_rng(w * 7 + h); tex = rng.normal(0, 1, (h, w)).astype(np.float32)
    b = np.array(base, np.float32)
    if mode == 'sem':
        g = 70 + 120 * dif + 150 * rim + 40 * spec + tex * 9; rgb = np.dstack([g * b[0] / 200, g * b[1] / 200, g * b[2] / 200])
    else:
        sh = .42 + .62 * dif + tex * .035; rgb = b[None, None] * sh[..., None] + np.array([255, 236, 190]) * (rim * .55)[..., None] + 255 * (spec * .55)[..., None]
    a = np.clip((1 - np.sqrt(r2)) * min(w, h) * .25, 0, 1) * (255 if mode == 'sem' else 238)
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8), 'RGBA')
    if ang: im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    _BL[key] = im
    if len(_BL) > 600: _BL.pop(next(iter(_BL)))
    return im
def put(cv, im, x, y): cv.layer_paste(im, x, y)

# ======================= el tardígrado (tubos con volumen renderizados con numpy) =======================
def tube_img(pts, rad, base, mode='micro', bands=0, band_amp=.35, seed=0, alpha=1.0):
    P = np.array(pts, np.float32); Rr = np.array(rad, np.float32); m = float(Rr.max()) + 3
    x0, y0 = int(P[:, 0].min() - m), int(P[:, 1].min() - m); x1, y1 = int(P[:, 0].max() + m), int(P[:, 1].max() + m)
    w, h = x1 - x0, y1 - y0
    if w < 4 or h < 4: return None, 0, 0
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    best = np.full((h, w), 1e9, np.float32); D = np.zeros((h, w), np.float32); RR = np.ones((h, w), np.float32); TT = np.zeros((h, w), np.float32)
    UX = np.zeros((h, w), np.float32); UY = np.zeros((h, w), np.float32); n = len(P)
    for i in range(n - 1):
        p0, p1 = P[i], P[i + 1]; v = p1 - p0; L2 = float(v @ v) + 1e-6
        t = np.clip(((xx - p0[0]) * v[0] + (yy - p0[1]) * v[1]) / L2, 0, 1); cx, cy = p0[0] + v[0] * t, p0[1] + v[1] * t
        dx, dy = xx - cx, yy - cy; d = np.sqrt(dx * dx + dy * dy); r = Rr[i] + (Rr[i + 1] - Rr[i]) * t; sd = d - r
        mk = sd < best; best = np.where(mk, sd, best); D = np.where(mk, d, D); RR = np.where(mk, r, RR); TT = np.where(mk, (i + t) / (n - 1), TT)
        UX = np.where(mk, dx / (d + 1e-6), UX); UY = np.where(mk, dy / (d + 1e-6), UY)
    nl = np.clip(D / RR, 0, 1); nz = np.sqrt(1 - nl * nl); nx, ny = UX * nl, UY * nl
    L = np.array([-.45, -.62, .64]); L /= np.linalg.norm(L); dif = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1); rim = (1 - nz) ** 2.2
    Hh = L + np.array([0, 0, 1.0]); Hh /= np.linalg.norm(Hh); spec = np.clip(nx * Hh[0] + ny * Hh[1] + nz * Hh[2], 0, 1) ** 36
    rng = np.random.default_rng(seed); tex = np.array(Image.fromarray((rng.random((h // 3 + 2, w // 3 + 2)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255 - .5
    bnd = 1.0
    if bands: bnd = 1 - band_amp * (.5 + .5 * np.cos(TT * bands * TAU)) ** 6 * (1 - nl * .3)
    b = np.array(base, np.float32)
    if mode == 'sem':
        g = (60 + 115 * dif + 170 * rim + 50 * spec + tex * 40) * bnd; rgb = np.dstack([g * b[0] / 200, g * b[1] / 200, g * b[2] / 200])
    else:
        sh = (.40 + .62 * dif + tex * .12) * bnd; rgb = b[None, None] * sh[..., None] + np.array([255, 232, 180]) * (rim * .6)[..., None] + 255 * (spec * .5)[..., None]
    a = np.clip(-best * .9, 0, 1) * 255 * alpha * (1 if mode == 'sem' else .94)
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8), 'RGBA'), x0, y0

def paste_px(cv, im, x0, y0):
    if im is not None: cv.im.paste(im, (int(x0 + cv.ox * S), int(y0 + cv.oy * S)), im); cv.d = ImageDraw.Draw(cv.im, 'RGBA')

def tardi(cv, x, y, s, a, mode='micro', walk=1.0, tun=0.0, face=1, phase=0.0, gut=True, wake=0.0, col=None):
    base = col or ((200, 156, 104) if mode == 'micro' else (205, 205, 210))
    k = tun
    if k > 0: base = mixc(base, (128, 90, 58) if mode == 'micro' else (160, 160, 165), k * .55)
    ph = (a * 4.2 + phase) * walk; wig = wake * math.sin(a * 10) * .15
    half = 220 * (1 - .52 * k); bob = math.sin(ph * 2) * 3 * walk
    def spine(t): return (x + face * t * half * s, y + (math.sin(t * 2.2 + ph) * 6 * walk * (1 - k) - 8 * t * t + bob + wig * 50 * t) * s)
    def R(t):
        bul = .5 + .5 * math.cos((t + 1) / 2 * 5 * TAU)
        r = (64 + 7 * bul * (1 - k * .6)) * (1 - .1 * k)
        if t > .7: r *= 1 - (t - .7) / .3 * (.32 - .25 * k)
        return r * s * S
    def P(px, py): return ((px + cv.ox) * S - cv.ox * S, (py + cv.oy) * S - cv.oy * S)
    def legs(far):
        for i, t0 in enumerate((-.62, -.18, .26, -.98)):
            sw = math.sin(ph + i * 1.6 + (math.pi if far else 0)) * .42 * walk + wig * 3
            ln_ = 78 * s * (1 - .97 * k)
            if ln_ < 4 * s: continue
            px, py = spine(t0); bx, by = px + (10 if far else -4) * s * face, py + 40 * s - (8 if far else 0) * s
            ang = math.radians(-8 * face) + sw * face
            if i == 3: ang = math.radians(-55 * face) + sw * .5 * face; bx -= face * 30 * s; by -= 10 * s
            mx, my = bx - math.sin(ang) * ln_ * .55 + face * 4 * s, by + math.cos(ang) * ln_ * .55
            ex, ey = bx - math.sin(ang) * ln_, by + math.cos(ang) * ln_
            cc = mixc(base, (40, 30, 24), .38) if far else base
            im, ox_, oy_ = tube_img([(bx * S, by * S), (mx * S, my * S), (ex * S, ey * S)], [36 * s * S, 27 * s * S, 20 * s * S], cc, mode, bands=2, band_amp=.25, seed=i + 9 * far)
            paste_px(cv, im, ox_ - 0, oy_)
            cl = 28 * s * (1 - k)
            for c in range(4):
                ca = ang + (c - 1.5) * .3; p1 = (ex - math.sin(ca) * cl * .5 + face * (c - 1.5) * 3 * s, ey + math.cos(ca) * cl * .6 + 10 * s)
                p2 = (p1[0] + face * cl * .7, p1[1] + cl * .1); cv.ln([(ex, ey + 6 * s), p1, p2], (30, 20, 14) if mode == 'micro' else (60, 60, 64), max(2, 3.6 * s))
    legs(True)
    ts = [-1 + 2 * i / 17 for i in range(18)]; pts = [spine(t) for t in ts]
    im, ox_, oy_ = tube_img([(p[0] * S, p[1] * S) for p in pts], [R(t) for t in ts], base, mode, bands=5 + 4 * k, band_amp=.3 + .15 * k, seed=3)
    paste_px(cv, im, ox_, oy_)
    sn = spine(1.0); hx, hy = sn[0] + face * 34 * s * (1 - .85 * k), sn[1] + 16 * s
    if k < .85:
        im, ox_, oy_ = tube_img([(sn[0] * S, (sn[1] + 6 * s) * S), (hx * S, hy * S)], [30 * s * S * (1 - k), 22 * s * S * (1 - k)], base, mode, seed=5); paste_px(cv, im, ox_, oy_)
        mx = hx + face * 16 * s * (1 - k); cv.ell(mx - 6 * s, hy - 8 * s, mx + 6 * s, hy + 8 * s, (50, 30, 22, 230) if mode == 'micro' else (30, 30, 34))
        ex_, ey_ = sn[0] - face * 6 * s, sn[1] - 26 * s; cv.ell(ex_ - 5 * s, ey_ - 5 * s, ex_ + 5 * s, ey_ + 5 * s, (24, 10, 10, 220))
    if gut and mode == 'micro' and k < .8:
        r = random.Random(5); al = 1 - k / .8
        for i in range(30):
            t = r.uniform(-.85, .75); px, py = spine(t); py += r.uniform(-34, 30) * s; rr = r.uniform(5, 11) * s
            cv.ell(px - rr, py - rr, px + rr, py + rr, (255, 226, 160, int(70 * al)), (255, 240, 200, int(90 * al)), 1)
        g = [spine(t) for t in (-.7, -.3, .1, .5)]; cv.ln([(p[0], p[1] + 6 * s) for p in g], (110, 140, 60, int(90 * al)), 26 * s)
    legs(False)

@elem
def e_tardi(cv, x, y, s, a, mode='micro', walk=1.0, tun=0.0, t0=None, t1=None, tdur=1.6, tdel=0.0, face=1, phase=0.0, wake=0.0, glow_=True, col=None, **k):
    tn = tun if t0 is None else t0 + (t1 - t0) * ease((a - tdel) / tdur)
    if glow_: spr(cv, glow(300 * s, (255, 200, 120) if mode == 'micro' else (200, 220, 255), 60, 1.6), x - 300 * s, y - 300 * s)
    wk = wake * ease((a - tdel) / .6) if wake else 0
    tardi(cv, x, y, s, a, mode, walk * (1 - tn), tn, face, phase, True, wk, col)

# ======================= fondos =======================
def bg_micro(cv, lt, pan=0, **k):
    kit._grad(cv, (2, 6, 10), (6, 16, 22)); r = random.Random(3)
    for i in range(40):
        x = (r.uniform(0, 720) + lt * r.uniform(-8, 8)) % 760 - 20; y = (r.uniform(0, 1280) + lt * r.uniform(-5, 5)) % 1300; rr = r.uniform(2, 9)
        cv.ell(x - rr, y - rr, x + rr, y + rr, None, (180, 230, 220, int(r.uniform(30, 90))), 2)
    spr(cv, glow(520, (40, 120, 120), 50, 1.4), 360 - 520, 860 - 520)
    for i in range(10):
        rr = 470 + i * 26; cv.ell(360 - rr, 860 - rr, 360 + rr, 860 + rr, None, (0, 0, 0, 60 + i * 18), 28)
def bg_moss(cv, lt, pan=0, **k):
    kit._grad(cv, (6, 22, 10), (20, 50, 18)); r = random.Random(8)
    for i in range(16):
        x, y = r.uniform(-50, 770) + pan * .2, r.uniform(300, 1300); spr(cv, glow(r.uniform(80, 180), r.choice([(60, 140, 40), (120, 170, 60), (30, 90, 30)]), int(r.uniform(40, 90)), 1.2), x - 180, y - 180)
    for i in range(18):
        x0, y0 = r.uniform(-40, 760), 1320; ang = r.uniform(-.5, .5); ln_ = r.uniform(500, 900)
        pts = [(x0 + math.sin(ang) * ln_ * q + math.sin(q * 3 + i) * 20, y0 - ln_ * q) for q in np.linspace(0, 1, 8)]
        cv.ln(pts, (30, 70, 24, 180), 10)
        for j in range(14):
            px, py = along(pts, j / 14); sd = 1 if j % 2 else -1; L = 50 - j * 2
            cv.poly([(px, py), (px + sd * L * .9, py - L * .5), (px + sd * L * .2, py - L * .2)], (60 + j * 4, 120 + j * 3, 40, 200))
    for i in range(14):
        x, y, rr = r.uniform(0, 720), r.uniform(450, 1250), r.uniform(10, 30); cv.ell(x - rr, y - rr, x + rr, y + rr, (190, 230, 220, 70), (230, 255, 250, 150), 2); cv.ell(x - rr * .5, y - rr * .6, x - rr * .1, y - rr * .25, (255, 255, 255, 200))
def bg_space(cv, lt, pan=0, **k):
    kit._grad(cv, (0, 0, 4), (4, 6, 18)); r = random.Random(1)
    for i in range(160): x, y = r.uniform(0, 720), r.uniform(0, 1280); b = r.uniform(80, 255); cv.ell(x - 1.4, y - 1.4, x + 1.4, y + 1.4, (255, 255, 255, int(b)))
    cx, cy, R = 360, 2100, 1150
    spr(cv, glow(R + 120, (80, 150, 255), 120, 1.4), cx - R - 120, cy - R - 120); cv.ell(cx - R, cy - R, cx + R, cy + R, (20, 60, 140))
    for i in range(8): rr = R - i * 4; cv.ell(cx - rr, cy - rr, cx + rr, cy + rr, None, (120, 190, 255, 120 - i * 14), 4)
    spr(cv, glow(200, (255, 250, 220), 200, 1.5), 620 - 200, 380 - 200)
def bg_ice(cv, lt, pan=0, **k):
    kit._grad(cv, (8, 24, 44), (60, 110, 150)); r = random.Random(4)
    for i in range(60): x, y = (r.uniform(0, 720) + lt * 20) % 720, (r.uniform(0, 1280) + lt * 60) % 1280; cv.ell(x - 2, y - 2, x + 2, y + 2, (255, 255, 255, 160))
def bg_heat(cv, lt, pan=0, **k):
    kit._grad(cv, (30, 6, 2), (110, 30, 6)); r = random.Random(4)
    for i in range(30): x, y = r.uniform(0, 720), (r.uniform(0, 1280) - lt * 90) % 1300; spr(cv, glow(r.uniform(20, 60), (255, 140, 40), 90, 1.4), x - 60, y - 60)
def bg_deep(cv, lt, pan=0, **k):
    kit._grad(cv, (0, 20, 50), (0, 2, 8)); r = random.Random(4)
    for i in range(50): x, y = r.uniform(0, 720), (r.uniform(0, 1280) - lt * 20) % 1300; cv.ell(x - 2, y - 2, x + 2, y + 2, (160, 220, 255, 120))
kit.BG.update({'micro': bg_micro, 'moss': bg_moss, 'space': bg_space, 'ice': bg_ice, 'heat': bg_heat, 'deep': bg_deep})

# ======================= elementos de escena =======================
@elem
def e_badge(cv, x, y, s, a, text='', icon='', col=AM, **k):
    w = len(text) * 17 + 90; cv.rr(x - w / 2, y - 34, x + w / 2, y + 34, 34, (6, 10, 18, 220), col, 3)
    spr(cv, glow(60, col, 80, 1.5), x - w / 2 + 34 - 60, y - 60); cv.tx(x - w / 2 + 36, y, icon, 34, col); cv.tx(x + 22, y, text, 28, col)

@elem
def e_ruler(cv, x, y, s, a, **k):
    cv.rr(x - 300, y - 30, x + 300, y + 30, 6, (220, 210, 180), (90, 80, 60), 2)
    for i in range(61):
        h = 26 if i % 10 == 0 else (18 if i % 5 == 0 else 10); xx = x - 300 + i * 10; cv.ln([(xx, y - 30), (xx, y - 30 + h)], (40, 30, 20), 2)
    cv.tx(x - 300, y + 12, '0', 18, (40, 30, 20)); cv.tx(x - 200, y + 12, '1 mm', 18, (40, 30, 20))
    cv.ln([(x - 300, y - 40), (x - 250, y - 40)], RD, 4); cv.tx(x - 275, y - 62, '0,5 mm', 22, RD, sh=(0, 0, 0, 160))

@elem
def e_habitat(cv, x, y, s, a, kind='moss', title='', **k):
    w, h = 200 * s, 300 * s; cv.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 22, (10, 16, 24), (200, 220, 230), 3)
    if kind == 'moss':
        cv.rr(x - w / 2 + 6, y - h / 2 + 6, x + w / 2 - 6, y + h / 2 - 6, 18, (20, 60, 26))
        for i in range(9):
            bx = x - w / 2 + 20 + i * 20 * s; pts = [(bx, y + h / 2 - 10), (bx + 10 * math.sin(i), y - 20 + (i % 3) * 20)]; cv.ln(pts, (90, 170, 60), 6)
            for j in range(4): px, py = along(pts, j / 4); cv.poly([(px, py), (px + 16, py - 10), (px + 4, py - 4)], (120, 200, 80))
    elif kind == 'sea':
        cv.rr(x - w / 2 + 6, y - h / 2 + 6, x + w / 2 - 6, y + h / 2 - 6, 18, (6, 30, 70))
        for i in range(5): cv.ln([(x - w / 2 + 10, y - h / 2 + 30 + i * 18), (x + w / 2 - 10, y - h / 2 + 30 + i * 18 + 6)], (100, 170, 230, 60), 2)
        cv.poly([(x - w / 2 + 6, y + h / 2 - 6), (x - 30, y + 60), (x + 20, y + 90), (x + w / 2 - 6, y + 50), (x + w / 2 - 6, y + h / 2 - 6)], (60, 50, 40))
    else:
        cv.rr(x - w / 2 + 6, y - h / 2 + 6, x + w / 2 - 6, y + h / 2 - 6, 18, (120, 170, 210))
        cv.poly([(x - w / 2 + 6, y + 40), (x - 40, y - 40), (x, y + 10), (x + 50, y - 70), (x + w / 2 - 6, y + 30), (x + w / 2 - 6, y + h / 2 - 6), (x - w / 2 + 6, y + h / 2 - 6)], (240, 248, 255))
    tardi(cv, x, y + 70 * s, .16 * s, a, 'micro', 1.0, 0, 1, x)
    cv.tx(x, y + h / 2 + 34, title, 24, WHT, sh=(0, 0, 0, 180))

@elem
def e_meter(cv, x, y, s, a, frm=85, to=3, dur=2.0, label='AGUA', col=CY, **k):
    v = frm + (to - frm) * ease(a / dur); h = 360
    cv.rr(x - 40, y - h / 2, x + 40, y + h / 2, 20, (10, 16, 26, 220), col, 3); fh = (h - 16) * v / 100
    cv.rr(x - 32, y + h / 2 - 8 - fh, x + 32, y + h / 2 - 8, 14, col + (220,)); cv.tx(x, y - h / 2 - 40, label, 24, col); cv.tx(x, y + h / 2 + 40, f'{int(v)}%', 36, col, sh=(0, 0, 0, 180))

@elem
def e_drops(cv, x, y, s, a, dur=2.0, **k):
    r = random.Random(2)
    for i in range(10):
        px, py = x + r.uniform(-280, 280), y + r.uniform(-200, 160); rr = r.uniform(18, 40) * max(0, 1 - a / (dur * r.uniform(.6, 1)))
        if rr > 1: cv.ell(px - rr, py - rr, px + rr, py + rr, (170, 220, 255, 90), (220, 245, 255, 200), 2); cv.ell(px - rr * .5, py - rr * .6, px - rr * .1, py - rr * .25, (255, 255, 255, 220))
        else:
            for j in range(3): vy = py - (a * 60) % 120 - j * 30; cv.ell(px - 2 + j * 4, vy - 2, px + 2 + j * 4, vy + 2, (200, 230, 255, 120))

@elem
def e_vital(cv, x, y, s, a, dur=2.5, **k):
    w = 300; amp = max(0.02, 1 - ease(a / dur)); pts = []
    for i in range(161):
        t = i / 160; ph = (t * 3 - a * .9) % 1.0; v = math.exp(-((ph - .3) / .03) ** 2) - .3 * math.exp(-((ph - .36) / .03) ** 2)
        pts.append((x - w + 2 * w * t, y - v * 110 * amp * (1 if t < .98 else 1)))
    cv.rr(x - w - 20, y - 150, x + w + 20, y + 80, 16, (4, 12, 10, 200), GR, 2); cv.ln(pts, GR, 4); spr(cv, glow(18, GR, 230, 1.4), pts[-1][0] - 18, pts[-1][1] - 18)
    cv.tx(x - w + 10, y - 125, 'METABOLISMO', 22, GR, a='lm'); cv.tx(x + w - 10, y - 125, f'{max(0.01, 100 * amp ** 3):.2f}%'.replace('.', ','), 26, GR, a='rm')

@elem
def e_pause(cv, x, y, s, a, **k):
    rr = 70 * s * (1 + .04 * math.sin(a * 4)); spr(cv, glow(rr * 1.8, CY, 90, 1.5), x - rr * 1.8, y - rr * 1.8); cv.ell(x - rr, y - rr, x + rr, y + rr, None, CY, 5)
    cv.rr(x - 26 * s, y - 34 * s, x - 8 * s, y + 34 * s, 4, CY); cv.rr(x + 8 * s, y - 34 * s, x + 26 * s, y + 34 * s, 4, CY)

@elem
def e_thermo(cv, x, y, s, a, to=-272, col=ICE, dur=1.8, **k):
    v = to * ease(a / dur); h = 460; cv.rr(x - 30, y - h / 2, x + 30, y + h / 2, 30, (240, 248, 255, 60), (230, 240, 255), 3)
    cv.ell(x - 52, y + h / 2 - 40, x + 52, y + h / 2 + 64, col, (230, 240, 255), 3); fl = (h - 60) * (.15 + .85 * (abs(v) / 300 if to > 0 else 1 - abs(v) / 300))
    cv.rr(x - 16, y + h / 2 - fl, x + 16, y + h / 2, 14, col)
    cv.tx(x, y - h / 2 - 50, f'{int(v)} °C', 54, col, sh=(0, 0, 0, 200))

@elem
def e_frost(cv, x, y, s, a, **k):
    r = random.Random(7)
    for i in range(18):
        cx, cy = x + r.uniform(-320, 320), y + r.uniform(-320, 320); L = r.uniform(30, 70) * ease(a / 1.0)
        for j in range(6):
            an = j * TAU / 6 + i; ex, ey = cx + math.cos(an) * L, cy + math.sin(an) * L; cv.ln([(cx, cy), (ex, ey)], (220, 245, 255, 170), 2)
            for q in (.4, .7): mx, my = cx + math.cos(an) * L * q, cy + math.sin(an) * L * q; cv.ln([(mx, my), (mx + math.cos(an + .6) * L * .25, my + math.sin(an + .6) * L * .25)], (220, 245, 255, 140), 2)

@elem
def e_press(cv, x, y, s, a, **k):
    for i in range(12):
        an = i / 12 * TAU; d = 300 - 60 * ease((a % 1.6) / 1.6); px, py = x + math.cos(an) * d, y + math.sin(an) * d
        ex, ey = x + math.cos(an) * (d - 90), y + math.sin(an) * (d - 90); cv.ln([(px, py), (ex, ey)], (120, 200, 255, 200), 8)
        cv.poly([(ex + math.cos(an + 2.6) * 26, ey + math.sin(an + 2.6) * 26), (ex - math.cos(an) * 20, ey - math.sin(an) * 20), (ex + math.cos(an - 2.6) * 26, ey + math.sin(an - 2.6) * 26)], (120, 200, 255, 220))

@elem
def e_dnashield(cv, x, y, s, a, glass=False, **k):
    pts = []
    for i in range(24):
        yy = y + (i - 11.5) * 22; ph = a * 2.2 + i * .42; xa, xb = x + math.sin(ph) * 70, x - math.sin(ph) * 70
        cv.ln([(xa, yy), (xb, yy)], ((255, 120, 120), (120, 200, 255), (255, 210, 90), (140, 240, 150))[i % 4] + (200,), 5); pts.append((xa, yy, xb))
    for sd in (0, 2): cv.ln([(p[sd], p[1]) for p in pts], (230, 240, 255), 7)
    r = random.Random(3); cov = ease(a / 1.4)
    for i in range(int(90 * cov)):
        p = pts[r.randint(0, 23)]; px = (p[0] if r.random() < .5 else p[2]) + r.uniform(-16, 16); py = p[1] + r.uniform(-10, 10)
        spr(cv, glow(14, (255, 200, 90), 200, 1.4), px - 14, py - 14)
    if cov > .5:
        pill(cv, x, y + 330, 'PROTEÍNA ESCUDO (Dsup)', AM, 24)
        for i in range(9):
            ph = (a * .9 + i / 9) % 1.0; sx = x + (-1 if i % 2 else 1) * (360 - ph * 300); sy = y - 260 + i * 60
            if ph < .78: cv.ln([(sx, sy), (sx + (1 if i % 2 else -1) * 30, sy)], (190, 255, 120), 4); spr(cv, glow(16, (190, 255, 120), 220, 1.4), sx - 16, sy - 16)
            else: spr(cv, glow(30, (255, 255, 180), int(200 * (1 - (ph - .78) / .22)), 1.4), x + (-1 if i % 2 else 1) * 110 - 30, sy - 30)

@elem
def e_glass(cv, x, y, s, a, **k):
    k_ = ease(a / 1.8)
    for i in range(7):
        an = i / 7 * TAU + .3; cx, cy = x + math.cos(an) * 170 * (i > 0), y + math.sin(an) * 170 * (i > 0); R = 95
        pts = [(cx + math.cos(j / 6 * TAU) * R, cy + math.sin(j / 6 * TAU) * R) for j in range(6)]
        cv.poly(pts, mixc((190, 130, 90), (150, 220, 255), k_) + (200,)); cv.ln(pts + [pts[0]], mixc((120, 70, 50), (230, 250, 255), k_), 4)
        cv.ell(cx - 26, cy - 22, cx + 26, cy + 22, mixc((120, 60, 80), (200, 240, 255), k_) + (220,))
        if k_ > .3:
            cv.ln([(cx - 60, cy - 40), (cx + 10, cy - 70)], (255, 255, 255, int(200 * k_)), 4); cv.ln([(cx - 50, cy + 10), (cx - 20, cy - 10)], (255, 255, 255, int(150 * k_)), 3)
    sx = x - 400 + (a * 300) % 800; cv.poly([(sx, y - 300), (sx + 60, y - 300), (sx - 40, y + 300), (sx - 100, y + 300)], (255, 255, 255, int(50 * k_)))

@elem
def e_capsule(cv, x, y, s, a, **k):
    cv.rr(x - 130, y - 80, x + 130, y + 80, 60, (190, 196, 204), (90, 96, 110), 4); cv.rr(x - 150, y - 26, x - 120, y + 26, 6, (120, 126, 140))
    for side in (-1, 1): cv.rr(x - 120 + side * 0, y + side * 100 - 22, x + 120, y + side * 100 + 22, 6, (40, 70, 150), (150, 180, 255), 2)
    for i in range(4): cv.ell(x - 80 + i * 50 - 16, y - 16, x - 80 + i * 50 + 16, y + 16, (60, 40, 30), (255, 200, 120), 2)
    cv.tx(x, y - 50, 'FOTON-M3', 20, (40, 40, 60)); spr(cv, glow(200, (255, 255, 230), 40, 1.5), x - 200, y - 200)

@elem
def e_eggs(cv, x, y, s, a, **k):
    r = random.Random(5)
    for i in range(7):
        sc = ease((a - i * .15) / .4)
        if sc <= 0: continue
        px, py = x + r.uniform(-90, 90), y + r.uniform(-60, 60); R = 30 * sc
        put(cv, blob(2 * R * S, 2 * R * S, (230, 210, 170)), px, py)
        for j in range(12): an = j / 12 * TAU; cv.ell(px + math.cos(an) * R - 4, py + math.sin(an) * R - 4, px + math.cos(an) * R + 4, py + math.sin(an) * R + 4, (210, 180, 130))

@elem
def e_iceblock(cv, x, y, s, a, melt=None, **k):
    m = 0 if melt is None else ease((a - melt) / 1.2); w, h = 300 * (1 - .3 * m), 300 * (1 - .5 * m)
    cv.rr(x - w, y - h, x + w, y + h, 30, (170, 220, 250, int(150 * (1 - m))), (230, 250, 255, int(220 * (1 - m))), 4)
    for i in range(6): cv.ln([(x - w + 30 + i * 40, y - h + 20), (x - w + 60 + i * 50, y + h - 40)], (255, 255, 255, int(70 * (1 - m))), 3)

@elem
def e_dropfall(cv, x, y, s, a, **k):
    yy = y - 420 + min(a, .8) / .8 * 380
    if a < .8: cv.poly([(x, yy - 40), (x + 22, yy), (x, yy + 22), (x - 22, yy)], (150, 210, 255, 220)); cv.ell(x - 22, yy - 20, x + 22, yy + 24, (150, 210, 255, 220))
    else:
        rr = (a - .8) * 400; cv.ell(x - rr, y - rr * .3 - 40, x + rr, y + rr * .3 - 40, None, (180, 230, 255, int(max(0, 200 - rr))), 4)

@elem
def e_years(cv, x, y, s, a, to=30, dur=1.8, **k):
    v = int(to * ease(a / dur)); kit.plate(cv, x - 200, y - 70, x + 200, y + 70, ICE) if hasattr(kit, 'plate') else None
    cv.tx(x, y - 30, 'CONGELADOS', 22, ICE); cv.tx(x, y + 18, f'{v} AÑOS', 52, ICE, sh=(0, 0, 0, 180))

def T(x, y, s, **kw): return I('tardi', x, y, s, pop=0, **kw)
SEG = [
# 0 gancho
[Sh('micro', [T(360, 860, .82, mv=[(0, 320, 870), (6, 420, 850)]), I('chip', 360, 470, text='MEDIO MILÍMETRO', col=AM, t='milímetro')], (), DEEP, punch=.1),
 Sh('micro', [T(360, 880, .95, walk=.6), I('badge', 360, 560, text='VACÍO DEL ESPACIO', icon='☄', col=CY, t='espacio'), I('badge', 360, 1150, text='-272 °C', icon='❄', col=ICE, t='frío'),
              I('badge', 360, 1240, text='×1000 RADIACIÓN', icon='☢', col=GR, t='radiación')], (), PUSH, tr='slam', kick=6, at='espacio')],
# 1 qué es
[Sh('micro', [T(360, 860, 1.2, mode='sem', walk=.8, glow_=True), I('label', 360, 330, text='TARDÍGRADO · "OSO DE AGUA"', col=AM, t=0.1), I('chip', 360, 1180, text='8 PATAS CON GARRAS', col=CY, t='ocho')], (), PUSH, tr='zoom', punch=.12),
 Sh('micro', [I('habitat', 140, 860, 1.0, kind='moss', title='MUSGO', t=0.0), I('habitat', 360, 860, 1.0, kind='sea', title='FONDO DEL MAR', t='mar'), I('habitat', 580, 860, 1.0, kind='ice', title='ANTÁRTIDA', t='antártida'),
               I('label', 360, 330, text='VIVE EN TODAS PARTES', col=GR, t=0.1)], (), FLAT, tr='whip', at='musgo')],
# 2 se seca → barrilito
[Sh('moss', [T(360, 880, .9, walk=.7), I('drops', 360, 860, 1.0, dur=3.0), I('meter', 640, 860, 1.0, frm=85, to=40, dur=3.0), I('label', 360, 330, text='CUANDO EL AGUA DESAPARECE', col=CY, t=0.05)], (), PUSH),
 Sh('moss', [T(340, 880, 1.0, t0=0.0, t1=1.0, tdur=2.0, walk=.7), I('meter', 640, 860, 1.0, frm=40, to=3, dur=2.0), I('chip', 340, 1180, text='"BARRILITO" (TUN)', col=AM, t='barrilito')], (), PUSH, tr='zoom', kick=3, at='encoge')],
# 3 pausa
[Sh('micro', [T(360, 800, 1.1, tun=1.0, walk=0), I('vital', 360, 1130, 1.0, dur=3.0), I('label', 360, 330, text='CRIPTOBIOSIS', col=CY, t=0.05)], (), PUSH),
 Sh('micro', [T(360, 860, 1.25, tun=1.0, walk=0, glow_=False), I('pause', 360, 860, 1.5, t=0.1), I('stamp', 360, 1180, text='SOLO EN PAUSA', size=46, col=CY, t='pausa')], (), PULL, tr='slam', kick=5, at='muerto')],
# 4 extremos
[Sh('ice', [T(470, 900, .8, tun=1.0, walk=0, col=(170, 200, 220)), I('frost', 470, 900, 1.0), I('thermo', 150, 880, 1.0, to=-272, col=ICE)], (), PUSH, punch=.1),
 Sh('heat', [T(470, 900, .8, tun=1.0, walk=0), I('thermo', 150, 880, 1.0, to=150, col=(255, 140, 60)), I('chip', 360, 1210, text='POR UNOS MINUTOS', col=AM, t='minutos')], ('embers',), PUSH, tr='whip', shake=1.5, at='ciento'),
 Sh('deep', [T(360, 880, .85, tun=1.0, walk=0), I('press', 360, 880, 1.0), I('big', 360, 490, text='×6', col=CY, size=90, t=0.1), I('chip', 360, 1210, text='LA PRESIÓN DEL FONDO DEL OCÉANO', col=CY, t='océano')], (), PUSH, tr='whip', kick=4, at='presión')],
# 5 ADN
[Sh('micro', [I('dnashield', 360, 860, 1.0, pop=0), I('label', 360, 330, text='¿Y SU ADN?', col=AM, t=0.05)], (), PUSH, punch=.1),
 Sh('micro', [I('glass', 360, 860, 1.0, pop=0), I('chip', 360, 1180, text='CÉLULAS COMO VIDRIO', col=CY, t='vidrio')], ('sparkle',), PUSH, tr='zoom', at='otras')],
# 6 espacio
[Sh('space', [I('capsule', 360, 780, 1.0, bob=(10, 1.2)), I('label', 360, 330, text='2007 · AL ESPACIO', col=AM, t=0.05), I('chip', 360, 1000, text='EXPUESTOS AL VACÍO', col=CY, t='vacío')], (), PUSH),
 Sh('micro', [T(330, 860, 1.0, t0=1.0, t1=0.0, tdur=1.4, wake=1.0, walk=1.0), I('eggs', 560, 1060, 1.0, t='huevos'), I('stamp', 360, 1160, text='¡REVIVIERON!', size=46, col=GR, t='revivieron')], (), PULL, tr='slam', kick=5, at='revivieron')],
# 7 Antártida, 30 años
[Sh('ice', [I('iceblock', 360, 860, 1.0, pop=0), T(360, 860, .7, tun=1.0, walk=0, glow_=False, col=(170, 200, 220)), I('years', 360, 490, 1.0, to=30, t=0.3)], (), PUSH),
 Sh('micro', [I('dropfall', 360, 860, 1.0, pop=0), T(360, 870, .95, t0=1.0, t1=0.0, tdur=1.3, tdel=.9, wake=1.0, walk=1.0)], (), PUSH, tr='zoom', at='volvieron')],
# 8 cierre
[Sh('moss', [T(250, 980, .5, phase=1.0, mv=[(0, 200, 990), (5, 300, 960)]), T(520, 800, .4, face=-1, phase=2.0, mv=[(0, 560, 800), (5, 470, 790)]), T(470, 1150, .35, phase=3.0),
             I('big', 360, 490, text='CASI INDESTRUCTIBLES', col=AM, size=50, t='indestructibles')], (), PULL)],
]

if __name__ == '__main__': run(SEG, KEYS)
