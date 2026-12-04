import sys; sys.path.insert(0, '/home/user/jose/serie2')
from kit import *
import kit
RQ.SUB_Y, RQ.SUB_SIZE, RQ.SUB_ALPHA = 270, 34, 150
V1 = importlib.util.spec_from_file_location('v1story', '/home/user/jose/serie2/v1/story.py'); _m = importlib.util.module_from_spec(V1); V1.loader.exec_module(_m)   # registra elementos reutilizables
I, Sh = _m.I, _m.Sh
GR = (110, 230, 150); RD = (236, 60, 54)
KEYS = {'fugas', 'fuga', 'túnel', 'ducha', 'chapo', 'prisión', 'celda', 'altiplano', 'sinaloa', 'lavandería', 'kilómetro', 'rieles', 'extraditado', 'perpetua', 'prófugo', 'máxima', 'seguridad', 'imposible', 'dos', 'mil', 'quince', 'catorce', 'trece', 'diecisiete', 'diecinueve', 'cámaras'}
PUSH = (1.1, 1.28, .5, .5, .5, .5); PULL = (1.3, 1.12, .5, .5, .5, .5); PANR = (1.22, 1.22, .3, .7, .5, .5); PANL = (1.22, 1.22, .7, .3, .5, .5); UP = (1.2, 1.2, .5, .5, .75, .3); DOWN = (1.2, 1.2, .5, .5, .3, .75)

# ---------------- elementos propios ----------------
@elem
def e_tower(cv, x, y, s, a, **k):
    ang = 1.57 + math.sin(a * 0.9) * 0.6; L = 1500
    cv.poly([(x, y - 260 * s), (x + math.cos(ang - 0.07) * L, y - 260 * s + math.sin(ang - 0.07) * L), (x + math.cos(ang + 0.07) * L, y - 260 * s + math.sin(ang + 0.07) * L)], (255, 244, 200, 36))
    cv.rr(x - 10 * s, y - 260 * s, x + 10 * s, y, 2, (16, 18, 26), OUT, 2.5); cv.rr(x - 54 * s, y - 330 * s, x + 54 * s, y - 250 * s, 6, (30, 34, 46), OUT, 3.5); cv.rr(x - 44 * s, y - 318 * s, x + 44 * s, y - 280 * s, 3, (255, 214, 120, 200), None); spr(cv, glow(60 * s, (255, 244, 200), 190, 1.6), x - 60 * s, y - 262 * s - 60 * s)
@elem
def e_wire(cv, x, y, s, a, w=900, **k):
    cv.rr(x - w / 2, y - 6, x + w / 2, y + 6, 2, (28, 30, 40), None)
    for i in range(int(w / (26 * s))): px = x - w / 2 + i * 26 * s; cv.ln([(px, y - 8), (px + 18 * s, y - 30 * s), (px + 26 * s, y - 8)], (180, 186, 200), 2.5)
@elem
def e_prison(cv, x, y, s, a, **k):
    cv.rr(x - 300 * s, y - 220 * s, x + 300 * s, y, 4, (52, 56, 68), OUT, 4); cv.rr(x - 300 * s, y - 220 * s, x + 300 * s, y - 200 * s, 3, (255, 255, 255, 30))
    for i in range(8):
        for j in range(2): cv.rr(x - 270 * s + i * 72 * s, y - 180 * s + j * 76 * s, x - 240 * s + i * 72 * s, y - 130 * s + j * 76 * s, 3, (255, 214, 120, int(150 + 70 * math.sin(a + i + j))) if (i * 3 + j) % 4 else (20, 22, 30), OUT, 1.5)
    cv.rr(x - 44 * s, y - 80 * s, x + 44 * s, y, 4, (22, 24, 32), OUT, 3)
