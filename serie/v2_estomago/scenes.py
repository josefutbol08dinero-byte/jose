from common import *

KEYS = {'ácido', 'clorhídrico', 'destruye', 'moco', 'bicarbonato', 'enzimas', 'inactivas', 'seguro', 'renueva', 'aspirina', 'úlcera', 'bacteria', 'nobel', 'helicobacter', 'pylori', 'defensa', 'diez', 'ph', 'estómago'}
ACID = (190, 255, 90); PINK = (232, 120, 130); MUC = (150, 230, 255)

def stomach_pts(cx, cy, s):
    P = [(-60, -230), (-20, -250), (10, -200), (40, -120), (120, -90), (190, -20), (200, 70), (150, 150), (60, 190), (-40, 170), (-110, 110), (-130, 20), (-110, -60), (-80, -130)]
    return [(cx + x * s, cy + y * s) for x, y in P]

def stomach(cv, cx, cy, s, fill=PINK, acid=0.0, t=0.0):
    pts = stomach_pts(cx, cy, s)
    cv.poly([(x + 8, y + 12) for x, y in pts], (0, 0, 0, 90))
    cv.poly(pts, shade(fill, 0.8)); cv.ln(pts + [pts[0]], OUT, 5)
    inner = [(cx + (x - cx) * 0.86 + 0, cy + (y - cy) * 0.86) for x, y in pts]
    cv.poly(inner, shade(fill, 1.12))
    if acid > 0:
        r = random.Random(1)
        cv.poly([(cx + (x - cx) * 0.8, cy + (y - cy) * 0.8) for x, y in pts], ACID + (int(55 * acid),))
        for i in range(16):
            bx = cx + r.uniform(-100, 140) * s; by = cy + r.uniform(-60, 130) * s - ((t * 30 + i * 17) % 60) * acid; rr = r.uniform(5, 12)
            cv.ell(bx - rr, by - rr, bx + rr, by + rr, (240, 255, 190, int(150 * acid)), (255, 255, 255, 120), 1.5)
    cv.ell(cx - 90 * s, cy - 150 * s, cx - 20 * s, cy - 90 * s, (255, 255, 255, 36))

def tissue(cv, y0, y1, mucus=1.0, bicarb=1.0, acid_y=None, t=0.0, x0=40, x1=680):
    """Corte de la pared: ácido / moco / bicarbonato / células."""
    cv.rr(x0, y0, x1, y1, 10, (20, 22, 30), OUT, 4)
    h = y1 - y0
    cv.rr(x0 + 4, y0 + 4, x1 - 4, y0 + h * 0.34, 6, ACID + (70,), None)
    ym = y0 + h * 0.34; ymb = y0 + h * 0.34 + h * 0.2 * mucus; yb = ymb + h * 0.12 * bicarb
    if mucus > 0: cv.rr(x0 + 4, ym, x1 - 4, ymb, 0, MUC + (150,), None); cv.ln([(x0 + 4, ym), (x1 - 4, ym)], (255, 255, 255, 130), 3)
    if bicarb > 0: cv.rr(x0 + 4, ymb, x1 - 4, yb, 0, (255, 255, 255, 120), None)
    for k in range(9):
        cx = x0 + 44 + k * 68; cv.ell(cx - 32, yb + 6, cx + 32, y1 - 8, (232, 120, 130), OUT, 2.5); cv.ell(cx - 10, yb + (y1 - yb) * 0.4, cx + 10, yb + (y1 - yb) * 0.7, (150, 60, 90))
    return ym, ymb, yb

def drop(cv, x, y, r, col=ACID):
    cv.poly([(x, y - r * 1.7), (x - r, y), (x + r, y)], col + (230,)); cv.ell(x - r, y - r, x + r, y + r, col + (230,)); cv.ell(x - r * 0.5, y - r * 0.4, x - r * 0.1, y, (255, 255, 255, 140))

def s1(cv, t, dur):
    bg(cv, (30, 8, 22), (70, 22, 44))
    spr(cv, glow(420, (255, 140, 160), 80, 2), 360 - 420, 680 - 420)
    k = 1.0 + 0.03 * math.sin(t * 3); stomach(cv, 330, 720, 1.75 * k, PINK, eo(t / 2.0), t)
    for i in range(7):
        a = (t * 0.6 + i * 0.9); x = 360 + math.sin(a) * 230; y = 560 + ((t * 80 + i * 140) % 520)
        drop(cv, x, y, 12)
    if t > cue(0, 'ácido'): vlabel(cv, 'ÁCIDO', 330, ACID)
    if t > cue(0, 'destruye'): vlabel(cv, '¿POR QUÉ NO TE DESTRUYE?', 330, (255, 130, 130));
    return {'zoom': 1.0 + 0.05 * eio(t / dur), 'cy': 0.55}

