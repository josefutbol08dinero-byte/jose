"""align.py <id>  -> proyectos/<id>/timeline.json a partir de voz.wav (alineación por pausas entre oraciones)"""
import sys,json,re,subprocess,numpy as np
pid=sys.argv[1];D=f"proyectos/{pid}"
scr=json.load(open(f"{D}/script.json"))
dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{D}/voz.wav"]).decode())
out=subprocess.run(["ffmpeg","-hide_banner","-i",f"{D}/voz.wav","-af","silencedetect=n=-36dB:d=0.10","-f","null","-"],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",out)];en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",out)]
sil=[]
for i,s in enumerate(st):
    e=en[i] if i<len(en) else dur
    sil.append((s,e))
lead=sil[0][1] if sil and sil[0][0]<0.05 else 0.0
tail=sil[-1][0] if sil and sil[-1][1]>=dur-0.05 and sil[-1][0]>dur*0.8 else dur
inner=[(s,e) for s,e in sil if s>lead+0.2 and e<tail-0.2]
sent_split=lambda t:[x for x in re.split(r"(?<=[.!?…])\s+",t.strip()) if x]
scenes=scr["scenes"];ns=[len(sent_split(s["text"])) for s in scenes];S_total=sum(ns)
# límites de escena: la pausa más "limpia" cercana al instante esperado (por proporción de caracteres)
nsc=len(scenes);chars=np.array([len(x["text"]) for x in scenes],float);cumf=np.cumsum(chars)/chars.sum()
cand=[];prev=lead
for k in range(nsc-1):
    e=lead+(tail-lead)*cumf[k]
    best=None;bs=-9
    for (s0,s1) in inner:
        if s0<=prev+0.3:continue
        mid=(s0+s1)/2;d=s1-s0
        if abs(mid-e)>4.0:continue
        sc_=d-0.12*abs(mid-e)
        if sc_>bs:bs=sc_;best=(s0,s1)
    if best is None:
        best=(e-0.05,e+0.05);print("AVISO sin pausa cerca de",round(e,1))
    cand.append(best);prev=best[1]
bounds=list(range(nsc-1))
# límites de escena
sp_start=[lead]+[cand[b][1] for b in bounds]
sp_end=[cand[b][0] for b in bounds]+[tail]
TOTAL=round(dur+0.5,2)
syl=lambda w:max(1,len(re.findall(r"[aeiouáéíóúü]+",w.lower())))+(1.4 if w[-1] in ",.:;!?…" else 0)
clean=lambda w:re.sub(r"[¡!¿?.,:;«»…\"']","",w).lower()
out_scenes=[];words=[]
for i,s in enumerate(scenes):
    t0=0.0 if i==0 else max(0,sp_start[i]-0.12)
    t1=TOTAL if i==len(scenes)-1 else max(0,sp_start[i+1]-0.12)
    sc=dict(s);sc.pop("text");sc.pop("key");sc["t0"]=round(t0,3);sc["t1"]=round(t1,3);out_scenes.append(sc)
    ws=s["text"].split();key=[clean(k) for k in s["key"].split()];kidx=set()
    for a in range(len(ws)-len(key)+1):
        if [clean(w) for w in ws[a:a+len(key)]]==key:kidx=set(range(a,a+len(key)))
    if not kidx:print("AVISO clave no encontrada:",s["key"])
    wt=np.array([syl(w)+0.5 for w in ws],float);a0,a1=sp_start[i],sp_end[i];wt=wt/wt.sum()*(a1-a0);t=a0;row=[]
    for k,(w,d) in enumerate(zip(ws,wt)):row.append([w,round(t,3),round(t+d,3),k in kidx]);t+=d
    words.append(row)
json.dump({"total":TOTAL,"style":scr.get("style","film"),"scenes":out_scenes,"words":words},open(f"{D}/timeline.json","w"),ensure_ascii=False)
print(pid,"duración voz",round(dur,2),"total",TOTAL,"escenas",len(scenes),"pausas",len(inner))
