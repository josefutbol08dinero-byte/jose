import subprocess, json, re
lines=[l.strip() for l in open("chunks.txt") if l.strip()]
SR=44100; parts=[]; t=0.40; timing=[]
for i,l in enumerate(lines):
    src=f"chunks/{i:02d}.mp3"; dst=f"chunks/t{i:02d}.wav"
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",src,"-af",
      "silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.06,areverse",
      "-ar",str(SR),"-ac","1",dst],check=True)
    d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",dst],capture_output=True,text=True).stdout)
    timing.append({"i":i,"text":l,"start":round(t,3),"end":round(t+d,3)})
    gap=0.30 if l.endswith(('.', '…')) else 0.12
    parts.append((dst,t)); t+=d+gap
total=t+0.6
# build with adelay mix
inputs=[];flt=[]
for k,(f,st) in enumerate(parts):
    inputs+=["-i",f]; ms=int(st*1000); flt.append(f"[{k}]adelay={ms}|{ms}[a{k}]")
flt.append("".join(f"[a{k}]" for k in range(len(parts)))+f"amix=inputs={len(parts)}:normalize=0,apad,atrim=0:{total:.3f}[out]")
subprocess.run(["ffmpeg","-loglevel","error","-y",*inputs,"-filter_complex",";".join(flt),"-map","[out]","-ar",str(SR),"narracion.wav"],check=True)
# words: split each chunk into phrases at , … : . and words proportional to letters
W=lambda s: len(re.sub(r"[^\wáéíóúñü]","",s,flags=re.I))+1.2
words=[]
for c in timing:
    ws=c["text"].split(); L=sum(W(x) for x in ws); s=c["start"]; d=c["end"]-c["start"]
    for x in ws:
        e=s+W(x)/L*d; words.append({"w":re.sub(r"[\.…,:\?¿]","",x).lower(),"s":round(s,3),"e":round(e,3)}); s=e
json.dump({"duration":round(total,3),"chunks":timing,"words":words},open("timing.json","w"),ensure_ascii=False,indent=1)
for c in timing: print(c["i"],c["start"],c["end"],c["text"])
print("TOTAL",round(total,2))
