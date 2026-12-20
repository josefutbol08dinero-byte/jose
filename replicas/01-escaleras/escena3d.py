"""Réplica 'Escaleras' en 3D real (Blender / Cycles).

Uso:  python3 escena3d.py <frame_ini> <frame_fin> <carpeta_salida> [paso] [muestras]
Escribe <carpeta>/f_0000.png ... y <carpeta>/f_0000.json (posiciones en pantalla para los textos).
La lógica de tiempos y poses se reutiliza de render2d.py / timeline.py.
"""
import json
import math
import os
import sys

import bpy
import bmesh
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render2d as R  # noqa: E402
from timeline import FPS, N_STEPS, SPOT, OBS_RED  # noqa: E402

S = 0.005                      # metros por "px" del sistema 2D original
D, HH = R.D * S, R.HH * S       # huella 0.28 m, contrahuella 0.25 m
WS, GAP = 1.15, 0.55
XS = [s * (WS + GAP) for s in range(3)]   # 0 Obsesión (atrás), 1 Disciplina, 2 Motivación (delante)
RES = (1080, 1920)
CAM_DIR = Vector((0.78, -0.50, 0.40)).normalized()


def top(i):
    return (min(i, N_STEPS) + 1) * HH


# ------------------------------------------------------------------ escena base
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
col = sc.collection


def link(ob):
    col.objects.link(ob)
    return ob


def mesh_obj(name, bm):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    return link(bpy.data.objects.new(name, me))


