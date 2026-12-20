"""Pista de la réplica 'Escaleras': intro tensa -> drop phonk en 8,4 s -> foco + golpe de aura.
Incluye pasos sincronizados con cada escalón, caídas, ronquido y despertar. Sin voces."""
import importlib.util
import os
import sys
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from timeline import *  # noqa: E402

spec = importlib.util.spec_from_file_location("synth", os.path.join(HERE, "..", "..", "ejemplo", "audio.py"))
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

SR = S.SR
N = int(SR * DUR)
add, filt, noise, t_axis = S.add, S.filt, S.noise, S.t_axis


def step_tap(g=1.0, bright=1.0):
    n = int(0.12 * SR)
    tt = t_axis(n)
    s = np.sin(2 * np.pi * (90 + 60 * np.exp(-tt / 0.01)) * tt) * np.exp(-tt / 0.035)
    s += filt(noise(n), "bandpass", [800, 3500 * bright], 2) * np.exp(-tt / 0.012) * 0.5
    return s * 0.35 * g


def crunch():
    n = int(0.35 * SR)
    tt = t_axis(n)
    s = filt(noise(n), "bandpass", [300, 2500], 2) * np.exp(-tt / 0.06)
    s += np.sin(2 * np.pi * 70 * tt) * np.exp(-tt / 0.08)
    return np.tanh(s * 2.5) * 0.45


def snore(dur=1.0):
    n = int(dur * SR)
    tt = t_axis(n)
    env = np.sin(np.pi * tt / dur) ** 2
    buzz = np.sign(np.sin(2 * np.pi * 55 * tt)) * 0.4 + filt(noise(n), "lowpass", 600) * 0.6
    return filt(buzz, "lowpass", 700) * env * 0.35


def ding():
    n = int(1.2 * SR)
    tt = t_axis(n)
    return (np.sin(2 * np.pi * 1568 * tt) + 0.5 * np.sin(2 * np.pi * 2349 * tt)) * np.exp(-tt / 0.35) * 0.22


def clunk():
    n = int(0.6 * SR)
    tt = t_axis(n)
    s = np.sin(2 * np.pi * (60 + 140 * np.exp(-tt / 0.01)) * tt) * np.exp(-tt / 0.15)
    s += filt(noise(n), "bandpass", [1500, 6000], 2) * np.exp(-tt / 0.01) * 0.8
    return np.tanh(s * 2) * 0.8


def crossings(keys, t0=0.0, t1=DUR, fps=200):
    """Instantes en que el personaje cruza un escalón entero (para los pasos)."""
    out, prev = [], interp(keys, t0)
    for i in range(1, int((t1 - t0) * fps)):
        t = t0 + i / fps
        k = interp(keys, t)
        if int(k) != int(prev):
            out.append((t, k > prev))
        prev = k
    return out


RIFF = [0, None, 0, 3, None, 0, 7, None, 5, None, 3, None, 2, None, 3, None]
RIFF2 = [0, None, 0, 3, None, 0, 10, None, 7, None, 5, None, 3, 2, 0, None]
E1, G1, B1, D2 = 41.2, 49.0, 61.7, 73.4
STEP16 = BAR / 16


