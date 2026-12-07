# Material de oro: paleta metálica, sólidos 3D texturizados (lingotes, cubo), monedas con relieve iluminado.
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
SS = 2
STOPS = np.array([[0, 46, 24, 2], [.22, 130, 80, 14], [.45, 206, 150, 44], [.62, 246, 196, 88], [.78, 255, 228, 150], [.9, 255, 246, 206], [1.0, 255, 255, 245]], np.float32)
SILVER = np.array([[0, 30, 32, 36], [.3, 110, 114, 120], [.55, 180, 184, 190], [.75, 220, 224, 228], [1.0, 255, 255, 255]], np.float32)
IRON = np.array([[0, 20, 20, 22], [.4, 70, 72, 76], [.7, 120, 122, 126], [1.0, 190, 192, 196]], np.float32)
def pal(v, stops=STOPS):
    v = np.clip(v, 0, 1); out = np.zeros(v.shape + (3,), np.float32)
    for c in range(3): out[..., c] = np.interp(v, stops[:, 0], stops[:, c + 1])
    return out
def fbm(w, h, seed, octs):
    rng = np.random.default_rng(seed); acc = np.zeros((h, w), np.float32); tot = 0
    for gw, gh, amp in octs:
        g = rng.random((gh, gw)).astype(np.float32)
        acc += np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255 * amp; tot += amp
    acc /= tot; return (acc - acc.min()) / (acc.max() - acc.min() + 1e-6)
def persp_coeffs(dst, src):
    A = []; B = []
    for (x, y), (X, Y) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -X * x, -X * y]); B.append(X); A.append([0, 0, 0, x, y, 1, -Y * x, -Y * y]); B.append(Y)
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()
def warp_to(cv, tex, quad, alpha=255):
    """Pega `tex` (PIL RGB/RGBA) en el cuadrilátero `quad` (coords de lienzo TL,TR,BR,BL)."""
    P = [cv.P(*p) for p in quad]; xs = [p[0] for p in P]; ys = [p[1] for p in P]
    x0, y0 = int(math.floor(min(xs))) - 1, int(math.floor(min(ys))) - 1; x1, y1 = int(math.ceil(max(xs))) + 2, int(math.ceil(max(ys))) + 2
    W_, H_ = cv.im.size
    if x1 <= 0 or y1 <= 0 or x0 >= W_ or y0 >= H_ or x1 - x0 < 2 or y1 - y0 < 2: return
    w, h = tex.size
    try: c = persp_coeffs([(px - x0, py - y0) for px, py in P], [(0, 0), (w, 0), (w, h), (0, h)])
    except np.linalg.LinAlgError: return
    out = tex.convert('RGB').transform((x1 - x0, y1 - y0), Image.PERSPECTIVE, c, Image.BICUBIC)
    mk = Image.new('L', (x1 - x0, y1 - y0)); ImageDraw.Draw(mk).polygon([(px - x0, py - y0) for px, py in P], fill=alpha)
    if tex.mode == 'RGBA':
        am = tex.split()[3].transform((x1 - x0, y1 - y0), Image.PERSPECTIVE, c, Image.BILINEAR); mk = Image.fromarray((np.asarray(mk, np.float32) * np.asarray(am, np.float32) / 255).astype(np.uint8))
    cv.im.paste(out, (x0, y0), mk); cv.d = ImageDraw.Draw(cv.im, 'RGBA')

# ---------- texturas base (mapas de valor) ----------
_TX = {}
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def brushed(w, h, seed=1):
    k = ('br', w, h, seed)
    if k not in _TX:
        n1 = fbm(w, h, seed, ((2, 40, 1), (3, 120, .6), (6, 260, .3)))   # vetas horizontales finas
        n2 = fbm(w, h, seed + 7, ((3, 3, 1), (8, 6, .5)))
        _TX[k] = (n1 - .5) * .10 + (n2 - .5) * .14
    return _TX[k]
