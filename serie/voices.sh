#!/bin/bash
# genera voz + alineación + audio para cada video
for d in v1_diamantes v2_estomago v3_gps v4_mary_celeste v5_hipopotamos; do
  cd /home/user/jose/serie/$d && python3 ../fish_voice.py > voz.log 2>&1 && python3 ../align.py >> voz.log 2>&1 && python3 ../build_audio.py >> voz.log 2>&1
  echo "$d: $(tail -2 voz.log | tr '\n' ' ')"
done
