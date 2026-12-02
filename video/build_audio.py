"""Mezcla: narración + música sintetizada + efectos de sonido. Salida: build/audio.wav y build/timeline.json"""
import json, numpy as np, wave
meta = json.load(open("build/narr_meta.json"))
clips = np.load("build/narr_clips.npy", allow_pickle=True)
SR = 44100
TOTAL, LEAD, GAP = 60.0, 1.0, 0.9
rng = np.random.default_rng(7)

def rs(x, sr0):  # remuestreo lineal a 44.1k
    n = int(len(x) * SR / sr0)
    return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)

# ---------- línea de tiempo ----------
starts, t = [], LEAD
for d in meta["dur"]:
    starts.append(t); t += d + GAP
ends = starts[1:] + [TOTAL]
words = []
for i, (txt, d) in enumerate(zip(meta["text"], meta["dur"])):
    ws = txt.split()
    import re as _re
    syl = lambda w: max(1, len(_re.findall(r'[aeiouáéíóúü]+', w.lower()))) + (1.2 if w[-1] in ',.:;' else 0)
    wt = np.array([syl(w) + 0.5 for w in ws], float); wt = wt / wt.sum() * (d - 0.15)
    t0 = starts[i] + 0.2; out = []
    for w, dw in zip(ws, wt):
        out.append([w, round(t0, 3), round(t0 + dw, 3)]); t0 += dw
    words.append(out)
json.dump({"starts": starts, "ends": ends, "words": words, "total": TOTAL}, open("build/timeline.json", "w"))

N = int(TOTAL * SR)
def place(buf, x, at, g=1.0):
    i = int(at * SR)
    if i >= N: return
    x = x[: N - i]; buf[i:i + len(x)] += x * g
tt = lambda d: np.arange(int(d * SR)) / SR

# ---------- voz ----------
voice = np.zeros(N, np.float32)
for i, c in enumerate(clips):
    x = rs(c, meta["sr"]); x = x / (np.abs(x).max() + 1e-9) * 0.9
    place(voice, x, starts[i] + 0.2)

# ---------- efectos ----------
sfx = np.zeros(N, np.float32)
def env(n, a=0.01, r=0.2):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na); nr = max(1, int(r * SR)); e[-nr:] *= np.linspace(1, 0, nr); return e
def whoosh(d=0.45):
    n = int(d * SR); x = rng.normal(0, 1, n)
    k = np.cumsum(x); k -= np.convolve(k, np.ones(400) / 400, "same")
    sweep = np.sin(2 * np.pi * np.cumsum(np.linspace(300, 2200, n)) / SR) * 0.2
    return ((x * 0.25 + sweep) * np.sin(np.linspace(0, np.pi, n)) ** 2).astype(np.float32)
def pop(f=520, d=0.12):
    x = tt(d); return (np.sin(2 * np.pi * f * x * (1 + 1.5 * np.exp(-x * 40))) * np.exp(-x * 30)).astype(np.float32)
def shot(): # ráfaga corta
    d = 0.09; n = int(d * SR); x = rng.normal(0, 1, n) * np.exp(-np.arange(n) / SR * 60)
    return (x + np.sin(2 * np.pi * 90 * tt(d)) * np.exp(-tt(d) * 50)).astype(np.float32) * 0.6
def squawk(f0=700, d=0.45):
    x = tt(d); f = f0 * (1 + 0.5 * np.sin(2 * np.pi * 9 * x)) * (1 - 0.3 * x / d)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.25 + np.sin(2 * np.pi * np.cumsum(f * 2) / SR) * 0.1
    return (s * env(len(x), 0.02, 0.15)).astype(np.float32)
def boing(d=0.5):
    x = tt(d); f = 200 + 120 * np.sin(2 * np.pi * 7 * x) * np.exp(-x * 5) + 60 * np.exp(-x * 3)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 5) * 0.6).astype(np.float32)
def trombone(): # "wah wah wah wahhh"
    out = np.zeros(int(3.5 * SR), np.float32); t0 = 0
    for f, d in [(233, 0.35), (220, 0.35), (208, 0.35), (196, 1.0)]:
        x = tt(d); vib = 1 + (0.02 * np.sin(2 * np.pi * 6 * x) if d > 0.9 else 0)
        s = sum(np.sin(2 * np.pi * np.cumsum(f * vib * h * np.ones(len(x))) / SR) / h for h in (1, 2, 3, 4)) * 0.18
        s *= env(len(x), 0.03, 0.08); out[int(t0 * SR): int(t0 * SR) + len(s)] += s.astype(np.float32); t0 += d + 0.03
    return out
