from common import *

KEYS = {'diamantes', 'fortuna', 'bóveda', 'notarbartolo', 'cien', 'millones', 'diez', 'capas', 'cinco', 'cajas', 'basura', 'detenidos', 'robo', 'increíble', 'amberes', 'cárcel', 'años'}
BLUE = (150, 225, 255)

def vault_door(cv, cx, cy, R, n_lit=10, t=0.0, swing=0.0):
    """Puerta de bóveda con 10 anillos de seguridad; swing 0..1 abre la puerta."""
    sx = 1 - swing * 0.9
    cv.ell(cx - R * 1.05, cy - R * 1.05, cx + R * 1.05, cy + R * 1.05, (6, 8, 12, 255), OUT, 4)
    if swing > 0: spr(cv, glow(R * 0.9, (255, 226, 160), int(160 * swing), 1.6), cx - R * 0.9, cy - R * 0.9)
    ox = -swing * R * 0.55
    for i in range(10):
        r = R - i * (R / 12.5); lit = i < n_lit
        col = mix((74, 80, 94), (246, 198, 66), 0.92) if lit else (74 + (i % 2) * 10, 80 + (i % 2) * 10, 94 + (i % 2) * 10)
        cv.ell(cx + ox - r * sx, cy - r, cx + ox + r * sx, cy + r, col, OUT, 2.4)
        cv.ell(cx + ox - r * sx + 4, cy - r + 4, cx + ox + r * sx - 4, cy + r - 4, None, (255, 255, 255, 120 if lit else 36), 2)
    for k in range(12):
        a = k * math.pi / 6; bx = cx + ox + math.cos(a) * R * 0.93 * sx; by = cy + math.sin(a) * R * 0.93
        cv.ell(bx - 5, by - 5, bx + 5, by + 5, (30, 34, 44), (255, 255, 255, 60), 1.5)
    ang = t * 0.4
    for k in range(6):
        a = ang + k * math.pi / 3
        cv.ln([(cx + ox, cy), (cx + ox + math.cos(a) * R * 0.38 * sx, cy + math.sin(a) * R * 0.38)], (200, 204, 214), 9); cv.ell(cx + ox + math.cos(a) * R * 0.38 * sx - 9, cy + math.sin(a) * R * 0.38 - 9, cx + ox + math.cos(a) * R * 0.38 * sx + 9, cy + math.sin(a) * R * 0.38 + 9, (220, 224, 232), OUT, 1.6)
    cv.ell(cx + ox - R * 0.1 * sx, cy - R * 0.1, cx + ox + R * 0.1 * sx, cy + R * 0.1, (240, 220, 140), OUT, 2.4)

def sparks(cv, t, n=14, seed=3, cx=360, cy=700, rad=330):
    r = random.Random(seed)
    for i in range(n):
        a = r.uniform(0, 6.28); d = r.uniform(120, rad); ph = r.uniform(0, 6)
        k = 0.5 + 0.5 * math.sin(t * 3 + ph)
        if k > 0.35: star(cv, cx + math.cos(a) * d, cy + math.sin(a) * d * 0.9, 9 + 14 * k, (255, 255, 255), int(230 * k), t + ph)

def s1(cv, t, dur):
    bg(cv, (4, 6, 16), (18, 24, 48))
    for k in range(14):
        a = k * math.pi / 7 + t * 0.25
        cv.poly([(360, 700), (360 + math.cos(a - 0.07) * 900, 700 + math.sin(a - 0.07) * 900), (360 + math.cos(a + 0.07) * 900, 700 + math.sin(a + 0.07) * 900)], (255, 230, 160, 20))
    spr(cv, glow(430, (255, 220, 140), 150, 1.6), 360 - 430, 700 - 430)
    cv.ell(130, 890, 590, 1010, (0, 0, 0, 110)); cv.ell(150, 860, 570, 980, (84, 22, 50), OUT, 3); cv.ell(170, 850, 550, 950, (126, 34, 74)); cv.ell(210, 856, 420, 900, (255, 255, 255, 30))
    y = 690 + math.sin(t * 1.6) * 10; gem(cv, 360, y, 165 + math.sin(t * 2) * 4, BLUE, 0, 1.0, t)
    sparks(cv, t, 16, 3, 360, 700, 340)
    if t > 1.4:
        a = int(255 * eo((t - 1.4) / 0.5)); counter_plate(cv, '$ ' + f'{int(100_000_000 * eo((t - 1.4) / 3.5)):,}'.replace(',', '.'), 'VALOR ESTIMADO', 1100, GOLD, a)
    if t > cue(0, 'palabras'): vlabel(cv, 'SIN PALABRAS', 330, (255, 255, 255))
    return {'zoom': 1.0 + 0.05 * eio(t / dur), 'cy': 0.5}

