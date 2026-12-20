# Hojas de personaje (fondo blanco) para subir a Flow como "Ingredientes"
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import toonlib as T
OUT = sys.argv[sys.argv.index('--') + 1]
CH = {
 'fogonero': dict(body='#f2c230', mood='smug', hat='cap', hat_color='#2f5bd0', scarf='#d63a2f', freckles=True),
 'maquinista': dict(body='#d9c9a6', vest='#6b3f24', mood='angry', hat='cap', hat_color='#1c1c1c', mustache='#8a8a8a', buttons='#d6a92b', scale=1.04),
 'forajido': dict(body='#6a3a9a', mood='smug', hat='cowboy', hat_color='#1e1a18', mask='#b8302a'),
}
for name, o in CH.items():
    s = T.reset(1024, 1024); T.world((1, 1, 1), 1.0)
    s.render.film_transparent = False
    T.box((30, 30, .1), (0, 0, -.05), T.mat('#f4f4f4', .9), bevel=0)
    T.box((30, .1, 20), (0, 6, 10), T.mat('#f4f4f4', .9), bevel=0)
    T.chibi(name + '_front', (-1.05, 0, 0), rot=0, **o)
    T.chibi(name + '_side', (1.05, 0, 0), rot=-.9, **o)
    T.light('SUN', (0, 0, 10), 2.5, '#ffffff', rot=(math.radians(45), 0, math.radians(20)))
    T.light('AREA', (0, -5, 3), 300, '#ffffff', rot=(math.radians(75), 0, 0), size=8)
    c = T.camera((0, -7.2, 1.7), (0, 0, 1.5), lens=40, fstop=16)
    T.render(f'{OUT}/{name}.png')
