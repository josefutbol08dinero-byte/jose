import json, re, subprocess, numpy as np, wave
SR = 44100
text = "Este policía de tránsito descubrió algo que nadie en la ciudad quería creer."
OFF = 0.35
e = subprocess.run(['ffmpeg', '-i', 'voz.wav', '-af', 'silencedetect=noise=-38dB:d=0.08', '-f', 'null', '-'], capture_output=True, text=True).stderr
D = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'voz.wav'], capture_output=True, text=True).stdout)
ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', e)]; se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', e)]
a = se[0] if ss and ss[0] < 0.05 else 0.0
b = ss[-1] if ss and ss[-1] > D - 0.6 else D
syl = lambda w: max(1, len(re.findall(r'[aeiouáéíóúü]+', w.lower())))
ws = text.split(); tot = sum(syl(w) + 0.3 for w in ws); t = a; words = []
for w in ws:
    d = (b - a) * (syl(w) + 0.3) / tot; words.append({'w': w, 's': round(OFF + t, 3), 'e': round(OFF + t + d, 3)}); t += d
json.dump({'off': OFF, 'words': words}, open('words.json', 'w'), ensure_ascii=False, indent=1)
print(a, b, D)
# sonido del taxi que pasa (motor + viento con efecto doppler), pico cuando cruza frente a la cámara
N = int(5.0 * SR); tt = np.arange(N) / SR
tp = 67 / 30.0
x = (tt - tp) * 19.0  # m relativos (19 m/s)
dist = np.sqrt(x ** 2 + 2.0 ** 2)
vr = 19.0 * x / dist
dop = 343 / (343 + vr)
amp = 1 / (dist ** 1.25); amp /= amp.max()
ph = np.cumsum(2 * np.pi * 62 * dop / SR)
eng = np.sin(ph) * 0.5 + np.sin(2 * ph) * 0.3 + np.sin(3.1 * ph) * 0.15
rng = np.random.default_rng(3)
nz = rng.standard_normal(N)
k = np.exp(-np.arange(200) / 25.0); k /= k.sum()
nz = np.convolve(nz, k, 'same')
wind = nz * (0.6 + 0.4 * np.abs(np.sin(tt * 40)))
sig = (eng * 0.55 + wind * 1.4) * amp
pan = np.clip(x / 8, -1, 1)
L = sig * (1 - 0.6 * np.maximum(pan, 0)); R = sig * (1 + 0.6 * np.minimum(pan, 0))
st = np.stack([L, R], 1); st /= np.abs(st).max(); st *= 0.6
with wave.open('taxi.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
print('ok')
