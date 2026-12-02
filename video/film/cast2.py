"""cast2.py <id> <rol> : añade un personaje (con acciones según la narración) junto al objeto principal, sólo en escenas sin personajes."""
import json,sys,re
sys.path.insert(0,'film')
from cast import pick_act
pid,role=sys.argv[1],sys.argv[2]
f=f'proyectos/{pid}/script.json';s=json.load(open(f));n=len(s['scenes'])
for i,x in enumerate(s['scenes']):
    x.pop('hero',None)
    x['props']=[p for p in x['props'] if p.get('k')!='puppet' or not p.get('auto')]
    if any(p['k'] in('person','crowd','cop','thief','hood','cooper') for p in x['props']):continue
    if i%3==2:continue
    F=x['focus'];side=1 if i%2==0 else -1
    act=pick_act(x['text'],i,n)
    if act in('walk','run','dig','carry','hold'):act='present'
    d=x.get('d',24);s_=max(0.9,min(1.8,d*0.05))
    px=F[0]+side*d*0.115;pz=F[2]+d*0.3
    sp=dict(k='puppet',p=[round(px,2),0,round(pz,2)],r=round(-side*0.45,2),s=round(s_,2),auto=True,o=dict(role=role,act=act,seed=i,look=[F[0],F[1],F[2]]))
    x['props'].append(sp)
json.dump(s,open(f,'w'),ensure_ascii=False,indent=1);print(pid,'ok')
