"""Personaje articulado (dic 2026): cuerpo + brazos de 2 segmentos que giran en hombro y codo + cabeza con
boca sincronizada con la voz, cejas/ánimo y parpadeo. Todo se ensambla por fotograma sobre el lienzo.
Coordenadas de sprite: 800x1740 (cuerpo), hombros en (400±150, 490), cuello/cabeza pegada en y=-35 a escala .54."""
import math, os, json, functools, subprocess
import numpy as np
from PIL import Image
import r3d, r3dchar as C
from r3d import Scene, mask

JACKET = C.JACKET
LU, LF = 255, 225                     # largo brazo y antebrazo (px de sprite)
SHX, SHY = 150, 490                   # hombro respecto al centro x (400) y y absoluta
VAR = {None: {}, 'banker': dict(jacket=(46, 64, 96), tie=(200, 40, 50), hair_c=(150, 150, 156), skin_c=(222, 170, 136)),
       'rep': dict(jacket=(230, 230, 234), tie=(66, 133, 244), hair_c=(40, 30, 26), skin_c=(200, 140, 100)),
       'gray': dict(jacket=(120, 124, 132), tie=(40, 40, 44), hair_c=(200, 190, 170), skin_c=(240, 196, 166)),
       'green': dict(jacket=(40, 90, 60), tie=(240, 220, 120), hair_c=(30, 24, 20), skin_c=(170, 110, 80)),
       'red': dict(jacket=(140, 40, 46), tie=(250, 250, 250), hair_c=(110, 60, 30), skin_c=(236, 186, 150))}

CACHE = '/home/user/jose/serie2/rigcache'
def disk(name, fn):
    os.makedirs(CACHE, exist_ok=True); p = os.path.join(CACHE, name + '.png')
    if not os.path.exists(p):
        tmp = f'{p}.{os.getpid()}.tmp.png'; fn().save(tmp); os.replace(tmp, p)
    return Image.open(p).convert('RGBA')

def _seg(length, width, col, hand=None, skin=C.SKIN):
    """Segmento colgando desde el centro de la imagen (pivote en el centro)."""
    W, H = int(width + 80), int(2 * (length + 60)); s = Scene(W, H); cx, cy = W / 2, H / 2
    m = mask(W, H, lambda d, k: d.rounded_rectangle([(cx - width / 2) * k, (cy - width / 2) * k, (cx + width / 2) * k, (cy + length + width / 3) * k], radius=width / 2 * k, fill=255))
    s.add(m, None, z=0, R=width * .5, spec=.12, albedo=np.broadcast_to(np.array(col, np.float32), (H, W, 3)).copy())
    if hand:
        s.add(mask(W, H, lambda d, k: C.E(d, k, cx - 42, cy + length - 30, cx + 42, cy + length + 62)), None, z=60, R=40, spec=.15, sss=1,
              albedo=np.broadcast_to(np.array(skin, np.float32), (H, W, 3)).copy())
        s.add(mask(W, H, lambda d, k: d.rounded_rectangle([(cx - width / 2 - 2) * k, (cy + length - 52) * k, (cx + width / 2 + 2) * k, (cy + length - 22) * k], radius=10 * k, fill=255)), (236, 236, 240), z=40, R=14, spec=.1)
    return s.render()

def parts(var=None):
    v = VAR[var]; jk = v.get('jacket', JACKET); sk = v.get('skin_c') or C.SKIN; key = var or 'main'
    body = disk(f'{key}_body', lambda: C.person('down', 'happy', 0.0, body_only=True, **v))
    up = disk(f'{key}_upper', lambda: _seg(LU, 80, tuple(int(c * .97) for c in jk)))
    fo = disk(f'{key}_fore', lambda: _seg(LF, 74, tuple(int(c * .93) for c in jk), hand=True, skin=sk))
    return body, up, fo
def head(var=None, mood='happy', lid=0.0, mouth=0.0, look=0):
    v = VAR[var]; m = round(mouth * 2) / 2; key = var or 'main'
    return disk(f'{key}_head_{mood}_{lid}_{m}_{look}', lambda: _hd(v, mood, lid, m, look))
def _hd(v, mood, lid, m, look):
    hd = C.head(lid, look, mood, 0.0, False, False, v.get('skin_c'), v.get('hair_c'), mouth=m if m > 0 else None)
    return hd.resize((int(hd.width * .54), int(hd.height * .54)), Image.LANCZOS)

# ---------------- poses (ángulos absolutos desde "colgando", positivo = hacia fuera) ----------------
def _ang(dx, dy): return math.degrees(math.atan2(dx, dy))
def _from(pts, side):
    (sx, sy), (ex, ey), (hx, hy) = pts; sg = 1 if side > 0 else -1
    return (_ang((ex - sx) * sg, ey - sy), _ang((hx - ex) * sg, hy - ey))
