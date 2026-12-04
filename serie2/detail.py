"""Piezas 2D detalladas: personajes (presos, guardias), celdas, bloque de celdas, isla, ventilación, etc."""
from kit import *
import kit
def smooth(pts, n=8):
    P = pts + pts[:3]; out = []
    for i in range(len(pts)):
        p0, p1, p2, p3 = P[i - 1] if i else pts[-1], P[i], P[i + 1], P[i + 2]
        for j in range(n):
            t = j / n; t2, t3 = t * t, t * t * t
            out.append((0.5 * (2 * p1[0] + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3), 0.5 * (2 * p1[1] + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)))
    return out

def limb(cv, p0, p1, w, col, edge=OUT, hl=True):
    w = max(abs(w), 2)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L * w / 2, dx / L * w / 2
    cv.ell(p0[0] - w / 2, p0[1] - w / 2, p0[0] + w / 2, p0[1] + w / 2, col, edge, 2); cv.ell(p1[0] - w / 2, p1[1] - w / 2, p1[0] + w / 2, p1[1] + w / 2, col, edge, 2)
    q = [(p0[0] + nx, p0[1] + ny), (p1[0] + nx, p1[1] + ny), (p1[0] - nx, p1[1] - ny), (p0[0] - nx, p0[1] - ny)]
    cv.poly(q, col); cv.ln([q[0], q[1]], edge, 2); cv.ln([q[3], q[2]], edge, 2)
    if hl: cv.ln([(p0[0] + nx * 0.4, p0[1] + ny * 0.4), (p1[0] + nx * 0.4, p1[1] + ny * 0.4)], (255, 255, 255, 40), max(2, w * 0.18))
    cv.ell(p0[0] - w / 2 + 1, p0[1] - w / 2 + 1, p0[0] + w / 2 - 1, p0[1] + w / 2 - 1, col)
    cv.ell(p1[0] - w / 2 + 1, p1[1] - w / 2 + 1, p1[0] + w / 2 - 1, p1[1] + w / 2 - 1, col)

SKIN = [(236, 190, 156), (206, 156, 120), (170, 118, 86), (244, 208, 178)]
def head(cv, x, y, s, skin, hair=(52, 36, 26), turn=0.0, mood='n', cap=None, look=0.0, hairstyle='short', blink=0.0, a=0.0, badge=False):
    s = abs(s)
    if s < 0.03: return
    r = 34 * s
    cv.rr(x - 12 * s, y + r * 0.7, x + 12 * s, y + r * 1.4, 6 * s, shade(skin, 0.82), OUT, 2)
    cv.ell(x - r * 0.98, y - r * 0.1, x - r * 0.82 + 0, y + r * 0.5, shade(skin, 0.95), OUT, 2); cv.ell(x + r * 0.82, y - r * 0.1, x + r * 0.98, y + r * 0.5, shade(skin, 0.95), OUT, 2)
    cv.ell(x - r * 0.88, y - r * 1.05, x + r * 0.88, y + r * 1.05, skin, OUT, 3)
    cv.ell(x - r * 0.7, y - r * 0.2, x - r * 0.05, y + r * 0.9, shade(skin, 1.08))
    if hairstyle != 'bald':
        top = [(x - r * 0.9, y - r * 0.15), (x - r * 0.85, y - r * 0.8), (x - r * 0.3, y - r * 1.12), (x + r * 0.3, y - r * 1.12), (x + r * 0.85, y - r * 0.8), (x + r * 0.9, y - r * 0.15), (x + r * 0.6, y - r * 0.5), (x, y - r * 0.62), (x - r * 0.6, y - r * 0.5)]
        cv.poly(top, hair); cv.ln(top + [top[0]], OUT, 2)
    if cap:
        cv.rr(x - r * 1.0, y - r * 0.95, x + r * 1.0, y - r * 0.55, 8 * s, cap, OUT, 2.5); cv.rr(x - r * 0.9, y - r * 1.35, x + r * 0.9, y - r * 0.9, 12 * s, shade(cap, 1.1), OUT, 2.5); cv.rr(x - r * 0.7, y - r * 0.7, x + r * 1.15, y - r * 0.55, 3 * s, shade(cap, 0.65), OUT, 2)
        if badge: cv.ell(x - 5 * s, y - r * 1.2, x + 5 * s, y - r * 1.0, (246, 198, 66), OUT, 1.5)
    ex = turn * 5 * s
    for sx in (-1, 1):
        cx = x + sx * r * 0.38 + ex; cy = y + r * 0.02
        cv.ell(cx - 8 * s, cy - 6 * s * (1 - blink), cx + 8 * s, cy + 6 * s * (1 - blink), (255, 255, 255), OUT, 1.5)
        if blink < 0.8: cv.ell(cx - 3.5 * s + look * 3 * s, cy - 3.5 * s, cx + 3.5 * s + look * 3 * s, cy + 3.5 * s, (30, 22, 20))
        by = cy - 14 * s - (3 * s if mood == 'tense' else 0); cv.ln([(cx - 9 * s, by + (3 * s * sx if mood == 'tense' else 0)), (cx + 9 * s, by - (3 * s * sx if mood == 'tense' else 0))], hair if hair else (40, 30, 24), 3 * s)
    cv.ln([(x + ex, y + r * 0.1), (x + ex + 4 * s, y + r * 0.42), (x + ex - 2 * s, y + r * 0.46)], shade(skin, 0.7), 2 * s)
    if mood == 'smile': cv.ln([(x - 10 * s + ex, y + r * 0.62), (x + ex, y + r * 0.72), (x + 10 * s + ex, y + r * 0.62)], (110, 50, 50), 2.5 * s)
    elif mood == 'wow': cv.ell(x - 6 * s + ex, y + r * 0.58, x + 6 * s + ex, y + r * 0.82, (110, 40, 40), OUT, 1.5)
    else: cv.ln([(x - 9 * s + ex, y + r * 0.66), (x + 9 * s + ex, y + r * 0.66)], (110, 50, 50), 2.5 * s)

