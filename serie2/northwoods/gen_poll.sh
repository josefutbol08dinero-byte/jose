#!/bin/bash
# Genera imágenes gratis con Pollinations (1 cada ~46 s por IP).
cd "$(dirname "$0")"
STY="3D cartoon render in the style of Pixar animated movies, stylized characters with big expressive eyes, cinematic lighting, vibrant colors, highly detailed"
while IFS='|' read -r n p; do
  [ -s ai/$n.jpg ] && continue
  q=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$STY, $p")
  for try in 1 2 3 4; do
    curl -s -m 150 -o ai/$n.jpg "https://image.pollinations.ai/prompt/$q?width=768&height=1365&nologo=true&seed=$RANDOM"
    if file ai/$n.jpg | grep -q JPEG; then echo "$n ok"; break; fi
    rm -f ai/$n.jpg; sleep 46
  done
  sleep 46
done < ai/prompts.txt
echo DONE
