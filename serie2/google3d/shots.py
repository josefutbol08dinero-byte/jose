"""Tomas 3D del vídeo 'Google en venta / cómo gana dinero' en estilo bloques. Uso: python3 shots.py N [preview]"""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/jose/serie2')
import blk3d as B
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, 'audio/timing.json')))
START = [0.0]
for d in T['durs']: START.append(START[-1] + d)
TOTAL = START[-1] + .35
def cue(seg, word, k=0):
    ws = [w for w in T['words'][seg] if w['w'].lower().strip('.,¿?¡!') == word.lower()]
    return START[seg] + ws[k]['t']

# ---------- texturas de pantalla (PIL) ----------
def pf(sz, w=700): return ImageFont.truetype(f'/home/user/jose/serie2/fonts/poppins-{800 if w > 700 else 700}.ttf', sz)
def screen_png(kind):
    p = os.path.join(HERE, f'tex_{kind}.png')
    if os.path.exists(p): return p
    W, H = 600, 1200; im = Image.new('RGB', (W, H), (250, 250, 252)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([30, 120, 570, 200], 40, fill=(255, 255, 255), outline=(200, 204, 214), width=4)
    d.ellipse([60, 140, 100, 180], outline=(120, 120, 130), width=6); d.line([95, 175, 112, 192], fill=(120, 120, 130), width=8)
    q = {'search': 'zapatillas para corr', 'ads': 'zapatillas para correr', 'lawyer': 'abogado cerca de mí', 'default': ''}[kind]
    d.text((130, 160), q, font=pf(34), fill=(40, 40, 50), anchor='lm')
    if kind == 'search':
        d.rectangle([130 + d.textlength(q, font=pf(34)) + 4, 140, 136 + d.textlength(q, font=pf(34)) + 4, 182], fill=(60, 120, 240))
        for i in range(5): d.rounded_rectangle([60, 260 + i * 70, 540 - (i % 2) * 120, 300 + i * 70], 16, fill=(232, 234, 240))
    elif kind == 'default':
        d.text((300, 70), '9:41', font=pf(44), fill=(30, 30, 40), anchor='mm'); d.text((300, 250), 'Buscador predeterminado', font=pf(30), fill=(60, 110, 220), anchor='mm')
        cols = [(240, 90, 80), (80, 180, 100), (250, 190, 60), (80, 140, 240)]
        for i in range(12): x, y = 80 + (i % 4) * 120, 340 + (i // 4) * 140; d.rounded_rectangle([x, y, x + 90, y + 90], 22, fill=cols[i % 4])
    else:
        rows = [('Patrocinado', 'Zapatillas -30% Tienda A'), ('Patrocinado', 'Running Shop B'), ('', 'Guía: las mejores zapatillas'), ('', 'Foro de corredores')]
        if kind == 'lawyer': rows = [('Patrocinado', 'Abogados García 24h'), ('Patrocinado', 'Bufete Pérez'), ('', 'Cómo elegir abogado'), ('', 'Colegio de abogados')]
        for i, (tag, t) in enumerate(rows):
            y = 260 + i * 210
            if i == 0: d.rounded_rectangle([24, y - 30, 576, y + 170], 24, fill=(255, 240, 180), outline=(240, 170, 30), width=6)
            if tag: d.rounded_rectangle([50, y, 250, y + 44], 12, fill=(255, 225, 140) if i == 0 else (236, 236, 242)); d.text((150, y + 22), tag, font=pf(26), fill=(140, 90, 0) if i == 0 else (110, 110, 120), anchor='mm')
            d.text((50, y + 90), t, font=pf(34), fill=(40, 80, 200), anchor='lm'); d.rounded_rectangle([50, y + 130, 500, y + 146], 8, fill=(220, 222, 230))
    im.save(p); return p

# ---------- piezas de decorado ----------
def stage(col=(150, 26, 34), beams=((0, 0),), floor=(120, 22, 28)):
    B.box((0, 0, -.05), (40, 40, .1), floor, 0, rough=.35)
    B.box((0, 7, 5), (40, .3, 10), tuple(int(c * .8) for c in col), 0)
    for x in range(-20, 21): B.box((x * .55, 6.75, 5), (.28, .3, 10), col, .12)
    B.box((0, 6.5, 9.6), (40, .5, 1.2), (200, 160, 70), .05, metal=.6, rough=.3)
    for bx, by in beams:
        B.spot((bx, by - 2.5, 9), (bx, by, 0), 4200, .55, .3); B.beam((bx, by - 2.2, 9.4), (bx, by, 0), .12, 1.25, k=.05)
    B.area((0, -9, 6), (0, 0, 1.2), 900, 8, (255, 230, 220))
def room(wall=(226, 206, 178), floor=(150, 104, 70), w=14):
    B.box((0, 0, -.05), (w * 2, 30, .1), floor, 0, rough=.5)
    for x in range(-w, w, 1): B.box((x + .5, 0, .003), (.04, 30, .01), tuple(int(c * .85) for c in floor), 0)
    B.box((0, 4, 4), (w * 2, .3, 8), wall, 0); B.box((0, 3.85, .15), (w * 2, .1, .3), (250, 246, 240), .02)
def sofa(loc, col=(70, 110, 160)):
    x, y, z = loc; B.box((x, y, z + .3), (2.6, 1.0, .6), col, .15); B.box((x, y + .4, z + .8), (2.6, .3, 1.0), col, .15)
    for sx in (-1, 1): B.box((x + sx * 1.35, y, z + .55), (.3, 1.0, .7), col, .12)
    B.box((x - .6, y - .1, z + .7), (.6, .2, .45), (240, 200, 90), .1)
def window(loc, w=2.2, h=1.8, sky=(255, 170, 110)):
    x, y, z = loc; B.box((x, y, z), (w + .2, .2, h + .2), (250, 246, 240), .03); B.box((x, y - .05, z), (w, .1, h), sky, 0, emit=1.2)
    B.box((x, y - .12, z), (.06, .05, h), (250, 246, 240), 0); B.box((x, y - .12, z), (w, .05, .06), (250, 246, 240), 0)
def coin_pile(loc, n=60, r=1.6, seed=1):
    rng = random.Random(seed); x0, y0, z0 = loc
    for i in range(n):
        a = rng.uniform(0, 6.28); rr = r * math.sqrt(rng.random()); h = (1 - rr / r) * 1.2
        B.cyl((x0 + math.cos(a) * rr, y0 + math.sin(a) * rr, z0 + h * rng.uniform(.3, 1) + .05), .18, .06, (255, 200, 60), 16, rough=.25, metal=1.0, rot=(rng.uniform(-.5, .5), rng.uniform(-.5, .5), 0), bevel=.01)
def cash(loc, rot=0, n=4):
    x, y, z = loc
    for i in range(n):
        B.box((x, y, z + .08 + i * .16), (.9, .45, .15), (150, 200, 140), .02, rot=(0, 0, rot)); B.box((x, y, z + .08 + i * .16), (.2, .47, .16), (230, 210, 140), .01, rot=(0, 0, rot))
def bag(loc, s=1.0):
    x, y, z = loc; B.ico((x, y, z + .5 * s), .55 * s, (200, 170, 110), 2, smooth=True); B.cyl((x, y, z + 1.05 * s), .22 * s, .2 * s, (150, 110, 70), 16)
    B.text('$', (x, y - .53 * s, z + .5 * s), .55 * s, (60, 120, 70), .04)
def phone(loc, kind, s=1.0, rot=(0, 0, 0)):
    x, y, z = loc; root = B.empty(loc); root.rotation_euler = rot; root.scale = (s,) * 3
    B.box((0, 0, 0), (1.0, .1, 2.0), (25, 25, 30), .08, root, rough=.25)
    B.plane((0, -.056, 0), (.9, 1.85), (255, 255, 255), (math.pi / 2, 0, 0), img=screen_png(kind), emit=1.0, parent=root)
    return root
def pop(o, f, s=1.0, d=6):
    o.scale = (0.001,) * 3; o.keyframe_insert('scale', frame=max(f - 1, 0)); o.scale = (s * 1.18,) * 3; o.keyframe_insert('scale', frame=f + d - 2)
    o.scale = (s,) * 3; o.keyframe_insert('scale', frame=f + d + 2)
def city_block(x0, x1, y, seed=2):
    rng = random.Random(seed); x = x0
    while x < x1:
        w = rng.uniform(1.6, 3); h = rng.uniform(3, 9); c = rng.choice([(110, 130, 160), (150, 120, 110), (90, 100, 120), (170, 160, 150)])
        B.box((x + w / 2, y, h / 2), (w, 2, h), c, .05)
        for wy in range(int(h / .9) - 1):
            for wx in range(int(w / .7)):
                if rng.random() < .55: B.box((x + .35 + wx * .7, y - 1.01, .9 + wy * .9), (.35, .02, .45), (255, 220, 150), 0, emit=1.5)
        x += w + .3

# ---------- tomas ----------
def S(seg, word=None, k=0, dt=0.0): return (cue(seg, word, k) if word else START[seg]) + dt
SH = []
def shot(t0):
    def deco(fn): SH.append((t0, fn)); return fn
    return deco

@shot(0.0)
def garage(n, env):
    B.world((40, 30, 30), .3); room((200, 190, 170), (120, 100, 80))
    B.box((0, 1.2, .5), (3.2, 1.2, .08), (150, 100, 60), .03); [B.box((sx * 1.4, 1.2, .25), (.12, 1.0, .5), (120, 80, 50), .02) for sx in (-1, 1)]
    B.box((0, 1.4, 1.05), (1.0, .8, .8), (220, 216, 200), .08); B.box((0, 1.0, 1.08), (.8, .02, .6), (90, 160, 230), 0, emit=1.6)
    B.text('Google', (0, .98, 1.08), .2, (255, 255, 255), .01, emit=2)
    for i, x in enumerate((-1.4, 1.4)):
        p = B.person((x, .3, 0), shirt=[(60, 120, 200), (90, 160, 90)][i], pants=(60, 60, 70), hair=[(40, 30, 20), (90, 60, 30)][i], rot=[-.4, .4][i], name='f%d' % i)
        B.pose(p, n, [(0, 'down'), (10 + i * 8, 'present')]); B.idle(p, 0, n, 1, i); B.mood(p, 'happy')
    t = B.text('1999', (0, 3.8, 3.2), 1.6, (255, 210, 90), .25, emit=.6); pop(t, 4)
    B.point((0, -1, 3), 300, (255, 220, 170)); B.area((-3, -5, 4), (0, 1, 1), 600, 6); B.spot((0, -3, 6), (0, 1, 1), 2000, .8)
    cam, tg = B.camera(28); B.cam_path(cam, tg, [(0, (0, -4.2, 1.8), (0, 1.2, 1.4), 24), (n, (.6, -7, 2.4), (0, 1.5, 1.8), 28)])

@shot(S(0, 'venta', dt=-.1))
def forsale(n, env):
    stage(beams=((0, 0),)); B.world((20, 10, 12), .2)
    for i, x in enumerate((-.9, .9)):
        p = B.person((x, 0, 0), shirt=[(60, 120, 200), (90, 160, 90)][i], pants=(60, 60, 70), hair=[(40, 30, 20), (90, 60, 30)][i], name='g%d' % i)
        B.pose(p, n, [(0, 'cheer' if i == 0 else 'up')]); B.idle(p, 0, n, 1.2, i); B.hop(p, 0, n, .08, 6 + i)
    sign = B.empty((0, -.4, 3.1)); B.box((0, 0, 0), (2.6, .12, 1.1), (250, 250, 245), .05, sign); B.text('SE VENDE', (0, -.08, .18), .42, (220, 30, 40), .03, parent=sign)
    B.text('750.000 $', (0, -.08, -.28), .34, (30, 30, 40), .03, parent=sign); pop(sign, 6)
    cam, tg = B.camera(30); B.cam_path(cam, tg, [(0, (-2.5, -6, 1.5), (0, 0, 1.8), 26), (n, (2.2, -6.5, 2.6), (0, 0, 2.0), 30)])

@shot(S(0, 'y'))
def rejected(n, env):
    room((70, 90, 84), (90, 60, 40))
    B.box((0, .6, .8), (3, 1.2, .1), (110, 70, 44), .03); B.box((0, .6, .4), (2.8, 1.0, .8), (90, 56, 34), .03)
    B.box((.8, .6, 1.1), (.7, .5, .5), (30, 30, 36), .04); window((-2.6, 3.8, 3), 2.4, 2.0, (150, 200, 240))
    p = B.person((0, 1.6, 0), suit=(40, 44, 60), pants=(40, 44, 60), tie=(200, 40, 50), hair=(150, 150, 156), name='boss')
    B.mood(p, 'angry'); B.pose(p, n, [(0, 'down'), (6, 'clap')]); B.idle(p, 0, n, .6)
    h = p['head']
    for f in range(0, n + 1, 4): h.rotation_euler = (0, 0, math.radians(math.sin(f / 30 * 14) * 22)); h.keyframe_insert('rotation_euler', frame=f)
    B.area((-3, -4, 5), (0, 1, 1.5), 700, 6); B.spot((2, -3, 6), (0, 1.4, 1.5), 1800, .7)
    cam, tg = B.camera(35); B.cam_path(cam, tg, [(0, (0, -3.5, 2.4), (0, 1.6, 2.2), 30), (n, (0, -2.4, 2.5), (0, 1.6, 2.4), 38)])

@shot(START[1])
def money(n, env):
    stage((40, 40, 60), beams=((-1.5, 0), (1.5, 0)), floor=(30, 30, 40)); B.world((10, 10, 16), .2)
    coin_pile((0, .5, 0), 120, 2.2, 3)
    for i, (x, y) in enumerate([(-2.4, -.6), (2.4, -.4), (-1.5, -1.6), (1.6, -1.5)]): cash((x, y, 0), .4 * i, 5)
    for i in range(4): bag((-3.4 + i * 2.3, 1.6, 0), .9)
    B.point((0, -1, 2), 400, (255, 210, 120))
    cam, tg = B.camera(26); B.cam_path(cam, tg, [(0, (0, -5, .6), (0, .5, .8), 22), (n, (0, -7.5, 3.8), (0, .5, .6), 26)])

@shot(S(1, 'y'))
def couch(n, env):
    room(); sofa((0, 1.8, 0)); window((2.8, 3.8, 2.6))
    p = B.person((0, 1.0, 0), shirt=(240, 120, 60), pants=(50, 60, 110), name='u')
    B.pose(p, n, [(0, 'phone')]); B.mood(p, 'surprised'); B.idle(p, 0, n)
    ph = phone((-.32, .15, 1.62), 'search', .22, (0, 0, .3))
    B.point((0, -.5, 1.6), 60, (120, 180, 255)); B.area((-3, -4, 4), (0, 1, 1.4), 600, 6); B.spot((2, -3, 5), (0, 1, 1.4), 1500, .7)
    cam, tg = B.camera(35); B.cam_path(cam, tg, [(0, (1.5, -3.5, 1.8), (0, 1.0, 1.7), 30), (n, (-.4, -2.6, 2.0), (0, 1.0, 1.9), 40)])

@shot(START[2])
def notclient(n, env):
    stage((60, 60, 70), beams=((0, 0),), floor=(40, 40, 46)); B.world((8, 8, 10), .1)
    p = B.person((0, 0, 0), shirt=(240, 120, 60), pants=(50, 60, 110), name='u')
    B.pose(p, n, [(0, 'down'), (8, 'shrug')]); B.mood(p, 'sad'); B.idle(p, 0, n, 1.2)
    ph = phone((.9, -.3, 1.0), 'ads', .35, (0, 0, -.3)); pop(ph, 10, .35)
    cam, tg = B.camera(30); B.cam_path(cam, tg, [(0, (0, -8, 3.5), (0, 0, 1.2), 30), (n, (0, -4.5, 1.8), (0, 0, 1.5), 32)])

@shot(S(2, 'los'))
def shops(n, env):
    B.world((150, 190, 240), 1.0); B.sun((.9, .1, .6), 3.5)
    B.box((0, 0, -.05), (60, 60, .1), (190, 186, 176), 0); B.box((0, -4, -.04), (60, 4, .1), (70, 70, 78), 0)
    names = [('TIENDA', (230, 90, 60)), ('HOTEL', (60, 130, 220)), ('BANCO', (220, 180, 60)), ('SEGUROS', (90, 170, 100))]
    for i, (nm, c) in enumerate(names):
        x = -6 + i * 4; B.box((x, 3, 2.2), (3.4, 2.6, 4.4), (240, 236, 226), .06); B.box((x, 1.65, 1.0), (1.2, .1, 2.0), (60, 50, 44), .03)
        B.box((x, 1.6, 3.6), (3.2, .2, .8), c, .05); B.text(nm, (x, 1.48, 3.6), .45, (255, 255, 255), .03)
        p = B.person((x + .3, -.2, 0), suit=c, pants=(40, 40, 50), name='b%d' % i, scale=.85)
        B.walk(p, 0, n, (x + .3, -.2, 0), (x + .3, -2.6, 0), 7); bag((x - .4, -1.0, 0), .5)
    city_block(-16, 16, 10, 5)
    cam, tg = B.camera(24); B.cam_path(cam, tg, [(0, (-6, -10, 2.2), (-3, 1, 1.8), 24), (n, (5, -10, 2.8), (3, 1, 2.0), 24)])

@shot(START[3])
def typing(n, env):
    room(); sofa((0, 2.2, 0)); window((-2.6, 3.8, 2.6))
    p = B.person((0, .8, 0), shirt=(240, 120, 60), pants=(50, 60, 110), name='u'); B.pose(p, n, [(0, 'phone')]); B.mood(p, 'happy'); B.idle(p, 0, n, .6)
    ph = phone((-.3, -.05, 1.62), 'search', .22, (0, 0, .3))
    B.point((-.3, -.6, 1.7), 50, (140, 190, 255)); B.area((-3, -4, 4), (0, 1, 1.4), 600, 6)
    cam, tg = B.camera(50); B.cam_path(cam, tg, [(0, (-.3, -2.4, 1.75), (-.3, 0, 1.6), 55), (n, (-.9, -2.8, 2.1), (-.2, .4, 1.7), 42)])

@shot(S(3, 'una', dt=-.05))
def auction(n, env):
    stage(beams=((0, .8),)); B.world((20, 8, 10), .2)
    B.box((0, .8, .6), (1.4, .9, 1.2), (110, 70, 44), .04); B.box((0, .8, 1.25), (1.6, 1.0, .1), (140, 94, 60), .03)
    p = B.person((0, 1.6, 0), suit=(30, 30, 36), pants=(30, 30, 36), tie=(200, 40, 50), hair=(200, 200, 200), name='a')
    B.pose(p, n, [(0, 'down'), (5, 'pointup'), (16, 'down'), (22, 'pointup')]); B.mood(p, 'surprised'); B.idle(p, 0, n)
    cam, tg = B.camera(28); B.cam_path(cam, tg, [(0, (0, -9, 1.0), (0, 1, 2.0), 30), (n, (0, -5, 2.0), (0, 1, 2.0), 32)])

@shot(START[4])
def bidders(n, env):
    stage(beams=((-2.4, 0), (0, 0), (2.4, 0))); B.world((20, 8, 10), .2)
    cols = [(46, 64, 96), (40, 120, 70), (150, 40, 46), (120, 124, 132), (230, 140, 40)]
    for i, c in enumerate(cols):
        x = -3.6 + i * 1.8; p = B.person((x, 0, 0), suit=c, pants=(40, 40, 46), name='bd%d' % i, hair=[(40, 30, 20), (20, 20, 20), (110, 60, 30), (200, 190, 170), (60, 40, 30)][i])
        B.pose(p, n, [(0, 'down'), (3 + i * 3, 'paddle')]); B.idle(p, 0, n, 1, i); B.mood(p, 'happy')
        pad = B.empty((.55, -.1, 1.7 + .9), p['arms'][1]); pad.parent = p['arms'][1]; pad.location = (0, 0, -.9)
        B.cyl((0, -.05, -.3), .32, .05, (250, 250, 245), 24, parent=pad, rot=(math.pi / 2, 0, 0)); B.text(f'{[3, 2, 5, 1, 4][i]}$', (0, -.14, -.3), .26, (30, 30, 40), .02, parent=pad)
    cam, tg = B.camera(30); B.cam_path(cam, tg, [(0, (-4, -6, 2.2), (-2, 0, 2.0), 30), (n, (4, -6, 2.6), (2, 0, 2.2), 30)])

@shot(S(4, 'sino', dt=-.1))
def winner(n, env):
    stage(beams=((0, 0),)); B.world((5, 2, 3), .05)
    p = B.person((0, 0, 0), suit=(40, 120, 70), pants=(40, 40, 46), hair=(20, 20, 20), name='w'); B.pose(p, n, [(0, 'down'), (4, 'cheer')]); B.hop(p, 4, n, .15, 9); B.mood(p, 'happy')
    cr = B.empty((0, 0, 3.0), p['head']); cr.parent = p['head']; cr.location = (0, 0, .95)
    B.cyl((0, 0, 0), .32, .16, (255, 200, 60), 8, parent=cr, metal=1, rough=.2)
    for a in range(8): B.box((math.cos(a * .785) * .3, math.sin(a * .785) * .3, .14), (.08, .08, .16), (255, 200, 60), .02, parent=cr, metal=1, rough=.2)
    pop(cr, 8)
    for x in (-2.2, 2.2):
        q = B.person((x, 1.2, 0), suit=(90, 90, 100), pants=(40, 40, 46), name='l%d' % (x > 0)); B.mood(q, 'sad'); B.pose(q, n, [(0, 'down')])
    cam, tg = B.camera(30); B.cam_path(cam, tg, [(0, (0, -4.5, 1.4), (0, 0, 1.8), 30), (n, (0, -3.2, 2.2), (0, 0, 2.1), 34)])

@shot(START[5])
def click(n, env):
    stage((40, 50, 80), beams=((0, 0),), floor=(30, 34, 48)); B.world((8, 10, 20), .2)
    ph = phone((0, 0, 2.0), 'ads', 1.2)
    hand = B.empty((1.6, -1.2, 3.4)); B.box((0, 0, 0), (.35, .5, .9), (238, 190, 140), .12, hand, rot=(.5, 0, .4)); B.box((-.12, -.2, -.55), (.12, .14, .5), (238, 190, 140), .05, hand, rot=(.5, 0, .4))
    hand.keyframe_insert('location', frame=0); hand.location = (.45, -.45, 2.6); hand.keyframe_insert('location', frame=12); hand.location = (.6, -.7, 2.8); hand.keyframe_insert('location', frame=18)
    for i in range(10):
        c = B.cyl((0, -.3, 2.9), .2, .06, (255, 200, 60), 16, metal=1, rough=.25, rot=(math.pi / 2, 0, 0))
        c.location = (0, -.4, 2.6); c.scale = (.001,) * 3; c.keyframe_insert('location', frame=13); c.keyframe_insert('scale', frame=13)
        c.scale = (1, 1, 1); c.location = (math.cos(i * .63) * 2.4, -1.2, 2.6 + math.sin(i * .63) * 2.2); c.keyframe_insert('location', frame=30); c.keyframe_insert('scale', frame=17)
    cam, tg = B.camera(32); B.cam_path(cam, tg, [(0, (-1.5, -6, 2.6), (0, 0, 2.0), 32), (n, (1.0, -5, 2.0), (0, 0, 2.2), 36)])

@shot(S(5, 'por', dt=-.08))
def lawyer(n, env):
    room((70, 92, 84), (110, 70, 44))
    for i in range(6):
        for j in range(4): B.box((-3 + i * .2 * 3, 3.6, .8 + j * .9), (.5, .4, .7), [(120, 30, 30), (30, 60, 100), (40, 80, 50), (140, 110, 60)][(i + j) % 4], .02)
    B.box((0, 1.4, .8), (3, 1.2, .1), (110, 70, 44), .03); B.box((0, 1.4, .4), (2.8, 1.0, .8), (90, 56, 34), .03)
    p = B.person((0, .2, 0), suit=(30, 36, 60), pants=(30, 36, 60), tie=(200, 40, 50), hair=(30, 24, 20), name='law'); B.mood(p, 'happy')
    B.pose(p, n, [(0, 'down'), (6, 'present')]); B.idle(p, 0, n)
    bc = B.empty((-.6, .1, .55)); B.box((0, 0, 0), (.7, .2, .5), (90, 50, 30), .04, bc); B.box((0, 0, .3), (.3, .1, .08), (60, 40, 20), .02, bc)
    tag = B.empty((1.5, -.3, 2.5)); B.box((0, 0, 0), (1.4, .1, .7), (255, 210, 60), .08, tag); B.text('+50 $', (0, -.07, 0), .38, (30, 30, 30), .02, parent=tag); pop(tag, 14)
    B.area((-3, -4, 5), (0, 1, 1.4), 800, 6); B.spot((2, -3, 6), (0, .4, 1.5), 1800, .7)
    cam, tg = B.camera(32); B.cam_path(cam, tg, [(0, (2.5, -5, 1.5), (0, .4, 1.6), 28), (n, (-1.2, -4.4, 2.3), (.3, .3, 1.8), 34)])

@shot(START[6])
def globe(n, env):
    B.world((6, 6, 12), .2)
    rnd = random.Random(4)
    for i in range(300): B.box((rnd.uniform(-30, 30), 25, rnd.uniform(-20, 20)), (.08, .08, .08), (255, 255, 255), 0, emit=4)
    g = B.empty((0, 0, 0)); B.ico((0, 0, 0), 2.0, (70, 140, 230), 3, g, rough=.5)
    for i in range(16):
        a, b = rnd.uniform(0, 6.28), rnd.uniform(-1.2, 1.2); v = (math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))
        B.ico((v[0] * 1.9, v[1] * 1.9, v[2] * 1.9), .55, (90, 170, 90), 1, g)
    for i in range(10):
        a, b = rnd.uniform(3.6, 5.8), rnd.uniform(-.8, .8); v = (math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))
        pin = B.empty((v[0] * 2.05, v[1] * 2.05, v[2] * 2.05), g); B.ico((0, 0, .25), .16, (230, 40, 40), 2, pin, smooth=True); B.cyl((0, 0, .08), .03, .18, (230, 40, 40), 8, parent=pin)
        pin.rotation_euler = (math.atan2(math.hypot(v[0], v[1]), v[2]), 0, math.atan2(v[1], v[0]) + math.pi / 2); pop(pin, 3 + i * 3, 1.0, 5)
    g.rotation_euler = (0, 0, 0); g.keyframe_insert('rotation_euler', frame=0); g.rotation_euler = (0, 0, .9); g.keyframe_insert('rotation_euler', frame=n)
    B.sun((.6, -.4, .8), 4); B.area((-5, -5, 2), (0, 0, 0), 300, 4, (120, 160, 255))
    cam, tg = B.camera(30); B.cam_path(cam, tg, [(0, (0, -9, .5), (0, 0, 0), 30), (n, (0, -7.4, 1.2), (0, 0, 0), 32)])

