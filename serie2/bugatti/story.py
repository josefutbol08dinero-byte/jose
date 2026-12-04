import sys; sys.path.insert(0, '/home/user/jose/serie2')
from kit import *
import kit
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
CY = (0, 225, 255); MG = (255, 60, 200); AM = (255, 184, 48); BL = (16, 40, 120); WH = (240, 248, 255)
KEYS = {'bugatti', 'chiron', 'millones', 'imposibles', 'w', 'dieciséis', 'turbocompresores', 'turbos', 'caballos', 'radiadores', 'diez', 'siete', 'velocidades', 'embrague', 'cien', 'aerodinámica', 'alerón', 'llave', 'cuatrocientos', 'veinte', 'llantas', 'frenar', 'cuarenta', 'trescientas', 'noventa', 'pistas', 'cerradas', 'físicas', 'quinientas', 'ocho', 'litros'}
_K = {'t', 'out', 'mv', 'bob', 'z', 'par', 'pop', 'ph', 'ease', 'shrink'}
def I(e, x=360, y=640, s=1.0, **a): d = {'e': e, 'x': x, 'y': y, 's': s, 'kw': {}}; [d.update({k: v}) if k in _K else d['kw'].update({k: v}) for k, v in a.items()]; return d
def Sh(bg, items, fx=(), cam=None, at=None, tr=None): d = {'bg': bg, 'items': items, 'fx': fx}; d.update({k: v for k, v in (('cam', cam), ('at', at), ('tr', tr)) if v is not None}); return d
PUSH = (1.1, 1.28, .5, .5, .5, .5); PULL = (1.3, 1.12, .5, .5, .5, .5); PANR = (1.22, 1.22, .3, .7, .5, .5); PANL = (1.22, 1.22, .7, .3, .5, .5); UP = (1.2, 1.2, .5, .5, .75, .3); DOWN = (1.2, 1.2, .5, .5, .3, .75)

