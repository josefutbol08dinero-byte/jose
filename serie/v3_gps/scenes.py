from common import *

KEYS = {'satélites', 'veinte', 'mil', 'luz', 'trilateración', 'cuatro', 'nanosegundo', 'treinta', 'centímetros', 'exteriores', 'wifi', 'antenas', 'google', 'maps', 'puntito', 'azul', 'teléfono', 'precisión', 'gps', 'hora'}
CY = (90, 230, 255); BLUEDOT = (66, 133, 244)

def earth(cv, cx, cy, r, t=0.0):
    spr(cv, glow(r * 1.25, (90, 170, 255), 90, 1.6), cx - r * 1.25, cy - r * 1.25)
    cv.ell(cx - r, cy - r, cx + r, cy + r, (24, 78, 150), OUT, 5)
    cv.ell(cx - r * 0.96, cy - r * 0.96, cx + r * 0.96, cy + r * 0.96, (36, 112, 190))
    rr = random.Random(5)
    for i in range(6):
        a = rr.uniform(0, 6.28) + t * 0.05; d = rr.uniform(0, r * 0.7); x = cx + math.cos(a) * d; y = cy + math.sin(a) * d
        cv.ell(x - r * 0.2, y - r * 0.12, x + r * 0.2, y + r * 0.12, (70, 160, 90, 230))
    cv.ell(cx - r * 0.6, cy - r * 0.8, cx - r * 0.1, cy - r * 0.45, (255, 255, 255, 40))

def sat(cv, x, y, s=1.0, rot=0.0, signal=0.0, t=0.0):
    cv.ln([(x - 56 * s, y), (x + 56 * s, y)], OUT, 22 * s); cv.rr(x - 62 * s, y - 14 * s, x - 18 * s, y + 14 * s, 3, (50, 100, 200), OUT, 2.5); cv.rr(x + 18 * s, y - 14 * s, x + 62 * s, y + 14 * s, 3, (50, 100, 200), OUT, 2.5)
    for k in range(3): cv.ln([(x - 56 * s + k * 14 * s, y - 12 * s), (x - 56 * s + k * 14 * s, y + 12 * s)], (255, 255, 255, 90), 2); cv.ln([(x + 22 * s + k * 14 * s, y - 12 * s), (x + 22 * s + k * 14 * s, y + 12 * s)], (255, 255, 255, 90), 2)
    cv.rr(x - 16 * s, y - 18 * s, x + 16 * s, y + 18 * s, 4, (220, 224, 232), OUT, 2.5); cv.rr(x - 8 * s, y - 8 * s, x + 8 * s, y + 8 * s, 2, GOLD, None)
    if signal > 0: spr(cv, glow(26 * s, CY, int(160 * signal), 1.6), x - 26 * s, y + 8 * s)

def phone(cv, x, y, s=1.0, screen=(20, 30, 50)):
    cv.rr(x - 50 * s, y - 92 * s, x + 50 * s, y + 92 * s, 14 * s, (14, 16, 22), (200, 206, 220), 3)
    cv.rr(x - 43 * s, y - 80 * s, x + 43 * s, y + 80 * s, 8 * s, screen, None)

def dot(cv, x, y, r=14, t=0.0):
    k = (t * 0.9) % 1; spr(cv, glow(r * 3.0, BLUEDOT, int(110 * (1 - k)), 1.6), x - r * 3, y - r * 3)
    cv.ell(x - r, y - r, x + r, y + r, (255, 255, 255), None); cv.ell(x - r * 0.72, y - r * 0.72, x + r * 0.72, y + r * 0.72, BLUEDOT)

def pulses(cv, x0, y0, x1, y1, t, col=CY, n=5, sp=0.5):
    cv.ln([(x0, y0), (x1, y1)], col + (40,), 3)
    for i in range(n):
        f = (t * sp + i / n) % 1; x = lerp(x0, x1, f); y = lerp(y0, y1, f); spr(cv, glow(14, col, 230, 1.5), x - 14, y - 14)

def s1(cv, t, dur):
    bg(cv, (6, 12, 30), (14, 40, 84))
    r = random.Random(1)
    for i in range(90): x, y = r.uniform(0, 720), r.uniform(0, 1280); cv.ell(x, y, x + 2.2, y + 2.2, (255, 255, 255, int(r.uniform(60, 180))))
    ph = clamp(t / 1.2); phone(cv, 360, 780 + 60 * (1 - eo(ph)), 2.0)
    cv.rr(272, 640, 448, 760, 6, (30, 70, 110), None)
    for gx in range(272, 449, 44): cv.ln([(gx, 640), (gx, 760)], (255, 255, 255, 40), 2)
    for gy in range(640, 761, 40): cv.ln([(272, gy), (448, gy)], (255, 255, 255, 40), 2)
    dot(cv, 360, 740, 18, t)
    if t > 1.2: [pulses(cv, 360, 740, 360 + (i - 1) * 260, 380, t - i * 0.2, CY, 3) for i in range(3)]
    if t > cue(0, 'precisión'): vlabel(cv, 'PRECISIÓN SORPRENDENTE', 330)
    return {'zoom': 1.0 + 0.05 * eio(t / dur), 'cy': 0.55}