def add_box(bm, x0, x1, y0, y1, z0, z1):
    vs = [bm.verts.new((x, y, z)) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
    idx = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    for f in idx:
        bm.faces.new([vs[i] for i in f])


def node_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    return m, nt, out


def principled(name, color, rough=0.5, **kw):
    m, nt, out = node_mat(name)
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    for k, v in kw.items():
        b.inputs[k].default_value = v
    nt.links.new(b.outputs[0], out.inputs[0])
    return m, nt, b


# --- hormigón cálido con variación y relieve
def concrete_mat():
    m, nt, b = principled("hormigon", (0.5, 0.47, 0.43), 0.82)
    L = nt.links.new
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n1 = nt.nodes.new("ShaderNodeTexNoise")
    n1.inputs["Scale"].default_value = 2.2
    n1.inputs["Detail"].default_value = 6
    n2 = nt.nodes.new("ShaderNodeTexNoise")
    n2.inputs["Scale"].default_value = 38
    n2.inputs["Detail"].default_value = 8
    L(tc.outputs["Object"], n1.inputs["Vector"])
    L(tc.outputs["Object"], n2.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.3
    ramp.color_ramp.elements[0].color = (0.30, 0.285, 0.265, 1)
    ramp.color_ramp.elements[1].position = 0.75
    ramp.color_ramp.elements[1].color = (0.58, 0.55, 0.50, 1)
    mix = nt.nodes.new("ShaderNodeMath")
    mix.operation = "MULTIPLY_ADD"
    L(n2.outputs["Fac"], mix.inputs[0])
    mix.inputs[1].default_value = 0.35
    L(n1.outputs["Fac"], mix.inputs[2])
    L(mix.outputs[0], ramp.inputs["Fac"])
    L(ramp.outputs["Color"], b.inputs["Base Color"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.18
    bump.inputs["Distance"].default_value = 0.01
    L(n2.outputs["Fac"], bump.inputs["Height"])
    L(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def carpet_mat():
    m, nt, b = principled("alfombra", (0.05, 0.065, 0.12), 1.0)
    L = nt.links.new
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 260
    n.inputs["Detail"].default_value = 4
    n2 = nt.nodes.new("ShaderNodeTexNoise")
    n2.inputs["Scale"].default_value = 1.5
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (0.030, 0.040, 0.080, 1)
    ramp.color_ramp.elements[1].color = (0.075, 0.095, 0.16, 1)
    L(n2.outputs["Fac"], ramp.inputs["Fac"])
    L(ramp.outputs["Color"], b.inputs["Base Color"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.45
    L(n.outputs["Fac"], bump.inputs["Height"])
    L(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def curtain_mat():
    m, nt, b = principled("telon", (0.035, 0.034, 0.036), 0.9)
    b.inputs["Sheen Weight"].default_value = 0.6
    b.inputs["Sheen Tint"].default_value = (0.5, 0.5, 0.55, 1)
    return m


def emit_mat(name, color, strength, use_obj_alpha=True, diffuser=None):
    """Emisión; la intensidad se multiplica por el alfa de object.color (para encender/apagar)."""
    m, nt, out = node_mat(name)
    L = nt.links.new
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*color, 1)
    if use_obj_alpha:
        oi = nt.nodes.new("ShaderNodeObjectInfo")
        mul = nt.nodes.new("ShaderNodeMath")
        mul.operation = "MULTIPLY"
        L(oi.outputs["Alpha"], mul.inputs[0])
        mul.inputs[1].default_value = strength
        L(mul.outputs[0], e.inputs["Strength"])
    else:
        e.inputs["Strength"].default_value = strength
    if diffuser:
        df = nt.nodes.new("ShaderNodeBsdfDiffuse")
        df.inputs["Color"].default_value = (*diffuser, 1)
        ad = nt.nodes.new("ShaderNodeAddShader")
        L(df.outputs[0], ad.inputs[0])
        L(e.outputs[0], ad.inputs[1])
        L(ad.outputs[0], out.inputs[0])
    else:
        L(e.outputs[0], out.inputs[0])
    return m


def body_mat(name, blood=False):
    m, nt, b = principled(name, (0.86, 0.86, 0.88), 0.42)
    b.inputs["Coat Weight"].default_value = 0.25
    b.inputs["Subsurface Weight"].default_value = 0.05
    if not blood:
        return m, None
    L = nt.links.new
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 9
    n.inputs["Detail"].default_value = 5
    L(tc.outputs["Object"], n.inputs["Vector"])
    dmg = nt.nodes.new("ShaderNodeValue")
    dmg.name = "DMG"
    dmg.outputs[0].default_value = 0.0
    thr = nt.nodes.new("ShaderNodeMath")
    thr.operation = "MULTIPLY_ADD"          # 0.72 - 0.3*dmg
    L(dmg.outputs[0], thr.inputs[0])
    thr.inputs[1].default_value = -0.17
    thr.inputs[2].default_value = 0.74
    sub = nt.nodes.new("ShaderNodeMath")
    sub.operation = "SUBTRACT"
    L(n.outputs["Fac"], sub.inputs[0])
    L(thr.outputs[0], sub.inputs[1])
    k = nt.nodes.new("ShaderNodeMath")
    k.operation = "MULTIPLY"
    k.use_clamp = True
    L(sub.outputs[0], k.inputs[0])
    k.inputs[1].default_value = 25
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs[6].default_value = (0.86, 0.86, 0.88, 1)
    mix.inputs[7].default_value = (0.45, 0.012, 0.02, 1)
    L(k.outputs[0], mix.inputs[0])
    L(mix.outputs[2], b.inputs["Base Color"])
    rr = nt.nodes.new("ShaderNodeMapRange")
    L(k.outputs[0], rr.inputs[0])
    rr.inputs[3].default_value = 0.42
    rr.inputs[4].default_value = 0.15
    L(rr.outputs[0], b.inputs["Roughness"])
    return m, dmg


M_CON = concrete_mat()
M_CARPET = carpet_mat()
M_CURT = curtain_mat()
M_LED = emit_mat("led", (1.0, 0.74, 0.45), 14.0, diffuser=(0.32, 0.31, 0.29))
M_NUM = emit_mat("numeros", (1.0, 0.97, 0.92), 1.6, use_obj_alpha=False)
M_BLOOD, _, _b = principled("sangre", (0.30, 0.008, 0.012), 0.55, **{"Specular IOR Level": 0.25})
M_BLACK, _, _ = principled("negro", (0.01, 0.01, 0.01), 0.3)
M_DARK, _, _ = principled("foco", (0.03, 0.03, 0.032), 0.35, **{"Metallic": 0.6})

# ------------------------------------------------------------------ escaleras
for s in range(3):
    bm = bmesh.new()
    x0, x1 = XS[s], XS[s] + WS
    for i in range(N_STEPS + 1):
        y0 = i * D
        y1 = (i + 1) * D if i < N_STEPS else (i + 4) * D
        add_box(bm, x0, x1, y0, y1, 0.0, top(i))
    ob = mesh_obj(f"escalera{s}", bm)
    ob.data.materials.append(M_CON)
    bv = ob.modifiers.new("bisel", "BEVEL")
    bv.width = 0.003
    bv.segments = 2
    bv.limit_method = "ANGLE"

# tiras LED (una por escalón, en la base de cada contrahuella) + luz de área
LEDS = []
for s in range(3):
    row = []
    x0, x1 = XS[s], XS[s] + WS
    for i in range(N_STEPS + 1):
        z0 = top(i - 1) if i > 0 else 0.0
        bm = bmesh.new()
        add_box(bm, x0 + 0.04, x1 - 0.04, i * D - 0.012, i * D + 0.002, z0 + 0.004, z0 + 0.022)
        strip = mesh_obj(f"led{s}_{i}", bm)
        strip.data.materials.append(M_LED)
        strip.visible_shadow = False
        strip.color = (1, 1, 1, 0)
        ld = bpy.data.lights.new(f"ledL{s}_{i}", "AREA")
        ld.shape = "RECTANGLE"
        ld.size = WS - 0.1
        ld.size_y = 0.03
        ld.color = (1.0, 0.70, 0.42)
        ld.energy = 0
        lo = link(bpy.data.objects.new(f"ledL{s}_{i}", ld))
        lo.location = (x0 + WS / 2, i * D - 0.03, z0 + 0.05)
        # apunta hacia delante (-Y) y un poco hacia abajo: ilumina la huella de abajo
        lo.rotation_euler = (math.radians(-62), 0, 0)
        row.append((strip, lo))
    LEDS.append(row)

# números en el costado derecho de la escalera de Motivación
fnt = bpy.data.fonts.load("/usr/share/fonts/opentype/inter/Inter-Bold.otf")
for i in range(N_STEPS):
    cu = bpy.data.curves.new(f"num{i}", "FONT")
    cu.body = str(i + 1)
    cu.font = fnt
    cu.size = 0.11
    cu.align_x = "CENTER"
    cu.align_y = "TOP"
    ob = link(bpy.data.objects.new(f"num{i}", cu))
    ob.data.materials.append(M_NUM)
    ob.location = (XS[2] + WS + 0.004, (i + 0.5) * D, top(i) - 0.05)
    ob.rotation_euler = (math.radians(90), 0, math.radians(90))

# suelo y telón
bm = bmesh.new()
bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=30)
floor = mesh_obj("suelo", bm)
floor.location = (2, 4, 0)
floor.data.materials.append(M_CARPET)

bm = bmesh.new()
NU, NV = 600, 2
WIDTH, HEIGHT = 34.0, 16.0
grid = []
for j in range(NV + 1):
    rowv = []
    for i in range(NU + 1):
        u = (i / NU - 0.5) * WIDTH
        v = j / NV * HEIGHT
        d = 0.16 * math.sin(u * 4.1) + 0.07 * math.sin(u * 9.3 + 1.3) + 0.05 * math.sin(u * 1.7)
        rowv.append(bm.verts.new((u, d, v)))
    grid.append(rowv)
for j in range(NV):
    for i in range(NU):
        bm.faces.new((grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]))
curt = mesh_obj("telon", bm)
for p in curt.data.polygons:
    p.use_smooth = True
curt.data.materials.append(M_CURT)
fwd = Vector((-CAM_DIR.x, -CAM_DIR.y, 0)).normalized()
curt.location = Vector((1.6, 3.2, 0)) + fwd * 8.2
curt.rotation_euler = (0, 0, math.atan2(fwd.y, fwd.x) - math.pi / 2)

# ------------------------------------------------------------------ sangre y pedazos (Obsesión)
BLOOD_ITEMS = []   # (objeto, escalón)
for i in range(2, N_STEPS):
    dens = R.clamp((i - 2) / 10)
    x0 = XS[0]
    for j in range(1 + int(dens * 3)):
        bm = bmesh.new()
        r = (8 + 10 * dens * R.rnd(i, j + 7)) * S * 1.5
        g = bmesh.ops.create_circle(bm, cap_ends=True, cap_tris=True, radius=r, segments=32)
        ph1, ph2 = R.rnd(i, j + 13) * 6, R.rnd(i, j + 17) * 6
        for v in g["verts"]:
            if v.co.length < 1e-6:
                continue
            ang = math.atan2(v.co.y, v.co.x)
            w = 1 + 0.22 * math.sin(ang * 3 + ph1) + 0.12 * math.sin(ang * 7 + ph2)
            v.co.x *= w * 1.3
            v.co.y = max(-0.1, min(0.1, v.co.y * w * 0.85))
        bm.normal_update()
        for fc in bm.faces:
            if fc.normal.z < 0:
                fc.normal_flip()
        ob = mesh_obj(f"sangre{i}_{j}", bm)
        ob.data.materials.append(M_BLOOD)
        ob.visible_shadow = False
        nb = 1 + int(dens * 3)
        ob.location = (x0 + 0.17 + (j + 0.2 + 0.6 * R.rnd(i, j)) / nb * (WS - 0.34), i * D + D / 2 + (R.rnd(i, j + 5) - 0.5) * 0.06, top(i) + 0.0015 + 0.0015 * j)
        ob.rotation_euler = (0, 0, (R.rnd(i, j + 11) - 0.5) * 0.5)
        BLOOD_ITEMS.append((ob, i))
    if dens > 0.2:
        for j in range(int(dens * 3)):
            xx = x0 + 0.12 + R.rnd(i, j + 20) * (WS - 0.25)
            ln = (15 + 40 * R.rnd(i, j + 30) * dens) * S
            bm = bmesh.new()
            add_box(bm, xx - 0.009, xx + 0.009, i * D - 0.004, i * D + 0.001, top(i) - ln, top(i))
            ob = mesh_obj(f"gota{i}_{j}", bm)
            ob.data.materials.append(M_BLOOD)
            BLOOD_ITEMS.append((ob, i))

M_PIECE, _ = body_mat("pedazo")
PIECES = []
for n, (tp, kp) in enumerate(R.PIECES):
    i = int(kp)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=0.045)
    for v in bm.verts:
        if v.co.z > 0:
            v.co.z += 0.12
    ob = mesh_obj(f"pedazo{n}", bm)
    for p in ob.data.polygons:
        p.use_smooth = True
    ob.data.materials.append(M_PIECE)
    ob.location = (XS[0] + 0.3 + 0.35 * R.rnd(int(tp * 10)), (kp - i) * D + i * D + 0.05, top(i) + 0.045)
    ob.rotation_euler = (math.radians(90), 0, R.rnd(n, 4) * 3)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=8, radius=0.043)
    cap = mesh_obj(f"pedazoCap{n}", bm)
    cap.data.materials.append(M_BLOOD)
    cap.parent = ob
    cap.location = (0, 0, 0.12)
    cap.scale = (1, 1, 0.45)
    PIECES.append((ob, cap, tp, i))


# ------------------------------------------------------------------ personajes
def capsule_parts():
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=False, segments=24, radius1=1, radius2=1, depth=1)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, 0.5))
    return bm


