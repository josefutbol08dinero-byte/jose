import sys; sys.path.insert(0, '/home/user/jose/serie2')
from kit import *
import kit
_sp = importlib.util.spec_from_file_location('chapostory', '/home/user/jose/serie2/chapo/story.py'); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
import detail
from detail import smooth, head, limb, SKIN as SK
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
I = _m.I
def Sh(bg, items, fx=(), cam=None, at=None, tr=None, shake=0.0, kick=0.0, punch=0.0):
    d = {'bg': bg, 'items': items, 'fx': fx}
    for k, v in (('cam', cam), ('at', at), ('tr', tr)):
        if v is not None: d[k] = v
    d.update(shake=shake, kick=kick, punch=punch); return d
CY = (90, 220, 255); RD = (236, 60, 60); AM = (255, 184, 48); GR = (110, 230, 150); WHT = (255, 255, 255); BL = (90, 130, 255)
KEYS = {'corazón', 'cien', 'mil', 'pecho', 'pulmones', 'costillas', 'puño', 'trescientos', 'cuatro', 'cavidades', 'derecho', 'izquierdo', 'oxígeno', 'válvulas', 'pum', 'nódulo', 'sinusal', 'eléctrica', 'cerebro', 'mitocondrias', 'energía', 'tercio', 'descansa', 'relaja', 'siete', 'litros', 'millones', 'latidos', 'ahora', 'ti'}
PUSH = (1.0, 1.12, .5, .5, .5, .5); PULL = (1.12, 1.0, .5, .5, .5, .5); FLAT = (1.0, 1.04, .5, .5, .5, .5); PANR = (1.1, 1.1, .4, .6, .5, .5)
BPM = 72.0; T = 60.0 / BPM

def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def mixc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def beat(a): ph = (a % T) / T; return math.exp(-((ph - .1) / .05) ** 2) + .55 * math.exp(-((ph - .3) / .05) ** 2)
def ecg(ph):
    g = lambda c, w, h: h * math.exp(-((ph - c) / w) ** 2)
    return g(.08, .025, .12) - g(.17, .008, .15) + g(.19, .009, 1.0) - g(.215, .01, .3) + g(.42, .045, .25)
def tube(cv, pts, w, col, out=OUT):
    cv.ln(pts, out, w + 6); cv.ln(pts, col, w); cv.ln([(x - w * .18, y - w * .18) for x, y in pts], shade(col, 1.35), max(2, w * .22))
def pill(cv, x, y, text, col=WHT, size=22):
    wd = len(text) * size * .6 + 28; cv.rr(x - wd / 2, y - size * .8, x + wd / 2, y + size * .8, size * .8, (0, 8, 20, 190), col, 2); cv.tx(x, y, text, size, col)
def lead(cv, p0, p1, col=CY):
    cv.ln([p0, p1], col + (200,), 2); cv.ell(p0[0] - 5, p0[1] - 5, p0[0] + 5, p0[1] + 5, col)
def along(pts, t):
    L = [0.0]
    for i in range(1, len(pts)): L.append(L[-1] + math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))
    d = t * L[-1]
    for i in range(1, len(pts)):
        if d <= L[i]: k = (d - L[i - 1]) / max(L[i] - L[i - 1], 1e-6); return (pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k)
    return pts[-1]
def rbc(cv, x, y, r, al=200):
    cv.ell(x - r, y - r * .8, x + r, y + r * .8, (190, 30, 40, al)); cv.ell(x - r * .5, y - r * .38, x + r * .5, y + r * .38, (140, 16, 26, al)); cv.ell(x - r * .7, y - r * .62, x - r * .1, y - r * .2, (255, 120, 120, int(al * .5)))

# ---------------- fondos ----------------
def bg_med(cv, lt, pan=0, cells=True, tint=(0, 0, 0), **k):
    for i in range(40): cv.rr(-5, i * 33 - 1, 725, (i + 1) * 33 + 1, 0, mixc((4, 10, 24), (12, 30, 58), i / 39), None)
    off = (lt * 12) % 60
    for i in range(14): cv.ln([(i * 60 - off, 0), (i * 60 - off, 1280)], (90, 220, 255, 12), 1)
    for j in range(23): cv.ln([(0, j * 60 - off), (720, j * 60 - off)], (90, 220, 255, 12), 1)
    spr(cv, glow(520, (40, 110, 200), 60, 2.0), 360 - 520, 820 - 520)
    if cells:
        r = random.Random(4)
        for i in range(16):
            x = (r.uniform(0, 800) + lt * r.uniform(8, 30) + pan * .2) % 800 - 40; y = (r.uniform(0, 1300) + math.sin(lt * .6 + i) * 30) % 1300; rbc(cv, x, y, r.uniform(8, 20), 70)
def bg_flesh(cv, lt, pan=0, **k):
    for i in range(40): cv.rr(-5, i * 33 - 1, 725, (i + 1) * 33 + 1, 0, mixc((60, 8, 16), (24, 2, 8), i / 39), None)
    r = random.Random(9)
    for i in range(10): x, y = r.uniform(0, 720), r.uniform(0, 1280); spr(cv, glow(r.uniform(120, 260), (180, 40, 60), 50, 2.0), x - 200, y - 200)