def s2(cv, t, dur):
    bg(cv, (14, 18, 26), (26, 36, 52))
    cv.rr(60, 420, 660, 520, 18, (8, 12, 18, 235), GOLD, 3); cv.tx(360, 470, 'ESCALA DE pH', 30, GOLD)
    for i in range(15):
        c = [(236, 60, 54), (246, 120, 60), (246, 190, 60), (220, 230, 70), (120, 220, 90), (60, 200, 160), (60, 160, 220), (90, 100, 230), (130, 80, 220)][min(i // 2, 8)]
        cv.rr(60 + i * 40, 560, 60 + i * 40 + 38, 620, 4, c, OUT, 1.5)
        cv.tx(79 + i * 40, 590, str(i), 20, (10, 10, 14))
    tl = cue(1, 'limón'); ta = cue(1, 'ácido', 0.5)
    ph = lerp(7, 1.5, eo((t - 0.4) / 2.2)) if t < tl else 2.0
    x = 60 + ph * 40 + 19; arrow(cv, x, 700, x, 640, ACID, 8); cv.tx(x, 730, 'ESTÓMAGO', 24, ACID)
    cv.tx(360, 810, f'pH {ph:.1f}', 64, ACID, sh=(0, 0, 0, 160))
    if t > cue(1, 'diez'):
        k = appear(t, cue(1, 'diez')); cv.ell(110, 900, 330, 1120, (250, 224, 80), OUT, 5); cv.ell(150, 940, 290, 1080, (255, 244, 160)); cv.tx(220, 1010, 'LIMÓN', 30, (60, 50, 10))
        for j in range(5): cv.ln([(220, 1010), (220 + math.cos(j * 1.256) * 95, 1010 + math.sin(j * 1.256) * 95)], (255, 255, 255, 120), 3)
        cv.tx(480, 960, 'pH 2', 40, (250, 224, 80)); cv.tx(480, 1010, '≈ 10× MENOS ÁCIDO', 24, (255, 255, 255)); cv.tx(480, 1050, 'QUE EL ESTÓMAGO', 24, ACID)
    if t > cue(1, 'clorhídrico'): vlabel(cv, 'ÁCIDO CLORHÍDRICO (HCl)', 330, ACID)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def s3(cv, t, dur):
    bg(cv, (30, 8, 22), (60, 20, 40))
    stomach(cv, 330, 740, 1.65, PINK, 0.9, t)
    a = eo((t - 1.0) / 0.5)
    for i, (x, y) in enumerate(((170, 600), (560, 780), (200, 900))):
        k = clamp((t - 1.0 - i * 0.7) / 0.5)
        if k > 0: cv.tx(x, y, '?', int(120 * k), (255, 255, 255, int(200 * k)), sh=(0, 0, 0, 150))
    tv = cue(2, 'varias'); n = 0
    for j, w in enumerate(('una', 'varias')):
        pass
    if t > tv:
        for i in range(3):
            k = appear(t, tv + 0.4 + i * 0.5); cv.ell(360 - 260 + 0, 740 - 0, 0, 0, None) if False else None
            if k > 0:
                a2 = i * 2.094 - 1.57; sx, sy = 360 + math.cos(a2) * 290, 740 + math.sin(a2) * 330 * 0.9
                cv.ell(sx - 32 * k, sy - 32 * k, sx + 32 * k, sy + 32 * k, (8, 12, 18, 235), GOLD, 3.5); cv.tx(sx, sy, str(i + 1), int(36 * k), GOLD)
        vlabel(cv, '3 DEFENSAS A LA VEZ', 330)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s4(cv, t, dur):
    bg(cv, (14, 18, 26), (26, 36, 52))
    tm = cue(3, 'moco'); n = appear(t, tm)
    ym, ymb, yb = tissue(cv, 500, 1000, mucus=min(max(n, 0), 1), bicarb=0, t=t)
    for i in range(10):
        pr = ((t * 0.22 + i * 0.1) % 1); x = 90 + (i * 61) % 540; y = 520 + pr * (ymb - 520 if ymb > ym + 5 else ym - 520)
        if y > ym - 4 and ymb > ym + 8: y = ym + (ymb - ym) * ((pr * 0.4) % 1)
        drop(cv, x, min(y, ymb - 4 if ymb > ym + 8 else ym - 8), 9)
    if t > tm: vlabel(cv, '1 · CAPA DE MOCO', 330, MUC); cv.tx(360, 460, 'ÁCIDO', 26, ACID); cv.tx(360, 1050, 'CÉLULAS DE LA PARED', 24, PINK)
    if t > cue(3, 'lentamente'): chip(cv, 360, 1130, 'EL ÁCIDO LLEGA MUY LENTO', back((t - cue(3, 'lentamente')) / 0.4), MUC)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s5(cv, t, dur):
    bg(cv, (14, 18, 26), (26, 36, 52))
    tb = cue(4, 'bicarbonato', 0.5); b = appear(t, tb)
    ym, ymb, yb = tissue(cv, 500, 1000, mucus=1.0, bicarb=min(max(b, 0), 1), t=t)
    tn = cue(4, 'neutraliza')
    for i in range(8):
        pr = ((t * 0.3 + i * 0.13) % 1); x = 90 + (i * 77) % 540; y = 520 + pr * (yb - 520)
        dead = t > tn and y > ymb + 6
        if dead and (pr * 3.1 % 1) > 0.15: star(cv, x, y, 14, (255, 255, 255), 200, t * 3)
        else: drop(cv, x, min(y, yb), 9)
    if t > tb: vlabel(cv, '2 · BICARBONATO', 330, (255, 255, 255)); cv.tx(360, 460, 'ÁCIDO', 26, ACID)
    if t > tn: chip(cv, 360, 1130, 'NEUTRALIZA EL ÁCIDO', back((t - tn) / 0.4), (255, 255, 255))
    tc = cue(4, 'casi')
    if t > tc:
        k = eo((t - tc) / 0.8); cv.rr(80, 1190, 640, 1230, 18, (20, 26, 36, 220), (255, 255, 255, 80), 2); cv.rr(84, 1194, 84 + 552 * (1 - k * 0.55), 1226, 14, ACID, None) if False else None
        cv.tx(360, 1210, 'pH ≈ NEUTRO EN LA SUPERFICIE', 24, (120, 230, 170))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def enzyme(cv, x, y, s, active, t=0.0, col=(255, 200, 90)):
    cv.ell(x - 36 * s, y - 30 * s, x + 36 * s, y + 30 * s, col if active else (110, 112, 124), OUT, 3)
    if active:
        for i in range(8): a = i * 0.785 + t * 2; cv.ln([(x + math.cos(a) * 40 * s, y + math.sin(a) * 34 * s), (x + math.cos(a) * 56 * s, y + math.sin(a) * 48 * s)], (255, 240, 160), 4)
    else:
        cv.rr(x - 16 * s, y - 34 * s - 4, x + 16 * s, y - 20 * s, 3, (236, 60, 54), OUT, 2)

def s6(cv, t, dur):
    bg(cv, (20, 14, 30), (44, 30, 62))
    cv.rr(40, 420, 330, 1000, 14, (20, 24, 34), (255, 255, 255, 80), 3); cv.tx(185, 460, 'FUERA DEL ESTÓMAGO', 20, (200, 210, 225))
    cv.rr(390, 420, 680, 1000, 14, ACID + (50,), ACID, 3); cv.tx(535, 460, 'DENTRO · ÁCIDO', 20, ACID)
    tin = cue(5, 'activan', 2.0); tr = clamp((t - cue(5, 'inactivas', 1.5)) / 0.5)
    xx = lerp(185, 535, eio((t - tin) / 1.8))
    active = t > tin + 1.6
    if tr > 0: enzyme(cv, xx, 700, 1.7, active, t)
    if active:
        spr(cv, glow(130, (255, 220, 120), 110, 1.6), xx - 130, 700 - 130)
        for i in range(3): cv.rr(450 + i * 70, 850 + math.sin(t * 5 + i) * 8, 480 + i * 70, 880 + math.sin(t * 5 + i) * 8, 4, (236, 150, 150), OUT, 2)
    cv.tx(185, 800, 'INACTIVA', 26, (236, 60, 54)) if not active else cv.tx(535, 800, 'ACTIVA', 26, (110, 230, 150))
    if t > cue(5, 'proteínas', 0.8): vlabel(cv, '3 · ENZIMAS CON SEGURO', 330)
    if t > cue(5, 'herramienta'): chip(cv, 360, 1130, 'COMO UNA HERRAMIENTA CON SEGURO', back((t - cue(5, 'herramienta')) / 0.4), (255, 255, 255))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def s7(cv, t, dur):
    bg(cv, (14, 18, 26), (26, 36, 52))
    cv.rr(40, 560, 680, 920, 10, (20, 22, 30), OUT, 4)
    tm = cue(6, 'células', 1.5); cyc = (t * 0.45)
    for k in range(9):
        cx = 84 + k * 68; age = (cyc + k * 0.11) % 1
        col = shade(PINK, 1.0 - 0.45 * age)
        cv.ell(cx - 32, 740 - 90 * (age ** 3), cx + 32, 910 - 40 * (age ** 3), col, OUT, 2.5)
        if age > 0.85: cv.ell(cx - 32, 740 - 90, cx + 32, 910 - 40, (255, 255, 255, int(90 * (age - 0.85) / 0.15)))
    for k in range(4):
        cx = 150 + k * 140; r = 22; cv.ell(cx - r, 890 - r, cx + r, 890 + r, (255, 220, 120), OUT, 3); star(cv, cx, 890, 12, (255, 255, 255), 200, t)
    vlabel(cv, 'SE RENUEVA CONSTANTEMENTE', 330)
    if t > cue(6, 'madre'): chip(cv, 360, 1000, 'CÉLULAS MADRE → CÉLULAS NUEVAS', back((t - cue(6, 'madre')) / 0.4), (255, 220, 120))
    cv.tx(360, 520, 'REVESTIMIENTO DEL ESTÓMAGO', 22, (200, 210, 225))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def s8(cv, t, dur):
    bg(cv, (20, 10, 22), (46, 20, 36))
    ta = cue(7, 'aspirina'); td = cue(7, 'dañar'); tu = cue(7, 'úlcera')
    broken = clamp((t - td) / 1.2)
    ym, ymb, yb = tissue(cv, 500, 1000, mucus=1 - 0.8 * broken, bicarb=1 - 0.9 * broken, t=t)
    if t > ta:
        k = appear(t, ta); cv.ell(120, 380 - 60 * (1 - k), 280, 440 - 60 * (1 - k), (250, 250, 255), OUT, 4); cv.ln([(200, 380 - 60 * (1 - k)), (200, 440 - 60 * (1 - k))], (190, 196, 210), 3); cv.tx(200, 410 - 60 * (1 - k), 'ASA', 28, (60, 60, 80))
    if broken > 0:
        for i in range(9):
            pr = ((t * 0.35 + i * 0.11) % 1); x = 90 + (i * 71) % 540; drop(cv, x, 520 + pr * (900 - 520) * (0.4 + 0.6 * broken), 10)
    if t > tu:
        k = eo((t - tu) / 1.0); cv.ell(280, 940 - 20 * k, 440, 1000 + 40 * k, (150, 30, 40), (236, 60, 54), 4); spr(cv, glow(120, (255, 80, 70), int(120 * k), 1.6), 360 - 120, 960 - 120); vlabel(cv, 'ÚLCERA', 330, (255, 100, 100))
    elif t > ta: vlabel(cv, 'LA BARRERA SE ROMPE', 330, (255, 130, 130))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def bacteria(cv, x, y, s, rot, t=0.0):
    c = math.cos(rot); sn = math.sin(rot); a = (x - c * 28 * s, y - sn * 28 * s); b = (x + c * 28 * s, y + sn * 28 * s)
    for (p, col, w) in ((OUT, OUT, 15 * s), (None, (120, 220, 130), 11 * s)):
        pass
    cv.ell(min(a[0], b[0]) - 14 * s, min(a[1], b[1]) - 14 * s, min(a[0], b[0]) + 14 * s, min(a[1], b[1]) + 14 * s, (120, 220, 130), OUT, 2)
    cv.ell(max(a[0], b[0]) - 14 * s, max(a[1], b[1]) - 14 * s, max(a[0], b[0]) + 14 * s, max(a[1], b[1]) + 14 * s, (120, 220, 130), OUT, 2)
    cv.ln([a, b], (120, 220, 130), 28 * s)
    for k in range(5):
        ph = t * 8 + k; px = x - c * 20 * s + (-sn) * math.sin(ph) * 10 * s; py = y - sn * 20 * s + c * math.sin(ph) * 10 * s
        cv.ln([(x - c * 26 * s, y - sn * 26 * s), (x - c * 26 * s - c * 30 * s + (-sn) * math.sin(ph) * 14 * s, y - sn * 26 * s - sn * 30 * s + c * math.sin(ph) * 14 * s)], (120, 220, 130, 200), 3)
        break

def s9(cv, t, dur):
    bg(cv, (16, 20, 34), (30, 38, 62))
    r = random.Random(11)
    cv.rr(60, 960, 660, 1130, 14, (20, 24, 34), (255, 255, 255, 50), 2)
    for i in range(7):
        bacteria(cv, 100 + (i * 87) % 560 + math.sin(t * 2 + i) * 14, 1020 + (i % 3) * 38 + math.cos(t * 2.3 + i) * 8, 1.4, 0.4 * i + math.sin(t + i) * 0.4, t)
    tb = cue(8, 'bacteria')
    if t > tb: arrow(cv, 360, 880, 360, 950, (120, 220, 130), 8); cv.tx(360, 860, 'H. pylori', 36, (120, 230, 140))
    if t > cue(8, 'estrés'): chip(cv, 200, 560, 'ESTRÉS', back((t - cue(8, 'estrés')) / 0.4), (255, 255, 255));
    if t > cue(8, 'bacteria', 99) - 0.1:
        k = clamp((t - tb) / 0.4); cv.ln([(110, 520), (290, 600)], (236, 60, 54), 10 * k); cv.ln([(290, 520), (110, 600)], (236, 60, 54), 10 * k)
    tm = cue(8, 'Marshall', 4.5)
    if t > tm:
        k = appear(t, tm); person(cv, 520, 720, 1.5, (240, 240, 250), t, 0)
        cv.rr(480 * 1, 700, 520, 740, 4, None, None) if False else None
        cv.rr(448, 600, 492, 660, 6, (200, 220, 240, 180), OUT, 3); cv.rr(452, 630, 488, 656, 4, (120, 220, 130, 200), None)
        vlabel(cv, 'BARRY MARSHALL · 1984', 330)
    ty = cue(8, 'ochenta', 99)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s10(cv, t, dur):
    bg(cv, (22, 18, 12), (50, 40, 22))
    spr(cv, glow(360, (255, 214, 120), 90, 2), 360 - 360, 700 - 360)
    cv.ell(190, 460, 530, 800, (246, 198, 66), OUT, 6); cv.ell(214, 484, 506, 776, (252, 224, 130)); cv.ell(260, 530, 460, 730, None, (190, 140, 30), 4)
    cv.tx(360, 600, 'NOBEL', 52, (120, 80, 10)); cv.tx(360, 660, 'MEDICINA', 34, (120, 80, 10)); cv.tx(360, 720, '2005', 56, (120, 80, 10))
    for i in range(12): star(cv, 360 + math.cos(i * 0.52 + t) * 270, 630 + math.sin(i * 0.52 + t) * 270, 10 + 6 * math.sin(t * 3 + i), (255, 255, 255), 200, t)
    tw = cue(9, 'Warren')
    if t > tw - 1.2: vlabel(cv, 'MARSHALL  +  WARREN', 960, GOLD)
    if t > cue(9, 'gastritis'): chip(cv, 360, 1060, 'GASTRITIS · TRAS BEBER EL CULTIVO', back((t - cue(9, 'gastritis')) / 0.4), (255, 255, 255))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def s11(cv, t, dur):
    bg(cv, (30, 8, 22), (70, 22, 44))
    spr(cv, glow(420, (255, 140, 160), 80, 2), 360 - 420, 680 - 420)
    a = eo(clamp(t / 2.0)); k = 1.0 + 0.03 * math.sin(t * 3)
    stomach(cv, 330, 720, 1.75 * k, PINK, 1.0, t)
    r = 270 + 15 * math.sin(t * 2)
    cv.ell(330 - r, 740 - r * 1.05, 330 + r, 740 + r * 1.05, None, (190, 255, 255, int(160 * a)), 10)
    cv.ell(330 - r - 22, 740 - r * 1.05 - 22, 330 + r + 22, 740 + r * 1.05 + 22, None, (190, 255, 255, int(70 * a)), 6)
    for i in range(7):
        ang = i * 0.9; x = 360 + math.sin(ang + t * 0.6) * 230; y = 560 + ((t * 80 + i * 140) % 520); drop(cv, x, y, 12)
    vlabel(cv, 'UNA DE LAS MEJORES DEFENSAS', 330)
    return {'zoom': 1.0 + 0.04 * (1 - eio(t / dur)), 'cy': 0.55}

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
