"""Sintetiza la pista 'aura' (phonk: cencerro + 808 + golpes) y los efectos. Sin voces."""
import sys
import wave
import numpy as np
import scipy.signal as ss
from timeline import *

SR = 44100
N = int(SR * DUR)
rng = np.random.default_rng(7)


def t_axis(n):
    return np.arange(n) / SR


def add(b, t, sig, g=1.0):
    i = int(round(t * SR))
    if i >= len(b) or i + len(sig) <= 0:
        return
    if i < 0:
        sig = sig[-i:]
        i = 0
    j = min(len(b), i + len(sig))
    b[i:j] += sig[: j - i] * g


def sos(kind, f, order=4):
    return ss.butter(order, f, btype=kind, fs=SR, output="sos")


def filt(sig, kind, f, order=4):
    return ss.sosfilt(sos(kind, f, order), sig)


def noise(n):
    return rng.standard_normal(n)


# ---------------------------------------------------------------- instrumentos
def kick(punch=1.0):
    n = int(0.5 * SR)
    tt = t_axis(n)
    f = 44 + 120 * np.exp(-tt / 0.03)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.3)
    click = filt(noise(n), "highpass", 2500) * np.exp(-tt / 0.004) * 0.5
    return np.tanh((s + click) * 1.6 * punch)


def clap():
    n = int(0.4 * SR)
    tt = t_axis(n)
    env = np.exp(-tt / 0.11)
    for d in (0.0, 0.011, 0.022):
        env += 0.8 * np.exp(-np.clip(tt - d, 0, None) / 0.006) * (tt >= d)
    return filt(noise(n), "bandpass", [900, 4200], 2) * env * 0.7


def hat(open_=False):
    n = int((0.25 if open_ else 0.06) * SR)
    tt = t_axis(n)
    return filt(noise(n), "highpass", 7500) * np.exp(-tt / (0.09 if open_ else 0.018)) * 0.35


E5 = 659.25


def cowbell(semi, length=0.5):
    n = int(length * SR)
    tt = t_axis(n)
    f1 = E5 * 2 ** (semi / 12)
    f2 = f1 * 1.48
    s = np.sign(np.sin(2 * np.pi * f1 * tt)) + 0.8 * np.sign(np.sin(2 * np.pi * f2 * tt))
    s = filt(s, "bandpass", [450, 4000], 2)
    env = 0.75 * np.exp(-tt / 0.05) + 0.3 * np.exp(-tt / 0.28)
    env[:40] *= np.linspace(0, 1, 40)
    return s * env * 0.32


def bass808(freq, dur, drive=2.5, glide_to=None):
    n = int((dur + 0.08) * SR)
    tt = t_axis(n)
    f = freq * (1 + 0.9 * np.exp(-tt / 0.035))
    if glide_to:
        g = np.clip((tt - dur * 0.6) / (dur * 0.25), 0, 1)
        f = f * (1 - g) + glide_to * g
    s = np.sin(2 * np.pi * np.cumsum(f) / SR)
    env = np.exp(-tt / max(dur * 1.4, 0.2))
    env[:200] *= np.linspace(0, 1, 200)
    rel = int(0.08 * SR)
    env[-rel:] *= np.linspace(1, 0, rel)
    return np.tanh(s * env * drive) * 0.75


def riser(dur, f0=180, f1=1400):
    n = int(dur * SR)
    tt = t_axis(n)
    env = (tt / dur) ** 2.5
    sweep = np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, n)) / SR)
    nz = filt(noise(n), "highpass", 1800)
    return (0.35 * sweep + 0.25 * nz) * env


def reverse_cymbal(dur):
    n = int(dur * SR)
    tt = t_axis(n)
    return filt(noise(n), "highpass", 4500) * (np.exp((tt - dur) / (dur * 0.35))) * 0.45


def boom(dur=3.0, f0=110, f1=30, drive=4.0):
    n = int(dur * SR)
    tt = t_axis(n)
    f = f1 + (f0 - f1) * np.exp(-tt / 0.35)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 1.0)
    return np.tanh(s * drive) * 0.9


def crash(dur=2.2):
    n = int(dur * SR)
    tt = t_axis(n)
    return filt(noise(n), "highpass", 3000) * np.exp(-tt / 0.7) * 0.4


def pad(freqs, dur):
    n = int(dur * SR)
    tt = t_axis(n)
    s = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.0, 0.12):
            ff = f * 2 ** (det / 12)
            s += 2 * ((tt * ff) % 1.0) - 1
    s = filt(s / (len(freqs) * 3), "lowpass", 1400)
    env = np.minimum(1, tt / 0.08) * np.exp(-tt / (dur * 0.6))
    return s * env * 0.5