kit.BG['med'] = bg_med; kit.BG['flesh'] = bg_flesh

# ---------------- corazón realista ----------------
VENT = [(-100, -70), (-20, -95), (80, -90), (150, -50), (178, 40), (152, 140), (92, 220), (40, 262), (8, 252), (-42, 190), (-100, 112), (-132, 22)]
RA = [(-168, -82), (-122, -116), (-70, -84), (-60, 0), (-100, 44), (-162, 22), (-186, -30)]
def heart(cv, x, y, s, a, pulse=True, glow_=True, holo=False, labels=False):
    b = beat(a) if pulse else 0.0; k = s * (1 + .05 * b)
    P = lambda px, py: (x + px * k, y + py * k); L = lambda pts: [P(*p) for p in pts]
    if glow_: spr(cv, glow(330 * k, (255, 40, 60), int(90 + 90 * b), 1.8), x - 330 * k, y - 330 * k)
    if holo:
        HC, HF = (120, 230, 255, 230), (14, 60, 96, 235)
        def ht(pts, w): pp = L(pts); cv.ln(pp, HC, w + 5); cv.ln(pp, HF, w); cv.ln(pp, (120, 230, 255, 60), max(2, w * .3))
        ht([(10, -60), (5, -160), (-20, -235), (-70, -262), (-120, -250), (-150, -215), (-160, -150)], 56 * k)
        for p0, p1 in (((-30, -248), (-36, -330)), ((-68, -262), (-74, -336)), ((-104, -254), (-116, -322))): ht([p0, p1], 22 * k)
        ht([(-118, -40), (-120, -150), (-118, -262)], 46 * k); ht([(-128, 30), (-134, 90)], 40 * k)
        for p0, p1 in (((140, -96), (214, -104)), ((140, -62), (218, -56))): ht([p0, p1], 22 * k)
        ht([(-14, -50), (18, -140), (60, -188)], 50 * k); ht([(60, -188), (140, -194), (194, -178)], 32 * k)
        for pts, fa in ((smooth([(84, -120), (140, -126), (176, -96), (160, -60), (100, -60)], 5), 120), (smooth(RA, 6), 140), (smooth(VENT, 6), 150)):
            pp = L(pts); cv.poly(pp, (20, 80, 120, fa)); cv.ln(pp + [pp[0]], HC, 3)
        xs = [p[0] for p in L(smooth(VENT, 6))]; ys = [p[1] for p in L(smooth(VENT, 6))]
        for i in range(int((max(ys) - min(ys)) / (14 * k))):
            yy = min(ys) + i * 14 * k; cv.ln([(min(xs) + 20 * k, yy), (max(xs) - 20 * k, yy)], (120, 230, 255, 18), 2)
        cv.ln(L([(-60, -40), (-10, -10), (30, 80), (40, 246)]), (120, 230, 255, 120), 3)
        sc = (a * 0.6) % 1.0; yy = min(ys) - 60 * k + sc * (max(ys) - min(ys) + 120 * k)
        cv.ln([(min(xs) - 40 * k, yy), (max(xs) + 40 * k, yy)], (160, 240, 255, 110), 3)
        return
    tube(cv, L([(10, -60), (5, -160), (-20, -235), (-70, -262), (-120, -250), (-150, -215), (-160, -150)]), 56 * k, (200, 52, 56))
    for p0, p1 in (((-30, -248), (-36, -330)), ((-68, -262), (-74, -336)), ((-104, -254), (-116, -322))): tube(cv, L([p0, p1]), 22 * k, (200, 52, 56))
    tube(cv, L([(-118, -40), (-120, -150), (-118, -262)]), 46 * k, (70, 92, 176))
    tube(cv, L([(-128, 30), (-134, 90)]), 40 * k, (70, 92, 176))
    for p0, p1 in (((140, -96), (214, -104)), ((140, -62), (218, -56))): tube(cv, L([p0, p1]), 22 * k, (176, 70, 90))
    la = L(smooth([(84, -120), (140, -126), (176, -96), (160, -60), (100, -60)], 5)); cv.poly(la, (160, 46, 56)); cv.ln(la + [la[0]], OUT, 3)
    ra = L(smooth(RA, 6)); cv.poly(ra, (186, 62, 74)); cv.ln(ra + [ra[0]], OUT, 3)
    v = L(smooth(VENT, 6)); cv.poly(v, (204, 66, 72)); cv.ln(v + [v[0]], OUT, 3.5)
    cv.poly(L(smooth([(60, -86), (150, -50), (178, 40), (152, 140), (92, 220), (60, 240), (90, 120), (100, 0)], 5)), (150, 30, 44, 150))
    cv.poly(L(smooth([(-90, -60), (-30, -84), (-20, -20), (-60, 60), (-110, 70), (-120, 0)], 5)), (255, 150, 150, 60))
    cv.ell(*P(-80, -60), *P(-30, -30), (255, 220, 220, 90))
    gro = [(10, -88), (28, 0), (44, 110), (40, 246)]
    for i in range(14): px, py = along(L(gro), i / 13); cv.ell(px - 7 * k, py - 5 * k, px + 7 * k, py + 5 * k, (246, 214, 120))
    tube(cv, L(gro), 9 * k, (230, 70, 64))
    for p0, p1 in (((26, 0), (110, 60)), ((38, 80), (120, 150)), ((30, 30), (-30, 110))): tube(cv, L([p0, ((p0[0] + p1[0]) / 2 + 8, (p0[1] + p1[1]) / 2 - 6), p1]), 6 * k, (230, 70, 64))
    tube(cv, L([(-72, -66), (-112, 30), (-70, 150), (-20, 200)]), 8 * k, (230, 70, 64))
    cv.ln(L([(60, -60), (90, 40), (120, 120)]), (90, 110, 200), 4 * k)
    tube(cv, L([(-14, -50), (18, -140), (60, -188)]), 50 * k, (66, 96, 196))
    tube(cv, L([(60, -188), (140, -194), (194, -178)]), 32 * k, (66, 96, 196)); tube(cv, L([(40, -186), (-12, -206)]), 30 * k, (66, 96, 196))
    if labels:
        for (px, py), (tx, ty), t in (((-118, -230), (-250, -300), 'VENA CAVA'), ((-60, -262), (-170, -380), 'AORTA'), ((150, -192), (230, -280), 'ARTERIA PULMONAR'), ((100, 120), (240, 200), 'VENTRÍCULO')):
            lead(cv, P(px, py), P(tx, ty)); pill(cv, *P(tx, ty - 22), t, CY, int(18 * min(s, 1.2)))
