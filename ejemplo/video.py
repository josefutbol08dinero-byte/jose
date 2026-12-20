"""Anima el Short 'Excusas vs Disciplina' (1080x1920, 30 fps), sin una sola palabra.

Uso: python3 video.py salida.mp4 audio.wav
"""
import math
import subprocess
import sys
from multiprocessing import Pool

import cairo
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

from timeline import *

NF = int(DUR * FPS)
TAU = math.tau

# ------------------------------------------------------------------ paleta
BG = (0.020, 0.027, 0.051)
LANE_BG = [(0.050, 0.066, 0.130), (0.043, 0.057, 0.112)]
WHITE = (0.97, 0.97, 0.98)
BACK = (0.78, 0.80, 0.85)
INK = (0.06, 0.07, 0.10)
GOLD = (1.0, 0.77, 0.24)
RED_X = (1.0, 0.18, 0.24)

CHARS = [
    dict(name="pereza", color=(0.62, 0.55, 1.00)),
    dict(name="celular", color=(0.18, 0.90, 1.00)),
    dict(name="ego", color=(1.00, 0.26, 0.32)),
    dict(name="disciplina", color=GOLD),
]

HEADER_H = 300
LANE_TOP = 320
LANE_H = 385
X0, X1 = 150, 975          # cadera al salir / pasada la meta
FIN_X = 840
SCALE = 1.1
L_THIGH, L_SHIN, L_TORSO, R_HEAD = 50 * SCALE, 50 * SCALE, 72 * SCALE, 31 * SCALE
L_UARM, L_FARM, LW = 40 * SCALE, 38 * SCALE, 18 * SCALE


def lane_top(i):
    return LANE_TOP + i * LANE_H


def ground_y(i):
    return lane_top(i) + 335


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


def interp(keys, t):
    if t <= keys[0][0]:
        return keys[0][1]
    for (ta, va), (tb, vb) in zip(keys, keys[1:]):
        if t <= tb:
            return lerp(va, vb, (t - ta) / (tb - ta))
    return keys[-1][1]


def rnd(i, k=0):
    v = math.sin(i * 12.9898 + k * 78.233) * 43758.5453
    return v - math.floor(v)


def decay(t, t0, tau):
    return math.exp(-(t - t0) / tau) if t >= t0 else 0.0


# ------------------------------------------------------------------ poses
def P(**kw):
    p = dict(lean=0.0, l1a=0.12, l1b=0.12, l2a=-0.12, l2b=-0.12,
             a1a=0.15, a1b=0.3, a2a=-0.15, a2b=-0.05, rot=0.0)
    p.update(kw)
    return p


def run_pose(ph, k=1.0):
    s, c = math.sin(ph), math.cos(ph)
    s2, c2 = math.sin(ph + math.pi), math.cos(ph + math.pi)
    l1a = 0.75 * s * k
    l2a = 0.75 * s2 * k
    return P(lean=0.28 * k,
             l1a=l1a, l1b=l1a - (0.25 + 1.15 * max(0, c)) * k,
             l2a=l2a, l2b=l2a - (0.25 + 1.15 * max(0, c2)) * k,
             a1a=-0.85 * s * k, a1b=-0.85 * s * k + 1.35,
             a2a=0.85 * s * k, a2b=0.85 * s * k + 1.35)


def blend(p, q, w):
    return {k: lerp(p[k], q[k], w) for k in p}


SIT = P(lean=-0.12, l1a=1.45, l1b=1.5, l2a=1.35, l2b=1.42, a1a=-0.55, a1b=-0.35, a2a=-0.65, a2b=-0.45)
LIE = P(lean=0.0, l1a=0.65, l1b=-0.25, l2a=0.05, l2b=0.05, a1a=0.25, a1b=1.2, a2a=-0.1, a2b=0.0, rot=-1.5708)
PHONE_STAND = P(lean=0.2, a1a=0.3, a1b=2.7, a2a=-0.1, a2b=0.0)
PHONE_SIT = P(lean=0.38, l1a=1.45, l1b=1.5, l2a=1.3, l2b=1.4, a1a=0.6, a1b=2.6, a2a=0.45, a2b=1.6)
FLAIL = P(lean=0.4, l1a=0.6, l1b=0.2, l2a=-0.4, l2b=-0.9, a1a=2.6, a1b=2.9, a2a=-2.4, a2b=-2.9)
FACEPLANT = P(lean=0.0, l1a=0.15, l1b=-0.35, l2a=-0.12, l2b=-0.12, a1a=2.85, a1b=3.0, a2a=2.6, a2b=2.9, rot=1.62)
KNEEL_P = P(lean=0.55, l1a=1.35, l1b=0.05, l2a=0.1, l2b=-1.45, a1a=0.95, a1b=1.05, a2a=0.2, a2b=0.25)
POWER = P(lean=0.04, l1a=0.28, l1b=0.28, l2a=-0.28, l2b=-0.28, a1a=0.3, a1b=0.75, a2a=-0.3, a2b=0.2)
VICTORY = P(lean=-0.06, l1a=0.3, l1b=0.3, l2a=-0.3, l2b=-0.3, a1a=2.25, a1b=2.6, a2a=-2.25, a2b=-2.6)