@shot(S(6, 'lo', dt=-.08))
def clock(n, env):
    stage((40, 70, 90), beams=((0, 0),), floor=(30, 44, 54)); B.world((6, 8, 10), .1)
    c = B.empty((0, 1.2, 3.4)); B.cyl((0, 0, 0), 1.3, .2, (250, 250, 245), 48, c, rot=(math.pi / 2, 0, 0)); B.cyl((0, .05, 0), 1.42, .16, (220, 60, 60), 48, c, rot=(math.pi / 2, 0, 0))
    for i in range(12): B.box((math.sin(i * .5236) * 1.1, -.12, math.cos(i * .5236) * 1.1), (.08, .04, .18), (40, 40, 44), 0, c, rot=(0, -i * .5236, 0))
    hh = B.empty((0, -.15, 0), c); B.box((0, 0, .3), (.1, .04, .6), (30, 30, 34), 0, hh); mm = B.empty((0, -.17, 0), c); B.box((0, 0, .45), (.07, .04, .9), (30, 30, 34), 0, mm)
    mm.keyframe_insert('rotation_euler', frame=0); mm.rotation_euler = (0, 12.0, 0); mm.keyframe_insert('rotation_euler', frame=n); hh.keyframe_insert('rotation_euler', frame=0); hh.rotation_euler = (0, 1.0, 0); hh.keyframe_insert('rotation_euler', frame=n)
    p = B.person((1.3, -.4, 0), shirt=(240, 120, 60), pants=(50, 60, 110), name='u', rot=.4); B.pose(p, n, [(0, 'think')]); B.mood(p, 'surprised'); B.idle(p, 0, n)
    for i, t in enumerate(['zapatillas', 'pizza', 'vuelos']):
        bub = B.empty((-2.2 + i * .3, -.2, 1.2 + i * .9)); B.box((0, 0, 0), (1.6, .1, .45), (255, 255, 255), .2, bub); B.text(t, (0, -.12, 0), .2, (60, 90, 200), .02, parent=bub); pop(bub, 4 + i * 7, 1, 5)
    cam, tg = B.camera(28); B.cam_path(cam, tg, [(0, (-2, -7, 2.0), (0, 0, 2.2), 28), (n, (1.5, -6.5, 2.8), (0, 0, 2.4), 30)])

