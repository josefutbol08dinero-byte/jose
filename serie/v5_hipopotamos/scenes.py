from common import *

KEYS = {'narcotraficante', 'animales', 'salvajes', 'escobar', 'nápoles', 'zoológico', 'cuatro', 'hipopótamos', 'hipopótamo', 'magdalena', 'ciento', 'sesenta', 'nueve', 'mil', 'invasor', 'india', 'méxico', 'colombia', 'jirafas', 'elefantes', 'cebras', 'flamencos', 'avestruces', 'canguros', 'sacrificios'}
HIP = (150, 130, 160); SKYB = (30, 70, 90)

def hippo(cv, x, y, s=1.0, t=0.0, submerged=0.0, mood='calm', col=HIP):
    by = y + submerged * 70 * s
    cv.ell(x - 150 * s, y + 38 * s, x + 150 * s, y + 66 * s, (0, 0, 0, 70))
    cv.ell(x - 130 * s, by - 70 * s, x + 120 * s, by + 50 * s, shade(col, 0.85), OUT, 3.5)
    cv.ell(x - 110 * s, by - 62 * s, x + 90 * s, by + 10 * s, shade(col, 1.1))
    cv.rr(x + 70 * s, by - 62 * s, x + 170 * s, by + 30 * s, 36 * s, col, OUT, 3.5)
    cv.rr(x + 120 * s, by - 28 * s, x + 176 * s, by + 28 * s, 24 * s, shade(col, 1.2, ), OUT, 3)
    cv.ell(x + 140 * s, by - 18 * s, x + 150 * s, by - 8 * s, (30, 20, 30)); cv.ell(x + 160 * s, by - 18 * s, x + 168 * s, by - 8 * s, (30, 20, 30))
    cv.ell(x + 92 * s, by - 84 * s, x + 114 * s, by - 62 * s, shade(col, 0.9), OUT, 2.5); cv.ell(x + 128 * s, by - 80 * s, x + 150 * s, by - 60 * s, shade(col, 0.9), OUT, 2.5)
    cv.ell(x + 100 * s, by - 52 * s, x + 118 * s, by - 36 * s, (255, 255, 255), OUT, 2); cv.ell(x + 108 * s, by - 48 * s, x + 114 * s, by - 40 * s, (10, 10, 14))
    if mood == 'angry': cv.ln([(x + 98 * s, by - 58 * s), (x + 122 * s, by - 48 * s)], OUT, 4)
    for lx in (-90, -30, 40, 90): cv.rr(x + lx * s - 14 * s, by + 20 * s, x + lx * s + 14 * s, by + 60 * s, 8 * s, shade(col, 0.8), OUT, 2.5)
    cv.ell(x - 90 * s, by - 56 * s, x - 10 * s, by - 28 * s, (255, 255, 255, 36))

def water(cv, y0, t, col=(40, 110, 130)):
    for k in range(6):
        y = y0 + k * 46; pts = [(x, y + math.sin(x * 0.014 + t * (1.1 + k * 0.1) + k) * (6 + k)) for x in range(-20, 760, 20)]
        cv.poly(pts + [(740, 1300), (-20, 1300)], col + (80 + k * 18,)); cv.ln(pts, (255, 255, 255, 40), 2)

def jungle(cv, t=0.0):
    bg(cv, (24, 70, 80), (14, 40, 40))
    for x, b, h in ((20, 760, 360), (120, 800, 300), (560, 780, 380), (660, 820, 320), (300, 700, 220), (440, 700, 240)): pine(cv.d, x, b, h, (8, 34, 28))

def s1(cv, t, dur):
    jungle(cv, t); spr(cv, glow(300, (255, 220, 140), 90, 2), 480 - 300, 300 - 300)
    water(cv, 880, t); hippo(cv, 360, 860 + math.sin(t * 1.2) * 4, 1.5, t, 0.2)
    if t > 1.0: cv.tx(360, 480, '!', 150, (255, 120, 90, int(230 * eo((t - 1.0) / 0.4))), sh=(0, 0, 0, 160))
    if t > cue(0, 'salvajes'): vlabel(cv, 'ANIMALES SALVAJES', 330)
    if t > cue(0, 'enorme'): vlabel(cv, 'UN PROBLEMA ENORME', 330, (255, 130, 130))
    return {'zoom': 1.0 + 0.05 * eio(t / dur), 'cy': 0.55}