def sphere_bm(r=1.0, seg=28):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    return bm


def smooth(ob):
    for p in ob.data.polygons:
        p.use_smooth = True
    return ob


R_LIMB, R_TORSO, R_HEADM = 0.05, 0.10, 0.145
SEGS = [("hip", "neck", R_TORSO), ("hip", "k1", R_LIMB), ("k1", "f1", R_LIMB), ("hip", "k2", R_LIMB), ("k2", "f2", R_LIMB),
        ("sh", "e1", R_LIMB * 0.92), ("e1", "h1", R_LIMB * 0.92), ("sh", "e2", R_LIMB * 0.92), ("e2", "h2", R_LIMB * 0.92)]
JOINTS = [("hip", R_TORSO), ("neck", R_TORSO), ("k1", R_LIMB), ("f1", R_LIMB * 1.15), ("k2", R_LIMB), ("f2", R_LIMB * 1.15),
          ("e1", R_LIMB * 0.92), ("h1", R_LIMB * 1.1), ("e2", R_LIMB * 0.92), ("h2", R_LIMB * 1.1)]
LAT = {"hip": 0, "neck": 0, "head": 0, "sh": 0, "k1": -0.06, "f1": -0.06, "k2": 0.06, "f2": 0.06,
       "e1": -0.13, "h1": -0.14, "e2": 0.13, "h2": 0.14}
