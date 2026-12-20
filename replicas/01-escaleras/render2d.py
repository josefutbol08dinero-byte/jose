"""Réplica 'Escaleras' (1080x1920, 30 fps): 3 escaleras de piedra con LEDs, escenario oscuro,
personajes de caricatura blancos con contorno. Uso: python3 render.py salida.mp4 sonido.wav [t1,t2,...]"""
import math
import os
import subprocess
import sys
from multiprocessing import Pool

import cairo
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timeline import *  # noqa: E402

NF = int(DUR * FPS)
TAU = math.tau

# ------------------------------------------------------------------ geometría (proyección axonométrica)
EX = (0.96, 0.27)      # eje x: ancho de la escalera
EY = (0.95, -0.33)     # eje y: profundidad (sube la escalera)
D, HH, WS, GAP = 56.0, 50.0, 210.0, 46.0
XS = [s * (WS + GAP) for s in range(3)]          # 0 Obsesión, 1 Disciplina, 2 Motivación


def P(x, y, z):
    return (x * EX[0] + y * EY[0], x * EX[1] + y * EY[1] - z)


def step_top(i):
    return (min(i, N_STEPS) + 1) * HH


def feet_z(k):
    n = int(math.floor(k))
    f = k - n
    if n >= N_STEPS:
        return step_top(N_STEPS)
    return step_top(n) + HH * smooth((f - 0.45) / 0.35) * (1 if n + 1 <= N_STEPS else 0)


# ------------------------------------------------------------------ utilidades
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ramp(t, a, b):
    return smooth((t - a) / (b - a)) if b > a else float(t >= a)


def lerp(a, b, w):
    return a + (b - a) * w


def rnd(i, k=0):
    v = math.sin(i * 12.9898 + k * 78.233) * 43758.5453
    return v - math.floor(v)


def decay(t, t0, tau):
    return math.exp(-(t - t0) / tau) if t >= t0 else 0.0


def rgb(ctx, c, a=1.0):
    ctx.set_source_rgba(c[0], c[1], c[2], a)


def poly(ctx, pts, w):
    ctx.set_line_width(w)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.stroke()


