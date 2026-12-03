import json, subprocess
T = json.load(open('audio/timing.json')); D = T['durs']
PAD, VD = 0.35, 0.12
starts, acc = [], 0.0
for d in D: starts.append(acc); acc += d + PAD
total = acc + 0.4
ins, fl = [], []
for i, d in enumerate(D):
    ins += ['-i', f'audio/seg_{i}.wav']
    ms = int((starts[i] + VD) * 1000)
    fl.append(f'[{i}:a]adelay={ms}|{ms}[v{i}]')
n = len(D)
# bajo ambiental + golpes en la escena 4 (giro) y en el sello NO LO HIZO
ins += ['-f', 'lavfi', '-i', f'sine=f=55:d={total}', '-f', 'lavfi', '-i', f'sine=f=82.4:d={total}', '-f', 'lavfi', '-i', 'sine=f=48:d=0.7']
w = {x['w'].strip('.,').lower(): x['t'] for x in T['words'][6]}
hit1 = int((starts[3] + 0.05) * 1000); hit2 = int((starts[6] + 0.45) * 1000); hit0 = 0
fl.append(f'[{n}:a]volume=0.05[d1];[{n+1}:a]volume=0.03,tremolo=f=0.25:d=0.5[d2];[d1][d2]amix=inputs=2:normalize=0,lowpass=f=200[drone]')
fl.append(f'[{n+2}:a]afade=t=out:st=0.05:d=0.65,volume=0.8,asplit=3[h1][h2][h3]')
fl.append(f'[h1]adelay={hit1}|{hit1}[a1];[h2]adelay={hit2}|{hit2}[a2];[h3]adelay=150|150[a3]')
vs = ''.join(f'[v{i}]' for i in range(n))
fl.append(f'{vs}amix=inputs={n}:normalize=0[voz]')
fl.append('[voz][drone][a1][a2][a3]amix=inputs=5:normalize=0,alimiter=limit=0.95[out]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[out]', '-t', str(total), '-c:a', 'aac', '-b:a', '192k', 'audio_mix.m4a'], check=True)
print('audio ok', round(total, 1))