def s2(cv, t, dur):
    bg(cv, (5, 9, 24), (26, 42, 74)); r = random.Random(2)
    for i in range(90): x, y = r.uniform(0, 720), r.uniform(0, 600); cv.ell(x, y, x + 2.4, y + 2.4, (255, 255, 255, int(r.uniform(80, 200))))
    spr(cv, glow(200, (200, 220, 255), 130, 1.8), 90 - 200, 230 - 200)
    cv.oy = 170 * (1 - eo(t / 3.5))
    skyline(cv, 960, 3, t, (12, 18, 32), n=22, hmin=140, hmax=420); skyline(cv, 1000, 8, t, (8, 12, 22), hmin=90, hmax=240)
    cv.poly([(60, 960), (84, 480), (96, 300), (108, 480), (132, 960)], (14, 22, 38), OUT, ) if False else cv.poly([(60, 960), (84, 480), (96, 300), (108, 480), (132, 960)], (14, 22, 38))
    cv.rr(190, 600, 540, 1000, 8, (28, 38, 60), OUT, 3.5); cv.rr(190, 600, 540, 612, 4, (255, 255, 255, 40))
    for wy in range(650, 960, 52):
        for wx in range(212, 520, 44): cv.rr(wx, wy, wx + 24, wy + 30, 3, (255, 214, 120) if (wx + wy) % 3 else (30, 40, 60), OUT, 1.5)
    cv.rr(240, 540, 490, 600, 10, (8, 10, 16), GOLD, 3.5); spr(cv, glow(190, GOLD, 80, 2), 365 - 190, 570 - 190); cv.tx(365, 570, 'DIAMOND CENTRE', 26, GOLD)
    cv.oy = 0
    if t > cue(1, 'amberes'): vlabel(cv, 'AMBERES · BÉLGICA', 330)
    td = cue(1, 'diamantes')
    for i in range(6):
        k = clamp((t - td - i * 0.4) / 3.0)
        if k > 0 and k < 1: gem(cv, 140 + i * 90, 560 - k * 360 + math.sin(t * 2 + i) * 14, 24, BLUE, 0, 0.5, t + i)
    tc = cue(1, 'centro')
    if t > tc: arrow(cv, 120, 760, 190, 760, GOLD, 8); chip(cv, 360, 440, 'CASI IMPOSIBLE DE ROBAR', back((t - cue(1, 'imposible', tc)) / 0.4) if t > cue(1, 'imposible', 99) else 0.01, (255, 120, 110))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.6}