def s2(cv, t, dur):
    bg(cv, (30, 60, 40), (60, 100, 60)); spr(cv, glow(280, (255, 230, 150), 90, 2), 540 - 280, 240 - 280)
    cv.ell(-200, 820, 920, 1500, (46, 90, 52)); cv.ell(-100, 900, 820, 1500, (60, 110, 62))
    cv.rr(220, 760, 500, 900, 6, (236, 226, 206), OUT, 3.5); cv.poly([(200, 760), (360, 680), (520, 760)], (170, 70, 50)); cv.ln([(200, 760), (360, 680), (520, 760), (200, 760)], OUT, 3.5)
    cv.rr(330, 810, 390, 900, 4, (110, 70, 44), OUT, 2.5)
    for wx in (250, 430): cv.rr(wx, 790, wx + 40, 840, 3, (255, 214, 120), OUT, 2)
    cv.rr(60, 560, 340, 630, 8, (92, 62, 44), OUT, 3.5); cv.tx(200, 596, 'HACIENDA NÁPOLES', 22, (255, 255, 255))
    cv.ln([(600, 900), (600, 700)], OUT, 8); cv.ln([(600, 900), (600, 700)], (160, 120, 80), 5)
    if t > cue(1, 'Escobar'): vlabel(cv, 'PABLO ESCOBAR', 330)
    if t > cue(1, 'zoológico'): chip(cv, 360, 1080, 'ZOOLÓGICO PRIVADO · AÑOS 80', back((t - cue(1, 'zoológico')) / 0.4), GOLD)
    if t > 0.8: cv.tx(360, 470, 'ANTIOQUIA · COLOMBIA', 28, (255, 255, 255, int(220 * eo((t - 0.8) / 0.5))), sh=(0, 0, 0, 160))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def giraffe(cv, x, y, s=1.0):
    cv.rr(x - 26 * s, y - 220 * s, x + 6 * s, y - 40 * s, 14 * s, (232, 180, 70), OUT, 3); cv.rr(x - 70 * s, y - 60 * s, x + 50 * s, y + 10 * s, 20 * s, (232, 180, 70), OUT, 3)
    cv.rr(x - 50 * s, y - 20 * s, x - 36 * s, y + 90 * s, 6, (210, 150, 50), OUT, 2.5); cv.rr(x + 20 * s, y - 20 * s, x + 34 * s, y + 90 * s, 6, (210, 150, 50), OUT, 2.5)
    cv.ell(x - 40 * s, y - 250 * s, x + 28 * s, y - 210 * s, (240, 190, 80), OUT, 3)
    for dx, dy in ((-14, -150), (-4, -110), (-30, -40), (10, -30), (-40, -40)): cv.ell(x + (dx - 6) * s, y + (dy - 6) * s, x + (dx + 6) * s, y + (dy + 6) * s, (150, 90, 30))

def elephant(cv, x, y, s=1.0):
    cv.ell(x - 90 * s, y - 100 * s, x + 80 * s, y + 20 * s, (150, 150, 165), OUT, 3.5)
    cv.ell(x + 40 * s, y - 130 * s, x + 130 * s, y - 40 * s, (160, 160, 175), OUT, 3.5); cv.rr(x + 110 * s, y - 100 * s, x + 130 * s, y + 20 * s, 8 * s, (160, 160, 175), OUT, 3)
    cv.ell(x + 30 * s, y - 120 * s, x + 80 * s, y - 40 * s, (170, 130, 150), OUT, 2.5); cv.ell(x + 98 * s, y - 100 * s, x + 108 * s, y - 90 * s, (10, 10, 14))
    for lx in (-60, -10, 40): cv.rr(x + lx * s - 12 * s, y - 10 * s, x + lx * s + 12 * s, y + 50 * s, 6, (135, 135, 150), OUT, 2.5)

def zebra(cv, x, y, s=1.0):
    cv.ell(x - 60 * s, y - 60 * s, x + 60 * s, y + 10 * s, (250, 250, 250), OUT, 3); cv.rr(x + 40 * s, y - 100 * s, x + 90 * s, y - 40 * s, 10 * s, (250, 250, 250), OUT, 3)
    for k in range(6): cv.ln([(x - 50 * s + k * 20 * s, y - 56 * s), (x - 40 * s + k * 20 * s, y + 4 * s)], (20, 20, 24), 6 * s)
    for lx in (-40, 30): cv.rr(x + lx * s - 6, y, x + lx * s + 6, y + 56 * s, 3, (240, 240, 240), OUT, 2.5)

