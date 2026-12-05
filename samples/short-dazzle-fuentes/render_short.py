"""Render vertical Short (1080x1920) in a flat 2D cartoon style.
Usage: python3 render_short.py <base_dir> <out.mp4> [max_seconds]
base_dir has guion.json and audio/<id>.mp3 (Fish Audio narration)."""
import json, math, os, random, subprocess, sys
import numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = sys.argv[1]; OUT = sys.argv[2]
MAXS = float(sys.argv[3]) if len(sys.argv) > 3 else None
W, H, FPS, K = 1080, 1920, 30, 2          # K = supersampling factor
SR = 44100
PRE, POST = 0.15, 0.35                      # silence before/after each line
OL = (28, 28, 34)                           # outline colour
LW = 5                                      # outline width (logical px)
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
YEL = (255, 214, 38)
SKIN = (246, 208, 165)

G = json.load(open(f"{BASE}/guion.json"))

# ---------------------------------------------------------------- audio
def load_mp3(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

VO = [load_mp3(f"{BASE}/audio/{s['id']}.mp3") for s in G]
DUR = [PRE + len(v) / SR + POST for v in VO]
START = np.concatenate([[0], np.cumsum(DUR)])
TOTAL = float(START[-1])

def env_for(i):
    """per-frame loudness of scene i's voice (for mouth flaps)"""
    v = VO[i]; n = int(math.ceil(DUR[i] * FPS)); e = np.zeros(n)
    for f in range(n):
        a = int((f / FPS - PRE) * SR); b = a + SR // FPS
        if 0 <= a < len(v): e[f] = np.sqrt(np.mean(v[a:b] ** 2) + 1e-9)
    return e / (e.max() + 1e-9)

ENV = [env_for(i) for i in range(len(G))]

def build_audio(path):
    n = int(TOTAL * SR) + SR; mix = np.zeros(n, np.float32)
    for i, v in enumerate(VO):
        a = int((START[i] + PRE) * SR); mix[a:a + len(v)] += v
    t = np.arange(n) / SR
    # cheerful pizzicato loop (synthesised, no third-party music)
    notes = [60, 64, 67, 72, 67, 64, 62, 65, 69, 74, 69, 65, 59, 62, 67, 71, 67, 62, 60, 64, 67, 72, 76, 72]
    beat = 60 / 112 / 2
    mus = np.zeros(n, np.float32)
    k = 0; pos = 0.0
    while pos < TOTAL + 1:
        f = 440 * 2 ** ((notes[k % len(notes)] - 69) / 12)
        a = int(pos * SR); L = int(0.45 * SR); tt = np.arange(L) / SR
        tone = (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 9)
        if k % 4 == 0:  # bass
            tone += 0.8 * np.sin(2 * np.pi * f / 4 * tt) * np.exp(-tt * 5)
        mus[a:a + L] += tone[: max(0, min(L, n - a))]
        k += 1; pos += beat
    mix += 0.06 * mus
    rng = np.random.default_rng(1)
    def sfx_pop(at):
        a = int(at * SR); L = int(0.08 * SR); tt = np.arange(L) / SR
        mix[a:a + L] += 0.25 * np.sin(2 * np.pi * (500 + 2500 * tt / 0.08) * tt) * np.exp(-tt * 40)
    def sfx_boom(at):
        a = int(at * SR); L = int(1.2 * SR); tt = np.arange(L) / SR
        nz = rng.standard_normal(L); nz = np.convolve(nz, np.ones(60) / 60, "same")
        mix[a:a + L] += 1.6 * nz * np.exp(-tt * 3.5) + 0.5 * np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 4)
    def sfx_whoosh(at, d=0.9):
        a = int(at * SR); L = int(d * SR); tt = np.arange(L) / SR
        nz = rng.standard_normal(L); w = np.convolve(nz, np.ones(25) / 25, "same")
        mix[a:a + L] += 0.5 * w * np.sin(np.pi * tt / d) ** 2
    for i in range(len(G)):
        sfx_pop(START[i] + 0.05)
    sfx_boom(START[1] + DUR[1] * 0.42)
    sfx_whoosh(START[7] + 0.2, 1.6)
    # gentle fade-out of the bed
    mix = np.clip(mix, -1, 1)
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())

# ---------------------------------------------------------------- drawing helpers
def P(v): return int(round(v * K))
def pts(ps, ox=0, oy=0, s=1.0): return [(P(ox + x * s), P(oy + y * s)) for x, y in ps]