# ------------------------------------------------------------------ guion de cada personaje
PROG = {
    "pereza": [(0, 0), (RUN_START, 0), (2.4, 0.17), (SLEEP_SIT, 0.215), (SLEEP_SIT + 0.4, 0.22)],
    "celular": [(0, 0), (RUN_START, 0), (PHONE - 0.2, 0.42), (PHONE + 0.3, 0.44)],
    "ego": [(0, 0), (RUN_START, 0), (3.5, 0.28), (7.5, 0.48), (EGO_TRIP, 0.53), (EGO_LAND, 0.57), (EGO_LAND + 0.35, 0.58)],
    "disciplina": [(0, 0), (RUN_START, 0), (KNEEL, 0.56), (KNEEL + 0.25, 0.575), (DROP, 0.575),
                   (DROP + 0.35, 0.6), (FINISH, 0.85), (FINISH + 0.6, 0.89)],
}


def running(name, t):
    if t < RUN_START:
        return 0.0
    if name == "pereza":
        return 1.0 - ramp(t, SLEEP_SIT - 0.3, SLEEP_SIT + 0.2)
    if name == "celular":
        return 1.0 - ramp(t, PHONE - 0.2, PHONE + 0.2)
    if name == "ego":
        return 1.0 - ramp(t, EGO_TRIP, EGO_TRIP + 0.15)
    if name == "disciplina":
        a = 1.0 - ramp(t, KNEEL - 0.1, KNEEL + 0.2)
        b = ramp(t, DROP + 0.2, DROP + 0.4) * (1.0 - ramp(t, FINISH - 0.1, FINISH + 0.3))
        return max(a, b)
    return 1.0


def speed(name, t):
    keys = PROG[name]
    return (interp(keys, t + 0.02) - interp(keys, t - 0.02)) / 0.04


# fases del ciclo de correr, integradas de forma determinista
PHASE = {}
for c in CHARS:
    n = c["name"]
    ph, arr = 0.0, []
    for f in range(NF + 1):
        t = f / FPS
        arr.append(ph)
        ph += (2.1 + speed(n, t) * 32) * running(n, t) * TAU / FPS
    PHASE[n] = arr


def phase(name, t):
    return PHASE[name][min(NF, int(round(t * FPS)))]


def state(name, t):
    """Devuelve (progreso, pose, cara, intensidad del brillo)."""
    p = interp(PROG[name], t)
    ph = phase(name, t)
    if name == "pereza":
        k = lerp(1.0, 0.55, ramp(t, 1.8, 3.0))
        pose = run_pose(ph, k)
        pose = blend(pose, SIT, ramp(t, SLEEP_SIT - 0.3, SLEEP_SIT + 0.35))
        pose = blend(pose, LIE, ramp(t, SLEEP_LIE - 0.2, SLEEP_LIE + 0.35))
        face = "neutral" if t < 2.0 else ("tired" if t < SLEEP_LIE + 0.1 else "sleep")
        return p, pose, face, 1.0
    if name == "celular":
        pose = run_pose(ph, 1.0)
        pose = blend(pose, PHONE_STAND, ramp(t, PHONE - 0.2, PHONE + 0.2))
        pose = blend(pose, PHONE_SIT, ramp(t, PHONE + 0.7, PHONE + 1.2))
        face = "neutral" if t < PHONE else "phone"
        return p, pose, face, 1.0
    if name == "ego":
        pose = run_pose(ph, 1.25)
        pose = blend(pose, FLAIL, ramp(t, EGO_TRIP, EGO_TRIP + 0.15))
        if EGO_TRIP <= t:
            pose = dict(pose)
            pose["rot"] = lerp(0.0, 1.62, ramp(t, EGO_TRIP, EGO_LAND))
        pose = blend(pose, FACEPLANT, ramp(t, EGO_LAND - 0.08, EGO_LAND + 0.15))
        face = "smug" if t < EGO_TRIP else ("shock" if t < EGO_LAND else "dizzy")
        return p, pose, face, 1.0
    # disciplina
    k = 0.9 if t < DROP else 1.3
    pose = run_pose(ph, k)
    pose = blend(pose, KNEEL_P, ramp(t, KNEEL - 0.1, KNEEL + 0.25) * (1 - ramp(t, DROP - 0.1, DROP + 0.15)))
    if KNEEL <= t < DROP + 0.4:
        pose = dict(pose)
        pose["lean"] += 0.05 * math.sin(t * 7) * (1 - ramp(t, DROP - 0.1, DROP))
    pose = blend(pose, POWER, ramp(t, DROP - 0.1, DROP + 0.15) * (1 - ramp(t, DROP + 0.2, DROP + 0.4)))
    pose = blend(pose, VICTORY, ramp(t, FINISH - 0.05, FINISH + 0.45))
    if t < KNEEL:
        face = "determined"
    elif t < DROP - 0.1:
        face = "tired"
    else:
        face = "aura"
    return p, pose, face, 1.0


