#!/bin/bash
# queue_runner.sh : renderiza en orden los proyectos con marca READY (y sin MP4 aún). Se detiene si existe proyectos/STOP
cd /home/user/jose/video
while [ ! -f proyectos/STOP ]; do
  next=""
  for id in $(ls proyectos | grep -E '^[0-9]{2}_' | sort); do
    [ -f proyectos/$id/READY ] && [ ! -f out/$id.mp4 ] && next=$id && break
  done
  if [ -n "$next" ]; then RS=0.667 film/run_project.sh $next; else sleep 10; fi
done
