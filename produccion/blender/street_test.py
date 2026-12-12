"""Escena de prueba (5 s) estilo Ricks Clips: calle de ciudad 3D realista + personaje 2D dentro del mundo.
Uso: python street_test.py ASSETS_DIR OFFICER_PNG_DIR OUT_DIR [engine] [frames]
"""
import bpy, math, os, sys, glob
from mathutils import Vector

A, OFF, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
ENGINE = sys.argv[4] if len(sys.argv) > 4 else 'BLENDER_EEVEE_NEXT'
FRAMES = sys.argv[5] if len(sys.argv) > 5 else 'all'

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = 30
sc.frame_start, sc.frame_end = 1, 150
col = sc.collection


def imp(name):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f'{A}/{name}/{name}.gltf')
    return [o for o in bpy.data.objects if o not in before]


def place(objs, loc=(0, 0, 0), rot=0.0, s=1.0):
    root = bpy.data.objects.new('grp', None)
    col.objects.link(root)
    for o in objs:
        if o.parent is None:
            o.parent = root
    root.location = loc
    root.rotation_euler = (0, 0, rot)
    root.scale = (s, s, s)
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
        t.image = bpy.data.images.load(f'{A}/{folder}/{fn}')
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


def box(name, loc, size, m, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        bv = o.modifiers.new('bv', 'BEVEL')
        bv.width = bevel
        bv.segments = 3
    o.data.materials.append(m)
    return o


# ---------------- mundo / luz ----------------
w = bpy.data.worlds.new('w')
sc.world = w
w.use_nodes = True
nt = w.node_tree
env = nt.nodes.new('ShaderNodeTexEnvironment')
env.image = bpy.data.images.load(f'{A}/kloofendal_48d_partly_cloudy_puresky.exr')
mp = nt.nodes.new('ShaderNodeMapping')
tc = nt.nodes.new('ShaderNodeTexCoord')
mp.inputs['Rotation'].default_value = (0, 0, math.radians(120))
nt.links.new(tc.outputs['Generated'], mp.inputs['Vector'])
nt.links.new(mp.outputs['Vector'], env.inputs['Vector'])
nt.links.new(env.outputs['Color'], nt.nodes['Background'].inputs['Color'])
nt.nodes['Background'].inputs['Strength'].default_value = 1.0

sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN'))
col.objects.link(sun)
sun.data.energy = 4.2
sun.data.color = (1.0, 0.93, 0.82)
sun.data.angle = math.radians(1.2)
sun.rotation_euler = (math.radians(48), 0, math.radians(-28))

# ---------------- calle ----------------
road = texmat('asphalt', 'asphalt_02', 0.25)
side = texmat('sidewalk', 'concrete_pavement_02', 0.35)
curb = mat('curb', (0.3, 0.3, 0.29), 0.85)
paint_w = mat('paint_w', (0.9, 0.9, 0.86), 0.6)
paint_y = mat('paint_y', (0.95, 0.75, 0.1), 0.6)
box('road', (0, -6, -0.01), (80, 12, 0.02), road)
box('sidewalk', (0, 2.25, 0.07), (80, 4.1, 0.14), side)
box('curb', (0, 0.1, 0.08), (80, 0.2, 0.16), curb, 0.02)
for i in range(-12, 13):
    box(f'dash{i}', (i * 3.0, -2.9, 0.002), (1.6, 0.13, 0.006), paint_w)
box('yline', (0, -6.0, 0.002), (80, 0.12, 0.006), paint_y)
box('yline2', (0, -6.25, 0.002), (80, 0.12, 0.006), paint_y)
# acera del frente (se ve al fondo cuando la cámara gira)
box('sidewalk2', (0, -13.5, 0.07), (80, 3, 0.14), side)

# ---------------- edificios (kit modular de fachadas) ----------------
kit = {o.name: o for o in imp('modular_urban_apartments_facade')}
for o in kit.values():
    o.hide_render = True
    o.hide_viewport = True
bays_g = ['door_centered_large_01', 'window_centered_large_01', 'window_centered_double_01', 'door_centered_small_01', 'window_centered_large_01', 'window_centered_double_01', 'door_offset_small_01', 'window_centered_small_01']
upper = [['window_centered_large_01', 'window_centered_large_02', 'window_centered_large_03'], ['window_centered_double_01', 'window_centered_double_02', 'window_centered_double_03'], ['window_centered_small_01', 'window_centered_small_02', 'window_centered_small_03'], ['window_offset_small_01', 'window_offset_small_03', 'window_offset_small_05']]
bld = bpy.data.objects.new('building', None)
col.objects.link(bld)


def inst(name, x, z):
    if name not in kit:
        return
    src = kit[name]
    o = src.copy()
    o.data = src.data
    o.hide_render = False
    o.hide_viewport = False
    o.parent = bld
    o.location = (x, 0, z)
    col.objects.link(o)


tints = [None, (0.75, 0.85, 1.0), (1.0, 0.92, 0.8)]
NB = 14
for i in range(NB):
    x = (i - NB / 2) * 3.0
    g = bays_g[i % len(bays_g)]
    wall_g = 'wall_' + g
    inst(wall_g, x, 0)
    inst(g, x, 0)
    inst('base_standard_01', x, 0)
    inst('cornice_standard_standard_01', x, 3.0)
    u = upper[i % len(upper)]
    for fl in range(3):
        inst('wall_' + u[fl], x, 3.0 * (fl + 1))
        inst(u[fl], x, 3.0 * (fl + 1))
    inst('crown_standard_standard_01', x, 12.0)
bld.location = (0, 4.3, 0.14)
bld.rotation_euler = (0, 0, 0)
# relleno detrás de la fachada (para que no se vea vacío por las ventanas)
box('backfill', (0, 5.6, 6), (60, 2, 12), mat('dark', (0.05, 0.05, 0.06), 0.9))

# ---------------- utilería ----------------
place(imp('street_lamp_01'), (-2.6, 0.55, 0.14))
place(imp('street_lamp_01'), (9.4, 0.55, 0.14))
hyd = imp('fire_hydrant')
for o in hyd:
    if 'aged' in o.name or 'rust' in o.name:
        o.hide_render = True
place(hyd, (1.55, 0.75, 0.14), math.radians(-20))
place(imp('metal_trash_can'), (3.3, 3.6, 0.14), math.radians(10))
place(imp('utility_box_01'), (-4.2, 3.8, 0.14))
place(imp('modular_street_seating'), (6.2, 3.7, 0.14), math.radians(180))
place(imp('jacaranda_tree'), (-7.0, 1.4, 0.14), 0.4, 0.33)
place(imp('jacaranda_tree'), (13.0, 1.4, 0.14), 2.0, 0.3)
place(imp('concrete_road_barrier'), (-1.0, -1.4, 0.0), 0.05)
place(imp('street_lamp_01'), (-14.6, 0.55, 0.14))
place(imp('jacaranda_tree'), (-19.0, 1.4, 0.14), 1.1, 0.34)
place(imp('fire_hydrant'), (-11.0, 0.75, 0.14), 0.4) if False else None
place(imp('metal_trash_can'), (-5.5, 3.6, 0.14), 0.5)
place(imp('water_manhole_cover'), (2.2, -1.6, 0.0))

# ---------------- autos (modelados aquí) ----------------
glass = mat('glass', (0.03, 0.05, 0.07), 0.05, 0.0)
glass.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0.9
tire = mat('tire', (0.02, 0.02, 0.02), 0.85)
rim = mat('rim', (0.7, 0.7, 0.72), 0.25, 1.0)
head = mat('head', (1, 1, 1), 0.1, 0, (1.0, 0.95, 0.85), 6)
tail = mat('tail', (0.6, 0.02, 0.02), 0.2, 0, (1.0, 0.05, 0.02), 3)
chrome = mat('chrome', (0.8, 0.8, 0.8), 0.15, 1.0)


def car(name, color, taxi=False):
    root = bpy.data.objects.new(name, None)
    col.objects.link(root)
    paint = mat(name + 'paint', color, 0.28, 0.0, coat=1.0)
    parts = []
    parts.append(box(name + 'body', (0, 0, 0.62), (4.4, 1.82, 0.62), paint, 0.16))
    cab = box(name + 'cab', (-0.15, 0, 1.18), (2.3, 1.6, 0.58), glass, 0.14)
    # techo pintado
    parts.append(box(name + 'roof', (-0.2, 0, 1.47), (1.75, 1.5, 0.06), paint, 0.05))
    # pilares
    for sx in (-1.0, 0.65):
        for sy in (-0.79, 0.79):
            parts.append(box(name + 'pil', (sx, sy, 1.18), (0.09, 0.05, 0.56), paint, 0.02))
    parts.append(cab)
    for sx in (-1.35, 1.35):
        for sy in (-0.86, 0.86):
            bpy.ops.mesh.primitive_cylinder_add(radius=0.34, depth=0.26, location=(sx, sy, 0.34), rotation=(math.pi / 2, 0, 0), vertices=32)
            t = bpy.context.active_object
            t.data.materials.append(tire)
            bv = t.modifiers.new('bv', 'BEVEL'); bv.width = 0.05; bv.segments = 3
            parts.append(t)
            bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=0.27, location=(sx, sy, 0.34), rotation=(math.pi / 2, 0, 0), vertices=24)
            r = bpy.context.active_object
            r.data.materials.append(rim)
            parts.append(r)
    for sy in (-0.6, 0.6):
        parts.append(box(name + 'hl', (2.19, sy, 0.72), (0.06, 0.38, 0.14), head, 0.03))
        parts.append(box(name + 'tl', (-2.19, sy, 0.75), (0.06, 0.34, 0.12), tail, 0.03))
    parts.append(box(name + 'bf', (2.22, 0, 0.42), (0.1, 1.84, 0.16), chrome, 0.04))
    parts.append(box(name + 'bb', (-2.22, 0, 0.42), (0.1, 1.84, 0.16), chrome, 0.04))
    if taxi:
        parts.append(box(name + 'sign', (-0.2, 0, 1.62), (0.7, 0.3, 0.24), mat('sign', (1, 1, 0.9), 0.3, 0, (1, 0.95, 0.6), 1.5), 0.03))
        bpy.ops.object.text_add(location=(-0.2, -0.152, 1.57), rotation=(math.pi / 2, 0, 0))
        tx = bpy.context.active_object
        tx.data.body = 'TAXI'
        tx.data.align_x = 'CENTER'
        tx.data.size = 0.17
        tx.data.extrude = 0.005
        tx.data.materials.append(mat('txt', (0.02, 0.02, 0.02), 0.5))
        parts.append(tx)
        # franja de cuadros
        for k in range(16):
            parts.append(box(name + 'chk', (-1.6 + k * 0.2, -0.915, 0.78 + (k % 2) * 0.07), (0.1, 0.01, 0.07), mat('blk', (0.02, 0.02, 0.02), 0.4), 0))
    for p in parts:
        p.parent = root
    return root


