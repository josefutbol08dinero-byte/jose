"""Personajes 3D compartidos (motor r3d): cabeza frontal y cuerpo entero."""
import sys, math, functools, os
sys.path.insert(0, '/home/user/jose/serie2')
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFilter
import r3d
from r3d import Scene, mask, noise, dome
def E(d, k, x0, y0, x1, y1): d.ellipse([x0 * k, y0 * k, x1 * k, y1 * k], fill=255)
def P(d, k, pts): d.polygon([(x * k, y * k) for x, y in pts], fill=255)
SKIN = (236, 176, 146); HAIR = (74, 48, 34); SHIRT = (70, 86, 128)


def head_outline(cx, cy, rx, ry, n=90):
    pts = []
    for i in range(n):
        t = i / n * 2 * math.pi; x, y = math.sin(t), -math.cos(t)
        sx = rx * (1 - 0.20 * max(y, 0) ** 1.6) * (1 + 0.04 * max(-y, 0))   # mandíbula más estrecha
        sy = ry * (1.0 if y > 0 else 0.97)
        pts.append((cx + x * sx, cy + y * sy))
    return pts

@functools.lru_cache(maxsize=64)
def head(lid=0.0, look=0, mood='tired', red=1.0, helmet=False, bust=True, skin_c=None, hair_c=None, shirt_c=None, mouth=None):
    """Busto frontal estilo ilustración 3D. lid: 0 abierto ... 1 cerrado. look: -1/0/1. mood: tired/scared/sleep/calm."""
    W, H = 900, 1200; s = Scene(W, H); cx, cy = 450, 470
    SKIN_ = skin_c or SKIN; HAIR_ = hair_c or HAIR; SHIRT_ = shirt_c or SHIRT
    nz = noise(W, H, 80, 3)
    skin = np.array(SKIN_, np.float32) * (0.97 + 0.05 * nz[..., None])
    # camiseta y cuello
    if bust:
        sh = (r3d.soft(mask(W, H, lambda d, k: P(d, k, [(250, 900), (650, 900), (860, 1010), (900, 1300), (0, 1300), (40, 1010)])), 22) > .5).astype(np.float32)
        s.add(sh, SHIRT_, z=0, R=160, spec=.05)
        s.mul(mask(W, H, lambda d, k: [d.line([250 * k, 1010 * k, 330 * k, 1200 * k], fill=255, width=int(18 * k)), d.line([650 * k, 1010 * k, 580 * k, 1200 * k], fill=255, width=int(18 * k))]), .5, 12)
        neck = mask(W, H, lambda d, k: d.rounded_rectangle([356 * k, 640 * k, 544 * k, 980 * k], radius=90 * k, fill=255))
        s.add(neck, None, z=30, R=90, spec=.08, sss=1, albedo=skin)
        s.mul(mask(W, H, lambda d, k: d.ellipse([340 * k, 640 * k, 560 * k, 820 * k], fill=255)) * neck, .9, 18)      # sombra de la barbilla
        col = mask(W, H, lambda d, k: d.chord([318 * k, 850 * k, 582 * k, 1010 * k], 0, 180, fill=255))
        s.add(col, (58, 72, 110), z=70, R=24, spec=.04)
        s.add(mask(W, H, lambda d, k: d.chord([336 * k, 846 * k, 564 * k, 980 * k], 0, 180, fill=255)), None, z=72, R=30, spec=.05, albedo=skin * .78)
    for sx in (-1, 1):
        ear = mask(W, H, lambda d, k, sx=sx: d.ellipse([(cx + sx * 228 - 40) * k, 410 * k, (cx + sx * 228 + 40) * k, 560 * k], fill=255))
        s.add(ear, None, z=40, R=40, spec=.12, sss=1.5, albedo=skin * np.array((1.0, .88, .86)))
        s.mul(mask(W, H, lambda d, k, sx=sx: d.ellipse([(cx + sx * 228 - 18) * k, 440 * k, (cx + sx * 228 + 18) * k, 530 * k], fill=255)), .6, 8)
    hm = mask(W, H, lambda d, k: P(d, k, head_outline(cx, cy, 232, 314)))
    s.add(hm, None, z=60, R=230, spec=.10, sss=1, albedo=skin)
    s.bump(mask(W, H, lambda d, k: d.rounded_rectangle([(cx - 26) * k, 470 * k, (cx + 26) * k, 620 * k], radius=26 * k, fill=255)), 26, 10)   # nariz
    s.bump(mask(W, H, lambda d, k: E(d, k, cx - 46, 572, cx + 46, 628)), 12, 10)
    for sx in (-1, 1):
        s.bump(mask(W, H, lambda d, k, sx=sx: E(d, k, cx + sx * 98 - 66, 428, cx + sx * 98 + 66, 512)), -14, 14)    # cuencas
        s.bump(mask(W, H, lambda d, k, sx=sx: E(d, k, cx + sx * 100 - 80, 380, cx + sx * 100 + 80, 420)), 8, 12)     # arco ciliar
    s.bump(mask(W, H, lambda d, k: E(d, k, cx - 90, 700, cx + 90, 780)), 8, 16)                                      # barbilla
    # sombreado pintado (aerógrafo)
    s.mul(mask(W, H, lambda d, k: d.line([(cx + 30) * k, 490 * k, (cx + 36) * k, 600 * k], fill=255, width=int(20 * k))), .55, 10)   # lado de la nariz
    s.mul(mask(W, H, lambda d, k: E(d, k, cx - 40, 622, cx + 40, 642)), .8, 6)                                       # bajo la nariz
    s.paint(mask(W, H, lambda d, k: [E(d, k, cx - 36, 604, cx - 12, 622), E(d, k, cx + 12, 604, cx + 36, 622)]), (110, 54, 52), .75, 3)   # fosas
    s.mul(mask(W, H, lambda d, k: E(d, k, cx - 22, 520, cx - 2, 590)), -.7, 8)                                       # brillo nariz
    s.mul(mask(W, H, lambda d, k: E(d, k, cx - 200, 520, cx - 110, 590)), -.35, 20)                                  # brillo pómulo
    s.paint(mask(W, H, lambda d, k: [E(d, k, cx - 200, 560, cx - 100, 640), E(d, k, cx + 100, 560, cx + 200, 640)]), (228, 116, 110), .22, 24)
    s.mul(mask(W, H, lambda d, k: d.chord([(cx - 240) * k, 300 * k, (cx + 240) * k, 860 * k], 300, 60, fill=255)) * hm, .0)
    s.mul(mask(W, H, lambda d, k: E(d, k, cx + 120, 360, cx + 260, 760)) * hm, .45, 40)                             # lado en sombra
    s.mul(mask(W, H, lambda d, k: E(d, k, cx - 70, 300, cx + 90, 360)), .5, 16)                                      # sombra del pelo en la frente
    if mood in ('tired', 'scared'):
        s.paint(mask(W, H, lambda d, k: [E(d, k, cx - 160, 488, cx - 40, 540), E(d, k, cx + 40, 488, cx + 160, 540)]), (118, 66, 96), .5, 10)
    # boca
    if mouth is not None and mouth > 0:
        mh = 18 + 70 * mouth; mw = 58 + (14 if mood == 'happy' else 0)
        mo = mask(W, H, lambda d, k: d.rounded_rectangle([(cx - mw) * k, (668 - mh * .35) * k, (cx + mw) * k, (668 + mh * .65) * k], radius=min(mw, mh / 2 + 6) * k, fill=255))
        s.paint(mo, (62, 20, 28), 1); s.bump(mo, -10, 6)
        s.paint(mask(W, H, lambda d, k: d.rectangle([(cx - mw + 12) * k, (668 - mh * .35) * k, (cx + mw - 12) * k, (668 - mh * .35 + 12 + 6 * mouth) * k], fill=255)) * mo, (250, 248, 244), 1, .6)
        s.paint(mask(W, H, lambda d, k: E(d, k, cx - 34, 668 + mh * .65 - 26 * mouth - 8, cx + 34, 668 + mh * .65 + 10)) * mo, (200, 90, 100), .85, 3)
        s.paint(mask(W, H, lambda d, k: d.rounded_rectangle([(cx - mw - 4) * k, (668 - mh * .35 - 4) * k, (cx + mw + 4) * k, (668 + mh * .65 + 4) * k], radius=min(mw, mh / 2 + 6) * k, outline=255, width=int(7 * k))), (186, 96, 94), .8, 1.5)
    elif mood == 'scared':
        mo = mask(W, H, lambda d, k: E(d, k, cx - 34, 656, cx + 34, 720)); s.paint(mo, (60, 22, 28), 1); s.bump(mo, -10, 6)
        s.paint(mask(W, H, lambda d, k: d.ellipse([(cx - 40) * k, 650 * k, (cx + 40) * k, 726 * k], outline=255, width=int(10 * k))), (190, 100, 100), .8, 2)
    elif mood == 'happy':
        mo = mask(W, H, lambda d, k: d.chord([(cx - 64) * k, 610 * k, (cx + 64) * k, 726 * k], 0, 180, fill=255)); s.paint(mo, (70, 24, 30), 1); s.bump(mo, -8, 6)
        s.paint(mask(W, H, lambda d, k: d.rectangle([(cx - 52) * k, 668 * k, (cx + 52) * k, 684 * k], fill=255)) * mo, (250, 248, 244), 1, .6)
        s.paint(mask(W, H, lambda d, k: E(d, k, cx - 30, 698, cx + 30, 724)) * mo, (200, 90, 100), .8, 3)
        s.paint(mask(W, H, lambda d, k: d.arc([(cx - 66) * k, 606 * k, (cx + 66) * k, 730 * k], 0, 180, fill=255, width=int(6 * k))), (190, 100, 96), .7, 1)
        s.mul(mask(W, H, lambda d, k: [E(d, k, cx - 100, 640, cx - 60, 700), E(d, k, cx + 60, 640, cx + 100, 700)]), .35, 8)
    else:
        up_ = mask(W, H, lambda d, k: P(d, k, [(cx - 58, 668), (cx - 30, 652), (cx - 8, 656), (cx, 652), (cx + 8, 656), (cx + 30, 652), (cx + 58, 668), (cx, 672)]))
        lo = mask(W, H, lambda d, k: d.chord([(cx - 52) * k, 640 * k, (cx + 52) * k, 704 * k], 0, 180, fill=255))
        s.paint(up_, (170, 86, 86), .95, 1.5); s.paint(lo, (200, 110, 106), .9, 1.5); s.bump(lo, 5, 6)
        s.paint(mask(W, H, lambda d, k: d.line([(cx - 56) * k, 668 * k, cx * k, 672 * k, (cx + 56) * k, 668 * k], fill=255, width=int(4 * k))), (96, 44, 44), .9, 1)
        s.mul(mask(W, H, lambda d, k: E(d, k, cx - 20, 682, cx + 10, 694)), -.8, 4)
        s.mul(mask(W, H, lambda d, k: E(d, k, cx - 50, 704, cx + 50, 724)), .6, 8)
    # ojos
    for sx in (-1, 1):
        ex, ey = cx + sx * 98, 476
        eye = mask(W, H, lambda d, k: P(d, k, [(ex - 52, ey + 2), (ex - 30, ey - 24), (ex, ey - 30), (ex + 30, ey - 24), (ex + 52, ey + 2), (ex + 30, ey + 22), (ex, ey + 26), (ex - 30, ey + 22)]))
        eye = r3d.soft(eye, 1.2)
        if lid < 0.95:
            scl = (246, 236, 234) if red < .5 else (244, 218, 212)
            s.paint(eye, scl, 1)
            s.paint(mask(W, H, lambda d, k: [d.line([(ex + sx * (50 - i * 5)) * k, (ey - 10 + i * 7) * k, (ex + sx * (34 - i * 3)) * k, (ey - 4 + i * 3) * k, (ex + sx * 26) * k, (ey + i * 2 - 4) * k], fill=255, width=int(2 * k)) for i in range(4)]) * eye, (200, 50, 50), .6 * red, .6)
            ix = ex + look * 14; ir = 25
            iris = mask(W, H, lambda d, k: E(d, k, ix - ir, ey - ir, ix + ir, ey + ir)) * eye
            s.paint(iris, (110, 76, 46), 1)
            s.paint(mask(W, H, lambda d, k: d.ellipse([(ix - ir) * k, (ey - ir) * k, (ix + ir) * k, (ey + ir) * k], outline=255, width=int(5 * k))) * eye, (44, 28, 20), .8, 1)
            s.paint(mask(W, H, lambda d, k: E(d, k, ix - 14, ey + 2, ix + 14, ey + 22)) * eye, (176, 130, 76), .5, 5)
            pr = 10 if mood != 'scared' else 6
            s.paint(mask(W, H, lambda d, k: E(d, k, ix - pr, ey - pr, ix + pr, ey + pr)), (14, 10, 10), 1, .8)
            s.paint(mask(W, H, lambda d, k: E(d, k, ix - 13, ey - 15, ix - 3, ey - 5)), (255, 255, 255), .95, .8)
            s.mul(mask(W, H, lambda d, k: E(d, k, ex - 56, ey - 40, ex + 56, ey - 8)) * eye, .75, 5)              # sombra del párpado
        # párpado superior (cubre según lid) y pliegue
        cov = -30 + 56 * lid
        lm = mask(W, H, lambda d, k: d.chord([(ex - 58) * k, (ey - 80) * k, (ex + 58) * k, (ey + cov) * k], 0, 180, fill=255)) if lid > .02 else np.zeros((H, W), np.float32)
        if lid >= .95: lm = np.maximum(lm, eye)
        lm = np.clip(lm * (r3d.soft(eye, 3) > .05), 0, 1)
        if lid > .02: s.paint(lm, tuple(int(v * .95) for v in SKIN_), 1, .8)
        if lid >= .95:
            s.paint(mask(W, H, lambda d, k: d.arc([(ex - 52) * k, (ey - 30) * k, (ex + 52) * k, (ey + 14) * k], 15, 165, fill=255, width=int(6 * k))), (50, 30, 26), .95, .8)
        else:
            yl = ey + cov if lid > .02 else ey - 28
            s.paint(mask(W, H, lambda d, k: d.arc([(ex - 54) * k, (yl - 4) * k, (ex + 54) * k, (yl + 2 * (ey + 26 - yl) + 4) * k] if lid > .02 else [(ex - 54) * k, (ey - 32) * k, (ex + 54) * k, (ey + 34) * k], 180, 360, fill=255, width=int(7 * k))), (38, 24, 20), .95, .8)
            s.paint(mask(W, H, lambda d, k: d.arc([(ex - 50) * k, (ey - 26) * k, (ex + 50) * k, (ey + 28) * k], 20, 160, fill=255, width=int(3 * k))), (150, 90, 80), .5, 1)
        s.mul(mask(W, H, lambda d, k: d.arc([(ex - 56) * k, (ey - 56) * k, (ex + 56) * k, (ey + 8) * k], 200, 340, fill=255, width=int(5 * k))), .6, 3)   # pliegue
        by = 410 if mood != 'scared' else 394
        bm = mask(W, H, lambda d, k: d.line([(ex - sx * 62) * k, (by + 12) * k, ex * k, (by - 2) * k, (ex + sx * 58) * k, (by + (6 if mood == 'tired' else 12)) * k], fill=255, width=int(15 * k), joint='curve'))
        s.paint(bm, (74, 48, 34), .9, 2.5)
    # pelo
    if not helmet:
        pts = [(cx - 244, 440), (cx - 252, 330)]
        for i in range(13):
            t = math.pi * (1 - i / 12); pts.append((cx + math.cos(t) * 250, 300 - math.sin(t) * 200))
        pts += [(cx + 252, 330), (cx + 244, 440), (cx + 222, 350)]
        for i in range(9):   # flequillo con mechones
            x = cx + 200 - i * 50; pts += [(x, 300 + (i % 2) * 6 + 10), (x - 25, 336 + 8 * math.sin(i * 1.7))]
        pts += [(cx - 222, 350)]
        hp = (r3d.soft(mask(W, H, lambda d, k: P(d, k, pts)), 4) > .5).astype(np.float32)
        st = np.asarray(Image.fromarray((noise(W, 30, 7, 9, 2) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255
        s.add(hp, None, z=200, R=70, bump=st * 6, spec=.35, rim=.25, albedo=np.array(HAIR_, np.float32) * (0.8 + .35 * st[..., None]))
        s.mul(mask(W, H, lambda d, k: E(d, k, cx - 180, 150, cx - 20, 230)), -.35, 18)
    else:
        hm2 = mask(W, H, lambda d, k: d.chord([(cx - 280) * k, 96 * k, (cx + 280) * k, 760 * k], 180, 360, fill=255))
        s.add(hm2, (200, 40, 46), z=260, R=200, spec=1.0)
        s.paint(mask(W, H, lambda d, k: d.line([cx * k, 96 * k, cx * k, 428 * k], fill=255, width=int(30 * k))) * hm2, (245, 245, 245), 1, 1)
        z0 = float(s.Z[640, cx]) + 14
        cage = mask(W, H, lambda d, k: [d.line([(cx - 222) * k, 430 * k, (cx - 210) * k, 640 * k, (cx + 210) * k, 640 * k, (cx + 222) * k, 430 * k], fill=255, width=int(14 * k), joint='curve'), d.line([(cx - 200) * k, 710 * k, (cx + 200) * k, 710 * k], fill=255, width=int(14 * k)), d.line([cx * k, 640 * k, cx * k, 740 * k], fill=255, width=int(14 * k))])
        s.add(cage, (215, 218, 226), z=z0, R=7, spec=1.0)
    im = s.render()
    if not bust: return im
    fade = np.clip((1180 - np.arange(H, dtype=np.float32)) / 260, 0, 1) ** 1.4
    al = np.asarray(im.getchannel('A'), np.float32) * fade[:, None]
    im.putalpha(Image.fromarray(al.astype(np.uint8)))
    return im



JACKET = (52, 52, 62)
ARMS = {
    'down':  (((-150, 370), (-182, 620), (-192, 840)), ((150, 370), (182, 620), (192, 840))),
    'up':    (((-150, 370), (-250, 200), (-290, 40)), ((150, 370), (250, 200), (290, 40))),
    'hold':  (((-150, 370), (-200, 600), (-90, 650)), ((150, 370), (182, 620), (192, 840))),
    'point': (((-150, 370), (-182, 620), (-192, 840)), ((150, 370), (250, 430), (360, 330))),
    'hips':  (((-150, 370), (-250, 560), (-130, 820)), ((150, 370), (250, 560), (130, 820))),
    'head':  (((-150, 370), (-250, 220), (-120, 120)), ((150, 370), (250, 220), (120, 120))),
    'stop':  (((-150, 370), (-182, 620), (-192, 840)), ((150, 370), (290, 330), (320, 160))),
}
@functools.lru_cache(maxsize=32)
def person(pose='down', mood='happy', lid=0.0, jacket=JACKET, tie=(220, 170, 60), skin_c=None, hair_c=None, look=0, body_only=False):
    """Personaje de cuerpo entero, de frente (800x1800)."""
    W, H = 800, 1620; s = Scene(W, H); cx = 400
    skin = skin_c or SKIN
    jk = np.array(jacket, np.float32)
    for sx in (-1, 1):
        s.add(mask(W, H, lambda d, k, sx=sx: E(d, k, cx + sx * 64 - 82, 1470, cx + sx * 64 + 82, 1590)), (70, 40, 26), z=0, R=40, spec=1.0)
        s.add(mask(W, H, lambda d, k, sx=sx: d.rounded_rectangle([(cx + sx * 62 - 58) * k, 860 * k, (cx + sx * 62 + 58) * k, 1520 * k], radius=50 * k, fill=255)), None, z=10, R=60, spec=.1, albedo=jk * .85)
    s.mul(mask(W, H, lambda d, k: d.line([cx * k, 900 * k, cx * k, 1510 * k], fill=255, width=int(8 * k))), .6, 6)
    s.add(mask(W, H, lambda d, k: d.rounded_rectangle([(cx - 50) * k, 250 * k, (cx + 50) * k, 380 * k], radius=40 * k, fill=255)), None, z=20, R=50, sss=1, spec=.08, albedo=np.broadcast_to(np.array(skin, np.float32), (H, W, 3)) * .85)
    torso = (r3d.soft(mask(W, H, lambda d, k: P(d, k, [(cx - 170, 350), (cx + 170, 350), (cx + 186, 420), (cx + 140, 930), (cx - 140, 930), (cx - 186, 420)])), 10) > .5).astype(np.float32)
    s.add(torso, None, z=40, R=150, spec=.12, albedo=np.broadcast_to(jk, (H, W, 3)).copy())
    s.paint(mask(W, H, lambda d, k: P(d, k, [(cx - 62, 345), (cx + 62, 345), (cx, 640)])), (240, 240, 244), 1, 1)        # camisa
    s.paint(mask(W, H, lambda d, k: P(d, k, [(cx - 16, 370), (cx + 16, 370), (cx + 24, 600), (cx, 640), (cx - 24, 600)])), tie, 1, 1)
    s.paint(mask(W, H, lambda d, k: [d.line([(cx - 66) * k, 350 * k, (cx - 10) * k, 660 * k], fill=255, width=int(14 * k)), d.line([(cx + 66) * k, 350 * k, (cx + 10) * k, 660 * k], fill=255, width=int(14 * k))]), tuple(int(v * .7) for v in jacket), 1, 2)
    for y in (720, 800): s.paint(mask(W, H, lambda d, k, y=y: E(d, k, cx - 10, y - 10, cx + 10, y + 10)), (30, 30, 34), 1, 1)
    s.mul(mask(W, H, lambda d, k: d.line([(cx - 140) * k, 900 * k, (cx + 140) * k, 900 * k], fill=255, width=int(30 * k))) * torso, .5, 8)
    L, Rr = ARMS[pose]
    for arm in (() if body_only else (L, Rr)):
        pts = [(cx + x, y) for x, y in arm]
        am = mask(W, H, lambda d, k, pts=pts: d.line([(x * k, y * k) for x, y in pts], fill=255, width=int(78 * k), joint='curve'))
        am = np.maximum(am, mask(W, H, lambda d, k, pts=pts: E(d, k, pts[0][0] - 39, pts[0][1] - 39, pts[0][0] + 39, pts[0][1] + 39)))
        s.add(am, None, z=70, R=40, spec=.12, albedo=np.broadcast_to(jk * .95, (H, W, 3)).copy())
        hx, hy = pts[-1]
        s.add(mask(W, H, lambda d, k: E(d, k, hx - 42, hy - 46, hx + 42, hy + 46)), None, z=110, R=40, spec=.15, sss=1, albedo=np.broadcast_to(np.array(skin, np.float32), (H, W, 3)))
    im = s.render()
    if body_only:
        big = Image.new('RGBA', (W, H + 120), (0, 0, 0, 0)); big.paste(im, (0, 120)); return big
    hd = head(lid, look, mood, 0.0, False, False, skin_c, hair_c)
    hd = hd.resize((int(hd.width * .54), int(hd.height * .54)), Image.LANCZOS)
    big = Image.new('RGBA', (W, H + 120), (0, 0, 0, 0)); big.paste(im, (0, 120)); im = big
    im.alpha_composite(hd, (int(cx - hd.width / 2), -35))
    if pose in ('up', 'head'):   # las manos por encima de la cabeza en primer plano
        top = Image.new('RGBA', im.size, (0, 0, 0, 0)); s2 = s.render()
        hm = Image.new('L', im.size, 0); dd = ImageDraw.Draw(hm)
        for arm in (L, Rr):
            hx, hy = cx + arm[-1][0], arm[-1][1] + 120; dd.ellipse([hx - 60, hy - 60, hx + 60, hy + 60], fill=255)
            ex, ey = cx + arm[1][0], arm[1][1] + 120; dd.line([ex, ey, hx, hy], fill=255, width=80)
        s2b = Image.new('RGBA', im.size, (0, 0, 0, 0)); s2b.paste(s2, (0, 120)); s2 = s2b
        top.paste(s2, (0, 0), Image.composite(s2.getchannel('A'), Image.new('L', im.size, 0), hm))
        im.alpha_composite(top)
    return im

# ======================= dinero =======================
def cash_stack(w=360, h=150, depth=110):
    """Fajo de billetes (frente + cara superior) con faja de papel."""
    W, H = w + 40, h + depth + 40; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, y0 = 20, 20 + depth
    top = [(x0, y0), (x0 + w, y0), (x0 + w - 30, y0 - depth), (x0 + 30, y0 - depth)]
    d.polygon(top, fill=(150, 196, 140))
    d.polygon([(x0 + 50, y0 - 14), (x0 + w - 50, y0 - 14), (x0 + w - 70, y0 - depth + 14), (x0 + 70, y0 - depth + 14)], outline=(90, 140, 90), width=4)
    cx, cy = x0 + w / 2, y0 - depth / 2
    d.ellipse([cx - 34, cy - 26, cx + 34, cy + 26], fill=(110, 160, 110), outline=(70, 120, 80), width=3)
    d.text((x0 + 70, y0 - depth / 2), '100', fill=(70, 120, 80), anchor='mm'); d.text((x0 + w - 70, y0 - depth / 2), '100', fill=(70, 120, 80), anchor='mm')
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(206, 222, 196))
    for i in range(0, h, 6): d.line([x0, y0 + i, x0 + w, y0 + i], fill=(150, 176, 146), width=2)
    bw = 70; bx = x0 + w / 2 - bw / 2
    d.polygon([(bx, y0), (bx + bw, y0), (bx + bw - 6, y0 - depth), (bx + 6, y0 - depth)], fill=(236, 214, 150)); d.rectangle([bx, y0, bx + bw, y0 + h], fill=(226, 200, 130))
    a = np.asarray(im, np.float32); yy = np.linspace(1.05, .8, H)[:, None]; a[..., :3] *= yy[..., None]; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')

def money_bag(sz=1.0):
    W, H = 520, 620; s = Scene(W, H); cx = 260
    body = (r3d.soft(mask(W, H, lambda d, k: [E(d, k, cx - 230, 170, cx + 230, 600), P(d, k, [(cx - 90, 210), (cx - 40, 120), (cx + 40, 120), (cx + 90, 210)])]), 10) > .5).astype(np.float32)
    s.add(body, (204, 172, 116), z=0, R=200, bump=noise(W, H, 30, 3) * 6, spec=.15)
    s.add(mask(W, H, lambda d, k: d.rounded_rectangle([(cx - 80) * k, 150 * k, (cx + 80) * k, 196 * k], radius=20 * k, fill=255)), (140, 100, 60), z=float(s.Z.max()) - 30, R=20, spec=.3)
    for sx in (-1, 1): s.add(mask(W, H, lambda d, k, sx=sx: E(d, k, cx + sx * 40 - 50, 40, cx + sx * 40 + 50, 150)), (204, 172, 116), z=20, R=40, spec=.15)
    im = s.render(); d = ImageDraw.Draw(im)
    from PIL import ImageFont
    d.text((cx, 410), '$', font=ImageFont.truetype('/home/user/jose/serie2/fonts/poppins-latin-800-normal.woff', 230), fill=(60, 120, 70, 235), anchor='mm')
    return im

def gold_bar():
    W, H = 420, 220; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(40, 80), (380, 80), (340, 20), (80, 20)], fill=(255, 226, 120)); d.polygon([(20, 200), (400, 200), (380, 80), (40, 80)], fill=(230, 170, 50))
    d.line([(40, 80), (380, 80)], fill=(255, 246, 200), width=4); d.polygon([(120, 60), (300, 60), (290, 40), (130, 40)], fill=(255, 240, 170))
    return im
