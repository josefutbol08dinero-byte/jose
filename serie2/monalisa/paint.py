# Pinturas procedurales: La Gioconda (sfumato, barniz, craquelado) y cuadros "de maestros" para las paredes.
import math, random, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

def fbm(w, h, seed, octs):
    rng = np.random.default_rng(seed); acc = np.zeros((h, w), np.float32); tot = 0
    for gw, gh, amp in octs:
        g = rng.random((gh, gw)).astype(np.float32)
        acc += np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255 * amp; tot += amp
    acc /= tot; return (acc - acc.min()) / (acc.max() - acc.min() + 1e-6)
def ridge1(n, seed, octs):
    rng = np.random.default_rng(seed); acc = np.zeros(n, np.float32); tot = 0
    for k, amp in octs:
        g = rng.random(k + 3); xs = np.linspace(0, k, n); acc += np.interp(xs, np.arange(k + 3), g) * amp; tot += amp
    return acc / tot
def lerpc(a, b, t): return np.array(a, np.float32) * (1 - t) + np.array(b, np.float32) * t

_ML = {}
def mona_img(W=420, H=610):
    key = (W, H)
    if key in _ML: return _ML[key]
    cache = f'/tmp/claude-0/s/975350103828/scratchpad/mona_{W}x{H}.png'
    if os.path.exists(cache):
        _ML[key] = Image.open(cache).convert('RGB'); return _ML[key]
    Y = np.linspace(0, 1, H)[:, None]; X = np.linspace(0, 1, W)[None, :]
    # ---- cielo y paisaje brumoso ----
    sky = lerpc((128, 150, 128), (196, 196, 150), np.clip(Y / .42, 0, 1)[..., None])
    img = np.broadcast_to(sky, (H, W, 3)).copy()
    n = fbm(W, H, 3, ((4, 6, 1), (10, 14, .5), (24, 36, .25), (60, 90, .12)))
    xs = np.arange(W)
    def band(ytop, col_top, col_bot, fog):
        nonlocal img
        yy = np.arange(H)[:, None]; m = (yy >= ytop[None, :]).astype(np.float32)
        d = np.clip((yy - ytop[None, :]) / (H * .25), 0, 1)
        c = lerpc(col_top, col_bot, d[..., None]) * (.86 + .28 * n[..., None])
        c = c * (1 - fog) + np.array((190, 196, 160), np.float32) * fog
        img = img * (1 - m[..., None]) + c * m[..., None]
    # montañas lejanas (horizonte izq más bajo que der, como el original)
    r1 = ridge1(W, 5, ((3, 1), (7, .5), (16, .25), (40, .1)))
    tilt = np.linspace(.36, .27, W)
    band((tilt + (r1 - .5) * .16) * H, (84, 112, 108), (130, 146, 118), .18)
    r2 = ridge1(W, 9, ((4, 1), (9, .5), (22, .2)))
    band((np.linspace(.48, .43, W) + (r2 - .5) * .12) * H, (86, 100, 70), (120, 108, 60), .1)
    # lago claro a la izquierda
    yy = np.arange(H)[:, None]; lake = np.exp(-(((xs[None, :] / W - .16) / .12) ** 2) - (((yy / H - .42) / .025) ** 2))
    img += lake[..., None] * np.array((60, 60, 40), np.float32)
    r3 = ridge1(W, 13, ((3, 1), (8, .4)))
    band((np.linspace(.58, .55, W) + (r3 - .5) * .07) * H, (110, 96, 54), (60, 48, 24), .05)
    # camino serpenteante (izq) y puente (der)
    lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay)
    pts = [(W * (.16 + .08 * math.sin(t * 7)), H * (.50 + t * .18)) for t in np.linspace(0, 1, 30)]
    d.line(pts, fill=(196, 160, 96, 150), width=int(W * .018), joint='curve')
    bx, by = W * .80, H * .555
    d.rectangle([bx - W * .07, by - 6, bx + W * .07, by], fill=(150, 120, 80, 200))
    for i in range(4): ax = bx - W * .06 + i * W * .04; d.ellipse([ax - 6, by - 2, ax + 6, by + 10], fill=(70, 60, 40, 200))
    img = img * (1 - np.asarray(lay, np.float32)[..., 3:] / 255) + np.asarray(lay, np.float32)[..., :3] * np.asarray(lay, np.float32)[..., 3:] / 255
    img = np.asarray(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), 'RGB').filter(ImageFilter.GaussianBlur(2.0)), np.float32).copy()
    # ---- figura con modelado volumétrico (luz desde arriba-izquierda) ----
    U = (np.arange(W, dtype=np.float32)[None, :] / W - .5) + np.zeros((H, 1), np.float32); V = np.arange(H, dtype=np.float32)[:, None] / H + np.zeros((1, W), np.float32)
    L = np.array((-.5, -.45, .74)); L = L / np.linalg.norm(L)
    def soft(m, r=1.5): return np.asarray(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
    def ell(cx, cy, rx, ry, ang=0.0, chin=0.0):
        c, s = math.cos(ang), math.sin(ang); du, dv = U - cx, (V - cy) * H / W
        x = (du * c + dv * s) / rx; y = (-du * s + dv * c) / (ry * H / W)
        x = x / (1 - chin * np.clip(y, 0, 1))
        r2 = x * x + y * y; m = (r2 < 1).astype(np.float32); z = np.sqrt(np.clip(1 - r2, 0, 1))
        sh = np.clip(-L[0] * -x * 0 + (L[0] * x + L[1] * y + L[2] * z), 0, 1)
        return m, sh, x, y
    def put(m, col, a=1.0):
        nonlocal img
        m = m[..., None] * a; img = img * (1 - m) + col * m
    def poly_mask(pts, blur=1.2):
        im = Image.new('L', (W * 2, H * 2)); ImageDraw.Draw(im).polygon([((u + .5) * W * 2, v * H * 2) for u, v in pts], fill=255)
        return np.asarray(im.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur)), np.float32) / 255
    def smooth(pts, n=8):   # Catmull-Rom cerrado
        out = []; k = len(pts)
        for i in range(k):
            p0, p1, p2, p3 = [np.array(pts[(i + j) % k]) for j in (-1, 0, 1, 2)]
            for t in np.linspace(0, 1, n, endpoint=False):
                out.append(tuple(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)))
        return out
    nz = fbm(W, H, 31, ((6, 9, 1), (16, 24, .5), (40, 60, .25)))
    # pelo trasero
    hair_b = poly_mask(smooth([(-.13, .14), (-.08, .095), (0, .085), (.08, .095), (.13, .14), (.15, .25), (.17, .36), (.20, .44), (.12, .45), (.09, .34), (-.09, .34), (-.12, .45), (-.20, .44), (-.17, .36), (-.15, .25)]), 1.5)
    strands = .5 + .5 * np.sin(U * 120 + np.sin(V * 26 + U * 8) * 4 + nz * 5)
    put(hair_b, lerpc((30, 20, 10), (76, 54, 30), (strands * .6 + nz * .4)[..., None]))
    # vestido (pirámide) con hombro izquierdo iluminado
    dress = poly_mask(smooth([(-.06, .37), (.06, .37), (.19, .41), (.31, .48), (.40, .62), (.47, .80), (.52, 1.02), (-.52, 1.02), (-.47, .80), (-.41, .62), (-.32, .48), (-.19, .41)], 6), 1.2)
    lit = np.clip(1 - np.hypot((U + .25) / .25, (V - .50) / .14), 0, 1) ** 1.5
    folds = .5 + .5 * np.sin(U * 70 + V * 30 + nz * 6)
    put(dress, lerpc((22, 20, 10), (78, 70, 40), np.clip(lit * .8 + folds * .15 + nz * .1, 0, 1)[..., None]))
    # escote (pecho) — elipsoide
    m, sh, x, y = ell(0, .44, .16, .085)
    neck_cut = poly_mask(smooth([(-.16, .43), (-.08, .39), (0, .385), (.08, .39), (.16, .435), (.13, .50), (0, .535), (-.13, .50)], 6), 1.0)
    put(neck_cut, lerpc((132, 90, 46), (238, 204, 146), (sh ** .8)[..., None]))
    # bordado del escote
    hem = Image.new('L', (W, H)); dd = ImageDraw.Draw(hem); pts = [((u + .5) * W, v * H) for u, v in [(-.16, .435), (-.13, .50), (0, .535), (.13, .50), (.16, .435)]]
    dd.line(pts, fill=255, width=3); hm = soft(np.asarray(hem, np.float32) / 255, .6)
    put(hm, np.array((70, 52, 24), np.float32), .9)
    # cuello — cilindro
    m, sh, x, y = ell(0, .37, .052, .06)
    nk = poly_mask(smooth([(-.062, .31), (.062, .31), (.075, .41), (0, .43), (-.075, .41)], 6), 1.6)
    put(nk, lerpc((120, 80, 40), (220, 180, 120), np.clip(.5 - (U / .06) * .45, 0, 1)[..., None] * np.clip((V - .30) / .06, .3, 1)[..., None]))
    # mangas plisadas (ocre dorado)
    for pts, ang in (([(-.47, .72), (-.36, .64), (-.18, .66), (.0, .74), (.10, .81), (.08, .90), (-.12, .93), (-.36, .89), (-.50, .84)], .35),
                     ([(.16, .64), (.33, .63), (.43, .72), (.38, .84), (.26, .88), (.12, .86), (.08, .76)], -.9)):
        sm = poly_mask(smooth(pts, 6), 1.0)
        pleat = .5 + .5 * np.sin((U * math.cos(ang) + V * math.sin(ang)) * 110 + nz * 9)
        lt = np.clip(.35 + .55 * (1 - (V - .62) / .3) - (U + .5) * .0, 0, 1)
        put(sm, lerpc((60, 40, 14), (176, 130, 62), np.clip(pleat * .32 + lt * .55 + nz * .13, 0, 1)[..., None]))
    # manos (derecha sobre izquierda)
    for cx_, cy_, rx_, ry_, an in ((.05, .865, .075, .036, -.2), (.17, .858, .075, .036, .1)):
        m, sh, x, y = ell(cx_, cy_, rx_, ry_, an)
        put(soft(m, 1.0), lerpc((140, 96, 50), (240, 206, 150), (sh ** .9)[..., None]))
    for i in range(4):   # dedos de la mano derecha (arriba), apuntando a la izquierda
        m, sh, x, y = ell(.07 - i * .006, .84 + i * .014, .062, .011, .25 + i * .05)
        put(soft(m, 1.3), lerpc((196, 150, 92), (240, 206, 150), (sh ** .6)[..., None]), .8)
    for i in range(3):
        m, sh, x, y = ell(.25 + i * .01, .875 + i * .013, .05, .011, -.6)
        put(soft(m, 1.3), lerpc((180, 136, 84), (226, 190, 136), (sh ** .6)[..., None]), .8)
    # cara — elipsoide con barbilla
    m, sh, x, y = ell(0, .245, .132, .118, -.04, chin=.2)
    face_col = lerpc((128, 84, 42), (242, 210, 154), (np.clip(sh, 0, 1) ** .75)[..., None])
    put(soft(m, 1.0), face_col)
    # pelo delantero con raya al medio cayendo a los lados
    hf = poly_mask(smooth([(-.135, .25), (-.125, .17), (-.08, .135), (-.01, .128), (0, .145), (.01, .128), (.08, .135), (.125, .17), (.135, .25), (.15, .34), (.135, .36), (.11, .24), (.07, .155), (0, .15), (-.07, .155), (-.11, .24), (-.135, .36), (-.15, .34)], 5), 1.0)
    put(hf, lerpc((28, 18, 8), (92, 66, 36), (strands * .6 + nz * .4)[..., None]))
    # velo
    vl = Image.new('L', (W, H)); dd = ImageDraw.Draw(vl); dd.arc([(.5 - .15) * W, .07 * H, (.5 + .15) * W, .30 * H], 195, 345, fill=255, width=2)
    put(soft(np.asarray(vl, np.float32) / 255, 1.2), np.array((20, 16, 10), np.float32), .25)
    # rasgos (sfumato)
    S = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(S)
    def Pp(u, v): return ((u + .5) * W, v * H)
    for ex in (-.048, .050):
        d.ellipse([*Pp(ex - .036, .224), *Pp(ex + .034, .256)], fill=(130, 84, 40, 90))
        d.ellipse([*Pp(ex - .022, .233), *Pp(ex + .022, .249)], fill=(70, 44, 22, 220))
        d.ellipse([*Pp(ex - .009, .235), *Pp(ex + .009, .249)], fill=(26, 16, 8, 255))
        d.ellipse([*Pp(ex - .005, .237), *Pp(ex + .001, .242)], fill=(250, 230, 200, 200))
    d.polygon([Pp(.008, .245), Pp(.026, .292), Pp(.02, .305), Pp(.002, .303)], fill=(150, 96, 46, 120))
    d.ellipse([*Pp(-.018, .296), *Pp(.024, .31)], fill=(120, 74, 36, 140))
    d.line([Pp(-.052, .322), Pp(-.034, .331), Pp(-.005, .334), Pp(.026, .331), Pp(.050, .319)], fill=(104, 50, 30, 235), width=3)
    for sx in (-.054, .052): d.ellipse([*Pp(sx - .012, .312), *Pp(sx + .012, .326)], fill=(150, 90, 50, 110))
    d.ellipse([*Pp(-.03, .338), *Pp(.03, .350)], fill=(170, 110, 66, 50))
    d.ellipse([*Pp(-.07, .372), *Pp(.08, .40)], fill=(90, 56, 22, 60))
    S = S.filter(ImageFilter.GaussianBlur(1.6))
    out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), 'RGB').convert('RGBA'); out.alpha_composite(S)
    a = np.asarray(out.convert('RGB').filter(ImageFilter.GaussianBlur(.7)), np.float32)
    Y = np.linspace(0, 1, H)[:, None]; X = np.linspace(0, 1, W)[None, :]
    # ---- barniz amarillento, viñeta, craquelado, grano ----
    a = a * np.array((1.0, .92, .66), np.float32) + np.array((8, 5, 0), np.float32)
    vg = np.clip(1 - ((X - .5) ** 2 * 1.4 + (Y - .45) ** 2 * 1.0), .3, 1) ** 1.4
    a = a * vg[..., None]
    cs = 16; gh, gw = H // cs + 2, W // cs + 2; rng = np.random.default_rng(7)
    pts = (np.stack(np.mgrid[:gh, :gw], -1) + rng.random((gh, gw, 2))) * cs
    yy, xx = np.mgrid[:H, :W]; ci, cj = yy // cs, xx // cs
    ds = []
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            pi = np.clip(ci + di, 0, gh - 1); pj = np.clip(cj + dj, 0, gw - 1); p = pts[pi, pj]
            ds.append(np.hypot(yy - p[..., 0], xx - p[..., 1]))
    ds = np.sort(np.stack(ds), 0); edge = np.clip(1 - (ds[1] - ds[0]) / .8, 0, 1)
    a = a * (1 - edge[..., None] * .10)
    g = np.asarray(Image.fromarray(((rng.random((H, W)) * 255)).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)), np.float32) / 255
    a += (g[..., None] - .5) * 10
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB')
    im.save(cache); _ML[key] = im; return im

