"""¿Cómo sería gastar mil millones de dólares en 24 horas? Escenarios ilustrados completos y personaje de cuerpo entero."""
import sys, os; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/millones']
from kit import *
import kit
import numpy as np
import r3d, r3dchar as C, env2d as EV, props3d as PR
from fxkit import *

RQ.FADE_IN = 0
SS = R.S; TAU = 2 * math.pi
RD = (255, 80, 80); GD = (255, 210, 90); GRN = (120, 230, 140); CY = (120, 210, 255)
KEYS = {'mil', 'millones', 'dólares', 'veinticuatro', 'horas', 'todo', 'once', 'quinientos', 'segundo', 'mansión', 'cien', 'jet', 'setenta',
        'cinco', 'superyate', 'trescientos', 'helipuerto', 'diez', 'superdeportivos', 'tres', 'mitad', 'problema', 'banco', 'semanas',
        'kilómetro', 'diez', 'toneladas', 'cuatro', 'ciento', 'diez', 'mil', 'nada', 'tú'}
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
kit.BG.update({n: mk_env(n) for n in ('city', 'night', 'mansion', 'airport', 'port', 'garage', 'penthouse', 'bank', 'sky', 'beach')})

# ---------------- elementos ----------------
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
def led_screen(cv, x, y, w, h, text, sub='', col=(255, 70, 70)):
    cv.rr(x - w / 2 - 8, y - h / 2 - 8, x + w / 2 + 8, y + h / 2 + 8, 10, (30, 30, 36))
    cv.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 6, (10, 8, 14))
    lightdot(cv, x, y, w * .7, col, .35)
    ptext(cv, x, y + (6 if sub else 0) - (14 if sub else 0), text, h * .42, col, shadow=False)
    if sub: ptext(cv, x, y + h * .32, sub, h * .14, (255, 200, 190), shadow=False, w=600)

@elem
def e_zhook(cv, x, y, s, a, **k):
    secs = max(0, 24 * 3600 - int(a * 2731))
    cv.ln([(560, 360), (560, 600)], (40, 40, 48), 6); cv.ln([(630, 360), (630, 600)], (40, 40, 48), 6)
    led_screen(cv, 595, 440, 196, 110, f'{secs // 3600:02d}:{secs // 60 % 60:02d}:{secs % 60:02d}', 'TIEMPO RESTANTE')
    bag = disk('bag', C.money_bag); st = disk('stack', C.cash_stack)
    for i, (bx, by, sc) in enumerate([(110, 1040, .42), (610, 1030, .46), (200, 1080, .32), (530, 1085, .34)]):
        put(cv, bag, bx, by, sc)
    for i in range(5): put(cv, st, 360 + (i - 2) * 95, 1120 - (i % 2) * 18, .42)
    falling_bills(cv, a, 14, 5)
    cv.ell(290, 1080, 430, 1110, (0, 0, 0, 90))
    put(cv, guy('up', 'happy', blink(a)), 360, 860 + math.sin(a * 6) * 4, .5)
    falling_bills(cv, a, 16, 2, avoid=(270, 450))
    kin(cv, 360, 1160, '1.000 MILLONES $', 66, GD, a, -.16, glow=(255, 180, 60))
    kin(cv, 360, 1225, 'EN 24 HORAS', 44, WHT, a, -.16)


BANKER = dict(jacket=(46, 64, 96), tie=(200, 40, 50), hair_c=(150, 150, 156), skin_c=(222, 170, 136))
def who(pose='down', mood='happy', lid=0.0, banker=False):
    if banker: return disk(f'bk_{pose}_{mood}_{lid}', lambda: C.person(pose, mood, lid, **BANKER))
    return guy(pose, mood, lid)
def prop(name, fn): return disk('prop_' + name, fn)
CARC = [(220, 30, 40), (250, 200, 40), (30, 90, 220), (250, 250, 250), (20, 20, 24), (250, 120, 20), (40, 180, 90), (150, 30, 160), (160, 166, 176), (60, 200, 230)]

@elem
def e_guy(cv, x, y, s, a, pose='down', mood='happy', banker=False, sh=1.0, **k):
    if sh: cv.ell(x - 95 * s / .5, y + 205 * s / .5, x + 95 * s / .5, y + 235 * s / .5, (0, 0, 0, 80))
    put(cv, who(pose, mood, blink(a, 2.9, x * .01), banker), x, y + math.sin(a * 5 + x) * 3, s)
@elem
def e_title(cv, x, y, s, a, t1='', t2='', col=GD, **k):
    kin(cv, x, y, t1, 46, WHT, a, 0.0)
    if t2: kin(cv, x, y + 58, t2, 54, col, a, .18, glow=(255, 180, 60) if col == GD else None)
