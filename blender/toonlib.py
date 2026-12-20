# Librería Blender para el estilo "toon 3D" (referencia Ricks Clips): escenas modeladas, contorno Freestyle,
# personajes de cabeza blanca con cara pintada, cuerpo de frijol y extremidades de palito.
import bpy, math, os
from mathutils import Vector
from PIL import Image, ImageDraw

TEX = os.environ.get('TOONTEX', '/tmp/toontex'); os.makedirs(TEX, exist_ok=True)
PI = math.pi

def reset(w=1080, h=1920):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE'
    s.render.resolution_x, s.render.resolution_y = w, h
    s.render.resolution_percentage = 100
    e = s.eevee
    e.taa_render_samples = 48; e.use_gtao = True; e.gtao_distance = .6; e.use_bloom = True; e.bloom_intensity = .03
    e.use_soft_shadows = True; e.shadow_cube_size = '1024'; e.shadow_cascade_size = '2048'
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'
    s.render.use_freestyle = True; s.render.line_thickness_mode = 'ABSOLUTE'; s.render.line_thickness = 2.6
    vl = s.view_layers[0]; fs = vl.freestyle_settings; fs.crease_angle = math.radians(140)
    ls = fs.linesets[0] if fs.linesets else fs.linesets.new('L')
    ls.select_by_visibility = True; ls.select_by_edge_types = True
    ls.select_silhouette = True; ls.select_border = True; ls.select_crease = True; ls.select_contour = True; ls.select_external_contour = True
    if ls.linestyle is None: ls.linestyle = bpy.data.linestyles.new('LS')
    ls.linestyle.color = (.05, .04, .035); ls.linestyle.thickness = 2.6
    w_ = bpy.data.worlds.new('W'); s.world = w_; w_.use_nodes = True
    return s

def world(color=(.55, .7, 1), strength=1.0):
    bg = bpy.context.scene.world.node_tree.nodes['Background']; bg.inputs[0].default_value = (*color, 1); bg.inputs[1].default_value = strength

def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c)

_mats = {}
def mat(color, rough=.75, emit=0, name=None, metal=0):
    k = (color, rough, emit, metal)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(name or ('m' + color)); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; c = srgb(color)
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs['Specular IOR Level'].default_value = .25
    if emit: b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = emit
    _mats[k] = m; return m

