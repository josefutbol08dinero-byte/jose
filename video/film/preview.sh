#!/bin/bash
# preview.sh <id> : hoja de contacto con 2 fotogramas por escena
cd /home/user/jose/video
id=$1
fr=$(python3 - <<PY
import json
t=json.load(open("proyectos/$id/timeline.json"))
f=[]
for s in t["scenes"]:
    d=s["t1"]-s["t0"]
    f+= [int((s["t0"]+min(1.3,d*0.3))*24),int((s["t0"]+d*0.8)*24)]
print(",".join(map(str,f)))
PY
)
rm -rf proyectos/$id/prev
FRAMES=$fr FPS=24 PAGE=film.html PROJ=$id node render.js 0 1 proyectos/$id/prev 1 2>&1 | grep -iE "pageerror"
(cd proyectos/$id/prev && ffmpeg -v error -y -pattern_type glob -i 'f*.jpg' -vf "scale=216:-1,tile=12x2" ../prev.png)
