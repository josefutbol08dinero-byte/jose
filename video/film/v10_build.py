import json,sys
sys.path.insert(0,'film')
from v10_text import T
KEYS=["no son suciedad","acantosis nigricans","la nuca, las axilas","frotar no sirve","la insulina","el páncreas libera insulina","una llave","resistencia a la insulina","aún más insulina","estimula a las células","multiplicarse más rápido","los melanocitos","la mancha oscura","pliegues","la fricción y el calor","una señal visible","prediabetes","ve al médico","puede mejorar","moviéndote cada día","ningún jabón ni crema","no la frotes","sígueme"]
def napeman(**o):return {"k":"napeman","p":[0,1.5,-6],"r":0,"o":o,"s":1.0}
def pup(x,z,role,act,r=0,s=1.25,look=(0,3,-6)):return {"k":"puppet","p":[x,0,z],"r":r,"s":s,"auto":True,"o":{"role":role,"act":act,"seed":int(abs(x*7+z))%9,"look":list(look)}}
def big(t,txt,sub=None,at=0.2,d=3.6,pos="top"):return {"k":"big","text":txt,"sub":sub,"t":at,"d":d,"pos":pos,"gold":True}
def pill(txt,at=0.3,d=3.8,style="navy"):return {"k":"pill","text":txt,"style":style,"t":at,"d":d}
def stamp(txt,x=50,y=50,at=1.0,d=2.6,r=-6):return {"k":"stamp","text":txt,"x":x,"y":y,"t":at,"d":d,"r":r}
def panel(rows,at=0.6,d=4.0):return {"k":"panel","rows":rows,"t":at,"d":d}
F=[0,2.9,-6]
S=[
 dict(props=[napeman(patch=1,ring=True,sw=0.5),pup(6.5,-3,'doctor','point',-0.5,1.25)],ov=[big(0,"NO ES SUCIEDAD"),stamp("¡NO SE QUITA!",50,52,1.8)],cam="push",d=17,h=3.5,focus=F,look="ex_day"),
 dict(props=[napeman(patch=1,ring=True,sw=0.6)],ov=[pill("ACANTOSIS NIGRICANS"),big(0,"PIEL OSCURA Y GRUESA",None,0.4)],cam="orbit",d=15,h=3.5,focus=F,sp=0.1,look="ex_day"),
 dict(props=[napeman(patch=1,ring=True,sw=0.3)],ov=[panel([["NUCA","navy"],["AXILAS","navy"],["INGLE","navy"],["CODOS","navy"]],0.5,4.2)],cam="drift",d=17,h=3.5,focus=F,look="ex_day"),
 dict(props=[napeman(patch=1,scrub=True,sw=0.15),pup(-6.5,-3,'student','shock',0.5,1.25)],ov=[stamp("FROTAR NO SIRVE",50,48,1.2,3.0),pill("EL COLOR ESTÁ DENTRO",1.5,3.0,"red")],cam="push",d=14,h=3.5,focus=F,look="ex_day"),
 dict(props=[{"k":"pancreas","p":[0,4,-6],"r":0,"o":{"s":1.0},"s":1.0},pup(7,-2,'doctor','present',-0.5,1.3,(0,4,-6))],ov=[big(0,"LA INSULINA"),pill("UNA HORMONA",0.4)],cam="orbit",d=19,h=3,focus=[0,4,-6],sp=0.12,look="ex_dark"),
 dict(props=[{"k":"pancreas","p":[0,4,-6],"r":0,"o":{"rate":1.2},"s":1.0},pup(-7,-2,'doctor','talk',0.5,1.3,(0,4,-6))],ov=[pill("COMES: SUBE LA GLUCOSA"),pill("EL PÁNCREAS LIBERA INSULINA",1.6,3.4,"red")],cam="push",d=19,h=3,focus=[0,4,-6],look="ex_dark"),
 dict(props=[{"k":"celllock","p":[0,5,-6],"r":0,"o":{"mode":"ok"},"s":1.0},pup(8,-1,'doctor','point',-0.6,1.3,(0,4,-6))],ov=[big(0,"UNA LLAVE"),pill("ABRE LA PUERTA DE LA CÉLULA",0.6,3.6)],cam="drift",d=24,h=4,focus=[0,5,-6],look="ex_dark"),
 dict(props=[{"k":"celllock","p":[0,5,-6],"r":0,"o":{"mode":"resist"},"s":1.0},pup(-8,-1,'doctor','worry',0.6,1.3,(0,4,-6))],ov=[stamp("RESISTENCIA A LA INSULINA",50,22,0.6,3.4),pill("LA PUERTA NO ABRE",1.5,3.0,"red")],cam="orbit",d=24,h=4,focus=[0,5,-6],sp=0.1,look="ex_dark"),
 dict(props=[{"k":"pancreas","p":[0,4,-6],"r":0,"o":{"rate":2.2,"big":True},"s":1.2},pup(7,-2,'doctor','shock',-0.5,1.3,(0,4,-6))],ov=[big(0,"MÁS INSULINA"),pill("INSULINA DE SOBRA EN LA SANGRE",0.8,3.8,"red")],cam="push",d=20,h=3,focus=[0,4,-6],look="ex_dark"),
 dict(props=[{"k":"skincells","p":[0,1,-6],"r":0,"o":{"l0":2,"l1":2,"d0":0,"d1":0,"dur":2},"s":1.0},pup(10,-2,'doctor','present',-0.7,1.4,(0,3,-6))],ov=[pill("LA INSULINA LLEGA A LA PIEL"),panel([["EPIDERMIS · CAPA SUPERIOR","navy"]],1.2,3.0)],cam="orbit",d=24,h=7,focus=[0,3,-6],sp=0.1,look="ex_dark"),
 dict(props=[{"k":"skincells","p":[0,1,-6],"r":0,"o":{"l0":2,"l1":6,"d0":0.1,"d1":0.35,"dur":3.5},"s":1.0},pup(-10,-2,'doctor','cheer',0.7,1.4,(0,3,-6))],ov=[big(0,"SE MULTIPLICAN"),pill("LA PIEL SE ENGRUESA",0.6,3.4)],cam="push",d=26,h=7,focus=[0,3,-6],look="ex_dark"),
 dict(props=[{"k":"skincells","p":[0,1,-6],"r":0,"o":{"l0":6,"l1":6,"d0":0.35,"d1":0.95,"dur":3.5,"mel":True},"s":1.0},pup(10,-2,'doctor','point',-0.7,1.4,(0,0,-3.6))],ov=[pill("MELANOCITOS"),big(0,"MELANINA = COLOR OSCURO",None,0.8)],cam="drift",d=22,h=3,focus=[0,1,-6],look="ex_dark"),
 dict(props=[napeman(from_=0,to=1,dur=3.2,sw=0.4),pup(7,-3,'doctor','cheer',-0.5,1.25)],ov=[big(0,"ASÍ NACE LA MANCHA"),pill("OSCURA Y ATERCIOPELADA",0.8,3.4)],cam="orbit",d=16,h=3.5,focus=F,sp=0.12,look="ex_day"),
 dict(props=[napeman(patch=1,ring=True,sw=0.3),pup(-6.5,-3,'woman','talk',0.5,1.25)],ov=[pill("PLIEGUES"),pill("ROCE TODO EL DÍA",1.2,3.0,"red")],cam="push",d=16,h=3.5,focus=F,look="ex_day"),
 dict(props=[napeman(patch=1,scrub=True,ring=True,sw=0.15)],ov=[big(0,"FRICCIÓN + CALOR"),pill("MÁS RESPUESTA A LA INSULINA",1.0,3.4,"red")],cam="drift",d=14,h=3.5,focus=F,look="ex_sunset"),
 dict(props=[napeman(patch=1,ring=True,sw=0.5),pup(6.5,-3,'doctor','point',-0.5,1.25)],ov=[big(0,"UNA SEÑAL VISIBLE"),pill("ALGO PASA POR DENTRO",1.0,3.4)],cam="orbit",d=16,h=3.5,focus=F,sp=0.1,look="ex_day"),
 dict(props=[pup(0,-3,'doctor','present',0,1.1,(0,2,0))],ov=[panel([["PREDIABETES","red"],["SOBREPESO","red"],["OVARIO POLIQUÍSTICO","red"]],0.5,4.6)],cam="push",d=15,h=3.5,focus=[0,4,-3],look="ex_day"),
 dict(props=[pup(-3.2,-3,'doctor','present',0.35,0.95,(3.5,2,-3)),pup(3.2,-3,'student','worry',-0.35,0.95,(-3.5,2,-3))],ov=[big(0,"VE AL MÉDICO"),pill("ANÁLISIS DE GLUCOSA E INSULINA",0.8,3.6)],cam="drift",d=15,h=3.5,focus=[0,3.5,-3],look="ex_day"),
 dict(props=[napeman(from_=1,to=0.15,dur=5,sw=0.4),pup(7,-3,'doctor','cheer',-0.5,1.25)],ov=[big(0,"PUEDE MEJORAR"),pill("LA PIEL SE ACLARA",1.0,3.4)],cam="orbit",d=16,h=3.5,focus=F,sp=0.12,look="ex_sunset"),
 dict(props=[pup(-3.2,-3,'traveler','cheer',0.4,0.9,(0,2,-3)),pup(3.2,-3,'woman','wave',-0.4,0.9,(0,2,-3))],ov=[panel([["MUÉVETE CADA DÍA","navy"],["DUERME BIEN","navy"],["MENOS AZÚCAR Y HARINAS","navy"]],0.5,5.0)],cam="drift",d=20,h=3.5,focus=[0,3.5,-3],look="ex_sunset"),
 dict(props=[napeman(patch=0.9,scrub=True,sw=0.15),pup(-6.5,-3,'doctor','shrug',0.5,1.25)],ov=[stamp("NI JABÓN NI CREMA",50,24,0.6,3.2),pill("TRATA LA CAUSA",1.8,2.8,"red")],cam="drift",d=14,h=3.5,focus=F,look="ex_day"),
 dict(props=[napeman(patch=1,ring=True,sw=0.4),pup(6.5,-3,'woman','think',-0.5,1.25)],ov=[big(0,"NO LA FROTES"),pill("ESCÚCHALA",1.0,2.6)],cam="push",d=15,h=3.5,focus=F,look="ex_sunset"),
 dict(props=[pup(-3.2,-3,'doctor','wave',0.35,0.95,(0,2,-3)),pup(3.2,-3,'woman','wave',-0.35,0.95,(0,2,-3))],ov=[big(0,"¡SÍGUEME!"),pill("PARA EL SIGUIENTE VIDEO",0.6,3.4)],cam="pull",d=17,h=3.5,focus=[0,3.5,-3],look="ex_sunset"),
]
assert len(S)==len(T)==len(KEYS),(len(S),len(T),len(KEYS))
sc=[]
for i,(s,t,k) in enumerate(zip(S,T,KEYS)):
    for p in s['props']:
        if p['k']=='napeman' and 'from_' in p['o']:p['o']['pa']=p['o'].pop('from_');p['o']['pb']=p['o'].pop('to')
    x=dict(text=t,key=k,env="diorama",look=s['look'],props=s['props'],actors=[],fx=[],ov=s['ov'],cam=s['cam'],d=s['d'],h=s['h'],a=0,focus=s['focus'])
    if 'sp' in s:x['sp']=s['sp']
    sc.append(x)
json.dump(dict(title="Manchas oscuras en el cuello",style="explain",scenes=sc),open('proyectos/10_manchas_cuello/script.json','w'),ensure_ascii=False,indent=1)
print(len(sc))