@elem
def e_spent(cv, x, y, s, a, v='', **k):
    chip(cv, x, y, f'GASTADO: {v}', RD, min(a / .35, 1.0), 26)
@elem
def e_pill(cv, x, y, s, a, txt='', col=WHT, sz=26, **k): chip(cv, x, y, txt, col, min(a / .35, 1.0), sz)
@elem
def e_bills(cv, x, y, s, a, n=18, seed=3, avoid=None, **k): falling_bills(cv, a, n, seed, avoid)
@elem
def e_kinbig(cv, x, y, s, a, txt='', sz=90, col=GD, **k): kin(cv, x, y, txt, sz, col, a, 0.0, glow=(255, 180, 60) if col == GD else None)

# ---- 1: once mil quinientos por segundo
@elem
def e_persec(cv, x, y, s, a, **k):
    cv.ln([(470, 640), (470, 760)], (40, 40, 48), 8)
    cv.rr(260, 330, 690, 560, 14, (30, 30, 38)); cv.rr(272, 342, 678, 548, 8, (10, 8, 14)); lightdot(cv, 475, 445, 300, (255, 80, 60), .35)
    tot = int(min(a, 99) * 11574 * 2.2)
    ptext(cv, 475, 400, f'-{tot:,} $'.replace(',', '.'), 54, (255, 80, 70), shadow=False)
    ptext(cv, 475, 470, '11.574 $ CADA SEGUNDO', 26, (255, 214, 200), shadow=False, w=700)
    ptext(cv, 475, 515, '86.400 SEGUNDOS · 0 PAUSAS', 18, (200, 170, 170), shadow=False, w=600)

# ---- 3: jet
@elem
def e_jet(cv, x, y, s, a, **k):
    e = ez(a / .7); jx = x + (1 - e) * 600
    put(cv, prop('jet', PR.jet), jx, y, .85)
    if e > .95:
        dx = jx - 380
        cv.poly([(166 + dx, 700), (196 + dx, 700), (262 + dx, 808), (226 + dx, 808)], (220, 222, 228)); cv.ln([(196 + dx, 700), (262 + dx, 790)], (120, 120, 130), 3)
        for i in range(6): yy = 712 + i * 16; cv.ln([(172 + dx + i * 10, yy), (200 + dx + i * 10, yy)], (150, 150, 160), 3)
        cv.poly([(160 + dx, 770), (300 + dx, 770), (290 + dx, 1100), (150 + dx, 1100)], (200, 30, 40, 0))

# ---- 4: yate
@elem
def e_yacht(cv, x, y, s, a, **k):
    e = ez(a / .8); put(cv, prop('yacht', PR.yacht), x - (1 - e) * 500, y + math.sin(a * 1.6) * 5, .8)
    for i in range(3): cv.ell(60 + i * 220, 795 + i * 3, 200 + i * 220, 806 + i * 3, (255, 255, 255, 90))

# ---- 5: garaje
@elem
def e_cars(cv, x, y, s, a, **k):
    ptext(cv, 360, 377, 'GARAJE PRIVADO', 30, GD, shadow=False, w=700)
    slots = [(80 + i * 140, 715, .30) for i in range(5)] + [(40 + i * 160, 800, .38) for i in range(5)]
    for i, (cx, cy, sc) in enumerate(slots):
        aa = a - i * .13
        if aa < 0: continue
        e = eback(aa / .3); im = prop(f'car{i}', lambda i=i: PR.car(CARC[i]))
        cv.ell(cx - 80 * sc / .3, cy + 26 * sc / .3, cx + 80 * sc / .3, cy + 36 * sc / .3, (0, 0, 0, 90))
        put(cv, im, cx, cy - (1 - min(e, 1)) * 40, sc * max(e, .05))

# ---- 6: ático, contador gastado / queda
@elem
def e_dash(cv, x, y, s, a, alarm=False, **k):
    cv.rr(110, 380, 610, 690, 22, (14, 16, 30, 215), (255, 255, 255, 60), 2)
    g = ez(a / 1.4); sp = int(505 * g) if not alarm else 505
    ptext(cv, 360, 425, 'GASTADO', 24, (255, 170, 160), shadow=False, w=700)
    ptext(cv, 360, 475, f'{sp} MILLONES $', 50, RD, shadow=False)
    cv.rr(150, 520, 570, 548, 14, (50, 52, 70)); cv.rr(150, 520, 150 + 420 * .505 * (g if not alarm else 1), 548, 14, RD)
    pul = .5 + .5 * math.sin(a * 10) if alarm else 1
    ptext(cv, 360, 590, 'TE QUEDA', 24, (170, 255, 190), shadow=False, w=700)
    ptext(cv, 360, 640, f'{1000 - sp} MILLONES $', 50 + (8 * pul if alarm else 0), GRN, shadow=False)
    if alarm: lightdot(cv, 360, 640, 200, (80, 255, 120), .25 * pul)

