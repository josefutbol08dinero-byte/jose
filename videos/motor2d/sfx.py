# Genera la pista de efectos a partir de una lista de eventos JSON: [[t, "tipo"], ...]
import sys, json, numpy as np, wave
SR = 44100
ev = json.load(open(sys.argv[1])); dur = float(sys.argv[3])
out = np.zeros(int(SR * dur) + SR)
rng = np.random.default_rng(7)
def env(n, a=.004, r=None):
    t = np.arange(n) / SR; e = np.minimum(1, t / a)
    return e * (np.exp(-t / r) if r else 1)
def lowpass(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[f > fc] = 0; return np.fft.irfft(X, len(x))
def bandsweep(n, f0, f1):
    x = rng.standard_normal(n); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    fc = np.sqrt(f0 * f1); X *= np.exp(-((np.log(f + 1) - np.log(fc)) ** 2) / .5); return np.fft.irfft(X, n)
def tone(n, f, ph=0): t = np.arange(n) / SR; return np.sin(2 * np.pi * f * t + ph)
def make(kind):
    if kind == 'beep':
        n = int(.11 * SR); b = tone(n, 1760) * env(n, .003, .2) * .5
        return np.concatenate([b, np.zeros(int(.05 * SR)), b])
    if kind == 'pop':
        n = int(.09 * SR); t = np.arange(n) / SR; f = 900 * np.exp(-t * 28) + 180
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .03) * .55
    if kind == 'coin':
        n = int(.35 * SR); return (tone(n, 2093) + .6 * tone(n, 3136)) * env(n, .002, .09) * .18
    if kind == 'tick':
        n = int(.025 * SR); return lowpass(rng.standard_normal(n), 3500) * env(n, .001, .006) * .25
    if kind == 'whoosh':
        n = int(.42 * SR); t = np.arange(n) / SR; x = bandsweep(n, 400, 3000)
        e = np.sin(np.pi * t / t[-1]) ** 2; return x / np.abs(x).max() * e * .32
    if kind == 'thud':
        n = int(.16 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (120 - 60 * t / t[-1]) * t) * env(n, .002, .05) * .6
    if kind == 'zap':
        n = int(.7 * SR); t = np.arange(n) / SR; f = 220 + 500 * t / t[-1]
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / t[-1]) * .12
    if kind == 'shimmer':
        n = int(.8 * SR); t = np.arange(n) / SR
        return sum(tone(n, f) for f in (1318, 1661, 1976, 2637)) * np.sin(np.pi * t / t[-1]) * .05
    if kind == 'error':
        n = int(.16 * SR); a = (np.sign(tone(n, 220)) * .5 + tone(n, 220) * .5) * env(n, .003, .12) * .22
        return np.concatenate([a, np.zeros(int(.04 * SR)), a * .9])
    raise ValueError(kind)
for t, kind in ev:
    s = make(kind); i = int(t * SR); out[i:i + len(s)] += s[:len(out) - i]
out = np.clip(out, -1, 1)
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