SHO_LAT = 0.10

CHARS = []
for s, nm in enumerate(["obs", "dis", "mot"]):
    mat, dmg = body_mat(f"cuerpo_{nm}", blood=(s == 0))
    parts = {"seg": [], "joint": {}, "dmg": dmg}
    for a, b, r in SEGS:
        ob = smooth(mesh_obj(f"{nm}_{a}_{b}", capsule_parts()))
        ob.data.materials.append(mat)
        parts["seg"].append((ob, a, b, r))
    for j, r in JOINTS:
        ob = smooth(mesh_obj(f"{nm}_j_{j}", sphere_bm(r, 20)))
        ob.data.materials.append(mat)
        parts["joint"][j] = ob
    for side in (-1, 1):
        ob = smooth(mesh_obj(f"{nm}_sho{side}", sphere_bm(R_LIMB * 0.95, 20)))
        ob.data.materials.append(mat)
        parts[f"sho{side}"] = ob
    head = smooth(mesh_obj(f"{nm}_head", sphere_bm(R_HEADM, 40)))
    head.data.materials.append(mat)
    parts["head"] = head
    for e in ("eyeL", "eyeR", "mouth"):
        ob = smooth(mesh_obj(f"{nm}_{e}", sphere_bm(1.0, 16)))
        ob.data.materials.append(M_BLACK)
        parts[e] = ob
    for c in ("capA", "capL"):          # muñones rojos
        ob = smooth(mesh_obj(f"{nm}_{c}", sphere_bm(R_LIMB * 1.05, 16)))
        ob.data.materials.append(M_BLOOD)
        ob.hide_render = True
        parts[c] = ob
    CHARS.append(parts)


