"""Estilo de la cuenta frutivida23 con el stickman: fondo negro con cuadrícula verde azulada, tarjeta vertical grande
con el vídeo de la historia (con su audio), stickman abajo a la izquierda y globo blanco con subtítulos palabra a palabra.
Uso: python3 cuenta.py <carpeta> [preview t ...|render]
<carpeta>/fuente.mp4 · <carpeta>/subs.json = [{"w","t0","t1"}, ...] · cfg.json opcional {"ss":0,"dur":null,"tapa":[[y0,y1],...]|false}
Los subtítulos quemados del vídeo original se detectan solos y se tapan con una franja del fondo de cuadrícula."""
import os, sys, json, glob, subprocess
W, H, FPS = 1080, 1920, 30
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); SER = os.path.dirname(HERE)
import numpy as np
from PIL import ImageFilter
def fondo():                                  # fondo negro con cuadrícula verde azulada (como la referencia)
    im = Image.new('RGB', (W, H), (7, 10, 12)); g = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(g)
    for x in range(-20, W + 112, 112): d.line([(x, 0), (x + 6, H)], fill=(30, 120, 122), width=3)
    for y in range(40, H + 112, 112): d.line([(0, y), (W, y + 4)], fill=(30, 120, 122), width=3)
    a = np.clip(np.array(im, np.int16) + np.array(g, np.int16) * .55 + np.array(g.filter(ImageFilter.GaussianBlur(6)), np.int16) * .9, 0, 255).astype(np.uint8)
    return Image.fromarray(a)
CX0, CY0, CW, CH = 100, 60, 880, 1560
BUB = (255, 1140, 1130, 1304)
FA = os.path.join(SER, 'fonts/anton.ttf')
STK = sorted(glob.glob(os.path.join(HERE, 'stick_frames/*.png'))); STK_FPS = 24
STK_SC = .56; STK_POS = (-70, 934)

