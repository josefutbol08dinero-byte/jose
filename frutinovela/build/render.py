"""Frutinovela "Corazón de Fresa" - Escena 1 (prueba).

Dibuja y anima la escena con PIL, mezcla voces + música con numpy
y arma el MP4 con ffmpeg. Uso: python3 render.py
"""
import math
import os
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.dirname(HERE)
FPS = 24
OW, OH = 720, 1280          # salida vertical 9:16
W, H = 1440, 2560           # lienzo de dibujo (2x)
SR = 44100
DURATION = 16.0

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

# Tiempos (segundos)
T_FRESA, T_MANGO, T_PINA = 1.5, 5.9, 9.05
HITS = [13.3, 13.9, 14.5]


# ---------------------------------------------------------------- audio
def read_wav(path):
    with wave.open(path) as w:
        sr = w.getframerate()
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
        if w.getnchannels() == 2:
            data = data.reshape(-1, 2).mean(axis=1)
    data = data.astype(np.float32) / 32768.0
    if sr != SR:
        idx = np.linspace(0, len(data) - 1, int(len(data) * SR / sr))
        data = np.interp(idx, np.arange(len(data)), data)
    return data


def brass(freq, dur, amp=0.25):
    t = np.arange(int(dur * SR)) / SR
    sig = sum(np.sin(2 * np.pi * freq * k * t + 0.3 * np.sin(2 * np.pi * 5 * t)) / k ** 1.2
              for k in range(1, 9))
    env = np.minimum(1, t / 0.02) * np.exp(-t / (dur * 0.55))
    return amp * sig * env


def timpani(dur, amp=0.6):
    t = np.arange(int(dur * SR)) / SR
    f = 65 * (1 + 0.4 * np.exp(-t * 25))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.5)
    noise = np.random.default_rng(1).normal(0, 1, len(t)) * np.exp(-t * 30) * 0.3
    return amp * (body + noise)


def chord(root, dur, amp):
    out = np.zeros(int(dur * SR))
    for ratio in (1, 1.189, 1.498, 2):      # acorde menor + octava
        out += brass(root * ratio, dur, amp)
    return out


