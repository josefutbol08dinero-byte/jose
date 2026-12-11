"""Generate a cinematic ambient soundtrack for a reel (no samples, pure synthesis).

Usage: python3 audio.py --scene amanecer --duration 20 --seed 1 --out x.wav
"""
import argparse
import math
import wave

import numpy as np

SR = 44100

# chord progressions (MIDI notes) per scene mood
PROGRESSIONS = {
    "amanecer":    [[48, 55, 64, 67, 71], [45, 52, 60, 64, 67], [41, 48, 57, 60, 64], [43, 50, 59, 62, 67]],   # Cmaj7 Am7 Fmaj7 G
    "noche":       [[50, 57, 62, 66, 69], [47, 54, 59, 62, 66], [43, 50, 55, 59, 62], [45, 52, 57, 61, 64]],   # D Bm G A
    "tormenta":    [[45, 52, 57, 60, 64], [41, 48, 53, 57, 60], [43, 50, 55, 59, 62], [40, 47, 52, 56, 59]],   # Am F G E
    "apocalipsis": [[40, 47, 52, 55, 59], [36, 43, 48, 52, 55], [38, 45, 50, 53, 57], [35, 42, 47, 51, 54]],   # Em C Dm B
}


def midi_hz(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def pad(duration, prog, rng):
    n = int(duration * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    seg = max(duration / len(prog), 3.0)
    for ci, chord in enumerate(prog * 4):
        start = ci * seg
        if start >= duration:
            break
        s0 = int(start * SR)
        s1 = min(n, int((start + seg + 2.5) * SR))
        tt = t[s0:s1] - start
        env = np.minimum(1, tt / 1.8) * np.exp(-np.maximum(tt - seg, 0) / 0.9)
        for note in chord:
            f = midi_hz(note)
            for det in (-0.12, 0.0, 0.11):          # detuned voices = width
                ph = rng.uniform(0, 2 * math.pi)
                ff = f * 2 ** (det / 12)
                out[s0:s1] += env * (np.sin(2 * math.pi * ff * tt + ph) + 0.25 * np.sin(4 * math.pi * ff * tt + ph)) * 0.05
    return out


def noise_layer(duration, rng, lp=0.02):
    n = int(duration * SR)
    x = rng.standard_normal(n)
    # one-pole low-pass via cumulative trick (exponential smoothing)
    y = np.empty(n)
    acc = 0.0
    a = lp
    for i in range(0, n, 4096):
        blk = x[i:i + 4096]
        out = np.empty_like(blk)
        for j, v in enumerate(blk):
            acc += a * (v - acc)
            out[j] = acc
        y[i:i + 4096] = out
    return y / (np.abs(y).max() + 1e-9)


def impact(duration, at=0.0, gain=0.9):
    n = int(duration * SR)
    out = np.zeros(n)
    s0 = int(at * SR)
    L = min(n - s0, int(2.5 * SR))
    tt = np.arange(L) / SR
    f = 30 + 60 * np.exp(-tt * 6)
    phase = 2 * math.pi * np.cumsum(f) / SR
    out[s0:s0 + L] = np.sin(phase) * np.exp(-tt * 2.2) * gain
    return out


def flash_times(duration):
    """Same schedule as the shader's flash()."""
    return [1.4 + k * 3.3 + 0.7 * math.sin(k * 12.9) for k in range(12) if 1.4 + k * 3.3 < duration]


def reverb(x, rng, seconds=3.2):
    L = int(seconds * SR)
    ir = rng.standard_normal(L) * np.exp(-np.arange(L) / SR * (6.9 / seconds))
    ir[0] = 1.0
    size = 1 << int(math.ceil(math.log2(len(x) + L)))
    y = np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(ir, size), size)[: len(x)]
    return 0.55 * x + 0.45 * y / (np.abs(y).max() + 1e-9) * np.abs(x).max()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scene", default="amanecer")
    ap.add_argument("--duration", type=float, required=True)
    ap.add_argument("--seed", type=float, default=1)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rng = np.random.default_rng(int(a.seed * 1000))
    d = a.duration
    prog = PROGRESSIONS.get(a.scene, PROGRESSIONS["amanecer"])

    mix = pad(d, prog, rng)
    mix += impact(d, 0.05, 0.8)
    n = len(mix)
    t = np.arange(n) / SR

    if a.scene == "tormenta":
        rain = noise_layer(d, rng, 0.35) * 0.07
        mix += rain
        for ft in flash_times(d):
            mix += impact(d, ft + 0.25, 0.7)               # thunder body
            s0 = int((ft + 0.2) * SR); L = min(n - s0, int(3 * SR))
            if L > 0:
                rumble = noise_layer((L + 2) / SR, rng, 0.01)[:L] * np.exp(-np.arange(L) / SR * 1.3) * 0.5
                mix[s0:s0 + L] += rumble
    elif a.scene == "apocalipsis":
        mix += noise_layer(d, rng, 0.01) * 0.18 * (0.6 + 0.4 * np.sin(t * 0.7))   # low wind
        mix += np.sin(2 * math.pi * 36.7 * t) * 0.08                              # drone
    elif a.scene == "noche":
        bell = np.zeros(n)
        for k in range(int(d / 2.5)):
            s0 = int((1.0 + k * 2.5) * SR); L = min(n - s0, int(3 * SR))
            if L <= 0:
                break
            tt = np.arange(L) / SR
            f = midi_hz(prog[(k // 2) % len(prog)][-1] + 12)
            bell[s0:s0 + L] += np.sin(2 * math.pi * f * tt) * np.exp(-tt * 1.8) * 0.06
        mix += bell
    else:  # amanecer: soft wind + gentle swell
        mix += noise_layer(d, rng, 0.015) * 0.06

    mix = reverb(mix, rng)
    fade = np.minimum(1, t / 0.8) * np.minimum(1, (d - t) / 1.0).clip(0, 1)
    mix *= fade
    mix = np.tanh(mix / (np.abs(mix).max() + 1e-9) * 1.3) * 0.85
    stereo = np.stack([mix, np.roll(mix, int(0.011 * SR))], axis=1)
    pcm = (stereo * 32767).astype(np.int16)
    with wave.open(a.out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


if __name__ == "__main__":
    main()
