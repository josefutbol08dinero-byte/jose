"""Renderiza la muestra 2D: titulo, 5 escenas con foto + mapa + rotulos, creditos."""
import json, math, pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 30
BASE = pathlib.Path(sys.argv[1])          # carpeta muestra/
OUT = pathlib.Path(sys.argv[2])           # mp4 final
MAXF = int(sys.argv[3]) if len(sys.argv) > 3 else None   # limite de frames (pruebas)
GOLD, INK, NAVY = (242, 184, 75), (11, 16, 32), (27, 42, 65)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
font = lambda p, s: ImageFont.truetype(p, s)

scenes_txt = json.loads((BASE / "escenas.json").read_text())
credits = json.loads((BASE / "fotos/credits.json").read_text())
adur = [float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", str(BASE / f"audio/escena{i}.mp3")]).strip()) for i in range(1, 6)]

ease = lambda x: 1 - (1 - min(max(x, 0), 1)) ** 3
lerp = lambda a, b, x: a + (b - a) * x

# ---------- linea de tiempo ----------
TITLE_D, XF, END_D = 3.0, 0.5, 5.0
cfg = [  # foto, zoom0, zoom1, pan0, pan1 (0..1), kicker, dato, lugar de mapa
 ("foto2.jpg", 1.00, 1.10, 0.30, 0.65, "NEPAL", "8 de las 14 cumbres de más de 8.000 m"),
 ("foto3.jpg", 1.00, 1.04, 0.10, 0.90, "ANNAPURNA I", "8.091 m · primera cumbre de 8.000 m escalada (1950)"),
 ("foto5.jpg", 1.10, 1.00, 0.55, 0.15, "POKHARA", "La ciudad al pie de la cordillera"),
 ("foto4.jpg", 1.00, 1.12, 0.60, 0.35, "CIRCUITO DEL ANNAPURNA", "Aldeas de montaña y yaks de carga"),
 ("foto1.jpg", 1.12, 1.00, 0.70, 0.30, "THORONG LA", "5.416 m · el punto más alto del circuito"),
]
starts, t = [], TITLE_D - XF
for d in adur:
    starts.append(t); t += d + 1.4 - XF
END_S = t
TOTAL = END_S + END_D
VOICE_AT = [s + 0.6 for s in starts]

# ---------- audio ----------
inputs, filt = [], []
for i in range(5):
    inputs += ["-i", str(BASE / f"audio/escena{i+1}.mp3")]
    ms = int(VOICE_AT[i] * 1000)
    filt.append(f"[{i}:a]adelay={ms}|{ms},volume=1.6[a{i}]")
pad = (f"sine=f=110:d={TOTAL},volume=0.5[p1];sine=f=165:d={TOTAL},volume=0.35[p2];"
       f"sine=f=220:d={TOTAL},volume=0.25[p3];[p1][p2][p3]amix=inputs=3:normalize=0,lowpass=f=500,"
       f"volume=0.08,afade=t=in:d=2,afade=t=out:st={TOTAL-2.5}:d=2.5[pad]")
mix = "".join(f"[a{i}]" for i in range(5)) + "[pad]amix=inputs=6:normalize=0:duration=longest[aout]"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex",
                ";".join(filt) + ";" + pad + ";" + mix, "-map", "[aout]", "-t", f"{TOTAL}",
                "-ar", "44100", str(BASE / "mezcla.wav")], check=True)

# ---------- recursos ----------
photos = {}
for f in {c[0] for c in cfg}:
    im = Image.open(BASE / "fotos" / f).convert("RGB")
    s = max(W / im.width, H / im.height)
    if im.width > 3200: im = im.resize((3200, int(im.height * 3200 / im.width)), Image.LANCZOS)
    photos[f] = im

yy, xx = np.mgrid[0:H, 0:W]
vig = (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) ** 0.5
a_v = np.clip((vig - 0.55) * 0.9, 0, 0.55)
a_b = np.clip((yy - H * 0.55) / (H * 0.45), 0, 1) ** 1.6 * 0.78
alpha = np.clip(1 - (1 - a_v) * (1 - a_b), 0, 1)
shade = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (alpha * 255).astype(np.uint8)]), "RGBA")

# mapa esquematico de Nepal (lon, lat) aproximado, solo ilustrativo
NEPAL = [(80.06,28.83),(80.55,29.13),(81.0,29.85),(81.3,30.15),(81.9,30.35),(82.5,30.0),(83.2,29.65),
 (83.9,29.3),(84.6,28.9),(85.2,28.3),(86.0,27.95),(87.0,27.9),(88.2,27.85),(88.0,26.4),(86.0,26.45),
 (84.0,27.3),(82.7,27.5),(81.7,28.0),(80.6,28.5)]
