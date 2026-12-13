import json,re,subprocess,sys
lines=json.load(open('lines.json'))
GAP=0.12
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def silences(f):
    e=subprocess.run(['ffmpeg','-i',f,'-af','silencedetect=noise=-38dB:d=0.11','-f','null','-'],capture_output=True,text=True).stderr
    s=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',e)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',e)]
    return list(zip(s,en))
def syl(w):
    w=w.lower(); return max(1,len(re.findall(r'[aeiouáéíóúü]+',w)))
out=[];t0=0.0;files=[]
for i,text in enumerate(lines,1):
    f=f't_l{i:02d}.wav'; D=dur(f); sil=[s for s in silences(f) if 0.05<s[0]<D-0.05]
    chunks=[c.strip() for c in re.split(r'(?<=[,.:;?!…])\s+',text) if c.strip()]
    # segments of speech between silences
    bounds=[0.0]+[x for s in sil for x in s]+[D]
    speech=[(bounds[k],bounds[k+1]) for k in range(0,len(bounds),2)]
    if len(speech)!=len(chunks):
        # merge: fallback to one segment per line, words by syllables
        speech=[(0.0,D)]; chunks=[text]
    words=[]
    for (a,b),c in zip(speech,chunks):
        ws=c.split(); tot=sum(syl(w)+0.3 for w in ws); t=a
        for w in ws:
            d=(b-a)*(syl(w)+0.3)/tot; words.append({'w':w,'s':round(t0+t,3),'e':round(t0+t+d,3)}); t+=d
    out.append({'i':i,'text':text,'start':round(t0,3),'end':round(t0+D,3),'words':words,'aligned':len(chunks)>1 or len(sil)==0})
    files.append(f); t0+=D+GAP
json.dump({'total':round(t0+0.6,3),'scenes':out},open('../timing.json','w'),ensure_ascii=False,indent=1)
# concat with gaps
with open('list.txt','w') as L:
    for f in files: L.write(f"file '{f}'\nfile 'gap.wav'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r=44100:cl=mono','-t',str(GAP),'gap.wav'])
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','44100','../voz.wav'])
for s in out: print(s['i'],s['start'],s['end'],s['aligned'],len(s['words']))
print('total',t0)