def s3(cv, t, dur):
    bg(cv, (8, 12, 20), (30, 38, 54)); cx, cy = 360, 690
    spr(cv, glow(380, (120, 160, 220), 70, 2), cx - 380, cy - 380)
    n = int(clamp((t - 0.6) / max(dur - 3.2, 1)) * 10) + (1 if t > 0.6 else 0); n = min(n, 10)
    vault_door(cv, cx, cy, 310, n, t)
    cv.rr(40, 1100, 680, 1210, 22, (8, 12, 18, 230), GOLD, 3); cv.tx(360, 1138, f'{n} / 10 CAPAS DE SEGURIDAD', 30, GOLD)
    for k in range(10): cv.ell(100 + k * 56 - 9, 1182 - 9, 100 + k * 56 + 9, 1182 + 9, GOLD if k < n else (50, 56, 70), OUT, 1.5)
    cur = None
    for w, txt in (('combinación', 'CERRADURA CON COMBINACIÓN'), ('calor', 'DETECTOR DE CALOR'), ('movimiento', 'DETECTOR DE MOVIMIENTO'), ('luz', 'DETECTOR DE LUZ'), ('vigilancia', 'VIGILANCIA 24 H')):
        if t > cue(2, w): cur = txt
    if cur: vlabel(cv, cur, 330)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def s4(cv, t, dur):
    bg(cv, (10, 16, 30), (24, 36, 60))
    cv.rr(90, 430, 630, 1190, 8, (34, 46, 70), OUT, 4); cv.rr(90, 430, 630, 444, 4, (255, 255, 255, 40))
    cv.rr(90, 900, 630, 1190, 8, (14, 20, 32), OUT, 4); cv.ln([(90, 900), (630, 900)], (255, 255, 255, 80), 3); cv.ln([(90, 650), (630, 650)], (255, 255, 255, 60), 3)
    vault_door(cv, 500, 1050, 90, 10 if t > 4 else 4, t); cv.tx(250, 1050, 'BÓVEDA', 26, (200, 210, 225))
    cv.rr(120, 560, 320, 650, 4, (92, 62, 44), OUT, 3); cv.rr(110, 540, 330, 566, 4, (130, 90, 60), OUT, 3)                     # oficina
    cv.rr(150, 470, 300, 540, 6, (8, 12, 18, 230), GOLD, 3); cv.tx(225, 505, 'OFICINA', 24, GOLD)
    cv.rr(400, 470, 600, 640, 6, (60, 80, 110), OUT, 3); cv.tx(500, 560, 'ALQUILADA', 22, (255, 255, 255, 140))
    ta = cue(3, 'alquiló')
    if t > ta:
        k = appear(t, ta); cv.ell(360 - 28 * k, 540 - 28 * k, 360 + 28 * k, 540 + 28 * k, None, GOLD, 8); cv.ln([(360 + 26 * k, 540), (420 * 1 + 10 * k, 540)], GOLD, 8)
    x = 140 + ((t * 70) % 440)
    man2(cv, x, 890, 0.56, turn=0.62, t=t, walk=1.0, jack=(28, 32, 46), hatc=(40, 44, 60))
    if t > cue(3, 'notarbartolo'): vlabel(cv, 'LEONARDO NOTARBARTOLO', 330)
    tc = cue(3, 'comerciante')
    if t > tc: chip(cv, x, 720, 'COMERCIANTE', back((t - tc) / 0.4), (255, 255, 255))
    if t > cue(3, 'sospechas'): arrow(cv, 130, 840, 230, 840, (110, 230, 150), 7); arrow(cv, 560, 840, 470, 840, (110, 230, 150), 7)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s5(cv, t, dur):
    bg(cv, (6, 8, 14), (16, 20, 30)); r = random.Random(6)
    cv.ln([(120, 1000), (580, 430)], OUT, 56); cv.ln([(120, 1000), (580, 430)], (34, 36, 50), 48); cv.ln([(110, 990), (574, 424)], (255, 255, 255, 40), 10)
    cv.ln([(520, 500), (560, 452)], GOLD, 8); cv.ell(574 - 20, 424 - 20, 574 + 20, 424 + 20, (20, 20, 26), GOLD, 4)
    blink = 0.5 + 0.5 * math.sin(t * 8); spr(cv, glow(60, (255, 60, 60), int(160 + 80 * blink), 1.6), 574 - 60, 424 - 60)
    for (x, y, dx, dy) in ((60, 420, 1, 1), (660, 420, -1, 1), (60, 1100, 1, -1), (660, 1100, -1, -1)):
        cv.ln([(x, y), (x + dx * 60, y)], (255, 255, 255, 220), 5); cv.ln([(x, y), (x, y + dy * 60)], (255, 255, 255, 220), 5)
    cv.ell(100 - 0, 460 - 0, 100, 460, None) if False else None
    cv.ell(96, 446, 116, 466, (255, 50, 50, int(120 + 135 * blink))); cv.tx(160, 456, 'REC', 24, (255, 255, 255, 230), a='lm')
    vault_door(cv, 360, 760, 230, 10, t); cv.rr(80, 430 + (t * 220) % 650, 640, 436 + (t * 220) % 650, 2, (120, 255, 160, 90))
    vlabel(cv, 'CÁMARA ESCONDIDA EN UN BOLÍGRAFO', 330, (255, 255, 255), size=22)
    if t > cue(4, 'detalle'): vlabel(cv, 'CADA DETALLE', 1180)
    return {'zoom': 1.0 + 0.05 * eio(t / dur), 'cy': 0.5}

