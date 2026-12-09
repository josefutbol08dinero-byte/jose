"""¿Cómo sería gastar mil millones de dólares en 24 horas? Escenarios ilustrados completos y personaje de cuerpo entero."""
import sys, os; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/millones']
from kit import *
import kit
import numpy as np
import r3d, r3dchar as C, env2d as EV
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
kit.BG.update({'city': mk_env('city')})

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

SEG = [[Sh('city', [I('zhook')], (), PUSH)]] + [[Sh('city', [I('zhook')], (), PUSH)] for _ in range(len(DURS) - 1)]
if __name__ == '__main__': run(SEG, KEYS)
