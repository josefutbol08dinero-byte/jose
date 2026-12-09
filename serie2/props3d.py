"""Objetos 3D de lujo pintados por código (jet, superyate, helicóptero, superdeportivo) con el motor r3d."""
import math
import numpy as np
from PIL import Image, ImageDraw
import r3d
from r3d import Scene, mask

def E(d, k, x0, y0, x1, y1): d.ellipse([x0 * k, y0 * k, x1 * k, y1 * k], fill=255)
def P(d, k, pts): d.polygon([(x * k, y * k) for x, y in pts], fill=255)
def RR(d, k, x0, y0, x1, y1, r): d.rounded_rectangle([x0 * k, y0 * k, x1 * k, y1 * k], radius=r * k, fill=255)
def A(col, W, H): return np.broadcast_to(np.array(col, np.float32), (H, W, 3)).copy()

def car(col=(220, 30, 40)):
    """Superdeportivo de perfil mirando a la derecha (1000x420)."""
    W, H = 1000, 420; s = Scene(W, H)
    body = (r3d.soft(mask(W, H, lambda d, k: P(d, k, [(30, 300), (48, 238), (190, 206), (370, 150), (560, 136), (730, 190), (910, 214), (968, 252), (972, 312), (900, 336), (60, 336)])), 6) > .5).astype(np.float32)
    s.add(body, col, z=0, R=70, spec=.9)
    s.paint(mask(W, H, lambda d, k: P(d, k, [(392, 160), (556, 148), (690, 196), (360, 204)])), (34, 40, 54), 1, 1)       # cristal
    s.paint(mask(W, H, lambda d, k: P(d, k, [(420, 160), (470, 157), (420, 200), (380, 202)])), (120, 140, 170), .6, 2)  # reflejo
    s.mul(mask(W, H, lambda d, k: d.line([(60 * k, 262 * k), (950 * k, 262 * k)], fill=255, width=int(6 * k))), .5, 2)  # línea de carrocería
    s.paint(mask(W, H, lambda d, k: P(d, k, [(915, 228), (966, 250), (962, 268), (920, 252)])), (255, 250, 220), 1, 1)    # faro
    s.paint(mask(W, H, lambda d, k: RR(d, k, 34, 244, 70, 268, 6)), (230, 30, 30), 1, 1)                                   # piloto
    s.paint(mask(W, H, lambda d, k: P(d, k, [(560, 250), (680, 250), (660, 290), (580, 290)])), tuple(int(c * .25) for c in col), .8, 2)  # toma de aire
    for wx in (225, 790):
        s.mul(mask(W, H, lambda d, k, wx=wx: E(d, k, wx - 96, 226, wx + 96, 418)), .9, 3)
        s.add(mask(W, H, lambda d, k, wx=wx: E(d, k, wx - 78, 244, wx + 78, 400)), (26, 26, 30), z=40, R=30, spec=.3)
        s.add(mask(W, H, lambda d, k, wx=wx: E(d, k, wx - 50, 272, wx + 50, 372)), (196, 198, 208), z=60, R=14, spec=1.0)
        for a in range(5):
            ang = a / 5 * math.tau
            s.paint(mask(W, H, lambda d, k, wx=wx, ang=ang: d.line([(wx * k, 322 * k), ((wx + math.cos(ang) * 44) * k, (322 + math.sin(ang) * 44) * k)], fill=255, width=int(12 * k))), (60, 60, 68), 1, 1)
        s.paint(mask(W, H, lambda d, k, wx=wx: E(d, k, wx - 12, 310, wx + 12, 334)), (40, 40, 44), 1, 1)
    return s.render()

def jet():
    """Jet privado de perfil mirando a la izquierda (1600x560)."""
    W, H = 1600, 560; s = Scene(W, H); WH = (244, 245, 248)
    s.add(mask(W, H, lambda d, k: P(d, k, [(1290, 220), (1400, 40), (1520, 36), (1500, 70), (1470, 230)])), WH, z=0, R=30, spec=.4)       # deriva
    s.add(mask(W, H, lambda d, k: P(d, k, [(1380, 60), (1560, 52), (1560, 78), (1390, 84)])), WH, z=10, R=12, spec=.4)                     # estabilizador
    fus = (r3d.soft(mask(W, H, lambda d, k: [E(d, k, 30, 196, 420, 398), d.rectangle([220 * k, 196 * k, 1300 * k, 398 * k], fill=255),
                                                P(d, k, [(1290, 196), (1290, 398), (1460, 300), (1530, 250), (1520, 220)])]), 8) > .5).astype(np.float32)
    s.add(fus, WH, z=20, R=105, spec=.55)
    s.paint(mask(W, H, lambda d, k: d.rectangle([60 * k, 330 * k, 1480 * k, 346 * k], fill=255)) * fus, (200, 160, 70), 1, 1)           # franja dorada
    s.paint(mask(W, H, lambda d, k: d.rectangle([60 * k, 350 * k, 1480 * k, 356 * k], fill=255)) * fus, (40, 46, 64), 1, 1)
    s.paint(mask(W, H, lambda d, k: P(d, k, [(70, 250), (180, 222), (230, 226), (200, 262), (90, 268)])), (30, 36, 50), 1, 1)           # cabina
    for i in range(9):
        x = 380 + i * 86
        s.paint(mask(W, H, lambda d, k, x=x: RR(d, k, x, 248, x + 44, 292, 18)), (34, 42, 58), 1, 1)
        s.paint(mask(W, H, lambda d, k, x=x: RR(d, k, x + 6, 252, x + 18, 270, 6)), (150, 170, 200), .8, 1)
    s.mul(mask(W, H, lambda d, k: RR(d, k, 300, 236, 362, 340, 8)), .35, 2)                                                            # puerta
    s.add(mask(W, H, lambda d, k: RR(d, k, 1040, 140, 1330, 232, 46)), WH, z=150, R=46, spec=.5)                                       # motor
    s.paint(mask(W, H, lambda d, k: E(d, k, 1030, 146, 1070, 226)), (40, 40, 48), 1, 1)
    s.add(mask(W, H, lambda d, k: P(d, k, [(640, 346), (980, 346), (1130, 420), (900, 420)])), (220, 222, 228), z=180, R=16, spec=.4)   # ala
    for gx in (280, 980):
        s.add(mask(W, H, lambda d, k, gx=gx: d.rectangle([(gx - 8) * k, 390 * k, (gx + 8) * k, 480 * k], fill=255)), (90, 90, 100), z=0, R=6)
        s.add(mask(W, H, lambda d, k, gx=gx: E(d, k, gx - 40, 460, gx + 40, 540)), (26, 26, 30), z=10, R=24, spec=.3)
    return s.render()