taxi = car('taxi', (0.98, 0.72, 0.03), taxi=True)
p5 = car('taxi2', (0.98, 0.72, 0.03), taxi=True); p5.location = (-30.0, -1.05, 0)
p6 = car('sedan2', (0.75, 0.08, 0.08)); p6.location = (-37.0, -1.05, 0)
# el taxi cruza por delante de la cámara (carril cercano)
taxi.location = (-24, -1.75, 0)
taxi.keyframe_insert('location', frame=22)
taxi.location = (14, -1.75, 0)
taxi.keyframe_insert('location', frame=82)
for fc in taxi.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = 'LINEAR'

# ---------------- personaje 2D dentro del mundo ----------------
seq = sorted(glob.glob(f'{OFF}/element-*.png'))
img = bpy.data.images.load(seq[0])
img.source = 'SEQUENCE'
RIG_H = 678.0
H = 1.62  # altura del personaje en metros
mpu = H / RIG_H
pw, ph = 840 * mpu, 1010 * mpu
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0))
ch = bpy.context.active_object
ch.name = 'officer'
ch.scale = (pw, ph, 1)
ch.rotation_euler = (math.pi / 2, 0, 0)
bpy.ops.object.transform_apply(scale=True, rotation=True)
cm = bpy.data.materials.new('officer')
cm.use_nodes = True
cn = cm.node_tree
bs = cn.nodes['Principled BSDF']
ti = cn.nodes.new('ShaderNodeTexImage')
ti.image = img
ti.image_user.frame_duration = 150
ti.image_user.frame_start = 1
ti.image_user.use_auto_refresh = True
ti.interpolation = 'Cubic'
cn.links.new(ti.outputs['Color'], bs.inputs['Base Color'])
cn.links.new(ti.outputs['Alpha'], bs.inputs['Alpha'])
cn.links.new(ti.outputs['Color'], bs.inputs['Emission Color'])
bs.inputs['Emission Strength'].default_value = 0.45
bs.inputs['Roughness'].default_value = 1.0
bs.inputs['Specular IOR Level'].default_value = 0.0
cm.blend_method = 'HASHED' if hasattr(cm, 'blend_method') else None
try:
    cm.surface_render_method = 'DITHERED'
