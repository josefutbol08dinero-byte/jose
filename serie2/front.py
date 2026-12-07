"""Personajes SIEMPRE DE FRENTE (estilo low-poly facetado), con el rostro completo visible.
Regla del canal: nada de perfiles ni 3/4; ojos, cejas, nariz y boca siempre visibles.

fig(cv, x, y, h, kind, a=0, arms=((8, 0), (8, 0)), mouth='smile', look=(0, 0), walk=0, brows=0, prop_l=None, prop_r=None, lite=1.0)
  (x, y) = punto entre los pies; h = estatura en px.
  arms = ((hombro_izq, codo_izq), (hombro_der, codo_der)) en grados: 0 = colgando, + = hacia fuera, 180 = arriba.
  mouth: 'smile' | 'neutral' | 'open' | 'talk' | 'sad' | 'o'
  look = (dx, dy) de las pupilas en -1..1; brows: -1 enfadado, 0 normal, 1 sorprendido.
  Devuelve las articulaciones: head, neck, hand_l, hand_r, hip, feet...
"""
import math, random
from ship import gdot
from chars import shade
def gpoly(cv, pts, c1, c2=None, out=None, ow=1.2, **k):
    cv.poly(pts, c1)
    if out: cv.ln(list(pts) + [pts[0]], out, ow)

OUT = (24, 20, 18)
def mix(c1, c2, k): return tuple(int(c1[i] + (c2[i] - c1[i]) * k) for i in range(3))
def lit(c, k): return mix(c, (255, 255, 255), k)
def drk(c, k): return mix(c, (0, 0, 0), k)

KINDS = {
    'base':   dict(shirt=(70, 140, 90), pants=(40, 54, 96), hair=(60, 44, 30), skin=(236, 200, 168), shoes=(60, 44, 36)),
}