def face_path(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()


# ------------------------------------------------------------------ precálculo por fotograma
KEYS = [K_OBS, K_DIS, K_MOT]
KF = [[interp(k, f / FPS) for f in range(NF + 1)] for k in KEYS]
MAXK = []
for s in range(3):
    m, arr = -1.0, []
    for f in range(NF + 1):
        m = max(m, KF[s][f])
        arr.append(m)
    MAXK.append(arr)
PH = []
for s in range(3):
    ph, arr = 0.0, []
    for f in range(NF + 1):
        arr.append(ph)
        sp = (KF[s][min(NF, f + 1)] - KF[s][f]) * FPS
        ph += abs(sp) * 0.5 * TAU / FPS
    PH.append(arr)


def char_world(s, k):
    return P(XS[s] + WS / 2, (k + 0.5) * D, feet_z(k))


# cámara: sigue al grupo, suavizada
CAM = []
cx, cy = None, None
for f in range(NF + 1):
    pts = [char_world(s, KF[s][f]) for s in range(3)]
    mx = sum(p[0] for p in pts) / 3
    my = sum(p[1] for p in pts) / 3 - 90
    if cx is None:
        cx, cy = mx, my
    cx += (mx - cx) * 0.06
    cy += (my - cy) * 0.06
    CAM.append((cx, cy))


def fidx(t):
    return min(NF, max(0, int(round(t * FPS))))


# ------------------------------------------------------------------ poses de los personajes
L_THIGH, L_SHIN, L_TORSO, R_HEAD = 34, 34, 50, 27
L_UARM, L_FARM, LW, TW, OUT = 28, 27, 19, 32, 3.2
WHITE = (0.97, 0.97, 0.98)
BACKC = (0.80, 0.81, 0.85)
LINE = (0.13, 0.13, 0.15)
BLOOD = (0.62, 0.04, 0.06)


def PZ(**kw):
    p = dict(lean=0.0, l1a=0.1, l1b=0.1, l2a=-0.1, l2b=-0.1, a1a=0.15, a1b=0.3, a2a=-0.15, a2b=-0.05, rot=0.0)
    p.update(kw)
    return p


def blend(p, q, w):
    return {k: lerp(p[k], q[k], w) for k in p}


def climb_pose(ph, k=1.0):
    s, s2 = math.sin(ph), math.sin(ph + math.pi)
    t1 = 0.45 + 0.75 * s * k
    t2 = 0.45 + 0.75 * s2 * k
    return PZ(lean=0.2 * k + 0.05,
              l1a=t1, l1b=t1 - (0.25 + 1.25 * max(0, s)) * k,
              l2a=t2, l2b=t2 - (0.25 + 1.25 * max(0, s2)) * k,
              a1a=-0.65 * s * k, a1b=-0.65 * s * k + 1.1,
              a2a=0.65 * s * k, a2b=0.65 * s * k + 1.1)


def crawl_pose(ph):
    s = math.sin(ph)
    return PZ(lean=1.2, l1a=-1.25, l1b=-1.45, l2a=-1.05, l2b=-1.35,
              a1a=0.95 + 0.45 * s, a1b=0.55 + 0.45 * s, a2a=0.95 - 0.45 * s, a2b=0.55 - 0.45 * s)


STAND = PZ()
STAND_HIP = PZ(a1a=-0.55, a1b=0.95, a2a=0.1, a2b=0.15, l1a=0.15, l1b=0.15, l2a=-0.15, l2b=-0.15)
SLUMP = PZ(lean=-0.38, l1a=1.45, l1b=1.55, l2a=1.25, l2b=1.45, a1a=-0.55, a1b=-0.45, a2a=0.35, a2b=0.6)
FLAIL = PZ(lean=-0.3, l1a=0.9, l1b=0.4, l2a=-0.3, l2b=-0.8, a1a=2.5, a1b=2.9, a2a=-2.3, a2b=-2.8)
LIE = PZ(lean=0.0, l1a=0.5, l1b=0.0, l2a=0.1, l2b=0.1, a1a=2.6, a1b=2.9, a2a=0.4, a2b=0.6, rot=-1.5)
HUG = PZ(lean=0.55, l1a=1.25, l1b=-0.35, l2a=1.15, l2b=-0.4, a1a=0.95, a1b=1.75, a2a=0.85, a2b=1.6)
STARTLE = PZ(lean=-0.15, l1a=0.35, l1b=0.3, l2a=-0.35, l2b=-0.3, a1a=2.2, a1b=2.6, a2a=-2.0, a2b=-2.5)
TIRED = PZ(lean=0.75, l1a=0.35, l1b=0.2, l2a=-0.2, l2b=-0.2, a1a=0.85, a1b=0.55, a2a=0.65, a2b=0.4)


def state(s, t):
    """(k, pose, cara, extras)"""
    f = fidx(t)
    k = KF[s][f]
    ph = PH[s][f]
    sp = (interp(KEYS[s], t + 0.03) - interp(KEYS[s], t - 0.03)) / 0.06
    ex = {}
    if s == 1:  # Disciplina
        pose = climb_pose(ph, 1.0)
        pose = blend(pose, STAND_HIP, ramp(t, 14.3, 14.8))
        return k, pose, "calm", ex
    if s == 0:  # Obsesión
        pose = climb_pose(ph, 1.25)
        pose = blend(pose, crawl_pose(ph * 1.6), ramp(t, OBS_CRAWL - 0.2, OBS_CRAWL + 0.3))
        pose = blend(pose, SLUMP, ramp(t, OBS_SLUMP - 0.2, OBS_SLUMP + 0.4))
        face = "crazy" if t < OBS_DROP1 else ("hurt" if t < OBS_SLUMP else "broken")
        ex["damage"] = clamp((t - OBS_RED) / (OBS_SLUMP - OBS_RED))
        ex["no_farm2"] = t >= OBS_DROP1
        ex["no_shin2"] = t >= OBS_DROP2
        return k, pose, face, ex
    # Motivación
    pose = climb_pose(ph, 1.2)
    face = "happy"
    for a, b in MOT_FALLS:
        if a <= t < b + 0.7:
            w_in = ramp(t, a, a + 0.12)
            fl = dict(FLAIL)
            fl["rot"] = -TAU * 1.2 * clamp((t - a) / (b - a)) if b - a > 0.8 else -1.6 * ramp(t, a, b)
            pose = blend(pose, fl, w_in)
            if t >= b:
                pose = blend(pose, LIE, 1 - ramp(t, b + 0.25, b + 0.7)) if b - a < 0.8 else LIE
            face = "shock"
    if t >= MOT_FALLS[2][1]:
        pose = blend(LIE, HUG, ramp(t, MOT_SIT - 0.2, MOT_SIT + 0.3))
        face = "tired" if t < MOT_SLEEP else "sleep"
        if t >= MOT_WAKE:
            pose = blend(HUG, STARTLE, ramp(t, MOT_WAKE, MOT_WAKE + 0.12))
            face = "shock"
            pose = blend(pose, climb_pose(ph, 1.35), ramp(t, MOT_WAKE + 0.25, MOT_WAKE + 0.45))
            if t > MOT_WAKE + 0.4:
                face = "panic"
        if t >= MOT_TIRED - 0.1:
            pose = blend(pose, TIRED, ramp(t, MOT_TIRED - 0.1, MOT_TIRED + 0.4))
            face = "exhausted"
    ex["zzz"] = MOT_SLEEP + 0.2 <= t < MOT_WAKE
    ex["alert"] = MOT_WAKE <= t < MOT_WAKE + 0.6
    ex["sweat"] = t >= MOT_TIRED
    return k, pose, face, ex


def skeleton(pose, fx, fy):
    lean, rot = pose["lean"], pose["rot"]
    up = (math.sin(lean), -math.cos(lean))
    neck = (up[0] * L_TORSO, up[1] * L_TORSO)
    head = (neck[0] + up[0] * (R_HEAD + 2), neck[1] + up[1] * (R_HEAD + 2))
    sh = (up[0] * (L_TORSO - 8), up[1] * (L_TORSO - 8))

    def limb(o, a, b, l1, l2):
        m = (o[0] + math.sin(a) * l1, o[1] + math.cos(a) * l1)
        e = (m[0] + math.sin(b) * l2, m[1] + math.cos(b) * l2)
        return m, e

    k1, f1 = limb((0, 0), pose["l1a"], pose["l1b"], L_THIGH, L_SHIN)
    k2, f2 = limb((0, 0), pose["l2a"], pose["l2b"], L_THIGH, L_SHIN)
    e1, h1 = limb(sh, pose["a1a"], pose["a1b"], L_UARM, L_FARM)
    e2, h2 = limb(sh, pose["a2a"], pose["a2b"], L_UARM, L_FARM)
    pts = dict(hip=(0, 0), neck=neck, head=head, sh=sh, k1=k1, f1=f1, k2=k2, f2=f2, e1=e1, h1=h1, e2=e2, h2=h2)
    cr, sr = math.cos(rot), math.sin(rot)
    pts = {k: (x * cr - y * sr, x * sr + y * cr) for k, (x, y) in pts.items()}
    low = max(max(y for k, (x, y) in pts.items() if k != "head"), pts["head"][1] + R_HEAD) + LW / 2
    pts = {k: (x + fx, y + fy - low) for k, (x, y) in pts.items()}
    pts["theta"] = lean + rot
    return pts


def hl(pts, u, v):
    th = pts["theta"]
    hx, hy = pts["head"]
    return hx + u * math.cos(th) + v * math.sin(th), hy + u * math.sin(th) - v * math.cos(th)


def limb_stroke(ctx, seg, col, w=LW):
    rgb(ctx, LINE)
    poly(ctx, seg, w + OUT * 2)
    rgb(ctx, col)
    poly(ctx, seg, w)


def draw_face(ctx, p, face):
    rgb(ctx, LINE)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)

    def dot(u, v, r):
        ctx.new_sub_path()
        ctx.arc(*hl(p, u, v), r, 0, TAU)
        ctx.fill()

    if face == "sleep":
        poly(ctx, [hl(p, 2, 2), hl(p, 9, 1)], 2.6)
        poly(ctx, [hl(p, 15, 1), hl(p, 22, 2)], 2.6)
        return
    if face in ("shock", "panic"):
        for u in (7, 18):
            rgb(ctx, WHITE)
            ctx.new_sub_path()
            ctx.arc(*hl(p, u, 4), 5.5, 0, TAU)
            ctx.fill()
            rgb(ctx, LINE)
            ctx.new_sub_path()
            ctx.arc(*hl(p, u, 4), 5.5, 0, TAU)
            ctx.set_line_width(1.8)
            ctx.stroke()
            dot(u + 1, 4, 2.2)
        dot(13, -11, 4.5 if face == "shock" else 3)
        return
    if face == "broken":
        for u in (7, 18):
            poly(ctx, [hl(p, u - 3, 7), hl(p, u + 3, 1)], 2.4)
            poly(ctx, [hl(p, u - 3, 1), hl(p, u + 3, 7)], 2.4)
        poly(ctx, [hl(p, 8, -11), hl(p, 18, -9)], 2.4)
        return
    eye_r = 2.6
    dot(8, 3, eye_r)
    dot(19, 3, eye_r)
    if face == "calm":
        poly(ctx, [hl(p, 3, 11), hl(p, 12, 10)], 2.6)
        poly(ctx, [hl(p, 15, 10), hl(p, 23, 11)], 2.6)
        poly(ctx, [hl(p, 10, -10), hl(p, 17, -10)], 2.4)
    elif face == "crazy":
        poly(ctx, [hl(p, 2, 13), hl(p, 12, 8)], 2.8)
        poly(ctx, [hl(p, 25, 13), hl(p, 15, 8)], 2.8)
        ctx.set_line_width(2.4)
        ctx.move_to(*hl(p, 6, -9))
        ctx.curve_to(*hl(p, 10, -14), *hl(p, 17, -14), *hl(p, 21, -8))
        ctx.stroke()
    elif face == "hurt":
        poly(ctx, [hl(p, 2, 9), hl(p, 12, 12)], 2.6)
        poly(ctx, [hl(p, 25, 9), hl(p, 15, 12)], 2.6)
        poly(ctx, [hl(p, 8, -11), hl(p, 13, -9), hl(p, 18, -11)], 2.4)
    elif face == "happy":
        poly(ctx, [hl(p, 3, 10), hl(p, 11, 12)], 2.4)
        poly(ctx, [hl(p, 16, 12), hl(p, 24, 10)], 2.4)
        ctx.set_line_width(2.4)
        ctx.move_to(*hl(p, 6, -7))
        ctx.curve_to(*hl(p, 9, -14), *hl(p, 17, -14), *hl(p, 20, -7))
        ctx.stroke()
    else:  # tired / exhausted
        poly(ctx, [hl(p, 3, 8), hl(p, 11, 11)], 2.4)
        poly(ctx, [hl(p, 16, 11), hl(p, 24, 8)], 2.4)
        dot(13, -11, 3.2)