@elem
def e_heli(cv, x, y, s, a, beam=True, **k):
    if beam: cv.poly([(x - 10 * s, y + 20 * s), (x - 120 * s, y + 420 * s), (x + 100 * s, y + 420 * s)], (255, 244, 200, 40))
    cv.ell(x - 70 * s, y - 36 * s, x + 50 * s, y + 36 * s, (40, 46, 62), OUT, 3.5); cv.poly([(x + 40 * s, y - 10 * s), (x + 130 * s, y - 24 * s), (x + 130 * s, y - 6 * s), (x + 40 * s, y + 14 * s)], (40, 46, 62)); cv.ell(x - 50 * s, y - 20 * s, x - 4 * s, y + 12 * s, (150, 200, 230, 220))
    ang = a * 30; cv.ln([(x - 100 * s * math.cos(ang), y - 44 * s), (x + 100 * s * math.cos(ang), y - 44 * s)], (200, 206, 220, 200), 5); cv.ln([(x - 20 * s, y - 36 * s), (x - 20 * s, y - 44 * s)], OUT, 4)
@elem
def e_cell(cv, x, y, s, a, hole=False, hole_t=0.0, **k):
    cv.rr(x - 290 * s, y - 330 * s, x + 290 * s, y + 340 * s, 6, (120, 124, 138), OUT, 4); cv.rr(x - 290 * s, y + 180 * s, x + 290 * s, y + 340 * s, 4, (50, 52, 60), OUT, 3)
    for i in range(0, 10): cv.ln([(x - 290 * s, y - 300 * s + i * 60 * s), (x + 290 * s, y - 300 * s + i * 60 * s)], (255, 255, 255, 14), 2)
    cv.rr(x - 260 * s, y + 70 * s, x - 60 * s, y + 130 * s, 6, (110, 116, 130), OUT, 3.5); cv.rr(x - 260 * s, y + 130 * s, x - 240 * s, y + 200 * s, 3, (60, 64, 78), None); cv.rr(x - 80 * s, y + 130 * s, x - 60 * s, y + 200 * s, 3, (60, 64, 78), None)
    cv.rr(x + 60 * s, y - 150 * s, x + 270 * s, y + 300 * s, 4, (150, 190, 206, 80), (210, 226, 236), 3.5)
    cv.ln([(x + 165 * s, y - 150 * s), (x + 165 * s, y - 100 * s), (x + 200 * s, y - 100 * s)], (200, 204, 214), 8 * s); cv.ell(x + 190 * s, y - 108 * s, x + 220 * s, y - 94 * s, (150, 154, 168), OUT, 2)
    for j in range(6): f = (a * 1.1 + j * 0.17) % 1; cv.ln([(x + 205 * s + (j - 3) * 4, y - 90 * s + f * 380 * s), (x + 205 * s + (j - 3) * 4, y - 70 * s + f * 380 * s)], (190, 226, 255, 170), 2.5)
    if hole:
        kk = eo(clamp((a - hole_t) / 0.6)); cv.rr(x + 120 * s, y + 290 * s, x + 210 * s, y + 320 * s, 4, (4, 4, 8), OUT, 2.5); cv.rr(x + 108 * s, y + 296 * s, x + 222 * s, y + 340 * s, 4, (6, 6, 10, int(255 * kk)), (255, 214, 120, int(220 * kk)), 3); spr(cv, glow(130 * s, (255, 214, 120), int(110 * kk), 1.8), x + 165 * s - 130 * s, y + 320 * s - 130 * s)
@elem
def e_cellbars(cv, x, y, s, a, **k):
    for i in range(9): bx = x - 290 * s + i * 72 * s; cv.rr(bx - 4, y - 330 * s, bx + 4, y + 340 * s, 3, (96, 102, 118, 210), None); cv.rr(bx - 1.5, y - 330 * s, bx, y + 340 * s, 0, (255, 255, 255, 50), None)
    cv.rr(x - 296 * s, y - 330 * s, x + 296 * s, y - 310 * s, 3, (80, 86, 100), OUT, 2.5); cv.rr(x - 296 * s, y + 320 * s, x + 296 * s, y + 340 * s, 3, (80, 86, 100), OUT, 2.5)