def to3(base, p2):
    """punto 2D del esqueleto (x adelante, y abajo, en px) -> mundo."""
    return Vector((base.x, base.y + p2[0] * S, base.z - p2[1] * S))


def place_seg(ob, a, b, r):
    d = b - a
    ln = max(d.length, 1e-4)
    ob.location = a
    ob.rotation_mode = "QUATERNION"
    ob.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    ob.scale = (r, r, ln)


FACES = {  # (escala ojo izq, escala ojo der, alto ojo, boca)
    "calm": (1.0, 1.0, 1.0, 0), "happy": (1.0, 1.0, 0.8, 0), "crazy": (1.45, 0.8, 1.0, 0),
    "hurt": (1.0, 1.0, 0.45, 0), "broken": (0.9, 0.9, 0.25, 0.6), "shock": (1.35, 1.35, 1.25, 1.0),
    "panic": (1.3, 1.3, 1.2, 0.8), "sleep": (1.0, 1.0, 0.18, 0), "tired": (1.0, 1.0, 0.45, 0),
    "exhausted": (1.0, 1.0, 0.35, 0.7),
}


def pose_char(s, t):
    k, pose, face, ex = R.state(s, t)
    sk = R.skeleton(pose, 0.0, 0.0)
    base = Vector((XS[s] + WS / 2, (k + 0.5) * D, R.feet_z(k) * S))
    P = {n: to3(base, sk[n]) for n in LAT}
    for n, lat in LAT.items():
        P[n].x += lat
    ch = CHARS[s]
    missing = set()
    if ex.get("no_farm2"):
        missing.add(("e2", "h2"))
    if ex.get("no_shin2"):
        missing.add(("k2", "f2"))
    for ob, a, b, r in ch["seg"]:
        pa, pb = P[a].copy(), P[b].copy()
        if a == "sh":
            pa.x += SHO_LAT * (1 if b == "e2" else -1)
        place_seg(ob, pa, pb, r)
        ob.hide_render = (a, b) in missing
    for j, ob in ch["joint"].items():
        ob.location = P[j]
        ob.hide_render = (j == "h2" and ("e2", "h2") in missing) or (j == "f2" and ("k2", "f2") in missing)
    for side in (-1, 1):
        q = P["sh"].copy()
        q.x += SHO_LAT * side
        ch[f"sho{side}"].location = q
    ch["capA"].hide_render = ("e2", "h2") not in missing
    ch["capA"].location = P["e2"]
    ch["capL"].hide_render = ("k2", "f2") not in missing
    ch["capL"].location = P["k2"]
    # cabeza y cara
    th = sk["theta"]
    hc = P["head"]
    ch["head"].location = hc
    fw = Vector((0, math.cos(th), -math.sin(th)))
    up = Vector((0, math.sin(th), math.cos(th)))
    el, er, eh, mo = FACES.get(face, FACES["calm"])
    for e, lat, sc_ in (("eyeL", -0.055, el), ("eyeR", 0.055, er)):
        ob = ch[e]
        ob.location = hc + fw * 0.118 + up * 0.03 + Vector((lat + 0.035, 0, 0))
        ob.rotation_euler = (-th, 0, 0)
        r = 0.03 * sc_
        ob.scale = (r, r * 0.7, r * eh * 1.15)
    m = ch["mouth"]
    m.hide_render = mo == 0
    m.location = hc + fw * 0.118 - up * 0.045 + Vector((0.02, 0, 0))
    m.rotation_euler = (-th, 0, 0)
    m.scale = (0.022 * mo, 0.012, 0.03 * mo)
    if ch["dmg"] is not None:
        ch["dmg"].outputs[0].default_value = ex.get("damage", 0.0)
    head_top = hc + up * (R_HEADM + 0.02)
    return head_top, ex, face


