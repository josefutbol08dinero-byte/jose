"""Uso: python3 make_voice.py <video>   -> videos/<video>/{audio/,voz.mp3,timeline.json} a partir de guion.txt (1 frase-escena por línea)"""
import json, subprocess, os, sys
V = sys.argv[1]; VOICE = "53042fcee6b84e138e72db017d9e50a6"  # voz "Esqueleto" elegida
d = f'videos/{V}'; os.makedirs(f'{d}/audio', exist_ok=True)
lines = [l.strip() for l in open(f'{d}/guion.txt', encoding='utf8') if l.strip()]
tl = []; t0 = 0.0; gap = 0.28
for i, t in enumerate(lines):
    mp3 = f'{d}/audio/l{i:02d}.mp3'; wav = f'{d}/audio/l{i:02d}.wav'
    if not os.path.exists(mp3):
        json.dump({"text": t, "reference_id": VOICE, "format": "mp3"}, open('/tmp/req.json', 'w'))
        r = subprocess.run(['curl', '-s', '-m', '120', '-X', 'POST', 'https://api.fish.audio/v1/tts', '-H', 'Content-Type: application/json', '-H', 'model: s2.1-pro-free', '-d', '@/tmp/req.json', '-o', mp3, '-w', '%{http_code}'], capture_output=True, text=True)
        print(i, r.stdout)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp3, '-ar', '44100', '-ac', '1', '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse', wav])
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav]))
    tl.append({"text": t, "start": round(t0, 3), "dur": round(dur, 3)}); t0 += dur + gap
json.dump({"lines": tl, "total": round(t0, 3)}, open(f'{d}/timeline.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(gap), f'{d}/gap.wav'])
with open(f'{d}/list.txt', 'w') as f:
    for i in range(len(lines)): f.write(f"file 'audio/l{i:02d}.wav'\nfile 'gap.wav'\n")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{d}/list.txt', '-c:a', 'libmp3lame', '-q:a', '2', f'{d}/voz.mp3'])
print([(x['start'], x['dur']) for x in tl], t0)