def figure(cv, x, y, s=1.0, a=0.0, kind='inmate', pose='stand', skin=0, hair=(52, 36, 26), mood='n', turn=0.0, uniform=None, prop=None, face='front'):
    """Personaje de cuerpo entero. (x,y)=pies. Altura ≈ 300*s. pose: stand|walk|bars|sit|crouch|climb|hands_up"""
    s = abs(s)
    if s < 0.03: return
    sk = SKIN[skin % 4]; sw = math.sin(a * 6.5) if pose == 'walk' else 0.0; br = math.sin(a * 2.2) * 1.5 * s
    ucol = uniform or ((104, 128, 160) if kind == 'inmate' else (32, 46, 88)); pcol = (74, 92, 124) if kind == 'inmate' else (26, 34, 62)
    cv.ell(x - 60 * s, y - 8 * s, x + 60 * s, y + 10 * s, (0, 0, 0, 110))
    hipy = y - 150 * s; shy = y - 258 * s + br
    if pose == 'crouch': hipy = y - 100 * s; shy = y - 190 * s
    if pose == 'sit': hipy = y - 90 * s; shy = y - 200 * s
    # piernas
    for sg in (-1, 1):
        ph = sg * sw
        if pose in ('stand', 'walk', 'bars', 'hands_up', 'climb'):
            kx = x + sg * 20 * s + ph * 18 * s; fx = x + sg * 24 * s + ph * 34 * s; fy = y - 6 * s - max(0, ph) * 14 * s
            if pose == 'climb': fy = y - 6 * s - (30 * s if sg * math.sin(a * 4) > 0 else 0); kx = x + sg * 22 * s
            limb(cv, (x + sg * 18 * s, hipy), (kx, (hipy + fy) / 2 + 6 * s), 30 * s, pcol); limb(cv, (kx, (hipy + fy) / 2 + 6 * s), (fx, fy), 26 * s, shade(pcol, 0.92))
            cv.rr(fx - 18 * s + (6 * s if turn > 0 else 0), fy - 4 * s, fx + 26 * s + (6 * s if turn > 0 else 0), fy + 12 * s, 6 * s, (28, 24, 28), OUT, 2.5)
        elif pose in ('crouch', 'sit'):
            kx = x + sg * 34 * s + 40 * s; ky = hipy + 18 * s; fx = x + sg * 22 * s + 34 * s; fy = y - 6 * s
            limb(cv, (x + sg * 14 * s, hipy), (kx, ky), 30 * s, pcol); limb(cv, (kx, ky), (fx, fy), 26 * s, shade(pcol, 0.92)); cv.rr(fx - 14 * s, fy - 4 * s, fx + 30 * s, fy + 12 * s, 6 * s, (28, 24, 28), OUT, 2.5)
    # torso
    tor = [(x - 44 * s, shy), (x + 44 * s, shy), (x + 38 * s, hipy + 14 * s), (x - 38 * s, hipy + 14 * s)]
    cv.poly(tor, ucol); cv.ln(tor + [tor[0]], OUT, 3); cv.poly([(x + 8 * s, shy), (x + 44 * s, shy), (x + 38 * s, hipy + 14 * s), (x + 14 * s, hipy + 14 * s)], (0, 0, 0, 46)); cv.poly([(x - 44 * s, shy), (x - 22 * s, shy), (x - 24 * s, hipy + 14 * s), (x - 38 * s, hipy + 14 * s)], (255, 255, 255, 30))
    cv.rr(x - 38 * s, hipy + 4 * s, x + 38 * s, hipy + 20 * s, 3, (30, 28, 30), OUT, 2); cv.rr(x - 6 * s, hipy + 5 * s, x + 6 * s, hipy + 18 * s, 2, (200, 180, 90), OUT, 1.5)
    if kind == 'inmate':
        cv.ln([(x, shy + 6 * s), (x, hipy)], shade(ucol, 0.7), 2.5 * s); cv.rr(x + 14 * s, shy + 30 * s, x + 34 * s, shy + 52 * s, 2, shade(ucol, 1.1), OUT, 1.5); cv.poly([(x - 16 * s, shy), (x, shy + 18 * s), (x + 16 * s, shy), (x + 10 * s, shy - 6 * s), (x - 10 * s, shy - 6 * s)], shade(ucol, 1.15)); cv.ln([(x - 16 * s, shy), (x, shy + 18 * s), (x + 16 * s, shy)], OUT, 2)
    else:
        cv.poly([(x - 16 * s, shy), (x, shy + 22 * s), (x + 16 * s, shy), (x + 10 * s, shy - 6 * s), (x - 10 * s, shy - 6 * s)], (230, 232, 240)); cv.ln([(x - 16 * s, shy), (x, shy + 22 * s), (x + 16 * s, shy)], OUT, 2); cv.ell(x + 14 * s, shy + 20 * s, x + 26 * s, shy + 32 * s, (246, 198, 66), OUT, 1.5)
        cv.rr(x - 6 * s, shy + 12 * s, x + 6 * s, hipy, 2, (20, 24, 40), None)
    # brazos
    for sg in (-1, 1):
        ph = -sg * sw; sx0 = x + sg * 46 * s
        if pose == 'bars' or pose == 'hands_up': ex_, ey_ = sx0 + sg * 8 * s, shy - 40 * s; hx, hy = sx0 + sg * 14 * s, shy - 120 * s + (6 * s if pose == 'bars' else 0)
        elif pose == 'climb':
            up = math.sin(a * 4 + (0 if sg > 0 else math.pi)); ex_, ey_ = sx0 + sg * 6 * s, shy - 30 * s - 20 * s * up; hx, hy = sx0 + sg * 10 * s, shy - 100 * s - 40 * s * up
        elif pose in ('crouch',): ex_, ey_ = sx0 + 22 * s, shy + 50 * s; hx, hy = x + 80 * s + (math.sin(a * 8) * 14 * s if sg > 0 else 0), shy + 20 * s
        else: ex_, ey_ = sx0 + sg * 4 * s + ph * 6 * s, shy + 62 * s; hx, hy = sx0 + sg * 2 * s + ph * 14 * s, shy + 118 * s - abs(ph) * 8 * s
        limb(cv, (sx0, shy + 8 * s), (ex_, ey_), 24 * s, ucol); limb(cv, (ex_, ey_), (hx, hy), 21 * s, shade(ucol, 0.95)); cv.ell(hx - 11 * s, hy - 11 * s, hx + 11 * s, hy + 11 * s, sk, OUT, 2)
    head(cv, x, shy - 48 * s, s * 1.05, sk, hair, turn, mood, cap=(30, 38, 70) if kind == 'guard' else None, badge=(kind == 'guard'))
    if prop == 'flashlight': spr(cv, glow(60 * s, (255, 244, 200), 150, 1.6), x + 78 * s - 60 * s, shy + 118 * s - 60 * s); cv.poly([(x + 80 * s, shy + 116 * s), (x + 380 * s, shy + 60 * s), (x + 380 * s, shy + 190 * s)], (255, 244, 200, 34))
    if prop == 'baton': cv.ln([(x - 44 * s, shy + 112 * s), (x - 70 * s, shy + 190 * s)], (40, 30, 26), 9 * s)

