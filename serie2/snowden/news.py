"""CurioShock Noticias: fotos reales (Wikimedia Commons) arriba + presentador animado abajo + rótulos de noticiero."""
import os, sys, json, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import anchor
FPS = 30; W, H = 1080, 1920; PH = 1080          # alto del panel de foto
T = json.load(open(os.path.join(HERE, 'audio/timing.json')))
START = [0.0]
for d in T['durs']: START.append(START[-1] + d)
TOTAL = START[-1] + .35; NF = int(round(TOTAL * FPS))
def cue(seg, word, k=0):
    ws = [w for w in T['words'][seg] if w['w'].lower().strip('.,¿?¡!') == word.lower()]
    return START[seg] + ws[k]['t']
S = lambda i: START[i]
F8 = '/home/user/jose/serie2/fonts/poppins-800.ttf'; F7 = '/home/user/jose/serie2/fonts/poppins-700.ttf'
_F = {}
def font(sz, w=8):
    if (sz, w) not in _F: _F[(sz, w)] = ImageFont.truetype(F8 if w == 8 else F7, sz)
    return _F[(sz, w)]
def ease_back(k):
    k = max(0., min(1., k)); c = 1.9; return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2
def ease(k): k = max(0., min(1., k)); return k * k * (3 - 2 * k)

SEQ = [(0.0, 0), (cue(0, 'espiaba'), 6), (cue(0, 'hoy'), 21),
       (S(1), 2), (cue(1, 'historia'), 24),
       (S(2), 3), (cue(2, 'agencia'), 4),
       (S(3), 5), (cue(3, 'registros'), 7),
       (S(4), 6), (cue(4, 'Hong'), 8),
       (S(5), 9), (cue(5, 'Greenwald'), 10), (cue(5, 'Poitras'), 11),
       (S(6), 12), (cue(6, 'escándalo'), 17),
       (S(7), 15), (cue(7, 'Merkel'), 14),
       (S(8), 16), (cue(8, 'canceló'), 0),
       (S(9), 18), (cue(9, 'atrapado'), 19),
       (S(10), 21), (cue(10, 'Putin'), 20),
       (S(11), 23), (cue(11, 'traidor'), 4),
       (S(12), 22), (cue(12, 'Héroe'), 2)]
SHOTS = [(SEQ[i][0], SEQ[i + 1][0] if i + 1 < len(SEQ) else TOTAL, SEQ[i][1]) for i in range(len(SEQ))]
HEAD = ['EL HOMBRE QUE EXPUSO A EE. UU.', 'EDWARD SNOWDEN', 'TRABAJABA PARA LA NSA', 'ESPIONAJE MASIVO', 'HUYÓ A HONG KONG',
        'LA ENTREGA SECRETA', 'EL ESCÁNDALO ESTALLA', 'ESPIARON A MERKEL', 'ACUSADO DE ESPIONAJE', 'ATRAPADO EN MOSCÚ',
        'AHORA ES CIUDADANO RUSO', '¿HÉROE O TRAIDOR?', '¿TÚ QUÉ OPINAS?']
RED = (215, 25, 40); YEL = (255, 205, 30); DK = (16, 18, 26)
STK = [(cue(0, 'millones'), 'MILLONES ESPIADOS', RED, (255, 255, 255), -6),
       (cue(2, 'NSA'), 'NSA', DK, (255, 255, 255), 5),
       (cue(3, 'llamadas'), 'TUS LLAMADAS', YEL, DK, -5),
       (cue(4, '2013'), 'MAYO 2013', YEL, DK, 6),
       (cue(6, 'Guardian'), '5 JUNIO 2013', YEL, DK, -5),
       (cue(7, 'espiado'), 'ESPIADA', RED, (255, 255, 255), 6),
       (cue(8, 'pasaporte'), 'PASAPORTE CANCELADO', RED, (255, 255, 255), -5),
       (cue(9, 'cuarenta'), '39 DÍAS', YEL, DK, 6),
       (cue(10, '2022'), 'CIUDADANO RUSO', RED, (255, 255, 255), -5),
       (cue(12, 'comentarios'), 'COMENTA', RED, (255, 255, 255), 6)]
TICK = '  ÚLTIMA HORA  •  Edward Snowden reveló en 2013 el espionaje masivo de la NSA  •  Vive en Rusia desde hace más de una década  •  ¿Héroe o traidor? Deja tu opinión  •'
CRED = json.load(open(os.path.join(HERE, 'creditos.json')))

# ---------- fotos + foco en caras ----------
try:
    import cv2; CASC = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
