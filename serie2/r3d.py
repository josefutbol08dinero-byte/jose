"""Motor de ilustración 3D (estilo médico/semirealista, dic 2026).
Las piezas se dibujan como máscaras 2D, se 'inflan' a un relieve (campo de alturas), se combinan con z-buffer
y se iluminan: luz principal cálida, luz de contorno azul (entorno azul marino), brillo especular,
oclusión ambiental en los pliegues y un toque de dispersión subsuperficial en la piel."""
import math
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFilter

SSAA = 2

def nrm(v): v = np.asarray(v, np.float32); return v / np.linalg.norm(v)

def mask(w, h, fn, ss=SSAA):
    """fn(d, k) dibuja en blanco con coordenadas multiplicadas por k."""
    im = Image.new('L', (int(w * ss), int(h * ss)), 0); fn(ImageDraw.Draw(im), ss)
    return np.asarray(im.resize((int(w), int(h)), Image.LANCZOS), np.float32) / 255.0

def dome(m, R=None, prof='round', soft=None):
    """Relieve redondeado: distancia al borde con perfil circular, suavizado para quitar crestas."""
    mm = m > 0.5
    d = ndi.distance_transform_edt(mm).astype(np.float32)
    R = float(R or max(d.max(), 1.0)); x = np.clip(d / R, 0, 1)
    h = (np.sqrt(np.clip(1 - (1 - x) ** 2, 0, 1)) if prof == 'round' else x) * R
    sg = soft if soft is not None else max(1.5, R * 0.10)
    return ndi.gaussian_filter(h, sg) * (m > 0.02) + 0

def soft(m, sg): return ndi.gaussian_filter(m.astype(np.float32), sg)

def noise(w, h, scale, seed=0, octaves=3):
    rng = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(octaves):
        sw, sh = max(2, int(w / scale) + 2), max(2, int(h / scale) + 2)
        g = rng.random((sh, sw)).astype(np.float32)
        out += amp * np.asarray(Image.fromarray(g).resize((w, h), Image.BICUBIC)); tot += amp; amp *= .5; scale /= 2.2
    return out / tot

