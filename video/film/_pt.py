import sys,os;sys.path.insert(0,os.path.dirname(__file__))
from dsl import *
sc=[
 X("¿Sabías que esto es una prueba?","prueba",'ex_day',[P('puppet',0,0,-4,0,s=1.0,role='engineer',act='present',hold=None)],[pill('PRUEBA')],'push',d=14,h=3,focus=[0,3.5,-4]),
 X("Segunda","x",'ex_day',[P('puppet',-3,0,-4,0.4,role='scientist',act='point'),P('puppet',3,0,-4,-0.4,role='banker',act='shock')],[pill('DOS')],'push',d=16,h=3,focus=[0,3.5,-4]),
 X("Tercera","x",'ex_sunset',[P('puppet',0,0,-4,0,role='thief',act='hold',hold='LA CLAVE')],[pill('TRES')],'push',d=14,h=3,focus=[0,3.5,-4]),
 X("Cuarta","x",'ex_night',[P('puppet',-3,0,-4,0.3,role='woman',act='cheer'),P('puppet',0,0,-5,0,role='doctor',act='think'),P('puppet',3,0,-4,-0.3,role='astronaut',act='wave')],[pill('CUATRO')],'push',d=18,h=3,focus=[0,3.5,-4]),
]
save('test','pt',sc)