@elem
def e_heart(cv, x, y, s, a, **k): heart(cv, x, y, s, a, **k)

# ---------------- persona: por fuera → rayos X → zoom ----------------
@elem
def e_anat(cv, x, y, s, a, x0=0.0, x1=0.0, z0=1.0, z1=1.0, dur=2.5, delay=0.0, labels=False, ecgline=False, hglow=0.0, **k):
    e = ease((a - delay) / dur); xr = x0 + (x1 - x0) * e; Z = z0 + (z1 - z0) * e
    F0, F1 = (0, -60), (26, -160); fk = ease((Z - 1) / 2.5) if z1 != z0 or z0 > 1 else 0.0
    fx, fy = F0[0] + (F1[0] - F0[0]) * fk, F0[1] + (F1[1] - F0[1]) * fk; S_ = s * Z
    P = lambda px, py: (x + (px - fx) * S_, y + (py - fy) * S_)
    skin = SK[0]; shirt = (40, 90, 150); pants = (40, 46, 70); al = int(255 * (1 - xr))
    def A(c, f=1.0): return c[:3] + (int(c[3] * f) if len(c) > 3 else int(255 * f),)
    if xr < 1:
        f = 1 - xr
        for sg in (-1, 1):
            limb(cv, P(sg * 52, 10), P(sg * 60, 225), 74 * S_, A(pants, f), A(OUT, f), False); limb(cv, P(sg * 60, 225), P(sg * 62, 430), 62 * S_, A(shade(pants, .92), f), A(OUT, f), False)
            cv.ell(*P(sg * 62 - 34, 418), *P(sg * 62 + 40, 448), A((30, 28, 32), f), A(OUT, f), 3)
            limb(cv, P(sg * 126, -284), P(sg * 160, -120), 52 * S_, A(shirt, f), A(OUT, f), False); limb(cv, P(sg * 160, -120), P(sg * 172, 30), 44 * S_, A(skin, f), A(OUT, f), False)
            cv.ell(*P(sg * 172 - 24, 16), *P(sg * 172 + 24, 64), A(skin, f), A(OUT, f), 2.5)
        tor = smooth([(-140, -300), (-60, -322), (60, -322), (140, -300), (120, -150), (100, 30), (-100, 30), (-120, -150)], 6)
        cv.poly([P(*p) for p in tor], A(shirt, f)); cv.ln([P(*p) for p in tor + [tor[0]]], A(OUT, f), 3.5)
        cv.poly([P(-30, -322), P(0, -290), P(30, -322)], A(skin, f))
        cv.rr(*P(-100, 10), *P(100, 40), 6, A((30, 30, 36), f), None)
        if f > .05:
            hs = 2.25 * S_; head(cv, *P(0, -410), hs, A(skin, f) if f < .99 else skin, (50, 36, 28), 0.0, 'n', blink=1.0 if (a % 3.4) < .12 else 0.0)
    if hglow > 0 and xr < .5:
        b = beat(a); X, Y = P(26, -160); spr(cv, glow(130 * S_, (255, 40, 60), int(hglow * (120 + 120 * b)), 1.6), X - 130 * S_, Y - 130 * S_)
    if xr > 0:
        f = xr; cy = (110, 230, 255)
        sil = smooth([(-140, -300), (-60, -322), (-36, -350), (-70, -400), (-60, -480), (0, -500), (60, -480), (70, -400), (36, -350), (60, -322), (140, -300), (178, -110), (200, 60), (150, 60), (120, -100), (100, 30), (110, 440), (20, 440), (0, 60), (-20, 440), (-110, 440), (-100, 30), (-120, -100), (-150, 60), (-200, 60), (-178, -110)], 3)
        cv.poly([P(*p) for p in sil], (40, 120, 200, int(40 * f))); cv.ln([P(*p) for p in sil + [sil[0]]], cy + (int(200 * f),), 3)
        for sg in (-1, 1):
            lung = smooth([(sg * 20, -270), (sg * 70, -280), (sg * 118, -220), (sg * 126, -90), (sg * 112, -40), (sg * 40, -50), (sg * 30, -150)], 5)
            cv.poly([P(*p) for p in lung], (255, 140, 160, int(110 * f))); cv.ln([P(*p) for p in lung + [lung[0]]], (255, 190, 200, int(200 * f)), 2.5)
            for j in range(4): cv.ln([P(sg * 30, -230 + j * 10), P(sg * (60 + j * 12), -200 + j * 40), P(sg * (90 + j * 6), -130 + j * 20)], (255, 200, 210, int(120 * f)), 2)
        for j in range(11):
            yy = -290 + j * 22; w = 100 + 34 * math.sin(min(j, 7) / 7 * 1.4)
            for sg in (-1, 1): cv.ln([P(sg * 8, yy), P(sg * w * .6, yy - 10), P(sg * w, yy + 12), P(sg * w * .9, yy + 34)], (230, 240, 255, int(200 * f)), 3.2 * S_ ** .5)
        for j in range(18): cv.rr(*P(-9, -330 + j * 20), *P(9, -316 + j * 20), 3, (230, 240, 255, int(220 * f)), None)
        for sg in (-1, 1): cv.ln([P(sg * 10, -320), P(sg * 120, -300)], (230, 240, 255, int(220 * f)), 4 * S_ ** .5)
        cv.rr(*P(-8, -296), *P(8, -170), 4, (230, 240, 255, int(200 * f)), None)
        cv.ell(*P(-60, -500), *P(60, -360), None, (230, 240, 255, int(200 * f)), 3); cv.ell(*P(-50, -470), *P(50, -380), (110, 230, 255, int(30 * f)))
        heart(cv, *P(26, -160), .22 * S_, a, glow_=True)
        if labels and f > .9:
            for (px, py), (tx, ty), t in (((-100, -200), (-150, -330), 'PULMÓN'), ((110, -110), (150, -40), 'COSTILLAS'), ((26, -160), (90, -260), 'CORAZÓN')):
                lead(cv, P(px, py), P(tx, ty)); pill(cv, *P(tx, ty - 18 / max(S_, .5)), t, CY, 20)
    if ecgline:
        draw_ecg(cv, x, y + 520 * s, 300, a, RD)

