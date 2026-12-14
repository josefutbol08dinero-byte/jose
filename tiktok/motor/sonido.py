"""Pista de efectos y música a partir de sfx.json (eventos que declara el video).
Uso: python3 sonido.py <carpetaVideo> <duracion_s> <inicio_musica_s>
Genera: sfx.wav y musica.wav en la carpeta del video.
"""
import sys, json, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from musica import music, whoosh, save, SR

rng = np.random.default_rng(11)


def env(n, k):
    return np.exp(-np.linspace(0, k, n))


def tick():
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * 2600 * t) * env(n, 30) * 0.6 + rng.normal(0, 1, n) * env(n, 60) * 0.35
    return s * 0.55


def thud():
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 120 * np.exp(-t * 9) + 55
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 9) + rng.normal(0, 1, n) * env(n, 80) * 0.4
    return s * 0.9


def ding():
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * 1318.5 * r * t) * np.exp(-t * d) for r, a, d in [(1, 1, 2.5), (2.01, 0.45, 4), (3.98, 0.2, 6), (5.4, 0.12, 9)])
    att = np.minimum(1, t / 0.004)
    return s * att * 0.32


def pop():
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    f = 700 * np.exp(-t * 25) + 180
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 12) * 0.35


def swish():
    return whoosh() * 0.55


def splash():
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    noise = rng.normal(0, 1, n)
    lp = np.convolve(noise, np.ones(6) / 6, mode='same')
    return lp * np.exp(-t * 4.5) * np.minimum(1, t / 0.01) * 0.9


def crack():
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    return rng.normal(0, 1, n) * np.exp(-t * 28) * 0.8 + np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 40) * 0.3


def tension(total):
    """Fondo de suspenso: dron grave + latido + pulso agudo."""
    n = int(SR * (total + 1))
    t = np.arange(n) / SR
    drone = (np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 82.4 * t) + 0.3 * np.sin(2 * np.pi * 110.3 * t)) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.25 * t))
    out = drone * 0.10
    beat = 0.75
    hb = np.zeros(int(0.25 * SR)); tt = np.arange(len(hb)) / SR
    hb = np.sin(2 * np.pi * 50 * tt) * np.exp(-tt * 18)
    for k in range(int(total / beat) + 1):
        for off, a in ((0, 1.0), (0.18, 0.7)):
            i = int((k * beat + off) * SR)
            seg = hb[:max(0, n - i)] * a * 0.55
            out[i:i + len(seg)] += seg
    pulse = np.sin(2 * np.pi * 880 * t) * (np.mod(t, 0.375) < 0.04) * 0.025
    return out + pulse


SOUNDS = {'tick': tick(), 'thud': thud(), 'ding': ding(), 'pop': pop(), 'whoosh': whoosh(), 'swish': swish(), 'splash': splash(), 'crack': crack()}

if __name__ == '__main__':
    d, total, mstart = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    ev = json.load(open(os.path.join(d, 'sfx.json')))
    out = np.zeros(int(SR * (total + 2)))
    for e in ev:
        s = SOUNDS[e['type']] * e.get('v', 1)
        off = -0.2 if e['type'] in ('whoosh', 'swish') else 0
        i = max(0, int((e['t'] + off) * SR))
        out[i:i + len(s)] += s[:max(0, len(out) - i)]
    save(os.path.join(d, 'sfx.wav'), out[:int(SR * total)] * 0.9)
    m = tension(total - mstart) if (len(sys.argv) > 4 and sys.argv[4] == 'tension') else music(total - mstart)
    fade = int(SR * 0.8)
    m[:fade] *= np.linspace(0, 1, fade)
    full = np.concatenate([np.zeros(int(SR * mstart)), m])[:int(SR * total)]
    save(os.path.join(d, 'musica.wav'), full)
    print(len(ev), 'eventos de sonido; música desde', mstart)
