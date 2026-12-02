"""align_times.py <id> <tempo> : línea de tiempo a partir de tiempos de inicio/fin por escena (ms, audio original) en proyectos/<id>/anclas.json"""
import sys,json,re,numpy as np
pid,tempo=sys.argv[1],float(sys.argv[2]);D=f"proyectos/{pid}"
scr=json.load(open(f"{D}/script.json"));anc=json.load(open(f"{D}/anclas.json"))
dur=float(open(f"{D}/dur.txt").read())
S=[a[0]/1000/tempo for a in anc];E=[a[1]/1000/tempo for a in anc];TOTAL=round(dur+0.5,2)
syl=lambda w:max(1,len(re.findall(r"[aeiouáéíóúü]+",w.lower())))+(1.4 if w[-1] in ",.:;!?…" else 0)
clean=lambda w:re.sub(r"[¡!¿?.,:;«»…\"']","",w).lower()
out=[];words=[]
for i,s in enumerate(scr["scenes"]):
    sc=dict(s);sc.pop("text");sc.pop("key")
    sc["t0"]=0.0 if i==0 else round(max(0,S[i]-0.12),3);sc["t1"]=TOTAL if i==len(scr["scenes"])-1 else round(max(0,S[i+1]-0.12),3);out.append(sc)
    ws=s["text"].split();key=[clean(k) for k in s["key"].split()];kidx=set()
    for a in range(len(ws)-len(key)+1):
        if [clean(w) for w in ws[a:a+len(key)]]==key:kidx=set(range(a,a+len(key)))
    if not kidx:print("AVISO clave no encontrada:",s["key"])
    wt=np.array([syl(w)+0.5 for w in ws],float);a0,a1=S[i],E[i];wt=wt/wt.sum()*(a1-a0);t=a0;row=[]
    for k,(w,d) in enumerate(zip(ws,wt)):row.append([w,round(t,3),round(t+d,3),k in kidx]);t+=d
    words.append(row)
json.dump({"total":TOTAL,"style":scr.get("style","film"),"scenes":out,"words":words},open(f"{D}/timeline.json","w"),ensure_ascii=False)
print(pid,"total",TOTAL,"escenas",len(out),[round(s['t1']-s['t0'],1) for s in out])