def draw_ecg(cv, cx, cy, hw, a, col=GR, amp=90, beats=2.5):
    pts = []
    for i in range(121):
        u = i / 120; tt = a - (1 - u) * beats * T; ph = (tt % T) / T if tt >= 0 else 0
        pts.append((cx - hw + u * 2 * hw, cy - ecg(ph) * amp))
    for i in range(1, 121): cv.ln([pts[i - 1], pts[i]], col + (int(40 + 215 * i / 120),), 4)
    spr(cv, glow(30, col, 230, 1.6), pts[-1][0] - 30, pts[-1][1] - 30); cv.ell(pts[-1][0] - 6, pts[-1][1] - 6, pts[-1][0] + 6, pts[-1][1] + 6, WHT)
@elem
def e_ecg(cv, x, y, s, a, w=300, col=GR, amp=90, **k): draw_ecg(cv, x, y, w * s, a, col, amp * s)

# ---------------- corte: 4 cavidades y flujo ----------------
@elem
def e_heartx(cv, x, y, s, a, lungs=True, side=None, **k):
    b = beat(a); kk = s * (1 + .04 * b); P = lambda px, py: (x + px * kk, y + py * kk); L = lambda pts: [P(*p) for p in pts]
    if lungs:
        for sg in (-1, 1):
            lu = L(smooth([(sg * 230, -260), (sg * 300, -220), (sg * 340, -60), (sg * 330, 140), (sg * 260, 170), (sg * 220, 0), (sg * 210, -180)], 5))
            cv.poly(lu, (230, 130, 150, 160)); cv.ln(lu + [lu[0]], (255, 190, 200), 3)
            for j in range(5): cv.ln(L([(sg * 215, -170), (sg * (250 + j * 14), -120 + j * 50), (sg * (290 + j * 8), -60 + j * 50)]), (255, 210, 220, 150), 2)
    out = L(smooth([(-190, -40), (-150, -150), (-40, -150), (0, -140), (60, -150), (170, -140), (190, -40), (182, 60), (150, 150), (90, 230), (30, 276), (-30, 240), (-110, 150), (-170, 60)], 6))
    spr(cv, glow(330 * kk, (255, 40, 60), int(80 + 80 * b), 1.8), x - 330 * kk, y - 330 * kk)
    cv.poly(out, (178, 52, 64)); cv.ln(out + [out[0]], OUT, 4)
    rcol = (70, 100, 210); lcol = (220, 40, 50)
    for pts, col, hl in (([(-160, -40), (-130, -125), (-40, -125), (-26, -30)], rcol, 'R'), ([(-150, 10), (-26, 10), (-20, 200), (-60, 205), (-130, 120)], rcol, 'R'),
                         ([(26, -30), (40, -125), (150, -120), (164, -40)], lcol, 'L'), ([(34, 10), (150, 10), (140, 120), (70, 220), (30, 230)], lcol, 'L')):
        c = L(smooth(pts, 5)); on = side is None or side == hl; cv.poly(c, shade(col, .55 if on else .3)); cv.ln(c + [c[0]], (40, 8, 14), 2.5)
        if on and side: cv.ln(c + [c[0]], (255, 255, 255, int(120 + 120 * math.sin(a * 6))), 3)
    tube(cv, L([(-20, -120), (0, -200), (60, -250), (200, -250)]), 40 * kk, (66, 96, 196)); tube(cv, L([(40, -120), (20, -210), (-60, -270), (-200, -260)]), 46 * kk, (200, 52, 56))
    tube(cv, L([(-140, -125), (-140, -280)]), 34 * kk, (66, 96, 196)); tube(cv, L([(170, -110), (230, -130)]), 22 * kk, (200, 60, 80))
    op = 1 - min(1, b * 1.6)
    for vx, col in ((-88, (255, 240, 230)), (92, (255, 240, 230))):
        for sg in (-1, 1):
            ang = math.radians(90 + sg * (10 + 60 * op)); X, Y = P(vx + sg * 40, 0); cv.ln([(X, Y), (X - sg * math.sin(ang - math.pi / 2) * 0, Y)], col, 1)
            cv.ln([P(vx + sg * 44, -2), P(vx + sg * 44 - sg * math.cos(math.radians(10 + 60 * op)) * 40, -2 + math.sin(math.radians(10 + 60 * op)) * 40)], col, 6 * kk)
    for name, path, col in (('R', [(-140, -300), (-140, -60), (-90, 40), (-80, 150), (-40, 60), (-14, -120), (10, -210), (70, -250), (220, -250)], (110, 140, 255)),
                            ('L', [(240, -130), (170, -110), (100, -60), (100, 40), (80, 160), (50, 40), (34, -120), (10, -220), (-70, -268), (-220, -258)], (255, 70, 70))):
        n = 16; sp_ = .28 + .25 * b
        for i in range(n):
            t = (a * .3 + i / n) % 1.0; X, Y = along(L(path), t); rbc(cv, X, Y, 9 * kk, 230)
    for (px, py), t in (((-80, -70), 'AD'), ((-80, 110), 'VD'), ((95, -70), 'AI'), ((92, 100), 'VI')): cv.tx(*P(px, py), t, int(28 * s), (255, 255, 255, 230), sh=(0, 0, 0, 200))
    if lungs:
        cv.tx(*P(-290, 220), 'PULMÓN', int(20 * s), (255, 200, 210)); cv.tx(*P(290, 220), 'PULMÓN', int(20 * s), (255, 200, 210))

