"""Kit v2: motor de tomas (shots) con cámara, transiciones, parallax, partículas y elementos animados."""
import sys, os, math, random, importlib.util, subprocess, time
sys.path[:0] = ['/home/user/jose/serie', '/home/user/jose/tiktok_catedral', '/home/user/jose/tiktok_escobar_ratas', '/home/user/jose/serie2', os.getcwd()]
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render_hq as RQ
from render_hq import *
import render_cat
from render_cat import paper_sprite, paste_rot, chip, partial, ridge, pine, man2, blueprint_bg
import render as R
import subs_cf
SUB_STYLE = os.environ.get('SUB_STYLE', 'cf')   # 'cf' = estilo karaoke arriba (desde dic 2026); 'old' = cápsula anterior

_of = R.font
R.font = lambda sz, *a, **k: _of(max(int(sz), 2), *a, **k)

def old(name):
    sp = importlib.util.spec_from_file_location('old_' + name, f'/home/user/jose/serie/{name}/scenes.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

def cue(seg, word, default=99.0): return wtime(seg, word, default)
def lerp(a, b, k): return a + (b - a) * k

# ------------------------------------------------------------------ fondos
def _grad(cv, top, bot): cv.im.paste(grad(W, H, top, bot), (0, 0)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')

def bg_dark(cv, lt, pan=0, top=(6, 8, 16), bot=(20, 26, 44), **k):
    _grad(cv, top, bot)
    for i in range(5):
        x = (i * 190 - pan * 0.5) % 900 - 90; cv.rr(x, 0, x + 40, 1000, 0, (255, 255, 255, 7), None)
    cv.poly([(300, 0), (420, 0), (640, 1000), (80, 1000)], (200, 220, 255, 12)); cv.rr(0, 1000, 720, 1300, 0, (4, 6, 12, 150), None); cv.ln([(0, 1000), (720, 1000)], (255, 255, 255, 36), 2)
    spr(cv, glow(420, (120, 160, 230), 40, 2.2), 360 - 420, 640 - 420)

def bg_night(cv, lt, pan=0, top=(3, 6, 16), bot=(20, 30, 60), moon=True, **k):
    _grad(cv, top, bot); r = random.Random(1)
    for i in range(110):
        x = (r.uniform(0, 720) + pan * 0.1) % 720; y = r.uniform(0, 700); tw = 0.5 + 0.5 * math.sin(lt * 2 + i)
        cv.ell(x, y, x + 2.4, y + 2.4, (255, 255, 255, int(70 + 140 * tw)))
    if moon:
        spr(cv, glow(230, (200, 220, 255), 110, 1.8), 560 + pan * 0.15 - 230, 190 - 230); cv.ell(520 + pan * 0.15, 150, 600 + pan * 0.15, 230, (240, 244, 255)); cv.ell(536 + pan * 0.15, 160, 560 + pan * 0.15, 184, (214, 220, 236))

def skyline(cv, y0, seed, lt, col, pan=0, par=0.3, hmin=120, hmax=400, win=(255, 214, 120)):
    r = random.Random(seed); x = -80 - (pan * par) % 120
    while x < W + 100:
        w = r.uniform(50, 100); h = r.uniform(hmin, hmax)
        cv.rr(x, y0 - h, x + w, y0 + 700, 2, col, None); cv.rr(x, y0 - h, x + w, y0 - h + 5, 1, (255, 255, 255, 26))
        for wy in range(int(y0 - h + 18), int(y0 - 16), 26):
            for wx in range(int(x + 8), int(x + w - 10), 16):
                if r.random() < 0.4: cv.rr(wx, wy, wx + 8, wy + 13, 1, win + (int(150 + 80 * math.sin(lt * 1.5 + wx + wy)),), None)
        x += w + r.uniform(0, 12)

def bg_city(cv, lt, pan=0, **k):
    bg_night(cv, lt, pan); skyline(cv, 980, 3, lt, (12, 18, 32), pan, 0.25, 160, 520); skyline(cv, 1060, 8, lt, (8, 12, 22), pan, 0.6, 100, 300)

def bg_ocean(cv, lt, pan=0, y0=720, top=(8, 14, 30), bot=(10, 40, 70), tint=(40, 110, 150), stars=True, **k):
    _grad(cv, top, bot)
    if stars:
        r = random.Random(3)
        for i in range(90): x, y = r.uniform(0, 720), r.uniform(0, y0 - 100); cv.ell(x, y, x + 2, y + 2, (255, 255, 255, int(60 + 130 * r.random())))
    for kk in range(10):
        y = y0 + kk * 62; amp = 8 + kk * 2.4
        pts = [(x, y + math.sin(x * 0.012 + lt * (1.2 + kk * 0.08) + kk - pan * 0.004 * (kk + 1)) * amp) for x in range(-20, 760, 20)]
        cv.poly(pts + [(740, 1300), (-20, 1300)], tint + (46,)); cv.ln(pts, (255, 255, 255, 26 + kk * 4), 2)

def bg_jungle(cv, lt, pan=0, **k):
    _grad(cv, (24, 70, 80), (14, 40, 40)); spr(cv, glow(320, (255, 220, 140), 90, 2), 480 - 320, 280 - 320)
    for x, b, h in ((20, 760, 360), (120, 800, 300), (560, 780, 380), (660, 820, 320), (300, 700, 220), (440, 700, 240)):
        pine(cv.d, (x + pan * 0.4) % 800 - 40, b, h, (8, 34, 28))

def bg_room(cv, lt, pan=0, wall=(30, 36, 52), floor=(14, 18, 28), fy=900, **k):
    _grad(cv, wall, shade(wall, 0.7)); cv.rr(0, fy, 720, 1300, 0, floor, None); cv.ln([(0, fy), (720, fy)], (255, 255, 255, 40), 3)
    for x in range(-40, 760, 120): cv.rr(x + (pan * 0.3) % 120, 0, x + 6 + (pan * 0.3) % 120, fy, 0, (255, 255, 255, 10), None)

def bg_organic(cv, lt, pan=0, top=(40, 8, 24), bot=(80, 24, 48), **k):
    _grad(cv, top, bot); r = random.Random(5)
    for i in range(14):
        x = (r.uniform(0, 720) + lt * r.uniform(-12, 12) + pan * 0.3) % 800 - 40; y = (r.uniform(0, 1280) - lt * r.uniform(8, 24)) % 1300 - 10; rr_ = r.uniform(30, 100)
        spr(cv, glow(rr_, (255, 120, 150), 28, 1.8), x - rr_, y - rr_)

def bg_space(cv, lt, pan=0, **k):
    _grad(cv, (2, 4, 14), (8, 20, 52)); r = random.Random(2)
    for i in range(150): x = (r.uniform(0, 720) + pan * r.uniform(0.05, 0.3)) % 720; y = r.uniform(0, 1280); cv.ell(x, y, x + 2, y + 2, (255, 255, 255, int(60 + 140 * (0.5 + 0.5 * math.sin(lt * 2 + i)))))

def bg_blue(cv, lt, pan=0, **k): blueprint_bg(cv)

def bg_day(cv, lt, pan=0, **k):
    _grad(cv, (80, 150, 220), (200, 230, 250)); r = random.Random(4)
    for i in range(6):
        x = (r.uniform(0, 900) + lt * (10 + i * 3) + pan * 0.2) % 900 - 100; y = r.uniform(120, 600)
        for j in range(4): cv.ell(x + j * 36, y - j % 2 * 14, x + j * 36 + 90, y + 40 - j % 2 * 14, (255, 255, 255, 190))

BG = {n[3:]: f for n, f in list(globals().items()) if n.startswith('bg_')}

# ------------------------------------------------------------------ partículas / luz
def fx_dust(cv, lt, n=40, col=(255, 255, 255), a=90, seed=1, rise=10, **k):
    r = random.Random(seed)
    for i in range(n):
        x = (r.uniform(0, 720) + math.sin(lt * 0.5 + i) * 20 + lt * r.uniform(-6, 6)) % 720; y = (r.uniform(0, 1280) - lt * (rise + r.uniform(0, 12))) % 1280; s = r.uniform(1.5, 4)
        cv.ell(x, y, x + s, y + s, col + (int(a * (0.4 + 0.6 * math.sin(lt * 1.3 + i) ** 2)),))

def fx_embers(cv, lt, **k): fx_dust(cv, lt, 34, (255, 170, 80), 190, 7, 38)
def fx_snow(cv, lt, **k): fx_dust(cv, lt, 60, (255, 255, 255), 200, 9, -30)
def fx_rain(cv, lt, a=110, **k):
    r = random.Random(11)
    for i in range(60):
        x = r.uniform(0, 760); y = (r.uniform(0, 1400) + lt * 900) % 1400 - 60; cv.ln([(x, y), (x - 10, y + 40)], (200, 220, 255, a), 2)
def fx_bubbles(cv, lt, col=(190, 255, 120), **k):
    r = random.Random(5)
    for i in range(18):
        x = r.uniform(40, 680) + math.sin(lt + i) * 14; y = 1300 - ((lt * r.uniform(40, 90) + r.uniform(0, 1300)) % 1400); rr_ = r.uniform(5, 14)
        cv.ell(x - rr_, y - rr_, x + rr_, y + rr_, col + (40,), (255, 255, 255, 110), 1.5)
def fx_sparkle(cv, lt, n=14, **k):
    r = random.Random(3)
    for i in range(n):
        x, y = r.uniform(60, 660), r.uniform(300, 1100); ph = r.uniform(0, 6); kk = 0.5 + 0.5 * math.sin(lt * 3 + ph)
        if kk > 0.4: star(cv, x, y, 8 + 14 * kk, (255, 255, 255), int(230 * kk), lt + ph)
def fx_rays(cv, lt, x=360, y=-80, col=(255, 230, 160), a=22, n=9, spread=0.9, **k):
    for i in range(n):
        ang = 1.57 + (i - n / 2) * spread / n + math.sin(lt * 0.4 + i) * 0.04
        cv.poly([(x, y), (x + math.cos(ang - 0.03) * 1700, y + math.sin(ang - 0.03) * 1700), (x + math.cos(ang + 0.03) * 1700, y + math.sin(ang + 0.03) * 1700)], col + (a,))
def fx_fog(cv, lt, a=50, y=800, **k):
    r = random.Random(8)
    for i in range(6):
        x = (r.uniform(0, 720) + lt * (8 + i * 3)) % 900 - 90; yy = y + r.uniform(-160, 160); spr(cv, glow(240, (190, 205, 220), a, 2.2), x - 240, yy - 130)
def fx_scan(cv, lt, **k):
    for y in range(0, 1280, 6): cv.ln([(0, y), (720, y)], (0, 0, 0, 26), 1)
    yy = (lt * 300) % 1400 - 60; cv.rr(0, yy, 720, yy + 50, 0, (120, 255, 200, 18), None)
def fx_vig(cv, lt, **k): pass
FX = {n[3:]: f for n, f in list(globals().items()) if n.startswith('fx_')}

# ------------------------------------------------------------------ elementos genéricos
E = {}
def elem(f): E[f.__name__[2:]] = f; return f

def star(cv, x, y, r, col=(255, 255, 255), a=255, rot=0.0):
    pts = []
    for k in range(8):
        ang = rot + k * math.pi / 4; rr = r if k % 2 == 0 else r * 0.18; pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
    cv.poly(pts, col + (a,))

def vlabel(cv, text, y=330, col=GOLD, size=26, x=360):
    w = len(text) * (size * 0.78) + 50
    spr(cv, glow(max(w / 2, 70), col, 70, 2.2), x - max(w / 2, 70), y - max(w / 2, 70))
    cv.rr(x - w / 2, y - size, x + w / 2, y + size, 16, (8, 12, 18, 232), col, 3); cv.tx(x, y, text, size, col)

@elem
def e_label(cv, x, y, s, a, text='', col=GOLD, size=26, **k): vlabel(cv, text, y + 140 if y < 460 else y, col, size, x)

@elem
def e_big(cv, x, y, s, a, text='', col=GOLD, size=90, sub=None, **k):
    cv.tx(x, y, text, int(size * s), col, sh=(0, 0, 0, 190))
    if sub: cv.tx(x, y + size * 0.78, sub, 30, (255, 255, 255, 230), sh=(0, 0, 0, 160))

@elem
def e_counter(cv, x, y, s, a, to=100, frm=0, dur=3.0, fmt='{:,}', pre='', post='', col=GOLD, size=84, sub=None, **k):
    v = to if a >= dur else lerp(frm, to, eo(clamp(a / dur))); txt = pre + fmt.format(int(round(v))).replace(',', '.') + post
    plate(cv, x - 255, y - 80, x + 255, y + 80, col); cv.tx(x, y - 44, sub or '', 22, (186, 200, 206)); cv.tx(x, y + 12, txt, int(size * 0.62 * s), col, sh=(0, 0, 0, 170))

@elem
def e_chip(cv, x, y, s, a, text='', col=(255, 255, 255), **k): chip(cv, x, y + 140 if y < 460 else y, text, max(min(back(a / 0.4), 1.2), 0.01), col)

@elem
def e_arrow(cv, x, y, s, a, dx=100, dy=0, col=GOLD, w=8, **k):
    kk = eo(clamp(a / 0.5)); x1, y1 = x + dx * kk, y + dy * kk; cv.ln([(x, y), (x1, y1)], col, w); ang = math.atan2(dy, dx)
    if kk > 0.2: cv.poly([(x1, y1), (x1 - 24 * math.cos(ang - 0.45), y1 - 24 * math.sin(ang - 0.45)), (x1 - 24 * math.cos(ang + 0.45), y1 - 24 * math.sin(ang + 0.45))], col)

@elem
def e_orb(cv, x, y, s, a, col=(255, 220, 140), r=120, al=120, **k): spr(cv, glow(r * s, col, al, 1.8), x - r * s, y - r * s)

@elem
def e_star(cv, x, y, s, a, col=(255, 255, 255), r=40, **k): star(cv, x, y, r * s * (0.7 + 0.3 * math.sin(a * 6)), col, 230, a * 2)

@elem
def e_man(cv, x, y, s, a, jack=None, hatc=None, turn=1.0, walk=0.0, mood='n', arm='down', look=(0, 0), **k):
    man2(cv, x, y, 0.55 * s, turn=turn, t=a, walk=walk, mood=mood, arm=arm, look=look, jack=jack, hatc=hatc)

@elem
def e_person(cv, x, y, s, a, col=(36, 44, 66), walk=0.0, hat=False, **k):
    sw = math.sin(a * 7) * walk
    cv.ell(x - 30 * s, y - 8 * s, x + 30 * s, y + 8 * s, (0, 0, 0, 90))
    cv.rr(x - 14 * s + sw * 5 * s, y - 70 * s, x - 2 * s + sw * 5 * s, y, 4 * s, shade(col, 0.8), None); cv.rr(x + 2 * s - sw * 5 * s, y - 70 * s, x + 14 * s - sw * 5 * s, y, 4 * s, shade(col, 0.8), None)
    cv.rr(x - 20 * s, y - 130 * s, x + 20 * s, y - 62 * s, 8 * s, col, None)
    cv.rr(x - 30 * s, y - 126 * s, x - 18 * s, y - 70 * s, 6 * s, shade(col, 1.15), None); cv.rr(x + 18 * s, y - 126 * s, x + 30 * s, y - 70 * s, 6 * s, shade(col, 1.15), None)
    cv.ell(x - 15 * s, y - 158 * s, x + 15 * s, y - 128 * s, shade(col, 1.3), None)
    if hat: cv.ell(x - 22 * s, y - 150 * s, x + 22 * s, y - 140 * s, shade(col, 0.7), None); cv.rr(x - 13 * s, y - 168 * s, x + 13 * s, y - 148 * s, 6 * s, shade(col, 0.7), None)

@elem
def e_rect(cv, x, y, s, a, w=100, h=100, col=(40, 50, 70), r=8, outline=None, ow=3, **k):
    cv.rr(x - w * s / 2, y - h * s / 2, x + w * s / 2, y + h * s / 2, r, col, outline, ow)

@elem
def e_text(cv, x, y, s, a, text='', size=30, col=(255, 255, 255), **k): cv.tx(x, y, text, int(size * s), col, sh=(0, 0, 0, 170))

@elem
def e_cross(cv, x, y, s, a, col=(236, 60, 54), r=60, **k):
    kk = eo(clamp(a / 0.3)); cv.ln([(x - r * s, y - r * s), (x - r * s + 2 * r * s * kk, y - r * s + 2 * r * s * kk)], col, 14 * s);
    if kk > 0.5: j = (kk - 0.5) * 2; cv.ln([(x + r * s, y - r * s), (x + r * s - 2 * r * s * j, y - r * s + 2 * r * s * j)], col, 14 * s)

@elem
def e_stamp(cv, x, y, s, a, text='', col=(236, 60, 54), size=60, ang=-6, **k): stamp(cv, text, x, y, size, col, ang, max(back(a / 0.35) * s, 0.01))

@elem
def e_bar(cv, x, y, s, a, w=500, h=34, to=1.0, dur=2.0, col=GOLD, **k):
    f = to * eo(clamp(a / dur)); cv.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, h / 2, (20, 26, 36, 220), (255, 255, 255, 60), 2)
    if f > 0.01: cv.rr(x - w / 2 + 3, y - h / 2 + 3, x - w / 2 + 3 + (w - 6) * f, y + h / 2 - 3, (h - 6) / 2, col, None)

@elem
def e_scrollimg(cv, x, y, s, a, **k): pass

# ------------------------------------------------------------------ motor de tomas
TR = 0.30
def _res(seg, v, base, default):
    if v is None: return default
    if isinstance(v, str): return max(cue(seg, v, base + default) - base, 0.0)
    return v

def _pos(it, a):
    mv = it.get('mv')
    if not mv: return it.get('x', 360), it.get('y', 640)
    if a <= mv[0][0]: return mv[0][1], mv[0][2]
    for (t0, x0, y0), (t1, x1, y1) in zip(mv, mv[1:]):
        if a <= t1:
            k = eio(clamp((a - t0) / max(t1 - t0, 1e-3))) if it.get('ease', 'io') == 'io' else clamp((a - t0) / max(t1 - t0, 1e-3)); return lerp(x0, x1, k), lerp(y0, y1, k)
    return mv[-1][1], mv[-1][2]

def draw_shot(cv, sh, seg, lt, sdur, base):
    pan = (lt / max(sdur, 1)) * 140 - 70
    bgname, bkw = (sh['bg'], {}) if isinstance(sh['bg'], str) else sh['bg']
    BG[bgname](cv, lt, pan, **bkw)
    dof = sh.get('dof', 0)
    if dof:   # profundidad de campo: el fondo se desenfoca y el sujeto queda nítido
        cv.im = cv.im.filter(ImageFilter.GaussianBlur(dof * S)); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
    for f in sh.get('fx', ()):
        if isinstance(f, str): FX[f](cv, lt)
        else: FX[f[0]](cv, lt, **f[1])
    its = sorted(sh.get('items', ()), key=lambda it: it.get('z', 0))
    for it in its:
        ti = _res(seg, it.get('t'), base, 0.0)
        if lt < ti: continue
        to = _res(seg, it.get('out'), base, None) if it.get('out') is not None else None
        if to is not None and lt > to: continue
        a = lt - ti; x, y = _pos(it, a); bob = it.get('bob')
        if bob: y += math.sin(a * bob[1] + it.get('ph', 0)) * bob[0]
        x += it.get('par', 0) * pan
        pop = it.get('pop', 0.35); pk = max(min(back(a / pop), 1.25), 0.01) if pop else 1.0
        if to is not None and it.get('shrink', True) and to - lt < 0.25: pk *= max((to - lt) / 0.25, 0.02)
        E[it['e']](cv, x, y, it.get('s', 1.0) * pk, a, **it.get('kw', {}))

def camera(im, cam, p, lt, seed=0, shake=0.0, kick=0.0, punch=0.0):
    z0, z1, x0, x1, y0, y1 = cam if cam else (1.12, 1.26, 0.5, 0.5, 0.5, 0.5)
    e = eio(clamp(p)); z = lerp(z0, z1, e); cx = lerp(x0, x1, e); cy = lerp(y0, y1, e)
    if punch: z *= 1.0 + punch * math.exp(-lt * 7.0)          # golpe de zoom al entrar
    amp = shake + kick * math.exp(-lt * 6.0)                    # sacudida continua + impacto que decae
    rot = 0.45 * math.sin(lt * 0.9 + seed) + 0.25 * math.sin(lt * 2.3 + seed * 2) + amp * 0.08 * math.sin(lt * 41 + seed)
    im2 = im.rotate(rot, resample=Image.BICUBIC)
    w, h = im2.size; bw, bh = w / z, h / z; ox = (w - bw) * cx + math.sin(lt * 1.7 + seed) * 5; oy = (h - bh) * cy + math.sin(lt * 1.3 + seed) * 5
    if amp: ox += amp * S * (math.sin(lt * 53 + seed) + 0.6 * math.sin(lt * 87)); oy += amp * S * (math.sin(lt * 61 + seed * 3) + 0.6 * math.sin(lt * 79))
    ox = clamp(ox, 0, w - bw); oy = clamp(oy, 0, h - bh)
    return im2.resize((W * S, H * S), Image.BICUBIC if RQ.HQ else Image.BILINEAR, box=(ox, oy, ox + bw, oy + bh))

class Story:
    def __init__(s, SEG):
        s.SEG = SEG; s.starts = []
        for i, shots in enumerate(SEG):
            dur = (START[i + 1] if i + 1 < len(START) else TOTAL) - START[i]
            st = []
            for k, sh in enumerate(shots):
                at = sh.get('at', k / len(shots))
                v = cue(i, at, -1.0) if isinstance(at, str) else at * dur
                st.append(0.0 if k == 0 else (v if v > 0 else k / len(shots) * dur))
            for k in range(1, len(st)): st[k] = max(st[k], st[k - 1] + 1.4)
            while st and st[-1] > dur - 1.2 and len(st) > 1: st.pop(); shots.pop()
            s.starts.append(st)
    def seg_dur(s, i): return (START[i + 1] if i + 1 < len(START) else TOTAL) - START[i]
    def shot_render(s, i, k, lt):
        """lt: tiempo local de la ESCENA; devuelve imagen con cámara."""
        sh = s.SEG[i][k]; st = s.starts[i][k]; en = s.starts[i][k + 1] if k + 1 < len(s.starts[i]) else s.seg_dur(i) + 2.0
        slt = lt - st; sdur = en - st
        cv = Cv(); draw_shot(cv, sh, i, slt, sdur, st)
        return camera(cv.im, sh.get('cam'), slt / max(sdur, 0.5), slt, i * 3 + k, sh.get('shake', 0.0), sh.get('kick', 0.0), sh.get('punch', 0.0)), sh
    def frame(s, n):
        t = n / FPS; i = RQ.scene_at(t); lt = t - START[i]; st = s.starts[i]
        k = max(j for j in range(len(st)) if st[j] <= lt + 1e-6)
        img, sh = s.shot_render(i, k, lt); glitch = 0.0
        tr = sh.get('tr', ['push', 'flash', 'zoom', 'pushup'][(i + k) % 4])
        prev = None
        if k > 0 and lt - st[k] < TR: p = (lt - st[k]) / TR; prev = s.shot_render(i, k - 1, lt)[0]
        elif k == 0 and i > 0 and lt < TR:
            p = lt / TR; pi = len(s.SEG[i - 1]) - 1; prev = s.shot_render(i - 1, pi, lt + START[i] - START[i - 1])[0]
        if prev is not None and tr != 'cut':
            e = eio(p); Ws, Hs = W * S, H * S
            if tr == 'push': c = Image.new('RGB', (Ws, Hs)); c.paste(prev, (int(-e * Ws), 0)); c.paste(img, (int((1 - e) * Ws), 0)); img = c; glitch = 0.0
            elif tr == 'pushup': c = Image.new('RGB', (Ws, Hs)); c.paste(prev, (0, int(-e * Hs))); c.paste(img, (0, int((1 - e) * Hs))); img = c
            elif tr == 'flash':
                base_ = Image.blend(prev, img, clamp(e * 1.4 - 0.2)); fl = 1 - abs(e * 2 - 1); img = Image.blend(base_, Image.new('RGB', base_.size, (255, 255, 255)), fl * 0.8); glitch = 1.0 if 0.2 < p < 0.8 else 0.0
            elif tr == 'whip':
                c = Image.new('RGB', (Ws, Hs)); c.paste(prev, (int(-e * Ws), 0)); c.paste(img, (int((1 - e) * Ws), 0))
                bl = 1 - abs(e * 2 - 1); k_ = max(1, int(Ws / (1 + bl * 40)))
                img = c.resize((k_, Hs), Image.BILINEAR).resize((Ws, Hs), Image.BILINEAR) if bl > 0.05 else c
            elif tr == 'slam':
                z = 1.0 + (1 - e) * 0.6; w2, h2 = img.size; bw, bh = w2 / z, h2 / z; zi = img.resize((w2, h2), Image.BILINEAR, box=((w2 - bw) / 2, (h2 - bh) / 2, (w2 + bw) / 2, (h2 + bh) / 2))
                img = Image.blend(prev, zi, clamp(e * 2.2)); fl = max(0.0, 1 - e * 2.5); img = Image.blend(img, Image.new('RGB', img.size, (255, 255, 255)), fl * 0.7); glitch = 0.6 if p < 0.4 else 0.0
            else:
                z = 1.0 + (1 - e) * 0.25; w2, h2 = img.size; bw, bh = w2 / z, h2 / z; zi = img.resize((w2, h2), Image.BILINEAR, box=((w2 - bw) / 2, (h2 - bh) / 2, (w2 + bw) / 2, (h2 + bh) / 2)); img = Image.blend(prev, zi, e)
        fade = clamp(t / getattr(RQ, 'FADE_IN', 0.5)) if getattr(RQ, 'FADE_IN', 0.5) else 1.0
        im = RQ.post(img, 1.0, 0.5, n, fade, glitch); (subs_cf.draw if SUB_STYLE == 'cf' else RQ.subs_final)(im, t)
        return im.tobytes()

def run(SEG, KEYS=()):
    RQ.KEY.update(KEYS)
    def _scene_at(t):
        for i in range(len(START) - 1, -1, -1):
            if t >= START[i]: return i
        return 0
    RQ.scene_at = _scene_at
    assert len(SEG) == len(DURS), f'{len(SEG)} escenas vs {len(DURS)} segmentos'
    ST = Story(SEG); mode = sys.argv[1] if len(sys.argv) > 1 else 'preview'
    if mode == 'preview':
        os.makedirs('preview', exist_ok=True); picks = []
        for i, st in enumerate(ST.starts):
            for k, s0 in enumerate(st):
                e = st[k + 1] if k + 1 < len(st) else ST.seg_dur(i); picks.append(int((START[i] + s0 + min((e - s0) * 0.6, e - s0 - 0.2)) * FPS))
        cols = 8; rows = (len(picks) + cols - 1) // cols; sheet = Image.new('RGB', (180 * cols, 320 * rows)); t0 = time.time()
        for j, n in enumerate(picks):
            try: im = Image.frombytes('RGB', (RQ.OW, RQ.OH), ST.frame(n))
            except Exception as ex:
                import traceback; print('ERR toma', j, ex); traceback.print_exc(limit=-3); continue
            sheet.paste(im.resize((180, 320)), ((j % cols) * 180, (j // cols) * 320))
        sheet.save('preview/sheet.png'); print('ok', len(picks), 'tomas', round((time.time() - t0) / len(picks), 2), 's/frame', NFR, 'frames', round(TOTAL, 1), 's')
    elif mode == 'check':
        import traceback; bad = 0
        for n in range(0, NFR, 7):
            try: ST.frame(n)
            except Exception as ex:
                print('fallo', n, repr(ex)); traceback.print_exc(limit=-3); bad += 1
                if bad > 3: break
        print('check listo, errores:', bad)
    elif mode == 'frame':
        n = int(sys.argv[2]); Image.frombytes('RGB', (RQ.OW, RQ.OH), ST.frame(n)).save(f'preview/f{n}.png')
    else:
        from multiprocessing import Pool
        global _ST; _ST = ST
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{RQ.OW}x{RQ.OH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15' if RQ.HQ else '19', '-pix_fmt', 'yuv420p', 'video_silent.mp4'], stdin=subprocess.PIPE)
        with Pool(4) as p:
            for k, b in enumerate(p.imap(_frame_mp, range(NFR), chunksize=4)):
                ff.stdin.write(b)
                if k % 300 == 0: print(k, '/', NFR, flush=True)
        ff.stdin.close(); ff.wait()
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'video_silent.mp4', '-i', 'audio_mix.m4a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '19' if RQ.HQ else '23', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', '-shortest', 'final.mp4'], check=True)
        print('video listo')

_ST = None
def _frame_mp(n): return _ST.frame(n)
