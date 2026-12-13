"""Tomas del Short "Trancón fantasma". Uso:
ASSETS=... PCT=.. SAMPLES=.. python trancon_shots.py SHOT OUT_DIR [frames]
Cada toma escribe sus cuadros PNG y anchors.json (puntos 3D proyectados a 1080x1920 para los personajes 2D de Remotion).
"""
import sys, os, math, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import bpy
from mathutils import Vector
import city_lib as C

SHOT, OUT = sys.argv[1], sys.argv[2]
FR = sys.argv[3] if len(sys.argv) > 3 else None
PCT = int(os.environ.get('PCT', '100'))
SAMPLES = int(os.environ.get('SAMPLES', '24'))
SUNSET = dict(hdri='belfast_sunset_puresky', rot=float(os.environ.get('SKYROT', '200')), strength=0.9,
              sun_rot=(72, 0, 70), sun_energy=4.0, sun_color=(1.0, 0.62, 0.36), sun_angle=1.5)
DAY = dict(hdri='kloofendal_48d_partly_cloudy_puresky', rot=120, strength=1.0, sun_rot=(48, 0, -28), sun_energy=4.2)
anchors = {}


# ------------------------------------------------------------ simulación de tráfico (IDM con retraso de reacción)
def idm_line(n, v_init, gap0, dt, steps, leader_v, T=1.0, s0=2.0, a=1.6, b=2.0, v0=16.0, delay=0.8, lengths=None):
    """Fila en línea recta. Car 0 es el líder (va adelante), su velocidad la impone leader_v(t)."""
    lengths = lengths or [4.5] * n
    x = np.zeros(n)
    for i in range(1, n):
        x[i] = x[i - 1] - lengths[i - 1] / 2 - lengths[i] / 2 - gap0
    v = np.full(n, v_init)
    X = np.zeros((steps, n)); V = np.zeros((steps, n)); Acc = np.zeros((steps, n))
    d = int(delay / dt)
    for k in range(steps):
        X[k], V[k] = x, v
        acc = np.zeros(n)
        kk = max(0, k - d)
        xs, vs = X[kk], V[kk]
        for i in range(1, n):
            s = xs[i - 1] - xs[i] - lengths[i - 1] / 2 - lengths[i] / 2
            dv = vs[i] - vs[i - 1]
            ss = s0 + max(0, vs[i] * T + vs[i] * dv / (2 * math.sqrt(a * b)))
            acc[i] = a * (1 - (v[i] / v0) ** 4 - (ss / max(s, 0.3)) ** 2)
        tv = leader_v(k * dt)
        acc[0] = np.clip((tv - v[0]) / 0.25, -6, 2.5)
        acc = np.maximum(acc, -8)
        Acc[k] = acc
        v = np.maximum(0, v + acc * dt)
        x = x + v * dt
    return X, V, Acc


def idm_ring(n, Lr, dt, steps, T=0.5, s0=1.6, a=1.0, b=1.5, v0=11.0, delay=0.6, clen=4.4, seed=2):
    rng = np.random.default_rng(seed)
    x = np.arange(n) * Lr / n + rng.normal(0, 0.08, n)
    v = np.full(n, 8.0)
    X = np.zeros((steps, n)); V = np.zeros((steps, n)); Acc = np.zeros((steps, n))
    d = int(delay / dt)
    for k in range(steps):
        X[k], V[k] = x, v
        kk = max(0, k - d)
        xs, vs = X[kk], V[kk]
        lead = np.roll(np.arange(n), -1)
        s = (xs[lead] - xs) % Lr - clen
        dv = vs - vs[lead]
        ss = s0 + np.maximum(0, vs * T + vs * dv / (2 * math.sqrt(a * b)))
        acc = a * (1 - (v / v0) ** 4 - (ss / np.maximum(s, 0.3)) ** 2)
        acc += rng.normal(0, 0.25, n)
        acc = np.maximum(acc, -7)
        Acc[k] = acc
        v = np.maximum(0, v + acc * dt)
        x = x + v * dt
    return X, V, Acc


