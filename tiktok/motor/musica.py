"""Música de fondo original (sin derechos) + efectos de transición.
Uso: python3 musica.py <duracion_s> <salida.wav> [tiempos_transicion separados por coma] [sfx.wav]
"""
import sys, wave
import numpy as np

SR = 44100
rng = np.random.default_rng(3)


def pluck(freq, dur, amp=0.3, bright=0.5):
    """Cuerda pulsada (Karplus-Strong)."""
    n = int(SR * dur)
    p = max(2, int(SR / freq))
    buf = rng.uniform(-1, 1, p) * amp
    out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        nxt = buf[(i + 1) % p]
        buf[i % p] = 0.996 * (bright * buf[i % p] + (1 - bright) * nxt) if i % p else 0.996 * 0.5 * (buf[i % p] + nxt)
    return out


def note(name):
    names = {'C': -9, 'D': -7, 'E': -5, 'F': -4, 'G': -2, 'A': 0, 'B': 2}
    base = names[name[0]] + (1 if '#' in name else 0)
    octv = int(name[-1])
    return 440.0 * 2 ** ((base + (octv - 4) * 12) / 12)


def music(total):
    bpm = 100
    eighth = 60 / bpm / 2
    chords = [['G3', 'B3', 'D4', 'G4'], ['D3', 'F#3', 'A3', 'D4'], ['E3', 'G3', 'B3', 'E4'], ['C3', 'E3', 'G3', 'C4']]
    bass = ['G2', 'D2', 'E2', 'C2']
    pattern = [0, 2, 1, 3, 2, 1, 3, 2]
    out = np.zeros(int(SR * (total + 3)))
    cache = {}

    def get(nm, d, a):
        k = (nm, d, a)
        if k not in cache:
            cache[k] = pluck(note(nm), d, a)
        return cache[k]

    t, bar = 0.0, 0
    while t < total + 1:
        ch = chords[bar % 4]
        b = get(bass[bar % 4], 2.0, 0.35)
        i = int(t * SR); out[i:i + len(b)] += b[:len(out) - i]
        for k, idx in enumerate(pattern):
            s = get(ch[idx], 1.2, 0.22)
            i = int((t + k * eighth) * SR)
            if i < len(out): out[i:i + len(s)] += s[:len(out) - i]
            # shaker suave
            sh = rng.normal(0, 1, int(0.05 * SR)) * np.exp(-np.linspace(0, 8, int(0.05 * SR))) * (0.05 if k % 2 else 0.025)
            sh = np.convolve(sh, [1, -1], 'same')
            if i < len(out): out[i:i + len(sh)] += sh[:len(out) - i]
        t += 8 * eighth
        bar += 1
    out = out[:int(SR * total)]
    fade = int(SR * 1.5)
    out[-fade:] *= np.linspace(1, 0, fade)
    return out / (np.abs(out).max() + 1e-9) * 0.8


def whoosh():
    d = 0.45; n = int(SR * d)
    x = rng.normal(0, 1, n)
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    # filtro paso bajo que barre
    y = np.zeros(n); a = 0.0
    for i in range(n):
        c = 0.02 + 0.25 * (i / n)
        a += c * (x[i] - a); y[i] = a
    return y * env / (np.abs(y).max() + 1e-9) * 0.5


def save(path, sig):
    s = np.clip(sig, -1, 1)
    w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((s * 32767).astype(np.int16).tobytes()); w.close()


if __name__ == '__main__':
    total = float(sys.argv[1])
    save(sys.argv[2], music(total))
    if len(sys.argv) > 4:
        times = [float(x) for x in sys.argv[3].split(',') if x]
        sfx = np.zeros(int(SR * (total + 1)))
        wh = whoosh()
        for tt in times:
            i = max(0, int((tt - 0.2) * SR)); sfx[i:i + len(wh)] += wh[:len(sfx) - i]
        save(sys.argv[4], sfx[:int(SR * total)])
    print('ok')
