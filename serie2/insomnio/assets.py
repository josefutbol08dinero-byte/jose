"""Personajes y objetos 3D del vídeo 'insomnio' (motor r3d)."""
import sys, math, functools
sys.path.insert(0, '/home/user/jose/serie2')
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFilter
import r3d
from r3d import Scene, mask, noise, dome

SKIN = (236, 176, 146); HAIR = (74, 48, 34); SHIRT = (70, 86, 128)

def E(d, k, x0, y0, x1, y1): d.ellipse([x0 * k, y0 * k, x1 * k, y1 * k], fill=255)
def P(d, k, pts): d.polygon([(x * k, y * k) for x, y in pts], fill=255)

def head_outline(cx, cy, rx, ry, n=90):
    pts = []
    for i in range(n):
        t = i / n * 2 * math.pi; x, y = math.sin(t), -math.cos(t)
        sx = rx * (1 - 0.20 * max(y, 0) ** 1.6) * (1 + 0.04 * max(-y, 0))   # mandíbula más estrecha
        sy = ry * (1.0 if y > 0 else 0.97)
        pts.append((cx + x * sx, cy + y * sy))
    return pts

@functools.lru_cache(maxsize=64)
def head(lid=0.0, look=0, mood='tired', red=1.0, helmet=False):
    """Busto frontal estilo ilustración 3D. lid: 0 abierto ... 1 cerrado. look: -1/0/1. mood: tired/scared/sleep/calm."""
    W, H = 900, 1200; s = Scene(W, H); cx, cy = 450, 470
    nz = noise(W, H, 80, 3)
    skin = np.array(SKIN, np.float32) * (0.97 + 0.05 * nz[..., None])
    # camiseta y cuello
    sh = (r3d.soft(mask(W, H, lambda d, k: P(d, k, [(250, 900), (650, 900), (860, 1010), (900, 1300), (0, 1300), (40, 1010)])), 22) > .5).astype(np.float32)
    s.add(sh, SHIRT, z=0, R=160, spec=.05)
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
    if mood == 'scared':
        mo = mask(W, H, lambda d, k: E(d, k, cx - 34, 656, cx + 34, 720)); s.paint(mo, (60, 22, 28), 1); s.bump(mo, -10, 6)
        s.paint(mask(W, H, lambda d, k: d.ellipse([(cx - 40) * k, 650 * k, (cx + 40) * k, 726 * k], outline=255, width=int(10 * k))), (190, 100, 100), .8, 2)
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
        if lid > .02: s.paint(lm, tuple(int(v * .95) for v in SKIN), 1, .8)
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
        s.add(hp, None, z=200, R=70, bump=st * 6, spec=.35, rim=.25, albedo=np.array(HAIR, np.float32) * (0.8 + .35 * st[..., None]))
        s.mul(mask(W, H, lambda d, k: E(d, k, cx - 180, 150, cx - 20, 230)), -.35, 18)
    else:
        hm2 = mask(W, H, lambda d, k: d.chord([(cx - 280) * k, 96 * k, (cx + 280) * k, 760 * k], 180, 360, fill=255))
        s.add(hm2, (200, 40, 46), z=260, R=200, spec=1.0)
        s.paint(mask(W, H, lambda d, k: d.line([cx * k, 96 * k, cx * k, 428 * k], fill=255, width=int(30 * k))) * hm2, (245, 245, 245), 1, 1)
        z0 = float(s.Z[640, cx]) + 14
        cage = mask(W, H, lambda d, k: [d.line([(cx - 222) * k, 430 * k, (cx - 210) * k, 640 * k, (cx + 210) * k, 640 * k, (cx + 222) * k, 430 * k], fill=255, width=int(14 * k), joint='curve'), d.line([(cx - 200) * k, 710 * k, (cx + 200) * k, 710 * k], fill=255, width=int(14 * k)), d.line([cx * k, 640 * k, cx * k, 740 * k], fill=255, width=int(14 * k))])
        s.add(cage, (215, 218, 226), z=z0, R=7, spec=1.0)
    im = s.render()
    fade = np.clip((1180 - np.arange(H, dtype=np.float32)) / 260, 0, 1) ** 1.4
    al = np.asarray(im.getchannel('A'), np.float32) * fade[:, None]
    im.putalpha(Image.fromarray(al.astype(np.uint8)))
    return im

