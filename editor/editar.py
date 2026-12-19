#!/usr/bin/env python3
"""Editor estilo "datos curiosos":
- Cada BLOQUE segundos alterna: pantalla completa  <->  recuadro sobre fondo de rayos verdes.
- Barra naranja que tapa los subtitulos originales, con subtitulos nuevos palabra por palabra.
- Personaje narrador animado (boca sincronizada con la voz, parpadeo, brazos) abajo a la derecha.

Uso:
  python3 editar.py entrada.mp4 salida.mp4 [--bloque 4.3] [--barra-y 0.685] [--barra-alto 0.075]
                    [--palabras palabras.txt]
"""
import argparse, math, os, subprocess, sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = os.path.join(AQUI, "fonts", "Anton-Regular.ttf")
W, H, FPS = 1080, 1920, 30

NARANJA = (245, 110, 15)
VERDE = (40, 225, 40)
BLANCO = (255, 255, 255)


# ---------------------------------------------------------------- utilidades
def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "json", path], capture_output=True, text=True).stdout
    return float(json.loads(out)["format"]["duration"])


def audio_mono(path, sr=16000):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr),
                          "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0


def transcribir(path):
    from faster_whisper import WhisperModel
    a = audio_mono(path)
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(a, language="es", word_timestamps=True)
    pal = []
    for s in segs:
        for w in s.words:
            pal.append((w.start, w.end, w.word.strip()))
    return pal


def leer_palabras(path):
    pal = []
    for line in open(path, encoding="utf-8"):
        p = line.strip().split(" ", 2)
        if len(p) == 3:
            pal.append((float(p[0]), float(p[1]), p[2]))
    return pal


def limpiar(w):
    return w.strip(".,;:!¡?¿\"'«»()…").upper()


# ---------------------------------------------------------------- fondo rayos
def preparar_rayos():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    ang = np.arctan2(y - H / 2, x - W / 2)
    return ang


def rayos(ang, t, n=18, vel=0.25):
    fase = ((ang + t * vel) * n / (2 * math.pi)) % 1.0
    m = fase < 0.5
    img = np.empty((H, W, 3), np.uint8)
    img[m] = VERDE
    img[~m] = BLANCO
    return img