@elem
def e_inmate(cv, x, y, s, a, **k): figure(cv, x, y, s * 0.9, a, 'inmate', **k)
@elem
def e_guard(cv, x, y, s, a, **k): figure(cv, x, y, s * 0.9, a, 'guard', **k)

# ---------------- celda detallada ----------------
def wall_tex(cv, x0, y0, x1, y1, col=(112, 116, 128), seed=1, crack=6):
    cv.rr(x0, y0, x1, y1, 0, col, None); r = random.Random(seed)
    for i in range(int((y1 - y0) / 46)): cv.ln([(x0, y0 + i * 46), (x1, y0 + i * 46)], (0, 0, 0, 28), 2)
    for i in range(crack):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); pts = [(x, y)]
        for j in range(6): x += r.uniform(-14, 14); y += r.uniform(6, 22); pts.append((x, y))
        cv.ln(pts, (30, 30, 38, 150), 2)
    for i in range(14):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); spr(cv, glow(r.uniform(30, 70), (60, 70, 70), 36, 2), x - 40, y - 40)

@elem
def e_cell(cv, x, y, s, a, who=None, pose='stand', bars=True, vent=False, hole=0.0, lamp=True, **k):
    w, h = 520 * s, 640 * s; X0, Y0 = x - w / 2, y - h / 2
    wall_tex(cv, X0, Y0, X0 + w, Y0 + h, (108, 112, 126), 3)
    cv.rr(X0, Y0 + h * 0.78, X0 + w, Y0 + h, 0, (60, 62, 72), None); cv.ln([(X0, Y0 + h * 0.78), (X0 + w, Y0 + h * 0.78)], (255, 255, 255, 40), 3)
    for i in range(10): cv.ln([(X0 + i * w / 9, Y0 + h * 0.78), (X0 + w / 2 + (i - 4.5) * w * 0.9, Y0 + h)], (0, 0, 0, 40), 2)
    # litera
    bx = X0 + 16 * s; by = Y0 + h * 0.55
    cv.rr(bx, by + 20 * s, bx + 8 * s, Y0 + h * 0.78, 2, (70, 74, 88), OUT, 2); cv.rr(bx + 230 * s, by + 20 * s, bx + 238 * s, Y0 + h * 0.78, 2, (70, 74, 88), OUT, 2)
    cv.rr(bx, by, bx + 238 * s, by + 22 * s, 4, (84, 88, 104), OUT, 2.5); cv.rr(bx + 4 * s, by - 24 * s, bx + 234 * s, by, 10 * s, (170, 150, 120), OUT, 2.5); cv.rr(bx + 8 * s, by - 34 * s, bx + 70 * s, by - 10 * s, 8 * s, (232, 232, 238), OUT, 2.5)
    cv.rr(bx + 4 * s, by - 150 * s, bx + 234 * s, by - 126 * s, 10 * s, (170, 150, 120), OUT, 2.5); cv.rr(bx, by - 128 * s, bx + 238 * s, by - 114 * s, 4, (84, 88, 104), OUT, 2.5)
    for xx in (bx, bx + 232 * s): cv.rr(xx, by - 150 * s, xx + 8 * s, by + 22 * s, 2, (70, 74, 88), OUT, 2)
    # lavabo + inodoro
    tx = X0 + w - 150 * s; cv.rr(tx, Y0 + h * 0.56, tx + 110 * s, Y0 + h * 0.62, 6, (226, 230, 238), OUT, 2.5); cv.rr(tx + 40 * s, Y0 + h * 0.4, tx + 70 * s, Y0 + h * 0.56, 4, (200, 204, 214), OUT, 2); cv.ell(tx + 52 * s, Y0 + h * 0.38, tx + 70 * s, Y0 + h * 0.42, (190, 194, 204), OUT, 1.5)
    cv.rr(tx + 10 * s, Y0 + h * 0.66, tx + 96 * s, Y0 + h * 0.78, 10 * s, (232, 236, 244), OUT, 2.5); cv.rr(tx + 22 * s, Y0 + h * 0.62, tx + 84 * s, Y0 + h * 0.67, 6, (222, 226, 236), OUT, 2.5)
    cv.rr(X0 + w - 200 * s, Y0 + h * 0.2, X0 + w - 60 * s, Y0 + h * 0.24, 3, (130, 100, 70), OUT, 2.5); cv.rr(X0 + w - 190 * s, Y0 + h * 0.13, X0 + w - 170 * s, Y0 + h * 0.2, 2, (150, 40, 50), OUT, 1.5); cv.rr(X0 + w - 160 * s, Y0 + h * 0.12, X0 + w - 140 * s, Y0 + h * 0.2, 2, (40, 90, 140), OUT, 1.5); cv.rr(X0 + w - 130 * s, Y0 + h * 0.14, X0 + w - 105 * s, Y0 + h * 0.2, 2, (200, 170, 60), OUT, 1.5)
    if vent:
        vx, vy = X0 + w * 0.48, Y0 + h * 0.64; cv.rr(vx - 56 * s, vy - 40 * s, vx + 56 * s, vy + 40 * s, 4, (40, 42, 52), OUT, 3)
        for i in range(6): cv.rr(vx - 50 * s, vy - 34 * s + i * 13 * s, vx + 50 * s, vy - 26 * s + i * 13 * s, 2, (150, 156, 170), OUT, 1.5)
        for cx, cy in ((-50, -34), (50, -34), (-50, 34), (50, 34)): cv.ell(vx + cx * s - 4, vy + cy * s - 4, vx + cx * s + 4, vy + cy * s + 4, (200, 204, 214), OUT, 1)
        if hole > 0: cv.rr(vx - 50 * s, vy + 40 * s, vx + 50 * s, vy + 40 * s + 70 * s * min(hole, 1), 3, (4, 4, 8), (255, 184, 48, 150), 2.5)
    if who is not None:
        px = X0 + w * (0.58 if who == 'stand' else 0.32)
        if pose == 'bed': pass
        else: figure(cv, px if pose != 'sit' else bx + 150 * s, Y0 + h * 0.78 + 4 * s if pose != 'sit' else Y0 + h * 0.78, s * 0.95, a, 'inmate', pose, **k.get('fig', {}))
    if lamp:
        lx = x; ly = Y0 + 70 * s; cv.ln([(lx, Y0), (lx, ly)], (30, 30, 36), 3); spr(cv, glow(300 * s, (255, 220, 150), 120, 1.8), lx - 300 * s, ly - 300 * s + 120 * s); cv.ell(lx - 14 * s, ly - 10 * s, lx + 14 * s, ly + 22 * s, (255, 244, 200), OUT, 2)
        cv.poly([(lx - 20 * s, ly + 18 * s), (lx + 20 * s, ly + 18 * s), (lx + 260 * s, Y0 + h), (lx - 260 * s, Y0 + h)], (255, 232, 170, 22))
    if bars:
        for i in range(0, 12): bxx = X0 + i * w / 11; cv.rr(bxx - 4 * s, Y0 - 10, bxx + 4 * s, Y0 + h + 10, 3, (70, 76, 92), None); cv.rr(bxx - 1.5 * s, Y0 - 10, bxx + 0.5, Y0 + h + 10, 0, (255, 255, 255, 90), None)
        cv.rr(X0 - 10, Y0 - 12, X0 + w + 10, Y0 + 6, 4, (60, 64, 80), OUT, 3); cv.rr(X0 - 10, Y0 + h * 0.5, X0 + w + 10, Y0 + h * 0.5 + 12, 4, (60, 64, 80), OUT, 2.5); cv.rr(X0 - 10, Y0 + h - 6, X0 + w + 10, Y0 + h + 12, 4, (60, 64, 80), OUT, 3)
        cv.rr(X0 + w - 50 * s, Y0 + h * 0.46, X0 + w - 10 * s, Y0 + h * 0.54, 3, (40, 44, 56), (200, 204, 214), 2)

