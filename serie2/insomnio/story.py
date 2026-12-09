"""11 días sin dormir (Randy Gardner, 1964). Estilo ilustración médica 3D sobre azul marino (referencia del usuario, dic 2026)."""
import sys; sys.path[:0] = ['/home/user/jose/serie2', '/home/user/jose/serie2/insomnio']
from kit import *
import kit
import numpy as np
from PIL import ImageFont
import r3d, assets as A

RQ.FADE_IN = 0
SS = R.S; TAU = 2 * math.pi
WHT = (255, 255, 255); RD = (255, 70, 70); GD = (255, 206, 90); CY = (110, 200, 255); BL = (90, 150, 255)
KEYS = {'1964', 'diecisiete', 'once', 'días', 'dormir', 'cerebro', 'aterrador', 'randy', 'gardner', 'feria', 'ciencias', 'veinticuatro', 'horas',
        'borracho', 'segundo', 'ojos', 'enfocar', 'microsueños', 'segundos', 'lava', 'líquido', 'basura', 'tóxica', 'neuronas', 'acumulándose',
        'cuarto', 'señal', 'persona', 'jugador', 'fútbol', 'restar', 'siete', 'cien', 'sesenta', 'cinco', 'olvidado', 'doscientas', 'cuatro',
        'quince', 'normal', 'nadie', 'ratas', 'mortal', 'semanas', 'guinness', 'récord', 'peligroso', 'tú'}
PUSH = (1.0, 1.10, .5, .5, .5, .5); PULL = (1.14, 1.0, .5, .5, .5, .5); FLAT = (1.02, 1.06, .5, .5, .5, .5)
RISE = (1.08, 1.16, .5, .5, .62, .44); DOWN = (1.12, 1.12, .5, .5, .38, .6); EYES = (1.9, 2.15, .5, .5, .36, .36)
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
def c01(v): return max(0.0, min(1.0, v))
def ez(k): k = c01(k); return k * k * (3 - 2 * k)
def eback(k):
    k = c01(k); c = 1.7; return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2

# ---------------- utilidades de dibujo ----------------
_FT = {}
def pf(sz, w=800):
    k = (int(sz), w)
    if k not in _FT: _FT[k] = ImageFont.truetype(f'/home/user/jose/serie2/fonts/poppins-latin-{w}-normal.woff', max(int(sz), 4))
    return _FT[k]