# ---------------------------------------------------------------- efectos
def whoosh(dur=0.6):
    n = int(dur * SR)
    tt = t_axis(n)
    env = np.sin(np.pi * tt / dur) ** 2
    return filt(noise(n), "bandpass", [500, 3000], 2) * env * 0.5


def womp():
    n = int(0.6 * SR)
    tt = t_axis(n)
    f = 520 * np.exp(-tt / 0.25) + 120
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.3) * 0.35


def thud(g=1.0):
    n = int(0.35 * SR)
    tt = t_axis(n)
    f = 40 + 90 * np.exp(-tt / 0.02)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.12)
    s += filt(noise(n), "lowpass", 900) * np.exp(-tt / 0.03) * 0.4
    return s * 0.8 * g


def blip(f, dur=0.07):
    n = int(dur * SR)
    tt = t_axis(n)
    return np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.03) * 0.25


def bonk():
    n = int(0.5 * SR)
    tt = t_axis(n)
    s = np.sin(2 * np.pi * 880 * tt) + 0.5 * np.sin(2 * np.pi * 1320 * tt)
    return s * np.exp(-tt / 0.09) * 0.3


def stamp():
    n = int(0.25 * SR)
    tt = t_axis(n)
    s = np.sign(np.sin(2 * np.pi * 98 * tt)) * np.exp(-tt / 0.07)
    return filt(s, "lowpass", 900) * 0.35


def heartbeat():
    n = int(0.6 * SR)
    tt = t_axis(n)
    out = np.zeros(n)
    for d, g in ((0.0, 1.0), (0.17, 0.7)):
        m = tt >= d
        x = tt[m] - d
        out[m] += np.sin(2 * np.pi * (48 + 30 * np.exp(-x / 0.02)) * x) * np.exp(-x / 0.09) * g
    return np.tanh(out * 2.2) * 0.9


def reverb(sig, wet=0.25, length=2.2, seed=1):
    r = np.random.default_rng(seed)
    n = int(length * SR)
    tt = t_axis(n)
    ir = r.standard_normal(n) * np.exp(-tt / 0.45)
    ir = filt(ir, "lowpass", 5000, 2)
    ir /= np.sqrt(np.sum(ir ** 2))
    return sig + wet * ss.fftconvolve(sig, ir)[: len(sig)]


# ---------------------------------------------------------------- composición
RIFF_A = [0, None, 0, 3, None, 0, 7, None, 5, None, 3, None, 2, None, 3, None]
RIFF_B = [0, None, 0, 3, None, 0, 10, None, 7, None, 5, None, 3, 2, 0, None]
E1, G1, D2, B1 = 41.2, 49.0, 73.4, 61.7


