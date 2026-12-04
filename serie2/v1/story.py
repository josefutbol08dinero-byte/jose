import sys; sys.path.insert(0, '/home/user/jose/serie2')
from kit import *
import kit
O = old('v1_diamantes')
BLUE = (150, 225, 255); GR = (110, 230, 150); RD = (236, 60, 54)
KEYS = {'diamantes', 'fortuna', 'bóveda', 'notarbartolo', 'cien', 'millones', 'diez', 'capas', 'cinco', 'cajas', 'basura', 'detenidos', 'robo', 'increíble', 'amberes', 'cárcel', 'años', 'bolígrafo', 'cámara', 'misterio', 'laca', 'espuma'}
_K = {'t', 'out', 'mv', 'bob', 'z', 'par', 'pop', 'ph', 'ease', 'shrink'}
def I(e, x=360, y=640, s=1.0, **a): d = {'e': e, 'x': x, 'y': y, 's': s, 'kw': {}}; [d.update({k: v}) if k in _K else d['kw'].update({k: v}) for k, v in a.items()]; return d
def Sh(bg, items, fx=(), cam=None, at=None, tr=None): d = {'bg': bg, 'items': items, 'fx': fx}; d.update({k: v for k, v in (('cam', cam), ('at', at), ('tr', tr)) if v is not None}); return d
PUSH = (1.1, 1.28, .5, .5, .5, .5); PULL = (1.3, 1.12, .5, .5, .5, .5); PANR = (1.22, 1.22, .3, .7, .5, .5); PANL = (1.22, 1.22, .7, .3, .5, .5); UP = (1.2, 1.2, .5, .5, .75, .3); DOWN = (1.2, 1.2, .5, .5, .3, .75)

# ---------------- elementos propios ----------------
@elem
def e_gem(cv, x, y, s, a, r=120, col=BLUE, sp=1.0, **k): O.gem(cv, x, y, r * s, col, 0, sp, a)
@elem
def e_pedestal(cv, x, y, s, a, **k):
    cv.ell(x - 230 * s, y + 20 * s, x + 230 * s, y + 140 * s, (0, 0, 0, 110)); cv.ell(x - 210 * s, y - 10 * s, x + 210 * s, y + 110 * s, (84, 22, 50), OUT, 3); cv.ell(x - 190 * s, y - 20 * s, x + 190 * s, y + 80 * s, (126, 34, 74)); cv.ell(x - 150 * s, y - 14 * s, x + 60 * s, y + 24 * s, (255, 255, 255, 34))
@elem
def e_vault(cv, x, y, s, a, R=300, n=10, rate=0.0, swing=0.0, sw_t=None, **k):
    nn = n if not rate else min(10, int(a * rate) + 1)
    sg = swing if sw_t is None else eio(clamp((a - sw_t) / 2.2))
    O.vault_door(cv, x, y, R * s, nn, a, sg)
@elem
def e_building(cv, x, y, s, a, w=300, h=620, vault=False, sign='', glow_win=True, **k):
    cv.rr(x - w / 2 * s, y - h * s, x + w / 2 * s, y, 8, (28, 38, 60), OUT, 4); cv.rr(x - w / 2 * s, y - h * s, x + w / 2 * s, y - h * s + 12 * s, 4, (255, 255, 255, 44))
    for wy in range(int(y - h * s + 50 * s), int(y - 90 * s), int(62 * s)):
        for wx in range(int(x - w / 2 * s + 24 * s), int(x + w / 2 * s - 40 * s), int(50 * s)):
            on = (wx * 7 + wy * 3) % 5 != 0; cv.rr(wx, wy, wx + 28 * s, wy + 36 * s, 3, (255, 214, 120, int(190 + 50 * math.sin(a * 1.4 + wx))) if on else (24, 30, 46), OUT, 1.5)
    cv.rr(x - 40 * s, y - 80 * s, x + 40 * s, y, 4, (110, 70, 44), OUT, 3)
    if sign: cv.rr(x - 130 * s, y - h * s - 60 * s, x + 130 * s, y - h * s - 6 * s, 10, (8, 10, 16), GOLD, 3); spr(cv, glow(150 * s, GOLD, 80, 2), x - 150 * s, y - h * s - 33 * s - 150 * s); cv.tx(x, y - h * s - 33 * s, sign, int(26 * s), GOLD)
    if vault:
        cv.rr(x - w / 2 * s - 30, y, x + w / 2 * s + 30, y + 360 * s, 8, (14, 20, 32), OUT, 4); cv.ln([(x - w / 2 * s - 30, y), (x + w / 2 * s + 30, y)], (255, 255, 255, 70), 3)
        O.vault_door(cv, x, y + 190 * s, 120 * s, 10, a)
@elem
def e_walker(cv, x, y, s, a, jack=(30, 34, 48), hatc=(40, 44, 60), mood='n', arm='down', turn=0.7, **k): man2(cv, x, y, 0.55 * s, turn=turn, t=a, walk=1.0, mood=mood, arm=arm, jack=jack, hatc=hatc)
@elem
def e_crowd(cv, x, y, s, a, n=7, **k):
    for i in range(n): e_person(cv, x + (i - n / 2) * 78 * s, y + (i % 2) * 24, 1.1 * s, a + i * 0.3, (30 + i * 6, 36 + i * 4, 56 + i * 5), 0, i % 3 == 0)
