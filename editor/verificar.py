#!/usr/bin/env python3
"""Busca restos del subtitulo original (morado) en el video ya editado.
Uso: python3 verificar.py editado.mp4   -> lista de segundos sospechosos"""
import sys, subprocess
import numpy as np

W, H, FPS = 270, 480, 8
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", f"fps={FPS},scale={W}:{H}",
                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.int16)
malos = []
for i, f in enumerate(fr):
    z = f[int(H * 0.5):]
    m = (z[..., 2] > 150) & (z[..., 0] > 70) & (z[..., 0] < 190) & (z[..., 1] < 60)
    if m.sum() > 4:
        malos.append(round(i / FPS, 3))
print(len(fr), "cuadros revisados; sospechosos:", malos)