except Exception: cv2 = None
_IM = {}
def photo(i):
    if i in _IM: return _IM[i]
    im = Image.open(os.path.join(HERE, f'fotos/f{i:02d}.jpg')).convert('RGB')
    fx, fy = .5, .4
    if cv2 is not None:
        g = np.array(im.convert('L')); fs = CASC.detectMultiScale(g, 1.1, 6, minSize=(max(24, im.width // 25),) * 2)
        if len(fs):
            x, y, w, h = max(fs, key=lambda r: r[2] * r[3]); fx, fy = (x + w / 2) / im.width, (y + h / 2) / im.height
    # escalar para cubrir el panel con margen de zoom
    sc = max(W * 1.3 / im.width, PH * 1.3 / im.height); im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.08)).enhance(1.05)
    _IM[i] = (im, fx, fy); return _IM[i]
def panel(i, lt, dur, si):
    im, fx, fy = photo(i); iw, ih = im.size
    z0, z1 = (1.0, 1.18) if si % 2 == 0 else (1.18, 1.02)
    z = z0 + (z1 - z0) * ease(lt / max(dur, .1))
    cw, ch = iw / 1.3 / z * (W / (iw / 1.3)) , 0
    # ventana en coords de la imagen escalada: base = tamaño que cubre el panel
    base = max(W / iw, PH / ih) * 1.3 / 1.3
    vw, vh = W / (base * 1.3) * 1.3 / z, PH / (base * 1.3) * 1.3 / z
    vw, vh = min(vw, iw), min(vh, ih)
    k = ease(lt / max(dur, .1)) * .35 + .4
    cx = iw * (.5 + (fx - .5) * k); cy = ih * (.5 + (fy - .5) * k) + vh * .08 * (fy < .6)
    x = min(max(cx - vw / 2, 0), iw - vw); y = min(max(cy - vh / 2, 0), ih - vh)
    return im.crop((int(x), int(y), int(x + vw), int(y + vh))).resize((W, PH), Image.BILINEAR)

# ---------- estudio ----------
def studio():
    im = Image.new('RGB', (W, H - PH), 0); a = np.zeros((H - PH, W, 3), np.float32)
    yy = np.linspace(0, 1, H - PH)[:, None]; xx = np.linspace(-1, 1, W)[None, :]
    c1 = np.array([18, 34, 78]); c2 = np.array([6, 10, 24])
    a[:] = (c1 * (1 - yy[..., None]) + c2 * yy[..., None]) * (1 - .35 * xx[..., None] ** 2)
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, 'RGBA')
    # pantallas del fondo
    for x0 in (60, 760):
        d.rounded_rectangle([x0, 150, x0 + 260, 390], 14, fill=(30, 70, 150, 120), outline=(90, 150, 255, 160), width=3)
        for k in range(6): d.line([x0 + 20, 190 + k * 32, x0 + 240 - (k * 37) % 90, 190 + k * 32], fill=(140, 190, 255, 90), width=6)
    # globo
    gx, gy, r = W // 2, 330, 250
    for k in range(-3, 4): d.ellipse([gx - r * abs(math.cos(k * .45)), gy - r, gx + r * abs(math.cos(k * .45)), gy + r], outline=(80, 140, 255, 60), width=2)
    for k in range(-3, 4): yv = gy + k * r / 3.6; hw = math.sqrt(max(r * r - (yv - gy) ** 2, 0)); d.line([gx - hw, yv, gx + hw, yv], fill=(80, 140, 255, 60), width=2)
    # luces
    for k in range(9): d.line([k * 135, 40, k * 135 + 60, 40], fill=(255, 255, 255, 40), width=4)
    return im.convert('RGBA')