# ------------------------------------------------------------------ luces
world = bpy.data.worlds.new("mundo")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.004, 0.005, 0.009, 1)
sc.world = world


def area(name, loc, target, size, energy, color):
    ld = bpy.data.lights.new(name, "AREA")
    ld.size = size
    ld.energy = energy
    ld.color = color
    ob = link(bpy.data.objects.new(name, ld))
    ob.location = loc
    ob.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return ob


FILL = area("relleno", (10, -9, 9), (1.6, 3, 0), 8, 300, (0.62, 0.72, 1.0))
KEY = area("clave", (6, -2, 11), (1.6, 3.5, 2), 5, 300, (1.0, 0.82, 0.62))
RIM = area("contra", (-6, 9, 8), (1.6, 3, 2), 6, 250, (0.55, 0.62, 0.9))
CURTL = area("telonL", (3, -1, 12), (-5, 8, 4), 6, 900, (0.8, 0.8, 0.85))

spot_d = bpy.data.lights.new("foco", "SPOT")
spot_d.spot_size = math.radians(24)
spot_d.spot_blend = 0.35
spot_d.color = (1.0, 0.90, 0.75)
spot_d.energy = 0
spot_d.shadow_soft_size = 0.05
SPOTL = link(bpy.data.objects.new("foco", spot_d))

