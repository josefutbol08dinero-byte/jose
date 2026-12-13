# Efectos de sonido del Short "Trancón fantasma", sintetizados por código. Solo en momentos clave, sin música.
# Uso: python sfx.py timing.json taxi.wav out.wav
import json, re, sys, wave
import numpy as np

SR = 48000
OFF = 0.3
T = json.load(open(sys.argv[1]))
sc = T['scenes']
total = sc[-1]['end'] + OFF + 0.9
N = int(total * SR)
mix = np.zeros((N, 2))
rng = np.random.default_rng(11)


def add(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N or i < 0:
        return
    sig = sig[: N - i]
    l, r = np.sqrt(0.5 * (1 - pan)), np.sqrt(0.5 * (1 + pan))
    mix[i:i + len(sig), 0] += sig * gain * l
    mix[i:i + len(sig), 1] += sig * gain * r


def env(n, a=0.005, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)


def lp(x, k):
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)):
        acc += k * (x[i] - acc); y[i] = acc
    return y


def S(i):
    return sc[i - 1]['start'] + OFF


def W(line, pre):
    for w in sc[line - 1]['words']:
        if re.sub(r'[^a-záéíóúñü]', '', w['w'].lower()).startswith(pre):
            return w['s'] + OFF
    return S(line)


def whoosh(dur=0.35):
    n = int(dur * SR); x = rng.standard_normal(n)
    t = np.linspace(0, 1, n)
    k = 0.02 + 0.25 * np.sin(np.pi * t) ** 2
    y = np.zeros(n); acc = 0
    for i in range(n):
        acc += k[i] * (x[i] - acc); y[i] = acc
    return y * np.sin(np.pi * t) ** 1.5 * 1.8


def pop():
    n = int(0.12 * SR); t = np.arange(n) / SR
    f = 900 * np.exp(-t * 30) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.03)


def boom():
    n = int(1.2 * SR); t = np.arange(n) / SR
    f = 70 * np.exp(-t * 3) + 32
    b = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.35)
    return b * 1.3 + lp(rng.standard_normal(n), 0.05) * env(n, 0.002, 0.25) * 1.5


def honk(dur=0.45, f1=392.0, f2=494.0, far=0.0):
    n = int(dur * SR); t = np.arange(n) / SR
    s = 0
    for f in (f1, f2):
        ph = 2 * np.pi * f * t
        s = s + np.tanh(3 * (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)))
    e = np.minimum(1, t / 0.015) * np.minimum(1, (dur - t) / 0.04)
    s = s * e * 0.35
    if far:
        s = lp(s, 0.25 - 0.18 * far)
    return s


def screech(dur=0.7):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 2300 + 250 * np.sin(2 * np.pi * 7 * t) - 400 * t / dur
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 + np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR) * 0.2
    nz = rng.standard_normal(n); nz = nz - lp(nz, 0.3)
    e = np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.2)
    return (tone + nz * 0.35) * e * 0.5


def ding():
    n = int(0.9 * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * 1318.5 * t) * np.exp(-t * 6) + np.sin(2 * np.pi * 1760 * t) * np.exp(-t * 8) * 0.5
    y[int(0.12 * SR):] += (np.sin(2 * np.pi * 1975.5 * t) * np.exp(-t * 6))[: n - int(0.12 * SR)] * 0.7
    return y * 0.4


def tick():
    n = int(0.03 * SR)
    x = rng.standard_normal(n)
    return (x - lp(x, 0.5)) * env(n, 0.0005, 0.006) * 1.2


def wind(dur):
    n = int(dur * SR)
    x = lp(rng.standard_normal(n), 0.02)
    t = np.linspace(0, 1, n)
    return x * np.minimum(1, np.minimum(t, 1 - t) * 6) * 2.5


# --- gancho: el taxi que pasa (ya sincronizado con la toma)
with wave.open(sys.argv[2]) as w:
    tx = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2) / 32768.0
    sr0 = w.getframerate()
idx = np.arange(0, len(tx), sr0 / SR).astype(int)
tx = tx[idx]
i1 = min(N, len(tx))
mix[:i1] += tx[:i1] * 0.55
# --- frase 2: el trancón (pitos lejanos)
add(honk(0.5, far=0.6), S(2) + 0.7, 0.30, -0.4)
add(honk(0.3, 349, 440, far=0.8), S(2) + 2.1, 0.22, 0.5)
add(honk(0.6, 415, 523, far=0.7), S(2) + 3.6, 0.20, 0.1)
# --- frase 3: íconos
for w in ('choques', 'semáforos', 'obras'):
    add(pop(), W(3, w), 0.35)
add(whoosh(0.3), W(3, 'absolutamente') - 0.05, 0.25)
# --- frase 4-5: zoom al carro rojo, frenazo y notificación
add(whoosh(0.45), W(5, 'un') - 10 / 30 - 0.1, 0.4)
add(ding(), W(5, 'frenó') - 14 / 30 + 0.1, 0.45, 0.2)
add(screech(0.6), W(5, 'frenó'), 0.32, 0.0)
# --- frase 6: frenazos en cadena (suaves)
for k, dt in enumerate([0.55, 1.25, 1.95, 2.7]):
    add(screech(0.35), S(6) + dt, 0.12 + 0.04 * k, -0.3 + 0.2 * k)
# --- frase 7: muchos pitos (trancón kilómetros atrás), luego vía libre
add(honk(0.7, far=0.5), S(7) + 0.4, 0.25, -0.5)
add(honk(0.4, 330, 415, far=0.7), S(7) + 1.0, 0.2, 0.6)
add(honk(0.25, 370, 466, far=0.6), S(7) + 1.5, 0.2, 0.2)
add(honk(0.25, 370, 466, far=0.6), S(7) + 1.8, 0.2, 0.2)
add(wind(2.8), W(7, 'mientras') - 0.1, 0.25)
# --- frase 8: título
add(whoosh(0.4), S(8) - 0.12, 0.45)
add(boom(), S(8) + 0.05, 0.45)
# --- frase 9: cronómetro
t = S(9) + 0.15
while t < W(9, 'reaccionar') + 0.2:
    add(tick(), t, 0.5)
    t += 0.25
add(screech(0.4), W(9, 'frena'), 0.18)
# --- frase 10-12
add(whoosh(0.35), S(10) - 0.1, 0.3)
add(whoosh(0.35), S(11) - 0.1, 0.3)
add(honk(0.3, far=0.5), W(12, 'apareció'), 0.2)
add(honk(0.3, 392, 494, far=0.6), W(12, 'apareció') + 0.35, 0.18)
# --- frase 13
add(pop(), W(13, 'suelta'), 0.4)

pk = np.abs(mix).max()
if pk > 0.95:
    mix *= 0.95 / pk
with wave.open(sys.argv[3], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('ok', total)