@elem
def e_dial(cv, x, y, s, a, **k):
    cv.ell(x - 70 * s, y - 70 * s, x + 70 * s, y + 70 * s, (60, 66, 80), OUT, 4); cv.ell(x - 56 * s, y - 56 * s, x + 56 * s, y + 56 * s, (200, 204, 214), OUT, 2.5)
    for i in range(12): ang = i * 0.5236; cv.ln([(x + math.cos(ang) * 46 * s, y + math.sin(ang) * 46 * s), (x + math.cos(ang) * 54 * s, y + math.sin(ang) * 54 * s)], (40, 44, 56), 2.5)
    ang = a * 3; cv.ln([(x, y), (x + math.cos(ang) * 42 * s, y + math.sin(ang) * 42 * s)], RD, 5 * s); cv.ell(x - 8 * s, y - 8 * s, x + 8 * s, y + 8 * s, (30, 30, 40))
@elem
def e_thermo(cv, x, y, s, a, **k):
    for j in range(4): spr(cv, glow((50 + ((a * 40 + j * 20) % 60)) * s, (255, 90, 60), int(120 - ((a * 40 + j * 20) % 60) * 1.6), 1.8), x - 90 * s, y - 90 * s + 20 * s)
    cv.rr(x - 14 * s, y - 60 * s, x + 14 * s, y + 30 * s, 12 * s, (230, 232, 240), OUT, 3); cv.ell(x - 26 * s, y + 8 * s, x + 26 * s, y + 60 * s, RD, OUT, 3); cv.rr(x - 6 * s, y - 40 * s + 20 * s * math.sin(a * 2), x + 6 * s, y + 20 * s, 4, RD, None)
@elem
def e_laser(cv, x, y, s, a, **k):
    cv.rr(x - 90 * s, y - 70 * s, x - 60 * s, y + 70 * s, 4, (50, 56, 70), OUT, 2.5); cv.rr(x + 60 * s, y - 70 * s, x + 90 * s, y + 70 * s, 4, (50, 56, 70), OUT, 2.5)
    for j in range(5):
        yy = y - 56 * s + j * 28 * s + math.sin(a * 3 + j) * 4; cv.ln([(x - 60 * s, yy), (x + 60 * s, yy)], (255, 70, 70, 230), 3); spr(cv, glow(24 * s, (255, 60, 60), 90, 1.6), x - 24 * s, yy - 24 * s)
@elem
def e_bulb(cv, x, y, s, a, **k):
    spr(cv, glow(110 * s, (255, 236, 150), int(110 + 60 * math.sin(a * 3)), 1.8), x - 110 * s, y - 110 * s)
    cv.ell(x - 40 * s, y - 56 * s, x + 40 * s, y + 24 * s, (255, 240, 170), OUT, 3.5); cv.rr(x - 20 * s, y + 20 * s, x + 20 * s, y + 52 * s, 4, (150, 154, 168), OUT, 3)
    for i in range(8): ang = i * 0.785 + a; cv.ln([(x + math.cos(ang) * 56 * s, y - 16 * s + math.sin(ang) * 56 * s), (x + math.cos(ang) * 76 * s, y - 16 * s + math.sin(ang) * 76 * s)], (255, 240, 170), 4)
@elem
def e_cam(cv, x, y, s, a, **k):
    cv.rr(x - 60 * s, y - 36 * s, x + 50 * s, y + 36 * s, 10, (50, 56, 70), OUT, 3.5); cv.poly([(x + 50 * s, y - 14 * s), (x + 80 * s, y - 30 * s), (x + 80 * s, y + 30 * s), (x + 50 * s, y + 14 * s)], (64, 70, 86)); cv.ell(x - 20 * s, y - 16 * s, x + 20 * s, y + 24 * s, (20, 24, 34), (150, 225, 255), 3)
    cv.ell(x + 32 * s, y - 28 * s, x + 44 * s, y - 16 * s, (255, 50, 50, int(120 + 135 * (0.5 + 0.5 * math.sin(a * 8)))))
@elem
def e_card(cv, x, y, s, a, text='', icon='dial', col=GOLD, w=250, h=250, **k):
    cv.rr(x - w / 2 * s, y - h / 2 * s, x + w / 2 * s, y + h / 2 * s, 20, (8, 12, 18, 238), col, 3.5)
    E[icon](cv, x, y - 18 * s, s * 0.85, a); cv.tx(x, y + h / 2 * s - 34 * s, text, int(22 * s), col)
@elem
def e_pen(cv, x, y, s, a, rot=0, **k):
    cv.ln([(x - 130 * s, y + 40 * s), (x + 130 * s, y - 40 * s)], OUT, 28 * s); cv.ln([(x - 130 * s, y + 40 * s), (x + 110 * s, y - 33 * s)], (30, 40, 90), 20 * s); cv.ln([(x - 20 * s, y + 8 * s), (x + 110 * s, y - 33 * s)], (200, 204, 216), 8 * s)
    cv.ell(x + 108 * s, y - 52 * s, x + 142 * s, y - 20 * s, (20, 24, 34), (150, 225, 255), 3); spr(cv, glow(60 * s, (255, 60, 60), 120, 1.6), x + 120 * s - 60 * s, y - 36 * s - 60 * s)