# ---------------- bloque de celdas ----------------
@elem
def e_cellblock(cv, x, y, s, a, pan=0.0, **k):
    """Corredor central con 3 niveles de celdas, pasarelas, barandillas, luces."""
    cv.rr(0, 0, 720, 1300, 0, (36, 40, 52), None)
    for i in range(8):
        cx = 60 + i * 100; cv.poly([(cx - 40, 0), (cx + 40, 0), (cx + 24, 300), (cx - 24, 300)], (255, 232, 170, 10))
    r = random.Random(11)
    for tier in range(3):
        ty = 340 + tier * 240
        cv.rr(0, ty + 150, 720, ty + 170, 0, (74, 78, 92), OUT, 3); cv.rr(0, ty + 132, 720, ty + 150, 0, (22, 24, 32), None)
        for p in range(24): cv.ln([(p * 32, ty + 90), (p * 32, ty + 150)], (150, 156, 170), 3)
        cv.ln([(0, ty + 90), (720, ty + 90)], (170, 176, 190), 5)
        for c in range(6):
            cx0 = 8 + c * 118; cv.rr(cx0, ty - 90, cx0 + 108, ty + 90, 4, (26, 28, 36), OUT, 3)
            lit = (c + tier) % 3 != 0; spr(cv, glow(90, (255, 214, 140), 90 if lit else 0, 1.8), cx0 + 54 - 90, ty - 60 - 90)
            if lit: cv.rr(cx0 + 10, ty + 30, cx0 + 98, ty + 52, 3, (110, 90, 70), None); cv.rr(cx0 + 10, ty - 10, cx0 + 60, ty + 30, 3, (170, 150, 120), None)
            if (c * 7 + tier * 3) % 5 == 0 and lit:
                bob = math.sin(a * 2 + c) * 3; head(cv, cx0 + 74, ty + 14 + bob, 0.55, SKIN[c % 4], (60, 40, 30)); cv.rr(cx0 + 58, ty + 32 + bob, cx0 + 92, ty + 90, 4, (104, 128, 160), OUT, 2)
            for b in range(9): cv.rr(cx0 + 6 + b * 12.5, ty - 90, cx0 + 10 + b * 12.5, ty + 90, 1, (96, 102, 118), None)
    gx = ((a * 70) % 900) - 120; figure(cv, gx, 340 + 150 + 0, 0.5, a, 'guard', 'walk', prop='flashlight'); figure(cv, 720 - gx * 0.8, 340 + 240 * 2 + 150, 0.5, a + 1, 'guard', 'walk')
    cv.rr(0, 1040, 720, 1300, 0, (50, 54, 66), None)
    for i in range(10): cv.ln([(i * 80, 1040), (i * 80 + (i - 4.5) * 40, 1300)], (255, 255, 255, 14), 2)
    fx = ((a * 40) % 1000) - 150; figure(cv, 120 + fx % 700, 1130, 0.7, a, 'inmate', 'walk', skin=1); figure(cv, 560 - (fx * 0.6) % 500, 1190, 0.8, a + 0.5, 'inmate', 'walk', skin=0)