def engraved(w, h, lines, seed=1):
    """Mapa de valor con texto estampado (bajorrelieve con bisel iluminado)."""
    k = ('en', w, h, tuple(lines), seed)
    if k not in _TX:
        m = Image.new('L', (w, h)); d = ImageDraw.Draw(m)
        for txt, yy, sz in lines: d.text((w / 2, h * yy), txt, font=ImageFont.truetype(FB, int(sz)), fill=255, anchor='mm')
        d.rounded_rectangle([w * .06, h * .1, w * .94, h * .9], radius=h * .08, outline=255, width=max(2, int(h * .02)))
        hm = np.asarray(m.filter(ImageFilter.GaussianBlur(1.6)), np.float32) / 255
        gy, gx = np.gradient(hm); bev = (-gx * .7 - gy * .9) * 3.2
        _TX[k] = brushed(w, h, seed) - hm * .16 + bev
    return _TX[k]
def face_img(base, b, sweep=None, sweep_w=.09, stops=STOPS, extra=None):
    h, w = base.shape; v = base + b
    if sweep is not None:
        yy, xx = np.mgrid[:h, :w].astype(np.float32); t = (xx / w + yy / h * .55) / 1.55
        v = v + np.exp(-((t - sweep) / sweep_w) ** 2) * .55
    if extra is not None: v = v + extra
    return Image.fromarray(np.clip(pal(v, stops), 0, 255).astype(np.uint8))

# ---------- sólidos ----------
LIGHT = np.array((-.45, -.55, .85)); LIGHT = LIGHT / np.linalg.norm(LIGHT)
def project(V, x, y, s, yaw, pitch):
    c, si = math.cos(yaw), math.sin(yaw); out = []; R = []
    for X, Y, Z in V:
        Xr, Yr = X * c - Y * si, X * si + Y * c; R.append((Xr, Yr, Z))
        out.append((x + Xr * s, y - (Z * math.cos(pitch) + Yr * math.sin(pitch)) * s))
    return out, R
def solid(cv, V, faces, x, y, s, yaw, pitch, texfn, sweep=None, edge=True, stops=STOPS, amb=.18, kd=.62):
    P, R = project(V, x, y, s, yaw, pitch); d = np.array((0, math.cos(pitch), -math.sin(pitch)))
    Hh = LIGHT - d; Hh = Hh / np.linalg.norm(Hh); drawn = []
    for name, idx in faces:
        a, b_, c_, dd = [np.array(R[i]) for i in idx]
        n = np.cross(dd - a, b_ - a); n = n / (np.linalg.norm(n) + 1e-9)
        if n @ d >= -1e-4: continue
        lam = max(0, n @ LIGHT); spec = max(0, n @ Hh) ** 24 * .45
        b = amb + kd * lam + spec - .2
        img = face_img(texfn(name), b, sweep if name in ('top', 'front', 'right', 'left', 'back') else None, stops=stops)
        warp_to(cv, img, [P[i] for i in idx]); drawn.append((name, idx))
    if edge:
        for name, idx in drawn:
            q = [P[i] for i in idx]
            cv.ln(q + [q[0]], (60, 34, 6, 160) if stops is STOPS else (20, 20, 24, 160), 1.2)
            if name == 'top': cv.ln([q[3], q[0], q[1], q[2]], (255, 246, 210, 170) if stops is STOPS else (240, 240, 245, 150), 1.6)
    return P
def frustum(l0, w0, l1, w1, h):
    return [(-l0 / 2, -w0 / 2, 0), (l0 / 2, -w0 / 2, 0), (l0 / 2, w0 / 2, 0), (-l0 / 2, w0 / 2, 0), (-l1 / 2, -w1 / 2, h), (l1 / 2, -w1 / 2, h), (l1 / 2, w1 / 2, h), (-l1 / 2, w1 / 2, h)]