def s6(cv, t, dur):
    blueprint_bg(cv)
    cv.rr(40, 520, 250, 800, 4, None, (180, 226, 255, 200), 3); cv.tx(145, 660, 'ABANDONADO', 22, (180, 226, 255))
    cv.rr(290, 480, 690, 840, 4, None, (180, 226, 255, 230), 4); cv.tx(490, 520, 'CENTRO DE DIAMANTES', 20, (180, 226, 255))
    cv.rr(400, 900, 680, 1120, 4, None, (180, 226, 255, 200), 3); cv.tx(540, 1010, 'BÓVEDA', 28, GOLD)
    for k in range(3): cv.ln([(300 + k * 6, 480), (300 + k * 6, 840)], (180, 226, 255, 40), 2)
    path = [(250, 660), (290, 660), (330, 660), (330, 860), (540, 880), (540, 960)]
    fr = eio((t - 1.0) / max(dur - 3.5, 1)); partial(cv, path, fr, (255, 90, 90), 6)
    if 0 < fr < 1.0 or True:
        for i in range(5):
            f = clamp(fr * 1.05 - i * 0.05); L = [math.dist(path[j], path[j + 1]) for j in range(len(path) - 1)]; tot = sum(L); need = tot * f; px, py = path[0]
            for j, l in enumerate(L):
                if need <= l: px = path[j][0] + (path[j + 1][0] - path[j][0]) * need / l; py = path[j][1] + (path[j + 1][1] - path[j][1]) * need / l; break
                need -= l; px, py = path[j + 1]
            cv.ell(px - 9, py - 9, px + 9, py + 9, (255, 214, 120), OUT, 2)
    for i, ic in enumerate(('CALOR', 'MOVIMIENTO', 'LUZ')):
        k = clamp((t - 2.0 - i * 1.2) / 0.5)
        cv.rr(60 + i * 210, 1160, 240 + i * 210, 1220, 14, (8, 12, 18, 230), (110, 230, 150) if k > 0.9 else (180, 226, 255, 150), 3); cv.tx(150 + i * 210, 1190, ic + (' ✓' if k > 0.9 else ''), 20, (110, 230, 150) if k > 0.9 else (180, 226, 255))
    if t > cue(5, 'cinco'): vlabel(cv, '5 HOMBRES', 330)
    if t > cue(5, 'abandonado'): chip(cv, 360, 420, 'ENTRADA POR EL EDIFICIO CONTIGUO', back((t - cue(5, 'abandonado')) / 0.4), (255, 120, 110)) if False else None
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def s7(cv, t, dur):
    bg(cv, (8, 10, 18), (20, 26, 44))
    ts = cue(6, 'aparato'); fr = clamp((t - ts) / max(dur - ts - 1.2, 1)); n = int(fr * 108)
    plate(cv, 150, 250, 570, 330); cv.tx(360, 290, '15 – 16 FEBRERO 2003', 32, GOLD)
    for i in range(54):
        c, r = i % 6, i // 6; x = 96 + c * 90; y = 430 + r * 64; opened = (i * 2) < n
        cv.rr(x, y, x + 84, y + 56, 6, (60, 66, 80) if not opened else (10, 12, 18), OUT, 2)
        if opened: spr(cv, glow(46, (255, 226, 160), 120, 1.6), x + 42 - 46, y + 28 - 46); cv.rr(x + 8, y + 8, x + 76, y + 48, 4, None, (246, 198, 66, 160), 2)
        else: cv.ell(x + 36, y + 20, x + 48, y + 32, (200, 204, 214), OUT, 1.5)
    cv.rr(120, 1080, 600, 1170, 20, (8, 12, 18, 230), GOLD, 3); cv.tx(360, 1125, f'+{n} CAJAS ABIERTAS', 34, GOLD)
    ang = t * 5; cx2, cy2 = 620, 1230; cv.ell(cx2 - 28, cy2 - 28, cx2 + 28, cy2 + 28, (60, 66, 80), OUT, 3); cv.ln([(cx2, cy2), (cx2 + math.cos(ang) * 44, cy2 + math.sin(ang) * 44)], GOLD, 7)
    if t > cue(6, 'hecho'): vlabel(cv, 'APARATO HECHO A MANO', 1235, (255, 255, 255), size=20) if False else None
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def s8(cv, t, dur):
    bg(cv, (6, 8, 14), (22, 18, 28)); r = random.Random(4)
    for i in range(8):
        x = 70 + i * 82; cv.rr(x, 420, x + 70, 470, 6, (10, 12, 18), OUT, 2); cv.rr(x + 6, 426, x + 64, 440, 3, (255, 255, 255, 30))
    spr(cv, glow(330, (255, 214, 120), 70, 2), 360 - 330, 800 - 330)
    cols = [(150, 225, 255), (255, 110, 130), (120, 230, 170), (255, 210, 100), (190, 150, 255)]
    t0 = cue(7, 'diamantes', 1.0)
    for i in range(26):
        gx = 120 + (i * 97) % 480 + r.uniform(-20, 20); gy = 900 - (i % 6) * 50 - r.uniform(0, 30); k = clamp((t - t0 - i * 0.13) / 0.5)
        if k > 0: gem(cv, gx, gy - (1 - eo(k)) * 500, 28 + (i % 4) * 7, cols[i % 5], 0, 0.5 if k > 0.9 else 0, t + i)
    for i in range(4):
        k = clamp((t - cue(7, 'oro', 3.0) - i * 0.3) / 0.4)
        if k > 0: cv.poly([(190 + i * 90, 1010), (270 + i * 90, 1010), (258 + i * 90, 970 - (1 - eo(k)) * 300), (202 + i * 90, 970 - (1 - eo(k)) * 300)], (246, 198, 66), OUT, ) if False else cv.poly([(190 + i * 90, 1010), (270 + i * 90, 1010), (258 + i * 90, 970 - (1 - eo(k)) * 300), (202 + i * 90, 970 - (1 - eo(k)) * 300)], (246, 198, 66))
    tc = cue(7, 'calcula')
    if t > tc: counter_plate(cv, '≈ $ 100.000.000', 'SE CALCULA', 1130, GOLD, int(255 * eo((t - tc) / 0.5)))
    if t > cue(7, 'varían'): vlabel(cv, 'LAS CIFRAS VARÍAN SEGÚN LA FUENTE', 330, (255, 255, 255), size=20)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s9(cv, t, dur):
    bg(cv, (3, 6, 14), (14, 22, 30)); r = random.Random(9)
    for x, b, h2 in ((20, 700, 300), (90, 760, 340), (640, 720, 320), (700, 780, 360), (560, 690, 250), (150, 690, 230)): pine(cv.d, x, b, h2, (4, 12, 14))
    cv.poly([(330, 640), (390, 640), (700, 1280), (20, 1280)], (36, 40, 48)); cv.poly([(330, 640), (390, 640), (700, 1280), (640, 1280)], (255, 255, 255, 10))
    off = (t * 260) % 160
    for k in range(-1, 8):
        y = 700 + k * 160 + off; w = 3 + (y - 640) * 0.016
        if y > 650: cv.rr(360 - w, y, 360 + w, y + 60 + (y - 640) * 0.1, 1, (240, 230, 160, 200), None)
    for i in range(3):
        pr = ((t * 0.55 + i * 0.37) % 1); y = 640 + pr ** 1.6 * 640; x = 360 + (60 + pr * 140) * (1 if i % 2 else -1) * 0.9
        spr(cv, glow(26 + pr * 60, (255, 240, 190), 230, 1.5), x - (26 + pr * 60), y - (26 + pr * 60))
    cv.rr(70, 540, 200, 600, 6, (20, 100, 60), (255, 255, 255), 3); cv.tx(135, 570, 'E19', 30, (255, 255, 255))
    tp = cue(8, 'basura')
    for i, (bx, by, s) in enumerate(((520, 1010, 1.0), (590, 1050, 0.85), (470, 1060, 0.8))):
        k = appear(t, tp - 1.5 + i * 0.3, 0.5)
        if k > 0:
            cv.ell(bx - 50 * s * k, by - 44 * s * k, bx + 50 * s * k, by + 40 * s * k, (14, 14, 18), (90, 90, 100), 2.5); cv.ell(bx - 30 * s * k, by - 36 * s * k, bx - 6 * s * k, by - 12 * s * k, (255, 255, 255, 40))
            cv.poly([(bx - 10 * s, by - 44 * s * k), (bx + 10 * s, by - 44 * s * k), (bx, by - 66 * s * k)], (14, 14, 18))
    tpol = cue(8, 'policía')
    if t > tpol - 0.5:
        a = clamp((t - tpol + 0.5) / 0.6); cv.poly([(120, 1280), (520, 1010), (600, 1090)], (200, 220, 255, int(70 * a))); spr(cv, glow(110, (200, 225, 255), int(150 * a), 1.6), 520 - 110, 1030 - 110)
        mx, my = 500 + math.sin(t * 2) * 20, 880; cv.ell(mx - 80, my - 80, mx + 80, my + 80, (150, 200, 255, 28), (230, 238, 255), 8); cv.ln([(mx + 56, my + 56), (mx + 130, my + 130)], (230, 238, 255), 14)
    if t > cue(8, 'error'): vlabel(cv, 'EL ERROR', 330, (255, 120, 110))
    if t > cue(8, 'autopista'): vlabel(cv, 'CERCA DE UNA AUTOPISTA', 410, (255, 255, 255), size=20)
    return {'zoom': 1.0 + 0.05 * eio(t / dur), 'cy': 0.6}