# ---------------- fondos futuristas ----------------
def bg_neon(cv, lt, pan=0, hz=760, speed=0.9, **k):
    cv.im.paste(grad(W, H, (6, 4, 26), (34, 8, 64)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA'); r = random.Random(1)
    for i in range(90): x, y = r.uniform(0, 720), r.uniform(0, hz - 40); cv.ell(x, y, x + 2, y + 2, (255, 255, 255, int(60 + 150 * (0.5 + 0.5 * math.sin(lt * 2 + i)))))
    spr(cv, glow(300, MG, 110, 2.0), 360 - 300, hz - 100 - 300); cv.ell(250, hz - 210, 470, hz + 10, (255, 90, 170, 230)); cv.ell(270, hz - 190, 450, hz - 10, (255, 160, 90, 150))
    for yy in range(int(hz - 190), int(hz), 22): cv.rr(250, yy, 470, yy + 5 + (yy - hz + 190) * 0.05, 0, (10, 4, 30), None)
    cv.rr(0, hz, 720, 1300, 0, (10, 4, 30), None); off = (lt * speed) % 1
    for i in range(16):
        f = (i + off) / 16; y = hz + 600 * f ** 2.0; cv.ln([(0, y), (720, y)], CY + (int(40 + 140 * f),), 2)
    for i in range(-14, 15): cv.ln([(360 + i * 12, hz), (360 + i * 160, 1300)], CY + (110,), 2)
    cv.ln([(0, hz), (720, hz)], CY + (230,), 3); spr(cv, glow(360, CY, 40, 2.4), 0, hz - 40) if False else None

def bg_tunnel(cv, lt, pan=0, **k):
    cv.im.paste(grad(W, H, (4, 6, 22), (14, 10, 40)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA'); r = random.Random(7)
    for i in range(70):
        a = r.uniform(0, 6.283); f = ((lt * r.uniform(0.6, 1.4) + r.random()) % 1); d0 = 80 + f ** 1.8 * 900; d1 = d0 + 40 + f * 220
        col = CY if i % 3 else MG; cv.ln([(360 + math.cos(a) * d0, 640 + math.sin(a) * d0 * 1.5), (360 + math.cos(a) * d1, 640 + math.sin(a) * d1 * 1.5)], col + (int(60 + 160 * f),), 2 + f * 3)
    spr(cv, glow(200, CY, 90, 2), 360 - 200, 640 - 200)

def bg_hex(cv, lt, pan=0, **k):
    cv.im.paste(grad(W, H, (4, 10, 24), (10, 26, 52)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    for r_ in range(-1, 13):
        for c in range(-1, 8):
            x = c * 104 + (r_ % 2) * 52 - (pan * 0.2) % 104; y = r_ * 90; pts = [(x + 60 * math.cos(i * 1.047 + 0.5236), y + 60 * math.sin(i * 1.047 + 0.5236)) for i in range(6)]
            cv.ln(pts + [pts[0]], CY + (int(18 + 14 * math.sin(lt * 1.5 + r_ + c)),), 2)
    yy = (lt * 260) % 1500 - 100; cv.rr(0, yy, 720, yy + 90, 0, CY + (12,), None)
kit.BG.update({'neon': bg_neon, 'tunnel': bg_tunnel, 'hex': bg_hex})

# ---------------- utilidades ----------------
def smooth(pts, n=8, closed=True):
    P = pts + pts[:3] if closed else pts; out = []; m = len(pts)
    for i in range(m if closed else m - 1):
        p0, p1, p2, p3 = P[i - 1] if i > 0 or not closed else pts[-1], P[i], P[i + 1], P[i + 2] if i + 2 < len(P) else P[-1]
        if not closed and i == 0: p0 = p1
        for j in range(n):
            t = j / n; t2, t3 = t * t, t * t * t
            out.append((0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3), 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)))
    return out

BODY = [(24, -14), (4, -34), (14, -62), (54, -86), (124, -112), (204, -125), (264, -119), (320, -93), (392, -67), (442, -54), (463, -36), (461, -14), (420, -8), (110, -8), (60, -8)]
WIN = [(150, -104), (206, -119), (266, -113), (306, -92), (240, -88), (162, -90)]
def car(cv, x, y, s=1.0, a=0.0, speed=14.0, wing=1.0, glow_on=True, tilt=0.0, body=BL, lights=True):
    ox, oy = x - 230 * s, y
    P = lambda pt: (ox + pt[0] * s, oy + pt[1] * s)
    cv.ell(ox - 20 * s, oy - 14 * s, ox + 490 * s, oy + 26 * s, (0, 0, 0, 150))
    if glow_on: spr(cv, glow(260 * s, CY, 90, 1.8), x - 260 * s, oy - 20 * s - 60 * s)
    if wing > 0:
        wy = -90 - 26 * wing; cv.poly([P((18, -78)), P((-6, wy)), P((40, wy - 4)), P((58, -80))], (20, 24, 40)); cv.ln([P((-6, wy)), P((40, wy - 4))], CY + (230,), 4 * s)
    sm = [P(p) for p in smooth(BODY)]; cv.poly(sm, shade(body, 0.55)); cv.poly([P(p) for p in smooth([(24, -14), (4, -34), (14, -62), (60, -50), (200, -44), (330, -42), (440, -46), (463, -36), (461, -14), (420, -8), (110, -8)])], (8, 10, 18))
    cv.ln(sm + [sm[0]], (6, 8, 14), 3.5 * s); cv.ln([P(p) for p in smooth([(40, -80), (124, -108), (204, -121), (264, -115), (320, -90), (392, -64), (440, -52)], 8, False)], (255, 255, 255, 150), 2.5 * s)
    cv.poly([P(p) for p in smooth(WIN)], (60, 120, 170, 210)); cv.poly([P(p) for p in smooth([(150, -104), (206, -119), (230, -117), (190, -90), (162, -90)])], (255, 255, 255, 60))
    cv.ln([P(p) for p in smooth([(214, -118), (190, -80), (160, -50), (120, -34), (86, -30)], 8, False)], CY + (240,), 4.5 * s)
    cv.ln([P((70, -22)), P((420, -22))], CY + (200,), 3 * s)
    if lights:
        cv.ell(*P((438, -48)), *P((462, -40)), WH); spr(cv, glow(60 * s, WH, 160, 1.6), P((452, -44))[0] - 60 * s, P((452, -44))[1] - 60 * s); cv.rr(*P((4, -60)), *P((14, -40)), 2, (255, 40, 60), None)
        spr(cv, glow(40 * s, (255, 40, 60), 150, 1.6), P((8, -50))[0] - 40 * s, P((8, -50))[1] - 40 * s)
    for wx, r_ in ((112, 48), (372, 46)):
        cx, cy = P((wx, -r_ * 0.12)); R = r_ * s * 1.1
        cv.ell(cx - R * 1.16, cy - R * 1.16, cx + R * 1.16, cy + R * 1.16, (4, 4, 8), None); cv.ell(cx - R, cy - R, cx + R, cy + R, (18, 20, 28), (70, 76, 92), 3)
        cv.ell(cx - R * 0.72, cy - R * 0.72, cx + R * 0.72, cy + R * 0.72, (150, 156, 172), (240, 244, 255), 2)
        for k in range(10): ang = a * speed + k * 0.6283; cv.ln([(cx, cy), (cx + math.cos(ang) * R * 0.7, cy + math.sin(ang) * R * 0.7)], (60, 66, 82), max(2, 4 * s))
        cv.ell(cx - R * 0.2, cy - R * 0.2, cx + R * 0.2, cy + R * 0.2, CY, (255, 255, 255), 1.5)

# ---------------- elementos ----------------
@elem
def e_car(cv, x, y, s, a, **k): car(cv, x, y, s * 1.0, a, **k)
@elem
def e_speed(cv, x, y, s, a, n=24, col=CY, **k):
    r = random.Random(3)
    for i in range(n):
        yy = y + r.uniform(-300, 300); f = (a * r.uniform(2, 4) + r.random()) % 1; xx = 760 - f * 900; L = r.uniform(120, 360)
        cv.ln([(xx, yy), (xx + L, yy)], col + (int(150 * (1 - f)),), 2 + r.random() * 3)
@elem
def e_gauge(cv, x, y, s, a, to=420, frm=0, dur=3.0, unit='KM/H', mx=500, col=CY, **k):
    R = 190 * s; v = lerp(frm, to, eo(clamp(a / dur))); spr(cv, glow(R * 1.2, col, 50, 2), x - R * 1.2, y - R * 1.2)
    a0, a1 = 2.4, 7.0
    cv.ell(x - R - 14, y - R - 14, x + R + 14, y + R + 14, (6, 10, 24, 220), col + (150,), 3)
    for i in range(51):
        ang = a0 + (a1 - a0) * i / 50; L = 22 if i % 5 == 0 else 10; cv.ln([(x + math.cos(ang) * (R - 4), y + math.sin(ang) * (R - 4)), (x + math.cos(ang) * (R - 4 - L), y + math.sin(ang) * (R - 4 - L))], (255, 255, 255, 200 if i % 5 == 0 else 90), 3 if i % 5 == 0 else 1.5)
    f = v / mx; pts = [(x + math.cos(a0 + (a1 - a0) * j / 60 * f) * (R - 40), y + math.sin(a0 + (a1 - a0) * j / 60 * f) * (R - 40)) for j in range(61)]
    cv.ln(pts, MG if f > 0.8 else col, 14 * s); cv.ln(pts, WH + (140,), 3)
    ang = a0 + (a1 - a0) * f; cv.ln([(x, y), (x + math.cos(ang) * (R - 20), y + math.sin(ang) * (R - 20))], AM, 5); cv.ell(x - 12, y - 12, x + 12, y + 12, AM)
    cv.tx(x, y + 70 * s, str(int(v)), int(76 * s), WH, sh=(0, 0, 0, 180)); cv.tx(x, y + 124 * s, unit, int(24 * s), col)
@elem
def e_piston_v(cv, x, y, s, a, **k): pass
@elem
def e_w16(cv, x, y, s, a, merge_t=0.6, merge_dur=1.6, **k):
    m = 1 - eo(clamp((a - merge_t) / merge_dur)); sp = m * 150
    spr(cv, glow(260 * s, CY, 40, 2), x - 260 * s, y - 260 * s)
    for gi, (gx, base) in enumerate(((-1, -0.785), (1, 0.785))):
        cx = x + gx * (sp + 18) * s; cy = y + 20 * s
        for bi, off in enumerate((-0.131, 0.131)):
            ang = base + off - 1.5708
            ux, uy = math.cos(ang), math.sin(ang); px, py = -uy, ux
            L = 210 * s; Wd = 54 * s
            poly = [(cx + px * Wd / 2, cy + py * Wd / 2), (cx + px * Wd / 2 + ux * L, cy + py * Wd / 2 + uy * L), (cx - px * Wd / 2 + ux * L, cy - py * Wd / 2 + uy * L), (cx - px * Wd / 2, cy - py * Wd / 2)]
            cv.poly(poly, (20, 28, 52)); cv.ln(poly + [poly[0]], CY + (230,), 3)
            for c in range(4):
                ph = a * 9 + c * 1.6 + bi * 0.8 + gi * 2.2; d = 40 * s + c * 40 * s + math.sin(ph) * 10 * s
                qx, qy = cx + ux * d, cy + uy * d; cv.rr(qx - 18 * s, qy - 10 * s, qx + 18 * s, qy + 10 * s, 3, AM if math.sin(ph) > 0.8 else (120, 150, 200), None) if False else cv.poly([(qx + px * 18 * s - ux * 10 * s, qy + py * 18 * s - uy * 10 * s), (qx + px * 18 * s + ux * 10 * s, qy + py * 18 * s + uy * 10 * s), (qx - px * 18 * s + ux * 10 * s, qy - py * 18 * s + uy * 10 * s), (qx - px * 18 * s - ux * 10 * s, qy - py * 18 * s - uy * 10 * s)], AM if math.sin(ph) > 0.85 else (110, 190, 255))
    cv.ell(x - 50 * s, y - 30 * s, x + 50 * s, y + 70 * s, (10, 14, 30), CY, 3); ang = a * 12
    cv.ln([(x, y + 20 * s), (x + math.cos(ang) * 40 * s, y + 20 * s + math.sin(ang) * 40 * s)], MG, 6 * s)
@elem
def e_turbo(cv, x, y, s, a, rpm=1.0, col=CY, **k):
    spr(cv, glow(120 * s, col, 90 * min(rpm, 1) + 20, 1.8), x - 120 * s, y - 120 * s)
    cv.ell(x - 90 * s, y - 90 * s, x + 90 * s, y + 90 * s, (14, 20, 40), col, 4); cv.ell(x - 70 * s, y - 70 * s, x + 70 * s, y + 70 * s, (6, 10, 22), col + (120,), 2)
    for k in range(10):
        ang = a * 14 * rpm + k * 0.6283; cv.poly([(x, y), (x + math.cos(ang) * 66 * s, y + math.sin(ang) * 66 * s), (x + math.cos(ang + 0.34) * 60 * s, y + math.sin(ang + 0.34) * 60 * s)], col + (200,))
    cv.ell(x - 12 * s, y - 12 * s, x + 12 * s, y + 12 * s, WH)
@elem
def e_radiator(cv, x, y, s, a, k_=0, hot=1.0, **k):
    cv.rr(x - 70 * s, y - 36 * s, x + 70 * s, y + 36 * s, 8, (14, 20, 40), CY, 3)
    for i in range(10): cv.ln([(x - 60 * s + i * 13 * s, y - 28 * s), (x - 60 * s + i * 13 * s, y + 28 * s)], mix((255, 70, 60), CY, 1 - hot) + (210,), 3)
    spr(cv, glow(90 * s, mix((255, 70, 60), CY, 1 - hot), 70, 1.8), x - 90 * s, y - 90 * s)
@elem
def e_gear(cv, x, y, s, a, r=110, n=14, dirn=1, col=CY, **k):
    ang0 = a * 1.6 * dirn; pts = []
    for i in range(n * 4):
        ang = ang0 + i * 6.283 / (n * 4); rr = r * s * (1.0 if i % 4 in (0, 1) else 0.84); pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
    cv.poly(pts, (14, 22, 46)); cv.ln(pts + [pts[0]], col, 4); cv.ell(x - r * 0.55 * s, y - r * 0.55 * s, x + r * 0.55 * s, y + r * 0.55 * s, (6, 10, 24), col + (160,), 3); cv.ell(x - 14 * s, y - 14 * s, x + 14 * s, y + 14 * s, col)
@elem
def e_wind(cv, x, y, s, a, **k):
    for i in range(9):
        yy = y - 240 + i * 52; amp = 70 - abs(i - 4) * 10
        pts = [(xx, yy - math.exp(-((xx - x) / 150.0) ** 2) * amp * (1 if i < 5 else 0.3)) for xx in range(-20, 760, 20)]
        for j in range(len(pts) - 1):
            ph = ((pts[j][0] * 0.01 - a * 2.2 + i * 0.3) % 1)
            if ph < 0.55: cv.ln([pts[j], pts[j + 1]], CY + (int(220 * (1 - ph)),), 3)
@elem
def e_tire(cv, x, y, s, a, **k):
    R = 190 * s; cv.ell(x - R, y - R, x + R, y + R, (10, 14, 26), CY, 4); cv.ell(x - R * 0.78, y - R * 0.78, x + R * 0.78, y + R * 0.78, (6, 10, 22), CY + (130,), 3)
    for i in range(24): ang = i * 0.2618 + a * 0.3; cv.ln([(x + math.cos(ang) * R * 0.8, y + math.sin(ang) * R * 0.8), (x + math.cos(ang) * R * 0.98, y + math.sin(ang) * R * 0.98)], CY + (140,), 4)
    for i in range(6): ang = i * 1.047 + a * 0.3; cv.ln([(x, y), (x + math.cos(ang) * R * 0.78, y + math.sin(ang) * R * 0.78)], (60, 90, 140, 180), 8 * s)
    sa = a * 2.4; cv.poly([(x, y), (x + math.cos(sa) * R * 1.05, y + math.sin(sa) * R * 1.05), (x + math.cos(sa - 0.5) * R * 1.05, y + math.sin(sa - 0.5) * R * 1.05)], (120, 255, 190, 70))
    cv.ln([(x, y), (x + math.cos(sa) * R * 1.05, y + math.sin(sa) * R * 1.05)], (120, 255, 190), 4)
@elem
def e_disc(cv, x, y, s, a, heat=1.0, **k):
    R = 150 * s; col = mix((120, 126, 140), (255, 90, 40), heat); spr(cv, glow(R * 1.5, (255, 90, 40), int(150 * heat), 1.8), x - R * 1.5, y - R * 1.5)
    cv.ell(x - R, y - R, x + R, y + R, col, OUT, 4); cv.ell(x - R * 0.45, y - R * 0.45, x + R * 0.45, y + R * 0.45, (20, 22, 30), OUT, 3)
    for i in range(18): ang = i * 0.349 + a * 4; cv.ell(x + math.cos(ang) * R * 0.72 - 8 * s, y + math.sin(ang) * R * 0.72 - 8 * s, x + math.cos(ang) * R * 0.72 + 8 * s, y + math.sin(ang) * R * 0.72 + 8 * s, (20, 22, 30))
    cv.rr(x + R * 0.55, y - 50 * s, x + R * 1.25, y + 50 * s, 10, (200, 40, 60), OUT, 3)
@elem
def e_curve(cv, x, y, s, a, dur=4.0, **k):
    w, h = 520 * s, 300 * s; cv.rr(x - w / 2 - 20, y - h / 2 - 20, x + w / 2 + 20, y + h / 2 + 20, 16, (6, 10, 24, 230), CY + (160,), 3)
    cv.ln([(x - w / 2, y + h / 2), (x + w / 2, y + h / 2)], (255, 255, 255, 160), 3); cv.ln([(x - w / 2, y - h / 2), (x - w / 2, y + h / 2)], (255, 255, 255, 160), 3)
    f = clamp(a / dur); pts = []
    for i in range(101):
        u = i / 100
        v = (1 - math.exp(-3.2 * u / 0.78)) if u < 0.78 else (1 - math.exp(-3.2)) * max(0, 1 - (u - 0.78) / 0.22) ** 1.2
        pts.append((x - w / 2 + w * u, y + h / 2 - h * 0.92 * v / (1 - math.exp(-3.2)) * (1 - math.exp(-3.2)) ))
    n = int(len(pts) * f)
    if n > 1: cv.ln(pts[:n], MG, 7); spr(cv, glow(40, MG, 200, 1.6), pts[n - 1][0] - 40, pts[n - 1][1] - 40)
    cv.tx(x - w / 2 + 40, y - h / 2 + 20, '0 → 400 → 0 KM/H', int(22 * s), CY, a='lm')
@elem
def e_track(cv, x, y, s, a, **k):
    cv.poly([(x - 90 * s, y + 560 * s), (x + 90 * s, y + 560 * s), (x + 26 * s, y - 560 * s), (x - 26 * s, y - 560 * s)], (24, 28, 44)); off = (a * 500) % 120
    for i in range(-1, 12): yy = y + 560 * s - i * 120 - off; cv.rr(x - 3, yy, x + 3, yy + 56, 1, (255, 255, 255, 190), None)
    cv.ln([(x - 90 * s, y + 560 * s), (x - 26 * s, y - 560 * s)], CY, 4); cv.ln([(x + 90 * s, y + 560 * s), (x + 26 * s, y - 560 * s)], CY, 4)
@elem
def e_topcar(cv, x, y, s, a, **k):
    spr(cv, glow(80 * s, CY, 120, 1.8), x - 80 * s, y - 120 * s); cv.rr(x - 26 * s, y - 100 * s, x + 26 * s, y + 100 * s, 18 * s, BL, WH, 2.5); cv.rr(x - 18 * s, y - 40 * s, x + 18 * s, y + 20 * s, 8 * s, (60, 120, 170)); cv.ln([(x - 14 * s, y - 96 * s), (x - 14 * s, y + 96 * s)], CY, 3)
@elem
def e_keyneon(cv, x, y, s, a, **k):
    spr(cv, glow(120 * s, AM, 120, 1.8), x - 120 * s, y - 120 * s); cv.ell(x - 40 * s, y - 40 * s, x + 40 * s, y + 40 * s, (20, 24, 40), AM, 5); cv.ell(x - 16 * s, y - 16 * s, x + 16 * s, y + 16 * s, AM); cv.rr(x + 34 * s, y - 12 * s, x + 200 * s, y + 12 * s, 4, AM, OUT, 3); cv.rr(x + 150 * s, y + 10 * s, x + 172 * s, y + 42 * s, 3, AM, OUT, 3); cv.rr(x + 180 * s, y + 10 * s, x + 198 * s, y + 32 * s, 3, AM, OUT, 3)
@elem
def e_stop(cv, x, y, s, a, **k):
    pts = [(x + math.cos(i * 0.7854 + 0.3927) * 90 * s, y + math.sin(i * 0.7854 + 0.3927) * 90 * s) for i in range(8)]; cv.poly(pts, (200, 30, 40)); cv.ln(pts + [pts[0]], WH, 6); cv.tx(x, y, 'STOP', int(40 * s), WH)
@elem
def e_bars_row(cv, x, y, s, a, n=10, **k):
    for i in range(n): cv.rr(x - 300 + i * 62, y - 20 * s, x - 300 + i * 62 + 48, y + 20 * s, 6, CY + (200,) if a > i * 0.22 else (30, 40, 70), WH + (120,), 2)

# ---------------- escenas ----------------
SEG = [
# 0 gancho
[Sh('neon', [I('car', 360, 1000, 1.0, mv=[(0, -380, 1000), (2.0, 360, 1000)], bob=(2, 14)), I('counter', 360, 520, 1.0, to=2_500_000, pre='€ ', dur=3.0, sub='PRECIO DE SALIDA (MÁS DE)', t=1.0)], ('dust',), (1.1, 1.22, .5, .5, .6, .6)),
 Sh('tunnel', [I('gauge', 360, 700, 1.4, to=420, dur=3.0, t=0.2), I('label', 360, 330, text='VELOCIDADES IMPOSIBLES', col=MG, t=0.4)], ('dust',), PUSH, at='superar'),
 Sh('neon', [I('big', 360, 470, text='BUGATTI', col=WH, size=100, t=0.1), I('big', 360, 610, text='CHIRON', col=CY, size=120, t=0.35, sub='¿CÓMO LO LOGRA?'), I('car', 360, 1060, 0.95, bob=(2, 14))], ('dust', 'sparkle'), PULL, at='cómo')],
# 1 presentación
[Sh('neon', [I('car', 360, 1020, 1.05, bob=(2, 14), mv=[(0, 200, 1020), (6, 520, 1020)]), I('label', 360, 330, text='BUGATTI CHIRON · 2016', col=CY, t=0.3), I('counter', 360, 520, 0.8, to=2_500_000, pre='> € ', dur=2.5, sub='PRECIO DE SALIDA', t='precio')], ('dust',), PANR),
 Sh('hex', [I('counter', 360, 640, 1.0, to=500, dur=2.5, sub='UNIDADES PLANEADAS', size=120, fmt='{}', t='quinientas'), I('bars_row', 360, 900, 1.0)], ('dust',), PUSH, at='fabricar')],
# 2 W16
[Sh('hex', [I('w16', 360, 640, 1.4, merge_t=0.6), I('label', 360, 330, text='MOTOR W16 · 8,0 LITROS', col=CY, t=0.3)], ('dust',), PUSH),
 Sh('hex', [I('w16', 360, 640, 1.4, merge_t=-5), I('counter', 360, 1040, 0.7, to=16, dur=2.0, fmt='{}', sub='CILINDROS', size=80, t='dieciséis')], ('dust',), PULL, at='dieciséis')],
# 3 turbos
[Sh('hex', [I('turbo', 190, 620, 0.9, t=0.2, rpm=1.2), I('turbo', 530, 620, 0.9, t=0.5, rpm=1.2, col=MG), I('turbo', 190, 940, 0.9, t=0.8, rpm=1.2, col=MG), I('turbo', 530, 940, 0.9, t=1.1, rpm=1.2), I('label', 360, 330, text='4 TURBOCOMPRESORES', col=CY, t=0.3)], ('dust', 'sparkle'), PUSH),
 Sh('tunnel', [I('counter', 360, 640, 1.0, to=1500, dur=3.0, sub='CABALLOS DE FUERZA (≈)', size=120, t='mil'), I('car', 360, 1060, 0.8)], ('dust',), PULL, at='mil')],
# 4 etapas
[Sh('hex', [I('turbo', 190, 700, 0.8, t=0.2, rpm=0.8), I('turbo', 530, 700, 0.8, t=0.2, rpm=0.8), I('turbo', 190, 1010, 0.4, t='otros', rpm=2.0, col=MG), I('turbo', 530, 1010, 0.4, t='otros', rpm=2.0, col=MG), I('chip', 360, 330, text='PRIMERO: 2 TURBOS', col=CY, t='primero'), I('chip', 360, 1200, text='LUEGO: LOS OTROS 2', col=MG, t='otros')], ('dust',), PUSH),
 Sh('hex', [I('bar', 360, 700, w=560, h=40, to=1.0, dur=4.0, col=CY), I('chip', 360, 330, text='FUERZA SIN CORTES', col=AM, t='cuenta' if False else 0.3)], ('dust', 'scan'), PULL, at='para')],
# 5 radiadores
[Sh('hex', [*[I('radiator', 190 + (i % 2) * 340, 480 + (i // 2) * 120, 1.1, t=0.15 * i, hot=1.0) for i in range(10)], I('label', 360, 330, text='10 RADIADORES', col=AM, t=0.3)], ('dust',), (1.1, 1.3, .5, .5, .35, .65)),
 Sh('tunnel', [I('counter', 360, 640, 1.0, to=10, dur=2.0, fmt='{}', sub='RADIADORES', size=140), I('chip', 360, 1000, text='MOTOR · ACEITE · OTROS SISTEMAS', col=CY, t=0.6)], ('dust',), PULL, at='enfrían')],
# 6 caja
[Sh('hex', [I('gear', 250, 700, 1.4, dirn=1), I('gear', 460, 790, 1.0, n=10, dirn=-1, col=MG), I('chip', 360, 330, text='CAJA DE 7 VELOCIDADES', col=CY, t=0.3)], ('dust',), PUSH),
 Sh('hex', [I('gear', 200, 640, 0.9, n=12), I('gear', 520, 640, 0.9, n=12, dirn=-1, col=MG), I('chip', 360, 900, text='DOBLE EMBRAGUE', col=AM, t='doble'), I('chip', 360, 1020, text='CAMBIO EN FRACCIONES DE SEGUNDO', col=WH, t='fracciones')], ('dust', 'scan'), PULL, at='doble')],
# 7 0-100
[Sh('neon', [I('car', 360, 1030, 1.3, mv=[(0, 360, 1030), (2.5, 360, 1030)], bob=(3, 30)), I('speed', 360, 900, 1.0, t=1.0), I('gauge', 360, 500, 0.8, to=100, mx=300, dur=2.4, t=0.2, unit='KM/H')], ('dust',), (1.1, 1.3, .5, .5, .65, .6), tr='flash'),
 Sh('tunnel', [I('counter', 360, 640, 1.0, to=2.4, frm=0, dur=2.4, fmt='{:.1f}', post=' s', sub='DE 0 A 100 KM/H (MENOS DE 2,5)', size=140, t=0.2)], ('dust',), PUSH, at='cien')],
# 8 aerodinámica
[Sh('hex', [I('car', 360, 1000, 1.1), I('wind', 360, 760, 1.0), I('label', 360, 330, text='AERODINÁMICA', col=CY, t=0.3)], ('dust',), PANR),
 Sh('hex', [I('car', 360, 1000, 1.1, wing=0.0), I('wind', 360, 760, 1.0), I('chip', 360, 330, text='ALERÓN ESCONDIDO', col=AM, t='esconde'), I('chip', 360, 1170, text='MENOS RESISTENCIA DEL AIRE', col=CY, t='reducir')], ('dust',), PULL, at='esconde')],
# 9 llave
[Sh('neon', [I('keyneon', 220, 640, 1.5, mv=[(0, 100, 560), (1.5, 260, 640)], bob=(6, 3)), I('chip', 360, 330, text='LLAVE ESPECIAL', col=AM, t='llave'), I('car', 360, 1060, 1.0, t=1.2, bob=(2, 14))], ('dust', 'sparkle'), PUSH),
 Sh('tunnel', [I('gauge', 360, 640, 1.4, frm=380, to=420, dur=2.5, t=0.3), I('chip', 360, 330, text='LÍMITE: 380 → 420 KM/H', col=MG, t='sube')], ('dust',), PULL, at='sube')],
# 10 llantas
[Sh('hex', [I('tire', 360, 700, 1.4), I('label', 360, 330, text='LLANTAS EXTREMAS', col=CY, t=0.3)], ('dust',), PUSH),
 Sh('hex', [I('tire', 360, 700, 1.4), I('chip', 360, 330, text='INSPECCIÓN CON RAYOS X', col=(120, 255, 190), t='rayos'), I('chip', 360, 1170, text='SEGÚN BUGATTI', col=WH, t='según')], ('dust', 'scan'), (1.2, 1.5, .5, .5, .5, .5), at='según')],
# 11 frenado
[Sh('hex', [I('disc', 360, 700, 1.4, heat=1.0), I('label', 360, 330, text='FRENAR · TAN IMPRESIONANTE', col=MG, t=0.3)], ('dust',), PUSH),
 Sh('hex', [I('curve', 360, 700, 1.0, dur=5.0, t=0.2), I('counter', 360, 1100, 0.8, to=42, dur=3.0, pre='< ', post=' s', fmt='{}', sub='0 → 400 → 0 KM/H', size=100, t='cuarenta')], ('dust',), PULL, at='prueba')],
# 12 Super Sport
[Sh('tunnel', [I('track', 360, 700, 1.0), I('topcar', 360, 1000, 1.0, mv=[(0, 360, 1100), (5, 360, 400)]), I('chip', 360, 330, text='CHIRON SUPER SPORT 300+', col=AM, t=0.3)], ('dust',), (1.1, 1.3, .5, .5, .4, .8)),
 Sh('tunnel', [I('gauge', 360, 640, 1.5, to=490, mx=500, dur=3.2, t=0.2), I('chip', 360, 1130, text='+300 MILLAS POR HORA', col=MG, t='trescientas')], ('dust', 'sparkle'), PULL, at='alcanzó', tr='flash')],
# 13 pistas cerradas
[Sh('neon', [I('stop', 360, 640, 2.0), I('chip', 360, 330, text='SOLO PISTAS CERRADAS', col=AM, t='pistas'), I('chip', 360, 1070, text='EN CARRETERA: ILEGAL Y PELIGROSO', col=(255, 130, 130), t='carretera')], ('dust',), PUSH)],
# 14 cierre
[Sh('neon', [I('car', 360, 960, 1.05, mv=[(0, 360, 960), (5, 360, 960)], bob=(3, 14)), I('big', 360, 460, text='W16 · 4 TURBOS', col=CY, size=52, t=0.4), I('big', 360, 570, text='AERODINÁMICA EXTREMA', col=MG, size=34, t=1.4), I('speed', 360, 900, t=0.6)], ('dust', 'sparkle'), PULL)],
]

if __name__ == '__main__': run(SEG, KEYS)
