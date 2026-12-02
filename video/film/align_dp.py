"""align_dp.py <id> : anclas por escena (ms, tiempo final) a partir de las pausas de voz.wav y la puntuación del guion (DTW local por segmentos)"""
import sys,json,re,subprocess,os,numpy as np
pid=sys.argv[1];D=f"proyectos/{pid}"
scr=json.load(open(f"{D}/script.json"))
dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{D}/voz.wav"]).decode())
out=subprocess.run(["ffmpeg","-hide_banner","-i",f"{D}/voz.wav","-af","silencedetect=n=-34dB:d=0.09","-f","null","-"],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",out)];en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",out)]
sil=[(s,(en[i] if i<len(en) else dur)) for i,s in enumerate(st)]
lead=sil[0][1] if sil and sil[0][0]<0.1 else 0.0
tail=sil[-1][0] if sil and sil[-1][1]>=dur-0.1 else dur
cand=[(s,e) for s,e in sil if s>lead+0.2 and e<tail-0.2];S=len(cand)
sylw=lambda w:max(1,len(re.findall(r"[aeiouáéíóúü]+",w.lower())))
# segmentos entre marcas de puntuación
segs=[];kinds=[];scene_end=[];cur=0
for si,s in enumerate(scr["scenes"]):
    ws=s["text"].split()
    for k,w in enumerate(ws):
        cur+=sylw(w);last=(k==len(ws)-1)
        if w[-1] in ",.:;!?…" or last:
            segs.append(cur);kinds.append('.' if (w[-1] in ".!?…" or last) else ',');scene_end.append(last);cur=0
M=len(segs)
tot_pause=sum(e-s for s,e in cand)
r=max(0.08,(tail-lead-tot_pause)/sum(segs))
INF=1e18
# estado: marca i (0..M-2) emparejada con silencio j
best=np.full((M-1,S),INF);prv=np.full((M-1,S),-1,int)
def pc(i,j):
    d=cand[j][1]-cand[j][0];ex=0.62 if kinds[i]=='.' else 0.32
    return 0.5*((d-ex)/0.3)**2
def seg_cost(i,prev_end,j):
    gap=cand[j][0]-prev_end;ex=segs[i]*r
    return ((gap-ex)/(0.16*ex+0.22))**2
for j in range(S):best[0,j]=seg_cost(0,lead,j)+pc(0,j)
for i in range(1,M-1):
    for j in range(i,S):
        bv=INF;bj=-1
        for jp in range(i-1,j):
            if best[i-1,jp]>=INF:continue
            v=best[i-1,jp]+seg_cost(i,cand[jp][1],j)
            if v<bv:bv=v;bj=jp
        if bj>=0:best[i,j]=bv+pc(i,j);prv[i,j]=bj
# cierre con el último segmento
fin=[best[M-2,j]+seg_cost(M-1,cand[j][1],0) if False else best[M-2,j]+((tail-cand[j][1]-segs[M-1]*r)/(0.16*segs[M-1]*r+0.22))**2 for j in range(S)]
j=int(np.argmin(fin));path=[j]
for i in range(M-2,0,-1):
    j=prv[i,j];path.append(j)
path=path[::-1]
bounds=[path[i] for i in range(M-1) if scene_end[i]]
starts=[lead]+[cand[j][1] for j in bounds];ends=[cand[j][0] for j in bounds]+[tail]
json.dump([[round(a*1000),round(b*1000)] for a,b in zip(starts,ends)],open(f"{D}/anclas.json","w"))
open(f"{D}/dur.txt","w").write(str(dur))
print(pid,"escenas",len(starts),"r=%.3f"%r,[round(b-a,1) for a,b in zip(starts,ends)])