def field_sim(x0, v_free, wx0, c, t0, amp, width, dt, steps, ring=None):
    """Cada carro sigue un campo de velocidad alrededor de una "ola" que viaja hacia atrás (c m/s).
    Como todos siguen la misma regla, nunca se cruzan: el frenazo se ve viajar hacia atrás por la fila."""
    x = np.array(x0, float)
    X = np.zeros((steps, len(x))); V = np.zeros_like(X)
    for k in range(steps):
        t = k * dt
        w = wx0 - c * max(0.0, t - t0)
        d = x - w
        if ring:
            d = (d + ring / 2) % ring - ring / 2
        A = amp(t) if t >= t0 else 0.0
        v = v_free * (1 - A * np.exp(-(d / width) ** 2))
        X[k], V[k] = x, v
        x = x + v * dt
    Acc = np.gradient(V, dt, axis=0)
    return X, V, Acc


def key_track(obj, tail, xs, ys, rots, accs, frames, wheels=None, wr=0.34):
    for j, fr in enumerate(frames):
        obj.location = (xs[j], ys[j], 0)
        obj.rotation_euler = (0, 0, rots[j])
        obj.keyframe_insert('location', frame=fr)
        obj.keyframe_insert('rotation_euler', frame=fr)
    for fc in obj.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = 'LINEAR'
    # luces de freno
    on = None
    for j, fr in enumerate(frames):
        st = accs[j] < -1.0
        if st != on:
            C.set_brake(tail, fr, st)
            on = st


def spin_wheels(root, dist_per_frame, frames, wr):
    for ch in root.children:
        if ch.type == 'MESH' and ch.data.materials and ch.data.materials[0].name in ('tire', 'rim'):
            for j, fr in enumerate(frames):
                ch.rotation_euler = (math.pi / 2, -dist_per_frame[j] / wr, 0)
                ch.keyframe_insert('rotation_euler', frame=fr)
            for fc in ch.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = 'LINEAR'


def driver_pts(name, root, kind='sedan', side=1):
    """Cabeza del conductor y esquinas de la ventana del lado de la cámara (side=-1: lado -Y del carro)."""
    bpy.context.view_layer.update()
    m = root.matrix_world
    cabZ, cabH, cabL, cx = (1.18, 0.58, 2.3, -0.15) if kind == 'sedan' else (1.48, 0.62, 2.9, -0.15)
    yy = side * 0.8
    pts = {f'{name}_head': m @ Vector((0.25, 0.4, cabZ + 0.05)),
           f'{name}_w0': m @ Vector((cx - cabL / 2 + 0.25, yy, cabZ + cabH / 2 - 0.05)),
           f'{name}_w1': m @ Vector((cx + cabL / 2 - 0.5, yy, cabZ + cabH / 2 - 0.05)),
           f'{name}_w2': m @ Vector((cx + cabL / 2 - 0.35, yy, cabZ - cabH / 2 + 0.02)),
           f'{name}_w3': m @ Vector((cx - cabL / 2 + 0.25, yy, cabZ - cabH / 2 + 0.02))}
    return {k: tuple(v) for k, v in pts.items()}


rnd = random.Random(7)
frames = [1]
blur = True

# ------------------------------------------------------------------------------------------------ tomas
if SHOT == 'p2':  # avenida con trancón al atardecer, vista desde la acera
    C.reset()
    C.sky(**SUNSET)
    C.avenue(-90, 110, seed=3)
    C.jam('A1', 40, 15, rnd, prefix='a')
    C.jam('A2', 37, 15, rnd, prefix='b')
    for i, x in enumerate([-40, -12, 18, 55]):
        r, t, k = C.random_car(f'op{i}', rnd)
        r.location = (x, C.LANES['B1' if i % 2 else 'B2'], 0); r.rotation_euler = (0, 0, math.pi)
    C.camera((-32, 1.1, 1.55), (10, -3.6, 1.6), lens=26)
    anchors['officer'] = (-26.5, 1.3, 0.14)
    anchors['officer_top'] = (-26.5, 1.3, 1.89)

elif SHOT == 'p3':  # adelante del trancón: carretera vacía
    C.reset()
    C.sky(**SUNSET)
    C.avenue(-60, 140, seed=4)
    C.jam('A1', 40, 6, rnd, prefix='a')
    C.jam('A2', 38.5, 6, rnd, prefix='b')
    C.camera((30.0, 0.0, 1.75), (80, -4.5, 1.2), lens=24)
    anchors['officer'] = (37.5, 1.5, 0.14)
    anchors['officer_top'] = (37.5, 1.5, 1.89)

