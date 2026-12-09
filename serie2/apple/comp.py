"""Montaje final estilo referencia: tomas 3D + cabecera arriba + subtítulos a media pantalla + stickers + cortes con flash."""
import os, sys, math, json, subprocess, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import importlib.util
spec = importlib.util.spec_from_file_location('shotsmod', os.path.join(HERE, 'shots.py'))
SM = importlib.util.module_from_spec(spec); spec.loader.exec_module(SM)
FPS = 30; W, H = 1080, 1920
SHOTS = SM.bounds(); START, T, cue = SM.START, SM.T, SM.cue
TOTAL = SM.TOTAL; NF = int(round(TOTAL * FPS))
F8 = '/home/user/jose/serie2/fonts/poppins-800.ttf'; F7 = '/home/user/jose/serie2/fonts/poppins-700.ttf'
_F = {}
def font(sz, w=8):
    k = (sz, w)
    if k not in _F: _F[k] = ImageFont.truetype(F8 if w == 8 else F7, sz)
    return _F[k]
def ease_back(k):
    k = max(0., min(1., k)); c = 1.9; return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2

HEAD = ['EN 1976 VENDIÓ SU PARTE DE APPLE', 'HOY VALDRÍA 300.000 MILLONES', 'DOS CHICOS SIN DINERO', 'EL ADULTO DEL GRUPO',
        'EL PRIMER LOGO DE APPLE', '666 DÓLARES', 'UN PEDIDO DE 50 COMPUTADORAS', 'EL MIEDO A PERDERLO TODO',
        'VENDIÓ POR 800 DÓLARES', 'SU CONTRATO: 1,5 MILLONES', 'NO SE ARREPIENTE', '¿Y TÚ QUÉ HABRÍAS HECHO?']
HCOL = [(225, 30, 40), (20, 20, 24)]
STK = [(cue(0, 'ochocientos'), '$800', (60, 190, 90), (255, 255, 255), -7),
       (cue(1, 'trescientos'), '$300.000M', (255, 210, 40), (20, 20, 24), 6),
       (cue(2, 'dinero'), 'SIN UN CENTAVO', (225, 30, 40), (255, 255, 255), -6),
       (cue(3, 'adulto'), '41 AÑOS', (255, 210, 40), (20, 20, 24), 5),
       (cue(4, 'logo'), 'EL LOGO', (225, 30, 40), (255, 255, 255), -5),
       (cue(5, 'seiscientos'), '$666,66', (60, 190, 90), (255, 255, 255), 6),
       (cue(6, 'cincuenta'), 'x50', (255, 210, 40), (20, 20, 24), -6),
       (cue(6, 'préstamo'), 'PRÉSTAMO', (225, 30, 40), (255, 255, 255), 5),
       (cue(7, 'casa'), 'SU CASA', (225, 30, 40), (255, 255, 255), -6),
       (cue(8, 'ochocientos'), '$800', (60, 190, 90), (255, 255, 255), 6),
       (cue(8, 'quinientos'), '+$1.500', (60, 190, 90), (255, 255, 255), -5),
       (cue(9, 'millón'), '$1,5M', (255, 210, 40), (20, 20, 24), 6),
       (cue(10, 'arrepiente'), 'CERO DRAMA', (60, 190, 90), (255, 255, 255), -6),
       (cue(11, 'comentarios'), 'COMENTA', (225, 30, 40), (255, 255, 255), 6)]

def pill(txt, bg, fg, sz, pad=(34, 18), r=18):
    f = font(sz); tw = int(f.getlength(txt)); th = sz
    im = Image.new('RGBA', (tw + pad[0] * 2 + 20, th + pad[1] * 2 + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 14, 10 + tw + pad[0] * 2, 14 + th + pad[1] * 2], r, fill=(0, 0, 0, 110))
    d.rounded_rectangle([10, 8, 10 + tw + pad[0] * 2, 8 + th + pad[1] * 2], r, fill=bg + (255,))
    d.text((10 + pad[0] + tw / 2, 8 + pad[1] + th / 2 + 2), txt, font=f, fill=fg, anchor='mm'); return im
_HC = {}
def header(i):
    if i in _HC: return _HC[i]
    txt = HEAD[i]; f = font(64); maxw = 900; words = txt.split(); lines = ['']
    for w in words:
        t = (lines[-1] + ' ' + w).strip()
        if f.getlength(t) > maxw and lines[-1]: lines.append(w)
        else: lines[-1] = t
    lw = max(int(f.getlength(l)) for l in lines); lh = 78
    im = Image.new('RGBA', (lw + 80, lh * len(lines) + 56), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 6, lw + 80, lh * len(lines) + 50], 16, fill=(0, 0, 0, 90))
    d.rounded_rectangle([0, 0, lw + 80, lh * len(lines) + 40], 16, fill=HCOL[i % 2] + (255,))
    for k, l in enumerate(lines): d.text(((lw + 80) / 2, 20 + lh * k + lh / 2), l, font=f, fill=(255, 255, 255), anchor='mm')
    _HC[i] = im; return im