# ---------------- isla y prisión (exterior) ----------------
@elem
def e_alcatraz(cv, x, y, s, a, beam=True, detail=True, **k):
    P = lambda dx, dy: (x + dx * s, y + dy * s)
    ang = 3.9 + math.sin(a * 0.7) * 1.1
    if beam: cv.poly([P(-60, -300), (P(-60, -300)[0] + math.cos(ang - 0.05) * 1600, P(-60, -300)[1] - math.sin(ang - 0.05) * 700 + 260), (P(-60, -300)[0] + math.cos(ang + 0.05) * 1600, P(-60, -300)[1] - math.sin(ang + 0.05) * 700 + 260)], (255, 244, 200, 30))
    rock = smooth([P(-340, 90), P(-300, 20), P(-250, -10), P(-170, -70), P(-80, -80), P(90, -80), P(190, -50), P(280, 0), P(340, 90), P(240, 130), P(-250, 130)], 6)
    cv.poly(rock, (60, 62, 72)); cv.ln(rock + [rock[0]], OUT, 4); cv.poly(smooth([P(-300, 80), P(-240, 20), P(-120, -10), P(100, -20), P(250, 30), P(300, 90)], 6), (84, 82, 88))
    for i in range(10): xx = -280 + i * 62; cv.ln([P(xx, 60 + (i % 3) * 8), P(xx + 30, 100)], (0, 0, 0, 80), 3)
    # edificio principal (cell house) con ventanas en 4 pisos
    cv.rr(*P(-210, -210), *P(150, -80), 3, (116, 118, 132), OUT, 4); cv.rr(*P(-230, -230), *P(170, -208), 3, (150, 152, 166), OUT, 3.5); cv.poly([P(-230, -230), P(-200, -258), P(140, -258), P(170, -230)], (96, 98, 112)); cv.ln([P(-230, -230), P(-200, -258), P(140, -258), P(170, -230)], OUT, 3)
    for row in range(4):
        for col in range(16):
            wx = -196 + col * 22; wy = -202 + row * 30; on = ((row * 5 + col * 3) % 7) != 0
            cv.rr(*P(wx, wy), *P(wx + 14, wy + 22), 1, (255, 214, 120, int(170 + 70 * math.sin(a * 1.6 + col + row))) if on else (30, 34, 46), OUT, 1.2)
    cv.rr(*P(-120, -300), *P(-72, -250), 2, (124, 126, 140), OUT, 3); cv.ell(*P(-110, -312), *P(-82, -286), (255, 240, 180), OUT, 2); spr(cv, glow(120 * s, (255, 240, 180), 160, 1.8), P(-96, -300)[0] - 120 * s, P(-96, -300)[1] - 120 * s)
    # torre del agua
    for lx in (-30, -10, 10, 30): cv.ln([P(220 + lx * 0.4, -80), P(220 + lx * 0.6, -170)], (70, 72, 86), 4 * s)
    cv.rr(*P(190, -240), *P(250, -165), 6, (150, 154, 170), OUT, 3.5); cv.poly([P(186, -240), P(220, -262), P(254, -240)], (110, 112, 126)); cv.ln([P(186, -240), P(220, -262), P(254, -240), P(186, -240)], OUT, 3)
    # faro
    cv.poly([P(270, -80), P(290, -80), P(286, -310), P(274, -310)], (232, 232, 240)); cv.ln([P(270, -80), P(290, -80), P(286, -310), P(274, -310), P(270, -80)], OUT, 3); cv.rr(*P(266, -330), *P(294, -308), 3, (60, 64, 80), OUT, 3); cv.ell(*P(272, -326), *P(288, -312), (255, 244, 180)); spr(cv, glow(130 * s, (255, 244, 180), 190, 1.8), P(280, -319)[0] - 130 * s, P(280, -319)[1] - 130 * s)
    cv.poly([P(280, -319), (P(280, -319)[0] + math.cos(a * 1.2) * 1200, P(280, -319)[1] - 40), (P(280, -319)[0] + math.cos(a * 1.2) * 1200, P(280, -319)[1] + 40)], (255, 244, 190, 40)) if math.cos(a * 1.2) > 0 else None
    # muro + muelle + ferry
    cv.rr(*P(-320, 70), *P(-240, 96), 2, (90, 92, 104), OUT, 3); cv.rr(*P(-420, 100), *P(-250, 118), 2, (110, 80, 54), OUT, 3)
    for i in range(7): cv.rr(*P(-410 + i * 26, 118), *P(-402 + i * 26, 150), 1, (80, 60, 40), None)
    # reflejo en el agua
    for i in range(5): wy = y + 140 * s + i * 24 * s; cv.ln([(x - 220 * s + math.sin(a * 2 + i) * 14, wy), (x + 220 * s + math.sin(a * 2 + i * 2) * 14, wy)], (255, 214, 120, 36 - i * 6), 4)
    cv.ell(*P(-360, 100), *P(380, 140), None, (255, 255, 255, 90), 2)

