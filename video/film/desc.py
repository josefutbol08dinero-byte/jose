import json,os,re
D={
'01_electricidad':('⚡ ¿Cómo llega la electricidad del enchufe a la batería de tu celular? El viaje es increíble.','#electricidad #ciencia #curiosidades #sabiasque #tecnologia #celular #aprendeentiktok #fyp'),
'02_amberes':('💎 El atraco de Amberes: la bóveda "imposible" que fue vaciada sin un solo disparo.','#amberes #robo #diamantes #crimenreal #historia #misterio #sabiasque #fyp'),
'03_cerebro_sueno':('🧠 ¿Qué pasa en tu cerebro justo cuando te quedas dormido? Te va a sorprender.','#cerebro #sueño #dormir #neurociencia #curiosidades #sabiasque #aprendeentiktok #fyp'),
'04_motor_auto':('🚗 Cada vez que pisas el acelerador, tu motor hace miles de explosiones por minuto.','#motor #autos #mecanica #ingenieria #curiosidades #sabiasque #aprendeentiktok #fyp'),
'05_cajero_automatico':('🏧 ¿Cómo sabe el cajero automático cuánto dinero tienes? Este es el viaje de tu tarjeta.','#cajero #banco #dinero #tecnologia #curiosidades #sabiasque #finanzas #fyp'),
'06_fortaleza':('🕳️ Fingieron vender césped, cavaron 78 metros y vaciaron un banco central. Brasil 2005.','#robo #fortaleza #brasil #crimenreal #historia #bancocentral #sabiasque #fyp'),
'07_ojos':('👁️ ¿Cómo funcionan tus ojos? Lo que ves llega al revés y tu cerebro lo arregla.','#ojos #vista #cuerpohumano #ciencia #curiosidades #sabiasque #aprendeentiktok #fyp'),
'08_gps':('📍 ¿Cómo sabe tu celular dónde estás? Satélites, relojes atómicos y un poco de Einstein.','#gps #satelites #tecnologia #celular #ciencia #curiosidades #sabiasque #fyp'),
'09_herida':('🩹 En cuanto te cortas, tu cuerpo activa un equipo de emergencia. Así te repara.','#herida #cuerpohumano #salud #ciencia #curiosidades #sabiasque #aprendeentiktok #fyp'),
'10_gardner':('🖼️ El mayor robo de arte de la historia: 13 obras desaparecidas y los marcos siguen vacíos.','#arte #robo #gardner #misterio #crimenreal #historia #sabiasque #fyp'),
'11_refrigerador':('🧊 ¿Cómo enfría realmente tu refrigerador? No fabrica frío: mueve el calor.','#refrigerador #fisica #ciencia #hogar #curiosidades #sabiasque #aprendeentiktok #fyp'),
'12_pulmones':('🫁 Respiras 20.000 veces al día sin pensarlo. Así funcionan tus pulmones.','#pulmones #respirar #cuerpohumano #ciencia #curiosidades #sabiasque #salud #fyp'),
'13_cohete':('🚀 ¿Cómo logra un cohete escapar de la Tierra? La física detrás del despegue.','#cohete #espacio #nasa #fisica #ciencia #curiosidades #sabiasque #fyp'),
'14_abagnale':('✈️ Fue piloto, médico y abogado sin tener título. La historia real de Frank Abagnale.','#abagnale #atrapame #historiareal #crimenreal #estafador #sabiasque #misterio #fyp'),
}
for pid,(cap,tags) in D.items():
    f=f'proyectos/{pid}/texto.txt'
    if not os.path.exists(f):continue
    t=open(f).read();hook=re.split(r'(?<=[?.!])\s',t)[0]
    txt=f"{cap}\n\n{hook}\n\n👇 Dime en comentarios qué quieres entender después y sígueme para más.\n\n{tags}\n"
    open(f'proyectos/{pid}/descripcion.txt','w').write(txt)
print('ok')