def thud(): x = tt(0.3); return (np.sin(2 * np.pi * 60 * x * np.exp(-x * 5)) * np.exp(-x * 12)).astype(np.float32)
def ding(): x = tt(0.6); return ((np.sin(2 * np.pi * 1320 * x) + 0.5 * np.sin(2 * np.pi * 1980 * x)) * np.exp(-x * 6) * 0.4).astype(np.float32)
def stomps(n_=8, step=0.14):
    o = np.zeros(int((n_ * step + 0.3) * SR), np.float32)
    for k in range(n_): o[int(k * step * SR): int(k * step * SR) + int(0.3 * SR)] += thud()[: int(0.3 * SR)] * 0.6
    return o

for s in starts: place(sfx, whoosh(), s - 0.12, 0.7)               # transiciones
place(sfx, ding(), starts[0] + 0.1, 0.6)
for k in range(6): place(sfx, squawk(600 + 60 * k, 0.4), starts[1] + 1.2 + k * 0.9, 0.5)  # emús
place(sfx, pop(700), starts[1] + 5.0, 0.6)                         # "!"
place(sfx, thud(), starts[2] + 1.6, 0.9); place(sfx, thud(), starts[2] + 2.8, 0.9)
place(sfx, pop(900), starts[2] + 4.2, 0.5)
for k in range(30): place(sfx, shot(), starts[3] + 1.0 + k * 0.095 + (k // 10) * 0.7, 0.55)  # ráfagas
place(sfx, boing(), starts[3] + 4.6, 0.7)
place(sfx, stomps(26), starts[4] + 0.3, 0.7)
place(sfx, squawk(800, 0.5), starts[4] + 3.4, 0.6)
place(sfx, trombone(), starts[5] + 2.2, 0.8)
for k in range(5): place(sfx, pop(600 + k * 120), starts[6] + 0.4 + k * 0.5, 0.45)
place(sfx, ding(), starts[6] + 3.6, 0.6)
place(sfx, stomps(30), starts[7] + 0.2, 0.8)
place(sfx, squawk(900, 0.7), starts[7] + 4.8, 0.7); place(sfx, ding(), starts[7] + 5.6, 0.5)

# ---------- música (100 bpm, Do mayor, pizzicato/marimba) ----------
mus = np.zeros(N, np.float32); beat = 60 / 100
mid = lambda m: 440 * 2 ** ((m - 69) / 12)
chords = [(48, [60, 64, 67]), (45, [57, 60, 64]), (41, [57, 60, 65]), (43, [59, 62, 67])]
def marimba(f, d=0.35):
    x = tt(d); return ((np.sin(2 * np.pi * f * x) + 0.3 * np.sin(2 * np.pi * f * 4 * x) * np.exp(-x * 30)) * np.exp(-x * 9)).astype(np.float32)
def bass(f, d=0.3):
    x = tt(d); return (np.sin(2 * np.pi * f * x) * np.exp(-x * 6) * 0.9).astype(np.float32)
bars = int(TOTAL / (4 * beat)) + 1
for b in range(bars):
    root, tri = chords[b % 4]
    for k in range(4):
        at = (b * 4 + k) * beat
        place(mus, bass(mid(root + (12 if k % 2 else 0)), 0.38), at, 0.55)
        for j, nn in enumerate((tri[0], tri[1], tri[2], tri[1])):
            place(mus, marimba(mid(nn + 12), 0.3), at + j * beat / 4 + (beat / 8 if k % 2 else 0) * 0, 0.22)
        n = int(0.05 * SR); hat = rng.normal(0, 1, n) * np.exp(-np.arange(n) / SR * 90)
        place(mus, hat.astype(np.float32), at + beat / 2, 0.07)
        if k % 2 == 0: place(mus, thud(), at, 0.35)
mus *= np.interp(np.arange(N) / SR, [0, 1.5, TOTAL - 3, TOTAL], [0.3, 1, 1, 0])  # fade in/out

# ---------- ducking + mezcla ----------
vabs = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
duck = 1 - 0.65 * np.clip(vabs / 0.05, 0, 1)
mix = voice * 1.0 + mus * 0.55 * duck + sfx * 0.8 * (1 - 0.4 * np.clip(vabs / 0.05, 0, 1))
mix = np.tanh(mix * 1.1) * 0.95
pcm = (mix * 32767).astype(np.int16)
with wave.open("build/audio.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("audio ok", starts)
