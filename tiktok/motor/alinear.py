"""Alinea las palabras del guion con los tiempos de Whisper -> subs.json"""
import json,re,sys,unicodedata,difflib
guion,palabras,salida=sys.argv[1:4]
t=open(guion,encoding='utf-8').read().split('## Narración')[1].split('## ')[0]
script=re.sub(r'\s+',' ',t).strip().split(' ')
wh=json.load(open(palabras,encoding='utf-8'))
def n(x):
    x=unicodedata.normalize('NFD',x.lower()); x=''.join(c for c in x if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',x)
a=[n(x) for x in script]; b=[n(x['w']) for x in wh]
res=[None]*len(script)
for blk in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
    for k in range(blk.size): res[blk.a+k]=(wh[blk.b+k]['s'],wh[blk.b+k]['e'])
# interpolar huecos
i=0
while i<len(res):
    if res[i] is None:
        j=i
        while j<len(res) and res[j] is None: j+=1
        s=res[i-1][1] if i>0 else 0.0
        e=res[j][0] if j<len(res) else s+0.4*(j-i)
        step=(e-s)/(j-i)
        for k in range(i,j): res[k]=(round(s+step*(k-i),2),round(s+step*(k-i+1),2))
        i=j
    else: i+=1
out=[{"w":w,"s":r[0],"e":r[1]} for w,r in zip(script,res)]
json.dump(out,open(salida,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(len(out),'palabras alineadas; sin match:',sum(1 for x in a if x not in b))
