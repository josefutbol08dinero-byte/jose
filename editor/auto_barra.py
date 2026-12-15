#!/usr/bin/env python3
"""Detecta donde estan los subtitulos originales a lo largo del video y
devuelve los tramos para --barra-tramos de editar.py.
Uso: python3 auto_barra.py video.mp4      ->  imprime '0:0.830:0.105,56.0:0.772:0.145'
"""
import sys, subprocess
import numpy as np

FPS = 8
W, H = 270, 480
MARGEN = 0.012   # margen extra arriba y abajo de la barra
CAMBIO = 0.045   # cuanto debe moverse el subtitulo para empezar un tramo nuevo
MIN_TRAMO = 4.0  # segundos minimos de un tramo


def bandas(path):
    """Ubica el subtitulo por su recuadro morado (la palabra resaltada).
    Solo se aceptan recuadros con alto de un renglon, asi no se confunde
    con cielo, nubes u objetos de la escena."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={FPS},scale={W}:{H}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.int16)
    out = []
    y0 = int(H * 0.5)
    for f in fr:
        z = f[y0:int(H * 0.95)]
        m = (z[..., 2] > 150) & (z[..., 0] > 70) & (z[..., 0] < 190) & (z[..., 1] < 60)
        filas = np.where(m.sum(1) >= 8)[0]
        if len(filas):
            top, bot = (filas.min() + y0) / H, (filas.max() + y0) / H
            if 0.03 <= bot - top <= 0.06:
                out.append((top, bot))
                continue
        out.append(None)
    return out


def tramos(b):
    n = len(b)
    tops = np.array([x[0] if x else np.nan for x in b])
    bots = np.array([x[1] if x else np.nan for x in b])
    # mediana movil de 1 s para ignorar destellos
    med = np.array([np.nanmedian(tops[max(0, i - 2 * FPS):i + 2 * FPS + 1])
                    if np.any(~np.isnan(tops[max(0, i - 2 * FPS):i + 2 * FPS + 1])) else np.nan
                    for i in range(n)])
    cortes = [0]
    ref = None
    for i in range(n):
        if np.isnan(med[i]):
            continue
        if ref is None:
            ref = med[i]
            continue
        if abs(med[i] - ref) > CAMBIO and (i - cortes[-1]) / FPS >= MIN_TRAMO:
            # confirmar que el cambio dura al menos MIN_TRAMO
            fut = med[i:i + int(MIN_TRAMO * FPS)]
            if np.nanmedian(fut) is not None and abs(np.nanmedian(fut) - ref) > CAMBIO:
                # buscar el cuadro exacto donde cambia (primer valor crudo lejos de ref)
                j = i
                while j > cortes[-1] + 1 and not np.isnan(tops[j - 1]) and abs(tops[j - 1] - ref) > CAMBIO:
                    j -= 1
                cortes.append(j)
                ref = np.nanmedian(fut)
    cortes.append(n)
    # quitar tramos demasiado cortos (destellos de la escena)
    limpio = [0]
    for c in cortes[1:-1]:
        if (c - limpio[-1]) / FPS >= 6.0:
            limpio.append(c)
    if len(limpio) > 1 and (n - limpio[-1]) / FPS < 6.0:
        limpio.pop()
    cortes = limpio + [n]
    res = []
    for a, z in zip(cortes[:-1], cortes[1:]):
        t = tops[a:z]; bo = bots[a:z]
        ok = ~np.isnan(t)
        if not ok.any():
            continue
        mt, mb = np.median(t[ok]), np.median(bo[ok])
        # descartar valores raros (objetos blancos de la escena)
        t2 = t[ok][np.abs(t[ok] - mt) < 0.09]
        b2 = bo[ok][np.abs(bo[ok] - mb) < 0.09]
        arriba = np.percentile(t2, 1) - MARGEN
        abajo = np.percentile(b2, 99) + MARGEN
        alto = max(abajo - arriba, 0.09)
        res.append((a / FPS, (arriba + abajo) / 2, alto))
    if not res:
        res = [(0.0, 0.685, 0.075)]
    res[0] = (0.0,) + res[0][1:]
    return res


if __name__ == "__main__":
    r = tramos(bandas(sys.argv[1]))
    print(",".join(f"{t:.2f}:{c:.3f}:{a:.3f}" for t, c, a in r))