def ell(d, cx, cy, rx, ry, fill, ol=OL, w=LW):
    d.ellipse([P(cx - rx), P(cy - ry), P(cx + rx), P(cy + ry)], fill=fill, outline=ol, width=P(w) if ol else 0)

def poly(d, ps, fill, ol=OL, w=LW):
    d.polygon(ps, fill=fill)
    if ol: d.line(ps + [ps[0]], fill=ol, width=P(w), joint="curve")

def line(d, ps, fill=OL, w=LW):
    d.line([(P(x), P(y)) for x, y in ps], fill=fill, width=P(w), joint="curve")
    for x, y in (ps[0], ps[-1]):
        r = w / 2; d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=fill)

def rrect(d, x0, y0, x1, y1, r, fill, ol=OL, w=LW):
    d.rounded_rectangle([P(x0), P(y0), P(x1), P(y1)], radius=P(r), fill=fill, outline=ol, width=P(w))

# ---------------------------------------------------------------- dazzle texture & sprites
def dazzle_texture(w, h, seed=7):
    rnd = random.Random(seed)
    img = Image.new("RGB", (w, h), (245, 245, 240)); d = ImageDraw.Draw(img)
    cols = [(25, 25, 30), (245, 245, 240), (60, 120, 190), (25, 25, 30), (170, 185, 195)]
    regions = 5; rw = w / regions
    for r in range(regions):
        ang = rnd.choice([-55, -35, 30, 50, 70, -70]); gap = rnd.randint(int(w * 0.03), int(w * 0.06))
        layer = Image.new("RGB", (w, h), cols[r % len(cols)]); ld = ImageDraw.Draw(layer)
        c2 = cols[(r + 1) % len(cols)] if cols[r % len(cols)] != (25, 25, 30) else (245, 245, 240)
        a = math.radians(ang); dx, dy = math.cos(a), math.sin(a)
        for k in range(-60, 60):
            off = k * gap * 2
            cx, cy = w / 2 + off * -dy, h / 2 + off * dx
            L = w * 3
            p0 = (cx - dx * L, cy - dy * L); p1 = (cx + dx * L, cy + dy * L)
            ld.line([p0, p1], fill=c2, width=gap)
        m = Image.new("L", (w, h), 0); md = ImageDraw.Draw(m)
        x0 = r * rw + rnd.uniform(-rw * 0.2, rw * 0.2); x1 = x0 + rw * 1.3
        sk = rnd.uniform(-rw * 0.5, rw * 0.5)
        md.polygon([(x0 + sk, 0), (x1 + sk, 0), (x1 - sk, h), (x0 - sk, h)], fill=255)
        img.paste(layer, (0, 0), m)
    return img

SIDE_BOX = (-360, -300, 380, 14)   # logical bounds of side-view ship sprite
def ship_side(dazzle):
    x0, y0, x1, y1 = SIDE_BOX; w, h = P(x1 - x0), P(y1 - y0)
    hull = [(-330, -60), (350, -85), (300, 40), (-290, 40)]
    house = [(-170, -150), (90, -150), (90, -60), (-170, -60)]
    bridge = [(-80, -220), (40, -220), (40, -150), (-80, -150)]
    funnel = [(-150, -275), (-92, -275), (-100, -150), (-145, -150)]
    sil = Image.new("L", (w, h), 0); sd = ImageDraw.Draw(sil)
    for shp in (hull, house, bridge, funnel):
        sd.polygon(pts(shp, -x0, -y0), fill=255)
    if dazzle:
        fill = dazzle_texture(w, h)
    else:
        fill = Image.new("RGB", (w, h), (142, 150, 158))
    spr = Image.new("RGBA", (w, h), (0, 0, 0, 0)); spr.paste(fill, (0, 0), sil)
    d = ImageDraw.Draw(spr)
    if not dazzle:
        d.polygon(pts([(-150, -275), (-92, -275), (-94, -250), (-149, -250)], -x0, -y0), fill=(40, 40, 45))
        for px in range(-220, 260, 60):
            ell(d, px - x0, -20 - y0, 9, 9, (220, 230, 235), OL, 3)
    for shp in (hull, house, bridge, funnel):
        poly(d, pts(shp, -x0, -y0), None)
    for mx, top in ((150, -270), (-240, -220)):
        line(d, [(mx - x0, -75 - y0 if mx > 0 else -62 - y0), (mx - x0, top - y0)], OL, 6)
    for wx in (-60, -20, 15):
        rrect(d, wx - x0, -205 - y0, wx + 22 - x0, -180 - y0, 4, (200, 230, 245), OL, 3)
    # cut everything below the waterline (+12)
    cut = Image.new("L", (w, h), 255); ImageDraw.Draw(cut).rectangle([0, P(12 - y0), w, h], fill=0)
    spr.putalpha(Image.fromarray(np.minimum(np.array(spr.getchannel("A")), np.array(cut))))
    return spr

