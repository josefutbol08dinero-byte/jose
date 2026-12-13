import json, re, subprocess, sys
TXT = open(sys.argv[1]).read().strip()
DUR_END = 47.51
out = subprocess.run(["ffmpeg","-hide_banner","-i",sys.argv[2],"-af","silencedetect=noise=-30dB:d=0.12","-f","null","-"],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r"silence_start: ([0-9.]+)",out)]; en=[float(x) for x in re.findall(r"silence_end: ([0-9.]+)",out)]
pauses=[(a,b) for a,b in zip(st,en) if a < DUR_END-0.1]
# phrases split after . … , : ?
phr=[p.strip() for p in re.split(r"(?<=[\.…,:\?])\s+",TXT) if p.strip()]
w=lambda s: len(re.sub(r"[^\wáéíóúñü]","",s,flags=re.I))+1
tot=sum(w(p) for p in phr); speech=DUR_END-sum(b-a for a,b in pauses)
# greedy: walk phrases, accumulate expected time, snap end to nearest unused pause
t=0.0; res=[]; pi=0
for i,p in enumerate(phr):
    exp=t+w(p)/tot*speech
    end=exp; start=t
    cand=[(abs(a-exp),k) for k,(a,b) in enumerate(pauses) if k>=pi and a>t+0.25]
    if cand and min(cand)[0]<0.9 and i<len(phr)-1:
        k=min(cand)[1]; end=pauses[k][0]; nxt=pauses[k][1]; pi=k+1
    else:
        nxt=end
    if i==len(phr)-1: end=DUR_END
    res.append({"text":p,"start":round(start,3),"end":round(end,3)}); t=nxt
# words
words=[]
for r in res:
    ws=r["text"].split(); L=sum(w(x) for x in ws); s=r["start"]; d=r["end"]-r["start"]
    for x in ws:
        e=s+w(x)/L*d; clean=re.sub(r"[\.…,:\?¿]","",x).lower()
        words.append({"w":clean,"s":round(s,3),"e":round(e,3)}); s=e
json.dump({"phrases":res,"words":words},open("timing.json","w"),ensure_ascii=False,indent=0)
for i,r in enumerate(res): print(i,r["start"],r["end"],r["text"])
