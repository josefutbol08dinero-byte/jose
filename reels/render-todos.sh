#!/usr/bin/env bash
# Render every script in guiones/ that doesn't have a video in salida/ yet.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p salida
for spec in guiones/*.json; do
  name=$(basename "$spec" .json)
  [ -f "salida/$name.mp4" ] && { echo "ya existe: $name"; continue; }
  echo "renderizando $name..."
  node engine/render.js "$spec" "salida/$name.mp4" 2>&1 | grep -v '^console:' || true
done
