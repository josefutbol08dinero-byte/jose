#!/usr/bin/env bash
# Render every script in guiones/ that doesn't have a video in salida/ yet, in parallel.
# Usage: ./render-todos.sh [jobs]   (default: 3)
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p salida
JOBS=${1:-3}
ls guiones/*.json | while read -r spec; do
  name=$(basename "$spec" .json)
  [ -f "salida/$name.mp4" ] || echo "$spec"
done | xargs -P "$JOBS" -I{} sh -c 'n=$(basename {} .json); node engine/render.js {} salida/$n.mp4 > salida/$n.log 2>&1 && echo "listo: $n" || echo "FALLÓ: $n (ver salida/$n.log)"'