@elem
def e_viewfinder(cv, x, y, s, a, **k):
    for (sx, sy) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        px, py = x + sx * 290 * s, y + sy * 440 * s; cv.ln([(px, py), (px - sx * 70, py)], (255, 255, 255, 230), 6); cv.ln([(px, py), (px, py - sy * 70)], (255, 255, 255, 230), 6)
    bl = 0.5 + 0.5 * math.sin(a * 8); cv.ell(x - 270 * s, y - 420 * s, x - 246 * s, y - 396 * s, (255, 50, 50, int(110 + 145 * bl))); cv.tx(x - 215 * s, y - 408 * s, 'REC', 26, (255, 255, 255, 230), a='lm')
    yy = y - 440 * s + (a * 180) % (880 * s); cv.rr(x - 290 * s, yy, x + 290 * s, yy + 6, 2, (120, 255, 160, 70), None)
@elem
def e_can(cv, x, y, s, a, spray=True, **k):
    cv.rr(x - 36 * s, y - 80 * s, x + 36 * s, y + 80 * s, 14, (180, 80, 160), OUT, 3.5); cv.rr(x - 20 * s, y - 106 * s, x + 20 * s, y - 80 * s, 6, (210, 214, 224), OUT, 3); cv.rr(x - 26 * s, y - 40 * s, x + 26 * s, y + 20 * s, 6, (255, 255, 255, 200)); cv.tx(x, y - 10 * s, 'LACA', int(15 * s), (120, 40, 100))
    if spray:
        for j in range(14):
            f = ((a * 1.4 + j / 14) % 1); px = x - 40 * s - f * 160 * s; py = y - 100 * s + math.sin(j) * 26 * s * f; spr(cv, glow((16 + f * 40) * s, (255, 220, 250), int(130 * (1 - f)), 1.8), px - (16 + f * 40) * s, py - (16 + f * 40) * s)
@elem
def e_sensor(cv, x, y, s, a, state='on', **k):
    cv.rr(x - 70 * s, y - 40 * s, x + 70 * s, y + 40 * s, 12, (210, 214, 224), OUT, 3.5); cv.ell(x - 28 * s, y - 28 * s, x + 28 * s, y + 28 * s, (30, 34, 44), OUT, 3)
    col = RD if state == 'on' else (80, 90, 100); cv.ell(x - 14 * s, y - 14 * s, x + 14 * s, y + 14 * s, col)
    if state == 'on': spr(cv, glow(60 * s, (255, 60, 60), int(110 + 60 * math.sin(a * 6)), 1.6), x - 60 * s, y - 60 * s)
@elem
def e_foam(cv, x, y, s, a, **k):
    cv.rr(x - 90 * s, y - 40 * s, x + 90 * s, y + 40 * s, 10, (246, 246, 250), OUT, 3.5)
    for i in range(10): cv.ell(x - 80 * s + i * 17 * s, y - 24 * s + (i % 3) * 14 * s, x - 70 * s + i * 17 * s, y - 14 * s + (i % 3) * 14 * s, (214, 218, 230, 180))
@elem
def e_key(cv, x, y, s, a, rot=0.0, **k):
    cv.ell(x - 40 * s, y - 40 * s, x + 40 * s, y + 40 * s, (246, 198, 66), OUT, 4); cv.ell(x - 18 * s, y - 18 * s, x + 18 * s, y + 18 * s, (40, 30, 10)); cv.rr(x + 30 * s, y - 10 * s, x + 200 * s, y + 10 * s, 4, (246, 198, 66), OUT, 3.5); cv.rr(x + 150 * s, y + 8 * s, x + 170 * s, y + 40 * s, 3, (246, 198, 66), OUT, 3); cv.rr(x + 180 * s, y + 8 * s, x + 198 * s, y + 30 * s, 3, (246, 198, 66), OUT, 3)
    spr(cv, glow(90 * s, (255, 226, 160), 80, 1.8), x - 90 * s, y - 90 * s)
@elem
def e_check(cv, x, y, s, a, col=GR, **k):
    kk = eo(clamp(a / 0.35)); cv.ln([(x - 40 * s, y), (x - 10 * s, y + 34 * s * min(kk * 2, 1)), (x - 10 * s + 60 * s * clamp(kk * 2 - 1) * 1.0 * 1.0, y + 34 * s - 90 * s * clamp(kk * 2 - 1))] if kk > 0.5 else [(x - 40 * s, y), (x - 40 * s + 30 * s * kk * 2, y + 34 * s * kk * 2)], col, 14 * s)
