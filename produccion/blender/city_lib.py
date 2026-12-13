"""Biblioteca para construir la avenida 3D (estilo Ricks Clips) en Blender 4.2.
Avenida a lo largo del eje X. Carriles +X: y=-1.6, -4.4. Carriles -X: y=-7.6, -10.4.
Edificios a ambos lados, postes, árboles, puente peatonal opcional.
"""
import bpy, math, os, random
from mathutils import Vector

A = os.environ.get('ASSETS', '')
LANES = {'A1': -1.6, 'A2': -4.4, 'B1': -7.6, 'B2': -10.4}


def reset(fps=30, f0=1, f1=1):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.fps = fps
    sc.frame_start, sc.frame_end = f0, f1
    return sc


def col():
    return bpy.context.scene.collection


def imp(name):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f'{A}/{name}/{name}.gltf')
    return [o for o in bpy.data.objects if o not in before]


_cache = {}


def place(name, loc=(0, 0, 0), rot=0.0, s=1.0, hide=()):
    """Importa un modelo una sola vez y luego crea copias enlazadas."""
    if name not in _cache:
        objs = imp(name)
        for o in objs:
            if any(h in o.name for h in hide):
                o.hide_render = True
        root = bpy.data.objects.new(name + '_src', None)
        col().objects.link(root)
        for o in objs:
            if o.parent is None:
                o.parent = root
        _cache[name] = root
        root.location, root.rotation_euler, root.scale = loc, (0, 0, rot), (s, s, s)
        return root
    src = _cache[name]
    root = bpy.data.objects.new(name + '_i', None)
    col().objects.link(root)

    def dup(o, parent):
        c = o.copy()
        col().objects.link(c)
        c.parent = parent
        for ch in o.children:
            dup(ch, c)
    for ch in src.children:
        dup(ch, root)
    root.location, root.rotation_euler, root.scale = loc, (0, 0, rot), (s, s, s)
    return root


def mat(name, color, rough=0.5, metal=0.0, emit=None, ei=0.0, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if coat:
        b.inputs['Coat Weight'].default_value = coat
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1)
        b.inputs['Emission Strength'].default_value = ei
    return m


def texmat(name, folder, scale):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (scale, scale, scale)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])

    def img(fn, nonc=False):
        t = nt.nodes.new('ShaderNodeTexImage')
        t.image = bpy.data.images.load(f'{A}/{folder}/{fn}', check_existing=True)
        if nonc:
            t.image.colorspace_settings.name = 'Non-Color'
        nt.links.new(mp.outputs['Vector'], t.inputs['Vector'])
        return t
    nt.links.new(img('Diffuse.jpg').outputs['Color'], b.inputs['Base Color'])
    if os.path.exists(f'{A}/{folder}/Rough.jpg'):
        nt.links.new(img('Rough.jpg', True).outputs['Color'], b.inputs['Roughness'])
    if os.path.exists(f'{A}/{folder}/nor_gl.jpg'):
        nm = nt.nodes.new('ShaderNodeNormalMap')
        nt.links.new(img('nor_gl.jpg', True).outputs['Color'], nm.inputs['Color'])
        nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m


import bmesh