PLACES = {"nepal": (83.9, 28.4), "annapurna": (83.82, 28.60), "pokhara": (83.99, 28.21),
          "besisahar": (84.42, 28.23), "manang": (84.02, 28.66), "thorong": (83.94, 28.79)}

def proj(lon, lat, box):
    x0, y0, bw, bh = box
    sx = bw / (8.5 * 0.883); sy = bh / 4.4
    s = min(sx, sy)
    ox = x0 + (bw - 8.5 * 0.883 * s) / 2; oy = y0 + (bh - 4.4 * s) / 2
    return ox + (lon - 79.9) * 0.883 * s, oy + (30.5 - lat) * s

def draw_map(d, box, reveal=1.0, mark=None, route=None, pulse=0.0, stroke=(255, 255, 255, 235), fill=True):
    pts = [proj(lo, la, box) for lo, la in NEPAL]
    n = max(2, int(len(pts) * reveal) + 1)
    if fill and reveal >= 1: d.polygon(pts, fill=(242, 184, 75, 60))
    d.line(pts[:n] + ([pts[0]] if reveal >= 1 else []), fill=stroke, width=3, joint="curve")
    if route:
        rp = [proj(*PLACES[k], box) for k in route[0]]
        m = route[1]; seg = (len(rp) - 1) * m; k = min(int(seg), len(rp) - 2); f = seg - k
        cur = (lerp(rp[k][0], rp[k+1][0], f), lerp(rp[k][1], rp[k+1][1], f))
        d.line(rp[:k+1] + [cur], fill=GOLD + (255,), width=5, joint="curve")
        mark_xy = cur
    elif mark:
        mark_xy = proj(*PLACES[mark], box)
    else:
        mark_xy = None
    if mark_xy:
        r = 7 + 14 * pulse
        d.ellipse([mark_xy[0]-r, mark_xy[1]-r, mark_xy[0]+r, mark_xy[1]+r], outline=GOLD + (int(220*(1-pulse)),), width=3)
        d.ellipse([mark_xy[0]-7, mark_xy[1]-7, mark_xy[0]+7, mark_xy[1]+7], fill=GOLD + (255,))

def wrap(text, fnt, maxw, d):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=fnt) <= maxw: cur = test
        else: lines.append(cur); cur = w
    return lines + [cur]

def text_shadow(d, xy, s, fnt, fill, a=255):
    x, y = xy
    d.text((x + 2, y + 3), s, font=fnt, fill=(0, 0, 0, int(a * 0.7)))
    d.text((x, y), s, font=fnt, fill=fill[:3] + (a,))

# ---------- escenas ----------
def title_card(t):
    img = Image.new("RGB", (W, H), INK)
    g = np.linspace(0, 1, H)[:, None, None]
    arr = (np.array(INK) * (1 - g) + np.array(NAVY) * g) * np.ones((H, W, 3))
    img = Image.fromarray(arr.astype(np.uint8))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    draw_map(d, (980, 160, 780, 760), reveal=ease(t / 1.8), fill=True, stroke=(255, 255, 255, 220))
    a = int(255 * ease((t - 0.6) / 0.8)); off = int(30 * (1 - ease((t - 0.6) / 0.8)))
    text_shadow(d, (140, 380 + off), "NEPAL", font(FB, 190), (255, 255, 255), a)
    a2 = int(255 * ease((t - 1.3) / 0.8))
    d.rectangle([146, 610, 146 + int(520 * ease((t - 1.1) / 0.9)), 616], fill=GOLD + (255,))
    text_shadow(d, (146, 640), "Annapurna · Pokhara · Thorong La", font(FR, 44), (230, 230, 230), a2)
    text_shadow(d, (146, 980), "MUESTRA DE ESTILO · narración generada con IA", font(FR, 26), GOLD, a2)
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")

