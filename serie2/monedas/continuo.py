"""Voz continua: recorta el silencio final de cada toma y actualiza las duraciones (sin pausas entre escenas)."""
import json, subprocess, wave, shutil, os
T = json.load(open('audio/timing.json'))
if not os.path.exists('audio/timing_orig.json'): shutil.copy('audio/timing.json', 'audio/timing_orig.json')
T = json.load(open('audio/timing_orig.json')); new = []
for i, d in enumerate(T['durs']):
    src = f'audio/seg_{i}.wav'
    if not os.path.exists(f'audio/seg_{i}_orig.wav'): shutil.copy(src, f'audio/seg_{i}_orig.wav')
    o = f'audio/seg_{i}_orig.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', o, '-af', 'areverse,silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.02,areverse', '-c:a', 'pcm_s16le', src], check=True)
    with wave.open(src) as w: new.append(w.getnframes() / w.getframerate())
T['durs'] = new; json.dump(T, open('audio/timing.json', 'w'), ensure_ascii=False)
print([round(x, 2) for x in new], round(sum(new), 2))
