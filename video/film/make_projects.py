import sys,json,os
sys.path.insert(0,os.path.dirname(__file__))
from guiones_d import G
for k,v in G.items():
    d=f"proyectos/{k}";os.makedirs(d,exist_ok=True)
    json.dump(v,open(f"{d}/script.json","w"),ensure_ascii=False,indent=1)
    open(f"{d}/texto.txt","w").write(" ".join(s["text"] for s in v["scenes"]))
print("ok",len(G))