@elem
def e_calendar(cv, x, y, s, a, label='15 – 16 FEB 2003', flip=3.0, **k):
    cv.rr(x - 220 * s, y - 190 * s, x + 220 * s, y + 190 * s, 18, (246, 242, 230), OUT, 4); cv.rr(x - 220 * s, y - 190 * s, x + 220 * s, y - 110 * s, 18, (190, 40, 44), OUT, 4); cv.tx(x, y - 150 * s, 'FEBRERO 2003', int(36 * s), (255, 255, 255))
    for i in range(28):
        c, r = i % 7, i // 7; px = x - 180 * s + c * 60 * s; py = y - 70 * s + r * 56 * s; d = i + 1
        hi = d in (15, 16) and a > 1.2;
        if hi: cv.ell(px - 24 * s, py - 24 * s, px + 24 * s, py + 24 * s, RD + (int(255 * min((a - 1.2) / 0.4, 1)),), None)
        cv.tx(px, py, str(d), int(26 * s), (255, 255, 255) if hi else (60, 60, 70))
    for k in range(1, 5): pass
@elem
def e_safeboxes(cv, x, y, s, a, rate=14, cols=6, rows=9, **k):
    n = int(a * rate)
    for i in range(cols * rows):
        c, r = i % cols, i // cols; px = x - 270 * s + c * 98 * s; py = y - 420 * s + r * 94 * s; op = i < n; kk = clamp((a * rate - i) / 3)
        cv.rr(px - 44 * s, py - 40 * s, px + 44 * s, py + 40 * s, 6, (62, 68, 84) if not op else (10, 12, 18), OUT, 2.5)
        if op:
            spr(cv, glow(60 * s, (255, 226, 160), int(120 * kk), 1.6), px - 60 * s, py - 60 * s); cv.rr(px - 38 * s, py - 34 * s, px + 38 * s, py + 34 * s, 4, None, (246, 198, 66, int(200 * kk)), 2.5)
            if kk > 0.3 and i % 3 == 0: O.gem(cv, px, py + 4 * s, 16 * s, BLUE, 0, 0.0, a)
        else: cv.ell(px - 8 * s, py - 8 * s, px + 8 * s, py + 8 * s, (200, 204, 214), OUT, 1.5)
@elem
def e_loot(cv, x, y, s, a, n=30, **k):
    r = random.Random(4); cols = [(150, 225, 255), (255, 110, 130), (120, 230, 170), (255, 210, 100), (190, 150, 255)]
    spr(cv, glow(330 * s, (255, 214, 120), 70, 2), x - 330 * s, y - 330 * s)
    for i in range(n):
        kk = clamp((a - i * 0.07) / 0.5)
        if kk > 0: O.gem(cv, x + r.uniform(-220, 220) * s, y + r.uniform(-60, 140) * s - (1 - eo(kk)) * 600, (22 + r.uniform(0, 22)) * s, cols[i % 5], 0, 0.4 if kk > 0.9 else 0, a + i)
    for i in range(5):
        kk = clamp((a - 0.6 - i * 0.2) / 0.4)
        if kk > 0: bx = x - 220 * s + i * 110 * s; by = y + 170 * s - (1 - eo(kk)) * 500; cv.poly([(bx, by), (bx + 80 * s, by), (bx + 66 * s, by - 36 * s), (bx + 14 * s, by - 36 * s)], (246, 198, 66)); cv.ln([(bx, by), (bx + 80 * s, by), (bx + 66 * s, by - 36 * s), (bx + 14 * s, by - 36 * s), (bx, by)], OUT, 2.5)
@elem
def e_car(cv, x, y, s, a, col=(60, 70, 96), **k):
    spr(cv, glow(120 * s, (255, 240, 190), 120, 1.8), x + 150 * s, y - 20 * s)
    cv.poly([(x + 100 * s, y - 70 * s), (x + 190 * s, y - 70 * s), (x + 280 * s, y - 20 * s), (x + 280 * s, y + 10 * s), (x + 100 * s, y + 10 * s)], (0, 0, 0, 0))
    cv.rr(x, y - 40 * s, x + 280 * s, y + 20 * s, 14, col, OUT, 3.5); cv.rr(x + 60 * s, y - 84 * s, x + 200 * s, y - 36 * s, 16, shade(col, 1.2), OUT, 3.5); cv.rr(x + 74 * s, y - 76 * s, x + 188 * s, y - 42 * s, 10, (150, 200, 230, 200), None)
    for wx in (x + 54 * s, x + 226 * s): cv.ell(wx - 30 * s, y - 2 * s, wx + 30 * s, y + 58 * s, (20, 22, 28), OUT, 3); cv.ell(wx - 14 * s, y + 14 * s, wx + 14 * s, y + 42 * s, (160, 164, 176))
    cv.ell(x + 262 * s, y - 28 * s, x + 282 * s, y - 10 * s, (255, 244, 200))
@elem
def e_bag(cv, x, y, s, a, **k):
    cv.ell(x - 60 * s, y - 56 * s, x + 60 * s, y + 52 * s, (16, 16, 22), (90, 90, 104), 3); cv.poly([(x - 14 * s, y - 52 * s), (x + 14 * s, y - 52 * s), (x, y - 84 * s)], (16, 16, 22)); cv.ell(x - 40 * s, y - 40 * s, x - 8 * s, y - 8 * s, (255, 255, 255, 40))
