"""Rig 2D articulado: personaje de perfil con articulaciones (cadera, rodillas, hombros, codos), poses animadas y utilería."""
from kit import *
import kit
from detail import limb, head, SKIN

def body(cv, x, y, s, P, face=1, shirt=(70, 90, 120), pants=(50, 56, 70), skin=0, hair=(40, 30, 24), mood='n', helmet=None, lamp=False, cap=None,
         prop=None, a=0.0, tie=None, beam=12, vest=None, shoes=(26, 24, 28)):
    g = math.radians; sk = SKIN[skin % 4] if isinstance(skin, int) else skin
    def dv(deg): r = g(deg); return (math.sin(r) * face, math.cos(r))
    TH, SH_, TO, UA, FA = 72 * s, 68 * s, 100 * s, 58 * s, 54 * s
    hip = (x + P.get('hx', 0) * s * face, y - (TH + SH_) + P.get('hy', 0) * s)
    lr = g(P.get('lean', 0)); tv = (math.sin(lr) * face, -math.cos(lr)); nv = (-tv[1], tv[0])
    top = (hip[0] + tv[0] * TO, hip[1] + tv[1] * TO); sh = (top[0] - tv[0] * 14 * s, top[1] - tv[1] * 14 * s)
    def leg(t, k):
        K = (hip[0] + dv(t)[0] * TH, hip[1] + dv(t)[1] * TH); F = (K[0] + dv(t - k)[0] * SH_, K[1] + dv(t - k)[1] * SH_); return K, F
    def arm(u, e):
        E = (sh[0] + dv(u)[0] * UA, sh[1] + dv(u)[1] * UA); Hh = (E[0] + dv(u + e)[0] * FA, E[1] + dv(u + e)[1] * FA); return E, Hh
    def dleg(t, k, col):
        K, F = leg(t, k); limb(cv, hip, K, 31 * s, col); limb(cv, K, F, 27 * s, shade(col, .94))
        cv.ell(F[0] - 16 * s + face * 9 * s, F[1] - 9 * s, F[0] + 16 * s + face * 9 * s + face * 6 * s, F[1] + 9 * s, shoes, OUT, 2.2)
    def darm(u, e, col):
        E, Hh = arm(u, e); limb(cv, sh, E, 25 * s, col); limb(cv, E, Hh, 22 * s, shade(col, .95)); cv.ell(Hh[0] - 11 * s, Hh[1] - 11 * s, Hh[0] + 11 * s, Hh[1] + 11 * s, sk, OUT, 2); return Hh
    if prop == 'bag':
        bx, by = sh[0] - face * 34 * s, sh[1] - 6 * s
        cv.ell(bx - 40 * s, by - 46 * s, bx + 40 * s, by + 50 * s, (168, 140, 96), OUT, 2.5); cv.ell(bx - 30 * s, by - 34 * s, bx - 6 * s, by + 30 * s, (255, 255, 255, 40))
        cv.rr(bx - 12 * s, by - 58 * s, bx + 12 * s, by - 42 * s, 4, (120, 96, 60), OUT, 2); cv.tx(bx, by + 6 * s, 'R$', int(24 * s), (70, 50, 30))
    dleg(P.get('rt', 0), P.get('rk', 0), shade(pants, .74)); darm(P.get('ra', 0), P.get('re', 0), shade(shirt, .74))
    tor = [(hip[0] + nv[0] * 34 * s, hip[1] + nv[1] * 34 * s), (top[0] + nv[0] * 41 * s, top[1] + nv[1] * 41 * s), (top[0] - nv[0] * 41 * s, top[1] - nv[1] * 41 * s), (hip[0] - nv[0] * 34 * s, hip[1] - nv[1] * 34 * s)]
    cv.poly(tor, shirt); cv.ell(top[0] - 41 * s, top[1] - 22 * s, top[0] + 41 * s, top[1] + 22 * s, shirt); cv.ln(tor + [tor[0]], OUT, 3)
    cv.poly([tor[0], tor[1], ((tor[1][0] + tor[2][0]) / 2, (tor[1][1] + tor[2][1]) / 2), ((tor[0][0] + tor[3][0]) / 2, (tor[0][1] + tor[3][1]) / 2)], (0, 0, 0, 34))
    if vest: cv.poly([((tor[0][0] * 2 + tor[3][0]) / 3, (tor[0][1] * 2 + tor[3][1]) / 3), ((tor[1][0] * 2 + tor[2][0]) / 3, (tor[1][1] * 2 + tor[2][1]) / 3), ((tor[2][0] * 2 + tor[1][0]) / 3, (tor[2][1] * 2 + tor[1][1]) / 3), ((tor[3][0] * 2 + tor[0][0]) / 3, (tor[3][1] * 2 + tor[0][1]) / 3)], vest)
    bp = (hip[0] + tv[0] * 12 * s, hip[1] + tv[1] * 12 * s); cv.ln([(bp[0] + nv[0] * 35 * s, bp[1] + nv[1] * 35 * s), (bp[0] - nv[0] * 35 * s, bp[1] - nv[1] * 35 * s)], (30, 26, 28), 9 * s)
    if tie: cv.ln([(top[0] - tv[0] * 4 * s, top[1] - tv[1] * 4 * s), (hip[0] + tv[0] * 34 * s, hip[1] + tv[1] * 34 * s)], tie, 9 * s)
    dleg(P.get('lt', 0), P.get('lk', 0), pants)
    hc = (top[0] + tv[0] * 44 * s, top[1] + tv[1] * 44 * s); hs = s * .95; r = 34 * hs
    head(cv, hc[0], hc[1], hs, sk, hair, face * .85, mood, cap=cap, badge=cap is not None, look=face * .8, blink=1.0 if (a * 1.3) % 3.2 < .12 else 0.0)
    if helmet:
        dome = [(hc[0] + math.cos(t) * r * 1.07, hc[1] - .1 * r + math.sin(t) * r * 1.12) for t in [math.pi + i * math.pi / 16 for i in range(17)]]
        cv.poly(dome, helmet); cv.ln(dome, OUT, 2.5); cv.rr(hc[0] - r * 1.18, hc[1] - .2 * r, hc[0] + r * 1.18, hc[1] - .02 * r, 4, shade(helmet, .8), OUT, 2)
        if lamp:
            lx, ly = hc[0] + face * r * .55, hc[1] - r * .78; ang = g(beam)
            d1 = (face * math.cos(ang - .2), math.sin(ang - .2)); d2 = (face * math.cos(ang + .2), math.sin(ang + .2)); L = 560 * s
            cv.poly([(lx, ly), (lx + d1[0] * L, ly + d1[1] * L), (lx + d2[0] * L, ly + d2[1] * L)], (255, 244, 200, 36))
            cv.poly([(lx, ly), (lx + d1[0] * L * .5, ly + d1[1] * L * .5 + 10 * s), (lx + d2[0] * L * .5, ly + d2[1] * L * .5 - 10 * s)], (255, 244, 200, 30))
            spr(cv, glow(46 * s, (255, 244, 200), 230, 1.7), lx - 46 * s, ly - 46 * s); cv.ell(lx - 8 * s, ly - 8 * s, lx + 8 * s, ly + 8 * s, (255, 252, 230), OUT, 1.5)
    Hn = darm(P.get('la', 0), P.get('le', 0), shirt)
    if prop in ('pick', 'shovel', 'drill', 'light', 'case'):
        d = dv(P.get('la', 0) + P.get('le', 0)); n2 = (-d[1], d[0])
        if prop == 'pick':
            e0 = (Hn[0] - d[0] * 30 * s, Hn[1] - d[1] * 30 * s); e1 = (Hn[0] + d[0] * 96 * s, Hn[1] + d[1] * 96 * s); cv.ln([e0, e1], (120, 84, 50), 9 * s)
            cv.poly([(e1[0] + n2[0] * 46 * s, e1[1] + n2[1] * 46 * s), (e1[0] + d[0] * 10 * s, e1[1] + d[1] * 10 * s), (e1[0] - n2[0] * 46 * s - d[0] * 14 * s, e1[1] - n2[1] * 46 * s - d[1] * 14 * s), (e1[0] - d[0] * 8 * s, e1[1] - d[1] * 8 * s)], (150, 156, 170))
        elif prop == 'shovel':
            e0 = (Hn[0] - d[0] * 40 * s, Hn[1] - d[1] * 40 * s); e1 = (Hn[0] + d[0] * 92 * s, Hn[1] + d[1] * 92 * s); cv.ln([e0, e1], (120, 84, 50), 8 * s)
            b = [(e1[0] + n2[0] * 18 * s, e1[1] + n2[1] * 18 * s), (e1[0] + n2[0] * 18 * s + d[0] * 44 * s, e1[1] + n2[1] * 18 * s + d[1] * 44 * s), (e1[0] + d[0] * 56 * s, e1[1] + d[1] * 56 * s), (e1[0] - n2[0] * 18 * s + d[0] * 44 * s, e1[1] - n2[1] * 18 * s + d[1] * 44 * s), (e1[0] - n2[0] * 18 * s, e1[1] - n2[1] * 18 * s)]
            cv.poly(b, (150, 156, 170)); cv.ln(b + [b[0]], OUT, 2)
        elif prop == 'drill':
            cv.rr(Hn[0] - 24 * s, Hn[1] - 20 * s, Hn[0] + 24 * s, Hn[1] + 20 * s, 8, (236, 180, 40), OUT, 2.5); e1 = (Hn[0] + d[0] * 70 * s, Hn[1] + d[1] * 70 * s); cv.ln([Hn, e1], (200, 206, 220), 7 * s)
        elif prop == 'light':
            cv.rr(Hn[0] - 8 * s, Hn[1] - 8 * s, Hn[0] + 8 * s, Hn[1] + 8 * s, 3, (40, 40, 46), None); L = 420 * s
            cv.poly([Hn, (Hn[0] + (d[0] + n2[0] * .3) * L, Hn[1] + (d[1] + n2[1] * .3) * L), (Hn[0] + (d[0] - n2[0] * .3) * L, Hn[1] + (d[1] - n2[1] * .3) * L)], (255, 244, 200, 40))
        elif prop == 'case':
            cv.rr(Hn[0] - 26 * s, Hn[1] + 4 * s, Hn[0] + 26 * s, Hn[1] + 44 * s, 5, (90, 60, 40), OUT, 2.5)
    return {'hip': hip, 'top': top, 'head': hc, 'hand': Hn}

