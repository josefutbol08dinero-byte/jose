"""CurioShock Noticias — formato 'título arriba + vídeo de lo que pasa al centro + fotos abajo'.
Uso:  python3 motor.py <carpeta_noticia> [media|voz|render|todo|preview t1 t2 ...]
La carpeta tiene spec.json:
{ "titulo": "NETANYAHU [PIERDE] EL PODER",            # [palabra] = amarillo
  "etiqueta": "ISRAEL",                                # pastilla roja de arriba
  "narracion": ["frase 1", "frase 2", ...],
  "centro": [ {"seg":0, "word":null, "file":"File:x.webm", "ss":12}, {"seg":1, "word":"votos", "file":"File:y.jpg"} ],
  "abajo":  [ {"seg":0, "files":["File:a.jpg","File:b.jpg"], "labels":["NETANYAHU","EISENKOT"]} ],
  "stickers": [ {"seg":2, "word":"58", "text":"58 A 50"} ] }
"""
import os, sys, json, math, subprocess, wave, re, time, glob, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); SER = os.path.dirname(HERE)
sys.path.insert(0, HERE); import commons
CACHE = os.path.join(HERE, 'cache'); os.makedirs(CACHE, exist_ok=True)
FPS = 30; W, H = 1080, 1920
TOP_H = 430; MID_Y, MID_H = 430, 650; BOT_Y, BOT_H = 1100, 500
F8 = os.path.join(SER, 'fonts/poppins-800.ttf'); F7 = os.path.join(SER, 'fonts/poppins-700.ttf')
RED = (220, 24, 38); YEL = (255, 208, 32); DK = (10, 12, 18); WH = (255, 255, 255)
VOICE = os.environ.get('VOICE', '05100dcc9dfd4af49ea96dc5affbe5b1'); SPEED = os.environ.get('SPEED', '1.08')
_F = {}
def font(sz, w=8):
    if (sz, w) not in _F: _F[(sz, w)] = ImageFont.truetype(F8 if w == 8 else F7, sz)
    return _F[(sz, w)]
def ease(k): k = max(0., min(1., k)); return k * k * (3 - 2 * k)
def ease_back(k):
    k = max(0., min(1., k)); c = 1.9; return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2
def slug(title): return re.sub(r'[^A-Za-z0-9]+', '_', title.replace('File:', ''))[:80]

# ---------------- media ----------------
def is_video(title): return title.lower().endswith(('.webm', '.ogv', '.mpg', '.mpeg'))
def cache_path(title, ss=None):
    if is_video(title): return os.path.join(CACHE, slug(title) + f'_{int(ss or 0)}.mp4')
    return os.path.join(CACHE, slug(title) + '.jpg')
def creds():
    p = os.path.join(CACHE, 'creditos.json'); return json.load(open(p)) if os.path.exists(p) else {}
def ok_file(p):
    if not os.path.exists(p) or os.path.getsize(p) < 5000: return False
    h = open(p, 'rb').read(8); return h[:2] == b'\xff\xd8' or h[:4] == b'\x1a\x45\xdf\xa3' or h[:2] == b'\x89P' or h[4:8] == b'ftyp'
def get_media(items):
    C = creds(); bad = []
    for t, ss in items:
        p = cache_path(t, ss)
        if ok_file(p) and t in C: continue
        full = os.path.join(CACHE, slug(t) + '.webm')
        try:
            if is_video(t) and os.path.exists(full):
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss or 0), '-i', full, '-t', '14', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', p])
                c, lic, art = '200', C.get(t, {}).get('lic', ''), C.get(t, {}).get('autor', '')
                if not lic: _, _, lic, art = commons.info(t)
            elif is_video(t): c, lic, art = commons.fetch_clip(t, ss or 0, 14, p)
            else: c, lic, art = commons.fetch(t, p)
        except Exception as e: c, lic, art = str(e), '', ''
        if ok_file(p):
            C[t] = {'lic': lic, 'autor': re.sub(r'\s+', ' ', art)[:60]}; json.dump(C, open(os.path.join(CACHE, 'creditos.json'), 'w'), ensure_ascii=False, indent=1)
            print('ok', t, lic, flush=True)
        else:
            bad.append(t); print('FALLO', t, c, flush=True)
        time.sleep(2)
    return bad
def all_titles(spec):
    ts = [(c['file'], c.get('ss', 0) if is_video(c['file']) else None) for c in spec['centro']] + [(f, None) for a in spec['abajo'] for f in a['files']]
    return list(dict.fromkeys(ts))

