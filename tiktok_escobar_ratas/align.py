"""Tiempos por palabra a partir del audio de Fish Audio (sin ASR de pago): sílabas + silencios detectados."""
import json, re, subprocess, wave
segs = json.load(open('narracion.json'))
def syl(w):
    n = len(re.findall(r'[aeiouáéíóúü]+', w.lower())); return max(n, 1)
def silences(path, dur):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', 'silencedetect=n=-38dB:d=0.11', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', o)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', o)]
    sil = []
    for i, a in enumerate(st):
        b = en[i] if i < len(en) else dur
        sil.append((a, b))
    return sil
durs, timing = [], []
for k, text in enumerate(segs):
    src = f'fish/seg_{k}.wav'; out = f'audio/seg_{k}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-ar', '44100', '-ac', '1',
                    '-af', 'aecho=0.8:0.55:70|140:0.22|0.12,acompressor=threshold=-18dB:ratio=3,volume=1.6', out], check=True)
    with wave.open(out) as w: dur = w.getnframes() / w.getframerate()
    sil = silences(src, dur)
    lead = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    tail = sil[-1][0] if sil and sil[-1][1] >= dur - 0.05 else dur
    inner = [s for s in sil if s[0] > lead + 0.05 and s[1] < tail - 0.05]
    # eje de "tiempo hablado" (sin silencios internos)
    pos = lead; segsp = []
    for a, b in inner: segsp.append((pos, a)); pos = b
    segsp.append((pos, tail))
    Ts = sum(b - a for a, b in segsp)
    def real(sp):                                                   # tiempo hablado -> tiempo real
        acc = 0.0
        for a, b in segsp:
            if sp <= acc + (b - a) + 1e-9: return a + (sp - acc)
            acc += b - a
        return tail
    toks = text.split()
    wts = [syl(w) for w in toks]; tot = sum(wts)
    cum = [0]; 
    for w in wts: cum.append(cum[-1] + w)
    bounds = [(cum[i + 1] / tot) for i, w in enumerate(toks[:-1]) if w[-1] in '.,:?…!']
    # silencios internos en coordenadas de tiempo hablado
    sps = []; acc = 0.0
    for i in range(len(segsp) - 1): acc += segsp[i][1] - segsp[i][0]; sps.append(acc)
    anchors = [(0.0, 0.0)]; used = set()
    for sp in sps:
        best = min((abs(b * Ts - sp), j) for j, b in enumerate(bounds) if j not in used) if len(used) < len(bounds) else None
        if best and best[0] < 1.3: used.add(best[1]); anchors.append((bounds[best[1]], sp / Ts))
    anchors.append((1.0, 1.0)); anchors.sort()
    def warp(f):
        for (f0, g0), (f1, g1) in zip(anchors, anchors[1:]):
            if f <= f1: return g0 + (g1 - g0) * ((f - f0) / (f1 - f0 + 1e-9))
        return 1.0
    ws = [{'w': w, 't': round(real(warp(cum[i] / tot) * Ts), 3)} for i, w in enumerate(toks)]
    durs.append(dur); timing.append(ws)
json.dump({'durs': durs, 'words': timing}, open('audio/timing.json', 'w'), ensure_ascii=False, indent=1)
print([round(d, 2) for d in durs], round(sum(durs), 1))