FACES = [('front', (4, 5, 1, 0)), ('right', (5, 6, 2, 1)), ('back', (6, 7, 3, 2)), ('left', (7, 4, 0, 3)), ('top', (7, 6, 5, 4))]
INGOT = frustum(1.0, .52, .84, .38, .2)
def ingot(cv, x, y, s, yaw=0.3, pitch=.55, sweep=None, stamp=('FINE GOLD', '999.9', '1 kg'), stops=STOPS, shadow=True, tex_seed=1):
    if shadow:
        Pb, _ = project([(-.55, -.3, 0), (.55, -.3, 0), (.55, .3, 0), (-.55, .3, 0)], x, y, s, yaw, pitch)
        sh = Image.new('L', (cv.im.width // 4, cv.im.height // 4)); ImageDraw.Draw(sh).polygon([(cv.P(px, py)[0] / 4, cv.P(px, py)[1] / 4 + 3) for px, py in Pb], fill=170)
        cv.im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(max(2, s * .03))).resize(cv.im.size)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    def tex(name):
        if name == 'top' and stamp: return engraved(420, 190, [(stamp[0], .3, 40), (stamp[1], .58, 54), (stamp[2], .82, 26)], tex_seed)
        return brushed(320, 80, tex_seed + hash(name) % 7)
    return solid(cv, INGOT, FACES, x, y, s, yaw, pitch, tex, sweep, stops=stops)
CUBE = frustum(1, 1, 1, 1, 1)
def cube(cv, x, y, s, yaw=.6, pitch=.32, sweep=None):
    return solid(cv, CUBE, FACES, x, y, s, yaw, pitch, lambda n: brushed(256, 256, 3 + hash(n) % 5) * 1.4, sweep, amb=.24, kd=.6)

# ---------- monedas con relieve ----------
_CN = {}
def coin_img(kind='roman', size=360, worn=0.0):
    k = (kind, size, worn)
    if k in _CN: return _CN[k]
    S2 = size; c = S2 / 2; yy, xx = np.mgrid[:S2, :S2].astype(np.float32); r = np.hypot(xx - c, yy - c) / c
    disc = (r < .985).astype(np.float32)
    m = Image.new('L', (S2, S2)); d = ImageDraw.Draw(m)
    def P(u, v): return (c + u * c, c + v * c)
    if kind == 'roman':   # perfil de emperador con corona de laurel
        prof = [(-.05, -.62), (.18, -.6), (.32, -.45), (.36, -.25), (.42, -.12), (.36, -.06), (.38, .02), (.33, .08), (.34, .16), (.26, .26), (.12, .3), (.1, .48), (-.28, .5), (-.36, .2), (-.42, -.1), (-.38, -.42)]
        d.polygon([P(*p) for p in prof], fill=200)
        for i in range(9): t = i / 8; a_ = -2.7 + t * 2.0; d.ellipse([*P(math.cos(a_) * .44 - .07, math.sin(a_) * .44 - .04), *P(math.cos(a_) * .44 + .07, math.sin(a_) * .44 + .04)], fill=255)
        d.ellipse([*P(-.18, -.2), *P(-.02, -.02)], fill=150); d.line([P(.2, -.35), P(.3, -.36)], fill=120, width=max(2, S2 // 90))
        f = ImageFont.truetype(FB, int(S2 * .085))
        for i, ch in enumerate('CAESAR AVGVSTVS'):
            a_ = math.radians(200 + i * 10.5); tx, ty = P(math.cos(a_) * .74, math.sin(a_) * .74)
            L = Image.new('L', (int(S2 * .12), int(S2 * .12))); ImageDraw.Draw(L).text((L.width / 2, L.height / 2), ch, font=f, fill=220, anchor='mm')
            L = L.rotate(-math.degrees(a_) - 90, resample=Image.BICUBIC); m.paste(255, (int(tx - L.width / 2), int(ty - L.height / 2)), L)
    elif kind == 'lion':   # Lidia: cabeza de león
        d.ellipse([*P(-.42, -.36), *P(.3, .3)], fill=150)
        for i in range(14): a_ = i / 14 * 2 * math.pi; d.polygon([P(math.cos(a_) * .3 - .06, math.sin(a_) * .3 - .03), P(math.cos(a_) * .58 - .06, math.sin(a_) * .58 - .03), P(math.cos(a_ + .25) * .3 - .06, math.sin(a_ + .25) * .3 - .03)], fill=210)
        d.polygon([P(.2, -.1), P(.6, .0), P(.58, .18), P(.2, .22)], fill=230); d.ellipse([*P(.1, -.16), *P(.2, -.06)], fill=90)
        d.polygon([P(.3, .12), P(.58, .16), P(.4, .24)], fill=60)
    else:   # moderna
        f = ImageFont.truetype(FB, int(S2 * .22)); d.text(P(0, -.08), 'Au', font=f, fill=255, anchor='mm')
        d.text(P(0, .25), '999.9', font=ImageFont.truetype(FB, int(S2 * .1)), fill=255, anchor='mm')
    hm = np.asarray(m.filter(ImageFilter.GaussianBlur(S2 / 150)), np.float32) / 255 * .8
    rim = np.clip((r - .86) / .03, 0, 1) * np.clip((.985 - r) / .02, 0, 1)
    beads = ((np.abs(r - .82) < .018) & (np.cos(np.arctan2(yy - c, xx - c) * 60) > .3)).astype(np.float32) * .6
    h = hm + rim * 1.0 + beads
    h = np.asarray(Image.fromarray((np.clip(h, 0, 2) * 120).astype(np.uint8)).filter(ImageFilter.GaussianBlur(S2 / 260)), np.float32) / 120
    gy, gx = np.gradient(h * S2 / 30)
    nrm = np.stack([-gx, -gy, np.ones_like(gx)], -1); nrm /= np.linalg.norm(nrm, axis=-1, keepdims=True)
    L = np.array((-.5, -.6, .62)); L /= np.linalg.norm(L)
    lam = nrm @ L; hv = L + np.array((0, 0, 1)); hv /= np.linalg.norm(hv); spec = np.clip(nrm @ hv, 0, 1) ** 30
    env = .12 * np.cos((xx - yy) / S2 * 6)   # reflejo ambiental
    v = .14 + lam * .62 + spec * .5 + env + fbm(S2, S2, 5, ((6, 6, 1), (20, 20, .4))) * .08 - worn * fbm(S2, S2, 9, ((8, 8, 1), (30, 30, .5))) * .3
    rgb = pal(v)
    a = np.clip((.985 - r) * c * 1.2, 0, 1) * 255
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8), 'RGBA'); _CN[k] = im; return im
_CR = {}
def coin(cv, x, y, R, kind='roman', tilt=1.0, spin=1.0, thick=.09, alpha=255, rot=0.0):
    """Moneda: R radio en px; tilt = aplastamiento vertical (1 = de frente); spin = escala horizontal."""
    w, h = max(2, abs(spin) * 2 * R), max(2, tilt * 2 * R)
    th = R * thick * math.sqrt(max(0, 1 - tilt * tilt)) + R * thick * .25 * (1 - abs(spin))
    if th > .5:   # canto
        for i in range(int(th) + 1, 0, -1):
            k = i / (th + 1); col = (int(120 + 60 * k), int(76 + 40 * k), 14)
            cv.ell(x - w / 2, y - h / 2 + i, x + w / 2, y + h / 2 + i, col + (alpha,))
    key = (kind, int(w * SS), int(h * SS), int(rot))
    if key not in _CR:
        if len(_CR) > 600: _CR.clear()
        im = coin_img(kind, 360)
        if rot: im = im.rotate(rot, resample=Image.BICUBIC)
        _CR[key] = im.resize((int(w * SS), int(h * SS)), Image.LANCZOS)
    im = _CR[key]; px, py = cv.P(x - w / 2, y - h / 2)
    if alpha < 255: im = im.copy(); im.putalpha(im.split()[3].point(lambda v: v * alpha // 255))
    cv.im.paste(im.convert('RGB'), (int(px), int(py)), im.split()[3]); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