def build_audio():
    n = int(DURATION * SR)
    mix = np.zeros(n)
    t = np.arange(n) / SR
    # Colchón de cuerdas con trémolo (tensión de telenovela)
    pad_env = np.clip(t / 1.0, 0, 1) * np.clip((13.3 - t) / 0.3, 0, 1)
    trem = 0.6 + 0.4 * np.sin(2 * np.pi * 7 * t)
    for f in (110.0, 130.8, 164.8, 220.0):
        mix += 0.035 * np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 0.3 * t)) * pad_env * trem

    voices = {}
    for name, start in (("fresa", T_FRESA), ("mango", T_MANGO), ("pina", T_PINA)):
        v = read_wav(os.path.join(HERE, f"{name}.wav"))
        v = v / (np.abs(v).max() + 1e-9) * 0.8
        s = int(start * SR)
        e = min(n, s + len(v))
        mix[s:e] += v[: e - s]
        voices[name] = (start, v)

    # ¡Dun dun DUNNN!
    for i, (ht, root) in enumerate(zip(HITS, (146.8, 138.6, 110.0))):
        dur = 0.55 if i < 2 else 1.5
        s = int(ht * SR)
        seg = chord(root, dur, 0.09)
        tp = timpani(min(dur, 1.0), 0.35 if i < 2 else 0.55)
        seg[: len(tp)] += tp
        e = min(n, s + len(seg))
        mix[s:e] += seg[: e - s]

    mix = mix / (np.abs(mix).max() + 1e-9) * 0.9
    out = os.path.join(HERE, "mix.wav")
    with wave.open(out, "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    return out, voices


def mouth_curve(voices, name, tt):
    start, v = voices[name]
    i = int((tt - start) * SR)
    if i < 0 or i >= len(v):
        return 0.0
    win = v[max(0, i - 600): i + 600]
    return float(min(1.0, np.sqrt(np.mean(win ** 2)) * 6))


# ---------------------------------------------------------------- dibujo
def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def draw_face(d, cx, cy, s, mouth=0.0, mood="neutral", lashes=False,
              blink=False, look=0.0, tears=0.0, tt=0.0, lips=None):
    ex = s * 0.32
    ey = cy - s * 0.12
    er = s * 0.17
    for side in (-1, 1):
        x = cx + side * ex
        if blink:
            d.line([x - er, ey, x + er, ey], fill="black", width=max(2, int(s * 0.03)))
        else:
            d.ellipse([x - er, ey - er * 1.2, x + er, ey + er * 1.2], fill="white", outline="black",
                      width=max(2, int(s * 0.02)))
            pr = er * 0.55
            px = x + look * er * 0.4
            d.ellipse([px - pr, ey - pr, px + pr, ey + pr], fill=(40, 25, 15))
            d.ellipse([px - pr * 0.35 + pr * 0.3, ey - pr * 0.6, px + pr * 0.35 + pr * 0.3,
                       ey + pr * 0.1 - pr * 0.6 + pr * 0.35], fill="white")
        if lashes:
            for k in range(3):
                a = math.radians(-60 - k * 30) if side < 0 else math.radians(-120 + k * 30)
                a = math.radians(-150 + k * 25) if side < 0 else math.radians(-30 - k * 25)
                x0 = x + math.cos(a) * er
                y0 = ey + math.sin(a) * er * 1.2
                d.line([x0, y0, x0 + math.cos(a) * er * 0.5, y0 + math.sin(a) * er * 0.5],
                       fill="black", width=max(2, int(s * 0.025)))
        # cejas
        by = ey - er * 1.6
        if mood == "evil":
            p = [x - side * er * 1.1, by + er * 0.4, x + side * er * 0.9, by - er * 0.3]
        elif mood == "sad":
            p = [x - side * er * 1.1, by - er * 0.3, x + side * er * 0.9, by + er * 0.4]
        elif mood == "panic":
            p = [x - er, by - er * 0.5, x + er, by - er * 0.5]
        else:
            p = [x - er, by, x + er, by - er * 0.15]
        d.line(p, fill=(60, 30, 10), width=max(3, int(s * 0.04)))
        # lágrimas
        if tears > 0:
            for k in range(3):
                ph = (tt * 1.3 + k / 3.0) % 1.0
                tx = x + side * er * 0.3
                ty = ey + er * 1.2 + ph * s * 0.9 * tears
                tr = s * 0.045
                d.ellipse([tx - tr, ty - tr * 1.4, tx + tr, ty + tr], fill=(120, 190, 255),
                          outline=(70, 140, 220))
    # boca
    my = cy + s * 0.28
    mw = s * 0.26
    if mouth > 0.05:
        mh = s * 0.05 + mouth * s * 0.22
        d.ellipse([cx - mw * 0.8, my - mh / 2, cx + mw * 0.8, my + mh / 2], fill=(90, 10, 20),
                  outline=lips or "black", width=max(3, int(s * 0.035)))
    else:
        if mood in ("sad", "panic"):
            d.arc([cx - mw, my, cx + mw, my + s * 0.25], 200, 340, fill=lips or "black",
                  width=max(3, int(s * 0.035)))
        else:
            d.arc([cx - mw, my - s * 0.2, cx + mw, my + s * 0.05], 20, 160, fill=lips or "black",
                  width=max(3, int(s * 0.04)))


def strawberry_poly(cx, cy, s):
    left, right = [], []
    for k in range(41):
        u = k / 40
        y = cy - 0.85 * s + u * 1.9 * s
        hw = s * 1.0 * (1 - u) ** 0.8 * min(1, u * 5) ** 0.45
        left.append((cx - hw, y))
        right.append((cx + hw, y))
    return left + right[::-1]


def draw_strawberry(d, cx, cy, s, **face):
    # brazos
    tt = face.get("tt", 0)
    hand_mouth = face.pop("hand_mouth", 0.0)
    arm_c = (180, 30, 40)
    hx, hy = cx + s * 0.95, cy + s * 0.5
    if hand_mouth > 0:
        hx = hx + (cx + s * 0.25 - hx) * hand_mouth
        hy = hy + (cy + s * 0.45 - hy) * hand_mouth
    d.line([cx - s * 0.75, cy + s * 0.15, cx - s * 1.05, cy + s * 0.75], fill=arm_c, width=int(s * 0.07))
    d.ellipse([cx - s * 1.13, cy + s * 0.68, cx - s * 0.97, cy + s * 0.84], fill=arm_c)
    d.polygon(strawberry_poly(cx, cy, s), fill=(222, 32, 52), outline=(140, 10, 25))
    # brillo
    d.ellipse([cx - s * 0.6, cy - s * 0.6, cx - s * 0.3, cy - s * 0.2], fill=(245, 90, 100))
    # semillas
    for row in range(9):
        for col in range(-5, 6):
            x = cx + col * s * 0.17 + (row % 2) * s * 0.085
            y = cy - s * 0.55 + row * s * 0.2
            poly = strawberry_poly(cx, cy, s * 0.92)
            ys = [p[1] for p in poly]
            u = (y - (cy - 0.85 * s * 0.92)) / (1.9 * s * 0.92)
            if not 0.05 < u < 0.95:
                continue
            hw = s * 0.92 * (1 - u) ** 0.8 * min(1, u * 5) ** 0.45
            if abs(x - cx) > hw * 0.85:
                continue
            if abs(x - cx) < s * 0.55 and -s * 0.35 < y - cy < s * 0.5:
                continue  # zona de la cara
            d.ellipse([x - s * 0.025, y - s * 0.04, x + s * 0.025, y + s * 0.04], fill=(255, 220, 90))
    # hojas
    for k in range(7):
        a = math.radians(-180 + k * 30)
        tip = (cx + math.cos(a) * s * 0.75, cy - s * 0.8 + math.sin(a) * s * 0.35 - s * 0.05)
        d.polygon([(cx - s * 0.12, cy - s * 0.78), tip, (cx + s * 0.12, cy - s * 0.78)], fill=(40, 150, 50),
                  outline=(20, 90, 30))
    d.rectangle([cx - s * 0.04, cy - s * 1.05, cx + s * 0.04, cy - s * 0.8], fill=(30, 110, 40))
    draw_face(d, cx, cy, s, lashes=True, **face)
    # collar de perlas
    for k in range(11):
        a = math.radians(200 + k * 14)
        x = cx + math.cos(a) * s * 0.55
        y = cy + s * 0.62 - math.sin(a) * s * 0.1 - s * 0.05
        d.ellipse([x - s * 0.045, y - s * 0.045, x + s * 0.045, y + s * 0.045], fill=(250, 248, 240),
                  outline=(190, 185, 170))
    # mano a la boca (al final para quedar encima)
    d.line([cx + s * 0.75, cy + s * 0.15, hx, hy], fill=arm_c, width=int(s * 0.07))
    d.ellipse([hx - s * 0.1, hy - s * 0.1, hx + s * 0.1, hy + s * 0.1], fill=arm_c, outline=(140, 10, 25))


def draw_mango(d, cx, cy, s, hand=None, **face):
    # cuerpo de traje
    d.rounded_rectangle([cx - s * 0.75, cy + s * 0.75, cx + s * 0.75, cy + s * 1.7], radius=int(s * 0.3),
                        fill=(25, 25, 45))
    d.polygon([(cx - s * 0.2, cy + s * 0.75), (cx, cy + s * 1.3), (cx + s * 0.2, cy + s * 0.75)],
              fill="white")
    d.polygon([(cx - s * 0.18, cy + s * 0.82), (cx, cy + s * 0.92), (cx - s * 0.18, cy + s * 1.02)], fill=(170, 0, 30))
    d.polygon([(cx + s * 0.18, cy + s * 0.82), (cx, cy + s * 0.92), (cx + s * 0.18, cy + s * 1.02)], fill=(170, 0, 30))
    # mango
    for k, col in enumerate([(200, 70, 20), (240, 140, 30), (250, 190, 50)]):
        r = 1 - k * 0.08
        d.ellipse([cx - s * 0.78 * r, cy - s * 0.95 * r + k * s * 0.05, cx + s * 0.78 * r,
                   cy + s * 0.95 * r + k * s * 0.05], fill=col)
    d.ellipse([cx + s * 0.15, cy - s * 0.7, cx + s * 0.45, cy - s * 0.35], fill=(255, 225, 120))
    d.line([cx, cy - s * 0.93, cx + s * 0.05, cy - s * 1.15], fill=(90, 60, 20), width=int(s * 0.06))
    d.ellipse([cx + s * 0.05, cy - s * 1.25, cx + s * 0.5, cy - s * 1.05], fill=(50, 150, 50))
    draw_face(d, cx, cy, s, **face)
    # bigote de galán
    my = cy + s * 0.15
    for side in (-1, 1):
        d.chord([cx + (side < 0) * -s * 0.32, my - s * 0.08, cx + (side > 0) * s * 0.32, my + s * 0.1],
                180, 360, fill=(50, 25, 10))
    # brazo
    if hand:
        d.line([cx + s * 0.6, cy + s * 0.95, hand[0], hand[1]], fill=(25, 25, 45), width=int(s * 0.16))
        d.ellipse([hand[0] - s * 0.1, hand[1] - s * 0.1, hand[0] + s * 0.1, hand[1] + s * 0.1],
                  fill=(240, 140, 30))


def draw_pina(d, cx, cy, s, hand=None, canvas=None, **face):
    # vestido
    d.polygon([(cx - s * 0.5, cy + s * 0.8), (cx + s * 0.5, cy + s * 0.8), (cx + s * 0.9, cy + s * 1.7),
               (cx - s * 0.9, cy + s * 1.7)], fill=(120, 30, 140))
    # corona
    for k in range(9):
        a = math.radians(-160 + k * 17.5)
        tip = (cx + math.cos(a) * s * 0.7, cy - s * 0.9 + math.sin(a) * s * 0.85)
        d.polygon([(cx - s * 0.18, cy - s * 0.8), tip, (cx + s * 0.18, cy - s * 0.8)], fill=(40, 140, 60),
                  outline=(20, 90, 40))
    # cuerpo con patrón
    body = Image.new("L", (int(s * 1.6) + 4, int(s * 1.9) + 4), 0)
    ImageDraw.Draw(body).ellipse([2, 2, s * 1.6, s * 1.9], fill=255)
    tex = Image.new("RGB", body.size, (240, 185, 40))
    td = ImageDraw.Draw(tex)
    step = s * 0.22
    for k in range(-12, 14):
        td.line([k * step, 0, k * step + s * 1.9, s * 1.9], fill=(190, 120, 20), width=max(2, int(s * 0.03)))
        td.line([k * step, 0, k * step - s * 1.9, s * 1.9], fill=(190, 120, 20), width=max(2, int(s * 0.03)))
    face_r = [s * 0.25, s * 0.45, s * 1.35, s * 1.35]
    td.ellipse(face_r, fill=(245, 200, 70))
    canvas.paste(tex, (int(cx - s * 0.8), int(cy - s * 0.95)), body)
    draw_face(d, cx, cy, s, lashes=True, lips=(200, 0, 60), **face)
    # aretes
    for side in (-1, 1):
        x = cx + side * s * 0.78
        d.ellipse([x - s * 0.06, cy + s * 0.05, x + s * 0.06, cy + s * 0.17], fill=(255, 215, 0))
    if hand:
        d.line([cx - s * 0.55, cy + s * 0.95, hand[0], hand[1]], fill=(240, 185, 40), width=int(s * 0.1))
        d.ellipse([hand[0] - s * 0.09, hand[1] - s * 0.09, hand[0] + s * 0.09, hand[1] + s * 0.09],
                  fill=(240, 185, 40))


def draw_background(tt):
    img = Image.new("RGB", (W, H), (110, 20, 35))
    d = ImageDraw.Draw(img)
    # papel tapiz
    for x in range(0, W, 90):
        d.rectangle([x, 0, x + 45, 1750], fill=(125, 28, 42))
    for y in range(120, 1700, 260):
        for x in range(45, W, 180):
            d.ellipse([x - 18, y - 18, x + 18, y + 18], outline=(200, 160, 60), width=4)
    # piso
    for y in range(1750, H, 40):
        k = (y - 1750) / (H - 1750)
        d.rectangle([0, y, W, y + 40], fill=(int(90 + 40 * k), int(50 + 25 * k), int(25 + 10 * k)))
    for x in range(-2000, W + 2000, 160):
        d.line([W / 2 + (x - W / 2) * 0.35, 1750, x, H], fill=(70, 40, 20), width=3)
    # alfombra
    d.polygon([(450, 1850), (1250, 1850), (1440, 2450), (250, 2450)], fill=(150, 15, 30), outline=(220, 180, 60))
    # cortinas
    for side in (0, 1):
        x0 = 0 if side == 0 else W - 230
        for k in range(5):
            xx = x0 + k * 46
            d.rectangle([xx, 0, xx + 46, 1800], fill=(170 - (k % 2) * 30, 10, 25))
        d.rectangle([x0, 0, x0 + 230, 60], fill=(210, 170, 50))
    # cuadro
    d.rectangle([560, 320, 880, 720], fill=(200, 160, 50))
    d.rectangle([585, 345, 855, 695], fill=(40, 70, 50))
    d.ellipse([650, 420, 790, 600], fill=(60, 180, 80))  # retrato de una sandía (Doña Sandía)
    d.ellipse([665, 435, 775, 585], fill=(230, 60, 70))
    # puerta (izquierda)
    d.rectangle([250, 780, 640, 1760], fill=(60, 30, 15))
    d.rectangle([275, 800, 615, 1760], fill=(250, 230, 180))  # luz del pasillo
    d.polygon([(275, 800), (420, 860), (420, 1720), (275, 1760)], fill=(100, 55, 25))  # hoja abierta
    d.ellipse([395, 1260, 415, 1280], fill=(230, 190, 60))
    # candelabro con brillo titilante
    glow = 0.85 + 0.15 * math.sin(tt * 9)
    cx = W / 2 + 60
    d.line([cx, 0, cx, 170], fill=(200, 160, 50), width=8)
    d.arc([cx - 260, 110, cx + 260, 330], 0, 180, fill=(220, 180, 60), width=12)
    for k in range(-3, 4):
        x = cx + k * 80
        y = 230 + abs(k) * -18 + 40
        r = 26 * glow
        d.ellipse([x - r * 1.8, y - 70 - r * 1.8, x + r * 1.8, y - 70 + r * 1.8], fill=(255, 220, 140))
        d.rectangle([x - 8, y - 70, x + 8, y], fill=(250, 245, 230))
        d.ellipse([x - 10, y - 100, x + 10, y - 70], fill=(255, 250, 200))
        for j in range(3):
            d.ellipse([x - 6, y + 10 + j * 22, x + 6, y + 26 + j * 22], fill=(220, 240, 255))
    # sofá
    d.rounded_rectangle([700, 1350, 1400, 1700], radius=60, fill=(150, 10, 30))
    d.rounded_rectangle([660, 1500, 1440, 1780], radius=50, fill=(175, 20, 40))
    d.rectangle([700, 1780, 730, 1840], fill=(200, 160, 50))
    d.rectangle([1370, 1780, 1400, 1840], fill=(200, 160, 50))
    return img


# Posiciones en el lienzo
FRESA = (430, 1950, 330)
MANGO = (880, 1320, 165)
PINA = (1200, 1320, 160)


def scene(tt, voices):
    img = draw_background(tt)
    d = ImageDraw.Draw(img)

    # --- Mango y Piña
    mango_mouth = mouth_curve(voices, "mango", tt)
    pina_mouth = mouth_curve(voices, "pina", tt)
    caught = tt > T_FRESA + 0.4
    jump = 0.0
    if tt > T_MANGO - 0.2:
        jump = ease((tt - (T_MANGO - 0.2)) / 0.35) * 70 + math.sin(tt * 30) * 6 * (tt < T_PINA)
    mx, my, ms = MANGO[0], MANGO[1] - jump, MANGO[2]
    px, py, ps = PINA
    hands_together = tt < T_MANGO - 0.2
    meet = (1040, 1500)
    mango_hand = meet if hands_together else (mx + ms * 1.0, my + ms * 0.3 - 40 * math.sin(tt * 12))
    pina_hand = meet if hands_together else (px - ps * 0.9, py + ps * 1.25)
    mango_mood = "panic" if caught else "neutral"
    pina_mood = "evil" if tt > T_PINA - 0.3 else ("panic" if caught else "neutral")
    draw_pina(d, px, py, ps, hand=pina_hand, canvas=img, mouth=pina_mouth, mood=pina_mood,
              look=-1 if caught else -0.6, blink=(int(tt * 10) % 37 == 0), tt=tt)
    draw_mango(d, mx, my, ms, hand=mango_hand, mouth=mango_mouth, mood=mango_mood,
               look=-1 if caught else 0.8, blink=(int(tt * 10) % 41 == 0), tt=tt)

    # --- Fresa
    fresa_mouth = mouth_curve(voices, "fresa", tt)
    hand_mouth = 0.0
    if tt < T_FRESA:
        hand_mouth = ease(tt / T_FRESA) * 0.9
    elif tt < T_FRESA + 4.1:
        hand_mouth = 0.0
    else:
        hand_mouth = ease((tt - T_FRESA - 4.1) / 0.5)
    enter = 1 - ease((tt - 0.0) / 1.0)
    fx = FRESA[0] - enter * 200
    tears = ease((tt - T_FRESA) / 1.5)
    draw_strawberry(d, fx, FRESA[1], FRESA[2], mouth=fresa_mouth, mood="sad", look=1,
                    tears=tears, tt=tt, hand_mouth=hand_mouth if fresa_mouth < 0.1 else 0.0,
                    blink=False)
    return img


def camera(tt):
    """Devuelve (centro_x, centro_y, zoom, sacudida)."""
    fcx, fcy = FRESA[0], FRESA[1] - 60
    if tt < 5.8:
        k = ease((tt - 1.2) / 4.6)
        return (W / 2 + (fcx + 150 - W / 2) * k, H / 2 + (fcy - H / 2) * k, 1.0 + 0.35 * k, 0)
    if tt < 9.0:
        k = ease((tt - 5.8) / 0.25)
        return (MANGO[0] + 40, MANGO[1] + 120, 1.0 + 1.1 * k, 8)
    if tt < 13.2:
        k = (tt - 9.0) / 4.2
        return (PINA[0] - 40, PINA[1] + 100, 2.1 + 0.4 * k, 0)
    zooms = [1.5, 2.3, 3.4]
    z = 1.2
    for h, zz in zip(HITS, zooms):
        if tt >= h:
            z = zz
    return (fcx, fcy, z, 14 if any(0 <= tt - h < 0.15 for h in HITS) else 0)


def crop(img, cam, tt):
    cx, cy, z, shake = cam
    cw, ch = W / z, H / z
    if shake:
        cx += math.sin(tt * 90) * shake * 2
        cy += math.cos(tt * 77) * shake * 2
    cx = min(max(cx, cw / 2), W - cw / 2)
    cy = min(max(cy, ch / 2), H - ch / 2)
    box = (int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))
    return img.crop(box).resize((OW, OH), Image.LANCZOS)