# cono volumétrico falso (emisión aditiva + transparencia) y aparato
m, nt, out = node_mat("cono")
L = nt.links.new
tr = nt.nodes.new("ShaderNodeBsdfTransparent")
em = nt.nodes.new("ShaderNodeEmission")
em.inputs["Color"].default_value = (1.0, 0.93, 0.8, 1)
lw = nt.nodes.new("ShaderNodeLayerWeight")
lw.inputs["Blend"].default_value = 0.5
inv = nt.nodes.new("ShaderNodeMath")
inv.operation = "SUBTRACT"
inv.inputs[0].default_value = 1.0
L(lw.outputs["Facing"], inv.inputs[1])
pw = nt.nodes.new("ShaderNodeMath")
pw.operation = "POWER"
L(inv.outputs[0], pw.inputs[0])
pw.inputs[1].default_value = 2.2
tc = nt.nodes.new("ShaderNodeTexCoord")
sep = nt.nodes.new("ShaderNodeSeparateXYZ")
L(tc.outputs["Object"], sep.inputs[0])
grad = nt.nodes.new("ShaderNodeMapRange")       # z: 0 (punta) -> -1 (base)
L(sep.outputs["Z"], grad.inputs[0])
grad.inputs[1].default_value = -1.0
grad.inputs[2].default_value = 0.0
grad.inputs[3].default_value = 0.25
grad.inputs[4].default_value = 1.0
oi = nt.nodes.new("ShaderNodeObjectInfo")
m1 = nt.nodes.new("ShaderNodeMath")
m1.operation = "MULTIPLY"
L(pw.outputs[0], m1.inputs[0])
L(grad.outputs[0], m1.inputs[1])
m2 = nt.nodes.new("ShaderNodeMath")
m2.operation = "MULTIPLY"
L(m1.outputs[0], m2.inputs[0])
L(oi.outputs["Alpha"], m2.inputs[1])
m3 = nt.nodes.new("ShaderNodeMath")
m3.operation = "MULTIPLY"
L(m2.outputs[0], m3.inputs[0])
m3.inputs[1].default_value = 0.9
L(m3.outputs[0], em.inputs["Strength"])
add = nt.nodes.new("ShaderNodeAddShader")
L(tr.outputs[0], add.inputs[0])
L(em.outputs[0], add.inputs[1])
L(add.outputs[0], out.inputs[0])
M_CONE = m

bm = bmesh.new()
bmesh.ops.create_cone(bm, cap_ends=False, segments=48, radius1=1, radius2=0.0, depth=1)
bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, -0.5))
CONE = smooth(mesh_obj("cono", bm))
CONE.data.materials.append(M_CONE)
CONE.visible_shadow = False
CONE.visible_diffuse = False
CONE.visible_glossy = False
CONE.visible_transmission = False
CONE.hide_render = True

bm = bmesh.new()
add_box(bm, -0.09, 0.09, -0.09, 0.09, 0.0, 0.26)
FIXT = mesh_obj("aparato", bm)
FIXT.data.materials.append(M_DARK)
bm = bmesh.new()
bmesh.ops.create_circle(bm, cap_ends=True, radius=0.075, segments=24)
LENS = mesh_obj("lente", bm)
LENS.data.materials.append(emit_mat("lente", (1.0, 0.95, 0.85), 30.0))
LENS.parent = FIXT
LENS.location = (0, 0, -0.002)
LENS.rotation_euler = (math.pi, 0, 0)
FIXT.hide_render = True
LENS.hide_render = True

# ------------------------------------------------------------------ cámara
camd = bpy.data.cameras.new("cam")
camd.sensor_fit = "VERTICAL"
camd.sensor_height = 36
camd.lens = 50
camd.clip_end = 200
CAM = link(bpy.data.objects.new("cam", camd))
sc.camera = CAM

NF = R.NF
CAMT = []
cpos = None
for f in range(NF + 1):
    pts = [Vector((XS[s] + WS / 2, (R.KF[s][f] + 0.5) * D, R.feet_z(R.KF[s][f]) * S)) for s in range(3)]
    m_ = sum(pts, Vector()) / 3
    if cpos is None:
        cpos = m_.copy()
    cpos += (m_ - cpos) * 0.05
    CAMT.append(cpos.copy())


def place_camera(f):
    t = f / FPS
    tgt = CAMT[f] + Vector((0, 0.5, 0.75))
    dist = 15.5 - 3.2 * R.smooth((t - 1.0) / 13.0)
    sh = Vector()
    for t0, amp in ((R.DROP if hasattr(R, "DROP") else 8.4, 0.05), (SPOT, 0.035)):
        a = amp * R.decay(t, t0, 0.18)
        sh += Vector((math.sin(t * 61) * a, 0, math.cos(t * 53) * a))
    CAM.location = tgt + CAM_DIR * dist + sh
    CAM.rotation_euler = (tgt - CAM.location).to_track_quat("-Z", "Y").to_euler()