TOP_BOX = (-330, -80, 350, 80)
def ship_top():
    x0, y0, x1, y1 = TOP_BOX; w, h = P(x1 - x0), P(y1 - y0)
    hull = [(-300, -55), (170, -55), (330, 0), (170, 55), (-300, 55), (-318, 30), (-318, -30)]
    sil = Image.new("L", (w, h), 0); ImageDraw.Draw(sil).polygon(pts(hull, -x0, -y0), fill=255)
    spr = Image.new("RGBA", (w, h), (0, 0, 0, 0)); spr.paste(dazzle_texture(w, h, 3), (0, 0), sil)
    d = ImageDraw.Draw(spr)
    poly(d, pts(hull, -x0, -y0), None)
    rrect(d, -150 - x0, -32 - y0, 40 - x0, 32 - y0, 10, None, OL, 4)
    ell(d, -175 - x0, 0 - y0, 18, 18, (40, 40, 45))
    return spr

def paste_sprite(img, spr, box, cx, cy, s=1.0, rot=0.0, water=None, flip=False):
    """place sprite whose logical origin is at (cx,cy); optional waterline crop (logical y)"""
    x0, y0, x1, y1 = box
    if flip: spr = spr.transpose(Image.FLIP_LEFT_RIGHT); x0, x1 = -x1, -x0
    if s != 1.0: spr = spr.resize((max(1, int(spr.width * s)), max(1, int(spr.height * s))), Image.BICUBIC)
    ox, oy = -x0 * s, -y0 * s                         # origin inside sprite (logical)
    if rot:
        cxs, cys = spr.width / 2, spr.height / 2
        vx, vy = P(ox) - cxs, P(oy) - cys
        a = math.radians(rot)
        spr = spr.rotate(rot, resample=Image.BICUBIC, expand=True)
        nx = spr.width / 2 + vx * math.cos(a) + vy * math.sin(a)
        ny = spr.height / 2 - vx * math.sin(a) + vy * math.cos(a)
        ox, oy = nx / K, ny / K
    px, py = P(cx - ox), P(cy - oy)
    if water is not None:
        keep = P(water) - py
        if keep <= 0: return
        if keep < spr.height: spr = spr.crop((0, 0, spr.width, keep))
    img.paste(spr, (px, py), spr)

# ---------------------------------------------------------------- backgrounds
def bg_sea(horizon=980):
    img = Image.new("RGBA", (W * K, H * K)); a = np.zeros((H * K, W * K, 4), np.uint8)
    y = np.arange(H * K)[:, None] / K
    top, bot = np.array([120, 200, 240]), np.array([205, 238, 252])
    f = np.clip(y / horizon, 0, 1)
    sky = top * (1 - f) + bot * f
    s1, s2 = np.array([70, 160, 215]), np.array([30, 95, 165])
    g = np.clip((y - horizon) / (H - horizon), 0, 1)
    sea = s1 * (1 - g) + s2 * g
    col = np.where(y < horizon, sky, sea)
    a[..., :3] = np.broadcast_to(col[:, None, :], (H * K, W * K, 3)).astype(np.uint8); a[..., 3] = 255
    img = Image.fromarray(a, "RGBA"); d = ImageDraw.Draw(img)
    # clouds
    for cx, cy, s in ((180, 330, 1.0), (820, 230, 1.3), (640, 560, 0.8)):
        for dx, dy, r in ((0, 0, 60), (55, -25, 70), (115, 0, 55), (55, 20, 60)):
            ell(d, cx + dx * s, cy + dy * s, r * s, r * 0.8 * s, (255, 255, 255), None)
    line(d, [(0, horizon), (W, horizon)], (40, 110, 170), 4)
    return img

def waves(d, t, horizon=980, col=(120, 195, 235)):
    for row in range(9):
        y = horizon + 60 + row ** 1.6 * 38
        sp = 40 + row * 18; off = (t * (25 + row * 6)) % (sp * 2)
        n = int(W / (sp * 2)) + 3
        for k in range(-1, n):
            x = k * sp * 2 - off + (row % 2) * sp
            line(d, [(x, y), (x + sp * 0.4, y - 6 - row), (x + sp * 0.8, y)], col, 3 + row * 0.6)

