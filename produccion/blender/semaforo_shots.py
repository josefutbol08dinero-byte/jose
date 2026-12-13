"""Tomas del Short "El primer semáforo". Uso:
ASSETS=... PCT=.. SAMPLES=.. python semaforo_shots.py SHOT OUT_DIR [frames]
Todas las tomas son animadas (15 fps, la cámara se mueve de verdad). Cada toma escribe sus cuadros PNG y
anchors.json con los puntos 3D proyectados EN CADA CUADRO (para que los personajes 2D de Remotion sigan el paralaje).
"""
import sys, os, math, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
import city_lib as C

SHOT, OUT = sys.argv[1], sys.argv[2]
FR = sys.argv[3] if len(sys.argv) > 3 else None
PCT = int(os.environ.get('PCT', '60'))
SAMPLES = int(os.environ.get('SAMPLES', '8'))
FPS = 15
HERE = os.path.dirname(os.path.abspath(__file__))
PLAN = json.load(open(os.path.join(HERE, '..', 'semaforo', 'shots.json')))
SH = {s['name']: s for s in PLAN['shots']}[SHOT]
EV = PLAN['events']
N = int(round((SH['t1'] - SH['t0']) * FPS)) + 1
frames = list(range(1, N + 1))


def F(event):
    """Cuadro (dentro de esta toma) en que ocurre un evento de la narración."""
    t = EV[event] if isinstance(event, str) else event
    return max(1, min(N, int(round((t - SH['t0']) * FPS)) + 1))


anchors = {}   # nombre -> (objeto o None, punto local/mundial)
rnd = random.Random(11)
fog = None
exposure = 0.15
blur_shutter = 0.5


# ------------------------------------------------------------------------------------------------ utilidades
def key(obj, path, frame, value, interp=None):
    setattr(obj, path, value)
    obj.keyframe_insert(path, frame=frame)
    if interp:
        for fc in obj.animation_data.action.fcurves:
            if fc.data_path == path:
                for kp in fc.keyframe_points:
                    kp.interpolation = interp


def emit(m, frame, strength=None, color=None, const=True):
    b = m.node_tree.nodes['Principled BSDF']
    if strength is not None:
        b.inputs['Emission Strength'].default_value = strength
        b.inputs['Emission Strength'].keyframe_insert('default_value', frame=frame)
    if color is not None:
        b.inputs['Emission Color'].default_value = (*color, 1)
        b.inputs['Emission Color'].keyframe_insert('default_value', frame=frame)
        b.inputs['Base Color'].default_value = (*color, 1)
        b.inputs['Base Color'].keyframe_insert('default_value', frame=frame)
    if const:
        for fc in m.node_tree.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = 'CONSTANT'


def light(name, loc, energy, color=(1, 0.75, 0.45), r=0.1, kind='POINT'):
    L = bpy.data.objects.new(name, bpy.data.lights.new(name, kind))
    C.col().objects.link(L)
    L.data.energy = energy
    L.data.color = color
    L.data.shadow_soft_size = r
    L.location = loc
    return L


def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None)
    C.col().objects.link(e)
    e.location = loc
    if parent:
        e.parent = parent
    return e


def group(name, parts, loc=(0, 0, 0)):
    root = empty(name)
    for p in parts:
        p.parent = root
    root.location = loc
    return root


def shadow_proxy(name, loc, h=1.75, w=0.45, parent=None):
    """Caja invisible para la cámara que proyecta la sombra real del personaje 2D."""
    o = C.box(name, (loc[0], loc[1], loc[2] + h / 2), (w * 0.6, w, h), C._m('proxy', (0.5, 0.5, 0.5), 0.9))
    o.visible_camera = False
    o.visible_diffuse = False
    o.visible_glossy = False
    o.visible_transmission = False
    if parent:
        o.parent = parent
    return o


def cam_path(cam, tgt, keys, lens=None):
    """keys: [(frame, loc, target)] con interpolación suave."""
    for fr, loc, tg in keys:
        cam.location = loc
        cam.keyframe_insert('location', frame=fr)
        tgt.location = tg
        tgt.keyframe_insert('location', frame=fr)
    if lens:
        for fr, l in lens:
            cam.data.lens = l
            cam.data.keyframe_insert('lens', frame=fr)


def spokes_wheel(name, loc, r, m_tire, m_spoke, n=10, width=0.08):
    parts = [C.cyl(name + 't', (0, 0, 0), r, width, m_tire, (math.pi / 2, 0, 0), 32, r2=r),
             C.cyl(name + 'h', (0, 0, 0), r * 0.16, width + 0.06, m_spoke, (math.pi / 2, 0, 0), 12)]
    inner = C.cyl(name + 'in', (0, 0, 0), r * 0.86, width + 0.004, C._m('hole', (0.01, 0.01, 0.01), 0.9), (math.pi / 2, 0, 0), 32)
    inner.hide_render = True  # sólo referencia
    for k in range(n):
        a = k / n * math.pi
        s = C.box(name + 's%d' % k, (0, 0, 0), (r * 1.85, width * 0.5, 0.035), m_spoke)
        s.rotation_euler = (0, a, 0)
        parts.append(s)
    w = group(name, parts, loc)
    return w


def spin(wheel, r, xs, frames_):
    """Gira la rueda según la distancia recorrida."""
    for j, fr in enumerate(frames_):
        wheel.rotation_euler = (0, (xs[j] - xs[0]) / r, 0)
        wheel.keyframe_insert('rotation_euler', frame=fr)
    for fc in wheel.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = 'LINEAR'


def drive(root, xs, frames_, y=None, rot=None):
    for j, fr in enumerate(frames_):
        root.location.x = xs[j]
        if y is not None:
            root.location.y = y
        root.keyframe_insert('location', frame=fr)
    if rot is not None:
        root.rotation_euler = (0, 0, rot)
    for fc in root.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = 'LINEAR'


# ------------------------------------------------------------------------------------------------ Londres 1868
def gas_lamp(name, loc):
    iron = C._m('lampiron', (0.02, 0.025, 0.02), 0.5, 0.7)
    glow = C._m('gasglow', (1, 0.8, 0.5), 0.2, 0, (1.0, 0.62, 0.28), 9)
    glass = C._m('gasglass', (0.9, 0.9, 0.85), 0.05)
    x, y, z = loc
    p = [C.cyl(name + 'b', (0, 0, 0.35), 0.16, 0.7, iron, verts=12, r2=0.09),
         C.cyl(name + 'p', (0, 0, 1.9), 0.055, 2.6, iron, verts=10),
         C.box(name + 'bar', (0, 0, 3.0), (0.6, 0.05, 0.05), iron),
         C.cyl(name + 'lb', (0, 0, 3.25), 0.13, 0.08, iron, verts=4, r2=0.2),
         C.box(name + 'gl', (0, 0, 3.5), (0.32, 0.32, 0.42), glow, 0.02),
         C.cyl(name + 'lr', (0, 0, 3.82), 0.28, 0.2, iron, verts=4, r2=0.05),
         C.cyl(name + 'fin', (0, 0, 3.98), 0.03, 0.14, iron, verts=6)]
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        p.append(C.box(name + 'f%d' % k, (0.16 * math.cos(a) * 1.41, 0.16 * math.sin(a) * 1.41, 3.5), (0.03, 0.03, 0.44), iron))
    for P in p:
        P.rotation_euler.z += math.pi / 4 if 'lb' in P.name or 'lr' in P.name else 0
    g = group(name, p, loc)
    light(name + 'L', (x, y, z + 3.5), 45, (1.0, 0.66, 0.34), 0.12)
    return g


