import json,numpy as np,scipy.io.wavfile as w
SR=44100; sr,v=w.read('audio/voz.wav'); v=v.astype(np.float32)/32768
cues=json.load(open('render2d/sfx.json')); N=len(v); out=np.zeros(N,np.float32); rs=np.random.RandomState(7)
def env(n,a=0.005,d=None):
    t=np.arange(n)/SR; e=np.minimum(1,t/a); return e*np.exp(-t/(d or n/SR/4))
def whoosh(dur=0.45):
    n=int(dur*SR); x=rs.randn(n).astype(np.float32); t=np.arange(n)/SR
    # ruido filtrado con barrido (filtro de un polo variable)
    y=np.zeros(n,np.float32); a=0
    for i in range(n):
        k=0.02+0.25*np.sin(np.pi*t[i]/dur)**2; a+=k*(x[i]-a); y[i]=a
    return y*np.sin(np.pi*t/dur)**1.5*0.9
def pop():
    n=int(0.12*SR); t=np.arange(n)/SR; f=900*np.exp(-t*30)+300
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.002,0.03)*0.5
def ding():
    n=int(0.9*SR); t=np.arange(n)/SR; y=sum(np.sin(2*np.pi*f*t)*g for f,g in [(1568,1),(2093,.6),(3136,.3)])
    return y*env(n,0.003,0.25)*0.18
def thud():
    n=int(0.25*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(90*np.exp(-t*8)+50)*t)*env(n,0.002,0.06)*0.7
def put(x,t,g=1.0):
    i=int(t*SR); j=min(N,i+len(x));
    if i<N and i>=0: out[i:j]+=x[:j-i]*g
W=whoosh()
for t in cues['cuts']: put(W,t-0.2,0.22)
P=pop()
for t in cues['heads']: put(P,t,0.35)
for t in cues['pops']: put(P,t,0.3)
D=ding()
for t in cues['sparkles']: put(D,t,0.8)
T=thud()
for t in cues['drops']:
    for k in range(4): put(T,t+0.18+k*0.07,0.35)
mix=v+out
mix=mix/np.abs(mix).max()*0.95
w.write('audio/mezcla.wav',SR,(mix*32767).astype(np.int16)); print('ok',N/SR)