def bg_sub():
    img = Image.new("RGBA", (W * K, H * K), (52, 84, 86, 255)); d = ImageDraw.Draw(img)
    d.rectangle([0, P(1350), W * K, H * K], fill=(38, 58, 60))
    line(d, [(0, 1350), (W, 1350)], OL, 5)
    for y in (260, 330):
        line(d, [(0, y), (W, y)], (30, 48, 50), 26); line(d, [(0, y), (W, y)], (88, 120, 118), 16)
    for x in (120, 960):
        line(d, [(x, 330), (x, 1350)], (30, 48, 50), 22); line(d, [(x, 330), (x, 1350)], (88, 120, 118), 12)
    for gx, gy in ((850, 560), (930, 760)):
        ell(d, gx, gy, 58, 58, (235, 230, 210)); line(d, [(gx, gy), (gx + 30, gy - 30)], (200, 40, 40), 6)
    # lamp glow
    ell(d, 540, 420, 40, 40, (255, 230, 140))
    return img

# ---------------------------------------------------------------- characters
def character(d, x, y, h, outfit, hat=None, mood="neutral", mouth=0.0, look=0.0, blink=False,
              arms=(20, -20), stache=False, sweat=False, prop=None, t=0.0):
    """bean character; (x,y) = feet baseline centre, h = height to top of head"""
    bw = 0.25 * h
    btop, bbot = y - 0.6 * h, y - 0.08 * h
    # legs
    for s in (-1, 1):
        line(d, [(x + s * 0.09 * h, bbot - 4), (x + s * 0.09 * h, y)], OL, 0.025 * h)
        ell(d, x + s * 0.11 * h, y, 0.05 * h, 0.022 * h, OL, None)
    # arms (angle in degrees, 0 = straight down, positive = outward)
    hands = []
    for s, ang in ((-1, arms[0]), (1, arms[1])):
        sx, sy = x + s * (bw - 0.03 * h), btop + 0.16 * h
        a = math.radians(ang)
        hx, hy = sx + s * math.sin(a) * 0.27 * h, sy + math.cos(a) * 0.27 * h
        line(d, [(sx, sy), (hx, hy)], OL, 0.022 * h)
        hands.append((hx, hy))
    rrect(d, x - bw, btop, x + bw, bbot, bw, outfit)
    # buttons / lapels
    line(d, [(x, btop + 0.08 * h), (x, bbot - 0.05 * h)], tuple(max(0, c - 45) for c in outfit), 3)
    for k in range(3):
        ell(d, x + 0.03 * h, btop + 0.14 * h + k * 0.11 * h, 0.012 * h, 0.012 * h, (235, 200, 80), None)
    for hx, hy in hands:
        ell(d, hx, hy, 0.035 * h, 0.035 * h, SKIN)
    if prop == "brush":
        hx, hy = hands[1]
        line(d, [(hx, hy), (hx + 0.12 * h, hy - 0.2 * h)], (150, 95, 50), 0.02 * h)
        ell(d, hx + 0.13 * h, hy - 0.22 * h, 0.03 * h, 0.045 * h, (230, 60, 60))
    # head
    hr = 0.22 * h; hy0 = y - 0.76 * h
    ell(d, x, hy0, hr, hr, SKIN)
    ex = 0.08 * h; ey = hy0 - 0.01 * h; lx = look * 0.03 * h
    for s in (-1, 1):
        if blink:
            line(d, [(x + s * ex + lx - 0.022 * h, ey), (x + s * ex + lx + 0.022 * h, ey)], OL, 4)
        else:
            ell(d, x + s * ex + lx, ey, 0.022 * h, 0.028 * h, OL, None)
            ell(d, x + s * ex + lx + 0.007 * h, ey - 0.01 * h, 0.007 * h, 0.007 * h, (255, 255, 255), None)
        bx = x + s * ex + lx; by = ey - 0.06 * h
        if mood == "angry":
            line(d, [(bx - s * 0.04 * h, by - 0.025 * h), (bx + s * 0.035 * h, by + 0.015 * h)], OL, 0.018 * h)
        elif mood == "worried":
            line(d, [(bx - s * 0.035 * h, by + 0.012 * h), (bx + s * 0.035 * h, by - 0.02 * h)], OL, 0.012 * h)
        elif mood != "happy":
            line(d, [(bx - 0.03 * h, by), (bx + 0.03 * h, by)], OL, 0.012 * h)
    my = hy0 + 0.09 * h
    if stache:
        for s in (-1, 1):
            ell(d, x + s * 0.045 * h, my - 0.03 * h, 0.05 * h, 0.022 * h, (250, 250, 250) if hat == "admiral" else (90, 55, 30), OL, 3)
    if mouth > 0.15:
        ell(d, x, my + 0.01 * h, 0.05 * h, 0.012 * h + 0.04 * h * mouth, (120, 30, 40))
    elif mood == "happy":
        d.arc([P(x - 0.06 * h), P(my - 0.05 * h), P(x + 0.06 * h), P(my + 0.03 * h)], 15, 165, fill=OL, width=P(0.014 * h))
    elif mood == "worried":
        ps = [(x - 0.05 * h + k * 0.02 * h, my + (0.008 * h if k % 2 else -0.008 * h)) for k in range(6)]
        line(d, ps, OL, 0.01 * h)
    else:
        line(d, [(x - 0.035 * h, my), (x + 0.035 * h, my)], OL, 0.012 * h)
    if sweat:
        sx, sy = x + hr * 0.85, hy0 - hr * 0.35 + (t * 30) % 20
        poly(d, pts([(0, -18), (11, 4), (0, 13), (-11, 4)], sx, sy), (140, 210, 245), OL, 3)
    # hats
    top = hy0 - hr
    if hat == "beret":
        ell(d, x - 0.03 * h, top + 0.02 * h, hr * 1.05, 0.07 * h, (200, 50, 55))
        line(d, [(x - 0.02 * h, top - 0.05 * h), (x - 0.01 * h, top - 0.08 * h)], OL, 6)
    elif hat == "admiral":
        poly(d, pts([(-1.35, 0.25), (-0.9, -0.35), (0, -0.62), (0.9, -0.35), (1.35, 0.25)], x, top + 0.07 * h, hr), (30, 30, 40))
        line(d, [(x - hr * 1.2, top + 0.07 * h + 0.18 * hr), (x + hr * 1.2, top + 0.07 * h + 0.18 * hr)], (235, 195, 60), 6)
        ell(d, x, top - 0.03 * h, 0.035 * h, 0.035 * h, (235, 195, 60))
    elif hat == "cap":
        ell(d, x, top + 0.03 * h, hr * 1.0, 0.075 * h, (245, 245, 245))
        rrect(d, x - hr * 0.95, top + 0.04 * h, x + hr * 0.95, top + 0.09 * h, 8, (30, 30, 40))
        ell(d, x, top + 0.02 * h, 0.025 * h, 0.02 * h, (235, 195, 60), None)