# ------------------------------------------------------------------ esqueleto
def skeleton(pose, hx, gy):
    lean, rot = pose["lean"], pose["rot"]
    hip = (0.0, 0.0)
    up = (math.sin(lean), -math.cos(lean))
    neck = (up[0] * L_TORSO, up[1] * L_TORSO)
    head = (neck[0] + up[0] * (R_HEAD + 5), neck[1] + up[1] * (R_HEAD + 5))
    sh = (up[0] * (L_TORSO - 10), up[1] * (L_TORSO - 10))

    def limb(o, a, b, l1, l2):
        m = (o[0] + math.sin(a) * l1, o[1] + math.cos(a) * l1)
        e = (m[0] + math.sin(b) * l2, m[1] + math.cos(b) * l2)
        return m, e

    k1, f1 = limb(hip, pose["l1a"], pose["l1b"], L_THIGH, L_SHIN)
    k2, f2 = limb(hip, pose["l2a"], pose["l2b"], L_THIGH, L_SHIN)
    e1, h1 = limb(sh, pose["a1a"], pose["a1b"], L_UARM, L_FARM)
    e2, h2 = limb(sh, pose["a2a"], pose["a2b"], L_UARM, L_FARM)
    pts = dict(hip=hip, neck=neck, head=head, sh=sh, k1=k1, f1=f1, k2=k2, f2=f2, e1=e1, h1=h1, e2=e2, h2=h2)
    cr, sr = math.cos(rot), math.sin(rot)
    pts = {k: (x * cr - y * sr, x * sr + y * cr) for k, (x, y) in pts.items()}
    low = max(max(y for k, (x, y) in pts.items() if k != "head"), pts["head"][1] + R_HEAD) + LW / 2
    dy = gy - low
    pts = {k: (x + hx, y + dy) for k, (x, y) in pts.items()}
    pts["theta"] = lean + rot
    return pts


# ------------------------------------------------------------------ dibujo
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


def circle(ctx, x, y, r):
    ctx.new_sub_path()
    ctx.arc(x, y, r, 0, TAU)


def head_local(pts, u, v):
    th = pts["theta"]
    hx, hy = pts["head"]
    return hx + u * math.cos(th) + v * math.sin(th), hy + u * math.sin(th) - v * math.cos(th)


def scaled(c, d):
    return (c[0] * d, c[1] * d, c[2] * d)


def draw_face(ctx, g, pts, face, color, dim):
    hl = lambda u, v: head_local(pts, u, v)
    ink = INK
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if face == "sleep":
        for u in (4, 18):
            poly(ctx, [hl(u - 4, 3), hl(u + 4, 3)], 3.2)
        rgb(ctx, ink)
        circle(ctx, *hl(12, -11), 3.0)
        ctx.fill()
        return
    if face == "dizzy":
        rgb(ctx, ink)
        for u in (6, 19):
            poly(ctx, [hl(u - 4, 8), hl(u + 4, 0)], 3)
            poly(ctx, [hl(u - 4, 0), hl(u + 4, 8)], 3)
        circle(ctx, *hl(12, -11), 4.0)
        ctx.fill()
        return
    if face == "shock":
        rgb(ctx, ink)
        for u in (6, 19):
            circle(ctx, *hl(u, 4), 5)
            ctx.fill()
        circle(ctx, *hl(12, -12), 6)
        ctx.fill()
        poly(ctx, [hl(0, 15), hl(10, 17)], 3)
        poly(ctx, [hl(14, 17), hl(24, 15)], 3)
        return
    eye_v = 4
    if face == "phone":
        eye_v = 1
    if face == "aura":
        for u in (6, 19):
            rgb(ctx, GOLD)
            circle(ctx, *hl(u, eye_v), 5)
            ctx.fill()
            rgb(g, GOLD, 0.95 * dim)
            circle(g, *hl(u, eye_v), 14)
            g.fill()
    else:
        rgb(ctx, ink)
        for u in (6, 19):
            circle(ctx, *hl(u, eye_v + (0 if face != "phone" else -2)), 3.6)
            ctx.fill()
    rgb(ctx, ink)
    if face in ("determined", "aura", "smug"):
        poly(ctx, [hl(-1, 14), hl(10, 9)], 3.6)
        poly(ctx, [hl(25, 14), hl(15, 9)], 3.6)
    elif face == "tired":
        poly(ctx, [hl(0, 10), hl(10, 14)], 3.4)
        poly(ctx, [hl(25, 10), hl(15, 14)], 3.4)
    if face == "smug":
        ctx.set_line_width(3.2)
        ctx.move_to(*hl(6, -10))
        ctx.curve_to(*hl(10, -13), *hl(16, -13), *hl(20, -7))
        ctx.stroke()
    elif face == "phone":
        ctx.set_line_width(3.2)
        ctx.move_to(*hl(7, -9))
        ctx.curve_to(*hl(10, -14), *hl(16, -14), *hl(19, -9))
        ctx.stroke()
    elif face == "tired":
        circle(ctx, *hl(13, -11), 3.6)
        ctx.fill()
    else:
        poly(ctx, [hl(8, -11), hl(18, -11)], 3.2)


