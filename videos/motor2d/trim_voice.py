# uso: python3 trim_voice.py <dir>  -> <dir>/voz_raw.wav -> <dir>/voz_original.wav (silencios largos recortados a 0.2 s)
import wave, sys, numpy as np
D = sys.argv[1]; w = wave.open(f'{D}/voz_raw.wav'); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float)
H = int(sr * .01); n = len(x) // H; rms = np.sqrt((x[:n * H].reshape(n, H) ** 2).mean(1)); sp = rms > max(rms.max() * .03, 40)
out = []; i = 0
while i < n:
    j = i
    while j < n and sp[j] == sp[i]: j += 1
    seg = x[i * H:j * H]; out.append(seg if sp[i] else seg[:min(len(seg), 20 * H)]); i = j
y = np.concatenate(out); o = wave.open(f'{D}/voz_original.wav', 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(y.astype(np.int16).tobytes()); o.close(); print(D, round(len(y) / sr, 1))