# ---------------- válvulas ----------------
@elem
def e_valves(cv, x, y, s, a, **k):
    ph = (a % T) / T
    for i, (vx, n, name, closes) in enumerate(((-165, 2, 'MITRAL', .06), (165, 3, 'AÓRTICA', .36))):
        cx, cy = x + vx * s, y; R = 130 * s
        opn = (ph < closes or ph > closes + .45) if i == 0 else (closes - .26 < ph < closes)
        o = .85 if opn else .0
        cv.ell(cx - R - 14 * s, cy - R - 14 * s, cx + R + 14 * s, cy + R + 14 * s, (150, 40, 56), OUT, 4)
        cv.ell(cx - R, cy - R, cx + R, cy + R, (232, 190, 176), OUT, 3)
        if o > 0:
            hole = [(cx + math.cos(math.radians(90 + j * 360 / n + (0 if n == 3 else 90))) * R * o * (.95 if n == 3 else .7) * (1 if n == 3 else (1.25 if j % 2 == 0 else .4)), cy + math.sin(math.radians(90 + j * 360 / n + (0 if n == 3 else 90))) * R * o * (.95 if n == 3 else .7) * (1 if n == 3 else (1.25 if j % 2 == 0 else .4))) for j in range(n)]
            if n == 2: hole = [(cx - R * .78 * o, cy), (cx, cy - R * .32 * o), (cx + R * .78 * o, cy), (cx, cy + R * .32 * o)]
            cv.poly(smooth(hole, 6), (90, 10, 20)); cv.ln(smooth(hole, 6) + [smooth(hole, 6)[0]], OUT, 3)
        else:
            if n == 3:
                for j in range(3): ang = math.radians(90 + j * 120 + 60); cv.ln([(cx, cy), (cx + math.cos(ang) * R, cy + math.sin(ang) * R)], (120, 40, 50), 4)
            else: cv.ln([(cx - R, cy), (cx + R, cy)], (120, 40, 50), 4)
        cv.tx(cx, cy + R + 50 * s, name, int(24 * s), CY, sh=(0, 0, 0, 180))
        dt = (ph - closes) % 1.0
        if dt < .2:
            k_ = dt / .2; sc = 1 + k_ * .5; cv.tx(cx, cy - R - 70 * s - k_ * 30, 'PUM', int(64 * s * sc), (255, 214, 80, int(255 * (1 - k_))), sh=(0, 0, 0, 200))
            for r_ in range(3): rr_ = R + 30 * s + k_ * 90 * s + r_ * 20 * s; cv.ell(cx - rr_, cy - rr_, cx + rr_, cy + rr_, None, (255, 214, 80, int(200 * (1 - k_) * (1 - r_ / 3))), 3)