def s2(cv, t, dur):
    bg(cv, (2, 6, 20), (6, 18, 50))
    r = random.Random(2)
    for i in range(120): x, y = r.uniform(0, 720), r.uniform(0, 1280); cv.ell(x, y, x + 2, y + 2, (255, 255, 255, int(r.uniform(50, 190))))
    oy = 300 * (1 - eo(t / 2.5)); earth(cv, 360, 1330 + oy, 520, t)
    cv.ell(360 - 640, 1330 + oy - 640, 360 + 640, 1330 + oy + 640, None, (255, 255, 255, 60), 3)
    for i, a in enumerate((-0.9, -0.45, 0.0, 0.45, 0.9)):
        ang = -1.57 + a + t * 0.05; x = 360 + math.cos(ang) * 640; y = 1330 + oy + math.sin(ang) * 640
        if 40 < x < 680 and y < 1100: sat(cv, x, y, 0.9, ang, 0.5 + 0.5 * math.sin(t * 3 + i), t)
    phone(cv, 360, 1080 + oy * 0.3, 0.7)
    if t > cue(1, 'veinte'): arrow(cv, 640, 1040, 640, 480, GOLD, 6); vlabel(cv, '≈ 20.000 KM DE ALTURA', 330)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s3(cv, t, dur):
    bg(cv, (4, 10, 28), (10, 30, 70))
    sat(cv, 360, 440, 1.5, 0, 1.0, t); phone(cv, 360, 1010, 1.4)
    tl = cue(2, 'escucha', 4.0); tn = cue(2, 'nada', 2.0)
    if t < tl: arrow(cv, 360, 960, 360, 840, (236, 60, 54), 8); cv.tx(360, 880, '✕', 70, (236, 60, 54)); cv.tx(500, 900, 'NO ENVÍA', 26, (236, 60, 54))
    else:
        pulses(cv, 360, 500, 360, 930, t, CY, 6, 0.55); vlabel(cv, 'SOLO ESCUCHA', 330, CY)
    th = cue(2, 'hora', 6)
    if t > th:
        k = appear(t, th); cv.rr(150, 620, 570, 740, 20, (8, 12, 18, 230), GOLD, 3); cv.tx(360, 660, 'HORA EXACTA DE SALIDA', 22, GOLD); cv.tx(360, 704, '12:00:00.000000', 40, (255, 255, 255))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s4(cv, t, dur):
    bg(cv, (4, 10, 28), (10, 30, 70))
    sat(cv, 150, 380, 1.1, 0, 0.8, t); phone(cv, 570, 1000, 1.2)
    f = (t * 0.28) % 1; x = lerp(150, 570, f); y = lerp(380, 920, f); spr(cv, glow(24, CY, 230, 1.5), x - 24, y - 24)
    cv.ln([(150, 380), (570, 920)], CY + (60,), 4)
    cv.rr(60, 560, 340, 700, 18, (8, 12, 18, 230), GOLD, 3); cv.tx(200, 600, 'SALIDA', 22, GOLD); cv.tx(200, 650, '12:00:00.0000', 30, (255, 255, 255))
    ta = cue(3, 'llegada', 4)
    if t > ta: cv.rr(380, 700, 660, 840, 18, (8, 12, 18, 230), CY, 3); cv.tx(520, 740, 'LLEGADA', 22, CY); cv.tx(520, 790, '12:00:00.0670', 30, (255, 255, 255))
    tl = cue(3, 'luz', 6)
    if t > tl: vlabel(cv, 'VELOCIDAD DE LA LUZ', 330, GOLD); chip(cv, 360, 1170, 'DISTANCIA = TIEMPO × VELOCIDAD DE LA LUZ', back((t - tl) / 0.4), GOLD)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s5(cv, t, dur):
    bg(cv, (4, 10, 28), (10, 30, 70))
    t1 = cue(4, 'esfera', 1.0); t2 = cue(4, 'círculo', 3.5); t3 = cue(4, 'tres', 6.0); tt = cue(4, 'trilateración', 9.0)
    S = [(150, 420), (570, 420), (360, 1000)]; P = (360, 700)
    dist = [math.dist(s, P) for s in S]
    for i, s in enumerate(S):
        if t > (t1, t2, t3)[i] - 0.8:
            sat(cv, s[0], s[1] - 60 if i < 2 else s[1] + 90, 0.75, 0, 1, t)
    n = (1 if t > t1 else 0) + (1 if t > t2 else 0) + (1 if t > t3 else 0)
    for i in range(n):
        k = clamp((t - (t1, t2, t3)[i]) / 0.9)
        cv.ell(S[i][0] - dist[i] * k, S[i][1] - dist[i] * k, S[i][0] + dist[i] * k, S[i][1] + dist[i] * k, CY + (22,), CY + (230,), 5)
    if n >= 3 and t > t3 + 0.8: dot(cv, P[0], P[1], 16, t); vlabel(cv, 'TRILATERACIÓN', 330) if t > tt - 0.5 else vlabel(cv, 'POSICIÓN CASI EXACTA', 330)
    elif n == 2: vlabel(cv, 'UN CÍRCULO', 330, CY)
    elif n == 1: vlabel(cv, 'UNA ESFERA', 330, CY)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s6(cv, t, dur):
    bg(cv, (4, 10, 28), (10, 30, 70))
    tq = cue(5, 'cuatro', 0.8); tr = cue(5, 'reloj', 3.0); tc = cue(5, 'corregir', 8.0)
    for i, (x, y) in enumerate(((120, 420), (600, 420), (120, 760), (600, 760))):
        k = appear(t, 0.3 + i * 0.35)
        if k > 0: sat(cv, x, y, 0.7 * min(k, 1.0), 0, 1 if i < 3 or t > tc else 0.2, t)
    phone(cv, 360, 590, 1.0)
    cv.rr(260, 880, 460, 960, 16, (8, 12, 18, 230), (236, 60, 54) if t < tc else (110, 230, 150), 3)
    cv.tx(360, 920, '⏱ 12:00:00.4' if t < tc else '⏱ 12:00:00.0 ✓', 28, (236, 60, 54) if t < tc else (110, 230, 150))
    if t > tr: vlabel(cv, 'RELOJ DESAJUSTADO', 330, (255, 130, 130)) if t < tc else vlabel(cv, '4.º SATÉLITE CORRIGE EL TIEMPO', 330, (110, 230, 150))
    else: vlabel(cv, '¿POR QUÉ CUATRO SATÉLITES?', 330)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s7(cv, t, dur):
    bg(cv, (6, 12, 30), (16, 36, 76))
    tn = cue(6, 'nanosegundo', 1.5); tm = cue(6, 'milmillonésima', 4.0); t30 = cue(6, 'treinta', 6.5)
    cv.ell(200, 400, 520, 720, None, CY + (60,), 3)
    cv.tx(360, 560, '1 ns', 110 if t > tn else 70, CY, sh=(0, 0, 0, 160))
    if t > tm: cv.tx(360, 650, '= 0,000000001 s', 32, (255, 255, 255, 220))
    if t > t30 - 0.3:
        k = eo((t - t30 + 0.3) / 0.9); cv.rr(110, 840, 610, 900, 8, (240, 220, 140), OUT, 3)
        for i in range(11): cv.ln([(110 + i * 50, 840), (110 + i * 50, 862 if i % 5 else 880)], (60, 50, 20), 3)
        cv.ln([(110, 790), (110 + 500 * k * 0.6, 790)], GOLD, 10); cv.tx(360, 790 - 50, '≈ 30 CM DE ERROR', 40, GOLD, sh=(0, 0, 0, 160))
        dot(cv, 110, 960, 14, t); dot(cv, 110 + 300 * k, 1000, 14, t)
        cv.ln([(110, 1060), (110 + 300 * k, 1060)], (255, 255, 255, 120), 4)
    vlabel(cv, 'CADA NANOSEGUNDO CUENTA', 330)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s8(cv, t, dur):
    bg(cv, (6, 14, 24), (18, 44, 60))
    skyline(cv, 960, 7, t, (10, 22, 34), hmin=120, hmax=360)
    cv.rr(150, 800, 570, 1000, 6, (60, 100, 130), OUT, 3)
    cv.ell(60, 880, 140, 960, (110, 230, 150, 60), (110, 230, 150), 4)
    tk = cue(7, 'diez', 3.0)
    P = (360, 720)
    ra = lerp(220, 70, eo((t - 0.6) / 2.0)); cv.ell(P[0] - ra, P[1] - ra, P[0] + ra, P[1] + ra, BLUEDOT + (40,), BLUEDOT + (220,), 4)
    dot(cv, P[0], P[1], 16, t)
    vlabel(cv, 'EXTERIORES: 1 A 10 METROS', 330, (110, 230, 150))
    if t > tk - 0.6: cv.tx(360, 1100, '1 – 10 m', 60, (110, 230, 150), sh=(0, 0, 0, 160))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s9(cv, t, dur):
    bg(cv, (8, 12, 22), (20, 28, 44))
    cv.rr(90, 520, 630, 1160, 8, (34, 46, 70), OUT, 4)
    for wy in range(560, 1100, 110): cv.ln([(90, wy), (630, wy)], (255, 255, 255, 40), 3)
    sat(cv, 160, 300, 0.7, 0, 0.3, t)
    for k in range(5):
        f = (t * 0.4 + k * 0.2) % 1; cv.ln([(160, 330 + f * 190), (160 + 40 * f, 360 + f * 190)], CY + (int(160 * (1 - f)),), 4)
    cv.tx(160, 520, '✕', 50, (236, 60, 54));
    ta = cue(8, 'antenas', 4.0); tw = cue(8, 'wifi', 6.0)
    if t > ta - 0.4:
        k = appear(t, ta - 0.4); cv.rr(560, 360, 590, 520, 3, (200, 206, 220), OUT, 2.5); cv.poly([(545, 360), (575, 310), (605, 360)], (200, 206, 220))
        for j in range(3): cv.ell(575 - 30 - j * 26, 330 - 30 - j * 26, 575 + 30 + j * 26, 330 + 30 + j * 26, None, GOLD + (int(220 * (1 - j * 0.28)),), 3)
        pulses(cv, 575, 430, 400, 860, t, GOLD, 4, 0.4)
    if t > tw - 0.4:
        for j in range(3): cv.ell(180 - 14 - j * 24, 990 - 14 - j * 24, 180 + 14 + j * 24, 990 + 14 + j * 24, None, (110, 230, 150, int(230 * (1 - j * 0.3))), 3)
        cv.ell(172, 982, 188, 998, (110, 230, 150)); pulses(cv, 190, 980, 340, 880, t, (110, 230, 150), 3, 0.4)
    phone(cv, 360, 850, 0.8); dot(cv, 360, 860, 12, t)
    vlabel(cv, 'DENTRO: GPS DÉBIL', 330, (255, 160, 120)) if t < ta else vlabel(cv, 'ANTENAS + WIFI AYUDAN', 330, GOLD)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s10(cv, t, dur):
    bg(cv, (6, 12, 30), (14, 36, 80))
    ph = (t * 0.2)
    src = [('SATÉLITES', CY, (120, 330)), ('ANTENAS', GOLD, (600, 330)), ('WIFI', (110, 230, 150), (120, 800)), ('DATOS ANÓNIMOS', (255, 160, 220), (600, 800))]
    for i, (lab, col, (x, y)) in enumerate(src):
        k = appear(t, 0.5 + i * 0.5)
        if k > 0:
            cv.ell(x - 70 * min(k, 1), y - 70 * min(k, 1), x + 70 * min(k, 1), y + 70 * min(k, 1), (8, 12, 18, 235), col, 4); cv.tx(x, y, lab, 18, col)
            pulses(cv, x, y, 360, 560 if y < 500 else 640, t + i, col, 3, 0.35)
    cv.rr(220, 520, 500, 700, 24, (8, 12, 18, 240), (66, 133, 244), 4); cv.tx(360, 560, 'COMBINA', 24, (255, 255, 255)); cv.tx(360, 610, 'FUENTES', 40, (66, 133, 244))
    tm = cue(9, 'Google', 1.0)
    if t > tm: vlabel(cv, 'GOOGLE MAPS', 330, (66, 133, 244))
    if t > cue(9, 'explican', 6.0): chip(cv, 360, 1100, 'NO DETALLAN CÓMO LO HACEN', back((t - cue(9, 'explican', 6.0)) / 0.4), (255, 255, 255))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s11(cv, t, dur):
    bg(cv, (6, 12, 30), (14, 40, 84))
    r = random.Random(1)
    for i in range(90): x, y = r.uniform(0, 720), r.uniform(0, 1280); cv.ell(x, y, x + 2.2, y + 2.2, (255, 255, 255, int(r.uniform(60, 180))))
    out = 1 - eio(clamp((t - dur + 2.0) / 2.0)) if False else 1.0
    phone(cv, 360, 780, 2.0)
    cv.rr(272, 640, 448, 760, 6, (30, 70, 110), None)
    for gx in range(272, 449, 44): cv.ln([(gx, 640), (gx, 760)], (255, 255, 255, 40), 2)
    for gy in range(640, 761, 40): cv.ln([(272, gy), (448, gy)], (255, 255, 255, 40), 2)
    dot(cv, 360, 740, 18, t)
    for i in range(3): pulses(cv, 360, 740, 360 + (i - 1) * 260, 380, t - i * 0.2, CY, 3)
    tp = cue(10, 'puntito', 1.0)
    if t > tp - 0.3: vlabel(cv, 'EL PUNTITO AZUL', 330, (66, 133, 244))
    return {'zoom': 1.0, 'cy': 0.55}

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
