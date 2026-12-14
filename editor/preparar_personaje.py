#!/usr/bin/env python3
"""Quita el fondo gris del clip del personaje y guarda cuadros PNG transparentes.
Uso: python3 preparar_personaje.py clip.mp4 carpeta_salida [--espejo]"""
import sys, os, subprocess, numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
espejo = "--espejo" in sys.argv
os.makedirs(out, exist_ok=True)
w, h = 720, 1280
raw = subprocess.run(["ffmpeg","-v","error","-i",src,"-vf",f"scale={w}:{h}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
n = len(raw)//(w*h*3)
frames = np.frombuffer(raw,np.uint8)[:n*w*h*3].reshape(n,h,w,3)
bg = frames[0,2,2].astype(int)
alphas=[]
for f in frames:
    d = np.abs(f.astype(int)-bg).max(2)
    a = np.clip((d-6)*255/18,0,255).astype(np.uint8)   # borde suave
    alphas.append(a)
union = np.max(np.stack(alphas),0) > 40
ys, xs = np.where(union)
x0,x1,y0,y1 = xs.min(), xs.max()+1, ys.min(), ys.max()+1
for i,(f,a) in enumerate(zip(frames,alphas)):
    im = Image.fromarray(np.dstack([f,a]),"RGBA").crop((x0,y0,x1,y1))
    # quitar halo gris en el borde
    arr = np.array(im); m = arr[...,3]<255
    arr[...,3] = np.array(Image.fromarray(arr[...,3]).filter(ImageFilter.MinFilter(3)))
    im = Image.fromarray(arr,"RGBA")
    if espejo: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im.save(os.path.join(out,f"{i:04d}.png"))
print(n,"cuadros", (x0,y0,x1,y1))
