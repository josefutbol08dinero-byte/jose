# Titanic (RMS, 1912) de perfil — coordenadas locales: 1000 u = 269 m, línea de flotación y=0, proa en +500
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
SS = 2
def mixc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def gpoly(cv, pts, ctop, cbot, out=None, ow=2, gloss=.3, gpos=.28, alpha=255, blur=0, horiz=False):
    P = [cv.P(*p) for p in pts]; xs = [p[0] for p in P]; ys = [p[1] for p in P]
    W_, H_ = cv.im.size
    x0, y0 = int(min(xs)) - 2, int(min(ys)) - 2; x1, y1 = int(max(xs)) + 3, int(max(ys)) + 3
    if x1 < 0 or y1 < 0 or x0 > W_ or y0 > H_: return
    x0c, y0c, x1c, y1c = max(x0, 0), max(y0, 0), min(x1, W_), min(y1, H_)
    w, h = x1c - x0c, y1c - y0c
    if w < 2 or h < 2: return
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon([(px - x0c, py - y0c) for px, py in P], fill=alpha)
    if blur: m = m.filter(ImageFilter.GaussianBlur(blur * SS))
    if horiz:
        t = (np.arange(x0c, x1c, dtype=np.float32) - x0) / max(x1 - x0, 1); t = t[None, :]
        c = np.array(ctop, np.float32)[None, None] * (1 - t[..., None]) + np.array(cbot, np.float32)[None, None] * t[..., None]
        c = c + (np.exp(-((t - gpos) / .1) ** 2) * gloss * 255)[..., None]; arr = np.repeat(c, h, axis=0)
    else:
        t = (np.arange(y0c, y1c, dtype=np.float32) - y0) / max(y1 - y0, 1); t = t[:, None]
        c = np.array(ctop, np.float32)[None, None] * (1 - t[..., None]) + np.array(cbot, np.float32)[None, None] * t[..., None]
        c = c + (np.exp(-((t - gpos) / .07) ** 2) * gloss * 255)[..., None]; arr = np.repeat(c, w, axis=1)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGB'); cv.im.paste(im, (x0c, y0c), m); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    if out: cv.ln(list(pts) + [pts[0]], out, ow)
_GL = {}
def dot_glow(r, col, a):
    key = (int(r * SS), col, a)
    if key not in _GL:
        n = max(2, int(r * SS) * 2); yy, xx = np.mgrid[:n, :n].astype(np.float32); d = np.sqrt((xx - n / 2) ** 2 + (yy - n / 2) ** 2) / (n / 2)
        al = np.clip(1 - d, 0, 1) ** 2 * a; arr = np.dstack([np.full((n, n), c, np.float32) for c in col] + [al])
        _GL[key] = Image.fromarray(arr.astype(np.uint8), 'RGBA')
    return _GL[key]
def gdot(cv, x, y, r, col, a=200):
    g = dot_glow(r, col, a); px, py = cv.P(x, y); cv.im.alpha_composite(g, (int(px - g.width / 2), int(py - g.height / 2))) if cv.im.mode == 'RGBA' else cv.im.paste(g, (int(px - g.width / 2), int(py - g.height / 2)), g)