def _obj_from_bm(name, bm, loc, rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    col().objects.link(o)
    o.location = loc
    o.rotation_euler = rot
    return o


def box(name, loc, size, m, bevel=0.0, parent=None):
    """Caja creada con bmesh (sin bpy.ops: mucho más rápido en escenas grandes)."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
    o = _obj_from_bm(name, bm, loc)
    if bevel:
        bv = o.modifiers.new('bv', 'BEVEL')
        bv.width = bevel
        bv.segments = 3
    o.data.materials.append(m)
    if parent:
        o.parent = parent
    return o


def cyl(name, loc, r, depth, m, rot=(0, 0, 0), verts=24, r2=None, bevel=0.0):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=verts, radius1=r, radius2=r if r2 is None else r2, depth=depth)
    o = _obj_from_bm(name, bm, loc, rot)
    for p in o.data.polygons:
        p.use_smooth = len(p.vertices) == 4
    if bevel:
        bv = o.modifiers.new('bv', 'BEVEL'); bv.width = bevel; bv.segments = 2
    o.data.materials.append(m)
    return o


# ---------------------------------------------------------------- cielo y sol
def sky(hdri, rot=120, strength=1.0, sun_rot=(48, 0, -28), sun_energy=4.2, sun_color=(1.0, 0.93, 0.82), sun_angle=1.2):
    sc = bpy.context.scene
    w = bpy.data.worlds.new('w')
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    env = nt.nodes.new('ShaderNodeTexEnvironment')
    env.image = bpy.data.images.load(f'{A}/{hdri}.exr')
    mp = nt.nodes.new('ShaderNodeMapping')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    s0 = {'belfast_sunset_puresky': 142.6, 'kloofendal_48d_partly_cloudy_puresky': 145.8}.get(hdri)
    if s0 is not None:  # alinear el sol del HDRI con la lámpara solar
        rot = s0 - (90 + sun_rot[2] + 180)
    mp.inputs['Rotation'].default_value = (0, 0, math.radians(rot))
    nt.links.new(tc.outputs['Generated'], mp.inputs['Vector'])
    nt.links.new(mp.outputs['Vector'], env.inputs['Vector'])
    nt.links.new(env.outputs['Color'], nt.nodes['Background'].inputs['Color'])
    nt.nodes['Background'].inputs['Strength'].default_value = strength
    sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN'))
    col().objects.link(sun)
    sun.data.energy = sun_energy
    sun.data.color = sun_color
    sun.data.angle = math.radians(sun_angle)
    sun.rotation_euler = tuple(math.radians(a) for a in sun_rot)
    return sun


# ---------------------------------------------------------------- avenida
def avenue(x0=-70, x1=70, bridge_x=None, far_buildings=True, seed=1, road_tex=('asphalt_02', 0.25), paint=True, lamp='street_lamp_01', modern=True, trees=True, lamp_light=0.0):
    rnd = random.Random(seed)
    L = x1 - x0
    cx = (x0 + x1) / 2
    road = texmat('road', road_tex[0], road_tex[1])
    side = texmat('sidewalk', 'concrete_pavement_02', 0.35)
    curb = mat('curb', (0.3, 0.3, 0.29), 0.85)
    paint_w = mat('paint_w', (0.9, 0.9, 0.86), 0.6)
    paint_y = mat('paint_y', (0.95, 0.75, 0.1), 0.6)
    box('road', (cx, -6, -0.01), (L, 12, 0.02), road)
    box('sidewalk', (cx, 2.25, 0.07), (L, 4.1, 0.14), side)
    box('curb', (cx, 0.1, 0.08), (L, 0.2, 0.16), curb, 0.02)
    box('sidewalk2', (cx, -14.05, 0.07), (L, 4.1, 0.14), side)
    box('curb2', (cx, -12.1, 0.08), (L, 0.2, 0.16), curb, 0.02)
    if paint:
        for i in range(int(x0 // 3), int(x1 // 3) + 1):
            box(f'dash{i}', (i * 3.0, -3.0, 0.002), (1.6, 0.13, 0.006), paint_w)
            box(f'dashb{i}', (i * 3.0, -9.0, 0.002), (1.6, 0.13, 0.006), paint_w)
        box('yline', (cx, -5.9, 0.002), (L, 0.12, 0.006), paint_y)
        box('yline2', (cx, -6.15, 0.002), (L, 0.12, 0.006), paint_y)
    # ---- fachadas
    kit = {o.name: o for o in imp('modular_urban_apartments_facade')}
    for o in kit.values():
        o.hide_render = True
        o.hide_viewport = True
    bays_g = ['door_centered_large_01', 'window_centered_large_01', 'window_centered_double_01', 'door_centered_small_01',
              'window_centered_large_01', 'window_centered_double_01', 'door_offset_small_01', 'window_centered_small_01']
    upper = [['window_centered_large_01', 'window_centered_large_02', 'window_centered_large_03'],
             ['window_centered_double_01', 'window_centered_double_02', 'window_centered_double_03'],
             ['window_centered_small_01', 'window_centered_small_02', 'window_centered_small_03'],
             ['window_offset_small_01', 'window_offset_small_03', 'window_offset_small_05']]

    dark = mat('dark', (0.05, 0.05, 0.06), 0.9)

    def row(name, y, rot, nfl_fn):
        bld = bpy.data.objects.new(name, None)
        col().objects.link(bld)

        def inst(n, x, z):
            if n not in kit:
                return
            src = kit[n]
            o = src.copy()
            o.data = src.data
            o.hide_render = False
            o.hide_viewport = False
            o.parent = bld
            o.location = (x, 0, z)
            col().objects.link(o)
        NB = int(L // 3)
        for i in range(NB):
            x = -L / 2 + 1.5 + i * 3.0
            g = bays_g[(i + (3 if rot else 0)) % len(bays_g)]
            inst('wall_' + g, x, 0)
            inst(g, x, 0)
            inst('base_standard_01', x, 0)
            inst('cornice_standard_standard_01', x, 3.0)
            nfl = nfl_fn(i // 5)
            u = upper[(i // 5 + (2 if rot else 0)) % len(upper)]
            for fl in range(nfl):
                inst('wall_' + u[fl % 3], x, 3.0 * (fl + 1))
                inst(u[fl % 3], x, 3.0 * (fl + 1))
            inst('crown_standard_standard_01', x, 3.0 * (nfl + 1))
            if i % 5 == 0:
                hb = 3.0 * (nfl + 1) + 0.3
                b = box(name + 'bf', (x + 6.0, (1.3 if not rot else 1.3), hb / 2), (15.0, 2.4, hb), dark)
                b.parent = bld
        bld.location = (cx, y, 0.14)
        bld.rotation_euler = (0, 0, rot)
        return bld
    hts = [rnd.choice([3, 3, 4, 5, 2]) for _ in range(40)]
    row('bldA', 4.3, 0, lambda k: hts[k % 40])
    if far_buildings:
        hts2 = [rnd.choice([3, 4, 2, 5, 3]) for _ in range(40)]
        row('bldB', -16.1, math.pi, lambda k: hts2[k % 40])
    # ---- utilería
    x = x0 + 6
    k = 0
    while x < x1 - 4:
        place(lamp, (x, 0.55, 0.14))
        place(lamp, (x + 6, -12.65, 0.14), math.pi)
        if lamp_light:
            for (lx, ly) in ((x, 0.55), (x + 6, -12.65)):
                L_ = bpy.data.objects.new('lampL', bpy.data.lights.new('lampL', 'POINT'))
                col().objects.link(L_)
                L_.data.energy = lamp_light
                L_.data.color = (1.0, 0.72, 0.38)
                L_.data.shadow_soft_size = 0.15
                L_.location = (lx + (0.0 if ly > 0 else 0.0), ly + (-0.75 if ly > 0 else 0.75), 4.3)
        if not trees:
            pass
        elif k % 2 == 0:
            place('jacaranda_tree', (x + 3.5, 1.4, 0.14), rnd.uniform(0, 6), rnd.uniform(0.28, 0.35))
        else:
            place('jacaranda_tree', (x + 9, -13.5, 0.14), rnd.uniform(0, 6), rnd.uniform(0.28, 0.35))
        if k % 3 == 1 and modern:
            place('fire_hydrant', (x + 1.6, 0.75, 0.14), rnd.uniform(-0.5, 0.5), hide=('aged', 'rust'))
        if k % 3 == 2 and modern:
            place('metal_trash_can', (x - 1.0, 3.5, 0.14), rnd.uniform(0, 6))
            place('utility_box_01', (x + 7.5, -15.0, 0.14), math.pi)
        elif k % 3 == 2:
            place('barrel_03', (x - 1.0, 3.6, 0.14), rnd.uniform(0, 6))
        x += 12
        k += 1
    if bridge_x is not None:
        footbridge(bridge_x)


def footbridge(bx):
    conc = mat('bridge', (0.55, 0.55, 0.53), 0.8)
    steel = mat('steel', (0.15, 0.35, 0.22), 0.45, 0.6)
    z = 6.2
    box('deck', (bx, -6, z), (3.0, 22.0, 0.45), conc, 0.03)
    for sy in (2.0, -14.0):
        for sx in (-1.0, 1.0):
            box('col', (bx + sx, sy, z / 2), (0.45, 0.45, z), conc, 0.02)
    for sx in (-1.45, 1.45):
        box('rail_t', (bx + sx, -6, z + 1.25), (0.08, 22.0, 0.08), steel, 0.01)
        box('rail_m', (bx + sx, -6, z + 0.75), (0.05, 22.0, 0.05), steel, 0.01)
        for i in range(23):
            box('post', (bx + sx, -17 + i * 1.0, z + 0.62), (0.05, 0.05, 1.25), steel)


# ---------------------------------------------------------------- carros
_mats = {}


def _m(key, *a, **k):
    if key not in _mats:
        _mats[key] = mat(key, *a, **k)
    return _mats[key]


PALETTE = [(0.85, 0.85, 0.84), (0.55, 0.56, 0.58), (0.03, 0.03, 0.035), (0.2, 0.21, 0.23), (0.6, 0.05, 0.05),
           (0.05, 0.12, 0.35), (0.98, 0.72, 0.03), (0.98, 0.72, 0.03), (0.92, 0.92, 0.9), (0.12, 0.22, 0.14)]


def car(name, color, kind='sedan', taxi=False, brake=False):
    """Carro procedural mirando hacia +X. Devuelve (root, material_de_frenos)."""
    root = bpy.data.objects.new(name, None)
    col().objects.link(root)
    paint = _m('paint%.2f%.2f%.2f' % color, color, 0.28, 0.0, coat=1.0)
    glass = _m('glass', (0.05, 0.07, 0.09), 0.04)
    tire = _m('tire', (0.02, 0.02, 0.02), 0.85)
    rim = _m('rim', (0.7, 0.7, 0.72), 0.25, 1.0)
    head = _m('head', (1, 1, 1), 0.1, 0, (1.0, 0.95, 0.85), 5)
    chrome = _m('chrome', (0.8, 0.8, 0.8), 0.15, 1.0)
    dark = _m('trim', (0.04, 0.04, 0.045), 0.6)
    tail = mat(name + 'tail', (0.6, 0.02, 0.02), 0.2, 0, (1.0, 0.01, 0.005), 10 if brake else 0.25)
    if kind == 'suv':
        Lb, Hb, zb, cabL, cabH, cabZ, wr = 4.6, 0.85, 0.78, 2.9, 0.62, 1.48, 0.38
    elif kind == 'van':
        Lb, Hb, zb, cabL, cabH, cabZ, wr = 5.0, 0.95, 0.8, 4.0, 0.95, 1.7, 0.36
    else:
        Lb, Hb, zb, cabL, cabH, cabZ, wr = 4.4, 0.62, 0.62, 2.3, 0.58, 1.18, 0.34
    W = 1.82
    parts = [box(name + 'body', (0, 0, zb), (Lb, W, Hb), paint, 0.16)]
    cx = -0.15 if kind != 'van' else -0.35
    parts.append(box(name + 'cab', (cx, 0, cabZ), (cabL, W - 0.22, cabH), glass, 0.14))
    parts.append(box(name + 'roof', (cx - 0.05, 0, cabZ + cabH / 2 - 0.02), (cabL - 0.5, W - 0.3, 0.06), paint, 0.05))
    for sx in (cx - cabL / 2 + 0.2, cx + cabL / 2 - 0.45):
        for sy in (-(W / 2 - 0.12), W / 2 - 0.12):
            parts.append(box(name + 'pil', (sx, sy, cabZ), (0.09, 0.05, cabH - 0.02), paint, 0.02))
    parts.append(box(name + 'skirt', (0, 0, zb - Hb / 2 + 0.05), (Lb - 0.3, W + 0.02, 0.1), dark, 0.03))
    for sx in (-(Lb / 2 - 0.85), Lb / 2 - 0.85):
        for sy in (-0.86, 0.86):
            parts.append(cyl(name + 'tire', (sx, sy, wr), wr, 0.26, tire, (math.pi / 2, 0, 0), 28, bevel=0.05))
            parts.append(cyl(name + 'rim', (sx, sy, wr), wr * 0.6, 0.27, rim, (math.pi / 2, 0, 0), 20))
    for sy in (-0.6, 0.6):
        parts.append(box(name + 'hl', (Lb / 2 - 0.01, sy, zb + 0.1), (0.06, 0.38, 0.14), head, 0.03))
        parts.append(box(name + 'tl', (-Lb / 2 + 0.01, sy, zb + 0.13), (0.06, 0.36, 0.14), tail, 0.03))
    parts.append(box(name + 'grill', (Lb / 2 + 0.01, 0, zb - 0.05), (0.04, 0.7, 0.16), dark, 0.02))
    parts.append(box(name + 'bf', (Lb / 2 + 0.03, 0, zb - 0.2), (0.1, W + 0.02, 0.16), chrome if kind == 'sedan' else dark, 0.04))
    parts.append(box(name + 'bb', (-Lb / 2 - 0.03, 0, zb - 0.2), (0.1, W + 0.02, 0.16), chrome if kind == 'sedan' else dark, 0.04))
    parts.append(box(name + 'plate', (-Lb / 2 - 0.06, 0, zb - 0.02), (0.02, 0.5, 0.16), _m('plate', (0.95, 0.8, 0.1), 0.4), 0.01))
    for sy in (-(W / 2 + 0.06), W / 2 + 0.06):
        parts.append(box(name + 'mir', (cx + cabL / 2 - 0.3, sy, cabZ - cabH / 2 + 0.05), (0.18, 0.12, 0.12), paint, 0.03))
    if taxi:
        parts.append(box(name + 'sign', (cx - 0.05, 0, cabZ + cabH / 2 + 0.12), (0.7, 0.3, 0.22), _m('sign', (1, 1, 0.9), 0.3, 0, (1, 0.95, 0.6), 1.5), 0.03))
        for k in range(16):
            parts.append(box(name + 'chk', (-1.6 + k * 0.2, -(W / 2 + 0.005), zb + 0.16 + (k % 2) * 0.07), (0.1, 0.01, 0.07), _m('blk', (0.02, 0.02, 0.02), 0.4)))
            parts.append(box(name + 'chk', (-1.6 + k * 0.2, (W / 2 + 0.005), zb + 0.16 + (k % 2) * 0.07), (0.1, 0.01, 0.07), _m('blk', (0.02, 0.02, 0.02), 0.4)))
    for p in parts:
        p.parent = root
    return root, tail


def random_car(name, rnd, brake=False):
    c = rnd.choice(PALETTE)
    kind = rnd.choice(['sedan', 'sedan', 'sedan', 'suv', 'suv', 'van'])
    taxi = c == (0.98, 0.72, 0.03) and kind == 'sedan'
    if c == (0.98, 0.72, 0.03) and kind != 'sedan':
        kind = 'sedan'
        taxi = True
    root, tail = car(name, c, kind, taxi, brake)
    return root, tail, kind


def car_len(kind):
    return {'sedan': 4.4, 'suv': 4.6, 'van': 5.0}[kind]


def set_brake(tail, frame, on):
    b = tail.node_tree.nodes['Principled BSDF']
    b.inputs['Emission Strength'].default_value = 10 if on else 0.25
    b.inputs['Emission Strength'].keyframe_insert('default_value', frame=frame)
    fc = tail.node_tree.animation_data.action.fcurves
    for f in fc:
        for kp in f.keyframe_points:
            kp.interpolation = 'CONSTANT'


def jam(lane, x_front, n, rnd, gap=(1.2, 2.6), brake=True, direction=1, prefix='j'):
    """Fila de carros detenidos. direction=1 mira a +X (frente en x_front, la fila se extiende hacia -X)."""
    y = LANES[lane]
    x = x_front
    out = []
    for i in range(n):
        r, t, k = random_car(f'{prefix}{lane}{i}', rnd, brake)
        Lc = car_len(k)
        cxp = x - direction * Lc / 2
        r.location = (cxp, y + rnd.uniform(-0.18, 0.18), 0)
        r.rotation_euler = (0, 0, (0 if direction == 1 else math.pi) + rnd.uniform(-0.03, 0.03))
        out.append((r, t, k))
        x = cxp - direction * (Lc / 2 + rnd.uniform(*gap))
    return out


# ---------------------------------------------------------------- cámara / render
def camera(loc, target, lens=24, dof=None, fstop=2.8):
    sc = bpy.context.scene
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
    col().objects.link(cam)
    sc.camera = cam
    cam.data.lens = lens
    cam.data.sensor_fit = 'VERTICAL'
    cam.data.sensor_height = 24
    cam.data.clip_end = 2000
    cam.location = loc
    tgt = bpy.data.objects.new('tgt', None)
    col().objects.link(tgt)
    tgt.location = target
    tc = cam.constraints.new('TRACK_TO')
    tc.target = tgt
    tc.track_axis = 'TRACK_NEGATIVE_Z'
    tc.up_axis = 'UP_Y'
    if dof:
        cam.data.dof.use_dof = True
        cam.data.dof.aperture_fstop = fstop
        cam.data.dof.focus_distance = dof
    return cam, tgt


def render_setup(pct=75, samples=16, blur=True, exposure=0.15, fog=None, look='AgX - Medium High Contrast'):
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    sc.cycles.max_bounces = 3
    sc.cycles.diffuse_bounces = 2
    sc.cycles.glossy_bounces = 2
    sc.cycles.transparent_max_bounces = 4
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.05
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.resolution_percentage = pct
    sc.view_settings.view_transform = 'AgX'
    sc.view_settings.look = look
    sc.view_settings.exposure = exposure
    sc.render.use_motion_blur = blur
    sc.render.motion_blur_shutter = sc.get('blur_shutter', 0.5)
    sc.render.use_persistent_data = True
    sc.render.image_settings.file_format = 'PNG'
    sc.use_nodes = True
    cnt = sc.node_tree
    rl = cnt.nodes['Render Layers']
    comp = cnt.nodes['Composite']
    gl = cnt.nodes.new('CompositorNodeGlare')
    gl.glare_type = 'FOG_GLOW'
    gl.quality = 'MEDIUM'
    gl.mix = -0.8
    gl.threshold = 0.9
    lens = cnt.nodes.new('CompositorNodeLensdist')
    lens.inputs['Dispersion'].default_value = 0.01
    lens.use_fit = True
    src = rl.outputs['Image']
    if fog:  # niebla barata: pase de neblina (mist) mezclado con un color
        bpy.context.view_layer.use_pass_mist = True
        sc.world.mist_settings.start = fog.get('start', 5)
        sc.world.mist_settings.depth = fog.get('depth', 120)
        sc.world.mist_settings.falloff = 'QUADRATIC'
        mx = cnt.nodes.new('CompositorNodeMixRGB')
        mx.blend_type = 'MIX'
        mx.inputs[2].default_value = (*fog.get('color', (0.6, 0.62, 0.66)), 1)
        mm = cnt.nodes.new('CompositorNodeMath')
        mm.operation = 'MULTIPLY'
        mm.inputs[1].default_value = fog.get('amount', 0.85)
        cnt.links.new(rl.outputs['Mist'], mm.inputs[0])
        cnt.links.new(mm.outputs[0], mx.inputs[0])
        cnt.links.new(src, mx.inputs[1])
        src = mx.outputs[0]
    cnt.links.new(src, gl.inputs['Image'])
    cnt.links.new(gl.outputs['Image'], lens.inputs['Image'])
    cnt.links.new(lens.outputs['Image'], comp.inputs['Image'])


def project(points, frame=None):
    """Proyecta puntos 3D a píxeles de 1080x1920."""
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene
    if frame:
        sc.frame_set(frame)
    out = {}
    for k, p in points.items():
        v = world_to_camera_view(sc, sc.camera, Vector(p))
        out[k] = [round(v.x * 1080, 1), round((1 - v.y) * 1920, 1), round(v.z, 2)]
    return out


def render(out, frames, every=None):
    sc = bpy.context.scene
    os.makedirs(out, exist_ok=True)
    for fr in frames:
        p = f'{out}/f{fr:04d}.png'
        if os.path.exists(p):
            continue
        sc.frame_set(fr)
        sc.render.filepath = p
        bpy.ops.render.render(write_still=True)
        print('FRAME', fr, flush=True)