# ---------------- voz ----------------
def voz(D):
    os.makedirs(os.path.join(D, 'fish'), exist_ok=True); os.makedirs(os.path.join(D, 'audio'), exist_ok=True)
    json.dump(SPEC(D)['narracion'], open(os.path.join(D, 'narracion.json'), 'w'), ensure_ascii=False)
    env = dict(os.environ, VOICE=VOICE, SPEED=SPEED)
    subprocess.run(['python3', os.path.join(SER, 'fish_voice_fast.py')], cwd=D, env=env, check=True)
    # quitar pausas internas > 0,2 s (voz continua)
    for p in sorted(glob.glob(os.path.join(D, 'fish/seg_*.wav'))):
        o = subprocess.run(['ffmpeg', '-i', p, '-af', 'silencedetect=n=-40dB:d=0.2', '-f', 'null', '-'], capture_output=True, text=True).stderr
        st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', o)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', o)]
        w = wave.open(p); sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, ch); w.close()
        L = len(a) / sr; keep = np.ones(len(a), bool)
        for s, e in zip(st, en):
            if s > .05 and e < L - .05: keep[int((s + .07) * sr):int((e - .07) * sr)] = False
        w = wave.open(p, 'wb'); w.setnchannels(ch); w.setsampwidth(sw); w.setframerate(sr); w.writeframes(a[keep].tobytes()); w.close()
    for f in glob.glob(os.path.join(D, 'audio/*_orig.*')): os.remove(f)
    subprocess.run(['python3', os.path.join(SER, 'align.py')], cwd=D, check=True)
    subprocess.run(['python3', os.path.join(SER, 'northwoods/continuo.py')], cwd=D, check=True)
    subprocess.run(['python3', os.path.join(SER, 'build_audio.py')], cwd=D, check=True, env=dict(os.environ, VOICE_PAD='0', VOICE_DELAY='0'))
    o = subprocess.run(['ffmpeg', '-i', os.path.join(D, 'audio_mix.m4a'), '-af', 'silencedetect=n=-40dB:d=0.25', '-f', 'null', '-'], capture_output=True, text=True).stderr
    print('silencios >=0.25s:', o.count('silence_start'))

def SPEC(D): return json.load(open(os.path.join(D, 'spec.json')))