import os
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cache')
def disk(name, fn):
    """Sprite cacheado en disco (lo comparten los procesos del render)."""
    os.makedirs(CACHE, exist_ok=True); p = os.path.join(CACHE, name + '.png')
    if not os.path.exists(p):
        tmp = f'{p}.{os.getpid()}.tmp.png'; fn().save(tmp); os.replace(tmp, p)
    return Image.open(p).convert('RGBA')

def ball(r, col, spec=.8):
    W = int(r * 2 + 4); s = Scene(W, W); s.add(mask(W, W, lambda d, k: E(d, k, 2, 2, W - 2, W - 2)), col, R=r, spec=spec); return s.render()

def clock():
    W, H = 700, 820; s = Scene(W, H); cx, cy = 350, 430
    for sx in (-1, 1):
        s.add(mask(W, H, lambda d, k, sx=sx: d.line([(cx + sx * 150) * k, 640 * k, (cx + sx * 210) * k, 780 * k], fill=255, width=int(34 * k))), (60, 64, 76), z=0, R=17, spec=.9)
        s.add(mask(W, H, lambda d, k, sx=sx: E(d, k, cx + sx * 190 - 110, 40, cx + sx * 190 + 110, 200)), (214, 40, 46), z=10, R=80, spec=1)
        s.add(mask(W, H, lambda d, k, sx=sx: d.line([(cx + sx * 150) * k, 160 * k, (cx + sx * 175) * k, 110 * k], fill=255, width=int(26 * k))), (70, 74, 86), z=30, R=13, spec=.9)
    s.add(mask(W, H, lambda d, k: d.line([(cx - 110) * k, 70 * k, (cx + 110) * k, 70 * k], fill=255, width=int(22 * k))), (80, 84, 96), z=20, R=11, spec=.9)
    s.add(mask(W, H, lambda d, k: E(d, k, cx - 290, cy - 290, cx + 290, cy + 290)), (220, 44, 50), z=60, R=170, spec=1.2)
    s.add(mask(W, H, lambda d, k: E(d, k, cx - 236, cy - 236, cx + 236, cy + 236)), (246, 242, 232), z=300, R=30, prof='flat', spec=.3)
    face = mask(W, H, lambda d, k: [d.line([(cx + math.cos(i / 60 * 6.283) * (200 if i % 5 else 180)) * k, (cy + math.sin(i / 60 * 6.283) * (200 if i % 5 else 180)) * k, (cx + math.cos(i / 60 * 6.283) * 220) * k, (cy + math.sin(i / 60 * 6.283) * 220) * k], fill=255, width=int((9 if i % 5 == 0 else 3) * k)) for i in range(60)])
    s.paint(face, (40, 40, 50), 1, .6)
    s.mul(mask(W, H, lambda d, k: d.ellipse([(cx - 236) * k, (cy - 236) * k, (cx + 236) * k, (cy + 236) * k], outline=255, width=int(30 * k))), .5, 14)
    im = s.render(); d = ImageDraw.Draw(im)
    from PIL import ImageFont
    f = ImageFont.truetype('/home/user/jose/serie2/fonts/poppins-latin-600-normal.woff', 46)
    for i in range(1, 13):
        a = i / 12 * 6.283 - 1.5708; d.text((cx + math.cos(a) * 150, cy + math.sin(a) * 150), str(i), font=f, fill=(40, 40, 52), anchor='mm')
    return im

