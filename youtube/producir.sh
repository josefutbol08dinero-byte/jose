#!/usr/bin/env bash
# Produce un Short de "Sabas esto".
#   ./producir.sh voz   <carpeta>   -> voz.mp3, palabras.json, subs.json (desde guion.md, sección "## Narración")
#   ./producir.sh video <carpeta>   -> <carpeta>/final.mp4 (necesita escenas.js)
#   ./producir.sh stills <carpeta> t1,t2,...  -> previews/*.jpg
#   ./producir.sh video3d|stills3d <carpeta> ...  -> igual, con el motor 3D (escenas3d.js)
set -euo pipefail
M="$(cd "$(dirname "$0")/../tiktok/motor" && pwd)"
D="$(cd "$2" && pwd)"
TMP="${TMPDIR:-/tmp}/sabas_$$"; mkdir -p "$TMP"
case "$1" in
  voz)
    python3 - "$D" "$TMP/tts.json" <<'PY'
import json,re,sys
t=open(sys.argv[1]+'/guion.md',encoding='utf-8').read().split('## Narración')[1].split('## ')[0]
t=re.sub(r'\s+',' ',t).strip()
import os
sp=float(os.environ.get('VELOCIDAD','1'))
json.dump({"text":t,"prosody":{"speed":sp,"volume":0},"reference_id":"a335d470fff248e8890dce6550a2874b","format":"mp3","mp3_bitrate":192,"normalize":True,"latency":"normal"},open(sys.argv[2],'w'),ensure_ascii=False)
print(len(t.split()),'palabras')
PY
    code=$(curl -s -o "$D/voz.mp3" -w "%{http_code}" -X POST https://api.fish.audio/v1/tts -H "Authorization: Bearer dummy" -H "Content-Type: application/json" -H "model: s2.1-pro-free" --data @"$TMP/tts.json")
    [ "$code" = 200 ] || { echo "Fish Audio respondió $code"; cat "$D/voz.mp3"; exit 1; }
    if [ -n "${SIN_SILENCIOS:-}" ]; then ffmpeg -loglevel error -y -i "$D/voz.mp3" -af "silenceremove=start_periods=1:start_threshold=-45dB,silenceremove=stop_periods=-1:stop_duration=0.16:stop_threshold=-42dB:stop_silence=0.07" -c:a libmp3lame -b:a 192k "$TMP/vz.mp3" && mv "$TMP/vz.mp3" "$D/voz.mp3"; fi
    ffmpeg -loglevel error -y -i "$D/voz.mp3" -ar 16000 -ac 1 "$TMP/v16.wav"
    python3 "$M/palabras.py" "$TMP/v16.wav" "$D/palabras.json" | head -1
    python3 -I "$M/alinear.py" "$D/guion.md" "$D/palabras.json" "$D/subs.json"
    ffprobe -v error -show_entries format=duration -of csv=p=0 "$D/voz.mp3"
    ;;
  stills)
    rm -f "$D"/previews/*.jpg; node "$M/render.js" "$D" --stills "$3"
    ;;
  stills3d)
    rm -f "$D"/previews/*.jpg; node "$M/render3d.js" "$D" --stills "$3"
    ;;
  video|video3d)
    R=render.js; [ "$1" = video3d ] && R=render3d.js
    node "$M/$R" "$D" > "$TMP/render.log" 2>&1 || { cat "$TMP/render.log"; exit 1; }
    MVOL=0.55; [ "${MUSICA:-tension}" = none ] && MVOL=0
    DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$D/video_mudo.mp4")
    python3 -I "$M/sonido.py" "$D" "$DUR" 0 "$( [ "${MUSICA:-tension}" = none ] && echo music || echo "${MUSICA:-tension}")"
    ffmpeg -loglevel error -y -i "$D/video_mudo.mp4" -i "$D/voz.mp3" -i "$D/musica.wav" -i "$D/sfx.wav" -filter_complex "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,asplit=2[vz1][vz2];[2:a]volume=${MVOL}[m];[m][vz2]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[md];[3:a]volume=0.9[s];[vz1][md][s]amix=inputs=3:normalize=0,alimiter=limit=0.95[aout]" -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k -shortest "$D/final.mp4"
    echo "Listo: $D/final.mp4 ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$D/final.mp4") s, $(stat -c %s "$D/final.mp4") bytes)"
    ;;
esac
rm -rf "$TMP"
