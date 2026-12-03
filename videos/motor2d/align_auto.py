# Alineación automática sin transcriptor: pausas de la voz = límites de frase; dentro de cada frase, tiempo proporcional a los caracteres.
# uso: python3 align_auto.py <dir> <pausa_entre_secciones> [--test]  (usa <dir>/guion.txt y <dir>/voz_original.wav)
import json, sys, re, wave, numpy as np
D = sys.argv[1]; PAUSE = float(sys.argv[2])
paras = [p.strip() for p in open(f'{D}/guion.txt', encoding='utf8').read().strip().split('\n') if p.strip()]
w = wave.open(f'{D}/voz_original.wav'); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float)
H = int(sr * .01); n = len(x) // H; rms = np.sqrt((x[:n * H].reshape(n, H) ** 2).mean(1)); thr = max(rms.max() * .03, 40)
sp = rms > thr
# regiones de habla separadas por silencios >= 120 ms
segs = []; i = 0
while i < n:
    if sp[i]:
        j = i
        while j < n and (sp[j] or (j + 1 < n and sp[j + 1:j + 13].any())): j += 1
        segs.append([i * .01, j * .01]); i = j
    else: i += 1
# frases del guion: cortar tras . ? ! , : ;
words = []; phr = []  # phr: lista de índices de palabra por frase, con fuerza del límite
for pi, p in enumerate(paras):
    for t in p.split():
        words.append((t, pi))
        if re.search(r'[.?!…]$', t): phr.append((len(words), 2))
        elif re.search(r'[,:;]$', t): phr.append((len(words), 1))
phr[-1] = (len(words), 2)
# DP: asignar palabras consecutivas a cada segmento de habla (los finales de frase "." obligan a cortar; cortar fuera de puntuación penaliza)
ch = np.array([len(t.strip('.,:;?!¿¡')) + 1.5 for t, _ in words]); cs = np.concatenate([[0], np.cumsum(ch)])
rate = sum(e - s_ for s_, e in segs) / cs[-1]
endk = {}  # índice de corte (1..N) -> fuerza
for b_, st in phr: endk[b_] = st
NW = len(words); INF = 1e18; S = len(segs)
f = np.full((S + 1, NW + 1), INF); bk = np.zeros((S + 1, NW + 1), int); f[0][0] = 0
for s_ in range(1, S + 1):
    d = segs[s_ - 1][1] - segs[s_ - 1][0]
    for b_ in range(s_, NW + 1):
        for a_ in range(max(0, b_ - 70), b_):
            if f[s_ - 1][a_] >= INF: continue
            if any(endk.get(k) == 2 for k in range(a_ + 1, b_)): continue
            c = f[s_ - 1][a_] + (d - rate * (cs[b_] - cs[a_])) ** 2 + (0 if b_ in endk else 4.0)
            if c < f[s_][b_]: f[s_][b_] = c; bk[s_][b_] = a_
cut_ = [NW]
for s_ in range(S, 0, -1): cut_.append(bk[s_][cut_[-1]])
cut_ = cut_[::-1]; groups = list(zip(cut_[:-1], cut_[1:]))
pairs = []
for (a, b), (s0, s1) in zip(groups, segs):
    ws = words[a:b]; wt = ch[a:b]; c = np.concatenate([[0], np.cumsum(wt)]) / wt.sum()
    pairs += [(s0 + (s1 - s0) * c[i], s0 + (s1 - s0) * c[i + 1]) for i in range(len(ws))]
assert len(pairs) == len(words)
if '--test' in sys.argv:
    ref = np.array([float(v.split(',')[0]) / 10 for v in open('/home/user/jose/videos/playstation/align.py').read().split('RAW = """')[1].split('"""')[0].split() if ',' in v])
    print('frases', len(groups), 'segmentos', len(segs)); sys.exit()
first = [next(i for i, (_, p) in enumerate(words) if p == k) for k in range(len(paras))]
cuts = [(pairs[i - 1][1] + pairs[i][0]) / 2 for i in first[1:]]
segsA, prev = [], 0
for c in cuts:
    i = int(c * sr); segsA += [x[prev:i].astype(np.int16), np.zeros(int(PAUSE * sr), dtype=np.int16)]; prev = i
segsA.append(x[prev:].astype(np.int16)); segsA.append(np.zeros(int(.9 * sr), dtype=np.int16)); y = np.concatenate(segsA)
o = wave.open(f'{D}/voz.wav', 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(y.tobytes()); o.close()
shift = lambda t: t + PAUSE * sum(1 for c in cuts if t > c)
out = [{"text": t, "start": round(shift(a), 3), "end": round(shift(b), 3), "para": p} for (t, p), (a, b) in zip(words, pairs)]
ps = [0.0] + [round(c + PAUSE * (k + .5), 3) for k, c in enumerate(cuts)]
open(f'{D}/words.js', 'w').write('const WORDS=' + json.dumps(out, ensure_ascii=False) + ';\nconst PARAS=' + json.dumps(ps) + ';\n')
print('duración', round(len(y) / sr, 2), 'frases', len(groups), 'segmentos', len(segs)); print(ps)
