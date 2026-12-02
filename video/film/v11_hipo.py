import json
T=[
("¿Sabías que el hipo es un reflejo que quizá heredamos de nuestros antepasados anfibios, y que tu cuerpo lo hace sin pedirte permiso?","antepasados anfibios"),
("Para entenderlo, miremos tu cuerpo por dentro. Debajo de los pulmones hay un músculo en forma de cúpula: el diafragma.","el diafragma"),
("Cada vez que respiras, el diafragma se contrae y baja, los pulmones se expanden, y el aire entra.","el aire entra"),
("Cuando se relaja, sube de nuevo, y el aire sale. Normalmente, todo ocurre con un ritmo suave y ordenado.","ritmo suave"),
("Pero a veces, algo irrita los nervios que controlan ese músculo: el nervio frénico, y el nervio vago.","el nervio frénico"),
("Puede ser comer muy rápido, tragar aire, una bebida con gas, comida muy picante, o una emoción fuerte.","comer muy rápido"),
("El estómago lleno se estira, empuja el diafragma desde abajo, y los nervios se alteran.","el estómago lleno"),
("Esos nervios envían la señal a un centro de control en el tronco cerebral, justo encima de la médula.","el tronco cerebral"),
("Y el cerebro responde con una orden equivocada: contraer el diafragma de golpe, en un espasmo.","un espasmo"),
("El diafragma tira hacia abajo, y el aire entra a toda velocidad hacia los pulmones.","a toda velocidad"),
("Pero apenas treinta y cinco milésimas de segundo después, la glotis, la entrada de tus cuerdas vocales, se cierra de golpe.","la glotis"),
("El aire choca contra esa puerta cerrada, las cuerdas vocales vibran, y suena: ¡hip!","¡hip!"),
("Ese ciclo se repite una y otra vez, entre cuatro y sesenta veces por minuto.","sesenta veces por minuto"),
("¿Y por qué existe un reflejo tan raro? Los científicos tienen una teoría fascinante.","una teoría fascinante"),
("Los renacuajos respiran con branquias, y hacen un movimiento casi idéntico: tragan agua, y cierran la glotis para que no entre a los pulmones.","los renacuajos"),
("Ese circuito pudo quedarse en nuestro cerebro, como una huella de nuestros antepasados.","una huella"),
("Otra idea dice que ayuda a los bebés a sacar el aire del estómago mientras toman leche.","los bebés"),
("De hecho, los bebés tienen hipo incluso dentro del vientre de su madre.","dentro del vientre"),
("Casi siempre, el hipo desaparece solo en pocos minutos.","pocos minutos"),
("Aguantar la respiración, o beber agua fría despacio, sube el dióxido de carbono o estimula el nervio vago, y eso puede calmar el reflejo.","agua fría"),
("Pero si el hipo dura más de dos días, consulta al médico, porque puede ser señal de otro problema.","más de dos días"),
("El récord lo tiene un hombre que tuvo hipo durante sesenta y ocho años seguidos.","sesenta y ocho años"),
("Así que la próxima vez que te dé hipo, recuerda: es tu cerebro, repitiendo un reflejo de hace millones de años.","millones de años"),
("¿Qué otra cosa de tu cuerpo quieres entender? Escríbelo en los comentarios, y sígueme para el siguiente video.","sígueme"),
]
Z=-6
def torso(**o):return {"k":"torso","p":[0,0,Z],"r":0,"o":o,"s":1.0}
def pup(x,z,role,act,r=0,s=1.0,look=(0,3,Z),**kw):
    o={"role":role,"act":act,"seed":int(abs(x*7+z))%9,"look":list(look)};o.update(kw);return {"k":"puppet","p":[x,0,z],"r":r,"s":s,"o":o}