elif SHOT == 'p4':  # desde el puente peatonal mirando el trancón
    C.reset()
    C.sky(**dict(SUNSET, sun_rot=(80, 0, 250)))
    C.avenue(-120, 80, bridge_x=60, seed=5)
    C.jam('A1', 40, 22, rnd, prefix='a')
    C.jam('A2', 38, 22, rnd, prefix='b')
    red, tail = C.car('redcar', (0.6, 0.05, 0.05), 'sedan', brake=True)
    for i, x in enumerate([-60, -20, 10, 30]):
        r, t, k = C.random_car(f'op{i}', rnd)
        r.location = (x, C.LANES['B1' if i % 2 else 'B2'], 0); r.rotation_euler = (0, 0, math.pi)
    # el carro rojo es el primero de la fila A1 (reemplaza al de adelante)
    first = bpy.data.objects['aA10']
    red.location = first.location
    for ch in list(first.children):
        bpy.data.objects.remove(ch, do_unlink=True)
    C.camera((59.2, -3.2, 6.2 + 2.0), (5, -5.0, 0), lens=22)
    anchors['redcar'] = tuple(red.location + Vector((0, 0, 1.0)))

elif SHOT == 'p5':  # primer plano del conductor del celular (frenando)
    C.reset()
    C.sky(**SUNSET)
    C.avenue(-40, 40, seed=6)
    red, tail = C.car('redcar', (0.6, 0.05, 0.05), 'sedan', brake=True)
    red.location = (0, C.LANES['A1'], 0)
    C.jam('A1', -7.0, 4, rnd, brake=True, prefix='a')
    C.jam('A2', -9, 5, rnd, brake=True, prefix='b')
    C.camera((3.0, -11.8, 1.55), (0.2, -1.6, 1.15), lens=34, dof=10.4, fstop=4)
    anchors.update(driver_pts('drv', red, side=-1))

elif SHOT == 'p6':  # frenazo en cadena, cámara siguiendo al último carro
    C.reset(30, 1, 113)
    C.sky(**SUNSET)
    C.avenue(-60, 160, seed=8)
    n = 6
    dt = 1 / 120
    steps = 113 * 4 + 8
    kinds, objs = [], []
    for i in range(n):
        if i == 0:
            r, t = C.car('redcar', (0.6, 0.05, 0.05), 'sedan'); k = 'sedan'
        else:
            r, t, k = C.random_car(f'c{i}', rnd)
        kinds.append(k); objs.append((r, t))
    lens_ = [C.car_len(k) for k in kinds]
    x0 = [0.0]
    for i in range(1, n):
        x0.append(x0[-1] - lens_[i - 1] / 2 - lens_[i] / 2 - 9.0)
    X, V, Acc = field_sim(x0, 12.5, 6.0, 6.0, 0.3, lambda t: min(0.85, 0.35 + 0.2 * (t - 0.3)), 9.0, dt, steps)
    X += 60
    fr = list(range(1, 114))
    idx = [(f - 1) * 4 for f in fr]
    for i, (r, t) in enumerate(objs):
        key_track(r, t, X[idx, i], [C.LANES['A1']] * len(fr), [0] * len(fr), Acc[idx, i], fr)
        spin_wheels(r, X[idx, i] - X[idx[0], i], fr, 0.34)
    # carril vecino, más lento y con espacio
    for j in range(5):
        r, t, k = C.random_car(f'n{j}', rnd)
        xs = [70 - j * 16 + 8.5 * (f - 1) / 30 for f in fr]
        key_track(r, t, xs, [C.LANES['A2']] * len(fr), [0] * len(fr), [0] * len(fr), fr)
    cam, tgt = C.camera((0, 0, 0), (0, 0, 0), lens=30)
    for f, i in zip(fr, idx):
        cam.location = (X[i, n - 1] - 10.5, -2.4, 1.75)
        tgt.location = (X[i, n - 1] + 30, -2.2, 0.9)
        cam.keyframe_insert('location', frame=f); tgt.keyframe_insert('location', frame=f)
    frames = fr

elif SHOT == 'p7a':  # dron: cientos de carros detenidos
    C.reset()
    C.sky(**dict(SUNSET, sun_rot=(78, 0, 250)))
    C.avenue(-100, 140, seed=9)
    C.jam('A1', 135, 34, rnd, prefix='a')
    C.jam('A2', 133, 34, rnd, prefix='b')
    for i, x in enumerate([-70, -45, -20, 5, 30, 60, 90, 120]):
        r, t, k = C.random_car(f'op{i}', rnd)
        r.location = (x, C.LANES['B1' if i % 2 else 'B2'], 0); r.rotation_euler = (0, 0, math.pi)
    C.camera((-62, -6.0, 30), (25, -5.5, 0), lens=24)