def brain(glow=0):
    W, H = 900, 720; s = Scene(W, H)
    out = [(120, 380), (110, 290), (150, 200), (230, 130), (340, 90), (470, 80), (600, 100), (710, 160), (790, 250), (810, 350), (780, 450), (720, 500), (640, 520), (560, 560), (470, 560), (380, 540), (290, 520), (200, 480)]
    cer = mask(W, H, lambda d, k: E(d, k, 560, 470, 790, 640))
    nz = noise(W, H, 150, 11, 2)
    rid = np.abs(np.sin(nz * 16.0)) ** .7; rid = r3d.soft(rid, 2.5)
    s.add(mask(W, H, lambda d, k: d.line([520 * k, 520 * k, 560 * k, 700 * k], fill=255, width=int(70 * k))), (210, 150, 150), z=0, R=35, spec=.3)
    lam = np.abs(np.sin(np.mgrid[:H, :W][0] / 8.0))
    s.add(cer, None, z=10, R=60, bump=lam * 6, spec=.4, albedo=np.array((214, 138, 146), np.float32) * (0.8 + .25 * lam[..., None]))
    bm = (r3d.soft(mask(W, H, lambda d, k: P(d, k, out)), 10) > .5).astype(np.float32)
    s.add(bm, None, z=30, R=200, bump=rid * 16, spec=.55, albedo=np.array((232, 160, 166), np.float32) * (0.72 + .38 * rid[..., None]))
    s.mul(mask(W, H, lambda d, k: d.line([170 * k, 360 * k, 330 * k, 330 * k, 520 * k, 340 * k, 640 * k, 300 * k], fill=255, width=int(12 * k), joint='curve')), .9, 4)   # cisura
    s.mul(mask(W, H, lambda d, k: d.line([470 * k, 90 * k, 450 * k, 200 * k, 480 * k, 330 * k], fill=255, width=int(10 * k), joint='curve')), .8, 4)
    return s.render(key=(-0.5, -0.8, 0.8), rim=(0.5, 0.6, 1.0), rimk=1.1)

def neuron():
    W, H = 900, 900; s = Scene(W, H); cx, cy = 450, 450; r = np.random.default_rng(4)
    def br(d, k):
        for i in range(9):
            a = i / 9 * 6.283 + r.uniform(-.2, .2); L = r.uniform(250, 420); x0, y0 = cx, cy; w = 34
            for j in range(6):
                a += r.uniform(-.35, .35); x1, y1 = x0 + math.cos(a) * L / 6, y0 + math.sin(a) * L / 6
                d.line([x0 * k, y0 * k, x1 * k, y1 * k], fill=255, width=int(w * k)); x0, y0 = x1, y1; w = max(6, w * .74)
                if j == 2:
                    b = a + r.choice((-1, 1)) * .8; d.line([x0 * k, y0 * k, (x0 + math.cos(b) * 90) * k, (y0 + math.sin(b) * 90) * k], fill=255, width=int(w * .7 * k))
    r = np.random.default_rng(4)
    m = (r3d.soft(mask(W, H, br), 2) > .5).astype(np.float32)
    s.add(m, (120, 150, 255), z=0, R=16, spec=.9)
    s.add(mask(W, H, lambda d, k: E(d, k, cx - 95, cy - 85, cx + 95, cy + 85)), (140, 170, 255), z=10, R=80, spec=1)
    s.add(mask(W, H, lambda d, k: E(d, k, cx - 36, cy - 32, cx + 36, cy + 32)), (200, 120, 255), z=80, R=30, spec=1)
    return s.render(amb=(0.4, 0.4, 0.6), rim=(0.6, 0.8, 1.0), rimk=1.4)