def draw_figure(ctx, g, pts, color, face, dim=1.0, glow=1.0):
    p = pts
    back = scaled(BACK, dim)
    front = scaled(WHITE, dim)
    ga = 0.85 * glow * dim
    # brillo neón (capa difuminada)
    rgb(g, color, ga)
    for seg in ([p["f2"], p["k2"], p["hip"]], [p["h2"], p["e2"], p["sh"]],
                [p["hip"], p["neck"]], [p["f1"], p["k1"], p["hip"]], [p["h1"], p["e1"], p["sh"]]):
        poly(g, seg, LW + 16)
    circle(g, *p["head"], R_HEAD + 9)
    g.fill()
    # cuerpo nítido
    rgb(ctx, back)
    poly(ctx, [p["f2"], p["k2"], p["hip"]], LW)
    poly(ctx, [p["h2"], p["e2"], p["sh"]], LW)
    rgb(ctx, front)
    poly(ctx, [p["hip"], p["neck"]], LW + 2)
    poly(ctx, [p["f1"], p["k1"], p["hip"]], LW)
    poly(ctx, [p["h1"], p["e1"], p["sh"]], LW)
    circle(ctx, *p["head"], R_HEAD)
    ctx.fill()
    draw_face(ctx, g, p, face, color, dim)


def star_path(ctx, x, y, r, rot=0.0, n=5):
    for i in range(n * 2):
        a = rot + i * math.pi / n - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.45
        (ctx.move_to if i == 0 else ctx.line_to)(x + math.cos(a) * rr, y + math.sin(a) * rr)
    ctx.close_path()


def z_shape(ctx, x, y, s):
    poly(ctx, [(x, y), (x + s, y), (x, y + s), (x + s, y + s)], max(2.5, s * 0.18))


def heart(ctx, x, y, s):
    ctx.move_to(x, y + s * 0.35)
    ctx.curve_to(x - s, y - s * 0.4, x - s * 0.4, y - s, x, y - s * 0.35)
    ctx.curve_to(x + s * 0.4, y - s, x + s, y - s * 0.4, x, y + s * 0.35)
    ctx.close_path()


def crown(ctx, x, y, s):
    ctx.move_to(x - s, y)
    ctx.line_to(x - s, y - s * 0.9)
    ctx.line_to(x - s * 0.45, y - s * 0.4)
    ctx.line_to(x, y - s * 1.1)
    ctx.line_to(x + s * 0.45, y - s * 0.4)
    ctx.line_to(x + s, y - s * 0.9)
    ctx.line_to(x + s, y)
    ctx.close_path()


def bolt(ctx, x, y, s):
    pts = [(0.15, -1), (-0.55, 0.12), (-0.05, 0.12), (-0.25, 1), (0.55, -0.15), (0.05, -0.15)]
    ctx.move_to(x + pts[0][0] * s, y + pts[0][1] * s)
    for px, py in pts[1:]:
        ctx.line_to(x + px * s, y + py * s)
    ctx.close_path()


def moon(ctx, x, y, s):
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    circle(ctx, x, y, s)
    circle(ctx, x + s * 0.45, y - s * 0.3, s * 0.85)
    ctx.fill()
    ctx.set_fill_rule(cairo.FILL_RULE_WINDING)


