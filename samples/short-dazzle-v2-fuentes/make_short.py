"""Build a vertical Short: timings + word captions + audio mix + browser-rendered animation.
Usage: python3 make_short.py <base_dir> <out.mp4> [stills: t1,t2,...]"""
import json, math, os, re, subprocess, sys, wave
import numpy as np
from multiprocessing import Process

BASE = os.path.abspath(sys.argv[1]); OUT = os.path.abspath(sys.argv[2])
STILLS = sys.argv[3] if len(sys.argv) > 3 else None
FPS, SR = 60, 44100
PRE, POST = 0.12, 0.25
WORKERS = 4
G = json.load(open(f"{BASE}/guion.json"))
CAPS = {  # caption text when it differs from what is spoken; "|n" = spoken syllables
    "s2": "Año 1917|9. Los submarinos alemanes hundían barcos británicos cada semana.",
    "s9": "Al final de la guerra, más de 2.000|2 barcos británicos llevaban rayas.",
}
HL = {"rayas", "ridículo", "payaso", "confundir", "torpedo", "periscopio", "engañaban", "largo", "zigzags", "chillones", "esconderse", "2.000", "1917"}

def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-af", "highpass=f=70,afftdn=nr=18:nf=-38,agate=threshold=0.008:ratio=3:attack=5:release=120",
                          "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

VO = [load(f"{BASE}/audio/{s['id']}.mp3") for s in G]
DUR = [PRE + len(v) / SR + POST for v in VO]
START = np.concatenate([[0], np.cumsum(DUR)]); TOTAL = float(START[-1])

def syl(w):
    if "|" in w: return float(w.split("|")[1])
    w = w.lower()
    if re.search(r"\d", w): return len(re.sub(r"\D", "", w)) * 2.0
    return max(1, len(re.findall(r"[aeiouáéíóúü]+", w))) + 0.3

def word_times(i):
    v = VO[i]; hop = SR // 100
    e = np.array([np.sqrt(np.mean(v[k:k + hop] ** 2)) for k in range(0, len(v) - hop, hop)])
    es = np.convolve(e, np.ones(3) / 3, "same"); voiced = es > es.max() * 0.06
    idx = np.where(voiced)[0]; s0, s1 = idx[0], idx[-1]
    gaps = []; k = s0
    while k < s1:
        if not voiced[k]:
            j = k
            while j < s1 and not voiced[j]: j += 1
            if j - k >= 12: gaps.append((k, j))
            k = j
        else: k += 1
    cap = CAPS.get(G[i]["id"], G[i]["text"])
    toks = cap.split()
    phrases = [[]]
    for tkn in toks:
        phrases[-1].append(tkn)
        if re.search(r"[,.:;…?!]$", tkn): phrases.append([])
    phrases = [p for p in phrases if p]
    big = sorted(sorted(gaps, key=lambda g: g[0] - g[1])[:len(phrases) - 1])
    if len(big) == len(phrases) - 1:
        bounds = [s0] + [x for g in big for x in g] + [s1]
        segs = [(bounds[2 * k], bounds[2 * k + 1]) for k in range(len(phrases))]
    else:  # fall back: spread phrases over whole speech by weight
        wts = [sum(syl(w) for w in p) for p in phrases]; tot = sum(wts); segs = []; a = s0
        for w in wts: b = a + (s1 - s0) * w / tot; segs.append((a, b)); a = b
    out = []
    for p, (a, b) in zip(phrases, segs):
        wts = [syl(w) for w in p]; tot = sum(wts); x = a
        for w, wt in zip(p, wts):
            disp = w.split("|")[0] + ("" if "|" not in w else re.sub(r"^[^|]*\|\d+", "", w))
            disp = re.sub(r"\|\d+", "", w)
            out.append({"w": disp.upper().strip("…"), "s": START[i] + PRE + x / 100, "e": START[i] + PRE + (x + (b - a) * wt / tot) / 100,
                        "hl": re.sub(r"[^\wáéíóúñ.]", "", disp.lower()).strip(".") in HL})
            x += (b - a) * wt / tot
    return out

def groups(words, scene_end):
    gs = []; a = 0
    while a < len(words):
        b = a + 1; chars = len(words[a]["w"])
        while b < len(words) and b - a < 3 and chars + len(words[b]["w"]) <= 15 and not re.search(r"[,.:;…?!]$", words[b - 1]["w"]):
            chars += len(words[b]["w"]); b += 1
        gs.append([a, b]); a = b
    res = []
    for k, (a, b) in enumerate(gs):
        e = words[gs[k + 1][0]]["s"] if k + 1 < len(gs) else words[b - 1]["e"] + 0.35
        res.append({"a": a, "b": b, "s": words[a]["s"] - 0.04, "e": min(e - 0.04, scene_end(words[a]["s"])) if k + 1 < len(gs) else e})
    return res