def flamingo(cv, x, y, s=1.0):
    cv.ell(x - 26 * s, y - 70 * s, x + 26 * s, y - 20 * s, (255, 140, 170), OUT, 2.5); cv.ln([(x + 14 * s, y - 60 * s), (x + 30 * s, y - 120 * s), (x + 50 * s, y - 130 * s)], (255, 140, 170), 8 * s)
    cv.ln([(x, y - 22 * s), (x - 4 * s, y + 70 * s)], (255, 110, 140), 4 * s)

def ostrich(cv, x, y, s=1.0):
    cv.ell(x - 40 * s, y - 80 * s, x + 30 * s, y - 20 * s, (40, 40, 48), OUT, 2.5); cv.ln([(x + 20 * s, y - 70 * s), (x + 40 * s, y - 150 * s)], (230, 190, 170), 8 * s); cv.ell(x + 30 * s, y - 166 * s, x + 56 * s, y - 142 * s, (230, 190, 170), OUT, 2); cv.ln([(x - 10 * s, y - 20 * s), (x - 14 * s, y + 60 * s)], (230, 190, 170), 6 * s); cv.ln([(x + 10 * s, y - 20 * s), (x + 14 * s, y + 60 * s)], (230, 190, 170), 6 * s)

def s3(cv, t, dur):
    bg(cv, (30, 60, 40), (60, 100, 60)); cv.ell(-200, 880, 920, 1600, (46, 90, 52))
    cast = [('jirafas', giraffe, 140, 960, 0.9, 'JIRAFAS'), ('elefantes', elephant, 400, 980, 0.9, 'ELEFANTES'), ('cebras', zebra, 600, 980, 0.9, 'CEBRAS'), ('flamencos', flamingo, 220, 1180, 1.0, 'FLAMENCOS'), ('avestruces', ostrich, 460, 1190, 0.9, 'AVESTRUCES')]
    for i, (w, fn, x, y, s, lab) in enumerate(cast):
        tc = cue(2, w, 1.5 + i * 1.2); k = appear(t, tc - 0.3)
        if k > 0:
            fn(cv, x, y + (1 - min(k, 1)) * 40, s * min(k, 1.0)); cv.tx(x, y + 76, lab, 20, (255, 255, 255, int(255 * min(k, 1))), sh=(0, 0, 0, 160))
    if t > cue(2, 'canguros', 8.0): chip(cv, 360, 460, 'INCLUSO SE MENCIONAN CANGUROS', back((t - cue(2, 'canguros', 8.0)) / 0.4), (255, 255, 255))
    vlabel(cv, 'SEGÚN DISTINTAS FUENTES', 330)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.6}