def s10(cv, t, dur):
    bg(cv, (8, 10, 20), (22, 28, 46))
    td = cue(9, 'detenidos'); tj = cue(9, 'diez'); tn = cue(9, 'casi')
    for i in range(5):
        x = 100 + i * 130; free = (i == 2)
        person(cv, x, 840, 1.15, (36, 44, 66) if not free else (70, 78, 100), t, 0, hat=free)
        if t > td + i * 0.25 and not free:
            k = appear(t, td + i * 0.25)
            for j in range(5): cv.ln([(x - 34 + j * 17, 690), (x - 34 + j * 17, 850)], (200, 204, 214, int(230 * min(k, 1))), 5)
        if free and t > td + 1.2: cv.tx(x, 640, '?', 60, (255, 255, 255, 220))
    if t > td: vlabel(cv, '4 DE 5 DETENIDOS', 330)
    if t > tj: stamp(cv, '10 AÑOS', 360, 1010, 64, (236, 60, 54), -6, max(back((t - tj) / 0.4), 0.01))
    if t > tn:
        a = eo((t - tn) / 0.5); cv.tx(360, 1130, 'BOTÍN RECUPERADO', 26, (186, 200, 206, int(255 * a))); mini_bar(cv, 110, 1160, 610, 1196, 0.05 * eo((t - tn) / 1.2) if True else 0, (110, 230, 150)); cv.tx(360, 1230, 'CASI NADA', 28, GOLD + (int(255 * a),))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def s11(cv, t, dur):
    bg(cv, (4, 6, 16), (18, 24, 48))
    sw = eio(clamp(t / 2.4)); out = eio(clamp((t - 2.0) / 2.6))
    vault_door(cv, 360, 700, 300 * (1 - out * 0.15), 10, t, swing=sw)
    if out > 0:
        for k in range(14):
            a = k * math.pi / 7 + t * 0.25; cv.poly([(360, 700), (360 + math.cos(a - 0.07) * 900, 700 + math.sin(a - 0.07) * 900), (360 + math.cos(a + 0.07) * 900, 700 + math.sin(a + 0.07) * 900)], (255, 230, 160, int(20 * out)))
        spr(cv, glow(430, (255, 220, 140), int(150 * out), 1.6), 360 - 430, 700 - 430)
    if out > 0.4:
        a = int(255 * clamp((out - 0.4) / 0.6)); cv.ell(130, 890, 590, 1010, (0, 0, 0, int(110 * (a / 255)))); cv.ell(150, 860, 570, 980, (84, 22, 50, a)); cv.ell(170, 850, 550, 950, (126, 34, 74, a))
    if out > 0.2:
        y = 690 + math.sin(t * 1.6) * 10 * out; gem(cv, 360, lerp(900, y, out), 165 * clamp(out * 1.3), BLUE, 0, 1.0, t)
    return {'zoom': 1.0, 'cy': 0.5}

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
