"""Cooper: narración (n0..n9.wav) + música de suspenso + SFX -> build/audio.wav + build/timeline.json"""
import json, re, wave, numpy as np, subprocess, os
os.makedirs("build", exist_ok=True)
G = json.load(open("guion.json"))
SR = 44100; TOTAL = 60.0; LEAD = 0.7; TAIL = 3.2
rng = np.random.default_rng(11)
def load(i):
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"voz/n{i}.wav","-ar",str(SR),"-ac","1","-f","f32le","build/_t.raw"],check=True)
    x = np.fromfile("build/_t.raw", np.float32); nz = np.where(np.abs(x) > 0.012)[0]
    x = x[max(0, nz[0]-int(0.05*SR)): nz[-1]+int(0.12*SR)]
    return x / (np.abs(x).max()+1e-9) * 0.92
clips = [load(i) for i in range(len(G))]
dur = [len(c)/SR for c in clips]
GAP = (TOTAL - LEAD - TAIL - sum(dur)) / (len(G)-1)
starts, t = [], LEAD
for d in dur: starts.append(t); t += d + GAP
ends = starts[1:] + [TOTAL]
print("gap", round(GAP,2), "starts", [round(s,1) for s in starts])
syl = lambda w: max(1, len(re.findall(r"[aeiouáéíóúü]+", w.lower()))) + (1.3 if w[-1] in ",.:;!?" else 0)
words = []
for i, g in enumerate(G):
    ws = g["t"].split(); key = g["key"].lower().split()
    clean = lambda w: re.sub(r"[¡!¿?.,:;]", "", w).lower()
    kidx = set()
    for a in range(len(ws)-len(key)+1):
        if [clean(w) for w in ws[a:a+len(key)]] == [clean(k) for k in key]: kidx = set(range(a, a+len(key)))
    wt = np.array([syl(w)+0.6 for w in ws], float); wt = wt/wt.sum()*(dur[i]-0.1); t0 = starts[i]; out = []
    for k,(w,dw) in enumerate(zip(ws, wt)): out.append([w, round(t0,3), round(t0+dw,3), k in kidx]); t0 += dw
    words.append(out)
json.dump({"starts": starts, "ends": ends, "words": words, "total": TOTAL}, open("build/timeline.json","w"))

N = int(TOTAL*SR); tt = lambda d: np.arange(int(d*SR))/SR
def place(buf, x, at, g=1.0):
    i = int(at*SR)
    if i >= N or i < 0: return
    x = x[:N-i]; buf[i:i+len(x)] += x*g
voice = np.zeros(N, np.float32)
for i,c in enumerate(clips): place(voice, c, starts[i])

def env(n,a=0.01,r=0.2):
    e=np.ones(n); na=max(1,int(a*SR)); e[:na]=np.linspace(0,1,na); nr=max(1,int(r*SR)); e[-nr:]*=np.linspace(1,0,nr); return e
def lp(x,k): return np.convolve(x,np.ones(k)/k,"same")
def noise(d): return rng.normal(0,1,int(d*SR)).astype(np.float32)
def whoosh(d=0.45):
    n=int(d*SR); x=noise(d); sw=np.sin(2*np.pi*np.cumsum(np.linspace(300,2400,n))/SR)*0.2
    return ((x*0.22+sw)*np.sin(np.linspace(0,np.pi,n))**2).astype(np.float32)
def hit(d=1.0):  # impacto cinematográfico
    x=tt(d); return ((np.sin(2*np.pi*48*x*np.exp(-x*1.5))*np.exp(-x*3.5))*1.0+lp(noise(d),30)*np.exp(-x*6)*1.5).astype(np.float32)
def pop(f=520,d=0.12): x=tt(d); return (np.sin(2*np.pi*f*x*(1+1.5*np.exp(-x*40)))*np.exp(-x*30)).astype(np.float32)
def ding(f=1320,d=0.9): x=tt(d); return ((np.sin(2*np.pi*f*x)+0.5*np.sin(2*np.pi*f*1.5*x))*np.exp(-x*5)*0.35).astype(np.float32)
def click(): n=int(0.03*SR); return (noise(0.03)*np.exp(-np.arange(n)/SR*200)*0.8).astype(np.float32)
def engine(d): x=tt(d); return ((lp(noise(d),12)*1.8+np.sin(2*np.pi*85*x)*0.25+np.sin(2*np.pi*170*x)*0.12)*env(len(x),0.5,0.5)).astype(np.float32)
def wind(d): x=noise(d); b=lp(x,40)-lp(x,400); m=1+0.4*np.sin(2*np.pi*0.7*tt(d)); return (b*6*m*env(len(b),0.4,0.6)).astype(np.float32)
def thunder(d=2.2): x=tt(d); return (lp(noise(d),80)*np.exp(-x*1.3)*7).astype(np.float32)
def cashreg():
    o=np.zeros(int(0.9*SR),np.float32); place(o,click()*2,0); place(o,ding(2200,0.7),0.12,1.2); return o
def clink(): x=tt(0.5); return ((np.sin(2*np.pi*3100*x)+0.6*np.sin(2*np.pi*4700*x))*np.exp(-x*14)*0.35).astype(np.float32)
def beep(f=880,d=0.12): x=tt(d); return (np.sin(2*np.pi*f*x)*env(len(x),0.005,0.03)*0.35).astype(np.float32)
def rain(d): return (lp(noise(d),3)*0.5*env(int(d*SR),0.5,0.5)).astype(np.float32)
def paper(): n=int(0.35*SR); return (lp(noise(0.35),3)*np.sin(np.linspace(0,np.pi,n))*0.7).astype(np.float32)