def knight_signal(loc):
    """El semáforo de gas de Westminster (1868): pedestal, columna, brazos de semáforo y farol rojo/verde."""
    x, y, z = loc
    iron = C.mat('kiron', (0.025, 0.08, 0.045), 0.42, 0.55)
    gold = C.mat('kgold', (0.85, 0.58, 0.18), 0.28, 1.0)
    stone = C.texmat('kstone', 'castle_brick_02_white', 1.0)
    armred = C.mat('karm', (0.55, 0.03, 0.02), 0.4)
    armw = C.mat('karmw', (0.85, 0.85, 0.8), 0.4)
    red = C.mat('kred', (0.5, 0.02, 0.01), 0.1, 0, (1.0, 0.04, 0.01), 0.0)
    green = C.mat('kgreen', (0.02, 0.4, 0.1), 0.1, 0, (0.1, 1.0, 0.25), 0.0)
    dark = C.mat('kdark', (0.005, 0.005, 0.005), 0.9)
    O = {}
    root = empty('knight', loc)
    parts = [C.cyl('island', (0, 0, 0.08), 1.25, 0.16, stone, verts=32),
             C.cyl('ped0', (0, 0, 0.26), 0.66, 0.2, iron, verts=8, bevel=0.02),
             C.cyl('ped', (0, 0, 0.95), 0.55, 1.2, iron, verts=8, r2=0.46),
             C.cyl('pedring', (0, 0, 0.42), 0.6, 0.06, gold, verts=8),
             C.cyl('pedtop', (0, 0, 1.6), 0.52, 0.14, iron, verts=8, bevel=0.02),
             C.cyl('pedring2', (0, 0, 1.68), 0.4, 0.05, gold, verts=8),
             C.box('cavity', (0, -0.42, 0.95), (0.4, 0.06, 0.7), dark),
             C.cyl('col', (0, 0, 3.45), 0.17, 3.5, iron, verts=20, r2=0.12),
             C.cyl('cring1', (0, 0, 1.8), 0.21, 0.1, gold, verts=20),
             C.cyl('cring2', (0, 0, 3.3), 0.17, 0.06, gold, verts=20),
             C.cyl('cap', (0, 0, 5.25), 0.16, 0.25, gold, verts=20, r2=0.3),
             C.box('house', (0, 0, 5.7), (0.28, 0.36, 0.65), iron, 0.02),
             C.cyl('lbase', (0, 0, 6.08), 0.24, 0.1, gold, verts=8),
             C.cyl('lamp', (0, 0, 6.38), 0.28, 0.5, iron, verts=8),
             C.cyl('roof', (0, 0, 6.8), 0.36, 0.34, iron, verts=8, r2=0.04),
             C.cyl('fin', (0, 0, 7.02), 0.06, 0.12, gold, verts=12)]
    for k in range(8):  # estrías decorativas
        a = k / 8 * 2 * math.pi
        parts.append(C.box('fl%d' % k, (0.15 * math.cos(a), 0.15 * math.sin(a), 3.45), (0.03, 0.03, 3.3), gold if k % 2 else iron))
    # lentes: rojo arriba, verde abajo, en las 4 caras
    for k in range(4):
        a = k * math.pi / 2
        cx, cy = 0.27 * math.cos(a), 0.27 * math.sin(a)
        rot = (math.pi / 2, 0, a + math.pi / 2)
        parts.append(C.cyl('lr%d' % k, (cx, cy, 6.5), 0.09, 0.04, red, rot, 20))
        parts.append(C.cyl('lg%d' % k, (cx, cy, 6.26), 0.09, 0.04, green, rot, 20))
    for p in parts:
        p.parent = root
    # puerta del pedestal (bisagra)
    hinge = empty('hinge', (-0.21, -0.47, 0.95), root)
    door = C.box('door', (0.21, -0.02, 0), (0.42, 0.04, 0.72), iron, 0.01)
    door.parent = hinge
    knob = C.cyl('knob', (0.36, -0.06, 0), 0.03, 0.05, gold, (math.pi / 2, 0, 0), 10)
    knob.parent = hinge
    O['door'] = hinge
    # brazos del semáforo (se mueven a mano)
    arms = []
    for s in (1, -1):
        pv = empty('armpv', (0.19 * s, 0, 5.85), root)
        a = C.box('arm', (0.0, 0.75 * s, 0), (0.04, 1.3, 0.17), armred, 0.01)
        st = C.box('armst', (0.0, 0.95 * s, 0), (0.05, 0.1, 0.18), armw)
        a.parent = pv
        st.parent = pv
        pv['side'] = s
        arms.append(pv)
    O['arms'] = arms
    # palanca
    lv = empty('leverpv', (0.5, 0.12, 1.05), root)
    rod = C.cyl('rod', (0, 0, 0.32), 0.025, 0.64, gold, verts=8)
    hnd = C.cyl('hnd', (0, 0, 0.66), 0.045, 0.12, iron, (0, math.pi / 2, 0), 10)
    rod.parent = lv
    hnd.parent = lv
    O['lever'] = lv
    O['red'], O['green'] = red, green
    O['lamp'] = light('klamp', (x, y, z + 6.38), 0, (1, 0.1, 0.05), 0.1)
    O['root'] = root
    return O


def set_arms(O, frame, ang):
    """ang: 0 = horizontal (PARE), ~0.8 = precaución, 1.4 = abajo (SIGA)."""
    for pv in O['arms']:
        pv.rotation_euler = (-ang * pv['side'], 0, 0)
        pv.keyframe_insert('rotation_euler', frame=frame)


def set_lamp(O, frame, color, strength=14):
    emit(O['red'], frame, strength if color == 'red' else 0.0)
    emit(O['green'], frame, strength if color == 'green' else 0.0)
    L = O['lamp']
    L.data.energy = 0 if color is None else 60
    L.data.color = (1, 0.12, 0.05) if color == 'red' else (0.2, 1, 0.35)
    L.data.keyframe_insert('energy', frame=frame)
    L.data.keyframe_insert('color', frame=frame)
    for fc in L.data.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = 'CONSTANT'