@elem
def e_magnifier(cv, x, y, s, a, **k):
    cv.ell(x - 90 * s, y - 90 * s, x + 90 * s, y + 90 * s, (150, 200, 255, 30), (230, 238, 255), 10); cv.ln([(x + 64 * s, y + 64 * s), (x + 150 * s, y + 150 * s)], (230, 238, 255), 16 * s); cv.ell(x - 60 * s, y - 70 * s, x - 14 * s, y - 36 * s, (255, 255, 255, 80))
@elem
def e_police(cv, x, y, s, a, **k):
    ph = int(a * 5) % 2; spr(cv, glow(200 * s, (255, 50, 50) if ph else (60, 100, 255), 110, 1.8), x - 200 * s, y - 200 * s); cv.rr(x - 40 * s, y - 24 * s, x + 40 * s, y + 24 * s, 10, (255, 50, 50) if ph else (60, 100, 255), OUT, 3)
@elem
def e_bars(cv, x, y, s, a, w=170, h=220, **k):
    kk = eo(clamp(a / 0.5))
    for j in range(6): cv.rr(x - w / 2 * s + j * (w / 5) * s - 6, y - h / 2 * s, x - w / 2 * s + j * (w / 5) * s + 6, y - h / 2 * s + h * s * kk, 4, (190, 196, 210), OUT, 2)
@elem
def e_doc(cv, x, y, s, a, title='ALQUILER', stampt=None, **k):
    paste_rot(cv, paper_sprite(300, 380, title, 26), x, y, math.sin(a * 1.5) * 2, s)
    if stampt and a > 0.8: stamp(cv, stampt, x, y + 90 * s, 36, RD, -12, max(back((a - 0.8) / 0.3) * s, 0.01))
@elem
def e_gavel(cv, x, y, s, a, **k):
    sw = math.sin(a * 6) * 0.3 if a < 1.5 else 0; cv.rr(x - 60 * s, y + 80 * s, x + 60 * s, y + 110 * s, 6, (110, 76, 50), OUT, 3.5)
    cv.ln([(x - 20 * s, y + 70 * s), (x + 70 * s, y - 70 * s + sw * 100)], (150, 100, 60), 16 * s); cv.rr(x + 20 * s, y - 100 * s + sw * 100, x + 110 * s, y - 50 * s + sw * 100, 8, (150, 100, 60), OUT, 3.5)
@elem
def e_road(cv, x, y, s, a, **k):
    cv.poly([(250, 640), (470, 640), (800, 1320), (-80, 1320)], (36, 40, 48)); off = (a * 260) % 160
    for kk in range(-1, 8):
        yy = 700 + kk * 160 + off; w = 3 + (yy - 640) * 0.016
        if yy > 650: cv.rr(360 - w, yy, 360 + w, yy + 60 + (yy - 640) * 0.1, 1, (240, 230, 160, 200), None)
@elem
def e_wall(cv, x, y, s, a, **k): cv.rr(0, 0, 720, 1280, 0, (22, 26, 36), None)
@elem
def e_bell(cv, x, y, s, a, **k):
    cv.poly([(x - 70 * s, y + 40 * s), (x + 70 * s, y + 40 * s), (x + 40 * s, y - 50 * s), (x - 40 * s, y - 50 * s)], (246, 198, 66)); cv.ell(x - 70 * s, y + 20 * s, x + 70 * s, y + 60 * s, (200, 150, 40), OUT, 3); cv.ell(x - 14 * s, y + 56 * s, x + 14 * s, y + 80 * s, (200, 150, 40), OUT, 2.5); cv.ln([(x - 70 * s, y + 40 * s), (x - 40 * s, y - 50 * s), (x + 40 * s, y - 50 * s), (x + 70 * s, y + 40 * s)], OUT, 3.5)
@elem
def e_flash(cv, x, y, s, a, **k): cv.poly([(x, y - 200 * s), (x + 30 * s, y), (x + 60 * s, y + 200 * s), (x - 60 * s, y + 200 * s), (x - 30 * s, y)], (255, 244, 190, 70))
@elem
def e_papers(cv, x, y, s, a, n=7, **k):
    for i in range(n):
        f = (a * 0.5 + i / n) % 1; paste_rot(cv, paper_sprite(120, 150, '', 10, lines=3, seal=False), x + math.sin(i * 2.1 + a) * 220 * s, y - 380 * s + f * 800 * s, i * 40 + a * 90, s * 0.9)

