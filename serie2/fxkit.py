"""Utilidades de composición compartidas (texto Poppins, sprites, brillos, etiquetas)."""
import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import render as R
import r3d
SS = R.S
WHT = (255, 255, 255)
def c01(v): return max(0.0, min(1.0, v))
def ez(k): k = c01(k); return k * k * (3 - 2 * k)
def eback(k):
    k = c01(k); c = 1.7; return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2

# ---------------- utilidades de dibujo ----------------
_FT = {}
def pf(sz, w=800):
    k = (int(sz), w)
    if k not in _FT: _FT[k] = ImageFont.truetype(f'/home/user/jose/serie2/fonts/poppins-latin-{w}-normal.woff', max(int(sz), 4))
    return _FT[k]
def ptext(cv, x, y, t, sz, col=WHT, a=255, w=800, shadow=True, glow=None):
    f = pf(sz * SS, w); X, Y = x * SS, y * SS
    if glow: lightdot(cv, x, y, sz * len(t) * .36, glow, .55 * a / 255)
    if shadow:
        lay = Image.new('RGBA', cv.im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text((X, Y + 4 * SS), t, font=f, fill=(0, 0, 20, int(150 * a / 255)), anchor='mm')
        bb = lay.getbbox()
        if bb:
            pad = 30; box = (max(bb[0] - pad, 0), max(bb[1] - pad, 0), min(bb[2] + pad, lay.width), min(bb[3] + pad, lay.height))
            sub = lay.crop(box).filter(ImageFilter.GaussianBlur(6)); cv.im.paste(sub, box[:2], sub)
    cv.d = ImageDraw.Draw(cv.im, 'RGBA'); cv.d.text((X, Y), t, font=f, fill=tuple(col[:3]) + (int(a),), anchor='mm')
def kin(cv, x, y, t, sz, col, a, t0=0.0, glow=None):
    if a < t0: return
    k = c01((a - t0) / .24); sc = 1 + (1 - k) ** 2 * .7
    ptext(cv, x + (1 - k) * 8 * math.sin(a * 70), y, t, sz * sc, col, int(255 * c01(k * 1.6)), glow=glow)
def put(cv, img, x, y, sc=1.0, alpha=1.0, rot=0.0):
    if sc <= 0.01 or alpha <= 0.01: return
    im = img
    if abs(sc - 1) > .003: im = im.resize((max(int(im.width * sc), 1), max(int(im.height * sc), 1)), Image.BICUBIC)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < .999: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
    cv.im.paste(im, (int(x * SS - im.width / 2), int(y * SS - im.height / 2)), im); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
_GL = {}
def lightdot(cv, x, y, r, col, k=1.0):
    """Resplandor aditivo (brillo rojo de dolor, luces)."""
    if r < 2 or k <= 0.01: return
    key = (int(r), tuple(col))
    if key not in _GL: _GL[key] = r3d.glow(int(r * SS), col, 255, 2.2)
    g = _GL[key]
    if k < .999: g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * k)))
    cv.im = r3d.add_light(cv.im, g, x * SS, y * SS); cv.d = ImageDraw.Draw(cv.im, 'RGBA')
def chip(cv, x, y, t, col=WHT, a=1.0, sz=24):
    if a <= .01: return
    f = pf(sz * SS, 700); tw = cv.d.textlength(t, font=f) / SS; w, h = tw + 46, sz + 26
    sc = .6 + .4 * eback(a)
    lay = Image.new('RGBA', (int((w + 20) * SS), int((h + 20) * SS)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([10 * SS, 10 * SS, (w + 10) * SS, (h + 10) * SS], radius=h / 2 * SS, fill=(12, 22, 60, 200), outline=tuple(col[:3]) + (230,), width=int(2.5 * SS))
    d.text(((w + 20) / 2 * SS, (h + 20) / 2 * SS), t, font=f, fill=tuple(col[:3]) + (255,), anchor='mm')
    put(cv, lay, x, y, sc, c01(a * 2))