def detectar_subs(src, n=48):
    """Filas de la tarjeta donde hay texto quemado persistente (subtítulos/títulos del original). Devuelve [(y0,y1),...]."""
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
    vf = f'fps={n / dur:.4f},scale={CW}:{CH}:force_original_aspect_ratio=increase,crop={CW}:{CH},format=gray'
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', vf, '-f', 'rawvideo', '-'], capture_output=True).stdout
    F = np.frombuffer(b, np.uint8)[:len(b) // (CW * CH) * CW * CH].reshape(-1, CH, CW).astype(np.int16)
    sc = ((np.abs(np.diff(F[:, :, 88:-88], axis=2)) > 90) & (F[:, :, 89:-88] > 200)).mean(axis=2)
    k = np.convolve(np.median(sc, axis=0), np.ones(9) / 9, 'same'); thr = max(np.median(k) * 4, .004)
    rows = np.where(k > thr)[0]; seg = []
    for r in rows:
        if seg and r - seg[-1][1] <= 24: seg[-1][1] = r
        else: seg.append([r, r])
    return [(int(max(0, a - 18)), int(min(CH, b + 18))) for a, b in seg if b - a >= 12]

class Cuenta:
    def __init__(s, D):
        s.D = D; cfg = json.load(open(os.path.join(D, 'cfg.json'))) if os.path.exists(os.path.join(D, 'cfg.json')) else {}
        s.src = os.path.join(D, 'fuente.mp4')
        pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'json', s.src], capture_output=True, text=True).stdout)
        s.ss = cfg.get('ss', 0); s.dur = cfg.get('dur') or float(pr['format']['duration']) - s.ss; s.NF = int(s.dur * FPS)
        s.subs = json.load(open(os.path.join(D, 'subs.json'))) if os.path.exists(os.path.join(D, 'subs.json')) else []
        s.bg = fondo().convert('RGBA'); s._stk = {}; s.chunks()
        t = cfg.get('tapa'); s.tapa = [] if t is False else (t if t else detectar_subs(s.src))
        print('tapa subtítulos originales en filas de tarjeta:', s.tapa, flush=True)
        s.tiras = [(CY0 + a, s.bg.crop((CX0, CY0 + a, CX0 + CW, CY0 + b))) for a, b in s.tapa]
    def stick(s, t):
        i = int(t * STK_FPS) % len(STK)
        if i not in s._stk:
            im = Image.open(STK[i]).convert('RGBA'); s._stk[i] = im.resize((int(im.width * STK_SC), int(im.height * STK_SC)), Image.LANCZOS)
        return s._stk[i]
    def chunks(s):
        s.CH = []; cur = []
        for w in s.subs:
            cur.append(w); txt = ' '.join(x['w'] for x in cur)
            if len(cur) >= 3 or w['w'][-1:] in '.,?!' or len(txt) > 15: s.CH.append(cur); cur = []
        if cur: s.CH.append(cur)
    def bubble(s, im, t):
        d = ImageDraw.Draw(im); x0, y0, x1, y1 = BUB
        d.rounded_rectangle([x0, y0 + 10, x1, y1 + 10], 60, fill=(150, 150, 155)); d.rounded_rectangle([x0, y0, x1, y1], 60, fill=(250, 250, 250))
        c = None
        for i, ch in enumerate(s.CH):
            end = s.CH[i + 1][0]['t0'] if i + 1 < len(s.CH) else ch[-1]['t1'] + .5
            if ch[0]['t0'] - .04 <= t < end: c = ch; break
        if not c: return
        txt = ' '.join(w['w'] for w in c); f = ImageFont.truetype(FA, 92)
        while f.getlength(txt) > 740 and f.size > 50: f = ImageFont.truetype(FA, f.size - 4)
        sp = f.getlength(' '); lay = Image.new('RGBA', (900, 200), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); x = 450 - f.getlength(txt) / 2
        for w in c:
            a = min(1., max(0., (t - w['t0'] + .04) / .12))
            if a > 0:
                ld.text((x + 3, 106), w['w'], font=f, fill=(60, 60, 66, int(160 * a)), anchor='lm', stroke_width=9, stroke_fill=(60, 60, 66, int(160 * a)))
                ld.text((x, 100), w['w'], font=f, fill=(255, 255, 255, int(255 * a)), anchor='lm', stroke_width=7, stroke_fill=(52, 52, 58, int(255 * a)))
            x += f.getlength(w['w']) + sp
        lay = lay.transform(lay.size, Image.AFFINE, (1, .18, -18, 0, 1, 0), resample=Image.BICUBIC)
        im.alpha_composite(lay, (int((x0 + 1080) / 2 - 450) + 40, int((y0 + y1) / 2 - 100)))
    def frame(s, n, fr):
        t = n / FPS; im = s.bg.copy(); im.paste(fr, (CX0, CY0))
        for y, tira in s.tiras: im.paste(tira, (CX0, y))
        im.alpha_composite(s.stick(t), STK_POS); s.bubble(im, t)
        return im.convert('RGB')
    def frames_src(s):
        vf = f'fps={FPS},scale={CW}:{CH}:force_original_aspect_ratio=increase,crop={CW}:{CH}'
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(s.ss), '-t', str(s.dur), '-i', s.src, '-an', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        while True:
            b = p.stdout.read(CW * CH * 3)
            if len(b) < CW * CH * 3: break
            yield Image.frombytes('RGB', (CW, CH), b)
        p.kill()
    def render(s, out):
        ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-ss', str(s.ss), '-t', str(s.dur), '-i', s.src, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19',
                               '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for n, fr in enumerate(s.frames_src()):
            if n >= s.NF: break
            ff.stdin.write(s.frame(n, fr).tobytes())
            if n % 300 == 0: print('frame', n, '/', s.NF, flush=True)
        ff.stdin.close(); ff.wait(); print('OK', out)

if __name__ == '__main__':
    D = os.path.abspath(sys.argv[1]); C = Cuenta(D); step = sys.argv[2] if len(sys.argv) > 2 else 'render'
    if step == 'preview':
        ts = [float(x) for x in sys.argv[3:]]
        for n, fr in enumerate(C.frames_src()):
            for tt in ts:
                if abs(n / FPS - tt) < .5 / FPS: C.frame(n, fr).save(os.path.join(D, f'prev_{tt:05.1f}.jpg'), quality=85)
            if n / FPS > max(ts): break
    else: C.render(os.path.join(D, os.path.basename(D) + '.mp4'))