@shot(START[7])
def deal(n, env):
    stage((150, 26, 34), beams=((-1.6, 0), (1.6, 0))); B.world((10, 4, 6), .2)
    a = B.person((-1.6, 0, 0), suit=(235, 235, 238), pants=(235, 235, 238), tie=(66, 133, 244), hair=(40, 30, 26), name='g', rot=-.35); B.pose(a, n, [(0, 'down'), (6, 'present')]); B.idle(a, 0, n)
    b = B.person((1.6, 0, 0), suit=(120, 124, 132), pants=(120, 124, 132), tie=(40, 40, 44), hair=(200, 190, 170), name='a', rot=.35); B.pose(b, n, [(0, 'down'), (12, 'both')]); B.mood(b, 'happy'); B.idle(b, 0, n, 1, 2)
    for i in range(3): bag((-.6 + i * .6, -.9, 0), .55)
    cam, tg = B.camera(24); B.cam_path(cam, tg, [(0, (0, -8.5, 1.6), (0, 0, 1.6), 22), (n, (0, -6.8, 2.4), (0, 0, 1.8), 24)])

@shot(S(7, 'solo', dt=-.08))
def defaultphone(n, env):
    stage((60, 60, 72), beams=((0, 0),), floor=(40, 40, 48)); B.world((6, 6, 8), .1)
    ph = phone((0, 0, 2.2), 'default', 1.3)
    ph.keyframe_insert('rotation_euler', frame=0); ph.rotation_euler = (0, 0, .5); ph.keyframe_insert('rotation_euler', frame=n)
    for i in range(14):
        c = B.box((0, 0, 0), (.9, .45, .15), (150, 200, 140), .02)
        c.location = (math.cos(i) * 2.2, -.5 + math.sin(i * 1.7), 6 + i * .6); c.keyframe_insert('location', frame=0)
        c.location.z = -1 + i * .05; c.keyframe_insert('location', frame=n); c.rotation_euler = (i, i * .5, i * .3)
    cam, tg = B.camera(30); B.cam_path(cam, tg, [(0, (2.5, -6, 2.0), (0, 0, 2.2), 30), (n, (-2, -6.2, 2.6), (0, 0, 2.2), 32)])