elif SHOT == 'p7b':  # el del celular va feliz por una vía vacía (cámara pegada al carro)
    C.reset(30, 1, 96)
    C.sky(**dict(SUNSET, sun_rot=(80, 0, 200)))
    C.avenue(-50, 120, seed=10)
    red, tail = C.car('redcar', (0.6, 0.05, 0.05), 'sedan')
    fr = list(range(1, 97))
    xs = [-25 + 14.0 * (f - 1) / 30 for f in fr]
    key_track(red, tail, xs, [C.LANES['A1']] * len(fr), [0] * len(fr), [0] * len(fr), fr)
    spin_wheels(red, [x - xs[0] for x in xs], fr, 0.34)
    cam, tgt = C.camera((0, 0, 0), (0, 0, 0), lens=30)
    cam.parent = red
    cam.location = (4.4, -6.6, 1.65)
    tgt.parent = red
    tgt.location = (0.0, 0, 1.15)
    frames = fr
    bpy.context.scene.frame_set(1)
    anchors.update(driver_pts('drv', red, side=-1))

elif SHOT == 'p9':  # dos carros, el de adelante frena
    C.reset()
    C.sky(**SUNSET)
    C.avenue(-40, 40, seed=11)
    front, t1 = C.car('front', (0.6, 0.05, 0.05), 'sedan', brake=True)
    front.location = (3.2, C.LANES['A1'], 0)
    back, t2 = C.car('back', (0.85, 0.85, 0.84), 'sedan', brake=False)
    back.location = (-2.6, C.LANES['A1'], 0)
    C.camera((0.3, -12.5, 1.6), (0.3, -1.6, 1.1), lens=17, dof=11, fstop=5)
    anchors.update(driver_pts('d1', front, side=-1))
    anchors.update(driver_pts('d2', back, side=-1))

elif SHOT == 'p10':  # vista de dron: la ola del trancón viaja hacia atrás
    C.reset(30, 1, 165)
    C.sky(**dict(SUNSET, sun_rot=(70, 0, 250)))
    C.avenue(-110, 150, seed=12)
    dt = 1 / 60
    sim_T = 12.0
    steps = int(sim_T / dt) + 4
    n = 26
    fr = list(range(1, 166))
    idx = [int((f - 1) / 165 * sim_T / dt) for f in fr]
    for lane, ph in (('A1', 0.0), ('A2', 0.6)):
        kinds, objs = [], []
        for i in range(n):
            if lane == 'A1' and i == 0:
                r, t = C.car('redcar', (0.6, 0.05, 0.05), 'sedan'); k = 'sedan'
            else:
                r, t, k = C.random_car(f'{lane}c{i}', rnd)
            kinds.append(k); objs.append((r, t))
        ls = [C.car_len(k) for k in kinds]
        x0 = [0.0]
        for i in range(1, n):
            x0.append(x0[-1] - ls[i - 1] / 2 - ls[i] / 2 - 11.0 + rnd.uniform(-1.5, 1.5))
        X, V, Acc = field_sim(x0, 13.0, 18.0 - ph * 6, 6.0, 0.8 + ph, lambda t: min(0.92, 0.25 * (t - 0.8)), 14.0, dt, steps)
        X += 95 - ph * 10
        for i, (r, t) in enumerate(objs):
            key_track(r, t, X[idx, i], [C.LANES[lane]] * len(fr), [0] * len(fr), Acc[idx, i], fr)
        if lane == 'A1':
            np.save(f'{OUT}_simA1.npy', np.stack([X[idx], V[idx]]))
    C.camera((40, -6.0, 34), (100, -6.0, 0), lens=24)
    frames = fr

