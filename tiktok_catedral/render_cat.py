"""La Catedral — 13 escenas animadas con el motor HQ (render_hq).  python3 render_cat.py preview | python3 render_cat.py"""
import sys, os, math, random, subprocess
sys.path.insert(0, '../tiktok_escobar_ratas')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render_hq as RQ
from render_hq import *

KEY.update({'catedral', 'cárcel', 'construyó', 'prisión', 'fuga', 'hotel', 'extradición', 'estados', 'unidos', 'guardias', 'diecinueve', 'junio',
            'jacuzzi', 'fútbol', 'bidones', 'leche', 'prensa', 'socios', 'murieron', 'viceministro', 'esfumado', 'cacería', 'religiosos', 'preso',
            'veintiuno', 'veintidós', 'julio', 'envigado', 'trato', 'monte', 'vacía', 'clandestinidad'})
NIGHT_JACK, NIGHT_HAT = (70, 46, 40), (150, 128, 92)

def man2(cv, *a, jack=None, hatc=None, **k):
    oj, oh = RQ.JACK, RQ.HATC
    if jack: RQ.JACK = jack
    if hatc: RQ.HATC = hatc
    RQ.man(cv, *a, **k); RQ.JACK, RQ.HATC = oj, oh

# ---------------- utilidades ----------------
def paper_sprite(w, h, title, tsize=26, tint=(246, 242, 230), lines=7, seal=True):
    k = ('paper', w, h, title, tsize, tint, lines, seal)
    if k in SP: return SP[k]
    im = Image.new('RGBA', ((w + 24) * S, (h + 24) * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle([14 * S, 16 * S, (w + 14) * S, (h + 16) * S], radius=8 * S, fill=(0, 0, 0, 90))
    d.rounded_rectangle([10 * S, 10 * S, (w + 10) * S, (h + 10) * S], radius=8 * S, fill=tint, outline=(150, 140, 120), width=2 * S)
    d.text(((w / 2 + 10) * S, 40 * S), title, font=font(tsize * S), fill=(40, 40, 56), anchor='mm')
    d.line([(30 * S, 64 * S), ((w - 10) * S, 64 * S)], fill=(120, 110, 100), width=2 * S)
    r = random.Random(len(title))
    for i in range(lines):
        y = (90 + i * (h - 170) / max(lines, 1)) * S
        d.rounded_rectangle([min(34, w * 0.15) * S, y, (min(34, w * 0.15) + max(8, r.uniform(0.5, 1) * (w - 2 * min(34, w * 0.15)))) * S, y + 7 * S], radius=3 * S, fill=(96, 98, 110))
    if seal: d.ellipse([(w - 90) * S, (h - 90) * S, (w - 30) * S, (h - 30) * S], fill=(170, 40, 44), outline=(120, 20, 24), width=3 * S)
    SP[k] = im; return im

def paste_rot(cv, sp, cx, cy, ang=0, sc=1.0):
    im = sp.rotate(ang, expand=True, resample=Image.BICUBIC) if ang else sp
    if sc != 1.0:
        if sc <= 0.02: return
        im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
    cv.layer_paste(im, cx, cy)

def chip(cv, x, y, text, sc=1.0, col=GOLD):
    if sc <= 0.05: return
    w = len(text) * 19 + 46
    spr(cv, glow(70 * sc, col, 90, 2), x - 70 * sc, y - 70 * sc)
    cv.rr(x - w / 2 * sc, y - 28 * sc, x + w / 2 * sc, y + 28 * sc, 14 * sc, (10, 14, 18, 235), col, 3)
    if sc > 0.6: cv.tx(x, y, text, 25 * min(sc, 1.0), col)

def partial(cv, pts, frac, col, w=3):
    L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; tot = sum(L); need = tot * clamp(frac); out = [pts[0]]
    for i, l in enumerate(L):
        if need <= 0: break
        if need >= l: out.append(pts[i + 1]); need -= l
        else:
            f = need / l; out.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)); need = 0
    if len(out) > 1: cv.ln(out, col, w)

def ridge(y0, amp, seed, step=30):
    r = random.Random(seed); y = y0; pts = []
    for x in range(-30, 781, step):
        y = clamp(y + r.uniform(-amp, amp), y0 - amp * 3, y0 + amp * 3); pts.append((x, y))
    return pts

def pine(d, x, base, h, col):
    for k in range(3):
        wd = h * (0.5 - k * 0.1); top = base - h * (0.5 + 0.28 * k); bot = base - h * (0.18 + 0.28 * k) + (h * 0.12 if k == 0 else 0)
        d.polygon([(x * S, (top - h * 0.3) * S), ((x - wd / 2) * S, bot * S), ((x + wd / 2) * S, bot * S)], fill=col)
    d.rectangle([(x - 3) * S, base * S, (x + 3) * S, (base + h * 0.15) * S], fill=col)