# ---------------- escenas (una lista de tomas por segmento) ----------------
SEG = [
# 0 gancho
[Sh('night', [I('pedestal', 360, 900, t=0.0), I('orb', 360, 700, 1.5, r=250, al=140, t=0.3), I('gem', 360, 700, 1.0, r=170, mv=[(0, 360, 1120), (1.6, 360, 700)], bob=(10, 1.6)), I('counter', 360, 1130, 1.0, t=1.8, to=100_000_000, pre='$ ', dur=3.0, sub='VALOR ESTIMADO')], ('rays', 'sparkle', 'dust'), PUSH),
 Sh('dark', [I('crowd', 360, 940, 1.15, n=7), I('pedestal', 360, 560, 0.5, z=-1), I('big', 360, 380, 1.0, text='¿Y LOS DIAMANTES?', col=(255, 255, 255), size=44, t=0.2), I('text', 150, 700, 1.0, text='?', size=110, t=0.6, par=.2), I('text', 590, 740, 1.0, text='?', size=90, t=1.0), I('label', 360, 250, 1.0, text='SIN PALABRAS', col=(255, 255, 255), t=0.4)], ('dust', 'fog'), PANR, at='sin'),
 Sh('city', [I('big', 360, 500, 1.0, text='EL ROBO DE', col=(255, 255, 255), size=52, t=0.1), I('big', 360, 620, 1.0, text='DIAMANTES', col=GOLD, size=84, t=0.4, sub='MÁS INCREÍBLE DE LA HISTORIA'), I('gem', 200, 860, 1.0, r=60, mv=[(0, 200, 1200), (1.5, 200, 860)], bob=(8, 2)), I('gem', 520, 900, 1.0, r=80, mv=[(0, 520, 1250), (1.7, 520, 900)], bob=(8, 2.4))], ('sparkle', 'dust'), PULL, at='historia')],
# 1 Amberes
[Sh('city', [I('label', 360, 300, text='AMBERES · BÉLGICA', t=0.4), I('gem', 140, 800, r=40, mv=[(0, 100, 1000), (3, 620, 500)]), I('gem', 600, 900, r=50, col=(255, 110, 130), mv=[(0, 650, 1000), (3.4, 80, 480)]), I('gem', 360, 700, r=36, col=(120, 230, 170), mv=[(0.4, 360, 1100), (3.2, 380, 440)])], ('sparkle', 'rays'), PUSH),
 Sh('city', [I('building', 190, 1100, 1.0, w=270, h=520, par=.3, sign='DIAMOND CENTRE'), I('building', 520, 1100, 0.85, w=260, h=620, par=.6), I('walker', -60, 1190, 1.5, mv=[(0, -60, 1190), (5.0, 800, 1190)], jack=(40, 50, 80)), I('walker', 800, 1230, 1.5, mv=[(0.8, 800, 1230), (5.8, -60, 1230)], jack=(110, 70, 70), turn=-0.7), I('label', 360, 300, text='BARRIO DIAMANTERO', t=0.5)], ('dust',), PANR, at='pleno'),
 Sh('dark', [I('building', 360, 700, 1.0, w=360, h=360, vault=True, sign='', glow_win=False), I('label', 360, 250, text='BÓVEDA SUBTERRÁNEA', col=(150, 220, 255), t=0.3), I('chip', 360, 1250, text='¿IMPOSIBLE DE ABRIR?', col=RD, t='imposible')], ('dust',), DOWN, at='bóveda')],
# 2 diez capas
[Sh('dark', [I('orb', 360, 700, 1.5, r=300, al=70, col=(120, 160, 220)), I('vault', 360, 690, 1.0, R=310, rate=1.4), I('chip', 360, 1170, text='10 CAPAS DE SEGURIDAD', col=GOLD, t=0.4)], ('dust',), PUSH),
 Sh('dark', [I('card', 190, 520, 0.9, text='COMBINACIÓN', icon='dial', t='combinación'), I('card', 530, 520, 0.9, text='CALOR', icon='thermo', t='calor'), I('card', 190, 820, 0.9, text='MOVIMIENTO', icon='laser', t='movimiento'), I('card', 530, 820, 0.9, text='LUZ', icon='bulb', t='luz'), I('card', 360, 1110, 0.9, text='VIGILANCIA 24 H', icon='cam', t='vigilancia', w=300), I('label', 360, 290, text='SISTEMAS DE SEGURIDAD', t=0.2)], ('scan',), (1.08, 1.18, .5, .5, .4, .6), at='cerradura')],
# 3 Notarbartolo
[Sh('city', [I('building', 520, 1180, 1.0, w=340, h=700, sign='DIAMOND CENTRE', par=.5), I('walker', -80, 1190, 1.9, mv=[(0, -80, 1190), (3.2, 360, 1190)], jack=(28, 32, 46), hatc=(40, 44, 60), turn=0.8), I('label', 360, 300, text='LEONARDO NOTARBARTOLO', t=1.0)], ('dust',), PANR),
 Sh('room', [I('doc', 360, 640, 1.0, title='ALQUILER', stampt='ALQUILADO', t=0.2), I('key', 250, 1010, 1.1, t=1.2, bob=(6, 2)), I('label', 360, 290, text='ALQUILA UNA OFICINA', t=0.4)], ('dust', 'rays'), PUSH, at='alquiló'),
 Sh('room', [I('rect', 360, 1000, w=420, h=60, col=(92, 62, 44), outline=OUT), I('gem', 280, 930, 1.0, r=26, t=0.8), I('gem', 360, 930, 1.0, r=22, col=(255, 110, 130), t=1.0), I('gem', 440, 930, 1.0, r=24, col=(120, 230, 170), t=1.2), I('walker', 540, 1000, 1.4, turn=1.0, mood='up', arm='chin', jack=(28, 32, 46), hatc=(40, 44, 60)), I('chip', 360, 300, text='COMERCIANTE DE DIAMANTES', col=GOLD, t=0.3)], ('dust',), PULL, at='haciéndose')],
# 4 inquilino perfecto
[Sh('room', [I('walker', 160, 1020, 1.6, mv=[(0, 160, 1020), (4, 520, 1020)], jack=(28, 32, 46), hatc=(40, 44, 60)), I('crowd', 560, 1010, 0.8, n=3, t=0.2), I('chip', 360, 520, text='¡BUENOS DÍAS!', col=(255, 255, 255), t=1.2), I('label', 360, 290, text='EL INQUILINO PERFECTO', t=0.3)], ('dust',), PANR),
 Sh('dark', [I('calendar', 360, 640, 0.9), I('label', 360, 290, text='MESES DE PACIENCIA', col=(255, 255, 255), t=0.3)], ('dust',), PUSH, at='meses'),
 Sh('dark', [I('building', 360, 600, 1.0, w=340, h=300, vault=True, glow_win=False), I('walker', 180, 640, 1.3, mv=[(0, 180, 640), (3, 330, 640)], jack=(28, 32, 46), hatc=(40, 44, 60)), I('chip', 360, 1220, text='BAJA A LA BÓVEDA COMO CLIENTE', t=0.5)], ('dust',), DOWN, at='bajaba')],
# 5 cámara en bolígrafo
[Sh('dark', [I('pen', 360, 640, 2.0, bob=(10, 1.4)), I('label', 360, 330, text='CÁMARA EN UN BOLÍGRAFO', t=0.4, col=RD)], ('dust',), PUSH),
 Sh('room', [I('vault', 360, 700, 0.9, R=260, n=10), I('viewfinder', 360, 640, 1.0), I('label', 360, 220, text='GRABA LA BÓVEDA', col=(255, 255, 255), t=0.2)], ('scan',), PUSH, at='grabar'),
 Sh('room', [I('key', 220, 700, 1.4, mv=[(0, 220, 700), (3, 260, 740)]), I('key', 420, 920, 1.0, rot=0.5, t=0.6), I('key', 280, 1070, 0.9, t=1.0), I('label', 360, 300, text='COPIAS DE LLAVES', t=0.3), I('chip', 360, 1220, text='HERRAMIENTAS A LA MEDIDA', t='herramientas', col=GOLD)], ('dust', 'sparkle'), PANR, at='copias')],
# 6 trucos simples
[Sh('dark', [I('sensor', 470, 880, 1.5, state='on', out=2.8), I('sensor', 470, 880, 1.5, state='off', t=2.8), I('can', 250, 960, 1.4, t=0.4, out=2.6), I('label', 360, 300, text='LACA PARA EL CABELLO', t=0.3)], ('dust',), PUSH),
 Sh('dark', [I('foam', 360, 780, 1.6, t=0.3), I('bulb', 360, 560, 1.3), I('label', 360, 300, text='ESPUMA TAPANDO SENSORES', t=0.3), I('check', 360, 1060, 2.0, t=1.8)], ('dust',), PUSH, at='espuma'),
 Sh('room', [I('chip', 360, 540, text='TRUCOS COTIDIANOS', col=GOLD, t=0.2), I('card', 190, 880, 0.55, text='CALOR', icon='thermo', t=0.4, w=250, h=250), I('card', 360, 880, 0.55, text='LUZ', icon='bulb', t=0.8), I('card', 530, 880, 0.55, text='MOVIMIENTO', icon='laser', t=1.2), I('check', 190, 1090, 1.0, t=1.6), I('check', 360, 1090, 1.0, t=2.0), I('check', 530, 1090, 1.0, t=2.4)], ('scan',), PULL, at=0.66)],
# 7 fin de semana
[Sh('dark', [I('calendar', 360, 650, 1.0), I('label', 360, 290, text='FIN DE SEMANA', col=(255, 255, 255), t=0.3)], ('dust',), PUSH),
 Sh('night', [I('walker', 100, 1000, 1.5, mv=[(0, 100, 1000), (4, 560, 1000)], jack=(20, 22, 30), hatc=(20, 22, 30), turn=1.0), I('walker', 10, 1000, 1.5, mv=[(0.3, 10, 1000), (4.3, 470, 1000)], jack=(20, 22, 30), hatc=(20, 22, 30)), I('walker', -80, 1000, 1.5, mv=[(0.6, -80, 1000), (4.6, 380, 1000)], jack=(20, 22, 30), hatc=(20, 22, 30)), I('walker', -170, 1000, 1.5, mv=[(0.9, -170, 1000), (4.9, 290, 1000)], jack=(20, 22, 30), hatc=(20, 22, 30)), I('walker', -260, 1000, 1.5, mv=[(1.2, -260, 1000), (5.2, 200, 1000)], jack=(20, 22, 30), hatc=(20, 22, 30)), I('label', 360, 300, text='5 HOMBRES', t=0.4)], ('dust', 'fog'), PANR, at='cinco'),
 Sh('night', [I('building', 360, 1100, 1.2, w=300, h=700, sign='CERRADO', glow_win=False), I('orb', 360, 700, r=240, al=60, col=(255, 220, 140))], ('dust', 'rain'), UP, at='cuando')],
# 8 abren cajas
[Sh('dark', [I('safeboxes', 360, 700, 1.0, rate=7), I('counter', 360, 1130, 0.7, to=108, dur=6.0, pre='+', sub='CAJAS ABIERTAS', size=70)], ('dust', 'sparkle'), (1.12, 1.3, .5, .5, .3, .6)),
 Sh('dark', [I('loot', 360, 800, 1.0, n=22), I('label', 360, 300, text='DIAMANTES · JOYAS · ORO', t=0.4)], ('sparkle', 'rays'), PUSH, at='diamantes')],
# 9 botin
[Sh('night', [I('loot', 360, 820, 1.2, n=34), I('counter', 360, 420, 1.0, to=100_000_000, pre='≈ $ ', dur=3.5, sub='BOTÍN ESTIMADO'), I('chip', 360, 1200, text='LAS CIFRAS VARÍAN SEGÚN LA FUENTE', t='varían', col=(255, 255, 255))], ('sparkle', 'rays'), PULL)],
# 10 lunes
[Sh('room', [I('vault', 360, 740, 1.0, R=280, n=10, swing=0.0, sw_t=1.0), I('crowd', 360, 1100, 1.0, n=4, t=0.4), I('label', 360, 290, text='EL LUNES', col=(255, 255, 255), t=0.2)], ('dust',), PUSH),
 Sh('dark', [I('safeboxes', 360, 700, 1.0, rate=200), I('papers', 360, 700, 1.0), I('text', 360, 1180, text='TODO REVUELTO', size=46, col=(255, 130, 130), t=0.4)], ('dust',), (1.25, 1.12, .5, .5, .3, .6), at='vacías'),
 Sh('dark', [I('bell', 360, 620, 1.6), I('cross', 360, 620, 1.6, t=0.8), I('chip', 360, 930, text='SIN ALARMAS', col=GOLD, t='alarmas'), I('chip', 360, 1020, text='SIN FUERZA BRUTA', col=GOLD, t='fuerza'), I('chip', 360, 1110, text='SIN TESTIGOS', col=GOLD, t='testigos')], ('dust',), PULL, at='alarmas')],
# 11 basura
[Sh('night', [I('road', 360, 640), I('car', -300, 940, 1.2, mv=[(0, -300, 940), (3.6, 760, 940)], par=.3), I('bag', 560, 1040, 1.0, t=2.0, mv=[(2.0, 380, 940), (2.7, 560, 1040)]), I('label', 360, 300, text='CERCA DE UNA AUTOPISTA', t=0.4)], ('fog', 'dust'), PANL),
 Sh('night', [I('bag', 300, 1020, 1.6), I('bag', 480, 1060, 1.2), I('police', 160, 700, 1.0), I('magnifier', 380, 930, 1.3, mv=[(0, 520, 930), (2.4, 340, 960)]), I('label', 360, 300, text='LA POLICÍA LO ENCUENTRA', t=0.3, col=RD)], ('fog', 'dust'), PUSH, at='policía'),
 Sh('dark', [I('doc', 220, 700, 0.7, title='PISTAS', t=0.3), I('doc', 500, 800, 0.7, title='RECIBOS', t=0.8), I('arrow', 300, 780, dx=-40, dy=0, t=1.2), I('chip', 360, 1120, text='LAS PISTAS LLEVAN A NOTARBARTOLO', col=GOLD, t='Notarbartolo')], ('dust',), PULL, at='pistas')],
# 12 detenidos
[Sh('dark', [I('police', 360, 360, 1.5), I('bars', 130, 800, 1.0, w=170, h=360), I('bars', 290, 800, 1.0, w=170, h=360, t=0.2), I('bars', 450, 800, 1.0, w=170, h=360, t=0.4), I('bars', 610, 800, 1.0, w=170, h=360, t=0.6), I('person', 130, 920, 1.5, col=(70, 78, 100)), I('person', 290, 920, 1.5, col=(70, 78, 100)), I('person', 450, 920, 1.5, col=(70, 78, 100)), I('person', 610, 920, 1.5, col=(70, 78, 100)), I('label', 360, 220, text='4 DE 5 DETENIDOS', t=0.3, col=(255, 255, 255))], ('dust',), PUSH),
 Sh('room', [I('gavel', 360, 700, 1.6), I('stamp', 360, 1020, 1.0, text='10 AÑOS', size=70, t='diez')], ('dust', 'rays'), PULL, at='condenado')],
# 13 casi nada
[Sh('dark', [I('vault', 360, 700, 1.0, R=270, swing=0.9), I('text', 360, 330, text='¿DÓNDE ESTÁ?', size=64, col=(255, 255, 255), t=0.3), I('bar', 360, 1100, to=0.03, dur=2.0, w=520), I('chip', 360, 1180, text='BOTÍN RECUPERADO: CASI NADA', col=GOLD, t=1.4)], ('dust',), PULL)],
# 14 cierre / loop
[Sh('night', [I('pedestal', 360, 900, t=0.0), I('vault', 360, 690, 1.0, R=300, swing=0.0, sw_t=0.2, out=3.3), I('orb', 360, 700, 1.5, r=250, al=140, t=2.5), I('gem', 360, 700, 1.0, r=170, t=2.8, mv=[(2.8, 360, 960), (4.4, 360, 700)], bob=(10, 1.6))], ('rays', 'sparkle', 'dust'), PUSH)],
]

if __name__ == '__main__': run(SEG, KEYS)