def phone_icon(ctx, x, y, s, color, a=1.0):
    w, h = s * 0.62, s
    ctx.new_sub_path()
    r = s * 0.12
    ctx.arc(x - w / 2 + r, y - h / 2 + r, r, math.pi, 1.5 * math.pi)
    ctx.arc(x + w / 2 - r, y - h / 2 + r, r, 1.5 * math.pi, 0)
    ctx.arc(x + w / 2 - r, y + h / 2 - r, r, 0, 0.5 * math.pi)
    ctx.arc(x - w / 2 + r, y + h / 2 - r, r, 0.5 * math.pi, math.pi)
    ctx.close_path()
    rgb(ctx, color, a)
    ctx.fill()
    rgb(ctx, INK, a)
    ctx.rectangle(x - w / 2 + s * 0.08, y - h / 2 + s * 0.12, w - s * 0.16, h - s * 0.28)
    ctx.fill()


def icon(ctx, name, x, y, s, color, a=1.0):
    rgb(ctx, color, a)
    if name == "pereza":
        moon(ctx, x, y, s * 0.5)
    elif name == "celular":
        phone_icon(ctx, x, y, s, color, a)
    elif name == "ego":
        crown(ctx, x, y + s * 0.4, s * 0.55)
        ctx.fill()
    else:
        bolt(ctx, x, y, s * 0.55)
        ctx.fill()


def x_mark(ctx, x, y, s, a=1.0):
    rgb(ctx, RED_X, a)
    poly(ctx, [(x - s, y - s), (x + s, y + s)], s * 0.42)
    poly(ctx, [(x + s, y - s), (x - s, y + s)], s * 0.42)


def calendar(ctx, x, y, s, color):
    w, h = s, s * 0.95
    rgb(ctx, color)
    ctx.set_line_width(s * 0.07)
    ctx.rectangle(x - w / 2, y - h / 2, w, h)
    ctx.stroke()
    ctx.rectangle(x - w / 2, y - h / 2, w, h * 0.26)
    ctx.fill()
    for dx in (-0.25, 0.25):
        poly(ctx, [(x + dx * w, y - h / 2 - s * 0.12), (x + dx * w, y - h / 2 + s * 0.08)], s * 0.08)
    for r in range(3):
        for c in range(4):
            ctx.rectangle(x - w * 0.38 + c * w * 0.2, y - h * 0.08 + r * h * 0.17, w * 0.11, h * 0.1)
    ctx.fill()


# ------------------------------------------------------------------ cámara
def camera(t):
    sh = 10 * decay(t, EGO_LAND, 0.25) + 22 * decay(t, DROP, 0.4) + 30 * decay(t, FINISH, 0.6)
    sx = sh * (rnd(int(t * 60), 1) - 0.5) * 2
    sy = sh * (rnd(int(t * 60), 2) - 0.5) * 2
    z = 1.0
    for hb in HEART:
        z += 0.018 * decay(t, hb, 0.12)
    z += 0.03 * decay(t, DROP, 0.25)
    zw = ramp(t, FINISH + 0.1, FINISH + 1.1)
    zf = lerp(1.0, 1.45, zw)
    z = z * zf + abs(sh) / 400
    cx = lerp(W / 2, 760, zw)
    cy = lerp(H / 2, H - H / (2 * zf), zw)
    hw, hh = W / (2 * z), H / (2 * z)
    cx = clamp(cx, hw, W - hw)
    cy = clamp(cy, hh, H - hh)
    return z, cx, cy, sx, sy


# ------------------------------------------------------------------ fotograma
_surfs = {}


def surfaces():
    if not _surfs:
        for k in ("A", "B", "G"):
            _surfs[k] = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    return _surfs["A"], _surfs["B"], _surfs["G"]


def to_np(s):
    s.flush()
    return np.ndarray((H, W, 4), np.uint8, s.get_data()).astype(np.float32) / 255.0