def desk():
    d0 = Image.new('RGBA', (W, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(d0)
    d.polygon([0, 40, W, 40, W, 330, 0, 330], fill=(12, 14, 22, 255))
    d.polygon([60, 0, W - 60, 0, W, 40, 0, 40], fill=(48, 56, 82, 255))
    d.rectangle([0, 40, W, 52], fill=RED + (255,))
    t = 'CURIOSHOCK NOTICIAS'; d.text((W / 2, 112), t, font=font(58), fill=(255, 255, 255), anchor='mm')
    d.rectangle([W / 2 - 120, 152, W / 2 + 120, 158], fill=RED + (255,))
    return d0
STUDIO = studio(); DESK = desk()

# ---------- envolvente de voz ----------
def envelope():
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(HERE, 'audio_mix.m4a'), '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; hop = 16000 // FPS
    e = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2) + 1e-9) for i in range(len(a) // hop + 1)])
    e = np.clip((20 * np.log10(e + 1e-9) + 42) / 26, 0, 1); return e
ENV = envelope()

# ---------- rótulos ----------
def pill(txt, bg, fg, sz, pad=(30, 16), r=14):
    f = font(sz); tw = int(f.getlength(txt)); th = sz
    im = Image.new('RGBA', (tw + pad[0] * 2 + 20, th + pad[1] * 2 + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 14, 10 + tw + pad[0] * 2, 14 + th + pad[1] * 2], r, fill=(0, 0, 0, 110))
    d.rounded_rectangle([10, 8, 10 + tw + pad[0] * 2, 8 + th + pad[1] * 2], r, fill=bg + (255,))
    d.text((10 + pad[0] + tw / 2, 8 + pad[1] + th / 2 + 2), txt, font=f, fill=fg, anchor='mm'); return im
_LT = {}
def lower_third(i):
    if i in _LT: return _LT[i]
    f = font(56); txt = HEAD[i]; tw = int(f.getlength(txt)); w = min(W - 40, tw + 70 + 230)
    im = Image.new('RGBA', (W, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([20, 50, 20 + w, 140], fill=(255, 255, 255, 255))
    d.rectangle([20, 50, 230, 140], fill=RED + (255,)); d.text((125, 95), 'NOTICIAS', font=font(36), fill=(255, 255, 255), anchor='mm')
    sz = 56
    while font(sz).getlength(txt) > w - 250: sz -= 2
    d.text((250, 95), txt, font=font(sz), fill=DK, anchor='lm')
    d.rectangle([20, 22, 300, 52], fill=DK + (255,)); d.text((36, 37), 'ÚLTIMA HORA', font=font(24), fill=YEL, anchor='lm')
    _LT[i] = im; return im
def credit_img(i):
    c = CRED.get(f'{i:02d}', {}); a = c.get('autor', '').replace('\n', ' ')
    a = a if len(a) < 38 else a[:36] + '…'
    t = f'Foto: {a} · {c.get("lic", "")} · Wikimedia Commons'
    f = font(20, 7); tw = int(f.getlength(t)); im = Image.new('RGBA', (tw + 20, 32), (0, 0, 0, 120)); ImageDraw.Draw(im).text((10, 16), t, font=f, fill=(235, 235, 235), anchor='lm'); return im
_CR = {}

# ---------- subtítulos ----------
CH = []
for si, ws in enumerate(T['words']):
    cur = []
    for j, w in enumerate(ws):
        cur.append(w); last = j == len(ws) - 1; txt = ' '.join(x['w'] for x in cur)
        if last or len(cur) >= 4 or w['w'][-1:] in '.,?!' or len(txt) > 20:
            t1 = START[si] + (ws[j + 1]['t'] if not last else T['durs'][si])
            CH.append((START[si] + cur[0]['t'], t1, [(x['w'], START[si] + x['t']) for x in cur])); cur = []
def subs(img, t, yc):
    c = next((c for c in CH if c[0] <= t < c[1]), None)
    if not c: return
    f = font(80); sp = f.getlength(' '); shown = [(w, tw) for w, tw in c[2] if tw <= t + .02]
    if not shown: return
    lines = [[]]
    for w, tw in shown:
        cand = lines[-1] + [(w, tw)]
        if sum(f.getlength(x[0]) for x in cand) + sp * (len(cand) - 1) > 900 and lines[-1]: lines.append([(w, tw)])
        else: lines[-1] = cand
    d = ImageDraw.Draw(img); y0 = yc - (len(lines) - 1) * 48; cur_i = len(shown) - 1; k = 0
    for li, L in enumerate(lines):
        lw = sum(f.getlength(x[0]) for x in L) + sp * (len(L) - 1); x = W / 2 - lw / 2
        for w, tw in L:
            col = YEL if k == cur_i else (255, 255, 255)
            d.text((x + f.getlength(w) / 2, y0 + li * 96), w, font=f, fill=col, anchor='mm', stroke_width=9, stroke_fill=(0, 0, 0))
            x += f.getlength(w) + sp; k += 1

def render(t, n):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    si = max(k for k in range(len(SHOTS)) if SHOTS[k][0] <= t + 1e-6); t0, t1, fi = SHOTS[si]
    ph = panel(fi, t - t0, t1 - t0, si).convert('RGBA')
    if t - t0 < 2 / FPS and n > 0: ph = Image.alpha_composite(ph, Image.new('RGBA', ph.size, (255, 255, 255, 110 if t - t0 < 1 / FPS else 45)))
    im.alpha_composite(ph, (0, 0))
    # viñeta inferior de la foto
    im.alpha_composite(GRAD, (0, PH - GRAD.height))
    # crédito
    if fi not in _CR: _CR[fi] = credit_img(fi)
    cr = _CR[fi]; im.alpha_composite(cr, (W - cr.width - 14, 120))
    # logo arriba
    im.alpha_composite(LOGO, (30, 40))
    # estudio
    im.alpha_composite(STUDIO, (0, PH))
    e = ENV[min(n, len(ENV) - 1)]; e2 = ENV[min(n + 1, len(ENV) - 1)]; o = max(e, e2 * .6)
    blink = (n % 97) in (0, 1, 2) or (n % 173) in (0, 1)
    a = anchor.frame(o, blink, tilt=2.2 * math.sin(t * 1.3) + 1.5 * o * math.sin(t * 7), bob=6 * o)
    im.alpha_composite(a, (W // 2 - a.width // 2, PH + 60))
    im.alpha_composite(DESK, (0, H - 330 - 0))
    # lower third
    seg = max(k for k in range(len(HEAD)) if START[k] <= t + 1e-3); lt = lower_third(seg)
    k = 1 if seg == 0 else ease((t - START[seg]) / .3)
    im.alpha_composite(lt, (int(-W * (1 - k)), PH - 110))
    # ticker
    d = ImageDraw.Draw(im); ty = H - 330 + 175
    d.rectangle([0, ty, W, ty + 56], fill=(255, 255, 255, 255)); fT = font(30, 7)
    tl = fT.getlength(TICK); off = (t * 140) % tl
    for rep in range(3): d.text((210 - off + rep * tl, ty + 28), TICK, font=fT, fill=DK, anchor='lm')
    d.rectangle([0, ty, 200, ty + 56], fill=RED + (255,)); d.text((100, ty + 28), 'EN DIRECTO' if False else 'ÚLTIMA HORA', font=font(26), fill=(255, 255, 255), anchor='mm')
    # stickers
    for ts, txt, bg, fg, rot in STK:
        if ts - .02 <= t < ts + 1.4:
            k = (t - ts) / .2; s = ease_back(k); al = 1 if t < ts + 1.25 else max(0, (ts + 1.4 - t) / .15)
            st = pill(txt, bg, fg, 66).rotate(rot, expand=True, resample=Image.BICUBIC)
            st = st.resize((max(1, int(st.width * s)), max(1, int(st.height * s))), Image.LANCZOS)
            if al < 1: st.putalpha(st.getchannel('A').point(lambda v: int(v * al)))
            im.alpha_composite(st, (int(W / 2 - st.width / 2), int(560 - st.height / 2)))
    im = im.convert('RGB'); subs(im, t, 800)
    return im
GRAD = Image.new('RGBA', (W, 260), 0)
_g = np.zeros((260, W, 4), np.uint8); _g[..., 3] = (np.linspace(0, 170, 260)[:, None]).astype(np.uint8); GRAD = Image.fromarray(_g, 'RGBA')
def logo():
    f = font(30); t = 'CURIOSHOCK'; tw = int(f.getlength(t)); im = Image.new('RGBA', (tw + 120, 56), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, tw + 110, 54], 10, fill=DK + (225,)); d.ellipse([16, 17, 36, 37], fill=RED + (255,))
    d.text((50, 27), t, font=f, fill=(255, 255, 255), anchor='lm'); return im
LOGO = logo()

def main(out='snowden_raw.mp4', only=None):
    if only is not None:
        for t in only: render(t, int(t * FPS)).save(f'/tmp/claude-0/s/975350103828/scratchpad/nw_{t:05.1f}.jpg', quality=88)
        return
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', os.path.join(HERE, 'audio_mix.m4a'), '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', os.path.join(HERE, out)], stdin=subprocess.PIPE)
    for n in range(NF):
        try: ff.stdin.write(render(n / FPS, n).tobytes())
        except BrokenPipeError: break
        if n % 150 == 0: print('frame', n, '/', NF, flush=True)
    try: ff.stdin.close()
    except BrokenPipeError: pass
    ff.wait(); os.replace(os.path.join(HERE, out), os.path.join(HERE, 'snowden.mp4')); print('OK snowden.mp4')
if __name__ == '__main__':
    if len(sys.argv) > 1: main(only=[float(x) for x in sys.argv[1:]])
    else: main()