def clock_tower(loc):
    x, y, z = loc
    st = C.mat('tstone', (0.62, 0.55, 0.4), 0.75)
    dk = C.mat('tdark', (0.12, 0.1, 0.08), 0.8)
    face = C.mat('tface', (0.95, 0.9, 0.7), 0.4, 0, (1.0, 0.85, 0.55), 2.5)
    gold = C.mat('tgold', (0.8, 0.6, 0.2), 0.3, 1.0)
    roof = C.mat('troof', (0.06, 0.08, 0.1), 0.5, 0.4)
    p = [C.box('tw', (0, 0, 28), (10, 10, 56), st)]
    for s in range(4):  # nervaduras verticales
        a = s * math.pi / 2
        for k in range(-2, 3):
            cx = 5.05 * math.cos(a) - k * 1.9 * math.sin(a)
            cy = 5.05 * math.sin(a) + k * 1.9 * math.cos(a)
            p.append(C.box('rib', (cx, cy, 28), (0.35, 0.35, 56) if s % 2 == 0 else (0.35, 0.35, 56), st))
        for h in range(6, 56, 6):
            p.append(C.box('win', (5.06 * math.cos(a), 5.06 * math.sin(a), h), (0.2 if s % 2 == 0 else 7, 7 if s % 2 == 0 else 0.2, 0.25), dk))
    p.append(C.box('clk', (0, 0, 61), (11.4, 11.4, 10), st, 0.1))
    for s in range(4):
        a = s * math.pi / 2
        p.append(C.cyl('face', (5.75 * math.cos(a), 5.75 * math.sin(a), 61), 3.6, 0.2, face, (math.pi / 2, 0, a + math.pi / 2), 48))
        p.append(C.cyl('rim', (5.72 * math.cos(a), 5.72 * math.sin(a), 61), 4.0, 0.15, gold, (math.pi / 2, 0, a + math.pi / 2), 48))
        p.append(C.box('hand', (5.9 * math.cos(a), 5.9 * math.sin(a), 61.9), (0.25 if s % 2 == 0 else 0.1, 0.1 if s % 2 == 0 else 0.25, 2.0), dk))
    p.append(C.box('bel', (0, 0, 69), (9.5, 9.5, 6), dk))
    for s in range(4):
        a = s * math.pi / 2
        for k in (-3, -1, 1, 3):
            p.append(C.box('col', (4.8 * math.cos(a) - k * math.sin(a), 4.8 * math.sin(a) + k * math.cos(a), 69), (0.5, 0.5, 6), st))
    sp = C.cyl('spire', (0, 0, 81), 7.2, 18, roof, verts=4, r2=0.3)
    sp.rotation_euler.z = math.pi / 4
    p.append(sp)
    p.append(C.cyl('top', (0, 0, 92), 0.3, 4, gold, verts=8, r2=0.05))
    for cx in (-5, 5):
        for cy in (-5, 5):
            p.append(C.cyl('pin', (cx, cy, 75), 0.9, 6, roof, verts=4, r2=0.05))
    # palacio a un lado
    pal = C.box('palace', (-34, 14, 13), (60, 16, 26), st)
    p.append(pal)
    for k in range(-14, 15):
        p.append(C.cyl('ppin', (-34 + k * 2.1, 6.2, 28), 0.35, 4, roof, verts=4, r2=0.02))
        p.append(C.box('pwin', (-34 + k * 2.1, 5.95, 13), (0.9, 0.12, 18), dk))
    return group('tower', p, loc)


def carriage(name, color=(0.06, 0.03, 0.025)):
    body = C._m('cb%.2f' % color[0], color, 0.35, 0, coat=0.6)
    blk = C._m('cblk', (0.015, 0.012, 0.01), 0.55)
    gold = C._m('cgold', (0.8, 0.55, 0.2), 0.3, 1.0)
    win = C._m('cwin', (0.02, 0.025, 0.03), 0.05)
    wood = C._m('cwood', (0.18, 0.09, 0.04), 0.6)
    lampm = C._m('clamp', (1, 0.8, 0.5), 0.2, 0, (1.0, 0.65, 0.3), 6)
    p = [C.box(name + 'body', (0, 0, 1.35), (2.1, 1.3, 1.2), body, 0.08),
         C.box(name + 'low', (0.1, 0, 0.8), (1.6, 1.15, 0.2), body, 0.05),
         C.box(name + 'roof', (0, 0, 2.0), (2.25, 1.42, 0.08), blk, 0.03),
         C.box(name + 'seat', (1.35, 0, 1.75), (0.55, 1.2, 0.12), blk, 0.03),
         C.box(name + 'boot', (1.3, 0, 1.25), (0.5, 1.1, 0.7), body, 0.05),
         C.box(name + 'axr', (-0.75, 0, 0.62), (0.08, 1.5, 0.08), blk),
         C.box(name + 'axf', (0.85, 0, 0.47), (0.08, 1.5, 0.08), blk)]
    for sy in (-0.66, 0.66):
        p.append(C.box(name + 'win', (-0.25, sy, 1.55), (0.7, 0.03, 0.5), win))
        p.append(C.box(name + 'dline', (0.25, sy, 1.35), (0.04, 0.03, 1.0), gold))
        p.append(C.box(name + 'trim', (0, sy, 0.98), (2.1, 0.03, 0.05), gold))
        p.append(C.box(name + 'shaft', (2.4, sy * 0.7, 0.85), (2.6, 0.06, 0.06), wood))
        p.append(C.box(name + 'lamp', (1.62, sy * 0.95, 1.95), (0.14, 0.14, 0.22), lampm, 0.02))
    wheels = []
    for wx, wr in ((-0.75, 0.62), (0.85, 0.47)):
        for sy in (-0.74, 0.74):
            w = spokes_wheel(name + 'w', (wx, sy, wr), wr, blk, C._m('cspk', (0.35, 0.05, 0.03), 0.5))
            wheels.append((w, wr))
    root = group(name, p)
    for w, wr in wheels:
        w.parent = root
    return root, wheels


def london(dark=0.0, seed=3):
    """Calle victoriana: empedrado, faroles de gas, niebla. dark: 0 (atardecer) a 1 (noche)."""
    global fog, exposure
    C.sky('kloofendal_overcast_puresky', rot=40, strength=0.45 * (1 - 0.6 * dark),
          sun_rot=(70, 0, 30), sun_energy=0.5 * (1 - 0.7 * dark), sun_color=(0.75, 0.82, 1.0), sun_angle=5)
    C.avenue(-55, 75, far_buildings=True, seed=seed, road_tex=('cobblestone_floor_04', 0.55), paint=False,
             lamp='street_lamp_01', modern=False, trees=False)
    # quitar los postes modernos de la avenida y poner faroles de gas
    for o in list(bpy.data.objects):
        if o.name.startswith('street_lamp_01'):
            for ch in o.children_recursive:
                ch.hide_render = True
            o.hide_render = True
    for k, x in enumerate(range(-50, 75, 12)):
        gas_lamp('gl%d' % k, (x, 0.6, 0.14))
        gas_lamp('gr%d' % k, (x + 6, -12.6, 0.14))
    # suelo más allá de la avenida (para la torre)
    C.box('farground', (140, -6, -0.05), (140, 120, 0.1), C.texmat('fg', 'cobblestone_floor_04', 0.55))
    clock_tower((128, -6, 0))
    # barriles y cajas sobre la acera
    for k in range(10):
        C.place('barrel_03', (rnd.uniform(-40, 60), rnd.choice([2.6, 3.2, -14.4, -15.0]), 0.14), rnd.uniform(0, 6))
    for k in range(4):
        C.place('old_military_crate', (rnd.uniform(-40, 60), rnd.choice([3.0, -14.8]), 0.14), rnd.uniform(0, 6))
    fog = dict(start=3, depth=95 - 30 * dark, color=(0.36 * (1 - 0.5 * dark), 0.4 * (1 - 0.5 * dark), 0.47 * (1 - 0.45 * dark)), amount=0.8)
    exposure = 0.6 + 0.6 * dark


def traffic(lanes, seed=5):
    """Carruajes en movimiento. lanes: [(y, dir, x_start, speed)]"""
    out = []
    for i, (y, d, x0, v) in enumerate(lanes):
        root, wheels = carriage('car%d' % i, rnd.choice([(0.06, 0.03, 0.025), (0.02, 0.05, 0.03), (0.08, 0.01, 0.01), (0.02, 0.02, 0.04)]))
        xs = [x0 + d * v * (f - 1) / FPS for f in frames]
        drive(root, xs, frames, y, 0 if d == 1 else math.pi)
        for w, wr in wheels:
            spin(w, wr, [abs(a - xs[0]) for a in xs], frames)
        # caballo 2D (Remotion) delante de las varas + cochero
        anchors[f'horse{i}'] = (root, (2.9, 0, 0))
        anchors[f'horse{i}_top'] = (root, (2.9, 0, 1.75))
        anchors[f'horse{i}_back'] = (root, (1.9, 0, 0))
        anchors[f'coach{i}'] = (root, (1.35, 0, 1.82))
        anchors[f'coach{i}_top'] = (root, (1.35, 0, 2.75))
        shadow_proxy(f'hsh{i}', (2.4, 0, 0), 1.6, 0.4, root).scale = (4, 1, 1)
        out.append(root)
    return out


