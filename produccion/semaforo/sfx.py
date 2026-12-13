# Efectos de sonido del Short "El primer semáforo", sintetizados por código. Solo en momentos clave, sin música.
# Uso: python sfx.py timing.json shots.json out.wav
import json, re, sys, wave
import numpy as np

SR = 48000
OFF = 0.3
T = json.load(open(sys.argv[1]))
sc = T['scenes']
PL = json.load(open(sys.argv[2]))
EV = PL['events']
total = PL['end']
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




def hoof():
    n = int(0.09 * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * (520 + 300 * np.exp(-t * 60)) * t) * 0.5 + rng.standard_normal(n) * 0.5
    return lp(x, 0.35) * env(n, 0.001, 0.018) * 1.6


def hooves(t0, t1, rate=1.0, gain=0.25, pan=0.0):
    t = t0
    k = 0
    while t < t1:
        for d in (0.0, 0.09, 0.27, 0.36):
            add(hoof(), t + d / rate, gain * (0.8 + 0.4 * rng.random()), pan)
        t += 0.62 / rate


def hiss(dur):
    n = int(dur * SR); x = rng.standard_normal(n)
    x = x - lp(x, 0.4)
    tt = np.linspace(0, 1, n)
    return x * (0.15 + 0.85 * tt ** 1.5) * np.minimum(1, (1 - tt) * 30) * 0.5


def clank():
    n = int(0.5 * SR); t = np.arange(n) / SR
    y = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((420, 14), (1130, 20), (2210, 30), (3170, 40)))
    return y * 0.25 + rng.standard_normal(n) * env(n, 0.0005, 0.01) * 0.6


def creak(dur=0.45):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 280 + 90 * np.sin(2 * np.pi * 3 * t)
    saw = ((np.cumsum(f) / SR) % 1.0) * 2 - 1
    pulses = (np.sin(2 * np.pi * 38 * t) > 0.7).astype(float)
    return lp(saw * pulses, 0.2) * np.minimum(1, np.minimum(t / 0.03, (dur - t) / 0.08)) * 0.5


def bigboom():
    b = boom()
    n = int(2.5 * SR); t = np.arange(n) / SR
    rum = lp(rng.standard_normal(n), 0.01) * np.exp(-t / 0.9) * 6
    out = np.zeros(n); out[:len(b)] += b * 1.2; out += rum
    deb = np.zeros(n)
    for k in range(30):
        i = int((0.1 + rng.random() * 1.6) * SR)
        c = tick() * (0.2 + 0.6 * rng.random())
        deb[i:i + len(c)] += c[: n - i]
    return out + deb


def ring(dur=2.5):
    n = int(dur * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 3800 * t) * np.minimum(1, t / 0.05) * np.exp(-t / 1.1) * 0.12


def shatter():
    n = int(1.2 * SR); out = np.zeros(n)
    for k in range(40):
        i = int((rng.random() ** 2) * 0.9 * SR)
        m = int(0.08 * SR); tt = np.arange(m) / SR
        f = 2500 + 5000 * rng.random()
        c = np.sin(2 * np.pi * f * tt) * np.exp(-tt * (60 + 80 * rng.random())) * (0.3 + 0.7 * rng.random())
        out[i:i + m] += c[: n - i]
    x = rng.standard_normal(n); x = x - lp(x, 0.5)
    return out * 0.5 + x * env(n, 0.001, 0.06) * 0.8


def chug(t0, t1, rate, gain):
    t = t0
    k = 0
    while t < t1:
        n = int(0.16 * SR)
        x = lp(rng.standard_normal(n), 0.12) * env(n, 0.004, 0.05) * (1.6 if k % 4 == 0 else 1.0)
        add(x, t, gain)
        t += 0.5 / rate / 2
        k += 1


def whistle(dur=1.1):
    n = int(dur * SR); t = np.arange(n) / SR
    y = 0
    for f in (523, 659, 784):
        y = y + np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 5 * t))
    br = rng.standard_normal(n); br = lp(br - lp(br, 0.3), 0.6) * 0.3
    e = np.minimum(1, t / 0.06) * np.minimum(1, (dur - t) / 0.15)
    return (y * 0.25 + br) * e * 0.6


def awooga():
    n = int(0.75 * SR); t = np.arange(n) / SR
    f = np.where(t < 0.35, 220 + 260 * t / 0.35, 480 - 120 * (t - 0.35) / 0.4)
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.tanh(2.5 * (np.sin(ph) + 0.5 * np.sin(2 * ph)))
    return lp(y, 0.3) * np.minimum(1, np.minimum(t / 0.02, (0.75 - t) / 0.06)) * 0.4


def bell():
    n = int(1.4 * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) * a for f, d, a in ((880, 2.5, 1), (2112, 4, 0.5), (3520, 7, 0.25))) * 0.3


def fwoomp():
    n = int(0.6 * SR); x = lp(rng.standard_normal(n), 0.06)
    t = np.linspace(0, 1, n)
    return x * np.sin(np.pi * t) ** 0.5 * np.exp(-t * 3) * 3.0


# --- Londres: cascos de caballos
hooves(0.0, 4.2, 1.0, 0.16, -0.3)
hooves(0.3, 3.2, 0.9, 0.10, 0.4)
hooves(4.3, 9.8, 1.05, 0.14, 0.2)
# gancho: explosión
add(bigboom(), EV['boom1'], 0.9)
# se enciende el farol
add(fwoomp(), EV['title2'] - 0.05, 0.5)
# íconos (sin electricidad / gas)
add(pop(), W(3, 'electricidad'), 0.3)
add(pop(), W(3, 'gas'), 0.3)
# la palanca
add(clank(), EV['hand3'] + 0.25, 0.55)
add(clank(), EV['hand3'] + 0.5, 0.4, 0.2)
# el gas se acumula, la puerta chirría, explosión fuerte y pitido en los oídos
add(hiss(EV['open4'] - EV['gas4']), EV['gas4'], 0.35)
add(creak(0.3), EV['open4'] - 0.15, 0.45)
add(bigboom(), EV['boom4'], 1.0)
add(ring(3.0), EV['boom4'] + 0.6, 1.0)
# tren de noche
chug(S(7), W(7, 'y') - 0.05, 2.2, 0.22)
add(shatter(), EV['break7'], 0.7, 0.2)
add(whistle(1.0), S(8) - 0.05, 0.45)
chug(S(8), S(9) - 0.1, 3.2, 0.32)
add(boom(), EV['acc8'] + 0.05, 0.35)
add(ding(), EV['green8'], 0.3)
# Detroit 1920
add(awooga(), S(10) + 0.4, 0.35, -0.3)
add(bell(), EV['three10'], 0.4)
add(whoosh(0.35), S(10) - 0.15, 0.3)
# final
add(whoosh(0.4), S(11) - 0.15, 0.25)

pk = np.abs(mix).max()
mix = mix / max(pk, 1e-6) * 0.89
with wave.open(sys.argv[3], 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('ok', total)