# subtítulos: trozos de 2-4 palabras
CH = []
for si, ws in enumerate(T['words']):
    cur = []
    for j, w in enumerate(ws):
        cur.append(w); last = j == len(ws) - 1; txt = ' '.join(x['w'] for x in cur)
        if last or len(cur) >= 4 or w['w'][-1:] in '.,?!' or len(txt) > 20:
            t1 = START[si] + (ws[j + 1]['t'] if not last else T['durs'][si])
            CH.append((START[si] + cur[0]['t'], t1, [(x['w'], START[si] + x['t']) for x in cur])); cur = []
def subs(img, t):
    c = next((c for c in CH if c[0] <= t < c[1]), None)
    if not c: return
    f = font(84); sp = f.getlength(' '); shown = [(w, tw) for w, tw in c[2] if tw <= t + .02]
    if not shown: return
    # cortar en 2 líneas máx. 860 px
    lines = [[]]
    for w, tw in shown:
        cand = lines[-1] + [(w, tw)]
        if sum(f.getlength(x[0]) for x in cand) + sp * (len(cand) - 1) > 860 and lines[-1]: lines.append([(w, tw)])
        else: lines[-1] = cand
    d = ImageDraw.Draw(img); y0 = int(H * .59) - (len(lines) - 1) * 50
    cur_i = max(k for k, (w, tw) in enumerate(c[2]) if tw <= t + .02); k = 0
    for li, L in enumerate(lines):
        lw = sum(f.getlength(x[0]) for x in L) + sp * (len(L) - 1); x = W / 2 - lw / 2
        for w, tw in L:
            if k <= cur_i:
                isc = k == cur_i; col = (255, 255, 255) if isc else (175, 175, 180)
                sc = 1.0
                if isc: sc = 1 + .05 * max(0, 1 - (t - tw) / .12)
                ff = font(int(84 * sc)) if sc > 1.001 else f
                d.text((x + f.getlength(w) / 2, y0 + li * 100), w, font=ff, fill=col, anchor='mm', stroke_width=9, stroke_fill=(0, 0, 0))
            x += f.getlength(w) + sp; k += 1

def frame_for(t):
    for i, (t0, t1, fn) in enumerate(SHOTS):
        if t0 <= t < t1 or i == len(SHOTS) - 1:
            d = os.path.join(HERE, 'frames', f's{i:02d}'); f = int((t - t0) * FPS)
            fs = sorted(glob.glob(d + '/*.png')); f = min(f, len(fs) - 1)
            return i, t - t0, t1 - t0, fs[f]

def main():
    out = os.path.join(HERE, 'apple_raw.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', os.path.join(HERE, 'audio_mix.m4a'), '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for n in range(NF):
        t = n / FPS; si, lt, dur, path = frame_for(t)
        im = Image.open(path).convert('RGB')
        z = 1.0
        if dur > 2.6 and lt > dur / 2: z = 1.14       # punch-in a mitad de tomas largas
        z *= 1 + .02 * lt                             # zoom lento continuo
        sw, sh = im.size; cw, ch = sw / z, sh / z
        im = im.crop(((sw - cw) / 2, (sh - ch) / 2, (sw + cw) / 2, (sh + ch) / 2)).resize((W, H), Image.LANCZOS)
        im = im.convert('RGBA')
        if lt < 2 / FPS and n > 0: im = Image.alpha_composite(im, Image.new('RGBA', (W, H), (255, 255, 255, 90 if lt < 1 / FPS else 40)))
        # cabecera del segmento
        seg = max(k for k in range(len(HEAD)) if START[k] <= t + .001); hd = header(seg); k = (t - START[seg]) / .22 if seg > 0 else 1
        s = ease_back(k)
        if s > .02:
            hh = hd.resize((max(1, int(hd.width * s)), max(1, int(hd.height * s))), Image.LANCZOS)
            im.alpha_composite(hh, (int(W / 2 - hh.width / 2), int(170 - hh.height / 2 + 30)))
        # stickers
        for ts, txt, bg, fg, rot in STK:
            if ts - .02 <= t < ts + 1.4:
                k = (t - ts) / .2; s = ease_back(k); a = 1 if t < ts + 1.25 else max(0, (ts + 1.4 - t) / .15)
                st = pill(txt, bg, fg, 70).rotate(rot, expand=True, resample=Image.BICUBIC)
                st = st.resize((max(1, int(st.width * s)), max(1, int(st.height * s))), Image.LANCZOS)
                if a < 1: st.putalpha(st.getchannel('A').point(lambda v: int(v * a)))
                im.alpha_composite(st, (int(W / 2 - st.width / 2), int(H * .75 - st.height / 2)))
        im = im.convert('RGB'); subs(im, t)
        ff.stdin.write(im.tobytes())
        if n % 150 == 0: print('frame', n, '/', NF, flush=True)
    ff.stdin.close(); ff.wait(); print('OK', out)

if __name__ == '__main__': main()