def bobby_anchor(name, loc, h=1.8):
    anchors[name] = (None, loc)
    anchors[name + '_top'] = (None, (loc[0], loc[1], loc[2] + h))
    shadow_proxy(name + 'sh', loc, h)


# ------------------------------------------------------------------------------------------------ ferrocarril
def railway(seed=6):
    global fog, exposure
    C.sky('qwantani_moonrise_puresky', rot=150, strength=0.12, sun_rot=(60, 0, 150), sun_energy=0.3,
          sun_color=(0.6, 0.7, 1.0), sun_angle=1)
    ground = C.mat('rground', (0.035, 0.04, 0.025), 0.95)
    C.box('ground', (40, 0, -0.05), (400, 300, 0.1), ground)
    ballast = C.texmat('ballast', 'bicolour_gravel', 0.8)
    C.box('ballast', (40, 0, 0.12), (400, 3.8, 0.24), ballast, 0.08)
    planks = C.texmat('planks', 'brown_planks_05', 0.6)
    steel = C.mat('rail', (0.45, 0.42, 0.4), 0.25, 1.0)
    x = -120
    while x < 200:
        C.box('slp', (x, 0, 0.27), (0.24, 2.6, 0.12), planks)
        x += 0.68
    for sy in (-0.72, 0.72):
        C.box('rail', (40, sy, 0.4), (320, 0.07, 0.15), steel)
    # postes de telégrafo
    pole = C.mat('pole', (0.1, 0.07, 0.05), 0.8)
    for k in range(-4, 12):
        C.cyl('tp', (k * 30 + 12, -3.6, 3.5), 0.1, 7, pole, verts=8)
        C.box('tpx', (k * 30 + 12, -3.6, 6.6), (0.1, 1.6, 0.1), pole)
    # pueblo con faroles blancos (lo que confundía a los maquinistas)
    wall = C.mat('house', (0.1, 0.09, 0.08), 0.8)
    winw = C.mat('winw', (1, 1, 1), 0.3, 0, (1.0, 0.95, 0.85), 6)
    roofm = C.mat('rroof', (0.05, 0.05, 0.06), 0.7)
    lampw = C.mat('lampw', (1, 1, 1), 0.2, 0, (1.0, 0.97, 0.9), 22)
    for k in range(14):
        hx, hy = rnd.uniform(10, 150), rnd.choice([1, -1]) * rnd.uniform(9, 40)
        if hy < 0 and 4 < hx < 34:  # deja libre el sitio de la cámara de la toma l8
            hx += 30
        w_, d_, h_ = rnd.uniform(5, 9), rnd.uniform(5, 8), rnd.uniform(4, 7)
        C.box('h', (hx, hy, h_ / 2), (w_, d_, h_), wall)
        r = C.cyl('hr', (hx, hy, h_ + 1.4), w_ * 0.75, 2.8, roofm, verts=4, r2=0.2)
        r.rotation_euler.z = math.pi / 4
        r.scale = (1, d_ / w_, 1)
        for j in range(2):
            C.box('hw', (hx - w_ / 2 - 0.02, hy + (j - 0.5) * 2.2, h_ * 0.5), (0.05, 0.8, 1.0), winw)
    lamps = []
    for k in range(9):
        lx, ly = rnd.uniform(15, 130), rnd.choice([1, -1]) * rnd.uniform(5, 18)
        C.cyl('lp', (lx, ly, 2), 0.06, 4, pole, verts=8)
        C.cyl('lpl', (lx, ly, 4.15), 0.16, 0.3, lampw, verts=12)
        light('lpL', (lx, ly, 4.15), 80, (1, 0.96, 0.9), 0.1)
        lamps.append((lx, ly, 4.15))
    fog = dict(start=8, depth=160, color=(0.02, 0.028, 0.05), amount=0.6)
    exposure = 0.5
    return lamps


def rail_signal(loc):
    """Poste de señal ferroviaria con farol: vidrio rojo delante de una llama blanca."""
    x, y, z = loc
    post = C.mat('spost', (0.75, 0.72, 0.65), 0.6)
    blk = C.mat('sblk', (0.02, 0.02, 0.02), 0.5, 0.3)
    lens = C.mat('slens', (1, 1, 1), 0.1, 0, (1.0, 0.95, 0.85), 30)
    redg = C.mat('sredg', (0.6, 0.02, 0.01), 0.05, 0, (1.0, 0.03, 0.01), 18)
    armm = C.mat('sarm', (0.6, 0.03, 0.02), 0.4)
    p = [C.box('sp', (0, 0, 3.4), (0.22, 0.22, 6.8), post),
         C.cyl('spt', (0, 0, 7.0), 0.1, 0.4, blk, verts=8, r2=0.02),
         C.box('sbox', (-0.2, 0, 5.6), (0.36, 0.36, 0.5), blk, 0.03),
         C.cyl('shood', (-0.4, 0, 5.62), 0.17, 0.16, blk, (0, math.pi / 2, 0), 20),
         C.cyl('slens', (-0.41, 0, 5.62), 0.12, 0.06, lens, (0, math.pi / 2, 0), 24)]
    for k in range(12):  # escalera
        p.append(C.box('rung', (0.2, 0, 0.5 + k * 0.45), (0.04, 0.4, 0.03), blk))
    for sy in (-0.2, 0.2):
        p.append(C.box('lad', (0.2, sy, 3.0), (0.03, 0.03, 5.6), blk))
    root = group('rsig', p, loc)
    glass = C.cyl('redglass', (-0.48, 0, 5.62), 0.13, 0.025, redg, (0, math.pi / 2, 0), 24)
    glass.parent = root
    pv = empty('sarmpv', (-0.15, 0.13, 6.3), root)
    arm = C.box('sarm', (0, 0.75, 0), (0.04, 1.4, 0.2), armm, 0.01)
    arm.parent = pv
    L = light('sigL', (x - 0.6, y, z + 5.62), 30, (1, 0.95, 0.9), 0.05)
    return dict(root=root, lens=lens, glass=glass, redg=redg, arm=pv, light=L, head=(x - 0.45, y, z + 5.62))