def s4(cv, t, dur):
    bg(cv, (10, 30, 40), (20, 60, 70)); spr(cv, glow(300, (120, 200, 255), 70, 2), 360 - 300, 700 - 300)
    cv.poly([(0, 1000), (140, 880), (300, 940), (500, 860), (720, 960), (720, 1300), (0, 1300)], (70, 60, 40)); cv.poly([(0, 1000), (140, 880), (300, 940)], (255, 255, 255, 12))
    cv.tx(360, 430, 'DE ÁFRICA · ILEGALMENTE', 26, (255, 255, 255, 220), sh=(0, 0, 0, 160))
    tm = cue(3, 'macho', 4.0); th = cue(3, 'hembras', 6.0)
    pos = [(180, 840, 1.0, (110, 160, 230)), (430, 860, 0.9, (240, 140, 180)), (240, 1030, 0.8, (240, 140, 180)), (500, 1040, 0.8, (240, 140, 180))]
    for i, (x, y, s, c) in enumerate(pos):
        tc = (tm if i == 0 else th) - 0.2 + (0 if i < 2 else (i - 1) * 0.4)
        k = appear(t, tc if i else 1.0)
        if k > 0: hippo(cv, x, y, s * min(k, 1), t); cv.ell(x - 20, y - 130 * s, x + 20, y - 100 * s, c + (230,), OUT, 2); cv.tx(x, y - 115 * s, '♂' if i == 0 else '♀', 26, (10, 10, 14))
    vlabel(cv, '4 HIPOPÓTAMOS', 330)
    cv.tx(360, 560, '1 MACHO + 3 HEMBRAS', 34, GOLD, sh=(0, 0, 0, 160))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s5(cv, t, dur):
    bg(cv, (20, 40, 50), (14, 30, 36)); cv.ell(-200, 880, 920, 1500, (40, 80, 50))
    tm = cue(4, 'muerte', 1.5); tt = cue(4, 'trasladada', 4.0); tq = cue(4, 'quedaron', 6.5)
    cv.rr(120, 360, 600, 460, 18, (8, 12, 18, 232), GOLD, 3); cv.tx(360, 395, '1993', 52, GOLD); cv.tx(360, 440, 'MUERTE DE ESCOBAR', 22, (255, 255, 255))
    for i in range(5):
        k = clamp((t - tt - i * 0.2) / 2.2)
        x = 140 + i * 110 + k * 700; y = 760
        if k < 1: [giraffe, elephant, zebra, flamingo, ostrich][i](cv, x, y, 0.5)
    if t > tt: arrow(cv, 160, 640, 560, 640, (255, 255, 255, 220), 8); cv.tx(360, 690, 'LOS ANIMALES SE TRASLADAN', 24, (255, 255, 255))
    k = appear(t, tq - 0.4)
    if k > 0: hippo(cv, 300, 1020, 1.1 * min(k, 1), t); hippo(cv, 520, 1090, 0.8 * min(k, 1), t); vlabel(cv, 'LOS HIPOPÓTAMOS SE QUEDARON', 330, (255, 160, 120))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s6(cv, t, dur):
    bg(cv, (20, 50, 60), (16, 40, 44))
    pts = [(300, 330), (320, 520), (270, 680), (330, 840), (290, 1000), (350, 1180)]
    cv.ln(pts, (30, 90, 120), 60); cv.ln(pts, (60, 150, 190), 44)
    cv.rr(60, 560, 150, 640, 6, (170, 70, 50), OUT, 3); cv.tx(105, 680, 'FINCA', 18, (255, 255, 255))
    tr = cue(5, 'Magdalena', 3.5); tn = cue(5, 'reproducir', 6.0)
    fr = clamp((t - 1.0) / 3.0)
    if t > 1.0:
        k = eio(fr); x = lerp(105, 310, k); y = lerp(610, 700, k); hippo(cv, x, y, 0.4, t)
    if t > tn - 0.6:
        n = int(min(max((t - tn + 0.6) * 4, 0), 16))
        for i in range(n):
            r = random.Random(i); yy = 460 + (i * 41) % 700; xx = 300 + math.sin(yy * 0.01) * 40 + (i % 3 - 1) * 40; hippo(cv, xx, yy, 0.28, t)
    if t > tr: vlabel(cv, 'RÍO MAGDALENA', 330, (150, 220, 255))
    if t > tn: chip(cv, 360, 1220, 'SE REPRODUCEN SIN CONTROL', back((t - tn) / 0.4), (255, 130, 130))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s7(cv, t, dur):
    bg(cv, (14, 28, 36), (18, 44, 50))
    t1 = cue(6, 'sesenta', 3.0); tm = cue(6, 'mil', 8.0)
    cv.tx(360, 450, '2023', 40, (255, 255, 255, 220)); cv.tx(360, 360, 'CONTEO OFICIAL', 24, GOLD)
    n = int(169 * eo((t - 1.0) / 4.0)) if t > 1.0 else 0
    cv.tx(360, 560, str(n), 190, GOLD, sh=(0, 0, 0, 180)); cv.tx(360, 680, 'HIPOPÓTAMOS', 36, (255, 255, 255))
    for i in range(min(n // 6, 28)):
        c, r = i % 7, i // 7; hippo(cv, 100 + c * 86, 840 + r * 70, 0.2, t)
    if t > tm - 0.8:
        k = eo((t - tm + 0.8) / 1.2); cv.rr(70, 1090, 650, 1220, 20, (8, 12, 18, 235), (255, 130, 130), 3); cv.tx(360, 1128, 'PROYECCIÓN SI NO SE CONTROLA', 22, (255, 130, 130)); cv.tx(360, 1180, '> 1.000', 56, (255, 255, 255, int(255 * k)))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s8(cv, t, dur):
    jungle(cv, t); water(cv, 940, t)
    hippo(cv, 460, 960, 1.2, t, 0.1, 'angry')
    tn = cue(7, 'nutrias', 5.0); tm = cue(7, 'manatíes', 6.0); tt = cue(7, 'tortugas', 7.0)
    for i, (x, w) in enumerate(((120, 'NUTRIAS'), (260, 'MANATÍES'), (390, 'TORTUGAS'))):
        tc = (tn, tm, tt)[i]
        if t > tc - 0.4:
            k = appear(t, tc - 0.4); cv.ell(x - 56, 560 - 56, x + 56, 560 + 56, (8, 12, 18, 220), (255, 255, 255, 120), 3); cv.tx(x, 560, w, 15, (255, 255, 255))
            if t > tt + 0.8: cv.ln([(x - 40, 520), (x + 40, 600)], (236, 60, 54), 8)
    vlabel(cv, 'ESPECIE INVASORA MÁS GRANDE', 330, (255, 130, 130))
    if t > cue(7, 'peligrosos', 10.0): chip(cv, 360, 1200, 'PELIGROSOS PARA LAS PERSONAS', back((t - cue(7, 'peligrosos', 10.0)) / 0.4), (255, 130, 130))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s9(cv, t, dur):
    bg(cv, (14, 28, 36), (18, 44, 50))
    opts = [('esterilizaciones', 'ESTERILIZACIÓN', 'cut'), ('traslados', 'TRASLADO', 'move'), ('sacrificios', 'SACRIFICIO', 'x')]
    for i, (w, lab, ic) in enumerate(opts):
        tc = cue(8, w, 1.5 + i * 1.8); k = appear(t, tc - 0.3); x = 130 + i * 230
        if k > 0:
            cv.rr(x - 100, 480, x + 100, 780, 18, (8, 12, 18, 235), GOLD, 3); hippo(cv, x - 10, 660, 0.45, t); cv.tx(x, 740, lab, 20, (255, 255, 255))
    ti = cue(8, 'India', 8.0)
    if t > ti - 0.6:
        k = appear(t, ti - 0.6); cv.rr(100, 900, 620, 1160, 20, (8, 12, 18, 235), (150, 220, 255), 3); cv.tx(360, 940, '2023: SE HABLÓ DE ENVIAR', 22, (150, 220, 255)); cv.tx(360, 1010, '≥ 70', 84, GOLD); cv.tx(360, 1100, 'A LA INDIA Y A MÉXICO', 28, (255, 255, 255))
        arrow(cv, 300, 1180, 180, 1180, (150, 220, 255), 6) if False else None
    vlabel(cv, 'SOLUCIONES EN DEBATE', 330)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s10(cv, t, dur):
    bg(cv, (30, 24, 12), (60, 44, 20)); spr(cv, glow(340, (255, 214, 120), 80, 2), 360 - 340, 640 - 340)
    cv.rr(240, 640, 480, 760, 8, (246, 198, 66), OUT, 4); cv.rr(230, 740, 490, 790, 8, (200, 150, 40), OUT, 4)
    cv.poly([(250, 640), (290, 540), (330, 610), (360, 500), (390, 610), (430, 540), (470, 640)], (246, 198, 66)); cv.ln([(250, 640), (290, 540), (330, 610), (360, 500), (390, 610), (430, 540), (470, 640)], OUT, 4)
    tv = cue(9, 'viva', 6.5)
    sw = eio(clamp((t - tv + 0.5) / 1.5))
    if sw > 0:
        cv.ell(0, 880, 720, 1500, (40, 110, 130, int(255 * sw))); water(cv, 900, t); hippo(cv, 360, 1000, 1.2, t, 0.1)
    cv.tx(360, 420, 'SÍMBOLO DE PODER', 36, GOLD, sh=(0, 0, 0, 160)) if sw < 0.5 else cv.tx(360, 420, 'SU HERENCIA VIVA', 36, (150, 220, 255), sh=(0, 0, 0, 160))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def s11(cv, t, dur):
    jungle(cv, t); water(cv, 880, t); hippo(cv, 360, 860 + math.sin(t * 1.2) * 4, 1.5, t, 0.2)
    cv.tx(360, 480, '!', 150, (255, 120, 90, 230), sh=(0, 0, 0, 160))
    if t > cue(10, 'Colombia', 4.0): vlabel(cv, 'COLOMBIA PAGA LAS CONSECUENCIAS', 330, (255, 130, 130))
    return {'zoom': 1.0, 'cy': 0.55}

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
