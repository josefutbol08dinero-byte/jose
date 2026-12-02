import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

try:  # moviepy 2.x
    from moviepy import ImageClip, concatenate_videoclips
    V2 = True
except ImportError:  # moviepy 1.x
    from moviepy.editor import ImageClip, concatenate_videoclips
    V2 = False

W, H = 1080, 1920
FPS = 24
SEG = 10  # segundos por escena (6 x 10 = 60 s)
OUTPUT = "db_cooper_documental.mp4"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

os.makedirs("escenas", exist_ok=True)

ESCENAS = [
    ("1971. UN AVIÓN DESPEGA SOBRE ESTADOS UNIDOS.", "Boeing 727 volando entre nubes durante el atardecer."),
    ("UN HOMBRE MISTERIOSO COMPRA UN BOLETO.", "Hombre de traje oscuro junto a la ventana de un avión de 1971."),
    ("ENTREGA UNA NOTA A UNA AZAFATA.", "Cabina de avión antigua, suspenso cinematográfico."),
    ("EXIGE 200.000 DÓLARES Y CUATRO PARACAÍDAS.", "Maletín con dinero sobre una mesa de avión."),
    ("EL AVIÓN VUELVE A DESPEGAR DURANTE LA NOCHE.", "Boeing 727 sobre un paisaje oscuro y montañoso."),
    ("D. B. COOPER DESAPARECE PARA SIEMPRE.", "Bosque nocturno con niebla y atmósfera misteriosa."),
]

# Paletas (arriba, abajo) para el fondo de respaldo de cada escena
PALETAS = [
    ((255, 140, 60), (20, 25, 60)), ((60, 60, 80), (10, 10, 20)),
    ((90, 70, 50), (15, 12, 10)), ((40, 80, 60), (8, 15, 12)),
    ((25, 30, 70), (3, 4, 12)), ((30, 50, 50), (2, 5, 8)),
]


def generar_imagenes():
    """Aquí se conectaría un generador de imágenes real (escenas/escena_N.png).
    Si el archivo existe, producir_video() lo usa; si no, crea un fondo de respaldo."""
    for i, (_, desc) in enumerate(ESCENAS, 1):
        print(f"[prompt escena {i}] {desc} Vertical 9:16, cinematográfico, sin texto.")


def fondo(numero):
    top, bot = PALETAS[numero - 1]
    t = np.linspace(0, 1, H)[:, None, None]
    grad = (np.array(top) * (1 - t) + np.array(bot) * t) * np.ones((1, W, 1))
    # viñeta
    y, x = np.ogrid[:H, :W]
    d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    grad *= np.clip(1.2 - 0.5 * d, 0.3, 1)[..., None]
    return Image.fromarray(grad.astype("uint8"))


def partir(texto, font, draw, ancho=W - 130):
    lineas, actual = [], ""
    for p in texto.split():
        prueba = f"{actual} {p}".strip()
        if draw.textlength(prueba, font=font) > ancho and actual:
            lineas.append(actual)
            actual = p
        else:
            actual = prueba
    lineas.append(actual)
    return lineas


def crear_escena(texto, numero):
    ruta = f"escenas/escena_{numero}.png"
    base = Image.open(ruta).convert("RGB").resize((W, H)) if os.path.exists(ruta) else fondo(numero)
    draw = ImageDraw.Draw(base, "RGBA")
    try:
        font = ImageFont.truetype(FONT, 66)
    except OSError:
        font = ImageFont.load_default()
    draw.rectangle((0, 1350, W, H), fill=(5, 8, 15, 235))
    y = 1450
    for linea in partir(texto, font, draw):
        draw.text((65, y), linea, font=font, fill="white")
        y += 90
    destino = f"escenas/final_{numero}.png"
    base.save(destino)
    return destino


def producir_video():
    clips = []
    for i, (titulo, _) in enumerate(ESCENAS, 1):
        ruta = crear_escena(titulo, i)
        c = ImageClip(ruta)
        clips.append(c.with_duration(SEG) if V2 else c.set_duration(SEG))
    video = concatenate_videoclips(clips, method="compose")
    video = video.with_fps(FPS) if V2 else video.set_fps(FPS)
    kw = {} if V2 else {"audio": False}
    video.write_videofile(OUTPUT, fps=FPS, codec="libx264", preset="medium", **kw)


if __name__ == "__main__":
    generar_imagenes()
    producir_video()
    print("VIDEO GENERADO:", OUTPUT)
