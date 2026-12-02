#!/bin/bash
# prepare.sh <id> <url_wav> : descarga la voz, la acelera 1.2x, alinea con el guion y marca READY para render
cd /home/user/jose/video
id=$1; url=$2; D=proyectos/$id
if [[ "$url" == /* ]]; then cp "$url" /tmp/${id}_raw.wav; else curl -s -m 180 -o /tmp/${id}_raw.wav "$url" || { echo "FALLO descarga"; exit 1; }; fi
ffmpeg -v error -y -i /tmp/${id}_raw.wav -af atempo=${TEMPO:-1.0} $D/voz.wav
python3 film/align_dp.py $id && python3 film/align_times.py $id 1.0 && python3 film/build_html.py >/dev/null && touch $D/READY && echo "$id READY"
