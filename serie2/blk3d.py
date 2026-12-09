"""Motor 3D estilo 'personajes de bloques' (dic 2026) sobre Blender/bpy + Cycles en CPU.
Cada toma se construye desde cero (reset), se anima por fotogramas y se renderiza a PNG (540x960, 30 fps).
Personajes: piernas, torso, brazos con pivote en el hombro, cabeza con ojos, cejas y boca que habla."""
import bpy, bmesh, math, os, json, subprocess
import numpy as np
from mathutils import Vector, Euler

FPS = 30
FONT = '/home/user/jose/serie2/fonts/poppins-800.ttf'
_MATS = {}

def reset(res=(540, 960), samples=12):
    bpy.ops.wm.read_factory_settings(use_empty=True); _MATS.clear()
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
    sc.cycles.samples = samples; sc.cycles.use_adaptive_sampling = True; sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1; sc.cycles.transmission_bounces = 1
    sc.render.resolution_x, sc.render.resolution_y = res; sc.render.fps = FPS; sc.render.use_persistent_data = True
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
    sc.render.image_settings.file_format = 'PNG'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (.02, .02, .03, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1.0
    return sc

def world(col, strength=1.0):
    n = bpy.context.scene.world.node_tree.nodes['Background']; n.inputs[0].default_value = (*srgb(col), 1); n.inputs[1].default_value = strength

def srgb(c):
    c = np.array(c[:3], np.float64) / 255.0 if max(c[:3]) > 1.0 else np.array(c[:3], np.float64)
    return tuple(np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4))

def mat(col, rough=.55, emit=0.0, metal=0.0, img=None):
    key = (tuple(col), rough, emit, metal, img)
    if key in _MATS: return _MATS[key]
    m = bpy.data.materials.new('m%d' % len(_MATS)); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*srgb(col), 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if img:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img); nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
        if emit: nt.links.new(t.outputs['Color'], b.inputs['Emission Color'])
    elif emit: b.inputs['Emission Color'].default_value = (*srgb(col), 1)
    if emit: b.inputs['Emission Strength'].default_value = emit
    _MATS[key] = m; return m

def _obj(name, me, loc, parent, m):
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.location = loc
    if parent: o.parent = parent
    if m: o.data.materials.append(m)
    return o

def box(loc, size, col=(200, 200, 200), bevel=.06, parent=None, name='box', rough=.55, emit=0.0, metal=0.0, rot=(0, 0, 0), m=None):
    sx, sy, sz = [s / 2 for s in size]
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
    bm.to_mesh(me); bm.free()
    o = _obj(name, me, loc, parent, m or mat(col, rough, emit, metal)); o.rotation_euler = rot
    if bevel:
        md = o.modifiers.new('bv', 'BEVEL'); md.width = min(bevel, min(size) * .45); md.segments = 3; md.limit_method = 'NONE'
    for p in o.data.polygons: p.use_smooth = True
    return o

def cyl(loc, r, h, col=(200, 200, 200), verts=24, parent=None, name='cyl', rough=.5, emit=0.0, metal=0.0, rot=(0, 0, 0), bevel=.03, r2=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=verts, radius1=r, radius2=r if r2 is None else r2, depth=h)
    bm.to_mesh(me); bm.free(); o = _obj(name, me, loc, parent, mat(col, rough, emit, metal)); o.rotation_euler = rot
    if bevel:
        md = o.modifiers.new('bv', 'BEVEL'); md.width = bevel; md.segments = 2; md.limit_method = 'ANGLE'
    return o

def ico(loc, r, col=(200, 200, 200), sub=2, parent=None, name='ico', rough=.6, emit=0.0, smooth=False):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r); bm.to_mesh(me); bm.free()
    o = _obj(name, me, loc, parent, mat(col, rough, emit))
    for p in o.data.polygons: p.use_smooth = smooth
    return o

def plane(loc, size, col=(200, 200, 200), rot=(0, 0, 0), img=None, emit=0.0, parent=None, name='plane', rough=.6):
    me = bpy.data.meshes.new(name); w, h = size[0] / 2, size[1] / 2
    me.from_pydata([(-w, -h, 0), (w, -h, 0), (w, h, 0), (-w, h, 0)], [], [(0, 1, 2, 3)]); me.uv_layers.new()
    for i, uv in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): me.uv_layers[0].data[i].uv = uv
    o = _obj(name, me, loc, parent, mat(col, rough, emit, img=img)); o.rotation_euler = rot; return o