@elem
def e_cart(cv, x, y, s, a, lump=True, **k):
    cv.ell(x - 80 * s, y + 34 * s, x + 80 * s, y + 56 * s, (0, 0, 0, 90))
    cv.poly([(x - 80 * s, y - 80 * s), (x + 80 * s, y - 80 * s), (x + 64 * s, y + 24 * s), (x - 64 * s, y + 24 * s)], (190, 196, 210)); cv.ln([(x - 80 * s, y - 80 * s), (x + 80 * s, y - 80 * s), (x + 64 * s, y + 24 * s), (x - 64 * s, y + 24 * s), (x - 80 * s, y - 80 * s)], OUT, 3.5)
    if lump: cv.ell(x - 70 * s, y - 130 * s, x + 70 * s, y - 56 * s, (240, 240, 246), OUT, 3); cv.ell(x - 30 * s, y - 120 * s, x + 20 * s, y - 90 * s, (255, 255, 255, 120))
    for wx in (x - 50 * s, x + 50 * s): cv.ell(wx - 14 * s, y + 18 * s, wx + 14 * s, y + 48 * s, (30, 32, 40), OUT, 2.5)
    cv.ln([(x + 80 * s, y - 70 * s), (x + 130 * s, y - 100 * s)], (120, 126, 140), 8 * s)
@elem
def e_mexico(cv, x, y, s, a, pins=(), hi=None, **k):
    poly = [(130, 400), (230, 404), (330, 420), (440, 430), (520, 424), (540, 470), (574, 540), (600, 620), (570, 690), (610, 750), (680, 790), (690, 880), (590, 880), (520, 830), (430, 860), (350, 820), (260, 720), (200, 640), (150, 560), (180, 500), (140, 450)]
    ox, oy = x - 400, y - 640; P = lambda pt: (x + (pt[0] - 400) * s, y + (pt[1] - 640) * s)
    cv.poly([P((px + 6, py + 10)) for px, py in poly], (0, 0, 0, 90)); cv.poly([P(pt) for pt in poly], (42, 92, 76)); cv.ln([P(pt) for pt in poly + [poly[0]]], (160, 230, 190), 4)
    baja = [(100, 430), (140, 440), (220, 640), (190, 660), (120, 540)]; cv.poly([P(pt) for pt in baja], (42, 92, 76)); cv.ln([P(pt) for pt in baja + [baja[0]]], (160, 230, 190), 4)
    if hi: hp = [(190, 470), (260, 480), (270, 580), (200, 600)]; cv.poly([P(pt) for pt in hp], (246, 198, 66, 120)); cv.tx(*P((230, 540)), 'SINALOA', int(17 * s), (255, 255, 255))
    for i, (nm, px, py, t0, col) in enumerate(pins):
        if a < t0: continue
        kk = clamp((a - t0) / 0.4); X, Y = P((px, py)); Y -= (1 - eo(kk)) * 80
        spr(cv, glow(40 * s, col, 120, 1.6), X - 40 * s, Y - 40 * s); cv.poly([(X, Y), (X - 14 * s, Y - 34 * s), (X + 14 * s, Y - 34 * s)], col); cv.ell(X - 14 * s, Y - 48 * s, X + 14 * s, Y - 20 * s, col, OUT, 2.5); cv.ell(X - 5 * s, Y - 39 * s, X + 5 * s, Y - 29 * s, (255, 255, 255))
        cv.tx(X, Y + 18 * s, nm, int(19 * s), (255, 255, 255), sh=(0, 0, 0, 200))
