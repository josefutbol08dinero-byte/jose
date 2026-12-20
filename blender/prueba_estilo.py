# Prueba de estilo en Blender: interior de madera (vagón/estación del oeste) con dos personajes.
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import toonlib as T
OUT = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else '/tmp/prueba.png'
PI = math.pi
s = T.reset()
T.world((.62, .72, .95), .9)

plank = T.texmat(T.tex_planks('piso', '#e0a25a', 6, True), .9, name='piso')
walls = T.texmat(T.tex_planks('pared', '#efd7ad', 9, False), .7, name='pared')
wains = T.texmat(T.tex_planks('zocalo', '#2f7a6a', 7, True), 1.2, name='zocalo')
dark = T.mat('#7a4a28', .8)
# piso, paredes, techo
T.box((10, 10, .2), (0, 1, -.1), plank, bevel=0)
T.box((10, .2, 5), (0, 3.2, 2.5), walls, bevel=0)
T.box((10, .22, 1.1), (0, 3.08, .55), wains, bevel=0)
T.box((10, .3, .14), (0, 3.0, 1.12), dark, bevel=.02)
T.box((.2, 8, 5), (-3.6, 0, 2.5), walls, bevel=0)
T.box((.24, 8, 1.1), (-3.48, 0, .55), wains, bevel=0)
for x in (-2.4, -.4, 1.6, 3.6): T.box((.3, 8, .3), (x, 0, 4.4), dark, bevel=.02)
T.box((10, 8, .2), (0, 0, 4.7), T.mat('#9a6a3e', .8), bevel=0)
# ventana redonda con marco de bronce y cielo del desierto
brass = T.mat('#d29a3a', .35, metal=.5)
T.torus(.62, .1, (1.4, 3.06, 2.6), brass, rot=(PI / 2, 0, 0))
sky = T.cyl(.6, .05, (1.4, 3.1, 2.6), T.mat('#7cc4f2', .5, emit=1.2), rot=(PI / 2, 0, 0))
for i in range(8):
    a = i / 8 * 2 * PI; T.sph(.04, (1.4 + math.cos(a) * .72, 3.0, 2.6 + math.sin(a) * .72), brass, seg=10)
# farol en la pared con luz cálida
T.box((.22, .22, .34), (-1.4, 3.0, 3.0), T.mat('#2a2a2a', .6), bevel=.01)
T.sph(.1, (-1.4, 2.98, 3.0), T.mat('#ffd27a', .3, emit=8), seg=16)
T.light('POINT', (-1.4, 2.6, 3.0), 300, '#ffb060', size=.3)
# mostrador / mesa con olla y taza
T.box((2.6, .9, 1.0), (1.6, 2.4, .5), T.texmat(T.tex_planks('mueble', '#b5703a', 4, True), 1.4, name='mueble'), bevel=.03)
T.box((2.8, 1.0, .1), (1.6, 2.4, 1.05), T.mat('#e8c89a', .7), bevel=.02)
pot = T.cyl(.36, .5, (2.2, 2.4, 1.35), T.mat('#e0702e', .45, metal=.2))
T.cyl(.33, .02, (2.2, 2.4, 1.59), T.mat('#f2c84a', .3))
T.torus(.36, .03, (2.2, 2.4, 1.6), T.mat('#c95a22', .4))
T.cyl(.12, .14, (1.2, 2.4, 1.17), T.mat('#f4f1ea', .6))
# repisa con frascos
T.box((2.0, .35, .08), (-1.6, 3.0, 2.2), dark, bevel=.01)
for i, c in enumerate(['#c0392b', '#3f8a5a', '#e0b84a', '#2f6fd6']): T.cyl(.11, .3, (-2.3 + i * .45, 2.95, 2.4), T.mat(c, .4))
# barril y sacos
T.cyl(.42, 1.0, (-2.6, 2.2, .5), T.texmat(T.tex_planks('barril', '#9a6232', 10, True), 2, name='barril'))
for z in (.25, .75): T.torus(.43, .03, (-2.6, 2.2, z), T.mat('#3a3a3a', .5))
T.sph(.35, (-2.0, 2.5, .3), T.mat('#d9b27a', .9), scale=(1, .9, .85))

# personajes
fog, _ = T.chibi('fogonero', (-.55, .2, 0), rot=.35, body='#f2c230', mood='smug', hat='cap', hat_color='#2f5bd0', scarf='#d63a2f', freckles=True, arms=('down', 'hips'))
maq, _ = T.chibi('maquinista', (.75, .55, 0), rot=-.45, body='#d9c9a6', vest='#6b3f24', mood='angry', hat='cap', hat_color='#1c1c1c', mustache='#8a8a8a', talk=1, sweat=True, arms=('grab', 'down'), buttons='#d6a92b', scale=1.04)

# luces: sol por la ventana, relleno suave, contraluz
T.light('SUN', (0, 0, 10), 2.2, '#fff0d8', rot=(math.radians(50), 0, math.radians(200)))
T.light('AREA', (0, -4, 3.5), 350, '#fff4e6', rot=(math.radians(70), 0, 0), size=6)
T.light('AREA', (2, 1, 4.3), 120, '#ffd9a8', rot=(0, 0, 0), size=3)

# primer plano: mesa con taza y plato (desenfocada), como en la referencia
T.box((2.4, .9, .1), (-.6, -2.0, 1.15), T.texmat(T.tex_planks('mesa', '#e8c08a', 5, False), 1.6, name='mesa'), bevel=.02)
T.box((2.3, .8, 1.1), (-.6, -2.0, .55), T.texmat(T.tex_planks('mesa2', '#a8622e', 4, True), 1.6, name='mesa2'), bevel=.03)
T.cyl(.08, .12, (-.9, -2.1, 1.26), T.mat('#f4f1ea', .5)); T.cyl(.2, .04, (.1, -2.0, 1.22), T.mat('#c95a22', .4))
T.camera((-.1, -3.9, 2.05), (.1, .6, 1.85), lens=28, fstop=2.2, focus=4.2)
T.render(OUT)