def stop_sign():
    W, H = 520, 1100; s = Scene(W, H); cx, cy = 260, 260
    s.add(mask(W, H, lambda d, k: d.rectangle([(cx - 16) * k, 300 * k, (cx + 16) * k, 1100 * k], fill=255)), (150, 156, 170), z=0, R=16, spec=.9)
    oc = [(cx + math.cos(i / 8 * 6.283 + .3927) * 230, cy + math.sin(i / 8 * 6.283 + .3927) * 230) for i in range(8)]
    s.add(mask(W, H, lambda d, k: P(d, k, oc)), (240, 240, 240), z=20, R=14, prof='flat', spec=.6)
    oc2 = [(cx + math.cos(i / 8 * 6.283 + .3927) * 205, cy + math.sin(i / 8 * 6.283 + .3927) * 205) for i in range(8)]
    s.add(mask(W, H, lambda d, k: P(d, k, oc2)), (200, 26, 34), z=26, R=10, prof='flat', spec=.6)
    im = s.render(); d = ImageDraw.Draw(im)
    from PIL import ImageFont
    d.text((cx, cy + 6), 'STOP', font=ImageFont.truetype('/home/user/jose/serie2/fonts/poppins-latin-700-normal.woff', 120), fill=(250, 250, 250), anchor='mm')
    return im

def pillow_bed():
    W, H = 1440, 1500; s = Scene(W, H)
    pl = (r3d.soft(mask(W, H, lambda d, k: d.rounded_rectangle([200 * k, 120 * k, 1240 * k, 760 * k], radius=200 * k, fill=255)), 20) > .5).astype(np.float32)
    s.add(pl, (226, 232, 248), z=0, R=170, bump=noise(W, H, 300, 2, 2) * 6, spec=.1)
    yy, xx = np.mgrid[:H, :W].astype(np.float32)
    wav = (np.sin(xx / 70 + np.sin(yy / 160) * 2) * .5 + .5) * (yy > 700)
    bl = mask(W, H, lambda d, k: d.polygon([(0, 760 * k), (W * k, 720 * k), (W * k, H * k), (0, H * k)], fill=255))
    s.add(bl, None, z=150, R=120, bump=wav * 22, spec=.12, albedo=np.array((52, 84, 170), np.float32) * (0.85 + .2 * wav[..., None]))
    s.paint(mask(W, H, lambda d, k: d.rectangle([0, 760 * k, W * k, 820 * k], fill=255)), (236, 238, 246), .9, 3)
    return s.render(rimk=.5)

def rat():
    W, H = 800, 800; s = Scene(W, H); cx, cy = 400, 430; G = (150, 150, 162)
    fur = r3d.soft(noise(W, H, 14, 7, 2), 1.5)
    s.add(mask(W, H, lambda d, k: E(d, k, cx - 260, cy + 40, cx + 260, cy + 380)), None, z=0, R=160, bump=fur * 2, spec=.15, albedo=np.array(G, np.float32) * (0.85 + .25 * fur[..., None]))
    for sx in (-1, 1):
        s.add(mask(W, H, lambda d, k, sx=sx: E(d, k, cx + sx * 170 - 95, cy - 250, cx + sx * 170 + 95, cy - 60)), G, z=20, R=60, spec=.2)
        s.add(mask(W, H, lambda d, k, sx=sx: E(d, k, cx + sx * 170 - 65, cy - 220, cx + sx * 170 + 65, cy - 90)), (236, 150, 160), z=60, R=30, spec=.4, sss=2)
    s.add(mask(W, H, lambda d, k: P(d, k, [(cx - 190, cy - 60), (cx - 120, cy - 170), (cx, cy - 200), (cx + 120, cy - 170), (cx + 190, cy - 60), (cx + 120, cy + 120), (cx, cy + 190), (cx - 120, cy + 120)])), None, z=80, R=170, bump=fur * 2, spec=.15, albedo=np.array(G, np.float32) * (0.9 + .2 * fur[..., None]))
    s.bump(mask(W, H, lambda d, k: E(d, k, cx - 70, cy + 60, cx + 70, cy + 180)), 30, 20)
    for sx in (-1, 1):
        e = mask(W, H, lambda d, k, sx=sx: E(d, k, cx + sx * 78 - 30, cy - 50, cx + sx * 78 + 30, cy + 14))
        s.add(e, (20, 16, 22), z=float(s.Z[cy - 20, cx + sx * 78]) + 4, R=26, spec=1.6)
        s.add(mask(W, H, lambda d, k, sx=sx: E(d, k, cx + sx * 80 - 40, cy + 240, cx + sx * 80 + 40, cy + 300)), (236, 160, 170), z=float(s.Z[cy + 270, cx + sx * 80]) + 6, R=25, spec=.3, sss=2)
    s.add(mask(W, H, lambda d, k: E(d, k, cx - 26, cy + 150, cx + 26, cy + 190)), (236, 120, 140), z=float(s.Z.max()) + 2, R=20, spec=1)
    im = s.render(); d = ImageDraw.Draw(im)
    for sx in (-1, 1):
        for j in range(3): d.line([cx + sx * 40, cy + 170 + j * 8, cx + sx * 230, cy + 130 + j * 40], fill=(235, 235, 240, 200), width=3)
    return im

