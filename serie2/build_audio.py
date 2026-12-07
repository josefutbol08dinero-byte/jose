"""Audio limpio: SOLO la voz original de Fish Audio, sin música, sin eco, sin efectos."""
import json, subprocess
T = json.load(open('audio/timing.json')); D = T['durs']
import os
PAD, VD = float(os.environ.get('VOICE_PAD', 0.5)), float(os.environ.get('VOICE_DELAY', 0.12))
starts, acc = [], 0.0
for d in D: starts.append(acc); acc += d + PAD
total = acc + 0.4
ins, fl = [], []
for i in range(len(D)):
    ins += ['-i', f'audio/seg_{i}.wav']          # audio original, sin tocar
    ms = int((starts[i] + VD) * 1000)
    fl.append(f'[{i}:a]aresample=44100,adelay={ms}|{ms}[v{i}]')
n = len(D)
fl.append(''.join(f'[v{i}]' for i in range(n)) + f'amix=inputs={n}:normalize=0[out]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[out]', '-t', str(total), '-c:a', 'aac', '-b:a', '192k', 'audio_mix.m4a'], check=True)
print('audio limpio ok', round(total, 1))