def env(i):
    v = VO[i]; n = int(math.ceil(DUR[i] * FPS)); e = np.zeros(n)
    for f in range(n):
        a = int((f / FPS - PRE) * SR)
        if 0 <= a < len(v): e[f] = np.sqrt(np.mean(v[a:a + SR // FPS] ** 2))
    e = e / (e.max() + 1e-9); sm = np.zeros_like(e); y = 0
    for k, x in enumerate(e): y += (0.55 if x > y else 0.18) * (x - y); sm[k] = y
    return sm.round(3).tolist()

def scene_end_for(tm):
    k = int(np.searchsorted(START, tm, side="right") - 1); return START[min(k + 1, len(START) - 1)]

WORDS = []
for i in range(len(G)): WORDS += word_times(i)
GROUPS = groups(WORDS, scene_end_for)
DATA = {"fps": FPS, "words": WORDS, "groups": GROUPS,
        "scenes": [{"id": s["id"], "start": float(START[i]), "dur": float(DUR[i]), "env": env(i)} for i, s in enumerate(G)]}

# ------------------------------------------------------------------ audio
def build_audio(path):
    n = int((TOTAL + 0.5) * SR); voice = np.zeros(n, np.float32)
    for i, v in enumerate(VO):
        a = int((START[i] + PRE) * SR); voice[a:a + len(v)] += v
    voice /= np.abs(voice).max() + 1e-9
    rng = np.random.default_rng(7)
    # --- music: 100 bpm curious/mystery groove in A minor
    bpm = 100; beat = 60 / bpm; mus = np.zeros(n, np.float32)
    def add(sig, at, gain=1.0):
        a = int(at * SR)
        if a >= n: return
        L = min(len(sig), n - a); mus[a:a + L] += gain * sig[:L]
    def tone(f, d, dec, harm=(1, .35, .12)):
        tt = np.arange(int(d * SR)) / SR
        return sum(h * np.sin(2 * np.pi * f * (k + 1) * tt) for k, h in enumerate(harm)) * np.exp(-tt * dec)
    def kick():
        tt = np.arange(int(.35 * SR)) / SR; f = 50 + 90 * np.exp(-tt * 30)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)
    def hat(d=.05, dec=70):
        nz = rng.standard_normal(int(d * SR)); nz = np.diff(nz, prepend=0); return nz * np.exp(-np.arange(len(nz)) / SR * dec) * .25
    def snap():
        nz = rng.standard_normal(int(.18 * SR)); nz = np.convolve(nz, [1, -.6], "same"); return nz * np.exp(-np.arange(len(nz)) / SR * 28) * .5
    mid = lambda m: 440 * 2 ** ((m - 69) / 12)
    chords = [(57, [69, 72, 76]), (53, [69, 72, 77]), (55, [67, 71, 74]), (52, [68, 71, 76])]   # Am F G E
    arp = [0, 1, 2, 1, 0, 2, 1, 2]
    bars = int(TOTAL / (beat * 4)) + 2
    for b in range(bars):
        root, notes = chords[b % 4]; t0 = b * beat * 4
        for q in range(4):
            add(kick(), t0 + q * beat, .45 if q in (0, 2) else .0)
        for e8 in range(8):
            add(tone(mid(notes[arp[e8]]), .4, 11, (1, .5, .2, .1)), t0 + e8 * beat / 2, .28)   # marimba-ish pluck
        for q in (0, 1.5, 2, 3.5):
            add(tone(mid(root - 12), .45, 6, (1, .25)), t0 + q * beat, .55)                       # bass
    # duck under the voice
    ve = np.convolve(np.abs(voice), np.ones(4410) / 4410, "same")
    duck = 1 - 0.45 * np.clip(ve / (ve.max() * .25), 0, 1)
    mus *= duck; mus /= np.abs(mus).max() + 1e-9
    sfx = np.zeros(n, np.float32)
    def put(sig, at, gain):
        a = int(at * SR); L = min(len(sig), n - a)
        if L > 0: sfx[a:a + L] += gain * sig[:L]
    def whoosh(d=.45, up=True):
        L = int(d * SR); tt = np.arange(L) / SR
        f = 300 + 900 * (tt / d if up else 1 - tt / d)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / d) ** 2 * .6
    def _old_whoosh(d=.45, up=True):
        L = int(d * SR); nz = rng.standard_normal(L); out = np.zeros(L); y = 0
        for k in range(L):
            c = .02 + .25 * (k / L if up else 1 - k / L); y += c * (nz[k] - y); out[k] = y
        return out * np.sin(np.pi * np.arange(L) / L) ** 2 * 3
    def boom():
        L = int(1.4 * SR); tt = np.arange(L) / SR
        return (np.sin(2 * np.pi * np.cumsum(38 + 90 * np.exp(-tt * 6)) / SR) * np.exp(-tt * 2.8) + .4 * np.sin(2 * np.pi * 70 * tt) * np.exp(-tt * 5)) * 1.4
    def _old_boom():
        L = int(1.6 * SR); tt = np.arange(L) / SR; nz = rng.standard_normal(L)
        lp = np.zeros(L); y = 0
        for k in range(L): y += .04 * (nz[k] - y); lp[k] = y
        return lp * 9 * np.exp(-tt * 2.5) + np.sin(2 * np.pi * (40 + 60 * np.exp(-tt * 8)) * tt) * np.exp(-tt * 3)
    def ding():
        tt = np.arange(int(1.0 * SR)) / SR; return (np.sin(2 * np.pi * 1568 * tt) + .5 * np.sin(2 * np.pi * 2349 * tt)) * np.exp(-tt * 5)
    def pop():
        tt = np.arange(int(.09 * SR)) / SR; return np.sin(2 * np.pi * (300 + 1500 * tt / .09) * tt) * np.exp(-tt * 35)
    def tick():
        tt = np.arange(int(.03 * SR)) / SR; return np.sin(2 * np.pi * 2500 * tt) * np.exp(-tt * 200)
    def splash():
        out = np.zeros(int(.6 * SR))
        for k in range(6):
            tt = np.arange(int(.08 * SR)) / SR; a = int(k * .07 * SR); f = 500 + k * 180
            out[a:a + len(tt)] += np.sin(2 * np.pi * (f + 2000 * tt) * tt) * np.exp(-tt * 40) * .6
        return out
    def _old_splash():
        L = int(.9 * SR); nz = rng.standard_normal(L); return np.convolve(nz, np.ones(8) / 8, "same") * np.exp(-np.arange(L) / SR * 5) * 1.5
    def sparkle():
        out = np.zeros(int(.8 * SR))
        for k, f in enumerate([1760, 2093, 2637, 3136]):
            tt = np.arange(int(.4 * SR)) / SR; a = int(k * .08 * SR); out[a:a + len(tt)] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 9) * .5
        return out
    for i in range(1, len(G)): put(whoosh(), START[i] - .2, .55)
    put(pop(), .08, .6)
    sid = {s["id"]: i for i, s in enumerate(G)}
    put(boom(), START[sid["s2"]] + DUR[sid["s2"]] * .45, .9)
    put(ding(), START[sid["s3"]] + .2, .35)
    for k in range(int(DUR[sid["s6"]] * 2)): put(tick(), START[sid["s6"]] + k * .5, .35)
    for k in range(int(DUR[sid["s7"]] / 1.15) + 1): put(whoosh(.3), START[sid["s7"]] + k * 1.15, .35)
    put(whoosh(1.0), START[sid["s8"]], .7); put(splash(), START[sid["s8"]] + DUR[sid["s8"]] * .55, .5)
    for k in range(18): put(pop(), START[sid["s9"]] + k * .1, .18)
    put(sparkle(), START[sid["s10"]] + DUR[sid["s10"]] * .45, .4)
    sfx /= np.abs(sfx).max() + 1e-9
    mix = voice * 1.0 + mus * (0.0 if os.environ.get("NOMUSIC") else 0.11) + sfx * 0.22
    mix /= np.abs(mix).max() + 1e-9
    raw = path + ".raw.wav"
    with wave.open(raw, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32000).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), path], check=True)
    os.remove(raw)

# ------------------------------------------------------------------ video
def worker(frames_spec, out):
    return subprocess.Popen(["node", os.path.join(BASE, "worker.js"), BASE, os.path.join(BASE, "data.json"), str(FPS), frames_spec, out])

if __name__ == "__main__":
    work = os.path.dirname(OUT)
    if STILLS:
        json.dump(DATA, open(os.path.join(BASE, "data.json"), "w"))
        worker(",".join(str(int(float(x) * FPS)) for x in STILLS.split(",")), OUT).wait(); sys.exit()
    wav = os.path.join(BASE, "mix.wav"); build_audio(wav)
    json.dump(DATA, open(os.path.join(BASE, "data.json"), "w"))
    nfr = int(TOTAL * FPS); per = math.ceil(nfr / WORKERS); segs = []; ps = []
    for k in range(WORKERS):
        sp = os.path.join(BASE, f"seg{k}.mp4"); segs.append(sp)
        ps.append(worker(f"{k * per}-{min(nfr, (k + 1) * per)}", sp))
    for pr in ps: pr.wait()
    lst = os.path.join(BASE, "segs.txt"); open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], check=True)
    print("done", OUT, TOTAL)