def text(t, loc, size=.5, col=(255, 255, 255), extrude=.05, rot=(math.pi / 2, 0, 0), parent=None, emit=0.0, align='CENTER'):
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = t; cu.size = size; cu.extrude = extrude; cu.align_x = align; cu.align_y = 'CENTER'
    cu.bevel_depth = extrude * .25
    try: cu.font = bpy.data.fonts.load(FONT, check_existing=True)
    except Exception: pass
    o = bpy.data.objects.new('txt', cu); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    if parent: o.parent = parent
    o.data.materials.append(mat(col, .4, emit)); return o

def empty(loc=(0, 0, 0), parent=None, name='e'):
    o = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(o); o.location = loc
    if parent: o.parent = parent
    return o

# ---------------- luces ----------------
def spot(loc, target=(0, 0, 0), energy=2500, size=.5, blend=.25, col=(255, 244, 228), radius=.15):
    l = bpy.data.lights.new('s', 'SPOT'); l.energy = energy; l.spot_size = size; l.spot_blend = blend; l.color = srgb(col); l.shadow_soft_size = radius
    o = bpy.data.objects.new('s', l); bpy.context.collection.objects.link(o); o.location = loc; aim(o, target); return o
def area(loc, target=(0, 0, 0), energy=400, size=4, col=(255, 255, 255)):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = energy; l.size = size; l.color = srgb(col)
    o = bpy.data.objects.new('a', l); bpy.context.collection.objects.link(o); o.location = loc; aim(o, target); return o
def sun(rot=(.7, .2, .5), energy=3.0, col=(255, 246, 230), angle=.08):
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = energy; l.color = srgb(col); l.angle = angle
    o = bpy.data.objects.new('sun', l); bpy.context.collection.objects.link(o); o.rotation_euler = rot; return o
def point(loc, energy=200, col=(255, 220, 160), radius=.2):
    l = bpy.data.lights.new('p', 'POINT'); l.energy = energy; l.color = srgb(col); l.shadow_soft_size = radius
    o = bpy.data.objects.new('p', l); bpy.context.collection.objects.link(o); o.location = loc; return o
