#!/bin/bash
# run_project.sh <id> : renderiza (4 procesos), mezcla con la narración y exporta out/<id>.mp4
cd /home/user/jose/video
id=$1
total=$(python3 -c "import json;print(json.load(open('proyectos/$id/timeline.json'))['total'])")
n=$(python3 -c "import math;print(math.ceil($total*24))")
rm -rf proyectos/$id/frames; mkdir -p proyectos/$id/frames out
q=$(( (n+3)/4 ))
for k in 0 1 2 3; do
  a=$((k*q)); b=$(((k+1)*q)); [ $b -gt $n ] && b=$n
  RS=${RS:-1} FPS=24 PAGE=film.html PROJ=$id node render.js $a $b proyectos/$id/frames 1 > proyectos/$id/r$k.log 2>&1 &
done
wait
cnt=$(ls proyectos/$id/frames | wc -l)
echo "$id frames $cnt/$n"
ffmpeg -v error -y -framerate 24 -i proyectos/$id/frames/f%05d.jpg -i proyectos/$id/voz.wav \
 -af "apad=pad_dur=1,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=7,aresample=44100" \
 -c:v libx264 -preset slow -crf 27 -maxrate 2200k -bufsize 4400k -pix_fmt yuv420p -c:a aac -b:a 128k -t $total -movflags +faststart out/$id.mp4
rm -rf proyectos/$id/frames
echo "$id LISTO"
