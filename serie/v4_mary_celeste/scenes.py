from common import *

KEYS = {'barco', 'océano', 'nadie', 'dei', 'gratia', 'azores', 'mary', 'celeste', 'diez', 'briggs', 'bitácora', 'alcohol', 'barriles', 'motín', 'fraude', 'gibraltar', 'misterio', 'mil', 'ochocientos', 'setenta', 'dos', 'abordo', 'tripulación'}
SEA = (14, 40, 66)
def drop(cv, x, y, r, col=(190, 255, 90)):
    cv.poly([(x, y - r * 1.7), (x - r, y), (x + r, y)], col + (230,)); cv.ell(x - r, y - r, x + r, y + r, col + (230,))

def sea(cv, t, y0=760, top=(8, 14, 30), bot=(10, 40, 70), tint=(40, 110, 150)):
    bg(cv, top, bot)
    for k in range(9):
        y = y0 + k * 60; amp = 8 + k * 2.2
        pts = [(x, y + math.sin(x * 0.012 + t * (1.2 + k * 0.08) + k) * amp) for x in range(-20, 760, 20)]
        cv.poly(pts + [(740, 1300), (-20, 1300)], tint + (46,)); cv.ln(pts, (255, 255, 255, 28 + k * 4), 2)

def fog(cv, t, a=60):
    r = random.Random(8)
    for i in range(5):
        x = (r.uniform(0, 720) + t * (8 + i * 3)) % 900 - 90; y = r.uniform(560, 900); spr(cv, glow(230, (190, 205, 220), a, 2.2), x - 230, y - 120)