def _limb(cv, p0, p1, w0, w1, col, shade_side=1):
    """Panel facetado (brazo/pierna) de p0 a p1 con dos tonos."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
    a = (p0[0] + nx * w0 / 2, p0[1] + ny * w0 / 2); b = (p0[0] - nx * w0 / 2, p0[1] - ny * w0 / 2)
    c = (p1[0] - nx * w1 / 2, p1[1] - ny * w1 / 2); d = (p1[0] + nx * w1 / 2, p1[1] + ny * w1 / 2)
    m0 = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); m1 = ((c[0] + d[0]) / 2, (c[1] + d[1]) / 2)
    cv.poly([a, b, c, d], OUT)
    gpoly(cv, [a, m0, m1, d], lit(col, .1), col, None)
    gpoly(cv, [m0, b, c, m1], drk(col, .18), drk(col, .28), None)
    cv.ln([a, d], OUT, 1.6); cv.ln([b, c], OUT, 1.6)

def _hand(cv, x, y, r, skin):
    pts = [(x + math.cos(t) * r, y + math.sin(t) * r * 1.08) for t in [i / 8 * 2 * math.pi + .2 for i in range(8)]]
    gpoly(cv, pts, lit(skin, .2), drk(skin, .2), OUT, 1.4)
    cv.poly([(x - r * .2, y - r * .3), (x + r * .6, y - r * .5), (x + r * .3, y + r * .4)], drk(skin, .1) + (120,))

def fig(cv, x, y, h, kind='base', a=0.0, arms=((8, 0), (8, 0)), mouth='smile', look=(0, 0), walk=0.0, brows=0, prop_l=None, prop_r=None, lite=1.0, phase=0.0, blink=True):
    K = dict(KINDS['base']); K.update(KINDS.get(kind, {}))
    u = h / 100.0
    L_ = lambda c: tuple(int(v * (.45 + .55 * lite)) for v in c)
    skin, shirt, pants, hair, shoes = L_(K['skin']), L_(K['shirt']), L_(K['pants']), L_(K['hair']), L_(K['shoes'])
    stout = K.get('stout', 1.0)
    st = math.sin(a * 6 * walk + phase) if walk else 0.0
    bob = abs(st) * 1.2 * u
    J = {}
    # sombra en el suelo
    shade(cv, [(x - 16 * u, y - 1.5 * u), (x + 16 * u, y - 1.5 * u), (x + 14 * u, y + 2.5 * u), (x - 14 * u, y + 2.5 * u)], (0, 0, 0), 90, 4 * u)
    hip_y = y - 47 * u - bob; sh_y = y - 80 * u - bob
    # ---- piernas ----
    dress = K.get('dress')
    for s in (-1, 1):
        lift = max(0, st * s) * 4 * u
        top = (x + s * 4.2 * u * stout, hip_y); bot = (x + s * 4.6 * u, y - 3.5 * u - lift)
        if not dress or True: _limb(cv, top, bot, 7 * u * stout, 5.6 * u, pants if not K.get('legs_skin') else skin)
        sx = bot[0] + s * .8 * u
        gpoly(cv, [(sx - 3.8 * u, bot[1] - 1 * u), (sx + 3.8 * u, bot[1] - 1 * u), (sx + 4.4 * u, bot[1] + 3.5 * u), (sx - 4.4 * u, bot[1] + 3.5 * u)], lit(shoes, .15), drk(shoes, .25), OUT, 1.4)
        J['foot_l' if s < 0 else 'foot_r'] = (sx, bot[1] + 3.5 * u)
    # ---- brazos (los que cuelgan van detrás del torso) ----
    sw = st * 10
    def arm_pts(s, ang, el):
        sx, sy = x + s * 12.5 * u * stout, sh_y + 3 * u
        a1 = math.radians(ang + (sw * s if walk else 0)); e = (sx + s * math.sin(a1) * 16 * u, sy + math.cos(a1) * 16 * u)
        a2 = math.radians(ang + el + (sw * s if walk else 0)); w = (e[0] + s * math.sin(a2) * 14 * u, e[1] + math.cos(a2) * 14 * u)
        return (sx, sy), e, w
    def draw_arm(s, ang, el, prop):
        sh_, e, w = arm_pts(s, ang, el); col = shirt if not K.get('jacket') else L_(K['jacket'])
        _limb(cv, sh_, e, 6 * u, 5.2 * u, col); _limb(cv, e, w, 5.2 * u, 4.6 * u, col if not K.get('short_sleeve') else skin)
        cv.ln([(w[0] - 2.4 * u, w[1]), (w[0] + 2.4 * u, w[1])], drk(col, .4), 1.5 * u)
        if prop: prop(cv, w, J)
        _hand(cv, w[0], w[1] + 2.6 * u, 3.1 * u, skin)
        J['hand_l' if s < 0 else 'hand_r'] = (w[0], w[1] + 2.6 * u)
    back = [i for i, (ang, el) in enumerate(arms) if abs(ang) < 20 and abs(ang + el) < 30]
    for i in back: draw_arm(-1 if i == 0 else 1, *arms[i], prop_l if i == 0 else prop_r)
    # ---- torso facetado ----
    tw = 13 * u * stout; bw = 11.5 * u * stout * (1.15 if dress else 1)
    hem = hip_y + (2 if not dress else 26) * u
    if K.get('robe'): hem = y - 6 * u
    top_c = sh_y - 1 * u
    body = [(x - tw + 3 * u, top_c), (x + tw - 3 * u, top_c), (x + tw, top_c + 4 * u), (x + bw, hem), (x - bw, hem), (x - tw, top_c + 4 * u)]
    tcol = shirt if not K.get('jacket') else L_(K['jacket'])
    cv.poly(body, OUT)
    gpoly(cv, [(x - tw + 3 * u, top_c), (x + tw - 3 * u, top_c), (x + tw * .62, top_c + 4 * u), (x - tw * .62, top_c + 4 * u)], lit(tcol, .28), lit(tcol, .15), None)
    gpoly(cv, [(x - tw * .62, top_c + 4 * u), (x + tw * .62, top_c + 4 * u), (x + bw * .7, hem), (x - bw * .7, hem)], lit(tcol, .08), drk(tcol, .05), None)
    gpoly(cv, [(x - tw + 3 * u, top_c), (x - tw * .62, top_c + 4 * u), (x - bw * .7, hem), (x - bw, hem), (x - tw, top_c + 4 * u)], lit(tcol, .18), tcol, None)
    gpoly(cv, [(x + tw - 3 * u, top_c), (x + tw * .62, top_c + 4 * u), (x + bw * .7, hem), (x + bw, hem), (x + tw, top_c + 4 * u)], drk(tcol, .2), drk(tcol, .3), None)
    cv.ln(body + [body[0]], OUT, 1.6)
    if K.get('pin'):
        for i in range(-5, 6): xx = x + i * tw / 6; cv.ln([(xx, top_c + 3 * u), (xx + i * .25 * u, hem - 1 * u)], lit(tcol, .3) + (110,), max(1, .3 * u))
    if K.get('jacket'):   # camisa, solapas y corbata
        sc = L_(K.get('shirt', (236, 232, 222)))
        cv.poly([(x - 3.4 * u, top_c), (x + 3.4 * u, top_c), (x + 2 * u, top_c + 14 * u), (x - 2 * u, top_c + 14 * u)], sc)
        for s in (-1, 1): gpoly(cv, [(x + s * 3.4 * u, top_c), (x + s * 7 * u, top_c + 1 * u), (x + s * 5 * u, top_c + 9 * u), (x + s * 1.4 * u, top_c + 19 * u)], drk(tcol, .1), drk(tcol, .35), OUT, 1.2)
        if K.get('tie'):
            tc = L_(K['tie']); gpoly(cv, [(x - 1.2 * u, top_c + 1 * u), (x + 1.2 * u, top_c + 1 * u), (x + 1.8 * u, top_c + 15 * u), (x, top_c + 17.5 * u), (x - 1.8 * u, top_c + 15 * u)], lit(tc, .15), drk(tc, .25), OUT, 1)
        for i in range(2): cv.ell(x + 3.3 * u - .7 * u, top_c + (21 + i * 6) * u - .7 * u, x + 3.3 * u + .7 * u, top_c + (21 + i * 6) * u + .7 * u, drk(tcol, .45))
    else:
        cv.poly([(x - 2 * u, top_c + 1 * u), (x + 2 * u, top_c + 1 * u), (x, top_c + 5 * u)], drk(tcol, .35))   # cuello en V
        if K.get('tie'): tc = L_(K['tie']); gpoly(cv, [(x - 1.2 * u, top_c + 1 * u), (x + 1.2 * u, top_c + 1 * u), (x + 1.8 * u, top_c + 15 * u), (x, top_c + 17.5 * u), (x - 1.8 * u, top_c + 15 * u)], lit(tc, .15), drk(tc, .25), OUT, 1)
    if K.get('badge'): gpoly(cv, [(x - 7 * u, top_c + 8 * u), (x - 4 * u, top_c + 7 * u), (x - 4 * u, top_c + 11 * u), (x - 5.5 * u, top_c + 12.5 * u), (x - 7 * u, top_c + 11 * u)], (255, 220, 110), (180, 130, 30), OUT, 1)
    if K.get('gold'):
        for i in range(4): cv.ell(x - .8 * u, top_c + (6 + i * 7) * u - .8 * u, x + .8 * u, top_c + (6 + i * 7) * u + .8 * u, (230, 196, 100), OUT, .8)
    if K.get('belt'): cv.rr(x - bw, hem - 3 * u, x + bw, hem - 1 * u, 1, drk(pants, .5)); cv.rr(x - 1.5 * u, hem - 3.3 * u, x + 1.5 * u, hem - .7 * u, 1, (200, 180, 100))
    if K.get('apron'): ac = L_(K['apron']); gpoly(cv, [(x - 7 * u, top_c + 12 * u), (x + 7 * u, top_c + 12 * u), (x + 9 * u, hem + 6 * u), (x - 9 * u, hem + 6 * u)], lit(ac, .1), drk(ac, .2), OUT, 1.2)
    if K.get('number'):
        cv.rr(x + 2 * u, top_c + 8 * u, x + 10 * u, top_c + 12 * u, 1, (240, 240, 236), OUT, 1); cv.d.text(cv.P(x + 6 * u, top_c + 10 * u), K['number'], fill=(20, 20, 20), anchor='mm', font=_font(max(6, int(2.6 * u))))
    if K.get('hood'):
        hc_ = drk(tcol, .18); cv.poly([(x - 9 * u, top_c + .5 * u), (x - 6.5 * u, top_c - 2.5 * u), (x + 6.5 * u, top_c - 2.5 * u), (x + 9 * u, top_c + .5 * u), (x + 4.5 * u, top_c + 4.5 * u), (x - 4.5 * u, top_c + 4.5 * u)], hc_)
        cv.ln([(x - 9 * u, top_c + .5 * u), (x - 4.5 * u, top_c + 4.5 * u), (x + 4.5 * u, top_c + 4.5 * u), (x + 9 * u, top_c + .5 * u)], OUT, 1.2)
        for s_ in (-1, 1): cv.ln([(x + s_ * 2.4 * u, top_c + 4 * u), (x + s_ * 2.6 * u, top_c + 13 * u)], (236, 236, 236), max(1, .5 * u))
        cv.poly([(x - 7 * u, hem - 12 * u), (x + 7 * u, hem - 12 * u), (x + 8 * u, hem - 4 * u), (x - 8 * u, hem - 4 * u)], drk(tcol, .1)); cv.ln([(x - 7 * u, hem - 12 * u), (x + 7 * u, hem - 12 * u)], drk(tcol, .35), 1.2)
    J.update(hip=(x, hip_y), chest=(x, top_c + 10 * u), neck=(x, sh_y - 3 * u))
    # ---- brazos delanteros ----
    for i in range(2):
        if i not in back: draw_arm(-1 if i == 0 else 1, *arms[i], prop_l if i == 0 else prop_r)
    # ---- cabeza ----
    uh = u * K.get('head', 1.32)
    head(cv, x, sh_y - 11.2 * uh, uh, K, a, mouth, look, brows, L_, blink)
    J['head'] = (x, sh_y - 11.2 * uh); J['u'] = u; J['uh'] = uh
    return J

_FC = {}
def _font(sz):
    from PIL import ImageFont
    if sz not in _FC: _FC[sz] = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', sz)
    return _FC[sz]

def head(cv, x, y, u, K, a=0.0, mouth='smile', look=(0, 0), brows=0, L_=lambda c: c, blink=True):
    """Cabeza frontal facetada. (x, y) = centro de la cara."""
    skin, hair = L_(K['skin']), L_(K['hair'])
    wd = 7.6 * u * K.get('face_w', 1.0)
    # cuello
    gpoly(cv, [(x - 3 * u, y + 6 * u), (x + 3 * u, y + 6 * u), (x + 3.2 * u, y + 12 * u), (x - 3.2 * u, y + 12 * u)], drk(skin, .12), drk(skin, .3), OUT, 1.2)
    # orejas
    for s in (-1, 1): gpoly(cv, [(x + s * wd, y - 2 * u), (x + s * (wd + 1.8 * u), y - 1.4 * u), (x + s * (wd + 1.6 * u), y + 2.6 * u), (x + s * wd, y + 3 * u)], skin if s < 0 else drk(skin, .15), drk(skin, .25), OUT, 1.2)
    # cara: frente ancha, mandíbula facetada, mentón plano
    jaw = K.get('jaw', 1.0)
    face = [(x - wd, y - 8.5 * u), (x + wd, y - 8.5 * u), (x + wd, y + 2.5 * u), (x + wd * .72 * jaw, y + 7.2 * u), (x + wd * .35, y + 9 * u), (x - wd * .35, y + 9 * u), (x - wd * .72 * jaw, y + 7.2 * u), (x - wd, y + 2.5 * u)]
    cv.poly(face, OUT)
    gpoly(cv, [(x - wd, y - 8.5 * u), (x, y - 8.5 * u), (x, y + 9 * u), (x - wd * .35, y + 9 * u), (x - wd * .72 * jaw, y + 7.2 * u), (x - wd, y + 2.5 * u)], lit(skin, .12), skin, None)
    gpoly(cv, [(x, y - 8.5 * u), (x + wd, y - 8.5 * u), (x + wd, y + 2.5 * u), (x + wd * .72 * jaw, y + 7.2 * u), (x + wd * .35, y + 9 * u), (x, y + 9 * u)], drk(skin, .04), drk(skin, .12), None)
    cv.poly([(x - wd, y + 2.5 * u), (x - wd * .72 * jaw, y + 7.2 * u), (x - wd * .35, y + 9 * u), (x - wd * .3, y + 6.5 * u)], drk(skin, .06) + (140,))
    cv.poly([(x + wd, y + 2.5 * u), (x + wd * .72 * jaw, y + 7.2 * u), (x + wd * .35, y + 9 * u), (x + wd * .3, y + 6.5 * u)], drk(skin, .2) + (160,))
    cv.ln(face + [face[0]], OUT, 1.5)
    for s in (-1, 1): gdot(cv, x + s * 4.4 * u, y + 3 * u, 1.8 * u, (230, 120, 110), 40)
    if K.get('scar'):
        for j in range(3): cv.ln([(x + (3.6 + j * .9) * u, y + (.5 + j * 1.2) * u), (x + (6 + j * .5) * u, y + (3.5 + j * 1.2) * u)], (160, 84, 74), max(1.5, .45 * u))
    # ojos
    ey = y - 1.6 * u; bl = blink and (a % 3.3) < .12
    for s in (-1, 1):
        ex = x + s * 3.3 * u
        if bl: cv.ln([(ex - 1.7 * u, ey), (ex + 1.7 * u, ey)], OUT, max(1.5, .5 * u)); continue
        cv.ell(ex - 1.8 * u, ey - 1.3 * u, ex + 1.8 * u, ey + 1.3 * u, (250, 248, 244), OUT, max(1, .3 * u))
        ix, iy = ex + look[0] * .7 * u, ey + look[1] * .4 * u; ic = K.get('eyes', (86, 58, 36))
        cv.ell(ix - 1.05 * u, iy - 1.05 * u, ix + 1.05 * u, iy + 1.05 * u, ic); cv.ell(ix - .55 * u, iy - .55 * u, ix + .55 * u, iy + .55 * u, (12, 10, 8))
        cv.ell(ix - .55 * u, iy - .7 * u, ix - .1 * u, iy - .25 * u, (255, 255, 255))
        cv.ln([(ex - 1.9 * u, ey - 1.1 * u), (ex, ey - 1.5 * u), (ex + 1.9 * u, ey - 1.1 * u)], OUT, max(1, .35 * u))
        # ceja
        bc = drk(hair, .15) if sum(K['hair']) < 450 else (140, 130, 120)
        tilt = -brows * s * .8 * u if brows < 0 else 0; lift = brows * .8 * u if brows > 0 else 0
        cv.poly([(ex - 2.2 * u, ey - 2.6 * u - lift - tilt), (ex + 2.2 * u, ey - 2.6 * u - lift + tilt), (ex + 2.2 * u, ey - 3.4 * u - lift + tilt), (ex - 2.2 * u, ey - 3.5 * u - lift - tilt)], bc)
    if K.get('glasses'):
        for s in (-1, 1): ex = x + s * 3.3 * u; cv.rr(ex - 2.5 * u, ey - 1.9 * u, ex + 2.5 * u, ey + 1.9 * u, .8 * u, (220, 230, 240, 40), (30, 26, 24), max(1.5, .4 * u))
        cv.ln([(x - .8 * u, ey - .4 * u), (x + .8 * u, ey - .4 * u)], (30, 26, 24), max(1, .35 * u))
    # nariz
    cv.ln([(x + .3 * u, y - 1 * u), (x + .9 * u, y + 2.6 * u), (x - .4 * u, y + 2.9 * u)], drk(skin, .4), max(1, .35 * u))
    cv.poly([(x + .3 * u, y - 1 * u), (x + .9 * u, y + 2.6 * u), (x + 1.4 * u, y + 2.2 * u)], drk(skin, .2) + (120,))
    # bigote / barba
    my = y + 5.2 * u; stc = K.get('stache')
    if K.get('beard'):
        bc_ = hair if not K.get('beard_col') else L_(K['beard_col'])
        gpoly(cv, [(x - wd, y + 1 * u), (x - wd * .72, y + 7.2 * u), (x - wd * .35, y + 9.6 * u), (x + wd * .35, y + 9.6 * u), (x + wd * .72, y + 7.2 * u), (x + wd, y + 1 * u), (x + wd * .6, y + 4 * u), (x + 2 * u, y + 6.5 * u), (x - 2 * u, y + 6.5 * u), (x - wd * .6, y + 4 * u)], lit(bc_, .1), drk(bc_, .2), OUT, 1.2)
    # boca
    mc = (130, 56, 50)
    m = mouth
    if m == 'talk': m = 'open' if (a * 7) % 1 < .5 else 'neutral'
    if m == 'smile': cv.ln([(x - 2 * u, my - .3 * u), (x - .8 * u, my + .6 * u), (x + .8 * u, my + .6 * u), (x + 2 * u, my - .3 * u)], mc, max(1.5, .45 * u))
    elif m == 'neutral': cv.ln([(x - 1.8 * u, my + .2 * u), (x + 1.8 * u, my + .2 * u)], mc, max(1.5, .45 * u))
    elif m == 'sad': cv.ln([(x - 2 * u, my + .8 * u), (x - .8 * u, my), (x + .8 * u, my), (x + 2 * u, my + .8 * u)], mc, max(1.5, .45 * u))
    elif m == 'open': gpoly(cv, [(x - 2.2 * u, my - .2 * u), (x + 2.2 * u, my - .2 * u), (x + 1.2 * u, my + 2 * u), (x - 1.2 * u, my + 2 * u)], (110, 40, 36), (70, 20, 20), OUT, 1); cv.rr(x - 1.6 * u, my - .2 * u, x + 1.6 * u, my + .4 * u, 0, (245, 240, 230))
    elif m == 'o': cv.ell(x - 1.2 * u, my - .6 * u, x + 1.2 * u, my + 1.6 * u, (80, 24, 22), OUT, 1)
    if stc:
        sc = hair if stc != 'gray' else (180, 176, 170)
        gpoly(cv, [(x - 2.8 * u, my - .6 * u), (x - .4 * u, my - 1.8 * u), (x + .4 * u, my - 1.8 * u), (x + 2.8 * u, my - .6 * u), (x + 2.4 * u, my + .2 * u), (x, my - .8 * u), (x - 2.4 * u, my + .2 * u)], lit(sc, .15), drk(sc, .2), OUT, 1)
    if K.get('cigar'):
        cx0, cy0 = x + 1.2 * u, my + .2 * u; cx1, cy1 = x + 6.5 * u, my + 1.6 * u
        cv.ln([(cx0, cy0), (cx1, cy1)], (110, 66, 34), max(2, 1.1 * u)); cv.ln([(x + 3 * u, cy0 + .3 * u), (x + 3 * u, cy0 + 1.2 * u)], (200, 170, 60), max(1, .5 * u))
        gdot(cv, cx1, cy1, 1.6 * u, (255, 120, 40), 200); cv.ell(cx1 - .5 * u, cy1 - .5 * u, cx1 + .5 * u, cy1 + .5 * u, (255, 180, 80))
        for q in range(6): t_ = (a * .4 + q / 6) % 1; px = cx1 + math.sin(t_ * 6 + q) * 2 * u + t_ * 2 * u; py = cy1 - t_ * 16 * u; rr = (.6 + t_ * 3) * u; cv.ell(px - rr, py - rr, px + rr, py + rr, (210, 210, 215, int(60 * (1 - t_))))
    # pelo
    hs = K.get('hairstyle', 'short')
    if hs == 'bald':
        for s in (-1, 1): gpoly(cv, [(x + s * wd, y - 1 * u), (x + s * (wd + .6 * u), y - 6 * u), (x + s * (wd - 1.5 * u), y - 6 * u), (x + s * (wd - .6 * u), y - 1 * u)], lit(hair, .15), drk(hair, .2), OUT, 1)
    elif hs == 'long':
        gpoly(cv, [(x - wd - 1.6 * u, y - 7 * u), (x - wd - 2.4 * u, y + 10 * u), (x - wd + .5 * u, y + 11 * u), (x - wd + .2 * u, y - 2 * u)], lit(hair, .1), drk(hair, .25), OUT, 1.2)
        gpoly(cv, [(x + wd + 1.6 * u, y - 7 * u), (x + wd + 2.4 * u, y + 10 * u), (x + wd - .5 * u, y + 11 * u), (x + wd - .2 * u, y - 2 * u)], drk(hair, .1), drk(hair, .35), OUT, 1.2)
        gpoly(cv, [(x - wd - 1.6 * u, y - 5 * u), (x - wd - .6 * u, y - 10.5 * u), (x + wd + .6 * u, y - 10.5 * u), (x + wd + 1.6 * u, y - 5 * u), (x + wd * .4, y - 7.6 * u), (x - wd * .6, y - 6.4 * u)], lit(hair, .2), drk(hair, .2), OUT, 1.2)
    elif hs == 'bun':
        cv.ell(x - 3.5 * u, y - 14.5 * u, x + 3.5 * u, y - 8.5 * u, hair, OUT, 1.2)
        gpoly(cv, [(x - wd - .8 * u, y - 2 * u), (x - wd - .4 * u, y - 10 * u), (x + wd + .4 * u, y - 10 * u), (x + wd + .8 * u, y - 2 * u), (x + wd * .5, y - 7 * u), (x - wd * .5, y - 7 * u)], lit(hair, .2), drk(hair, .2), OUT, 1.2)
    else:
        gpoly(cv, [(x - wd - .8 * u, y - 2 * u), (x - wd - .6 * u, y - 10.5 * u), (x - wd * .4, y - 12 * u), (x + wd * .6, y - 12 * u), (x + wd + .6 * u, y - 10.5 * u), (x + wd + .8 * u, y - 2 * u), (x + wd - .2 * u, y - 6.5 * u), (x - wd * .1, y - 7.2 * u), (x - wd * .5, y - 6.2 * u), (x - wd + .2 * u, y - 6.5 * u)],
              lit(hair, .2), drk(hair, .25), OUT, 1.4)
    # sombreros (siempre de frente)
    hat = K.get('hat'); hc = L_(K.get('hatc', (60, 56, 56)))
    if hat == 'fedora':
        shade(cv, [(x - wd, y - 8.5 * u), (x + wd, y - 8.5 * u), (x + wd, y - 4 * u), (x - wd, y - 4 * u)], (20, 12, 8), 90, 1.2 * u)
        cv.ell(x - 14 * u, y - 11.5 * u, x + 14 * u, y - 7 * u, drk(hc, .3), OUT, 1.4)
        gpoly(cv, [(x - 8.6 * u, y - 9.5 * u), (x + 8.6 * u, y - 9.5 * u), (x + 7.6 * u, y - 17 * u), (x + 3 * u, y - 18.5 * u), (x, y - 17 * u), (x - 3 * u, y - 18.5 * u), (x - 7.6 * u, y - 17 * u)], lit(hc, .18), drk(hc, .35), OUT, 1.4)
        cv.poly([(x - 8.6 * u, y - 9.5 * u), (x + 8.6 * u, y - 9.5 * u), (x + 8.3 * u, y - 11.8 * u), (x - 8.3 * u, y - 11.8 * u)], L_(K.get('band', (24, 20, 20))))
        gpoly(cv, [(x - 14 * u, y - 9.4 * u), (x + 14 * u, y - 9.4 * u), (x + 9 * u, y - 7.4 * u), (x - 9 * u, y - 7.4 * u)], lit(hc, .05), drk(hc, .3), OUT, 1.2)
    elif hat == 'cap':
        gpoly(cv, [(x - wd - .8 * u, y - 7 * u), (x - wd, y - 12 * u), (x + wd, y - 12 * u), (x + wd + .8 * u, y - 7 * u)], lit(hc, .15), drk(hc, .3), OUT, 1.3)
        gpoly(cv, [(x - wd - 1.5 * u, y - 7.4 * u), (x + wd + 1.5 * u, y - 7.4 * u), (x + wd, y - 5.4 * u), (x - wd, y - 5.4 * u)], drk(hc, .2), drk(hc, .45), OUT, 1.2)
    elif hat == 'police':
        gpoly(cv, [(x - wd - 1 * u, y - 8 * u), (x - wd - 2.5 * u, y - 15 * u), (x + wd + 2.5 * u, y - 15 * u), (x + wd + 1 * u, y - 8 * u)], lit(hc, .15), drk(hc, .3), OUT, 1.3)
        cv.rr(x - wd - 1 * u, y - 9.6 * u, x + wd + 1 * u, y - 7.6 * u, 0, (20, 20, 24)); gpoly(cv, [(x - wd - 1 * u, y - 7.8 * u), (x + wd + 1 * u, y - 7.8 * u), (x + wd * .7, y - 5.6 * u), (x - wd * .7, y - 5.6 * u)], (30, 30, 34), (10, 10, 12), OUT, 1)
        gpoly(cv, [(x, y - 14 * u), (x + 1.6 * u, y - 12 * u), (x, y - 10 * u), (x - 1.6 * u, y - 12 * u)], (255, 220, 110), (180, 130, 30), OUT, 1)
    elif hat == 'bowler':
        cv.ell(x - 11 * u, y - 10.6 * u, x + 11 * u, y - 7.4 * u, drk(hc, .3), OUT, 1.3)
        gpoly(cv, [(x + math.cos(t) * 8.4 * u, y - 9 * u - abs(math.sin(t)) * 8 * u) for t in [i / 14 * math.pi for i in range(15)]], lit(hc, .2), drk(hc, .35), OUT, 1.3)
    elif hat == 'crown':
        gpoly(cv, [(x - 8 * u, y - 9 * u), (x + 8 * u, y - 9 * u), (x + 9 * u, y - 16 * u), (x + 4.5 * u, y - 12 * u), (x, y - 17 * u), (x - 4.5 * u, y - 12 * u), (x - 9 * u, y - 16 * u)], (255, 222, 120), (170, 110, 20), OUT, 1.4)
    elif hat == 'scarf':
        hcol = L_(K.get('hatc', (150, 50, 50)))
        gpoly(cv, [(x - wd - 1.4 * u, y + 4 * u), (x - wd - 1.6 * u, y - 7 * u), (x - wd * .3, y - 12.5 * u), (x + wd * .3, y - 12.5 * u), (x + wd + 1.6 * u, y - 7 * u), (x + wd + 1.4 * u, y + 4 * u), (x + wd - .2 * u, y - 4 * u), (x, y - 7.5 * u), (x - wd + .2 * u, y - 4 * u)], lit(hcol, .15), drk(hcol, .3), OUT, 1.3)
