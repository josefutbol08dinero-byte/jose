"""¿Cómo gana dinero Google con su buscador? Escenarios ilustrados completos y personajes de cuerpo entero."""
import sys, os; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/google']
from kit import *
import kit
import numpy as np
import r3d, r3dchar as C, env2d as EV, props3d as PR
from fxkit import *

RQ.FADE_IN = 0
SS = R.S; TAU = 2 * math.pi
RD = (255, 80, 80); GD = (255, 210, 90); GRN = (120, 230, 140); CY = (120, 210, 255)
KEYS = {'google', 'gratis', 'quinientos', 'millones', 'dólares', 'día', 'cliente', 'empresas', 'subasta', 'segundo', 'pujan', 'útil', 'clic', 'aparecer', 'carísimas', 'abogado', 'seguros', 'cincuenta', 'ubicación', 'hora', 'cinco', 'billones', 'doscientos', 'apple', 'veinte', 'iphone', 'patrocinado', 'comentarios', 'dinero'}
PUSH = (1.0, 1.10, .5, .5, .5, .5); PULL = (1.14, 1.0, .5, .5, .5, .5); FLAT = (1.02, 1.06, .5, .5, .5, .5)
RISE = (1.08, 1.16, .5, .5, .62, .44); PANR = (1.12, 1.12, .3, .7, .55, .55)
_K = {'t', 'out', 'mv', 'pop', 'z', 'par', 'bob', 'ph', 'shrink', 'ease'}
def I(e, x=360, y=640, s=1.0, **a):
    d = {'e': e, 'x': x, 'y': y, 's': s, 'kw': {}, 'pop': a.pop('pop', 0)}
    for k, v in a.items(): (d.__setitem__(k, v) if k in _K else d['kw'].__setitem__(k, v))
    return d
def Sh(bg, items, fx=(), cam=None, at=None, tr=None, shake=0.0, kick=0.0, punch=0.0, dof=0):
    d = {'bg': bg, 'items': items, 'fx': fx, 'shake': shake, 'kick': kick, 'punch': punch, 'dof': dof}
    for k, v in (('cam', cam), ('at', at), ('tr', tr)):
        if v is not None: d[k] = v
    return d

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cache')
def disk(name, fn):
    os.makedirs(CACHE, exist_ok=True); p = os.path.join(CACHE, name + '.png')
    if not os.path.exists(p):
        tmp = f'{p}.{os.getpid()}.tmp.png'; fn().save(tmp); os.replace(tmp, p)
    return Image.open(p).convert('RGBA')
def guy(pose='down', mood='happy', lid=0.0):
    return disk(f'guy_{pose}_{mood}_{lid}', lambda: C.person(pose, mood, lid))
def blink(a, every=2.9, ph=0.0): return 1.0 if (a + ph) % every < .11 else 0.0

# ---------------- escenarios ----------------
_ENV = {}
def env(name):
    if name not in _ENV:
        _ENV[name] = tuple(disk(f'env_{name}_{i}', (lambda i=i: EV.scene_layers(name)[i].convert('RGBA'))) for i in range(3))
    return _ENV[name]
def mk_env(name):
    def f(cv, lt, pan=0, **k):
        b, m, fr = env(name)
        cv.im.paste(b.convert('RGB'), (int(-pan * .15 * SS) if False else 0, 0))
        cv.im.paste(m, (int(pan * .25), 0), m); cv.im.paste(fr, (0, 0), fr); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    return f
kit.BG.update({n: mk_env(n) for n in ('city', 'sky', 'campus', 'living', 'shop', 'auction', 'office', 'datacenter')})