def bubble(d, x, y, w, h, tail, text, font):
    rrect(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 40, (255, 255, 255))
    tx, ty = tail
    poly(d, pts([(x - 40, y + h / 2 - 6), (x + 30, y + h / 2 - 6), (tx, ty)]), (255, 255, 255))
    d.rectangle([P(x - 37), P(y + h / 2 - 14), P(x + 27), P(y + h / 2 - 2)], fill=(255, 255, 255))
    d.text((P(x), P(y)), text, font=font, fill=OL, anchor="mm")

def burst(d, x, y, r, text, font, t):
    n = 12; ps = []
    for k in range(n * 2):
        a = k * math.pi / n + t
        rr = r if k % 2 == 0 else r * 0.62
        ps.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    poly(d, pts(ps), (255, 220, 50), OL, 6)
    d.text((P(x), P(y)), text, font=font, fill=(225, 40, 40), anchor="mm", stroke_width=P(5), stroke_fill=OL)

def submarine(d, x, y, s=1.0, up=1.0):
    col = (70, 100, 118)
    ell(d, x, y, 250 * s, 45 * s, col)
    rrect(d, x - 50 * s, y - 105 * s, x + 50 * s, y - 30 * s, 20 * s, col)
    ph = 90 * s * up
    line(d, [(x + 10 * s, y - 105 * s), (x + 10 * s, y - 105 * s - ph)], (60, 60, 66), 10 * s)
    line(d, [(x + 10 * s, y - 105 * s - ph), (x + 38 * s, y - 105 * s - ph)], (60, 60, 66), 10 * s)

def question(d, x, y, size, font, t, ph=0):
    yy = y + math.sin(t * 5 + ph) * 12
    d.text((P(x), P(yy)), "?", font=font, fill=(255, 255, 255), anchor="mm", stroke_width=P(6), stroke_fill=OL)

# ---------------------------------------------------------------- scene renderers (draw at K-scale)
CACHE = {}
def get(key, fn):
    if key not in CACHE: CACHE[key] = fn()
    return CACHE[key]

def F(sz): return get(("font", sz), lambda: ImageFont.truetype(FONT, P(sz)))