@shot(START[8])
def sponsored(n, env):
    room((210, 200, 190), (140, 100, 70)); sofa((0, 2.4, 0))
    ph = phone((0, .4, 1.9), 'ads', .9)
    cam, tg = B.camera(40); B.cam_path(cam, tg, [(0, (0, -2.2, 2.4), (0, .4, 2.5), 45), (n, (0, -1.6, 2.6), (0, .4, 2.6), 55)])
    B.area((-2, -3, 4), (0, 0, 2), 500, 5); B.point((0, -.5, 2.5), 80, (255, 220, 150))

@shot(S(8, 'alguien', dt=-.1))
def paid(n, env):
    stage(beams=((-1.4, 0), (1.4, 0))); B.world((10, 4, 6), .2)
    u = B.person((-1.4, 0, 0), shirt=(240, 120, 60), pants=(50, 60, 110), name='u', rot=-.3); B.pose(u, n, [(0, 'phone')]); B.mood(u, 'surprised'); B.idle(u, 0, n)
    phone((-1.75, -.45, 1.62), 'ads', .22, (0, 0, .0))
    b = B.person((1.6, .2, 0), suit=(230, 90, 60), pants=(40, 40, 50), name='sh', rot=.3); B.pose(b, n, [(0, 'both')]); B.mood(b, 'sad'); B.idle(b, 0, n)
    for i in range(8):
        c = B.cyl((0, 0, 0), .16, .05, (255, 200, 60), 16, metal=1, rough=.25, rot=(math.pi / 2, 0, 0))
        for f in range(0, n + 1, 3):
            k = ((f / n) * 1.6 + i / 8) % 1; c.location = (1.6 - k * 3.0, -.4, 1.5 + math.sin(k * math.pi) * 1.4); c.keyframe_insert('location', frame=f)
    cam, tg = B.camera(30); B.cam_path(cam, tg, [(0, (0, -7, 2.4), (0, 0, 1.6), 28), (n, (0, -5.6, 1.6), (0, 0, 1.6), 30)])