def ptext(cv, x, y, t, sz, col=WHT, a=255, w=800, shadow=True, glow=None):
    f = pf(sz * SS, w); X, Y = x * SS, y * SS
    if glow: lightdot(cv, x, y, sz * len(t) * .36, glow, .55 * a / 255)
    if shadow:
        lay = Image.new('RGBA', cv.im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text((X, Y + 4 * SS), t, font=f, fill=(0, 0, 20, int(150 * a / 255)), anchor='mm')
        bb = lay.getbbox()
        if bb:
            pad = 30; box = (max(bb[0] - pad, 0), max(bb[1] - pad, 0), min(bb[2] + pad, lay.width), min(bb[3] + pad, lay.height))
            sub = lay.crop(box).filter(ImageFilter.GaussianBlur(6)); cv.im.paste(sub, box[:2], sub)
    cv.d = ImageDraw.Draw(cv.im, 'RGBA'); cv.d.text((X, Y), t, font=f, fill=tuple(col[:3]) + (int(a),), anchor='mm')
def kin(cv, x, y, t, sz, col, a, t0=0.0, glow=None):
    if a < t0: return
    k = c01((a - t0) / .24); sc = 1 + (1 - k) ** 2 * .7
    ptext(cv, x + (1 - k) * 8 * math.sin(a * 70), y, t, sz * sc, col, int(255 * c01(k * 1.6)), glow=glow)
def put(cv, img, x, y, sc=1.0, alpha=1.0, rot=0.0):
    if sc <= 0.01 or alpha <= 0.01: return
    im = img
    if abs(sc - 1) > .003: im = im.resize((max(int(im.width * sc), 1), max(int(im.height * sc), 1)), Image.BICUBIC)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < .999: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
    cv.im.paste(im, (int(x * SS - im.width / 2), int(y * SS - im.height / 2)), im); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
_GL = {}
def lightdot(cv, x, y, r, col, k=1.0):
    """Resplandor aditivo (brillo rojo de dolor, luces)."""
    if r < 2 or k <= 0.01: return
    key = (int(r), tuple(col))
    if key not in _GL: _GL[key] = r3d.glow(int(r * SS), col, 255, 2.2)
    g = _GL[key]
    if k < .999: g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * k)))
    cv.im = r3d.add_light(cv.im, g, x * SS, y * SS); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def chip(cv, x, y, t, col=WHT, a=1.0, sz=24):
    if a <= .01: return
    f = pf(sz * SS, 700); tw = cv.d.textlength(t, font=f) / SS; w, h = tw + 46, sz + 26
    sc = .6 + .4 * eback(a)
    lay = Image.new('RGBA', (int((w + 20) * SS), int((h + 20) * SS)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([10 * SS, 10 * SS, (w + 10) * SS, (h + 10) * SS], radius=h / 2 * SS, fill=(12, 22, 60, 200), outline=tuple(col[:3]) + (230,), width=int(2.5 * SS))
    d.text(((w + 20) / 2 * SS, (h + 20) / 2 * SS), t, font=f, fill=tuple(col[:3]) + (255,), anchor='mm')
    put(cv, lay, x, y, sc, c01(a * 2))
def headimg(lid=0.0, mood='tired', red=1.0, helmet=False, look=0):
    lid = round(lid, 2); n = f'head_{lid}_{mood}_{red}_{int(helmet)}_{look}'
    return A.disk(n, lambda: A.head(lid, look, mood, red, helmet))
def blink_lid(a, base=0.0, every=3.1, ph=0.0):
    p = (a + ph) % every
    return 1.0 if p < .11 else base
def SP(name, fn): return A.disk(name, fn)

# ---------------- fondos ----------------
_BGC = {}
def _navy(top, bot, spot_col, seed):
    k = (top, bot, spot_col, seed)
    if k not in _BGC:
        h, w = 1280, 720; y, x = np.mgrid[:h, :w].astype(np.float32)
        t = (y / h)[..., None]; a = np.array(top, np.float32) * (1 - t) + np.array(bot, np.float32) * t
        sp = np.clip(1 - np.hypot(x - 360, y - 640) / 760, 0, 1) ** 1.8; a += sp[..., None] * np.array(spot_col, np.float32)
        a += (r3d.noise(w, h, 40, seed, 3)[..., None] - .5) * 14
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((w * SS, h * SS), Image.BICUBIC)
        # bokeh
        bk = Image.new('RGBA', (w * SS, int(h * 1.4) * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(bk); r = random.Random(seed)
        for i in range(26):
            cx, cy, rr = r.uniform(0, w), r.uniform(0, h * 1.4), r.uniform(14, 60)
            d.ellipse([(cx - rr) * SS, (cy - rr) * SS, (cx + rr) * SS, (cy + rr) * SS], fill=(150, 180, 255, int(r.uniform(14, 40))))
        _BGC[k] = (im, bk.filter(ImageFilter.GaussianBlur(5 * SS)))
    return _BGC[k]
def mkbg(top, bot, spot_col, seed):
    def f(cv, lt, pan=0, **k):
        im, bk = _navy(top, bot, spot_col, seed); cv.im.paste(im, (0, 0))
        oy = int((lt * 14) % (bk.height - cv.im.height)) if bk.height > cv.im.height else 0
        cv.im.paste(bk.crop((0, oy, bk.width, oy + cv.im.height)), (0, 0), bk.crop((0, oy, bk.width, oy + cv.im.height))); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    return f
def bg_street(cv, lt, pan=0, **k):
    mkbg((6, 10, 30), (20, 26, 60), (40, 50, 90), 7)(cv, lt)
    d = cv.d
    for i in range(7):   # farolas lejanas
        x = 60 + i * 110; lightdot(cv, x, 640 + (i % 2) * 20, 40, (255, 190, 120), .35)
    cv.d.rectangle([0, 980 * SS, 720 * SS, 1280 * SS], fill=(14, 18, 36, 255))
    for i in range(8): cv.d.rectangle([(i * 110 - (lt * 30) % 110) * SS, 1120 * SS, (i * 110 + 50 - (lt * 30) % 110) * SS, 1132 * SS], fill=(200, 200, 160, 90))
    fog = Image.new('RGBA', cv.im.size, (150, 170, 220, 0)); fog.putalpha(Image.linear_gradient('L').resize(cv.im.size).point(lambda v: int(max(0, 70 - abs(v - 150) * .6))))
    cv.im.paste(fog, (0, 0), fog); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
kit.BG.update({'znavy': mkbg((8, 16, 48), (22, 42, 104), (30, 50, 110), 1), 'zdeep': mkbg((6, 6, 30), (30, 18, 70), (60, 30, 120), 2),
               'zredn': mkbg((26, 8, 26), (70, 16, 40), (120, 30, 50), 3), 'zstreet': bg_street})

# ---------------- elementos ----------------
@elem
def e_zhook(cv, x, y, s, a, **k):
    lightdot(cv, 360, 600, 330, (255, 50, 60), .45 + .1 * math.sin(a * 7))
    ck = SP('clock', A.clock); put(cv, ck, 575, 420, .38, 1, rot=8 * math.sin(a * 30) * math.exp(-a * .3)); hands(cv, 575, 420, .38, a * 40, a * 3.3)
    put(cv, headimg(blink_lid(a, .12, 2.4, 1.0), 'tired'), 360, 760 + math.sin(a * 1.5) * 4, 1.0)
    kin(cv, 360, 1040, '11 DÍAS', 96, WHT, a, -.16, glow=(255, 80, 80))
    kin(cv, 360, 1130, 'SIN DORMIR', 52, (255, 120, 110), a, -.16)
def hands(cv, x, y, sc, am, ah, alpha=1.0):
    for ang, L, w, col in ((ah, 120, 14, (30, 30, 40)), (am, 175, 9, (30, 30, 40)), (am * 7, 190, 4, (220, 40, 50))):
        rad = ang - math.pi / 2; X, Y = x + math.cos(rad) * L * sc, y + math.sin(rad) * L * sc
        cv.ln([(x, y), (X, Y)], tuple(col) + (int(255 * alpha),), max(w * sc, 1))
    cv.ell(x - 10 * sc, y - 10 * sc, x + 10 * sc, y + 10 * sc, (40, 40, 50, int(255 * alpha)))
@elem
def e_zxray(cv, x, y, s, a, **k):
    h = headimg(blink_lid(a, .1, 2.2), 'tired')
    put(cv, h, 360, 700, 1.05, 1)
    k_ = ez(a / .6)
    ov = Image.new('RGBA', (int(h.width * 1.05), int(h.height * 1.05)), (20, 40, 120, 0))
    put(cv, ov, 360, 700)
    br = SP('brain', A.brain)
    lightdot(cv, 360, 540, 260 + 30 * math.sin(a * 9), (255, 40, 40), .8 * k_)
    put(cv, br, 360, 545, .46 * (0.9 + .1 * k_), .85 * k_)
    lightdot(cv, 330, 520, 130 + 40 * math.sin(a * 11), (255, 120, 80), .9 * k_)
    kin(cv, 360, 1110, 'ATERRADOR', 70, RD, a, .3, glow=(255, 50, 50))
@elem
def e_zname(cv, x, y, s, a, **k):
    put(cv, headimg(blink_lid(a, 0.0, 2.8), 'calm', 0.3), 360, 720, 1.0)
    chip(cv, 360, 1060, 'RANDY GARDNER', WHT, c01(a / .4), 30)
    chip(cv, 360, 1130, '17 AÑOS · SAN DIEGO, 1964', GD, c01((a - .3) / .4), 22)
@elem
def e_zfair(cv, x, y, s, a, **k):
    bd = SP('board', board)
    put(cv, bd, 360, 690, .78 * (0.9 + .1 * eback(a / .5)), 1)
    put(cv, headimg(blink_lid(a, .05, 2.6), 'calm', 0.3), 360, 1000, .62)
    chip(cv, 360, 1180, 'FERIA DE CIENCIAS DEL INSTITUTO', CY, c01((a - .2) / .4), 22)
def board():
    W, H = 1300, 900; s = r3d.Scene(W, H)
    for x0, x1, z in ((40, 360, 0), (940, 1260, 0), (340, 960, 20)):
        s.add(A.mask(W, H, lambda d, k, x0=x0, x1=x1: d.rounded_rectangle([x0 * k, 60 * k, x1 * k, 860 * k], radius=16 * k, fill=255)), (236, 232, 220), z=z, R=20, prof='flat', spec=.05)
    s.paint(A.mask(W, H, lambda d, k: d.rounded_rectangle([380 * k, 110 * k, 920 * k, 290 * k], radius=12 * k, fill=255)), (40, 80, 170), 1)
    for i in range(3):
        s.paint(A.mask(W, H, lambda d, k, i=i: d.rounded_rectangle([(400 + i * 180) * k, 360 * k, (560 + i * 180) * k, 560 * k], radius=10 * k, fill=255)), [(220, 90, 80), (90, 170, 110), (240, 190, 70)][i], .9)
    for x0 in (80, 980):
        for j in range(5): s.paint(A.mask(W, H, lambda d, k, j=j, x0=x0: d.line([x0 * k, (160 + j * 60) * k, (x0 + 240) * k, (160 + j * 60) * k], fill=255, width=int(10 * k))), (150, 150, 170), .8)
    im = s.render(); d = ImageDraw.Draw(im)
    d.text((650, 200), '¿CUÁNTO PODEMOS', font=pf(52, 800), fill=WHT, anchor='mm'); d.text((650, 255), 'AGUANTAR SIN DORMIR?', font=pf(40, 700), fill=(255, 220, 120), anchor='mm')
    d.text((650, 700), 'RANDY GARDNER', font=pf(46, 700), fill=(40, 60, 120), anchor='mm')
    return im
@elem
def e_z24(cv, x, y, s, a, **k):
    put(cv, SP('clock', A.clock), 360, 640, 1.05 * (0.85 + .15 * eback(a / .4)))
    hands(cv, 360, 640, 1.05 * (0.85 + .15 * eback(a / .4)), a * 25, a * 2, 1)
    kin(cv, 360, 1060, '24 HORAS', 86, WHT, a, .05, glow=(120, 160, 255))
@elem
def e_zdrunk(cv, x, y, s, a, **k):
    h = headimg(.35, 'tired')
    off = 16 + 10 * math.sin(a * 3)
    put(cv, h, 360 - off, 700, 1.0, .45); put(cv, h, 360 + off, 700 + math.sin(a * 2) * 6, 1.0, .6)
    mg = SP('mug', A.mug)
    k_ = eback((a - .2) / .45)
    put(cv, mg, 560, 1010, .42 * k_, 1, rot=10 * math.sin(a * 4))
    chip(cv, 300, 1130, 'COMO UN BORRACHO', GD, c01((a - .3) / .4), 26)
@elem
def e_zeye(cv, x, y, s, a, **k):
    h = headimg(blink_lid(a, .15, 1.8, .5), 'tired')
    bl = 4 + 4 * math.sin(a * 2.6)
    put(cv, h, 360, 640, 1.0)
    if bl > .6:
        sub = cv.im.filter(ImageFilter.GaussianBlur(bl * SS * .8)); cv.im = Image.blend(cv.im, sub, .8); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    chip(cv, 360, 1150, 'DÍA 2 · LA VISTA NO ENFOCA', CY, c01(a / .4), 24)
@elem
def e_zmicro(cv, x, y, s, a, **k):
    cyc = a % 1.6; lid = 1.0 if .55 < cyc < 1.05 else (c01((cyc - .1) / .45) if cyc < .55 else 0.0)
    lid = round(lid * 4) / 4
    put(cv, headimg(lid, 'tired'), 360, 720, 1.0)
    if lid >= 1.0:
        cv.d.rectangle([0, 0, 720 * SS, 1280 * SS], fill=(0, 0, 10, 120))
        kin(cv, 360, 1060, 'ZZZ', 70, (170, 190, 255), cyc, .55)
    kin(cv, 360, 1150, 'MICROSUEÑOS', 60, GD, a, .1, glow=(255, 200, 80))
@elem
def e_zwash(cv, x, y, s, a, **k):
    br = SP('brain', A.brain); sc = 1.25
    put(cv, br, 360, 680, sc)
    # líquido azul que recorre el cerebro
    W_, H_ = int(br.width * sc), int(br.height * sc)
    yy, xx = np.mgrid[:H_, :W_].astype(np.float32)
    wave = np.clip(np.sin((xx - a * 520) / 60 + np.sin(yy / 50) * 1.4) * .5 + .5, 0, 1) ** 3
    al = np.asarray(br.resize((W_, H_)).getchannel('A'), np.float32) / 255
    lay = np.zeros((H_, W_, 4), np.uint8); lay[..., 0] = 70; lay[..., 1] = 170; lay[..., 2] = 255; lay[..., 3] = (wave * al * 150 * c01(a / .5)).astype(np.uint8)
    put(cv, Image.fromarray(lay, 'RGBA'), 360, 680)
    lightdot(cv, 360, 680, 330, (40, 120, 255), .35 * c01(a / .5))
    chip(cv, 360, 1100, 'MIENTRAS DUERMES, EL CEREBRO SE LAVA', CY, c01((a - .3) / .4), 22)
def particles(cv, a, n, flow=0.0, cx=360, cy=660, spread=300, seed=3, col='gold'):
    b = SP('ball_' + col, lambda: A.ball(26, (230, 190, 60) if col == 'gold' else (120, 200, 80), 1.0))
    r = random.Random(seed)
    for i in range(n):
        ang = r.uniform(0, TAU); dist = r.uniform(60, spread); ph = r.uniform(0, TAU)
        x = cx + math.cos(ang) * dist + math.sin(a * 1.3 + ph) * 8 + flow * (a * 260 + r.uniform(0, 200)); y = cy + math.sin(ang) * dist * .9 + math.cos(a * 1.1 + ph) * 8
        if x > 760: continue
        put(cv, b, x, y, r.uniform(.45, .9))
@elem
def e_zneuron(cv, x, y, s, a, mode='flow', **k):
    put(cv, SP('neuron', A.neuron), 360, 660, 1.15 + .02 * math.sin(a * 2))
    lightdot(cv, 360, 660, 120, (150, 120, 255), .5)
    if mode == 'flow':
        for i in range(5):
            yy = 420 + i * 110; xx = (a * 300 + i * 140) % 900 - 90
            lightdot(cv, xx, yy, 90, (40, 140, 255), .5)
        particles(cv, a, 26, 1.0)
        chip(cv, 360, 1120, 'BASURA TÓXICA', GD, c01(a / .4), 26)
    else:
        n = int(10 + 40 * c01(a / 3.0)); particles(cv, a, n, 0.0, spread=330, seed=5)
        lightdot(cv, 360, 660, 300, (255, 60, 40), .35 + .15 * math.sin(a * 6))
        day = 1 + int(c01(a / 3.0) * 3)
        chip(cv, 360, 1120, f'DÍA {day} · SE ACUMULA', RD, c01(a / .4), 26)
@elem
def e_zsign(cv, x, y, s, a, t_p=99, **k):
    sg = SP('stop', A.stop_sign); m = ez((a - t_p) / .8)
    put(cv, sg, 360, 760, .78, 1 - m * .85)
    if m > 0:
        # silueta de persona donde estaba la señal
        lay = Image.new('RGBA', (int(520), int(1100)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.ellipse([170, 40, 350, 230], fill=(8, 8, 20, 255)); d.rounded_rectangle([120, 220, 400, 900], radius=120, fill=(8, 8, 20, 255)); d.rectangle([200, 800, 320, 1100], fill=(8, 8, 20, 255))
        lay = lay.filter(ImageFilter.GaussianBlur(4))
        put(cv, lay, 360, 760, .78, m)
        for sx in (-1, 1): lightdot(cv, 360 + sx * 22, 640, 26, (255, 230, 200), m * (.7 + .3 * math.sin(a * 20)))
    chip(cv, 360, 1180, 'DÍA 4 · ALUCINACIONES', (255, 160, 120), c01(a / .4), 24)
@elem
def e_zhelmet(cv, x, y, s, a, **k):
    for i in range(3):
        lightdot(cv, 120 + i * 240, 300, 180, (220, 230, 255), .25 + .1 * math.sin(a * 3 + i))
    put(cv, headimg(blink_lid(a, 0.0, 2.6), 'calm', 1.0, True), 360, 740, 1.0 * (0.92 + .08 * eback(a / .4)))
    chip(cv, 360, 1120, 'SE CREÍA UN JUGADOR FAMOSO', GD, c01((a - .2) / .4), 24)
@elem
def e_zcount(cv, x, y, s, a, times=(), **k):
    nums = [100, 93, 86, 79, 72, 65]; cur = 0
    for i, t in enumerate(times):
        if a >= t: cur = i
    for i in range(cur + 1):
        age = a - times[i]; yy = 640 - (cur - i) * 120
        sz = 150 if i == cur else 70; al = 255 if i == cur else int(max(60, 200 - (cur - i) * 50))
        if i == cur: kin(cv, 360, yy, str(nums[i]), sz, WHT if i < 5 else RD, a, times[i], glow=(120, 150, 255) if i < 5 else (255, 60, 60))
        else: ptext(cv, 360, yy, str(nums[i]), sz, (170, 190, 240), al)
        if i == cur and i > 0: chip(cv, 560, yy - 30, '−7', CY, c01(age / .3), 30)
@elem
def e_zforgot(cv, x, y, s, a, **k):
    put(cv, headimg(blink_lid(a, .2, 2.0), 'tired', 1.0, False, -1 if (a % 2) < 1 else 1), 360, 740, 1.0)
    for i in range(3):
        k_ = c01((a - i * .25) / .3); ptext(cv, 220 + i * 140, 380 + 20 * math.sin(a * 3 + i), '?', 90 * eback(k_) + 1, GD, int(255 * k_), glow=(255, 200, 80))
    ptext(cv, 360, 1110, '65 ...', 60, (255, 120, 120), int(255 * (0.5 + .5 * math.sin(a * 5))))
@elem
def e_z264(cv, x, y, s, a, **k):
    put(cv, SP('clock', A.clock), 360, 600, .95)
    hands(cv, 360, 600, .95, a * 60, a * 5, 1)
    v = int(264 * ez(a / 1.6)); kin(cv, 360, 1020, f'{v} HORAS', 84, WHT, a, 0, glow=(120, 160, 255))
    chip(cv, 360, 1120, 'DESPIERTO', CY, c01((a - .4) / .4), 26)
@elem
def e_zsleep(cv, x, y, s, a, **k):
    put(cv, SP('bed', A.pillow_bed), 360, 760, .8)
    put(cv, headimg(1.0, 'sleep', 0.0), 360, 672, .55)
    put(cv, SP('bed_top', lambda: SP('bed', A.pillow_bed).crop((0, 700, 1440, 1500))), 360, 900, .8)
    for i in range(3):
        p = (a * .5 + i / 3) % 1; ptext(cv, 470 + p * 90, 480 - p * 200, 'z', 40 + 30 * p, (180, 200, 255), int(255 * math.sin(p * math.pi)))
    lightdot(cv, 600, 300, 120, (255, 240, 200), .4)
    chip(cv, 360, 1150, '≈ 15 HORAS DURMIENDO', CY, c01((a - .2) / .4), 26)
@elem
def e_zwarn(cv, x, y, s, a, **k):
    put(cv, headimg(blink_lid(a, 0, 2.5), 'scared', .6), 360, 760, 1.0)
    k_ = eback(a / .35)
    lightdot(cv, 360, 400, 200, (255, 40, 40), .5 + .2 * math.sin(a * 8))
    kin(cv, 360, 1110, 'NO LO INTENTES', 66, RD, a, 0, glow=(255, 40, 40))
@elem
def e_zrat(cv, x, y, s, a, **k):
    put(cv, SP('rat', A.rat), 360, 700, 1.05 * (0.9 + .1 * eback(a / .4)))
    for i in range(9):
        xx = 40 + i * 80; cv.ln([(xx, 300), (xx, 1080)], (170, 180, 200, 200), 6); cv.ln([(xx - 2, 300), (xx - 2, 1080)], (255, 255, 255, 90), 2)
    cv.ln([(20, 300), (700, 300)], (170, 180, 200, 230), 10); cv.ln([(20, 1080), (700, 1080)], (170, 180, 200, 230), 10)
    lightdot(cv, 360, 700, 340, (255, 40, 40), .25 + .12 * math.sin(a * 5))
    chip(cv, 360, 1150, 'MORTAL EN POCAS SEMANAS', RD, c01((a - .2) / .4), 26)
@elem
def e_zbook(cv, x, y, s, a, t_x=1.0, **k):
    put(cv, SP('book', A.book), 360, 680, 1.15 * (0.9 + .1 * eback(a / .4)), rot=4 * math.sin(a))
    if a > t_x: stamp(cv, 'PROHIBIDO', 360, 800, 62, (236, 50, 54), -8, max(eback((a - t_x) / .3), .01))
@elem
def e_zend(cv, x, y, s, a, **k):
    put(cv, SP('clock', A.clock), 560, 470, .34, .9); hands(cv, 560, 470, .34, a * 4, a * .3, .9)
    put(cv, headimg(blink_lid(a, .1, 2.6), 'tired'), 360, 760, 1.0)
    kin(cv, 360, 1080, '¿Y TÚ?', 100, WHT, a, .9, glow=(120, 160, 255))
    chip(cv, 360, 1180, 'TU RÉCORD EN COMENTARIOS', GD, c01((a - 1.4) / .4), 24)

# ======================= guion visual =======================
SEG = [
[Sh('znavy', [I('zhook')], (), PUSH, punch=.08, dof=1),
 Sh('zredn', [I('zxray')], (), PUSH, tr='flash', at='pasó', kick=6, dof=1)],
[Sh('znavy', [I('zname')], (), FLAT, tr='whip', dof=1),
 Sh('znavy', [I('zfair')], (), RISE, tr='whip', at='experimento', dof=1)],
[Sh('znavy', [I('z24')], (), PUSH, tr='slam', kick=5),
 Sh('zredn', [I('zdrunk')], (), FLAT, tr='whip', at='cerebro', shake=.8)],
[Sh('znavy', [I('zeye')], (), EYES, tr='zoom', dof=1),
 Sh('zdeep', [I('zmicro')], (), PUSH, tr='whip', at='microsueños')],
[Sh('zdeep', [I('zwash')], (), PUSH, tr='flash', at=.0),
 Sh('zdeep', [I('zneuron', mode='flow')], (), FLAT, tr='zoom', at='basura')],
[Sh('zredn', [I('zneuron', mode='acc')], (), PUSH, shake=.4)],
[Sh('zstreet', [I('zsign', t_p=cue(6, 'persona', 3.0))], (), PUSH),
 Sh('znavy', [I('zhelmet')], (), FLAT, tr='whip', at='Después', kick=4)],
[Sh('znavy', [I('zcount', times=(0.0,))], (), FLAT),
 Sh('zredn', [I('zforgot')], (), PUSH, tr='slam', at='olvidado', kick=6)],
[Sh('znavy', [I('z264')], (), PUSH),
 Sh('zdeep', [I('zsleep')], (), PULL, tr='flash', at='durmió')],
[Sh('zredn', [I('zwarn')], (), PUSH, kick=5),
 Sh('zdeep', [I('zrat')], (), FLAT, tr='whip', at='ratas')],
[Sh('znavy', [I('zbook', t_x=cue(10, 'peligroso', 3.0))], (), PUSH, tr='whip'),
 Sh('znavy', [I('zend')], (), PULL, tr='whip', at='Cuántas')],
]

def _count_times():
    # 100 al decir 'cien', luego -7 cada ~0.35 s hasta 65 al decir 'sesenta'
    t100 = cue(7, 'cien', 2.0); t65 = cue(7, 'sesenta', 3.4)
    return tuple([0.0 if False else t100 + (t65 - t100) * i / 5 for i in range(6)])
SEG[7][0]['items'][0]['kw']['times'] = _count_times()

if __name__ == '__main__': run(SEG, KEYS)
