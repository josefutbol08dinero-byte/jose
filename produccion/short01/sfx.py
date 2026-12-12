# Música y efectos sintetizados 100% por código (sin licencias de terceros).
import json, numpy as np, wave, sys
SR = 48000
T = json.load(open(sys.argv[1]))
total = T['total'] + 1.2
N = int(total * SR)
mix = np.zeros((N, 2))
rng = np.random.default_rng(4)

def add(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N: return
    sig = sig[: N - i]
    l, r = np.sqrt(0.5 * (1 - pan)), np.sqrt(0.5 * (1 + pan))
    mix[i:i + len(sig), 0] += sig * gain * l
    mix[i:i + len(sig), 1] += sig * gain * r

def env(n, a=0.005, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)

def lp(x, k):  # filtro pasa-bajos de 1 polo
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)):
        acc += k * (x[i] - acc); y[i] = acc
    return y

def whoosh(dur=0.35):
    n = int(dur * SR); x = rng.standard_normal(n)
    t = np.linspace(0, 1, n)
    k = 0.02 + 0.25 * np.sin(np.pi * t) ** 2
    y = np.zeros(n); acc = 0
    for i in range(n): acc += k[i] * (x[i] - acc); y[i] = acc
    return y * np.sin(np.pi * t) ** 1.5 * 1.8

def pop():
    n = int(0.12 * SR); t = np.arange(n) / SR
    f = 900 * np.exp(-t * 30) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.03)

def thud():
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 120 * np.exp(-t * 10) + 45
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.09)
    click = lp(rng.standard_normal(n), 0.3) * env(n, 0.0005, 0.012)
    return body * 1.2 + click * 0.8

def gulp():
    out = np.zeros(int(0.5 * SR))
    for k, t0 in enumerate([0, 0.16]):
        n = int(0.14 * SR); t = np.arange(n) / SR
        f = 220 + 500 * (t / t[-1]) ** 2
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.01, 0.06)
        out[int(t0 * SR):int(t0 * SR) + n] += s
    return out

def chime(base=1046.5):
    n = int(1.4 * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for i, m in enumerate([1, 1.25, 1.5, 2]):
        d = int(i * 0.07 * SR)
        y[d:] += np.sin(2 * np.pi * base * m * t[: n - d]) * np.exp(-t[: n - d] * 3) * 0.5
    return y

def sizzle():
    n = int(0.25 * SR); x = rng.standard_normal(n)
    return (x - lp(x, 0.4)) * env(n, 0.005, 0.08) * 0.7

def laugh_blip():
    n = int(0.11 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 330 * t + 3 * np.sin(2 * np.pi * 30 * t)) * env(n, 0.005, 0.05)

def fanfare(t0):
    notes = [(523.25, 0), (659.25, 0.12), (783.99, 0.24), (1046.5, 0.36)]
    for f, d in notes:
        n = int(0.9 * SR); t = np.arange(n) / SR
        s = sum(np.sin(2 * np.pi * f * h * t) / h for h in (1, 2, 3, 4)) * env(n, 0.01, 0.35)
        add(s * 0.25, t0 + d, 1.0, 0)

def crowd(dur=2.0):
    n = int(dur * SR); x = rng.standard_normal(n)
    y = lp(x, 0.08) - lp(x, 0.01)
    t = np.linspace(0, 1, n)
    return y * np.minimum(1, t * 6) * np.minimum(1, (1 - t) * 4) * 3

# --- música: plucks Karplus-Strong, progresión "curiosa" en La menor ---
def pluck(freq, dur=0.6, bright=0.5):
    n = int(dur * SR); p = int(SR / freq)
    buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return out * bright

def note(m):
    return 440 * 2 ** ((m - 69) / 12)

bpm = 112; beat = 60 / bpm
prog = [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 56, 59]]  # Am F G E
mel = [76, 72, 69, 72, 74, 71, 67, 71, 72, 69, 65, 69, 71, 68, 64, 68]
music = np.zeros((N, 2))
bars = int(total / (beat * 4)) + 1
cache = {}
def pl(m, d):
    k = (m, d)
    if k not in cache: cache[k] = pluck(note(m), d)
    return cache[k]