OUT = (8, 8, 10)
FUN = [150, 47, -56, -160]           # chimeneas (centros)
def ytop(x): return -44 - 9 * (x / 500) ** 2   # arrufo
BULK = [462, 418, 372, 326, 280, 232, 184, 136, 88, 40, -10, -62, -116, -172, -232]   # 15 mamparos -> 16 compartimentos
BULK_TOP = [-34, -34, -24, -24, -20, -20, -20, -20, -20, -20, -20, -20, -24, -24, -30]
def titanic(cv, T, k, a=0.0, lights=1.0, smoke=0.0, xray=0.0, flood=None, rust=0.0, day=False, boats=8, lower=None, seed=1):
    """T(px,py)->(x,y) en coords del lienzo; k = escala (px por unidad)."""
    P = lambda x, y: T(x, y)
    def col(c):
        if rust: return mixc(c, (96, 52, 30), rust * .85)
        return c
    al = int(255 * (1 - .78 * xray))
    # ---- casco ----
    top = [(x, ytop(x)) for x in range(500, -501, -25)]
    stern = [(-500, -20), (-492, -4), (-478, 6), (-462, 8), (-458, 38), (-440, 40)]
    keel = [(-300, 41), (200, 41), (460, 40), (486, 32), (494, 10), (499, -20)]
    hull = top + stern + keel
    hp = [P(*p) for p in hull]
    gpoly(cv, hp, col((52, 54, 60) if day else (34, 36, 42)), col((8, 8, 10)), None, gloss=.18 if day else .1, gpos=.12, alpha=al)
    red = [(x, max(y, 3)) for x, y in hull]
    gpoly(cv, [P(*p) for p in red], col((150, 44, 34)), col((70, 18, 14)), None, gloss=.05, alpha=al)
    cv.ln([P(x, 3) for x in range(494, -493, -40)], (200, 200, 190, int(al * .5)), max(1, .6 * k))
    # placas (remaches)
    if k > .5 and not xray:
        for x in range(480, -480, -32): cv.ln([P(x, ytop(x) + 2), P(x + 2, 1)], (0, 0, 0, 50), 1)
    # línea dorada
    cv.ln([P(x, ytop(x) + 5) for x in range(498, -499, -20)], col((214, 172, 82)), max(1, 1.1 * k))
    # ojos de buey
    rng = random.Random(seed)
    for row, dy in ((0, 14), (1, 23), (2, 31)):
        for x in range(470 if row < 2 else 330, -470 if row < 2 else -330, -9 if k > .45 else -13):
            if row == 2 and abs(x) < 40: continue
            px, py = P(x, ytop(x) + dy)
            on = lights > 0 and rng.random() < .78 and (lights > .99 or rng.random() < lights)
            r = max(.9, .9 * k)
            cv.ell(px - r, py - r, px + r, py + r, (255, 214, 140) if on else col((70, 74, 82)))
    # ancla y nombre
    ax, ay = P(468, -30); cv.ell(ax - 3 * k, ay - 3 * k, ax + 3 * k, ay + 3 * k, col((24, 24, 26)))
    if k > .9: tx, ty = P(430, -36); cv.tx(tx, ty, 'TITANIC', int(6 * k), (220, 200, 150))
    # ---- superestructura blanca ----
    W1, W2 = col((246, 244, 236) if day else (196, 196, 190)), col((170, 168, 160) if day else (110, 110, 108))
    B = [P(x, ytop(x)) for x in range(330, -311, -20)] + [P(x, ytop(x) - 12) for x in range(-310, 331, 20)]
    gpoly(cv, B, W1, W2, None, gloss=.15, alpha=al)
    A = [P(x, ytop(x) - 12) for x in range(300, -261, -20)] + [P(x, ytop(x) - 24) for x in range(-260, 301, 20)]
    gpoly(cv, A, W1, W2, None, gloss=.2, alpha=al)
    for x in range(326, -306, -7):       # ventanas cubierta B
        px, py = P(x, ytop(x) - 7); on = lights > 0 and rng.random() < .7 * lights
        cv.rr(px - 1.1 * k, py - 2 * k, px + 1.1 * k, py + 2 * k, 1, (255, 220, 150) if on else (60, 66, 76, al))
    for x in range(296, -256, -6):       # paseo cubierta A
        px, py = P(x, ytop(x) - 18); on = lights > 0 and rng.random() < .6 * lights and x < 120
        cv.rr(px - 1.6 * k, py - 3.2 * k, px + 1.6 * k, py + 3.2 * k, 1, (255, 214, 140) if on else (40, 46, 56, al))
    # cubierta de botes: casetas
    yb = lambda x: ytop(x) - 24
    for x0, x1, hh in ((292, 172, 10), (130, 88, 8), (30, -10, 8), (-80, -120, 8), (-190, -250, 9)):
        pts = [P(x0, yb(x0)), P(x1, yb(x1)), P(x1, yb(x1) - hh), P(x0, yb(x0) - hh)]; gpoly(cv, pts, W1, W2, None, gloss=.25, alpha=al)
        for x in range(x0 - 4, x1, -8):
            px, py = P(x, yb(x) - hh * .5); on = lights > 0 and rng.random() < .5 * lights
            cv.rr(px - 1.3 * k, py - 1.6 * k, px + 1.3 * k, py + 1.6 * k, 1, (255, 220, 160) if on else (50, 56, 66, al))
    # puente de mando (alas)
    cv.ln([P(300, yb(300)), P(300, yb(300) - 12)], W2, max(1, 1.2 * k)); cv.ln([P(304, yb(304) - 10), P(290, yb(290) - 10)], W1, max(1, 1.5 * k))
    # barandillas
    cv.ln([P(x, ytop(x) - 24.5) for x in range(300, -261, -20)], (230, 230, 225, int(al * .6)), max(1, .5 * k))
    cv.ln([P(x, ytop(x) - 1) for x in range(500, -501, -20)], (200, 200, 200, int(al * .35)), max(1, .4 * k))
    # botes salvavidas
    groups = [235, 218, 201, 184][:max(0, min(4, boats))] + [-30, -47, -190, -207][:max(0, boats - 4)]
    for i, bx in enumerate(groups):
        by = yb(bx) - 6
        if lower is not None and i == 0:
            cv.ln([P(bx + 8, yb(bx)), P(bx + 9, yb(bx) - 12), P(bx + 13, yb(bx) - 13)], (60, 60, 64, al), max(1, .8 * k))
            cv.ln([P(bx - 8, yb(bx)), P(bx - 7, yb(bx) - 12), P(bx - 3, yb(bx) - 13)], (60, 60, 64, al), max(1, .8 * k)); continue
        cv.ln([P(bx + 8, yb(bx)), P(bx + 9, yb(bx) - 12), P(bx + 6, by - 3)], (60, 60, 64, al), max(1, .6 * k))
        cv.ln([P(bx - 8, yb(bx)), P(bx - 7, yb(bx) - 12), P(bx - 10, by - 3)], (60, 60, 64, al), max(1, .6 * k))
        gpoly(cv, [P(bx - 9, by - 3), P(bx + 9, by - 3), P(bx + 7, by + 2.5), P(bx - 7, by + 2.5)], (250, 250, 246), (150, 150, 146), None, gloss=.2, alpha=al)
    # ---- chimeneas ----
    for i, fx in enumerate(FUN):
        b0 = yb(fx); ht = 80; rk = 11
        pts = [P(fx - 13, b0), P(fx + 13, b0), P(fx + 13 - rk, b0 - ht), P(fx - 13 - rk, b0 - ht)]
        gpoly(cv, pts, col((236, 176, 92)), col((128, 80, 34)), None, gloss=.35, gpos=.3, alpha=al, horiz=True)
        tp = [P(fx + 13 - rk * .8, b0 - ht * .8), P(fx - 13 - rk * .8, b0 - ht * .8), P(fx - 13 - rk, b0 - ht), P(fx + 13 - rk, b0 - ht)]
        gpoly(cv, tp, (40, 40, 44), (6, 6, 8), None, gloss=.25, alpha=al, horiz=True)
        for q in (.25, .5, .74):
            cv.ln([P(fx - 13 - rk * q, b0 - ht * q), P(fx + 13 - rk * q, b0 - ht * q)], (90, 56, 24, int(al * .5)), max(1, .5 * k))
        cv.ln([P(fx - 15 - rk * .5, b0 - ht * .5), P(fx - 30, b0)], (60, 60, 60, int(al * .5)), 1); cv.ln([P(fx + 11 - rk * .5, b0 - ht * .5), P(fx + 26, b0)], (60, 60, 60, int(al * .5)), 1)
    # ---- mástiles y cables ----
    if rust: return
    m1 = (365, ytop(365)); m1t = (352, -232); m2 = (-345, ytop(-345)); m2t = (-356, -212)
    cv.ln([P(*m1), P(*m1t)], col((150, 120, 80)), max(1, 1.1 * k)); cv.ln([P(*m2), P(*m2t)], col((150, 120, 80)), max(1, 1.0 * k))
    cx_, cy_ = P(358, -150); cv.rr(cx_ - 3 * k, cy_ - 3 * k, cx_ + 3 * k, cy_ + 2 * k, 1, col((70, 60, 50)))
    wa = (140, 140, 140, int(al * .55))
    cv.ln([P(500, ytop(500)), P(*m1t)], wa, 1); cv.ln([P(*m1t), P(*m2t)], wa, 1); cv.ln([P(*m1t[:1], m1t[1] + 6), P(m2t[0], m2t[1] + 6)], wa, 1)
    cv.ln([P(*m2t), P(-500, ytop(-500))], wa, 1)
    for fx in FUN[:2]: cv.ln([P(*m1t), P(fx - 13, yb(fx) - 70)], (120, 120, 120, int(al * .3)), 1)
    # grúas de los pozos
    for gx in (395, 340, -330, -385): cv.ln([P(gx, ytop(gx)), P(gx, ytop(gx) - 14), P(gx + 10, ytop(gx) - 6)], col((150, 150, 150)), max(1, .6 * k))
    # ---- luces ----
    if lights > 0 and not day:
        gdot(cv, *P(*m1t), 5 * k + 3, (255, 255, 230), int(230 * lights)); gdot(cv, *P(*m2t), 4 * k + 3, (255, 255, 230), int(200 * lights))
        for x in range(320, -300, -40): gdot(cv, *P(x, ytop(x) - 10), 9 * k + 2, (255, 200, 120), int(60 * lights))
    # ---- rayos X: mamparos y agua ----
    if xray > 0:
        xa = int(255 * xray)
        for i, bx in enumerate(BULK): cv.ln([P(bx, 40), P(bx, BULK_TOP[i])], (255, 255, 255, xa), max(1, 1.2 * k))
        cv.ln([P(x, ytop(x)) for x in range(500, -501, -25)] + [P(-500, -20), P(-462, 8), P(-440, 40), P(440, 40), P(490, 10), P(500, ytop(500))], (160, 220, 255, xa), max(1, 1.4 * k))
        for i in range(16):
            xr = 500 if i == 0 else BULK[i - 1]; xl = BULK[i] if i < 15 else -462
            lvl = (flood[i] if flood else 0)
            if lvl > 0:
                topy = 40 - (40 - (BULK_TOP[min(i, 14)] - 6)) * min(lvl, 1.0)
                gpoly(cv, [P(xr - 1, topy), P(xl + 1, topy), P(xl + 1, 39), P(xr - 1, 39)], (60, 150, 230), (10, 40, 110), None, gloss=.3, gpos=.03, alpha=int(200 * xray))
    # ---- humo ----
    if smoke > 0:
        r2 = random.Random(9)
        for i, fx in enumerate(FUN[:3]):
            for j in range(10):
                ph = (a * .35 + j / 10 + i * .13) % 1.0; sx, sy = fx - 11 - ph * 260 - r2.uniform(0, 20), yb(fx) - 82 - ph * 40 - math.sin(ph * 6 + j) * 6
                px, py = P(sx, sy); rr = (6 + ph * 26) * k
                gdot(cv, px, py, rr, (60, 58, 56) if not day else (90, 86, 82), int(110 * smoke * (1 - ph) ** .7))