def locomotive(name='loco'):
    body = C.mat('lgreen', (0.01, 0.12, 0.04), 0.3, 0.1, coat=1.0)
    blk = C.mat('lblk', (0.015, 0.015, 0.015), 0.45, 0.2)
    brass = C.mat('lbrass', (0.85, 0.6, 0.2), 0.25, 1.0)
    red = C.mat('lred', (0.5, 0.03, 0.02), 0.35)
    fire = C.mat('lfire', (1, 0.5, 0.2), 0.3, 0, (1.0, 0.45, 0.12), 8)
    headm = C.mat('lhead', (1, 1, 1), 0.1, 0, (1.0, 0.92, 0.75), 25)
    p = [C.box('lframe', (0, 0, 0.95), (8.2, 1.6, 0.35), blk),
         C.cyl('boiler', (0.7, 0, 2.15), 0.85, 5.2, body, (0, math.pi / 2, 0), 32),
         C.cyl('smoke', (3.55, 0, 2.15), 0.9, 0.7, blk, (0, math.pi / 2, 0), 32),
         C.cyl('door', (3.92, 0, 2.15), 0.7, 0.06, blk, (0, math.pi / 2, 0), 32),
         C.cyl('chim', (3.5, 0, 3.4), 0.24, 1.0, blk, verts=20, r2=0.3),
         C.cyl('chimtop', (3.5, 0, 3.95), 0.36, 0.14, blk, verts=20),
         C.cyl('dome', (1.4, 0, 3.15), 0.4, 0.5, brass, verts=24, r2=0.3),
         C.cyl('safety', (-0.6, 0, 3.1), 0.16, 0.4, brass, verts=16),
         C.box('cab', (-2.7, 0, 2.35), (1.9, 2.3, 2.5), body, 0.05),
         C.box('cabroof', (-2.7, 0, 3.66), (2.2, 2.5, 0.1), blk, 0.03),
         C.box('cabin', (-2.7, 0, 2.3), (1.7, 2.1, 2.3), C._m('cabint', (0.02, 0.02, 0.02), 0.9)),
         C.box('firebox', (-1.85, 0, 1.6), (0.1, 0.6, 0.5), fire),
         C.box('beam', (4.05, 0, 0.95), (0.18, 2.3, 0.4), red, 0.02),
         C.box('tender', (-5.4, 0, 1.85), (3.2, 2.3, 1.7), body, 0.05),
         C.box('coal', (-5.4, 0, 2.75), (2.9, 2.0, 0.2), C._m('coal', (0.01, 0.01, 0.01), 0.95))]
    for b in (-0.1, 1.6, 3.0):
        p.append(C.cyl('band', (b, 0, 2.15), 0.865, 0.06, brass, (0, math.pi / 2, 0), 32))
    for sy in (-0.85, 0.85):
        p.append(C.cyl('buf', (4.25, sy, 0.95), 0.1, 0.3, blk, (0, math.pi / 2, 0), 12))
        p.append(C.cyl('bufh', (4.42, sy, 0.95), 0.18, 0.04, brass, (0, math.pi / 2, 0), 16))
        p.append(C.box('cabwin', (-2.2, sy * 1.36, 2.9), (0.5, 0.03, 0.5), fire if sy < 0 else C._m('cabint', (0.02, 0.02, 0.02), 0.9)))
        p.append(C.box('rod', (0.4, sy * 0.95, 0.75), (3.4, 0.05, 0.1), C._m('steel2', (0.6, 0.6, 0.6), 0.3, 1.0)))
    p.append(C.cyl('headl', (4.05, 0, 1.4), 0.16, 0.14, headm, (0, math.pi / 2, 0), 16))
    root = group(name, p)
    wheels = []
    for wx, wr in ((-1.3, 0.85), (0.4, 0.85), (2.1, 0.85), (3.4, 0.45), (-4.6, 0.5), (-6.2, 0.5)):
        for sy in (-0.8, 0.8):
            w = spokes_wheel('lw', (wx, sy, wr + 0.32), wr, red if wr > 0.6 else blk, red if wr > 0.6 else blk, 14 if wr > 0.6 else 8, 0.12)
            w.parent = root
            wheels.append((w, wr))
    hl = light('lheadL', (4.3, 0, 1.4), 120, (1, 0.9, 0.7), 0.1, 'SPOT')
    hl.parent = root
    hl.rotation_euler = (0, math.pi / 2, 0)
    hl.data.spot_size = math.radians(50)
    return root, wheels


# ------------------------------------------------------------------------------------------------ Detroit 1920 / moderno
def oldcar(name, color=(0.01, 0.01, 0.012)):
    paint = C._m('oc%.2f%.2f' % color[:2], color, 0.3, 0, coat=0.8)
    blk = C._m('ocblk', (0.01, 0.01, 0.01), 0.6)
    brass = C._m('ocbrass', (0.8, 0.6, 0.25), 0.3, 1.0)
    glass = C._m('ocglass', (0.04, 0.05, 0.06), 0.05)
    p = [C.box(name + 'ch', (0, 0, 0.62), (3.5, 1.3, 0.16), blk),
         C.box(name + 'hood', (1.05, 0, 0.98), (1.2, 0.85, 0.6), paint, 0.06),
         C.box(name + 'rad', (1.7, 0, 1.0), (0.1, 0.9, 0.75), brass, 0.02),
         C.box(name + 'cab', (-0.4, 0, 1.3), (1.6, 1.3, 1.25), paint, 0.05),
         C.box(name + 'wind', (0.42, 0, 1.75), (0.04, 1.1, 0.5), glass),
         C.box(name + 'roof', (-0.4, 0, 2.2), (1.85, 1.42, 0.08), blk, 0.03),
         C.box(name + 'trunk', (-1.45, 0, 1.0), (0.55, 1.2, 0.6), paint, 0.05)]
    for sy in (-0.66, 0.66):
        p.append(C.box(name + 'sw', (-0.35, sy, 1.62), (1.1, 0.03, 0.45), glass))
        p.append(C.box(name + 'run', (0.05, sy * 1.12, 0.48), (2.2, 0.3, 0.04), blk))
        for fx in (1.1, -1.25):
            f = C.cyl(name + 'fend', (fx, sy * 1.0, 0.55), 0.5, 0.32, paint, (math.pi / 2, 0, 0), 20)
            f.scale = (1, 1, 1)
        p.append(C.cyl(name + 'hl', (1.75, sy * 0.55, 1.2), 0.11, 0.16, C._m('ochl', (1, 1, 0.9), 0.1, 0, (1, 0.9, 0.7), 2), (0, math.pi / 2, 0), 14))
    root = group(name, p)
    wheels = []
    for wx in (1.1, -1.25):
        for sy in (-0.72, 0.72):
            w = spokes_wheel(name + 'w', (wx, sy, 0.42), 0.42, blk, C._m('ocspk', (0.75, 0.7, 0.6), 0.5), 12, 0.1)
            w.parent = root
            wheels.append((w, 0.42))
    return root, wheels


def tower_signal(loc):
    """Torre de señales de 4 caras (Detroit, 1920) con rojo, ámbar y verde."""
    iron = C.mat('tsi', (0.08, 0.09, 0.08), 0.5, 0.5)
    wood = C.mat('tsw', (0.35, 0.25, 0.15), 0.6)
    whitep = C.mat('tsp', (0.8, 0.78, 0.7), 0.5)
    L = {c: C.mat('ts' + c, col, 0.1, 0, em, 0.0) for c, col, em in
         (('red', (0.5, 0.02, 0.01), (1, 0.05, 0.01)), ('amber', (0.6, 0.35, 0.02), (1, 0.55, 0.02)), ('green', (0.02, 0.4, 0.1), (0.1, 1, 0.3)))}
    p = [C.cyl('tsb', (0, 0, 0.15), 1.4, 0.3, whitep, verts=32),
         C.cyl('tsp', (0, 0, 2.0), 0.14, 3.4, iron, verts=12),
         C.cyl('tsbooth', (0, 0, 4.4), 0.85, 1.5, whitep, verts=8),
         C.cyl('tswin', (0, 0, 4.6), 0.87, 0.6, C._m('tsg', (0.05, 0.06, 0.07), 0.05), verts=8),
         C.cyl('tsroof', (0, 0, 5.4), 1.2, 0.5, iron, verts=8, r2=0.2),
         C.box('tsbox', (0, 0, 6.35), (0.55, 0.55, 1.35), iron, 0.03)]
    for k in range(4):
        a = k * math.pi / 2
        for j, c in enumerate(('red', 'amber', 'green')):
            p.append(C.cyl('tsl', (0.285 * math.cos(a), 0.285 * math.sin(a), 6.8 - j * 0.42), 0.13, 0.04, L[c], (math.pi / 2, 0, a + math.pi / 2), 20))
            p.append(C.box('tsv', (0.32 * math.cos(a), 0.32 * math.sin(a), 6.93 - j * 0.42), (0.05 + 0.25 * abs(math.sin(a)), 0.05 + 0.25 * abs(math.cos(a)), 0.03), iron))
    g = group('tsig', p, loc)
    lt = light('tsL', (loc[0] + 0.6, loc[1] - 0.6, 6.4), 0, (1, 0.5, 0.1), 0.2)
    return g, L, lt