def scene(i, t, f):
    d_ = DUR[i]; u = t / d_
    sid = G[i]["id"]
    if sid in ("s1", "s2", "s3", "s5", "s9", "s10", "s4"):
        img = get("sea", bg_sea).copy()
    elif sid == "s6":
        img = get("sub", bg_sub).copy()
    elif sid == "s7":
        img = Image.new("RGBA", (W * K, H * K), (18, 22, 26, 255))
    else:
        img = Image.new("RGBA", (W * K, H * K), (40, 120, 185, 255))
    d = ImageDraw.Draw(img)
    DZ = get("dz", lambda: ship_side(True)); GR = get("gr", lambda: ship_side(False))
    bob = math.sin(t * 2.2) * 6
    if sid not in ("s6", "s7", "s8"):
        waves(d, t)
    if sid == "s1":
        paste_sprite(img, DZ, SIDE_BOX, 520 + u * 120, 1080 + bob, 1.15, rot=math.sin(t * 1.7) * 1.2, water=1092)
        submarine(d, 250, 1330, 0.9, up=min(1, u * 3))
        for k in range(3):
            if u > 0.25 + k * 0.12: question(d, 180 + k * 90, 1180 - k * 40, 1, F(110), t, k)
    elif sid == "s2":
        paste_sprite(img, GR, SIDE_BOX, 820, 1000 + bob * 0.5, 0.45, water=1006)
        sink = max(0, u - 0.42) / 0.58
        paste_sprite(img, GR, SIDE_BOX, 460 + sink * 30, 1090 + sink * 260 + bob, 0.9,
                     rot=-sink * 18, water=1100)
        submarine(d, 860, 1420, 0.8, up=1)
        if 0.38 < u < 0.75:
            burst(d, 520, 900, 170 * min(1, (u - 0.38) * 8), "¡PUM!", F(80), t * 0.5)
    elif sid == "s3":
        reveal = min(1, max(0, (u - 0.1) / 0.8))
        mix = GR.copy()
        wr = int(DZ.width * reveal)
        if wr > 0: mix.paste(DZ.crop((0, 0, wr, DZ.height)), (0, 0), DZ.crop((0, 0, wr, DZ.height)))
        paste_sprite(img, mix, SIDE_BOX, 600, 1000 + bob * 0.5, 0.85, water=1010)
        # dock / pier for the painter
        rrect(d, -20, 1390, W + 20, 1470, 6, (150, 105, 65))
        swing = math.sin(t * 9) * 25
        character(d, 330, 1400, 640, (60, 70, 130), hat="beret", mood="happy", stache=True,
                  arms=(15, 115 + swing), prop="brush", blink=(f % 75) < 4, look=1)
        for k, c in enumerate(((25, 25, 30), (60, 120, 190), (245, 245, 240))):
            rrect(d, 640 + k * 70, 1320, 695 + k * 70, 1395, 10, c)
    elif sid == "s4":
        paste_sprite(img, DZ, SIDE_BOX, 760, 1000 + bob * 0.5, 0.55, water=1006)
        rrect(d, -20, 1380, W + 20, 1460, 6, (150, 105, 65))
        m = ENV[i][min(f, len(ENV[i]) - 1)]
        shake = math.sin(t * 40) * 3 if m > 0.3 else 0
        character(d, 640 + shake, 1390, 640, (25, 40, 85), hat="admiral", mood="angry", stache=True,
                  mouth=m, arms=(35, -150 + math.sin(t * 6) * 20), blink=(f % 90) < 4, look=-1)
        character(d, 200, 1390, 380, (60, 70, 130), hat="beret", mood="worried", stache=True,
                  arms=(10, -10), sweat=True, t=t, look=1)
        if u > 0.08:
            bubble(d, 560, 470, 560, 170, (600, 600), "¡JA, JA, JA!", F(62))
    elif sid == "s5":
        z = 1.0 + u * 0.15
        paste_sprite(img, DZ, SIDE_BOX, 520, 1120 + bob, 1.25 * z, rot=math.sin(t * 1.5) * 1.0, water=1130)
        for k in range(8):  # "look at me" sparkle lines
            a = k * math.pi / 4 + t * 0.6; r0, r1 = 520, 590 + 20 * math.sin(t * 6 + k)
            cx, cy = 520, 900
            line(d, [(cx + math.cos(a) * r0, cy + math.sin(a) * r0 * 0.6), (cx + math.cos(a) * r1, cy + math.sin(a) * r1 * 0.6)], (255, 255, 255), 10)
    elif sid == "s6":
        # periscope
        line(d, [(700, 0), (700, 760)], OL, 92); line(d, [(700, 0), (700, 760)], (120, 130, 135), 80)
        rrect(d, 610, 720, 790, 820, 20, (90, 100, 105))
        for s in (-1, 1):
            line(d, [(700 + s * 90, 780), (700 + s * 170, 780)], OL, 30); line(d, [(700 + s * 90, 780), (700 + s * 170, 780)], (180, 60, 50), 20)
        character(d, 360, 1400, 780, (55, 65, 60), hat="cap", mood="worried", arms=(30, -100),
                  sweat=True, t=t, blink=(f % 80) < 4, look=1)
        # stopwatch
        sx, sy = 860, 1100
        ell(d, sx, sy, 110, 110, (245, 245, 240)); rrect(d, sx - 20, sy - 150, sx + 20, sy - 105, 6, (200, 200, 200))
        a = t * 3
        line(d, [(sx, sy), (sx + math.sin(a) * 80, sy - math.cos(a) * 80)], (220, 40, 40), 10)
        for k in range(2): question(d, 230 + k * 120, 560 - k * 50, 1, F(120), t, k)
    elif sid == "s7":
        cx, cy, r = 540, 900, 450
        view = get("sea", bg_sea).copy()
        vd = ImageDraw.Draw(view); waves(vd, t)
        flip = int(t / 1.1) % 2 == 1
        paste_sprite(view, DZ, SIDE_BOX, 540, 1010 + bob, 0.95, rot=math.sin(t * 3) * 4, water=1020, flip=flip)
        mask = get("pmask", lambda: _pmask(cx, cy, r))
        img.paste(view, (0, 0), mask)
        d = ImageDraw.Draw(img)
        d.ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], outline=OL, width=P(26))
        line(d, [(cx - r, cy), (cx + r, cy)], (20, 20, 20), 4); line(d, [(cx, cy - r), (cx, cy + r)], (20, 20, 20), 4)
        for k in range(-4, 5):
            line(d, [(cx + k * 80, cy - 18), (cx + k * 80, cy + 18)], (20, 20, 20), 4)
        # arrows: which way is it going?
        dirx = -1 if flip else 1
        ax = cx + dirx * 260
        poly(d, pts([(-110, -28), (40, -28), (40, -65), (120, 0), (40, 65), (40, 28), (-110, 28)], ax - dirx * 0, 760, 1) if dirx > 0
             else pts([(110, -28), (-40, -28), (-40, -65), (-120, 0), (-40, 65), (-40, 28), (110, 28)], ax, 760, 1), (230, 50, 50))
        question(d, cx, 600, 1, F(130), t)
    elif sid == "s8":
        # top-down: sea, ship crossing, torpedo trail missing behind the stern
        for row in range(14):
            y = 120 + row * 135; off = (t * 40 + row * 50) % 160
            for k in range(-1, 9):
                x = k * 160 - off
                line(d, [(x, y), (x + 40, y - 10), (x + 80, y)], (75, 150, 210), 5)
        TS = get("top", ship_top)
        sx = 260 + u * 520; sy = 760
        # wake behind ship
        for k in range(14):
            wx = sx - 330 - k * 45; a = 255 - k * 16
            ell(d, wx, sy + math.sin(k) * 6, 30 - k, 18 - k * 0.8, (225, 240, 250), None)
        paste_sprite(img, TS, TOP_BOX, sx, sy, 1.0)
        # torpedo
        tu = min(1, u * 1.15)
        tx0, ty0, tx1, ty1 = 140, 1900, 380, -100
        tx, ty = tx0 + (tx1 - tx0) * tu, ty0 + (ty1 - ty0) * tu
        for k in range(1, 40):
            bu = tu - k * 0.012
            if bu < 0: break
            bx, by = tx0 + (tx1 - tx0) * bu, ty0 + (ty1 - ty0) * bu
            ell(d, bx + math.sin(k * 1.7) * 10, by, 12 - k * 0.2, 12 - k * 0.2, (235, 245, 255), None)
        ang = math.atan2(ty1 - ty0, tx1 - tx0)
        ca, sa = math.cos(ang), math.sin(ang)
        tp = [(-45, -10), (35, -10), (50, 0), (35, 10), (-45, 10)]
        poly(d, pts([(tx + px * ca - py * sa, ty + px * sa + py * ca) for px, py in tp]), (60, 65, 70), OL, 4)
    elif sid == "s9":
        n = 9
        for k in range(n):
            if u < k * 0.07: continue
            row = k // 3; col = k % 3
            s = 0.32 + row * 0.12
            yy = 1000 + row * 150 + math.sin(t * 2 + k) * 4
            xx = 190 + col * 350 + (row % 2) * 80 + u * 40
            paste_sprite(img, get(("dzs", k % 3), lambda k=k: _dz_var(k % 3)), SIDE_BOX, xx, yy, s, water=yy + 4)
    elif sid == "s10":
        paste_sprite(img, DZ, SIDE_BOX, 720, 1000 + bob * 0.5, 0.6, water=1006)
        rrect(d, -20, 1380, W + 20, 1460, 6, (150, 105, 65))
        wink = 0.4 < u < 0.6
        character(d, 420, 1390, 620, (60, 70, 130), hat="beret", mood="happy", stache=True,
                  arms=(20, 130 + math.sin(t * 4) * 10), prop="brush", blink=wink, look=0)
    return img

