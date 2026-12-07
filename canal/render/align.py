# Uso: python3 align.py <video>  -> añade 'words' (trozos de 1-2 palabras con tiempo real) a videos/<video>/timeline.json
import json, re, subprocess, sys
v = sys.argv[1]; d = f'videos/{v}'
tl = json.load(open(f'{d}/timeline.json'))
def silences(wav):
    r = subprocess.run(['ffmpeg', '-v', 'info', '-i', wav, '-af', 'silencedetect=noise=-33dB:d=0.11', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    return [(a, b) for a, b in zip(st, en)]
pri = lambda w: 3 if re.search(r'[.?!]$', w) else 2 if re.search(r'[:;]$', w) else 1
for i, l in enumerate(tl['lines']):
    ws = l['text'].split(); dur = l['dur']
    sil = [(a, b) for a, b in silences(f'{d}/audio/l{i:02d}.wav') if a > 0.15 and b < dur - 0.05]
    bounds = [k for k, w in enumerate(ws[:-1]) if re.search(r'[,.;:?!]$', w)]
    if len(sil) < len(bounds):  # elegir los límites más importantes
        bounds = sorted(sorted(bounds, key=lambda k: (-pri(ws[k]), k))[:len(sil)])
    if len(sil) > len(bounds): sil = sorted(sorted(sil, key=lambda s: -(s[1] - s[0]))[:len(bounds)])
    wt = lambda w: len(re.sub(r'[^\wáéíóúüñÁÉÍÓÚÑ]', '', w)) + 1.2
    t0s, t1s, seg0 = [], [], 0
    segs = []; prev = 0; start = 0.0
    for k, s in zip(bounds, sil): segs.append((prev, k + 1, start, s[0])); prev = k + 1; start = s[1]
    segs.append((prev, len(ws), start, dur))
    times = [0.0] * len(ws)
    for a, b, ts, te in segs:
        tot = sum(wt(w) for w in ws[a:b]); acc = 0
        for k in range(a, b): times[k] = ts + (te - ts) * acc / tot; acc += wt(ws[k])
    out, cur = [], []
    for k, w in enumerate(ws):
        cur.append({'w': w, 's': l['start'] + times[k]})
        if len(cur) >= 2 or re.search(r'[,.;:?!]$', w) or len(' '.join(x['w'] for x in cur)) > 13: out.append(cur); cur = []
    if cur: out.append(cur)
    l['words'] = out
    print(i, 'pausas', len(sil), 'límites', len(bounds))
json.dump(tl, open(f'{d}/timeline.json', 'w'), ensure_ascii=False, indent=1)
