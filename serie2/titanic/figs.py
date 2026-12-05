# Figuras de época (1912) con sombreado; vista lateral/3-4. h = altura total en px.
import math, random
from ship import gpoly, gdot, mixc
TAU = 2 * math.pi
SKINS = [(236, 196, 160), (222, 178, 140), (200, 150, 112), (246, 210, 178)]
KINDS = {
    'gent':    dict(coat=(24, 24, 30), legs=(20, 20, 26), shirt=(240, 240, 236), hat='top', hair=(50, 36, 24)),
    'lady':    dict(coat=(120, 40, 60), legs=None, dress=True, hat='wide', hair=(90, 50, 30)),
    'lady2':   dict(coat=(40, 70, 110), legs=None, dress=True, hat='wide', hair=(40, 30, 24)),
    'poor':    dict(coat=(92, 70, 50), legs=(60, 52, 44), shirt=(170, 160, 140), hat='flat', hair=(60, 40, 26)),
    'poorw':   dict(coat=(70, 60, 70), legs=None, dress=True, hat='scarf', hair=(60, 40, 30)),
    'child':   dict(coat=(110, 90, 70), legs=(70, 60, 50), shirt=(200, 190, 170), hat='flat', hair=(120, 80, 40), small=True),
    'girl':    dict(coat=(150, 70, 70), legs=None, dress=True, hat=None, hair=(140, 90, 40), small=True),
    'officer': dict(coat=(20, 26, 44), legs=(20, 26, 44), shirt=(240, 240, 236), hat='cap', hair=(60, 50, 40), gold=True),
    'captain': dict(coat=(20, 26, 44), legs=(20, 26, 44), shirt=(240, 240, 236), hat='cap', hair=(230, 230, 230), gold=True, beard=True),
    'stoker':  dict(coat=(70, 70, 70), legs=(40, 40, 44), shirt=(70, 70, 70), hat=None, hair=(30, 26, 24), dirty=True),
    'sailor':  dict(coat=(30, 34, 50), legs=(30, 34, 50), shirt=(200, 200, 200), hat='flat', hair=(60, 40, 30)),
    'musician': dict(coat=(18, 18, 24), legs=(18, 18, 24), shirt=(240, 240, 236), hat=None, hair=(50, 40, 30)),
    'radio':   dict(coat=(30, 34, 46), legs=(30, 34, 46), shirt=(236, 236, 230), hat=None, hair=(70, 50, 30), phones=True),
}
OUT = (10, 10, 12)
def limb(cv, p0, p1, w, col, out=True):
    if out: cv.ln([p0, p1], OUT, w + 3)
    cv.ln([p0, p1], col, w)