for b in range(bars):
    ch = prog[b % 4]
    for step in range(8):
        t = (b * 4 + step * 0.5) * beat
        i = int(t * SR)
        if i >= N: continue
        m = ch[[0, 2, 1, 2, 0, 2, 1, 2][step]] + 12
        s = pl(m, 0.45)[: N - i] * 0.22
        music[i:i + len(s), 0] += s * 0.8; music[i:i + len(s), 1] += s * 1.1
    # bajo
    i = int(b * 4 * beat * SR)
    if i < N:
        s = pl(ch[0] - 12, 1.6)[: N - i] * 0.5
        music[i:i + len(s)] += s[:, None]
    for step in range(4):
        t = (b * 4 + step) * beat; i = int(t * SR)
        if i < N and b % 2 == 1:
            s = pl(mel[(b * 4 + step) % 16], 0.5)[: N - i] * 0.16
            music[i:i + len(s), 0] += s * 1.1; music[i:i + len(s), 1] += s * 0.8

sc = T['scenes']
def S(i): return sc[i - 1]
def W(i, k): return S(i)['words'][k]['s']
# ducking de la música durante el endoscopio (escena 8) y subida al final
gain = np.ones(N) * 0.55
def ramp(a, b, v):
    ia, ib = int(a * SR), min(N, int(b * SR)); gain[ia:ib] = v
ramp(S(8)['start'], S(8)['end'], 0.25)
ramp(S(12)['start'], total, 0.8)
music *= gain[:, None]
# dron de tensión en escena 8 + latido
n8 = int((S(8)['end'] - S(8)['start']) * SR); t = np.arange(n8) / SR
drone = (np.sin(2 * np.pi * 55 * t) + 0.5 * np.sin(2 * np.pi * 82.4 * t)) * 0.18 * np.minimum(1, t * 2)
add(drone, S(8)['start'])
for k in range(5): add(thud() * 0.5, S(8)['start'] + 0.3 + k * 0.85)

# --- efectos ---
for s in sc[1:]: add(whoosh(), s['start'] - 0.18, 0.35, rng.uniform(-0.5, 0.5))
add(chime(), W(1, 6), 0.25)
add(pop(), W(2, 3), 0.5); add(pop(), W(2, 15), 0.5)
add(pop(), W(3, 11), 0.5)
for k in range(6): add(laugh_blip(), W(3, 12) + k * 0.13, 0.35, 0.3)
add(pop(), W(4, 1), 0.45); add(pop(), W(4, 6), 0.45)
for k in (1, 5, 8):
    add(whoosh(0.25), W(5, k) - 0.27, 0.25); add(thud(), W(5, k) + 0.13, 0.9)
add(pop(), W(6, 11), 0.5)
add(gulp(), W(6, 26), 0.8)
add(pop(), W(6, 28) + 0.1, 0.5)
add(pop(), W(7, 3), 0.45)
add(chime(1318.5), S(9)['start'], 0.3)
add(pop(), W(10, 5), 0.5); add(chime(880), W(10, 12), 0.25)
for k in range(9): add(sizzle(), W(10, 14) + (k * 6 + 14) / 30, 0.4, rng.uniform(-0.6, 0.6))
add(pop(), W(11, 2), 0.5); add(chime(), W(11, 3) + 0.13, 0.3)
add(crowd(2.2), W(11, 5), 0.35)
add(pop(), W(12, 1), 0.45)
fanfare(W(12, 13)); add(crowd(2.5), W(12, 13), 0.3)

out = mix + music * 0.9
out = np.tanh(out * 1.1) * 0.9
pcm = (out * 32767).astype(np.int16)
with wave.open(sys.argv[2], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok', total)