def photo_scene(i, t, dur):
    f, z0, z1, p0, p1, kicker, dato = cfg[i]
    im = photos[f]; s0 = max(W / im.width, H / im.height)
    k = t / dur; z = lerp(z0, z1, k); p = lerp(p0, p1, k)
    cw, ch = W / (s0 * z), H / (s0 * z)
    x0 = (im.width - cw) * p; y0 = (im.height - ch) * 0.5
    frame = im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)).convert("RGBA")
    frame = Image.alpha_composite(frame, shade)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # mapa (esquina sup. der.)
    ca = ease(t / 0.6) * ease((dur - t) / 0.4)
    card = Image.new("RGBA", (460, 330), (11, 16, 32, int(170 * ca)))
    ov.alpha_composite(card, (W - 96 - 460, 80))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(layer)
    box = (W - 96 - 440, 100, 420, 290); pulse = (t * 0.9) % 1.0
    if i == 0: draw_map(dl, box, mark="annapurna", pulse=pulse)
    elif i == 1: draw_map(dl, box, mark="annapurna", pulse=pulse)
    elif i == 2: draw_map(dl, box, mark="pokhara", pulse=pulse)
    elif i == 3: draw_map(dl, box, route=(["besisahar", "manang"], ease(t / dur)), pulse=pulse)
    else: draw_map(dl, box, route=(["besisahar", "manang", "thorong"], ease(t / dur)), pulse=pulse)
    if ca < 1: layer.putalpha(layer.getchannel("A").point(lambda v: int(v * ca)))
    ov.alpha_composite(layer)
    # rotulo
    ta = ease((t - 0.35) / 0.6) * ease((dur - t) / 0.4); off = int(40 * (1 - ease((t - 0.35) / 0.6)))
    d.rectangle([96, 720 + off, 96 + int(10 * 1 + 0), 830 + off], fill=GOLD + (int(255 * ta),))
    text_shadow(d, (126, 716 + off), kicker, font(FB, 34), GOLD, int(255 * ta))
    text_shadow(d, (126, 762 + off), dato, font(FB, 56), (255, 255, 255), int(255 * ta))
    # subtitulos (narracion)
    local = t - 0.6
    if 0 <= local <= adur[i] + 0.4:
        fnt = font(FR, 40); lines = wrap(scenes_txt[i], fnt, 1500, d)
        y = 935 - (len(lines) - 1) * 26
        for ln in lines:
            w = d.textlength(ln, font=fnt)
            text_shadow(d, ((W - w) / 2, y), ln, fnt, (255, 255, 255), 255); y += 52
    return Image.alpha_composite(frame, ov).convert("RGB")

def end_card(t):
    arr = np.array(INK)[None, None, :] * np.ones((H, W, 3)); img = Image.fromarray(arr.astype(np.uint8))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    a = int(255 * ease(t / 0.8))
    text_shadow(d, (140, 120), "Créditos de las fotos", font(FB, 56), (255, 255, 255), a)
    d.rectangle([146, 200, 146 + 360, 205], fill=GOLD + (a,))
    y = 250
    for c in credits:
        art = c["artist"][:46]
        text_shadow(d, (146, y), f"{art}  ·  {c['license']}", font(FR, 34), (225, 225, 225), a)
        text_shadow(d, (146, y + 42), "commons.wikimedia.org · " + c["title"][5:60], font(FR, 22), (150, 160, 175), a)
        y += 110
    text_shadow(d, (146, 940), "Narración: Fish Audio (voz sintética) · Animación: render 2D propio", font(FR, 26), GOLD, a)
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")

def frame_at(T):
    layers = [(0.0, TITLE_D, lambda t: title_card(t))]
    for i in range(5):
        layers.append((starts[i], adur[i] + 1.4, (lambda i: lambda t: photo_scene(i, t, adur[i] + 1.4))(i)))
    layers.append((END_S, END_D, end_card))
    cur = [(s, d, fn) for s, d, fn in layers if s <= T < s + d]
    base = cur[0][2](T - cur[0][0])
    if len(cur) > 1:
        s, d, fn = cur[1]
        base = Image.blend(base, fn(T - s), ease((T - s) / XF))
    if T < 0.4: base = Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), base, T / 0.4)
    if T > TOTAL - 0.6: base = Image.blend(base, Image.new("RGB", (W, H), (0, 0, 0)), (T - (TOTAL - 0.6)) / 0.6)
    pb = ImageDraw.Draw(base); pb.rectangle([0, H - 6, int(W * T / TOTAL), H], fill=GOLD)
    return base

n = int(TOTAL * FPS) if MAXF is None else MAXF
OUT.parent.mkdir(parents=True, exist_ok=True)
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
    "-r", str(FPS), "-i", "-", "-i", str(BASE / "mezcla.wav"), "-c:v", "libx264", "-preset", "medium", "-crf", "23",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(OUT)],
    stdin=subprocess.PIPE)
for k in range(n):
    ff.stdin.write(frame_at(k / FPS).tobytes())
    if k % 150 == 0: print(f"frame {k}/{n}", flush=True)
ff.stdin.close(); ff.wait()
print("listo", OUT, f"{TOTAL:.1f}s")