except Exception:
    pass
ch.data.materials.append(cm)
CH = Vector((0.15, 1.35, 0.14))
# los pies del rig están a 150 u del borde inferior del cuadro
ch.location = CH + Vector((0, 0, (ph / 2) - 150 * mpu))

# ---------------- cámara ----------------
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
col.objects.link(cam)
sc.camera = cam
cam.data.lens = 19
cam.data.sensor_fit = 'VERTICAL'
cam.data.sensor_height = 24
cam.data.dof.use_dof = True
cam.data.dof.aperture_fstop = 2.2
tgt = bpy.data.objects.new('tgt', None)
col.objects.link(tgt)
tgt.location = CH + Vector((-0.9, 0, 1.55))
cam.data.dof.focus_distance = 1.0
foc = bpy.data.objects.new('foc', None); col.objects.link(foc); foc.location = CH + Vector((0, 0, 1.0))
cam.data.dof.focus_object = foc
tc_ = cam.constraints.new('TRACK_TO')
tc_.target = tgt
tc_.track_axis = 'TRACK_NEGATIVE_Z'
tc_.up_axis = 'UP_Y'
for fr, loc in [(1, (4.6, -3.9, 0.45)), (150, (2.9, -2.5, 0.8))]:
    cam.location = loc
    cam.keyframe_insert('location', frame=fr)