def build():
    drums = np.zeros(N)
    bells = np.zeros(N)
    bass = np.zeros(N)
    drop_drums = np.zeros(N)
    drop_bells = np.zeros(N)
    drop_bass = np.zeros(N)
    sfx = np.zeros(N)

    # Parte A: 7 compases antes de que Disciplina caiga (un poco apagada)
    for bar in range(7):
        b0 = G0 + bar * BAR
        for st in range(16):
            t = b0 + st * STEP
            if st in (0, 6, 10):
                add(drums, t, kick(), 0.9 if bar >= 2 else 0.6)
            if bar >= 1 and st in (4, 12):
                add(drums, t, clap(), 0.8)
            if st % 2 == 0:
                add(drums, t, hat(), 0.9 if st % 4 == 2 else 0.5)
            if bar >= 2:
                riff = RIFF_A if bar % 2 == 0 else RIFF_B
                if riff[st] is not None:
                    add(bells, t, cowbell(riff[st]), 1.0)
        if bar % 2 == 0:
            add(bass, b0, bass808(E1, 10 * STEP, glide_to=G1), 0.8)
            add(bass, b0 + 10 * STEP, bass808(G1, 6 * STEP), 0.8)
        else:
            add(bass, b0, bass808(E1, 8 * STEP), 0.8)
            add(bass, b0 + 8 * STEP, bass808(D2, 4 * STEP), 0.7)
            add(bass, b0 + 12 * STEP, bass808(B1, 4 * STEP), 0.7)

    part_a = drums + reverb(bells, 0.3) + bass
    part_a = filt(part_a, "lowpass", 3800)
    # se corta seco cuando Disciplina cae
    k = int(CUT * SR)
    fade = int(0.04 * SR)
    part_a[k:k + fade] *= np.linspace(1, 0, fade)
    part_a[k + fade:] = 0

    # Drop: 2 compases con aura (más pesado y brillante)
    for bar in range(2):
        b0 = DROP + bar * BAR
        for st in range(16):
            t = b0 + st * STEP
            if st in (0, 3, 6, 10):
                add(drop_drums, t, kick(1.3), 1.0)
            if st in (4, 12):
                add(drop_drums, t, clap(), 1.0)
            add(drop_drums, t, hat(open_=(st % 8 == 6)), 1.0 if st % 2 == 0 else 0.6)
            riff = RIFF_A if bar == 0 else RIFF_B
            if riff[st] is not None:
                add(drop_bells, t, cowbell(riff[st]), 1.2)
                add(drop_bells, t, cowbell(riff[st] + 12), 0.45)
        add(drop_bass, b0, bass808(E1, 10 * STEP, drive=4.5, glide_to=G1), 1.0)
        add(drop_bass, b0 + 10 * STEP, bass808(G1 if bar == 0 else B1, 6 * STEP, drive=4.5), 1.0)
    part_drop = drop_drums + reverb(drop_bells, 0.35) + drop_bass
    k = int(FINISH * SR)
    part_drop[k:] = 0

    # Tensión: latidos + subida hacia el drop
    tension = np.zeros(N)
    for h in HEART:
        add(tension, h, heartbeat(), 1.0)
    add(tension, CUT + 0.3, riser(DROP - CUT - 0.3), 0.8)
    add(tension, DROP - 1.0, reverse_cymbal(1.0), 1.0)
    add(tension, DROP, boom(2.0, 120, 35, 5.0), 0.9)
    add(tension, DROP, crash(1.5), 0.6)

    # Final: golpe de aura + pad de acorde mi menor
    final = np.zeros(N)
    add(final, FINISH - 0.9, riser(0.9, 300, 2000), 0.6)
    add(final, FINISH, boom(3.5, 130, 28, 5.5), 1.1)
    add(final, FINISH, crash(2.5), 0.8)
    add(final, FINISH, pad([164.8, 196.0, 246.9, 329.6], DUR - FINISH), 0.9)
    add(final, FINISH, cowbell(0, 1.0) + 0.6 * cowbell(7, 1.0), 0.9)
    final = reverb(final, 0.5, 3.0, seed=4)

    # Efectos de la historia
    add(sfx, 0.0, boom(1.2, 90, 32, 3.0), 0.7)
    add(sfx, RUN_START, whoosh(), 0.8)
    add(sfx, SLEEP_SIT, womp(), 1.0)
    add(sfx, SLEEP_LIE + 0.15, thud(0.6), 1.0)
    add(sfx, X_PEREZA, stamp(), 1.0)
    add(sfx, PHONE + 0.15, blip(1320), 1.0)
    add(sfx, PHONE + 0.26, blip(1760), 1.0)
    add(sfx, X_PHONE, stamp(), 1.0)
    add(sfx, EGO_TRIP, whoosh(0.4), 0.8)
    add(sfx, EGO_LAND, thud(1.2), 1.0)
    add(sfx, EGO_LAND, crash(0.5), 0.5)
    add(sfx, EGO_LAND + 0.05, bonk(), 1.0)
    add(sfx, X_EGO, stamp(), 1.0)
    add(sfx, KNEEL, thud(1.0), 1.0)
    add(sfx, DROP + 0.05, whoosh(0.5), 0.6)

    mix = part_a + part_drop + tension + final + sfx
    mix = filt(mix, "highpass", 28, 2)
    # fundido al final para el bucle
    f0 = int((DUR - 0.7) * SR)
    mix[f0:] *= np.linspace(1, 0, N - f0)
    mix = np.tanh(mix / np.max(np.abs(mix)) * 1.4)
    mix /= np.max(np.abs(mix)) / 0.89

    left = mix
    right = mix.copy()
    # un poco de amplitud estéreo con la reverb
    right = 0.85 * right + 0.15 * reverb(mix, 0.6, 1.2, seed=9)
    right /= np.max(np.abs(right)) / 0.89
    return np.stack([left, right], axis=1)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "aura.wav"
    st = build()
    data = (st * 32767).astype(np.int16)
    with wave.open(out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())
    print("audio ok", out, st.shape[0] / SR, "s")