@elem
def e_tunnel(cv, x, y, s, a, prog=1.0, **k):
    ox, oy = x - 360, y - 640
    cv.rr(0, 520 + oy, 720, 1300, 0, (84, 60, 44), None)
    for i in range(7): cv.rr(0, 560 + oy + i * 90, 720, 560 + oy + i * 90 + 44, 0, (96 + i * 3, 68 + i * 2, 50), None)
    cv.rr(0, 480 + oy, 720, 540 + oy, 0, (60, 120, 70), None); cv.ln([(0, 540 + oy), (720, 540 + oy)], (30, 70, 40), 4)
    cv.rr(40, 330 + oy, 250, 540 + oy, 4, (70, 76, 92), OUT, 4); cv.tx(145, 440 + oy, 'PRISIÓN', 24, (255, 255, 255)); cv.rr(110, 450 + oy, 180, 540 + oy, 3, (22, 24, 32), OUT, 3)
    cv.rr(560, 400 + oy, 700, 540 + oy, 4, (196, 170, 130), OUT, 4); cv.poly([(540, 400 + oy), (630, 340 + oy), (720, 400 + oy)], (140, 70, 50)); cv.tx(630, 470 + oy, 'CASA', 22, (60, 40, 20))
    cv.rr(140, 540 + oy, 170, 880 + oy, 2, (30, 20, 14), OUT, 2.5)
    ex = lerp(155, 585, eo(clamp(prog))); cv.rr(140, 850 + oy, ex + 20, 890 + oy, 6, (30, 20, 14), OUT, 2.5); cv.rr(ex - 10, 540 + oy, ex + 20, 890 + oy, 2, (30, 20, 14), None) if prog > 0.95 else None
    for i in range(int((ex - 160) / 46)): lx = 180 + i * 46; spr(cv, glow(26, (255, 226, 150), int(150 + 60 * math.sin(a * 5 + i)), 1.6), lx - 26, 868 + oy - 26); cv.ell(lx - 4, 864 + oy, lx + 4, 872 + oy, (255, 240, 180))
    cv.ln([(150, 882 + oy), (ex + 10, 882 + oy)], (170, 176, 190), 4)
@elem
def e_moto(cv, x, y, s, a, **k):
    cv.ell(x - 50 * s, y + 14 * s, x + 50 * s, y + 30 * s, (0, 0, 0, 70)); cv.rr(x - 50 * s, y - 20 * s, x + 50 * s, y + 6 * s, 6, (60, 70, 96), OUT, 3); cv.rr(x - 30 * s, y - 52 * s, x + 20 * s, y - 20 * s, 6, (40, 44, 60), OUT, 3)
    for wx in (x - 36 * s, x + 36 * s): cv.ell(wx - 12 * s, y + 4 * s, wx + 12 * s, y + 28 * s, (20, 22, 30), OUT, 2.5); cv.ell(wx - 4 * s, y + 12 * s, wx + 4 * s, y + 20 * s, (180, 184, 196))
    cv.ell(x - 14 * s, y - 84 * s, x + 8 * s, y - 56 * s, (200, 160, 130), OUT, 2.5); spr(cv, glow(50 * s, (255, 240, 190), 110, 1.8), x + 40 * s - 50 * s, y - 20 * s - 50 * s)
@elem
def e_news(cv, x, y, s, a, head='¡SE FUGÓ!', rot=-4, **k):
    paste_rot(cv, paper_sprite(380, 300, head, 40, lines=5, seal=False), x, y, rot + math.sin(a * 3) * 1.5, s)
@elem
def e_cuffs(cv, x, y, s, a, **k):
    for sx in (-1, 1): cv.ell(x + sx * 40 * s - 36 * s, y - 36 * s, x + sx * 40 * s + 36 * s, y + 36 * s, None, (200, 206, 220), 10 * s)
    cv.ln([(x - 6 * s, y), (x + 6 * s, y)], (200, 206, 220), 10 * s)
@elem
def e_mountain(cv, x, y, s, a, **k):
    for (mx, h, c) in ((120, 520, (60, 70, 96)), (360, 640, (72, 84, 112)), (600, 480, (56, 64, 90))):
        cv.poly([(mx - 300 * s, y), (mx, y - h * s), (mx + 300 * s, y)], c); cv.poly([(mx - 70 * s, y - h * s + 140 * s), (mx, y - h * s), (mx + 70 * s, y - h * s + 140 * s), (mx + 20 * s, y - h * s + 120 * s), (mx - 20 * s, y - h * s + 150 * s)], (235, 240, 250))