def aim(o, target):
    d = Vector(target) - Vector(o.location); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def beam(loc_top, loc_floor, r_top=.15, r_bot=1.2, col=(255, 240, 210), k=.08):
    """Cono de luz visible (volumétrico falso) como en las escenas de escenario."""
    top, bot = Vector(loc_top), Vector(loc_floor); h = (top - bot).length
    me = bpy.data.meshes.new('beam'); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=32, radius1=r_bot, radius2=r_top, depth=h); bm.to_mesh(me); bm.free()
    m = bpy.data.materials.new('beam'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .6
    ramp = nt.nodes.new('ShaderNodeMath'); ramp.operation = 'MULTIPLY'; ramp.inputs[1].default_value = k
    inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    nt.links.new(lw.outputs['Facing'], inv.inputs[1]); nt.links.new(inv.outputs[0], ramp.inputs[0])
    em.inputs['Color'].default_value = (*srgb(col), 1); em.inputs['Strength'].default_value = 1.0
    nt.links.new(ramp.outputs[0], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    o = _obj('beam', me, (top + bot) / 2, None, m); o.rotation_euler = (bot - top).to_track_quat('-Z', 'Y').to_euler()
    o.visible_shadow = False; return o

# ---------------- cámara ----------------
def camera(lens=35):
    c = bpy.data.cameras.new('cam'); c.lens = lens; c.sensor_width = 24; c.clip_end = 400
    o = bpy.data.objects.new('cam', c); bpy.context.collection.objects.link(o); bpy.context.scene.camera = o
    tg = empty((0, 0, 1), name='target'); con = o.constraints.new('TRACK_TO'); con.target = tg; con.track_axis = 'TRACK_NEGATIVE_Z'; con.up_axis = 'UP_Y'
    return o, tg
def cam_path(cam, tg, keys, ease='BEZIER'):
    """keys: [(frame, (x,y,z) cam, (x,y,z) target, lens)]"""
    for f, p, t, lens in keys:
        cam.location = p; cam.keyframe_insert('location', frame=f); tg.location = t; tg.keyframe_insert('location', frame=f)
        cam.data.lens = lens; cam.data.keyframe_insert('lens', frame=f)
    for o in (cam, tg, cam.data):
        ad = o.animation_data
        if ad and ad.action:
            for fc in _fcurves(ad.action):
                for kp in fc.keyframe_points: kp.interpolation = ease; kp.easing = 'EASE_IN_OUT'
def _fcurves(action):
    try: return list(action.fcurves)
    except AttributeError:
        out = []
        for layer in action.layers:
            for strip in layer.strips:
                for cb in strip.channelbags: out += list(cb.fcurves)
        return out
def shake(cam, f0, f1, amp=.03, seed=1):
    rng = np.random.default_rng(seed); base = Vector(cam.location)
    for f in range(f0, f1 + 1, 3):
        cam.delta_location = Vector(rng.normal(0, amp, 3)); cam.keyframe_insert('delta_location', frame=f)

# ---------------- personaje de bloques ----------------
SKIN = (238, 190, 140)
def person(loc=(0, 0, 0), shirt=(220, 60, 60), pants=(50, 60, 110), skin=SKIN, hair=(70, 44, 30), shoes=(40, 34, 30), scale=1.0, suit=None, tie=None, hat=None, rot=0.0, hairstyle='short', name='p'):
    """Devuelve dict con objetos pivote. Altura ~2.0 * scale. Mira hacia -Y (hacia la cámara)."""
    root = empty(loc, name=name + '_root'); root.scale = (scale,) * 3; root.rotation_euler = (0, 0, rot)
    hip = empty((0, 0, .95), root, name + '_hip')
    legs = []
    for sx in (-1, 1):
        lp = empty((sx * .17, 0, 0), hip, name + '_leg'); legs.append(lp)
        box((0, 0, -.45), (.3, .32, .9), pants, .05, lp)
        box((0, -.04, -.9), (.32, .42, .14), shoes, .04, lp)
    torso = empty((0, 0, 0), hip, name + '_torso')
    top = suit or shirt
    box((0, 0, .4), (.78, .42, .82), top, .07, torso)
    if suit:
        box((0, -.212, .48), (.26, .02, .6), (245, 245, 245), .01, torso); box((0, -.225, .46), (.09, .02, .52), tie or (220, 170, 60), .01, torso)
    arms = []
    for sx in (-1, 1):
        ap = empty((sx * .53, 0, .74), torso, name + '_arm'); arms.append(ap)
        box((0, 0, -.33), (.26, .3, .72), top, .06, ap)
        box((0, 0, -.76), (.24, .26, .2), skin, .06, ap)
    neck = empty((0, 0, .82), torso, name + '_neck')
    head = empty((0, 0, 0), neck, name + '_head')
    box((0, 0, .36), (.62, .56, .62), skin, .1, head)
    if hairstyle == 'short':
        box((0, .04, .71), (.66, .62, .16), hair, .06, head); box((0, .26, .46), (.66, .12, .5), hair, .04, head)
        box((-.3, .02, .56), (.08, .5, .26), hair, .03, head); box((.3, .02, .56), (.08, .5, .26), hair, .03, head)
    elif hairstyle == 'long':
        box((0, .04, .71), (.68, .64, .16), hair, .06, head); box((0, .24, .3), (.7, .2, .9), hair, .05, head)
        box((-.33, 0, .4), (.08, .52, .66), hair, .03, head); box((.33, 0, .4), (.08, .52, .66), hair, .03, head)
    elif hairstyle == 'bald':
        pass
    if hat == 'cap':
        box((0, .02, .76), (.68, .64, .14), hat_col := (200, 40, 40), .05, head); box((0, -.36, .7), (.6, .26, .04), hat_col, .02, head)
    face = {}
    for sx in (-1, 1):
        box((sx * .14, -.285, .42), (.1, .02, .13), (25, 22, 24), .02, head, rough=.3)
        box((sx * .12, -.297, .455), (.035, .01, .04), (255, 255, 255), 0, head, emit=.6)
        face['brow%d' % sx] = box((sx * .14, -.29, .54), (.15, .025, .035), hair, .01, head, rot=(0, sx * .12, 0))
    mo = empty((0, -.29, .22), head, name + '_mouth')
    box((0, 0, 0), (.2, .02, .06), (90, 30, 34), .01, mo, rough=.4); face['mouth'] = mo
    return dict(root=root, hip=hip, torso=torso, arms=arms, legs=legs, neck=neck, head=head, face=face)

# poses de brazos: (izq, der) en grados; X = adelante/atrás (negativo = hacia delante), Y = abrir hacia fuera
POSES = {'down': ((0, 8), (0, -8)), 'up': ((0, 160), (0, -160)), 'cheer': ((-20, 150), (-20, -150)),
         'point': ((0, 8), (-80, -15)), 'pointup': ((0, 8), (-150, -10)), 'wave': ((0, 8), (-20, -150)),
         'shrug': ((-50, 40), (-50, -40)), 'both': ((-70, 30), (-70, -30)), 'hold': ((-70, 0), (0, -8)),
         'phone': ((-95, -25), (0, -8)), 'paddle': ((0, 8), (-170, -5)), 'think': ((0, 8), (-130, 30)),
         'head': ((-150, 60), (-150, -60)), 'hips': ((0, 35), (0, -35)), 'present': ((0, 8), (-60, -60)), 'clap': ((-80, -15), (-80, 15))}

def _ease(k): k = max(0., min(1., k)); return k * k * (3 - 2 * k)
def pose(p, frames, keys, dur=6):
    """keys: [(frame, pose)] -> keyframes de rotación en brazos con transición suave."""
    for f, name in keys:
        L, R = POSES[name]
        for arm, (rx, ry) in zip(p['arms'], (L, R)):
            if f > 0:
                arm.keyframe_insert('rotation_euler', frame=max(f - dur, 0))
            arm.rotation_euler = (math.radians(rx), math.radians(-ry) * 0 + math.radians(ry) * 0, 0)
            arm.rotation_euler = Euler((math.radians(rx), 0, 0)); arm.rotation_euler.y = math.radians(ry)
            arm.keyframe_insert('rotation_euler', frame=f)

def idle(p, f0, f1, amp=1.0, seed=0, talk_head=True):
    """Respiración, balanceo de cabeza y peso."""
    for f in range(f0, f1 + 1, 4):
        t = f / FPS + seed
        p['torso'].rotation_euler = (math.radians(math.sin(t * 2.1) * 1.5 * amp), 0, math.radians(math.sin(t * 1.3) * 2 * amp))
        p['torso'].keyframe_insert('rotation_euler', frame=f)
        if talk_head:
            p['head'].rotation_euler = (math.radians(math.sin(t * 3.7) * 4 * amp), math.radians(math.sin(t * 2.3) * 4 * amp), math.radians(math.sin(t * 1.7) * 6 * amp))
            p['head'].keyframe_insert('rotation_euler', frame=f)

def lipsync(p, f0, f1, env, t0):
    """env: envolvente de voz por fotograma (30 fps) desde t0 (s)."""
    mo = p['face']['mouth']
    for f in range(f0, f1 + 1):
        i = int((t0 + f / FPS) * FPS); v = env[i] if 0 <= i < len(env) else 0
        o = 0.3 if v < .15 else (1.8 if v < .5 else 3.2)
        mo.scale = (1.0 if o < 1 else .85, 1, o); mo.keyframe_insert('scale', frame=f)

def hop(p, f0, f1, h=.12, speed=8):
    r = p['root']; z0 = r.location.z
    for f in range(f0, f1 + 1, 2):
        r.location.z = z0 + abs(math.sin((f - f0) / FPS * speed)) * h; r.keyframe_insert('location', frame=f)

def walk(p, f0, f1, start, end, speed=7):
    r = p['root']; s, e = Vector(start), Vector(end)
    for f in range(f0, f1 + 1, 2):
        k = (f - f0) / max(f1 - f0, 1); r.location = s.lerp(e, k); r.location.z += abs(math.sin(k * speed * 3)) * .06; r.keyframe_insert('location', frame=f)
        sw = math.sin((f - f0) / FPS * speed) * .6
        for i, lg in enumerate(p['legs']): lg.rotation_euler = (sw * (1 if i else -1), 0, 0); lg.keyframe_insert('rotation_euler', frame=f)
        for i, a in enumerate(p['arms']): a.rotation_euler = (-sw * (1 if i else -1) * .8, 0, 0); a.keyframe_insert('rotation_euler', frame=f)
    for lg in p['legs']: lg.rotation_euler = (0, 0, 0); lg.keyframe_insert('rotation_euler', frame=f1 + 3)

def mood(p, kind):
    """Cejas: 'angry', 'sad', 'surprised', 'happy'."""
    for sx in (-1, 1):
        b = p['face']['brow%d' % sx]
        if kind == 'angry': b.rotation_euler = (0, sx * -.45, 0); b.location.z = .52
        elif kind == 'sad': b.rotation_euler = (0, sx * .45, 0)
        elif kind == 'surprised': b.location.z = .6
        elif kind == 'happy': b.rotation_euler = (0, sx * .1, 0); b.location.z = .56

# ---------------- voz ----------------
def voice_env(path, fps=FPS):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '12000', '-f', 's16le', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; hop_ = 12000 // fps
    n = len(a) // hop_; e = np.sqrt((a[:n * hop_].reshape(n, hop_) ** 2).mean(1)); e = e / (np.percentile(e, 95) + 1e-6)
    return np.convolve(np.clip(e, 0, 1.3), np.ones(2) / 2, 'same')

def render(outdir, f0, f1):
    sc = bpy.context.scene; sc.frame_start, sc.frame_end = f0, f1
    os.makedirs(outdir, exist_ok=True); sc.render.filepath = os.path.join(outdir, '')
    bpy.ops.render.render(animation=True)