def book():
    W, H = 760, 900; s = Scene(W, H)
    s.add(mask(W, H, lambda d, k: d.rounded_rectangle([110 * k, 120 * k, 690 * k, 860 * k], radius=26 * k, fill=255)), (240, 236, 222), z=0, R=30, prof='flat', spec=.1)
    s.add(mask(W, H, lambda d, k: d.rounded_rectangle([70 * k, 80 * k, 660 * k, 830 * k], radius=30 * k, fill=255)), (40, 70, 160), z=30, R=40, prof='flat', spec=.7)
    s.add(mask(W, H, lambda d, k: d.rounded_rectangle([70 * k, 80 * k, 140 * k, 830 * k], radius=30 * k, fill=255)), (30, 54, 130), z=50, R=30, spec=.7)
    s.paint(mask(W, H, lambda d, k: d.rounded_rectangle([190 * k, 180 * k, 600 * k, 470 * k], radius=20 * k, outline=255, width=int(10 * k))), (232, 190, 90), 1, 1)
    im = s.render(); d = ImageDraw.Draw(im)
    from PIL import ImageFont
    f = ImageFont.truetype('/home/user/jose/serie2/fonts/poppins-latin-800-normal.woff', 64); f2 = ImageFont.truetype('/home/user/jose/serie2/fonts/poppins-latin-600-normal.woff', 40)
    d.text((395, 290), 'LIBRO DE', font=f2, fill=(240, 200, 100), anchor='mm'); d.text((395, 370), 'RÉCORDS', font=f, fill=(250, 214, 110), anchor='mm')
    return im

def mug():
    W, H = 640, 820; s = Scene(W, H)
    s.add(mask(W, H, lambda d, k: d.ellipse([400 * k, 300 * k, 600 * k, 620 * k], outline=255, width=int(44 * k))), (210, 160, 60), z=0, R=22, spec=1)
    s.add(mask(W, H, lambda d, k: d.rounded_rectangle([90 * k, 200 * k, 470 * k, 780 * k], radius=40 * k, fill=255)), (236, 160, 40), z=20, R=150, spec=1.4)
    s.paint(mask(W, H, lambda d, k: [d.line([(150 + i * 80) * k, 260 * k, (150 + i * 80) * k, 740 * k], fill=255, width=int(16 * k)) for i in range(5)]), (255, 210, 110), .5, 4)
    fo = noise(W, H, 30, 2)
    s.add(mask(W, H, lambda d, k: [E(d, k, 70 + i * 70, 120 + 30 * math.sin(i * 2), 200 + i * 70, 260) for i in range(5)]), (250, 246, 236), z=float(s.Z.max()), R=50, bump=fo * 10, spec=.2)
    return s.render()

if __name__ == '__main__':
    import time; t = time.time()
    ims = [clock(), brain(), neuron(), stop_sign(), pillow_bed(), rat(), book(), mug()]
    print(round(time.time() - t, 2))
    bg = Image.new('RGB', (300 * len(ims), 380), (16, 28, 70))
    for i, im in enumerate(ims):
        im.thumbnail((300, 380)); bg.paste(im, (i * 300, 0), im)
    bg.save(sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/975350103828/scratchpad/props.png')