def figure(cv, x, y, h, kind='gent', a=0.0, pose='stand', face=1, phase=0.0, jacket=False, lit=1.0, skin=None):
    K = KINDS[kind]; sc = h / 180.0
    if K.get('small'): pass
    sk = skin if skin is not None else SKINS[int(abs(x * 7 + y)) % 4]
    dk = lambda c, k=lit: tuple(int(v * (.35 + .65 * k)) for v in c)
    ph = a * 4 + phase
    hip = (x, y - 92 * sc); neck = (x + face * 3 * sc, y - 148 * sc); head = (x + face * 5 * sc, y - 164 * sc)
    lean = 0.0
    # piernas
    if pose in ('walk', 'run'):
        sw = math.sin(ph * (1.6 if pose == 'walk' else 2.6)) * (22 if pose == 'walk' else 36)
    else: sw = 0
    lw = 13 * sc
    def leg(ang, col):
        r = math.radians(ang); kx, ky = hip[0] + math.sin(r) * 46 * sc * face, hip[1] + math.cos(r) * 46 * sc
        fx, fy = kx + math.sin(r * .4) * 46 * sc * face, y - 4 * sc
        limb(cv, hip, (kx, ky), lw, col); limb(cv, (kx, ky), (fx, fy), lw * .9, col); cv.ell(fx - 6 * sc + face * 4 * sc, fy - 5 * sc, fx + 12 * sc * (1 if face > 0 else -1) + 4 * sc, fy + 4 * sc, (16, 14, 14))
    if pose == 'swim':
        pass
    elif K.get('dress'):
        sway = math.sin(ph) * 3 * sc if pose in ('walk', 'run') else 0
        sk_ = [(x - 16 * sc, y - 100 * sc), (x + 16 * sc, y - 100 * sc), (x + 34 * sc + sway, y), (x - 34 * sc + sway, y)]
        gpoly(cv, sk_, dk(mixc(K['coat'], (255, 255, 255), .15)), dk(mixc(K['coat'], (0, 0, 0), .4)), OUT, 2, gloss=.15, horiz=True)
    else:
        leg(-sw - 4, dk(mixc(K['legs'], (0, 0, 0), .25))); leg(sw + 4, dk(K['legs']))
    # torso
    tw = 22 * sc
    tor = [(hip[0] - tw * .78, hip[1] + 8 * sc), (hip[0] + tw * .78, hip[1] + 8 * sc), (hip[0] + tw * .72, hip[1] - 20 * sc), (neck[0] + tw * 1.02, neck[1] + 16 * sc), (neck[0] + tw * .8, neck[1] + 4 * sc), (neck[0] + tw * .3, neck[1] + 1 * sc),
           (neck[0] - tw * .3, neck[1] + 1 * sc), (neck[0] - tw * .8, neck[1] + 4 * sc), (neck[0] - tw * 1.02, neck[1] + 16 * sc), (hip[0] - tw * .72, hip[1] - 20 * sc)]
    if pose == 'swim': tor = [(neck[0] - tw, neck[1] + 6 * sc), (neck[0] + tw, neck[1] + 6 * sc), (neck[0] + tw, neck[1] + 20 * sc), (neck[0] - tw, neck[1] + 20 * sc)]
    gpoly(cv, tor, dk(mixc(K['coat'], (255, 255, 255), .2)), dk(mixc(K['coat'], (0, 0, 0), .35)), OUT, 2, gloss=.12, horiz=True)
    if K.get('shirt') and kind not in ('stoker',):
        cv.poly([(neck[0] - 6 * sc, neck[1] + 4 * sc), (neck[0] + 6 * sc, neck[1] + 4 * sc), (neck[0], neck[1] + 34 * sc)], dk(K['shirt']))
        if kind in ('gent', 'musician'): cv.poly([(neck[0] - 7 * sc, neck[1] + 6 * sc), (neck[0] + 7 * sc, neck[1] + 6 * sc), (neck[0], neck[1] + 11 * sc)], (14, 14, 16))
    if K.get('gold'):
        for q in range(3): cv.ell(neck[0] + face * 8 * sc - 2 * sc, neck[1] + (14 + q * 12) * sc - 2 * sc, neck[0] + face * 8 * sc + 2 * sc, neck[1] + (14 + q * 12) * sc + 2 * sc, (230, 190, 90))
    if jacket:
        jk = [(neck[0] - tw * 1.05, neck[1] + 10 * sc), (neck[0] + tw * 1.05, neck[1] + 10 * sc), (neck[0] + tw * 1.0, neck[1] + 46 * sc), (neck[0] - tw * 1.0, neck[1] + 46 * sc)]
        gpoly(cv, jk, dk((250, 250, 240)), dk((190, 190, 176)), OUT, 1.5, gloss=.2)
        for q in range(2): cv.ln([(neck[0] - tw, neck[1] + (20 + q * 14) * sc), (neck[0] + tw, neck[1] + (20 + q * 14) * sc)], dk((150, 150, 140)), 1.5 * sc)
    # brazos
    sh_ = (neck[0], neck[1] + 12 * sc); aw = 11 * sc
    def arm(a1, a2, col, prop=None):
        r1, r2 = math.radians(a1), math.radians(a1 + a2)
        e = (sh_[0] + math.sin(r1) * 40 * sc * face, sh_[1] + math.cos(r1) * 40 * sc); hd = (e[0] + math.sin(r2) * 38 * sc * face, e[1] + math.cos(r2) * 38 * sc)
        limb(cv, sh_, e, aw, col); limb(cv, e, hd, aw * .9, col); cv.ell(hd[0] - 5 * sc, hd[1] - 5 * sc, hd[0] + 5 * sc, hd[1] + 5 * sc, dk(sk), OUT, 1.2); return hd
    ac = dk(mixc(K['coat'], (0, 0, 0), .15))
    if pose == 'wave': arm(10, 10, dk(mixc(K['coat'], (0, 0, 0), .3))); arm(160 + math.sin(ph * 2) * 18, 20, ac)
    elif pose == 'ring': arm(10, 10, dk(mixc(K['coat'], (0, 0, 0), .3))); hd = arm(150 + 20 * math.sin(ph * 3), 10, ac)
    elif pose == 'point': arm(10, 10, dk(mixc(K['coat'], (0, 0, 0), .3))); arm(95, 0, ac)
    elif pose == 'wheel': arm(70 + math.sin(ph) * 15, 40, dk(mixc(K['coat'], (0, 0, 0), .3))); arm(80 - math.sin(ph) * 15, 30, ac)
    elif pose == 'shovel':
        s_ = math.sin(ph * 1.2); h1 = arm(60 + 40 * s_, 30, dk(mixc(K['coat'], (0, 0, 0), .3))); h2 = arm(40 + 50 * s_, 50, ac)
        tip = (h2[0] + face * (50 + 20 * s_) * sc, h2[1] + (30 - 30 * s_) * sc); cv.ln([h1, tip], (110, 80, 50), 4 * sc); cv.poly([tip, (tip[0] + face * 18 * sc, tip[1] + 4 * sc), (tip[0] + face * 14 * sc, tip[1] + 16 * sc), (tip[0] - face * 2 * sc, tip[1] + 12 * sc)], (90, 90, 96))
    elif pose == 'violin':
        hb = arm(55, 70, dk(mixc(K['coat'], (0, 0, 0), .3)))
        vx, vy = neck[0] + face * 14 * sc, neck[1] + 8 * sc; cv.poly([(vx, vy), (vx + face * 34 * sc, vy + 10 * sc), (vx + face * 32 * sc, vy + 20 * sc), (vx - face * 4 * sc, vy + 12 * sc)], (150, 70, 30)); cv.ln([(vx + face * 34 * sc, vy + 14 * sc), (vx + face * 54 * sc, vy + 20 * sc)], (40, 20, 10), 3 * sc)
        bw = math.sin(ph * 2.2) * 20; hd = arm(70 + bw, 40, ac); cv.ln([(hd[0] - face * 30 * sc, hd[1] - 30 * sc), (hd[0] + face * 30 * sc, hd[1] + 24 * sc)], (220, 200, 160), 1.5 * sc)
    elif pose == 'cello':
        cx_, cy_ = x + face * 30 * sc, y - 60 * sc; gpoly(cv, [(cx_ - 14 * sc, cy_ - 50 * sc), (cx_ + 14 * sc, cy_ - 50 * sc), (cx_ + 22 * sc, cy_ + 40 * sc), (cx_ - 22 * sc, cy_ + 40 * sc)], (170, 80, 30), (90, 40, 16), OUT, 1.5, gloss=.3)
        cv.ln([(cx_, cy_ - 50 * sc), (cx_ - face * 6 * sc, cy_ - 100 * sc)], (40, 20, 10), 4 * sc); arm(110, -40, dk(mixc(K['coat'], (0, 0, 0), .3)))
        bw = math.sin(ph * 2.2) * 18; hd = arm(50 + bw, 50, ac); cv.ln([(hd[0] - face * 40 * sc, hd[1]), (hd[0] + face * 30 * sc, hd[1] + 6 * sc)], (220, 200, 160), 1.5 * sc)
    elif pose == 'type':
        arm(60, 40, dk(mixc(K['coat'], (0, 0, 0), .3))); arm(70 + 8 * abs(math.sin(ph * 6)), 40, ac)
    elif pose == 'hold':
        arm(40, 60, dk(mixc(K['coat'], (0, 0, 0), .3))); arm(50, 70, ac)
    elif pose == 'swim':
        arm(150 + math.sin(ph) * 20, 20, ac)
    elif pose in ('walk', 'run'):
        arm(-sw * .8, 20, dk(mixc(K['coat'], (0, 0, 0), .3))); arm(sw * .8, 20, ac)
    else:
        arm(8, 6, dk(mixc(K['coat'], (0, 0, 0), .3))); arm(-6 + math.sin(ph * .5) * 3, 8, ac)
    # cabeza
    hr = 15 * sc; hx, hy = head
    cv.ln([neck, (hx, hy + hr * .6)], dk(sk), 9 * sc)
    gpoly(cv, [(hx + math.cos(t) * hr, hy + math.sin(t) * hr * 1.12) for t in [i / 16 * TAU for i in range(16)]], dk(mixc(sk, (255, 255, 255), .1)), dk(mixc(sk, (0, 0, 0), .2)), OUT, 1.5, gloss=.1, horiz=True)
    cv.poly([(hx + face * hr * .95, hy - 2 * sc), (hx + face * (hr + 5 * sc), hy + 4 * sc), (hx + face * hr * .9, hy + 6 * sc)], dk(sk))
    cv.ell(hx + face * 7 * sc - 1.8 * sc, hy - 3 * sc, hx + face * 7 * sc + 1.8 * sc, hy + 1 * sc, (20, 16, 16))
    hair = dk(K['hair'])
    cv.poly([(hx - hr * 1.02, hy + 2 * sc), (hx - hr * .9, hy - hr * .8), (hx, hy - hr * 1.15), (hx + hr * .9, hy - hr * .8), (hx + face * hr * .3, hy - hr * .5), (hx - face * hr * .5, hy + 4 * sc)], hair)
    if K.get('beard'): cv.poly([(hx - face * 4 * sc, hy + 4 * sc), (hx + face * hr, hy + 4 * sc), (hx + face * 8 * sc, hy + hr * 1.3), (hx - face * 6 * sc, hy + hr)], dk((236, 236, 236)))
    if K.get('dirty'): cv.ell(hx - 2 * sc, hy + 4 * sc, hx + 8 * sc, hy + 10 * sc, (0, 0, 0, 35))
    if K.get('phones'): cv.ln([(hx - hr, hy), (hx, hy - hr * 1.2), (hx + hr, hy)], (30, 30, 30), 3 * sc); cv.ell(hx - face * 6 * sc - 5 * sc, hy - 4 * sc, hx - face * 6 * sc + 5 * sc, hy + 8 * sc, (30, 30, 30))
    hat = K.get('hat')
    if hat == 'top': cv.rr(hx - hr * 1.3, hy - hr * .95, hx + hr * 1.3, hy - hr * .75, 2, (14, 14, 16)); gpoly(cv, [(hx - hr * .8, hy - hr * .8), (hx + hr * .8, hy - hr * .8), (hx + hr * .75, hy - hr * 2.4), (hx - hr * .75, hy - hr * 2.4)], (50, 50, 56), (12, 12, 14), OUT, 1, horiz=True)
    elif hat == 'wide': cv.ell(hx - hr * 2.0, hy - hr * 1.2, hx + hr * 2.0, hy - hr * .6, dk(mixc(K['coat'], (40, 40, 40), .5)), OUT, 1); cv.ell(hx - hr * .9, hy - hr * 1.9, hx + hr * .9, hy - hr * .7, dk(mixc(K['coat'], (255, 255, 255), .2))); cv.ell(hx + hr * .2, hy - hr * 1.9, hx + hr * 1.2, hy - hr * 1.3, (240, 230, 220))
    elif hat == 'flat': cv.poly([(hx - hr * 1.05, hy - hr * .5), (hx - hr * .8, hy - hr * 1.15), (hx + hr * .9, hy - hr * 1.1), (hx + face * hr * 1.6, hy - hr * .55)], dk((70, 64, 58)))
    elif hat == 'cap':
        cv.rr(hx - hr * 1.05, hy - hr * 1.35, hx + hr * 1.05, hy - hr * .7, 3, dk((240, 240, 236)) if kind == 'captain' else dk((24, 30, 50)), OUT, 1)
        cv.poly([(hx + face * hr * .2, hy - hr * .7), (hx + face * hr * 1.5, hy - hr * .6), (hx + face * hr * .3, hy - hr * .45)], (10, 10, 12)); cv.ell(hx + face * 3 * sc - 3 * sc, hy - hr * 1.1, hx + face * 3 * sc + 3 * sc, hy - hr * .9, (230, 190, 90))
    elif hat == 'scarf': cv.poly([(hx - hr * 1.2, hy + hr * .6), (hx - hr * 1.1, hy - hr * 1.1), (hx + hr * .9, hy - hr * 1.2), (hx + hr * .5, hy - hr * .4), (hx - hr * .3, hy + hr * 1.1)], dk((110, 90, 100)))
