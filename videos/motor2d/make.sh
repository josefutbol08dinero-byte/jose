#!/bin/bash
# uso: make.sh <carpeta>  -> renderiza, genera SFX y mezcla: <carpeta>/<nombre>.mp4
S=/tmp/claude-0/-home-user-jose/3c5850af-2706-57d9-9cd9-cefa81a20b64/scratchpad; D=$(realpath $1); N=$(basename $D)
cd $D && cat words.js ../motor2d/common.js ../motor2d/cine.js timeline.js > bundle.js
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 voz.wav)
cd $S/engine && node -e "global.window={};global.document={createElement:()=>({getContext:()=>({measureText:s=>({width:s.length*10}),set font(v){}})})};const fs=require('fs');eval(fs.readFileSync('lib.js','utf8')+fs.readFileSync('$D/bundle.js','utf8'));fs.writeFileSync('$D/sfx.json',JSON.stringify(window.TIMELINE.sfx))"
python3 sfx.py $D/sfx.json $D/sfx.wav $DUR
node render.js $D/bundle.js $S/${N}_mudo.mp4 $DUR > $S/render_$N.log 2>&1
ffmpeg -y -loglevel error -i $S/${N}_mudo.mp4 -i $D/voz.wav -i $D/sfx.wav -filter_complex "[1:a]aresample=44100,apad=pad_dur=0.5[v];[2:a]volume=0.8[s];[v][s]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest $D/$N.mp4
ffprobe -v error -show_entries format=duration,size -of compact $D/$N.mp4