def _pmask(cx, cy, r):
    m = Image.new("L", (W * K, H * K), 0)
    ImageDraw.Draw(m).ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], fill=255)
    return m

def _dz_var(k):
    global dazzle_texture
    orig = dazzle_texture
    def tex(w, h, seed=7): return orig(w, h, seed + 11 * (k + 1))
    dazzle_texture = tex
    try: return ship_side(True)
    finally: dazzle_texture = orig

# ---------------------------------------------------------------- captions (drawn at 1x)
def text_img(text, size, color, maxw=980):
    font = ImageFont.truetype(FONT, size)
    words = text.split(); lines = []; cur = ""
    tmp = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    for w in words:
        c = (cur + " " + w).strip()
        if tmp.textlength(c, font=font) <= maxw or not cur: cur = c
        else: lines.append(cur); cur = w
    lines.append(cur)
    lh = int(size * 1.12); sw = max(4, size // 13)
    im = Image.new("RGBA", (W, lh * len(lines) + sw * 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, ln in enumerate(lines):
        d.text((W // 2 + 4, k * lh + sw * 2 + 6), ln, font=font, fill=(0, 0, 0, 140), anchor="ma")
        d.text((W // 2, k * lh + sw * 2), ln, font=font, fill=color, anchor="ma", stroke_width=sw, stroke_fill=OL)
    return im

TOPS = [text_img(s["top"], 74, (255, 255, 255)) for s in G]
BOTS = [text_img(s["bottom"], 104, YEL) for s in G]

def overlay(frame, i, t):
    for im, y, delay in ((TOPS[i], 150, 0.0), (BOTS[i], 1430, 0.25)):
        tt = t - delay
        if tt < 0: continue
        s = 1.0 if tt > 0.25 else 0.6 + 0.4 * (1 - (1 - tt / 0.25) ** 3) + 0.08 * math.sin(tt / 0.25 * math.pi)
        if s != 1.0:
            im2 = im.resize((int(im.width * s), int(im.height * s)), Image.BICUBIC)
            frame.alpha_composite(im2, ((W - im2.width) // 2, y + (im.height - im2.height) // 2))
        else:
            frame.alpha_composite(im, (0, y))

# ---------------------------------------------------------------- frame
def render_frame(fi):
    tg = fi / FPS
    i = int(np.searchsorted(START, tg, side="right") - 1); i = min(i, len(G) - 1)
    t = tg - START[i]; f = int(t * FPS)
    big = scene(i, t, f)
    z = 1.0 + 0.05 * (t / DUR[i])
    cw, ch = W * K / z, H * K / z
    x0, y0 = (W * K - cw) / 2, (H * K - ch) * 0.45
    fr = big.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    # whip transition: first 0.12 s of a scene gets a quick white flash
    if i > 0 and t < 0.1:
        fr = Image.blend(fr, Image.new("RGBA", (W, H), (255, 255, 255, 255)), 0.5 * (1 - t / 0.1))
    overlay(fr, i, t)
    return fr.convert("RGB").tobytes()

if __name__ == "__main__":
    total = TOTAL if MAXS is None else min(TOTAL, MAXS)
    nfr = int(total * FPS)
    wav = os.path.join(os.path.dirname(os.path.abspath(OUT)), "short_mix.wav")
    build_audio(wav)
    if len(sys.argv) > 4:   # still frames for checking: python3 render_short.py base out.png 0 t1,t2,...
        for k, tg in enumerate(map(float, sys.argv[4].split(","))):
            Image.frombytes("RGB", (W, H), render_frame(int(tg * FPS))).save(OUT.replace(".png", f"_{k}.png"))
        sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT],
                          stdin=subprocess.PIPE)
    with Pool(os.cpu_count()) as pool:
        for k, b in enumerate(pool.imap(render_frame, range(nfr), chunksize=4)):
            ff.stdin.write(b)
            if k % 150 == 0: print(f"frame {k}/{nfr}", flush=True)
    ff.stdin.close(); ff.wait()
    print("done", OUT, total)
