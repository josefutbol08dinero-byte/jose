# Personajes realistas (1911-1913): cuerpo completo con volumen y rostro detallado, bustos frontales y de perfil.
import math, random
import numpy as np
from ship import gpoly, gdot, mixc
TAU = 2 * math.pi
OUT = (14, 10, 8)
SK = (226, 184, 148)
KINDS = {
    'peru':    dict(coat=(236, 234, 224), smock=True, legs=(40, 38, 40), hair=(34, 24, 18), stache='thick', skin=(222, 180, 140), shoes=(30, 22, 18)),
    'peru_s':  dict(coat=(52, 46, 42), legs=(44, 40, 38), hair=(34, 24, 18), stache='thick', skin=(222, 180, 140), hat='bowler', collar=True, shoes=(24, 18, 14)),
    'peru_p':  dict(coat=(120, 116, 104), legs=(90, 86, 78), hair=(34, 24, 18), stache='thick', skin=(214, 172, 132), shoes=(40, 34, 28), stripes=True),
    'plumber': dict(coat=(56, 76, 120), legs=(50, 64, 96), hair=(150, 146, 140), stache='walrus', skin=(214, 166, 130), hat='cap', shoes=(40, 30, 24), apron=(110, 84, 54)),
    'painter': dict(coat=(44, 40, 52), legs=(36, 34, 40), hair=(120, 100, 80), stache='beard', skin=(230, 190, 156), hat='wide', collar=True, shoes=(20, 16, 14), bow=True),
    'guard':   dict(coat=(30, 36, 60), legs=(30, 36, 60), hair=(60, 50, 40), stache='thin', skin=(226, 184, 150), hat='kepi', gold=True, shoes=(16, 14, 14)),
    'dealer':  dict(coat=(40, 40, 48), legs=(40, 40, 48), hair=(80, 70, 64), stache='thick', skin=(228, 190, 156), hat=None, collar=True, shoes=(16, 14, 14), vest=(110, 90, 60), bald=True),
    'carab':   dict(coat=(22, 24, 34), legs=(22, 24, 34), hair=(40, 30, 24), stache='thick', skin=(214, 170, 132), hat='bicorne', gold=True, red=True, shoes=(12, 12, 12)),
    'flic':    dict(coat=(26, 30, 48), legs=(26, 30, 48), hair=(50, 40, 30), stache='thick', skin=(226, 184, 150), hat='kepi', gold=True, cape=True, shoes=(12, 12, 12)),
    'picasso': dict(coat=(70, 60, 54), legs=(50, 46, 44), hair=(20, 16, 14), stache=None, skin=(214, 168, 124), collar=True, shoes=(20, 16, 14)),
}
from PIL import Image, ImageDraw, ImageFilter
def smooth(pts, n=5, closed=True):
    out = []; k = len(pts); rng_ = range(k) if closed else range(k - 1)
    for i in rng_:
        p0, p1, p2, p3 = [pts[(i + j) % k] if closed else pts[min(max(i + j, 0), k - 1)] for j in (-1, 0, 1, 2)]
        for t in [q / n for q in range(n)]:
            out.append(tuple(.5 * (2 * p1[c] + (-p0[c] + p2[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t * t + (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * t ** 3) for c in (0, 1)))
    return out
def shade(cv, pts, col, alpha=120, blur=4):
    S = 2; P = [cv.P(*p) for p in pts]; pad = int(blur * S * 3) + 2
    x0, y0 = int(min(p[0] for p in P)) - pad, int(min(p[1] for p in P)) - pad; x1, y1 = int(max(p[0] for p in P)) + pad, int(max(p[1] for p in P)) + pad
    W_, H_ = cv.im.size
    if x1 < 0 or y1 < 0 or x0 > W_ or y0 > H_: return
    m = Image.new('L', (x1 - x0, y1 - y0)); ImageDraw.Draw(m).polygon([(px - x0, py - y0) for px, py in P], fill=alpha)
    m = m.filter(ImageFilter.GaussianBlur(blur * S)); cv.im.paste(col[:3], (x0, y0, x1, y1), m); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def roundsh(pts):
    """Redondea solo los hombros (índices 0..4) y deja el bajo recto."""
    top = smooth(pts[7:8] + pts[0:5] + pts[5:6], 4, closed=False)
    return top[4:] + [pts[4], pts[5], pts[6], pts[7]]
def lit(c, k=.2): return mixc(c, (255, 248, 236), k)
def drk(c, k=.45): return mixc(c, (0, 0, 0), k)
def capsule(cv, p0, p1, w0, w1, col, out=OUT, ow=1.6, n=7):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) or 1e-3; ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    a0 = math.atan2(ny, nx); pts = []
    for i in range(n + 1):
        t = a0 - math.pi * i / n; pts.append((p1[0] + math.cos(t) * w1 / 2 + ux * 0, p1[1] + math.sin(t) * w1 / 2))
    for i in range(n + 1):
        t = a0 + math.pi - math.pi * i / n; pts.append((p0[0] + math.cos(t) * w0 / 2, p0[1] + math.sin(t) * w0 / 2))
    gpoly(cv, pts, lit(col, .16), drk(col, .5), out, ow, gloss=.07, gpos=.3, horiz=True)
def J(p, ang, L):   # ang en grados desde la vertical hacia abajo; + = hacia adelante (ya con signo de face)
    r = math.radians(ang); return (p[0] + math.sin(r) * L, p[1] + math.cos(r) * L)

POSES = {   # (pierna trasera: muslo, rodilla) (pierna delantera) (brazo trasero: hombro, codo) (brazo delantero)
    'stand':  ((-3, 0), (4, 0), (6, 8), (-4, 10)),
    'walk':   ((-3, 0), (4, 0), (6, 8), (-4, 10)),
    'lift':   ((-4, 0), (6, 0), (150, -10), (160, -14)),
    'carry':  ((-3, 0), (4, 0), (40, 80), (50, 80)),
    'point':  ((-3, 0), (5, 0), (8, 10), (100, 0)),
    'pointup': ((-3, 0), (5, 0), (8, 10), (150, -5)),
    'reach':  ((-6, 0), (8, 0), (20, 50), (80, 10)),
    'rattle': ((-10, 0), (12, 0), (10, 30), (45, 30)),
    'crouch': ((80, -110), (40, -120), (40, 60), (55, 50)),
    'kneel':  ((95, -95), (15, -105), (50, 40), (60, 30)),
    'sit':    ((88, -88), (85, -85), (30, 60), (35, 55)),
    'cuffed': ((-3, 0), (4, 0), (-25, -30), (-20, -36)),
    'grab':   ((-8, 0), (10, 0), (60, 20), (80, 10)),
    'paint':  ((-3, 0), (5, 0), (40, 70), (70, 30)),
    'shrug':  ((-3, 0), (4, 0), (30, 110), (35, 105)),
    'magnify': ((-3, 0), (5, 0), (40, 70), (55, 95)),
    'hips':   ((-6, 0), (6, 0), (25, -80), (25, -80)),
    'lean':   ((-3, 0), (6, 0), (20, 40), (60, 60)),
}

def man(cv, x, y, h, kind='peru', pose='stand', face=1, a=0.0, phase=0.0, walk=0.0, lite=1.0, prop=None, back_prop=None, look=0.0, bulge=0.0, cuff=False, hipdrop=None, arms=None):
    """Figura de cuerpo entero. (x,y) = pies; h = estatura en px. Devuelve las articulaciones."""
    K = KINDS[kind]; u = h / 100.0; f = face
    L_ = lambda c: tuple(int(v * (.4 + .6 * lite)) for v in c)
    coat, legs = L_(K['coat']), L_(K['legs']); skin = L_(K.get('skin', SK))
    P = POSES[pose]
    lb, lf, ab, af = [list(q) for q in P]
    if arms: ab, af = list(arms[0]), list(arms[1])
    if walk:
        s = math.sin(a * 5.2 * walk + phase); lb[0] = -s * 17; lf[0] = s * 17
        lb[1] = -max(0, s) * 30; lf[1] = -max(0, -s) * 30; ab[0] = s * 22 + 4; af[0] = -s * 22 + 4; ab[1] = af[1] = 14
    if pose in ('rattle',): af[0] += math.sin(a * 22) * 6
    if pose == 'lift': lift = math.sin(min(1, a * .8) * math.pi / 2)
    bob = abs(math.sin(a * 5.2 * walk + phase)) * 1.2 * u if walk else 0
    hip_y = y - 50 * u - bob
    if pose in ('crouch',): hip_y = y - 26 * u
    if pose in ('kneel',): hip_y = y - 30 * u
    if pose == 'sit': hip_y = y - 28 * u
    if hipdrop is not None: hip_y = y - hipdrop * u
    lean = {'crouch': 18, 'kneel': 10, 'lean': 8, 'magnify': 6, 'grab': 6}.get(pose, 0) * f
    hip = (x, hip_y); sh_y = hip_y - 31 * u
    shoulder_c = (x + math.sin(math.radians(lean)) * 31 * u, sh_y + (1 - math.cos(math.radians(lean))) * 31 * u)
    neck = (shoulder_c[0] + f * .6 * u, shoulder_c[1] - 2.5 * u)
    head = (neck[0] + f * 1.0 * u, neck[1] - 7.2 * u)
    hb = (hip[0] - f * 3.6 * u, hip[1]); hf = (hip[0] + f * 3.6 * u, hip[1])
    sb = (shoulder_c[0] - f * 7.6 * u, shoulder_c[1] + 2.2 * u); sf = (shoulder_c[0] + f * 7.6 * u, shoulder_c[1] + 2.2 * u)
    def legpts(h0, th, kn):
        k_ = J(h0, th * f, 24 * u); an = J(k_, (th + kn) * f, 23 * u)
        if pose not in ('crouch', 'kneel', 'sit') and an[1] > y - 2 * u: an = (an[0], y - 2 * u)
        return k_, an
    def draw_leg(h0, th, kn, col, back=False):
        k_, an = legpts(h0, th, kn)
        c = drk(col, .25) if back else col
        capsule(cv, h0, k_, 9.5 * u, 7.6 * u, c); capsule(cv, k_, an, 7.6 * u, 5.6 * u, c)
        sc = L_(K['shoes']); toe = (an[0] + f * 7 * u, an[1] + 1.6 * u)
        gpoly(cv, [(an[0] - f * 3 * u, an[1] - 2.4 * u), (an[0] + f * 3 * u, an[1] - 2.6 * u), (toe[0], toe[1] - 1.2 * u), (toe[0] + f * .6 * u, toe[1] + .8 * u), (an[0] - f * 3.4 * u, an[1] + 2 * u)], lit(sc, .25), drk(sc, .3), OUT, 1.4, gloss=.25)
        return k_, an
    def armpts(s0, up, el):
        e = J(s0, up * f, 16 * u); w = J(e, (up + el) * f, 14 * u); return e, w
    def draw_arm(s0, up, el, col, back=False):
        e, w = armpts(s0, up, el); c = drk(col, .28) if back else col
        capsule(cv, s0, e, 7.4 * u, 6.0 * u, c); capsule(cv, e, w, 6.0 * u, 5.0 * u, c)
        hd = J(w, (up + el) * f, 2.6 * u)
        gpoly(cv, [(hd[0] + math.cos(t) * 2.7 * u, hd[1] + math.sin(t) * 3.1 * u) for t in [i / 12 * TAU for i in range(12)]], lit(skin, .15), drk(skin, .3), OUT, 1.2, horiz=True)
        return e, w, hd
    Jt = {}
    # brazo trasero
    if back_prop: back_prop(cv, dict(sb=sb, u=u))
    eB, wB, hB = draw_arm(sb, ab[0], ab[1], K['coat'] if not K.get('smock') else coat, back=True); Jt['hb'] = hB
    # piernas
    kB, aB = draw_leg(hb, lb[0], lb[1], legs, back=True)
    kF, aF = draw_leg(hf, lf[0], lf[1], legs)
    Jt.update(kb=kB, kf=kF, ab=aB, af=aF, hip=hip)
    # torso / ropa
    tw = 9.6 * u * K.get('stout', 1.0)
    if K.get('smock'):
        hem_y = hip_y + 22 * u; fl = 13.5 * u + bulge * 3 * u
        pts = [(sb[0], sb[1] - 1 * u), (neck[0] - f * 2 * u, neck[1] + 1 * u), (neck[0] + f * 2 * u, neck[1] + 1 * u), (sf[0], sf[1] - 1 * u), (sf[0] + f * (1.5 + bulge * 4) * u, sh_y + 14 * u),
               (hip[0] + f * (fl), hem_y), (hip[0] - f * fl * .95, hem_y + 1 * u), (sb[0] - f * 1.2 * u, sh_y + 14 * u)]
        if pose in ('crouch', 'kneel', 'sit'):
            pts[5] = (hip[0] + f * (fl + 6 * u), hip_y + 6 * u); pts[6] = (hip[0] - f * fl * .9, hip_y + 8 * u)
        gpoly(cv, roundsh(pts), lit(coat, .08), drk(coat, .32), OUT, 1.6, gloss=.1, gpos=.25, horiz=True)
        r = random.Random(3)
        for i in range(5):   # pliegues
            tx = hip[0] + f * (-8 + i * 4.2) * u; cv.ln([(tx + f * 1.5 * u, sh_y + 12 * u), (tx + f * (i - 2) * 1.2 * u, (hem_y if pose not in ('crouch', 'kneel', 'sit') else hip_y + 6 * u) - 2 * u)], drk(coat, .22) + (120,), max(1, .5 * u))
        for i in range(4): bx_ = neck[0] + f * 1.2 * u; by_ = neck[1] + (5 + i * 6.5) * u; cv.ell(bx_ - .9 * u, by_ - .9 * u, bx_ + .9 * u, by_ + .9 * u, drk(coat, .4))
        cv.poly([(neck[0] - f * 3 * u, neck[1] + .5 * u), (neck[0] + f * 3.4 * u, neck[1] + .5 * u), (neck[0] + f * 1 * u, neck[1] + 5 * u)], drk(coat, .14))
    else:
        bot = hip_y + (16 if K.get('cape') or kind in ('painter', 'dealer') else 4) * u
        pts = [(sb[0], sb[1] - 1 * u), (neck[0] - f * 2 * u, neck[1] + 1 * u), (neck[0] + f * 2 * u, neck[1] + 1 * u), (sf[0], sf[1] - 1 * u), (sf[0] + f * 1 * u, sh_y + 14 * u),
               (hip[0] + f * tw * .95, bot), (hip[0] - f * tw * .95, bot), (sb[0] - f * .5 * u, sh_y + 14 * u)]
        if pose in ('crouch', 'kneel', 'sit'): pts[5] = (hip[0] + f * (tw + 4 * u), hip_y + 3 * u); pts[6] = (hip[0] - f * tw, hip_y + 4 * u)
        gpoly(cv, roundsh(pts), lit(coat, .12), drk(coat, .45), OUT, 1.6, gloss=.1, gpos=.25, horiz=True)
        if K.get('vest'): cv.poly([(neck[0] - f * 1 * u, neck[1] + 3 * u), (neck[0] + f * 4.5 * u, neck[1] + 3 * u), (neck[0] + f * 5 * u, hip_y), (neck[0] + f * 0 * u, hip_y)], L_(K['vest']))
        if K.get('collar') or K.get('vest'):
            cv.poly([(neck[0] - f * 1.4 * u, neck[1] + .6 * u), (neck[0] + f * 3.2 * u, neck[1] + .6 * u), (neck[0] + f * 1.6 * u, neck[1] + 9 * u)], L_((236, 232, 222)))
            cv.poly([(neck[0] + f * .3 * u, neck[1] + 2 * u), (neck[0] + f * 2.4 * u, neck[1] + 2 * u), (neck[0] + f * 1.4 * u, neck[1] + (4 if K.get('bow') else 10) * u)], (20, 18, 20) if not K.get('bow') else (120, 30, 30))
            cv.ln([(neck[0] - f * 1.4 * u, neck[1] + 1 * u), (neck[0] + f * 1.8 * u, hip_y + 2 * u)], drk(coat, .5), max(1, .6 * u))
        if K.get('gold'):
            for i in range(4): bx_ = neck[0] + f * 2.6 * u; by_ = neck[1] + (6 + i * 6) * u; cv.ell(bx_ - .9 * u, by_ - .9 * u, bx_ + .9 * u, by_ + .9 * u, (226, 190, 96))
        if K.get('red'): cv.ln([(hip[0] - f * 1 * u, hip_y + 4 * u), (aF[0] - f * 1 * u, aF[1] - 4 * u)], (190, 30, 30), max(1, 1.1 * u))
        if K.get('pin'):
            x0_, x1_ = min(sb[0], sf[0]) + 1.5 * u, max(sb[0], sf[0]) - 1.5 * u; n_ = int((x1_ - x0_) / (2.2 * u))
            for i in range(1, n_): xx = x0_ + i * (x1_ - x0_) / n_; cv.ln([(xx, sh_y + 2 * u), (xx + (xx - hip[0]) * .12, bot - 1 * u)], lit(coat, .35) + (120,), max(1, .35 * u))
        if K.get('tie'): cv.poly([(neck[0] + f * .4 * u, neck[1] + 2.2 * u), (neck[0] + f * 2.2 * u, neck[1] + 2.2 * u), (neck[0] + f * 1.9 * u, neck[1] + 11 * u), (neck[0] + f * 1.2 * u, neck[1] + 12.5 * u), (neck[0] + f * .6 * u, neck[1] + 11 * u)], L_(K['tie']))
        if K.get('stripes'):
            for i in range(6): yy = sh_y + 4 * u + i * 6 * u; cv.ln([(hip[0] - tw, yy), (hip[0] + tw, yy)], drk(coat, .3) + (160,), max(1, 1.2 * u))
        if K.get('apron'): cv.poly([(hip[0] - f * 4 * u, hip_y - 10 * u), (hip[0] + f * 9 * u, hip_y - 10 * u), (hip[0] + f * 10 * u, hip_y + 16 * u), (hip[0] - f * 4 * u, hip_y + 16 * u)], L_(K['apron']))
    Jt.update(neck=neck, sh=shoulder_c, sf=sf, sb=sb, u=u, head=head)
    if cuff: af = [-30, -26]
    _e, _w = armpts(sf, af[0], af[1]); Jt['hf'] = J(_w, (af[0] + af[1]) * f, 2.6 * u)
    if prop: prop(cv, Jt)
    # brazo delantero
    eF, wF, hF = draw_arm(sf, af[0], af[1], coat); Jt['hf'] = hF; Jt['ef'] = eF
    if cuff:
        cv.ell(hF[0] - 2.4 * u, hF[1] - 2.4 * u, hF[0] + 2.4 * u, hF[1] + 2.4 * u, None, (190, 190, 200), max(1, .9 * u))
    # cabeza
    head3q(cv, head[0], head[1], 7.0 * u, K, f, a, lite, look)
    return Jt

def head3q(cv, hx, hy, r, K, f=1, a=0.0, lite=1.0, look=0.0):
    """Cabeza 3/4 mirando hacia f (+1 der, -1 izq). r = radio del cráneo."""
    L_ = lambda c: tuple(int(v * (.4 + .6 * lite)) for v in c)
    sk = L_(K.get('skin', SK)); hair = L_(K['hair'])
    # cuello
    capsule(cv, (hx - f * .3 * r, hy + .5 * r), (hx - f * .1 * r, hy + 1.5 * r), 1.05 * r, 1.1 * r, drk(sk, .15), OUT, 1.2)
    # cráneo + cara (perfil 3/4)
    pts = []
    for i in range(20):
        t = i / 20 * TAU; px = math.cos(t) * r * .98; py = math.sin(t) * r * 1.12
        if math.sin(t) > .2: px *= 1 - .25 * (math.sin(t) - .2)        # mandíbula más estrecha
        pts.append((hx + px, hy + py))
    # perfil frontal: frente, nariz, labios, mentón
    fx = lambda v: hx + f * v * r
    front = [(fx(.92), hy - .55 * r), (fx(1.0), hy - .15 * r), (fx(1.22), hy + .28 * r), (fx(1.0), hy + .40 * r), (fx(1.02), hy + .58 * r), (fx(.95), hy + .78 * r), (fx(.82), hy + 1.02 * r), (fx(.4), hy + 1.16 * r)]
    allp = sorted(pts, key=lambda p: math.atan2(p[1] - hy, (p[0] - hx) * f))
    sil = [p for p in allp if (p[0] - hx) * f < .55 * r or p[1] < hy - .6 * r] + front
    sil = sorted(sil, key=lambda p: math.atan2(p[1] - hy, (p[0] - hx) * f))
    gpoly(cv, sil, lit(sk, .22) if f > 0 else drk(sk, .08), drk(sk, .28) if f > 0 else lit(sk, .18), OUT, 1.4, gloss=.06, horiz=True)
    gdot(cv, fx(.55), hy + .35 * r, .38 * r, (220, 120, 100), 40)                  # mejilla
    cv.poly([(fx(.95), hy + .2 * r), (fx(1.2), hy + .3 * r), (fx(1.0), hy + .42 * r), (fx(.86), hy + .36 * r)], drk(sk, .18))   # nariz (sombra)
    # oreja
    ex = hx - f * .12 * r; cv.ell(ex - .2 * r, hy - .05 * r, ex + .2 * r, hy + .42 * r, drk(sk, .12), OUT, 1)
    cv.ell(ex - .08 * r, hy + .06 * r, ex + .08 * r, hy + .3 * r, drk(sk, .35))
    # ojo
    ey = hy + .02 * r; exx = fx(.62 + look * .05)
    cv.poly([(exx - .2 * r, ey), (exx, ey - .1 * r), (exx + f * .2 * r if f > 0 else exx + .2 * r, ey), (exx, ey + .08 * r)], (236, 230, 222))
    ix = exx + f * .06 * r; cv.ell(ix - .085 * r, ey - .085 * r, ix + .085 * r, ey + .085 * r, (60, 40, 26)); cv.ell(ix - .045 * r, ey - .045 * r, ix + .045 * r, ey + .045 * r, (10, 8, 6))
    cv.ln([(exx - .22 * r, ey - .02 * r), (exx, ey - .12 * r), (exx + .22 * r, ey - .03 * r)], (30, 20, 16), max(1, .07 * r))
    br = drk(hair, .1) if K['hair'][0] < 140 else (150, 140, 130)
    cv.ln([(exx - .26 * r, ey - .25 * r), (exx, ey - .33 * r), (exx + f * .26 * r if f > 0 else exx + .26 * r, ey - .25 * r)], br, max(1.5, .11 * r))
    # bigote / barba / boca
    st = K.get('stache')
    my = hy + .56 * r
    if st == 'beard':
        cv.poly([(fx(.15), hy + .35 * r), (fx(.98), my - .06 * r), (fx(.9), hy + 1.0 * r), (fx(.55), hy + 1.38 * r), (fx(.1), hy + 1.1 * r)], drk(hair, .05))
    if st in ('thick', 'walrus', 'beard'):
        w_ = .55 if st != 'walrus' else .65
        cv.poly([(fx(1.02), my - .1 * r), (fx(1.06), my + .04 * r), (fx(1.0 - w_), my + (.16 if st == 'walrus' else .1) * r), (fx(.95 - w_ * 1.1), my + .02 * r), (fx(.5), my - .1 * r)], drk(hair, .15) if st != 'walrus' else (170, 166, 160))
    elif st == 'thin':
        cv.ln([(fx(.55), my - .02 * r), (fx(1.0), my - .06 * r)], drk(hair, .1), max(1, .12 * r))
    cv.ln([(fx(.7), my + .2 * r), (fx(.98), my + .16 * r)], (90, 40, 36), max(1, .07 * r))
    if K.get('scar'):
        for j in range(3): cv.ln([(fx(.25 + j * .1), hy + (.12 + j * .1) * r), (fx(.45 + j * .1), hy + (.5 + j * .1) * r)], drk(sk, .3), max(1, .07 * r))
    if K.get('glasses'):
        cv.ell(exx - .26 * r, ey - .22 * r, exx + .26 * r, ey + .2 * r, None, (30, 26, 24), max(1, .07 * r)); cv.ln([(exx - .26 * r, ey), (hx - f * .1 * r, ey - .05 * r)], (30, 26, 24), max(1, .06 * r))
    if K.get('cigar'):
        c0 = (fx(.92), my + .2 * r); c1 = (fx(1.55), my + .36 * r); cv.ln([c0, c1], (110, 66, 34), max(2, .17 * r)); cv.ln([c0, c1], (150, 96, 52, 160), max(1, .06 * r))
        gdot(cv, c1[0], c1[1], .2 * r, (255, 120, 40), 200); cv.ell(c1[0] - .07 * r, c1[1] - .07 * r, c1[0] + .07 * r, c1[1] + .07 * r, (255, 180, 80))
        for q in range(5): t_ = (a * .5 + q / 5) % 1; sx_ = c1[0] + f * math.sin(t_ * 6 + q) * .3 * r; sy_ = c1[1] - t_ * 2.2 * r; rr_ = (.1 + t_ * .35) * r; cv.ell(sx_ - rr_, sy_ - rr_, sx_ + rr_, sy_ + rr_, (200, 200, 205, int(70 * (1 - t_))))
    # pelo
    hat = K.get('hat')
    if K.get('bald'):
        cv.poly([(hx - f * .98 * r, hy - .05 * r), (hx - f * .9 * r, hy - .55 * r), (hx - f * .3 * r, hy - .45 * r), (hx - f * .3 * r, hy + .2 * r)], hair)
    else:
        hp = [(hx - f * 1.02 * r, hy + .35 * r), (hx - f * 1.05 * r, hy - .5 * r), (hx - f * .5 * r, hy - 1.12 * r), (hx + f * .4 * r, hy - 1.18 * r), (hx + f * .95 * r, hy - .7 * r), (hx + f * .9 * r, hy - .48 * r),
              (hx + f * .3 * r, hy - .62 * r), (hx - f * .05 * r, hy - .3 * r), (hx - f * .3 * r, hy + .05 * r), (hx - f * .45 * r, hy + .35 * r)]
        gpoly(cv, hp, lit(hair, .25), drk(hair, .35), OUT, 1.2, gloss=.18, gpos=.2)
        for i in range(4): t = -.9 + i * .3; cv.ln([(hx + f * t * r, hy - .95 * r + abs(t) * .2 * r), (hx + f * (t - .3) * r, hy - .55 * r)], lit(hair, .3) + (110,), max(1, .06 * r))
    if hat == 'cap':
        gpoly(cv, [(hx - f * 1.08 * r, hy - .35 * r), (hx - f * .9 * r, hy - 1.15 * r), (hx + f * .6 * r, hy - 1.28 * r), (hx + f * 1.05 * r, hy - .62 * r), (hx + f * 1.55 * r, hy - .48 * r), (hx + f * .9 * r, hy - .4 * r)], L_((72, 70, 72)), L_((30, 30, 32)), OUT, 1.4, gloss=.15)
    elif hat == 'bowler':
        cv.ell(hx - 1.35 * r, hy - .72 * r, hx + 1.35 * r, hy - .42 * r, L_((24, 22, 22)), OUT, 1)
        gpoly(cv, [(hx + math.cos(t) * .98 * r, hy - .6 * r - abs(math.sin(t)) * .85 * r) for t in [i / 12 * math.pi for i in range(13)]], L_((60, 56, 54)), L_((16, 14, 14)), OUT, 1.2, horiz=True)
    elif hat == 'wide':
        cv.ell(hx - 1.7 * r, hy - .82 * r, hx + 1.7 * r, hy - .46 * r, L_((30, 28, 30)), OUT, 1)
        gpoly(cv, [(hx - .95 * r, hy - .66 * r), (hx + .95 * r, hy - .66 * r), (hx + .8 * r, hy - 1.45 * r), (hx - .8 * r, hy - 1.45 * r)], L_((64, 60, 60)), L_((20, 18, 20)), OUT, 1.2, horiz=True)
    elif hat == 'kepi':
        gpoly(cv, [(hx - f * .95 * r, hy - .5 * r), (hx + f * .95 * r, hy - .55 * r), (hx + f * .78 * r, hy - 1.42 * r), (hx - f * .8 * r, hy - 1.38 * r)], L_((40, 46, 80)), L_((16, 18, 30)), OUT, 1.2, horiz=True)
        cv.poly([(hx + f * .5 * r, hy - .5 * r), (hx + f * 1.55 * r, hy - .36 * r), (hx + f * .9 * r, hy - .62 * r)], (12, 12, 14)); cv.ln([(hx - f * .95 * r, hy - .62 * r), (hx + f * .95 * r, hy - .66 * r)], (226, 190, 96), max(1, .1 * r))
    elif hat == 'fedora':
        hc = L_(K.get('hatc', (70, 66, 64))); bd = L_(K.get('band', (24, 20, 20)))
        cv.ell(hx - 1.6 * r + f * .15 * r, hy - .82 * r, hx + 1.6 * r + f * .15 * r, hy - .44 * r, drk(hc, .25), OUT, 1)
        gpoly(cv, [(hx - .98 * r, hy - .64 * r), (hx + .98 * r, hy - .64 * r), (hx + .86 * r, hy - 1.32 * r), (hx + .32 * r, hy - 1.46 * r), (hx + f * .05 * r, hy - 1.3 * r), (hx - .32 * r, hy - 1.46 * r), (hx - .86 * r, hy - 1.32 * r)], lit(hc, .15), drk(hc, .35), OUT, 1.2, gloss=.15, horiz=True)
        cv.poly([(hx - .98 * r, hy - .64 * r), (hx + .98 * r, hy - .64 * r), (hx + .94 * r, hy - .84 * r), (hx - .94 * r, hy - .84 * r)], bd)
        cv.poly([(hx - 1.6 * r + f * .15 * r, hy - .63 * r), (hx + 1.6 * r + f * .15 * r, hy - .63 * r), (hx + .9 * r, hy - .5 * r), (hx - .9 * r, hy - .5 * r)], drk(hc, .1))
    elif hat == 'bicorne':
        gpoly(cv, [(hx - 1.8 * r, hy - .62 * r), (hx + 1.8 * r, hy - .62 * r), (hx + 1.1 * r, hy - 1.1 * r), (hx, hy - 1.55 * r), (hx - 1.1 * r, hy - 1.1 * r)], L_((30, 30, 36)), L_((6, 6, 8)), OUT, 1.3, gloss=.2)
        cv.ell(hx - .25 * r, hy - 1.2 * r, hx + .25 * r, hy - .8 * r, (40, 80, 160)); cv.ell(hx - .13 * r, hy - 1.08 * r, hx + .13 * r, hy - .92 * r, (200, 30, 30))
    return

def bust(cv, x, y, s, kind='peru', profile=False, a=0.0, sepia=False, lite=1.0, look=0.0, blink=True, mouth=0.0):
    """Retrato grande frontal (o de perfil). (x,y)=centro de la cabeza, s=radio de la cabeza en px."""
    K = KINDS[kind]; r = s
    tone = (lambda c: (int(sum(c) / 3 * 1.1), int(sum(c) / 3 * .95), int(sum(c) / 3 * .78))) if sepia else (lambda c: c)
    L_ = lambda c: tone(tuple(int(v * (.4 + .6 * lite)) for v in c))
    sk, hair, coat = L_(K.get('skin', SK)), L_(K['hair']), L_(K['coat'] if not K.get('smock') else (60, 56, 54))
    if profile:
        f = 1
        gpoly(cv, [(x - 2.4 * r, y + 3.6 * r), (x - 1.8 * r, y + 1.9 * r), (x - .3 * r, y + 1.6 * r), (x + 1.1 * r, y + 1.9 * r), (x + 1.8 * r, y + 3.6 * r)], lit(coat, .1), drk(coat, .4), OUT, 2, horiz=True)
        cv.poly([(x - .2 * r, y + 1.5 * r), (x + .75 * r, y + 1.55 * r), (x + .9 * r, y + 2.0 * r), (x - .1 * r, y + 2.05 * r)], L_((230, 226, 214)))
        capsule(cv, (x + .05 * r, y + .7 * r), (x + .15 * r, y + 1.65 * r), .8 * r, .85 * r, drk(sk, .2), OUT, 1.5)
        sil = [(x - .95 * r, y + .1 * r), (x - 1.0 * r, y - .55 * r), (x - .6 * r, y - 1.05 * r), (x + .1 * r, y - 1.2 * r), (x + .75 * r, y - .9 * r), (x + .95 * r, y - .45 * r), (x + 1.0 * r, y - .2 * r),
               (x + .98 * r, y + .02 * r), (x + 1.28 * r, y + .38 * r), (x + 1.02 * r, y + .5 * r), (x + 1.06 * r, y + .66 * r), (x + 1.0 * r, y + .82 * r), (x + 1.02 * r, y + .96 * r), (x + .85 * r, y + 1.15 * r),
               (x + .45 * r, y + 1.2 * r), (x + .1 * r, y + 1.0 * r), (x - .3 * r, y + .8 * r), (x - .7 * r, y + .55 * r)]
        gpoly(cv, sil, lit(sk, .2), drk(sk, .3), OUT, 1.8, gloss=.06, horiz=True)
        cv.ell(x - .2 * r, y - .05 * r, x + .12 * r, y + .45 * r, drk(sk, .15), OUT, 1.2); cv.ell(x - .1 * r, y + .08 * r, x + .03 * r, y + .32 * r, drk(sk, .4))
        ex, ey = x + .72 * r, y - .02 * r
        cv.poly([(ex - .12 * r, ey), (ex + .12 * r, ey - .07 * r), (ex + .16 * r, ey + .03 * r), (ex, ey + .07 * r)], (232, 226, 216)); cv.ell(ex + .02 * r, ey - .07 * r, ex + .14 * r, ey + .05 * r, (40, 28, 20))
        cv.ln([(ex - .2 * r, ey - .26 * r), (ex + .25 * r, ey - .24 * r)], drk(hair, .1), max(2, .1 * r))
        cv.ln([(x + 1.0 * r, y + .76 * r), (x + .82 * r, y + .78 * r)], (90, 40, 34), max(1.5, .05 * r)); shade(cv, [(x + .3 * r, y + .7 * r), (x + .9 * r, y + .9 * r), (x + .5 * r, y + 1.15 * r)], drk(sk, .4), 80, r * .08)
        if K.get('stache') in ('thick', 'walrus'): cv.poly([(x + 1.0 * r, y + .5 * r), (x + 1.1 * r, y + .62 * r), (x + .62 * r, y + .7 * r), (x + .58 * r, y + .58 * r)], drk(hair, .1))
        hp = smooth([(x - 1.04 * r, y + .25 * r), (x - 1.08 * r, y - .55 * r), (x - .6 * r, y - 1.12 * r), (x + .15 * r, y - 1.26 * r), (x + .8 * r, y - .95 * r), (x + .92 * r, y - .62 * r), (x + .35 * r, y - .72 * r), (x - .05 * r, y - .5 * r), (x - .35 * r, y - .1 * r), (x - .55 * r, y + .3 * r)], 4)
        gpoly(cv, hp, lit(hair, .25), drk(hair, .35), OUT, 1.5, gloss=.2, gpos=.2)
        return
    # ---- frontal ----
    gpoly(cv, smooth([(x - 2.6 * r, y + 3.8 * r), (x - 2.45 * r, y + 2.3 * r), (x - 1.9 * r, y + 1.72 * r), (x - .8 * r, y + 1.42 * r), (x + .8 * r, y + 1.42 * r), (x + 1.9 * r, y + 1.72 * r), (x + 2.45 * r, y + 2.3 * r), (x + 2.6 * r, y + 3.8 * r)], 4), lit(coat, .12), drk(coat, .45), OUT, 2, gloss=.08, horiz=True)
    if kind != 'peru_p':
        cv.poly([(x - .55 * r, y + 1.3 * r), (x + .55 * r, y + 1.3 * r), (x + .34 * r, y + 2.2 * r), (x, y + 1.85 * r), (x - .34 * r, y + 2.2 * r)], L_((236, 232, 222)))
        cv.poly([(x - .15 * r, y + 1.55 * r), (x + .15 * r, y + 1.55 * r), (x + .2 * r, y + 2.9 * r), (x - .2 * r, y + 2.9 * r)], L_((30, 26, 30)))
        cv.poly([(x - .8 * r, y + 1.45 * r), (x - .3 * r, y + 2.4 * r), (x - .5 * r, y + 3.8 * r), (x - 1.3 * r, y + 1.9 * r)], drk(coat, .3)); cv.poly([(x + .8 * r, y + 1.45 * r), (x + .3 * r, y + 2.4 * r), (x + .5 * r, y + 3.8 * r), (x + 1.3 * r, y + 1.9 * r)], drk(coat, .25))
        shade(cv, [(x - .5 * r, y + 1.0 * r), (x + .5 * r, y + 1.0 * r), (x + .4 * r, y + 1.4 * r), (x - .4 * r, y + 1.4 * r)], (40, 24, 16), 120, r * .08)
    if K.get('pin'):
        for i in range(-11, 12):
            dx = i * .22 * r; ty = y + 1.45 * r + (abs(dx) / (2.45 * r)) ** 2 * .9 * r + .12 * r
            if abs(dx) > .5 * r or i % 2: cv.ln([(x + dx, ty), (x + dx * 1.06, y + 3.8 * r)], lit(coat, .3) + (110,), max(1, .025 * r))
    if K.get('tie'): gpoly(cv, [(x - .15 * r, y + 1.55 * r), (x + .15 * r, y + 1.55 * r), (x + .22 * r, y + 2.8 * r), (x, y + 3.0 * r), (x - .22 * r, y + 2.8 * r)], lit(L_(K['tie']), .2), drk(L_(K['tie']), .3), None, horiz=True)
    capsule(cv, (x, y + .7 * r), (x, y + 1.5 * r), .82 * r * (1.2 if K.get('stout') else 1), .9 * r * (1.2 if K.get('stout') else 1), drk(sk, .18), OUT, 1.5)
    # orejas
    for sx in (-1, 1): cv.ell(x + sx * .98 * r - .2 * r, y - .12 * r, x + sx * .98 * r + .2 * r, y + .42 * r, drk(sk, .1 if sx < 0 else .25), OUT, 1.2)
    sil = []
    for i in range(32):
        t = i / 32 * TAU; px = math.cos(t) * r; py = math.sin(t) * r * 1.22
        if py > 0: px *= 1 - (.18 if K.get('stout') else .3) * (py / (1.22 * r)) ** 1.6
        if K.get('stout'): px *= 1.08
        sil.append((x + px, y + py - .05 * r))
    gpoly(cv, sil, lit(sk, .26), drk(sk, .34), OUT, 1.8, gloss=.06, gpos=.32, horiz=True)
    shade(cv, [(x + .35 * r, y - .9 * r), (x + .98 * r, y - .4 * r), (x + .85 * r, y + .7 * r), (x + .35 * r, y + 1.1 * r), (x + .62 * r, y + .2 * r)], drk(sk, .45), 110, r * .1)
    shade(cv, [(x - .3 * r, y + .95 * r), (x + .3 * r, y + .95 * r), (x + .2 * r, y + 1.12 * r), (x - .2 * r, y + 1.12 * r)], drk(sk, .4), 70, r * .06)
    for sx in (-1, 1): gdot(cv, x + sx * .55 * r, y + .42 * r, .32 * r, (220, 110, 90), 34)
    # ojos
    ey = y + .02 * r
    for sx in (-1, 1):
        ex = x + sx * .4 * r + look * .05 * r
        shade(cv, [(ex - .3 * r, ey - .16 * r), (ex + .3 * r, ey - .16 * r), (ex + .26 * r, ey + .12 * r), (ex - .26 * r, ey + .12 * r)], drk(sk, .4), 90, r * .06)
        bl = blink and (a % 3.1) < .12
        if not bl:
            cv.poly([(ex - .22 * r, ey), (ex - .06 * r, ey - .09 * r), (ex + .12 * r, ey - .08 * r), (ex + .22 * r, ey + .01 * r), (ex + .05 * r, ey + .08 * r), (ex - .12 * r, ey + .07 * r)], L_((236, 230, 222)))
            ix = ex + look * .08 * r; cv.ell(ix - .085 * r, ey - .085 * r, ix + .085 * r, ey + .08 * r, L_((80, 52, 30))); cv.ell(ix - .045 * r, ey - .045 * r, ix + .045 * r, ey + .04 * r, (10, 8, 6))
            cv.ell(ix - .045 * r, ey - .06 * r, ix - .005 * r, ey - .02 * r, (255, 255, 255, 220))
        cv.ln([(ex - .24 * r, ey + .01 * r), (ex - .06 * r, ey - .1 * r), (ex + .12 * r, ey - .09 * r), (ex + .24 * r, ey + .01 * r)], (30, 20, 16), max(1.5, .05 * r))
        bw = drk(hair, .1) if K['hair'][0] < 140 else (150, 140, 130)
        gpoly(cv, [(ex - .3 * r, ey - .2 * r), (ex - .05 * r, ey - .32 * r), (ex + .3 * r, ey - .27 * r), (ex + .3 * r, ey - .21 * r), (ex - .05 * r, ey - .25 * r), (ex - .3 * r, ey - .14 * r)] if sx < 0 else
              [(ex + .3 * r, ey - .2 * r), (ex + .05 * r, ey - .32 * r), (ex - .3 * r, ey - .27 * r), (ex - .3 * r, ey - .21 * r), (ex + .05 * r, ey - .25 * r), (ex + .3 * r, ey - .14 * r)], lit(bw, .1), drk(bw, .2), None)
    # nariz
    shade(cv, [(x + .02 * r, y - .02 * r), (x + .1 * r, y + .05 * r), (x + .17 * r, y + .42 * r), (x + .03 * r, y + .48 * r)], drk(sk, .45), 120, r * .04)
    shade(cv, [(x - .18 * r, y + .5 * r), (x + .18 * r, y + .5 * r), (x + .1 * r, y + .58 * r), (x - .1 * r, y + .58 * r)], drk(sk, .45), 90, r * .03)
    cv.ln([(x - .16 * r, y + .47 * r), (x - .05 * r, y + .53 * r), (x + .07 * r, y + .53 * r), (x + .18 * r, y + .46 * r)], drk(sk, .45), max(1.5, .05 * r))
    cv.ell(x - .13 * r, y + .44 * r, x - .05 * r, y + .5 * r, drk(sk, .6)); cv.ell(x + .05 * r, y + .44 * r, x + .13 * r, y + .5 * r, drk(sk, .6))
    gdot(cv, x - .03 * r, y + .3 * r, .08 * r, (255, 240, 220), 70)
    # boca y bigote
    my = y + .72 * r
    gpoly(cv, [(x - .26 * r, my), (x, my - .03 * r), (x + .26 * r, my), (x, my + (.1 + mouth * .2) * r)], L_((150, 76, 66)), L_((110, 50, 44)), None)
    cv.ln([(x - .27 * r, my), (x, my + .02 * r), (x + .27 * r, my)], (70, 30, 26), max(1.5, .05 * r))
    st = K.get('stache')
    if st == 'beard':
        gpoly(cv, [(x - .9 * r, y + .3 * r), (x - .5 * r, y + .9 * r), (x, y + 1.45 * r), (x + .5 * r, y + .9 * r), (x + .9 * r, y + .3 * r), (x + .8 * r, y + 1.0 * r), (x, y + 1.55 * r), (x - .8 * r, y + 1.0 * r)], lit(hair, .1), drk(hair, .3), OUT, 1)
    if st in ('thick', 'walrus', 'beard'):
        sc = (170, 166, 160) if st == 'walrus' else hair
        gpoly(cv, [(x - .05 * r, my - .14 * r), (x - .3 * r, my - .16 * r), (x - .5 * r, my + .02 * r), (x - .62 * r, my + .1 * r), (x - .44 * r, my - .02 * r), (x - .2 * r, my - .03 * r), (x, my - .07 * r),
                   (x + .2 * r, my - .03 * r), (x + .44 * r, my - .02 * r), (x + .62 * r, my + .1 * r), (x + .5 * r, my + .02 * r), (x + .3 * r, my - .16 * r), (x + .05 * r, my - .14 * r)], lit(sc, .2), drk(sc, .3), OUT, 1, horiz=True)
    elif st == 'thin': cv.ln([(x - .3 * r, my - .07 * r), (x + .3 * r, my - .07 * r)], drk(hair, .1), max(1.5, .06 * r))
    if K.get('scar'):
        for j in range(3):
            p0 = (x + (.56 + j * .09) * r, y + (.1 + j * .15) * r); p1 = (x + (.84 + j * .05) * r, y + (.42 + j * .16) * r)
            cv.ln([p0, p1], (150, 82, 72), max(2, .06 * r)); cv.ln([(p0[0] - .02 * r, p0[1] + .025 * r), (p1[0] - .02 * r, p1[1] + .025 * r)], lit(sk, .35) + (180,), max(1, .025 * r))
    if K.get('cigar'):
        c0 = (x + .12 * r, my + .02 * r); c1 = (x + .95 * r, my + .22 * r)
        capsule(cv, c0, c1, .085 * r, .1 * r, (112, 68, 36), OUT, 1.2); cv.ln([(c0[0], c0[1] - .03 * r), (c1[0], c1[1] - .04 * r)], (160, 110, 64, 150), max(1, .03 * r))
        cv.ln([(x + .42 * r, my + .06 * r), (x + .42 * r, my + .16 * r)], (200, 170, 60), max(2, .07 * r))
        gdot(cv, c1[0], c1[1], .25 * r, (255, 110, 30), 180); cv.ell(c1[0] - .08 * r, c1[1] - .09 * r, c1[0] + .08 * r, c1[1] + .09 * r, (255, 170, 70), (120, 40, 10), 1)
        for q in range(7): t_ = (a * .35 + q / 7) % 1; sx_ = c1[0] + math.sin(t_ * 5 + q) * .35 * r + t_ * .3 * r; sy_ = c1[1] - t_ * 3.2 * r; rr_ = (.12 + t_ * .5) * r; cv.ell(sx_ - rr_, sy_ - rr_, sx_ + rr_, sy_ + rr_, (210, 210, 215, int(60 * (1 - t_))))
    # pelo
    if K.get('bald'):
        for sx in (-1, 1): gpoly(cv, [(x + sx * 1.02 * r, y + .3 * r), (x + sx * 1.04 * r, y - .4 * r), (x + sx * .85 * r, y - .75 * r), (x + sx * .8 * r, y - .2 * r)], lit(hair, .2), drk(hair, .3), None)
    elif kind == 'picasso':
        gpoly(cv, [(x - 1.04 * r, y - .1 * r), (x - 1.0 * r, y - .8 * r), (x - .3 * r, y - 1.3 * r), (x + .6 * r, y - 1.2 * r), (x + 1.04 * r, y - .6 * r), (x + 1.0 * r, y - .1 * r), (x + .85 * r, y - .55 * r), (x + .1 * r, y - .5 * r), (x - .45 * r, y - .25 * r), (x - .8 * r, y - .55 * r)], lit(hair, .3), drk(hair, .2), OUT, 1.4, gloss=.25, gpos=.2)
    else:
        gpoly(cv, smooth([(x - 1.06 * r, y + .1 * r), (x - 1.08 * r, y - .7 * r), (x - .55 * r, y - 1.36 * r), (x + .5 * r, y - 1.38 * r), (x + 1.08 * r, y - .72 * r), (x + 1.06 * r, y + .1 * r), (x + .94 * r, y - .45 * r), (x + .5 * r, y - .74 * r),
                   (x - .1 * r, y - .8 * r), (x - .25 * r, y - .66 * r), (x - .7 * r, y - .7 * r), (x - .95 * r, y - .4 * r)], 4), lit(hair, .28), drk(hair, .3), OUT, 1.4, gloss=.22, gpos=.2)
        for i in range(6): t = -.8 + i * .32; cv.ln([(x + t * r, y - 1.1 * r + abs(t) * .3 * r), (x + (t + .25) * r, y - .78 * r)], lit(hair, .35) + (90,), max(1, .05 * r))
    hat = K.get('hat')
    if hat == 'bowler':
        cv.ell(x - 1.55 * r, y - 1.02 * r, x + 1.55 * r, y - .7 * r, L_((26, 24, 24)), OUT, 1.5)
        gpoly(cv, [(x + math.cos(t) * 1.1 * r, y - .9 * r - abs(math.sin(t)) * 1.0 * r) for t in [i / 16 * math.pi for i in range(17)]], L_((70, 66, 64)), L_((16, 14, 14)), OUT, 1.5, horiz=True)
    elif hat == 'fedora':
        hc = L_(K.get('hatc', (70, 66, 64))); bd = L_(K.get('band', (24, 20, 20)))
        shade(cv, [(x - 1.0 * r, y - 0.52 * r), (x + 1.0 * r, y - 0.52 * r), (x + .95 * r, y - -0.08 * r), (x - .95 * r, y - -0.08 * r)], (20, 12, 8), 120, r * .12)
        cv.ell(x - 1.85 * r, y - 0.90 * r, x + 1.85 * r, y - 0.44 * r, drk(hc, .3), OUT, 1.5)
        gpoly(cv, [(x - 1.08 * r, y - 0.68 * r), (x + 1.08 * r, y - 0.68 * r), (x + .98 * r, y - 1.54 * r), (x + .4 * r, y - 1.72 * r), (x, y - 1.54 * r), (x - .4 * r, y - 1.72 * r), (x - .98 * r, y - 1.54 * r)], lit(hc, .18), drk(hc, .4), OUT, 1.5, gloss=.18, horiz=True)
        cv.ln([(x, y - 1.54 * r), (x, y - 1.02 * r)], drk(hc, .3), max(1, .04 * r))
        cv.poly([(x - 1.08 * r, y - 0.68 * r), (x + 1.08 * r, y - 0.68 * r), (x + 1.04 * r, y - 0.94 * r), (x - 1.04 * r, y - 0.94 * r)], bd)
        gpoly(cv, [(x - 1.85 * r, y - 0.68 * r)] + [(x + math.cos(t) * 1.85 * r, y - 0.67 * r + math.sin(t) * .25 * r) for t in [i / 16 * math.pi for i in range(17)]][::-1] + [(x + 1.85 * r, y - 0.68 * r)], lit(hc, .05), drk(hc, .35), OUT, 1.2, horiz=True)
    elif hat == 'kepi':
        gpoly(cv, [(x - 1.05 * r, y - .7 * r), (x + 1.05 * r, y - .7 * r), (x + .9 * r, y - 1.7 * r), (x - .9 * r, y - 1.7 * r)], L_((44, 50, 86)), L_((16, 18, 30)), OUT, 1.5, horiz=True)
        cv.poly([(x - 1.0 * r, y - .72 * r), (x + 1.0 * r, y - .72 * r), (x + .7 * r, y - .45 * r), (x - .7 * r, y - .45 * r)], (12, 12, 14)); cv.ln([(x - 1.0 * r, y - .84 * r), (x + 1.0 * r, y - .84 * r)], (226, 190, 96), max(1, .08 * r))
