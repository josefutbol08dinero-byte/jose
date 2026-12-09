"""Subtítulos estilo "documental TikTok" (referencia del usuario, dic 2026).
- Arriba, centrados, sin fondo, hasta 2 líneas.
- Las palabras aparecen a medida que se dicen (fundido + subida corta + desenfoque que se aclara).
- Palabra que se está diciendo: Poppins Bold blanco puro.
- Palabras ya dichas: Poppins Medium gris claro translúcido; números y palabras clave se quedan en negrita blanca.
- Sombra muy suave para leerse sobre cualquier fondo."""
import os, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import render_hq as RQ
import render as R0

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
_F = {}
def pfont(sz, w):
    k = (int(sz), w)
    if k not in _F: _F[k] = ImageFont.truetype(f'{FD}/poppins-latin-{w}-normal.woff', int(sz))
    return _F[k]

Y = 0.175          # centro vertical del bloque (fracción de la altura)
SIZE = 60          # px a 1080 de ancho
LINE_CH = 21       # caracteres por línea aprox.
MAX_W = 0.80       # ancho máximo de línea (fracción)
DIM = (214, 212, 226)

def clamp(v, a=0.0, b=1.0): return a if v < a else b if v > b else v

def build():
    ch = []
    for si, ws in enumerate(R0.WORDS):
        cur = []
        for j, w in enumerate(ws):
            cur.append(w); txt = ' '.join(x['w'] for x in cur); last = j == len(ws) - 1
            nxt_len = 0 if last else len(ws[j + 1]['w'])
            if last or len(cur) >= 7 or w['w'][-1:] in '.:?!…' or (w['w'][-1:] == ',' and len(txt) > 14) or len(txt) + nxt_len > 2 * LINE_CH:
                base = R0.START[si] + R0.VOICE_DELAY
                nxt = ws[j + 1]['t'] if not last else R0.DURS[si]
                ch.append({'t0': base + cur[0]['t'], 't1': base + nxt + 0.02, 'words': [(x['w'], base + x['t']) for x in cur]})
                cur = []
    return ch

CH = None
def lines_of(words):
    """Reparte en 1-2 líneas equilibradas."""
    if len(' '.join(words)) <= LINE_CH or len(words) < 2: return [words]
    best, bi = 1e9, 1
    for i in range(1, len(words)):
        a, b = len(' '.join(words[:i])), len(' '.join(words[i:]))
        sc = abs(a - b) + (0 if a >= b else 3)
        if sc < best: best, bi = sc, i
    return [words[:bi], words[bi:]]

def draw(img, t):
    global CH
    if CH is None: CH = build()
    c = None
    for x in CH:
        if x['t0'] - 0.04 <= t < x['t1']: c = x; break
    if not c: return
    OW, OH = img.size; Q = 2; k = OW / 1080 * Q
    ws = [w for w, _ in c['words']]; tws = [tw for _, tw in c['words']]
    cur = max([j for j, tw in enumerate(tws) if t >= tw - 0.03] or [0])
    lines = lines_of(ws)
    size = SIZE * k
    tmp = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    def wfont(j, s):
        key = RQ.norm(ws[j]) in RQ.KEY or any(ch.isdigit() for ch in ws[j])
        return pfont(s, 700 if (j == cur or key) else 500), key
    # ajuste de tamaño si una línea no cabe
    for _ in range(4):
        j = 0; widest = 0
        for ln in lines:
            sp = tmp.textlength(' ', font=pfont(size, 500)) * 1.05
            wd = sum(tmp.textlength(ws[j + i], font=wfont(j + i, size)[0]) for i in range(len(ln))) + sp * (len(ln) - 1)
            widest = max(widest, wd); j += len(ln)
        if widest <= OW * Q * MAX_W: break
        size *= OW * Q * MAX_W / widest
    lh = size * 1.22; LW = OW * Q; LH = int(lh * len(lines) + size * 1.2)
    lay = Image.new('RGBA', (LW, LH), (0, 0, 0, 0)); shd = Image.new('RGBA', (LW, LH), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay); sd = ImageDraw.Draw(shd)
    j = 0
    for li, ln in enumerate(lines):
        sp = tmp.textlength(' ', font=pfont(size, 500)) * 1.05
        fs = [wfont(j + i, size) for i in range(len(ln))]
        wd = [tmp.textlength(ws[j + i], font=fs[i][0]) for i in range(len(ln))]
        x = (LW - sum(wd) - sp * (len(ln) - 1)) / 2; cy = size * 0.6 + lh * (li + 0.5)
        for i in range(len(ln)):
            jj = j + i; f, key = fs[i]
            p = clamp((t - tws[jj] + 0.05) / 0.16)          # aparición
            if p <= 0: x += wd[i] + sp; continue
            e = 1 - (1 - p) ** 3
            if jj == cur: col = (255, 255, 255); al = 255
            elif key: col = (255, 255, 255); al = 235
            else: col = DIM; al = 175
            al = int(al * e); yy = cy + (1 - e) * 14 * k
            sd.text((x, yy + 3 * k), ws[jj], font=f, fill=(0, 0, 0, int(150 * e)), anchor='lm')
            d.text((x, yy), ws[jj], font=f, fill=col + (al,), anchor='lm')
            x += wd[i] + sp
        j += len(ln)
    shd = shd.filter(ImageFilter.GaussianBlur(7 * k))
    lay = Image.alpha_composite(shd, lay)
    out = lay.resize((LW // Q, LH // Q), Image.LANCZOS)
    fo = clamp((c['t1'] - t) / 0.08)                          # salida rápida
    if fo < 1: out.putalpha(out.getchannel('A').point(lambda v: int(v * fo)))
    img.paste(out, (0, int(OH * Y - out.height / 2)), out)