def ship(cv, x, y, s=1.0, sails=1.0, tilt=0.0, name='', t=0.0, lantern=False, boat=True):
    c = math.cos(tilt); sn = math.sin(tilt)
    def P(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    cv.ell(x - 190 * s, y + 20 * s, x + 190 * s, y + 50 * s, (0, 0, 0, 80))
    hull = [P(-190, -30), P(190, -30), P(150, 40), P(-150, 40)]; cv.poly(hull, (86, 52, 34)); cv.ln(hull + [hull[0]], OUT, 4)
    cv.poly([P(-190, -30), P(190, -30), P(184, -18), P(-184, -18)], (150, 100, 60))
    for k in range(-4, 5): cv.ell(*P(k * 36 - 5, 0), *P(k * 36 + 5, 10), (10, 10, 14, 200)) if False else None
    for mx, mh in ((-80, 300), (20, 360), (120, 280)):
        cv.ln([P(mx, -30), P(mx, -mh)], OUT, 11 * s); cv.ln([P(mx, -30), P(mx, -mh)], (120, 84, 52), 7 * s)
        if sails > 0:
            for j in range(2):
                top = -mh + 30 + j * 110; bot = top + 90
                sag = 14 * sails
                cv.poly([P(mx - 50, top), P(mx + 50, top), P(mx + 56 + sag * 0.5, bot), P(mx - 56 - sag * 0.5, bot)], (238, 232, 214, int(255 * min(sails, 1))))
                cv.ln([P(mx - 50, top), P(mx + 50, top), P(mx + 56 + sag * 0.5, bot), P(mx - 56 - sag * 0.5, bot), P(mx - 50, top)], (60, 50, 40, 200), 2)
    if boat: cv.rr(*P(-60, -52), *P(10, -34), 6, (120, 84, 52), OUT, 2)
    if lantern: spr(cv, glow(60 * s, (255, 214, 120), 160, 1.6), x - 60 * s + 100 * s, y - 70 * s)
    if name: cv.tx(x, y + 18 * s, name, int(22 * s), (255, 255, 255, 200))

def s1(cv, t, dur):
    sea(cv, t, 640)
    r = random.Random(3)
    for i in range(70): x, y = r.uniform(0, 720), r.uniform(0, 560); cv.ell(x, y, x + 2, y + 2, (255, 255, 255, int(r.uniform(60, 190))))
    spr(cv, glow(190, (255, 255, 230), 120, 1.8), 560 - 190, 220 - 190); cv.ell(520, 180, 600, 260, (250, 248, 230), None)
    by = 760 + math.sin(t * 1.4) * 10; ship(cv, 360 - (1 - eo(t / 3.0)) * 220, by, 1.0, 1.0, math.sin(t * 1.4) * 0.03, '', t)
    fog(cv, t)
    if t > 1.0: cv.tx(360, 1000, '¿DÓNDE ESTÁ LA GENTE?', 40, (255, 255, 255, int(220 * eo((t - 1.0) / 0.5))), sh=(0, 0, 0, 170))
    if t > cue(0, 'nadie'): vlabel(cv, 'NO HABÍA NADIE A BORDO', 330, (255, 130, 130))
    return {'zoom': 1.0 + 0.05 * eio(t / dur), 'cy': 0.55}

def s2(cv, t, dur):
    sea(cv, t, 700)
    by = 840 + math.sin(t * 1.3) * 8; ship(cv, 200, by, 0.62, 0.0, 0.04 * math.sin(t * 1.3), '', t)
    ship(cv, 520 + (1 - eo(t / 4)) * 120, 900, 0.8, 1.0, 0.02 * math.sin(t * 1.1 + 1), '', t)
    cv.tx(520, 1040, 'DEI GRATIA', 26, GOLD);
    tz = cue(1, 'Azores', 6.0)
    if t > cue(1, 'diciembre', 0.5): vlabel(cv, 'DICIEMBRE · 1872', 330)
    if t > cue(1, 'seiscientos', 4.0):
        cv.rr(70, 470, 650, 600, 18, (8, 12, 18, 232), GOLD, 3); cv.tx(360, 510, '≈ 640 KM DE LAS', 24, GOLD); cv.tx(360, 560, 'ISLAS AZORES', 40, (255, 255, 255))
    fog(cv, t, 40)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s3(cv, t, dur):
    sea(cv, t, 760)
    ship(cv, 360, 860 + math.sin(t * 1.3) * 8, 1.05, 0.75, 0.03 * math.sin(t * 1.3), 'MARY CELESTE', t)
    tm = cue(2, 'Mary', 0.5)
    vlabel(cv, 'MARY CELESTE', 330)
    tp = cue(2, 'persona', 5.0)
    if t > tp - 1.0:
        a = eo((t - tp + 1.0) / 0.6)
        for i in range(4): cv.ell(100 + i * 160, 1060, 150 + i * 160, 1110, None, (255, 255, 255, int(120 * a)), 3, ) if False else None
        cv.tx(360, 1100, '0 PERSONAS', 56, (255, 130, 130, int(255 * a)), sh=(0, 0, 0, 170))
    if t > cue(2, 'estado', 8.0): chip(cv, 360, 1180, 'BUEN ESTADO · VELAS DESPLEGADAS', back((t - cue(2, 'estado', 8.0)) / 0.4), (110, 230, 150))
    fog(cv, t, 40)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s4(cv, t, dur):
    bg(cv, (10, 14, 26), (24, 32, 52))
    cv.tx(360, 420, '10 PERSONAS A BORDO', 38, GOLD)
    people = [('CAPITÁN\nBRIGGS', (40, 60, 110)), ('ESPOSA', (150, 70, 110)), ('HIJA · 2 AÑOS', (240, 200, 90))] + [('TRIPULACIÓN', (70, 80, 96))] * 7
    t3 = cue(3, 'hija', 3.0); t4 = cue(3, 'tripulación', 5.5); tg = cue(3, 'Ninguna', 8.0)
    for i in range(10):
        c, r = i % 5, i // 5; x = 110 + c * 125; y = 700 + r * 280; s = 1.15 if i != 2 else 0.8
        k = appear(t, 0.5 + i * 0.22 if i < 3 else t4 - 0.3 + (i - 3) * 0.1)
        if k > 0:
            col = people[i][1]
            vanish = clamp((t - tg - i * 0.15) / 0.8)
            person(cv, x, y + 30 * (1 - min(k, 1)), s * min(k, 1.0), col if vanish < 0.5 else (60, 66, 80), t, 0)
            if vanish > 0: cv.ell(x - 70, y - 190, x + 70, y + 20, (4, 6, 12, int(230 * vanish)))
    for lab, i in (('CAPITÁN BRIGGS', 0), ('ESPOSA', 1), ('HIJA · 2 AÑOS', 2)):
        if t > (0.5 + i * 0.22 + 0.4): cv.tx(110 + (i % 5) * 125, 780 + (i // 5) * 280 + (30 if i == 2 else 0) - (20 if i == 2 else 0), lab, 15, (255, 255, 255))
    if t > tg: vlabel(cv, 'NINGUNA FUE ENCONTRADA', 330, (255, 130, 130))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s5(cv, t, dur):
    bg(cv, (14, 12, 18), (28, 24, 34))
    clues = [('bote', 'BOTE SALVAVIDAS\nDESAPARECIDO'), ('anotación', 'ÚLTIMA ANOTACIÓN:\nHACÍA ~10 DÍAS'), ('pertenencias', 'PERTENENCIAS\nCASI INTACTAS')]
    for i, (w, lab) in enumerate(clues):
        tc = cue(4, w, 2.0 + i * 3.0); k = appear(t, tc - 0.2)
        y = 520 + i * 250
        if k > 0:
            kk = min(k, 1.0); cv.rr(70, y - 90 * kk, 650, y + 90 * kk, 18, (8, 12, 18, 235), GOLD if i < 2 else (110, 230, 150), 3)
            x = 160
            if i == 0:
                cv.poly([(x - 50, y + 10), (x + 50, y + 10), (x + 34, y + 40), (x - 34, y + 40)], (120, 84, 52), OUT, ) if False else cv.poly([(x - 50, y + 10), (x + 50, y + 10), (x + 34, y + 40), (x - 34, y + 40)], (120, 84, 52)); cv.tx(x, y - 30, '✕', 54, (236, 60, 54))
            elif i == 1:
                cv.rr(x - 40, y - 46, x + 40, y + 46, 6, (220, 205, 170), OUT, 3)
                for j in range(4): cv.ln([(x - 28, y - 26 + j * 18), (x + 28, y - 26 + j * 18)], (90, 70, 40), 3)
            else:
                cv.rr(x - 40, y - 10, x + 40, y + 40, 6, (110, 80, 60), OUT, 3); cv.rr(x - 30, y - 34, x + 30, y - 10, 4, (150, 70, 90), OUT, 2.5)
            cv.tx(410, y - 18, lab.split('\n')[0], 26, (255, 255, 255)); cv.tx(410, y + 22, lab.split('\n')[1], 26, GOLD if i < 2 else (110, 230, 150))
    vlabel(cv, 'LOS DETALLES INQUIETAN', 330, (255, 160, 120))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def barrel(cv, x, y, s=1.0, empty=False, leak=0.0, t=0.0):
    cv.ell(x - 34 * s, y + 40 * s, x + 34 * s, y + 52 * s, (0, 0, 0, 90))
    cv.rr(x - 32 * s, y - 44 * s, x + 32 * s, y + 46 * s, 22 * s, (130, 86, 50), OUT, 3)
    for dy in (-20, 22): cv.rr(x - 33 * s, y + dy * s - 4, x + 33 * s, y + dy * s + 4, 2, (60, 60, 70), OUT, 1.5)
    cv.rr(x - 20 * s, y - 40 * s, x - 8 * s, y + 40 * s, 6 * s, (255, 255, 255, 36), None)
    if leak > 0:
        for j in range(3):
            d = ((t * 1.3 + j * 0.33) % 1); drop(cv, x + (j - 1) * 14 * s, y + 46 * s + d * 50 * s, 5 * s, (255, 240, 160))

def s6(cv, t, dur):
    bg(cv, (16, 12, 18), (34, 26, 30))
    tg = cue(5, 'Génova', 5.0); tv = cue(5, 'vacíos', 7.5)
    cv.rr(60, 1070, 660, 1130, 12, (6, 8, 12), OUT, 3)
    for k in range(5):
        for r in range(3):
            i = k + r * 5; kk = clamp((t - 0.6 - i * 0.12) / 0.4)
            if kk > 0:
                empty = i in (2, 8, 11) and t > tv; leak = i in (4, 7, 13) and t > tv
                barrel(cv, 110 + k * 125, 600 + r * 140 + (1 - kk) * -300, 0.95, empty, 1.0 if leak else 0, t)
                if empty: cv.tx(110 + k * 125, 600 + r * 140, '∅', 36, (255, 255, 255, 200))
    cv.rr(120, 380, 600, 470, 18, (8, 12, 18, 232), GOLD, 3); cv.tx(360, 408, '1.701 BARRILES', 40, GOLD); cv.tx(360, 448, 'ALCOHOL INDUSTRIAL', 20, (255, 255, 255))
    if t > tg - 0.5: arrow(cv, 120, 1100, 600, 1100, GOLD, 8); cv.tx(360, 1160, 'DESTINO: GÉNOVA', 30, (255, 255, 255))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s7(cv, t, dur):
    sea(cv, t, 820, (6, 10, 22), (8, 26, 50))
    ship(cv, 200, 920, 0.5, 0.8, 0.03 * math.sin(t), '', t)
    tv = cue(6, 'vapores', 1.5); te = cue(6, 'explosión', 6.0); tb = cue(6, 'bote', 9.0)
    for i in range(8):
        if t > tv:
            pr = ((t - tv) * 0.3 + i * 0.13) % 1; spr(cv, glow(60 + pr * 90, (255, 240, 170), int(100 * (1 - pr)), 1.8), 200 + (i % 4) * 30 - 60 - 60, 780 - pr * 340)
    if t > tv: vlabel(cv, 'TEORÍA: VAPORES', 330, (255, 240, 170))
    if t > te - 1.0:
        k = appear(t, te - 1.0); star(cv, 360, 620, 120 * min(k, 1), (255, 120, 60), 220, t * 2); star(cv, 360, 620, 70 * min(k, 1), (255, 230, 150), 255, -t)
        cv.tx(360, 780, '¿EXPLOSIÓN?', 46, (255, 255, 255), sh=(0, 0, 0, 170))
    if t > tb:
        k = clamp((t - tb) / 3.0); x = lerp(300, 580, eio(k)); cv.poly([(x - 50, 1000), (x + 50, 1000), (x + 34, 1030), (x - 34, 1030)], (120, 84, 52)); cv.tx(x, 960, '⛵', 1, (0, 0, 0, 0))
        cv.tx(x, 1070, 'BOTE', 22, (255, 255, 255))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s8(cv, t, dur):
    bg(cv, (14, 12, 22), (30, 24, 44))
    items = [('motín', 'MOTÍN', 'person'), ('borracha', 'TRIPULACIÓN\nBORRACHA', 'bottle'), ('seguros', 'FRAUDE DE\nSEGUROS', 'doc')]
    for i, (w, lab, ic) in enumerate(items):
        tc = cue(7, w, 1.5 + i * 2.2); k = appear(t, tc - 0.2)
        x = 130 + i * 230
        if k > 0:
            kk = min(k, 1); cv.rr(x - 100, 520, x + 100, 880, 18, (8, 12, 18, 235), (255, 255, 255, 120), 3)
            if ic == 'person': person(cv, x, 740, 1.2, (110, 90, 90), t, 0); cv.ln([(x - 40, 640), (x + 40, 560)], (236, 60, 54), 8)
            elif ic == 'bottle': cv.rr(x - 20, 640, x + 20, 740, 8, (60, 130, 80), OUT, 3); cv.rr(x - 8, 590, x + 8, 640, 4, (60, 130, 80), OUT, 3)
            else: cv.rr(x - 44, 600, x + 44, 740, 6, (230, 224, 200), OUT, 3); [cv.ln([(x - 30, 630 + j * 24), (x + 30, 630 + j * 24)], (90, 80, 60), 3) for j in range(4)]
            for j, l in enumerate(lab.split('\n')): cv.tx(x, 810 + j * 26, l, 20, (255, 255, 255))
    tn = cue(7, 'ninguna', 7.0)
    if t > tn:
        k = appear(t, tn); stamp(cv, 'SIN PRUEBAS', 360, 1050, 64, (236, 60, 54), -5, max(k, 0.01))
    vlabel(cv, 'OTRAS TEORÍAS', 330)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s9(cv, t, dur):
    bg(cv, (14, 18, 28), (36, 44, 62))
    cv.poly([(0, 760), (140, 600), (240, 700), (300, 520), (420, 740), (520, 640), (720, 780), (720, 1000), (0, 1000)], (46, 54, 70)); cv.poly([(0, 760), (140, 600), (240, 700)], (255, 255, 255, 14))
    cv.rr(0, 960, 720, 1300, 0, (10, 34, 60)); ship(cv, 400 + (1 - eo(t / 3)) * 200, 1000, 0.7, 0.5, 0.02 * math.sin(t), '', t)
    cv.tx(300, 610, 'GIBRALTAR', 38, (255, 255, 255, 220), sh=(0, 0, 0, 170))
    ta = cue(8, 'audiencias', 3.0)
    if t > ta - 0.4:
        k = appear(t, ta - 0.4); cv.rr(110, 380 - 20 * (1 - min(k, 1)), 610, 500, 18, (8, 12, 18, 235), GOLD, 3); cv.tx(360, 420, 'AUDIENCIAS', 26, GOLD); cv.tx(360, 462, 'AUTORIDADES BRITÁNICAS', 22, (255, 255, 255))
        cv.ln([(190, 540), (540, 540)], (255, 255, 255, 120), 3) if False else None
    tp = cue(8, 'pruebas', 6.5)
    if t > tp: chip(cv, 360, 1180, 'NINGUNA PRUEBA DE CRIMEN', back((t - tp) / 0.4), (110, 230, 150))
    vlabel(cv, 'GIBRALTAR', 330)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s10(cv, t, dur):
    sea(cv, t, 780, (4, 6, 14), (8, 20, 40))
    r = random.Random(4)
    for i in range(90): x, y = r.uniform(0, 720), r.uniform(0, 600); cv.ell(x, y, x + 2, y + 2, (255, 255, 255, int(r.uniform(60, 190))))
    ship(cv, 360, 1060 + math.sin(t * 1.2) * 8, 0.8, 0.7, 0.03 * math.sin(t * 1.2), '', t)
    cv.tx(360, 500, '150+', 150, GOLD, sh=(0, 0, 0, 180)); cv.tx(360, 610, 'AÑOS SIN RESPUESTA', 36, (255, 255, 255))
    if t > cue(9, 'nadie'): cv.tx(360, 1100, '?', 120, (255, 255, 255, int(200 * eo((t - cue(9, 'nadie')) / 0.6))))
    fog(cv, t, 50)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s11(cv, t, dur):
    sea(cv, t, 640)
    r = random.Random(3)
    for i in range(70): x, y = r.uniform(0, 720), r.uniform(0, 560); cv.ell(x, y, x + 2, y + 2, (255, 255, 255, int(r.uniform(60, 190))))
    spr(cv, glow(190, (255, 255, 230), 120, 1.8), 560 - 190, 220 - 190); cv.ell(520, 180, 600, 260, (250, 248, 230), None)
    by = 760 + math.sin(t * 1.4) * 10; ship(cv, 360, by, 1.0, 1.0, math.sin(t * 1.4) * 0.03, '', t)
    fog(cv, t)
    cv.tx(360, 1000, '¿DÓNDE ESTÁ LA GENTE?', 40, (255, 255, 255, 220), sh=(0, 0, 0, 170))
    return {'zoom': 1.0, 'cy': 0.55}

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