def outlined_text(d, xy, text, font, fill="white", anchor="mm", stroke=4):
    d.text(xy, text, font=font, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill="black")


SUBS = [
    (T_FRESA, T_FRESA + 4.1, "FRESA VALENTINA", (255, 120, 140),
     ["¡Alejandro! ¿Cómo pudiste...", "con mi propia hermana?"]),
    (T_MANGO, T_MANGO + 3.0, "MANGO ALEJANDRO", (255, 190, 60),
     ["¡Fresa, mi amor!", "¡No es lo que parece!"]),
    (T_PINA, T_PINA + 4.1, "PIÑA MERCEDES", (255, 230, 90),
     ["Ay, hermanita... siempre fuiste", "la más ácida de la familia."]),
]


def title_frame(tt):
    img = Image.new("RGB", (OW, OH), (90, 0, 20))
    d = ImageDraw.Draw(img)
    for r in range(600, 0, -20):
        c = int(90 + (600 - r) / 600 * 80)
        d.ellipse([OW / 2 - r, OH / 2 - r, OW / 2 + r, OH / 2 + r], fill=(c, 0, 25 + c // 6))
    a = ease(tt / 0.5)
    f1 = ImageFont.truetype(FONT_SERIF, int(70 + 6 * a))
    f2 = ImageFont.truetype(FONT_SERIF, 34)
    outlined_text(d, (OW / 2, OH / 2 - 80), "Corazón", f1, fill=(255, 215, 90))
    outlined_text(d, (OW / 2, OH / 2 + 10), "de Fresa", f1, fill=(255, 215, 90))
    outlined_text(d, (OW / 2, OH / 2 + 110), "Capítulo 1: La Traición", f2, fill="white", stroke=3)
    return img


def frame(tt, voices):
    if tt < 1.2:
        return title_frame(tt)
    img = crop(scene(tt, voices), camera(tt), tt)
    d = ImageDraw.Draw(img)
    for s0, s1, who, col, lines in SUBS:
        if s0 - 0.1 <= tt <= s1 + 0.2:
            fn = ImageFont.truetype(FONT_B, 26)
            fl = ImageFont.truetype(FONT_B, 34)
            outlined_text(d, (OW / 2, OH - 230), who, fn, fill=col, stroke=3)
            for i, line in enumerate(lines):
                outlined_text(d, (OW / 2, OH - 180 + i * 46), line, fl)
    if tt >= HITS[0]:
        # destello rojo en cada golpe
        for h in HITS:
            if 0 <= tt - h < 0.25:
                a = int(110 * (1 - (tt - h) / 0.25))
                img = Image.blend(img, Image.new("RGB", img.size, (200, 0, 30)), a / 255)
        d = ImageDraw.Draw(img)
        if tt >= HITS[2] + 0.4:
            k = ease((tt - HITS[2] - 0.4) / 0.4)
            f = ImageFont.truetype(FONT_SERIF, 64)
            outlined_text(d, (OW / 2, OH - 200), "Continuará...", f,
                          fill=(255, 215, int(90 * k)), stroke=5)
    # viñeta
    return img


def main():
    audio, voices = build_audio()
    frames_dir = os.path.join(HERE, "frames")
    os.makedirs(frames_dir, exist_ok=True)
    total = int(DURATION * FPS)
    vignette = Image.new("L", (OW, OH), 0)
    ImageDraw.Draw(vignette).ellipse([-120, -80, OW + 120, OH + 80], fill=255)
    vignette = vignette.filter(ImageFilter.GaussianBlur(120))
    black = Image.new("RGB", (OW, OH), 0)
    for i in range(total):
        tt = i / FPS
        img = frame(tt, voices)
        img = Image.composite(img, black, vignette)
        img.save(os.path.join(frames_dir, f"{i:04d}.png"))
    out = os.path.join(OUT_DIR, "frutinovela-ep01-escena1.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
                    "-i", os.path.join(frames_dir, "%04d.png"), "-i", audio,
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", out], check=True)
    print("OK", out)


if __name__ == "__main__":
    main()