def world(kind):
    key = ('cat_world', kind)
    if key in SP: return SP[key]
    WH = 1980; wi, hi = W * S, WH * S
    if kind == 'night': top, hor, ground, rc, hill = (4, 8, 22), (46, 80, 112), (6, 12, 18), ((20, 36, 62), (13, 26, 46), (9, 19, 33)), (11, 21, 30)
    else: top, hor, ground, rc, hill = (70, 110, 176), (254, 198, 150), (28, 46, 38), ((132, 138, 184), (96, 110, 150), (62, 82, 104)), (50, 78, 56)
    ys = np.linspace(0, 1, hi, dtype=np.float32)[:, None, None]; f = np.clip(ys / (950 / WH), 0, 1)
    arr = np.where(ys < 950 / WH, np.array(top, np.float32) * (1 - f) + np.array(hor, np.float32) * f, np.array(ground, np.float32))
    arr = np.broadcast_to(arr, (hi, wi, 3)).copy() + noise_tex(wi, hi, 3, 7).astype(np.float32)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGB'); d = ImageDraw.Draw(im, 'RGBA'); r = random.Random(3)
    if kind == 'night':
        for i in range(170):
            x, y, s2 = r.uniform(0, 720), r.uniform(0, 860), r.uniform(0.8, 2.6)
            d.ellipse([x * S, y * S, (x + s2) * S, (y + s2) * S], fill=(255, 255, 255, int(r.uniform(90, 230))))
        g = glow(190, (190, 215, 255), 150, 1.8); im.paste(g, ((560 - 190) * S, (250 - 190) * S), g); d.ellipse([520 * S, 210 * S, 600 * S, 290 * S], fill=(232, 240, 255))
        d.ellipse([538 * S, 224 * S, 556 * S, 242 * S], fill=(210, 222, 244)); d.ellipse([566 * S, 252 * S, 584 * S, 270 * S], fill=(212, 224, 246))
    else:
        g = glow(340, (255, 214, 150), 190, 1.6); im.paste(g, ((360 - 340) * S, (930 - 340) * S), g)
    for (y0, amp, seed), col in zip(((880, 26, 1), (960, 30, 2), (1060, 34, 3)), rc):
        pts = ridge(y0, amp, seed); d.polygon([(x * S, y * S) for x, y in pts] + [(780 * S, 1500 * S), (-30 * S, 1500 * S)], fill=col)
        fog = np.zeros((140 * S, wi, 4), np.uint8); fog[..., :3] = hor; fog[..., 3] = (np.sin(np.linspace(0, math.pi, 140 * S))[:, None] * 46).astype(np.uint8)
        fi = Image.fromarray(fog, 'RGBA'); im.paste(fi, (0, int((y0 - 30) * S)), fi)
    d.polygon([(x * S, y * S) for x, y in [(-20, 1980), (-20, 1700), (60, 1580), (170, 1520), (360, 1503), (550, 1520), (660, 1580), (740, 1700), (740, 1980)]], fill=hill)
    d.polygon([(x * S, y * S) for x, y in [(-20, 1980), (-20, 1860), (200, 1800), (520, 1810), (740, 1870), (740, 1980)]], fill=shade(hill, 0.7))
    pc = (6, 14, 20) if kind == 'night' else (24, 54, 46)
    for x, b, h2 in ((24, 1640, 190), (74, 1600, 150), (130, 1690, 210), (50, 1790, 270), (-10, 1900, 330), (660, 1620, 180), (610, 1680, 200), (690, 1780, 260), (730, 1900, 340), (560, 1590, 130), (110, 1580, 120)):
        pine(d, x, b, h2, pc)
    im = im.filter(ImageFilter.GaussianBlur(0.9 * S)); SP[key] = im; return im

def prison(cv, x, base, s=1.0, t=0.0, lit=1.0, tower=True, sweep=True, cross_glow=0.0):
    wall, blk, dark = (44, 56, 74), (62, 76, 98), (28, 36, 50)
    if lit < 0.5: wall, blk, dark = (150, 156, 164), (186, 188, 192), (120, 124, 132)
    spr(cv, glow(300 * s, (255, 210, 130), int(60 * lit), 2.0), x - 300 * s, base - 120 * s)
    cv.rr(x - 340 * s, base - 62 * s, x + 340 * s, base, 0, wall, OUT, 2); cv.rr(x - 340 * s, base - 62 * s, x + 340 * s, base - 54 * s, 0, (255, 255, 255, 40))
    for k in range(-34, 35):                                                                           # alambre de púas
        cv.ln([(x + k * 10 * s, base - 62 * s), (x + (k + 0.5) * 10 * s, base - 74 * s), (x + (k + 1) * 10 * s, base - 62 * s)], (150, 160, 170, 170), 1.4)
    for sx in (-1, 1):                                                                                  # alas
        x0 = x + sx * 235 * s
        cv.rr(x0 - 90 * s, base - 150 * s, x0 + 90 * s, base - 54 * s, 4, blk, OUT, 2); cv.rr(x0 - 94 * s, base - 160 * s, x0 + 94 * s, base - 148 * s, 3, dark, OUT, 2)
        for i in range(4):
            wx = x0 - 66 * s + i * 40 * s; on = ((i + (1 if sx > 0 else 0)) % 3 != 0) and lit > 0.5
            cv.rr(wx, base - 128 * s, wx + 20 * s, base - 98 * s, 3, (255, 214, 120) if on else (22, 30, 42), OUT, 1.5)
    cv.rr(x - 175 * s, base - 220 * s, x + 175 * s, base - 54 * s, 5, blk, OUT, 2.4); cv.rr(x - 185 * s, base - 236 * s, x + 185 * s, base - 218 * s, 4, dark, OUT, 2.4)
    cv.rr(x + 40 * s, base - 218 * s, x + 175 * s, base - 54 * s, 5, (0, 0, 0, 38))
    for row in range(3):
        for i in range(9):
            wx = x - 150 * s + i * 33 * s; wy = base - 196 * s + row * 46 * s
            on = ((row * 7 + i * 3) % 4 != 0) and lit > 0.5
            if on and (int(t * 3 + row * 5 + i) % 23) == 0: on = False
            cv.rr(wx, wy, wx + 18 * s, wy + 28 * s, 3, (255, 214, 120) if on else (20, 28, 40), OUT, 1.5)
            if on: cv.rr(wx + 2 * s, wy + 2 * s, wx + 8 * s, wy + 14 * s, 2, (255, 255, 255, 70))
    cv.rr(x - 30 * s, base - 330 * s, x + 30 * s, base - 236 * s, 4, blk, OUT, 2.4)                    # campanario
    cv.poly([(x - 38 * s, base - 330 * s), (x + 38 * s, base - 330 * s), (x, base - 380 * s)], dark); cv.ln([(x, base - 380 * s), (x, base - 420 * s)], GOLD, 3.4 * s); cv.ln([(x - 14 * s, base - 404 * s), (x + 14 * s, base - 404 * s)], GOLD, 3.4 * s)
    if cross_glow > 0: spr(cv, glow(110 * s, (255, 226, 150), int(200 * cross_glow), 1.6), x - 110 * s, base - 406 * s - 110 * s)
    cv.rr(x - 11 * s, base - 306 * s, x + 11 * s, base - 262 * s, 8 * s, (255, 214, 120) if lit > 0.5 else (22, 30, 42), OUT, 1.5)
    cv.rr(x - 26 * s, base - 106 * s, x + 26 * s, base - 54 * s, 6 * s, (34, 24, 20), OUT, 2); cv.ln([(x, base - 104 * s), (x, base - 56 * s)], (0, 0, 0, 140), 2)
    if tower:
        tx = x + 310 * s
        cv.rr(tx - 12 * s, base - 250 * s, tx + 12 * s, base - 54 * s, 2, dark, OUT, 2); cv.rr(tx - 30 * s, base - 290 * s, tx + 30 * s, base - 248 * s, 5, (255, 214, 120) if lit > 0.5 else (60, 66, 78), OUT, 2.4)
        cv.poly([(tx - 36 * s, base - 290 * s), (tx + 36 * s, base - 290 * s), (tx, base - 318 * s)], dark)
        if sweep and lit > 0.5:
            a = math.pi / 2 + math.sin(t * 0.9) * 0.85; px, py = tx, base - 268 * s
            cv.poly([(px, py), (px + math.cos(a - 0.12) * 640 * s, py + math.sin(a - 0.12) * 640 * s), (px + math.cos(a + 0.12) * 640 * s, py + math.sin(a + 0.12) * 640 * s)], (255, 240, 190, 46))

