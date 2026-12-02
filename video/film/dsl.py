import json,os
def big(text,sub=None,t=0.2,d=3.6,pos='top',gold=False): return dict(k='big',text=text,sub=sub,t=t,d=d,pos=pos,gold=gold)
def pill(text,style='navy',t=0.3,d=3.8): return dict(k='pill',text=text,style=style,t=t,d=d)
def stamp(text,x=50,y=46,t=1.0,d=2.6,r=-8): return dict(k='stamp',text=text,x=x,y=y,t=t,d=d,r=r)
def panel(rows,t=1.6,d=2.6): return dict(k='panel',rows=rows,t=t,d=d)
def P(k,x,_y,z,r=0,s=None,**o):
    d=dict(k=k,p=[x,_y,z],r=r,o=o)
    if s: d['s']=s
    return d
def X(text,key,look,props,ov,cam='push',d=22,h=5,a=0,focus=None,fx=None,**kw):
    return dict(text=text,key=key,env='diorama',look=look,props=props,actors=[],fx=fx or [],ov=ov,cam=cam,d=d,h=h,a=a,focus=focus or [0,3,-6],**kw)
def save(pid,title,sc):
    D=f'proyectos/{pid}';os.makedirs(D,exist_ok=True)
    json.dump(dict(title=title,style='explain',scenes=sc),open(D+'/script.json','w'),ensure_ascii=False,indent=1)
    open(D+'/texto.txt','w').write(" ".join(s['text'] for s in sc))
    print(pid,len(sc),'escenas',sum(len(s['text'].split()) for s in sc),'palabras')