_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIGNETTE = (1 - 0.55 * np.clip(((_xx - W / 2) / (W * 0.75)) ** 2 + ((_yy - H / 2) / (H * 0.7)) ** 2, 0, 1))[..., None]
_rng = np.random.default_rng(3)
GRAIN = [(_rng.standard_normal((H // 2, W // 2)).astype(np.float32) * 0.035) for _ in range(6)]
GRAIN = [np.kron(g, np.ones((2, 2), np.float32))[..., None] for g in GRAIN]
del _yy, _xx


def eliminated_at(name):
    return {"pereza": X_PEREZA, "celular": X_PHONE, "ego": X_EGO}.get(name, 1e9)


def render(fi):
    t = fi / FPS
    A, B, G = surfaces()
    ca, cb, cg = cairo.Context(A), cairo.Context(B), cairo.Context(G)
    for c in (cb, cg):
        c.set_operator(cairo.OPERATOR_CLEAR)
        c.paint()
        c.set_operator(cairo.OPERATOR_OVER)
    rgb(ca, BG)
    ca.paint()

    z, cx, cy, sx, sy = camera(t)
    for c in (ca, cb, cg):
        c.translate(W / 2 + sx, H / 2 + sy)
        c.scale(z, z)
        c.translate(-cx, -cy)

    tension = ramp(t, KNEEL, KNEEL + 0.3) * (1 - ramp(t, DROP - 0.05, DROP + 0.1))

    # --- cabecera: calendario + días (solo números)
    pD = interp(PROG["disciplina"], t)
    day = 1 + int(round(364 * clamp(pD / 0.85)))
    done = t >= FINISH
    num_col = GOLD if done else WHITE
    calendar(ca, 120, 150, 110, (0.55, 0.58, 0.66))
    ca.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ca.set_font_size(150)
    txt = str(day)
    ext = ca.text_extents(txt)
    pop = 1 + 0.25 * decay(t, FINISH, 0.25)
    ca.save()
    ca.translate(560, 150)
    ca.scale(pop, pop)
    rgb(ca, num_col)
    ca.move_to(-ext.width / 2 - ext.x_bearing - 60, ext.height / 2)
    ca.show_text(txt)
    ca.set_font_size(54)
    rgb(ca, (0.45, 0.48, 0.56))
    ca.move_to(ext.width / 2 - 40, ext.height / 2)
    ca.show_text("/365")
    ca.restore()
    if done:
        rgb(cg, GOLD, 0.9)
        ca.set_font_size(150)
        cg.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        cg.set_font_size(150 * pop)
        cg.move_to(560 + (-ext.width / 2 - ext.x_bearing - 60) * pop, 150 + ext.height / 2 * pop)
        cg.show_text(txt)
    # barra global
    rgb(ca, (0.12, 0.14, 0.22))
    ca.rectangle(90, 250, 900, 14)
    ca.fill()
    rgb(ca, GOLD if done else (0.85, 0.87, 0.92))
    ca.rectangle(90, 250, 900 * clamp(pD / 0.85), 14)
    ca.fill()

    # --- carriles
    for i, ch in enumerate(CHARS):
        name, col = ch["name"], ch["color"]
        top, gy = lane_top(i), ground_y(i)
        xt = eliminated_at(name)
        out = t >= xt
        rgb(ca, LANE_BG[i % 2])
        ca.rectangle(0, top, W, LANE_H - 4)
        ca.fill()
        rgb(ca, col, 0.25)
        ca.rectangle(0, top, W, 3)
        ca.fill()
        # suelo
        rgb(ca, col, 0.45)
        ca.set_line_width(4)
        ca.move_to(30, gy)
        ca.line_to(W - 30, gy)
        ca.stroke()
        rgb(ca, col, 0.12)
        for gx in range(40, W - 40, 60):
            poly(ca, [(gx, gy + 18), (gx + 24, gy + 18)], 3)
        # meta (cuadros)
        for r in range(11):
            for c in range(2):
                rgb(ca, WHITE if (r + c) % 2 == 0 else (0.08, 0.08, 0.1), 0.9)
                ca.rectangle(FIN_X + c * 16, gy - 176 + r * 16, 16, 16)
                ca.fill()
        # ícono + barra de progreso
        p, pose, face, gl = state(name, t)
        dim = 1.0
        if out:
            dim = lerp(1.0, 0.45, ramp(t, xt, xt + 0.3))
        if name != "disciplina":
            dim *= 1 - 0.45 * tension
        if out:
            s_pop = 1 + 1.2 * decay(t, xt, 0.08)
            x_mark(ca, 70, top + 55, 24 * s_pop, min(1, (t - xt) * 8))
        else:
            icon(ca, name, 70, top + 55, 54, col, dim)
            icon(cg, name, 70, top + 55, 54, col, 0.8 * dim)
        rgb(ca, (0.13, 0.15, 0.25))
        ca.rectangle(120, top + 50, 790, 10)
        ca.fill()
        rgb(ca, RED_X if out else col, 0.9 * (1 if not out else 0.8))
        ca.rectangle(120, top + 50, 790 * min(1, p / 0.85), 10)
        ca.fill()
        if not out or name == "disciplina":
            rgb(cg, col, 0.5 * dim)
            cg.rectangle(120, top + 47, 790 * min(1, p / 0.85), 16)
            cg.fill()

        hx = lerp(X0, X1, p)
        pts = skeleton(pose, hx, gy)

        # --- detalles de cada personaje (antes del cuerpo)
        if name == "disciplina":
            # bufanda dorada (su marca)
            nx, ny = lerp(pts["neck"][0], pts["sh"][0], 0.5), lerp(pts["neck"][1], pts["sh"][1], 0.5)
            spd = speed(name, t)
            length = 70 + 500 * spd
            tail = []
            for k in range(9):
                u = k / 8
                tail.append((nx - u * length, ny + u * 18 + math.sin(t * 14 - u * 5) * 10 * u + (1 - min(1, spd * 8)) * u * 40))
            rgb(cb, scaled(GOLD, dim))
            poly(cb, tail, 10)
            rgb(cg, GOLD, 0.7)
            poly(cg, tail, 22)
            # líneas de velocidad
            if DROP + 0.3 < t < FINISH + 0.2:
                for k in range(7):
                    ly = top + 110 + rnd(k, 3) * 200
                    lx = hx - 120 - ((t * 1400 + rnd(k, 4) * 600) % 700)
                    rgb(cb, WHITE, 0.35)
                    poly(cb, [(lx, ly), (lx + 60 + rnd(k, 5) * 120, ly)], 4)
            # rayos del final
            if t >= FINISH:
                hxp, hyp = pts["hip"]
                k = ramp(t, FINISH, FINISH + 0.4)
                for r in range(14):
                    a = r * TAU / 14 + t * 0.6
                    rgb(cg, GOLD, 0.35 * k)
                    cg.move_to(hxp, hyp - 40)
                    cg.line_to(hxp + math.cos(a - 0.08) * 700, hyp - 40 + math.sin(a - 0.08) * 700)
                    cg.line_to(hxp + math.cos(a + 0.08) * 700, hyp - 40 + math.sin(a + 0.08) * 700)
                    cg.close_path()
                    cg.fill()

        glow = 1.0
        if name == "disciplina" and t >= DROP:
            glow = 1.6 + 0.3 * math.sin(t * 20)
        if name == "disciplina" and KNEEL <= t < DROP:
            glow = 0.45
        draw_figure(cb, cg, pts, col, face, dim, glow)

        # --- detalles después del cuerpo
        if name == "pereza" and t > SLEEP_LIE + 0.3:
            hx2, hy2 = pts["head"]
            for k in range(3):
                age = ((t - SLEEP_LIE) * 0.6 + k / 3) % 1.0
                s = 22 + 22 * age
                rgb(cb, col, 1 - age)
                z_shape(cb, hx2 + 20 + age * 60, hy2 - 50 - age * 120, s)
                rgb(cg, col, 0.6 * (1 - age))
                z_shape(cg, hx2 + 20 + age * 60, hy2 - 50 - age * 120, s)
        if name == "celular" and t > PHONE - 0.1:
            px, py = pts["h1"]
            phone_icon(cb, px + 6, py - 6, 34, scaled(col, dim))
            rgb(cg, col, 0.9 * dim)
            circle(cg, px + 6, py - 6, 34)
            cg.fill()
            if t > PHONE + 0.6:
                for k in range(3):
                    age = ((t - PHONE) * 0.8 + k / 3) % 1.0
                    rgb(cb, (1.0, 0.3, 0.45), (1 - age) * dim)
                    heart(cb, px + 30 + rnd(k) * 50, py - 40 - age * 130, 18 + 10 * age)
                    cb.fill()
                    rgb(cg, (1.0, 0.3, 0.45), 0.6 * (1 - age))
                    heart(cg, px + 30 + rnd(k) * 50, py - 40 - age * 130, 18 + 10 * age)
                    cg.fill()
        if name == "ego":
            # corona: en la cabeza hasta que tropieza, luego sale volando
            if t < EGO_TRIP:
                cxh, cyh = head_local(pts, 0, R_HEAD + 2)
                cb.save()
                cb.translate(cxh, cyh)
                cb.rotate(pts["theta"])
                rgb(cb, (1.0, 0.78, 0.2))
                crown(cb, 0, 6, 20)
                cb.fill()
                cb.restore()
            else:
                tt = min(t - EGO_TRIP, 1.0)
                land_t = 0.75
                ttc = min(tt, land_t)
                bx = lerp(X0, X1, 0.53) + 200 * ttc
                by = (gy - 190) - 520 * ttc + 900 * ttc * ttc
                by = min(by, gy - 8)
                cb.save()
                cb.translate(bx, by)
                cb.rotate(ttc * 9)
                rgb(cb, scaled((1.0, 0.78, 0.2), dim))
                crown(cb, 0, 6, 20)
                cb.fill()
                cb.restore()
            if t > EGO_LAND:
                hx2, hy2 = pts["head"]
                for k in range(3):
                    a = t * 6 + k * TAU / 3
                    rgb(cb, scaled((1.0, 0.85, 0.2), dim))
                    star_path(cb, hx2 + math.cos(a) * 40, hy2 - 48 + math.sin(a) * 12, 10, t * 4)
                    cb.fill()
        if name == "disciplina":
            if KNEEL + 0.2 < t < DROP:
                hx2, hy2 = pts["head"]
                for k in range(3):
                    age = ((t - KNEEL) * 1.3 + k / 3) % 1.0
                    dx = (rnd(k, 7) - 0.3) * 40
                    rgb(cb, (0.55, 0.85, 1.0), 1 - age)
                    circle(cb, hx2 + dx + 10, hy2 - 10 + age * 60, 5)
                    cb.fill()
            if t >= DROP - 0.05:
                hxp, hyp = pts["hip"]
                k = ramp(t, DROP - 0.05, DROP + 0.2)
                for q in range(36):
                    life = 0.7 + rnd(q, 1) * 0.5
                    age = ((t + rnd(q, 2) * life) % life) / life
                    px = hxp + (rnd(q, 3) - 0.5) * 110 + math.sin(t * 5 + q) * 8
                    py = gy - age * (220 + rnd(q, 4) * 120)
                    s = (1 - age) * (6 + rnd(q, 5) * 8)
                    c2 = GOLD if q % 3 else (1.0, 0.55, 0.15)
                    rgb(cb, c2, (1 - age) * k)
                    circle(cb, px, py, s)
                    cb.fill()
                    rgb(cg, c2, 0.7 * (1 - age) * k)
                    circle(cg, px, py, s * 3)
                    cg.fill()
            if t >= FINISH:
                hxp, hyp = pts["hip"]
                for q in range(70):
                    a = rnd(q, 8) * TAU
                    v = 300 + rnd(q, 9) * 900
                    dt = t - FINISH
                    px = hxp + math.cos(a) * v * dt
                    py = hyp - 60 + math.sin(a) * v * dt + 600 * dt * dt
                    life = 1 - dt / 1.6
                    if life <= 0:
                        continue
                    rgb(cb, GOLD, life)
                    star_path(cb, px, py, 7 + 6 * rnd(q, 6), dt * 5 + q)
                    cb.fill()
                    rgb(cg, GOLD, 0.6 * life)
                    circle(cg, px, py, 20)
                    cg.fill()

        # oscurecer carriles eliminados / durante la tensión
        shade = 0.0
        if out:
            shade = 0.45 * ramp(t, xt, xt + 0.3)
        if name != "disciplina":
            shade = max(shade, 0.5 * tension)
        if shade > 0:
            rgb(ca, (0, 0, 0), shade)
            ca.rectangle(0, top, W, LANE_H)
            ca.fill()
    if tension > 0:
        rgb(ca, (0, 0, 0), 0.5 * tension)
        ca.rectangle(0, 0, W, HEADER_H)
        ca.fill()

    # --- composición
    a = to_np(A)[..., [2, 1, 0]]
    b4 = to_np(B)
    b = b4[..., [2, 1, 0]]
    ba = b4[..., 3:4]
    g = to_np(G)[..., [2, 1, 0]]
    small = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((W // 4, H // 4), Image.BILINEAR)).astype(np.float32) / 255
    glow = gaussian_filter(small, (2.0, 2.0, 0)) * 0.9 + gaussian_filter(small, (7.0, 7.0, 0)) * 1.1
    glow = np.asarray(Image.fromarray((np.clip(glow, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
    img = a + glow * 1.5
    img = b + img * (1 - ba)
    flash = 0.35 * decay(t, DROP, 0.3)
    if flash > 0.002:
        img = img + np.array(GOLD, np.float32) * flash
    wf = 0.75 * decay(t, FINISH, 0.5)
    if wf > 0.002:
        img = img * (1 - wf) + wf
    img = img * VIGNETTE + GRAIN[fi % len(GRAIN)]
    fade = ramp(t, DUR - 0.6, DUR)
    if fade > 0:
        img *= 1 - fade
    return (np.clip(img, 0, 1) * 255).astype(np.uint8).tobytes()


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "excusas_vs_disciplina.mp4"
    audio = sys.argv[2] if len(sys.argv) > 2 else "aura.wav"
    only = sys.argv[3] if len(sys.argv) > 3 else None
    if only:  # modo prueba: guarda fotogramas sueltos como PNG
        for tt in only.split(","):
            fi = int(float(tt) * FPS)
            Image.frombytes("RGB", (W, H), render(fi)).save(f"frame_{tt}.png")
        return
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", audio, "-c:v", "libx264", "-preset", "slow", "-crf", "27",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for k, frame in enumerate(pool.imap(render, range(NF), chunksize=3)):
            proc.stdin.write(frame)
            if k % 60 == 0:
                print("frame", k, "/", NF, flush=True)
    proc.stdin.close()
    proc.wait()
    print("video ok", out)


if __name__ == "__main__":
    main()