@elem
def e_golden(cv, x, y, s, a, **k):
    for tx in (x - 180 * s, x + 180 * s):
        cv.rr(tx - 12 * s, y - 280 * s, tx + 12 * s, y, 2, (170, 50, 40), OUT, 2); cv.rr(tx - 16 * s, y - 120 * s, tx + 16 * s, y - 108 * s, 2, (170, 50, 40), None); cv.rr(tx - 16 * s, y - 200 * s, tx + 16 * s, y - 188 * s, 2, (170, 50, 40), None)
    cv.ln([(x - 520 * s, y - 60 * s), (x - 180 * s, y - 270 * s)], (170, 50, 40), 3); cv.ln([(x + 520 * s, y - 60 * s), (x + 180 * s, y - 270 * s)], (170, 50, 40), 3)
    pts = [(x - 180 * s + i * 7.2 * s, y - 270 * s + 190 * s * (1 - ((i - 25) / 25) ** 2)) for i in range(51)]; cv.ln(pts, (200, 70, 50), 3)
    for i in range(0, 51, 2): cv.ln([pts[i], (pts[i][0], y - 60 * s)], (200, 70, 50, 150), 1.5)
    cv.rr(x - 520 * s, y - 62 * s, x + 520 * s, y - 50 * s, 2, (120, 40, 34), OUT, 2)