def tint_man(cv, *a, **k): man2(cv, *a, jack=NIGHT_JACK, hatc=NIGHT_HAT, **k)

def blueprint_bg(cv):
    cv.im.paste(grad(W, H, (12, 48, 104), (6, 28, 68)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    for x in range(0, W, 40): cv.ln([(x, 0), (x, H)], (140, 200, 255, 26), 1.2)
    for y in range(0, H, 40): cv.ln([(0, y), (W, y)], (140, 200, 255, 26), 1.2)
    for x in range(0, W, 200): cv.ln([(x, 0), (x, H)], (140, 200, 255, 50), 1.6)
    for y in range(0, H, 200): cv.ln([(0, y), (W, y)], (140, 200, 255, 50), 1.6)

PLAN = [[(40, 300), (680, 300), (680, 640), (40, 640), (40, 300)], [(150, 360), (570, 360), (570, 580), (150, 580), (150, 360)], [(330, 270), (390, 270), (390, 360)],
        [(60, 430), (150, 430), (150, 580), (60, 580), (60, 430)], [(570, 430), (660, 430), (660, 580), (570, 580), (570, 430)], [(150, 470), (570, 470)], [(150, 520), (570, 520)],
        [(220, 360), (220, 580)], [(300, 360), (300, 580)], [(420, 360), (420, 580)], [(500, 360), (500, 580)], [(40, 600), (160, 600), (160, 700), (560, 700), (560, 600), (680, 600)]]

def plan(cv, frac, col=(180, 226, 255, 230)):
    n = len(PLAN)
    for i, p in enumerate(PLAN): partial(cv, p, clamp(frac * n - i), col, 3)

# ---------------- escenas ----------------
def s1(cv, t, dur):
    cam = 700 * eo(t / 3.2); cv.im.paste(world('night'), (0, int(-cam * S))); cv.oy = -cam
    prison(cv, 360, 1500, 1.0, t)
    for i in range(4): spr(cv, glow(120, (150, 180, 210), 38, 1.6), 40 + i * 190 + math.sin(t * 0.4 + i) * 30 - 120, 1560 + (i % 2) * 70 - 120)
    tint_man(cv, 360 + math.sin(t * 0.7) * 2, 1930, 1.28, turn=0.0, t=t)
    cv.oy = 0; sparkle(cv, t, 16, 4, 70)
    return {'zoom': 1.0 + 0.05 * eio(t / dur), 'cy': 0.5}

def s2(cv, t, dur):
    cv.im.paste(grad(W, H, (6, 12, 30), (18, 38, 66)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    for r in range(1, 6): cv.ell(360 - r * 90, 690 - r * 90, 360 + r * 90, 690 + r * 90, None, (120, 170, 210, 30), 2)
    for k in range(-4, 5): cv.ln([(360 + k * 90, 250), (360 + k * 90, 1130)], (120, 170, 210, 22), 2)
    sc = back(t / 0.5)
    paste_rot(cv, paper_sprite(330, 430, 'EXTRADICIÓN', 30), 360, 620, -3, max(sc, 0.01))
    tp = wtime(1, 'estados', 3.5); pf = eio((t - (tp - 1.4)) / 2.4)
    if t > tp - 1.6:
        px = lerp(90, 590, pf); py = 380 - math.sin(pf * math.pi) * 150
        for k in range(1, 14):
            f2 = max(0, pf - k * 0.035); cv.ell(lerp(90, 590, f2) - 3, 380 - math.sin(f2 * math.pi) * 150 - 3, lerp(90, 590, f2) + 3, 380 - math.sin(f2 * math.pi) * 150 + 3, (255, 255, 255, 120))
        cv.poly([(px - 26, py + 10), (px + 28, py - 6), (px - 8, py + 22)], (250, 250, 255)); cv.poly([(px - 26, py + 10), (px + 28, py - 6), (px - 2, py + 4)], (200, 210, 226))
    if t > tp: chip(cv, 590, 250, 'EE. UU.', back((t - tp) / 0.4), (255, 120, 110))
    tm = wtime(1, 'miedo', 99)
    man2(cv, 170, 1260, 1.25, turn=1.0, t=t, mood='wow' if t > tm else 'n')
    if t > tm:
        for k in range(3):
            zz = ((t - tm) * 0.8 + k * 0.33) % 1; cv.ell(150 + k * 34 - 5, 940 + zz * 70, 150 + k * 34 + 5, 956 + zz * 70, (150, 210, 255, int(220 * (1 - zz))))
    tn = wtime(1, 'negociar', 99)
    if t > tn: badge(cv, 560, 960, 70 * back((t - tn) / 0.4) + 1, '¿TRATO?', (40, 120, 190), 28)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def s3(cv, t, dur):
    cv.im.paste(grad(W, H, (8, 14, 32), (22, 44, 70)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    paste_rot(cv, paper_sprite(340, 360, 'ACUERDO', 32, lines=4, seal=False), 360, 400, 2, max(back(t / 0.5), 0.01))
    te = wtime(2, 'entregaba', 2.5); fr = clamp((t - te) / 1.6)
    pts = [(190 + i * 7, 480 + math.sin(i * 0.9) * 14 * (1 - i / 60.0) - i * 0.1) for i in range(40)]
    partial(cv, pts, fr, (24, 40, 120), 4)
    pts2 = ridge(1180, 20, 9)
    cv.poly([(x, y + 40) for x, y in ridge(1090, 18, 5)] + [(780, 1280), (-30, 1280)], (14, 28, 50)); cv.poly([(x, y + 80) for x, y in pts2] + [(780, 1280), (-30, 1280)], (8, 20, 34))
    prison(cv, 360, 1210, 0.62, t)
    tv = wtime(2, 'envigado', 99); tc = wtime(2, 'catedral', 99); tm = wtime(2, 'máxima', 99); tpap = wtime(2, 'papel', 99)
    if t > tv: chip(cv, 200, 830, 'ENVIGADO', back((t - tv) / 0.4))
    if t > tc: chip(cv, 520, 830, 'LA CATEDRAL', back((t - tc) / 0.4))
    if t > tm:
        k = back((t - tm) / 0.5); sx, sy = 590, 600
        sh = [(sx - 60 * k, sy - 70 * k), (sx + 60 * k, sy - 70 * k), (sx + 60 * k, sy + 10 * k), (sx, sy + 70 * k), (sx - 60 * k, sy + 10 * k)]; cv.poly(sh, (40, 70, 110)); cv.ln(sh + [sh[0]], (210, 220, 240), 5)
        cv.rr(sx - 20 * k, sy - 20 * k, sx + 20 * k, sy + 20 * k, 5, GOLD, OUT, 2); cv.d.arc([cv.P(sx - 14 * k, sy - 44 * k)[0], cv.P(sx - 14 * k, sy - 44 * k)[1], cv.P(sx + 14 * k, sy - 8 * k)[0], cv.P(sx + 14 * k, sy - 8 * k)[1]], 180, 360, fill=GOLD, width=int(6 * S))
        if t > tpap: cv.ln([(sx - 10, sy - 66), (sx + 8, sy - 20), (sx - 8, sy + 4), (sx + 10, sy + 50)], (255, 90, 90), 5); cv.ln([(sx + 8, sy - 20), (sx + 40, sy - 30)], (255, 90, 90), 4)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def s4(cv, t, dur):
    blueprint_bg(cv); plan(cv, eio((t - 0.4) / 6.0))
    tg = wtime(3, 'guardias', 99)
    cv.tx(360, 220, 'PLANOS · LA CATEDRAL', 30, (190, 226, 255), sh=(0, 0, 0, 120))
    if t > tg:
        for i in range(4):
            a = back((t - tg - i * 0.25) / 0.4)
            if a > 0.05: man2(cv, 90 + i * 140, 1020, 0.62 * min(a, 1), turn=1.0, t=t, jack=(70, 96, 70))
        chip(cv, 360, 790, 'ÉL ELIGE', back((t - tg) / 0.4))
    man2(cv, 640, 1160, 0.95, turn=1.0, t=t, arm='up', mood='up')
    tm = wtime(3, 'mandaba', 99)
    if t > tm: plate(cv, 70, 1210, 520, 1262); cv.tx(295, 1236, 'EL PRESO MANDABA', 30, GOLD)
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def s5_bg():
    k = 'cat_s5'
    if k in SP: return SP[k]
    WW = 2880; wi, hi = WW * S, H * S
    ys = np.linspace(0, 1, hi, dtype=np.float32)[:, None, None]; xs = np.arange(wi)[None, :, None]
    cols = [((8, 14, 34), (30, 52, 80)), ((10, 28, 18), (24, 70, 40)), ((40, 70, 84), (82, 130, 150)), ((34, 24, 22), (76, 52, 40))]
    arr = np.zeros((hi, wi, 3), np.float32)
    for p, (a, b) in enumerate(cols): arr[:, p * 720 * S:(p + 1) * 720 * S, :] = np.array(a, np.float32) * (1 - ys) + np.array(b, np.float32) * ys
    arr += noise_tex(wi, hi, 3, 5).astype(np.float32)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGB'); d = ImageDraw.Draw(im, 'RGBA'); r = random.Random(8)
    cv = Cv(); cv.im = im; cv.d = d
    cv.rr(0, 900, 720, 1280, 0, (50, 44, 40)); cv.rr(80, 380, 640, 900, 0, (58, 72, 94), OUT, 3)                                   # panel 1: portón
    for i in range(14): cv.rr(120 + i * 38, 420, 130 + i * 38, 900, 2, (30, 36, 46))
    spr(cv, glow(160, (255, 220, 150), 160, 1.8), 90 - 160, 300 - 160); spr(cv, glow(160, (255, 220, 150), 160, 1.8), 630 - 160, 300 - 160)
    cv.poly([(720 + 40, 760), (720 + 680, 760), (720 + 720, 1000), (720 + 0, 1000)], (34, 110, 60)); cv.poly([(720 + 40, 760), (720 + 680, 760), (720 + 720, 1000), (720 + 0, 1000)], (255, 255, 255, 14))   # panel 2: cancha
    for i in range(7): cv.poly([(720 + 40 + i * 91, 760), (720 + 40 + i * 91 + 45, 760), (720 + i * 103 + 52, 1000), (720 + i * 103, 1000)], (255, 255, 255, 16))
    cv.ln([(760, 760), (1400, 760), (1440, 1000), (720, 1000), (760, 760)], (240, 255, 240, 190), 4); cv.ln([(1080, 760), (1080, 1000)], (240, 255, 240, 190), 4); cv.ell(1030, 850, 1130, 910, None, (240, 255, 240, 170), 4)
    for gx in (790, 1370): cv.ln([(gx, 700), (gx, 770)], (240, 240, 240), 6); cv.ln([(gx - 26, 700), (gx + 26, 700)], (240, 240, 240), 6)
    spr(cv, cone(40, 420, 700, (255, 240, 200), 60), 1080 - 210, 120)
    cv.rr(1440, 820, 2160, 1280, 0, (60, 100, 120)); cv.ell(1500, 820, 2100, 1090, (206, 210, 220), OUT, 4); cv.ell(1530, 840, 2070, 1060, (52, 160, 206)); cv.ell(1570, 850, 2000, 960, (140, 220, 240, 110))    # panel 3: jacuzzi
    for xx in range(1440, 2160, 60):
        for yy in range(0, 820, 60): cv.rr(xx, yy, xx + 58, yy + 58, 2, (255, 255, 255, 10), (255, 255, 255, 24), 1)
    cv.rr(2200, 250, 2680, 640, 12, (14, 20, 44), (120, 90, 60), 8)                                                              # panel 4: ventana con la ciudad
    for i in range(240):
        x, y = r.uniform(2212, 2668), r.uniform(430, 628); k2 = (y - 430) / 200.0
        if r.random() < 0.3 + k2 * 0.6: cv.ell(x - 2, y - 2, x + 2, y + 2, (255, 214 + int(r.uniform(-30, 20)), 120, int(120 + k2 * 130)))
    cv.poly([(2212, 440), (2300, 410), (2420, 440), (2540, 400), (2668, 436), (2668, 628), (2212, 628)], (6, 10, 24, 80))
    cv.rr(2160, 880, 2880, 1280, 0, (84, 54, 34), OUT, 3); cv.rr(2160, 860, 2880, 900, 6, (132, 86, 52), OUT, 3)
    cv.rr(2200, 700, 2680, 712, 3, (70, 46, 30), OUT, 2)
    for i in range(9):
        bx = 2230 + i * 52; c = [(60, 120, 80), (150, 70, 60), (200, 170, 70), (60, 90, 150)][i % 4]
        cv.rr(bx, 640, bx + 26, 700, 6, c, OUT, 1.6); cv.rr(bx + 8, 620, bx + 18, 642, 3, c, OUT, 1.4); cv.rr(bx + 4, 646, bx + 10, 690, 3, (255, 255, 255, 60))
    im = im.filter(ImageFilter.GaussianBlur(0.8 * S)); SP[k] = im; return im

def s5(cv, t, dur):
    cam = 2160 * eio(t / dur); cv.im.paste(s5_bg(), (int(-cam * S), 0)); cv.ox = -cam
    bt = t * 1.4; bx = 1080 + math.sin(t * 2.2) * 260; by = 900 - abs(math.sin(t * 5)) * 70
    cv.ell(bx - 24, by - 24, bx + 24, by + 24, (248, 248, 248), OUT, 2); cv.ell(bx - 16, by - 16, bx - 2, by - 2, (60, 60, 60)); cv.ell(bx - 22, 960 - 4, bx + 22, 970, (0, 0, 0, 80))
    for i in range(14):
        zz = (t * 0.6 + i * 0.13) % 1; cv.ell(1700 + (i * 37) % 300 - 6, 1020 - zz * 180, 1700 + (i * 37) % 300 + 6, 1020 - zz * 180 + 12, (235, 250, 255, int(190 * (1 - zz))), (255, 255, 255, 120), 1.5)
        cv.ell(1640 + (i * 53) % 420 - 24, 780 - zz * 160, 1640 + (i * 53) % 420 + 24, 800 - zz * 160, (255, 255, 255, int(50 * (1 - zz))))
    cv.ox = 0
    man2(cv, 360, 1150 + abs(math.sin(t * 7)) * -3, 1.15, turn=0.62, t=t, walk=1.0)
    for word, txt, k in (('fútbol', 'CAMPO DE FÚTBOL', 0), ('jacuzzi', 'JACUZZI', 1), ('bar', 'BAR', 2), ('ciudad', 'VISTA A MEDELLÍN', 3)):
        tw = wtime(4, word, 99)
        if t > tw and (k == 3 or t < wtime(4, ['jacuzzi', 'bar', 'ciudad', 'zzz'][k], 99)): chip(cv, 360, 330, txt, back((t - tw) / 0.4))
    if t < 3.2: chip(cv, 360, 250, '19 JUN 1991', back(t / 0.4), (255, 255, 255))
    return {'zoom': 1.03, 'cy': 0.55}

def s6(cv, t, dur):
    cv.im.paste(grad(W, 640, (42, 64, 88), (90, 112, 130)), (0, 0)); cv.im.paste(grad(W, 640, (96, 62, 44), (48, 30, 24)), (0, 640 * S)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    cv.rr(0, 590, W, 650, 0, (30, 36, 44)); cv.ln([(0, 640), (W, 640)], GOLD, 6)
    for k in range(10): cv.rr(40 + k * 70, 520, 56 + k * 70, 600, 2, (60, 66, 76))
    cv.rr(90, 560, 630, 580, 4, (230, 60, 60), OUT, 2)
    for k in range(5): cv.poly([(100 + k * 110, 560), (130 + k * 110, 560), (110 + k * 110, 580), (90 + k * 110, 580)], (255, 255, 255))
    for sx in (190, 530): man2(cv, sx, 560, 0.92, turn=1.0, t=t + sx, jack=(78, 96, 66), hatc=(88, 104, 74))
    cv.rr(120, 1050, 620, 1280, 8, (118, 76, 44), OUT, 3); cv.rr(120, 1050, 620, 1068, 8, (170, 118, 70), OUT, 3)
    man2(cv, 300, 1130, 1.0, turn=1.0, t=t); cv.rr(120, 1080, 620, 1280, 8, (118, 76, 44), OUT, 3); cv.rr(120, 1080, 620, 1098, 8, (170, 118, 70), OUT, 3)
    cv.rr(480, 1020, 570, 1080, 10, (20, 20, 24), OUT, 2); cv.ln([(490, 1020), (560, 1020)], (60, 60, 68), 10); cv.ell(510, 1040, 540, 1068, (60, 60, 68))
    for i in range(6):
        zz = (t * 0.45 + i * 0.17) % 1; paste_rot(cv, paper_sprite(46, 58, 'ORDEN', 8, lines=2, seal=False), 460 + zz * 190 - i * 14, 1000 - zz * 640, zz * 140 + i * 30, 0.8 * (1 - zz * 0.4))
    tb = wtime(5, 'bidones', 99)
    if t > tb - 0.3:
        a = eo((t - tb + 0.3) / 0.4); mx, my = 200, 1210
        for i in range(3): spr(cv, box_sprite(46, 28, 8, 0, 1.0), mx - 30 + i * 22, my - 98 - i * 4)
        cv.rr(mx - 44, my - 90, mx + 44, my + 4, 10, (232, 236, 242, int(255 * a)), OUT, 2.4); cv.rr(mx - 44, my - 50, mx + 44, my - 28, 2, (60, 120, 200, int(255 * a))); cv.rr(mx - 30, my - 84, mx - 16, my - 6, 4, (255, 255, 255, 80))
    gx, gy = 600, 640; cv.ell(gx - 108, gy - 108, gx + 108, gy + 108, (10, 14, 20), GOLD, 5); cv.ell(gx - 94, gy - 94, gx + 94, gy + 94, (22, 30, 40))
    for k in range(25):
        a = math.radians(-210 + k * 7.5); c = (80, 200, 110) if k < 12 else ((246, 198, 66) if k < 19 else (230, 60, 56))
        cv.ln([(gx + math.cos(a) * 66, gy + math.sin(a) * 66), (gx + math.cos(a) * 84, gy + math.sin(a) * 84)], c, 5)
    ang = math.radians(-205 + 170 * eio(t / dur) + math.sin(t * 9) * 2); cv.ln([(gx, gy), (gx + math.cos(ang) * 70, gy + math.sin(ang) * 70)], (255, 255, 255), 5); cv.ell(gx - 9, gy - 9, gx + 9, gy + 9, (230, 60, 56))
    cv.tx(gx, gy + 40, 'PRESIÓN', 18, GOLD)
    cv.rr(14, 300, 190, 350, 12, (8, 12, 18, 220), GOLD, 2.5); cv.tx(102, 325, 'AFUERA', 22, GOLD); cv.rr(14, 700, 190, 750, 12, (8, 12, 18, 220), GOLD, 2.5); cv.tx(102, 725, 'ADENTRO', 22, GOLD)
    return {'zoom': 1.0 + 0.03 * eio(t / dur), 'cy': 0.5}

def s7(cv, t, dur):
    cv.im.paste(grad(W, H, (4, 8, 22), (28, 50, 78)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA'); sparkle(cv, t, 30, 3, 90)
    prison(cv, 360, 1180, 0.88, t)
    fl = 0.8 + 0.2 * math.sin(t * 13) * (1 if int(t * 3) % 7 else 0.2)
    spr(cv, glow(260, (255, 80, 160), int(120 * fl), 1.7), 360 - 260, 560 - 260)
    cv.rr(120, 500, 600, 620, 18, (10, 8, 16), (255, 110, 190), 6); cv.rr(132, 512, 588, 608, 12, None, (255, 255, 255, int(120 * fl)), 2)
    cv.tx(360, 540, 'HOTEL', 52, (255, 150, 210, int(255 * fl)), sh=(0, 0, 0, 100)); cv.tx(360, 592, 'ESCOBAR', 40, (255, 240, 120, int(255 * fl)))
    tp = wtime(6, 'prensa', 1.0)
    for i, (txt, x, y, a) in enumerate((('¿CÁRCEL O HOTEL?', 170, 840, -8), ('LUJOS EN LA CATEDRAL', 560, 880, 7), ('EL PAÍS SE INDIGNA', 360, 1060, -3))):
        sc = back((t - tp - i * 0.35) / 0.45)
        if sc > 0.05: paste_rot(cv, paper_sprite(250, 190, txt if len(txt) < 17 else txt[:13] + '…', 18, (240, 236, 214), 4, False), x, y, a + (1 - min(sc, 1)) * 40, 1.0 * min(sc, 1.05))
    tb = wtime(6, 'broma', 99)
    if t > tb:
        k = back((t - tb) / 0.4); cv.ell(470 - 80 * k, 340 - 50 * k, 470 + 80 * k, 340 + 50 * k, (255, 255, 255, 240), OUT, 3); cv.poly([(420, 380), (440, 420), (460, 384)], (255, 255, 255, 240))
        if k > 0.5: cv.tx(470, 342, 'JA JA JA', int(30 * min(k, 1)), (30, 30, 40))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def chair(cv, x, y, s=1.0, col=(86, 60, 44)):
    cv.rr(x - 40 * s, y - 120 * s, x + 40 * s, y - 20 * s, 8 * s, col, OUT, 3); cv.rr(x - 44 * s, y - 24 * s, x + 44 * s, y, 6 * s, shade(col, 1.2), OUT, 3)
    for sx in (-1, 1): cv.rr(x + sx * 36 * s - 5 * s, y, x + sx * 36 * s + 5 * s, y + 90 * s, 3, shade(col, 0.8), OUT, 2.4)

def s8(cv, t, dur):
    cv.im.paste(grad(W, H, (4, 3, 8), (22, 12, 20)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    pulse = 0.5 + 0.5 * math.sin(t * 3)
    spr(cv, glow(520, (210, 20, 34), int(60 + 50 * pulse), 1.6), 360 - 520, 780 - 520)
    spr(cv, cone(60, 460, 900, (255, 244, 220), 72), 360 - 230, 120)
    cv.ell(100, 1090, 620, 1180, (0, 0, 0, 90)); chair(cv, 250, 1030, 1.15); chair(cv, 470, 1030, 1.15)
    man2(cv, 640, 1200, 0.9, turn=0.0, t=t, jack=(40, 30, 30), hatc=(90, 80, 60))
    k = back(t / 0.6); paste_rot(cv, paper_sprite(250, 190, 'INFORME', 28, (222, 190, 120), 4, False), 360, 400 + (1 - min(k, 1)) * -200, -3)
    ts = wtime(7, 'señalaron', 99)
    if t > ts: stamp(cv, 'RESPONSABLE', 360, 420, 40, (230, 66, 60), -8, max(back((t - ts) / 0.4), 0.01))
    return {'zoom': 1.0 + 0.05 * eio(t / dur), 'cy': 0.6}

def s9(cv, t, dur):
    cv.im.paste(grad(W, H, (96, 80, 68), (46, 36, 32)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    cv.rr(60, 260, 300, 640, 6, (120, 170, 214), OUT, 6)
    for k in range(5): cv.rr(90 + k * 44, 260, 100 + k * 44, 640, 2, (24, 24, 30))
    for k in range(5): cv.poly([(120 + k * 70, 640), (150 + k * 70, 640), (560 + k * 90, 1250), (520 + k * 90, 1250)], (255, 236, 170, 22))
    cv.rr(0, 1150, W, 1280, 0, (36, 28, 26))
    man2(cv, 170, 1150, 1.15, turn=1.0, t=t, jack=(84, 92, 104), hatc=(60, 66, 80))
    paste_rot(cv, paper_sprite(190, 250, 'TRASLADO', 24, lines=4, seal=True), 345, 900, -6 + math.sin(t * 2) * 2)
    tn = wtime(8, 'aceptarlo', 99); tc = wtime(8, 'comunicárselo', 99)
    shake = math.sin(t * 60) * 5 * clamp(1 - (t - tn) / 0.5) if t > tn else 0
    cv.ox = shake
    man2(cv, 530, 1150, 1.15, turn=1.0, t=t, mood='angry', arm='up' if t > tn else 'down')
    cv.ox = 0
    if t > tn: stamp(cv, 'NO', 380, 700, 120, (236, 60, 54), -10, max(back((t - tn) / 0.35), 0.01) * 1.1)
    if t > wtime(8, 'viceministro', 99): chip(cv, 200, 470, 'VICEMINISTRO DE JUSTICIA', back((t - wtime(8, 'viceministro', 99)) / 0.4)) if False else None
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.55}

def truck(cv, x, y, s=1.0, t=0.0):
    cv.ell(x - 64 * s, y - 10 * s, x + 64 * s, y + 12 * s, (0, 0, 0, 120))
    cv.rr(x - 60 * s, y - 62 * s, x + 30 * s, y - 8 * s, 6, (58, 74, 54), OUT, 2.4); cv.rr(x + 30 * s, y - 50 * s, x + 66 * s, y - 8 * s, 6, (70, 88, 64), OUT, 2.4); cv.rr(x + 40 * s, y - 44 * s, x + 62 * s, y - 28 * s, 3, (160, 200, 220), OUT, 1.6)
    for wx in (-34, 40): cv.ell(x + wx * s - 13 * s, y - 20 * s, x + wx * s + 13 * s, y + 6 * s, (20, 20, 24), OUT, 2)
    spr(cv, glow(60 * s, (255, 240, 180), 220, 1.5), x + 66 * s - 60 * s, y - 28 * s - 60 * s); cv.poly([(x + 66 * s, y - 32 * s), (x + 66 * s + 220 * s, y - 70 * s), (x + 66 * s + 220 * s, y + 20 * s)], (255, 240, 190, 40))

def s10(cv, t, dur):
    cam = 700; cv.im.paste(world('night'), (0, int(-cam * S))); cv.oy = -cam
    prison(cv, 250, 1500, 0.85, t)
    for i, (x0, x1) in enumerate(((-260, 90), (-420, 40), (-600, -30))):
        truck(cv, lerp(x0, x1, eo((t - 0.5 - i * 0.5) / 2.2)), 1790 + i * 40, 0.9, t)
    for i in range(5): tint_man(cv, 120 + i * 60, 1640, 0.36, turn=1.0, t=t + i) if t > 2.5 else None
    te = wtime(9, 'estaba', 99); ta = wtime(9, 'atrás', 99)
    if t > ta:
        pr = eio((t - ta) / 4.2)
        for i in range(4):
            x = lerp(430, 640 + i * 12, clamp(pr * 1.1 - i * 0.04)); y = lerp(1530, 1700 + i * 26, clamp(pr * 1.1 - i * 0.04))
            tint_man(cv, x, y, 0.3 + pr * 0.14, turn=0.0, t=t + i, walk=1.0)
            cv.poly([(x, y - 40), (x + 110 + i * 14, y - 70), (x + 110 + i * 14, y - 10)], (255, 240, 190, 36))
    cv.oy = 0
    if t > te: stamp(cv, 'CELDA VACÍA', 360, 360, 50, (240, 240, 255), -4, max(back((t - te) / 0.4), 0.01) * 0.9)
    return {'zoom': 1.0 + 0.05 * eio(t / dur), 'cy': 0.55}

def s11(cv, t, dur):
    blueprint_bg(cv); plan(cv, 1.0)
    tr = wtime(10, 'ruta', 1.0)
    path = [(360, 560), (360, 620), (470, 650), (600, 600), (640, 480), (620, 300), (660, 180), (700, 110)]
    if t > tr - 0.2:
        pts = path; fr = eio((t - tr + 0.2) / 3.0); partial(cv, pts, fr, (255, 90, 90), 6)
        if fr > 0.97: chip(cv, 560, 90, 'SALIDA', back((t - tr - 2.6) / 0.4), (255, 120, 110))
    tv = wtime(10, 'vigiló', 99)
    cv.rr(690, 280, 714, 300, 2, (180, 226, 255, 120))
    if t > tv:
        k = back((t - tv) / 0.4); cv.tx(360, 760, 'TORRE SIN GUARDIA', int(32 * min(k, 1)), (255, 255, 255)); cv.tx(360, 810, '?', int(60 * min(k, 1)), GOLD)
    td = wtime(10, 'diseñar', 99)
    if t > td: plate(cv, 70, 1000, 650, 1100); cv.tx(360, 1050, 'DISEÑADA CON SU AYUDA', 30, GOLD); man2(cv, 120, 1250, 0.7, turn=1.0, t=t, arm='up', mood='up')
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def s12(cv, t, dur):
    cv.im.paste(grad(W, H, (6, 10, 22), (14, 24, 44)), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA'); r = random.Random(5)
    for x in range(0, W, 60): cv.ln([(x, 0), (x, H)], (80, 130, 190, 28), 1.5)
    for y in range(0, H, 60): cv.ln([(0, y), (W, y)], (80, 130, 190, 28), 1.5)
    for i in range(70): bx, by = r.uniform(10, 700), r.uniform(100, 1260); cv.rr(bx, by, bx + r.uniform(20, 50), by + r.uniform(20, 60), 2, (20, 34, 56, 200)); cv.ell(bx + 4, by + 4, bx + 8, by + 8, (255, 214, 120, 160))
    hx = 100 + (t * 90) % 700; hy = 300 + math.sin(t * 0.9) * 60
    cv.poly([(hx, hy + 10), (hx - 220 + math.sin(t) * 40, 1100), (hx + 220 + math.sin(t) * 40, 1100)], (255, 240, 190, 36))
    cv.ell(hx - 34, hy - 18, hx + 34, hy + 18, (40, 52, 60), OUT, 2); cv.ln([(hx - 34, hy - 6), (hx - 96, hy - 20)], (40, 52, 60), 6); cv.ln([(hx - 52 * math.cos(t * 40), hy - 26), (hx + 52 * math.cos(t * 40), hy - 26)], (200, 210, 220), 3)
    months = ['JUL 1992', 'AGO 1992', 'SEP 1992', 'OCT 1992', 'NOV 1992', 'DIC 1992', 'ENE 1993', 'FEB 1993', 'MAR 1993', 'ABR 1993', 'MAY 1993', 'JUN 1993', 'JUL 1993', 'AGO 1993', 'SEP 1993', 'OCT 1993', 'NOV 1993', 'DIC 1993']
    ts = 2.6; te = dur - 2.0; p = clamp((t - ts) / (te - ts)) * (len(months) - 1); idx = int(p); fr = p - idx
    sy = abs(math.cos(fr * math.pi * 0.5)) if p < len(months) - 1 else 1.0
    cal = Image.new('RGBA', (330 * S, 260 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(cal)
    d.rounded_rectangle([0, 0, 330 * S, 260 * S], radius=18 * S, fill=(246, 242, 230), outline=(150, 140, 120), width=3 * S); d.rounded_rectangle([0, 0, 330 * S, 70 * S], radius=18 * S, fill=(200, 50, 50))
    d.text((165 * S, 36 * S), 'CALENDARIO', font=font(26 * S), fill=(255, 255, 255), anchor='mm'); d.text((165 * S, 156 * S), months[idx], font=font(52 * S), fill=(36, 36, 52), anchor='mm')
    cal = cal.resize((cal.width, max(2, int(cal.height * (0.4 + 0.6 * sy)))), Image.BICUBIC); cv.layer_paste(cal, 360, 640)
    k = back(t / 0.5)
    paste_rot(cv, paper_sprite(250, 160, 'LA FUGA', 34, (240, 236, 214), 3, False), 360, 1060, -4, max(min(k, 1.0), 0.01) * (1 if t < 3.2 else clamp(1 - (t - 3.2) / 0.5)))
    tc = wtime(11, 'cacería', 99)
    if t > tc: plate(cv, 70, 220, 650, 290); cv.tx(360, 255, 'LA GRAN CACERÍA', 32, GOLD)
    if t > dur - 2.4: chip(cv, 360, 880, 'CASI 1 AÑO Y MEDIO', back((t - dur + 2.4) / 0.4))
    return {'zoom': 1.0 + 0.04 * eio(t / dur), 'cy': 0.5}

def s13(cv, t, dur):
    rise = eio(clamp((t - (dur - 2.8)) / 2.6)); cam = 700 * (1 - rise)
    cv.im.paste(world('dawn'), (0, int(-cam * S))); cv.oy = -cam
    tr = wtime(12, 'religiosos', 3.0); cg = clamp((t - tr + 0.3) / 1.0)
    prison(cv, 360, 1500, 1.0, t, lit=0.0, sweep=False, cross_glow=cg)
    for i in range(5):
        bx = (t * 40 + i * 140) % 820 - 60; by = 1000 + math.sin(t * 2 + i) * 20 + i * 24; fl = math.sin(t * 9 + i) * 6
        cv.ln([(bx - 12, by - 6 + fl), (bx, by), (bx + 12, by - 6 + fl)], (30, 36, 50), 3)
    man2(cv, 360, 1930, 1.28, turn=0.0, t=t, jack=(110, 74, 60), hatc=(196, 170, 120))
    cv.oy = 0
    a = eio(clamp((t - (dur - 2.6)) / 2.4))
    if a > 0:
        c2 = Cv(); c2.im.paste(world('night'), (0, int(-cam * S))); c2.oy = -cam; prison(c2, 360, 1500, 1.0, t); tint_man(c2, 360, 1930, 1.28, turn=0.0, t=t); cv.im = Image.blend(cv.im, c2.im, a); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    return {'zoom': 1.0 + 0.03 * eio(t / dur), 'cy': 0.5}

def _scene_at(t):
    for i in range(len(START) - 1, -1, -1):
        if t >= START[i]: return i
    return 0
RQ.scene_at = _scene_at
RQ.SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'preview':
        os.makedirs('preview', exist_ok=True); import time; t0 = time.time(); picks = []
        for i in range(13):
            st = int(START[i] * FPS); picks.append(st + int(min(DURS[i] * 0.55, DURS[i] - 0.5) * FPS))
        sheet = Image.new('RGB', (240 * 7, 427 * 2))
        for k, n in enumerate(picks):
            try: im = Image.frombytes('RGB', (W, H), RQ.frame(n))
            except Exception as e:
                import traceback; print('ERR escena', k + 1, e); traceback.print_exc(limit=-2); continue
            im.save(f'preview/e{k + 1}.png'); sheet.paste(im.resize((240, 427)), ((k % 7) * 240, (k // 7) * 427))
        sheet.save('preview/sheet.png'); print('ok', round((time.time() - t0) / 13, 2), 's/frame', NFR, 'frames', round(TOTAL, 1), 's'); sys.exit()
    from multiprocessing import Pool
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', 'video_silent.mp4'], stdin=subprocess.PIPE)
    with Pool(4) as p:
        for k, b in enumerate(p.imap(RQ.frame, range(NFR), chunksize=4)):
            ff.stdin.write(b)
            if k % 200 == 0: print(k, '/', NFR, flush=True)
    ff.stdin.close(); ff.wait(); print('video listo')