def helicopter():
    W, H = 700, 360; s = Scene(W, H)
    s.add(mask(W, H, lambda d, k: P(d, k, [(330, 170), (660, 150), (680, 110), (700, 110), (690, 200), (340, 220)])), (40, 44, 58), z=0, R=16, spec=.5)
    s.add(mask(W, H, lambda d, k: E(d, k, 60, 90, 400, 280)), (40, 44, 58), z=10, R=90, spec=.7)
    s.paint(mask(W, H, lambda d, k: P(d, k, [(70, 170), (150, 110), (230, 110), (220, 190), (80, 200)])), (120, 170, 210), .9, 2)
    s.add(mask(W, H, lambda d, k: d.rectangle([200 * k, 50 * k, 220 * k, 100 * k], fill=255)), (30, 30, 34), z=40, R=8)
    s.add(mask(W, H, lambda d, k: RR(d, k, 0, 40, 520, 56, 8)), (30, 30, 34), z=60, R=6)
    for x in (120, 320): s.add(mask(W, H, lambda d, k, x=x: d.rectangle([x * k, 270 * k, (x + 12) * k, 320 * k], fill=255)), (30, 30, 34), z=0, R=6)
    s.add(mask(W, H, lambda d, k: RR(d, k, 70, 310, 400, 330, 10)), (30, 30, 34), z=0, R=8)
    return s.render()

def yacht():
    """Superyate de perfil mirando a la derecha, con helipuerto a popa (1800x760)."""
    W, H = 1800, 760; s = Scene(W, H); WH = (246, 246, 244); GL = (34, 46, 64)
    hull = (r3d.soft(mask(W, H, lambda d, k: P(d, k, [(40, 470), (1640, 450), (1790, 410), (1660, 680), (220, 690), (90, 600)])), 6) > .5).astype(np.float32)
    s.add(hull, WH, z=0, R=60, spec=.6)
    s.paint(mask(W, H, lambda d, k: P(d, k, [(110, 610), (1680, 600), (1660, 680), (220, 690)])) * hull, (30, 40, 70), 1, 1)           # casco oscuro
    s.paint(mask(W, H, lambda d, k: P(d, k, [(160, 530), (1650, 512), (1652, 528), (160, 548)])), GL, 1, 1)                              # ojos de buey
    decks = [[(300, 470), (1560, 452), (1480, 330), (420, 330)], [(480, 330), (1380, 330), (1300, 220), (580, 220)], [(700, 220), (1150, 220), (1090, 140), (760, 140)]]
    for i, dk in enumerate(decks):
        dm = mask(W, H, lambda d, k, dk=dk: P(d, k, dk))
        s.add(dm, WH, z=30 + i * 30, R=30, spec=.5)
        (x0, y0), (x1, y1) = dk[0], dk[1]; yb = y0 - (y0 - dk[3][1]) * .62
        s.paint(mask(W, H, lambda d, k, dk=dk, yb=yb: P(d, k, [(dk[3][0] + 20, dk[3][1] + 22), (dk[2][0] - 10, dk[2][1] + 22), (dk[1][0] - 60, yb + 26), (dk[0][0] + 60, yb + 26)])), GL, 1, 1)
        s.mul(mask(W, H, lambda d, k, dk=dk: d.rectangle([dk[0][0] * k, (dk[0][1] - 8) * k, dk[1][0] * k, (dk[0][1] + 4) * k], fill=255)), .4, 3)
    s.add(mask(W, H, lambda d, k: P(d, k, [(40, 470), (420, 470), (400, 440), (60, 440)])), (210, 214, 220), z=40, R=10, spec=.4)       # helipuerto
    s.paint(mask(W, H, lambda d, k: d.rectangle([60 * k, 452 * k, 400 * k, 460 * k], fill=255)), (240, 200, 60), 1, 1)
    s.add(mask(W, H, lambda d, k: [d.rectangle([915 * k, 40 * k, 935 * k, 140 * k], fill=255), RR(d, k, 860, 60, 990, 84, 10)]), (230, 230, 232), z=150, R=10, spec=.5)
    s.add(mask(W, H, lambda d, k: E(d, k, 880, 0, 970, 56)), (240, 240, 242), z=160, R=30, spec=.6)                                     # radomo
    im = s.render()
    hc = helicopter(); hc = hc.resize((int(hc.width * .52), int(hc.height * .52)), Image.LANCZOS)
    im.alpha_composite(hc, (60, 440 - hc.height + 6))
    return im