# ---- 7: banco
@elem
def e_calendar(cv, x, y, s, a, **k):
    cv.rr(x - 120, y - 120, x + 120, y + 130, 14, (250, 250, 250)); cv.rr(x - 120, y - 120, x + 120, y - 60, 14, RD)
    ptext(cv, x, y - 90, 'ESPERA', 26, WHT, shadow=False)
    n = min(int(a * 5) + 1, 6); ptext(cv, x, y + 20, f'{n}', 96, (30, 30, 40), shadow=False)
    ptext(cv, x, y + 95, 'SEMANAS', 24, (90, 90, 100), shadow=False, w=700)
    for i in range(6): cv.ell(x - 100 + i * 40, y - 132, x - 88 + i * 40, y - 108, (60, 60, 70))
@elem
def e_sold(cv, x, y, s, a, **k):
    cv.rr(x - 150, y - 50, x + 150, y + 50, 6, (250, 250, 245), (200, 40, 40), 5); ptext(cv, x, y, 'EN TRÁMITE', 34, (200, 40, 40), shadow=False)
    cv.ln([(x - 100, y + 50), (x - 100, y + 200)], (120, 90, 60), 8); cv.ln([(x + 100, y + 50), (x + 100, y + 200)], (120, 90, 60), 8)

# ---- 8: torre de billetes
@elem
def e_tower(cv, x, y, s, a, **k):
    h = ez(a / 2.2) * 1100; top = y - h
    if h < 4: return
    cv.rr(x - 66, top, x + 66, y, 4, (110, 170, 110)); cv.rr(x + 34, top, x + 66, y, 0, (80, 136, 86)); cv.rr(x - 66, top, x - 52, y, 0, (150, 206, 150))
    yy = y - 6
    while yy > top:
        cv.ln([(x - 66, yy), (x + 66, yy)], (70, 120, 76), 2); yy -= 9
    yy = y - 40
    while yy > top + 10:
        cv.rr(x - 66, yy - 6, x + 66, yy + 6, 0, (236, 210, 140)); yy -= 120
    cv.ell(x - 66, top - 14, x + 66, top + 14, (170, 214, 160))
@elem
def e_measure(cv, x, y, s, a, **k):
    e = ez(a / .6); y1 = 900; y0 = 900 - 1100 * e
    cv.ln([(x, y1), (x, y0)], WHT, 5); cv.ln([(x - 18, y1), (x + 18, y1)], WHT, 5)
    ptext(cv, x + 4, (y0 + y1) / 2 + 160, '+1 KM', 54, GD, glow=(255, 180, 60))

# ---- 9: playa, intereses
@elem
def e_bankapp(cv, x, y, s, a, **k):
    cv.rr(x - 150, y - 230, x + 150, y + 230, 34, (20, 22, 30)); cv.rr(x - 138, y - 218, x + 138, y + 218, 26, (246, 248, 252))
    ptext(cv, x, y - 170, 'MI BANCO', 26, (40, 60, 120), shadow=False)
    ptext(cv, x, y - 120, 'Interés 4% anual', 20, (90, 90, 110), shadow=False, w=500)
    ptext(cv, x, y - 40, '+110.000 $', 44, (30, 170, 80), shadow=False)
    ptext(cv, x, y + 4, 'HOY', 22, (90, 90, 110), shadow=False, w=700)
    v = int(110000 * ez(a / 3.0)); ptext(cv, x, y + 90, f'+{v:,} $'.replace(',', '.'), 30, (30, 170, 80), shadow=False)
    ptext(cv, x, y + 130, 'cobrado sin hacer nada', 18, (120, 120, 130), shadow=False, w=500)
    for i in range(5):
        p = (a * .8 + i * .2) % 1; cy = y + 200 - p * 300; cv.ell(x + 170 + math.sin(i * 2) * 20, cy - 16, x + 202 + math.sin(i * 2) * 20, cy + 16, (250, 200, 60, int(255 * (1 - p))))