@elem
def e_cal2(cv, x, y, s, a, month='ENERO 2001', hi=(), days=31, start=2, **k):
    cv.rr(x - 220 * s, y - 190 * s, x + 220 * s, y + 190 * s, 18, (246, 242, 230), OUT, 4); cv.rr(x - 220 * s, y - 190 * s, x + 220 * s, y - 110 * s, 18, (190, 40, 44), OUT, 4); cv.tx(x, y - 150 * s, month, int(36 * s), (255, 255, 255))
    for i in range(days):
        c, r = (i + start) % 7, (i + start) // 7; px = x - 180 * s + c * 60 * s; py = y - 70 * s + r * 52 * s; d = i + 1; on = d in hi and a > 1.0
        if on: cv.ell(px - 24 * s, py - 24 * s, px + 24 * s, py + 24 * s, RD + (int(255 * min((a - 1.0) / 0.4, 1)),), None)
        cv.tx(px, py, str(d), int(24 * s), (255, 255, 255) if on else (60, 60, 70))
@elem
def e_pass(cv, x, y, s, a, **k): pass
@elem
def e_plane(cv, x, y, s, a, **k):
    cv.ell(x - 100 * s, y - 14 * s, x + 100 * s, y + 14 * s, (230, 234, 244), OUT, 3.5); cv.poly([(x - 20 * s, y), (x - 70 * s, y - 80 * s), (x - 40 * s, y - 80 * s), (x + 30 * s, y)], (200, 206, 220)); cv.poly([(x - 20 * s, y), (x - 70 * s, y + 80 * s), (x - 40 * s, y + 80 * s), (x + 30 * s, y)], (190, 196, 210)); cv.poly([(x - 100 * s, y - 4 * s), (x - 120 * s, y - 40 * s), (x - 96 * s, y - 4 * s)], (200, 206, 220))
@elem
def e_flag(cv, x, y, s, a, **k):
    cv.rr(x - 120 * s, y - 80 * s, x + 120 * s, y + 80 * s, 6, (240, 240, 246), OUT, 3.5)
    for i in range(7): cv.rr(x - 120 * s, y - 80 * s + i * 23 * s, x + 120 * s, y - 80 * s + (i + 0.5) * 23 * s * 1.0, 0, (190, 40, 50), None)
    cv.rr(x - 120 * s, y - 80 * s, x - 10 * s, y + 6 * s, 0, (40, 60, 130), None)