_OM = {}
def master_img(kind, seed, W=200, H=260):
    """Cuadros genéricos de época para las paredes (retrato, paisaje, escena)."""
    key = (kind, seed, W, H)
    if key in _OM: return _OM[key]
    r = random.Random(seed); Y = np.linspace(0, 1, H)[:, None, None]
    n = fbm(W, H, seed, ((3, 4, 1), (8, 10, .5), (20, 26, .25)))[..., None]
    if kind == 'land':
        a = lerpc((120, 140, 150), (200, 180, 130), np.clip(Y / .5, 0, 1)) * (Y < .5) + lerpc((80, 80, 40), (30, 26, 14), np.clip((Y - .5) / .5, 0, 1)) * (Y >= .5)
        a = np.broadcast_to(a, (H, W, 3)) * (.8 + .4 * n)
    else:
        a = np.broadcast_to(lerpc((50, 34, 20), (20, 14, 8), Y), (H, W, 3)) * (.8 + .4 * n)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB'); d = ImageDraw.Draw(im, 'RGBA')
    if kind == 'portrait':
        c = r.choice([(30, 30, 40), (90, 30, 26), (40, 50, 30)])
        d.polygon([(W * .15, H), (W * .3, H * .62), (W * .7, H * .62), (W * .85, H)], fill=c)
        d.ellipse([W * .36, H * .28, W * .64, H * .6], fill=(214, 170, 120)); d.ellipse([W * .33, H * .22, W * .67, H * .4], fill=(40, 26, 16) if r.random() < .6 else (200, 190, 170))
        d.polygon([(W * .44, H * .62), (W * .56, H * .62), (W * .5, H * .7)], fill=(230, 220, 200))
    elif kind == 'scene':
        for i in range(r.randint(3, 6)):
            x = r.uniform(.15, .85) * W; y = r.uniform(.45, .8) * H; s = r.uniform(.1, .18) * H
            c = r.choice([(170, 40, 30), (40, 60, 120), (220, 200, 160), (200, 150, 60), (60, 90, 50)])
            d.polygon([(x - s * .35, y + s), (x - s * .2, y), (x + s * .2, y), (x + s * .35, y + s)], fill=c); d.ellipse([x - s * .14, y - s * .32, x + s * .14, y], fill=(220, 180, 130))
        d.ellipse([W * .3, -H * .1, W * .7, H * .25], fill=(255, 230, 160, 90))
    else:
        for i in range(5):
            x = r.uniform(0, W); d.ellipse([x - 40, H * .35, x + 40, H * .62], fill=(40, 60, 30, 140))
    im = im.filter(ImageFilter.GaussianBlur(1.4))
    a = np.asarray(im, np.float32) * np.array((1, .92, .7)); im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    _OM[key] = im; return im

if __name__ == '__main__':
    im = mona_img(); im.resize((420 * 2, 610 * 2), Image.BICUBIC).save('/tmp/claude-0/s/975350103828/scratchpad/mona_big.png')
    sheet = Image.new('RGB', (1200, 300))
    for i, k in enumerate(['portrait', 'land', 'scene', 'portrait', 'scene', 'land']): sheet.paste(master_img(k, i), (i * 200, 20))
    sheet.save('/tmp/claude-0/s/975350103828/scratchpad/masters.png')
