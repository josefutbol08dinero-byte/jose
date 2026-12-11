import warnings;warnings.filterwarnings('ignore')
import json,re,numpy as np,scipy.io.wavfile as w
lines=[l.strip() for l in open('guion.txt') if l.strip()]
SR=44100; out=[]; words=[]; t=0.1
GAP={6:0.2,9:0.2,15:0.2,20:0.2}
def syl(wd):
    v=re.findall(r'[aeiouáéíóúü]+',wd.lower()); n=max(1,len(v))
    if re.fullmatch(r'\d+:?',wd): n=2
    n={'2024':7,'2024,':7,'2025':7,'2025,':7,'193':8,'12':2}.get(wd.lower().strip('.,'),n)
    return n+0.3*len(re.sub(r'[^\w]','',wd))/6
audio=[np.zeros(int(t*SR))]
for i,l in enumerate(lines):
    sr,x=w.read(f'audio/frases/{i:02d}.wav'); x=x.astype(np.float32)
    env=np.convolve(np.abs(x),np.ones(441)/441,'same'); th=0.02*env.max()
    nz=np.where(env>th)[0]; a,b=max(0,nz[0]-441),min(len(x),nz[-1]+2205); x=x[a:b]; env=env[a:b]
    lo=env<th; pauses=[]; s=None
    for k,v in enumerate(lo):
        if v and s is None: s=k
        if not v and s is not None:
            if k-s>0.08*SR: pauses.append([s/SR,k/SR])
            s=None
    toks=l.split(); dur=len(x)/SR
    segs=[[]]
    for tk in toks:
        segs[-1].append(tk)
        if re.search(r'[,.:;?!]$',tk): segs.append([])
    segs=[s for s in segs if s]
    tot=sum(syl(tk) for tk in toks); iv=[]; c=0
    for sg in segs:
        d=sum(syl(tk) for tk in sg)/tot*dur; iv.append([c,c+d]); c+=d
    used=set()
    for j in range(len(iv)-1):
        bnd=iv[j][1]; cand=[(abs((p[0]+p[1])/2-bnd),k) for k,p in enumerate(pauses) if k not in used]
        if cand:
            dd,k=min(cand)
            if dd<0.8: used.add(k); iv[j][1]=pauses[k][0]; iv[j+1][0]=pauses[k][1]
    for sg,(s0,s1) in zip(segs,iv):
        tt=sum(syl(tk) for tk in sg); c=s0
        for tk in sg:
            d=syl(tk)/tt*(s1-s0); words.append({"w":tk,"s":round(t+c,3),"e":round(t+c+d,3),"line":i}); c+=d
    out.append({"i":i,"text":l,"s":round(t,3),"e":round(t+dur,3)})
    audio.append(x); g=GAP.get(i,0.12); audio.append(np.zeros(int(g*SR))); t+=dur+g
audio.append(np.zeros(int(0.6*SR))); A=np.concatenate(audio); A=A/np.abs(A).max()*0.89*32767
w.write('audio/voz.wav',SR,A.astype(np.int16))
json.dump({"lines":out,"words":words,"total":round(len(A)/SR,3)},open('timing.json','w'),ensure_ascii=False,indent=1)
print('total',len(A)/SR)