# ------------------------------------------------------------------ render
r = sc.render
r.engine = "CYCLES"
r.resolution_x, r.resolution_y = RES
r.resolution_percentage = int(os.environ.get('PCT', '100'))
r.film_transparent = False
r.image_settings.file_format = "PNG"
r.image_settings.color_depth = "8"
r.image_settings.color_mode = "RGB"
cy = sc.cycles
cy.device = "CPU"
cy.use_adaptive_sampling = True
cy.adaptive_threshold = 0.03
cy.use_denoising = True
cy.max_bounces = 3
cy.diffuse_bounces = 1
cy.glossy_bounces = 1
cy.transmission_bounces = 2
cy.transparent_max_bounces = 6
cy.caustics_reflective = False
cy.caustics_refractive = False
cy.light_sampling_threshold = 0.01
r.use_persistent_data = True
try:
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass
sc.view_settings.exposure = 0.0


def update(f):
    t = f / FPS
    lit_n = 0
    for s in range(3):
        mk = R.MAXK[s][f]
        for i, (strip, lo) in enumerate(LEDS[s]):
            on = i <= mk + 0.2 or i <= 1
            v = 1.0 if on else 0.0
            if on and i > 1:
                v = R.clamp((t - R.first_lit_time(s, i)) / 0.15)
            strip.color = (1, 1, 1, v)
            lo.data.energy = 5.0 * v
            lo.hide_render = v <= 0
            lit_n += v
    frac = lit_n / (3 * (N_STEPS + 1))
    KEY.data.energy = 50 + 380 * frac
    FILL.data.energy = 170 + 120 * frac
    mk0 = R.MAXK[0][f]
    for ob, i in BLOOD_ITEMS:
        ob.hide_render = not (t > OBS_RED and 2 <= i < mk0)
    for ob, cap, tp, i in PIECES:
        ob.hide_render = t < tp
        cap.hide_render = t < tp
    heads = []
    exs = []
    for s in range(3):
        ht, ex, face = pose_char(s, t)
        heads.append(ht)
        exs.append(ex)
    # foco final
    k = R.ramp(t, SPOT, SPOT + 0.15)
    on = k > 0
    for ob in (CONE, FIXT, LENS):
        ob.hide_render = not on
    tgt = Vector((XS[1] + WS / 2, (R.KF[1][f] + 0.5) * D, R.feet_z(R.KF[1][f]) * S))
    src = tgt + Vector((0.9, 0.4, 4.6))
    fl = 0.85 + 0.15 * math.sin(t * 9) * R.decay(t, SPOT, 0.6)
    SPOTL.location = src
    SPOTL.rotation_euler = (tgt - src).to_track_quat("-Z", "Y").to_euler()
    spot_d.energy = 2600 * k * fl
    FIXT.location = src + Vector((0, 0, 0.02))
    FIXT.rotation_euler = SPOTL.rotation_euler
    dv = tgt - src
    ln = dv.length
    CONE.location = src
    CONE.rotation_euler = (-dv).to_track_quat("Z", "Y").to_euler()
    rad = ln * math.tan(spot_d.spot_size / 2) * 0.95
    CONE.scale = (rad, rad, ln)
    CONE.color = (1, 1, 1, k * fl)
    place_camera(f)
    return heads, exs


def main():
    f0, f1, outdir = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    step = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    if len(sys.argv) > 5:
        cy.samples = int(sys.argv[5])
    else:
        cy.samples = 8
    os.makedirs(outdir, exist_ok=True)
    for f in range(f0, f1, step):
        png = os.path.join(outdir, f"f_{f:04d}.png")
        if os.path.exists(png) and os.path.exists(png[:-4] + ".json"):
            continue
        heads, exs = update(f)
        bpy.context.view_layer.update()
        info = {"t": f / FPS, "heads": [], "ex": []}
        for s in range(3):
            v = world_to_camera_view(sc, CAM, heads[s])
            v2 = world_to_camera_view(sc, CAM, heads[s] + Vector((0, 0, 1.0)))
            info["heads"].append([v.x * RES[0], (1 - v.y) * RES[1], (v.y - v2.y) * -RES[1]])
            info["ex"].append({k: bool(x) if isinstance(x, bool) else x for k, x in exs[s].items()})
        r.filepath = png
        bpy.ops.render.render(write_still=True)
        with open(png[:-4] + ".json", "w") as fh:
            json.dump(info, fh)
        print("ok", f, flush=True)


if __name__ == "__main__":
    main()