for fc in cam.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = 'BEZIER'
        kp.easing = 'EASE_IN_OUT'
    nz = fc.modifiers.new('NOISE'); nz.scale = 38; nz.strength = 0.035; nz.phase = fc.array_index * 7
# el personaje siempre mira a la cámara (billboard en Z)
ch_tc = ch.constraints.new('LOCKED_TRACK')
ch_tc.target = cam
ch_tc.track_axis = 'TRACK_NEGATIVE_Y'
ch_tc.lock_axis = 'LOCK_Z'

# ---------------- render ----------------
sc.render.engine = ENGINE
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = int(os.environ.get('PCT', '100'))
sc.view_settings.view_transform = 'AgX'
sc.view_settings.look = 'AgX - Medium High Contrast'
sc.view_settings.exposure = 0.15
sc.render.use_motion_blur = True
sc.render.use_persistent_data = True
sc.render.motion_blur_shutter = 0.5
if ENGINE == 'CYCLES':
    sc.cycles.samples = int(os.environ.get('SAMPLES', '48'))
    sc.cycles.use_denoising = True
    sc.cycles.device = 'CPU'
    sc.cycles.max_bounces = 4
else:
    e = sc.eevee
    e.taa_render_samples = int(os.environ.get('SAMPLES', '32'))
    try:
        e.use_raytracing = True
        e.use_shadows = True
        e.shadow_ray_count = 2
        e.use_volumetric_shadows = False
    except Exception as ex:
        print('eevee opt', ex)
# brillo (bloom) en el compositor
sc.use_nodes = True
cnt = sc.node_tree
rl = cnt.nodes['Render Layers']
comp = cnt.nodes['Composite']
gl = cnt.nodes.new('CompositorNodeGlare')
gl.glare_type = 'FOG_GLOW'
gl.quality = 'MEDIUM'
gl.mix = -0.82
gl.threshold = 0.9
lens = cnt.nodes.new('CompositorNodeLensdist')
lens.inputs['Dispersion'].default_value = 0.012
lens.use_fit = True
cnt.links.new(rl.outputs['Image'], gl.inputs['Image'])
cnt.links.new(gl.outputs['Image'], lens.inputs['Image'])
cnt.links.new(lens.outputs['Image'], comp.inputs['Image'])

sc.render.image_settings.file_format = 'PNG'
os.makedirs(OUT, exist_ok=True)
frames = range(1, 151) if FRAMES == 'all' else [int(x) for x in FRAMES.split(',')]
for fr in frames:
    sc.frame_set(fr)
    sc.render.filepath = f'{OUT}/f{fr:04d}.png'
    bpy.ops.render.render(write_still=True)
    print('FRAME', fr, flush=True)
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/scene.blend') if FRAMES != 'all' else None