POSE = {}
for name, (L, R_) in C.ARMS.items(): POSE[name] = (_from(L, -1), _from(R_, 1))
POSE.update({
    'present': ((8, 3), (62, 95)), 'shrug': ((52, 115), (52, 115)), 'wave1': ((8, 3), (130, 160)), 'wave2': ((8, 3), (120, 200)),
    'count': ((8, 3), (40, 150)), 'think': ((8, 3), (30, -140)), 'cheer': ((150, 170), (150, 170)), 'fist': ((8, 3), (120, 175)),
    'both': ((60, 95), (60, 95)), 'phone': ((12, -70), (8, 3)), 'facepalm': ((8, 3), (40, -150)),
})

def lerp(a, b, k): return a + (b - a) * k
def eback(k):
    k = max(0.0, min(1.0, k)); c = 1.4; return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2

def pose_at(keys, t):
    """keys: [(t, pose), ...] -> ángulos interpolados con rebote."""
    if not keys: return POSE['down']
    keys = sorted(keys, key=lambda k: k[0])
    if t <= keys[0][0]: return POSE[keys[0][1]]
    for (t0, p0), (t1, p1) in zip(keys, keys[1:]):
        if t < t1:
            k = eback((t - t0) / max(min(t1 - t0, .35), .05)) if t - t0 < .35 else 1.0
            pa = POSE[p0] if t < t0 else POSE[p0]
            prv = POSE[p0]; return prv
    return POSE[keys[-1][1]]

def pose_blend(keys, t, dur=.32):
    """Transición suave con sobreimpulso entre poses clave."""
    keys = sorted(keys, key=lambda k: k[0]); cur = POSE[keys[0][1]]; prev = cur; tk = -9
    for tt, p in keys:
        if tt <= t: prev, cur, tk = cur, POSE[p], tt
    k = eback((t - tk) / dur) if t - tk < dur else 1.0
    return tuple(tuple(lerp(prev[i][j], cur[i][j], k) for j in range(2)) for i in range(2))

# ---------------- voz -> boca ----------------
_ENV = {}
def voice_env(path, fps=60):
    if path in _ENV: return _ENV[path]
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '12000', '-f', 's16le', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; hop = 12000 // fps
    n = len(a) // hop; e = np.sqrt((a[:n * hop].reshape(n, hop) ** 2).mean(1))
    e = e / (np.percentile(e, 95) + 1e-6); _ENV[path] = np.clip(e, 0, 1.2); return _ENV[path]
def mouth_at(env, t, fps=60):
    i = int(t * fps)
    if i < 0 or i >= len(env): return 0.0
    v = env[i]
    return 0.0 if v < .18 else (.5 if v < .55 else 1.0)

# ---------------- ensamblado ----------------
def draw(put, x, y, s, t, var=None, keys=(), mood='happy', talk=0.0, lid=0.0, look=0, tilt=0.0, hop=0.0, lean=0.0, idle=True, gest=False):
    """Dibuja el personaje centrado en (x,y) [unidades], escala s. put(img, x, y, sc, rot)."""
    body, up, fo = parts(var)
    ph = (x * .013) % 6.28
    br = math.sin(t * 2.2 + ph) * 3 if idle else 0             # respiración
    bob = -abs(math.sin(t * 7)) * 10 * hop                      # saltitos de entusiasmo
    yb = y + (br + bob) * s
    ang = pose_blend(list(keys) or [(0, 'down')], t)
    if gest and talk > 0:                                       # gesticula al hablar
        g = math.sin(t * 5.3 + ph) * 10; g2 = math.sin(t * 3.7 + ph * 2) * 14
        ang = ((ang[0][0], ang[0][1]), (ang[1][0] + g, ang[1][1] + g2))
    wob = (math.sin(t * 1.9 + ph) * 3 if idle else 0)
    U = s / 2                                                   # px de sprite -> unidades
    put(body, x + lean * 6, yb, s, lean * -2)
    # cabeza
    hx, hy = x + lean * 14 * s, yb - 870 * U + (-35 + 324) * U
    nod = math.sin(t * 9) * 2.2 * talk
    hd = head(var, mood, lid, talk and mouth_now(t), look)
    put(hd, hx, hy + nod * s, s, tilt + wob * .6 + lean * -4)
    # brazos
    for side, (a, b) in ((-1, ang[0]), (1, ang[1])):
        sx, sy = x + side * SHX * U + lean * 8 * s, yb - 870 * U + SHY * U
        a = a + math.sin(t * 2.0 + side + ph) * 2.5 if idle else a
        ex = sx + side * math.sin(math.radians(a)) * LU * U; ey = sy + math.cos(math.radians(a)) * LU * U
        put(up, sx, sy, s, side * a)
        put(fo, ex, ey, s, side * b)

_MOUTH = {'env': None}
def set_voice(path): _MOUTH['env'] = voice_env(path)
_T = {'now': 0.0}
def mouth_now(_t):
    e = _MOUTH['env']
    return mouth_at(e, _T['now']) if e is not None else 0.0