def _c(x): return max(0.0, x)
def P_stand(a): b = math.sin(a * 2) * 1.5; return dict(lean=2, hy=b, lt=5, rt=-5, lk=4, rk=4, la=10, le=12, ra=-8, re=12)
def P_walk(a, f=1.6, amp=28):
    ph = a * f * 2 * math.pi; sw = math.sin(ph)
    return dict(lean=5, hy=-abs(math.cos(ph)) * 5, lt=amp * sw, rt=-amp * sw, lk=10 + 40 * _c(math.sin(ph - 1.7)), rk=10 + 40 * _c(math.sin(ph + 1.45)), la=-amp * .9 * sw, ra=amp * .9 * sw, le=18, re=18)
def P_run(a): d = P_walk(a, 2.5, 50); d.update(lean=17, hy=d['hy'] * 1.8, lk=d['lk'] * 1.7, rk=d['rk'] * 1.7, le=85, re=85); return d
def P_dig(a):
    c = (a * .95) % 1.0; u = eio(c / .5) if c < .5 else (1 - eio((c - .5) / .12) if c < .62 else 0.0)
    return dict(lean=38 - 30 * u, hy=10, lt=24, rt=-14, lk=30, rk=20, la=55 + 115 * u, le=30 - 25 * u, ra=45 + 115 * u, re=35 - 25 * u)