# ---------------------------------------------------------------- personaje
def dibujar_personaje(boca, ojos, brazo, S=2):
    """Devuelve sprite RGBA. boca 0..2, ojos 0=abiertos 1=cerrados, brazo 0..3"""
    cw, ch = 300 * S, 900 * S
    im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    k = 6 * S  # grosor de linea
    negro = (20, 20, 20, 255)
    piel = (236, 190, 125, 255)
    cx = 150 * S
    # piernas
    d.line([(cx - 25 * S, 560 * S), (cx - 35 * S, 900 * S)], fill=negro, width=k)
    d.line([(cx + 25 * S, 560 * S), (cx + 35 * S, 900 * S)], fill=negro, width=k)
    # cuerpo
    d.rounded_rectangle([cx - 70 * S, 250 * S, cx + 70 * S, 600 * S], radius=70 * S,
                        fill=(255, 255, 255, 255), outline=negro, width=k)
    # brazos (izquierdo apunta hacia el texto, se mueve)
    hombro_i = (cx - 60 * S, 330 * S)
    angs = [200, 215, 190, 225]
    a = math.radians(angs[brazo])
    codo = (hombro_i[0] + math.cos(a) * 110 * S, hombro_i[1] - math.sin(a) * 110 * S)
    a2 = a + math.radians([-25, -40, -10, -55][brazo])
    mano = (codo[0] + math.cos(a2) * 90 * S, codo[1] - math.sin(a2) * 90 * S)
    d.line([hombro_i, codo, mano], fill=negro, width=k, joint="curve")
    hombro_d = (cx + 60 * S, 330 * S)
    d.line([hombro_d, (cx + 105 * S, 440 * S), (cx + 90 * S, 520 * S)], fill=negro, width=k,
           joint="curve")
    # cabeza
    r = 105 * S
    hcx, hcy = cx, 150 * S
    d.ellipse([hcx - r, hcy - r, hcx + r, hcy + r], fill=piel, outline=negro, width=k)
    # ojos
    for dx in (-38, 30):
        ex, ey = hcx + dx * S, hcy - 15 * S
        if ojos == 0:
            d.ellipse([ex - 13 * S, ey - 16 * S, ex + 13 * S, ey + 16 * S], fill=(255, 255, 255, 255),
                      outline=negro, width=3 * S)
            d.ellipse([ex - 6 * S, ey - 6 * S, ex + 6 * S, ey + 8 * S], fill=negro)
        else:
            d.line([(ex - 13 * S, ey + 2 * S), (ex + 13 * S, ey + 2 * S)], fill=negro, width=4 * S)
        d.line([(ex - 14 * S, ey - 30 * S), (ex + 12 * S, ey - 34 * S)], fill=negro, width=4 * S)
    # boca
    mx, my = hcx - 2 * S, hcy + 50 * S
    if boca == 0:
        d.arc([mx - 30 * S, my - 18 * S, mx + 30 * S, my + 12 * S], 20, 160, fill=negro, width=4 * S)
    else:
        alto = [0, 14, 28][boca] * S
        d.rounded_rectangle([mx - 30 * S, my - 8 * S, mx + 30 * S, my + alto], radius=10 * S,
                            fill=(90, 20, 20, 255), outline=negro, width=4 * S)
        d.rectangle([mx - 24 * S, my - 5 * S, mx + 24 * S, my + 3 * S], fill=(255, 255, 255, 255))
    return im.resize((cw // S, ch // S), Image.LANCZOS)


def sprites_personaje():
    return {(b, o, a): dibujar_personaje(b, o, a) for b in range(3) for o in range(2) for a in range(4)}


# ---------------------------------------------------------------- audio
def subir_fondo(path, db):
    """Separa voz y fondo con demucs y sube el fondo `db` decibeles sin tapar la voz."""
    import tempfile
    tmp = tempfile.mkdtemp(prefix="audio_")
    wav = os.path.join(tmp, "audio.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-vn", "-ac", "2", "-ar", "44100", wav], check=True)
    subprocess.run([sys.executable, "-m", "demucs", "--two-stems=vocals", "-n", "htdemucs", "-o", tmp, wav],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    d = os.path.join(tmp, "htdemucs", "audio")
    out = os.path.join(tmp, "mezcla.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(d, "vocals.wav"),
                    "-i", os.path.join(d, "no_vocals.wav"), "-filter_complex",
                    f"[1:a]volume={db}dB[f];[0:a][f]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "[a]", out], check=True)
    return out


# ---------------------------------------------------------------- borrar subtitulo original
def borrar_subtitulo(buf, w, h, x0, y0, y1, franja=0.0):
    """Borra (rellena con el fondo de alrededor) las letras blancas y el recuadro
    morado del subtitulo original en la zona a la derecha de la barra.
    Con franja>0 borra la franja completa desde x0 hasta franja*w (letras con brillo
    o sombra que no se detectan bien): se rellena mezclando la fila de arriba con la de abajo."""
    import cv2
    a = np.frombuffer(buf, np.uint8).reshape(h, w, 3).copy()
    y0, y1, x0 = max(0, y0), min(h, y1), max(0, x0)
    if franja:
        x1 = int(w * franja)
        arriba = a[max(0, y0 - 3):y0, x0:x1].mean(0)
        abajo = a[y1:y1 + 3, x0:x1].mean(0)
        k = np.linspace(0, 1, y1 - y0)[:, None, None]
        relleno = (arriba[None] * (1 - k) + abajo[None] * k).astype(np.uint8)
        relleno = cv2.GaussianBlur(relleno, (0, 0), 6)
        ruido = np.random.default_rng(0).normal(0, 6, relleno.shape)
        a[y0:y1, x0:x1] = np.clip(relleno + ruido, 0, 255).astype(np.uint8)
        return a.tobytes()
    reg = a[y0:y1, x0:]
    r, g, b = [reg[..., i].astype(np.int16) for i in range(3)]
    minimo = np.minimum(np.minimum(r, g), b)
    blanco = minimo > 235  # letras: blanco casi puro (no el fondo gris claro)
    morado = (b > 110) & (b - g > 50) & (r - g > 15) & (b > r + 30)  # no el rosa/magenta
    if blanco.mean() > 0.35:  # fondo muy claro: solo lo mas blanco
        blanco = minimo > 248
    m = ((blanco | morado) * 255).astype(np.uint8)
    if m.any():
        m = cv2.dilate(m, np.ones((11, 11), np.uint8))
        a[y0:y1, x0:] = cv2.inpaint(np.ascontiguousarray(reg), m, 7, cv2.INPAINT_TELEA)
    return a.tobytes()


def tapar_texto(buf, w, h, cy, alto):
    """Quita el subtitulo original que va en otra altura (sin barra naranja):
    borra las letras blancas (inpaint) solo alrededor de la palabra y encima pone
    un desenfoque suave con bordes difuminados, para no tapar el resto del video."""
    import cv2
    a = np.frombuffer(buf, np.uint8).reshape(h, w, 3).copy()
    y0, y1 = max(0, int(h * (cy - alto / 2))), min(h, int(h * (cy + alto / 2)))
    reg = a[y0:y1]
    blanco = reg.min(2) > 225
    fondo_blanco = blanco.mean() > 0.35
    if fondo_blanco:
        # fondo blanco (destello): las letras se distinguen por su contorno negro
        blanco = reg.max(2) < 90
    cols = np.where(blanco.sum(0) >= 2)[0]
    if len(cols) == 0:
        return buf
    pad = int(w * 0.03)
    x0, x1 = max(0, cols.min() - pad), min(w, cols.max() + pad)
    m = (blanco * 255).astype(np.uint8)
    # letras + su contorno negro y la sombra (que cae un poco hacia abajo)
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (23, 23)))
    m = np.maximum(m, np.roll(m, 8, axis=0))
    # contorno negro grueso que quede pegado a las letras
    cerca = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
    oscuro = ((reg.max(2) < 75) & (cerca > 0)).astype(np.uint8) * 255
    if not fondo_blanco:
        # brillo/resplandor gris claro alrededor de las letras
        claro = reg.min(2).astype(np.int16)
        umbral = max(int(np.median(claro)) + 45, 90)
        brillo = ((claro > umbral) & (cerca > 0)).astype(np.uint8) * 255
        oscuro = np.maximum(oscuro, brillo)
    m = np.maximum(m, cv2.dilate(oscuro, np.ones((7, 7), np.uint8)))
    m[:, :x0] = 0
    m[:, x1:] = 0
    a[y0:y1] = cv2.inpaint(np.ascontiguousarray(reg), m, 7, cv2.INPAINT_TELEA)
    # desenfoque con bordes suaves sobre la zona de la palabra
    py = int(h * 0.012)
    ry0, ry1 = max(0, y0 - py), min(h, y1 + py)
    zona = a[ry0:ry1].astype(np.float32)
    borrosa = cv2.GaussianBlur(zona, (0, 0), 9)
    mascara = np.zeros(zona.shape[:2], np.float32)
    cv2.rectangle(mascara, (x0, py), (x1, py + (y1 - y0)), 1.0, -1)
    mascara = cv2.GaussianBlur(mascara, (0, 0), 12)[..., None]
    a[ry0:ry1] = (borrosa * mascara + zona * (1 - mascara)).astype(np.uint8)
    return a.tobytes()


def dibujar_gancho(frame, texto, t, dur, fuente):
    """Frase gancho de los primeros segundos: letras amarillas/blancas con contorno
    negro sobre un recuadro oscuro, arriba al centro, con entrada de golpe."""
    W, H = frame.size
    texto = "".join(c for c in texto if ord(c) < 0x2000)  # la fuente no trae emojis
    lineas = [l.strip().upper() for l in texto.split("|") if l.strip()]
    esc = 1.0 + max(0.0, 0.25 * (1 - t / 0.15))  # pop de entrada
    alfa = 1.0 if t < dur - 0.25 else max(0.0, (dur - t) / 0.25)  # salida suave
    sz = int(H * 0.052 * esc)
    fnt = fuente(sz)
    ancho_max = W * 0.86
    while max(fnt.getlength(l) for l in lineas) > ancho_max and sz > 30:
        sz -= 3
        fnt = fuente(sz)
    alto_l = int(sz * 1.12)
    y0 = int(H * 0.12)
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    bw = max(fnt.getlength(l) for l in lineas) + sz * 0.9
    bh = alto_l * len(lineas) + sz * 0.5
    d.rounded_rectangle([W / 2 - bw / 2, y0 - sz * 0.25, W / 2 + bw / 2, y0 - sz * 0.25 + bh],
                        radius=int(sz * 0.3), fill=(0, 0, 0, 170))
    for i, l in enumerate(lineas):
        color = (255, 225, 0) if i == 0 else (255, 255, 255)
        d.text((W // 2, y0 + i * alto_l + alto_l // 2), l, font=fnt, fill=color + (255,),
               anchor="mm", stroke_width=max(3, sz // 12), stroke_fill=(0, 0, 0))
    if alfa < 1:
        capa.putalpha(capa.getchannel("A").point(lambda a: int(a * alfa)))
    frame.alpha_composite(capa)


# ---------------------------------------------------------------- transiciones
def encogido(buf, w, h):
    """True si el cuadro tiene bordes negros por todos lados (transicion que encoge la imagen)."""
    a = np.frombuffer(buf, np.uint8).reshape(h, w, 3)
    m = max(1, w // 50)
    bordes = (a[:, :m], a[:, -m:], a[:m * 2], a[-m * 2:])
    return all(b.mean() < 14 for b in bordes)


def lector_sin_transiciones(stream, w, h, max_run=12):
    """Lee cuadros y reemplaza los de una transicion corta que encoge la imagen
    por el primer cuadro completo que sigue: el subtitulo original no se mueve
    fuera de la barra y el cambio de escena queda como corte directo."""
    n = w * h * 3
    pend = []
    while True:
        buf = stream.read(n)
        if len(buf) < n:
            for x in pend:
                yield x
            return
        if encogido(buf, w, h):
            pend.append(buf)
            if len(pend) > max_run:  # escena oscura larga, no es transicion
                for x in pend:
                    yield x
                pend = []
            continue
        for _ in pend:
            yield buf
        pend = []
        yield buf


# ---------------------------------------------------------------- principal
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada")
    ap.add_argument("salida")
    ap.add_argument("--gancho", default="", help="frase gancho arriba al inicio (usar | para partir la linea)")
    ap.add_argument("--gancho-seg", type=float, default=3.0, help="segundos que dura la frase gancho")
    ap.add_argument("--bloque", type=float, default=4.3, help="segundos entre cambios de pantalla")
    ap.add_argument("--barra-y", type=float, default=0.685, help="centro vertical de la barra (0-1)")
    ap.add_argument("--barra-alto", type=float, default=0.075, help="alto de la barra (0-1)")
    ap.add_argument("--barra-tramos", default=None,
                    help="barra distinta por tramo: 'inicio:centro_y:alto,...' ej. '0:0.833:0.10,21.8:0.768:0.135'")
    ap.add_argument("--recuadro", type=float, default=0.75, help="tamano del recuadro (0-1)")
    ap.add_argument("--palabras", help="archivo 'inicio fin palabra' (si no, se transcribe)")
    ap.add_argument("--max-seg", type=float, default=None)
    ap.add_argument("--fondo-db", type=float, default=6.0,
                    help="cuantos dB subir el sonido de fondo (separado de la voz). 0 = audio original")
    ap.add_argument("--borrar-franja", type=float, default=0.0,
                    help="borra completa la franja a la derecha de la barra hasta este ancho (0-1); 0 = solo letras")
    ap.add_argument("--tapar", default="",
                    help="'cy:alto' subtitulo original en otra altura: se quita con desenfoque, sin barra")
    ap.add_argument("--barra-ancha", action="store_true",
                    help="barra a todo lo ancho (solo si el subtitulo original queda arriba del personaje)")
    ap.add_argument("--pj-escala", type=float, default=0.85, help="tamano del personaje (1 = como la referencia)")
    ap.add_argument("--pj-x", type=float, default=0.74, help="centro de la cabeza, horizontal (0-1)")
    ap.add_argument("--pj-y", type=float, default=0.60, help="parte de arriba de la cabeza, vertical (0-1)")
    ap.add_argument("--personaje", default=os.path.join(AQUI, "personaje"),
                    help="carpeta con cuadros PNG del personaje (vacio = personaje dibujado)")
    args = ap.parse_args()

    dur = probe(args.entrada)
    if args.max_seg:
        dur = min(dur, args.max_seg)
    pal = leer_palabras(args.palabras) if args.palabras else transcribir(args.entrada)
    print(f"{len(pal)} palabras, {dur:.1f}s", file=sys.stderr)

    # volumen por cuadro para la boca
    a = audio_mono(args.entrada, 16000)
    spf = 16000 // FPS
    nfr = int(dur * FPS)
    rms = np.array([np.sqrt(np.mean(a[i * spf:(i + 1) * spf] ** 2)) if i * spf < len(a) else 0
                    for i in range(nfr)])
    ref = np.percentile(rms[rms > 0], 90) if np.any(rms > 0) else 1

    ang = preparar_rayos()
    clip = []
    if args.personaje and os.path.isdir(args.personaje):
        archivos = sorted(x for x in os.listdir(args.personaje) if x.endswith(".png"))
        esc = 0.54 * W / 1080 * args.pj_escala  # cabeza ~24% del ancho, como la referencia
        for x in archivos:
            im = Image.open(os.path.join(args.personaje, x)).convert("RGBA")
            clip.append(im.resize((int(im.width * esc), int(im.height * esc)), Image.LANCZOS))
        clip_pos = (int(args.pj_x * W - 366 * esc), int(args.pj_y * H - 36 * esc))
        faltan = H - (clip_pos[1] + clip[0].height)
        if faltan > 0:  # alargar las piernas hasta el borde de abajo
            largos = []
            for im in clip:
                a = np.array(im)
                a = np.concatenate([a, np.repeat(a[-2:-1], faltan + 2, axis=0)], axis=0)
                largos.append(Image.fromarray(a, "RGBA"))
            clip = largos
        clip = clip + clip[-2:0:-1]  # ida y vuelta para que no brinque
    spr = None if clip else sprites_personaje()
    fuente_cache = {}

    def fuente(sz):
        if sz not in fuente_cache:
            fuente_cache[sz] = ImageFont.truetype(FUENTE, sz)
        return fuente_cache[sz]

    # barra (una o varias, segun el tramo del video)
    # la barra termina antes del personaje (no pasa por detras de el);
    # lo que quede del subtitulo original a la derecha se borra con borrar_subtitulo()
    bx0, bx1 = int(W * 0.03), int(W * (args.pj_x - 0.11))
    if args.barra_ancha:
        # subtitulo original lejos del personaje (arriba de su cabeza): barra a todo lo ancho
        bx1 = int(W * 0.97)
    tx0, tx1 = bx0, bx1 - int(W * 0.015)
    if args.barra_tramos:
        tramos = [tuple(float(x) for x in t.split(":")) for t in args.barra_tramos.split(",")]
    else:
        tramos = [(0.0, args.barra_y, args.barra_alto)]
    barras = []
    for (t0, cy, alto) in tramos:
        bh = int(H * alto)
        by = int(H * cy) - bh // 2
        barra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(barra).rounded_rectangle([bx0, by, bx1, by + bh], radius=min(bh // 4, 30),
                                                fill=NARANJA + (255,))
        sombra = barra.filter(ImageFilter.GaussianBlur(8))
        sombra_np = np.array(sombra)
        sombra_np[..., :3] = 0
        sombra_np[..., 3] = (sombra_np[..., 3] * 0.45).astype(np.uint8)
        barras.append((t0, bh, by, barra, Image.fromarray(sombra_np)))

    audio_src = args.entrada
    if args.fondo_db:
        audio_src = subir_fondo(args.entrada, args.fondo_db)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", args.entrada, "-t", f"{dur}",
                            "-vf", f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", audio_src,
                            "-map", "0:v", "-map", "1:a?", "-t", f"{dur}",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                            args.salida], stdin=subprocess.PIPE)

    pi = 0
    rec_w, rec_h = int(W * args.recuadro), int(H * args.recuadro)
    cuadros = lector_sin_transiciones(dec.stdout, W, H)
    for f in range(nfr):
        buf = next(cuadros, b"")
        if len(buf) < W * H * 3:
            break
        t = f / FPS
        _, bh, by, barra, sombra = [b for b in barras if b[0] <= t][-1]
        buf = borrar_subtitulo(buf, W, H, bx1 - 20, by - 8, by + bh + 8, args.borrar_franja)
        if args.tapar:
            tcy, talto = (float(x) for x in args.tapar.split(":"))
            buf = tapar_texto(buf, W, H, tcy, talto)
        capa = Image.frombuffer("RGB", (W, H), buf).convert("RGBA")
        capa.alpha_composite(sombra, (0, 6))
        capa.alpha_composite(barra)

        # palabra actual (se mantiene hasta que empieza la siguiente)
        while pi + 1 < len(pal) and pal[pi + 1][0] <= t:
            pi += 1
        if pal and pal[pi][0] <= t + 0.03:
            txt = limpiar(pal[pi][2])
            if txt:
                edad = t - pal[pi][0]
                esc = 1.0 + max(0.0, 0.18 * (1 - edad / 0.12))
                sz = int(min(bh, H * 0.075) * 0.78 * esc)
                fnt = fuente(sz)
                while fnt.getlength(txt) > (tx1 - tx0) * 0.92 and sz > 20:
                    sz -= 4
                    fnt = fuente(sz)
                d = ImageDraw.Draw(capa)
                cxb, cyb = (tx0 + tx1) // 2, by + bh // 2
                d.text((cxb, cyb), txt, font=fnt, fill=BLANCO, anchor="mm",
                       stroke_width=max(3, sz // 14), stroke_fill=(15, 15, 15))

        bloque = int(t // args.bloque)
        if bloque % 2 == 0:
            frame = capa
        else:
            fondo = Image.fromarray(rayos(ang, t)).convert("RGBA")
            peq = capa.resize((rec_w, rec_h), Image.BILINEAR)
            ox, oy = (W - rec_w) // 2, (H - rec_h) // 2
            fondo.alpha_composite(peq, (ox, oy))
            frame = fondo

        if args.gancho and t < args.gancho_seg:
            dibujar_gancho(frame, args.gancho, t, args.gancho_seg, fuente)

        # personaje
        if clip:
            frame.alpha_composite(clip[int(t * 24) % len(clip)], clip_pos)
            enc.stdin.write(frame.convert("RGB").tobytes())
            if f % 150 == 0:
                print(f"  {t:5.1f}s / {dur:.1f}s", file=sys.stderr)
            continue
        v = rms[f] / ref if f < len(rms) else 0
        boca = 0 if v < 0.25 else (1 if v < 0.65 else 2)
        ojos = 1 if (f % 95) in (0, 1, 2) else 0
        brazo = int((t * 1.6) % 4) if v > 0.2 else 0
        sp = spr[(boca, ojos, brazo)]
        bob = int(6 * math.sin(t * 6)) if v > 0.2 else 0
        frame.alpha_composite(sp, (W - sp.width + 20, int(H * 0.56) + bob))

        enc.stdin.write(frame.convert("RGB").tobytes())
        if f % 150 == 0:
            print(f"  {t:5.1f}s / {dur:.1f}s", file=sys.stderr)

    enc.stdin.close()
    enc.wait()
    dec.kill()
    print("listo:", args.salida, file=sys.stderr)


if __name__ == "__main__":
    main()