# ---- 10: cierre
@elem
def e_options(cv, x, y, s, a, **k):
    for i, t in enumerate(['MANSIÓN', 'JET', 'YATE', 'COCHES']):
        aa = a - i * .15
        if aa > 0: chip(cv, 200 + (i % 2) * 320, y + (i // 2) * 74, t, GD, min(aa / .3, 1), 28)

FALL = I('bills', n=10, seed=9, avoid=(240, 480), z=-1)
SEG = [
    [Sh('city', [I('zhook')], (), PUSH)],
    [Sh('night', [I('persec'), I('guy', 230, 860, .5, pose='point', mood='happy', z=1), I('bills', n=14, seed=4, avoid=(130, 330), z=2),
                  I('pill', 360, 1110, txt='SIN PARAR', col=GD, t='Sin', z=3, pop=0), I('pill', 360, 1185, txt='SIN DORMIR', col=CY, t='dormir', z=3, pop=0)], (), FLAT, kick=4)],
    [Sh('mansion', [I('guy', 150, 860, .5, pose='hips', mood='happy'), I('title', 360, 1090, t1='MANSIÓN', t2='100 MILLONES $', t='mansión'),
                    I('pill', 520, 450, txt='CINE', t='cine'), I('pill', 560, 700, txt='PISCINA', t='piscina'), I('pill', 470, 370, txt='VISTAS AL MAR', col=CY, t='vistas'),
                    I('spent', 360, 1200, v='100 M$', t='millones')], (), PUSH, kick=3)],
    [Sh('airport', [I('jet', 380, 690, t='jet', pop=0), I('guy', 500, 870, .48, pose='point', mood='happy'), I('title', 360, 1060, t1='JET PRIVADO', t2='75 MILLONES $', t='setenta'),
                    I('pill', 360, 470, txt='ADIÓS A LAS COLAS', col=CY, t='cola'), I('spent', 360, 1200, v='175 M$', t='millones')], (), PULL, kick=3)],
    [Sh('port', [I('yacht', 360, 640, pop=0), I('guy', 560, 880, .48, pose='up', mood='happy'), I('title', 360, 1060, t1='SUPERYATE', t2='300 MILLONES $', t='trescientos'),
                 I('pill', 150, 420, txt='HELIPUERTO', col=CY, t='helipuerto'), I('spent', 360, 1200, v='475 M$', t='millones')], (), PUSH, kick=3)],
    [Sh('garage', [I('cars', t='superdeportivos', pop=0), I('guy', 360, 900, .46, pose='up', mood='happy', z=2), I('title', 360, 1060, t1='10 SUPERDEPORTIVOS', t2='3 MILLONES $ C/U', t='tres', z=3),
                   I('pill', 360, 470, txt='UNO PARA CADA DÍA + 3 DE REPUESTO', col=CY, sz=22, t='Uno'), I('spent', 360, 1200, v='505 M$', t='cada', z=3)], (), FLAT, kick=3)],
    [Sh('penthouse', [I('dash', t='gastado', pop=0), I('guy', 360, 900, .46, pose='hips', mood='happy')], (), PUSH),
     Sh('penthouse', [I('dash', alarm=True, pop=0), I('guy', 360, 900, .46, pose='head', mood='scared'), I('kinbig', 360, 1150, txt='¡AÚN QUEDA LA MITAD!', sz=46, col=GRN)], (), PULL, at='todavía', punch=.12, tr='zoom')],
    [Sh('bank', [I('guy', 200, 880, .48, pose='down', mood='scared'), I('guy', 510, 880, .48, pose='stop', mood='calm', banker=True),
                 I('kinbig', 360, 560, txt='EL PROBLEMA', sz=74, col=RD, out=1.15), I('stamp', 360, 560, text='TRANSFERENCIA BLOQUEADA', size=40, t='revisarlo'), I('pill', 360, 1130, txt='LÍMITES Y REVISIONES ANTIFRAUDE', col=GD, sz=22, t='banco')], (), FLAT, shake=0),
     Sh('mansion', [I('sold', 470, 900), I('guy', 180, 870, .5, pose='hips', mood='tired'), I('calendar', 520, 480, t=.1), I('kinbig', 360, 1150, txt='TARDA SEMANAS', sz=56, col=RD)], (), PUSH, at=.66, tr='whip')],
    [Sh('sky', [I('tower', 360, 1000, t='torre', pop=0), I('guy', 200, 905, .26, pose='head', mood='scared'), I('measure', 540, 0, t='kilómetro', pop=0),
                I('pill', 360, 1180, txt='BILLETES DE 100 $', col=GD, t='billetes'), I('pill', 520, 1110, txt='UNAS 10 TONELADAS', col=WHT, t='toneladas')], (), (1.06, 1.18, .5, .5, .65, .2))],
    [Sh('beach', [I('guy', 230, 880, .5, pose='head', mood='calm'), I('bankapp', 520, 560, t='banco'), I('title', 360, 1090, t1='SIN HACER NADA', t2='+110.000 $ AL DÍA', col=GRN, t='ganarías')], (), PUSH)],
    [Sh('city', [I('guy', 360, 880, .5, pose='point', mood='happy'), I('kinbig', 360, 470, txt='¿Y TÚ?', sz=120), I('options', 360, 1110, t='gastarías'), FALL], (), PULL, punch=.1)],
]
if __name__ == '__main__': run(SEG, KEYS)