def set_tower(L, lt, frame, which):
    for c, m in L.items():
        emit(m, frame, 16.0 if c == which else 0.0)
    lt.data.energy = 80 if which else 0
    lt.data.color = {'red': (1, 0.1, 0.05), 'amber': (1, 0.55, 0.05), 'green': (0.2, 1, 0.4), None: (1, 1, 1)}[which]
    lt.data.keyframe_insert('energy', frame=frame)
    lt.data.keyframe_insert('color', frame=frame)
    for fc in lt.data.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = 'CONSTANT'


def traffic_light(loc):
    """Semáforo moderno en poste con brazo; las luces miran hacia -X (a los carros que vienen)."""
    x, y, z = loc
    pole = C.mat('tlpole', (0.25, 0.27, 0.28), 0.4, 0.8)
    blk = C.mat('tlblk', (0.02, 0.02, 0.02), 0.5)
    L = {c: C.mat('tl' + c, col, 0.1, 0, em, 0.0) for c, col, em in
         (('red', (0.5, 0.02, 0.01), (1, 0.03, 0.01)), ('amber', (0.6, 0.35, 0.02), (1, 0.5, 0.02)), ('green', (0.02, 0.4, 0.1), (0.1, 1, 0.35)))}
    p = [C.cyl('tlp', (0, 0, 3.0), 0.12, 6.0, pole, verts=16),
         C.box('tlarm', (0, -3.0, 5.85), (0.12, 6.0, 0.12), pole)]
    for hy in (-3.6, -5.6):
        p.append(C.box('tlh', (0, hy, 5.2), (0.32, 0.38, 1.05), blk, 0.03))
        for j, c in enumerate(('red', 'amber', 'green')):
            p.append(C.cyl('tll', (-0.17, hy, 5.52 - j * 0.32), 0.11, 0.03, L[c], (0, math.pi / 2, 0), 20))
            p.append(C.box('tlv', (-0.25, hy, 5.64 - j * 0.32), (0.18, 0.3, 0.02), blk))
    p.append(C.box('tlside', (-0.25, 0, 3.0), (0.3, 0.3, 0.8), blk))
    p.append(C.cyl('tlsl', (-0.41, 0, 3.2), 0.08, 0.03, L['red'], (0, math.pi / 2, 0), 16))
    g = group('tlight', p, loc)
    return g, L


# ------------------------------------------------------------------------------------------------ tomas
C.reset(fps=FPS, f0=1, f1=N)

if SHOT == 'l1':  # gancho: el policía dirige el tráfico junto al semáforo de gas... ¡y explota!
    london(0.25)
    O = knight_signal((0, -6, 0))
    set_lamp(O, 1, 'red'); set_arms(O, 1, 0.0)
    traffic([(-4.4, 1, -22, 4.2), (-7.9, -1, 14, 3.6), (-10.6, -1, 30, 4.0)])
    bobby_anchor('bobby', (-0.9, -7.0, 0.16))
    b = F('boom1')
    boom = light('boom', (-0.2, -6.7, 1.2), 0, (1, 0.5, 0.15), 0.6)
    for f, e in ((1, 0), (b - 1, 0), (b, 18000), (b + 2, 9000), (b + 6, 2500), (N, 600)):
        boom.data.energy = e
        boom.data.keyframe_insert('energy', frame=f)
    cam, tgt = C.camera((-8, -15.5, 1.7), (0, -6, 2.6), lens=24)
    cam_path(cam, tgt, [(1, (-8, -15.5, 1.7), (0, -6, 2.6)), (b, (-4.2, -11.6, 1.6), (-0.4, -6.4, 2.0)), (N, (-4.5, -11.9, 1.7), (-0.4, -6.4, 2.0))])
    anchors['blast'] = (None, (-0.2, -6.6, 1.0))

elif SHOT == 'l2a':  # grúa: de la calle empedrada al reloj del Parlamento entre la niebla
    london(0.15)
    O = knight_signal((0, -6, 0))
    set_lamp(O, 1, None); set_arms(O, 1, 1.4)
    traffic([(-1.6, 1, -34, 4.5), (-4.4, 1, -12, 3.8), (-10.4, -1, 10, 4.2), (-7.6, -1, -4, 3.5)])
    cam, tgt = C.camera((-26, -4.5, 0.9), (-12, -5, 1.2), lens=22)
    cam_path(cam, tgt, [(1, (-26, -4.5, 0.9), (-12, -5, 1.4)), (N, (-26, -6, 10.5), (128, -6, 48))], lens=[(1, 22), (N, 30)])

elif SHOT == 'l2b':  # el primer semáforo del mundo: contrapicado heroico, se enciende
    london(0.2)
    O = knight_signal((0, -6, 0))
    t = F('title2')
    set_lamp(O, 1, None); set_lamp(O, t, 'red')
    set_arms(O, 1, 1.4); set_arms(O, t + 6, 0.0)
    bobby_anchor('bobby', (0.95, -6.9, 0.16))
    traffic([(-1.6, 1, -14, 3.0)])
    cam, tgt = C.camera((-3.6, -10.2, 0.5), (0, -6, 4.6), lens=20)
    cam_path(cam, tgt, [(1, (-3.6, -10.2, 0.5), (0, -6, 4.4)), (N, (2.2, -10.6, 0.7), (0, -6, 4.8))])

elif SHOT == 'l3':  # primer plano del farol de gas, baja hasta el policía con la palanca
    london(0.3)
    O = knight_signal((0, -6, 0))
    h = F('hand3')
    set_lamp(O, 1, 'red'); set_arms(O, 1, 0.0)
    set_lamp(O, h + 6, 'green')
    set_arms(O, h, 0.0); set_arms(O, h + 8, 1.35)
    lv = O['lever']
    for f, a in ((1, 0.0), (h, 0.0), (h + 8, -1.3), (N, -1.3)):
        lv.rotation_euler = (0, a, 0)
        lv.keyframe_insert('rotation_euler', frame=f)
    bobby_anchor('bobby', (1.0, -6.45, 0.16))
    anchors['lever_hand'] = (lv, (0, 0, 0.66))
    traffic([(-1.6, 1, -10, 3.0)])
    cam, tgt = C.camera((1.2, -7.6, 6.7), (0, -6, 6.4), lens=32)
    cam_path(cam, tgt, [(1, (1.25, -7.7, 6.75), (0, -6, 6.35)), (28, (1.4, -7.9, 6.5), (0, -6, 6.2)),
                        (h - 4, (2.4, -9.6, 1.9), (0.5, -6.3, 1.2)), (N, (2.1, -9.2, 1.8), (0.5, -6.3, 1.2))],
             lens=[(1, 32), (28, 34), (h - 4, 26), (N, 26)])