sfx = np.zeros(N,np.float32); S = starts
for s in S: place(sfx, whoosh(), s-0.14, 0.7)
place(sfx, hit(), S[0]+0.9, 0.9); place(sfx, hit(), S[0]+3.0, 1.0)         # gancho
place(sfx, engine(5.5), S[1]-0.3, 0.35); place(sfx, click(), S[1]+2.2, 0.9); place(sfx, paper(), S[1]+3.0, 0.6); place(sfx, ding(1050), S[1]+4.0, 0.5)  # aeropuerto
place(sfx, engine(5.0), S[2]-0.2, 0.2); place(sfx, ding(1175,0.7), S[2]+0.3, 0.5)
place(sfx, paper(), S[2]+1.2, 0.7); place(sfx, pop(700), S[2]+3.0, 0.7); place(sfx, hit(0.8), S[2]+3.1, 0.8)
place(sfx, click(), S[3]+0.6, 1.0); place(sfx, click(), S[3]+0.8, 1.0)       # maletín
for k in range(4): place(sfx, pop(500+k*110), S[3]+2.6+k*0.28, 0.7)          # paracaídas
place(sfx, cashreg(), S[3]+2.0, 0.9)
place(sfx, engine(5.0), S[4]-0.2, 0.25); place(sfx, clink(), S[4]+0.9, 0.9); place(sfx, clink(), S[4]+1.2, 0.6)   # whisky
place(sfx, engine(4.8), S[5]-0.2, 0.4); place(sfx, hit(0.8), S[5]+0.4, 0.8); place(sfx, cashreg(), S[5]+3.0, 0.8)    # aterriza
place(sfx, engine(4.6), S[6]-0.2, 0.55); place(sfx, wind(3.6), S[6]+0.6, 0.45); place(sfx, beep(660), S[6]+2.5, 0.6)   # despega
place(sfx, rain(5.0), S[7]-0.2, 0.5); place(sfx, wind(5.0), S[7]-0.2, 0.7); place(sfx, thunder(), S[7]+0.5, 0.8); place(sfx, thunder(), S[7]+2.7, 1.0); place(sfx, whoosh(1.2), S[7]+3.0, 0.8)
place(sfx, wind(5.5), S[8]-0.2, 0.25); place(sfx, ding(1760,0.8), S[8]+4.3, 0.55); place(sfx, cashreg(), S[8]+3.9, 0.7)
place(sfx, hit(2.0), S[9]+2.7, 1.0); place(sfx, wind(5.0), S[9], 0.3)

# música: tensión (La menor, 112 bpm)
mus = np.zeros(N,np.float32); beat = 60/112; mid = lambda m: 440*2**((m-69)/12)
def bass(f,d=0.28): x=tt(d); return (np.sign(np.sin(2*np.pi*f*x))*0.25*np.exp(-x*7)+np.sin(2*np.pi*f*x)*0.7*np.exp(-x*6)).astype(np.float32)
def pluck(f,d=0.22): x=tt(d); return ((np.sin(2*np.pi*f*x)+0.4*np.sin(2*np.pi*f*2*x))*np.exp(-x*14)).astype(np.float32)
def pad(f,d): x=tt(d); return (sum(np.sin(2*np.pi*f*(1+k*0.003)*x) for k in (-1,0,1))*0.1*env(len(x),0.8,0.8)).astype(np.float32)
chords=[(45,[57,60,64]),(41,[57,60,65]),(43,[55,59,62]),(40,[56,59,64])]
bars=int(TOTAL/(4*beat))+1
for b in range(bars):
    root,tri=chords[b%4]; place(mus, pad(mid(tri[0]-12+12),4*beat+0.3), b*4*beat, 0.8)
    for k in range(8):
        at=(b*8+k)*beat/2
        place(mus, bass(mid(root), 0.25), at, 0.6 if k%2==0 else 0.35)
        if k%2==1: place(mus, pluck(mid(tri[(k//2)%3]+12)), at, 0.22)
    for k in range(4):
        n=int(0.04*SR); place(mus,(noise(0.04)*np.exp(-np.arange(n)/SR*100)).astype(np.float32),(b*4+k)*beat+beat/2,0.08)
        if k in (0,2): place(mus, hit(0.3)*0.5, (b*4+k)*beat, 0.35)
mus *= np.interp(np.arange(N)/SR,[0,1.2,TOTAL-3.5,TOTAL],[0.2,1,1,0])

vabs=np.convolve(np.abs(voice),np.ones(2205)/2205,"same"); vd=np.clip(vabs/0.05,0,1)
mix = voice*1.0   # SOLO narración: sin música ni efectos
mix = np.tanh(mix*1.05)*0.95
with wave.open("build/audio.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
import subprocess
subprocess.run(["ffmpeg","-v","error","-y","-i","build/audio.wav","-af",
 "highpass=f=70,afftdn=nr=10:nf=-45,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=7,aresample=44100",
 "build/audio_clean.wav"],check=True)
print("audio ok (solo voz)")