def build():
    intro, drop, outro, sfx = (np.zeros(N) for _ in range(4))

    # Intro (antes del drop): kick suave, hats, cencerro apagado
    for bar in range(5):
        b0 = G0 + bar * BAR
        for st in range(16):
            t = b0 + st * STEP16
            if t >= DROP:
                break
            if st in (0, 10):
                add(intro, t, S.kick(0.8), 0.55)
            if st in (4, 12):
                add(intro, t, S.clap(), 0.35)
            if st % 2 == 0:
                add(intro, t, S.hat(), 0.4)
            r = RIFF if bar % 2 == 0 else RIFF2
            if r[st] is not None:
                add(intro, t, S.cowbell(r[st]), 0.55)
        if b0 < DROP:
            add(intro, max(b0, 0), S.bass808(E1, min(BAR * 0.6, DROP - max(b0, 0)), drive=1.5), 0.45)
    intro = S.filt(S.reverb(intro, 0.3), "lowpass", 1800)
    add(intro, DROP - 1.2, S.riser(1.2, 200, 1600), 0.7)
    k = int(DROP * SR)
    intro[k:] = 0

    # Drop pesado (aura) hasta el foco
    nb = int(np.ceil((SPOT - DROP) / BAR))
    for bar in range(nb):
        b0 = DROP + bar * BAR
        for st in range(16):
            t = b0 + st * STEP16
            if t >= SPOT:
                break
            if st in (0, 3, 6, 10):
                add(drop, t, S.kick(1.3), 1.0)
            if st in (4, 12):
                add(drop, t, S.clap(), 0.9)
            add(drop, t, S.hat(open_=(st % 8 == 6)), 0.9 if st % 2 == 0 else 0.5)
            r = RIFF if bar % 2 == 0 else RIFF2
            if r[st] is not None:
                add(drop, t, S.cowbell(r[st]), 1.15)
                add(drop, t, S.cowbell(r[st] + 12), 0.4)
        add(drop, b0, S.bass808(E1, 10 * STEP16, drive=4.5, glide_to=G1), 1.0)
        add(drop, b0 + 10 * STEP16, S.bass808(G1 if bar % 2 == 0 else B1, 6 * STEP16, drive=4.5), 1.0)
    add(drop, DROP, S.boom(2.0, 120, 34, 5.0), 0.9)
    add(drop, DROP, S.crash(1.5), 0.6)
    drop = S.reverb(drop, 0.2)
    k = int(SPOT * SR)
    drop[k:k + 400] *= np.linspace(1, 0, 400)
    drop[k + 400:] = 0

    # Foco + aura final: golpe, acorde y 808 a medio tiempo
    add(outro, SPOT, clunk(), 1.0)
    add(outro, SPOT, S.boom(3.0, 130, 28, 5.5), 1.1)
    add(outro, SPOT, S.crash(2.4), 0.7)
    add(outro, SPOT, S.pad([164.8, 196.0, 246.9, 329.6], DUR - SPOT), 0.8)
    for i, st in enumerate([0, 6, 10]):
        add(outro, SPOT + st * STEP16 * 2, S.cowbell(RIFF[st] or 0, 0.9), 0.7)
    add(outro, SPOT + BAR / 2, S.bass808(E1, BAR, drive=3.5), 0.8)
    outro = S.reverb(outro, 0.45, 3.0, seed=5)

    # Pasos sincronizados con los escalones
    for keys, g, br in ((K_DIS, 0.8, 1.0), (K_OBS, 0.9, 1.3), (K_MOT, 0.7, 0.9)):
        for t, up in crossings(keys):
            add(sfx, t, step_tap(g if up else g * 1.4, br), 1.0)
    # caídas de Motivación: golpes rodando
    for a, b in MOT_FALLS:
        n = 3 if b - a < 0.8 else 6
        for j in range(n):
            add(sfx, a + (b - a) * j / n, S.thud(0.7 if n == 3 else 0.9), 0.8)
        add(sfx, a, S.whoosh(0.4), 0.6)
    # Obsesión se rompe
    for t in (OBS_DROP1, OBS_DROP2):
        add(sfx, t, crunch(), 1.0)
    add(sfx, OBS_SLUMP, S.thud(0.8), 0.9)
    # ronquido, despertar
    for j in range(2):
        add(sfx, MOT_SLEEP + j * 1.1, snore(1.0), 1.0)
    add(sfx, MOT_WAKE, ding(), 1.0)
    add(sfx, MOT_WAKE, S.whoosh(0.35), 0.7)
    add(sfx, 0.0, S.boom(1.0, 90, 32, 3.0), 0.6)

    mix = intro + drop + outro + sfx
    mix = filt(mix, "highpass", 28, 2)
    f0 = int((DUR - 0.6) * SR)
    mix[f0:] *= np.linspace(1, 0, N - f0)
    mix = np.tanh(mix / np.max(np.abs(mix)) * 1.4)
    mix /= np.max(np.abs(mix)) / 0.89
    right = 0.85 * mix + 0.15 * S.reverb(mix, 0.6, 1.2, seed=9)
    right /= np.max(np.abs(right)) / 0.89
    return np.stack([mix, right], axis=1)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "sonido.wav"
    st = build()
    with wave.open(out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
    print("audio ok", out)
