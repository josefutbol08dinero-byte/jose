#!/bin/bash
# quick_preview.sh <id> : línea de tiempo provisional (4 s por escena) + hoja de contacto, sin voz
cd /home/user/jose/video; id=$1; D=proyectos/$id
python3 - <<PY
import json
s=json.load(open("$D/script.json"));sc=[]
for i,x in enumerate(s["scenes"]):
    y=dict(x);y.pop("text");y.pop("key");y["t0"]=i*4.0;y["t1"]=(i+1)*4.0;sc.append(y)
words=[[[w,i*4+0.3,i*4+1.2,False] for w in x["text"].split()[:3]] for i,x in enumerate(s["scenes"])]
json.dump({"total":len(sc)*4,"style":"explain","scenes":sc,"words":words},open("$D/timeline_prev.json","w"),ensure_ascii=False)
PY
cp $D/timeline.json $D/timeline_real.json 2>/dev/null; cp $D/timeline_prev.json $D/timeline.json
fr=$(python3 -c "import json;n=len(json.load(open('$D/script.json'))['scenes']);print(','.join(str(int((i*4+1.8)*24)) for i in range(n)))")
rm -rf $D/prev; RS=0.5 FRAMES=$fr FPS=24 PAGE=film.html PROJ=$id node render.js 0 1 $D/prev 1 2>&1 | grep -iE "pageerror" | head -3
[ -f $D/timeline_real.json ] && mv $D/timeline_real.json $D/timeline.json || rm -f $D/timeline.json
(cd $D/prev && ffmpeg -v error -y -pattern_type glob -i 'f*.jpg' -vf "scale=200:-1,tile=10x3" ../prev.png)
echo hecho
