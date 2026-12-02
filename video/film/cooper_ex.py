import json,os
def big(text,sub=None,t=0.2,d=3.6,pos='top',gold=False): return dict(k='big',text=text,sub=sub,t=t,d=d,pos=pos,gold=gold)
def pill(text,style='navy',t=0.3,d=3.8): return dict(k='pill',text=text,style=style,t=t,d=d)
def stamp(text,x=50,y=46,t=1.0,d=2.6,r=-8): return dict(k='stamp',text=text,x=x,y=y,t=t,d=d,r=r)
def panel(rows,t=1.6,d=2.6): return dict(k='panel',rows=rows,t=t,d=d)
def P(k,x,y,z,r=0,s=None,**o):
    d=dict(k=k,p=[x,y,z],r=r,o=o)
    if s: d['s']=s
    return d
def X(text,key,look,props,ov,cam='push',d=22,h=5,a=0,focus=None,fx=None,**kw):
    return dict(text=text,key=key,env='diorama',look=look,props=props,actors=[],fx=fx or [],ov=ov,cam=cam,d=d,h=h,a=a,focus=focus or [0,3,-6],**kw)
CAB=lambda: P('cabin',0,0,0,0,n=8)
sc=[
 X("El 24 de noviembre de 1971, un hombre desconocido compró un boleto de avión, y cometió el crimen perfecto.","el crimen perfecto",'ex_day',[P('jet',0,9,-34,1.2,s=0.9)],[big('24 NOV 1971',gold=True,d=3.6),pill('EL CRIMEN PERFECTO','red',1.2,3.4)],'crane_down',d=36,h=10,focus=[0,8,-30]),
 X("Era el día antes de Acción de Gracias, y el aeropuerto de Portland estaba lleno de viajeros.","aeropuerto de Portland",'ex_day',[P('bank',0,0,-18,0,label='AEROPUERTO',s=1.0),P('crowd',0,0,-2,0,n=90,cols=18,face=0)],[pill('PORTLAND · OREGÓN')],'drift',d=26,h=6,a=6,focus=[0,4,-8]),
 X("Entre la multitud, un hombre de traje oscuro y corbata negra pagó veinte dólares por un vuelo corto a Seattle.","traje oscuro",'ex_day',[P('crowd',0,0,-8,0,n=60,cols=15,face=0),P('cooper',0,0,-1,0,s=1.15)],[big('$20',sub='SOLO IDA A SEATTLE',gold=True,d=3.4),pill('TRAJE OSCURO · CORBATA NEGRA')],'push',d=14,h=4,focus=[0,3,-3]),
 X("Dio un nombre falso: Dan Cooper.","Dan Cooper",'ex_dark',[P('cooper',0,0,-2,0,s=1.5)],[stamp('DAN COOPER',50,44,0.7,2.6,-6),pill('¿NOMBRE FALSO?','white')],'push',d=12,h=4,focus=[0,3.5,-2]),
 X("El avión era un Boeing 727 de Northwest Orient, el vuelo trescientos cinco, con treinta y seis pasajeros.","treinta y seis pasajeros",'ex_day',[P('jet',0,0,-22,1.2,s=1.0)],[big('36 PASAJEROS',d=3.6),pill('VUELO 305 · BOEING 727')],'orbit',d=40,h=10,sp=0.16,focus=[0,5,-22]),
 X("Cooper se sentó en la fila dieciocho, encendió un cigarrillo, y pidió un bourbon con soda.","bourbon con soda",'ex_gray',[CAB(),P('cooper',-3.8,0.4,-6.4,0,sit=True,drink=True),P('glass',-2.4,1.9,-6.0,0,s=0.6)],[pill('FILA 18 · BOURBON CON SODA')],'push',d=14,h=4,a=4,focus=[-3,3,-6.4]),
 X("Poco después del despegue, le entregó una nota a la azafata.","una nota",'ex_gray',[CAB(),P('cooper',-3.8,0.4,-6.4,0,sit=True),P('attendant',-1.0,0,-6.0,-1.2)],[pill('LA NOTA','white')],'drift',d=14,h=4,a=4,focus=[-2,3,-6.2]),
 X("Ella la guardó sin leerla, pensando que era el número de teléfono de un admirador.","número de teléfono",'ex_gray',[CAB(),P('attendant',0.6,0,-6.0,-1.57,s=1.2)],[pill('FLORENCE SCHAFFNER')],'push',d=12,h=4,a=3,focus=[0,3.4,-6]),
 X("Entonces Cooper se inclinó y le susurró: señorita, mejor léala, tengo una bomba.","tengo una bomba",'ex_dark',[P('cooper',-2.2,0,-2,0.5,s=1.4),P('attendant',2.2,0,-2,-0.5,s=1.4,panic=True)],[stamp('BOMBA',50,46,0.9,2.8,-6),pill('“TENGO UNA BOMBA”','red')],'push',d=13,h=4,focus=[0,3.5,-2]),
 X("Abrió su maletín: dentro había cables, y varios cilindros rojos.","cilindros rojos",'ex_dark',[P('table',0,0,-2),P('briefcase',0,0,-2,0,s=1.6)],[pill('CILINDROS ROJOS · CABLES','red'),big('EL MALETÍN',pos='top',d=3.0)],'crane_down',d=12,h=5,focus=[0,1.6,-2]),
 X("Sus exigencias eran claras: doscientos mil dólares en billetes de veinte, y cuatro paracaídas.","doscientos mil dólares",'ex_dark',[P('table',0,0,-2),P('bundle',0,1.3,-2,0,s=1.6),P('chute',-9,7,-12,0,s=0.55),P('chute',9,7,-12,0,s=0.55,col='#3a7cc5')],[big('$200.000',gold=True,d=3.8),pill('+ 4 PARACAÍDAS')],'push',d=14,h=5,focus=[0,3,-4]),
 X("También pidió un camión de combustible esperando en Seattle.","camión de combustible",'ex_day',[P('jet',-4,0,-22,1.57,s=0.9),P('fueltruck',9,0,-8,-0.6)],[pill('COMBUSTIBLE EN SEATTLE')],'drift',d=30,h=6,a=8,focus=[0,4,-14]),
 X("El piloto avisó por radio, y el FBI comenzó a reunir el dinero en tiempo récord.","el dinero",'ex_sunset',[P('bank',0,0,-18,0,label='FBI'),P('moneypile',0,0,-5,0,n=300,layout='pyramid',s=0.9)],[big('10.000 BILLETES',gold=True,d=3.6),pill('EL FBI REÚNE EL DINERO','red')],'push',d=30,h=8,focus=[0,4,-8]),
 X("Durante horas, el avión dio vueltas sobre Seattle, mientras Cooper esperaba tranquilo, bebiendo su bourbon.","esperaba tranquilo",'ex_day',[P('map',0,0,-4,0,s=0.8)],[pill('SEATTLE · A LA ESPERA')],'top',d=26,h=6,focus=[0,0,-4]),
 X("Al aterrizar, liberó a los pasajeros y a dos azafatas, a cambio del dinero y los paracaídas.","a cambio del dinero",'ex_day',[P('jet',0,0,-22,1.57,s=1.0),P('crowd',-4,0,-3,0,n=36,cols=12,face=0,s=0.9)],[big('36 LIBERADOS',gold=True,d=3.4),pill('INTERCAMBIO POR EL DINERO')],'drift',d=28,h=6,a=7,focus=[0,3,-10]),
 X("Entonces ordenó volar hacia México, a baja altura y baja velocidad.","baja altura y baja velocidad",'ex_day',[P('map',0,0,-4,0,s=0.8)],[pill('RUMBO A MÉXICO · 10.000 PIES')],'top',d=26,h=6,focus=[0,0,-4]),
 X("Y exigió dejar abierta la escalera trasera.","escalera trasera",'ex_night',[P('jet',0,5,-16,2.0,s=1.2,open=True)],[pill('ESCALERA TRASERA ABIERTA','red')],'orbit',d=34,h=7,sp=0.2,focus=[0,5,-16]),
 X("Alrededor de las ocho de la noche, entre lluvia y viento helado, los pilotos sintieron un cambio de presión.","cambio de presión",'ex_night',[P('jet',0,5,-16,1.4,s=1.2,open=True)],[big('~8:00 PM',gold=True,d=3.4),pill('CAMBIO DE PRESIÓN')],'low',d=34,h=6,fx=['rain'],focus=[0,5,-16]),
 X("Cooper había saltado al vacío, en plena oscuridad, con el dinero atado a la cintura.","saltado al vacío",'ex_night',[P('pines',0,0,-18,0,n=140,w=120,d=90,dark=True),P('cooper',0,30,-8,0,s=1.1,fall=True,y0=30,v=5)],[pill('CON EL DINERO ATADO','red'),big('EL SALTO',pos='top',d=3.0)],'crane_down',d=30,h=12,fx=['rain'],focus=[0,12,-8]),
 X("Nadie lo vio caer. Nadie supo dónde aterrizó.","Nadie lo vio caer",'ex_night',[P('pines',0,0,-20,0,n=160,w=130,d=100,dark=True)],[stamp('¿DÓNDE?',50,44,0.7,3.0,-6)],'crane_down',d=36,h=14,focus=[0,4,-14]),
 X("El avión aterrizó en Reno, y los agentes subieron a bordo: la cabina estaba vacía.","la cabina estaba vacía",'ex_day',[P('jet',0,0,-22,1.57,s=1.0),P('merchants',-4,0,-3,0,n=6,march=0)],[big('CABINA VACÍA',d=3.4),pill('RENO · NEVADA')],'push',d=28,h=6,focus=[0,4,-10]),
 X("Dejó atrás su corbata, y ocho colillas de cigarrillo.","ocho colillas",'ex_dark',[P('cigs',0,0,-2,0,s=1.3)],[pill('PISTAS: SU CORBATA Y 8 COLILLAS'),big('LAS PISTAS',pos='top',d=3.0)],'crane_down',d=11,h=5,focus=[0,1,-2]),
 X("Los periódicos lo llamaron D. B. Cooper, por un error de prensa, y nació una leyenda.","un error de prensa",'ex_day',[P('news',0,0,-3,0,s=1.5,title='EL DIARIO',lines=['D. B. COOPER:','EL HOMBRE QUE','SALTÓ CON $200.000'])],[pill('NACE LA LEYENDA','white')],'push',d=20,h=4,focus=[0,4.5,-3]),
 X("Cientos de agentes rastrearon los bosques durante meses, pero no encontraron ni un solo rastro.","ni un solo rastro",'ex_green',[P('pines',0,0,-10,0,n=90,w=80,d=50),P('merchants',-6,0,2,0,n=8,march=1)],[pill('MESES DE BÚSQUEDA')],'drift',d=26,h=7,a=7,focus=[0,4,-8]),
 X("El FBI investigó durante cuarenta y cinco años, a más de ochocientos sospechosos.","más de ochocientos sospechosos",'ex_sunset',[P('crowd',0,0,-4,0,n=80,cols=16,face=0)],[big('800+',sub='SOSPECHOSOS',gold=True,d=3.8),pill('45 AÑOS DE INVESTIGACIÓN')],'push',d=22,h=5,focus=[0,4,-5]),
 X("Hasta que en 2016 cerró oficialmente el caso, sin resolverlo.","sin resolverlo",'ex_sunset',[P('bank',0,0,-14,0,label='FBI')],[big('2016',gold=True,d=3.4),stamp('CASO CERRADO',50,48,1.2,2.8,-6)],'push',d=26,h=6,focus=[0,5,-12]),
 X("Pero en 1980, un niño de ocho años encontró algo a orillas del río Columbia.","río Columbia",'ex_day',[P('riverbank',0,0,-4,0),P('person',0,0.1,-1,0.5,s=0.62,seed=2)],[big('1980',gold=True,d=3.4),pill('RÍO COLUMBIA · NIÑO DE 8 AÑOS')],'push',d=18,h=5,focus=[0,2,-3]),
 X("Eran fajos de billetes podridos por el agua, unos cinco mil ochocientos dólares, con los números de serie del rescate.","números de serie",'ex_day',[P('riverbank',0,0,-4,0),P('bundle',-1.6,0.4,-2,0.4,s=0.8),P('bundle',1.4,0.4,-3,-0.3,s=0.7),P('bundle',0,0.4,-1.2,0.1,s=0.6)],[big('$5.800',gold=True,d=3.6),pill('NÚMEROS DE SERIE IGUALES','red')],'crane_down',d=12,h=5,focus=[0,1,-2.4]),
 X("Fue la única pista física del dinero, que nunca más volvió a aparecer.","única pista física",'ex_gray',[P('moneypile',0,0,-8,0,n=420,layout='pyramid',s=1.0),P('bundle',0,0.6,-0.6,0,s=0.5)],[pill('ÚNICA PISTA FÍSICA','red'),big('$194.200',sub='NUNCA APARECIERON',gold=True,pos='top',d=3.6)],'pull',d=22,h=6,focus=[0,3,-6]),
 X("Desde entonces, los Boeing 727 llevan un dispositivo que impide abrir la escalera trasera en pleno vuelo.","impide abrir la escalera",'ex_day',[P('jet',0,5,-18,2.1,s=1.2,open=False)],[pill('EL DISPOSITIVO COOPER'),big('ESCALERA BLOQUEADA',pos='top',d=3.4)],'orbit',d=40,h=8,sp=0.18,focus=[0,5,-18]),
 X("¿Sobrevivió a la caída, o murió en el bosque? Nadie lo sabe.","Nadie lo sabe",'ex_night',[P('pines',0,0,-16,0,n=100,w=100,d=60,dark=True),P('hood',0,0,-3,0,s=1.1,fade=True,walk=True)],[pill('NADIE LO SABE','white'),stamp('¿VIVO?',50,44,0.8,2.6,-6)],'push',d=22,h=5,focus=[0,4,-4]),
 X("Hoy, sigue siendo el único secuestro aéreo sin resolver en la historia de Estados Unidos.","sin resolver",'ex_sunset',[P('poster',0,0,-5,0,s=1.2),P('jet',-16,6,-26,1.2,s=0.5)],[pill('CASO SIN RESOLVER · 1971','red')],'drift',d=24,h=5,a=6,focus=[0,4,-5]),
 X("¿Qué crees que pasó? Cuéntamelo en los comentarios, y sígueme para la siguiente historia.","¿Qué crees que pasó?",'ex_sunset',[P('jet',0,7,-26,1.3,s=1.0),P('crowd',0,0,-8,0,n=90,cols=18,face=0)],[pill('SÍGUEME','red',1.2,3.6)],'pull',d=28,h=7,focus=[0,5,-12]),
]
D='proyectos/14_dbcooper';os.makedirs(D,exist_ok=True)
json.dump(dict(title="El misterio de D. B. Cooper",style='explain',scenes=sc),open(D+'/script.json','w'),ensure_ascii=False,indent=1)
open(D+'/texto.txt','w').write(" ".join(s['text'] for s in sc))
print(len(sc),sum(len(s['text'].split()) for s in sc),'palabras')