@elem
def e_sfcity(cv, x, y, s, a, **k):
    r = random.Random(5)
    for i in range(34):
        bx = x - 340 + i * 21; bh = r.uniform(30, 120) * s; cv.rr(bx, y - bh, bx + r.uniform(14, 22), y, 1, (12, 18, 30), None)
        for j in range(int(bh / 12)):
            if r.random() < 0.4: cv.rr(bx + 3, y - bh + j * 12, bx + 6, y - bh + j * 12 + 5, 0, (255, 214, 120, int(120 + 80 * math.sin(a * 2 + i + j))), None)
    cv.rr(x - 400, y, x + 400, y + 6, 0, (6, 10, 18), None)

# ---------------- utilidades de escena ----------------
@elem
def e_wallfx(cv, x, y, s, a, **k): pass
@elem
def e_mugshot(cv, x, y, s, a, name='', skin=0, hair=(52, 36, 26), **k):
    w, h = 240 * s, 330 * s; cv.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 10, (236, 232, 218), OUT, 4)
    cv.rr(x - w / 2 + 12, y - h / 2 + 12, x + w / 2 - 12, y + h / 2 - 70 * s, 4, (190, 196, 206), OUT, 2.5)
    for i in range(6): cv.ln([(x - w / 2 + 12, y - h / 2 + 12 + i * 34 * s), (x + w / 2 - 12, y - h / 2 + 12 + i * 34 * s)], (90, 96, 110, 160), 2)
    head(cv, x, y - 26 * s, 1.5 * s, SKIN[skin], hair); cv.rr(x - 70 * s, y + 50 * s, x + 70 * s, y + h / 2 - 70 * s, 8, (104, 128, 160), OUT, 2.5)
    cv.rr(x - w / 2 + 20 * s, y + h / 2 - 62 * s, x + w / 2 - 20 * s, y + h / 2 - 16 * s, 4, (255, 255, 255), OUT, 2); cv.tx(x, y + h / 2 - 39 * s, name, int(17 * s), (30, 30, 40))
@elem
def e_hands_dig(cv, x, y, s, a, **k):
    sw = math.sin(a * 9) * 10 * s
    cv.rr(x - 150 * s + sw, y - 12 * s, x + 20 * s + sw, y + 12 * s, 8 * s, (236, 190, 156), OUT, 2.5)
    for i in range(4): cv.rr(x + 14 * s + sw, y - 12 * s + i * 7 * s, x + 44 * s + sw, y - 6 * s + i * 7 * s, 3, (236, 190, 156), OUT, 1.5)
    cv.ln([(x + 40 * s + sw, y), (x + 150 * s + sw, y - 14 * s)], (210, 214, 224), 12 * s); cv.ell(x + 140 * s + sw, y - 28 * s, x + 200 * s + sw, y + 4 * s, (224, 228, 238), OUT, 2.5)