def texmat(path, scale=1.0, rough=.8, name='t'):
    """Material con imagen proyectada en caja desde coordenadas de objeto (sin estirarse)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = .2
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (scale, scale, scale)
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(path); im.projection = 'BOX'; im.projection_blend = .15
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], im.inputs['Vector']); nt.links.new(im.outputs['Color'], b.inputs['Base Color'])
    return m

# ---------------- texturas dibujadas ----------------
def tex_planks(name, base='#e3a35c', n=6, vertical=True, size=1024, grain=True):
    p = f'{TEX}/{name}.png'
    im = Image.new('RGB', (size, size), base); d = ImageDraw.Draw(im); w = size / n
    bc = Image.new('RGB', (1, 1), base).getpixel((0, 0))
    for i in range(n):
        sh = 1 + ((i * 37) % 7 - 3) * .025
        col = tuple(max(0, min(255, int(c * sh))) for c in bc)
        box = (i * w, 0, (i + 1) * w, size) if vertical else (0, i * w, size, (i + 1) * w)
        d.rectangle(box, fill=col)
        if grain:
            for k in range(4):
                o = i * w + (k + .5) * w / 4
                pts = [(o + 6 * math.sin(y / 90 + k + i), y) for y in range(0, size + 1, 16)] if vertical else [(x, o + 6 * math.sin(x / 90 + k + i)) for x in range(0, size + 1, 16)]
                d.line(pts, fill=tuple(int(c * .9) for c in col), width=2)
        d.line([(i * w, 0), (i * w, size)] if vertical else [(0, i * w), (size, i * w)], fill=(45, 26, 14), width=6)
        y = (i * 389) % size
        d.line([(i * w, y), ((i + 1) * w, y)] if vertical else [(y, i * w), (y, (i + 1) * w)], fill=(45, 26, 14), width=5)
    im.save(p); return p

def tex_bricks(name, base='#8d8f97', rows=8, size=1024):
    p = f'{TEX}/{name}.png'; im = Image.new('RGB', (size, size), base); d = ImageDraw.Draw(im); h = size / rows
    for r in range(rows):
        for x in range(-128 + (r % 2) * 128, size, 256):
            sh = 1 + ((r * 7 + x) % 5 - 2) * .03; c = tuple(int(v * sh) for v in Image.new('RGB', (1, 1), base).getpixel((0, 0)))
            d.rectangle((x + 4, r * h + 4, x + 252, r * h + h - 4), fill=c)
        d.line([(0, r * h), (size, r * h)], fill=(40, 40, 46), width=6)
        for x in range(-128 + (r % 2) * 128, size, 256): d.line([(x, r * h), (x, r * h + h)], fill=(40, 40, 46), width=6)
    im.save(p); return p

# ---------------- primitivas ----------------
def _fin(o, m, parent=None, smooth=True):
    if m: o.data.materials.append(m)
    if smooth and hasattr(o.data, 'polygons'):
        for p in o.data.polygons: p.use_smooth = True
    if parent: o.parent = parent
    return o

def box(size, loc, m, parent=None, bevel=.02, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 2
    o = _fin(o, m, parent, smooth=False)
    return o

def cyl(r, depth, loc, m, parent=None, rot=(0, 0, 0), verts=32, r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object
    return _fin(o, m, parent)

def sph(r, loc, m, parent=None, scale=(1, 1, 1), seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2); o = bpy.context.object; o.scale = scale
    return _fin(o, m, parent)

def torus(R, r, loc, m, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=48, minor_segments=12); o = bpy.context.object
    return _fin(o, m, parent)

def empty(loc=(0, 0, 0), parent=None, rot=(0, 0, 0)):
    o = bpy.data.objects.new('e', None); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    if parent: o.parent = parent
    return o

def no_line(o):
    """Excluir de Freestyle (p. ej. extremidades negras finas)."""
    o.data.use_freestyle_mark = False if hasattr(o.data, 'use_freestyle_mark') else None

# ---------------- cara pintada ----------------
def face_png(name, mood='neutral', mustache=None, look=0, talk=0, freckles=False, sweat=False, mask=None):
    S = 1024; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = (22, 20, 18, 255)
    cx = S / 2 + look * 40; ey = S * .47
    for sx in (-1, 1):
        x = cx + sx * 120
        if mood in ('happy', 'laugh'):
            d.arc((x - 40, ey - 30, x + 40, ey + 30), 200, 340, fill=k, width=16)
        else:
            d.ellipse((x - 26, ey - 38, x + 26, ey + 38), fill=k)
            d.ellipse((x - 14, ey - 26, x - 2, ey - 14), fill=(255, 255, 255, 255))
            lid = {'smug': .5, 'tired': .6, 'angry': .15, 'worried': .25}.get(mood, .12)
            ly = ey - 40 + 80 * lid
            d.rectangle((x - 40, ey - 60, x + 40, ly), fill=(0, 0, 0, 0))
            tilt = {'angry': sx * 14, 'worried': -sx * 12}.get(mood, 0)
            d.line([(x - 40, ly - tilt), (x + 40, ly + tilt)], fill=k, width=14)
        by = ey - 95
        if mood == 'angry': d.line([(x - sx * 48, by - 18), (x + sx * 38, by + 16)], fill=k, width=16)
        elif mood == 'worried': d.line([(x - sx * 44, by + 12), (x + sx * 36, by - 16)], fill=k, width=16)
        elif mood == 'smug' and sx > 0: d.arc((x - 44, by - 30, x + 44, by + 20), 200, 340, fill=k, width=14)
        else: d.line([(x - 34, by), (x + 34, by - 4 * sx)], fill=k, width=14)
    my = S * .66
    if talk or mood in ('yell', 'laugh'):
        w, h = (90, 80) if mood == 'yell' else (60, 50)
        d.ellipse((cx - w, my - h * .4, cx + w, my + h), fill=(70, 18, 16, 255), outline=k, width=12)
        d.ellipse((cx - w * .55, my + h * .3, cx + w * .55, my + h * .95), fill=(220, 80, 75, 255))
    elif mood == 'smug': d.arc((cx - 60, my - 70, cx + 60, my + 20), 30, 150, fill=k, width=14)
    elif mood == 'happy': d.arc((cx - 70, my - 80, cx + 70, my + 40), 20, 160, fill=k, width=14)
    elif mood in ('worried', 'angry'): d.arc((cx - 50, my, cx + 50, my + 70), 200, 340, fill=k, width=14)
    else: d.line([(cx - 34, my + 8), (cx + 34, my + 8)], fill=k, width=14)
    if mustache:
        mc = Image.new('RGB', (1, 1), mustache).getpixel((0, 0)) + (255,); yy = my - 40
        for sx in (-1, 1):
            d.chord((cx + (sx < 0) * -150, yy - 40, cx + (sx > 0) * 150, yy + 50), 180, 360, fill=mc, outline=k, width=10)
    if freckles:
        for sx in (-1, 1):
            for dx, dy in ((0, 0), (24, 14), (-22, 16)): d.ellipse((cx + sx * 140 + dx - 7, ey + 90 + dy - 7, cx + sx * 140 + dx + 7, ey + 90 + dy + 7), fill=(210, 150, 110, 255))
    if sweat:
        x, y = cx + 250, ey - 160
        d.polygon([(x, y - 60), (x + 38, y + 10), (x - 38, y + 10)], fill=(120, 200, 240, 255), outline=k)
        d.ellipse((x - 38, y - 20, x + 38, y + 50), fill=(120, 200, 240, 255), outline=k, width=8)
    if mask:
        mc = Image.new('RGB', (1, 1), mask).getpixel((0, 0)) + (255,)
        d.polygon([(cx - 300, S * .58), (cx + 300, S * .58), (cx, S * .86)], fill=mc, outline=k)
        d.line([(cx - 300, S * .58), (cx + 300, S * .58)], fill=k, width=10)
    p = f'{TEX}/face_{name}.png'; im.save(p); return p

def proj_mat(name, png, base, k=.95, rough=.6):
    return head_mat(name, png, base, k, rough)

def costume_png(name, kind, body, vest=None, buttons=None, stripe=None):
    S = 512; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = (22, 20, 18, 255)
    if vest:
        vc = Image.new('RGB', (1, 1), vest).getpixel((0, 0)) + (255,)
        d.polygon([(0, 0), (215, 0), (240, 330), (0, 512)], fill=vc, outline=k); d.polygon([(512, 0), (297, 0), (272, 330), (512, 512)], fill=vc, outline=k)
        d.line([(215, 0), (240, 330), (0, 512)], fill=k, width=8); d.line([(297, 0), (272, 330), (512, 512)], fill=k, width=8)
    if stripe:
        sc = Image.new('RGB', (1, 1), stripe).getpixel((0, 0)) + (255,)
        for y in range(30, S, 80): d.rectangle((0, y, S, y + 30), fill=sc)
    if kind == 'apron':
        d.rounded_rectangle((140, 170, 372, 512), 30, fill=(255, 255, 255, 255), outline=k, width=8); d.rounded_rectangle((200, 330, 312, 420), 10, outline=k, width=6)
        d.line([(150, 180), (110, 0)], fill=k, width=8); d.line([(362, 180), (402, 0)], fill=k, width=8)
    if buttons:
        bc = Image.new('RGB', (1, 1), buttons).getpixel((0, 0)) + (255,)
        for y in (150, 240, 330):
            for x in ((256,) if vest else (220, 292)): d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=bc, outline=k, width=4)
    p = f'{TEX}/body_{name}.png'; im.save(p); return p

def head_mat(name, face_path, skin='#ffffff', k=.62, rough=.55):
    """Cabeza blanca + cara proyectada de frente (eje -Y del objeto)."""
    m = bpy.data.materials.new('head_' + name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = .15
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    u = nt.nodes.new('ShaderNodeMath'); u.operation = 'MULTIPLY_ADD'; u.inputs[1].default_value = k; u.inputs[2].default_value = .5; nt.links.new(sep.outputs[0], u.inputs[0])
    v = nt.nodes.new('ShaderNodeMath'); v.operation = 'MULTIPLY_ADD'; v.inputs[1].default_value = k; v.inputs[2].default_value = .5; nt.links.new(sep.outputs[2], v.inputs[0])
    cmb = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(u.outputs[0], cmb.inputs[0]); nt.links.new(v.outputs[0], cmb.inputs[1])
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(face_path); im.extension = 'CLIP'; nt.links.new(cmb.outputs[0], im.inputs['Vector'])
    front = nt.nodes.new('ShaderNodeMath'); front.operation = 'LESS_THAN'; front.inputs[1].default_value = 0; nt.links.new(sep.outputs[1], front.inputs[0])
    a = nt.nodes.new('ShaderNodeMath'); a.operation = 'MULTIPLY'; nt.links.new(im.outputs['Alpha'], a.inputs[0]); nt.links.new(front.outputs[0], a.inputs[1])
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.inputs['A'].default_value = (*srgb(skin), 1)
    nt.links.new(a.outputs[0], mix.inputs['Factor']); nt.links.new(im.outputs['Color'], mix.inputs['B']); nt.links.new(mix.outputs['Result'], b.inputs['Base Color'])
    return m

# ---------------- personaje ----------------
BLK = None
def chibi(name, loc=(0, 0, 0), rot=0, body='#2f6fd6', mood='neutral', hat=None, hat_color='#2f5bd0', mustache=None, talk=0, look=0,
          scarf=None, vest=None, apron=False, buttons=None, stripe=None, mask=None, freckles=False, sweat=False, arms=('down', 'down'), scale=1.0):
    global BLK
    BLK = BLK or mat('#161412', .6)
    root = empty(loc, rot=(0, 0, rot)); root.scale = (scale,) * 3
    bm = mat(body, .7)
    # piernas y pies
    for sx in (-1, 1):
        cyl(.026, .74, (sx * .13, 0, .37 + .02), BLK, root, verts=12)
        sph(.075, (sx * .15, -.05, .04), BLK, root, scale=(1, 1.5, .55), seg=16)
    # cuerpo frijol
    cp = costume_png(name, 'apron' if apron else 'plain', body, vest, buttons, stripe)
    b = sph(.37, (0, 0, 1.12), proj_mat('b_' + name, cp, body, 1.3, .7), root, scale=(1, .84, 1.3))
    if scarf:
        torus(.27, .08, (0, 0, 1.52), mat(scarf, .8), root)
        box((.12, .06, .3), (.12, -.3, 1.38), mat(scarf, .8), root, rot=(0, .2, 0))
    # brazos
    hands = []
    for i, sx in enumerate((-1, 1)):
        sh = empty((sx * .34, 0, 1.38), root)
        pose = arms[i]
        ang = {'down': (0, sx * .15), 'hips': (0, sx * .9), 'up': (0, sx * 2.6), 'point': (-1.4, sx * .2), 'grab': (-1.1, sx * .5), 'hold': (-.9, sx * .25)}[pose]
        sh.rotation_euler = (ang[0], ang[1], 0)
        cyl(.021, .72, (0, 0, -.36), BLK, sh, verts=10)
        sph(.05, (0, 0, -.73), BLK, sh, seg=12)
        hands.append(sh)
    # cabeza
    hd = sph(.5, (0, 0, 2.0), head_mat(name, face_png(name, mood, mustache, look, talk, freckles, sweat, mask)), root, seg=48)
    hd.scale = (1, .95, .96)
    if hat == 'cap':
        hm = mat(hat_color, .7)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.53, location=(0, 0, 2.0), segments=40, ring_count=20); c = bpy.context.object
        bmesh_cut(c, .2); _fin(c, hm, root); c.scale = (1, 1, 1.12)
        torus(.47, .045, (0, 0, 2.2), hm, root)
        bl = cyl(.27, .035, (0, -.42, 2.2), hm, root, rot=(.1, 0, 0)); bl.scale = (1.05, .75, 1)
    elif hat == 'helmet':
        hm = mat(hat_color, .35, metal=.6)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.54, location=(0, 0, 2.0), segments=40, ring_count=20); c = bpy.context.object
        bmesh_cut(c, .2); _fin(c, hm, root); c.scale = (1, 1, 1.15)
        torus(.49, .05, (0, 0, 2.2), hm, root)
        for i in range(5): sph(.11, (0, .1 - i * .11, 2.62 + math.sin(i / 4 * PI) * .12), mat('#d63a2f', .7), root, scale=(.7, 1, 1), seg=16)
    elif hat == 'bandana':
        hm = mat(hat_color, .8)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.52, location=(0, 0, 2.0), segments=40, ring_count=20); c = bpy.context.object
        bmesh_cut(c, .22); _fin(c, hm, root); c.scale = (1, 1, 1.08)
        sph(.1, (.18, .42, 2.3), hm, root, seg=12)
    elif hat == 'cowboy':
        hm = mat(hat_color, .8)
        b = cyl(.78, .05, (0, 0, 2.3), hm, root, verts=48); b.scale = (1, .88, 1)
        cr = cyl(.36, .5, (0, 0, 2.55), hm, root, verts=32, r2=.3); cr.scale = (1, .85, 1)
        cyl(.37, .08, (0, 0, 2.36), mat('#2a1d17', .8), root, verts=32).scale = (1, .86, 1)
    elif hat == 'chef':
        cyl(.42, .45, (0, 0, 2.62), mat('#fafafa', .8), root)
        for i in range(7):
            a = i / 7 * 2 * PI; sph(.26, (math.cos(a) * .24, math.sin(a) * .24, 2.95), mat('#ffffff', .8), root, seg=24)
        sph(.3, (0, 0, 3.02), mat('#ffffff', .8), root, seg=24)
    elif hat == 'bowler':
        hm = mat(hat_color, .5)
        cyl(.62, .04, (0, 0, 2.38), hm, root)
        c = sph(.42, (0, 0, 2.4), hm, root, scale=(1, 1, .9)); bmesh_cut(c, 0)
    return root, hands

def bmesh_cut(o, zmin):
    """Elimina la parte de abajo de una esfera (deja casquete por encima de zmin local)."""
    import bmesh
    me = o.data; bm = bmesh.new(); bm.from_mesh(me)
    for v in [v for v in bm.verts if v.co.z < zmin]: bm.verts.remove(v)
    bm.to_mesh(me); bm.free()

def camera(loc, target, lens=32, fstop=2.8, focus=None):
    s = bpy.context.scene
    c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); s.collection.objects.link(c); s.camera = c
    c.location = loc; c.data.lens = lens; c.data.sensor_width = 36
    d = Vector(target) - Vector(loc); c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    c.data.dof.use_dof = True; c.data.dof.aperture_fstop = fstop; c.data.dof.focus_distance = focus or d.length
    return c

def light(kind, loc, energy, color='#ffffff', rot=(0, 0, 0), size=1):
    l = bpy.data.lights.new('l', kind); l.energy = energy; l.color = srgb(color)
    if kind == 'AREA': l.size = size
    if kind in ('POINT', 'SPOT'): l.shadow_soft_size = size
    o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    return o

def render(path):
    s = bpy.context.scene; s.render.filepath = path; bpy.ops.render.render(write_still=True)

ASSETS = os.path.join(os.path.dirname(__file__), 'assets')
def asset(name, loc=(0, 0, 0), scale=1.0, rot=(0, 0, 0), sat=1.25, rough=.8, flat=None):
    """Importa un modelo de Poly Haven (gltf) y lo vuelve más 'caricatura': menos brillo, más saturación."""
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f'{ASSETS}/{name}/{name}.gltf')
    new = [o for o in bpy.data.objects if o not in before]
    root = empty(loc, rot=rot); root.scale = (scale,) * 3
    for o in new:
        if o.parent is None: o.parent = root
        if o.type == 'MESH':
            for m in o.data.materials:
                if not m or not m.use_nodes or m.get('toon'): continue
                m['toon'] = 1; nt = m.node_tree; b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
                if not b: continue
                if flat:
                    for l in list(nt.links):
                        if l.to_socket == b.inputs['Base Color']: nt.links.remove(l)
                    b.inputs['Base Color'].default_value = (*srgb(flat), 1)
                b.inputs['Roughness'].default_value = rough
                for l in list(nt.links):
                    if l.to_socket == b.inputs['Roughness'] or l.to_socket == b.inputs['Normal']: nt.links.remove(l)
                b.inputs['Specular IOR Level'].default_value = .2
                src = next((l.from_socket for l in nt.links if l.to_socket == b.inputs['Base Color']), None)
                if src:
                    hs = nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = sat; hs.inputs['Value'].default_value = 1.08
                    nt.links.new(src, hs.inputs['Color']); nt.links.new(hs.outputs['Color'], b.inputs['Base Color'])
    return root