elif SHOT == 'l4':  # el gas se acumula en el poste; el policía abre la puerta y ¡explota!
    london(0.55)
    O = knight_signal((0, -6, 0))
    set_lamp(O, 1, 'green'); set_arms(O, 1, 1.35)
    op, b = F('open4'), F('boom4')
    dr = O['door']
    for f, a in ((1, 0), (op - 1, 0), (b, -1.2)):
        dr.rotation_euler = (0, 0, a)
        dr.keyframe_insert('rotation_euler', frame=f)
    # la puerta sale volando
    for f, loc, rot in ((b, (-0.21, -0.47, 0.95), (0, 0, -1.2)), (b + 4, (-1.6, -2.6, 1.9), (1.4, 0.4, -2.4)), (N, (-2.4, -3.8, 0.2), (1.57, 0.2, -3.0))):
        dr.location = loc
        dr.rotation_euler = rot
        dr.keyframe_insert('location', frame=f)
        dr.keyframe_insert('rotation_euler', frame=f)
    boom = light('boom', (0, -6.6, 1.0), 0, (1, 0.5, 0.15), 0.5)
    for f, e in ((1, 0), (b - 1, 0), (b, 22000), (b + 2, 10000), (b + 5, 3000), (N, 1000)):
        boom.data.energy = e
        boom.data.keyframe_insert('energy', frame=f)
    set_lamp(O, b, None)
    anchors['bobby_a'] = (None, (-1.9, -8.6, 0.16))
    anchors['bobby_b'] = (None, (0.25, -7.15, 0.16))
    anchors['bobby_top'] = (None, (0.25, -7.15, 1.96))
    shadow_proxy('bsh', (0.25, -7.15, 0.16))
    anchors['col_base'] = (None, (0, -6, 0.4))
    anchors['col_mid'] = (None, (0, -6, 3.2))
    anchors['col_top'] = (None, (0, -6, 5.6))
    anchors['blast'] = (None, (0, -6.6, 0.95))
    cam, tgt = C.camera((-3.8, -12.5, 1.6), (0, -6.2, 2.6), lens=24)
    cam_path(cam, tgt, [(1, (-3.8, -12.5, 1.6), (0, -6.2, 3.0)), (op - 6, (-2.4, -10.6, 1.4), (0, -6.4, 1.6)), (N, (-2.3, -10.4, 1.4), (0, -6.4, 1.5))])

elif SHOT == 'l5':  # después: columna torcida, farol roto, humo; el policía herido
    london(0.6)
    O = knight_signal((0, -6, 0))
    set_lamp(O, 1, None)
    root = O['root']
    root.rotation_euler = (math.radians(-6), math.radians(3), 0)
    O['arms'][0].rotation_euler = (-1.5, 0.3, 0)
    O['arms'][1].rotation_euler = (0.4, 0, 0)
    O['door'].location = (-2.4, -3.7, -0.75)
    O['door'].rotation_euler = (1.57, 0.2, -3.0)
    stone = C._m('debris', (0.08, 0.1, 0.08), 0.6, 0.5)
    for k in range(26):
        d = C.box('deb', (rnd.uniform(-2.5, 2.5), -6 + rnd.uniform(-3, 1.2), 0.2), (rnd.uniform(0.05, 0.22),) * 3, stone)
        d.rotation_euler = (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 3))
    for k in range(3):
        C.place('barrel_03', (-3 + k * 2.6, -8.9 - k * 0.6, 0.14), rnd.uniform(0, 6)).rotation_euler = (1.57, 0, rnd.uniform(0, 6))
    ember = light('ember', (0.1, -6.3, 0.9), 900, (1, 0.45, 0.12), 0.4)
    for f in range(1, N + 1, 3):
        ember.data.energy = 600 + 500 * abs(math.sin(f * 1.7))
        ember.data.keyframe_insert('energy', frame=f)
    anchors['hurt'] = (None, (-1.5, -8.2, 0.16))
    anchors['hurt_r'] = (None, (-0.1, -8.4, 0.16))
    anchors['smoke'] = (None, (0, -6.3, 1.0))
    anchors['smoke_top'] = (None, (0.4, -6.3, 7.0))
    for k, x in enumerate((-4.5, 3.6)):
        bobby_anchor('help%d' % k, (x, -8.8 + k * 0.4, 0.16))
    cam, tgt = C.camera((4.2, -12, 2.3), (0, -6.6, 1.3), lens=24)
    cam_path(cam, tgt, [(1, (4.4, -12.3, 2.4), (0, -6.6, 1.5)), (N, (-2.6, -13.0, 2.9), (0, -6.6, 1.8))])

elif SHOT == 'l6':  # trenes de noche: la luz de "siga" era BLANCA
    railway()
    S = rail_signal((40, 2.3, 0))
    emit(S['redg'], 1, 0.0)
    S['glass'].hide_render = True
    S['arm'].rotation_euler = (-0.75, 0, 0)
    cam, tgt = C.camera((-6, -1.9, 0.55), (40, 1.5, 4.5), lens=26)
    cam_path(cam, tgt, [(1, (-6, -1.9, 0.55), (40, 1.5, 4.0)), (N, (14, -1.8, 0.7), (40, 1.8, 5.0))])
    anchors['sig'] = (None, S['head'])

elif SHOT == 'l7a':  # cabina del maquinista: ¿cuál luz blanca es la señal? todas parecen faroles
    lamps = railway()
    S = rail_signal((40, 2.3, 0))
    emit(S['redg'], 1, 0.0)
    S['glass'].hide_render = True
    S['arm'].rotation_euler = (-0.75, 0, 0)
    loco, wheels = locomotive()
    for o in loco.children:
        if o.name.startswith(('cab', 'cabroof', 'cabin', 'cabwin')):
            o.visible_camera = False
    xs = [-18 + 7.0 * (f - 1) / FPS for f in frames]
    drive(loco, xs, frames, 0)
    for w, wr in wheels:
        spin(w, wr, xs, frames)
    cam, tgt = C.camera((0, 0, 0), (0, 0, 0), lens=22)
    cam.parent = loco
    tgt.parent = loco
    cam_path(cam, tgt, [(1, (-2.6, -0.85, 3.2), (40, -0.2, 2.6)), (N, (-2.6, -0.9, 3.25), (40, 0.3, 2.9))])
    anchors['sig'] = (None, S['head'])
    for k, p in enumerate(lamps):
        anchors['lamp%d' % k] = (None, p)
    anchors['driver'] = (loco, (-2.6, -1.25, 2.0))

elif SHOT == 'l7b':  # el vidrio rojo se rompe... y la señal de PARE queda blanca
    railway()
    S = rail_signal((40, 2.3, 0))
    br = F('break7')
    S['arm'].rotation_euler = (0, 0, 0)
    g = S['glass']
    for f, v in ((1, False), (br, True)):
        g.hide_render = v
        g.keyframe_insert('hide_render', frame=f)
    emit(S['redg'], 1, 18.0)
    shardm = C.mat('shard', (0.6, 0.02, 0.01), 0.05, 0, (1.0, 0.05, 0.02), 6)
    for k in range(9):
        sh = C.box('shard', (0, 0, 0), (0.06, 0.005 + 0.03 * rnd.random(), 0.04 + 0.05 * rnd.random()), shardm)
        sh.location = (39.5, 2.3 + rnd.uniform(-0.1, 0.1), 5.62 + rnd.uniform(-0.1, 0.1))
        sh.hide_render = True
        sh.keyframe_insert('hide_render', frame=1)
        sh.hide_render = False
        sh.keyframe_insert('hide_render', frame=br)
        sh.keyframe_insert('location', frame=br)
        T = (N - br) / FPS
        vx, vy = rnd.uniform(-1.6, -0.4), rnd.uniform(-1.0, 1.0)
        for j in range(br + 2, N + 1, 2):
            t = (j - br) / FPS
            z = max(0.36, 5.62 + 1.2 * t - 4.9 * t * t)
            sh.location = (39.5 + vx * t, 2.3 + vy * t, z)
            sh.rotation_euler = (t * 9 * (k + 1) % 6.28, t * 7, t * 5)
            sh.keyframe_insert('location', frame=j)
            sh.keyframe_insert('rotation_euler', frame=j)
    cam, tgt = C.camera((36.4, -1.2, 5.0), (40, 2.3, 5.6), lens=38)
    cam_path(cam, tgt, [(1, (35.8, -1.5, 4.9), (40, 2.3, 5.5)), (N, (37.2, -0.6, 5.2), (40, 2.3, 5.6))])
    anchors['sig'] = (None, S['head'])

