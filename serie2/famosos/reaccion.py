"""Formato 'reacción stickman': vídeo de la historia arriba (a pantalla completa si es vertical),
panel azul con líneas en movimiento abajo que tapa los subtítulos originales, stickman (stick_frames/, en bucle)
dentro del panel y subtítulos nuevos encima.
Uso: python3 reaccion.py <carpeta> [preview t ...|render]
<carpeta>/fuente.mp4 = vídeo de la historia · <carpeta>/subs.json = [{"w": "palabra", "t0": s, "t1": s}, ...]
<carpeta>/cfg.json (opcional) = {"panel_y": 1340, "recorte": [x, y, w, h], "ss": 0, "dur": null}"""
import os, sys, json, glob, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); SER = os.path.dirname(HERE)
W, H, FPS = 1080, 1920, 30
FA = os.path.join(SER, 'fonts/poppins-800.ttf')
STK = sorted(glob.glob(os.path.join(HERE, 'stick_frames/*.png'))); STK_FPS = 24
_stk = {}

def stick(t, h):
    i = int(t * STK_FPS) % len(STK); k = (i, h)
    if k not in _stk:
        im = Image.open(STK[i]).convert('RGBA'); sc = h / im.height
        _stk[k] = im.resize((int(im.width * sc), h), Image.LANCZOS)
        if len(_stk) > 400: _stk.clear()
    return _stk[k]

class Reac:
    def __init__(s, D):
        s.D = D; s.cfg = json.load(open(os.path.join(D, 'cfg.json'))) if os.path.exists(os.path.join(D, 'cfg.json')) else {}
        s.PY = s.cfg.get('panel_y', 1340); s.PH = H - s.PY
        s.subs = json.load(open(os.path.join(D, 'subs.json'))) if os.path.exists(os.path.join(D, 'subs.json')) else []
        src = os.path.join(D, 'fuente.mp4')
        pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=width,height,codec_type', '-of', 'json', src], capture_output=True, text=True).stdout)
        v = next(x for x in pr['streams'] if x['codec_type'] == 'video'); s.sw, s.sh = v['width'], v['height']
        s.ss = s.cfg.get('ss', 0); s.dur = s.cfg.get('dur') or float(pr['format']['duration']) - s.ss
        s.NF = int(s.dur * FPS); s.src = src
        # dónde va el vídeo: vertical = pantalla completa; horizontal = arriba, ancho completo, centrado en el hueco
        if s.sh >= s.sw: s.vbox = (0, 0, W, H)
        else:
            vh = int(W * s.sh / s.sw); s.vbox = (0, max(0, (s.PY - vh) // 2), W, vh)
        s.lines = s.mklines(); s.chunks()
    def mklines(s):
        rnd = np.random.default_rng(3)
        return [(rnd.uniform(-400, W), rnd.uniform(40, 160), rnd.uniform(2, 6), rnd.uniform(.25, .7)) for _ in range(22)]
    def panel(s, t):
        g = np.zeros((s.PH, W, 3), np.float32); y = np.linspace(0, 1, s.PH)[:, None]
        g[..., 0] = 14 + 10 * y; g[..., 1] = 54 + 40 * y; g[..., 2] = 170 + 60 * y
        im = Image.fromarray(g.astype(np.uint8)).convert('RGBA'); lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for x0, sp, wd, al in s.lines:          # líneas diagonales que se desplazan
            x = (x0 + t * sp) % (W + 600) - 300
            d.line([(x, s.PH + 20), (x + s.PH * .6, -20)], fill=(120, 190, 255, int(255 * al * .6)), width=int(wd))
        for k in range(6):                       # ondas horizontales suaves
            yy = s.PH * (k + .5) / 6; pts = [(x, yy + 14 * math.sin(x / 120 + t * 2 + k)) for x in range(0, W + 20, 20)]
            d.line(pts, fill=(160, 210, 255, 50), width=3)
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))
        d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 7], fill=(255, 255, 255, 255)); d.rectangle([0, 7, W, 12], fill=(90, 160, 255, 255))
        return im
    def chunks(s):
        s.CH = []; cur = []
        for w in s.subs:
            cur.append(w); txt = ' '.join(x['w'] for x in cur)
            if len(cur) >= 4 or w['w'][-1:] in '.,?!' or len(txt) > 22: s.CH.append(cur); cur = []
        if cur: s.CH.append(cur)
    def draw_subs(s, im, t):
        c = next((c for i, c in enumerate(s.CH) if c[0]['t0'] - .05 <= t < (s.CH[i + 1][0]['t0'] - .05 if i + 1 < len(s.CH) else c[-1]['t1'] + .4)), None)
        if not c: return
        f = ImageFont.truetype(FA, 74); d = ImageDraw.Draw(im); sp = f.getlength(' ')
        x0, x1 = 400, W - 40; lines = [[]]
        for w in c:
            cand = lines[-1] + [w]
            if sum(f.getlength(x['w']) for x in cand) + sp * (len(cand) - 1) > x1 - x0 and lines[-1]: lines.append([w])
            else: lines[-1] = cand
        yc = s.PY + s.PH * .42 - (len(lines) - 1) * 44
        for li, L in enumerate(lines):
            lw = sum(f.getlength(x['w']) for x in L) + sp * (len(L) - 1); x = (x0 + x1) / 2 - lw / 2
            for w in L:
                if w['t0'] - .05 <= t:
                    cur = w['t0'] - .05 <= t < w['t1'] + .05
                    d.text((x, yc + li * 88), w['w'], font=f, fill=(255, 222, 40) if cur else (255, 255, 255), anchor='lm', stroke_width=7, stroke_fill=(0, 0, 0))
                x += f.getlength(w['w']) + sp
    def frame(s, n, fr):
        t = n / FPS; im = Image.new('RGBA', (W, H), (8, 16, 40, 255))
        im.paste(fr, (s.vbox[0], s.vbox[1]))
        im.alpha_composite(s.panel(t), (0, s.PY))
        st = stick(t, int(s.PH * 1.55)); im.alpha_composite(st.crop((0, 0, st.width, min(st.height, s.PH + 40))), (-40, s.PY - 40))
        s.draw_subs(im, t)
        return im.convert('RGB')
    def frames_src(s):
        x, y, w, h = s.vbox
        vf = f'fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}'
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(s.ss), '-t', str(s.dur), '-i', s.src, '-an', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        while True:
            b = p.stdout.read(w * h * 3)
            if len(b) < w * h * 3: break
            yield Image.frombytes('RGB', (w, h), b)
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
    D = os.path.abspath(sys.argv[1]); R = Reac(D); step = sys.argv[2] if len(sys.argv) > 2 else 'render'
    if step == 'preview':
        ts = [float(x) for x in sys.argv[3:]]
        for n, fr in enumerate(R.frames_src()):
            t = n / FPS
            for tt in ts:
                if abs(t - tt) < .5 / FPS: R.frame(n, fr).save(os.path.join(D, f'prev_{tt:05.1f}.jpg'), quality=85)
            if t > max(ts): break
    else: R.render(os.path.join(D, os.path.basename(D) + '.mp4'))
