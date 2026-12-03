import sys, numpy as np, wave
w = wave.open(sys.argv[1]); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)/32768
fr = int(0.04*sr); hop = int(0.02*sr); f0s=[]; voiced=0; tot=0
for i in range(0, len(x)-fr, hop):
    seg = x[i:i+fr]*np.hanning(fr); tot+=1
    if np.sqrt((seg**2).mean()) < 0.02: continue
    ac = np.correlate(seg, seg, 'full')[fr-1:]
    lo, hi = int(sr/400), int(sr/70)
    k = lo + np.argmax(ac[lo:hi])
    if ac[k] > 0.35*ac[0]:
        f0s.append(sr/k); voiced+=1
f0s=np.array(f0s)
print(f'{sys.argv[1].split("/")[-1]}: F0 mediana {np.median(f0s):.0f} Hz, p10 {np.percentile(f0s,10):.0f}, p90 {np.percentile(f0s,90):.0f}, voz activa {voiced/tot:.0%}')