def falling_bills(cv, a, n=26, seed=2, avoid=None):
    r = random.Random(seed)
    for i in range(n):
        x0 = r.uniform(0, 720)
        if avoid and avoid[0] < x0 < avoid[1]: x0 = avoid[0] - 40 if x0 < (avoid[0] + avoid[1]) / 2 else avoid[1] + 40
        sp = r.uniform(60, 140); ph = r.uniform(0, 1400)
        y = (ph + a * sp) % 1400 - 100; x = x0 + math.sin(a * 2 + i) * 30
        w, h = 46, 22; ang = math.sin(a * 3 + i * 1.3) * 40
        lay = Image.new('RGBA', (int(w * SS), int(h * SS)), (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
        dd.rectangle([0, 0, w * SS, h * SS], fill=(150, 200, 140, 235)); dd.rectangle([4, 4, w * SS - 4, h * SS - 4], outline=(80, 140, 90, 255), width=3)
        dd.ellipse([w * SS / 2 - 12, h * SS / 2 - 12, w * SS / 2 + 12, h * SS / 2 + 12], fill=(90, 150, 100, 255))
        put(cv, lay, x, y, 1.0, 1.0, rot=ang)

VAR = {'banker': dict(jacket=(46, 64, 96), tie=(200, 40, 50), hair_c=(150, 150, 156), skin_c=(222, 170, 136)),
       'rep': dict(jacket=(230, 230, 234), tie=(66, 133, 244), hair_c=(40, 30, 26), skin_c=(200, 140, 100)),
       'gray': dict(jacket=(120, 124, 132), tie=(40, 40, 44), hair_c=(200, 190, 170), skin_c=(240, 196, 166)),
       'green': dict(jacket=(40, 90, 60), tie=(240, 220, 120), hair_c=(30, 24, 20), skin_c=(170, 110, 80)),
       'red': dict(jacket=(140, 40, 46), tie=(250, 250, 250), hair_c=(110, 60, 30), skin_c=(236, 186, 150))}
def who(pose='down', mood='happy', lid=0.0, var=None):
    if var: return disk(f'{var}_{pose}_{mood}_{lid}', lambda: C.person(pose, mood, lid, **VAR[var]))
    return guy(pose, mood, lid)
def phone_small(cv, x, y, s):
    cv.rr(x - 13 * s / .5, y - 22 * s / .5, x + 13 * s / .5, y + 22 * s / .5, 4, (20, 20, 26)); cv.rr(x - 10 * s / .5, y - 18 * s / .5, x + 10 * s / .5, y + 18 * s / .5, 3, (120, 200, 255))

@elem
def e_guy(cv, x, y, s, a, pose='down', mood='happy', var=None, phone=False, paddle=None, sh=1.0, **k):
    if sh: cv.ell(x - 95 * s / .5, y + 205 * s / .5, x + 95 * s / .5, y + 235 * s / .5, (0, 0, 0, 80))
    yy = y + math.sin(a * 5 + x) * 3
    put(cv, who(pose, mood, blink(a, 2.9, x * .01), var), x, yy, s)
    if phone: phone_small(cv, x - 90 * s / 2 * 1.0, yy - 100 * s / 2, s)
    if paddle:
        hx, hy = x + 320 * s / 2, yy - 600 * s / 2
        cv.ln([(hx, hy + 10), (hx, hy - 40 * s / .36)], (90, 60, 40), 5); cv.ell(hx - 40 * s / .36, hy - 100 * s / .36, hx + 40 * s / .36, hy - 20 * s / .36, (250, 250, 245), (40, 40, 40), 3)
        ptext(cv, hx, hy - 60 * s / .36, paddle, 26 * s / .36, (30, 30, 40), shadow=False)
@elem
def e_title(cv, x, y, s, a, t1='', t2='', col=GD, t0=0.0, sz1=46, sz2=54, **k):
    kin(cv, x, y, t1, sz1, WHT, a, t0)
    if t2: kin(cv, x, y + 58, t2, sz2, col, a, t0 + .18, glow=(255, 180, 60) if col == GD else None)
@elem
def e_pill(cv, x, y, s, a, txt='', col=WHT, sz=26, **k): chip(cv, x, y, txt, col, min(a / .35, 1.0), sz)
@elem
def e_kinbig(cv, x, y, s, a, txt='', sz=90, col=GD, **k): kin(cv, x, y, txt, sz, col, a, 0.0, glow=(255, 180, 60) if col == GD else None)
@elem
def e_bills(cv, x, y, s, a, n=18, seed=3, avoid=None, **k): falling_bills(cv, a, n, seed, avoid)
@elem
def e_stamp2(cv, x, y, s, a, text='', col=RD, size=40, ang=-6, **k): kit.stamp(cv, text, x, y, size, col, ang, max(kit.back(a / .35), .01))

# ---- móvil grande con buscador / resultados
QUERY = 'zapatillas para correr'
def _sbar(cv, x0, x1, y, txt, a, typing=None):
    cv.rr(x0, y - 26, x1, y + 26, 26, (255, 255, 255), (210, 214, 222), 2)
    cv.ell(x0 + 16, y - 11, x0 + 36, y + 9, None, (120, 120, 130), 3); cv.ln([(x0 + 33, y + 6), (x0 + 41, y + 14)], (120, 120, 130), 4)
    t = txt if typing is None else txt[:int(len(txt) * c01(typing))]
    if t: ptext(cv, x0 + 52 + len(t) * 5.6, y, t, 19, (40, 40, 50), shadow=False, w=500)
    if typing is not None and typing < 1 and int(a * 4) % 2: cv.rr(x0 + 54 + len(t) * 11.2, y - 12, x0 + 57 + len(t) * 11.2, y + 12, 0, (60, 120, 240))
@elem
def e_phone(cv, x, y, s, a, mode='search', typ=1.2, tap=None, hl=None, **k):
    w, h = 300, 560; x0, y0 = x - w / 2, y - h / 2
    cv.rr(x0 - 12, y0 - 12, x0 + w + 12, y0 + h + 12, 40, (24, 24, 30)); cv.rr(x0, y0, x0 + w, y0 + h, 30, (248, 249, 252))
    cv.rr(x - 40, y0 + 8, x + 40, y0 + 22, 7, (24, 24, 30))
    if mode == 'search':
        ptext(cv, x, y0 + 110, 'Buscar', 40, (70, 110, 200), shadow=False)
        _sbar(cv, x0 + 16, x0 + w - 16, y0 + 190, QUERY, a, a / typ)
        for i in range(4): cv.rr(x0 + 30, y0 + 250 + i * 46, x0 + w - 30 - (i % 2) * 60, y0 + 268 + i * 46, 9, (230, 232, 238))
        return
    _sbar(cv, x0 + 16, x0 + w - 16, y0 + 60, QUERY, a)
    rows = [('Patrocinado', 'Zapatillas -30% Tienda A'), ('Patrocinado', 'Running Shop B'), ('', 'Guía: mejores zapatillas'), ('', 'Foro de corredores')]
    for i, (tag, t) in enumerate(rows):
        yy = y0 + 130 + i * 100
        if i == 0 and hl is not None and a > hl:
            p = .5 + .5 * math.sin((a - hl) * 9); cv.rr(x0 + 10, yy - 34, x0 + w - 10, yy + 52, 12, (255, 230, 120, int(120 + 90 * p)), (240, 170, 30), 3)
        if tag: cv.rr(x0 + 22, yy - 24, x0 + 140, yy - 2, 6, (255, 240, 200) if i == 0 else (240, 240, 244)); ptext(cv, x0 + 81, yy - 13, tag, 15, (150, 100, 0) if i == 0 else (110, 110, 120), shadow=False, w=700)
        ptext(cv, x0 + 22 + len(t) * 4.6, yy + 18, t, 17, (40, 70, 180), shadow=False, w=600)
        cv.rr(x0 + 22, yy + 36, x0 + w - 50, yy + 44, 4, (220, 222, 230))
    if tap is not None and a > tap:
        p = c01((a - tap) / .5); tx, ty = x0 + 200, y0 + 150
        cv.ell(tx - 16 - p * 50, ty - 16 - p * 50, tx + 16 + p * 50, ty + 16 + p * 50, None, (60, 120, 240, int(255 * (1 - p))), 5)
        cv.poly([(tx, ty), (tx + 10, ty + 34), (tx + 18, ty + 24), (tx + 30, ty + 40), (tx + 36, ty + 34), (tx + 24, ty + 20), (tx + 36, ty + 14)], (30, 30, 34))
        q = c01((a - tap) / 1.0); ptext(cv, x + 190, y0 + 150 - q * 120, '+2 $', 40, GRN, int(255 * c01(2 - q * 2)) if q > .5 else 255)

# ---- empresas que pagan
@elem
def e_companies(cv, x, y, s, a, **k):
    for i, (nm, cx, cy, c) in enumerate([('TIENDA', 140, 470, (240, 110, 60)), ('HOTEL', 580, 470, (60, 140, 230)), ('SEGUROS', 150, 620, (90, 180, 110)), ('BANCO', 575, 620, (200, 160, 60))]):
        aa = a - i * .15
        if aa <= 0: continue
        e = eback(c01(aa / .35)); cy += math.sin(a * 2 + i) * 6
        put_w = 120 * e
        cv.rr(cx - put_w, cy - 44 * e, cx + put_w, cy + 44 * e, 16, (255, 255, 255, 235), c, 4)
        if e > .6: ptext(cv, cx, cy - 10, nm, 26, c, shadow=False); ptext(cv, cx, cy + 22, 'paga $$$', 16, (110, 110, 120), shadow=False, w=600)

# ---- subasta
@elem
def e_bidscreen(cv, x, y, s, a, win=None, **k):
    ptext(cv, 360, 332, 'SUBASTA EN DIRECTO', 22, GD, shadow=False, w=700)
    bids = [('Tienda A', '3,00 $', 2), ('Tienda B', '2,00 $', 9), ('Tienda C', '5,00 $', 1), ('Tienda D', '1,00 $', 6)]
    for i, (n, b, q) in enumerate(bids):
        yy = 365 + i * 34; ok = win is not None and a > win and i == 1
        cv.rr(205, yy - 15, 515, yy + 15, 6, (60, 160, 90) if ok else (36, 38, 50))
        ptext(cv, 260, yy, n, 16, WHT, shadow=False, w=600); ptext(cv, 350, yy, 'puja ' + b, 16, GD, shadow=False, w=600)
        ptext(cv, 455, yy, f'calidad {q}/10', 16, (170, 220, 255), shadow=False, w=600)
@elem
def e_crown(cv, x, y, s, a, **k):
    e = eback(c01(a / .4)); lightdot(cv, x, y + 40, 150, (255, 220, 120), .5 * e)
    cv.poly([(x - 34 * e, y + 20), (x - 40 * e, y - 20 * e), (x - 16 * e, y), (x, y - 30 * e), (x + 16 * e, y), (x + 40 * e, y - 20 * e), (x + 34 * e, y + 20)], GD)

# ---- precios por clic
@elem
def e_prices(cv, x, y, s, a, cues=(0, 1, 2), **k):
    cv.rr(120, 380, 600, 700, 20, (250, 248, 240, 240), (200, 170, 90), 4)
    ptext(cv, 360, 420, 'PRECIO POR CLIC', 26, (80, 60, 30), shadow=False)
    rows = [('pizza a domicilio', '~1 $', .04, GRN), ('clic normal', '~2 $', .08, GRN), ('abogado', '+50 $', 1.0, RD), ('seguros', '+50 $', .95, RD)]
    for i, (n, p, f, c) in enumerate(rows):
        aa = a - cues[min(i, len(cues) - 1)]
        if aa < 0: continue
        yy = 480 + i * 56; g = ez(aa / .6)
        ptext(cv, 140 + len(n) * 5.5, yy - 12, n, 18, (60, 60, 70), shadow=False, w=600)
        cv.rr(140, yy + 6, 140 + 330 * f * g, yy + 20, 7, c); ptext(cv, 540, yy, p, 26, c, shadow=False)

# ---- datos personales
@elem
def e_data(cv, x, y, s, a, cues=(0, 1, 2), **k):
    icons = [(150, 520, 'UBICACIÓN', (240, 80, 70)), (570, 520, 'HISTORIAL', (80, 160, 240)), (360, 400, 'HORA', (250, 190, 50))]
    for i, (ix, iy, t, c) in enumerate(icons):
        aa = a - cues[i]
        if aa < 0: continue
        e = eback(c01(aa / .35)); iy += math.sin(a * 2.5 + i) * 6
        cv.ln([(ix, iy + 40), (360, 600)], c + (140,), 3)
        cv.ell(ix - 52 * e, iy - 52 * e, ix + 52 * e, iy + 52 * e, (255, 255, 255, 235), c, 5)
        if i == 0: cv.ell(ix - 16, iy - 26, ix + 16, iy + 6, c); cv.poly([(ix - 14, iy - 4), (ix + 14, iy - 4), (ix, iy + 24)], c); cv.ell(ix - 6, iy - 16, ix + 6, iy - 4, WHT)
        elif i == 1: cv.ell(ix - 24, iy - 24, ix + 24, iy + 24, None, c, 5); cv.ln([(ix, iy), (ix, iy - 16)], c, 5); cv.ln([(ix, iy), (ix + 12, iy + 6)], c, 5)
        else: cv.ell(ix - 16, iy - 16, ix + 16, iy + 16, c); [cv.ln([(ix + math.cos(t_) * 22, iy + math.sin(t_) * 22), (ix + math.cos(t_) * 32, iy + math.sin(t_) * 32)], c, 4) for t_ in [j * math.tau / 8 for j in range(8)]]
        if e > .7: chip(cv, ix, iy + 80, t, c, 1.0, 20)

# ---- contador de búsquedas
@elem
def e_searches(cv, x, y, s, a, **k):
    cv.rr(140, 330, 580, 470, 20, (255, 255, 255, 235), (66, 133, 244), 4)
    v = int(5_000_000_000_000 * ez(a / 2.0)); ptext(cv, 360, 380, f'{v:,}'.replace(',', '.'), 34, (40, 60, 120), shadow=False)
    ptext(cv, 360, 430, 'BÚSQUEDAS AL AÑO', 22, (90, 90, 110), shadow=False, w=700)
@elem
def e_tower(cv, x, y, s, a, **k):
    h = ez(a / 1.8) * 900; top = y - h
    if h < 4: return
    cv.rr(x - 66, top, x + 66, y, 4, (110, 170, 110)); cv.rr(x + 34, top, x + 66, y, 0, (80, 136, 86)); cv.rr(x - 66, top, x - 52, y, 0, (150, 206, 150))
    yy = y - 6
    while yy > top: cv.ln([(x - 66, yy), (x + 66, yy)], (70, 120, 76), 2); yy -= 9
    yy = y - 40
    while yy > top + 10: cv.rr(x - 66, yy - 6, x + 66, yy + 6, 0, (236, 210, 140)); yy -= 120
    cv.ell(x - 66, top - 14, x + 66, top + 14, (170, 214, 160))

# ---- acuerdo con Apple: móvil gigante y saco de dinero
@elem
def e_deal(cv, x, y, s, a, **k):
    w, h = 220, 420; x0, y0 = x - w / 2, y - h / 2
    cv.rr(x0 - 10, y0 - 10, x0 + w + 10, y0 + h + 10, 34, (30, 30, 36)); cv.rr(x0, y0, x0 + w, y0 + h, 26, (236, 240, 248))
    cv.rr(x - 34, y0 + 8, x + 34, y0 + 20, 6, (30, 30, 36))
    ptext(cv, x, y0 + 70, '9:41', 30, (40, 40, 50), shadow=False)
    cv.rr(x0 + 14, y0 + 120, x0 + w - 14, y0 + 160, 20, WHT, (66, 133, 244), 3); ptext(cv, x, y0 + 140, 'Buscar con Google', 15, (90, 90, 100), shadow=False, w=600)
    ptext(cv, x, y0 + 196, 'POR DEFECTO', 15, (66, 133, 244), shadow=False, w=700)
    for i in range(8): cv.rr(x0 + 22 + (i % 4) * 46, y0 + 240 + (i // 4) * 60, x0 + 58 + (i % 4) * 46, y0 + 276 + (i // 4) * 60, 9, [(240, 90, 80), (80, 180, 100), (250, 190, 60), (80, 140, 240)][i % 4])
    bag = disk('bag', C.money_bag); p = ez(c01((a - .3) / 1.2)); put(cv, bag, 250 + p * 220, 980 - math.sin(p * math.pi) * 80, .34)

# ---- cierre
@elem
def e_yesno(cv, x, y, s, a, **k):
    for i, (t, c) in enumerate((('SÍ, LO SABÍA', GRN), ('NI IDEA', RD))):
        aa = a - i * .15
        if aa > 0: chip(cv, 200 + i * 320, y, t, c, min(aa / .3, 1), 28)

FALL = I('bills', n=10, seed=9, avoid=(240, 480), z=-1)
SEG = [
    [Sh('campus', [I('bills', n=12, seed=4, avoid=(150, 350), z=-1), I('guy', 250, 880, .5, pose='point', mood='happy'),
                   I('title', 360, 1060, t1='USAS GOOGLE GRATIS', t2='Y GANA 500 M$ AL DÍA', t0=-.16, pop=0), I('kinbig', 360, 1210, txt='¿CÓMO?', sz=50, col=WHT, t='Cómo')], (), PUSH)],
    [Sh('living', [I('guy', 360, 880, .5, pose='hold', mood='calm', phone=True), I('stamp2', 360, 440, text='TÚ NO ERES EL CLIENTE', size=40, t='cliente', out=1.8),
                   I('companies', t='empresas', pop=0), I('pill', 360, 1180, txt='LOS CLIENTES SON LAS EMPRESAS', col=GD, sz=24, t='clientes')], (), FLAT, kick=2)],
    [Sh('shop', [I('guy', 200, 880, .5, pose='hold', mood='calm', phone=True), I('phone', 510, 640, mode='search', t='buscas', pop=0),
                 I('kinbig', 360, 1150, txt='SUBASTA EN 0,1 s', sz=60, col=RD, t='subasta')], (), PUSH)],
    [Sh('auction', [I('bidscreen', win=4.4, pop=0)] + [I('guy', 100 + i * 173, 930, .36, pose='stop', mood='happy', var=v, paddle=p, sh=1) for i, (v, p) in enumerate([('banker', '3$'), ('green', '2$'), ('red', '5$'), ('gray', '1$')])] +
                   [I('pill', 360, 548, txt='PUJA × CALIDAD = PUESTO', col=CY, sz=26, t='Google'), I('crown', 273, 752, t='útil', pop=0), I('kinbig', 360, 1160, txt='GANA EL MÁS ÚTIL', sz=56, col=GRN, t='útil')], (), FLAT)],
    [Sh('living', [I('guy', 200, 880, .5, pose='hold', mood='happy', phone=True), I('phone', 510, 620, mode='results', tap=3.9, pop=0),
                   I('pill', 360, 1100, txt='APARECER: 0 $', col=WHT, t='aparecer'), I('kinbig', 360, 1180, txt='PAGA POR CADA CLIC', sz=52, col=GD, t='Solo')], (), PUSH)],
    [Sh('office', [I('prices', cues=(.3, .3, 2.3, 3.3), pop=0), I('guy', 190, 900, .48, pose='head', mood='scared'), I('guy', 540, 900, .48, pose='hips', mood='happy', var='banker'),
                   I('kinbig', 360, 1170, txt='+50 $ POR UN CLIC', sz=60, col=RD, t='cincuenta')], (), PUSH, kick=2)],
    [Sh('datacenter', [I('data', cues=(2.3, 3.3, 4.6), pop=0), I('guy', 360, 900, .5, pose='down', mood='scared'), I('pill', 360, 1180, txt='LO QUE SABE DE TI', col=GD, t='sabe')], (), PULL)],
    [Sh('sky', [I('searches', t='cinco', pop=0), I('tower', 360, 1000, t='salen', pop=0), I('guy', 190, 905, .26, pose='head', mood='scared'),
                I('title', 360, 1080, t1='CASI 200.000', t2='MILLONES $ AL AÑO', t='doscientos', sz1=52, sz2=58)], (), (1.06, 1.14, .5, .5, .6, .4))],
    [Sh('campus', [I('guy', 150, 890, .46, pose='point', mood='happy', var='rep'), I('guy', 590, 890, .46, pose='hips', mood='happy', var='gray'), I('deal', 380, 640, t='Apple'),
                   I('title', 360, 1080, t1='GOOGLE PAGA A APPLE', t2='20.000 M$ AL AÑO', t='veinte')], (), PUSH)],
    [Sh('living', [I('guy', 200, 880, .5, pose='hold', mood='calm', phone=True), I('phone', 510, 620, mode='results', hl=3.1, tap=5.6, pop=0),
                   I('kinbig', 360, 1160, txt='PATROCINADO = ANUNCIO', sz=50, col=GD, t='patrocinado')], (), PUSH)],
    [Sh('city', [I('guy', 360, 880, .5, pose='point', mood='happy'), I('kinbig', 360, 470, txt='¿LO SABÍAS?', sz=96), I('yesno', 360, 1130, t='sabías'), FALL], (), PULL, punch=.1)],
]
if __name__ == '__main__': run(SEG, KEYS)