def PR(k,x,y,z,s=1.0,r=0,**o):return {"k":k,"p":[x,y,z],"r":r,"o":o,"s":s}
def big(txt,at=0.2,d=3.6,pos="top"):return {"k":"big","text":txt,"sub":None,"t":at,"d":d,"pos":pos,"gold":True}
def pill(txt,at=0.3,d=3.8,style="navy"):return {"k":"pill","text":txt,"style":style,"t":at,"d":d}
def stamp(txt,x=50,y=50,at=1.0,d=2.6,r=-6):return {"k":"stamp","text":txt,"x":x,"y":y,"t":at,"d":d,"r":r}
def panel(rows,at=0.6,d=4.0):return {"k":"panel","rows":rows,"t":at,"d":d}
FULL=[0,8,Z];DIA=[0,5,Z];NECK=[0,11.3,Z];HEAD=[0,12.8,Z]
S=[
 dict(props=[pup(0,-3,'student','hic',0,1.0,(0,2,0)),PR('tadpole',5,5,-8,0.5)],ov=[big("EL HIPO"),stamp("¡HIP!",50,40,0.8,2.2)],cam="push",d=15,h=3,focus=[1,3,-3],look="ex_day"),
 dict(props=[torso(xa=0.3,xb=1,xd=0.6,xdur=1.6,hl=['diaphragm'],spin=0.2)],ov=[pill("POR DENTRO"),big("EL DIAFRAGMA",2.4,3.6)],cam="orbit",d=32,h=1,focus=[0,6.5,Z],sp=0.1,look="ex_dark"),
 dict(props=[torso(xr=1,hl=['diaphragm','lungs'])],ov=[pill("SE CONTRAE Y BAJA"),pill("ENTRA EL AIRE",1.8,3.0,"red")],cam="push",d=24,h=1,focus=[0,6.5,Z],look="ex_dark"),
 dict(props=[torso(xr=1,mode='calm',hl=['lungs'],spin=0.3)],ov=[big("RITMO SUAVE"),pill("SE RELAJA · SALE EL AIRE",0.8,3.6)],cam="drift",d=28,h=1,a=4,focus=[0,7,Z],look="ex_dark"),
 dict(props=[torso(xr=1,hl=['phrenic','vagus'],sig='both',spin=0.25)],ov=[panel([["NERVIO FRÉNICO","navy"],["NERVIO VAGO","red"]],0.6,4.2)],cam="orbit",d=32,h=1,focus=[0,8,Z],sp=0.1,look="ex_dark"),
 dict(props=[pup(-1.8,-3,'student','hic',0.35,1.0,(2,2,-3)),PR('sandwich',1.6,0,-2,0.8),PR('can',3.0,0,-2.5,0.8)],ov=[panel([["COMER RÁPIDO","navy"],["TRAGAR AIRE","navy"],["BEBIDAS CON GAS","navy"],["PICANTE · EMOCIONES","red"]],0.4,5.2)],cam="push",d=21,h=3,focus=[0.5,3,-3],look="ex_day"),
 dict(props=[torso(xr=1,full=True,irr=True,hl=['stomach','diaphragm'],sig='up')],ov=[pill("ESTÓMAGO LLENO"),pill("EMPUJA EL DIAFRAGMA",1.6,3.0,"red")],cam="push",d=22,h=0.5,focus=[0,5.5,Z],look="ex_dark"),
 dict(props=[PR('brainstem',0,3,Z,1.0)],ov=[big("TRONCO CEREBRAL"),pill("CENTRO DE CONTROL",1.0,3.6)],cam="orbit",d=30,h=1,focus=[0,3,Z],sp=0.12,look="ex_dark"),
 dict(props=[PR('brainstem',0,3,Z,1.0,fast=True)],ov=[stamp("¡ORDEN EQUIVOCADA!",50,30,0.6,2.8),pill("CONTRAER DE GOLPE",1.6,3.0,"red")],cam="push",d=28,h=1,focus=[0,3,Z],look="ex_dark"),
 dict(props=[torso(xr=1,mode='hic',hl=['diaphragm','lungs'])],ov=[big("ESPASMO"),pill("EL AIRE ENTRA DE GOLPE",0.8,3.6,"red")],cam="push",d=26,h=1,focus=[0,7,Z],look="ex_dark"),
 dict(props=[PR('glottis',0,4,Z,1.0)],ov=[big("0,035 SEGUNDOS"),pill("LA GLOTIS SE CIERRA",1.0,3.8,"red")],cam="orbit",d=22,h=2,focus=[0,4,Z],sp=0.08,look="ex_dark"),
 dict(props=[PR('glottis',0,4,Z,1.0)],ov=[stamp("¡HIP!",50,36,0.6,2.0),stamp("¡HIP!",50,36,3.0,2.0,6)],cam="push",d=20,h=1,focus=[0,5,Z],look="ex_dark"),
 dict(props=[torso(xr=1,mode='hic',hl=['diaphragm','glottis'],spin=0.3)],ov=[big("4 A 60 POR MINUTO")],cam="drift",d=32,h=1,a=5,focus=[0,8,Z],look="ex_dark"),
 dict(props=[pup(0,-3,'scientist','think',0,1.0,(0,2,0))],ov=[big("¿POR QUÉ EXISTE?"),pill("UNA TEORÍA FASCINANTE",0.8,3.4)],cam="push",d=12,h=3,focus=[0,3,-3],look="ex_day"),
 dict(props=[PR('tadpole',0,4,Z,1.3)],ov=[pill("RENACUAJOS: BRANQUIAS"),pill("TRAGAN AGUA · CIERRAN LA GLOTIS",1.8,3.6,"red")],cam="orbit",d=26,h=2,focus=[0,4,Z],sp=0.12,look="ex_green"),
 dict(props=[PR('tadpole',-6,7,Z-4,0.8),torso(xr=1,mode='hic',hl=['center'],spin=0.2)],ov=[big("UNA HUELLA ANTIGUA"),pill("MILLONES DE AÑOS",1.0,3.4)],cam="pull",d=32,h=2,focus=[-1,8,Z],look="ex_dark"),
 dict(props=[PR('womb',0,5,Z,0.9)],ov=[pill("SACAR EL AIRE DEL ESTÓMAGO"),big("LOS BEBÉS",0.2,3.0)],cam="orbit",d=26,h=1,focus=[0,5,Z],sp=0.1,look="ex_sunset"),
 dict(props=[PR('womb',0,5,Z,1.0)],ov=[big("HIPO ANTES DE NACER"),stamp("¡HIP!",58,44,1.2,1.6)],cam="push",d=24,h=1,focus=[0,5,Z],look="ex_sunset"),
 dict(props=[pup(-1.5,-3,'student','hic',0.35,1.0,(3,2,-3)),PR('clock',2.2,0,-3.5,0.25)],ov=[big("PASA SOLO"),pill("EN POCOS MINUTOS",0.8,3.2)],cam="push",d=15,h=3,focus=[0,3,-3],look="ex_day"),
 dict(props=[pup(0,-3,'student','drink',0,1.0,(0,2,0),tool='glass')],ov=[panel([["AGUANTAR LA RESPIRACIÓN","navy"],["AGUA FRÍA, DESPACIO","navy"],["+ CO₂ · NERVIO VAGO","red"]],0.5,5.0)],cam="push",d=14,h=3,focus=[0,3.4,-3],look="ex_day"),
 dict(props=[pup(-2.5,-3,'doctor','present',0.35,1.0,(3,2,-3)),pup(2.5,-3,'student','hic',-0.35,1.0,(-3,2,-3))],ov=[big("+ DE 2 DÍAS"),pill("CONSULTA AL MÉDICO",0.8,3.6,"red")],cam="drift",d=19,h=3,a=2,focus=[0,3,-3],look="ex_day"),
 dict(props=[pup(0,-3,'homeowner','hic',0,1.0,(0,2,0),hold='68 AÑOS')],ov=[big("68 AÑOS CON HIPO"),pill("RÉCORD MUNDIAL",1.0,3.2,"red")],cam="push",d=12,h=3,focus=[0,3,-3],look="ex_sunset"),
 dict(props=[torso(xr=1,mode='hic',hl=['center'],spin=0.3),PR('tadpole',8,10,Z-6,0.7)],ov=[big("UN REFLEJO ANTIGUO"),pill("TU CEREBRO LO REPITE",1.0,3.6)],cam="pull",d=32,h=2,focus=[2,8,Z],look="ex_sunset"),
 dict(props=[pup(-2.5,-3,'doctor','wave',0.35,1.0,(0,2,-3)),pup(2.5,-3,'student','wave',-0.35,1.0,(0,2,-3))],ov=[big("¡SÍGUEME!"),pill("PARA EL SIGUIENTE VIDEO",0.6,3.4)],cam="pull",d=19,h=3,focus=[0,3,-3],look="ex_sunset"),
]
assert len(S)==len(T)
sc=[]
for s,(t,k) in zip(S,T):
    x=dict(text=t,key=k,env="diorama",look=s['look'],props=s['props'],actors=[],fx=[],ov=s['ov'],cam=s['cam'],d=s['d'],h=s['h'],a=s.get('a',0),focus=s['focus'])
    if 'sp' in s:x['sp']=s['sp']
    sc.append(x)
json.dump(dict(title="Por qué te da hipo",style="explain",scenes=sc),open('proyectos/11_hipo/script.json','w'),ensure_ascii=False,indent=1)
txt=' '.join(t for t,_ in T);open('proyectos/11_hipo/texto.txt','w').write(txt);print(len(sc),len(txt))