def P_shovel(a):
    c = (a * .8) % 1.0; u = math.sin(c * math.pi)
    return dict(lean=40 - 28 * u, hy=12, lt=26, rt=-12, lk=34, rk=18, la=70 + 50 * u, le=20, ra=60 + 50 * u, re=30)
def P_crawl(a):
    sw = math.sin(a * 5)
    return dict(lean=80, hy=68, lt=8 + 14 * sw, rt=8 - 14 * sw, lk=98, rk=98, la=12 - 26 * sw, ra=12 + 26 * sw, le=0, re=0)
def P_drillup(a):
    j = math.sin(a * 46) * 3
    return dict(lean=-6, hy=6, lt=14, rt=-12, lk=14, rk=10, la=162 + j, le=12, ra=156 - j, re=18)
def P_carry(a): d = P_walk(a, 1.3, 22); d.update(la=165, le=150, lean=9); return d
def P_pass(a):
    u = (math.sin(a * 3.2) + 1) / 2
    return dict(lean=4, hy=4, lt=8, rt=-8, lk=10, rk=8, la=90 + 75 * u, le=20, ra=80 + 75 * u, re=28)
def P_shock(a):
    k = min(1, a / .35); j = math.sin(a * 30) * 2 * (1 - min(1, a / 1.2))
    return dict(lean=-8 * k, hy=0, lt=6, rt=-8, lk=4, rk=4, la=10 + 140 * k + j, le=10 + 60 * k, ra=10 + 130 * k - j, re=10 + 70 * k)
def P_cheer(a): w = math.sin(a * 7) * 18; return dict(lean=-4, hy=-abs(math.sin(a * 3.5)) * 10, lt=8, rt=-8, lk=6, rk=6, la=165 + w, le=10, ra=160 - w, re=12)
def P_hands(a): b = math.sin(a * 2) * 1.5; return dict(lean=4, hy=b, lt=5, rt=-5, lk=4, rk=4, la=60, le=60, ra=55, re=65)
POSES = dict(stand=P_stand, walk=P_walk, run=P_run, dig=P_dig, shovel=P_shovel, crawl=P_crawl, drillup=P_drillup, carry=P_carry, pass_=P_pass, shock=P_shock, cheer=P_cheer, hands=P_hands)

ROBBER = dict(shirt=(60, 70, 86), pants=(44, 48, 58), helmet=(240, 190, 40), lamp=True)
OFFICE = dict(shirt=(236, 238, 244), pants=(40, 46, 62), tie=(170, 40, 50))
COP = dict(shirt=(40, 60, 110), pants=(30, 40, 70), cap=(28, 36, 70))

@elem
def e_guy(cv, x, y, s, a, pose='stand', face=1, phase=0.0, look=None, **k):
    kw = dict(ROBBER if look == 'robber' else OFFICE if look == 'office' else COP if look == 'cop' else {}); kw.update(k)
    cv.ell(x - 60 * s, y - 9 * s, x + 60 * s, y + 9 * s, (0, 0, 0, 110))
    return body(cv, x, y, s, POSES[pose](a + phase), face=face, a=a, **kw)
