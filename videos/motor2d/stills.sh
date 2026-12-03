#!/bin/bash
# uso: stills.sh <carpeta>   -> genera hojas de contacto en $S/<nombre>_sheetN.png (2 fotogramas por escena)
S=/tmp/claude-0/-home-user-jose/3c5850af-2706-57d9-9cd9-cefa81a20b64/scratchpad; D=$(realpath $1); N=$(basename $D)
cd $D && cat words.js ../motor2d/common.js ../motor2d/cine.js timeline.js > bundle.js
mkdir -p $S/st_$N && rm -f $S/st_$N/*.png
if [ -n "$3" ]; then T=$3; else T=$(node -e "eval(require('fs').readFileSync('words.js','utf8').replace(/const /g,'var ')+';global.PARAS=PARAS');const P=global.PARAS.concat([+(require('child_process').execSync('ffprobe -v error -show_entries format=duration -of csv=p=0 voz.wav').toString())]);const o=[];for(let i=0;i<P.length-1;i++){o.push((P[i]+(P[i+1]-P[i])*(+process.argv[1]||.5)).toFixed(2));o.push((P[i+1]-.5).toFixed(2))}console.log(o.join(','))" ${2:-.5}); fi
cd $S/engine && node render.js $D/bundle.js ../st_$N 1 --stills $T && cd ../st_$N && python3 -c "
from PIL import Image;import glob
fs=sorted(glob.glob('still_*.png'),key=lambda f:float(f[6:-4]))
for k in range(0,len(fs),10):
  g=fs[k:k+10];im=Image.new('RGB',(5*216,2*384))
  for i,f in enumerate(g):im.paste(Image.open(f).resize((216,384)),((i%5)*216,(i//5)*384))
  im.save('$S/${N}_sheet%d.png'%(k//10))
print(len(fs))"
