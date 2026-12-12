"""Estilo 'famosos' (referencia del usuario, cuenta frutivida23): fondo negro con cuadrícula verde azulada,
tarjeta vertical grande con fotos/clips reales del famoso, abuelo narrador abajo a la izquierda que mueve la boca
y globo blanco con subtítulos palabra a palabra.
Uso:  python3 motor.py <carpeta> [media|voz|render|todo|preview t1 t2 ...]
spec.json: { "narracion": [...], "escenas": [ {"seg":0, "files":["File:a.jpg","File:b.jpg"]}, ... ],
             "caption": "...", "hashtags": "..." }   (los files de una frase se reparten a partes iguales)"""
import os, sys, json, subprocess, wave, re, glob, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); SER = os.path.dirname(HERE)
sys.path.insert(0, HERE); import commons, personajes
sys.path.insert(0, os.path.join(SER, 'noticias'))
import motor as N                                   # reutiliza descarga de Commons y pipeline de voz
CACHE = os.path.join(HERE, 'cache'); os.makedirs(CACHE, exist_ok=True); N.CACHE = CACHE
FPS = 30; W, H = 1080, 1920
CX0, CY0, CW, CH = 100, 60, 880, 1560                # tarjeta central
BUB = (255, 1196, 1130, 1360)                        # globo (sale por la derecha)
FA = os.path.join(SER, 'fonts/anton.ttf'); F7 = os.path.join(SER, 'fonts/poppins-700.ttf')
N.VOICE = os.environ.get('VOICE', '6af8a8e604ba467b9af5c23f83b9cbdc'); N.SPEED = os.environ.get('SPEED', '1.1')
_F = {}
def ease_(k): k = max(0., min(1., k)); return k * k * (3 - 2 * k)
def font(p, sz):
    if (p, sz) not in _F: _F[(p, sz)] = ImageFont.truetype(p, sz)
    return _F[(p, sz)]

def fondo():
    im = Image.new('RGB', (W, H), (7, 10, 12)); g = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(g)
    step = 112; col = (30, 120, 122)
    for x in range(-20, W + step, step): d.line([(x, 0), (x + 6, H)], fill=col, width=3)
    for y in range(40, H + step, step): d.line([(0, y), (W, y + 4)], fill=col, width=3)
    glow = g.filter(ImageFilter.GaussianBlur(6))
    a = np.clip(np.array(im, np.int16) + np.array(g, np.int16) * .55 + np.array(glow, np.int16) * .9, 0, 255).astype(np.uint8)
    return Image.fromarray(a)

def all_titles(spec): return list(dict.fromkeys((f, None) for e in spec['escenas'] for f in e['files']))