class Scene:
    """Acumula piezas con z-buffer: altura total = z + relieve."""
    def __init__(s, w, h):
        s.w, s.h = int(w), int(h)
        s.Z = np.full((s.h, s.w), -1e9, np.float32); s.A = np.zeros((s.h, s.w, 3), np.float32)
        s.al = np.zeros((s.h, s.w), np.float32); s.spec = np.zeros((s.h, s.w), np.float32); s.sss = np.zeros((s.h, s.w), np.float32); s.rw = np.ones((s.h, s.w), np.float32)
        s.H = np.zeros((s.h, s.w), np.float32)
    def add(s, m, col, z=0.0, R=None, prof='round', bump=None, spec=0.35, sss=0.0, hmul=1.0, albedo=None, rim=1.0):
        h = dome(m, R, prof) * hmul
        if bump is not None: h = h + bump * (m > 0.02)
        tot = z + h
        win = (m > 0.5) & (tot > s.Z) if True else None
        edge = (m > 0.02) & (m <= 0.5) & (s.al < 0.5)          # borde antialias sobre vacío
        sel = win | edge
        a = np.broadcast_to(np.asarray(albedo if albedo is not None else col, np.float32), (s.h, s.w, 3))
        s.A[sel] = a[sel]; s.Z[sel] = tot[sel]; s.spec[sel] = spec; s.sss[sel] = sss; s.rw[sel] = rim
        s.al = np.maximum(s.al, m)
        return h
    def bump(s, m, amt, R=None):
        """Suma (amt>0) o resta (amt<0) un relieve dentro de lo ya dibujado (nariz, pómulos, cuencas...)."""
        h = ndi.gaussian_filter(m.astype(np.float32), R or 12); s.Z += h / max(h.max(), 1e-3) * amt
    def paint(s, m, col, k=1.0, sg=0):
        if sg: m = ndi.gaussian_filter(m.astype(np.float32), sg)
        c = np.array(col, np.float32); a = np.clip(m * k, 0, 1)[..., None]; s.A = s.A * (1 - a) + c * a
    def mul(s, m, k, sg=0, tint=(1.0, 0.82, 0.86)):
        """Sombra pintada (multiplica): k>0 oscurece, k<0 aclara."""
        if sg: m = ndi.gaussian_filter(m.astype(np.float32), sg)
        a = np.clip(m * abs(k), 0, 1)[..., None]
        if k > 0: s.A = s.A * (1 - a * (1 - np.array(tint, np.float32) * 0.55))
        else: s.A = s.A + (255 - s.A) * a * 0.6
    def render(s, key=(-0.55, -0.75, 0.75), keycol=(1.0, 0.96, 0.90), amb=(0.30, 0.34, 0.48), rim=(0.35, 0.55, 1.0), rimk=0.9,
               fill=(0.25, 0.10, 0.18), ao=1.0, gloss=40, sssc=(1.0, 0.35, 0.25)):
        Z = np.where(s.al > 0.01, s.Z, 0).astype(np.float32)
        Zs = ndi.gaussian_filter(Z, 0.8)
        gy, gx = np.gradient(Zs)
        n = np.dstack([-gx, -gy, np.ones_like(Zs)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
        L = nrm(key); diff = np.clip((n * L).sum(2), 0, 1)
        F = nrm((0.7, 0.4, 0.6)); fl = np.clip((n * F).sum(2), 0, 1)
        Hh = nrm(L + np.array((0, 0, 1.0))); sp = np.clip((n * Hh).sum(2), 0, 1) ** gloss * s.spec
        rm = np.clip(1 - n[..., 2], 0, 1) ** 1.6 * rimk * (0.4 + 0.6 * np.clip(-(n[..., 0] * L[0] + n[..., 1] * L[1]) * 2 + .3, 0, 1))
        big = ndi.gaussian_filter(Z, 18); occ = np.clip((big - Z) / 40.0, 0, 1) * ao
        sm = ndi.gaussian_filter(Z, 4); occ2 = np.clip((sm - Z) / 6.0, 0, 1) * ao
        light = np.array(amb, np.float32) + diff[..., None] * np.array(keycol, np.float32) * 0.95 + fl[..., None] * np.array(fill, np.float32)
        light *= (1 - 0.55 * occ - 0.45 * occ2)[..., None]
        col = s.A * light
        col += (s.sss * (1 - diff) * 0.22)[..., None] * np.array(sssc, np.float32) * s.A / 160.0 * 255 / 255
        col += (rm * s.rw)[..., None] * np.array(rim, np.float32) * 120
        col += sp[..., None] * 255
        out = np.dstack([np.clip(col, 0, 255), np.clip(s.al, 0, 1)[..., None] * 255]).astype(np.uint8)
        return Image.fromarray(out, 'RGBA')

def soft_shadow(img, blur=18, alpha=0.55, dy=14):
    a = img.getchannel('A').filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * alpha))
    sh = Image.new('RGBA', img.size, (0, 0, 20, 0)); sh.putalpha(a); out = Image.new('RGBA', img.size, (0, 0, 0, 0)); out.alpha_composite(sh, (0, dy)); out.alpha_composite(img); return out

def glow(r, col, a=200, p=2.0):
    s = int(r * 2); y, x = np.mgrid[:s, :s].astype(np.float32); d = np.hypot(x - r, y - r) / r
    al = (np.clip(1 - d, 0, 1) ** p * a).astype(np.uint8); im = np.zeros((s, s, 4), np.uint8); im[..., :3] = col; im[..., 3] = al
    return Image.fromarray(im, 'RGBA')

def add_light(base, img, x, y):
    """Mezcla aditiva (brillos rojos de dolor, resplandores)."""
    b = np.asarray(base, np.float32); g = np.asarray(img, np.float32)
    x0, y0 = int(x - img.width / 2), int(y - img.height / 2)
    xa, ya = max(x0, 0), max(y0, 0); xb, yb = min(x0 + img.width, base.width), min(y0 + img.height, base.height)
    if xb <= xa or yb <= ya: return base
    sub = g[ya - y0:yb - y0, xa - x0:xb - x0]; a = sub[..., 3:4] / 255
    b[ya:yb, xa:xb] = np.clip(b[ya:yb, xa:xb] + sub[..., :3] * a, 0, 255)
    return Image.fromarray(b.astype(np.uint8))
