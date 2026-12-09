#!/bin/bash
cd "$(dirname "$0")"
for i in $(seq 0 19); do
  python3 shots.py $i > frames/log_$i.txt 2>&1 && echo "shot $i ok" || echo "shot $i FAIL"
done
echo ALLDONE