class Story(N.Story):
    def __init__(s, D):
        s.D = D; s.spec = N.SPEC(D); s.T = json.load(open(os.path.join(D, 'audio/timing.json')))
        s.START = [0.0]
        for d in s.T['durs']: s.START.append(s.START[-1] + d)
        s.TOTAL = s.START[-1] + .3; s.NF = int(round(s.TOTAL * FPS)); s.C = N.creds()
        s.env = s.envelope(); s._img = {}; s.bg = fondo().convert('RGBA')
        # tomas: cada frase reparte sus fotos a partes iguales (corte cada ~2-3 s)
        sh = []
        for e in sorted(s.spec['escenas'], key=lambda e: e['seg']):
            a, b = s.START[e['seg']], s.START[e['seg'] + 1]; n = len(e['files'])
            for i, f in enumerate(e['files']): sh.append((a + (b - a) * i / n, f))
        sh[0] = (0.0, sh[0][1]); s.shots_ = [(t0, sh[i + 1][0] if i + 1 < len(sh) else s.TOTAL, f) for i, (t0, f) in enumerate(sh)]
        s.mkchunks()
        nar = s.spec.get('narrador', os.environ.get('NARRADOR', 'barba')); s.spr = {(b, o): personajes.sprite(nar, b, o) for b in range(3) for o in range(2)}
    def mkchunks(s):
        s.CH = []
        for si, ws in enumerate(s.T['words']):
            cur = []
            for j, w in enumerate(ws):
                cur.append(w); last = j == len(ws) - 1; txt = ' '.join(x['w'] for x in cur)
                if last or len(cur) >= 3 or w['w'][-1:] in '.,?!' or len(txt) > 15:
                    t1 = s.START[si] + (ws[j + 1]['t'] if not last else s.T['durs'][si])
                    s.CH.append((s.START[si] + cur[0]['t'], t1, [(x['w'], s.START[si] + x['t']) for x in cur])); cur = []
    def level(s, t):
        i = int(t * 16000); seg = s.env[max(0, i - 400): i + 400]
        return float(np.abs(seg.astype(np.float32)).mean()) / 32768 if len(seg) else 0.
    def bubble(s, im, t):
        d = ImageDraw.Draw(im); x0, y0, x1, y1 = BUB
        d.rounded_rectangle([x0, y0 + 10, x1, y1 + 10], 60, fill=(150, 150, 155))
        d.rounded_rectangle([x0, y0, x1, y1], 60, fill=(250, 250, 250))
        c = next((c for c in s.CH if c[0] <= t < c[1]), None)
        if not c: return
        f = font(FA, 92); words = [(w.upper() if False else w, tw) for w, tw in c[2]]
        txt = ' '.join(w for w, _ in words); sp = f.getlength(' ')
        while f.getlength(txt) > 760 and f.size > 50: f = font(FA, f.size - 4); sp = f.getlength(' ')
        lay = Image.new('RGBA', (900, 200), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        x = 450 - f.getlength(txt) / 2
        for w, tw in words:
            a = min(1., max(0., (t - tw + .04) / .12))
            if a > 0:
                ld.text((x + 3, 106), w, font=f, fill=(60, 60, 66, int(160 * a)), anchor='lm', stroke_width=9, stroke_fill=(60, 60, 66, int(160 * a)))
                ld.text((x, 100), w, font=f, fill=(255, 255, 255, int(255 * a)), anchor='lm', stroke_width=7, stroke_fill=(52, 52, 58, int(255 * a)))
            x += f.getlength(w) + sp
        lay = lay.transform(lay.size, Image.AFFINE, (1, .18, -18, 0, 1, 0), resample=Image.BICUBIC)   # cursiva
        im.alpha_composite(lay, (int((x0 + 1080) / 2 - 450), int((y0 + y1) / 2 - 100)))
    def frame(s, n):
        t = n / FPS; im = s.bg.copy()
        i = max(k for k in range(len(s.shots_)) if s.shots_[k][0] <= t + 1e-6); t0, t1, f = s.shots_[i]
        ph = s.kb(f, (CW, CH), t - t0, t1 - t0, i % 2).convert('RGBA')
        if t - t0 < 2 / FPS and n > 0: ph = Image.alpha_composite(ph, Image.new('RGBA', ph.size, (255, 255, 255, 90 if t - t0 < 1 / FPS else 35)))
        im.alpha_composite(ph, (CX0, CY0))
        cr = s.credit(f); im.alpha_composite(cr, (CX0 + CW - cr.width - 8, CY0 + 8))
        # abuelo: boca según el volumen de la voz, parpadeo, leve balanceo
        lv = s.level(t); boca = 2 if lv > .06 else (1 if lv > .02 else 0)
        ojos = 1 if (t % 3.7) < .12 else 0; dy = int(4 * np.sin(t * 7)) if lv > .02 else 0
        im.alpha_composite(s.spr[(boca, ojos)], (-40, 960 + dy))
        s.bubble(im, t)
        return im.convert('RGB')
    def kb(s, title, box, lt, dur, flip):
        im, fx, fy = s.photo(title, box); bw, bh = box
        k = ease_(lt / max(dur, .1)); z = (1.0 + .08 * k) if not flip else (1.08 - .08 * k)
        if im.width / im.height > .85:            # foto horizontal: encajada a lo ancho sobre fondo desenfocado
            key = ('bg', title, box)
            if key not in s._img:
                sc = max(bw / im.width, bh / im.height); b = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1)).filter(ImageFilter.GaussianBlur(28))
                b = b.crop(((b.width - bw) // 2, (b.height - bh) // 2, (b.width - bw) // 2 + bw, (b.height - bh) // 2 + bh))
                s._img[key] = Image.eval(b, lambda v: int(v * .7))
            out = s._img[key].copy(); fw = int(bw * z); fh = int(im.height * fw / im.width)
            if fh > bh * .8: fh = int(bh * .8); fw = int(im.width * fh / im.height)
            ph = im.resize((fw, fh), Image.BILINEAR); out.paste(ph, ((bw - fw) // 2, (bh - fh) // 2)); return out
        iw, ih = im.size; vw, vh = iw / 1.02 / z, ih / 1.02 / z; r = bw / bh
        if vw / vh > r: vw = vh * r
        else: vh = vw / r
        cx = iw * (.5 + (fx - .5) * .6); cy = ih * fy + vh * .12
        x = min(max(cx - vw / 2, 0), iw - vw); y = min(max(cy - vh / 2, 0), ih - vh)
        return im.crop((int(x), int(y), int(x + vw), int(y + vh))).resize(box, Image.BILINEAR)
    def credit(s, title):
        c = s.C.get(title, {}); a = re.sub(r'[^\x20-\x7e -ɏ]', '', c.get('autor', '')).strip(' :;,-') or 'Wikimedia'; a = a if len(a) < 30 else a[:28] + '…'
        t = f'{a} · {c.get("lic", "")} · Wikimedia Commons'; fo = font(F7, 17); tw = int(fo.getlength(t))
        im = Image.new('RGBA', (tw + 14, 26), (0, 0, 0, 120)); ImageDraw.Draw(im).text((7, 13), t, font=fo, fill=(235, 235, 235), anchor='lm'); return im

if __name__ == '__main__':
    D = os.path.abspath(sys.argv[1]); step = sys.argv[2] if len(sys.argv) > 2 else 'todo'; name = os.path.basename(D)
    out = os.path.join(D, name + '.mp4')
    if step in ('media', 'todo'):
        bad = N.get_media(all_titles(N.SPEC(D)))
        if bad: print('FALTAN', bad); sys.exit(2)
    if step in ('voz', 'todo'): N.voz(D)
    if step == 'preview':
        S = Story(D)
        for t in sys.argv[3:]: S.frame(int(float(t) * FPS)).save(os.path.join(D, f'prev_{float(t):05.1f}.jpg'), quality=85)
    if step in ('render', 'todo'): Story(D).render(out); N.check(out)