# ---------------- escenas ----------------
SEG = [
# 0 gancho
[Sh('night', [I('tower', 130, 1100, 1.2, par=.4), I('tower', 600, 1060, 1.0, par=.3), I('wire', 360, 1110, w=900), I('prison', 360, 1100, 1.0, z=-1), I('heli', 360, 480, 1.0, mv=[(0, 800, 420), (4, 100, 500)]), I('label', 360, 330, text='LAS FUGAS DE EL CHAPO', col=RD, t=0.6)], ('rain', 'fog', 'dust'), PUSH),
 Sh('dark', [I('walker', 360, 1000, 2.1, jack=(34, 40, 36), hatc=(30, 34, 30), mv=[(0, 300, 1000), (4, 420, 1000)]), I('big', 360, 500, text='DOS', col=GOLD, size=170, t=0.2, sub='FUGAS DE PRISIÓN'), I('orb', 360, 640, r=300, al=70, col=(255, 200, 120))], ('dust', 'rays'), PULL, at='sino'),
 Sh('dark', [I('news', 360, 700, 1.4, head='¡SE FUGÓ!'), I('news', 190, 960, 0.9, head='FUGA', rot=8, t=0.4), I('news', 540, 520, 0.9, head='ALERTA', rot=-10, t=0.6)], ('dust',), (1.3, 1.1, .5, .5, .5, .5), at=0.72)],
# 1 presentación
[Sh('night', [I('mexico', 360, 700, 1.1, pins=(), hi=True), I('label', 360, 330, text='MÉXICO · CÁRTEL DE SINALOA', t=0.3), I('chip', 360, 1170, text='JOAQUÍN GUZMÁN LOERA · «EL CHAPO»', col=(255, 255, 255), t='Joaquín')], ('dust', 'sparkle'), PUSH),
 Sh('dark', [I('walker', 360, 1040, 2.4, jack=(34, 40, 36), hatc=(30, 34, 30), turn=1.0, mood='n'), I('orb', 360, 700, r=260, al=60, col=(255, 200, 120)), I('chip', 360, 380, text='LÍDER DE SINALOA', col=GOLD, t='líderes')], ('dust', 'fog'), PULL, at='líderes')],
# 2 1993 captura, Puente Grande
[Sh('night', [I('police', 160, 760, 1.2), I('police', 580, 820, 1.0), I('cuffs', 360, 800, 2.0, t=0.6), I('cal2', 360, 460, 0.55, month='ENERO 1993', hi=()), I('label', 360, 330, text='GUATEMALA · 1993', col=(255, 255, 255), t=0.3)], ('rain', 'dust'), PUSH),
 Sh('night', [I('mexico', 360, 700, 1.05, pins=[('PUENTE GRANDE', 300, 700, 1.0, RD)], hi=False), I('label', 360, 330, text='MÁXIMA SEGURIDAD', col=RD, t=0.3)], ('dust',), PULL, at='penal'),
 Sh('night', [I('prison', 360, 1000, 1.2), I('tower', 80, 1040, 1.1), I('tower', 640, 1040, 1.1), I('wire', 360, 1030), I('chip', 360, 360, text='PENAL DE PUENTE GRANDE · JALISCO', col=GOLD, t=0.3)], ('fog', 'dust'), UP, at='Jalisco')],
# 3 enero 2001
[Sh('dark', [I('cal2', 360, 650, 0.95, month='ENERO 2001', hi=(19,), start=1), I('label', 360, 330, text='ENERO · 2001', col=GOLD, t=0.3), I('counter', 360, 1130, 0.7, to=8, dur=2.0, post=' AÑOS PRESO', size=64, sub='TIEMPO EN PRISIÓN')], ('dust',), PUSH),
 Sh('dark', [I('cell', 360, 700, 1.0), I('cellbars', 360, 700, 1.0, z=3), I('chip', 360, 330, text='CELDA VACÍA', col=RD, t=0.5)], ('dust', 'scan'), PULL, at='desapareció'),
 Sh('room', [I('cart', -100, 1000, 1.5, mv=[(0, -100, 1000), (5.2, 800, 1000)], par=.2), I('walker', -300, 1010, 2.0, mv=[(0, -300, 1010), (5.2, 600, 1010)], jack=(50, 70, 110), hatc=(50, 70, 110), turn=0.8), I('chip', 360, 340, text='LA VERSIÓN MÁS REPETIDA', col=(255, 255, 255), t='versión'), I('chip', 360, 440, text='CARRITO DE LAVANDERÍA', col=GOLD, t='carrito')], ('dust',), PANR, at='Según')],
# 4 investigación
[Sh('dark', [I('doc', 220, 760, 0.8, title='INVESTIGACIÓN', t=0.3), I('doc', 500, 820, 0.8, title='FUNCIONARIOS', t=0.8), I('magnifier', 360, 840, 1.4, mv=[(0, 500, 900), (3, 260, 780)]), I('label', 360, 330, text='FUNCIONARIOS INVESTIGADOS', col=GOLD, t=0.3)], ('dust',), PUSH),
 Sh('night', [I('heli', 220, 480, 1.0, mv=[(0, 100, 500), (5, 640, 420)]), I('heli', 560, 640, 0.8, mv=[(0, 800, 640), (5, 100, 560)]), I('mexico', 360, 960, 0.7, pins=[('', 300, 700, 0.5, RD), ('', 240, 640, 1.2, RD), ('', 360, 760, 1.8, RD)]), I('label', 360, 330, text='LA BÚSQUEDA', col=RD, t=0.3)], ('fog', 'dust'), PULL, at='búsquedas')],
# 5 prófugo / captura 2014
[Sh('dark', [I('counter', 360, 640, 1.0, frm=2001, to=2014, fmt='{}', dur=4.0, sub='AÑOS EN LIBERTAD', size=100), I('chip', 360, 330, text='MÁS DE UNA DÉCADA PRÓFUGO', col=GOLD, t=0.3)], ('dust', 'sparkle'), PUSH),
 Sh('night', [I('mexico', 360, 700, 1.0, pins=[('MAZATLÁN', 240, 640, 0.6, RD)]), I('police', 580, 380, 1.0), I('label', 360, 330, text='FEBRERO · 2014', col=(255, 255, 255), t=0.3), I('chip', 360, 1170, text='CAPTURADO EN MAZATLÁN', col=GOLD, t='Mazatlán')], ('dust',), PULL, at='febrero')],
# 6 Altiplano
[Sh('night', [I('prison', 360, 1020, 1.25), I('tower', 70, 1060, 1.2), I('tower', 650, 1060, 1.2), I('wire', 360, 1040), I('label', 360, 330, text='EL ALTIPLANO', col=RD, t=0.3), I('chip', 360, 1200, text='MÁXIMA SEGURIDAD', col=GOLD, t='vigiladas')], ('rain', 'fog', 'dust'), UP),
 Sh('dark', [I('cell', 360, 700, 1.0), I('cellbars', 360, 700, 1.0, z=3), I('viewfinder', 360, 640, 1.0, z=4), I('chip', 360, 330, text='CÁMARAS EN LA CELDA', col=(255, 255, 255), t='cámaras')], ('scan',), PUSH, at='cámaras'),
 Sh('dark', [I('cross', 360, 700, 3.0, t='imposible'), I('big', 360, 420, text='¿ESCAPAR?', col=(255, 255, 255), size=84, t=0.2), I('walker', 180, 1000, 1.8, mv=[(0, 120, 1000), (4, 560, 1000)], jack=(30, 40, 70), hatc=(30, 40, 70)), I('walker', 600, 1000, 1.8, mv=[(0, 640, 1000), (4, 200, 1000)], jack=(30, 40, 70), hatc=(30, 40, 70), turn=-0.7)], ('dust',), PULL, at='imposible')],
# 7 julio 2015 ducha
[Sh('dark', [I('cal2', 360, 640, 0.9, month='JULIO 2015', hi=(11,), start=3, out=2.2), I('cell', 360, 700, 1.0, t=2.0), I('walker', 160, 1020, 1.6, t=2.0, mv=[(0.4, 160, 1020), (3.0, 520, 1020)], jack=(34, 40, 36), hatc=(30, 34, 30)), I('cellbars', 360, 700, 1.0, z=3, t=2.0), I('viewfinder', 360, 640, 1.0, z=4, t=2.0), I('label', 360, 330, text='11 · JULIO · 2015', col=RD, t=0.3)], ('scan',), PANR),
 Sh('dark', [I('cell', 360, 700, 1.0, hole=True, hole_t=0.4), I('cellbars', 360, 700, 1.0, z=3), I('viewfinder', 360, 640, 1.0, z=4), I('chip', 360, 330, text='DESAPARECE DE LAS CÁMARAS', col=RD, t='desapareció'), I('chip', 360, 1190, text='UN HUECO BAJO LA DUCHA', col=GOLD, t='hueco')], ('scan',), (1.35, 1.7, .72, .72, .8, .9), at='desapareció')],
# 8 túnel
[Sh('dark', [I('tunnel', 360, 640, 1.0, prog=1.0, mv=[(0, 360, 640)]), I('moto', 180, 860, 1.4, mv=[(1.0, 170, 862), (6.0, 580, 862)]), I('label', 360, 330, text='TÚNEL DE +1,5 KM', col=GOLD, t=0.3), I('chip', 360, 1120, text='ILUMINACIÓN · VENTILACIÓN · RIELES', col=(255, 255, 255), t='iluminación')], ('dust',), (1.15, 1.3, .3, .8, .5, .6)),
 Sh('dark', [I('counter', 360, 640, 1.0, to=1500, dur=3.5, post=' M', sub='LONGITUD APROXIMADA', size=100), I('moto', 360, 1000, 2.0, bob=(4, 8)), I('chip', 360, 330, text='MOTO ADAPTADA SOBRE RIELES', col=GOLD, t='moto')], ('dust', 'sparkle'), PUSH, at='rieles')],
# 9 casa en construcción
[Sh('day', [I('building', 360, 1100, 1.3, w=300, h=300, glow_win=False), I('chip', 360, 330, text='CASA EN CONSTRUCCIÓN', col=GOLD, t=0.3), I('walker', 120, 1130, 1.6, mv=[(0, 120, 1130), (3.5, 360, 1130)], jack=(34, 40, 36), hatc=(30, 34, 30))], ('dust',), PUSH),
 Sh('dark', [I('cal2', 360, 640, 0.8, month='2014 – 2015', hi=(), days=0), I('chip', 360, 330, text='MESES DE TRABAJO', col=(255, 255, 255), t='meses'), I('chip', 360, 1160, text='MUCHO DINERO', col=GOLD, t='dinero')], ('dust', 'sparkle'), PULL, at='Cavarlo')],
# 10 escándalo y recaptura
[Sh('dark', [I('news', 220, 640, 1.0, head='ESCÁNDALO'), I('news', 520, 880, 1.0, head='FUGA', rot=9), I('news', 300, 1000, 0.7, head='BUSCAN', rot=-8), I('label', 360, 330, text='ESCÁNDALO INTERNACIONAL', col=RD, t=0.3)], ('dust',), PUSH),
 Sh('night', [I('mexico', 360, 700, 1.0, pins=[('LOS MOCHIS', 210, 540, 0.5, RD)]), I('police', 160, 400, 1.2), I('label', 360, 330, text='ENERO · 2016', col=(255, 255, 255), t=0.3), I('chip', 360, 1170, text='RECAPTURADO EN LOS MOCHIS', col=GOLD, t='Mochis')], ('dust',), PULL, at='Meses')],
# 11 extradición y juicio
[Sh('night', [I('mexico', 360, 1000, 0.8, pins=()), I('plane', 100, 660, 1.6, mv=[(0, 120, 760), (4, 600, 460)]), I('flag', 560, 420, 0.9, t=1.5), I('label', 360, 330, text='EXTRADITADO · 2017', col=GOLD, t=0.3)], ('dust',), PUSH),
 Sh('room', [I('gavel', 360, 700, 1.6), I('stamp', 360, 1020, text='CULPABLE', size=70, t='culpable'), I('label', 360, 330, text='NUEVA YORK · 2019', col=(255, 255, 255), t=0.3)], ('dust', 'rays'), PULL, at='culpable')],
# 12 condena
[Sh('dark', [I('stamp', 360, 560, text='CADENA PERPETUA', size=44, t=0.3), I('gavel', 360, 960, 1.2, t=0.2)], ('dust', 'rays'), PUSH),
 Sh('day', [I('mountain', 360, 940, 1.0), I('prison', 360, 1030, 0.9), I('wire', 360, 1040), I('label', 360, 330, text='COLORADO · MÁXIMA SEGURIDAD', col=(255, 255, 255), t=0.3)], ('snow', 'dust'), UP, at='Colorado')],
# 13 resumen
[Sh('dark', [I('card', 190, 640, 0.9, text='CARRITO', icon='cart', t='lavandería'), I('card', 530, 640, 0.9, text='TÚNEL', icon='moto', t='túnel'), I('big', 360, 1000, text='¿Y LA FAMA?', col=(255, 255, 255), size=64, t='fama'), I('chip', 360, 1180, text='NO LO SALVÓ DE LA CÁRCEL', col=GOLD, t='cárcel')], ('dust', 'scan'), PUSH)],
# 14 loop
[Sh('dark', [I('cell', 360, 700, 1.0, hole=True, hole_t=0.4), I('cellbars', 360, 700, 1.0, z=3), I('big', 360, 380, text='DEBAJO DE UNA DUCHA', col=GOLD, size=52, t='ducha')], ('dust', 'scan'), (1.12, 1.6, .5, .72, .5, .85))],
]

if __name__ == '__main__': run(SEG, KEYS)
