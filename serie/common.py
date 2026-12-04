"""Primitivas comunes de la serie (se apoyan en render_hq / render_cat)."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render_hq as RQ
from render_hq import *
from render_cat import paper_sprite, paste_rot, chip, partial, ridge, pine, man2, blueprint_bg

def bg(cv, top, bot):
    cv.im.paste(grad(W, H, top, bot), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')

def vlabel(cv, text, y=330, col=GOLD, a=255, size=26):
    w = len(text) * (size * 0.78) + 50
    spr(cv, glow(max(w / 2, 70), col, 70, 2.2), 360 - max(w / 2, 70), y - max(w / 2, 70))
    cv.rr(360 - w / 2, y - size, 360 + w / 2, y + size, 16, (8, 12, 18, 232), col, 3); cv.tx(360, y, text, size, col)

def star(cv, x, y, r, col=(255, 255, 255), a=255, rot=0.0):
    pts = []
    for k in range(8):
        ang = rot + k * math.pi / 4; rr = r if k % 2 == 0 else r * 0.18
        pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
    cv.poly(pts, col + (a,))

def gem(cv, x, y, r, col=(150, 220, 255), rot=0.0, sp=0.0, t=0.0):
    """Diamante (vista lateral) con facetas y destello."""
    pts = {'tl': (x - r * 0.5, y - r * 0.62), 'tr': (x + r * 0.5, y - r * 0.62), 'l': (x - r, y - r * 0.2), 'r': (x + r, y - r * 0.2), 'b': (x, y + r), 'm': (x, y - r * 0.2)}
    cv.poly([pts['tl'], pts['tr'], pts['r'], pts['l']], shade(col, 1.15))
    cv.poly([pts['tl'], pts['m'], pts['l']], shade(col, 1.45)); cv.poly([pts['tr'], pts['m'], pts['r']], shade(col, 0.82)); cv.poly([pts['tl'], pts['tr'], pts['m']], (255, 255, 255, 190))
    cv.poly([pts['l'], pts['r'], pts['b']], shade(col, 0.72)); cv.poly([pts['l'], pts['m'], pts['b']], shade(col, 1.05)); cv.poly([pts['r'], pts['m'], pts['b']], shade(col, 0.55))
    for a, b in (('tl', 'l'), ('tr', 'r'), ('l', 'r'), ('l', 'b'), ('r', 'b'), ('m', 'b'), ('tl', 'm'), ('tr', 'm')): cv.ln([pts[a], pts[b]], (255, 255, 255, 110), max(1.0, r * 0.03))
    cv.ln([pts['tl'], pts['tr'], pts['r'], pts['b'], pts['l'], pts['tl']], (255, 255, 255, 170), max(1.5, r * 0.04))
    if sp > 0: star(cv, x - r * 0.3, y - r * 0.5, r * (0.5 + 0.5 * math.sin(t * 6)) * sp, (255, 255, 255), 230, rot)

def skyline(cv, y0, seed, t=0.0, col=(10, 16, 28), win=(255, 214, 120), n=22, hmin=120, hmax=360):
    r = random.Random(seed); x = -20
    while x < W + 20:
        w = r.uniform(46, 96); h = r.uniform(hmin, hmax)
        cv.rr(x, y0 - h, x + w, y0 + 600, 2, col, None); cv.rr(x, y0 - h, x + w, y0 - h + 5, 1, (255, 255, 255, 26))
        for wy in range(int(y0 - h + 18), int(y0 - 16), 26):
            for wx in range(int(x + 8), int(x + w - 10), 16):
                if r.random() < 0.38: cv.rr(wx, wy, wx + 8, wy + 13, 1, win + (200,), None)
        x += w + r.uniform(0, 10)

def counter_plate(cv, text, sub, y, col=GOLD, a=255, w=300):
    plate(cv, 360 - w, y - 74, 360 + w, y + 74, col)
    cv.tx(360, y - 40, sub, 22, (186, 200, 206, a)); cv.tx(360, y + 14, text, 54, col + (a,), sh=(0, 0, 0, 170))

def clamp01(x): return clamp(x)

def vignette_dark(cv, a=110): RQ.sparkle  # (la viñeta real se aplica en post)

def person(cv, x, y, s=1.0, col=(20, 26, 40), t=0.0, walk=0.0, hat=False):
    """Silueta de persona (para grupos)."""
    sw = math.sin(t * 7) * walk
    cv.ell(x - 30 * s, y - 8 * s, x + 30 * s, y + 8 * s, (0, 0, 0, 90))
    cv.rr(x - 14 * s + sw * 5 * s, y - 70 * s, x - 2 * s + sw * 5 * s, y, 4 * s, shade(col, 0.8), None); cv.rr(x + 2 * s - sw * 5 * s, y - 70 * s, x + 14 * s - sw * 5 * s, y, 4 * s, shade(col, 0.8), None)
    cv.rr(x - 20 * s, y - 130 * s, x + 20 * s, y - 62 * s, 8 * s, col, None)
    cv.rr(x - 30 * s, y - 126 * s, x - 18 * s, y - 70 * s, 6 * s, shade(col, 1.15), None); cv.rr(x + 18 * s, y - 126 * s, x + 30 * s, y - 70 * s, 6 * s, shade(col, 1.15), None)
    cv.ell(x - 15 * s, y - 158 * s, x + 15 * s, y - 128 * s, shade(col, 1.3), None)
    if hat: cv.ell(x - 22 * s, y - 150 * s, x + 22 * s, y - 140 * s, shade(col, 0.7), None); cv.rr(x - 13 * s, y - 168 * s, x + 13 * s, y - 148 * s, 6 * s, shade(col, 0.7), None)

def arrow(cv, x0, y0, x1, y1, col=GOLD, w=6):
    cv.ln([(x0, y0), (x1, y1)], col, w); a = math.atan2(y1 - y0, x1 - x0)
    cv.poly([(x1, y1), (x1 - 22 * math.cos(a - 0.45), y1 - 22 * math.sin(a - 0.45)), (x1 - 22 * math.cos(a + 0.45), y1 - 22 * math.sin(a + 0.45))], col)

def mini_bar(cv, x0, y0, x1, y1, frac, col=GOLD, back=(20, 26, 36, 220)):
    cv.rr(x0, y0, x1, y1, (y1 - y0) / 2, back, (255, 255, 255, 60), 2)
    if frac > 0.01: cv.rr(x0 + 3, y0 + 3, x0 + 3 + (x1 - x0 - 6) * clamp(frac), y1 - 3, (y1 - y0 - 6) / 2, col, None)

def cue(seg, word, default=99.0):
    return wtime(seg, word, default)

def appear(t, t0, dur=0.4): return back((t - t0) / dur) if t > t0 else 0.0