# ---------------- sistema eléctrico ----------------
@elem
def e_elec(cv, x, y, s, a, ecgshow=True, **k):
    ph = (a % T) / T; b = beat(a); P = lambda px, py: (x + px * s, y + py * s)
    heart(cv, x, y, s, a, holo=True, pulse=True)
    atr = [P(*p) for p in smooth(RA, 6)]
    if ph < .2: cv.poly(atr, (255, 230, 80, int(150 * (1 - ph / .2))))
    sx, sy = P(-140, -86)
    if ph < .18:
        for r_ in range(3):
            rr_ = (ph / .18) * 240 * s + r_ * 26 * s; cv.ell(sx - rr_, sy - rr_ * .7, sx + rr_, sy + rr_ * .7, None, (255, 230, 80, int(200 * (1 - ph / .18) * (1 - r_ / 3))), 3)
    rr_ = random.Random(int(a * 20))
    for i in range(5):
        pts = [(sx, sy)]
        for j in range(4): pts.append((pts[-1][0] + rr_.uniform(-26, 26) * s, pts[-1][1] + rr_.uniform(-26, 26) * s))
        cv.ln(pts, (255, 240, 140, 220), 2.5)
    spr(cv, glow(80 * s, (255, 230, 100), int(200 + 50 * math.sin(a * 20)), 1.5), sx - 80 * s, sy - 80 * s); cv.ell(sx - 12 * s, sy - 12 * s, sx + 12 * s, sy + 12 * s, (255, 250, 200), OUT, 2)
    ax, ay = P(-10, -10)
    if .15 < ph < .3: spr(cv, glow(60 * s, (255, 230, 100), 230, 1.5), ax - 60 * s, ay - 60 * s)
    cv.ln([(sx, sy), (ax, ay)], (255, 230, 80, 120), 3)
    paths = [[(-10, -10), (0, 120), (30, 240), (100, 200), (160, 60)], [(-10, -10), (-20, 120), (10, 240), (-70, 170), (-120, 40)]]
    if .2 < ph < .55:
        fr = (ph - .2) / .2
        for pth in paths:
            pp = [P(*p) for p in pth]; n = 30; m = int(min(1, fr) * n)
            pts = [along(pp, i / n) for i in range(m + 1)]
            if len(pts) > 1: cv.ln(pts, (255, 240, 120), 5 * s); spr(cv, glow(40 * s, (255, 240, 140), 230, 1.5), pts[-1][0] - 40 * s, pts[-1][1] - 40 * s)
        if fr > .8: cv.poly([P(*p) for p in smooth(VENT, 6)], (255, 230, 80, int(110 * (1 - (ph - .36) / .2)) if ph > .36 else 110))
    cv.tx(sx - 60 * s, sy - 60 * s, 'NÓDULO SINUSAL', int(22 * s), (255, 240, 140), sh=(0, 0, 0, 200))
    if ecgshow: draw_ecg(cv, x, y + 400 * s, 300, a, GR)

# ---------------- células y mitocondrias ----------------
@elem
def e_cells(cv, x, y, s, a, **k):
    b = beat(a); sq = 1 - .07 * b
    for row in range(9):
        yy = -560 + row * 130; off = (row % 2) * 120
        for c in range(-1, 4):
            cx = x + (-360 + c * 260 + off) * s * sq + (360 - x) * 0; cy = y + yy * s; w, h = 240 * s * sq, 86 * s
            cv.rr(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 30 * s, (200, 70, 86), (90, 14, 30), 3)
            for i in range(int(w / (9 * s))): xx = cx - w / 2 + 12 * s + i * 9 * s; cv.ln([(xx, cy - h / 2 + 8 * s), (xx, cy + h / 2 - 8 * s)], (140, 30, 50, 120), 2)
            cv.ell(cx - 26 * s, cy - 14 * s, cx + 26 * s, cy + 14 * s, (120, 60, 170), (60, 20, 90), 2)
            cv.ln([(cx + w / 2, cy - h / 2 + 6), (cx + w / 2 - 8 * s, cy - 10 * s), (cx + w / 2 + 4 * s, cy), (cx + w / 2 - 8 * s, cy + 10 * s), (cx + w / 2, cy + h / 2 - 6)], (60, 10, 20), 4)
            if (row + c) % 2 == 0: cv.rr(cx + w * .2, cy + h / 2 - 6, cx + w * .2 + 40 * s, cy + h / 2 + 50 * s, 12, (200, 70, 86), (90, 14, 30), 3)

