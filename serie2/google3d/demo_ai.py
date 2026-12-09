import importlib.util, os
from PIL import Image
sp=importlib.util.spec_from_file_location('comp','comp.py'); C=importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
SRC=Image.open('ai/s00.png').convert('RGB')
# movimiento de cámara: 3 "tomas" del mismo plano (general, zoom a caras, zoom al cartel)
CUTS=[(0,1.6,(.5,.45,1.0),(.5,.45,1.12)),(1.6,3.3,(.45,.5,1.7),(.55,.48,1.9)),(3.3,5.1,(.5,.85,1.5),(.5,.82,1.75))]
def frame_for(t):
    for a,b,p0,p1 in CUTS:
        if a<=t<b or b==CUTS[-1][1]:
            k=(t-a)/(b-a); k=k*k*(3-2*k); cx,cy,z=[p0[i]+(p1[i]-p0[i])*k for i in range(3)]
            W,H=SRC.size; cw,ch=W/z,H/z; x=min(max(cx*W-cw/2,0),W-cw); y=min(max(cy*H-ch/2,0),H-ch)
            p='/tmp/claude-0/s/975350103828/scratchpad/_f.png'; SRC.crop((x,y,x+cw,y+ch)).save(p)
            return 0,t-a,1.0,p
C.frame_for=frame_for; C.NF=int(5.02*30)
C.main()
os.replace('google3d.mp4','demo_ai.mp4')
