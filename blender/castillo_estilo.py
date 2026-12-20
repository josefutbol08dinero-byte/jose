# Prueba de estilo exterior: patio de castillo de noche (historia del escudo que escuchaba túneles)
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import toonlib as T
OUT = sys.argv[sys.argv.index('--') + 1]
PI = math.pi
s = T.reset()
T.world((.12, .22, .65), 1.0)
brick = T.texmat(T.tex_bricks('ladrillo', '#9a9cab', 8), .7, name='ladrillo')
dirt = T.texmat(T.tex_planks('tierra', '#a07850', 1, True, grain=False), .2, name='tierra')
T.box((40, 40, .2), (0, 0, -.1), T.mat('#a8825a', .95), bevel=0)
# muralla con almenas
T.box((24, 1.6, 5), (0, 8, 2.5), brick, bevel=.02)
for x in range(-11, 12, 2): T.box((1.1, 1.6, .9), (x, 8, 5.45), brick, bevel=.02)
# torre redonda
tw = T.cyl(2.3, 10, (4.5, 7.2, 5), brick, verts=48)
for i in range(12):
    a = i / 12 * 2 * PI; T.box((.8, .8, .9), (4.5 + math.cos(a) * 2.2, 7.2 + math.sin(a) * 2.2, 10.4), brick, bevel=.02)
T.box((.7, .1, 1.1), (4.5, 4.88, 6), T.mat('#ffcf6a', .3, emit=6), bevel=0)
# puerta de madera
T.box((2.2, .2, 3), (-3.5, 7.15, 1.5), T.texmat(T.tex_planks('puerta', '#7a4a28', 5, True), .8, name='puerta'), bevel=.03)
# antorchas
for x in (-6, -1, 2):
    T.box((.12, .3, .6), (x, 7.1, 3), T.mat('#4a3020', .8), bevel=.01)
    T.cyl(.13, .35, (x, 6.95, 3.45), T.mat('#ffb340', .3, emit=12), r2=0, verts=16)
    T.light('POINT', (x, 6.6, 3.5), 280, '#ff9a3a', size=.25)
# luna y estrellas
T.sph(2.2, (-14, 40, 22), T.mat('#fff4d0', .5, emit=3), seg=32)
import random
for i in range(80):
    random.seed(100 + i); T.sph(.07, (random.uniform(-40, 40), 45, random.uniform(10, 35)), T.mat('#ffffff', .5, emit=6), seg=8)
# utilería
T.asset('Barrel_01', (-5.2, 6.2, 0), 1.4)
T.asset('wine_barrel_01', (-4.2, 6.6, 0), 1.2, rot=(0, 0, .5))
T.asset('wooden_crate_01', (6.3, 5, 0), 1.7, rot=(0, 0, .4))
# escudo de bronce en el suelo
T.cyl(.52, .06, (.55, -.2, .03), T.mat('#d4962e', .35, metal=.6), verts=48)
T.cyl(.15, .1, (.55, -.2, .08), T.mat('#e8b04a', .3, metal=.6), verts=24)
T.torus(.5, .03, (.55, -.2, .06), T.mat('#8a5a1e', .4, metal=.5))
# personajes
T.chibi('comandante', (-.75, .3, 0), rot=.4, body='#2f55b8', mood='angry', hat='helmet', hat_color='#b8bec6', mustache='#4a2c1a', talk=1, arms=('point', 'hips'), buttons='#d6a92b', scale=1.05)
T.chibi('herrero', (.95, .2, 0), rot=-.35, body='#9aa0aa', vest='#6b3f24', mood='smug', hat='bandana', hat_color='#7a4a2a', arms=('down', 'down'))
# luces: luna fría + relleno azul + calor de antorchas
T.light('SUN', (0, 0, 10), 1.6, '#b8c8ff', rot=(math.radians(55), 0, math.radians(150)))
T.light('AREA', (0, -5, 4), 450, '#c8d4ff', rot=(math.radians(70), 0, 0), size=8)
T.light('POINT', (0, 2, 2.5), 200, '#ffb060', size=1)
T.camera((.1, -5.4, 2.35), (0, 1.5, 1.7), lens=30, fstop=1.8, focus=5.5)
T.render(OUT) if "--norender" not in sys.argv else None