elif SHOT == 'p11':  # Japón 2008: 22 carros en una pista circular
    C.reset(30, 1, 292)
    C.sky(**DAY)
    side = C.mat('ground', (0.07, 0.07, 0.068), 0.9)
    road = C.texmat('asphalt', 'asphalt_02', 0.25)
    C.box('ground', (0, 0, -0.06), (400, 400, 0.1), side)
    Lr = 230.0
    Rr = Lr / (2 * math.pi)
    bpy.ops.mesh.primitive_cylinder_add(radius=Rr + 3.2, depth=0.04, location=(0, 0, 0), vertices=160)
    ring = bpy.context.active_object; ring.data.materials.append(road)
    bpy.ops.mesh.primitive_cylinder_add(radius=Rr - 3.2, depth=0.06, location=(0, 0, 0.0), vertices=160)
    inner = bpy.context.active_object
    inner.data.materials.append(C.mat('infield', (0.09, 0.16, 0.06), 0.95))
    white = C.mat('linew', (0.9, 0.9, 0.86), 0.6)
    for rr in (Rr + 2.9, Rr - 2.9):
        bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=0.09, location=(0, 0, 0.0), major_segments=160, minor_segments=6)
        tt = bpy.context.active_object; tt.scale = (1, 1, 0.12); tt.data.materials.append(white)
    cone = C.mat('cone', (1.0, 0.3, 0.02), 0.5)
    for i in range(36):
        a = i / 36 * 2 * math.pi
        bpy.ops.mesh.primitive_cone_add(radius1=0.22, radius2=0.03, depth=0.7, location=((Rr - 3.6) * math.cos(a), (Rr - 3.6) * math.sin(a), 0.35), vertices=16)
        bpy.context.active_object.data.materials.append(cone)
    for i in range(10):
        a = i / 10 * 2 * math.pi + 0.2
        C.place('jacaranda_tree', ((Rr + 14) * math.cos(a), (Rr + 14) * math.sin(a), 0), a, 0.33)
        C.place('street_lamp_01', ((Rr + 5) * math.cos(a + 0.3), (Rr + 5) * math.sin(a + 0.3), 0), a + 0.3 + math.pi / 2)
    dt = 1 / 30
    sim_T = 50.0
    steps = int(sim_T / dt) + 2
    X, V, Acc = field_sim(np.arange(22) * Lr / 22, 8.3, 40.0, 7.0, 18.0, lambda t: min(0.86, 0.07 * (t - 18.0)), 16.0, dt, steps, ring=Lr)
    np.save(f'{OUT}_ring.npy', np.stack([X, V]))
    fr = list(range(1, 293))
    # tiempo comprimido: primeros 5.8 s casi normal, luego acelerado hasta que aparece el trancón
    tmap = np.interp(fr, [1, 175, 292], [0, 17, 45])
    idx = [min(steps - 1, int(t / dt)) for t in tmap]
    for i in range(22):
        col_ = (0.6, 0.05, 0.05) if i == 0 else rnd.choice(C.PALETTE)
        r, t = C.car(f'r{i}', col_, 'sedan', taxi=col_ == (0.98, 0.72, 0.03))
        ang = X[idx, i] / Rr
        key_track(r, t, Rr * np.cos(ang), Rr * np.sin(ang), ang + math.pi / 2, Acc[idx, i], fr)
    C.camera((0, -58, 112), (0, -4, 0), lens=20)
    bpy.context.scene['blur_shutter'] = 0.25
    frames = fr

elif SHOT == 'p13':  # final: calle de día, el policía habla a cámara
    C.reset()
    C.sky(**DAY)
    C.avenue(-60, 60, seed=13, far_buildings=True)
    CH = Vector((0.15, 1.35, 0.14))
    C.camera((2.9, -2.5, 0.8), tuple(CH + Vector((-0.9, 0, 1.55))), lens=19, dof=3.8, fstop=2.2)
    for i, x in enumerate([-30, 14]):
        r, t, k = C.random_car(f'pk{i}', rnd)
        r.location = (x, -1.05, 0)
    OP = Vector((-0.6, 1.0, 0.14))
    anchors['officer'] = tuple(OP)
    anchors['officer_top'] = tuple(OP + Vector((0, 0, 1.75)))

else:
    raise SystemExit('toma desconocida ' + SHOT)

import time as _t
print("BUILD_DONE", flush=True)
C.render_setup(pct=PCT, samples=SAMPLES)
if FR:
    frames = [int(x) for x in FR.split(',')]
os.makedirs(OUT, exist_ok=True)
pts = {k: v for k, v in anchors.items()}
if pts:
    json.dump(C.project(pts, frames[0]), open(f'{OUT}/anchors.json', 'w'), indent=1)
C.render(OUT, frames)
print('DONE', SHOT, flush=True)