elif SHOT == 'l8':  # pasa la locomotora; la señal de siga cambia a VERDE
    railway()
    S = rail_signal((40, 2.3, 0))
    gr = F('green8')
    S['glass'].hide_render = True
    emit(S['lens'], 1, 30.0, (1.0, 0.95, 0.85))
    emit(S['lens'], gr, 30.0, (0.1, 1.0, 0.3))
    S['light'].data.keyframe_insert('color', frame=1)
    S['light'].data.color = (0.2, 1, 0.4)
    S['light'].data.keyframe_insert('color', frame=gr)
    loco, wheels = locomotive()
    xs = [-22 + 16.0 * (f - 1) / FPS for f in frames]
    drive(loco, xs, frames, 0)
    for w, wr in wheels:
        spin(w, wr, xs, frames)
    light('fill', (24, -5, 4.5), 400, (0.75, 0.82, 1.0), 1.0)
    cam, tgt = C.camera((27, -6.0, 1.0), (0, 0, 2.2), lens=24)
    cam_path(cam, tgt, [(1, (27, -6.0, 1.0), (0, 0, 2.2)), (int(N * 0.45), (27.3, -6.0, 1.05), (12, 0, 2.2)),
                        (int(N * 0.8), (27.6, -5.9, 1.1), (30, 1, 3.2)), (N, (27.8, -5.8, 1.15), (40, 2.2, 4.8))])
    anchors['chimney'] = (loco, (3.5, 0, 4.1))
    anchors['sig'] = (None, S['head'])
    anchors['driver'] = (loco, (-2.6, -1.25, 2.0))
    blur_shutter = 0.6

elif SHOT == 'l9':  # avenida moderna con niebla: el rojo se ve desde muy lejos
    C.sky('qwantani_moonrise_puresky', rot=200, strength=0.35, sun_rot=(80, 0, 150), sun_energy=0.2, sun_color=(0.6, 0.7, 1.0))
    C.avenue(-120, 40, far_buildings=True, seed=9, lamp_light=120)
    g, L = traffic_light((0, 0.6, 0.14))
    for c, m in L.items():
        emit(m, 1, 40.0 if c == 'red' else 0.0)
    light('redglow', (-0.6, -4.6, 5.5), 60, (1, 0.05, 0.02), 0.2)
    C.jam('A1', -3, 4, rnd, brake=True, prefix='a')
    C.jam('A2', -5, 3, rnd, brake=True, prefix='b')
    fog = dict(start=2, depth=70, color=(0.11, 0.12, 0.15), amount=0.8)
    exposure = 1.0
    cam, tgt = C.camera((-95, -3.2, 1.6), (0, -4, 5.0), lens=30)
    cam_path(cam, tgt, [(1, (-95, -3.2, 1.6), (0, -4.2, 4.6)), (N, (-62, -3.4, 1.7), (0, -4.4, 4.8))])
    anchors['red'] = (None, (-0.2, -4.6, 5.52))
    anchors['red2'] = (None, (-0.2, -3.6 + 0.0, 5.52))

elif SHOT == 'l10':  # Detroit 1920: William Potts y su semáforo de tres colores
    C.sky('kloofendal_48d_partly_cloudy_puresky', rot=120, strength=0.9, sun_rot=(50, 0, -40), sun_energy=3.6)
    C.avenue(-60, 60, far_buildings=True, seed=10, paint=False, modern=False, trees=False)
    g, L, lt = tower_signal((0, -6, 0))
    a, p3, th = F('amber10'), F('potts10'), F('three10')
    set_tower(L, lt, 1, 'red')
    set_tower(L, lt, a, 'amber')
    set_tower(L, lt, a + 14, 'green')
    set_tower(L, lt, p3 + 6, 'amber')
    set_tower(L, lt, th, 'red')
    set_tower(L, lt, th + 4, 'amber')
    set_tower(L, lt, th + 8, 'green')
    for i, (y, d, x0, v, stop) in enumerate([(-1.6, 1, -30, 6.0, -4.5), (-4.4, 1, -42, 5.0, -10), (-10.4, -1, 26, 5.5, None), (-7.6, -1, 40, 4.0, None)]):
        root, wheels = oldcar('oc%d' % i, rnd.choice([(0.01, 0.01, 0.012), (0.02, 0.03, 0.05), (0.06, 0.02, 0.01)]))
        xs = []
        x = x0
        for f in frames:
            xs.append(x)
            vv = v
            if stop is not None and (a <= f < a + 14 or f >= th):
                vv = max(0.0, min(v, (stop - x) * 1.2))
            x += d * vv / FPS
        drive(root, xs, frames, y, 0 if d == 1 else math.pi)
        for w, wr in wheels:
            spin(w, wr, [abs(q - xs[0]) for q in xs], frames)
    bobby_anchor('potts', (1.25, -7.25, 0.3))
    exposure = 0.1
    cam, tgt = C.camera((-13, -14, 1.8), (0, -6, 4.2), lens=24)
    cam_path(cam, tgt, [(1, (-13, -14.2, 1.7), (0, -6, 4.0)), (N, (-6.5, -15.5, 2.4), (0.3, -6.2, 4.4))])

elif SHOT == 'l11':  # final: rojo moderno, el policía saluda
    C.sky('kloofendal_48d_partly_cloudy_puresky', rot=120, strength=1.0, sun_rot=(48, 0, -28), sun_energy=4.2)
    C.avenue(-60, 60, far_buildings=True, seed=13)
    g, L = traffic_light((0, 0.6, 0.14))
    for c, m in L.items():
        emit(m, 1, 30.0 if c == 'red' else 0.0)
    C.jam('A1', -1.5, 4, rnd, brake=True, prefix='a')
    C.jam('A2', -2.5, 3, rnd, brake=True, prefix='b')
    bobby_anchor('officer', (1.2, -0.6, 0.0))
    cam, tgt = C.camera((-16, -8.6, 1.5), (1, -2.5, 3.4), lens=24)
    cam_path(cam, tgt, [(1, (-17, -8.8, 1.4), (1, -2.6, 3.2)), (N, (-12.5, -8.2, 1.6), (1, -2.2, 3.6))])

else:
    raise SystemExit('toma desconocida ' + SHOT)

print("BUILD_DONE", N, flush=True)
bpy.context.scene['blur_shutter'] = blur_shutter
C.render_setup(pct=PCT, samples=SAMPLES, exposure=exposure, fog=fog)
os.makedirs(OUT, exist_ok=True)
# anclas por cuadro
sc = bpy.context.scene
from bpy_extras.object_utils import world_to_camera_view
track = {k: [] for k in anchors}
for f in frames:
    sc.frame_set(f)
    bpy.context.view_layer.update()
    for k, (obj, p) in anchors.items():
        wp = obj.matrix_world @ Vector(p) if obj else Vector(p)
        v = world_to_camera_view(sc, sc.camera, wp)
        track[k].append([round(v.x * 1080, 1), round((1 - v.y) * 1920, 1), round(v.z, 2)])
json.dump(dict(shot=SHOT, n=N, fps=FPS, t0=SH['t0'], t1=SH['t1'], anchors=track), open(f'{OUT}/anchors.json', 'w'))
if FR:
    frames = [int(x) for x in FR.split(',')]
C.render(OUT, frames)
print('DONE', SHOT, flush=True)