# ---------------- render ----------------
class Story:
    def __init__(s, D):
        s.D = D; s.spec = SPEC(D); s.T = json.load(open(os.path.join(D, 'audio/timing.json')))
        s.START = [0.0]
        for d in s.T['durs']: s.START.append(s.START[-1] + d)
        s.TOTAL = s.START[-1] + .3; s.NF = int(round(s.TOTAL * FPS)); s.C = creds()
        s.mid = s.shots(s.spec['centro']); s.bot = s.shots(s.spec['abajo'])
        s.stk = [(s.cue(x['seg'], x.get('word')), x['text']) for x in s.spec.get('stickers', [])]
        s.chunks(); s.env = s.envelope(); s._img = {}; s._vid = {}
        s.title = s.title_img(); s.mid_frames()
        s.ticker = '   ' + re.sub(r'[^\w\s.,:;¿?¡!%()\-–áéíóúñÁÉÍÓÚÑü]', '', s.spec.get('caption', '')).strip() + '   •   Sigue a CurioShock para más noticias   •'
    def cue(s, seg, word=None):
        if not word: return s.START[seg]
        ws = [w for w in s.T['words'][seg] if w['w'].lower().strip('.,¿?¡!:;"') == word.lower()]
        return s.START[seg] + (ws[0]['t'] if ws else 0)
    def shots(s, L):
        ts = sorted([(s.cue(x['seg'], x.get('word')), x) for x in L], key=lambda z: z[0])
        ts[0] = (0.0, ts[0][1])
        return [(ts[i][0], ts[i + 1][0] if i + 1 < len(ts) else s.TOTAL, ts[i][1]) for i in range(len(ts))]
    def envelope(s):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(s.D, 'audio_mix.m4a'), '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
        return np.frombuffer(raw, np.int16)
    def chunks(s):
        s.CH = []
        for si, ws in enumerate(s.T['words']):
            cur = []
            for j, w in enumerate(ws):
                cur.append(w); last = j == len(ws) - 1; txt = ' '.join(x['w'] for x in cur)
                if last or len(cur) >= 4 or w['w'][-1:] in '.,?!' or len(txt) > 20:
                    t1 = s.START[si] + (ws[j + 1]['t'] if not last else s.T['durs'][si])
                    s.CH.append((s.START[si] + cur[0]['t'], t1, [(x['w'], s.START[si] + x['t']) for x in cur])); cur = []
    # --- cabecera fija (gancho visible desde el fotograma 0)
    def title_img(s):
        im = Image.new('RGBA', (W, TOP_H), DK + (255,)); d = ImageDraw.Draw(im)
        # marca + etiqueta
        d.rounded_rectangle([36, 34, 36 + 300, 84], 10, fill=(30, 34, 46)); d.ellipse([52, 50, 70, 68], fill=RED)
        d.text((84, 59), 'CURIOSHOCK', font=font(30), fill=WH, anchor='lm')
        tag = s.spec.get('etiqueta', 'ÚLTIMA HORA').upper(); tw = font(30).getlength(tag)
        d.rounded_rectangle([W - 36 - tw - 44, 34, W - 36, 84], 10, fill=RED); d.text((W - 36 - 22 - tw / 2, 59), tag, font=font(30), fill=WH, anchor='mm')
        # titular con [palabras] en amarillo, autoajuste
        toks = re.findall(r'\[[^\]]+\]|\S+', s.spec['titulo'])
        words = []
        for t in toks:
            if t.startswith('['): words += [(w, True) for w in t[1:-1].split()]
            else: words.append((t, False))
        for sz in range(92, 50, -2):
            f = font(sz); sp = f.getlength(' '); lines = [[]]
            for w, hl in words:
                cand = lines[-1] + [(w, hl)]
                if sum(f.getlength(x[0]) for x in cand) + sp * (len(cand) - 1) > W - 90 and lines[-1]: lines.append([(w, hl)])
                else: lines[-1] = cand
            if len(lines) <= 3 and len(lines) * sz * 1.12 <= TOP_H - 130: break
        lh = sz * 1.12; y0 = 110 + (TOP_H - 120 - lh * len(lines)) / 2
        for li, L in enumerate(lines):
            lw = sum(f.getlength(x[0]) for x in L) + sp * (len(L) - 1); x = W / 2 - lw / 2
            for w, hl in L:
                d.text((x, y0 + li * lh + lh / 2), w, font=f, fill=YEL if hl else WH, anchor='lm'); x += f.getlength(w) + sp
        d.rectangle([0, TOP_H - 8, W, TOP_H], fill=RED)
        return im
    # --- centro
    def mid_frames(s):
        s.mf = {}
        for i, (t0, t1, x) in enumerate(s.mid):
            if not is_video(x['file']): continue
            dd = os.path.join(s.D, 'frames', f'm{i:02d}'); n = int((t1 - t0) * FPS) + 2
            if not (os.path.isdir(dd) and len(os.listdir(dd)) >= n):
                shutil.rmtree(dd, ignore_errors=True); os.makedirs(dd)
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', cache_path(x['file'], x.get('ss', 0)), '-t', str(t1 - t0 + .2), '-an',
                                '-vf', f'fps={FPS},scale={W}:{MID_H}:force_original_aspect_ratio=increase,crop={W}:{MID_H},eq=contrast=1.05:saturation=1.08',
                                '-q:v', '3', os.path.join(dd, '%04d.jpg')], check=True)
            s.mf[i] = sorted(glob.glob(dd + '/*.jpg'))
    def photo(s, title, box):
        k = (title, box)
        if k in s._img: return s._img[k]
        im = Image.open(cache_path(title)).convert('RGB'); bw, bh = box
        fx, fy = .5, .38
        try:
            import cv2
            g = np.array(im.convert('L')); cc = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            fs = cc.detectMultiScale(g, 1.1, 6, minSize=(max(24, im.width // 25),) * 2)
            if len(fs):
                x, y, w, h = max(fs, key=lambda r: r[2] * r[3]); fx, fy = (x + w / 2) / im.width, (y + h / 2) / im.height
        except Exception: pass
        if im.height > im.width * 1.1: fy = .3 if not (.18 < fy < .36) else fy
        sc = max(bw * 1.25 / im.width, bh * 1.25 / im.height); im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
        im = ImageEnhance.Color(im).enhance(1.08)
        s._img[k] = (im, fx, fy); return s._img[k]
    def kb(s, title, box, lt, dur, flip):
        im, fx, fy = s.photo(title, box); iw, ih = im.size; bw, bh = box
        z0, z1 = (1.0, 1.2) if not flip else (1.2, 1.02); z = z0 + (z1 - z0) * ease(lt / max(dur, .1))
        vw, vh = iw / 1.25 / z * 1.0, ih / 1.25 / z
        r = bw / bh
        if vw / vh > r: vw = vh * r
        else: vh = vw / r
        k = .75 + .25 * ease(lt / max(dur, .1))
        cx = iw * (.5 + (fx - .5) * k); cy = ih * fy + vh * .06
        x = min(max(cx - vw / 2, 0), iw - vw); y = min(max(cy - vh / 2, 0), ih - vh)
        return im.crop((int(x), int(y), int(x + vw), int(y + vh))).resize(box, Image.BILINEAR)
    def credit(s, title):
        c = s.C.get(title, {}); a = re.sub(r'[^\x20-\x7e\u00a0-\u024f]', '', c.get('autor', '')).strip(' :;,-') or 'Wikimedia'; a = a if len(a) < 34 else a[:32] + '…'
        t = f'{a} · {c.get("lic", "")} · Wikimedia Commons'; f = font(18, 7); tw = int(f.getlength(t))
        im = Image.new('RGBA', (tw + 16, 28), (0, 0, 0, 130)); ImageDraw.Draw(im).text((8, 14), t, font=f, fill=(230, 230, 230), anchor='lm'); return im
    def pill(s, txt, bg, fg, sz):
        f = font(sz); tw = int(f.getlength(txt)); im = Image.new('RGBA', (tw + 80, sz + 56), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([10, 14, tw + 70, sz + 50], 14, fill=(0, 0, 0, 120)); d.rounded_rectangle([10, 8, tw + 70, sz + 44], 14, fill=bg + (255,))
        d.text((40 + tw / 2, 8 + (sz + 36) / 2), txt, font=f, fill=fg, anchor='mm'); return im
    def subs(s, img, t, yc):
        c = next((c for c in s.CH if c[0] <= t < c[1]), None)
        if not c: return
        f = font(70); sp = f.getlength(' '); shown = [(w, tw) for w, tw in c[2] if tw <= t + .02]
        if not shown: return
        lines = [[]]
        for w, tw in shown:
            cand = lines[-1] + [(w, tw)]
            if sum(f.getlength(x[0]) for x in cand) + sp * (len(cand) - 1) > 960 and lines[-1]: lines.append([(w, tw)])
            else: lines[-1] = cand
        d = ImageDraw.Draw(img); y0 = yc - (len(lines) - 1) * 84; k = 0; cur = len(shown) - 1
        for li, L in enumerate(lines):
            lw = sum(f.getlength(x[0]) for x in L) + sp * (len(L) - 1); x = W / 2 - lw / 2
            for w, tw in L:
                d.text((x + f.getlength(w) / 2, y0 + li * 84), w, font=f, fill=YEL if k == cur else WH, anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0))
                x += f.getlength(w) + sp; k += 1
    def frame(s, n):
        t = n / FPS; im = Image.new('RGBA', (W, H), DK + (255,))
        im.alpha_composite(s.title, (0, 0))
        # centro
        i = max(k for k in range(len(s.mid)) if s.mid[k][0] <= t + 1e-6); t0, t1, x = s.mid[i]
        if i in s.mf:
            fs = s.mf[i]; fr = Image.open(fs[min(int((t - t0) * FPS), len(fs) - 1)]).convert('RGB').resize((W, MID_H)).convert('RGBA')
        else: fr = s.kb(x['file'], (W, MID_H), t - t0, t1 - t0, i % 2).convert('RGBA')
        if t - t0 < 2 / FPS and n > 0: fr = Image.alpha_composite(fr, Image.new('RGBA', fr.size, (255, 255, 255, 100 if t - t0 < 1 / FPS else 40)))
        im.alpha_composite(fr, (0, MID_Y))
        g = np.zeros((200, W, 4), np.uint8); g[..., 3] = np.linspace(0, 150, 200)[:, None].astype(np.uint8)
        im.alpha_composite(Image.fromarray(g, 'RGBA'), (0, MID_Y + MID_H - 200))
        cr = s.credit(x['file']); im.alpha_composite(cr, (W - cr.width - 10, MID_Y + 10))
        # "EN VIVO" punto parpadeante sobre el vídeo
        d = ImageDraw.Draw(im)
        if is_video(x['file']):
            d.rounded_rectangle([20, MID_Y + 16, 180, MID_Y + 56], 8, fill=(0, 0, 0, 150))
            if int(t * 2) % 2 == 0: d.ellipse([34, MID_Y + 28, 50, MID_Y + 44], fill=RED)
            d.text((60, MID_Y + 36), 'VIDEO', font=font(24), fill=WH, anchor='lm')
        # abajo: dos fotos con nombre
        j = max(k for k in range(len(s.bot)) if s.bot[k][0] <= t + 1e-6); b0, b1, bx = s.bot[j]
        bw = (W - 3 * 18) // 2; bh = BOT_H - 20
        for q, f in enumerate(bx['files'][:2]):
            kk = ease_back((t - b0 - q * .08) / .3) if j > 0 else 1
            if kk <= .02: continue
            ph = s.kb(f, (bw, bh), t - b0, b1 - b0, (j + q) % 2).convert('RGBA')
            m = Image.new('L', (bw, bh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, bw - 1, bh - 1], 22, fill=255); ph.putalpha(m)
            if kk != 1: ph = ph.resize((max(1, int(bw * kk)), max(1, int(bh * kk))), Image.LANCZOS)
            cx = 18 + bw / 2 + q * (bw + 18); cy = BOT_Y + 10 + bh / 2
            im.alpha_composite(ph, (int(cx - ph.width / 2), int(cy - ph.height / 2)))
            lab = (bx.get('labels') or ['', ''])[q] if q < len(bx.get('labels') or []) else ''
            if lab and kk > .9:
                p = s.pill(lab.upper(), RED if q == 0 else (20, 22, 30), WH, 32); im.alpha_composite(p, (int(cx - p.width / 2), int(BOT_Y + bh - 50)))
        d = ImageDraw.Draw(im); d.rectangle([0, BOT_Y - 6, W, BOT_Y - 2], fill=(40, 44, 58))
        # cinta de última hora
        ty = BOT_Y + BOT_H + 30; fT = font(30, 7); tk = s.ticker; tl = fT.getlength(tk); off = (t * 150) % tl
        d.rectangle([0, ty, W, ty + 58], fill=WH)
        for r in range(3): d.text((220 - off + r * tl, ty + 29), tk, font=fT, fill=DK, anchor='lm')
        d.rectangle([0, ty, 210, ty + 58], fill=RED); d.text((105, ty + 29), 'ÚLTIMA HORA', font=font(26), fill=WH, anchor='mm')
        # stickers sobre el vídeo
        for ts, txt in s.stk:
            if ts - .02 <= t < ts + 1.5:
                k = ease_back((t - ts) / .2); al = 1 if t < ts + 1.35 else max(0, (ts + 1.5 - t) / .15)
                st = s.pill(txt, YEL, DK, 60).rotate(-4 if int(ts * 10) % 2 else 4, expand=True, resample=Image.BICUBIC)
                st = st.resize((max(1, int(st.width * k)), max(1, int(st.height * k))), Image.LANCZOS)
                if al < 1: st.putalpha(st.getchannel('A').point(lambda v: int(v * al)))
                im.alpha_composite(st, (int(W / 2 - st.width / 2), int(MID_Y + 170 - st.height / 2)))
        im = im.convert('RGB'); s.subs(im, t, MID_Y + MID_H - 80)
        return im
    def render(s, out):
        tmp = out.replace('.mp4', '_raw.mp4')
        ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-i', os.path.join(s.D, 'audio_mix.m4a'), '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19',
                               '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        for n in range(s.NF):
            try: ff.stdin.write(s.frame(n).tobytes())
            except BrokenPipeError: break
            if n % 300 == 0: print('frame', n, '/', s.NF, flush=True)
        try: ff.stdin.close()
        except BrokenPipeError: pass
        ff.wait(); os.replace(tmp, out); print('OK', out)

def check(out):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout)
    o = subprocess.run(['ffmpeg', '-i', out, '-af', 'silencedetect=n=-40dB:d=0.25', '-f', 'null', '-'], capture_output=True, text=True).stderr
    sheet = out.replace('.mp4', '_hoja.jpg')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', out, '-vf', f'fps=1/{dur / 16:.3f},scale=200:-1,tile=8x2', '-frames:v', '1', sheet])
    print(f'duración {dur:.2f}s · silencios {o.count("silence_start")} · hoja {sheet}')

if __name__ == '__main__':
    D = os.path.abspath(sys.argv[1]); step = sys.argv[2] if len(sys.argv) > 2 else 'todo'; name = os.path.basename(D)
    out = os.path.join(D, name + '.mp4')
    if step in ('media', 'todo'):
        bad = get_media(all_titles(SPEC(D)))
        if bad: print('FALTAN', bad); sys.exit(2)
    if step in ('voz', 'todo'): voz(D)
    if step == 'preview':
        S = Story(D)
        for t in sys.argv[3:]: S.frame(int(float(t) * FPS)).save(os.path.join(D, f'prev_{float(t):05.1f}.jpg'), quality=85)
    if step in ('render', 'todo'): Story(D).render(out); check(out)