@elem
def e_mito(cv, x, y, s, a, **k):
    P = lambda px, py: (x + px * s, y + py * s); b = beat(a)
    cv.rr(*P(-380, -320), *P(380, 320), 60 * s, (120, 30, 50), (255, 160, 180), 4)
    for j in range(4):
        yy = -250 + j * 160; sq = 1 - .06 * b
        cv.rr(*P(-360, yy - 34), *P(360, yy + 34), 20 * s, (210, 90, 110), (110, 24, 40), 2.5)
        for i in range(22): xx = -350 + i * 33 * sq + (1 - sq) * 350; cv.rr(*P(xx, yy - 30), *P(xx + 10, yy + 30), 3, (150, 40, 64, 200), None)
    r = random.Random(3)
    for j in range(3):
        yy = -170 + j * 160
        for i in range(6):
            mx = -300 + i * 120 + r.uniform(-14, 14); w, h = r.uniform(90, 110), r.uniform(48, 58)
            cv.ell(*P(mx - w / 2, yy - h / 2), *P(mx + w / 2, yy + h / 2), (240, 140, 70), (120, 50, 20), 3)
            cv.ell(*P(mx - w / 2 + 8, yy - h / 2 + 8), *P(mx + w / 2 - 8, yy + h / 2 - 8), (255, 190, 120), None)
            pts = [P(mx - w / 2 + 12 + q * (w - 24) / 8, yy + (14 if q % 2 else -14)) for q in range(9)]; cv.ln(pts, (180, 80, 30), 3)
            spr(cv, glow(60 * s, (255, 200, 80), int(80 + 60 * math.sin(a * 4 + i + j)), 1.6), P(mx, yy)[0] - 60 * s, P(mx, yy)[1] - 60 * s)
    for i in range(26):
        t = (a * .8 + i / 26) % 1; j = i % 3; mx = -300 + (i % 6) * 120; yy = -170 + j * 160
        X, Y = P(mx + math.sin(i) * 40 * t, yy + (-1 if i % 2 else 1) * 80 * t); cv.ell(X - 5 * s, Y - 5 * s, X + 5 * s, Y + 5 * s, (255, 240, 120, int(255 * (1 - t))))
    lead(cv, P(60, -170), P(150, -390), AM); pill(cv, *P(150, -412), 'MITOCONDRIAS', AM, int(22 * s))

# ---------------- descanso en cada latido ----------------
@elem
def e_cycle(cv, x, y, s, a, **k):
    heart(cv, x, y - 170 * s, .55 * s, a)
    ph = (a % T) / T; w = 560 * s; bx = x - w / 2; by = y + 210 * s; nb = 2
    for i in range(nb):
        x0 = bx + i * w / nb; ww = w / nb
        cv.rr(x0, by - 30 * s, x0 + ww * .37, by + 30 * s, 6, (236, 70, 70), OUT, 2.5); cv.rr(x0 + ww * .37, by - 30 * s, x0 + ww, by + 30 * s, 6, (90, 200, 130), OUT, 2.5)
    cv.tx(bx + w / nb * .185, by + 62 * s, 'TRABAJA', int(18 * s), (255, 150, 150)); cv.tx(bx + w / nb * .68, by + 62 * s, 'DESCANSA', int(18 * s), (150, 240, 180))
    cv.tx(bx + w / nb * 1.185, by + 62 * s, 'TRABAJA', int(18 * s), (255, 150, 150)); cv.tx(bx + w / nb * 1.68, by + 62 * s, 'DESCANSA', int(18 * s), (150, 240, 180))
    px = bx + ((a / T) % nb) / nb * w; cv.ln([(px, by - 50 * s), (px, by + 50 * s)], WHT, 4); cv.ell(px - 9, by - 59 * s, px + 9, by - 41 * s, WHT)
    cv.tx(x, by - 80 * s, '≈ 0,3 s', int(22 * s), (255, 150, 150)) if False else None

# ---------------- volumen ----------------
@elem
def e_tank(cv, x, y, s, a, dur=2.5, **k):
    P = lambda px, py: (x + px * s, y + py * s); lv = ease(a / dur)
    cv.rr(*P(-180, -260), *P(180, 260), 30 * s, (20, 40, 70, 160), (150, 220, 255), 5)
    top = 250 - 490 * lv
    pts = [P(-170 + i * 17, top + math.sin(i * .6 + a * 4) * 8) for i in range(21)]
    cv.poly(pts + [P(170, 250), P(-170, 250)], (190, 20, 40, 230)); cv.ln(pts, (255, 120, 130), 3)
    r = random.Random(2)
    for i in range(14):
        bx = r.uniform(-150, 150); by = 240 - ((a * r.uniform(60, 140) + r.uniform(0, 400)) % max(1, 490 * lv)); rbc(cv, *P(bx, by), 10 * s, 200)
    for i in range(6): yy = 250 - i * 98; cv.ln([P(130, yy), P(170, yy)], WHT, 3)
    cv.rr(*P(-150, -240), *P(-120, 230), 12, (255, 255, 255, 40), None)

@elem
def e_beatcount(cv, x, y, s, a, **k): heart(cv, x, y, .5 * s, a)

def H(x, y, s, **k): return I('heart', x, y, s, **k)