def cut_marks(ctx, a, b, n, seed):
    for j in range(n):
        u = 0.2 + 0.6 * rnd(seed, j)
        x = lerp(a[0], b[0], u)
        y = lerp(a[1], b[1], u)
        ang = math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2 + (rnd(seed, j + 9) - 0.5) * 0.8
        dx, dy = math.cos(ang) * 7, math.sin(ang) * 7
        rgb(ctx, BLOOD)
        poly(ctx, [(x - dx, y - dy), (x + dx, y + dy)], 3.2)
        rgb(ctx, (0.85, 0.15, 0.15), 0.8)
        poly(ctx, [(x - dx * 0.6 + 2, y - dy * 0.6 + 2), (x + dx * 0.6 + 2, y + dy * 0.6 + 2)], 1.4)


CS = 1.4


def draw_char(ctx, s, fx, fy, pose, face, ex):
    ctx.save()
    ctx.translate(fx, fy)
    ctx.scale(CS, CS)
    ctx.translate(-fx, -fy)
    p = skeleton(pose, fx, fy)
    dmg = ex.get("damage", 0.0)
    no_f2, no_s2 = ex.get("no_farm2"), ex.get("no_shin2")
    arm2 = [p["sh"], p["e2"]] if no_f2 else [p["sh"], p["e2"], p["h2"]]
    leg2 = [p["hip"], p["k2"]] if no_s2 else [p["hip"], p["k2"], p["f2"]]
    limb_stroke(ctx, arm2, BACKC)
    limb_stroke(ctx, leg2, BACKC)
    for cap, on in ((p["e2"], no_f2), (p["k2"], no_s2)):
        if on:
            rgb(ctx, BLOOD)
            ctx.new_sub_path()
            ctx.arc(cap[0], cap[1], LW / 2 + 1, 0, TAU)
            ctx.fill()
    limb_stroke(ctx, [p["hip"], p["neck"]], WHITE, TW)
    limb_stroke(ctx, [p["hip"], p["k1"], p["f1"]], WHITE)
    limb_stroke(ctx, [p["sh"], p["e1"], p["h1"]], WHITE)
    # cabeza con sombreado (cel shading)
    hx, hy = p["head"]
    rgb(ctx, LINE)
    ctx.new_sub_path()
    ctx.arc(hx, hy, R_HEAD + OUT, 0, TAU)
    ctx.fill()
    rgb(ctx, BACKC)
    ctx.new_sub_path()
    ctx.arc(hx, hy, R_HEAD, 0, TAU)
    ctx.fill()
    ctx.save()
    ctx.new_sub_path()
    ctx.arc(hx, hy, R_HEAD, 0, TAU)
    ctx.clip()
    rgb(ctx, WHITE)
    ctx.new_sub_path()
    ctx.arc(hx + 4, hy - 3, R_HEAD - 2, 0, TAU)
    ctx.fill()
    ctx.restore()
    if dmg > 0:
        n = int(1 + dmg * 6)
        cut_marks(ctx, p["hip"], p["neck"], n, 1)
        cut_marks(ctx, p["hip"], p["k1"], max(1, n // 2), 2)
        cut_marks(ctx, p["sh"], p["e1"], max(1, n // 2), 3)
        if dmg > 0.3:
            rgb(ctx, BLOOD, 0.55 * dmg)
            poly(ctx, [p["k1"], p["f1"]], LW - 6)
            poly(ctx, [hl(p, -6, 14), hl(p, 4, 18)], 4)
    draw_face(ctx, p, face)
    ctx.restore()
    sc = {k: (fx + (v[0] - fx) * CS, fy + (v[1] - fy) * CS) for k, v in p.items() if k != 'theta'}
    sc['theta'] = p['theta']
    return sc


# ------------------------------------------------------------------ escaleras
STONE_TOP_LIT = ((0.68, 0.64, 0.57), (0.44, 0.42, 0.39))
STONE_TOP_OFF = ((0.36, 0.35, 0.34), (0.26, 0.25, 0.25))
LED_ON = (1.0, 0.93, 0.78)
_noise = None


def noise_pattern():
    global _noise
    if _noise is None:
        r = np.random.default_rng(11)
        n = r.standard_normal((256, 256))
        n = gaussian_filter(n, 1.2) * 0.6 + r.standard_normal((256, 256)) * 0.4
        n = (n - n.min()) / (n.max() - n.min())
        rgba = np.zeros((256, 256, 4), np.uint8)
        v = (n * 255).astype(np.uint8)
        a = 34
        rgba[..., 0] = rgba[..., 1] = rgba[..., 2] = (v.astype(np.uint16) * a // 255).astype(np.uint8)
        rgba[..., 3] = a
        surf = cairo.ImageSurface.create_for_data(memoryview(rgba.copy()), cairo.FORMAT_ARGB32, 256, 256)
        pat = cairo.SurfacePattern(surf)
        pat.set_extend(cairo.EXTEND_REPEAT)
        pat.set_filter(cairo.FILTER_BILINEAR)
        _noise = (pat, surf, rgba)
    return _noise[0]


def texture(ctx):
    ctx.save()
    ctx.clip_preserve()
    ctx.set_source(noise_pattern())
    ctx.paint()
    ctx.restore()
    ctx.new_path()


def fill_grad(ctx, pts, p0, p1, c0, c1):
    face_path(ctx, pts)
    g = cairo.LinearGradient(p0[0], p0[1], p1[0], p1[1])
    g.add_color_stop_rgb(0, *c0)
    g.add_color_stop_rgb(1, *c1)
    ctx.set_source(g)
    ctx.fill_preserve()
    texture(ctx)


def draw_box(ctx, glow, x0, x1, y0, y1, z1, lit, led_int, number=None):
    top = [P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)]
    front = [P(x0, y0, 0), P(x1, y0, 0), P(x1, y0, z1), P(x0, y0, z1)]
    right = [P(x1, y0, 0), P(x1, y1, 0), P(x1, y1, z1), P(x1, y0, z1)]
    li = led_int
    # cara derecha (lateral)
    rc0 = (lerp(0.20, 0.36, li), lerp(0.19, 0.34, li), lerp(0.19, 0.32, li))
    fill_grad(ctx, right, P(x1, y0, z1), P(x1, y0, max(0, z1 - 500)), rc0, (0.06, 0.06, 0.07))
    # cara frontal (contrahuella)
    fc0 = (lerp(0.24, 0.50, li), lerp(0.23, 0.47, li), lerp(0.22, 0.42, li))
    fill_grad(ctx, front, P(x0, y0, z1), P(x0, y0, max(0, z1 - 260)), fc0, (0.08, 0.08, 0.09))
    # huella (arriba)
    a, b = STONE_TOP_OFF
    c, d = STONE_TOP_LIT
    t0 = tuple(lerp(a[i], c[i], li) for i in range(3))
    t1 = tuple(lerp(b[i], d[i], li) for i in range(3))
    fill_grad(ctx, top, P(x0, y0, z1), P(x0, y1, z1), t0, t1)
    # arista superior suave
    rgb(ctx, (0.9, 0.88, 0.82), 0.12 + 0.2 * li)
    poly(ctx, [P(x0, y1, z1), P(x1, y1, z1), P(x1, y0, z1)], 1.5)
    # tira LED en el borde frontal
    e0, e1 = P(x0 + 10, y0 + 3, z1 - 3), P(x1 - 10, y0 + 3, z1 - 3)
    if lit:
        rgb(ctx, LED_ON)
        poly(ctx, [e0, e1], 4.5)
        rgb(glow, LED_ON, 0.9 * li)
        poly(glow, [e0, e1], 16)
    else:
        rgb(ctx, (0.18, 0.17, 0.16))
        poly(ctx, [e0, e1], 3)
    if number is not None:
        ctx.save()
        o = P(x1, y0 + 12, z1 - 34)
        ctx.translate(*o)
        ctx.transform(cairo.Matrix(EY[0], EY[1], 0, 1, 0, 0))
        ctx.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(24)
        rgb(ctx, (0.92, 0.88, 0.78), 0.55 + 0.35 * li)
        ctx.move_to(0, 0)
        ctx.show_text(str(number))
        ctx.restore()


def blood_blob(ctx, cx, cy, z, r, seed):
    pts = []
    for j in range(14):
        a = j * TAU / 14
        rr = r * (0.6 + 0.6 * rnd(seed, j))
        pts.append(P(cx + math.cos(a) * rr * 1.3, cy + math.sin(a) * rr * 0.8, z + 0.5))
    face_path(ctx, pts)
    rgb(ctx, BLOOD, 0.88)
    ctx.fill()


def piece(ctx, cx, cy, z, seed):
    a = P(cx - 22, cy + (rnd(seed) - 0.5) * 14, z + 7)
    b = P(cx + 22, cy - (rnd(seed) - 0.5) * 14, z + 7)
    rgb(ctx, LINE)
    poly(ctx, [a, b], 15 + OUT * 2)
    rgb(ctx, WHITE)
    poly(ctx, [a, b], 15)
    for e in (a, b):
        rgb(ctx, BLOOD)
        ctx.new_sub_path()
        ctx.arc(e[0], e[1], 7.5, 0, TAU)
        ctx.fill()
    rgb(ctx, (0.85, 0.15, 0.15), 0.9)
    poly(ctx, [lerp(a[0], b[0], 0.35), lerp(a[1], b[1], 0.35)] and [(lerp(a[0], b[0], 0.3), lerp(a[1], b[1], 0.3) - 4),
                                                                  (lerp(a[0], b[0], 0.5), lerp(a[1], b[1], 0.5) + 3)], 2)


PIECES = [(4.6, 8.0), (OBS_DROP1, 11.6), (OBS_DROP2, 13.8)]   # (tiempo, escalón donde queda)


def draw_stairs(ctx, glow, s, t):
    f = fidx(t)
    mk = MAXK[s][f]
    x0, x1 = XS[s], XS[s] + WS
    for i in range(N_STEPS, -1, -1):
        y0 = i * D
        y1 = (i + 1) * D if i < N_STEPS else (i + 3) * D
        lit = i <= mk + 0.2 or i <= 1
        led_int = 1.0 if lit else 0.0
        if lit and i > 1:
            led_int = clamp((t - first_lit_time(s, i)) / 0.15)
        draw_box(ctx, glow, x0, x1, y0, y1, step_top(i), lit, led_int,
                 number=(i + 1) if (s == 2 and i < N_STEPS) else None)
        if s == 0 and t > OBS_RED and 2 <= i < mk:
            dens = clamp((i - 2) / 10)
            for j in range(1 + int(dens * 3)):
                blood_blob(ctx, x0 + 30 + rnd(i, j) * (WS - 60), y0 + 10 + rnd(i, j + 5) * (D - 20),
                           step_top(i), 8 + 10 * dens * rnd(i, j + 7), i * 10 + j)
            if dens > 0.2:
                for j in range(int(dens * 3)):
                    xx = x0 + 25 + rnd(i, j + 20) * (WS - 50)
                    ln = 15 + 40 * rnd(i, j + 30) * dens
                    rgb(ctx, BLOOD, 0.85)
                    poly(ctx, [P(xx, y0, step_top(i) - 2), P(xx, y0, step_top(i) - ln)], 5)
        if s == 0:
            for tp, kp in PIECES:
                if t >= tp and int(kp) == i:
                    piece(ctx, x0 + 60 + 70 * rnd(int(tp * 10)), (kp - int(kp)) * D + i * D + 10, step_top(i),
                          int(tp * 10))


_first = {}


def first_lit_time(s, i):
    key = (s, i)
    if key not in _first:
        tt = 0.0
        for f in range(NF + 1):
            if MAXK[s][f] + 0.2 >= i:
                tt = f / FPS
                break
        else:
            tt = 1e9
        _first[key] = tt
    return _first[key]


# ------------------------------------------------------------------ fondo
def draw_background(ctx, cam):
    cx, cy = cam
    # telón: pliegues verticales anclados al mundo
    xa, xb = cx - 900, cx + 900
    g = cairo.LinearGradient(xa, 0, xb, 0)
    for j in range(121):
        u = j / 120
        x = lerp(xa, xb, u)
        v = 0.5 + 0.5 * math.sin(x / 34 + math.sin(x / 91) * 2.2)
        l = 0.035 + 0.05 * v ** 1.6
        g.add_color_stop_rgb(u, l * 1.05, l, l * 0.95)
    ctx.set_source(g)
    ctx.rectangle(xa, cy - 1300, xb - xa, 2600)
    ctx.fill()
    # oscuro arriba
    v = cairo.LinearGradient(0, cy - 1100, 0, cy + 200)
    v.add_color_stop_rgba(0, 0, 0, 0, 0.95)
    v.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(v)
    ctx.rectangle(xa, cy - 1300, xb - xa, 2600)
    ctx.fill()
    # piso azulado (plano z=0)
    floor = [P(-1800, -1400, 0), P(XS[2] + WS + 1400, -1400, 0), P(XS[2] + WS + 1400, 900, 0), P(-1800, 900, 0)]
    face_path(ctx, floor)
    fg = cairo.LinearGradient(*P(300, -700, 0), *P(300, 700, 0))
    fg.add_color_stop_rgba(0, 0.05, 0.06, 0.11, 1.0)
    fg.add_color_stop_rgba(0.45, 0.10, 0.12, 0.20, 0.9)
    fg.add_color_stop_rgba(1, 0.06, 0.07, 0.12, 0.0)
    ctx.set_source(fg)
    ctx.fill_preserve()
    texture(ctx)
    texture_path = None  # noqa: F841


# ------------------------------------------------------------------ etiquetas
LABELS = ["OBSESIÓN", "DISCIPLINA", "MOTIVACIÓN"]
LAB_COL = [(1.0, 0.27, 0.27), (0.97, 0.97, 0.98), (1.0, 0.78, 0.25)]


def draw_label(ctx, s, head, t, bounds):
    txt = LABELS[s]
    col = LAB_COL[s]
    if s == 0:
        col = tuple(lerp(WHITE[i], LAB_COL[0][i], ramp(t, OBS_RED, OBS_RED + 0.4)) for i in range(3))
    ctx.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(30)
    sp = 3.5
    widths = [ctx.text_extents(c).x_advance for c in txt]
    total = sum(widths) + sp * (len(txt) - 1)
    x = head[0] - total / 2 - (45 if s == 0 else 0)
    x = max(bounds[0] + 18, min(bounds[1] - 18 - total, x))
    y = head[1] - R_HEAD * CS - 26
    for dx, dy, c, a in ((2, 3, (0, 0, 0), 0.65), (0, 0, col, 1.0)):
        xx = x
        for ch, w in zip(txt, widths):
            rgb(ctx, c, a)
            ctx.move_to(xx + dx, y + dy)
            ctx.show_text(ch)
            xx += w + sp


# ------------------------------------------------------------------ extras
def z_shape(ctx, x, y, s):
    poly(ctx, [(x, y), (x + s, y), (x, y + s), (x + s, y + s)], max(2.5, s * 0.2))


def draw_extras(ctx, glow, s, p, ex, t):
    hx, hy = p["head"]
    if ex.get("zzz"):
        for k in range(3):
            age = ((t - MOT_SLEEP) * 0.7 + k / 3) % 1.0
            rgb(ctx, WHITE, 1 - age)
            z_shape(ctx, hx + 26 + age * 40, hy - 30 - age * 80, 12 + 12 * age)
    if ex.get("alert"):
        a = 1 - (t - MOT_WAKE) / 0.6
        rgb(ctx, WHITE, a)
        for j in range(7):
            ang = -math.pi / 2 + (j - 3) * 0.38
            r0, r1 = R_HEAD + 8, R_HEAD + 24
            poly(ctx, [(hx + math.cos(ang) * r0, hy + math.sin(ang) * r0),
                       (hx + math.cos(ang) * r1, hy + math.sin(ang) * r1)], 3)
    if ex.get("sweat"):
        for k in range(3):
            age = ((t - MOT_TIRED) * 1.4 + k / 3) % 1.0
            x = hx + (-18 + 18 * k)
            y = hy - R_HEAD - 6 + age * 30
            rgb(ctx, (0.75, 0.88, 1.0), 1 - age)
            ctx.new_sub_path()
            ctx.arc(x, y, 3.5, 0, TAU)
            ctx.fill()


def draw_spot(ctx, glow, t):
    if t < SPOT:
        return
    k = ramp(t, SPOT, SPOT + 0.15)
    fl = 0.85 + 0.15 * math.sin(t * 9) * decay(t, SPOT, 0.6)
    tx, ty = char_world(1, KF[1][fidx(t)])
    src = (tx + 120, ty - 760)
    # cono volumétrico
    g = cairo.LinearGradient(src[0], src[1], tx, ty)
    g.add_color_stop_rgba(0, 1.0, 0.96, 0.86, 0.55 * k * fl)
    g.add_color_stop_rgba(1, 1.0, 0.96, 0.86, 0.10 * k * fl)
    glow.set_source(g)
    glow.move_to(src[0] - 14, src[1])
    glow.line_to(src[0] + 14, src[1])
    glow.line_to(tx + 130, ty + 10)
    glow.line_to(tx - 150, ty + 10)
    glow.close_path()
    glow.fill()
    # charco de luz y aura dorada
    rgb(glow, (1.0, 0.95, 0.85), 0.28 * k)
    glow.save()
    glow.translate(tx, ty)
    glow.scale(1.0, 0.35)
    glow.arc(0, 0, 95, 0, TAU)
    glow.fill()
    glow.restore()
    rgb(glow, (1.0, 0.78, 0.25), (0.35 + 0.1 * math.sin(t * 6)) * k)
    glow.new_sub_path()
    glow.arc(tx, ty - 100, 85, 0, TAU)
    glow.fill()
    # aparato del foco
    rgb(ctx, (0.12, 0.12, 0.13))
    ctx.save()
    ctx.translate(*src)
    ctx.rotate(-0.35)
    ctx.rectangle(-22, -40, 44, 46)
    ctx.fill()
    rgb(ctx, (1.0, 0.97, 0.9))
    ctx.rectangle(-18, 4, 36, 6)
    ctx.fill()
    ctx.restore()


# ------------------------------------------------------------------ fotograma
_surfs = {}


def surfaces():
    if not _surfs:
        _surfs["A"] = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        _surfs["G"] = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    return _surfs["A"], _surfs["G"]


def to_np(s):
    s.flush()
    return np.ndarray((H, W, 4), np.uint8, s.get_data())[..., [2, 1, 0]].astype(np.float32) / 255.0


_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.6 * np.clip(((_xx - W / 2) / (W * 0.8)) ** 2 + ((_yy - H * 0.55) / (H * 0.75)) ** 2, 0, 1))[..., None]
del _yy, _xx
_r = np.random.default_rng(5)
GRAIN = [np.kron(_r.standard_normal((H // 2, W // 2)).astype(np.float32) * 0.022, np.ones((2, 2), np.float32))[..., None]
         for _ in range(6)]


def render(fi):
    t = fi / FPS
    A, G = surfaces()
    ca, cg = cairo.Context(A), cairo.Context(G)
    cg.set_operator(cairo.OPERATOR_CLEAR)
    cg.paint()
    cg.set_operator(cairo.OPERATOR_OVER)
    rgb(ca, (0.01, 0.01, 0.015))
    ca.paint()

    cam = CAM[fi]
    z = 1.22
    shake = 9 * decay(t, DROP, 0.3) + 12 * decay(t, SPOT, 0.4)
    sx = shake * (rnd(fi, 1) - 0.5) * 2
    sy = shake * (rnd(fi, 2) - 0.5) * 2
    for c in (ca, cg):
        c.translate(W / 2 + sx, H / 2 + sy)
        c.scale(z, z)
        c.translate(-cam[0], -cam[1])

    draw_background(ca, cam)
    heads = []
    for s in range(3):
        draw_stairs(ca, cg, s, t)
        k, pose, face, ex = state(s, t)
        fx, fy = char_world(s, k)
        p = draw_char(ca, s, fx, fy, pose, face, ex)
        draw_extras(ca, cg, s, p, ex, t)
        heads.append(p["head"])
    draw_spot(ca, cg, t)
    for s in range(3):
        draw_label(ca, s, heads[s], t, (cam[0] - W / (2 * z), cam[0] + W / (2 * z)))

    a = to_np(A)
    g = to_np(G)
    small = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((W // 4, H // 4), Image.BILINEAR)).astype(np.float32) / 255
    bl = gaussian_filter(small, (1.5, 1.5, 0)) * 0.8 + gaussian_filter(small, (6.0, 6.0, 0)) * 1.0
    bl = np.asarray(Image.fromarray((np.clip(bl, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
    img = a + bl * 1.3
    fl = 0.25 * decay(t, DROP, 0.25) + 0.45 * decay(t, SPOT, 0.4)
    if fl > 0.003:
        img = img * (1 - fl) + fl
    img = img * VIG + GRAIN[fi % len(GRAIN)]
    img = img * (1 - ramp(t, DUR - 0.5, DUR))
    return (np.clip(img, 0, 1) * 255).astype(np.uint8).tobytes()


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "escaleras.mp4"
    audio = sys.argv[2] if len(sys.argv) > 2 else "sonido.wav"
    if len(sys.argv) > 3:
        for tt in sys.argv[3].split(","):
            Image.frombytes("RGB", (W, H), render(fidx(float(tt)))).save(f"frame_{tt}.png")
        return
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", audio, "-c:v", "libx264", "-preset", "slow", "-crf", "24",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for k, frame in enumerate(pool.imap(render, range(NF), chunksize=3)):
            proc.stdin.write(frame)
            if k % 90 == 0:
                print("frame", k, "/", NF, flush=True)
    proc.stdin.close()
    proc.wait()
    print("video ok", out)


if __name__ == "__main__":
    main()