@shot(START[9])
def ending(n, env):
    stage(beams=((0, 0),)); B.world((10, 4, 6), .2)
    p = B.person((0, 0, 0), shirt=(240, 120, 60), pants=(50, 60, 110), name='u'); B.pose(p, n, [(0, 'down'), (4, 'point'), (40, 'wave')]); B.mood(p, 'happy'); B.idle(p, 0, n, 1.3); B.hop(p, 40, n, .08, 7)
    cam, tg = B.camera(30); B.cam_path(cam, tg, [(0, (0, -6, 2.6), (0, 0, 1.6), 28), (n, (0, -3.4, 1.9), (0, 0, 1.9), 34)])

def bounds():
    out = []
    for i, (t0, fn) in enumerate(SH):
        t1 = SH[i + 1][0] if i + 1 < len(SH) else TOTAL
        out.append((t0, t1, fn))
    return out

if __name__ == '__main__':
    i = int(sys.argv[1]); prev = len(sys.argv) > 2 and sys.argv[2] == 'preview'
    t0, t1, fn = bounds()[i]; n = max(int(round((t1 - t0) * B.FPS)), 1)
    B.reset(samples=6 if prev else 12)
    env = B.voice_env(os.path.join(HERE, 'audio_mix.m4a'))
    fn(n, env)
    out = os.path.join(HERE, 'frames', f's{i:02d}')
    if prev: B.render(out + '_prev', n // 2, n // 2)
    else: B.render(out, 0, n)