# ---------------- escenas ----------------
SEG = [
# 0 gancho
[Sh('med', [I('anat', 360, 900, .62, hglow=1.0, pop=0), I('counter', 360, 470, .8, to=100000, dur=2.4, fmt='{:,}', pre='+', sub='LATIDOS HOY', size=84, t=0.2), I('ecg', 360, 1200, 1.0, w=300, col=RD, amp=60)], (), PUSH, punch=.15),
 Sh('med', [H(360, 880, 1.15), I('chip', 360, 470, text='NUNCA SE DETIENE', col=RD, t=0.3)], (), PULL, tr='slam', kick=6, at='ni')],
# 1 de afuera hacia adentro
[Sh('med', [I('anat', 360, 880, .62, x0=0, x1=1, z0=1, z1=1.6, dur=2.4, pop=0), I('label', 360, 330, text='ENTREMOS EN TU PECHO', col=CY, t=0.1)], (), FLAT),
 Sh('med', [I('anat', 360, 880, .62, x0=1, x1=1, z0=1.6, z1=3.2, dur=2.2, labels=True, pop=0)], (), FLAT, tr='zoom', at='pulmones'),
 Sh('med', [H(360, 900, 1.05, labels=True), I('chip', 360, 470, text='TAMAÑO DE UN PUÑO · ≈ 300 g', col=AM, t='puño')], (), PUSH, tr='slam', kick=5, at='músculo')],
# 2 cuatro cavidades
[Sh('med', [I('heartx', 360, 880, .95, lungs=False), I('label', 360, 330, text='4 CAVIDADES', col=AM, t=0.1)], (), PUSH, punch=.12),
 Sh('med', [I('heartx', 360, 880, .85, lungs=True, side='R'), I('chip', 360, 470, text='DERECHO → PULMONES', col=BL, t=0.2)], (), FLAT, tr='whip', at='derecho'),
 Sh('med', [I('heartx', 360, 880, .85, lungs=True, side='L'), I('chip', 360, 470, text='IZQUIERDO → TODO EL CUERPO', col=RD, t=0.2)], (), FLAT, tr='whip', at='izquierdo')],
# 3 válvulas
[Sh('med', [I('valves', 360, 860, 1.0), I('label', 360, 330, text='4 VÁLVULAS', col=AM, t=0.1), I('chip', 360, 1150, text='PUERTAS DE UN SOLO SENTIDO', col=CY, t='puertas')], (), PUSH),
 Sh('med', [I('valves', 360, 820, 1.05), I('ecg', 360, 1150, 1.0, w=300, col=GR, amp=70)], (), PULL, tr='slam', kick=8, at='pum')],
# 4 electricidad
[Sh('med', [I('elec', 360, 780, .95), I('label', 360, 330, text='¿QUIÉN DA LA ORDEN?', col=AM, t=0.1)], (), PUSH, punch=.1),
 Sh('med', [I('elec', 360, 800, 1.1, ecgshow=False), I('chip', 360, 1170, text='SIN ESPERAR AL CEREBRO', col=AM, t='cerebro'), I('chip', 360, 470, text='CHISPA ELÉCTRICA PROPIA', col=(255, 240, 140), t=0.2)], (), PUSH, tr='zoom', kick=4, at='chispa')],
# 5 células y mitocondrias
[Sh('flesh', [I('cells', 360, 860, 1.0, pop=0), I('label', 360, 330, text='CÉLULAS DEL CORAZÓN', col=(255, 180, 190), t=0.1)], (), PUSH),
 Sh('flesh', [I('mito', 360, 860, .85), I('chip', 360, 1210, text='≈ 1/3 DE CADA CÉLULA', col=AM, t='tercio')], ('sparkle',), PUSH, tr='zoom', punch=.2, at='mitocondrias'),
 Sh('flesh', [I('mito', 360, 860, .95, pop=0), I('stamp', 360, 1200, text='CASI NO SE CANSA', size=40, col=GR, t=0.3)], ('sparkle',), PULL, tr='slam', kick=6, at='cansa')],
# 6 descanso
[Sh('med', [I('cycle', 360, 860, 1.0), I('label', 360, 330, text='EL TRUCO FINAL', col=AM, t=0.1)], (), PUSH),
 Sh('med', [I('cycle', 360, 860, 1.05, pop=0), I('chip', 360, 470, text='SE RELAJA MÁS DE LO QUE TRABAJA', col=GR, t=0.2)], (), PULL, tr='whip', at='relaja')],
# 7 números
[Sh('med', [I('tank', 360, 920, .85, dur=3.0), I('counter', 360, 470, .8, to=7000, dur=2.6, fmt='{:,}', pre='≈ ', post=' L', sub='DE SANGRE AL DÍA', size=84, t=0.1)], (), PUSH, punch=.12),
 Sh('med', [I('beatcount', 360, 860, 1.2), I('counter', 360, 470, .8, to=2500, dur=2.4, fmt='{:,}', pre='+', post=' MILL.', sub='LATIDOS EN UNA VIDA', size=78, t=0.1), I('ecg', 360, 1170, 1.0, w=300, col=RD, amp=60)], (), PULL, tr='slam', kick=8, at='dos')],
# 8 cierre (loop)
[Sh('med', [I('anat', 360, 900, .62, x0=1, x1=0, z0=3.0, z1=1.0, dur=2.6, hglow=1.0, pop=0), I('big', 360, 470, text='AHORA MISMO', col=RD, size=66, t='ahora'), I('ecg', 360, 1210, 1.0, w=300, col=RD, amp=50)], (), PULL)],
]

if __name__ == '__main__': run(SEG, KEYS)
