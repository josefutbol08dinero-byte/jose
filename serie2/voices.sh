#!/bin/bash
for d in v1 v2 v3 v4 v5; do
  cd /home/user/jose/serie2/$d && python3 ../fish_voice.py > voz.log 2>&1 && python3 ../align.py >> voz.log 2>&1 && python3 ../build_audio.py >> voz.log 2>&1
  echo "$d: $(tail -2 voz.log | tr '\n' ' ')"
done
