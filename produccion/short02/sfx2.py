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
gain = np.ones(N) * 0.5
def ramp(a, b, v):
    ia, ib = int(a * SR), min(N, int(b * SR)); gain[ia:ib] = v
ramp(W(9, 5), S(9)['end'], 0.22)
ramp(S(14)['start'], total, 0.8)
music *= gain[:, None]
n9 = int((S(9)['end'] - W(9, 5)) * SR); t = np.arange(n9) / SR
add((np.sin(2*np.pi*55*t) + 0.5*np.sin(2*np.pi*82.4*t)) * 0.18 * np.minimum(1, t*2), W(9, 5))
for k in range(5): add(thud() * 0.5, W(9, 5) + 0.3 + k * 0.85)
cuts = [(1,7),(2,0),(2,5),(2,10),(3,0),(3,12),(4,0),(4,7),(5,0),(5,8),(6,0),(6,13),(6,20),(6,25),(7,0),(7,3),(8,0),(8,3),(9,0),(9,5),(10,0),(11,0),(11,7),(12,0),(12,4),(13,0),(13,7),(14,0),(14,11),(15,0)]
for (i,k) in cuts: add(whoosh(), W(i,k) - 0.24, 0.32, rng.uniform(-0.5, 0.5))
add(chime(), W(1, 6), 0.28)
for (i,k,d) in [(2,3,0),(6,0,0.05),(7,0,0.05),(7,3,0),(9,0,0.05),(12,2,-0.13),(14,1,0),(11,5,0),(4,1,0),(4,6,0),(6,10,0),(3,11,0)]: add(pop(), W(i,k)+d, 0.5)
add(thud()*0.6, W(2, 17) + 0.05, 0.7)
for k in range(8): add(laugh_blip(), W(3, 12) + k * 0.12, 0.35, rng.uniform(-0.6,0.6))
add(crowd(1.6), W(3, 12), 0.3)
add(thud(), W(4, 10), 0.9); add(whoosh(0.2), W(4,10)-0.12, 0.4)
for k in (1, 5):
    add(whoosh(0.25), W(5, k) - 0.18, 0.3); add(thud(), W(5, k) + 0.1, 1.0)
rn = int(1.8*SR); x = rng.standard_normal(rn); add((x - lp(x, 0.5)) * 0.12 * np.minimum(1, np.arange(rn)/SR*3), W(5, 9))
gn = int((W(6,25)-W(6,20))*SR); tt = np.arange(gn)/SR
add(np.sin(2*np.pi*(180+60*np.sin(2*np.pi*7*tt))*tt) * 0.25 * np.minimum(1, tt*8) * np.minimum(1,(tt[-1]-tt)*8), W(6,20))
add(gulp(), W(6, 26), 0.8)
bn = int(0.9*SR); tb = np.arange(bn)/SR
add(np.sin(2*np.pi*np.cumsum(140*np.exp(-tb*4)+40)/SR) * env(bn, 0.002, 0.35) * 1.3, W(6, 28))
add(chime(1567.98), W(6, 28) + 0.05, 0.2)
for k in range(3): add(gulp()*0.7, S(8)['start'] + k*1.0, 0.7)
add(thud(), W(8, 6), 0.8); add(crowd(0.8)*0.6, W(8,6), 0.5)
for k in range(10): add(thud()*0.25, W(8,6) + 0.2 + k*0.18, 0.5, (-1)**k*0.3)
add(chime(1318.5), S(10)['start'], 0.3)
add(chime(880), W(11, 12), 0.25)
for k in range(10): add(sizzle(), W(11, 14) + (k * 5 + 13) / 30, 0.4, rng.uniform(-0.6, 0.6))
add(chime(), W(12, 3) + 0.1, 0.32)
add(crowd(2.6), W(12, 4), 0.4)
add(thud(), W(13, 11), 0.8); add(pop(), W(13,11)+0.05, 0.6)
add(sizzle()*0.6, W(13, 9), 0.5)
fanfare(W(14, 13)); add(crowd(2.6), W(14, 13), 0.35)
wn = int(1.6*SR); tw = np.arange(wn)/SR; xw = rng.standard_normal(wn)
add(lp(xw, 0.05) * (tw/tw[-1])**2 * 3, S(15)['start'], 0.5)
out = mix + music * 0.9
out = np.tanh(out * 1.1) * 0.9
pcm = (out * 32767).astype(np.int16)
with wave.open(sys.argv[2], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok', total)
